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
def car_pic():
    """the car (the whole): the flat car picture, big (assets/pictures/automobile.svg)."""
    import pictures
    return svg._svg(240, 240, pictures.draw("automobile", 120, 120, 230))


def pizza_pic():
    """a whole pizza in 8 slices, with 1 slice pulled out a little (a slice is a part of the pizza)."""
    import math
    cx, cy, r = 130, 120, 100
    b = ""
    for i in range(8):
        a0, a1 = math.radians(i * 45 - 90), math.radians(i * 45 - 45)
        dx, dy = (14 * math.cos((a0 + a1) / 2), 14 * math.sin((a0 + a1) / 2)) if i == 1 else (0, 0)
        x0, y0, x1, y1 = cx + dx + r * math.cos(a0), cy + dy + r * math.sin(a0), cx + dx + r * math.cos(a1), cy + dy + r * math.sin(a1)
        b += (f'<path d="M{cx + dx:.1f} {cy + dy:.1f} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="#f2c14e" stroke="#c98a2b" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M{cx + dx:.1f} {cy + dy:.1f} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="none" stroke="#222" stroke-width="2.4" stroke-linejoin="round"/>')
        for k in (0.45, 0.72):                      # 2 red toppings on each slice
            am = (a0 + a1) / 2 + (0.18 if k > 0.5 else -0.15)
            b += f'<circle cx="{cx + dx + k * r * math.cos(am):.1f}" cy="{cy + dy + k * r * math.sin(am):.1f}" r="8" fill="#c0392b" stroke="#222" stroke-width="1.5"/>'
    return svg._svg(260, 240, b)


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
        dict(q=f'Which number is the whole?{vis(svg.part_whole(10, [6, 4], r=26))}{fr(BOX)}', a="10", slide="Which number is the whole?"),
        dict(q=f'Put the cubes together. How many?{vis(cubes_row([(3, BL), (2, RD)], s=30, gap=24))}{fr(BOX)}', a="5", slide="3 cubes and 2 cubes. How many?"),
        dict(q=f'Circle the word. A slice is a ___ of the pizza.{vis(pizza_pic())}{choices(["part", "whole"])}', a="part", slide="A slice is a part or the whole of the pizza?"),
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
        dict(prompt="Which number is the whole?", svg=svg.part_whole(15, [9, 6], r=36), work=fr(f"The whole is {BOX}."),
             a="The whole is 15. The parts are 9 and 6.",
             notes="ASK: “Which circle is the whole?” (the big one, 15). “Which are the parts?” (9 and 6)."),
        dict(prompt="Badr says 4 is the whole. Is Badr right? Circle Yes or No.", svg=svg.bar_model([16, 4], whole=20, unit=14, h=56, fs=26),
             work=choices(["Yes", "No"]), a="No. 20 is the whole. 4 is a part.",
             notes="ASK: “Where is the whole on a bar model?” (on top). 20 is the whole. 4 and 16 are parts."),
    ],
    youdo=[
        dict(stars=1, prompt="The car is the whole. Circle the parts of the car.", svg=car_pic(), work=choices(["wheel", "door", "house", "window"]), a="wheel, door, window"),
        dict(stars=1, prompt="Circle the whole.", svg=svg.part_whole(9, [5, 4], r=34), work=choices(["9", "5", "4"]), a="9"),
        dict(stars=1, prompt="Look at the bar model. Which number is the whole?", svg=svg.bar_model([7, 3], whole=10, unit=26, h=56, fs=28),
             work=fr(f"The whole is {BOX}."), a="10"),
        dict(stars=2, prompt="Circle True or False.", work=big("The whole is all of it.") + TF, a="True"),
        dict(stars=2, prompt="Circle the greater part.", svg=svg.bar_model([16, 4], whole=20, unit=14, h=56, fs=26),
             work=choices(["4", "20", "16"]), a="16"),
        dict(stars=2, prompt="A hand is the whole. Circle all the parts.", work=choices(["finger", "thumb", "nail", "shoe"]), a="finger, thumb, nail"),
        dict(stars=3, prompt="Is the sun a part of the house? Circle Yes or No. Explain why.", work=choices(["Yes", "No"]) + '<div class="wline"></div>',
             a="No. The sun is not in the house. It is in the sky."),
        dict(stars=3, work=True, multistep=True,
             prompt="Saad builds a tower. It has 4 red cubes and 3 blue cubes. Then Saad adds 2 green cubes. How many cubes are in the whole tower?",
             a="4 + 3 = 7 · 7 + 2 = 9 cubes"),
    ],
    exit=[
        dict(prompt="Which number is the whole?", svg=svg.part_whole(7, [4, 3], r=26), work=fr(f"The whole is {BOX}."),
             a="The whole is 7. The parts are 4 and 3."),
        dict(prompt="The house is the whole. Circle the parts.", svg=house(0.6), work=choices(["roof", "door", "ball", "window"]), a="roof, door, window"),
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
    gate="if students cannot point to the whole and the parts on a part-whole model, stay here. Run the instructional assistant pre-teach: a 6-cube tower, the whole is 6, the colors are the parts.",
    vocab=[("whole", "all of it"), ("part", "a piece of the whole"), ("not a part", "not in the whole")],
    words=["“What is the whole here?”", "“Is this a part of the whole? How do you know?”", "“If the house is the whole, what is a part?”",
           "“Which is the whole and which is the part on the model?”"],
    routine="See it, touch it, say it, write it: build the whole, hold a part, say the stem, fill the model. Choral, partner, alone.",
    route=["The house is the whole: part or not a part?", "Bar model: whole 12, parts 4 and 8.", "Build a 6-cube tower in 2 colors: snap it into parts and back."],
    ido_watch=["<b>Calls the tree a part</b>: “Is it in the house?”", "<b>Mixes up whole and part on the model</b>: “The whole is on top.”"],
    talk="Partner A points to the whole, partner B points to a part and says the stem. Swap.",
    wedo_watch=["<b>Agrees with Badr</b> (4 is the whole): “Where is the whole on a bar model?”", "<b>Calls the whole a part</b>: “Which bar holds all of it?”"],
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
    ell="Pre-teach 2 words: whole (sweep both hands around all of it), part (point to one piece). Frame: “If ___ is the whole, then ___ is a part.”",
    student="“If the house is the whole, then the door is a part.” Choral, partner, alone.",
    tier2="Build a cube tower in 2 colors. Snap it apart (parts) and back together (whole).",
    watch="Students who call anything in the picture a part. Response: “Is it inside the whole?”")

