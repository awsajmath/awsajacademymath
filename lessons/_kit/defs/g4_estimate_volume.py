"""Grade 4 · Estimate volume (support block lesson).
Sources: WRM Y5 Summer Block 6 (Volume) Step 3 teaching slides and its Guide D teaching guide (Curriculum Hub).
Volume is the space a solid takes up, counted in 1 cm cubes (cm³). A rectangular prism built from cubes gives an exact volume
(cubes in 1 layer × layers); for other shapes (a can, a cone, a sphere, a hexagonal prism) build a similar cube shape:
about ___ cubes in 1 layer × about ___ layers = about ___ cm³; cubes leave gaps in curved shapes, so the real volume is
greater than the cubes used. Use a known volume (a cup of 250 cm³) to estimate bigger ones. No l × w × h formula.
The site lists no CCSS code for this support step; 5.MD.C.3 and 5.MD.C.4 (readiness) are the matching standards.
Test formats: 4-option multiple choice, True / False, "Explain why", multi-step on grid paper. Simplified for Grade 4
(SPED / ELL). Pictures are our own. Year build yb56."""
from defs._yb56 import (N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, labeled, hstack, obj,
                        layer_solid)

VOL = lambda l, w, h, **k: {"k": "volume", "l": l, "w": w, "h": h, "layers": True, **k}
S3 = lambda *names: {"k": "shapes3d", "shapes": list(names)}

WARM4 = [
    calc("6 × 8 =", "48", "Multiply", "fluency"),
    Wm(wq("Translate (4, 2) 3 squares up. Write the new point.", None, "({B}, {B})"), "(4, 5)", "(4, 2) moves 3 up: new point?", "Translation", "last week"),
    Wm(wq("Round 463 to the nearest 10.", None, "{B}"), "460", "Round 463 to the nearest 10.", "Rounding", "last term"),
    calc("605 − 248 =", "357", "Subtraction", "last term"),
]

