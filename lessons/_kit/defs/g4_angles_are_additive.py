"""G4 · Angles are additive: find an unknown angle in a decomposed angle. Custom CCSS lesson #45 (4.MD.C.7).
No White Rose step exists. Sources: the CCSS standard 4.MD.C.7 (angle measure is additive: when an angle is split into
parts that do not overlap, the whole is the sum of the parts; add and subtract to find unknown angles on a diagram,
using an equation with a symbol for the unknown) and the Essential Element M.EE.4.G.2 (attributes of shapes, the nearest
one the site lists) for the Tier 2 notes. Pictures: our own angle diagrams: rays from one vertex, each part shaded in its
own color with its degrees, the unknown part as a red ?, and the whole angle as a dashed blue arc."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd
from defs._cc_b4 import (angle_split as A, xeq, rect_lab, frame, finish, sheet_guide, warm_guide, side, lettered, T, _arrowhead, INK)

PR = lambda: {"k": "protractor"}
AN = lambda deg: {"k": "angle", "deg": deg}
EQ = lambda t: frame(t.replace("{B}", BOX))


def plain(deg, R=120, right=False):
    """one angle, no numbers (for 'Circle the right angle')."""
    vx, vy = 20, 20 + R
    t = math.radians(deg)
    ex, ey = vx + R * math.cos(t), vy - R * math.sin(t)
    b = (f'<line x1="{vx}" y1="{vy}" x2="{vx+R}" y2="{vy}" stroke="{INK}" stroke-width="4"/>'
         f'<line x1="{vx}" y1="{vy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="4"/>')
    if right:
        b += f'<path d="M{vx+22},{vy} L{vx+22},{vy-22} L{vx},{vy-22}" fill="none" stroke="{INK}" stroke-width="2.6"/>'
    x0 = min(vx, ex) - 10
    W = max(vx + R, ex) - x0 + 10
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} 0 {W:.0f} {R+30}" width="{W:.0f}" height="{R+30}">{b}</svg>'


def three():
    """3 angles (acute, right, obtuse) with big letters A, B, C under them."""
    b, x = "", 0
    for i, (deg, rt) in enumerate(((50, False), (90, True), (130, False))):
        R, vy = 80, 96
        vx = x + (64 if deg > 90 else 10)
        t = math.radians(deg)
        ex, ey = vx + R * math.cos(t), vy - R * math.sin(t)
        b += (f'<line x1="{vx}" y1="{vy}" x2="{vx+R}" y2="{vy}" stroke="{INK}" stroke-width="5"/>'
              f'<line x1="{vx}" y1="{vy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="5"/>')
        if rt:
            b += f'<path d="M{vx+18},{vy} L{vx+18},{vy-18} L{vx},{vy-18}" fill="none" stroke="{INK}" stroke-width="3"/>'
        b += T(x + 64, vy + 40, "ABC"[i], 32)
        x += 160
    return svg._svg(x - 20, 146, b)


L = dict(
    id="G4_Angles_are_additive", warm_h=30, check_h=48,
    tools=["angle", "protractor", "numberline", "grid"],
    grade="Grade 4",
    title="Angles are additive: find an unknown angle in a decomposed angle",
    ican="I can add and subtract to find a missing angle.",
    ccss="4.MD.C.7",
    wrm="Custom CCSS lesson · #45",
    student_intro="In this lesson we will add and subtract to find a missing angle.",
    warm4=[
        dict(q='<p class="big">8 × 9 =</p>', a="72", slide="8 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete.<div class="vis">{xeq([(1, 2), "=", (None, 4)], fs=40)}</div>', a="2/4",
             slide="Complete: 1/2 = ___/4", strand="Fractions", when="earlier grade"),
        dict(q='<p class="big">456 + 278 =</p>', a="734", slide="456 + 278 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'How many minutes from 3:35 to 4:10?<p class="frame">{BOX} minutes</p>', a="35 minutes", slide="How many minutes from 3:35 to 4:10?",
             strand="Time", when="earlier grade"),
    ],
    prereq=[
        dict(q=f'<p class="big">90 − 35 = {SBOX}</p>', a="55", slide="90 − 35 = ___"),
        dict(q=f'<p class="big">45 + 30 = {SBOX}</p>', a="75", slide="45 + 30 = ___"),
        dict(q=f'Circle the right angle.<div class="vis">{three()}</div>{choices(["A", "B", "C"])}',
             a="B", slide="Which is the right angle: A, B or C?"),
    ],
    intro=dict(
        vocab=[("angle", "the turn between two rays from one point"), ("degrees", "the unit for an angle: 90° is a right angle"),
               ("right angle", "a square corner: 90°")],
        svg=A([30, 45], whole="75°"),
        rule="The whole angle is the parts added together. To find a missing part, subtract the part you know from the whole.",
        stem="___° + ___° = ___°. The missing angle is ___°.",
    ),
    ido=[
        dict(prompt="Find the whole angle.", svg=A([30, 45], unknown="whole", whole="?"), work=EQ("30 + 45 = {B}"), a="75°"),
        dict(prompt="Find the missing angle.", svg=A([60, 30], unknown=1, whole="90°", right=True), work=EQ("90 − 60 = {B}"), a="30°"),
        dict(prompt="Find the missing angle.", svg=A([85, 35], unknown=1, whole="120°"), work=EQ("85 + {B} = 120"), a="35°"),
    ],
    wedo=[
        dict(prompt="Find the whole angle.", svg=A([50, 40], unknown="whole", whole="?"), work=EQ("50 + 40 = {B}"), a="90°"),
        dict(prompt="Find the missing angle.", svg=A([25, 65], unknown=1, whole="90°", right=True), work=EQ("90 − 25 = {B}"), a="65°"),
        dict(prompt="Find the missing angle.", svg=A([70, 70], unknown=1, whole="140°"), work=EQ("140 − 70 = {B}"), a="70°"),
        dict(prompt="Dhiyab says the missing angle is 125°. Is Dhiyab right?", svg=A([35, 55], unknown=1, whole="90°", right=True),
             work=choices(["Yes", "No"]) + EQ("90 − 35 = {B}"), a="No. 90° − 35° = 55°."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the whole angle.", svg=A([20, 60], unknown="whole", whole="?"), work=EQ("20 + 60 = {B}"), a="80°"),
        dict(stars=1, prompt="Find the missing angle.", svg=A([40, 50], unknown=1, whole="90°", right=True), work=EQ("90 − 40 = {B}"), a="50°"),
        dict(stars=1, prompt="Find the whole angle.", svg=A([35, 55], unknown="whole", whole="?"), work=EQ("35 + 55 = {B}"), a="90°"),
        dict(stars=2, prompt="Find the missing angle.", svg=A([90, 60], unknown=1, whole="150°"), work=EQ("150 − 90 = {B}"), a="60°"),
        dict(stars=2, prompt="Find the missing angle.", svg=A([45, 65], unknown=1, whole="110°"), work=EQ("{B} − {B} = {B}"), a="110° − 45° = 65°"),
        dict(stars=2, prompt="Find the whole angle.", svg=A([30, 30, 30], unknown="whole", whole="?"), work=EQ("30 + 30 + 30 = {B}"), a="30° + 30° + 30° = 90°"),
        dict(stars=3, prompt="Find the missing angle.", svg=A([25, 25, 40], unknown=1, whole="90°", right=True), work=EQ("25 + {B} + 40 = 90"), a="25°"),
        dict(stars=3, prompt="A fan turns 35°. Then it turns 40° more. Find the total turn.", svg=A([35, 40], unknown="whole", whole="?"),
             work=EQ("{B} + {B} = {B}"), a="35° + 40° = 75°", multistep=False),
    ],
    exit=[
        dict(prompt="Find the whole angle.", svg=A([45, 25], unknown="whole", whole="?"), work=EQ("45 + 25 = {B}"), a="70°"),
        dict(prompt="Find the missing angle.", svg=A([30, 60], unknown=1, whole="90°", right=True), work=EQ("90 − 30 = {B}"), a="60°"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.MD.C.7"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The whole angle is the parts added together; a missing part is the whole minus the part we know: “___° + ___° = ___°.”</p>
<div class="dnm"><b>Do not miss:</b> find the whole first (the dashed blue arc); a right angle is 90° even when no number is written (the square corner).</div>
<h4>Key model</h4><p>Rays from one vertex, each part shaded with its degrees, the unknown part as a red ?, the whole as a dashed arc.</p>
<h4>Avoid</h4><p>Measuring with a protractor (the diagrams are not to scale for that); angles on a straight line and around a point (next lessons).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, fractions, add, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Subtract from 90.</li><li>Add two angle sizes.</li><li>Know a right angle.</li></ul>
<div class="dnm"><b>Gate:</b> if the right angle is not secure, check corners of paper and books: “square corner, 90°”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>angle</b> = the turn between two rays from one point</li><li><b>degrees</b> = the unit for an angle</li><li><b>right angle</b> = a square corner: 90°</li></ul>
<h4>Teacher words</h4><ul><li>“Find the whole. Find the parts.”</li><li>“Missing a part? Whole minus the part you know.”</li></ul>
<h4>Routine</h4><p>Trace the whole arc, touch each part, say the equation, write it. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Whole from 2 parts: 30° + 45°.</li><li>Missing part of a right angle: 90° − 60°.</li><li>Missing part of 120°.</li></ol>
<h4>Watch for</h4><ul><li><b>Adding the whole and the part</b> (90 + 35): “Is the missing part bigger than the whole?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the whole and the parts, B says the equation; then swap.</p>
<h4>Watch for</h4><ul><li><b>Missing the right-angle square</b>: “Square corner: the whole is 90°.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Paper angle cut-outs on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: one whole and one missing part. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>45° + 25° = 70°. Shows: adds the parts.</li><li>90° − 30° = 60°. Shows: subtracts from a right angle.</li></ul>
<h4>Show call</h4><p>Show a right angle split 40° and ?. “What is the whole? How do you know?”</p>""",
    "Sheet": sheet_guide("“The whole angle is ___°.” “___° + ___° = ___°.” “The missing angle is ___°.”", "Paper angle cut-outs to put together, a square corner card for 90°, colored pencils."),
}
L["warm_guide"] = warm_guide(["multiply", "fractions", "add", "time"], "Give a multiplication chart for box 1 and a clock for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will add and subtract to find a missing angle.",
    point="The whole angle is the parts added together; a missing part = whole − known part.",
    ell="Pre-teach angle, degrees, right angle. Gesture: arms open from the elbow. Frame: “___° + ___° = ___°.”",
    student="“30° + 45° = 75°.” Choral, partner, alone.",
    tier2="EE access (M.EE.4.G.2): put two paper angle pieces together on the table and read the whole; take one away to see the missing part.",
    watch="Students who add when a part is missing. Response: “Is the ? the whole or a part?”")

