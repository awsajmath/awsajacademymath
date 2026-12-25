"""G5 · Volume of a rectangular prism. Lesson (G5 W23), CCSS 5.MD.C.5.
Sources: WRM Y6 Spring Block 5 (Area, perimeter and volume) Step 8 teaching slides, worksheet, TA pre-teach, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: rectangular prisms (rectangular prisms) of
unit cubes and labelled rectangular prisms. CCSS test formats added: give one set of lengths for a given volume (48 cubic inches),
and a volume word problem with no picture (a classroom). Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (cuboid, box, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish,
                        N, attach, finish_warm, guide, gd, nc, mc, sf, rect_lab)

V = lambda l, w, h, unit="cm³": {"k": "volume", "l": l, "w": w, "h": h, "unit": unit}
LWH = lambda u="cm³": fr("{B} × {B} × {B} = {B} " + u)

WARM4 = [
    calc("12 × 4 =", "48", "Multiply", "fluency"),
    Wm(f'Round 3,462 to the nearest 100.{big("{B}")}', "3,500", "Round 3,462 to the nearest 100.", "Rounding", "last week"),
    Wm(big(sf(1, 4) + " + " + sf(2, 4) + " = " + sf("{B}", 4)), "3", "1 fourth + 2 fourths = ___ fourths", "Fractions", "last month"),
    calc("3.25 − 1.1 =", "2.15", "Decimals", "last term"),
]

L = dict(
    id="G5_Volume_of_a_cuboid", warm_h=30, check_h=46,
    tools=["volume", "shapes3d", "multchart", "timer"],
    grade="Grade 5",
    title="Volume of a cuboid",
    ican="I can find the volume of a cuboid: length × width × height.",
    ccss="5.MD.C.5, 5.MD.C.5.A, 5.MD.C.5.B",
    wrm="WRM Year 6 · Spring Block 5 · Step 8",
    prereq=[
        dict(q=f'Each cube is 1 cm³. Find the volume.{vis(cuboid(3, 2, 2, s=34))}{big("{B} cm³")}', a="12 cm³", slide="Each cube is 1 cm³. Find the volume."),
        dict(q=f'Find the area.{vis(rect_lab(6, 4, w=220, hpx=140))}{big("{B} cm²")}', a="24 cm²", slide="A rectangle is 6 cm by 4 cm. Find the area."),
        dict(q='<p class="big">4 × 5 × 3 =</p>', a="60", slide="4 × 5 × 3 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("cuboid (rectangular prism)", "a box shape with 6 rectangle faces"), ("volume", "how many cubes fill a 3D shape"),
               ("height", "how tall: the number of layers")],
        svg=box(4, 3, 2, s=40),
        rule="Volume = length × width × height. Length × width is 1 layer. Height is how many layers.",
        stem="The volume is ___ × ___ × ___ = ___ cm³.",
    ),
    ido=[
        dict(prompt="Each cube is 1 cm³. Find the volume. Multiply the 3 lengths.", svg=cuboid(4, 3, 2, s=34), work=LWH(),
             a="4 × 3 × 2 = 24 cm³ (1 layer is 12, 2 layers)"),
        dict(prompt="Find the volume.", svg=box(6, 4, 8, s=20), work=LWH(), a="6 × 4 × 8 = 192 cm³"),
        dict(prompt="The volume is 60 m³. The base is 5 m by 3 m. Find the height.", svg=box(5, 3, "?", unit="m", s=30) if False else None,
             work=fr("5 × 3 × {B} = 60"), a="1 layer: 5 × 3 = 15. 15 × 4 = 60, so the height is 4 m."),
    ],
    wedo=[
        dict(prompt="Find the volume.", svg=box(5, 3, 4, s=28), work=LWH(), a="5 × 3 × 4 = 60 cm³"),
        dict(prompt="Tariq says the volume is 10 + 2 + 3 = 15 cm³. Is Tariq right? Explain.", svg=box(10, 2, 3, s=24), work=yes_no() + lines(1),
             a="No. Volume is cubes: multiply. 10 × 2 × 3 = 60 cm³."),
        dict(wide=True, prompt="Circle all the cuboids with a volume of 24 cm³.", work=choices(["2 × 3 × 4", "6 × 2 × 2", "3 × 3 × 3", "8 × 3 × 1"]),
             a="2 × 3 × 4, 6 × 2 × 2 and 8 × 3 × 1 (3 × 3 × 3 = 27)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the volume.", svg=box(3, 2, 5, s=30), work=LWH(), a="3 × 2 × 5 = 30 cm³"),
        dict(stars=1, prompt="Find the volume.", svg=box(10, 4, 2, s=24), work=LWH(), a="10 × 4 × 2 = 80 cm³"),
        dict(stars=1, prompt="A box is 6 cm long, 5 cm wide and 2 cm tall. Find the volume.", work=LWH(), a="6 × 5 × 2 = 60 cm³"),
        dict(stars=2, prompt="Find the volume.", svg=box(7, 5, 3, unit="m", s=26), work=LWH("m³"), a="7 × 5 × 3 = 105 m³"),
        dict(stars=2, prompt="A box has a volume of 48 cubic inches. Write one set of lengths for the box.", work=fr("{B} × {B} × {B} = 48"),
             a="Any 3 numbers that multiply to 48, e.g. 4 × 3 × 4, 6 × 4 × 2, 8 × 3 × 2, 12 × 2 × 2."),
        dict(stars=2, prompt="The volume is 72 cm³. The length is 6 cm. The width is 3 cm. Find the height.", work=fr("6 × 3 × {B} = 72"),
             a="6 × 3 = 18. 18 × 4 = 72, so the height is 4 cm."),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("2 × 3 × 4 = 4 × 3 × 2", "Volume = length + width + height", "A cube 5 m on each edge is 125 m³."),
             a="True. False (multiply). True (5 × 5 × 5 = 125)."),
        dict(stars=3, work=True, multistep=True,
             prompt="A fish tank is 10 cm long, 6 cm wide and 5 cm tall. The water is 4 cm deep. Find the volume of the water.",
             a="The water is 10 by 6 by 4: 10 × 6 = 60. 60 × 4 = 240 cm³."),
    ],
    exit=[
        dict(wide=True, prompt="Find the volume.", svg=box(5, 4, 6, s=20), work=LWH(), a="5 × 4 × 6 = 120 cm³"),
        dict(wide=True, prompt="A classroom is 7 m tall, 8 m wide and 9 m long. Find its volume.", work=fr("{B} m³"), a="9 × 8 × 7 = 504 m³"),
    ],
)
L["ido"][2].pop("svg")
L["student_intro"] = "In this lesson we will find the volume of a cuboid. We multiply length × width × height."

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 5 · Step 8 · Volume of a rectangular prism"
L["guide_url"] = "https://drive.google.com/file/d/1yzJyOFV0Fcg11E5doe7F414xiFllKpb7/view"
L["guide"] = guide(
    one="The volume of a cuboid is the number of unit cubes that fill it; length × width is the cubes in 1 layer and the height is the number of layers, so “Volume = length × width × height”, in cm³.",
    dnm="Length × width = 1 layer; × height = all the layers. Multiply, never add. The order does not matter. Units are cubed (cm³, m³, cubic inches).",
    model="A cuboid of real cubes next to the same cuboid with only its 3 lengths labeled.",
    avoid="Adding the 3 lengths. Writing cm or cm² for volume.",
    strands=["multiply (fluency)", "rounding (last week)", "fractions (last month)", "decimals (last term)"],
    checks=["Count cubes in layers: 12 cm³.", "Area of a rectangle: 24 cm².", "4 × 5 × 3 = 60."],
    gate="if cubes in 1 layer × layers is not secure, go back to counting cubes with real cubes (the last step). Run the instructional assistant pre-teach.",
    vocab=[("cuboid (rectangular prism)", "a box shape with 6 rectangle faces"), ("volume", "how many cubes fill a 3D shape"),
           ("height", "how tall: the number of layers")],
    words=["“How many cubes in 1 layer? How do you know?”", "“How many layers?”", "“Which 3 lengths do we multiply?”", "“What is the unit?”"],
    routine="Find length, width and height; multiply 2 of them (1 layer), then the third; write the cubed unit.",
    route=["Recap: cubes in 1 layer × layers.", "Label the 3 lengths: length × width = 1 layer, height = layers.", "Use the formula on labeled cuboids.",
           "Work backward: volume ÷ 1 layer = height.", "Word problems with no picture: sketch the box."],
    ido_watch=["<b>Adds the lengths:</b> “Volume is cubes. Is 1 layer 4 + 3 or 4 × 3?”", "<b>Writes cm²:</b> “3 lengths multiplied: cm × cm × cm = cm³.”"],
    talk="Partner A reads the 3 lengths. Partner B says “1 layer is ___. ___ layers. The volume is ___ cm³.” Swap.",
    wedo_watch=["<b>Agrees with Tariq:</b> “Build 1 layer: is it 12 cubes or 20?”", "<b>Circles only one:</b> “Circle all that apply. Check each one.”"],
    stuck="Build 1 layer with real cubes, then stack the height.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and multiplication charts on the tables. Read each question aloud. The ★★★ tank problem has grid paper.",
    skip="Protect: length × width × height with cm³. Leave missing lengths and the ★★★ problems until the formula is secure.",
    exits=["5 × 4 × 6 = 120 cm³: uses the formula with cubed units.", "Classroom 504 m³: a word problem with no picture (CCSS assessment format)."],
    show="Show Tariq's 10 + 2 + 3 = 15. “Do you agree? How many cubes in 1 layer?” (20 cubes, 3 layers: 60 cm³.)",
    stems="“1 layer is ___ × ___ = ___ cubes.” “There are ___ layers.” “The volume is ___ cm³.” “I multiply because ___.”",
    support="Centimeter cubes, the volume explorer tool, a multiplication chart, a box to measure.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a number line 3,400 to 3,500 for box 2; fraction bars for box 3; place value chart for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: cuboid, volume and height.",
                      point="Length × width is how many cubes are in 1 layer. The height is how many layers. So volume = length × width × height, measured in cubes (cm³).",
                      ell="Trace each edge: “length, width, height.” Lift 1 layer: “1 layer.” Students echo with gestures.",
                      student="“1 layer is 4 × 3 = 12. There are 2 layers. The volume is 24 cm³.” Choral, partner, alone.",
                      tier2="Build the 4 by 3 by 2 cuboid with real cubes; count 1 layer, then the layers.",
                      watch="Adding the 3 lengths. Response: “Build 1 layer. Count the cubes.”")

attach(L, {
    "prereq": [
        N("In this problem we count in layers.", "1 layer is 6, 2 layers: 12 cm³.", ["Count 1 layer: 6.", "2 layers: 12."], "Frame: “The volume is 12 cm³.”",
          "Build it.", "Counting faces. Response: “Count cubes, layer by layer.”", tools=[V(3, 2, 2)]),
        N("In this problem we find a rectangle's area.", "6 × 4 = 24: this is like 1 layer of cubes.", ["Length × width.", "Write cm²."], "Frame: “The area is 24 cm².”",
          "Draw it on grid paper.", "Adding 6 + 4. Response: “Area: multiply.”", tools=[{"k": "grid", "cols": 6, "rows": 4}]),
        N("In this problem we multiply 3 numbers.", "4 × 5 = 20, then 20 × 3 = 60.", ["Multiply 2 numbers.", "Multiply by the third."], "Frame: “4 times 5 is 20. 20 times 3 is 60.”",
          "Use a multiplication chart.", "Writing 12 (adding). Response: “Times, not plus.”", stuck="Gate: if layers are not secure, go back to counting cubes.",
          tools=[{"k": "multchart", "row": 4, "col": 5}, {"k": "volume", "l": 4, "w": 5, "h": 3, "unit": "cubes"}]),
    ],
    "ido": [
        N("In this problem we multiply the 3 lengths.", "4 × 3 = 12 cubes in 1 layer; 2 layers: 24 cm³. The formula counts the cubes for us.",
          ["Length 4, width 3: 1 layer is 12.", "Height 2: 2 layers.", "12 × 2 = 24.", "Write cm³."], "Frame: “1 layer is 12. 2 layers. 24 cm³.”",
          "Build it with cubes.", "Adding 4 + 3 + 2. Response: “Count 1 layer: is it 7 or 12?”", say="“How many cubes in 1 layer? How do you know?”", tools=[V(4, 3, 2)]),
        N("In this problem we use the labels.", "No cubes to count: 6 × 4 = 24 in 1 layer, 8 layers: 24 × 8 = 192 cm³.", ["Read the 3 lengths.", "6 × 4 = 24.", "24 × 8 = 192.", "Write cm³."],
          "Frame: “The volume is 6 × 4 × 8 = 192 cm³.”", "Point to each length as you say it.", "Writing cm². Response: “3 lengths: cm³.”",
          say="“Which 3 lengths do we multiply?”", tools=[V(6, 4, 8)]),
        N("In this problem we find a missing height.", "1 layer is 5 × 3 = 15. How many layers make 60? 60 ÷ 15 = 4, so the height is 4 m.",
          ["Find 1 layer: 15.", "15 × ___ = 60.", "Count in 15s: 4.", "The height is 4 m."], "Frame: “15 times 4 is 60, so the height is 4 m.”",
          "Draw the base and stack layers of 15.", "Writing 52 (60 − 8). Response: “How many layers of 15 make 60?”", tools=[V(5, 3, "?") | {"volume": 60, "unit": "m³"}]),
    ],
    "wedo": [
        N("In this problem we find the volume together.", "5 × 3 = 15 in 1 layer; 4 layers: 60 cm³.", ["Read the lengths.", "Multiply 2.", "Multiply the third."],
          "Frame: “The volume is ___ cm³.”", "Partner points to each length.", "Adding. Response: “Multiply.”", tools=[V(5, 3, 4)]),
        N("In this problem we check what Tariq says.", "Tariq added. 1 layer is 10 × 2 = 20 cubes, 3 layers: 60 cm³.", ["1 layer: 10 × 2 = 20.", "3 layers: 60.", "Tariq is not right."],
          "Frame: “Tariq is not right because ___.”", "Build 1 layer of 20.", "Agreeing with Tariq. Response: “Is 1 layer 12 cubes?”", tools=[V(10, 2, 3)]),
        N("In this problem we circle all that make 24.", "2 × 3 × 4, 6 × 2 × 2 and 8 × 3 × 1 are 24; 3 × 3 × 3 is 27.", ["Work out each one.", "Circle every 24."],
          "Read each card aloud.", "Use a multiplication chart.", "Circling only one. Response: “Circle all that apply.”", tools=[{"k": "volume", "l": 2, "w": 3, "h": 4, "unit": "cubes"}, {"k": "volume", "l": 3, "w": 3, "h": 3, "unit": "cubes"}]),
    ],
    "youdo": [
        N("In this problem we find the volume.", "★ 3 × 2 × 5 = 30 cm³.", ["Read the 3 lengths.", "Multiply.", "Write cm³."], "Frame: “The volume is 30 cm³.”",
          "Build it.", "Adding. Response: “Multiply.”", tell="“Multiply all 3 lengths.”", tools=[V(3, 2, 5)]),
        N("In this problem we find the volume.", "★ 10 × 4 = 40; 40 × 2 = 80 cm³.", ["10 × 4 = 40.", "40 × 2 = 80."], "Frame: “The volume is 80 cm³.”",
          "Multiply by 10 first.", "Writing 16. Response: “Times, not plus.”", tell="“Start with the easy pair.”", tools=[V(10, 4, 2)]),
        N("In this problem there is no picture.", "★ 6 × 5 × 2 = 60 cm³.", ["Find the 3 lengths in the words.", "Multiply.", "Write cm³."],
          "Underline long, wide, tall.", "Sketch a box and label it.", "Missing a length. Response: “Find 3 numbers.”", tell="“Find 3 lengths in the sentence.”", tools=[V(6, 5, 2)]),
        N("In this problem the unit is meters.", "★★ 7 × 5 × 3 = 105 m³.", ["7 × 5 = 35.", "35 × 3 = 105.", "Write m³."], "Frame: “The volume is 105 cubic meters.”",
          "Split 35 × 3 into 30 × 3 and 5 × 3.", "Writing cm³. Response: “Read the unit.”", tell="“Check the unit: m³.”", tools=[V(7, 5, 3, "m³")]),
        N("In this problem we find lengths from a volume.", "★★ Any 3 numbers that multiply to 48: 4 × 3 × 4 = 48.", ["Choose a layer, e.g. 4 × 3 = 12.", "How many 12s make 48? 4.", "Write 4 × 3 × 4."],
          "Frame: “The box is ___ by ___ by ___.”", "Build it with 48 cubes or use factor pairs.", "3 numbers that add to 48. Response: “Multiply to check.”",
          tell="“Multiply your 3 numbers. Is it 48?”", tools=[V(4, 3, 4, "cubes")]),
        N("In this problem we find a missing height.", "★★ 1 layer is 6 × 3 = 18. 18 × 4 = 72, so 4 cm.", ["Find 1 layer: 18.", "18 × ___ = 72.", "Count in 18s: 4."],
          "Frame: “18 times 4 is 72, so the height is 4 cm.”", "Stack layers of 18.", "Writing 63 (72 − 9). Response: “How many layers of 18?”",
          tell="“Find 1 layer first.”", tools=[V(6, 3, "?") | {"volume": 72}]),
        N("In this problem we check 3 sentences.", "★★★ Order does not matter; volume multiplies; 5 × 5 × 5 = 125.", ["Read one sentence.", "Work it out.", "Circle True or False."],
          "Teach True = right, False = not right.", "Work out each side.", "Calling sentence 2 true. Response: “Do we add or multiply?”",
          tell="“Work out both sides.”", reveals="Reasons about the formula. Skip if overloaded.", tools=[V(5, 5, 5, "m³")]),
        N("In this problem we solve a 2-step problem.", "★★★ The water is a cuboid 10 by 6 by 4 (not 5): 60 × 4 = 240 cm³.", ["The water height is 4.", "1 layer: 10 × 6 = 60.", "60 × 4 = 240.", "Write cm³."],
          "Frame: “The water is ___ cm³.”", "Sketch the tank and shade the water.", "Using 5 cm. Response: “How deep is the water?”",
          tell="“Step 1: the water's 3 lengths. Step 2: multiply.”", reveals="Picks the right height. Skip if overloaded.", tools=[V(10, 6, 4)]),
    ],
    "exit": [
        N("In this problem we find the volume.", "5 × 4 = 20 in 1 layer, 6 layers: 120 cm³.", ["Multiply the 3 lengths."], "Read the question aloud.", "Read aloud.",
          "Writing 15 or cm². Note it; reteach layers.", reveals="Uses length × width × height.", tools=[{"k": "volume", "l": 5, "w": 4, "h": 6, "unit": "cm³"}]),
        N("In this problem there is no picture.", "504 m³.", ["Find 3 lengths.", "Multiply."], "Read the question aloud.", "Read aloud.",
          "Adding to 24. Note it for tomorrow.", reveals="Solves a volume word problem (CCSS assessment format).",
          tools=[{"k": "column", "op": "x", "a": 72, "b": 7}, {"k": "volume", "l": 9, "w": 8, "h": 7, "unit": "m³"}]),
    ],
})
big_boxes(L)
finish(L)


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _tools(kind, i, tools):
    """give a problem with no Tools row its pre-loaded tools (qw6)."""
    import json as _j, html as _h
    p = L[kind][i]
    if 'class="gtools"' not in p.get("guide", "").split("<h4>")[0]:
        p["guide"] = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' + p.get("guide", "")


VOLT = lambda l, w, h, u="cm³": {"k": "volume", "l": l, "w": w, "h": h, "unit": u, "layers": True}


def VC(l, w, h, u="cm³", extra=None, tool=True):
    """support: volume of an l by w by h rectangular prism by layers."""
    return _sup([f"Build 1 layer with cubes: {l} by {w} = {l * w} cubes.", f"Stack {h} layer{'s' if h > 1 else ''}: {l * w} × {h} = {l * w * h}.",
                 f"Each cube is 1 {u[:-1]}³, so the volume is {l * w * h} {u}."] + ([extra] if extra else []),
                [f"Draw the bottom layer as a {l} by {w} array.", f"Write {h} layers: {l * w} + {l * w} ... or {l * w} × {h}."],
                "“Length × width is 1 layer. Height is how many layers.”",
                [VOLT(l, w, h, u if u in ("cm³", "m³") else "cubes") if (tool and max(l, w, h) <= 10) else {"k": "array", "rows": w, "cols": l, "showTotal": True},
                 {"k": "array", "rows": w, "cols": l, "showTotal": True}])


_cards("prereq", [VC(3, 2, 2, extra="Count the cubes you can see and the hidden ones: 12."),
                  _sup(["Cover the rectangle with square tiles: 6 in a row, 4 rows.", "6 × 4 = 24 cm²."], ["Array 4 by 6."], "“Area is the squares on a flat shape.”", [{"k": "grid", "cols": 6, "rows": 4}]),
                  _sup(["Make 4 rows of 5 cubes: 20.", "Stack 3 layers: 60."], ["Array 4 by 5, three times."], "“Multiply 2 numbers, then the third.”", [VOLT(4, 5, 3, "cubes")])])
_cards("ido", [VC(4, 3, 2), VC(6, 4, 8), _sup(["Build 1 layer: 5 by 3 = 15 cubes.", "Add layers of 15 until you have 60: 4 layers.", "The height is 4 m."],
                                             ["Bar of 60 in parts of 15: 4 parts."], "“How many layers of 15 make 60?”", [{"k": "volume", "l": 5, "w": 3, "h": "?", "unit": "m³", "volume": 60}])])
_cards("wedo", [VC(5, 3, 4), VC(10, 2, 3, extra="Tariq added the lengths. 15 is not enough cubes to build it."),
                _sup(["Build each cuboid with 24 cubes if you can: 2 × 3 × 4, 6 × 2 × 2, 8 × 3 × 1.", "3 × 3 × 3 needs 27 cubes."], ["Write each product: 24, 24, 27, 24."],
                     "“Different shapes can have the same volume.”", [VOLT(2, 3, 4, "cubes"), VOLT(6, 2, 2, "cubes")])])
_cards("youdo", [VC(3, 2, 5), VC(10, 4, 2), VC(6, 5, 2), VC(7, 5, 3, "m³"),
                 _sup(["Take 48 cubes.", "Build a cuboid with all of them: for example 4 by 3, 4 layers.", "Check: 4 × 3 × 4 = 48."], ["Factor pairs of 48: 12 × 4, 6 × 8, 16 × 3."],
                      "“Any 3 numbers that multiply to 48.”", [VOLT(4, 3, 4, "cubes")]),
                 _sup(["Build 1 layer: 6 by 3 = 18 cubes.", "Add layers of 18 until you have 72: 4 layers.", "The height is 4 cm."], ["Bar of 72 in parts of 18."], "“How many layers of 18 make 72?”",
                      [{"k": "volume", "l": 6, "w": 3, "h": "?", "unit": "cm³", "volume": 72}]),
                 _sup(["Build 2 × 3 × 4 and turn it: it is 4 × 3 × 2. Same cubes.", "Adding lengths does not count cubes.", "5 by 5 is 25 a layer, 5 layers: 125."],
                      ["Write each as layers × cubes in a layer."], "“Turning a cuboid does not change its volume.”", [VOLT(2, 3, 4, "cubes"), VOLT(5, 5, 5, "m³")]),
                 VC(10, 6, 4, extra="Only the water: 4 cm deep, not the 5 cm tank.")])
_cards("exit", [VC(5, 4, 6), VC(9, 8, 7, "m³", extra="No picture: write the 3 lengths first.")])

L["warm4_guides"] = [
    _gd(intro="In this box we multiply a 2-digit number by 4.", steps=["12 = 10 + 2.", "10 × 4 = 40, 2 × 4 = 8.", "48."], point="We multiply the tens and the ones, then add.",
        ell="Frame: “12 times 4 is ___.”", tier2="Multiplication chart: row 12, column 4.", watch="Writing 16.", tools=[{"k": "multchart", "row": 12, "col": 4}],
        support=dict(concrete=["Make 4 groups of 12 (1 ten, 2 ones).", "4 tens and 8 ones: 48."], visual=["Area model 10 | 2 by 4."], say="“4 tens and 4 twos.”",
                     tools=[{"k": "equalgroups", "groups": 4, "each": 12, "total": 48}])),
    _gd(intro="In this box we round to the nearest 100.", steps=["3,462 is between 3,400 and 3,500.", "Look at the tens: 6.", "Round up: 3,500."], point="3,462 is closer to 3,500 on the number line.",
        ell="Frame: “3,462 is closer to ___.”", tier2="Number line 3,400 to 3,500.", watch="Writing 3,400 or 3,460.",
        tools=[{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3462]}],
        support=dict(concrete=["Make 3,462 with place value counters.", "It has 4 hundreds and 62 more: more than half way to the next 100."],
                     visual=["Number line 3,400 to 3,500 with 3,450 marked half way."], say="“Past half way: round up.”",
                     tools=[{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3462]}])),
    _gd(intro="In this box we add fractions with the same denominator.", steps=["Both are fourths.", "1 fourth + 2 fourths = 3 fourths."], point="Same size parts: add how many parts.",
        ell="Frame: “1 fourth and 2 fourths is ___ fourths.”", tier2="Fraction strip of 4.", watch="Writing 3/8.", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
        support=dict(concrete=["Take 1 fourth piece and 2 fourth pieces.", "Count: 3 fourths."], visual=["Bar of 4: shade 1, then 2 more."], say="“The parts are still fourths.”",
                     tools=[{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we subtract decimals.", steps=["Line up the decimal points: 3.25 and 1.10.", "Hundredths 5 − 0, tenths 2 − 1, ones 3 − 1.", "2.15."],
        point="We subtract the same place values: tenths from tenths.", ell="Frame: “3.25 take away 1.1 is ___.”", tier2="Place value chart.", watch="Writing 3.14 (lining up the right ends).",
        tools=[{"k": "column", "op": "-", "a": 3.25, "b": 1.1}],
        support=dict(concrete=["Make 3.25 with counters.", "Take away 1 one and 1 tenth: 2.15."], visual=["Place value chart with both numbers lined up."], say="“Tenths from tenths.”",
                     tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.25}, {"k": "column", "op": "-", "a": 3.25, "b": 1.1}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# volume array column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 12, "col": 4}, {"k": "equalgroups", "groups": 4, "each": 12, "total": 48}, {"k": "array", "rows": 12, "cols": 4, "showTotal": True}],
        [{"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3462]}, {"k": "zoomline", "n": "3,462", "round": "100"}, {"k": "pvchart", "digits": "3,462", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
        [{"k": "column", "op": "-", "a": 3.25, "b": 1.1}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.25}, {"k": "base10", "a": 3.25, "b": 1.1, "op": "-", "whole": "flat"}],
    ],
    "prereq": [
        [{"k": "volume", "l": 3, "w": 2, "h": 2, "unit": "cm³"}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}, {"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}],
        [{"k": "volume", "l": 4, "w": 5, "h": 3, "unit": "cubes"}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "4", "b": "5", "mode": "steps"}],
    ],
    "ido": [
        [{"k": "volume", "l": 4, "w": 3, "h": 2, "unit": "cm³"}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "volume", "l": 6, "w": 4, "h": 8, "unit": "cm³"}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "volume", "l": 5, "w": 3, "h": "?", "unit": "m³", "volume": 60}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "5", "b": "3", "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "volume", "l": 5, "w": 3, "h": 4, "unit": "cm³"}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "volume", "l": 10, "w": 2, "h": 3, "unit": "cm³"}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "column", "op": "+", "a": "10", "b": "2", "mode": "steps"}],
        [{"k": "volume", "l": 2, "w": 3, "h": 4, "unit": "cubes"}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "column", "op": "x", "a": "2", "b": "3", "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "volume", "l": 3, "w": 2, "h": 5, "unit": "cm³"}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "volume", "l": 10, "w": 4, "h": 2, "unit": "cm³"}, {"k": "array", "rows": 4, "cols": 10, "showTotal": True}, {"k": "multchart", "col": 10, "hit": [4, 10]}],
        [{"k": "volume", "l": 6, "w": 5, "h": 2, "unit": "cm³"}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [5, 6]}],
        [{"k": "volume", "l": 7, "w": 5, "h": 3, "unit": "m³"}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [5, 7]}],
        [{"k": "volume", "l": 4, "w": 3, "h": 4, "unit": "cubes"}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}],
        [{"k": "volume", "l": 6, "w": 3, "h": "?", "unit": "cm³", "volume": 72}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "3", "mode": "steps"}],
        [{"k": "volume", "l": 5, "w": 5, "h": 5, "unit": "m³"}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "2", "b": "3", "mode": "steps"}],
        [{"k": "volume", "l": 10, "w": 6, "h": 4, "unit": "cm³"}, {"k": "array", "rows": 6, "cols": 10, "showTotal": True}, {"k": "multchart", "col": 10, "hit": [6, 10]}],
    ],
    "exit": [
        [{"k": "volume", "l": 5, "w": 4, "h": 6, "unit": "cm³"}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [4, 5]}],
        [{"k": "volume", "l": 9, "w": 8, "h": 7, "unit": "m³"}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "column", "op": "x", "a": 72, "b": 7}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "sharemat", "total": 48, "groups": 4, "mode": "share"}, {"k": "areamodel", "a": 12, "b": 4, "split": "place"}),
        ({"k": "pvchart", "digits": "3,462", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 3400, "to": 3500, "step": 10, "labels": [3400, 3450, 3500], "marks": [3462]}),
        ({"k": "pvchart", "digits": "4", "cols": ["O"]}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.25}, {"k": "column", "op": "-", "a": 3.25, "b": 1.1}),
    ],
    "prereq": [
        ({"k": "volume", "l": 3, "w": 2, "h": 2, "unit": "cm³", "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "volume", "l": 4, "w": 5, "h": 3, "unit": "cubes", "layers": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
    ],
    "ido": [
        ({"k": "volume", "l": 4, "w": 3, "h": 2, "unit": "cm³", "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "volume", "l": 6, "w": 4, "h": 8, "unit": "cm³", "layers": True}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "volume", "l": 5, "w": 3, "h": "?", "unit": "m³", "volume": 60}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "volume", "l": 5, "w": 3, "h": 4, "unit": "cm³", "layers": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "volume", "l": 10, "w": 2, "h": 3, "unit": "cm³", "layers": True}, {"k": "array", "rows": 2, "cols": 10, "showTotal": True}),
        ({"k": "volume", "l": 2, "w": 3, "h": 4, "unit": "cubes", "layers": True}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}),
    ],
    "youdo": [
        ({"k": "volume", "l": 3, "w": 2, "h": 5, "unit": "cm³", "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "volume", "l": 10, "w": 4, "h": 2, "unit": "cm³", "layers": True}, {"k": "array", "rows": 4, "cols": 10, "showTotal": True}),
        ({"k": "volume", "l": 6, "w": 5, "h": 2, "unit": "cm³", "layers": True}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}),
        ({"k": "volume", "l": 7, "w": 5, "h": 3, "unit": "m³", "layers": True}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}),
        ({"k": "volume", "l": 4, "w": 3, "h": 4, "unit": "cubes", "layers": True}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "volume", "l": 6, "w": 3, "h": "?", "unit": "cm³", "volume": 72}, {"k": "array", "rows": 3, "cols": 6, "showTotal": True}),
        ({"k": "volume", "l": 2, "w": 3, "h": 4, "unit": "cubes", "layers": True}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}),
        ({"k": "volume", "l": 10, "w": 6, "h": 4, "unit": "cm³", "layers": True}, {"k": "array", "rows": 6, "cols": 10, "showTotal": True}),
    ],
    "exit": [
        ({"k": "volume", "l": 5, "w": 4, "h": 6, "unit": "cm³", "layers": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "volume", "l": 9, "w": 8, "h": 7, "unit": "m³", "layers": True}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
    ],
})