finish(L, {
    "prereq": [
        N("In this problem we find the whole.", "In a part-whole model the whole is the big circle: it holds all the parts.", ["Find the big circle.", "It is joined to both parts.", "Write 10."],
          "Frame: “The whole is ___.”", "Part-whole mat with cubes.", "Circling 6. Response: “Which circle holds all of it?”", tools=[PW(10, [6, 4])],
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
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
        N("In this problem we check Badr: 4 is the whole.", "The whole is on top of a bar model: 20. 4 and 16 are parts.", ["Find the top bar: 20.", "4 is under it: a part.", "Circle No."],
          "Frame: “Badr is not right because ___.”", "Build 20 with cubes: 16 and 4.", "Agreeing with Badr. Response: “Is 4 all of it?”", tools=[BAR(20, [16, 4])]),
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
          "Frame: “The whole tower has ___ cubes.”", "Build it with cubes on the grid.", "Writing 7 (forgets the green). Response: “What did Saad add?”",
          tell="“2 steps. Use the grid.”", tools=[PW("?", [4, 3, 2]), CU(9)], reveals="Joins 3 parts."),
    ],
    "exit": [
        N("In this problem we read a part-whole model.", "Whole 7; parts 4 and 3.", ["Whole: 7.", "Parts: 4 and 3."], "Read the prompt aloud once.", "No help: this is the check.",
          "Writing 4 as the whole. Note it.", tools=[PW(7, [4, 3])], reveals="Reads a part-whole model."),
        N("In this problem we circle the parts of the house.", "Roof, door, window are in the house; a ball is not.", ["Ask: is it in the house?", "Circle roof, door, window."],
          "Frame: “The ___ is a part.”", "Picture of the house allowed.", "Circling ball. Note it.", tools=[PW("house", ["roof", "door"])], reveals="A part is inside the whole."),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)

HOUSE_PW = {"k": "partwhole", "whole": "house", "parts": ["door", "window", "roof"]}
HAND = lambda n: {"k": "counters", "n": n}


def WORDS(whole, yes, no):
    return SUP([f"Use a real {whole} or a toy {whole} if you have one.", f"Touch each part: {', '.join(yes)}.", f"Ask: “Is the {no} inside the {whole}?” No: not a part."],
               [f"Draw a big loop for the {whole}.", "Draw or write each part inside the loop.", f"Draw the {no} outside the loop."],
               f"“A part is inside the whole. The {no} is not in the {whole}, so it is not a part.”",
               [{"k": "partwhole", "whole": whole, "parts": yes[:4]}])


def PWS(w, a, b, find="whole"):
    return SUP([f"Make a tower of {a} cubes in one color and {b} cubes in another.", f"Snap them together: the whole tower is {w}.", "Snap it apart: the 2 colors are the parts."],
               ["Draw a part-whole model.", f"Write {w} in the big circle (the whole).", f"Write {a} and {b} in the small circles (the parts)."],
               f"“The parts join to make the whole: {a} and {b} make {w}.”", [PW(w, [a, b]), CU(w)])


def BARS(w, a, b):
    return SUP([f"Lay a cube train of {w} cubes on top.", f"Under it, lay {a} cubes and {b} cubes in 2 colors.", "The 2 trains under it are as long as the top train."],
               [f"Draw a long bar and write {w} in it.", f"Draw 2 bars under it: {a} and {b}.", "The top bar is the whole; the bars under it are the parts."],
               f"“The whole is on top. The parts under it join to make {w}.”", [BAR(w, [a, b]), CU(w)])


add_support(L, {
    "prereq": [PWS(10, 6, 4), PWS(5, 3, 2),
               SUP(["Use a paper plate as a pizza.", "Cut out 1 slice.", "Is the slice all of the pizza? No: a part."],
                   ["Draw a circle pizza with lines for slices.", "Shade 1 slice: it is a part."], "“The whole pizza is all of it. A slice is a part.”",
                   [{"k": "partwhole", "whole": "pizza", "parts": ["slice", "slice"]}])],
    "ido": [WORDS("house", ["door", "window", "roof"], "tree"), BARS(12, 4, 8)],
    "wedo": [WORDS("tree", ["leaf", "trunk"], "bird"), PWS(15, 9, 6), BARS(20, 16, 4)],
    "youdo": [WORDS("car", ["wheel", "door", "window"], "house"), PWS(9, 5, 4), BARS(10, 7, 3),
              SUP(["Build a tower of 6 cubes.", "Hold all of it: the whole.", "Snap off 2 cubes: a part, not all of it."],
                  ["Draw a tower.", "Ring all of it: the whole.", "Ring 2 cubes: a part."], "“The whole is all of it. A part is only a piece.”", [CU(6)]),
              BARS(20, 16, 4), WORDS("hand", ["finger", "thumb", "nail"], "shoe"), WORDS("house", ["door", "window", "roof"], "sun"),
              SUP(["Build 4 red cubes.", "Snap on 3 blue cubes: 7.", "Snap on 2 green cubes: 9."],
                  ["Draw a part-whole model with 3 parts: 4, 3, 2.", "4 + 3 = 7, then 7 + 2 = 9.", "Write 9 in the whole."],
                  "“Every part goes into the whole tower: 4, 3 and 2 make 9.”", [PW("?", [4, 3, 2]), BAR(9, [4, 3, 2])])],
    "exit": [PWS(7, 4, 3), WORDS("house", ["roof", "door", "window"], "ball")],
})
L["warm4_guides"] = [
    gd(intro="In this box we add 9 and 5.", steps=["9 needs 1 to make 10.", "Take 1 from 5: 4 left.", "10 + 4 = 14."],
       point="We make 10 first because 10 and a number are easy to add: 9 + 5 is the same as 10 + 4.", ell="Frame: “9 and 5 make 14.”",
       tier2="9 counters and 5 counters on 2 ten frames.", watch="Writing 13. Response: “Count on 5 from 9.”",
       tools=[{"k": "tenframe", "count": 9, "count2": 5}],
       support=SUP(["Put 9 counters on a ten frame and 5 on another.", "Move 1 counter to fill the first frame.", "10 and 4: 14."],
                   ["Draw a number line from 9.", "Jump 1 to 10, then 4 to 14."], "“Make 10 first. 10 and 4 is 14.”",
                   [{"k": "numberline", "from": 5, "to": 15, "marks": [9, 14], "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}])),
    gd(intro="In this box we measure a line in cm.", steps=["The line starts at 0.", "Read where it ends: 7.", "Write 7 cm."],
       point="The line starts at 0, so the number at the end tells how many cm long it is.", ell="Frame: “The line is 7 cm long.”",
       tier2="Lay 7 cm cubes along a 7 cm strip.", watch="Starting the count at 1. Response: “Start at 0.”",
       tools=[{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}],
       support=SUP(["Put a 7 cm strip on a real ruler at 0.", "Count the cm spaces: 7."], ["Draw jumps along the ruler from 0.", "1 jump for each cm: 7 jumps."],
                   "“We count the spaces, not the lines: 7 spaces is 7 cm.”", [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}])),
    gd(intro="In this box we count in 10s.", steps=["Say 40, 50, 60.", "The next ten is 70."],
       point="Each step adds 1 ten, so the tens digit goes up by 1: 60, then 70.", ell="Frame: “After 60 comes 70.”",
       tier2="Lay ten rods and count them in 10s.", watch="Writing 61. Response: “We count in 10s.”",
       tools=[{"k": "hundred", "multiples": 10}],
       support=SUP(["Lay 4 ten rods: 40.", "Add 1 rod at a time: 50, 60, 70."], ["Draw a number line in 10s.", "Jump 40, 50, 60, 70."],
                   "“One more ten each time: 60 and 10 more is 70.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
    gd(intro="In this box we count the vertices.", steps=["Put a finger on one corner.", "Count each corner once.", "Write 5."],
       point="A vertex is a corner where 2 sides meet, so we count every corner once: 5.", ell="Frame: “The shape has 5 vertices.”",
       tier2="Put a counter on each corner.", watch="Counting a corner twice (6). Response: “Mark where you start.”",
       tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}],
       support=SUP(["Use a paper pentagon.", "Put a counter on each corner.", "Count the counters: 5."], ["Dot each corner on the picture.", "Count the dots: 5."],
                   "“A vertex is a corner. Dot each one once.”", [{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [9, 14], "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}],
        [{"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}],
        [{"k": "hundred", "multiples": 10}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["vertices"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["pentagon"]}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole"}, {"k": "cube", "count": 10}],
        [{"k": "partwhole", "whole": 5, "parts": [3, 2]}, {"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole"}, {"k": "cube", "count": 5}],
        [{"k": "partwhole", "whole": "pizza", "parts": ["slice", "?"]}, {"k": "partition", "shape": "circle", "parts": 4, "shade": 1}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": "house", "parts": ["door", "roof"]}, {"k": "shapepicture", "picture": "house", "mode": "describe"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, 8]}, {"k": "partwhole", "whole": 12, "parts": [2, 10]}, {"k": "cube", "count": 12}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": "tree", "parts": ["leaf", "trunk"]}, {"k": "shapepicture", "picture": "tree", "mode": "describe"}],
        [{"k": "partwhole", "whole": 15, "parts": [9, 6]}, {"k": "partmat", "whole": 15, "parts": [9, 6], "start": "whole"}, {"k": "cube", "count": 15}],
        [{"k": "partwhole", "whole": 20, "parts": [2, 18]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [16, 4]}, {"k": "cube", "count": 20}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": "car", "parts": ["wheel", "door"]}, {"k": "shapepicture", "picture": "car", "mode": "describe"}],
        [{"k": "partwhole", "whole": 9, "parts": [5, 4]}, {"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole"}, {"k": "cube", "count": 9}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "partwhole", "whole": 10, "parts": [2, 8]}, {"k": "cube", "count": 10}],
        [{"k": "partwhole", "whole": 6, "parts": [2, 4]}, {"k": "cube", "count": 6}],
        [{"k": "partwhole", "whole": 20, "parts": [2, 18]}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [16, 4]}, {"k": "cube", "count": 20}],
        [{"k": "partwhole", "whole": "hand", "parts": ["finger", "thumb"]}, {"k": "fingers", "n": 5}],
        [{"k": "partwhole", "whole": "house", "parts": ["door", "roof"]}, {"k": "shapepicture", "picture": "house", "mode": "describe"}],
        [{"k": "partwhole", "whole": "?", "parts": [4, 3, 2]}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, 3, 2]}, {"k": "cube", "count": 9}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 7, "parts": [4, 3]}, {"k": "partmat", "whole": 7, "parts": [4, 3], "start": "whole"}, {"k": "cube", "count": 7}],
        [{"k": "partwhole", "whole": "house", "parts": ["roof", "door"]}, {"k": "shapepicture", "picture": "house", "mode": "describe"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [9, 14], "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "start": 0, "end": 7}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "pencil", "len": 7, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "multiples": 10}),
        ({"k": "shapes2d", "shape": "pentagon", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["vertices"]}),
    ],
    "prereq": [
        ({"k": "partmat", "whole": 10, "parts": [6, 4], "start": "whole"}, {"k": "partwhole", "whole": 10, "parts": [6, 4]}),
        ({"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole"}, {"k": "partwhole", "whole": 5, "parts": [3, 2]}),
        ({"k": "partition", "shape": "circle", "parts": 4, "shade": 1}, {"k": "partwhole", "whole": "pizza", "parts": ["slice", "slice"]}),
    ],
    "ido": [
        ({"k": "partwhole", "whole": "house", "parts": ["door", "window", "roof"]}, {"k": "partwhole", "whole": "house", "parts": ["door", "roof"]}),
        ({"k": "cube", "count": 12}, {"k": "barmodel", "mode": "partwhole", "whole": 12, "parts": [4, 8]}),
    ],
    "wedo": [
        ({"k": "partwhole", "whole": "tree", "parts": ["leaf", "trunk"]}, {"k": "shapepicture", "picture": "tree", "mode": "describe"}),
        ({"k": "partmat", "whole": 15, "parts": [9, 6], "start": "whole"}, {"k": "partwhole", "whole": 15, "parts": [9, 6]}),
        ({"k": "cube", "count": 20}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [16, 4]}),
    ],
    "youdo": [
        ({"k": "partwhole", "whole": "car", "parts": ["wheel", "door", "window"]}, {"k": "partwhole", "whole": "car", "parts": ["wheel", "door"]}),
        ({"k": "partmat", "whole": 9, "parts": [5, 4], "start": "whole"}, {"k": "partwhole", "whole": 9, "parts": [5, 4]}),
        ({"k": "cube", "count": 10}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, 3]}),
        ({"k": "cube", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [2, 4]}),
        ({"k": "cube", "count": 20}, {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [16, 4]}),
        ({"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "hand", "parts": ["finger", "thumb", "nail"]}),
        ({"k": "partwhole", "whole": "house", "parts": ["door", "window", "roof"]}, {"k": "partwhole", "whole": "house", "parts": ["door", "roof"]}),
        ({"k": "cube", "count": 9}, {"k": "partwhole", "whole": "?", "parts": [4, 3, 2]}),
    ],
    "exit": [
        ({"k": "partmat", "whole": 7, "parts": [4, 3], "start": "whole"}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}),
        ({"k": "partwhole", "whole": "house", "parts": ["roof", "door", "window"]}, {"k": "partwhole", "whole": "house", "parts": ["roof", "door"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 5 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 9, 'count2': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'start': 0, 'end': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 vertices', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, 2]}),
        dict(mode='tap', card='word', prompt='Point to the right word.', choices=['part', 'whole'], answer='part', correct_when='Points to or taps part: part', tool={'k': 'partwhole', 'whole': 'pizza', 'parts': ['slice', '?']}),
    ],
    "ido": [
        dict(mode='tap', card='word', prompt='Point to the parts of the house.', choices=['door', 'window', 'tree', 'roof', 'car'], answers=['door', 'window', 'roof'], correct_when='Points to door, window, roof', tool={'k': 'partwhole', 'whole': 'house', 'parts': ['door', 'roof']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The whole is ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'The parts are ___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'The parts are 4 and ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 12, 4 and 8 (or holds up the cards): The whole is 12. The parts are 4 and 8.', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 12, 'parts': [4, 8]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the parts of the tree.', choices=['leaf', 'trunk', 'bird', 'cloud'], answers=['leaf', 'trunk'], correct_when='Points to leaf, trunk', tool={'k': 'partwhole', 'whole': 'tree', 'parts': ['leaf', 'trunk']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): The whole is 15. The parts are 9 and 6.', tool={'k': 'partwhole', 'whole': 15, 'parts': [9, 6]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Badr right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 20 is the whole. 4 is a part.', tool={'k': 'partwhole', 'whole': 20, 'parts': [2, 18]}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the parts of the car.', choices=['wheel', 'door', 'house', 'window'], answers=['wheel', 'door', 'window'], correct_when='Points to wheel, door, window', tool={'k': 'partwhole', 'whole': 'car', 'parts': ['wheel', 'door']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 5, 4], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, 4]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [7, 3]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True', tool={'k': 'partwhole', 'whole': 6, 'parts': [2, 4]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[4, 20, 16], answer=16, correct_when='Points to or taps 16: 16', tool={'k': 'partwhole', 'whole': 20, 'parts': [2, 18]}),
        dict(mode='tap', card='word', prompt='Point to all the parts.', choices=['finger', 'thumb', 'nail', 'shoe'], answers=['finger', 'thumb', 'nail'], correct_when='Points to finger, thumb, nail', tool={'k': 'partwhole', 'whole': 'hand', 'parts': ['finger', 'thumb']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is the sun a part of the house?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The sun is not in the house. It is in the sky.', tool={'k': 'partwhole', 'whole': 'house', 'parts': ['door', 'roof']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 4 + 3 = 7 · 7 + 2 = 9 cubes', tool={'k': 'partwhole', 'whole': '?', 'parts': [4, 3, 2]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): The whole is 7. The parts are 4 and 3.', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, 3]}),
        dict(mode='tap', card='word', prompt='Point to the parts.', choices=['roof', 'door', 'ball', 'window'], answers=['roof', 'door', 'window'], correct_when='Points to roof, door, window', tool={'k': 'partwhole', 'whole': 'house', 'parts': ['roof', 'door']}),
    ],
})