_NOTES = {
    "prereq": [
        dict(intro="We find 90 − 35.", point="55, because 35 + 55 = 90. Subtracting finds the gap from 35 up to 90.", steps=["Count on from 35 to 40: 5.", "40 to 90: 50.", "5 + 50 = 55."],
             ell="Frame: “90 − 35 = ___.”", tier2="Number line from 35 to 90.", watch="Writing 65. Response: “Check: 35 + 65 = 100, not 90.”",
             tools=[{"k": "numberline", "from": 30, "to": 90, "step": 5, "labels": "all", "jumps": [[35, 40, "5"], [40, 90, "50"]]}]),
        dict(intro="We find 45 + 30.", point="75: 30 is 3 tens, so 4 tens + 3 tens = 7 tens, and the 5 ones stay.", steps=["45 + 30: add the tens.", "4 tens + 3 tens = 7 tens.", "75."],
             ell="Frame: “45 + 30 = ___.”", tier2="Count on in tens from 45.", watch="Writing 48. Response: “30 is 3 tens.”"),
        dict(intro="We find the right angle.", point="B: a square corner is a right angle (90°). A is smaller than a square corner; C is bigger.", steps=["Look for a square corner.", "B has the square mark.", "Circle B."],
             ell="Frame: “___ is a right angle.”", tier2="Hold a paper corner on each angle.", watch="Circling C (bigger). Response: “Does a square corner fit?”", tools=[AN(90)],
             stuck="Gate: check square corners on paper and books."),
    ],
    "ido": [
        dict(intro="We find the whole angle.", point="30° + 45° = 75°.", steps=["Find the parts: 30° and 45°.", "The whole is the dashed arc.", "Add: 75°."],
             say="“The parts do not overlap, so we add them.”", student="“30° + 45° = 75°. The whole angle is 75°.”",
             ell="Trace the arc. Frame: “___° + ___° = ___°.”", tier2="Put two paper angle pieces together.",
             watch="Writing 15° (subtracting). Response: “The ? is the whole. Add.”", tools=[AN(75)]),
        dict(intro="We find the missing part of a right angle.", point="90° − 60° = 30°.", steps=["The whole is 90°: square corner.", "The part we know is 60°.", "Subtract: 30°."],
             say="“Whole minus the part we know.”", student="“90° − 60° = 30°.”",
             ell="Point to the square mark: “90”. Frame: “The missing angle is ___°.”", tier2="Count on from 60 to 90 in tens.",
             watch="Writing 150°. Response: “Can a part be bigger than the whole?”", tools=[AN(90)]),
        dict(intro="We find the missing part of 120°.", point="85° + ? = 120°, so ? = 35°.", steps=["Whole: 120°.", "Part: 85°.", "120 − 85 = 35."],
             say="“85 plus what makes 120?”", student="“85° + 35° = 120°.”",
             ell="Frame: “85° + ___° = 120°.”", tier2="Number line: count on from 85 to 120.",
             watch="Writing 205°. Response: “Add or subtract? The ? is a part.”", tools=[AN(120), {"k": "numberline", "from": 80, "to": 120, "step": 5, "labels": "all", "jumps": [[85, 90, "5"], [90, 120, "30"]]}]),
    ],
    "wedo": [
        dict(intro="We find the whole angle.", point="50° + 40° = 90°.", steps=["Add the parts.", "50 + 40 = 90.", "It is a right angle."],
             ell="Partners: A points, B says the equation.", tier2="Paper angle pieces.", watch="Writing 10°. Response: “The whole: add.”", tools=[AN(90)]),
        dict(intro="We find the missing part of a right angle.", point="90° − 25° = 65°.", steps=["Whole: 90°.", "Part: 25°.", "Subtract: 65°."],
             ell="Frame: “90° − ___° = ___°.”", tier2="Count on from 25 to 90.", watch="Writing 75°. Response: “Check: 25 + 75 = 100.”", tools=[AN(90)]),
        dict(intro="We find the missing part of 140°.", point="140° − 70° = 70°.", steps=["Whole: 140°.", "Part: 70°.", "Subtract: 70°."],
             ell="Frame: “The missing angle is ___°.”", tier2="Half of 140.", watch="Writing 210°. Response: “The ? is a part, not the whole.”", tools=[AN(140)]),
        dict(intro="We check what Dhiyab says.", point="Dhiyab added. The ? is a part: 90° − 35° = 55°.", steps=["Find the whole: 90°.", "Part: 35°.", "Subtract: 55°. Circle No."],
             say="“Can a part be bigger than the whole angle?”", student="“No. It is 55°.”",
             ell="Frame: “I do not agree because ___.”", tier2="Forced choice: “add or subtract?”", watch="Agreeing. Response: “125° is bigger than 90°.”", tools=[AN(90)]),
    ],
    "youdo": [
        dict(intro="Find the whole angle.", point="20° + 60° = 80°.", steps=["1. Find the parts.", "2. Add them.", "3. Write 80°."],
             tell="“The ? is on the dashed arc: the whole.”", ell="Frame: “___° + ___° = ___°.”", tier2="Paper angle pieces.", watch="Writing 40°. Response: “Whole: add.”", tools=[AN(80)]),
        dict(intro="Find the missing part of a right angle.", point="90° − 40° = 50°.", steps=["1. Whole: 90°.", "2. Part: 40°.", "3. Subtract: 50°."],
             tell="“The square mark means 90°.”", ell="Frame: “90° − ___° = ___°.”", tier2="Count on in tens from 40.", watch="Writing 130°. Response: “A part is less than the whole.”", tools=[AN(90)]),
        dict(intro="Find the whole angle.", point="35° + 55° = 90°.", steps=["1. Find the parts.", "2. Add: 35 + 55.", "3. Write 90°."],
             tell="“Add the ones, then the tens.”", ell="Frame: “The whole angle is ___°.”", tier2="Number line.", watch="Writing 80°. Response: “5 + 5 = 10. Check the ones.”", tools=[AN(90)]),
        dict(intro="Find the missing angle.", point="150° − 90° = 60°.", steps=["1. Whole: 150°.", "2. Part: 90°.", "3. Subtract: 60°."],
             tell="“Find the whole on the dashed arc.”", ell="Frame: “150° − ___° = ___°.”", tier2="Count on from 90 to 150.", watch="Writing 240°. Response: “The ? is a part.”", tools=[AN(150)]),
        dict(intro="Find the missing angle. Write the equation.", point="110° − 45° = 65°.", steps=["1. Whole: 110°.", "2. Part: 45°.", "3. Write 110 − 45 = 65."],
             tell="“Write the whole first.”", ell="Frame: “___° − ___° = ___°.”", tier2="Number line from 45 to 110.", watch="Writing 45 − 110. Response: “Whole first.”", tools=[AN(110)]),
        dict(intro="Find the whole angle of 3 parts.", point="30° + 30° + 30° = 90°: 3 parts that do not overlap add to the whole, a right angle.", steps=["1. Find the 3 parts.", "2. Add all 3.", "3. Write 90°."],
             tell="“Add every part.”", ell="Frame: “___ + ___ + ___ = ___.”", tier2="3 paper pieces.", watch="Writing 60°. Response: “Count the parts: 3.”", tools=[AN(90)]),
        dict(intro="Find the missing part of a right angle with 3 parts.", point="25° + ? + 40° = 90°, so ? = 25°.", steps=["1. Add the parts you know: 65°.", "2. Whole: 90°.", "3. 90 − 65 = 25."],
             tell="“Add the parts you know first.”", ell="Frame: “The missing angle is ___°.”", tier2="Cover the ? and add the others.", watch="Writing 50°. Response: “Subtract both parts.”",
             tools=[AN(90)], reveals="Works with 3 parts."),
        dict(intro="Find the total turn of the fan.", point="35° + 40° = 75°.", steps=["1. First turn: 35°.", "2. Then 40° more.", "3. Add: 75°."],
             tell="“More means add.”", ell="Frame: “The fan turns ___° in all.”", tier2="Turn a paper arm 35°, then 40°.", watch="Writing 5°. Response: “More: add.”",
             tools=[AN(75)], reveals="Writes an equation from words."),
    ],
    "exit": [
        dict(intro="Find the whole angle.", point="45° + 25° = 70°: the parts do not overlap, so together they make the whole.", ell="Read aloud. Frame: “___° + ___° = ___°.”", tier2="Paper angle pieces.",
             watch="Writing 20°. Response: “Whole: add.”", reveals="Adds the parts.", tools=[AN(70)]),
        dict(intro="Find the missing part of a right angle.", point="90° − 30° = 60°: the square corner is the whole (90°), so the missing part is the whole minus the part we know.", ell="Frame: “90° − ___° = ___°.”", tier2="Count on from 30 to 90 in tens.",
             watch="Writing 120°. Response: “A part is less than 90°.”", reveals="Subtracts from a right angle.", tools=[AN(90)]),
    ],
}


