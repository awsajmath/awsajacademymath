"""G5 · Volume of composite solids. Custom CCSS lesson (Awsaj supplement, W24): 5.MD.C.5, 5.MD.C.5.C.
No White Rose step. Sources: the CCSS standard 5.MD.C.5.C ("Recognize volume as additive. Find volumes of solid figures
composed of two non-overlapping right rectangular prisms by adding the volumes of the non-overlapping parts") and the EE
M.EE.5.MD.5.a ("Determine the volume of a rectangular prism by counting units of measure (unit cubes)") for the Tier 2
access. Every picture is our own: solids of unit cubes in two colors, and labelled prisms A (blue) and B (yellow);
the harder problems show the solid in one gray, so students find the split themselves."""
import svg
from lessons import BOX, SBOX, _gd  # noqa: F401
from defs._cc_b6 import (with_sum2 as with_sum, with_sum as with_col, sum_col, cubes, L_solid, stack_solid, box, prisms, right_tri, frame, vis, finish, sheet_guide,
                         warm_guide, CA, CB)


def three(unit="cm³"):
    """the A + B = total frames."""
    return frame(f'A {BOX} + B {BOX}') + frame(f'= {BOX} {unit}')


def V(l, w, h, label, unit="cm³"):
    return {"k": "volume", "l": l, "w": w, "h": h, "unit": unit, "label": label}


# ★★★ 1: B's height is not given; the whole height is.
def _missing():
    boxes = [(0, 0, 0, 4, 3, 2, "N"), (0, 0, 2, 2, 3, 5, "N")]
    la = [("4 cm", (0, 0, 0), (4, 0, 0), None, "below"), ("2 cm", (4, 3, 0), (4, 3, 2), None, "right"),
          ("3 cm", (4, 0, 0), (4, 3, 0), None, "slant"), ("2 cm", (0, 3, 5), (2, 3, 5), None, "above"),
          ("5 cm", (0, 0, 0), (0, 0, 5), "#c0392b", "left")]
    return prisms(boxes, la, s=30)


S_learn, _ = L_solid((2, 2, 4), (3, 2, 2))
S_i2, _ = L_solid((3, 4, 5), (4, 4, 2))
S_w2, _ = L_solid((2, 3, 4), (5, 3, 2))
S_w3, _ = stack_solid((5, 3, 2), (2, 3, 2))
S_w4, _ = stack_solid((6, 3, 1), (3, 3, 1), unit="m")
S_y2, _ = L_solid((2, 2, 3), (3, 2, 1))
S_y3, _ = stack_solid((4, 2, 1), (2, 2, 2))
S_y4, _ = L_solid((3, 5, 4), (4, 5, 2), split=False)
S_y5, _ = stack_solid((5, 4, 2), (5, 2, 3), unit="m", split=False)
S_y8, _ = L_solid((4, 3, 5), (3, 3, 2), split=False)
S_e1, _ = L_solid((3, 2, 4), (2, 2, 2))
S_e2, _ = stack_solid((5, 3, 2), (3, 3, 2), split=False)

