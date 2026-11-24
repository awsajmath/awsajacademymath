"""Kindergarten · Compare lengths and heights.
Sources: WRM Y1 Spring Block 4 (Length and height) Step 1 teaching slides, worksheet, answers, true or false, TA
pre-teach and TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: pencils, ribbons and
cube trains lying flat and lined up at a dashed start line; children, flowers, trees and cube towers standing on one
base line. CCSS test types added (K.MD.A.1 test, Q1 and Q2): "circle all the words that describe" an elephant and a
butterfly (short, long, heavy, light, large, small). Year build yb31 (24 Nov): new design from the start."""
from lessons import yes_no
from defs._yb31 import (gd, N, attach, finish_warm, guide, vis, big, fr, pick, choices, wq, Wm, nc, W, done, NL,
                        lens, tall, elephant, butterfly, words6)
from defs._yb01 import group
from defs._yb18 import towers
from defs._k_w09 import tfn
from defs.k_number_bonds_to_10 import wshapes

UM = lambda: {"k": "unitmeasure", "mode": "length"}
RUL = lambda n=10: {"k": "ruler", "unit": "cm", "length": n, "start": 0, "end": n}
TOW = lambda a, b: {"k": "compare", "a": a, "b": b}

WARM4 = [
    Wm(wq("Count the balls.", group("ball", 9, s=44), "{B}"), "9", "Count the balls.", "Counting", "fluency"),
    Wm(big("8 + 3 = {B}"), "11", "Count on from 8. 8 + 3 = ___", "Count on", "last week"),
    Wm(f'Circle the greater number.{choices([8, 5])}', "8", "Which is greater: 8 or 5?", "Compare", "last month"),
    Wm(wq("Circle the <b>square</b>.", wshapes("circle", "tri", "square")), "the square (on the right)", "Circle the square.", "Shape", "last term"),
]