# ---- 27 Nov (QA qw7): tools pre-loaded with each problem's angles; Visual / concrete support card on every problem
AS = lambda deg, split: {"k": "angle", "deg": deg, "split": split}
BM = lambda whole, parts: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": "°"}


def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def _whole(parts):
    w = sum(parts)
    ps = " + ".join(f"{p}°" for p in parts)
    return _sup([f"Cut paper angles: {', '.join(f'{p}°' for p in parts)}.", "Put them together at one vertex: no gap, no overlap.",
                 f"Read the whole on the angle maker: {ps} = {w}°."],
                [f"Bar model: parts {', '.join(str(p) for p in parts)}. The whole is ?.", f"Add the parts: {w}°."],
                "“The parts do not overlap, so the whole is the parts added together.”",
                [AS(w, parts[0]), BM("?", parts) | {"answer": w}])


def _part(whole, known, ans, right=False):
    kn = " + ".join(f"{k}°" for k in known)
    return _sup([("A square corner card is 90°. " if right else f"Open the angle maker to {whole}°. ") + f"That is the whole.",
                 f"Lay paper angle {kn} inside it from the vertex.", f"The gap left is the missing part: {ans}°."],
                [f"Bar model: whole {whole}, parts {', '.join(str(k) for k in known)} and ?.", f"{whole} − {sum(known)} = {ans}. Check: {sum(known)} + {ans} = {whole}."],
                "“The missing part is the whole minus the part we know.”",
                [AS(whole, sum(known)), BM(whole, list(known) + ["?"]) | {"answer": ans}])


