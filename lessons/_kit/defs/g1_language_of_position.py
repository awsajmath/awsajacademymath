"""Grade 1 · Language of position.
Sources: WRM Y2 Summer Block 4 (Position and direction) Step 1 teaching slides, worksheet, answers, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Position is always described in relation to another object: to the left
of, to the right of, above, below, between. No movement or turns yet. CCSS test type added (gaps_by_lesson.md,
K.G.A.1 G Q1): "Circle the word" (below / behind) for a picture. Pictures are our own: rows of shapes and objects,
a bookcase, a cube tower and a 3 by 3 grid. Year build yb38 (24 Nov)."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        row, shelf, stack_v, grid3, tower, table_scene, square_grid, rect_parts, svg)
from defs._k_w09 import trk

P = lambda *w: '<p class="frame">' + pick(*w) + '</p>'


def sent(before, words, after):
    return f'<p class="frame">{before} {pick(*words)} {after}</p>'


WARM4 = [
    calc("8 + 7 =", "15", "Add within 20", "fluency"),
    Wm(wq("Count in 5s.", trk([5, 10, 15, None], cell=64, h=60, fs=30)), "20", "5, 10, 15, ___", "Count in 5s", "last term"),
    Wm(wq("How many sides?", nc(svg._svg(150, 140, '<polygon points="75,8 140,45 140,110 75,135 10,110 10,45" fill="#cfe3f7" stroke="#222" stroke-width="3"/>')), "{B} sides"),
       "6 sides", "How many sides does a hexagon have?", "2D shapes", "last month"),
    Wm(wq("Circle the shape with 1 quarter shaded.", labeled([square_grid(2, 2, shaded=(0,), s=90), rect_parts([1, 1], shaded=(0,), w=90, h=90)], gap=30))
       + choices(["A", "B"]), "A", "Which shape has 1 quarter shaded?", "Fractions", "last week"),
]

L = dict(
    id="G1_Language_of_position", warm_h=30, check_h=46,
    tools=["position", "gridmap", "shapes2d"],
    grade="Grade 1",
    title="Language of position",
    ican="I can say where something is: to the left of, to the right of, above, below, between.",
    ccss="K.G.A.1",
    wrm="WRM Year 2 · Summer Block 4 · Step 1",
    prereq=[
        dict(q=wq("Circle the triangle.", labeled([row(["circle"], s=70), row(["triangle"], s=70), row(["square"], s=70)], gap=24)) + choices(["A", "B", "C"]),
             a="B", slide="Which one is the triangle?"),
        dict(q=wq("Circle the word.", table_scene("cat", "under", s=70, W_=240, H=170)) + P("on", "under"), a="under", slide="Is the cat on or under the table?"),
        dict(q=wq("Circle the middle one.", labeled([row(["ball"], s=60), row(["car"], s=60), row(["cat"], s=60)], gap=20)) + choices(["A", "B", "C"]),
             a="B (the car)", slide="Which one is in the middle?"),
    ],
    intro=dict(
        vocab=[("left", "the side of the hand that makes an L"), ("right", "the other side"), ("between", "in the middle of 2 things")],
        svg=row(["circle", "triangle", "square"], s=90, labels=["circle", "triangle", "square"]),
        rule="Say where it is AND what it is next to: “to the left of the square”, not just “left”.",
        stem="The ___ is to the left of / to the right of / above / below / between the ___.",
    ),
    ido=[
        dict(prompt="Circle the shape just to the left of the square.", svg=row(["circle", "triangle", "square", "star"], s=80, labels=["A", "B", "C", "D"]),
             work=choices(["A", "B", "C", "D"]), a="B (the triangle)",
             notes="Palms down: the left hand makes an L. The triangle is next to the square on that side."),
        dict(prompt="Circle the word.", svg=stack_v(["triangle", "square", "circle"], s=76),
             work=sent("The triangle is", ["above", "below"], "the square."), a="above",
             notes="The triangle is higher up, so it is above the square."),
        dict(prompt="Circle 2 words.", svg=row(["cup", "car", "bucket"], s=86, labels=["cup", "car", "bucket"]),
             work='<p class="frame">The car is between the ___ and the ___.</p>' + P("cup", "car", "bucket"), a="cup and bucket",
             notes="Between needs 2 things: the car is in the middle of the cup and the bucket."),
    ],
    wedo=[
        dict(prompt="Circle the animal to the right of the frog.", svg=row(["dog", "frog", "cat"], s=86, labels=["dog", "frog", "cat"]),
             work=P("dog", "cat"), a="the cat"),
        dict(prompt="Circle the word.", svg=shelf(["book"], ["ball"]), work=sent("The book is", ["above", "below"], "the ball."), a="above"),
        dict(prompt="Reem says: “The pear is to the right of the ball.” Circle True or False.", svg=row(["pear", "ball"], s=90, labels=["pear", "ball"]),
             work=TF, a="False. The pear is to the left of the ball."),
        dict(prompt="Draw a star above the ball.", svg=grid3({(1, 1): "ball", (2, 0): "car"}), work="", a="a star in the box above the ball (top middle)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the thing to the left of the ball.", svg=row(["apple", "ball", "car"], s=86, labels=["apple", "ball", "car"]),
             work=P("apple", "car"), a="the apple"),
        dict(stars=1, prompt="Circle the word.", svg=shelf(["cat"], ["dog"]), work=sent("The cat is", ["above", "below"], "the dog."), a="above"),
        dict(stars=1, prompt="Circle the animal between the cat and the frog.", svg=row(["cat", "bird", "frog"], s=86, labels=["cat", "bird", "frog"]),
             work=P("cat", "bird", "frog"), a="the bird"),
        dict(stars=2, prompt="Tamim says: “The circle is to the left of the square.” Circle True or False.", svg=row(["square", "circle"], s=90),
             work=TF, a="False. The circle is to the right of the square."),
        dict(stars=2, prompt="Look at the cat. Circle the word.", svg=table_scene("cat", "under"),
             work=sent("The cat is", ["below", "behind"], "the table."), a="below"),
        dict(stars=2, prompt="Draw a circle to the right of the car.", svg=grid3({(1, 1): "car", (0, 0): "star"}), work="",
             a="a circle in the box to the right of the car (middle row, right)"),
        dict(stars=3, prompt="Color the tower. 1. Green is at the bottom. 2. Yellow is on top. 3. Red is below yellow. 4. Blue is between green and red.",
             svg=tower([None, None, None, None], write=True), work="", a="top to bottom: yellow, red, blue, green"),
        dict(stars=3, prompt="Find the shape. It is to the right of the circle. It is to the left of the star.",
             svg=row(["triangle", "circle", "square", "star", "heart"], s=70, labels=["A", "B", "C", "D", "E"]),
             work=choices(["A", "B", "C", "D", "E"]), a="C (the square)"),
    ],
    exit=[
        dict(wide=True, prompt="Maha says: “The apple is to the right of the banana.” Circle True or False.", svg=row(["apple", "banana"], s=100, labels=["apple", "banana"]),
             work=TF, a="False. The apple is to the left of the banana."),
        dict(wide=True, prompt="Circle 2 words.", svg=row(["book", "ball", "can"], s=80, labels=["book", "ball", "can"]),
             work='<p class="frame">The ball is between the ___ and the ___.</p>' + P("book", "ball", "can"), a="book and can"),
    ],
)
L["student_intro"] = "In this lesson we will say where things are. We use left, right, above, below and between."
finish_warm(L, WARM4, "Give cubes for box 1, a hundred square for box 2, a shape to touch for box 3 and paper to fold for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 4 · Step 1 · Language of position"
L["guide_url"] = "https://drive.google.com/file/d/1nBKApDN1bhQ7NBuNgC2Sv5fdVlnxjFCF/view"
L["guide"] = guide(
    one="The position of an object is described in relation to another object: “The ___ is to the left of the ___.”",
    dnm="position is always relative: left of WHAT? above WHAT? Between needs 2 things. Fix left and right with the L-hand first.",
    model="Real objects in a row on a table, and a 2-shelf bookcase; the L-hand (palms down, the left hand makes an L).",
    avoid="Movement in steps and turns (next steps).",
    strands=["add within 20 (fluency)", "count in 5s (last term)", "2D shapes (last month)", "fractions (last week)"],
    checks=["Name the triangle.", "On or under the table.", "The middle one of 3."],
    gate="if left and right are not secure, stop: teach the L-hand and stomp left, stomp right before any sentence.",
    vocab=[("left", "the side of the hand that makes an L"), ("right", "the other side"), ("between", "in the middle of 2 things")],
    words=["“How do you know which way is left?”", "“Which object is to the left of the ___?”", "“Between which 2 things?”"],
    routine="Place it, point to it, say the stem, write it.",
    route=["Sort position words from other words.", "Fix left and right with the L-hand.", "Left of / right of a named object.",
           "Above and below on a bookcase.", "Between: 2 objects.", "Apply: color a tower, find a shape from 2 clues."],
    ido_watch=["<b>Swaps left and right:</b> “Palms down. Which hand makes the L?”", "<b>Says only “left”:</b> “Left of what? Say the whole sentence.”"],
    talk="Partner A says a sentence about the row. Partner B points to check. Swap.",
    wedo_watch=["<b>Agrees with Reem:</b> “Hold up your L-hand. Which side is the pear?”", "<b>Uses “near” or “by”:</b> “Use our words: left, right, above, below, between.”"],
    stuck="Forced choice: “Left or right?” Then “How do you know?”",
    indep="Check every student's first ★ problem within 2 minutes. Word bank on the board. Read each question aloud.",
    skip="Protect: left, right, above, below, between with the whole sentence. Leave the tower and 2-clue problems for later.",
    exits=["False: secure left and right.", "Book and can: between with 2 objects."],
    show="Put 3 objects in a row. “Describe the middle one 2 ways.” (between ___ and ___; to the right of ___)",
    stems="“The ___ is to the left of the ___.” “The ___ is above the ___.” “The ___ is between the ___ and the ___.”",
    support="Real objects, cubes, a word bank card: left, right, above, below, between.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: left, right, between.",
                      point="Left and right depend on our hands; we always name the other object so the position makes sense.",
                      ell="Palms down: the left hand makes an L. Stomp left, stomp right. Stand between 2 friends. Students echo each word.",
                      student="“The triangle is to the left of the square.” Rehearse: choral, partner, on your own.",
                      tier2="Put a green sticker on the left hand. Act out positions with 3 real objects.",
                      watch="Students who name only one object. Response: “Left of what?”")

POS = lambda o="ball": {"k": "position", "obj": o}
S2 = lambda *s: {"k": "shapes2d", "shapes": list(s)}
attach(L, {
    "prereq": [
        N("In this problem we find the triangle.", "A triangle has 3 sides.", ["Look at each shape.", "Find 3 sides.", "Circle B."], "Frame: “B is the triangle.”",
          "Trace the sides with a finger.", "Circling the square. Response: “Count the sides.”", tools=[S2("circle", "triangle", "square")]),
        N("In this problem we say on or under.", "The cat is below the table top: under.", ["Look at the table.", "Where is the cat?", "Circle under."],
          "Act it out with a toy and a desk.", "Put a toy under a desk.", "Circling on. Response: “Is it on top?”", tools=[POS("teddy")]),
        N("In this problem we find the middle one.", "The middle one has 1 thing on each side.", ["Point to each end.", "Find the middle.", "Circle B."],
          "Stand 3 students in a row.", "Use 3 cubes.", "Circling an end. Response: “Is something on both sides?”", tools=[POS()]),
    ],
    "ido": [
        N("In this problem we find the shape just to the left of the square.", "Left is the side of the L-hand; the triangle is next to the square on that side.",
          ["Find the square.", "Hold up the L-hand.", "Look left: the triangle.", "Circle B."], "Frame: “The triangle is to the left of the square.”",
          "Put real shapes in a row.", "Circling D (right). Response: “Which hand makes the L?”", say="“How do you know which way is left?”", tools=[S2("circle", "triangle", "square", "star")]),
        N("In this problem the shapes are one on top of another.", "Higher up is above; lower down is below.", ["Find the square.", "The triangle is higher.", "Circle above."],
          "Frame: “The triangle is above the square.”", "Stack real blocks.", "Circling below. Response: “Is it higher or lower?”", tools=[POS("cup")]),
        N("In this problem the car is in the middle.", "Between needs 2 things: the cup and the bucket.", ["Find the car.", "What is on each side?", "Circle cup and bucket."],
          "Frame: “The car is between the cup and the bucket.”", "Stand between 2 friends.", "Circling 1 word. Response: “Between needs 2 things.”",
          student="“The car is between the cup and the bucket.”", tools=[POS("car")]),
    ],
    "wedo": [
        N("In this problem we find right of the frog.", "Right is the side that is not the L-hand: the cat.", ["Find the frog.", "Look right.", "Circle cat."],
          "Partner says the sentence.", "Use toy animals.", "Circling dog. Response: “Which side is the L-hand?”", tools=[POS()]),
        N("In this problem the book is on the top shelf.", "The top shelf is above the bottom shelf.", ["Find the book: top.", "Find the ball: bottom.", "Circle above."],
          "Frame: “The book is above the ball.”", "Use a real shelf.", "Circling below. Response: “Which shelf is higher?”", tools=[POS("ball")]),
        N("In this problem we check Reem's idea.", "The pear is on the left side, so Reem is wrong.", ["Hold up the L-hand.", "The pear is on the left.", "Circle False."],
          "Frame: “False. The pear is to the left of the ball.”", "Put a real pear and ball in a row.", "Circling True. Response: “Which side is the pear?”", tools=[POS("apple")]),
        N("In this problem we draw on a grid.", "Above the ball is the box higher up in the same column.", ["Find the ball.", "Go up 1 box.", "Draw a star."],
          "Frame: “The star is above the ball.”", "Point up from the ball.", "Drawing below. Response: “Above is higher up.”", tools=[{"k": "gridmap", "size": 3, "items": [[1, 1, "ball"], [0, 0, "car"]], "char": "star", "start": [0, 2], "mode": "arrows"}]),
    ],
    "youdo": [
        N("In this problem we find left of the ball.", "The apple is on the left side of the ball.", ["Find the ball.", "Look left.", "Circle apple."],
          "Frame: “The apple is to the left of the ball.”", "L-hand.", "Circling car. Response: “Which hand makes the L?”",
          tell="“Use your L-hand.”", tools=[POS("apple")]),
        N("In this problem the cat is on the top shelf.", "Top shelf is above.", ["Find the cat: top.", "Circle above."], "Frame: “The cat is above the dog.”",
          "Point up and down.", "Circling below. Response: “Which is higher?”", tell="“Above is higher.”", tools=[POS()]),
        N("In this problem we find between.", "The bird has the cat on one side and the frog on the other.", ["Find the cat and the frog.", "Find the middle.", "Circle bird."],
          "Frame: “The bird is between the cat and the frog.”", "Use 3 toys.", "Circling cat. Response: “What is in the middle?”",
          tell="“Between is in the middle.”", tools=[POS()]),
        N("In this problem we check Tamim's idea.", "The circle is on the right of the square.", ["Find the square.", "The circle is on the right.", "Circle False."],
          "Frame: “False. The circle is to the right of the square.”", "L-hand.", "Circling True. Response: “Which side is the circle?”",
          tell="“Check with your L-hand.”", tools=[S2("square", "circle")]),
        N("In this problem the cat is under the table.", "Under the table is below it; behind means at the back.", ["Look at the cat.", "It is lower than the table.", "Circle below."],
          "Frame: “The cat is below the table.”", "Put a toy under a desk.", "Circling behind. Response: “Is it at the back, or lower?”",
          tell="“Below means lower down.”", tools=[POS("teddy")]),
        N("In this problem we draw on a grid.", "Right of the car is the next box on the right side.", ["Find the car.", "Go 1 box right.", "Draw a circle."],
          "Frame: “The circle is to the right of the car.”", "Use the L-hand.", "Drawing left. Response: “Which hand is not the L?”",
          tell="“Right is not the L-hand side.”", tools=[{"k": "gridmap", "size": 3, "items": [[1, 1, "car"], [0, 2, "star"]], "char": "ball", "start": [0, 0], "mode": "arrows"}]),
        N("In this problem we follow 4 clues.", "Do the clue we know first: green at the bottom, yellow on top; then red below yellow; blue fills the gap.",
          ["Color the bottom green.", "Color the top yellow.", "Red goes below yellow.", "Blue is between green and red."],
          "Read each clue aloud; point to the cube.", "Build it with real cubes first.", "Coloring red at the bottom. Response: “Below yellow: just under it.”",
          tell="“Do 1 clue at a time. Check off each clue.”", reveals="Follows several position clues. Skip if overloaded.", tools=[{"k": "cube"}]),
        N("In this problem we use 2 clues.", "Right of the circle: C, D, E. Left of the star: A, B, C. Both: C.", ["Find the circle. Look right.", "Find the star. Look left.", "Circle C."],
          "Frame: “The square is between the circle and the star.”", "Cover the shapes that do not fit.", "Circling D. Response: “Is D left of the star?”",
          tell="“The shape must fit both clues.”", reveals="Reasons with 2 clues. Skip if overloaded.", tools=[S2("triangle", "circle", "square", "star")]),
    ],
    "exit": [
        N("In this problem we check left and right.", "The apple is on the left.", ["L-hand.", "Circle False."], "Read the sentence aloud.",
          "Read aloud; no prompting.", "Circling True. Note it.", reveals="Secure left and right."),
        N("In this problem we use between.", "The ball is between the book and the can.", ["Find the middle.", "Circle 2 words."], "Read the words aloud.",
          "Read aloud.", "Circling 1 word. Note it.", reveals="Between with 2 objects."),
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

ROWT = lambda *names: {"k": "gridmap", "cols": len(names), "rows": 1, "items": [[i, 0, n] for i, n in enumerate(names)], "char": "none"}
COLT = lambda *names: {"k": "gridmap", "cols": 1, "rows": len(names), "items": [[0, len(names) - 1 - i, n] for i, n in enumerate(names)], "char": "none"}


def LR(things, target, ref, side):
    return SUP([f"Put real things (or cards) in a row: {', '.join(things)}.", "Palms down: the left hand makes an L.", f"Stand behind the row. Point from the {ref} to the {side}: the {target}."],
               [f"Draw an arrow from the {ref} to the {side}.", f"The arrow lands on the {target}."],
               f"“Left and right are from our hands. The {target} is to the {side} of the {ref}.”", [ROWT(*things)])


def BTW(things, mid):
    a, b = [t for t in things if t != mid][:2]
    return SUP([f"Put 3 real things in a row: {', '.join(things)}.", f"Put a hand on each end: the {a} and the {b}.", f"The one in the middle is between them: the {mid}."],
               [f"Ring the {a} and the {b}.", f"The {mid} is inside, in the middle."], f"“Between needs 2 things. The {mid} is between the {a} and the {b}.”", [ROWT(*things)])


def UPDN(top, bottom, word):
    return SUP([f"Put a {top} on a high shelf and a {bottom} on a low shelf (or stack them).", "Point up to the higher one, down to the lower one."],
               [f"Draw an arrow from the {bottom} up to the {top}.", f"Up is above, down is below."], f"“Higher up is above. Lower down is below. The {top} is above the {bottom}.”",
               [COLT(top, bottom)])


add_support(L, {
    "prereq": [
        SUP(["Give a paper circle, triangle and square.", "Run a finger along each side and count.", "3 sides: the triangle."], ["Number the sides of each shape.", "The shape with 3 is the triangle."],
            "“A triangle has 3 straight sides.”", [S2("circle", "triangle", "square")]),
        SUP(["Put a toy cat under a desk.", "Say: “The cat is under the desk.” Then on the desk."], ["Point to the table top.", "The cat is lower: under."],
            "“Under means lower than the table top.”", [POS("teddy")]),
        BTW(["ball", "car", "cat"], "car"),
    ],
    "ido": [LR(["circle", "triangle", "square", "star"], "triangle", "square", "left"), UPDN("triangle", "square", "above"), BTW(["cup", "car", "bucket"], "car")],
    "wedo": [LR(["dog", "frog", "cat"], "cat", "frog", "right"), UPDN("book", "ball", "above"), LR(["pear", "ball"], "pear", "ball", "left"),
             SUP(["Put a 3 by 3 grid of paper on the table.", "Put a ball in the middle square.", "Move a star counter up 1 square: above the ball."],
                 ["Draw an arrow up from the ball.", "Draw the star in that box."], "“Above is the box higher up, in the same column.”",
                 [{"k": "gridmap", "size": 3, "items": [[1, 1, "ball"], [0, 0, "car"]], "char": "star", "start": [1, 2], "mode": "arrows"}])],
    "youdo": [LR(["apple", "ball", "car"], "apple", "ball", "left"), UPDN("cat", "dog", "above"), BTW(["cat", "bird", "frog"], "bird"),
              LR(["square", "circle"], "circle", "square", "right"),
              SUP(["Put a toy cat under a desk.", "Is it lower than the desk top? Yes: below.", "Behind would be at the back of the desk."],
                  ["Draw a line along the table top.", "The cat is under the line: below."], "“Below means lower down. Behind means at the back.”", [POS("teddy")]),
              SUP(["Use a 3 by 3 grid of paper and a toy car in the middle.", "Put a counter in the next square on the right side."],
                  ["Draw an arrow right from the car.", "Draw the circle in that box."], "“Right is the side that is not the L-hand.”",
                  [{"k": "gridmap", "size": 3, "items": [[1, 1, "car"], [0, 2, "star"]], "char": "circle", "start": [2, 1], "mode": "arrows"}]),
              SUP(["Build the tower with real cubes, 1 clue at a time.", "Green at the bottom. Yellow on top.", "Red just below yellow. Blue in the gap."],
                  ["Draw 4 boxes in a column.", "Write G at the bottom, Y at the top.", "Write R under Y, then B in the gap."],
                  "“Do the clues we know first. Blue fills the gap between green and red.”", [COLT("yellow", "red", "blue", "green")]),
              SUP(["Put 5 shape cards in a row.", "Cover every shape not to the right of the circle.", "Cover every shape not to the left of the star: only the square is left."],
                  ["Draw an arrow right from the circle and an arrow left from the star.", "Where the arrows meet: the square."],
                  "“The shape must fit both clues. Only the square is right of the circle AND left of the star.”", [ROWT("triangle", "circle", "square", "star", "heart")])],
    "exit": [LR(["apple", "banana"], "apple", "banana", "left"), BTW(["book", "ball", "can"], "ball")],
})
for p, t in zip(L["exit"], [ROWT("apple", "banana"), ROWT("book", "ball", "can")]):
    kw = dict(p["guide"].kw); kw["tools"] = [t]; p["guide"] = gd(**kw)
L["warm4_guides"] = [
    gd(intro="In this box we add 8 and 7.", steps=["8 needs 2 to make 10.", "Take 2 from 7: 5 left.", "10 + 5 = 15."],
       point="We make 10 first because adding to 10 is easy: 8 + 7 is the same as 10 + 5.", ell="Frame: “8 and 7 make 15.”",
       tier2="8 and 7 counters on 2 ten frames.", watch="Writing 14. Response: “Count on 7 from 8.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}],
       support=SUP(["Put 8 counters on a ten frame and 7 on another.", "Move 2 counters to fill the first frame.", "10 and 5: 15."],
                   ["Draw a number line from 8.", "Jump 2 to 10, then 5 to 15."], "“Make 10 first. 10 and 5 is 15.”",
                   [{"k": "numberline", "from": 5, "to": 20, "marks": [8, 15], "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    gd(intro="In this box we count in 5s.", steps=["Say 5, 10, 15.", "The next 5 is 20."], point="Each step adds 5 more, so 15 and 5 more is 20.",
       ell="Frame: “After 15 comes 20.”", tier2="Show a hand of 5 fingers for each step.", watch="Writing 16. Response: “We count in 5s.”",
       tools=[{"k": "hundred", "multiples": 5, "window": [1, 30]}],
       support=SUP(["Hold up 5 fingers for each count.", "4 hands: 5, 10, 15, 20."], ["Draw a number line in 5s.", "Jump 5, 10, 15, 20."], "“Each jump is 5 more.”",
                   [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}])),
    gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on one side.", "Count each side once.", "Write 6."],
       point="A side is a straight edge, so we count each edge once: 6 sides.", ell="Frame: “The shape has 6 sides.”",
       tier2="Put a straw along each side.", watch="Counting a side twice. Response: “Mark where you start.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
       support=SUP(["Use a pattern block hexagon.", "Lay a straw on each side.", "Count the straws: 6."], ["Number each side on the picture.", "The last number is 6."],
                   "“Count each straight side once: 6.”", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    gd(intro="In this box we find 1 quarter shaded.", steps=["Count the equal parts in each shape.", "A has 4 equal parts, 1 shaded.", "Circle A."],
       point="A quarter is 1 of 4 equal parts, so the shape must have 4 equal parts with 1 shaded. B has 2 parts: that is a half.",
       ell="Frame: “A has 1 quarter shaded.”", tier2="Fold a paper square into 4 equal parts.", watch="Circling B. Response: “How many equal parts?”",
       tools=[{"k": "fractionbar", "den": 4, "shaded": 1}],
       support=SUP(["Fold a paper square in half, then in half again.", "Open it: 4 equal parts.", "Color 1 part: 1 quarter."],
                   ["Count the parts in A (4) and B (2).", "4 equal parts, 1 shaded: a quarter."], "“A quarter is 1 of 4 equal parts.”",
                   [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 5, "to": 20, "marks": [8, 15], "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
        [{"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "placescene", "scene": "table", "ask": "Which one is the triangle?", "hide": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "position", "obj": "teddy"}, {"k": "placescene", "scene": "table", "ask": "Is the cat on or under the table?", "hide": True}],
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "table", "ask": "Which one is in the middle?", "hide": True}, {"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "ball"], [1, 0, "car"], [2, 0, "cat"]], "char": "none"}],
    ],
    "ido": [
        [{"k": "gridmap", "cols": 4, "rows": 1, "items": [[0, 0, "circle"], [1, 0, "triangle"], [2, 0, "square"], [3, 0, "star"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Circle the shape just to the left of the square.", "hide": True}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square", "star"]}],
        [{"k": "position", "obj": "cup"}, {"k": "placescene", "scene": "table", "ask": "Circle the word.", "hide": True}, {"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "triangle"], [0, 0, "square"]], "char": "none"}],
        [{"k": "position", "obj": "car"}, {"k": "placescene", "scene": "table", "ask": "Circle 2 words.", "hide": True}, {"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "cup"], [1, 0, "car"], [2, 0, "bucket"]], "char": "none"}],
    ],
    "wedo": [
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "table", "ask": "Circle the animal to the right of the frog.", "hide": True}, {"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "dog"], [1, 0, "frog"], [2, 0, "cat"]], "char": "none"}],
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "table", "ask": "Circle the word.", "hide": True}, {"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "book"], [0, 0, "ball"]], "char": "none"}],
        [{"k": "position", "obj": "apple"}, {"k": "placescene", "scene": "table", "ask": "Reem says: “The pear is to the right of the ball.” Circle True or False.", "hide": True}, {"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "pear"], [1, 0, "ball"]], "char": "none"}],
        [{"k": "gridmap", "size": 3, "items": [[1, 1, "ball"], [0, 0, "car"]], "char": "star", "start": [0, 2], "mode": "arrows"}, {"k": "placescene", "scene": "table", "ask": "Draw a star above the ball.", "hide": True}],
    ],
    "youdo": [
        [{"k": "position", "obj": "apple"}, {"k": "placescene", "scene": "table", "ask": "Circle the thing to the left of the ball.", "hide": True}, {"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "apple"], [1, 0, "ball"], [2, 0, "car"]], "char": "none"}],
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "table", "ask": "Circle the word.", "hide": True}, {"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "cat"], [0, 0, "dog"]], "char": "none"}],
        [{"k": "position", "obj": "ball"}, {"k": "placescene", "scene": "table", "ask": "Circle the animal between the cat and the frog.", "hide": True}, {"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "cat"], [1, 0, "bird"], [2, 0, "frog"]], "char": "none"}],
        [{"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "square"], [1, 0, "circle"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Tamim says: “The circle is to the left of the square.” Circle True or False.", "hide": True}, {"k": "shapes2d", "shapes": ["square", "circle"]}],
        [{"k": "position", "obj": "teddy"}, {"k": "placescene", "scene": "table", "ask": "Look at the cat. Circle the word.", "hide": True}],
        [{"k": "gridmap", "size": 3, "items": [[1, 1, "car"], [0, 2, "star"]], "char": "ball", "start": [0, 0], "mode": "arrows"}, {"k": "placescene", "scene": "table", "ask": "Draw a circle to the right of the car.", "hide": True}],
        [{"k": "gridmap", "cols": 1, "rows": 4, "items": [[0, 3, "yellow"], [0, 2, "red"], [0, 1, "blue"], [0, 0, "green"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Color the tower. 1. Green is at the bottom. 2. Yellow is on top. 3. Red is below yellow. 4. Blue is between green and red.", "hide": True}, {"k": "cube"}],
        [{"k": "gridmap", "cols": 5, "rows": 1, "items": [[0, 0, "triangle"], [1, 0, "circle"], [2, 0, "square"], [3, 0, "star"], [4, 0, "heart"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Find the shape. It is to the right of the circle. It is to the left of the star.", "hide": True}, {"k": "shapes2d", "shapes": ["triangle", "circle", "square", "star"]}],
    ],
    "exit": [
        [{"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "apple"], [1, 0, "banana"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Maha says: “The apple is to the right of the banana.” Circle True or False.", "hide": True}],
        [{"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "book"], [1, 0, "ball"], [2, 0, "can"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Circle 2 words.", "hide": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 5, "to": 20, "marks": [8, 15], "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "ends"}),
        ({"k": "patternblocks", "pieces": ["hexagon"]}, {"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}),
        ({"k": "position", "obj": "teddy"}, {"k": "placescene", "scene": "table", "ask": "Is the cat on or under the table?", "hide": True}),
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "ball"], [1, 0, "car"], [2, 0, "cat"]], "char": "none"}, {"k": "position", "obj": "ball"}),
    ],
    "ido": [
        ({"k": "gridmap", "cols": 4, "rows": 1, "items": [[0, 0, "circle"], [1, 0, "triangle"], [2, 0, "square"], [3, 0, "star"]], "char": "none"}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square", "star"]}),
        ({"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "triangle"], [0, 0, "square"]], "char": "none"}, {"k": "position", "obj": "cup"}),
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "cup"], [1, 0, "car"], [2, 0, "bucket"]], "char": "none"}, {"k": "position", "obj": "car"}),
    ],
    "wedo": [
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "dog"], [1, 0, "frog"], [2, 0, "cat"]], "char": "none"}, {"k": "position", "obj": "ball"}),
        ({"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "book"], [0, 0, "ball"]], "char": "none"}, {"k": "position", "obj": "ball"}),
        ({"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "pear"], [1, 0, "ball"]], "char": "none"}, {"k": "position", "obj": "apple"}),
        ({"k": "gridmap", "size": 3, "items": [[1, 1, "ball"], [0, 0, "car"]], "char": "star", "start": [1, 2], "mode": "arrows"}, {"k": "gridmap", "size": 3, "items": [[1, 1, "ball"], [0, 0, "car"]], "char": "star", "start": [0, 2], "mode": "arrows"}),
    ],
    "youdo": [
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "apple"], [1, 0, "ball"], [2, 0, "car"]], "char": "none"}, {"k": "position", "obj": "apple"}),
        ({"k": "gridmap", "cols": 1, "rows": 2, "items": [[0, 1, "cat"], [0, 0, "dog"]], "char": "none"}, {"k": "position", "obj": "ball"}),
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "cat"], [1, 0, "bird"], [2, 0, "frog"]], "char": "none"}, {"k": "position", "obj": "ball"}),
        ({"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "square"], [1, 0, "circle"]], "char": "none"}, {"k": "shapes2d", "shapes": ["square", "circle"]}),
        ({"k": "position", "obj": "teddy"}, {"k": "placescene", "scene": "table", "ask": "Look at the cat. Circle the word.", "hide": True}),
        ({"k": "gridmap", "size": 3, "items": [[1, 1, "car"], [0, 2, "star"]], "char": "circle", "start": [2, 1], "mode": "arrows"}, {"k": "gridmap", "size": 3, "items": [[1, 1, "car"], [0, 2, "star"]], "char": "ball", "start": [0, 0], "mode": "arrows"}),
        ({"k": "cube"}, {"k": "gridmap", "cols": 1, "rows": 4, "items": [[0, 3, "yellow"], [0, 2, "red"], [0, 1, "blue"], [0, 0, "green"]], "char": "none"}),
        ({"k": "shapes2d", "shapes": ["triangle", "circle", "square", "star"]}, {"k": "gridmap", "cols": 5, "rows": 1, "items": [[0, 0, "triangle"], [1, 0, "circle"], [2, 0, "square"], [3, 0, "star"], [4, 0, "heart"]], "char": "none"}),
    ],
    "exit": [
        ({"k": "gridmap", "cols": 2, "rows": 1, "items": [[0, 0, "apple"], [1, 0, "banana"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Maha says: “The apple is to the right of the banana.” Circle True or False.", "hide": True}),
        ({"k": "gridmap", "cols": 3, "rows": 1, "items": [[0, 0, "book"], [1, 0, "ball"], [2, 0, "can"]], "char": "none"}, {"k": "placescene", "scene": "table", "ask": "Circle 2 words.", "hide": True}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'hundred', 'multiples': 5, 'window': [1, 30]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='point', prompt='Point to the shape with 1 quarter shaded.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to B', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square']}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['on', 'under'], answer='under', correct_when='Shows under: under', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='point', prompt='Point to the middle one.', at=2, correct_when='Points to B (the car)', tool={'k': 'position', 'obj': 'ball'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the shape just to the left of the square.', at=2, correct_when='Points to B (the triangle)', tool={'k': 'gridmap', 'cols': 4, 'rows': 1, 'items': [[0, 0, 'circle'], [1, 0, 'triangle'], [2, 0, 'square'], [3, 0, 'star']], 'char': 'none'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'cup'}),
        dict(mode='point', prompt='Point to 2 words.', correct_when='Points to cup and bucket', tool={'k': 'position', 'obj': 'car'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['dog', 'cat'], answer='cat', correct_when='Points to or taps cat: the cat', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The pear is to the left of the ball.', tool={'k': 'position', 'obj': 'apple'}),
        dict(mode='build', prompt='Put a counter above the ball.', correct_when='Builds it: a star in the box above the ball (top middle)', tool={'k': 'gridmap', 'size': 3, 'items': [[1, 1, 'ball'], [0, 0, 'car']], 'char': 'star', 'start': [0, 2], 'mode': 'arrows'}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['apple', 'car'], answer='apple', correct_when='Points to or taps apple: the apple', tool={'k': 'position', 'obj': 'apple'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['above', 'below'], answer='above', correct_when='Shows above: above', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cat', 'bird', 'frog'], answer='bird', correct_when='Points to or taps bird: the bird', tool={'k': 'position', 'obj': 'ball'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The circle is to the right of the square.', tool={'k': 'gridmap', 'cols': 2, 'rows': 1, 'items': [[0, 0, 'square'], [1, 0, 'circle']], 'char': 'none'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['below', 'behind'], answer='below', correct_when='Shows below: below', tool={'k': 'position', 'obj': 'teddy'}),
        dict(mode='build', prompt='Put a counter to the right of the car.', correct_when='Builds it: a circle in the box to the right of the car (middle row, right)', tool={'k': 'gridmap', 'size': 3, 'items': [[1, 1, 'car'], [0, 2, 'star']], 'char': 'ball', 'start': [0, 0], 'mode': 'arrows'}),
        dict(mode='build', prompt='Follow the steps with a counter on the grid.', correct_when='Builds it: top to bottom: yellow, red, blue, green', tool={'k': 'gridmap', 'cols': 1, 'rows': 4, 'items': [[0, 3, 'yellow'], [0, 2, 'red'], [0, 1, 'blue'], [0, 0, 'green']], 'char': 'none'}),
        dict(mode='point', prompt='Point to the shape.', at=3, correct_when='Points to C (the square)', tool={'k': 'gridmap', 'cols': 5, 'rows': 1, 'items': [[0, 0, 'triangle'], [1, 0, 'circle'], [2, 0, 'square'], [3, 0, 'star'], [4, 0, 'heart']], 'char': 'none'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. The apple is to the left of the banana.', tool={'k': 'gridmap', 'cols': 2, 'rows': 1, 'items': [[0, 0, 'apple'], [1, 0, 'banana']], 'char': 'none'}),
        dict(mode='point', prompt='Point to 2 words.', correct_when='Points to book and can', tool={'k': 'gridmap', 'cols': 3, 'rows': 1, 'items': [[0, 0, 'book'], [1, 0, 'ball'], [2, 0, 'can']], 'char': 'none'}),
    ],
})