L = dict(
    id="K_Compare_lengths_and_heights", warm_h=30, check_h=46,
    tools=["unitmeasure", "compare", "cube", "ruler"],
    grade="Kindergarten",
    title="Compare lengths and heights",
    ican="I can compare 2 things: longer, shorter or taller.",
    ccss="K.MD.A.1, K.MD.A.2",
    wrm="WRM Year 1 · Spring Block 4 · Step 1",
    prereq=[
        dict(q=wq("Circle the <b>tall</b> tower.", tall([("A", "tower", 3), ("B", "tower", 7)], H=250)), a="B (7 cubes)",
             slide="Which tower is tall: A or B?"),
        dict(q=wq("Circle the <b>long</b> ribbon.", lens([("A", 140), ("B", 300)], fs=34, h=40)), a="B", slide="Which ribbon is long: A or B?"),
        dict(q=f'Which word is for <b>height</b>? Circle.{choices(["tall", "long"])}', a="tall", slide="Which word is for height: tall or long?"),
    ],
    intro=dict(
        vocab=[("longer", "goes further"), ("shorter", "does not go as far"), ("taller", "goes higher")],
        svg=lens([("pen", 330), ("pencil", 240)], kind="pencil", fs=32, h=40),
        rule="Line them up at one end. Look at the other end. The one that goes further is longer.",
        stem="The ___ is longer than the ___. The ___ is shorter than the ___.",
    ),
    ido=[
        dict(prompt="The pen and the pencil start at the same line. The pen is ___ than the pencil. Circle the word.",
             svg=lens([("pen", 330), ("pencil", 240)], kind="pencil", fs=32, h=40),
             work=choices(["longer", "shorter"]), a="The pen is longer than the pencil.",
             notes="Point to the dashed start line: “Both start here.” Run a finger to the other ends. “The pen goes further. The pen is longer than the pencil. The pencil is shorter than the pen.”"),
        dict(prompt="Which is shorter, A or B?", svg=lens([("A", 340), ("B", 220)], fs=34, h=40),
             work=choices(["A", "B"]), a="B is shorter.",
             notes="Both start at the line. “B does not go as far. B is shorter than A.” Say it both ways: “A is longer than B.”"),
        dict(prompt="Sara and Mo stand on the same floor. Who is taller?",
             svg=tall([("Sara", "kid", 200), ("Mo", "kid", 150)], gap=50),
             work=choices(["Sara", "Mo"]), a="Sara is taller. Mo is shorter.",
             notes="Point to the floor line: “Both stand on the floor.” Look at the tops: “Sara goes higher. Sara is taller than Mo.” For things that stand up we say taller."),
    ],
    wedo=[
        dict(prompt="Circle the longer train.", svg=lens([("A", 7), ("B", 4)], kind="cubes", fs=34, h=40),
             work=choices(["A", "B"]), a="A (7 cubes)",
             notes="Partners check: both trains start at the line. “A goes further. A is longer.”"),
        dict(prompt="Circle the taller tower.", svg=tall([("A", "tower", 4), ("B", "tower", 6)], H=230),
             work=choices(["A", "B"]), a="B",
             notes="Both towers stand on the line. “B goes higher. B is taller than A.”"),
        dict(prompt="The ribbons do not start at the same line. Tiny says: “A is longer.” Is Tiny correct?",
             svg=lens([("A", 150), ("B", 200)], fs=34, h=40, start=False, offsets=[90, 0]),
             work=yes_no(), a="No. Line them up first: A is 200 and B is 260, so B is longer.",
             notes="ASK: “Do they start at the same place?” No. Move A to the start (use real ribbons). “Now B goes further. B is longer.”"),
        dict(prompt="Circle the word.", svg=lens([("A", 6), ("B", 4)], kind="cubes", fs=34, h=40),
             work=fr("A is ___ than B.") + choices(["longer", "shorter"]),
             a="A is longer than B. (B is shorter than A.)",
             notes="Partner A says the first sentence, partner B says it the other way round. “A is longer than B. So B is shorter than A.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the taller flower.", svg=tall([("A", "flower", 140), ("B", "flower", 230)]),
             work=choices(["A", "B"]), a="B"),
        dict(stars=1, prompt="Circle the shorter tree.", svg=tall([("A", "tree", 240), ("B", "tree", 150)]),
             work=choices(["A", "B"]), a="B"),
        dict(stars=1, prompt="Circle the longer ribbon.", svg=lens([("A", 220), ("B", 330)], fs=34, h=40),
             work=choices(["A", "B"]), a="B"),
        dict(stars=2, prompt="Circle all the words for the elephant.", svg=elephant(0.6), work=words6(),
             a="heavy, large, long"),
        dict(stars=2, prompt="Circle the word.", svg=lens([("A", 3), ("B", 5)], kind="cubes", fs=34, h=40),
             work=fr("A is ___ than B.") + choices(["longer", "shorter"]),
             a="A is shorter than B. (B is longer than A.)"),
        dict(stars=2, prompt="Circle the taller one.", svg=tall([("Ali", "kid", 160), ("tree", "tree", 240)]),
             work=choices(["Ali", "tree"]), a="the tree"),
        dict(stars=3, prompt="The pencils do not start at the same line. Which is longer?",
             svg=lens([("A", 260), ("B", 200)], kind="pencil", fs=34, h=40, start=False, offsets=[0, 140]),
             work=choices(["A", "B"]), a="A. B looks longer, but it starts further along. Lined up, A is longer."),
        dict(stars=3, prompt="Draw a ribbon that is longer than this ribbon.", svg=W(lens([("", 200), ("", 0)], h=44, fs=34)),
             a="Any ribbon from the start line that goes further than the first one."),
    ],
    exit=[
        dict(wide=True, prompt="Circle all the words for the butterfly.", svg=butterfly(0.8), work=words6(), a="light, small, short"),
        dict(wide=True, prompt="The pen is ___ than the pencil. Circle the word.", svg=lens([("pen", 330), ("pencil", 230)], kind="pencil", fs=32, h=40),
             work=choices(["longer", "shorter"]), a="longer"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 things. We say longer, shorter or taller."
finish_warm(L, WARM4, "Touch each ball as you count; count on with fingers from 8; build 8 and 5 with cubes; trace each shape.")

# ---------- Guide D (Y1 Spr B4 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 4 · Step 1 · Compare lengths and heights"
L["guide_url"] = "https://drive.google.com/file/d/1OwjIt8gQNd_hH9n60HD4UIkDqP50pqvh/view"
L["guide"] = guide(
    one="We can only compare two things when they start at the same line. Then: “___ is longer / shorter than ___” for length and “___ is taller / shorter than ___” for height.",
    dnm="line them up first (same start line, same floor). Then look at the other end: the one that goes further is longer (or taller).",
    model="Things lying flat on a dashed start line; things standing on one base line. Then cube trains and cube towers.",
    avoid="“Bigger” or “smaller” for length: say longer, shorter, taller. Measuring with units (next step).",
    strands=["counting (fluency)", "count on (last week)", "compare numbers (last month)", "shape (last term)"],
    checks=["Circle the tall tower.", "Circle the long ribbon.", "Tall is a height word."],
    gate="if a child does not know long, short and tall, stop. TA pre-teach: hold up a long and a short pencil, then a tall and a short bottle, and name each.",
    vocab=[("longer", "goes further"), ("shorter", "does not go as far"), ("taller", "goes higher")],
    words=["“Do they start at the same place?”", "“Look at the other end. Which goes further?”",
           "“Say it both ways: longer than, shorter than.”", "“It stands up: is it taller or shorter?”"],
    routine="Line them up → look at the other end → say it both ways.",
    route=["Pen and pencil on one start line: the pen is longer, the pencil is shorter (say it both ways).", "Sara and Mo on one floor: Sara is taller.", "Things that are not lined up: line them up first."],
    ido_watch=["<b>Compares without lining up:</b> “Do they start at the same place? Line them up.”",
               "<b>Says bigger:</b> “Is it lying flat or standing up? Say longer or taller.”"],
    talk="Partner A says one sentence (A is longer than B). Partner B says it the other way round (B is shorter than A).",
    wedo_watch=["<b>Trusts the end that sticks out (Tiny):</b> move the ribbon to the start line and look again.",
                "<b>Uses longer for height:</b> “It stands up. We say taller.”"],
    stuck="Use real objects: put both on the table edge (the start line) and slide a finger to the ends.",
    indep="Check every child's first ★ problem within 2 minutes. Real pencils, ribbons and cubes on the tables. Read every problem aloud.",
    skip="Protect: line up, compare, say longer, shorter, taller. Leave the ★★★ “not lined up” and “draw a longer one” problems for later.",
    exits=["Butterfly: light, small, short: describes an object with several words.", "The pen is longer than the pencil: uses the right word."],
    show="Show two pencils that are not lined up. “Can we compare yet? What do we do first?” (Line them up.)",
    stems="“The ___ is longer than the ___.” “The ___ is shorter than the ___.” “The ___ is taller than the ___.”",
    support="Real pencils, ribbons, cube trains and towers. A strip of tape on the table as the start line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: longer, shorter, taller.",
                      point="To compare fairly, both things start at the same place. Then the one that goes further is longer, and the one that goes higher is taller.",
                      ell="Pre-teach 3 words with gestures: longer (hands far apart, flat), shorter (hands close), taller (hand up high).",
                      student="“The pen is longer than the pencil.” Choral, partner, alone.",
                      tier2="Real objects on a tape start line before any picture.")

DESC = ("heavy = hard to lift; light = easy to lift; large = big; small = little; long and short = length.")
attach(L, {
    "prereq": [
        N("In this problem we find the tall tower.", "Tall means it goes high up.",
          ["Look at the tops.", "B goes higher.", "Circle B."], "Hand up high for “tall”.", "Real cube towers of 3 and 7.",
          "Circling A. Response: “Which one goes up higher?”", tools=[TOW(3, 7)]),
        N("In this problem we find the long ribbon.", "Long means it goes far.",
          ["Both start at the line.", "B goes further.", "Circle B."], "Hands far apart for “long”.", "Real ribbons on the table.",
          "Circling the thicker one. Response: “Which goes further?”", tools=[UM()]),
        N("In this problem we choose a height word.", "Tall is for things that stand up: height.",
          ["Height is how high.", "Tall is a height word.", "Circle tall."], "Read both words aloud with a gesture.", "Show a tall bottle and a long pencil.",
          "Circling long. Response: “Long is for things lying flat.”",
          stuck="Gate: if long, short and tall are not known, run the TA pre-teach first."),
    ],
    "ido": [
        N("In this problem we compare a pen and a pencil.", "They start at the same line, so the one that goes further is longer.",
          ["Both start at the line.", "Look at the other ends.", "The pen goes further.", "The pen is longer."],
          "Frame: “The pen is longer than the pencil.”", "Real pen and pencil on a tape line.",
          "Looking at the start, not the end. Response: “Look at the other end.”", say="“The pen is longer. The pencil is shorter.”",
          student="“The pen is longer than the pencil.”", tools=[UM()]),
        N("In this problem we find the shorter ribbon.", "B does not go as far, so B is shorter.",
          ["Both start at the line.", "B stops first.", "B is shorter.", "Say: “A is longer than B.”"],
          "Hands close for “shorter”.", "Real ribbons.", "Circling A (longer). Response: “Shorter: which stops first?”", tools=[UM()]),
        N("In this problem Sara and Mo compare heights.", "They stand on one floor, so the one whose head is higher is taller.",
          ["Both stand on the floor.", "Look at the heads.", "Sara is higher.", "Sara is taller."],
          "Frame: “Sara is taller than Mo.”", "Two children stand back to back.",
          "Saying Sara is longer. Response: “She stands up. We say taller.”", student="“Sara is taller than Mo.”", tools=[TOW(5, 7)]),
    ],
    "wedo": [
        N("In this problem we compare cube trains.", "Same start, same size cubes: the train that goes further is longer.",
          ["Both start at the line.", "A goes further.", "Circle A."], "Partners say: “A is longer.”", "Build the trains with cubes.",
          "Counting the wrong train. Response: “Which goes further?”", tools=[{"k": "cube"}]),
        N("In this problem we compare towers.", "Both towers stand on the line: B goes higher, so B is taller.",
          ["Both stand on the line.", "B goes higher.", "Circle B."], "Hand up for “taller”.", "Build both towers.",
          "Circling A. Response: “Which top is higher?”", tools=[TOW(4, 6)]),
        N("In this problem the ribbons are not lined up.", "We must line them up first. Then B goes further, so B is longer.",
          ["Do they start at the same place? No.", "Line A up at the start.", "B goes further.", "Tiny is not correct."],
          "Frame: “Tiny is not correct because ___.”", "Real ribbons: move A to the line.",
          "Agreeing with Tiny. Response: “Do they start at the same place?”", tools=[UM()]),
        N("In this problem we say it both ways.", "If A is longer than B, then B is shorter than A.",
          ["A goes further: A is longer than B.", "So B is shorter than A."], "Partners say one sentence each.", "Point to each train as you say it.",
          "Circling longer twice. Response: “Is B longer than A?”", tools=[{"k": "cube"}]),
    ],
    "youdo": [
        N("In this problem we find the taller flower.", "★ Both stand on the line: B goes higher.",
          "1. Look at the line. 2. Look at the tops. 3. Circle B.", "Hand up for “taller”.", "Point to each top.",
          "Circling A. Response: “Which goes higher?”", tell="“Look at the tops.”", tools=[TOW(4, 6)]),
        N("In this problem we find the shorter tree.", "★ B does not go as high: B is shorter.",
          "1. Look at the tops. 2. B is lower. 3. Circle B.", "Hands close for “shorter”.", "Point to each top.",
          "Circling the taller tree. Response: “Shorter: which is lower?”", tell="“Shorter means not as high.”", tools=[TOW(6, 4)]),
        N("In this problem we find the longer ribbon.", "★ Both start at the line: B goes further.",
          "1. Look at the start line. 2. Look at the ends. 3. Circle B.", "Hands far apart for “longer”.", "Run a finger along each ribbon.",
          "Circling A. Response: “Which goes further?”", tell="“Look at the other end.”", tools=[UM()]),
        N("In this problem we describe an elephant.", "★★ More than one word can fit: an elephant is heavy, large and long.",
          "1. Read each word with the teacher. 2. Ask: is an elephant heavy? 3. Circle every word that fits.",
          "Pre-teach with gestures: " + DESC, "Read each word aloud; ask yes or no for each.",
          "Circling only one word. Response: “Circle ALL the words that fit.”", tell="“Circle all the words that fit, not just one.”"),
        N("In this problem we write longer or shorter.", "★★ B goes further, so A is shorter than B and B is longer than A.",
          "1. Both start at the line. 2. B goes further. 3. A is shorter. 4. B is longer.",
          "Frame: “A is shorter than B.”", "Build the trains with cubes.",
          "Circling the same word twice. Response: “Say it the other way.”", tell="“Say it both ways.”", tools=[{"k": "cube"}]),
        N("In this problem we compare Ali and a tree.", "★★ Both stand on the ground: the tree goes higher.",
          "1. Look at the ground line. 2. Look at the tops. 3. Circle the tree.", "Frame: “The tree is taller than Ali.”", "Point to each top.",
          "Circling Ali (a person must be taller). Response: “Which top is higher?”", tell="“Look at the tops.”", tools=[TOW(4, 6)]),
        N("In this problem the pencils are not lined up.", "★★★ B starts further along. Lined up, A goes further: A is longer.",
          "1. Do they start at the same place? No. 2. Find each start. 3. A is longer.",
          "Frame: “A is longer because ___.”", "Real pencils: move B to A's start.",
          "Circling B because its end sticks out. Response: “Line them up first.”", tell="“Check the start first.”",
          tools=[UM()], reveals="Knows a fair compare needs a start line. Skip if overloaded."),
        N("In this problem we draw a longer ribbon.", "★★★ Start at the line and go further than the first ribbon.",
          "1. Put the pencil on the start line. 2. Draw past the end of the first ribbon. 3. Check: does it go further?",
          "Frame: “My ribbon is longer.”", "Lay a real ribbon first, then draw.",
          "Starting after the line. Response: “Start at the line.”", tell="“Start at the line.”",
          tools=[UM()], reveals="Makes a longer length. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we describe a butterfly.", "A butterfly is light, small and short.",
          ["Read each word.", "Is it light? Yes. Small? Yes. Short? Yes.", "Circle all 3."], "Read each word aloud once.", "No prompting.",
          "Circling one word only. Note who needs more “circle all” practice.", reveals="Describes an object with several attributes (K.MD.A.1)."),
        N("In this problem we compare a pen and a pencil.", "The pen goes further: longer.",
          ["Both start at the line.", "The pen goes further.", "Circle longer."], "Read it aloud once.", "No prompting.",
          "Circling shorter. Note it for tomorrow's warm-up.", reveals="Compares length with the right word."),
    ],
})
done(L)
# K page cap 4 (Tim, Q5): 2 I Do problems so they share one row; "shorter" is said both ways in I Do 1 and We Do 4.
L["ido"].pop(1)