VALS = {"ido": [_whole([30, 45]), _part(90, [60], 30, True), _part(120, [85], 35)],
        "wedo": [_whole([50, 40]), _part(90, [25], 65, True), _part(140, [70], 70), _part(90, [35], 55, True)],
        "youdo": [_whole([20, 60]), _part(90, [40], 50, True), _whole([35, 55]), _part(150, [90], 60), _part(110, [45], 65),
                  _whole([30, 30, 30]), _part(90, [25, 40], 25, True), _whole([35, 40])],
        "exit": [_whole([45, 25]), _part(90, [30], 60, True)]}
for sec, sups in VALS.items():
    for n, sp in zip(_NOTES[sec], sups):
        n["tools"] = list(sp["tools"])
        n["support"] = sp
_NOTES["wedo"][3]["support"]["say"] = "“Dhiyab's 125° is bigger than the whole 90°. A part cannot be bigger than the whole.”"
_NOTES["youdo"][7]["support"]["concrete"] = ["Stand and point an arm like a fan.", "Turn it 35°, then 40° more.", "The total turn is 35° + 40° = 75°."]
_NOTES["prereq"][0]["support"] = _sup(["Make 90 with 9 ten rods. Take away 35: swap 1 ten rod for 10 ones first.", "55 is left."],
                                      ["Number line: count on from 35 to 40 (5), then to 90 (50).", "5 + 50 = 55."],
                                      "“Subtracting finds the gap from 35 to 90.”", [_NOTES["prereq"][0]["tools"][0], BM(90, [35, "?"]) | {"unit": "", "answer": 55}])