L = dict(
    id="G4_Estimate_volume", warm_h=30, check_h=46,
    tools=["volume", "shapes3d", "multchart", "grid"],
    grade="Grade 4",
    title="Estimate volume",
    ican="I can estimate the volume of a solid with cubes.",
    ccss="5.MD.C.3, 5.MD.C.4 (readiness)",
    wrm="WRM Year 5 · Summer Block 6 · Step 3",
    prereq=[
        dict(q=wq("Count the cubes.", layer_solid(3, 2, 1, s=40), "{B} cubes"), a="6", slide="How many cubes?"),
        dict(q='<p class="big">6 × 4 =</p>', a="24", slide="6 × 4 = ___", calc=True),
        dict(q="Circle the best estimate for the students in a class." + choices(["3", "25", "500"]), a="25", slide="About how many students are in a class: 3, 25 or 500?"),
    ],
    intro=dict(
        vocab=[("volume", "the space a solid takes up, in cubes"), ("estimate", "a close answer, not exact"),
               ("cubic centimeter (cm³)", "a cube 1 cm long, 1 cm wide and 1 cm tall")],
        svg=hstack(obj("hexprism", w=200, h=190), layer_solid(4, 2, 1, s=34), gap=40),
        rule="Build a cube shape like the solid. Count the cubes in 1 layer. Multiply by about how many layers. Say “about”.",
        stem="1 layer is about ___ cubes. There are about ___ layers. The volume is about ___ cm³.",
    ),
    ido=[
        dict(prompt="Find the volume. Each cube is 1 cm³.", svg=layer_solid(4, 3, 2, s=36), work=fr("{B} cm³"), a="24",
             notes="1 layer is 4 × 3 = 12 cubes. There are 2 layers: 12 × 2 = 24 cm³. This one is exact: cubes fill a rectangular prism with no gaps."),
        dict(prompt="1 layer of this prism is about 8 cubes. It is about 7 layers tall. Estimate its volume.", svg=obj("hexprism", w=200, h=210),
             work=fr("about {B} cm³"), a="about 56",
             notes="8 cubes in 1 layer × 7 layers = 56. The cubes do not fit the slanted sides exactly, so we say about 56 cm³."),
        dict(wide=True, prompt="Which solid can we fill exactly with cubes? Circle one.",
             svg=labeled([obj("cone", w=170, h=170), obj("sphere", w=170, h=170), layer_solid(3, 2, 2, s=32)], gap=50, fs=34),
             work=choices(["A", "B", "C"]), a="C (the rectangular prism). Cones and spheres give only an estimate.",
             notes="The layers of a cone and a sphere change size and have curved edges, so cubes leave gaps. A rectangular prism has the same layer every time."),
    ],
    wedo=[
        dict(prompt="A box is about 14 cubes in 1 layer. It is about 8 layers tall. Estimate its volume.", svg=obj("box", w=200, h=200), work=fr("about {B} cm³"),
             a="about 112 (14 × 8 = 112)"),
        dict(prompt="Noor fills a cone with cubes. Noor estimates 15 cm³. Is the real volume greater or less? Circle one.", svg=obj("cone", w=180, h=180),
             work=choices(["greater", "less"]), a="greater: the cubes leave gaps in the curved part."),
        dict(prompt="Circle the best estimate for the volume of a lunch box.", svg=None,
             work=mc(["2 cm³", "20 cm³", "2,000 cm³", "200,000 cm³"]), a="c) 2,000 cm³"),
        dict(prompt="Joud says: “A sphere has a volume of exactly 30 cubes.” Circle True or False.", svg=obj("sphere", w=170, h=170), work=TF,
             a="False. Cubes cannot fill a sphere exactly. We can only estimate: about 30 cm³."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the volume. Each cube is 1 cm³.", svg=layer_solid(5, 2, 3, s=34), work=fr("{B} cm³"), a="30"),
        dict(stars=1, prompt="1 layer is about 6 cubes. There are about 5 layers. Estimate the volume.", svg=obj("cylinder", w=180, h=200), work=fr("about {B} cm³"),
             a="about 30"),
        dict(stars=1, wide=True, prompt="Which solid can we only estimate with cubes? Circle one.",
             svg=labeled([layer_solid(3, 3, 3, s=26), layer_solid(4, 2, 2, s=28), obj("cylinder", w=160, h=170)], gap=50, fs=34),
             work=choices(["A", "B", "C"]), a="C (the can has curved sides)"),
        dict(stars=2, prompt="A tissue box is about 12 cubes in 1 layer. It is about 9 layers tall. Estimate its volume.", svg=obj("box", w=200, h=190),
             work=fr("about {B} cm³"), a="about 108"),
        dict(stars=2, prompt="Circle the best estimate for the volume of a pencil case.", svg=None,
             work=mc(["5 cm³", "500 cm³", "50,000 cm³", "5,000,000 cm³"]), a="b) 500 cm³"),
        dict(stars=2, wide=True, prompt="Circle the solid with the greater volume.", svg=labeled([layer_solid(3, 3, 2, s=30), layer_solid(4, 2, 2, s=30)], gap=60, fs=34),
             work=choices(["A", "B"]), a="A (18 cm³ is more than 16 cm³)"),
        dict(stars=3, prompt="A cup holds about 250 cm³. A pitcher holds about 4 cups. A bucket holds about 3 pitchers. Estimate the volume of the bucket.", svg=None,
             work=True, multistep=True, a="250 × 4 = 1,000 cm³ (1 pitcher). 1,000 × 3 = about 3,000 cm³."),
        dict(stars=3, prompt="Sara builds a can shape with 40 cubes. Explain why the real volume is not exactly 40 cm³.", svg=obj("cylinder", w=160, h=170),
             work=fr("The cubes leave {B}.") + fr("The volume is {B} 40 cm³."), a="gaps; about (a little more than)"),
    ],
    exit=[
        dict(wide=True, prompt="1 layer has 6 cubes. There are about 4 layers. Estimate the volume.", svg=None, work=fr("about {B} cm³"), a="about 24"),
        dict(wide=True, prompt="Jassim fills a can with cubes. Jassim estimates 25 cm³. Will the real volume be greater or less? Circle one.", svg=None,
             work=choices(["greater", "less"]), a="greater: cubes do not fill the curved space."),
    ],
)
L["student_intro"] = "In this lesson we will estimate the volume of solids with cubes. We say “about”."
finish_warm(L, WARM4, "Give a coordinate grid for box 2 and a number line for boxes 3 and 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 6 · Step 3 · Estimate volume"
L["guide_url"] = "https://drive.google.com/file/d/1-9HVe4CZmrvFruw9tCZVC6mwKlLSlvoI/view"
L["guide"] = guide(
    one="To estimate a volume, build a similar shape from 1 cm cubes: count the cubes in 1 layer and multiply by about how many layers: “1 layer is about ___ cubes; there are about ___ layers; so the volume is about ___ cm³.”",
    dnm="Only rectangular prisms give an exact volume with cubes; for curved or slanted solids say “about”. Cubes leave gaps, so the real volume of a can is greater than the cubes used.",
    model="1 layer of cm cubes × the number of layers (the prism: 8 × 7, about 56 cm³); a known volume (a 250 cm³ cup) to estimate big things.",
    avoid="The l × w × h formula (later). Expecting an exact answer for a cone or a sphere. Counting a big object cube by cube.",
    strands=["multiply (fluency)", "translation (last week)", "rounding (last term)", "subtraction (last term)"],
    checks=["Counts 6 cubes.", "6 × 4 = 24.", "Picks a sensible estimate."],
    gate="if “cubes in 1 layer × layers” is not secure, build a rectangular prism with cubes and count it layer by layer before estimating.",
    vocab=[("volume", "the space a solid takes up, in cubes"), ("estimate", "a close answer, not exact"), ("cubic centimeter (cm³)", "a cube 1 cm long, 1 cm wide and 1 cm tall")],
    words=["“About how many cubes fill 1 layer?”", "“About how many layers?”", "“Is this exact, or an estimate? How do you know?”", "“Will the real volume be greater or less?”"],
    routine="Look at the solid, picture 1 layer of cubes, count it, count the layers, multiply, say “about ___ cm³”.",
    route=["Recap: exact volume of a rectangular prism by layers.", "Build a cube shape like the solid.", "Count the cubes in 1 layer.", "Multiply by about how many layers.",
           "Say “about ___ cm³”; greater or less than the real volume?", "Exact or estimate? Rectangular prism, cone, sphere.", "Use a known volume to estimate big things."],
    ido_watch=["<b>Says the cone is exactly 20 cubes:</b> “Can the cubes fill the point? So it is about 20.”",
               "<b>Adds layers (8 + 7):</b> “7 layers of 8 cubes: 8 × 7.”"],
    talk="Partner A says “1 layer is about ___ cubes”; partner B says “about ___ layers, so about ___ cm³”. Swap.",
    wedo_watch=["<b>Says the real cone volume is less:</b> “The cubes leave gaps. Is the space with gaps bigger or smaller than the cubes?”",
                "<b>Picks 20 cm³ for a lunch box:</b> “20 cubes is about a matchbox. Build it.”"],
    stuck="Give real cm cubes to build 1 layer; use the volume tool to add layers one by one.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes on desks. Read each question aloud.",
    skip="Protect: 1 layer × layers, and “about” for curved solids. Leave the ★★★ benchmark problem until layer × layers is secure.",
    exits=["About 24 cm³: 6 cubes × about 4 layers.", "Greater: cubes do not fill the curved space."],
    show="“A sphere made of cubes uses 30 cubes. Is its volume exactly 30 cm³?” (No: about 30, and the real sphere is a little more.)",
    stems="“1 layer is about ___ cubes. There are about ___ layers. The volume is about ___ cm³.” “It is an estimate because the cubes leave gaps.”",
    support="1 cm cubes, a can, a cone and a ball (sphere) to fill, the volume explorer tool, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: volume, estimate, cubic centimeter.",
                      point="A cube shape like the solid shows its space: the layer of cubes times the number of layers counts the cubes without counting each one.",
                      ell="Hold up 1 cube: “1 cubic centimeter”. Show a layer: “layer”. Say “about” with a hand wobble for estimate. Students echo.",
                      student="“1 layer is about 8 cubes. There are about 7 layers. The volume is about 56 cm³.” Rehearse: choral, partner, on your own.",
                      tier2="Build 1 layer of 8 cubes, then stack layers and count by 8s: 8, 16, 24 ...",
                      watch="Students who think every solid has an exact cube count. Response: “Can cubes fill the curved part?”")

attach(L, {
    "prereq": [
        N("In this problem we count cubes.", "1 layer of 3 by 2 cubes: 6 cubes.", ["Count the front row: 3.", "There are 2 rows.", "Write 6."], "Frame: “There are 6 cubes.”",
          "Build it with cubes.", "Writing 5. Response: “Count the back row too.”", tools=[VOL(3, 2, 1)]),
        N("In this problem we multiply.", "6 cubes in a layer, 4 layers: 6 × 4 = 24.", ["Count in 6s 4 times.", "Write 24."], "Frame: “6 × 4 = 24.”", "Use a multiplication chart.",
          "Writing 10 (6 + 4). Response: “4 lots of 6.”", tools=[{"k": "multchart"}]),
        N("In this problem we pick a sensible estimate.", "A class has about 25 students: 3 is too few, 500 too many.", ["Think of our class.", "Circle 25."], "Frame: “About 25 students.”",
          "Count the class quickly.", "Circling 500. Response: “Is that a whole school?”"),
    ],
    "ido": [
        N("In this problem we find an exact volume.", "The rectangular prism has the same layer each time: 12 cubes × 2 layers = 24 cm³.", ["1 layer: 4 × 3 = 12.", "2 layers: 12 × 2 = 24.", "Write 24 cm³."],
          "Frame: “1 layer is 12 cubes. 2 layers is 24 cubes.”", "Build it with cubes, layer by layer.", "Counting only the faces you see. Response: “Count the hidden cubes too: use layers.”",
          say="“How many cubes in 1 layer? How many layers?”", tools=[VOL(4, 3, 2)]),
        N("In this problem we estimate a prism.", "The cubes only roughly fit the slanted sides, so 8 × 7 = 56 is about 56 cm³.", ["1 layer: about 8 cubes.", "About 7 layers.", "8 × 7 = 56: about 56 cm³."],
          "Frame: “The volume is about 56 cm³.”", "Build 1 layer of 8 cubes on the drawing.", "Writing 15 (8 + 7). Response: “7 layers of 8.”", tools=[{"k": "multchart"}, S3("hexagonal prism")]),
        N("In this problem we find an exact shape.", "Only the rectangular prism's layers are the same rectangle every time; cones and spheres have curved, changing layers.", ["Look at each layer.", "Same layer each time: rectangular prism.", "Circle C."],
          "Frame: “A rectangular prism gives an exact volume.”", "Try to fill a cone with cubes.", "Circling the sphere. Response: “Can cubes fill the curved part?”", student="“The cone is only an estimate.”",
          tools=[S3("cone", "sphere", "rectangular prism")]),
    ],
    "wedo": [
        N("In this problem we estimate a box.", "14 cubes in a layer × 8 layers = 112: about 112 cm³.", ["1 layer: about 14.", "About 8 layers.", "14 × 8 = 112."], "Frame: “The volume is about 112 cm³.”",
          "Split 14 × 8 into 10 × 8 and 4 × 8.", "Writing 22. Response: “8 layers of 14: multiply.”", tools=[VOL(7, 2, 8)]),
        N("In this problem we decide greater or less.", "The cubes leave gaps in the curved cone, so the real cone holds more than the 15 cubes.", ["The cubes leave gaps.", "The cone is bigger than the cubes.", "Circle greater."],
          "Frame: “The real volume is greater because the cubes leave gaps.”", "Fill a cup with cubes, then pour in rice to fill the gaps.", "Circling less. Response: “Where are the gaps?”",
          tools=[S3("cone")]),
        N("In this problem we choose a sensible volume.", "A lunch box is about 20 cm by 15 cm by 7 cm: about 2,000 cubes.", ["Picture 1 layer: about 20 × 15 = 300.", "About 7 layers: about 2,000.", "Circle c."],
          "Frame: “A lunch box is about 2,000 cm³.”", "Show 20 cubes: is that a lunch box?", "Circling 20 cm³. Response: “20 cubes fit in a hand.”"),
        N("In this problem we check Joud.", "A sphere has curved sides, so cubes cannot fill it exactly: only about 30.", ["Cubes leave gaps in a sphere.", "So it is an estimate.", "Circle False."],
          "Frame: “It is about 30, not exactly 30.”", "Try to make a sphere from cubes.", "Circling True. Response: “Can cubes make a round sphere?”", tools=[S3("sphere")]),
    ],
    "youdo": [
        N("In this problem we find an exact volume.", "1 layer is 5 × 2 = 10; 3 layers: 30 cm³.", ["1 layer: 5 × 2 = 10.", "3 layers: 10 × 3 = 30.", "Write 30."], "Frame: “The volume is 30 cm³.”",
          "Build it with cubes.", "Writing 10. Response: “How many layers?”", tell="“1 layer first. Then the layers.”", tools=[VOL(5, 2, 3)]),
        N("In this problem we estimate a can.", "About 6 cubes in a layer × 5 layers = about 30 cm³.", ["6 × 5 = 30.", "Write about 30."], "Frame: “The volume is about 30 cm³.”",
          "Count in 6s 5 times.", "Writing 11. Response: “5 layers of 6.”", tell="“Write about.”", tools=[{"k": "multchart"}]),
        N("In this problem we find the curved solid.", "The can has curved sides, so cubes give only an estimate; A and B are rectangular prisms.", ["Look for curved sides.", "C is curved.", "Circle C."],
          "Frame: “The can is only an estimate.”", "Hold a can and a box.", "Circling A. Response: “Do cubes fill A exactly?”", tell="“Look for curved sides.”", tools=[S3("cube", "rectangular prism", "cylinder")]),
        N("In this problem we estimate a tissue box.", "12 × 9 = 108: about 108 cm³.", ["1 layer: about 12.", "About 9 layers.", "12 × 9 = 108."], "Frame: “The volume is about 108 cm³.”",
          "Split 12 × 9 into 10 × 9 and 2 × 9.", "Writing 21. Response: “Multiply.”", tell="“Layer × layers.”", tools=[VOL(6, 2, 9)]),
        N("In this problem we choose a sensible volume.", "A pencil case is about 20 cm by 8 cm by 4 cm: about 640 cubes.", ["Picture 1 layer: about 160.", "About 4 layers: about 640.", "Circle b."],
          "Frame: “A pencil case is about 500 cm³.”", "Compare with 1 cube and a box of 100 cubes.", "Circling 5 cm³. Response: “5 cubes fit in your hand.”", tell="“Think: how many cubes would fit?”"),
        N("In this problem we compare 2 volumes.", "A is 3 × 3 × 2 = 18; B is 4 × 2 × 2 = 16: A is greater.", ["A: 9 in a layer × 2 = 18.", "B: 8 in a layer × 2 = 16.", "Circle A."],
          "Frame: “A is 18 cm³. B is 16 cm³.”", "Build both with cubes.", "Circling B (it looks longer). Response: “Count the cubes.”", tell="“Find both volumes first.”", tools=[VOL(3, 3, 2), VOL(4, 2, 2)]),
        N("In this problem we use known volumes.", "1 pitcher = 4 cups = 1,000 cm³; the bucket = 3 pitchers = about 3,000 cm³.", ["250 × 4 = 1,000.", "1,000 × 3 = 3,000.", "Write about 3,000 cm³."],
          "Frame: “1 pitcher is about 1,000 cm³. The bucket is about 3,000 cm³.”", "Draw a bar: cup, pitcher, bucket.", "Adding: 257. Response: “4 cups: multiply.”",
          tell="“Find 1 pitcher first.”", reveals="Estimates with a known volume. Skip if overloaded."),
        N("In this problem we explain an estimate.", "Square cubes cannot fill a round can, so there are gaps: the real volume is about 40, a little more.", ["Cubes are square.", "The can is round: gaps.", "Write gaps and about."],
          "Frame: “The cubes leave gaps, so it is about 40.”", "Fill a can with cubes and look.", "Writing exact. Response: “Look at the curved edge.”",
          tell="“Think about the gaps.”", reveals="Explains why it is an estimate. Skip if overloaded.", tools=[S3("cylinder")]),
    ],
    "exit": [
        N("In this problem we estimate.", "6 × 4 = 24: about 24 cm³.", ["Layer × layers."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 10. Note it.",
          reveals="Uses layer × layers."),
        N("In this problem we decide greater or less.", "Gaps: the real volume is greater.", ["Think about gaps."], "Read the question aloud.", "Read aloud.", "Circling less. Note it.",
          reveals="Reasons about estimate versus real volume."),
    ],
})


# ---------- QA qw5 b03 (27 Nov): tools on every problem, Visual / concrete support card, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


MC = lambda c: {"k": "multchart", "col": c}
ADD_T = {("prereq", 1): [MC(6), VOL(6, 1, 4)], ("prereq", 2): [{"k": "numberline", "from": 0, "to": 500, "step": 25, "labels": [0, 25, 100, 500], "marks": [3, 25, 500]}],
         ("ido", 1): [MC(8), S3("hexagonal prism")], ("wedo", 2): [VOL(10, 10, 10, unit="cubes"), VOL(10, 10, 2, unit="cubes")], ("youdo", 1): [MC(6), S3("cylinder")],
         ("youdo", 4): [VOL(10, 10, 5, unit="cubes")], ("youdo", 6): [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 250, "total": 1000, "unit": "cm³"}, {"k": "jug", "value": 1000, "max": 1000, "step": 250, "unit": "ml"}],
         ("exit", 0): [VOL(3, 2, 4)], ("exit", 1): [S3("cylinder")]}
SUP = {
    "prereq": [SP(["Build 3 by 2 with cubes.", "Touch each cube once: 6."], ["Number the cubes in the picture 1 to 6."], "“2 rows of 3 is 6 cubes.”", [VOL(3, 2, 1)]),
               SP(["Build 4 layers of 6 cubes.", "Count in 6s: 6, 12, 18, 24."], ["Draw 4 rows of 6 dots."], "“4 layers of 6 is 24.”", [VOL(6, 1, 4), {"k": "array", "rows": 4, "cols": 6, "showTotal": True}]),
               SP(["Count the students in our class.", "Compare with 3 and 500."], ["Mark 3, 25 and 500 on a number line. Our class is near 25."], "“A sensible estimate is close to real life.”", [{"k": "numberline", "from": 0, "to": 500, "step": 25, "labels": [0, 25, 100, 500], "marks": [3, 25, 500]}])],
    "ido": [SP(["Build 1 layer: 4 by 3 = 12 cubes.", "Put a second layer on top: 24."], ["Draw 1 layer as an array, 4 by 3.", "2 layers: 12 + 12 = 24."], "“The layers are all the same, so this is exact.”", [VOL(4, 3, 2)]),
            SP(["Make 1 layer of 8 cubes on the drawing.", "Stack 7 layers: count in 8s to 56."], ["Draw 7 rows of 8 dots: 56."], "“7 layers of about 8 is about 56. The slanted sides leave gaps.”", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, S3("hexagonal prism")]),
            SP(["Try to fill a cone, a ball and a box with cubes.", "Only the box fills with no gaps."], ["Draw the layers of each solid: only C has the same rectangle each time."], "“Same layer every time means exact.”", [S3("cone", "sphere", "rectangular prism"), VOL(3, 2, 2)])],
    "wedo": [SP(["Make 1 layer of 14 cubes.", "Picture 8 layers: 10 × 8 and 4 × 8."], ["Draw 8 rows of 14 squares. Split at 10.", "80 + 32 = 112."], "“8 layers of 14 is 112.”", [VOL(7, 2, 8), {"k": "array", "rows": 8, "cols": 14, "split": 10, "showTotal": True}]),
             SP(["Fill a cup with cubes.", "Pour rice in: it fills the gaps."], ["Draw square cubes in a cone outline. Shade the gaps."], "“The gaps are space too, so the real volume is greater.”", [S3("cone")]),
             SP(["Show 20 cubes: they fit in a hand.", "Show a 10 by 10 layer (100 cubes)."], ["Lunch box: about 20 by 15 = 300 in a layer, about 7 layers.", "About 2,000."], "“20 cubes is too small for a lunch box.”", [VOL(10, 10, 2, unit="cubes"), VOL(10, 10, 10, unit="cubes")]),
             SP(["Try to build a ball from cubes.", "The corners stick out and the gaps stay."], ["Draw a circle on squared paper. Shade the part squares."], "“Cubes cannot make a round shape exactly.”", [S3("sphere"), {"k": "grid", "cols": 6, "rows": 6}])],
    "youdo": [SP(["Build 1 layer: 5 by 2 = 10.", "Stack 3 layers: 30."], ["Draw 1 layer array, then write × 3."], "“3 layers of 10 is 30.”", [VOL(5, 2, 3)]),
              SP(["Make 5 towers of 6 cubes.", "Count in 6s: 30."], ["Draw 5 rows of 6 dots."], "“5 layers of about 6 is about 30.”", [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, S3("cylinder")]),
              SP(["Fill a box and a can with cubes.", "Only the can has gaps."], ["Circle the curved sides in the pictures."], "“Curved sides mean we can only estimate.”", [S3("cube", "rectangular prism", "cylinder")]),
              SP(["Make 1 layer of 12 cubes.", "Picture 9 layers: 10 × 9 and 2 × 9."], ["Draw 9 rows of 12. Split at 10.", "90 + 18 = 108."], "“9 layers of 12 is 108.”", [VOL(6, 2, 9), {"k": "array", "rows": 9, "cols": 12, "split": 10, "showTotal": True}]),
              SP(["Put a pencil case next to a 10 by 10 layer of cubes.", "About 5 layers fill it."], ["Draw the case: 1 layer about 100, 5 layers about 500."], "“5 cubes fit in a hand; 500 fit in a pencil case.”", [VOL(10, 10, 5, unit="cubes")]),
              SP(["Build A (3 by 3, 2 layers) and B (4 by 2, 2 layers).", "Count: 18 and 16."], ["Draw the layers: 9 + 9 and 8 + 8."], "“Count the cubes, not how long it looks.”", [VOL(3, 3, 2), VOL(4, 2, 2)]),
              SP(["Pour 4 cups of water (250 ml each) into a pitcher: 1,000.", "3 pitchers into the bucket: 3,000."], ["Bar model: 4 parts of 250 = 1,000. Then 3 parts of 1,000."], "“Find 1 pitcher first, then the bucket.”", [{"k": "barmodel", "mode": "equal", "groups": 3, "each": 1000, "total": 3000, "unit": "cm³"}, {"k": "jug", "value": 1000, "max": 1000, "step": 250, "unit": "ml"}]),
              SP(["Fill a can with cubes.", "Look at the gaps at the curved edge."], ["Draw square cubes in a circle. Shade the gaps."], "“The cubes leave gaps, so 40 is only about.”", [S3("cylinder")])],
    "exit": [SP(["Make 4 layers of 6 cubes.", "Count in 6s: 24."], ["Draw 4 rows of 6."], "“4 layers of 6 is about 24.”", [VOL(3, 2, 4)]),
             SP(["Fill a can with cubes, then pour in rice.", "The rice fills gaps: more space."], ["Shade the gaps in a drawing of a can with cubes."], "“The gaps are space, so the real volume is greater.”", [S3("cylinder")])],
}
for sec, cards in SUP.items():
    for i, (p, c) in enumerate(zip(L[sec], cards)):
        kw = dict(p["guide"].kw); kw["support"] = c
        if (sec, i) in ADD_T: kw["tools"] = ADD_T[(sec, i)]
        p["guide"] = gd(**kw)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 6 by 8.", steps=["Think 5 × 8 = 40.", "Add 1 more 8: 48."], point="6 × 8 is 5 eights and 1 more eight.",
       ell="Frame: “6 groups of 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 42 or 54. Response: “5 eights is 40. Add 8.”",
       tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
       support=SP(["Make 6 rows of 8 counters.", "Cover 1 row: 5 rows is 40. Add the last row."], ["Draw a 6 by 8 array. Split after 5 rows."], "“5 eights and 1 more eight.”", [{"k": "array", "rows": 6, "cols": 8}])),
    gd(intro="In this box we move a point 3 squares up.", steps=["Start at (4, 2).", "Up changes the second number: 2 + 3 = 5.", "Write (4, 5)."], point="Up and down change only the y number; across stays 4.",
       ell="Frame: “It moves 3 up. The new point is ___.”", tier2="Coordinate grid and a counter.", watch="Writing (7, 2). Response: “Up changes the second number.”",
       tools=[{"k": "coordgrid", "xmax": 8, "ymax": 8, "points": [[4, 2, "A"]]}],
       support=SP(["Put a counter on (4, 2).", "Slide it up 3 squares, counting each one."], ["Draw an arrow 3 squares up on the grid.", "Read the new point: (4, 5)."], "“Across first, then up. Only up changed.”", [{"k": "coordgrid", "xmax": 8, "ymax": 8, "points": [[4, 2, "A"], [4, 5, "B"]], "plot": True}])),
    gd(intro="In this box we round 463 to the nearest 10.", steps=["463 is between 460 and 470.", "Halfway is 465.", "463 is before halfway: 460."], point="Round to the ten that is closer on the number line.",
       ell="Frame: “463 is closer to ___.”", tier2="Number line 460 to 470.", watch="Writing 470 or 500. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": [460, 465, 470], "marks": [463]}],
       support=SP(["Build 463: 4 hundreds, 6 tens, 3 ones.", "3 ones is less than half a ten."], ["Draw 460 to 470. Mark 465 and 463."], "“Before halfway, so it rounds down to 460.”", [{"k": "numberline", "from": 460, "to": 470, "step": 1, "labels": "all", "marks": [463]}, {"k": "pvchart", "digits": 463}])),
    gd(intro="In this box we subtract 248 from 605.", steps=["Count up: 248 + 2 = 250.", "250 + 350 = 600, + 5 = 605.", "2 + 350 + 5 = 357."], point="The difference is the distance from 248 to 605.",
       ell="Frame: “From 248 to 605 is ___.”", tier2="Open number line.", watch="Writing 443 (smaller from bigger in each column). Response: “Count up to check.”",
       tools=[{"k": "column", "op": "-", "a": 605, "b": 248}, {"k": "numberline", "from": 248, "to": 605, "open": True, "jumps": [[248, 250, "+2"], [250, 600, "+350"], [600, 605, "+5"]]}],
       support=SP(["Build 605 with place value counters.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 248."], ["Open number line: 248, 250, 600, 605.", "2 + 350 + 5 = 357."], "“Exchanging keeps the value; the number line shows the distance.”", [{"k": "pvchart", "digits": 605}, {"k": "numberline", "from": 248, "to": 605, "open": True, "jumps": [[248, 250, "+2"], [250, 600, "+350"], [600, 605, "+5"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g


# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Volume is Grade 5 (5.MD.C.4)."
