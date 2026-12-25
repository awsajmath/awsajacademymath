"""Grade 4 · Compare volume.
Sources: WRM Y5 Summer Block 6 (Volume) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Volume = the space a shape takes up, counted in same-size cubes (1 cm³). Count
the cubes in each shape, then compare: more same-size cubes = greater volume. Taller is not always greater. Count a
rectangular prism layer by layer: cubes in 1 layer × the number of layers. Pictures are our own: solids built from unit cubes.
CCSS test types added (5.MD.C.3 / C.4): count unit cubes in a solid, a prism in cubic inches by layers, give lengths
for a given volume. Test formats practised: <, > or =, multiple choice, True / False with "Explain", multi-step
problems with their own working grid. Year build yb71."""
from lessons import lines as wlines
from defs._yb71 import (N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, cmp, csolid, raw_row,
                        cuboid)

S = 40
sh = lambda *b, s=S: csolid(*b, s=s)
PAIR = lambda a, b, **k: raw_row([a, b], gap=70, fs=40, **k)
VOL = lambda l, w, h: {"k": "volume", "l": l, "w": w, "h": h}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
CM3 = "cm³"

# shapes (x right, y back, z up); every cube visible unless a rectangular prism
L5 = sh((0, 0, 0, 3, 1, 1), (0, 0, 1, 1, 1, 3))                    # 5
L7 = sh((0, 0, 0, 4, 1, 1), (0, 0, 1, 1, 1, 3), (3, 0, 1, 4, 1, 2))  # 7
T6 = sh((0, 0, 0, 1, 1, 6))                                          # tall tower 6
F8 = sh((0, 0, 0, 4, 1, 2), s=S)                                     # flat wall 8
W6 = sh((0, 0, 0, 3, 1, 2))                                          # 6
S6 = sh((0, 0, 0, 4, 1, 1), (0, 0, 1, 2, 1, 2))                      # 6
A4 = sh((0, 0, 0, 2, 1, 2))                                          # 4
U6 = sh((0, 0, 0, 3, 1, 1), (0, 0, 1, 1, 1, 2), (2, 0, 1, 3, 1, 3))  # 6 (3 + 1 + 2)
Y9 = sh((0, 0, 0, 3, 1, 3))                                          # 9
T5 = sh((0, 0, 0, 1, 1, 5))                                          # 5
F6 = sh((0, 0, 0, 3, 1, 2))                                          # 6
Y7 = sh((0, 0, 0, 3, 1, 2), (0, 0, 2, 1, 1, 3))                      # 7

WARM4 = [
    calc("6 × 4 =", "24", "Multiplication facts", "fluency"),
    Wm(wq("Circle the greater number.") + choices(["−3", "−7"]), "−3", "Which is greater: −3 or −7?", "Negative numbers", "last week"),
    calc("438 + 275 =", "713", "Addition", "earlier grade"),
    Wm(wq("A rectangle is 6 cm long and 4 cm wide. Find the area.") + fr("Area = {B} cm²"), "24 cm²",
       "A rectangle is 6 cm long and 4 cm wide. Find the area.", "Area", "last term"),
]