_NOTES["prereq"][1]["tools"] = [{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}]
_NOTES["prereq"][1]["support"] = _sup(["Build 45 with 4 ten rods and 5 ones.", "Add 3 ten rods: 7 rods and 5 ones.", "75."],
                                      ["Number line: start at 45, 3 jumps of 10: 55, 65, 75."],
                                      "“30 is 3 tens. Only the tens change.”", _NOTES["prereq"][1]["tools"])
_NOTES["prereq"][2]["support"] = _sup(["Fold a paper corner: a square corner.", "Hold it on A, B and C.", "It fits B exactly: the right angle."],
                                      ["Look for the small square mark.", "B has it: 90°."],
                                      "“A right angle is a square corner: 90°.”", [{"k": "angle", "deg": 90}, {"k": "angle", "deg": 50}])
finish(L, _NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 9.", steps=["Find 8 × 10 = 80.", "Take away 1 eight: 80 − 8.", "Write 72."],
        point="8 × 9 is 8 groups of 9. 8 tens are 80, and each group is 1 less than 10, so 80 − 8 = 72.", ell="Frame: “8 groups of 9 is 72.”",
        tier2="Read the chart down the 9 column to row 8.", watch="Writing 63 or 81. Response: “8 tens, then take 8.”",
        tools=[{"k": "multchart", "col": 9, "hit": [8, 9]}],
        support=_sup(["Make 8 rows of 9 counters.", "Add 1 counter to each row: 80. Take the 8 back: 72."], ["Draw an 8 by 9 array. Count in 9s: 9, 18, 27, ... 72."],
                     "“9 is 1 less than 10, so 8 × 9 is 8 less than 80.”", [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}])),
    _gd(intro="In this box we write 1/2 in quarters.", steps=["Show 1 whole cut into 2 equal parts.", "Cut each half into 2: quarters.", "1 half is 2 quarters. Write 2."],
        point="1/2 and 2/4 cover the same amount of the whole, so they are equivalent fractions.", ell="Frame: “1/2 = 2/4.”",
        tier2="Fold a paper strip in half, then in half again.", watch="Writing 1. Response: “How many quarters fit in a half?”",
        tools=[{"k": "fractionlines", "dens": [2, 4], "marks": ["1/2"]}],
        support=_sup(["Fold a strip in half. Shade 1 half.", "Fold it in half again: 4 parts.", "Count the shaded quarters: 2."],
                     ["Draw a bar in halves and a bar in quarters, the same length.", "1 half lines up with 2 quarters."],
                     "“Same amount, different name.”", [{"k": "fractionbar", "den": 4, "shaded": 2}])),
    _gd(intro="In this box we add 456 + 278.", steps=["Ones: 6 + 8 = 14. Write 4, exchange 1 ten.", "Tens: 5 + 7 + 1 = 13. Write 3, exchange 1 hundred.", "Hundreds: 4 + 2 + 1 = 7. Write 734."],
        point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange when a place has 10 or more.", ell="Frame: “456 + 278 = 734.”",
        tier2="Base 10 on a place value chart.", watch="Writing 6,124. Response: “Only 1 digit in each place. Exchange.”",
        tools=[{"k": "column", "op": "+", "a": 456, "b": 278}],
        support=_sup(["Build 456 and 278 with base 10.", "14 ones: swap 10 for 1 ten.", "13 tens: swap 10 for 1 hundred. Count: 734."],
                     ["Number line: 456, jump 200 to 656, jump 70 to 726, jump 8 to 734."],
                     "“10 ones make 1 ten. 10 tens make 1 hundred.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456},
                                                                    {"k": "numberline", "from": 450, "to": 750, "step": 50, "open": True, "jumps": [[456, 656, "+200"], [656, 726, "+70"], [726, 734, "+8"]]}])),
    _gd(intro="In this box we find the minutes from 3:35 to 4:10.", steps=["3:35 to 4:00 is 25 minutes.", "4:00 to 4:10 is 10 minutes.", "25 + 10 = 35 minutes."],
        point="Count on to the next hour first, then on to the end time.", ell="Frame: “From 3:35 to 4:10 is 35 minutes.”",
        tier2="Move the minute hand on a clock in 5s.", watch="Writing 75 (4:10 − 3:35 as numbers). Response: “An hour is 60 minutes, not 100.”",
        tools=[{"k": "clock", "time": "3:35", "to": "4:10"}],
        support=_sup(["Set a clock to 3:35.", "Turn the minute hand to 4:00: count 25 minutes.", "Turn on to 4:10: 10 more. 35 minutes."],
                     ["Time number line: 3:35, jump 25 to 4:00, jump 10 to 4:10."],
                     "“Jump to the hour first.”", [{"k": "clock", "time": "3:35", "to": "4:10"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "fractionlines", "dens": [2, 4], "marks": ["1/2"]}, {"k": "fractionstrips", "dens": [1, 2, 4], "line": "1/2"}, {"k": "fractionbar", "den": 4, "shaded": 2}],
        [{"k": "column", "op": "+", "a": 456, "b": 278}, {"k": "base10", "a": 456, "b": 278, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}],
        [{"k": "clock", "time": "3:35", "to": "4:10"}, {"k": "timeline", "start": "3:35", "end": "4:10", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 30, "to": 90, "step": 5, "labels": "all", "jumps": [[35, 40, "5"], [40, 90, "50"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "unit": "", "answer": 55}, {"k": "pvchart", "digits": "90"}],
        [{"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 30], "answer": 75}, {"k": "pvchart", "digits": "45"}],
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}],
    ],
    "ido": [
        [{"k": "angle", "deg": 75, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 45], "unit": "°", "answer": 75}, {"k": "protractor", "deg": 75}],
        [{"k": "angle", "deg": 90, "split": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, "?"], "unit": "°", "answer": 30}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 120, "split": 85}, {"k": "barmodel", "mode": "partwhole", "whole": 120, "parts": [85, "?"], "unit": "°", "answer": 35}, {"k": "protractor", "deg": 120}],
    ],
    "wedo": [
        [{"k": "angle", "deg": 90, "split": 50}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 40], "unit": "°", "answer": 90}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 90, "split": 25}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [25, "?"], "unit": "°", "answer": 65}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 140, "split": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 140, "parts": [70, "?"], "unit": "°", "answer": 70}, {"k": "protractor", "deg": 140}],
        [{"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "unit": "°", "answer": 55}, {"k": "protractor", "deg": 90}],
    ],
    "youdo": [
        [{"k": "angle", "deg": 80, "split": 20}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 60], "unit": "°", "answer": 80}, {"k": "protractor", "deg": 80}],
        [{"k": "angle", "deg": 90, "split": 40}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [40, "?"], "unit": "°", "answer": 50}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 55], "unit": "°", "answer": 90}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 150, "split": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 150, "parts": [90, "?"], "unit": "°", "answer": 60}, {"k": "protractor", "deg": 150}],
        [{"k": "angle", "deg": 110, "split": 45}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [45, "?"], "unit": "°", "answer": 65}, {"k": "protractor", "deg": 110}],
        [{"k": "angle", "deg": 90, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 30, 30], "unit": "°", "answer": 90}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 90, "split": 65}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [25, 40, "?"], "unit": "°", "answer": 25}, {"k": "protractor", "deg": 90}],
        [{"k": "angle", "deg": 75, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 40], "unit": "°", "answer": 75}, {"k": "protractor", "deg": 75}],
    ],
    "exit": [
        [{"k": "angle", "deg": 70, "split": 45}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 25], "unit": "°", "answer": 70}, {"k": "protractor", "deg": 70}],
        [{"k": "angle", "deg": 90, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [30, "?"], "unit": "°", "answer": 60}, {"k": "protractor", "deg": 90}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "fractionbar", "den": 4, "shaded": 2}], {"k": "fractionbar", "den": 4, "shaded": 2}),
        ([{"k": "base10", "a": 456, "b": 278, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 456}], {"k": "numberline", "from": 450, "to": 750, "step": 50, "open": True, "jumps": [[456, 656, "+200"], [656, 726, "+70"], [726, 734, "+8"]]}),
        ({"k": "clock", "time": "3:35", "to": "4:10"}, [{"k": "timeline", "start": "3:35", "end": "4:10", "ticks": 5}, {"k": "clock", "time": "3:35", "to": "4:10"}]),
    ],
    "prereq": [
        ([{"k": "base10", "a": 90, "b": 35, "op": "-"}, {"k": "pvchart", "digits": "90"}], {"k": "numberline", "from": 30, "to": 90, "step": 5, "labels": "all", "jumps": [[35, 40, "5"], [40, 90, "50"]]}),
        ([{"k": "base10", "a": 45, "b": 30, "op": "+"}, {"k": "pvchart", "digits": "45"}], {"k": "numberline", "from": 40, "to": 80, "step": 5, "labels": "all", "jumps": [[45, 55, "+10"], [55, 65, "+10"], [65, 75, "+10"]]}),
        ({"k": "angle", "deg": 90}, {"k": "angle", "deg": 50}),
    ],
    "ido": [
        ({"k": "angle", "deg": 75, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 45], "unit": "°", "answer": 75}),
        ({"k": "angle", "deg": 90, "split": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, "?"], "unit": "°", "answer": 30}),
        ({"k": "angle", "deg": 120, "split": 85}, {"k": "barmodel", "mode": "partwhole", "whole": 120, "parts": [85, "?"], "unit": "°", "answer": 35}),
    ],
    "wedo": [
        ({"k": "angle", "deg": 90, "split": 50}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 40], "unit": "°", "answer": 90}),
        ({"k": "angle", "deg": 90, "split": 25}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [25, "?"], "unit": "°", "answer": 65}),
        ({"k": "angle", "deg": 140, "split": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 140, "parts": [70, "?"], "unit": "°", "answer": 70}),
        ({"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "unit": "°", "answer": 55}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 80, "split": 20}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 60], "unit": "°", "answer": 80}),
        ({"k": "angle", "deg": 90, "split": 40}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [40, "?"], "unit": "°", "answer": 50}),
        ({"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 55], "unit": "°", "answer": 90}),
        ({"k": "angle", "deg": 150, "split": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 150, "parts": [90, "?"], "unit": "°", "answer": 60}),
        ({"k": "angle", "deg": 110, "split": 45}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [45, "?"], "unit": "°", "answer": 65}),
        ({"k": "angle", "deg": 90, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [30, 30, 30], "unit": "°", "answer": 90}),
        ({"k": "angle", "deg": 90, "split": 65}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [25, 40, "?"], "unit": "°", "answer": 25}),
        ({"k": "angle", "deg": 75, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [35, 40], "unit": "°", "answer": 75}),
    ],
    "exit": [
        ({"k": "angle", "deg": 70, "split": 45}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [45, 25], "unit": "°", "answer": 70}),
        ({"k": "angle", "deg": 90, "split": 30}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [30, "?"], "unit": "°", "answer": 60}),
    ],
})
# ---- end best tools ----
