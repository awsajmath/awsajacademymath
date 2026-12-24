"""Kindergarten · Compare mass.
Sources: WRM Y1 Spring Block 5 (Mass and volume) Step 3 teaching slides, worksheet, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Objects are measured in cubes on a level scale; more cubes is heavier, fewer cubes is
lighter; "how much heavier?" is the difference (9 - 3 = 6). Same unit (cubes) every time; no grams yet. CCSS test
type added (gaps_by_lesson.md, MD Q1/Q2): "Circle all the words for the ___" in You Do. Pictures are our own: a level
seesaw with an object and a tower of cubes in 5s. Year build yb52 (24 Nov)."""
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, pick, choices, TF, wq, Wm, nc, svg, labeled,
                        cube_scale, scales_ab, balance, thing, SC, CT, NT, CMP)
from defs._yb38 import teen, domino, towers
from defs.k_number_bonds_to_10 import wshapes
from lessons import _gd as _gd0


def pair(a, sa, b, sb, W_=290):
    """two cube scales whose objects are drawn at their own sizes (a big light balloon beside a small heavy object)."""
    return labeled([cube_scale(*a, s=sa, W_=W_, cube=26), cube_scale(*b, s=sb, W_=W_, cube=26)], gap=30)


TW = lambda na, a, nb, b: {"k": "unitmeasure", "mode": "height", "items": [{"name": na, "len": a, "color": "red"}, {"name": nb, "len": b, "color": "blue"}],
                           "unit": "cubes", "units": True}

HL = choices(["heavier", "lighter"])
WORDS = '<p class="frame">' + pick("heavy", "light", "large", "small") + '</p>'


def one(kind, s=150):
    return nc(svg._svg(s + 20, s + 10, thing(kind, (s + 20) / 2, s + 4, s)))


def three(a, b, c, s=64):
    return labeled([cube_scale(*a, s=s, W_=250, cube=24, fs=26), cube_scale(*b, s=s, W_=250, cube=24, fs=26),
                    cube_scale(*c, s=s, W_=250, cube=24, fs=26)], gap=18)