L = dict(
    id="G5_Volume_of_composite_solids", warm_h=30, check_h=48,
    tools=["volume", "shapes3d", "multchart", "grid"],
    grade="Grade 5",
    title="Volume of composite solids",
    ican="I can find the volume of a solid made of 2 rectangular prisms.",
    ccss="5.MD.C.5, 5.MD.C.5.C",
    wrm="Custom CCSS lesson · #62",
    student_intro="In this lesson we will find the volume of a solid made of 2 rectangular prisms. We will split it, find each volume, then add.",
    warm4=[
        dict(q=f'<p class="big">9 × 6 = {SBOX}</p>', a="54", slide="9 × 6 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find ¾ of 20.<div class="vis">{svg.bar_model([(5, "?")] * 4, whole="20", unit=14)}</div><p class="frame">¾ of 20 = {BOX}</p>', a="15",
             slide="Find ¾ of 20. ¾ of 20 = ___", strand="Fractions", when="last month", calc=False),
        dict(q=f'<p class="big">2.5 × 4 = {SBOX}</p>', a="10", slide="2.5 × 4 = ___", strand="Decimals", when="last month", calc=True),
        dict(q=f'<p class="big">2 + 3 × (8 − 4) = {SBOX}</p>', a="14", slide="2 + 3 × (8 − 4) = ___", strand="Order of operations",
             when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count the cubes.<div class="vis">{cubes([(0, 0, 0, 3, 2, 2, "A")], s=34)}</div><p class="frame">{BOX} cubes</p>',
             a="12 cubes", slide="Count the cubes. How many?"),
        dict(q=f'Find the volume.<div class="vis">{box(4, 3, 2, s=32)}</div><p class="frame">{BOX} cm³</p>', a="24 cm³",
             slide="Find the volume. 4 cm, 3 cm, 2 cm."),
        dict(q=f'<p class="big">5 × 2 × 6 = {SBOX}</p>', a="60", slide="5 × 2 × 6 = ___"),
    ],
    intro=dict(
        vocab=[("volume", "the space a solid takes up, in cubes (cm³)"), ("rectangular prism", "a box shape with 6 rectangle faces"),
               ("composite solid", "a solid made of 2 rectangular prisms")],
        svg=S_learn,
        rule="Split the solid into 2 rectangular prisms. Find the volume of each prism. Add the 2 volumes.",
        stem="Prism A is ___ cm³. Prism B is ___ cm³. The total volume is ___ cm³.",
    ),
    ido=[
        dict(prompt="Count the cubes in A. Count the cubes in B. Find the total.",
             svg=with_sum(cubes([(0, 0, 0, 3, 2, 2, "A"), (3, 0, 0, 5, 2, 1, "B")], s=34), "cubes"),
             work="", a="A: 12 cubes · B: 4 cubes · Total: 16 cubes"),
        dict(prompt="Find the volume of the solid.", svg=with_sum(S_i2, "cm³"), work="",
             a="A: 3 × 4 × 5 = 60 cm³ · B: 4 × 4 × 2 = 32 cm³ · Total: 60 + 32 = 92 cm³"),
    ],
    wedo=[
        dict(prompt="Count the cubes in A. Count the cubes in B. Find the total.",
             svg=with_sum(cubes([(0, 0, 0, 2, 2, 3, "A"), (2, 0, 0, 5, 2, 1, "B")], s=34), "cubes"),
             work="", a="A: 12 cubes · B: 6 cubes · Total: 18 cubes"),
        dict(prompt="Find the volume of the solid.", svg=with_sum(S_w2, "cm³"), work="",
             a="A: 2 × 3 × 4 = 24 cm³ · B: 5 × 3 × 2 = 30 cm³ · Total: 54 cm³"),
        dict(prompt="Find the volume of the solid.", svg=with_sum(S_w3, "cm³"), work="",
             a="A: 5 × 3 × 2 = 30 cm³ · B: 2 × 3 × 2 = 12 cm³ · Total: 42 cm³"),
        dict(prompt="The school stage is 2 blocks. Find the total volume.", svg=with_sum(S_w4, "m³"), work="",
             a="A: 6 × 3 × 1 = 18 m³ · B: 3 × 3 × 1 = 9 m³ · Total: 27 m³"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes in A and B. Find the total.",
             svg=with_sum(cubes([(0, 0, 0, 2, 2, 2, "A"), (2, 0, 0, 4, 2, 1, "B")], s=34), "cubes"),
             work="", a="A: 8 cubes · B: 4 cubes · Total: 12 cubes"),
        dict(stars=1, prompt="Find the volume of the solid.", svg=with_sum(S_y2, "cm³"), work="",
             a="A: 2 × 2 × 3 = 12 cm³ · B: 3 × 2 × 1 = 6 cm³ · Total: 18 cm³"),
        dict(stars=1, prompt="Find the volume of the solid.", svg=with_sum(S_y3, "cm³"), work="",
             a="A: 4 × 2 × 1 = 8 cm³ · B: 2 × 2 × 2 = 8 cm³ · Total: 16 cm³"),
        dict(stars=2, prompt="Split the solid into 2 prisms. Find the volume.", svg=with_sum(S_y4, "cm³"), work="",
             a="A: 3 × 5 × 4 = 60 cm³ · B: 4 × 5 × 2 = 40 cm³ · Total: 100 cm³"),
        dict(stars=2, prompt="Split the solid into 2 prisms. Find the volume.", svg=with_sum(S_y5, "m³"), work="",
             a="A: 5 × 4 × 2 = 40 m³ · B: 5 × 2 × 3 = 30 m³ · Total: 70 m³"),
        dict(stars=2, prompt="Prism A is 4 cm by 3 cm by 2 cm. Prism B is 5 cm by 2 cm by 2 cm. Find the total volume.",
             work=frame(f'A = {BOX} cm³') + frame(f'B = {BOX} cm³') + frame(f'Total = {BOX} cm³'), a="A: 4 × 3 × 2 = 24 cm³ · B: 5 × 2 × 2 = 20 cm³ · Total: 44 cm³"),
        dict(stars=3, prompt="The whole solid is 5 cm tall. Find the volume.", svg=with_sum(_missing(), "cm³"), work="",
             a="Bottom prism: 4 × 3 × 2 = 24 cm³ · Top prism: height 5 − 2 = 3 cm, 2 × 3 × 3 = 18 cm³ · Total: 42 cm³"),
        dict(stars=3, prompt="Omar says the volume is 7 × 3 × 5 = 105 cm³. Omar is wrong. Find the correct volume.", svg=with_sum(S_y8), work="",
             a="78 cm³ (A: 4 × 3 × 5 = 60, B: 3 × 3 × 2 = 18, 60 + 18 = 78). Omar used one big prism 7 cm long and 5 cm tall."),
    ],
    exit=[
        dict(wide=True, prompt="Find the volume of the solid.", svg=with_col(S_e1, "cm³"), work="",
             a="A: 3 × 2 × 4 = 24 cm³ · B: 2 × 2 × 2 = 8 cm³ · Total: 32 cm³"),
        dict(wide=True, prompt="Split the solid into 2 prisms. Find the volume.", svg=with_col(S_e2, "cm³"), work="",
             a="A: 5 × 3 × 2 = 30 cm³ · B: 3 × 3 × 2 = 18 cm³ · Total: 48 cm³"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.MD.C.5, 5.MD.C.5.C"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A composite solid is 2 rectangular prisms put together: “Split it, find each volume, then add.”</p>
<div class="dnm"><b>Do not miss:</b> volume is additive. The 2 prisms do not overlap, so the total is A + B. Each prism uses its own length, width and height.</div>
<h4>Key model</h4><p>The solid in 2 colors: prism A blue, prism B yellow, each labelled with its own 3 lengths. Then the same solid in gray, where students find the split.</p>
<h4>Avoid</h4><p>Multiplying the 3 longest lengths of the whole solid (one big prism). Using a length of A for B.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply, fractions, decimals, order of operations.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count unit cubes: 12 cubes.</li><li>Volume of one prism: 4 × 3 × 2 = 24 cm³.</li><li>Multiply 3 numbers: 5 × 2 × 6 = 60.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find the volume of one prism, build it with cubes first: “cubes in 1 layer × layers”.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>volume</b> = the space a solid takes up, in cubes (cm³)</li><li><b>rectangular prism</b> = a box shape with 6 rectangle faces</li><li><b>composite solid</b> = a solid made of 2 rectangular prisms</li></ul>
<h4>Teacher words</h4><ul><li>“Where can we split it?”</li><li>“What are the length, width and height of prism A?”</li><li>“Add the 2 volumes.”</li></ul>
<h4>Routine</h4><p>Split, label A and B, find A, find B, add. Say the stem: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cubes in 2 colors: count A, count B, add.</li><li>Labelled solid side by side: A = l × w × h, B = l × w × h, add.</li></ol>
<h4>Watch for</h4><ul><li><b>One big prism:</b> “Is the solid a full box? No. Split it first.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds prism A, partner B finds prism B, then they add together. Stem: “Prism A is ___ cm³. Prism B is ___ cm³. The total volume is ___ cm³.”</p>
<h4>Watch for</h4><ul><li><b>Mixing lengths:</b> “Use the blue numbers for A and the yellow numbers for B.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. ★★ solids are gray: students draw the split line first.</p>
<h4>Skip if overloaded</h4><p>Protect: split, find each volume, add. Leave the ★★★ problems (missing height, find the mistake) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>24 + 8 = 32 cm³. Shows: finds each prism and adds.</li><li>30 + 18 = 48 cm³. Shows: finds the split in a gray solid.</li></ul>
<h4>Show call</h4><p>Show a solid: A 2 cm × 2 cm × 5 cm, B 4 cm × 2 cm × 1 cm. “Where do you split it? What is the total?” (20 + 8 = 28 cm³.)</p>""",
    "Sheet": sheet_guide("“Prism A is ___ cm³. Prism B is ___ cm³. The total volume is ___ cm³.”",
                         "Linking cubes (about 30 per pair), a times table square, and colored pencils to mark the split."),
}
L["warm_guide"] = warm_guide(["multiply", "fractions", "decimals", "order of operations"],
                             "Allow a times table square for boxes 1 and 2. Box 3: “2.5 is 2 and 5 tenths: 4 × 2, then 4 × 0.5.”")
L["learn_guide"] = _gd(
    intro="In this lesson we will find the volume of a solid made of 2 rectangular prisms.",
    point="Volume is additive: split the solid into 2 prisms, find each volume, add.",
    ell="Pre-teach volume, rectangular prism, composite solid. Point to A (blue) and B (yellow). Frame: “Prism A is ___ cm³.”",
    student="“Split it, find each volume, then add.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.MD.5.a, count unit cubes): build A and B with linking cubes in 2 colors, count each, then push them together and count all.",
    watch="Students who multiply the outside lengths of the whole solid. Response: “Is it one full box? Split it first.”")

finish(L, {
    "prereq": [
        dict(intro="We count the cubes in a rectangular prism.", point="Count cubes in 1 layer, then count the layers.",
             steps=["Count the cubes on top: 6.", "Count the layers: 2.", "6 × 2 = 12 cubes."],
             ell="Frame: “1 layer has ___ cubes. There are ___ layers.”", tier2="Build it with 12 linking cubes.",
             watch="Counting only the faces you see (about 10). Response: “Some cubes are hidden. Count 1 layer, then the layers.”",
             tools=[V(3, 2, 2, "Volume: 3 by 2 by 2", "cubes")],
             stuck="Gate: if counting fails, build the prism with real cubes before the lesson."),
        dict(intro="We find the volume of one rectangular prism.", point="Length × width counts the cubes in 1 layer; × height counts the layers.",
             steps=["Read the 3 lengths: 4, 3, 2.", "4 × 3 = 12.", "12 × 2 = 24 cm³."],
             ell="Point to each label. Frame: “___ × ___ × ___ = ___ cm³.”", tier2="Give the formula card: length × width × height.",
             watch="Adding the lengths (4 + 3 + 2 = 9). Response: “Volume counts cubes. Multiply.”", tools=[V(4, 3, 2, "Volume: 4 by 3 by 2")]),
        dict(intro="We multiply 3 numbers.", point="Multiply 2 numbers, then the third; the order does not change the product.",
             steps=["5 × 2 = 10.", "10 × 6 = 60."], ell="Frame: “First ___. Then ___.”",
             tier2="Allow a times table square.", watch="Writing 5 × 2 × 6 = 13 (adding). Response: “Look at the sign: ×.”",
             tools=[{"k": "multchart"}]),
    ],
    "ido": [
        dict(intro="We count the cubes in 2 parts, then add.", point="A and B do not overlap, so the total volume is A + B.",
             steps=["Count the blue cubes in A: 12.", "Count the yellow cubes in B: 4.", "Add: 12 + 4 = 16 cubes."],
             say="“Count A. Count B. Add.”", student="“Prism A is 12 cubes. Prism B is 4 cubes. The total is 16 cubes.”",
             ell="Point to blue A and yellow B. Frame: “Prism A is ___ cubes.”",
             tier2="Build A and B in 2 colors of linking cubes. Count each, then join them.",
             watch="Counting only the cubes you can see. Response: “A has 2 layers of 6. Count 1 layer, then the layers.”",
             tools=[V(3, 2, 2, "Prism A: 3 by 2 by 2", "cubes"), V(2, 2, 1, "Prism B: 2 by 2 by 1", "cubes")]),
        dict(intro="We find the volume of 2 prisms side by side.", point="Each prism has its own length, width and height.",
             steps=["Prism A: 3 × 4 × 5 = 60 cm³.", "Prism B: 4 × 4 × 2 = 32 cm³.", "Add: 60 + 32 = 92 cm³."],
             say="“Blue numbers for A. Yellow numbers for B.”", student="“The total volume is 92 cm³.”",
             ell="Trace prism A with a finger as you say its 3 lengths. Frame: “Prism A is ___ cm³.”",
             tier2="Cover prism B with a hand. Find A only. Then cover A.",
             watch="7 × 4 × 5 = 140 (one big prism). Response: “Is the yellow part 5 cm tall? No. Split it.”",
             tools=[V(3, 4, 5, "Prism A: 3 by 4 by 5"), V(4, 4, 2, "Prism B: 4 by 4 by 2")]),
    ],
    "wedo": [
        dict(intro="We count the cubes in A and in B, then add.", point="Total = A + B.",
             steps=["Count A: 4 cubes in 1 layer, 3 layers: 12.", "Count B: 6 cubes.", "Add: 12 + 6 = 18 cubes."],
             ell="Partners: A says “Prism A is ___ cubes”, B says “Prism B is ___ cubes”.", tier2="Linking cubes in 2 colors.",
             watch="Counting A as 6 (only the front). Response: “A is 2 cubes deep. Count the layers.”",
             tools=[V(2, 2, 3, "Prism A: 2 by 2 by 3", "cubes"), V(3, 2, 1, "Prism B: 3 by 2 by 1", "cubes")]),
        dict(intro="We find the volume of 2 prisms side by side.", point="Each prism has its own length, width and height; the parts do not overlap, so add.",
             steps=["Prism A: 2 × 3 × 4 = 24 cm³.", "Prism B: 5 × 3 × 2 = 30 cm³.", "Add: 24 + 30 = 54 cm³."],
             ell="Frame: “Prism A is ___ cm³. Prism B is ___ cm³.”", tier2="Cover B with a hand while you find A.",
             watch="Using 4 cm (A's height) for B. Response: “Use the yellow numbers for B.”",
             tools=[V(2, 3, 4, "Prism A: 2 by 3 by 4"), V(5, 3, 2, "Prism B: 5 by 3 by 2")]),
        dict(intro="We find the volume when prism B is on top of prism A.", point="Split across: A is the bottom prism; B is on top.",
             steps=["Prism A: 5 × 3 × 2 = 30 cm³.", "Prism B: 2 × 3 × 2 = 12 cm³.", "Add: 30 + 12 = 42 cm³."],
             ell="Point to “on top” and “bottom”. Frame: “The total volume is ___ cm³.”", tier2="Stack 2 boxes; lift the top one off.",
             watch="5 × 3 × 4 = 60 (one big prism). Response: “Is B 5 cm long? No, B is 2 cm long.”",
             tools=[V(5, 3, 2, "Prism A: 5 by 3 by 2"), V(2, 3, 2, "Prism B: 2 by 3 by 2")]),
        dict(intro="We find the volume of the school stage.", point="Same steps, in m³.",
             steps=["Prism A: 6 × 3 × 1 = 18 m³.", "Prism B: 3 × 3 × 1 = 9 m³.", "Add: 18 + 9 = 27 m³."],
             ell="Pre-teach “stage” and “block”. Point to m³: “cubic meters”.", tier2="Draw the split line with a colored pencil first.",
             watch="Writing cm³. Response: “The lengths are in meters, so the volume is in m³.”",
             tools=[V(6, 3, 1, "Prism A: 6 by 3 by 1", "m³"), V(3, 3, 1, "Prism B: 3 by 3 by 1", "m³")]),
    ],
    "youdo": [
        dict(intro="Count the cubes in A and B. Find the total.", point="★ count each part, then add: 8 + 4 = 12.",
             steps=["1. Count A: 4 cubes in 1 layer, 2 layers.", "2. Count B: 4 cubes.", "3. Add A and B."],
             tell="“Some cubes are hidden. Count 1 layer, then the layers.”", ell="Frame: “Prism A is ___ cubes.”",
             tier2="Linking cubes in 2 colors.", watch="Writing 10 (only the cubes you see). Response: “How many layers does A have?”",
             tools=[V(2, 2, 2, "Prism A: 2 by 2 by 2", "cubes"), V(2, 2, 1, "Prism B: 2 by 2 by 1", "cubes")]),
        dict(intro="Find the volume of the solid.", point="★ Each prism: 1 layer × the layers. Then add A and B.",
             steps=["1. Find prism A: length × width × height.", "2. Find prism B.", "3. Add the 2 volumes."],
             tell="“Use the blue numbers for A and the yellow numbers for B.”", ell="Frame: “Prism B is ___ cm³.”",
             tier2="Cover B with a hand while you find A.", watch="Using 3 cm for B's height. Response: “B is 1 cm tall.”",
             tools=[V(2, 2, 3, "Prism A: 2 by 2 by 3"), V(3, 2, 1, "Prism B: 3 by 2 by 1")]),
        dict(intro="Find the volume of the solid.", point="★ Each prism: 1 layer × the layers. Then add A and B.",
             steps=["1. Find prism A at the bottom.", "2. Find prism B on top.", "3. Add the 2 volumes."],
             tell="“B is on top. It has its own height.”", ell="Point to “on top”. Frame: “The total volume is ___ cm³.”",
             tier2="Stack 2 small boxes.", watch="4 × 2 × 3 = 24 (one big prism). Response: “Is the top as long as the bottom?”",
             tools=[V(4, 2, 1, "Prism A: 4 by 2 by 1"), V(2, 2, 2, "Prism B: 2 by 2 by 2")]),
        dict(intro="Split the gray solid into 2 prisms. Find the volume.", point="★★ Draw the split so each part is a box (prism); then find and add.",
             steps=["1. Draw a line to split the solid.", "2. Label A and B.", "3. Find each volume.", "4. Add."],
             tell="“Draw the split line first. Each prism keeps its own 3 lengths.”", ell="Frame: “I split it here. Prism A is ___ cm³.”",
             tier2="Give a copy where the split line is already drawn.", watch="3 × 5 × 4 + 4 × 5 × 4 (B too tall). Response: “How tall is B? 2 cm.”",
             tools=[V(3, 5, 4, "Prism A: 3 by 5 by 4"), V(4, 5, 2, "Prism B: 4 by 5 by 2")]),
        dict(intro="Split the gray solid into 2 prisms. Find the volume in m³.", point="★★ Split into 2 boxes that do not overlap; find each, then add.",
             steps=["1. Split it: bottom prism and top prism.", "2. Find each volume.", "3. Add. Write m³."],
             tell="“The top prism is narrower: 2 m wide, not 4 m.”", ell="Frame: “The bottom prism is ___ m³.”",
             tier2="Color the top prism yellow first.", watch="Using width 4 m for the top. Response: “Read the width on the top prism: 2 m.”",
             tools=[V(5, 4, 2, "Prism A: 5 by 4 by 2", "m³"), V(5, 2, 3, "Prism B: 5 by 2 by 3", "m³")]),
        dict(intro="Find the total volume of 2 prisms from the words.", point="★★ Sketch the 2 prisms; volume of each, then add.",
             steps=["1. Underline the 3 lengths of A.", "2. A: 4 × 3 × 2.", "3. B: 5 × 2 × 2.", "4. Add."],
             tell="“Each prism has 3 lengths. Multiply them. Then add.”", ell="Frame: “Prism A is 4 by 3 by 2, so ___ cm³.”",
             tier2="Let them sketch 2 boxes and label them.", watch="Multiplying all 6 numbers. Response: “Find A. Find B. Then add.”",
             tools=[V(4, 3, 2, "Prism A: 4 by 3 by 2"), V(5, 2, 2, "Prism B: 5 by 2 by 2")]),
        dict(intro="Find the volume when one length is missing.", point="★★★ top height = 5 − 2 = 3 cm; 24 + 18 = 42 cm³.",
             steps=["1. Bottom prism: 4 × 3 × 2 = 24.", "2. Top height: 5 − 2 = 3 cm.", "3. Top prism: 2 × 3 × 3 = 18.", "4. Add: 42 cm³."],
             tell="“The red 5 cm is the whole height. Find the top prism's height first.”", ell="Frame: “The top prism is ___ cm tall.”",
             tier2="Give a strip 5 cm long marked at 2 cm.", watch="Using 5 cm for the top prism. Response: “5 cm is the whole solid. Take away the bottom.”",
             tools=[V(4, 3, 2, "Bottom prism: 4 by 3 by 2"), V(2, 3, 3, "Top prism: 2 by 3 by 3")]),
        dict(intro="Find Omar's mistake. Find the correct volume.", point="★★★ The solid is not one full box: 7 × 3 × 5 counts empty space. Split it.",
             steps=["1. Is the solid one full box? No.", "2. Split it: A 4 × 3 × 5 = 60.", "3. B 3 × 3 × 2 = 18.", "4. Add: 78 cm³."],
             tell="“Omar's box is 5 cm tall all the way. Is the solid?”", ell="Frame: “Omar is wrong because ___.”",
             tier2="Forced choice: “One box or 2 prisms?”", watch="Agreeing with 105. Response: “Is the right part 5 cm tall?”",
             tools=[V(4, 3, 5, "Prism A: 4 by 3 by 5"), V(3, 3, 2, "Prism B: 3 by 3 by 2")],
             reveals="Knows the solid is not one prism, so the 3 outside lengths do not work."),
    ],
    "exit": [
        dict(intro="Find the volume of the solid.", point="Each prism: 1 layer × the layers; the parts do not overlap, so add.",
             ell="Read aloud. Frame: “Prism A is ___ cm³.”", tier2="Allow linking cubes.",
             watch="Using A's height for B. Response: “Use B's own numbers.”", reveals="Finds each prism and adds.",
             tools=[V(3, 2, 4, "Prism A: 3 by 2 by 4"), V(2, 2, 2, "Prism B: 2 by 2 by 2")]),
        dict(intro="Split the gray solid. Find the volume.", point="Split into 2 boxes that do not overlap; find each, then add.",
             ell="Point to the split line you expect.", tier2="Allow a colored pencil to mark the split.",
             watch="5 × 3 × 4 = 60. Response: “Is it one full box?”", reveals="Finds the split in a solid with no colors.",
             tools=[V(5, 3, 2, "Prism A: 5 by 3 by 2"), V(3, 3, 2, "Prism B: 3 by 3 by 2")]),
    ],
})
