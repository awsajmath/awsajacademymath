"""G1 · Introduction to parts and whole. WRM Y2 Summer Block 1 (Fractions) Step 1. Intervention lesson.
Sources: the step's teaching slides (part-whole models, the playground and the house: part or not a part, the bar model
whole 12 with parts 4 and 8, rebuild a tower from its parts) and worksheet (ice cream, bicycle table, bar model,
part-whole model, build a model from parts), plus its Guide D teaching guide. No fractions are named or written yet.
Pictures (defs/_yb32.py, svg.py): a plain house and tree as wholes, cube towers whose colors are the parts,
part-whole models and bar models. Test formats: circle all that apply, true or false, explain, a 2-step problem."""
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb15 import track, poly
from defs._yb16 import on_ruler
from defs._yb32 import house, tree, ctower, cubes_row
import svg

TF = choices(["True", "False"])
BL, RD, GR, YE = "#2f6fd1", "#e04a3a", "#3f9b3a", "#f2b705"
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
BAR = lambda w, p: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": p}
CU = lambda n: {"k": "cube", "count": n}
SENT = lambda: fr(f"The whole is {BOX}.") + fr(f"The parts are {BOX} and {BOX}.")

L = dict(
    id="G1_Introduction_to_parts_and_whole", warm_h=30, check_h=46,
    tools=["partwhole", "barmodel", "cube"],
    grade="Grade 1",
    title="Introduction to parts and whole",
    ican="I can find the whole and the parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 1",
    student_intro="In this lesson we will find the whole and its parts. The parts join to make the whole.",
    warm4=[
        W(big("9 + 5 ="), "14", "9 + 5 = ___", "Add facts", "fluency", calc=True),
        W(f'How long is the line?{vis(on_ruler(7, n=9, ppc=36))}{fr(BOX + " cm")}', "7 cm", "How long is the line?", "Length", "last month"),
        W(f'Count in 10s.{vis(track(["40", "50", "60", ""], w=74, h=60, fs=26))}', "70", "Count in 10s: 40, 50, 60, ___", "Place value", "last term"),
        W(f'Count the vertices.{vis(poly(5, r=50))}{fr(BOX + " vertices")}', "5 vertices", "Count the vertices of the shape.", "Shape", "last week"),
    ],
    prereq=[
        dict(q=f'Find the whole.{vis(svg.part_whole(10, [6, 4], r=26))}{fr(BOX)}', a="10", slide="Which number is the whole?"),
        dict(q=f'Put the cubes together. How many?{vis(cubes_row([(3, BL), (2, RD)], s=30, gap=24))}{fr(BOX)}', a="5", slide="3 cubes and 2 cubes. How many?"),
        dict(q=f'A slice is a ___ of the pizza.{choices(["part", "whole"])}', a="part", slide="A slice is a part or the whole of the pizza?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "a piece of the whole"), ("not a part", "not in the whole")],
        svg=house(),
        rule="The whole is all of it. A part is a piece inside the whole. The parts join to make the whole.",
        stem="If ___ is the whole, then ___ is a part.",
    ),
    ido=[
        dict(prompt="The house is the whole. Circle the parts of the house.", wide=True, svg=house(),
             work=choices(["door", "window", "tree", "roof", "car"]), a="door, window, roof",
             notes="Point to the whole house: “This is the whole.” Point to the door: “Is it in the whole? Yes. If the house is the whole, then the door is a part.” The tree and the car are not in the house: not a part."),
        dict(prompt="Look at the bar model. Complete.", svg=svg.bar_model([4, 8], whole=12, unit=26, h=60, fs=30), work=SENT(),
             a="The whole is 12. The parts are 4 and 8.",
             notes="The whole is on top: 12. The parts are under it: 4 and 8. SAY: “The parts join to make the whole.”"),
    ],
    wedo=[
        dict(prompt="The tree is the whole. Circle the parts of the tree.", svg=tree(),
             work=choices(["leaf", "trunk", "bird", "cloud"]), a="leaf, trunk",
             notes="Partners point: “Is it in the tree?” A bird flies away: not a part. A cloud is in the sky: not a part."),
        dict(prompt="Find the whole and the parts.", svg=svg.part_whole(15, [9, 6], r=36), work=fr(f"The whole is {BOX}."),
             a="The whole is 15. The parts are 9 and 6.",
             notes="ASK: “Which circle is the whole?” (the big one, 15). “Which are the parts?” (9 and 6)."),
        dict(prompt="Tiny says 4 is the whole. Is Tiny right?", svg=svg.bar_model([16, 4], whole=20, unit=14, h=56, fs=26),
             work=choices(["Yes", "No"]), a="No. 20 is the whole. 4 is a part.",
             notes="ASK: “Where is the whole on a bar model?” (on top). 20 is the whole. 4 and 16 are parts."),
    ],
    youdo=[
        dict(stars=1, prompt="The car is the whole. Circle the parts of the car.", work=choices(["wheel", "door", "house", "window"]), a="wheel, door, window"),
        dict(stars=1, prompt="Circle the whole.", svg=svg.part_whole(9, [5, 4], r=34), work=choices(["9", "5", "4"]), a="9"),
        dict(stars=1, prompt="Look at the bar model. Complete.", svg=svg.bar_model([7, 3], whole=10, unit=26, h=56, fs=28),
             work=fr(f"The whole is {BOX}."), a="10"),
        dict(stars=2, prompt="True or false?", work=big("The whole is all of it.") + TF, a="True"),
        dict(stars=2, prompt="Circle the greater part.", svg=svg.bar_model([16, 4], whole=20, unit=14, h=56, fs=26),
             work=choices(["4", "20", "16"]), a="16"),
        dict(stars=2, prompt="A hand is the whole. Circle all the parts.", work=choices(["finger", "thumb", "nail", "shoe"]), a="finger, thumb, nail"),
        dict(stars=3, prompt="Is the sun a part of the house? Explain.", work=choices(["Yes", "No"]) + '<div class="wline"></div>',
             a="No. The sun is not in the house. It is in the sky."),
        dict(stars=3, work=True, multistep=True,
             prompt="Sam builds a tower. It has 4 red cubes and 3 blue cubes. Then Sam adds 2 green cubes. How many cubes are in the whole tower?",
             a="4 + 3 = 7 · 7 + 2 = 9 cubes"),
    ],
    exit=[
        dict(prompt="Find the whole.", svg=svg.part_whole(7, [4, 3], r=26), work=fr(f"The whole is {BOX}."),
             a="The whole is 7. The parts are 4 and 3."),
        dict(prompt="The house is the whole. Circle the parts.", work=choices(["roof", "door", "ball", "window"]), a="roof, door, window"),
    ],
)

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 1 · Introduction to parts and whole"
L["guide_url"] = "https://drive.google.com/file/d/1YRIKPA3ZSEJ6Gi7lKYLspgWkLv8NGDI3/view"
L["guide"] = guide(
    one="A whole is made of parts, and the parts join to make the whole: “If ___ is the whole, then ___ is a part.”",
    dnm="a part must be inside the whole (the door is a part of the house; the tree outside is not). Do not name or write any fraction yet.",
    model="A cube tower snapped into colors; a part-whole model and a bar model (whole on top, parts underneath).",
    avoid="Naming fractions (half, quarter, “one out of two”): not this step.",
    strands=["add facts", "length", "count in 10s", "shape"],
    checks=["Point to the whole in a part-whole model.", "Join 3 cubes and 2 cubes.", "A slice is a part of a pizza."],
    gate="if students cannot point to the whole and the parts on a part-whole model, stay here. Run the TA pre-teach: a 6-cube tower, the whole is 6, the colors are the parts.",
    vocab=[("whole", "all of it"), ("part", "a piece of the whole"), ("not a part", "not in the whole")],
    words=["“What is the whole here?”", "“Is this a part of the whole? How do you know?”", "“If the house is the whole, what is a part?”",
           "“Which is the whole and which is the part on the model?”"],
    routine="See it, touch it, say it, write it: build the whole, hold a part, say the stem, fill the model. Choral, partner, alone.",
    route=["The house is the whole: part or not a part?", "Bar model: whole 12, parts 4 and 8.", "Build a 6-cube tower in 2 colors: snap it into parts and back."],
    ido_watch=["<b>Calls the tree a part</b>: “Is it in the house?”", "<b>Mixes up whole and part on the model</b>: “The whole is on top.”"],
    talk="Partner A points to the whole, partner B points to a part and says the stem. Swap.",
    wedo_watch=["<b>Agrees with Tiny</b> (4 is the whole): “Where is the whole on a bar model?”", "<b>Calls the whole a part</b>: “Which bar holds all of it?”"],
    stuck="Use a real object (an orange and one slice), then go back to the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and a part-whole mat on the tables.",
    skip="Protect: find the whole and the parts on a model. Leave the explain and tower problems for later.",
    exits=["Whole 7, parts 4 and 3. Shows: reads a part-whole model.", "Roof, door, window. Shows: a part is inside the whole."],
    show="Hold up a pencil case with pencils. “If the pencil case is the whole, what is a part?” “Is the teacher a part?”",
    stems="“If ___ is the whole, then ___ is a part.” · “___ is not a part.”",
    support="Cubes, a part-whole mat, real objects (an orange, a pencil case).")
L["warm_guide"] = warm_guide(["add facts", "length", "count in 10s", "shape"],
                             "Read the boxes aloud. Have cubes, a ruler and paper shapes on the table.")
L["learn_guide"] = gd(intro="In this lesson we will find the whole and its parts.",
    point="The whole is all of it; each part is a piece inside it. When we join all the parts we get the whole again.",
    ell="Pre-teach 2 words: whole (sweep both hands round all of it), part (point to one piece). Frame: “If ___ is the whole, then ___ is a part.”",
    student="“If the house is the whole, then the door is a part.” Choral, partner, alone.",
    tier2="Build a cube tower in 2 colors. Snap it apart (parts) and back together (whole).",
    watch="Students who call anything in the picture a part. Response: “Is it inside the whole?”")

finish(L, {
    "prereq": [
        N("In this problem we find the whole.", "In a part-whole model the whole is the big circle: it holds all the parts.", ["Find the big circle.", "It is joined to both parts.", "Write 10."],
          "Frame: “The whole is ___.”", "Part-whole mat with cubes.", "Circling 6. Response: “Which circle holds all of it?”", tools=[PW(10, [6, 4])],
          stuck="Gate: if this is not secure, run the TA pre-teach first."),
        N("In this problem we join 3 cubes and 2 cubes.", "Joining the parts makes the whole: 5.", ["Count 3.", "Count on 2: 4, 5.", "Write 5."], "Frame: “3 and 2 make ___.”",
          "Snap real cubes together.", "Writing 32. Response: “Join them. Count them all.”", tools=[CU(5)]),
        N("In this problem we say if a slice is a part or the whole.", "A slice is a piece of the pizza: a part.", ["The pizza is the whole.", "A slice is a piece.", "Circle part."],
          "Gesture: whole pizza with both hands, slice with one finger.", "Draw a pizza and shade a slice.", "Circling whole. Response: “Is a slice all of the pizza?”", tools=[PW("pizza", ["slice", "?"])]),
    ],
    "ido": [
        N("In this problem we find the parts of the house.", "A part must be inside the whole: the door, the windows and the roof are in the house; the tree and the car are not.",
          ["Point to the whole house.", "Ask of each word: is it in the house?", "Circle door, window, roof."], "Frame: “If the house is the whole, then the ___ is a part.”",
          "Point to each part in the picture as you read the word.", "Circling tree. Response: “Is the tree in the house?”", tools=[PW("house", ["door", "roof"])],
          say="“Is it in the whole?”", student="“The tree is not a part.”"),
        N("In this problem we read a bar model.", "The whole is the top bar (12); the parts are under it (4 and 8). The parts join to make the whole.",
          ["The whole is on top: 12.", "The parts are under it: 4 and 8.", "Write them."], "Frame: “The whole is ___.”", "Build 12 cubes: 4 and 8.",
          "Writing 4 as the whole. Response: “The whole is on top.”", tools=[BAR(12, [4, 8])], student="“The whole is 12. 4 is a part.”"),
    ],
    "wedo": [
        N("In this problem we find the parts of the tree.", "The leaves and the trunk are in the tree; a bird and a cloud are not.", ["The tree is the whole.", "Ask: is it in the tree?", "Circle leaf and trunk."],
          "Partners say the stem.", "Point to each part in the picture.", "Circling bird. Response: “Can it fly away? Then it is not a part.”", tools=[PW("tree", ["leaf", "trunk"])]),
        N("In this problem we read a part-whole model.", "The big circle is the whole (15); the small circles are the parts (9 and 6).", ["Whole: 15.", "Parts: 9 and 6.", "Write them."],
          "Frame: “The whole is ___.”", "Cubes: 9 and 6 make 15.", "Writing 9 as the whole. Response: “Which circle holds all of it?”", tools=[PW(15, [9, 6])]),
        N("In this problem we check Tiny: 4 is the whole.", "The whole is on top of a bar model: 20. 4 and 16 are parts.", ["Find the top bar: 20.", "4 is under it: a part.", "Circle No."],
          "Frame: “Tiny is not right because ___.”", "Build 20 with cubes: 16 and 4.", "Agreeing with Tiny. Response: “Is 4 all of it?”", tools=[BAR(20, [16, 4])]),
    ],
    "youdo": [
        N("In this problem we find the parts of a car.", "Wheels, doors and windows are in the car; a house is not.", ["1. The car is the whole.", "2. Ask: is it in the car?", "3. Circle wheel, door, window."],
          "Frame: “If the car is the whole, then the ___ is a part.”", "Show a toy car.", "Circling house. Response: “Is a house in a car?”", tell="“More than one is right.”", tools=[PW("car", ["wheel", "door"])]),
        N("In this problem we circle the whole.", "The big circle holds all of it: 9.", ["1. Find the big circle.", "2. It holds both parts.", "3. Circle 9."], "Frame: “The whole is ___.”",
          "Part-whole mat.", "Circling 5. Response: “Which circle holds all of it?”", tell="“The whole holds all the parts.”", tools=[PW(9, [5, 4])]),
        N("In this problem we find the whole on a bar model.", "The top bar is the whole: 10. 7 and 3 are the parts.", ["1. Look at the top bar.", "2. It is 10.", "3. Write 10."],
          "Frame: “The whole is ___.”", "Cubes: 7 and 3.", "Writing 7. Response: “The whole is on top.”", tell="“The whole is on top.”", tools=[BAR(10, [7, 3])]),
        N("In this problem we decide true or false: the whole is all of it.", "Yes: the whole is all of it, the parts are pieces of it. True.", ["1. Read it.", "2. Think: whole = all of it.", "3. Circle True."],
          "Frame: “It is true because ___.”", "Show a tower: all of it.", "Circling False. Response: “What is the whole?”", tell="“Think about the tower.”", tools=[CU(6)]),
        N("In this problem we circle the greater part.", "The parts are 16 and 4. 16 is the greater part. 20 is the whole, not a part.", ["1. Find the parts: 16 and 4.", "2. 16 is more.", "3. Circle 16."],
          "Frame: “The greater part is ___.”", "Cubes: 16 and 4.", "Circling 20. Response: “20 is the whole. Which part is greater?”", tell="“Look at the parts only.”", tools=[BAR(20, [16, 4])]),
        N("In this problem we circle all the parts of a hand.", "Fingers, a thumb and nails are in the hand; a shoe is not.", ["1. The hand is the whole.", "2. Ask: is it in my hand?", "3. Circle finger, thumb, nail."],
          "Point to your own hand as you read each word.", "Look at your own hand.", "Circling shoe. Response: “Is a shoe in your hand?”", tell="“More than one is right.”",
          tools=[PW("hand", ["finger", "thumb"])], reveals="Knows a part belongs to the whole."),
        N("In this problem we explain if the sun is a part of the house.", "The sun is not inside the house, so it is not a part.", ["1. The house is the whole.", "2. Is the sun in the house? No.", "3. Circle No. Write why."],
          "Frame: “The sun is not a part because ___.”", "Look at the house picture.", "Circling Yes (it is in the picture). Response: “Is it in the house?”",
          tell="“Use the word whole.”", tools=[PW("house", ["door", "roof"])], reveals="Explains what makes a part."),
        N("In this problem we find the whole tower.", "The parts are 4, 3 and 2 cubes. Join them: 4 + 3 = 7, 7 + 2 = 9.", ["1. 4 + 3 = 7.", "2. 7 + 2 = 9.", "3. Write 9 cubes."],
          "Frame: “The whole tower has ___ cubes.”", "Build it with cubes on the grid.", "Writing 7 (forgets the green). Response: “What did Sam add?”",
          tell="“2 steps. Use the grid.”", tools=[PW("?", [4, 3, 2]), CU(9)], reveals="Joins 3 parts."),
    ],
    "exit": [
        N("In this problem we read a part-whole model.", "Whole 7; parts 4 and 3.", ["Whole: 7.", "Parts: 4 and 3."], "Read the prompt aloud once.", "No help: this is the check.",
          "Writing 4 as the whole. Note it.", tools=[PW(7, [4, 3])], reveals="Reads a part-whole model."),
        N("In this problem we circle the parts of the house.", "Roof, door, window are in the house; a ball is not.", ["Ask: is it in the house?", "Circle roof, door, window."],
          "Frame: “The ___ is a part.”", "Picture of the house allowed.", "Circling ball. Note it.", tools=[PW("house", ["roof", "door"])], reveals="A part is inside the whole."),
    ],
})