WARM4 = [
    Wm(wq("Add.", domino(3, 2), "3 + 2 = {B}"), "5", "3 + 2 = ___", "Add within 5", "fluency"),
    Wm(wq("Circle the triangle.", wshapes("circle", "tri", "square")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("Write the number.", teen(16, cell=30, gap=20), "{B}"), "16", "10 and 6 make ___", "Teen numbers", "last month"),
    Wm(wq("Find the difference.", towers(8, 5, s=24, nums=True), "{B}"), "3", "8 cubes and 5 cubes. The difference is ___.", "Difference", "last term"),
]

L = dict(
    id="K_Compare_mass", warm_h=30, check_h=48,
    tools=["scale", "cube", "counters", "numbertrack"],
    grade="Kindergarten",
    title="Compare mass",
    ican="I can measure mass in cubes. I can say which is heavier and which is lighter.",
    ccss="K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 5 · Step 3",
    prereq=[
        dict(q=wq("Count the cubes.", cube_scale("apple", 6, s=80, lab=False, cube=26, W_=280), "{B} cubes"), a="6",
             slide="The apple balances the cubes. How many cubes?"),
        dict(q=wq("Circle the bigger number.") + choices(["5", "8"]), a="8", slide="Which is bigger: 5 or 8?"),
        dict(q=wq("Circle the heavier one.", balance("book", "pencil", "left", s=70, W=300)) + choices(["book", "pencil"]), a="book",
             slide="Which side went down? Which is heavier?"),
    ],
    intro=dict(
        vocab=[("mass", "how heavy something is"), ("heavier", "more cubes"), ("lighter", "fewer cubes")],
        svg=scales_ab(("apple", 5), ("orange", 7), s=80),
        rule="Count the cubes on each scale. More cubes is heavier. Fewer cubes is lighter.",
        stem="The ___ is heavier than the ___. The ___ is lighter than the ___.",
    ),
    ido=[
        dict(prompt="The apple is ___ than the orange. Circle the word.", svg=scales_ab(("apple", 5), ("orange", 7)), work=HL, a="lighter",
             notes="Apple 5 cubes, orange 7 cubes. 5 is less than 7, so the apple is lighter."),
        dict(prompt="Circle the heavier one.", svg=scales_ab(("pear", 4), ("crayon", 1)), work=choices(["pear", "crayon"]), a="the pear",
             notes="Pear 4 cubes, crayon 1 cube. 4 is more, so the pear is heavier."),
        dict(prompt="How much heavier is the book?", svg=scales_ab(("ball", 3), ("book", 9)), work=big("9 − 3 = {B} cubes"), a="6",
             notes="Line up the towers: the book has 6 more cubes. 9 − 3 = 6."),
    ],
    wedo=[
        dict(prompt="Circle the heavier one.", svg=scales_ab(("car", 8), ("ball", 3)), work=choices(["car", "ball"]), a="the car"),
        dict(prompt="Bilal says: “The balloon is heavier. It is bigger.” Circle True or False.", svg=pair(("balloon", 2), 165, ("apple", 5), 55, W_=350),
             work=TF, a="False. 2 cubes is fewer: the balloon is lighter."),
        dict(prompt="Order from lightest to heaviest. Write the letters.", wide=True, svg=three(("pear", 4), ("apple", 5), ("crayon", 2)),
             work=fr("lightest {S} {S} {S} heaviest"), a="C, A, B"),
        dict(prompt="The ball is heavier than the apple. Draw cubes for the ball.",
             svg=labeled([cube_scale("apple", 4, s=80, W_=300), cube_scale("ball", None, s=80, W_=300)], gap=30), a="5 or more cubes (more than 4)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the heavier one.", svg=scales_ab(("apple", 6), ("pear", 2)), work=choices(["apple", "pear"]), a="the apple"),
        dict(stars=1, prompt="Circle the lighter one.", svg=scales_ab(("book", 8), ("crayon", 1)), work=choices(["book", "crayon"]), a="the crayon"),
        dict(stars=1, prompt="Count the cubes.", svg=cube_scale("car", 7, lab=False), work=big("{B} cubes"), a="7"),
        dict(stars=2, prompt="The can is ___ than the bottle. Circle the word.", svg=scales_ab(("can", 3), ("bottle", 6)), work=HL, a="lighter"),
        dict(stars=2, prompt="How much heavier is the melon?", svg=scales_ab(("ball", 2), ("melon", 7)), work=big("7 − 2 = {B} cubes"), a="5"),
        dict(stars=2, prompt="Khawla says: “The balloon is heavier. It is bigger.” Circle True or False.", svg=pair(("balloon", 1), 165, ("ball", 4), 55, W_=350),
             work=TF, a="False. The balloon is 1 cube; the ball is 4 cubes."),
        dict(stars=3, prompt="The pear is lighter than the orange. Draw cubes for the pear.",
             svg=labeled([cube_scale("orange", 6, s=80, W_=300), cube_scale("pear", None, s=80, W_=300)], gap=30), a="1 to 5 cubes (fewer than 6)"),
        dict(stars=3, prompt="Circle all the words for the crayon.", svg=one("crayon", s=130), work=WORDS, a="light, small"),
    ],
    exit=[
        dict(wide=True, prompt="The ball is ___ than the book. Circle the word.", svg=scales_ab(("ball", 4), ("book", 8), s=80), work=HL, a="lighter"),
        dict(wide=True, prompt="How much heavier is the book?", svg=scales_ab(("ball", 4), ("book", 8), s=80), work=big("8 − 4 = {B} cubes"), a="4"),
    ],
)
L["student_intro"] = "In this lesson we will measure mass in cubes. More cubes is heavier. Fewer cubes is lighter."
finish_warm(L, WARM4, "Give cubes for boxes 1, 3 and 4; give real shapes to trace for box 2.")

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 5 · Step 3 · Compare mass"
L["guide_url"] = "https://drive.google.com/file/d/1I1Bzdtin239ojvrC8YaXJ4auOoApSvnb/view"
L["guide"] = guide(
    one="We measure 2 objects in the same cubes and compare the numbers: more cubes is heavier, fewer cubes is lighter: “The ___ is heavier / lighter than the ___.”",
    dnm="count the cubes, do not judge by size. Both objects must be measured in the same cubes. How much heavier is the difference: 9 − 3 = 6.",
    model="Two level scales side by side, each with a cube tower in 5s; stand the 2 towers next to each other to compare.",
    avoid="Grams and kilograms; comparing cubes with a different unit (bricks); guessing by size.",
    strands=["add within 5 (fluency)", "shape (last term)", "teen numbers (last month)", "difference (last term)"],
    checks=["Read a mass in cubes (apple = 6 cubes).", "Which is more, 5 or 8?", "Which side went down?"],
    gate="if a student cannot read a mass in cubes, stop: run the instructional assistant pre-teach (put cubes in the bucket one at a time until level, then count).",
    vocab=[("mass", "how heavy something is"), ("heavier", "more cubes"), ("lighter", "fewer cubes")],
    words=["“How many cubes for each object?”", "“Which number is more? So which is heavier?”",
           "“Heavier or lighter? How do you know?”", "“How much heavier? Take away to find out.”"],
    routine="Count each tower, stand the towers side by side, say the stem.",
    route=["Measure each object in cubes: read both scales.", "Check: both in the same cubes.", "Compare the 2 numbers: which is more?",
           "Say it: more cubes is heavier, fewer is lighter.", "How much heavier: subtract (9 − 3 = 6).", "Then order 3 objects."],
    ido_watch=["<b>Picks the bigger-looking object:</b> “Count the cubes. Which has more?”",
               "<b>Adds for how much heavier:</b> “Line up the towers. How many more cubes?”"],
    talk="Partner A counts one tower; partner B counts the other. Together say: “The ___ is heavier than the ___.”",
    wedo_watch=["<b>Agrees with Bilal (bigger is heavier):</b> “The balloon has 2 cubes. The apple has 5. Count, do not look.”",
                "<b>Thinks there is only 1 answer for the ball:</b> “Any number more than 4 works. Show me 2 ways.”"],
    stuck="Build both towers with real cubes and stand them side by side: the taller tower is the heavier object.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes on the tables. Read each question aloud.",
    skip="Protect: count both towers, heavier or lighter than, the stem. Leave how much heavier and ordering until comparing is secure.",
    exits=["Lighter: compares 4 and 8 cubes and chooses the word.", "4: finds how much heavier (8 − 4)."],
    show="Crayons 5 cubes, yo-yo 3 cubes. “True or false: the yo-yo is lighter than the crayons? How do you know?” (True: 3 is fewer.)",
    stems="“The ___ is heavier than the ___.” “The ___ is lighter than the ___.” “7 is more than 5, so the orange is heavier.” “It is ___ cubes heavier.”",
    support="A balance scale, interlocking cubes, an apple, a ball, a book, a crayon.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mass, heavier, lighter.",
                      point="Mass is how heavy something is. We measure it in cubes; more cubes means heavier because more cubes pull down to balance it.",
                      ell="Point to each tower and say “more cubes, heavier”, “fewer cubes, lighter”. Students repeat with a gesture (hand down, hand up).",
                      student="“The orange is heavier than the apple. 7 is more than 5.” Rehearse: choral, partner, on your own.",
                      tier2="Build the 2 towers (5 and 7) with real cubes and stand them side by side.",
                      watch="Students who say the apple is heavier because it looks big. Response: “Count the cubes.”")

attach(L, {
    "prereq": [
        N("In this problem we count the cubes.", "The scale is level, so the apple has the same mass as 6 cubes.", ["Count the cubes.", "Write 6."],
          "Frame: “The apple is 6 cubes.”", "Touch and count real cubes.", "Writing 5 (missed a cube). Response: “Touch each cube.”",
          tools=[SC(["apple"], ["cube"] * 6)], stuck="Gate: if reading cubes is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we find the bigger number.", "8 comes after 5 when we count, so 8 is bigger.", ["Count to 8.", "Which comes later?", "Circle 8."],
          "Frame: “8 is bigger than 5.”", "Build towers of 5 and 8 cubes.", "Circling 5. Response: “Which tower is taller?”", tools=[TW("5", 5, "8", 8)]),
        N("In this problem we find the heavier thing.", "The book side went down, so the book is heavier.", ["Find the lower side.", "Circle the book."],
          "Frame: “The book is heavier.”", "Hold a book and a pencil.", "Circling the pencil. Response: “Heavier goes down.”", tools=[SC(["teddy"], ["leaf"])]),
    ],
    "ido": [
        N("In this problem we compare the apple and the orange.", "Apple 5 cubes, orange 7 cubes: 5 is fewer, so the apple is lighter.",
          ["Count the apple cubes: 5.", "Count the orange cubes: 7.", "5 is fewer.", "Circle lighter."], "Frame: “The apple is lighter than the orange.”",
          "Build towers of 5 and 7 cubes side by side.", "Circling heavier because the apple looks big. Response: “Count, do not look.”",
          say="“Which number is more? So which is heavier?”", tools=[SC(["apple"], ["cube"] * 5), TW("apple", 5, "orange", 7)]),
        N("In this problem we find the heavier one.", "Pear 4 cubes, crayon 1 cube: 4 is more, so the pear is heavier.",
          ["Count each tower.", "4 is more than 1.", "Circle the pear."], "Frame: “The pear is heavier than the crayon.”",
          "Real cubes: 4 and 1.", "Circling the crayon. Response: “Which has more cubes?”", tools=[TW("pear", 4, "crayon", 1)]),
        N("In this problem we find how much heavier.", "The book has 9 cubes, the ball 3: the extra cubes are the difference, 9 − 3 = 6.",
          ["Book 9, ball 3.", "Line up the towers.", "Count the extra: 6.", "9 − 3 = 6."], "Frame: “The book is 6 cubes heavier.”",
          "Towers of 9 and 3; cover the matching cubes.", "Adding: 12. Response: “The extra cubes show how much heavier.”",
          tools=[CMP(9, 3, "book", "ball")]),
    ],
    "wedo": [
        N("In this problem we find the heavier one.", "Car 8, ball 3: 8 is more.", ["Count each tower.", "Circle the car."], "Partner says the stem.",
          "Real cubes.", "Circling the ball. Response: “Which has more cubes?”", tools=[TW("car", 8, "ball", 3)]),
        N("In this problem Bilal thinks bigger is heavier.", "The balloon is 2 cubes and the apple 5: the balloon is lighter, even though it is bigger.",
          ["Count the balloon cubes: 2.", "Count the apple cubes: 5.", "Circle False."], "Frame: “False. The balloon is lighter.”",
          "Hold a balloon and an apple.", "Circling True. Response: “Size is not mass. Count the cubes.”", tools=[TW("balloon", 2, "apple", 5)]),
        N("In this problem we order 3 objects.", "Fewest cubes first: crayon 2, pear 4, apple 5.", ["Count each scale.", "Find the fewest: C.", "Then 4, then 5."],
          "Frame: “The crayon is the lightest.”", "Build 3 towers and line them up.", "Starting with the heaviest. Response: “Lightest first: fewest cubes.”",
          tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "A pear", "len": 4}, {"name": "B apple", "len": 5}, {"name": "C crayon", "len": 2}], "unit": "cubes", "units": True}]),
        N("In this problem we draw cubes for the ball.", "Heavier than 4 cubes means more than 4: 5, 6, 7 ... all work.",
          ["The apple is 4 cubes.", "The ball is heavier.", "Draw more than 4 cubes."], "Frame: “I drew ___ cubes. ___ is more than 4.”",
          "Build 4 cubes, then add more.", "Drawing 4 or fewer. Response: “Heavier needs more cubes.”", tools=[SC(["apple"], ["cube"] * 4)]),
    ],
    "youdo": [
        N("In this problem we find the heavier one.", "Apple 6, pear 2: 6 is more.", ["Count each tower.", "Circle the apple."], "Frame: “The apple is heavier.”",
          "Real cubes.", "Circling the pear. Response: “Which has more cubes?”", tell="“More cubes is heavier.”", tools=[TW("apple", 6, "pear", 2)]),
        N("In this problem we find the lighter one.", "Book 8, crayon 1: 1 is fewer.", ["Count each tower.", "Circle the crayon."], "Frame: “The crayon is lighter.”",
          "Real cubes.", "Circling the book. Response: “Lighter: fewer cubes.”", tell="“Fewer cubes is lighter.”", tools=[TW("book", 8, "crayon", 1)]),
        N("In this problem we count the cubes.", "The car balances 7 cubes: 5 and 2 more.", ["Count the tall tower: 5.", "Count on: 6, 7."],
          "Frame: “The car is 7 cubes.”", "Touch and count.", "Writing 5. Response: “Count both towers.”", tell="“Count every cube.”", tools=[CT(7)]),
        N("In this problem we complete a sentence.", "Can 3, bottle 6: the can is lighter.", ["Count each tower.", "3 is fewer.", "Circle lighter."],
          "Frame: “The can is lighter than the bottle.”", "Real cubes.", "Circling heavier. Response: “Which has fewer cubes?”",
          tell="“Read the first object. Then compare.”", tools=[TW("can", 3, "bottle", 6)]),
        N("In this problem we find how much heavier.", "Melon 7, ball 2: 7 − 2 = 5 extra cubes.", ["Melon 7, ball 2.", "Count the extra cubes: 5.", "Write 5."],
          "Frame: “The melon is 5 cubes heavier.”", "Towers of 7 and 2.", "Adding: 9. Response: “Count the extra cubes.”",
          tell="“How much heavier: take away.”", tools=[CMP(7, 2, "melon", "ball")]),
        N("In this problem Khawla thinks bigger is heavier.", "The balloon is 1 cube; the ball is 4: the balloon is lighter.", ["Count each tower.", "Circle False."],
          "Frame: “False. The ball is heavier.”", "Hold a balloon and a ball.", "Circling True. Response: “Count, do not look.”",
          tell="“Bigger is not always heavier.”", tools=[TW("balloon", 1, "ball", 4)]),
        N("In this problem we draw cubes for the pear.", "Lighter than 6 means fewer than 6: 1, 2, 3, 4 or 5.", ["The orange is 6 cubes.", "The pear is lighter.", "Draw fewer than 6 cubes."],
          "Frame: “I drew ___ cubes. ___ is fewer than 6.”", "Build 6 cubes, take some away.", "Drawing 6 or more. Response: “Lighter: fewer cubes.”",
          tell="“There is more than 1 answer.”", reveals="Reasons about a possible mass. Skip if overloaded.", tools=[CT(6)]),
        N("In this problem we describe a crayon.", "A crayon is light and small: 2 words.", ["Read each word.", "Circle light.", "Circle small."],
          "Frame: “A crayon is light. It is small.”", "Hold a real crayon.", "Circling one word only. Response: “Check every word.”",
          tell="“Circle ALL the words that fit.”", reveals="Describes mass and size. Skip if overloaded.", tools=[SC(["cube"], ["apple"]), {"k": "objects", "kind": "cube", "n": 1}]),
    ],
    "exit": [
        N("In this problem we compare the ball and the book.", "Ball 4, book 8: the ball is lighter.", ["Count each tower.", "Circle lighter."],
          "Read the sentence aloud.", "Read aloud; no prompting.", "Circling heavier. Note it.", reveals="Compares cube masses with the right word.", tools=[TW("ball", 4, "book", 8)]),
        N("In this problem we find how much heavier the book is.", "8 − 4 = 4.", ["Book 8, ball 4.", "8 − 4 = 4."], "Read the question aloud.",
          "Read aloud.", "Writing 12. Note it for tomorrow.", reveals="Finds the difference.", tools=[CMP(8, 4, "book", "ball")]),
    ],
})
finish(L)


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _cmp(na, a, nb, b, ask="heavier"):
    """support card: compare 2 masses given in cubes."""
    h, l = (na, nb) if a > b else (nb, na)
    return dict(concrete=[f"Build a tower of {a} cubes for the {na} and {b} cubes for the {nb}.", "Stand the towers side by side.",
                          f"The taller tower has more cubes: the {h} is heavier."],
                visual=[f"Draw {a} squares in a tower and {b} squares in a tower.", "Match the squares across, 1 to 1.", f"The {l} has fewer: it is lighter."],
                say=f"“{max(a, b)} is more than {min(a, b)}, so the {h} is heavier. The {l} is lighter.”",
                ideas=f"Hold a real {na if na not in ('car',) else 'toy car'} and {nb} in two hands: which hand goes down?",
                tools=[TW(na, a, nb, b)])


