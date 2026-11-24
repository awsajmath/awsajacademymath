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
        dict(prompt="Circle the shape to the left of the square.", svg=row(["circle", "triangle", "square", "star"], s=80, labels=["A", "B", "C", "D"]),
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
        dict(prompt="Tiny says: “The pear is to the right of the ball.” Circle True or False.", svg=row(["pear", "ball"], s=90, labels=["pear", "ball"]),
             work=TF, a="False. The pear is to the left of the ball."),
        dict(prompt="Draw a star above the ball.", svg=grid3({(1, 1): "ball", (2, 0): "car"}), work="", a="a star in the box above the ball (top middle)"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the thing to the left of the ball.", svg=row(["apple", "ball", "car"], s=86, labels=["apple", "ball", "car"]),
             work=P("apple", "car"), a="the apple"),
        dict(stars=1, prompt="Circle the word.", svg=shelf(["cat"], ["dog"]), work=sent("The cat is", ["above", "below"], "the dog."), a="above"),
        dict(stars=1, prompt="Circle the animal between the cat and the frog.", svg=row(["cat", "bird", "frog"], s=86, labels=["cat", "bird", "frog"]),
             work=P("cat", "bird", "frog"), a="the bird"),
        dict(stars=2, prompt="Tiny says: “The circle is to the left of the square.” Circle True or False.", svg=row(["square", "circle"], s=90),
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
        dict(wide=True, prompt="Tiny says: “The apple is to the right of the banana.” Circle True or False.", svg=row(["apple", "banana"], s=100, labels=["apple", "banana"]),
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
    wedo_watch=["<b>Agrees with Tiny:</b> “Hold up your L-hand. Which side is the pear?”", "<b>Uses “near” or “by”:</b> “Use our words: left, right, above, below, between.”"],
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
        N("In this problem we find left of the square.", "Left is the side of the L-hand; the triangle is next to the square on that side.",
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
        N("In this problem we check Tiny's idea.", "The pear is on the left side, so Tiny is wrong.", ["Hold up the L-hand.", "The pear is on the left.", "Circle False."],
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
        N("In this problem we check Tiny's idea.", "The circle is on the right of the square.", ["Find the square.", "The circle is on the right.", "Circle False."],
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
          tell="“Do 1 clue at a time. Tick each clue.”", reveals="Follows several position clues. Skip if overloaded.", tools=[{"k": "cube"}]),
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