L = dict(
    id="G4_Compare_volume", warm_h=30, check_h=46,
    tools=["volume", "cube", "compare", "multchart"],
    grade="Grade 4",
    title="Compare volume",
    ican="I can find and compare the volumes of shapes made of cubes.",
    ccss="5.MD.C.4",
    wrm="WRM Year 5 · Summer Block 6 · Step 2",
    prereq=[
        dict(q=wq("Count the cubes.", sh((0, 0, 0, 1, 1, 4)), "{B}"), a="4", slide="How many cubes in the tower?"),
        calc("4 × 3 =", "12", "Multiplication facts", "check"),
        dict(q=wq("Write &lt;, &gt; or =.") + cmp("8", "12"), a="<", slide="8 ___ 12"),
    ],
    intro=dict(
        vocab=[("volume", "the space a shape takes up"), ("cubic centimeter", "cm³: a cube 1 cm on each side"),
               ("compare", "find which is greater or less")],
        svg=PAIR(L5, L7),
        rule="Each cube is 1 cm³. Count the cubes in each shape. More cubes of the same size means a greater volume.",
        stem="The volume of A is ___ cm³. The volume of B is ___ cm³. ___ has the greater volume.",
    ),
    ido=[
        dict(wide=True, prompt="Each cube is 1 cm³. Find each volume.", svg=PAIR(L5, L7), work=frs(f"A = {{B}} {CM3}", f"B = {{B}} {CM3}"),
             a="A = 5 cm³; B = 7 cm³. B has the greater volume.", notes="Touch and count each cube once. 5 < 7, so B has the greater volume."),
        dict(wide=True, prompt="Amir says: “A is taller, so A has the greater volume.” Circle True or False.", svg=PAIR(T6, F8), work=TF,
             a="False. A is 6 cm³ and B is 8 cm³. B has the greater volume.", notes="Taller does not mean more cubes. Count: 6 and 8."),
        dict(wide=True, prompt="Find the volume. Count 1 layer. Then count the layers.", svg=cuboid(3, 2, 2, s=40),
             work=frs("1 layer = {B} cubes", f"Volume = {{B}} {CM3}"), a="6; 12 cm³",
             notes="The top layer is 3 by 2: 6 cubes. There are 2 layers: 6 × 2 = 12."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or = to compare the volumes.", svg=PAIR(W6, S6), work=fr("A {B} B"), a="=",
             notes="A has 6 cubes. B has 6 cubes. The shapes look different, but the volumes are equal."),
        dict(prompt="Write &lt;, &gt; or = to compare the volumes.", svg=PAIR(cuboid(4, 2, 1, s=36), cuboid(2, 2, 3, s=36)), work=fr("A {B} B"), a="<",
             notes="A: 1 layer of 8 = 8 cm³. B: 3 layers of 4 = 12 cm³. 8 < 12."),
        dict(wide=True, prompt="Circle the shape with the greatest volume.", svg=raw_row([A4, L7, U6], gap=60, fs=40), work=mc(["A", "B", "C"]),
             a="b) B (7 cm³; A is 4 cm³, C is 6 cm³)"),
        dict(wide=True, prompt="Joud has 8 big cubes. Badr has 12 small cubes. Joud says: “Badr's shape has the greater volume.” Circle True or False. Explain.",
             svg=PAIR(cuboid(2, 2, 2, s=56), cuboid(3, 2, 2, s=24)), work=TF + fr("because") + wlines(1),
             a="False. The cubes are not the same size, so we cannot compare by counting. Joud's cubes are bigger."),
    ],
    youdo=[
        dict(stars=1, prompt="Each cube is 1 cm³. Find the volume.", svg=U6, work=fr(f"{{B}} {CM3}"), a="6 cm³"),
        dict(stars=1, prompt="Write &lt;, &gt; or = to compare the volumes.", svg=PAIR(T5, F6), work=fr("A {B} B"), a="<"),
        dict(stars=1, prompt="Circle the shape with the greater volume.", svg=PAIR(Y7, Y9), work=choices(["A", "B"]), a="B (9 cm³; A is 7 cm³)"),
        dict(stars=2, wide=True, prompt="Find the volume. Count 1 layer. Then count the layers.", svg=cuboid(4, 2, 2, s=36),
             work=frs("1 layer = {B} cubes", f"Volume = {{B}} {CM3}"), a="8; 16 cm³"),
        dict(stars=2, wide=True, prompt="Each cube is 1 cubic inch. Find the volume.", svg=cuboid(4, 3, 2, s=34),
             work=fr("Volume = {B} cubic inches"), a="24 cubic inches (12 in a layer, 2 layers)"),
        dict(stars=2, prompt="Write &lt;, &gt; or = to compare the volumes.", svg=PAIR(cuboid(3, 2, 2, s=34), cuboid(2, 2, 2, s=34)), work=fr("A {B} B"),
             a=">"),
        dict(stars=3, wide=True, prompt="A is 18 cm³. B is 12 cm³. Tariq's shape is greater than B and less than A. Write a volume it could be.",
             svg=PAIR(cuboid(3, 3, 2, s=30), cuboid(3, 2, 2, s=30)), work=fr(f"Tariq's shape could be {{B}} {CM3}."), a="13, 14, 15, 16 or 17 cm³"),
        dict(stars=3, prompt="A box has a volume of 24 cm³. Write 3 lengths in cm for the box.", work=fr("{B} × {B} × {B} = 24"),
             a="for example 4 × 3 × 2, 6 × 2 × 2, 2 × 3 × 4 or 24 × 1 × 1", multistep=True),
    ],
    exit=[
        dict(prompt="Write &lt;, &gt; or = to compare the volumes.", svg=PAIR(L5, W6), work=fr("A {B} B"), a="< (5 cm³ and 6 cm³)"),
        dict(prompt="4 cubes in each layer. 3 layers. Find the volume.", svg=cuboid(2, 2, 3, s=34), work=fr(f"{{B}} {CM3}"), a="12 cm³"),
    ],
)
L["student_intro"] = "In this lesson we will find the volume of shapes made of cubes. Then we compare the volumes."

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 6 · Step 2 · Compare volume"
L["guide_url"] = "https://drive.google.com/file/d/1d3FRrKZso0fLnYE7BzaBhDBVZAPIO-Ig/view"
L["guide"] = guide(
    one="We compare volumes by counting same-size cubes: “The volume of A is 5 cm³ and the volume of B is 7 cm³. B has the greater volume.”",
    dnm="Taller is not always greater: count the cubes. The cubes must be the same size to compare by counting.",
    model="Solids built from interlocking cubes (1 cm³ each), then cuboids counted layer by layer: cubes in 1 layer × the number of layers.",
    avoid="Judging by height or by how big a shape looks. Comparing shapes made of different-size cubes by counting.",
    strands=["multiplication facts (fluency)", "negative numbers (last week)", "addition (earlier grade)", "area (last term)"],
    checks=["A tower of 4 cubes.", "4 × 3 = 12.", "8 < 12."],
    gate="if students count a cube twice or miss one, stop: build the shape with real cubes and take each cube off as it is counted.",
    vocab=[("volume", "the space a shape takes up"), ("cubic centimeter", "cm³: a cube 1 cm on each side"), ("compare", "find which is greater or less")],
    words=["“What is volume?”", "“How many cubes? Touch each one once.”", "“Are the cubes the same size? Why does it matter?”",
           "“How many cubes in 1 layer? How many layers?”"],
    routine="Touch and count each cube once. Write the volume in cm³. Compare the 2 numbers. Say the stem.",
    route=["Build 2 shapes with real cubes: which has more?", "Count pictures of shapes: 1 cube = 1 cm³.", "Taller is not always greater: count.",
           "Same number of cubes, different shape: equal volume.", "Rectangular prisms: 1 layer × the number of layers.", "Different-size cubes: we cannot compare by counting."],
    ido_watch=["<b>Says the tall tower is greater:</b> “Count the cubes. 6 or 8?”", "<b>Counts only the cubes on top:</b> “How many layers are there?”"],
    talk="Partner A counts shape A. Partner B counts shape B. Together: say the stem and write <, > or =.",
    wedo_watch=["<b>Writes < for 2 shapes of 6:</b> “Count again. Same number of cubes?”", "<b>Agrees with Joud:</b> “Are the cubes the same size?”"],
    stuck="Build the shape with interlocking cubes. Take each cube off as it is counted, then put it back.",
    indep="Check every student's first ★ problem within 2 minutes. Interlocking cubes on every table. Read each problem aloud.",
    skip="Protect: count the cubes, write the volume, compare. Leave Tariq's shape (★★★ 7) and the box lengths (★★★ 8) until counting is secure.",
    exits=["5 cm³ < 6 cm³.", "4 cubes in each layer, 3 layers: 12 cm³."],
    show="Show a tall shape of 8 cubes and a flat shape of 9 cubes. “Which has the greater volume? Prove it by counting.”",
    stems="“The volume of A is ___ cm³.” “___ has the greater volume.” “There are ___ cubes in 1 layer and ___ layers.”",
    support="Interlocking cubes, isometric pictures of each shape, a multiplication chart.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from −10 to 0 for box 2, base-10 blocks for box 3 and squared paper for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, cubic centimeter and compare.",
                      point="Volume is the space a shape takes up. Each cube is 1 cm³, so the number of cubes is the volume. B has 7 cubes and A has 5, so B has the greater volume.",
                      ell="Hold up 1 cube: “1 cubic centimeter.” Students echo. Point to each shape: “The volume of A is 5 cm³.”",
                      student="“The volume of A is 5 cm³. B has the greater volume.” Choral, partner, alone.",
                      tier2="Build A and B with real cubes. Count each cube as you take it off.",
                      watch="Students who choose the shape that looks bigger. Response: “Count. Which has more cubes?”")

attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "Touch each cube once from the bottom: 4.", ["Start at the bottom.", "Count up.", "Write 4."], "Frame: “There are 4 cubes.”",
          "Build the tower with real cubes.", "Writing 3. Response: “Touch each cube once.”", tools=[{"k": "cube", "n": 4}]),
        N("In this problem we multiply.", "4 × 3 is 3 groups of 4: 12. We use it to count layers.", ["Count in 4s: 4, 8, 12."], "Frame: “3 groups of 4 is 12.”",
          "Multiplication chart: the 4 column.", "Writing 7 (4 + 3). Response: “× means groups of.”", tools=[{"k": "multchart", "col": 4}]),
        N("In this problem we compare 2 numbers.", "8 is less than 12, so 8 < 12.", ["Say “8 is less than 12.”", "Write <."], "Say the words first, then the sign.",
          "The open side faces the greater number.", "Writing >. Response: “Read it aloud.”", tools=[CMP(8, 12)]),
    ],
    "ido": [
        N("In this problem we find 2 volumes.", "Each cube is 1 cm³, so the number of cubes is the volume. A is 5 cm³, B is 7 cm³: B is greater.",
          ["Touch and count A: 5.", "Touch and count B: 7.", "5 < 7: B is greater."], "Frame: “The volume of A is 5 cm³.”",
          "Build A and B with cubes.", "Missing a cube in the corner. Response: “Touch each cube once.”", say="“What is volume?”", tools=[{"k": "cube", "n": 7}]),
        N("In this problem we check Amir.", "A is taller but has only 6 cubes. B has 8 cubes. More cubes, greater volume: Amir is wrong.",
          ["Count A: 6.", "Count B: 8.", "Circle False."], "Frame: “Taller does not mean greater.”", "Build both with cubes, then lay A down flat.",
          "Circling True. Response: “Count. Which has more cubes?”", tools=[CMP(6, 8)]),
        N("In this problem we count by layers.", "The top layer is 3 by 2: 6 cubes. Every layer is the same, and there are 2 layers: 6 × 2 = 12 cm³.",
          ["Count 1 layer: 6.", "Count the layers: 2.", "6 × 2 = 12."], "Frame: “6 cubes in 1 layer, 2 layers.”",
          "Build 1 layer with cubes, then put a 2nd layer on.", "Writing 6 (only the top). Response: “How many layers?”", tools=[VOL(3, 2, 2)]),
    ],
    "wedo": [
        N("In this problem we compare 2 shapes.", "A has 6 cubes and B has 6 cubes. Different shapes, the same volume: =.",
          ["Count A: 6.", "Count B: 6.", "Write =."], "Frame: “The volumes are equal.”", "Build A, then move the cubes to make B.",
          "Writing < (B looks longer). Response: “Count. Same number of cubes?”", tools=[CMP(6, 6)]),
        N("In this problem we compare 2 cuboids.", "A: 1 layer of 8 is 8 cm³. B: 3 layers of 4 is 12 cm³. 8 < 12.", ["A: 8 in 1 layer.", "B: 4 × 3 = 12.", "Write <."],
          "Frame: “A is 8 cm³. B is 12 cm³.”", "Build B layer by layer.", "Writing > (A is longer). Response: “Count the layers.”", tools=[VOL(2, 2, 3)]),
        N("In this problem we find the greatest.", "A is 4 cm³, B is 7 cm³, C is 6 cm³. 7 is the greatest, so B.", ["Count each shape.", "Write the 3 volumes.", "Circle b)."],
          "Frame: “B has the greatest volume.”", "Write each volume under its shape first.", "Circling C. Response: “Count again: 6 or 7?”", tools=[{"k": "cube", "n": 7}]),
        N("In this problem we check Joud.", "Joud's cubes are bigger than Badr's. Counting only works when the cubes are the same size.",
          ["Look at the cube sizes.", "Not the same size.", "Circle False."], "Frame: “The cubes are not the same size.”",
          "Show a big cube and a small cube side by side.", "Circling True (12 > 8). Response: “Are the cubes the same size?”", tools=[VOL(2, 2, 2), VOL(3, 2, 2)]),
    ],
    "youdo": [
        N("In this problem we find a volume.", "Count every cube once: 3 on the bottom, 1 and 2 on top: 6 cm³.", ["Count the bottom row.", "Count the top.", "Add: 6."],
          "Frame: “The volume is 6 cm³.”", "Build it with cubes.", "Writing 5 (missed a cube). Response: “Touch each cube once.”",
          tell="“Touch each cube once.”", tools=[{"k": "cube", "n": 6}]),
        N("In this problem we compare a tall and a flat shape.", "A is 5 cm³, B is 6 cm³. A is taller but B is greater: <.", ["Count A: 5.", "Count B: 6.", "Write <."],
          "Frame: “5 is less than 6.”", "Build both with cubes.", "Writing > (A is taller). Response: “Count, do not look at height.”",
          tell="“Taller is not always greater.”", tools=[CMP(5, 6)]),
        N("In this problem we circle the greater volume.", "A is 7 cm³, B is 9 cm³, so B is greater.", ["Count A: 7.", "Count B: 9.", "Circle B."],
          "Frame: “B has the greater volume.”", "Write each volume under the shape.", "Circling A. Response: “Count both again.”",
          tell="“Write each volume first.”", tools=[CMP(7, 9)]),
        N("In this problem we count by layers.", "1 layer is 4 by 2: 8 cubes. 2 layers: 8 × 2 = 16 cm³.", ["Count 1 layer: 8.", "Count the layers: 2.", "8 × 2 = 16."],
          "Frame: “8 cubes in 1 layer, 2 layers.”", "Build 1 layer with cubes.", "Writing 8. Response: “How many layers?”",
          tell="“Count 1 layer, then the layers.”", tools=[VOL(4, 2, 2)]),
        N("In this problem we find a volume in cubic inches.", "Each cube is 1 cubic inch. 1 layer is 4 by 3: 12 cubes. 2 layers: 24 cubic inches.",
          ["1 layer: 4 × 3 = 12.", "2 layers.", "12 × 2 = 24."], "Frame: “12 in 1 layer, 2 layers: 24 cubic inches.”",
          "Build 1 layer of 12, then add a 2nd.", "Writing 16 (only the cubes you can see). Response: “Some cubes are hidden. Count by layers.”",
          tell="“Some cubes are hidden. Count by layers.”", tools=[VOL(4, 3, 2)]),
        N("In this problem we compare 2 cuboids.", "A: 6 in a layer, 2 layers: 12 cm³. B: 4 in a layer, 2 layers: 8 cm³. 12 > 8.",
          ["A: 6 × 2 = 12.", "B: 4 × 2 = 8.", "Write >."], "Frame: “A is 12 cm³. B is 8 cm³.”", "Build both by layers.",
          "Writing <. Response: “Which volume is greater?”", tell="“Find both volumes first.”", tools=[CMP(12, 8)]),
        N("In this problem we find a volume between 2 volumes.", "Tariq's volume is more than 12 and less than 18: 13, 14, 15, 16 or 17 cm³.",
          ["B is 12. A is 18.", "Find a number between.", "Write it with cm³."], "Frame: “Tariq's shape could be 15 cm³.”",
          "Number line from 12 to 18.", "Writing 12 or 18. Response: “Greater than 12 and less than 18.”", tell="“Many answers are right.”",
          reveals="Reasons about volume between 2 values."),
        N("In this problem we find lengths for a volume.", "Length × width × height = 24. 4 × 3 × 2 = 24, so 4 cm, 3 cm and 2 cm works.",
          ["Think: which 3 numbers multiply to 24?", "Try 4 × 3 = 12, then × 2 = 24.", "Write the 3 lengths."], "Frame: “4 × 3 × 2 = 24.”",
          "Build 24 cubes into a rectangular prism.", "Writing 3 numbers that add to 24. Response: “Volume is length × width × height.”",
          tell="“Multiply the 3 lengths. Check you get 24.”", reveals="Works back from a volume.", tools=[{"k": "volume", "l": 4, "w": 3, "h": 2}]),
    ],
    "exit": [
        N("In this problem we compare 2 shapes.", "The cubes are the same size, so more cubes means more space: A is 5 cm³, B is 6 cm³, 5 < 6.", ["Count both.", "Write <."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing >. Note it.", reveals="Compares by counting.", tools=[CMP(5, 6)]),
        N("In this problem we count by layers.", "Every layer has the same 4 cubes, so 3 layers is 3 groups of 4: 4 × 3 = 12 cm³.", ["4 in a layer.", "3 layers: 12."], "Read the question aloud.", "Read aloud.",
          "Writing 7 (4 + 3). Note it.", reveals="Counts a cuboid by layers.", tools=[VOL(2, 2, 3)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd0(support=s)


def _two(a, b):
    return _S([f"Build shape A ({a} cubes) and shape B ({b} cubes) with interlocking cubes.", "Take each cube off as you count it.", "Put the 2 piles side by side: the bigger pile is the greater volume."],
              ["Write a number on each cube in the picture: 1, 2, 3 ...", "Write each volume under its shape."], "“Same-size cubes: more cubes, more space.”", [{"k": "cube", "n": max(a, b)}, CMP(a, b)])


def _lay(l, w, h, unit="cm³"):
    return _S([f"Build 1 layer: {l} by {w} cubes ({l * w} cubes).", f"Build {h} layers the same.", f"Count in {l * w}s: {', '.join(str(l * w * i) for i in range(1, h + 1))}."],
              ["Draw the top layer as a grid. Write the number of cubes.", f"Write × {h} for the layers."], f"“{l * w} cubes in each layer, {h} layers: {l * w} × {h} = {l * w * h} {unit}.”", [VOL(l, w, h)])


_add_support(L, {
    "prereq": [
        _S(["Build a tower of 4 cubes.", "Take the cubes off one at a time: 1, 2, 3, 4."], ["Number each cube in the picture from the bottom."], "“Touch each cube once.”", [{"k": "cube", "n": 4}]),
        _S(["Make 3 rows of 4 cubes.", "Count in 4s: 4, 8, 12."], ["Draw a 3 by 4 array."], "“3 groups of 4 is 12.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        _S(["Build towers of 8 and 12 cubes.", "Stand them side by side: 8 is shorter."], ["Mark 8 and 12 on a 0 to 15 number line."], "“8 is less than 12.”", [CMP(8, 12)]),
    ],
    "ido": [_two(5, 7), _two(6, 8), _lay(3, 2, 2)],
    "wedo": [_two(6, 6), _S(["Build A: 1 layer of 4 by 2 (8 cubes).", "Build B: 3 layers of 2 by 2 (4 cubes each).", "Count both: 8 and 12."],
                            ["Draw each top layer as a grid. Multiply by the layers."], "“A is 8 cm³, B is 12 cm³.”", [VOL(4, 2, 1), VOL(2, 2, 3)]),
             _S(["Build A (4 cubes), B (7 cubes), C (6 cubes).", "Line up the 3 piles of cubes."], ["Write the volume under each shape."], "“The biggest pile has the greatest volume.”", [{"k": "cube", "n": 7}]),
             _S(["Show 1 big cube next to 1 small cube.", "Put small cubes inside a big cube: several fit.", "So we cannot compare by counting different cubes."],
                ["Draw a big cube and a small cube side by side."], "“Counting works only when the cubes are the same size.”", [VOL(2, 2, 2), VOL(3, 2, 2)])],
    "youdo": [_S(["Build the shape with 6 interlocking cubes.", "Take each cube off as you count it."], ["Number each cube in the picture: 3 on the bottom, then 1 and 2 on top."],
                 "“6 cubes of 1 cm³ is 6 cm³.”", [{"k": "cube", "n": 6}]), _two(5, 6), _two(7, 9), _lay(4, 2, 2), _lay(4, 3, 2, "cubic inches"),
              _S(["Build A: 2 layers of 3 by 2. Build B: 2 layers of 2 by 2.", "Count: 12 and 8."], ["Draw each top layer and multiply by 2."], "“12 is greater than 8.”", [VOL(3, 2, 2), VOL(2, 2, 2)]),
              _S(["Build A (18 cubes) and B (12 cubes).", "Build Tariq's shape: start with B and add cubes one at a time.", "Stop before you reach 18."],
                 ["Draw a number line 12 to 18. Mark the numbers between."], "“Greater than 12 and less than 18.”", [{"k": "numberline", "from": 12, "to": 18, "step": 1, "labels": "all"}]),
              _S(["Take 24 cubes.", "Make a layer of 4 by 3 (12 cubes).", "Put a 2nd layer on: 4 × 3 × 2 = 24."], ["Sketch the cuboid. Label the 3 lengths."], "“Length × width × height = 24.”", [VOL(4, 3, 2)])],
    "exit": [_two(5, 6), _lay(2, 2, 3)],
})
# the sheet packs the full-width compare first: make it check A so the letters run A, B, C on the page
L["prereq"] = [L["prereq"][2], L["prereq"][0], L["prereq"][1]]

L["warm4_guides"] = [
    _gd0(intro="We find 6 × 4.", steps=["Count in 4s 6 times.", "4, 8, 12, 16, 20, 24."], point="6 × 4 is 6 groups of 4.", ell="Frame: “6 groups of 4 is ___.”",
         tier2="Multiplication chart: read down the 4 column.", watch="Writing 10. Response: “× means groups of.”", tools=[{"k": "multchart", "col": 4, "hit": [6, 4]}],
         support=_S(["Make 6 rows of 4 counters.", "Count in 4s."], ["Draw a 6 by 4 array."], "“6 groups of 4 is 24.”", [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}])),
    _gd0(intro="We compare −3 and −7.", steps=["Find both on the number line.", "−3 is further right.", "Circle −3."], point="Further right on the number line is greater, also below 0.",
         ell="Frame: “−3 is greater because it is further right.”", tier2="Number line −10 to 0.", watch="Circling −7. Response: “Which is closer to 0?”",
         tools=[{"k": "numberline", "from": -10, "to": 0, "marks": [-3, -7]}],
         support=_S(["Make a floor line −10 to 0.", "Stand on −3 and −7. Who is further right?"], ["Draw the line. Mark both."], "“−3 is further right, so it is greater.”", [{"k": "compare", "a": -3, "b": -7}])),
    _gd0(intro="We add 438 and 275.", steps=["Ones: 8 + 5 = 13. Write 3, exchange 1 ten.", "Tens: 3 + 7 + 1 = 11. Write 1, exchange 1 hundred.", "Hundreds: 4 + 2 + 1 = 7."],
         point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange.", ell="Frame: “I exchange 10 ___ for 1 ___.”", tier2="Base-10 blocks.", watch="Writing 6,113 (no exchange). Response: “13 ones is 1 ten and 3 ones.”",
         tools=[{"k": "column", "op": "+", "a": 438, "b": 275}],
         support=_S(["Build 438 and 275 with base-10 blocks.", "Join the ones, exchange 10 for 1 ten.", "Join the tens, exchange 10 for 1 hundred."], ["Draw the blocks; ring each 10."], "“438 + 275 = 713.”",
                    [{"k": "column", "op": "+", "a": 438, "b": 275}])),
    _gd0(intro="We find the area of a 6 cm by 4 cm rectangle.", steps=["4 rows of 6 squares.", "6 × 4 = 24.", "24 cm²."], point="Area counts the squares inside: 4 rows of 6 is 6 × 4.",
         ell="Frame: “The area is ___ cm².”", tier2="Square tiles.", watch="Writing 20 (perimeter). Response: “Count the squares inside.”", tools=[{"k": "grid", "cols": 6, "rows": 4}],
         support=_S(["Cover a 6 by 4 rectangle with square tiles.", "Count in 6s: 6, 12, 18, 24."], ["Draw it on squared paper. Shade the rows."], "“Area is the squares inside.”", [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Volume is Grade 5 (5.MD.C.4)."