def _diff(nh, a, nl, b):
    """support card: how much heavier (a - b)."""
    return dict(concrete=[f"Build towers of {a} and {b} cubes.", "Stand them side by side, bottoms level.", f"Count the cubes the short tower does not have: {a - b}."],
                visual=[f"Draw {a} squares and {b} squares in 2 rows.", "Match them 1 to 1.", f"Count the squares with no partner: {a - b}."],
                say=f"“The {nh} has {a - b} more cubes. {a} − {b} = {a - b}. It is {a - b} cubes heavier.”",
                tools=[CMP(a, b, nh, nl), TW(nh, a, nl, b)])


_SUP = {
    "prereq": [
        dict(concrete=["Put an apple on a balance. Add cubes 1 at a time.", "Stop when it is level.", "Count the cubes: 6."],
             visual=["Touch each cube in the picture.", "Count 5 in the tall tower, then 6."], say="“The scale is level: the apple is the same as 6 cubes.”",
             tools=[SC(["apple"], ["cube"] * 6)]),
        dict(concrete=["Build towers of 5 and 8 cubes.", "Stand them side by side.", "The taller tower is 8."],
             visual=["Draw a track 0 to 10.", "Ring 5 and 8. 8 is farther along."], say="“8 comes after 5. 8 is bigger.”", tools=[TW("5", 5, "8", 8)]),
        dict(concrete=["Hold a book in one hand and a pencil in the other.", "Which hand feels pulled down?", "Put them on a balance: the book side goes down."],
             visual=["Point to the low side of the scale.", "The low side is heavier: the book."], say="“The heavier side goes down.”",
             tools=[SC(["teddy"], ["leaf"])]),
    ],
    "ido": [_cmp("apple", 5, "orange", 7), _cmp("pear", 4, "crayon", 1), _diff("book", 9, "ball", 3)],
    "wedo": [_cmp("car", 8, "ball", 3),
             dict(concrete=["Show a balloon and an apple.", "Build towers: balloon 2 cubes, apple 5 cubes.", "The apple tower is taller: the apple is heavier."],
                  visual=["Draw 2 squares and 5 squares.", "2 is fewer: the balloon is lighter.", "Circle False."],
                  say="“Big does not mean heavy. Count the cubes: 2 is fewer than 5.”", tools=[TW("balloon", 2, "apple", 5)]),
             dict(concrete=["Build 3 towers: pear 4, apple 5, crayon 2.", "Line them up from shortest to tallest.", "Read the letters: C, A, B."],
                  visual=["Write the cube numbers under A, B, C: 4, 5, 2.", "Order the numbers: 2, 4, 5.", "Write the letters in that order."],
                  say="“Lightest first: fewest cubes. 2, then 4, then 5.”",
                  tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "A pear", "len": 4}, {"name": "B apple", "len": 5}, {"name": "C crayon", "len": 2}], "unit": "cubes", "units": True}]),
             dict(concrete=["Build the apple tower: 4 cubes.", "Build a ball tower that is taller.", "Count it: 5 or more."],
                  visual=["Draw 4 squares for the apple.", "Draw a taller tower for the ball.", "Count: more than 4."],
                  say="“Heavier means more cubes. 5, 6 or 7 all work.”", tools=[SC(["apple"], ["cube"] * 4), TW("apple", 4, "ball", 5)])],
    "youdo": [_cmp("apple", 6, "pear", 2), _cmp("book", 8, "crayon", 1),
              dict(concrete=["Put a toy car on a balance. Add cubes until level.", "Count the cubes: 5 and 2 more.", "7 cubes."],
                   visual=["Touch each cube: 5 in the tall tower.", "Count on: 6, 7."], say="“The car is the same as 7 cubes.”", tools=[SC(["car"], ["cube"] * 7)]),
              _cmp("can", 3, "bottle", 6), _diff("melon", 7, "ball", 2),
              dict(concrete=["Show a balloon and a ball.", "Build towers: balloon 1 cube, ball 4 cubes.", "The ball tower is taller: Khawla is wrong."],
                   visual=["Draw 1 square and 4 squares.", "1 is fewer: the balloon is lighter."], say="“Bigger is not heavier. The balloon is 1 cube. The ball is 4.”",
                   tools=[TW("balloon", 1, "ball", 4)]),
              dict(concrete=["Build the orange tower: 6 cubes.", "Take some cubes away.", "Count what is left: any number 1 to 5 works."],
                   visual=["Draw 6 squares for the orange.", "Draw a shorter tower for the pear."], say="“Lighter means fewer cubes. Fewer than 6.”",
                   tools=[SC(["apple"], ["cube"] * 6), TW("orange", 6, "pear", 3)]),
              dict(concrete=["Hold a real crayon. Is it heavy or light?", "Hold it next to a book. Is it large or small?", "Circle light and small."],
                   visual=["Point to each word and the picture.", "Thumbs up for each word that fits."], say="“A crayon is light. It is small. 2 words fit.”",
                   tools=[SC(["cube"], ["apple"])])],
    "exit": [_cmp("ball", 4, "book", 8), _diff("book", 8, "ball", 4)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd0(support=_s)

L["warm4_guides"] = [
    _gd0(intro="In this box we add 3 and 2.", steps=["Count the dots on the left: 3.", "Count on the right dots: 4, 5.", "Write 5."],
         point="Add means put together: 3 dots and 2 dots make 5 dots.", ell="Frame: “3 and 2 make 5.”", tier2="Count real counters: 3 and 2.",
         watch="Writing 32 or 1. Response: “Count all the dots.”", tools=[{"k": "dotcards", "n": 5, "layout": "domino", "parts": [3, 2]}],
         support=dict(concrete=["Put 3 red and 2 yellow counters on a ten frame.", "Count them all: 5."], visual=["Draw 3 dots and 2 dots.", "Count on from 3: 4, 5."],
                      say="“3 and 2 more make 5.”", tools=[{"k": "tenframe", "count": 5}, {"k": "fingers", "n": 5}])),
    _gd0(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides of the middle shape: 3.", "Circle the triangle."],
         point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace real shapes with a finger.",
         watch="Circling the square. Response: “Count its sides: 4.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
         support=dict(concrete=["Give a circle, triangle and square block.", "Trace each side with a finger and count.", "3 sides: the triangle."],
                      visual=["Draw a dot on each side.", "3 dots: a triangle."], say="“A triangle has 3 sides.”",
                      tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd0(intro="In this box we make a teen number.", steps=["The full ten frame is 10.", "Count on the yellow: 11 ... 16.", "Write 16."],
         point="16 is 10 and 6 more: a full ten and 6 ones.", ell="Frame: “10 and 6 make 16.”", tier2="Fill a ten frame, then add 6 counters.",
         watch="Writing 61. Response: “Say it: sixteen. 1 ten first.”", tools=[{"k": "tenframe", "count": 10, "count2": 6}],
         support=dict(concrete=["Fill a ten frame with 10 counters.", "Put 6 on a second frame.", "Say “10”, then count on: 11 to 16."],
                      visual=["Draw a full frame and 6 dots.", "Write 10 and 6: 16."], say="“A full ten and 6 more is 16.”",
                      tools=[{"k": "tenframe", "count": 10, "count2": 6}, {"k": "bundles", "tens": 1, "ones": 6}])),
    _gd0(intro="In this box we find the difference between 8 and 5.", steps=["Count each tower: 8 and 5.", "Match the cubes across.", "Count the extra cubes: 3."],
         point="The difference is how many more: the extra cubes on the taller tower.", ell="Frame: “8 is 3 more than 5.”", tier2="Build the 2 towers with real cubes.",
         watch="Writing 13 (added). Response: “Count only the extra cubes.”", tools=[CMP(8, 5, "8", "5")],
         support=dict(concrete=["Build towers of 8 and 5 cubes.", "Stand them side by side.", "Count the cubes above the short tower: 3."],
                      visual=["Draw 8 dots and 5 dots in 2 rows.", "Match them. 3 dots have no partner."], say="“8 is 3 more than 5. The difference is 3.”",
                      tools=[CMP(8, 5, "8", "5"), TW("8", 8, "5", 5)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 5, "layout": "domino", "parts": [3, 2]}, {"k": "flashdots", "n": 5, "style": "tenframe", "seconds": 2, "parts": [3, 2]}, {"k": "tenframe", "count": 5}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "tenframe", "count": 10, "count2": 6}, {"k": "rekenrek", "beads": 20, "show": 16}, {"k": "cube", "towers": [10, 6]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "5", "value": 5}], "diff": "?", "answer": 3}, {"k": "tenframe", "count": 3}],
    ],
    "prereq": [
        [{"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 6}, {"k": "equationbalance", "left": "apple", "right": "6 cubes", "show": "pictures"}],
        [{"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [5, 8]}],
        [{"k": "balance", "left": ["teddy"], "right": ["leaf"]}, {"k": "sorter", "items": ["heavy", "light", "big", "small", "long", "short"], "groups": ["heavy", "light"]}],
    ],
    "ido": [
        [{"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [5, 7]}],
        [{"k": "balance", "left": ["apple"], "right": ["spoon"]}, {"k": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["cube"]}, {"k": "cube", "towers": [4, 1]}],
        [{"k": "cube", "towers": [9, 3]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "book", "value": 9}, {"label": "ball", "value": 3}], "diff": "?", "answer": 6}, {"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube"]}],
    ],
    "wedo": [
        [{"k": "balance", "left": ["car"], "right": ["ball"]}, {"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube"]}, {"k": "cube", "towers": [8, 3]}],
        [{"k": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "balance", "left": ["cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [2, 5]}],
        [{"k": "cube", "towers": [4, 5, 2]}, {"k": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube"]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A pear", "len": 4}, {"name": "B apple", "len": 5}, {"name": "C crayon", "len": 2}], "unit": "cubes", "units": True}],
        [{"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 4}, {"k": "equationbalance", "left": "apple", "right": "4 cubes", "show": "pictures"}],
    ],
    "youdo": [
        [{"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube"]}, {"k": "cube", "towers": [6, 2]}],
        [{"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube"]}, {"k": "cube", "towers": [8, 1]}],
        [{"k": "cube", "n": 7}, {"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "countmat", "n": 7, "kind": "cube", "layout": "line"}],
        [{"k": "balance", "left": ["cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [3, 6]}],
        [{"k": "cube", "towers": [7, 2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "melon", "value": 7}, {"label": "ball", "value": 2}], "diff": "?", "answer": 5}, {"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube"]}],
        [{"k": "balance", "left": ["cube"], "right": ["cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [1, 4]}],
        [{"k": "cube", "n": 6}, {"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}],
        [{"k": "balance", "left": ["cube"], "right": ["apple"]}, {"k": "sorter", "items": ["heavy", "light", "big", "small", "long", "short"], "groups": ["heavy", "light"]}],
    ],
    "exit": [
        [{"k": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [4, 8]}],
        [{"k": "cube", "towers": [8, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "book", "value": 8}, {"label": "ball", "value": 4}], "diff": "?", "answer": 4}, {"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube"]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 3, "count2": 2}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 2]}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [2, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "cube", "towers": [8, 5]}, {"k": "matchline", "a": 8, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
    ],
    "prereq": [
        ({"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 5}),
        ({"k": "cube", "towers": [5, 8]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}),
        ({"k": "balance", "left": ["teddy"], "right": ["leaf"]}, {"k": "sorter", "items": ["heavy", "light", "big", "small", "long", "short"], "groups": ["heavy", "light"]}),
    ],
    "ido": [
        ({"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [5, 7]}),
        ({"k": "balance", "left": ["apple"], "right": ["spoon"]}, {"k": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["cube"]}),
        ({"k": "cube", "towers": [9, 3]}, {"k": "matchline", "a": 9, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
    ],
    "wedo": [
        ({"k": "balance", "left": ["car"], "right": ["ball"]}, {"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube"]}),
        ({"k": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "balance", "left": ["cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube"]}),
        ({"k": "cube", "towers": [3, 4, 5, 2]}, {"k": "cube", "n": 4}),
        ({"k": "cube", "n": 4}, {"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube"]}),
    ],
    "youdo": [
        ({"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube", "cube"]}, {"k": "cube", "towers": [6, 2]}),
        ({"k": "balance", "left": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"], "right": ["cube"]}, {"k": "cube", "towers": [8, 1]}),
        ({"k": "balance", "left": ["apple"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "n": 5}),
        ({"k": "balance", "left": ["cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [3, 6]}),
        ({"k": "cube", "towers": [7, 2]}, {"k": "matchline", "a": 7, "b": 2, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "cube", "n": 1}, {"k": "balance", "left": ["cube"], "right": ["cube", "cube", "cube", "cube"]}),
        ({"k": "cube", "towers": [1, 2, 3, 4, 5]}, {"k": "cube", "n": 6}),
        ({"k": "objects", "kind": "cube", "n": 1}, {"k": "balance", "left": ["cube"], "right": ["apple"]}),
    ],
    "exit": [
        ({"k": "balance", "left": ["cube", "cube", "cube", "cube"], "right": ["cube", "cube", "cube", "cube", "cube", "cube", "cube", "cube"]}, {"k": "cube", "towers": [4, 8]}),
        ({"k": "cube", "towers": [8, 4]}, {"k": "matchline", "a": 8, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'domino', 'parts': [3, 2]}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 10, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '8', 'value': 8}, {'label': '5', 'value': 5}], 'diff': '?', 'answer': 3}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 8], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube', 'cube', 'cube'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='tap', card='picture', prompt='Point to the heavier one.', choices=['book', 'pencil'], answer='book', correct_when='Points to or taps book: book', tool={'k': 'balance', 'left': ['teddy'], 'right': ['leaf']}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the heavier card or the lighter card.', choices=['heavier', 'lighter'], answer='lighter', correct_when='Shows lighter: lighter', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube', 'cube', 'cube'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the pear', tool={'k': 'balance', 'left': ['apple'], 'right': ['spoon']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'cube', 'towers': [9, 3]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the car', tool={'k': 'balance', 'left': ['car'], 'right': ['ball']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. 2 cubes is fewer: the balloon is lighter.', tool={'k': 'balance', 'left': ['ball'], 'right': ['apple']}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C'], 'answer': 'B', 'card': 'word'}], correct_when='Points to them in order: C, A, B', tool={'k': 'cube', 'towers': [4, 5, 2]}),
        dict(mode='build', prompt='Put cubes for the ball.', correct_when='Builds it: 5 or more cubes (more than 4)', tool={'k': 'balance', 'left': ['apple'], 'right': ['cube', 'cube', 'cube', 'cube']}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the apple', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube'], 'right': ['cube', 'cube']}),
        dict(mode='point', prompt='Point to the lighter one.', correct_when='Points to the crayon', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube'], 'right': ['cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'cube', 'n': 7}),
        dict(mode='hold_up', card='word', prompt='Show the heavier card or the lighter card.', choices=['heavier', 'lighter'], answer='lighter', correct_when='Shows lighter: lighter', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'cube', 'towers': [7, 2]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Khawla right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. The balloon is 1 cube; the ball is 4 cubes.', tool={'k': 'balance', 'left': ['cube'], 'right': ['cube', 'cube', 'cube', 'cube']}),
        dict(mode='build', prompt='Put cubes for the pear.', correct_when='Builds it: 1 to 5 cubes (fewer than 6)', tool={'k': 'cube', 'n': 6}),
        dict(mode='tap', card='word', prompt='Point to all the words for the crayon.', choices=['heavy', 'light', 'large', 'small'], answers=['light', 'small'], correct_when='Points to light, small', tool={'k': 'balance', 'left': ['cube'], 'right': ['apple']}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the heavier card or the lighter card.', choices=['heavier', 'lighter'], answer='lighter', correct_when='Shows lighter: lighter', tool={'k': 'balance', 'left': ['cube', 'cube', 'cube', 'cube'], 'right': ['cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube', 'cube']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'cube', 'towers': [8, 4]}),
    ],
})
