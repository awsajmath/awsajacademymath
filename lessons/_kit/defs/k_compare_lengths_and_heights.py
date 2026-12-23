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
_C = ("red", "blue")
LEN = lambda n1, a, n2, b, **k: dict({"k": "unitmeasure", "mode": "length", "items": [{"name": n1, "len": a, "color": "red"}, {"name": n2, "len": b, "color": "blue"}]}, **k)
HT = lambda n1, a, n2, b, **k: dict({"k": "unitmeasure", "mode": "height", "items": [{"name": n1, "len": a, "color": "red"}, {"name": n2, "len": b, "color": "blue"}]}, **k)

WARM4 = [
    Wm(wq("Count the balls.", group("ball", 9, s=44), "{B}"), "9", "Count the balls.", "Counting", "fluency"),
    Wm(big("3 + 2 = {B}"), "5", "3 + 2 = ___", "Addition", "last term"),
    Wm(f'Circle the greater number.{choices([8, 5])}', "8", "Which is greater: 8 or 5?", "Compare", "last month"),
    Wm(wq("Circle the <b>square</b>.", wshapes("circle", "tri", "square")), "the square (on the right)", "Circle the square.", "Shape", "last term"),
]


def beside(a, b, gap=50):
    """picture fixes (4 Dec): two pictures side by side, bottoms on one line, so their sizes can be compared
    (the elephant next to the butterfly: the words short, long, large, small have something to compare with)."""
    import re
    import svg as _s
    parts, x, H, dims = "", 0, 0, []
    for p in (a, b):
        w = float(re.search(r'width="([\d.]+)"', p).group(1)); h = float(re.search(r'height="([\d.]+)"', p).group(1))
        dims.append((w, h, re.search(r'viewBox="([^"]+)"', p).group(1), re.sub(r'^<svg[^>]*>|</svg>$', '', p)))
        H = max(H, h)
    for w, h, vb, inner in dims:
        parts += f'<svg x="{x}" y="{H - h}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
        x += w + gap
    return nc(_s._svg(x - gap, H, parts))


ELE_BUT = beside(elephant(0.8), butterfly(0.4))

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
        dict(prompt="The ribbons do not start at the same line. Tamim says: “A is longer.” Is Tamim correct?",
             svg=lens([("A", 150), ("B", 200)], fs=34, h=40, start=False, offsets=[90, 0]),
             work=yes_no(), a="No. Line them up first: then B goes further, so B is longer.",
             notes="ASK: “Do they start at the same place?” No. Move A to the start (use real ribbons). “Now B goes further. B is longer.”"),
        dict(prompt="Circle the word.", svg=lens([("A", 6), ("B", 4)], kind="cubes", fs=34, h=40),
             work=fr("A is ___ than B.") + choices(["longer", "shorter"]),
             a="A is longer than B. (B is shorter than A.)",
             notes="Partner A says the first sentence, partner B says it the other way around. “A is longer than B. So B is shorter than A.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the taller flower.", svg=tall([("A", "flower", 140), ("B", "flower", 230)]),
             work=choices(["A", "B"]), a="B"),
        dict(stars=1, prompt="Circle the shorter tree.", svg=tall([("A", "tree", 240), ("B", "tree", 150)]),
             work=choices(["A", "B"]), a="B"),
        dict(stars=1, prompt="Circle the longer ribbon.", svg=lens([("A", 220), ("B", 330)], fs=34, h=40),
             work=choices(["A", "B"]), a="B"),
        dict(stars=2, prompt="Circle all the words for the elephant. Look at the butterfly next to it.", svg=ELE_BUT, work=words6(),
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
        dict(wide=True, prompt="Circle all the words for the butterfly. Look at the elephant next to it.", svg=ELE_BUT, work=words6(), a="light, small, short"),
        dict(wide=True, prompt="The crayon is ___ than the pencil. Circle the word.", svg=lens([("crayon", 180), ("pencil", 310)], kind="pencil", fs=32, h=40),
             work=choices(["longer", "shorter"]), a="shorter"),
    ],
)
L["student_intro"] = "In this lesson we will compare 2 things. We say longer, shorter or taller."
finish_warm(L, WARM4, "Touch each ball as you count; show 3 fingers and 2 more; build 8 and 5 with cubes; trace each shape.")

# ---------- Guide D (Y1 Spr B4 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 4 · Step 1 · Compare lengths and heights"
L["guide_url"] = "https://drive.google.com/file/d/1OwjIt8gQNd_hH9n60HD4UIkDqP50pqvh/view"
L["guide"] = guide(
    one="We can only compare two things when they start at the same line. Then: “___ is longer / shorter than ___” for length and “___ is taller / shorter than ___” for height.",
    dnm="line them up first (same start line, same floor). Then look at the other end: the one that goes further is longer (or taller).",
    model="Things lying flat on a dashed start line; things standing on one base line. Then cube trains and cube towers.",
    avoid="“Bigger” or “smaller” for length: say longer, shorter, taller. Measuring with units (next step).",
    strands=["counting (fluency)", "addition within 5 (last term)", "compare numbers (last month)", "shape (last term)"],
    checks=["Circle the tall tower.", "Circle the long ribbon.", "Tall is a height word."],
    gate="if a child does not know long, short and tall, stop. instructional assistant pre-teach: hold up a long and a short pencil, then a tall and a short bottle, and name each.",
    vocab=[("longer", "goes further"), ("shorter", "does not go as far"), ("taller", "goes higher")],
    words=["“Do they start at the same place?”", "“Look at the other end. Which goes further?”",
           "“Say it both ways: longer than, shorter than.”", "“It stands up: is it taller or shorter?”"],
    routine="Line them up → look at the other end → say it both ways.",
    route=["Pen and pencil on one start line: the pen is longer, the pencil is shorter (say it both ways).", "Sara and Mo on one floor: Sara is taller.", "Things that are not lined up: line them up first."],
    ido_watch=["<b>Compares without lining up:</b> “Do they start at the same place? Line them up.”",
               "<b>Says bigger:</b> “Is it lying flat or standing up? Say longer or taller.”"],
    talk="Partner A says one sentence (A is longer than B). Partner B says it the other way around (B is shorter than A).",
    wedo_watch=["<b>Trusts the end that sticks out (Tamim):</b> move the ribbon to the start line and look again.",
                "<b>Uses longer for height:</b> “It stands up. We say taller.”"],
    stuck="Use real objects: put both on the table edge (the start line) and slide a finger to the ends.",
    indep="Check every child's first ★ problem within 2 minutes. Real pencils, ribbons and cubes on the tables. Read every problem aloud.",
    skip="Protect: line up, compare, say longer, shorter, taller. Leave the ★★★ “not lined up” and “draw a longer one” problems for later.",
    exits=["Butterfly: light, small, short: describes an object with several words.", "The crayon is shorter than the pencil: uses the right word."],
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
          "Circling A. Response: “Which one goes up higher?”", tools=[HT("A", 3, "B", 7)]),
        N("In this problem we find the long ribbon.", "Long means it goes far.",
          ["Both start at the line.", "B goes further.", "Circle B."], "Hands far apart for “long”.", "Real ribbons on the table.",
          "Circling the thicker one. Response: “Which goes further?”", tools=[LEN("A", 3, "B", 7)]),
        N("In this problem we choose a height word.", "Tall is for things that stand up: height.",
          ["Height is how high.", "Tall is a height word.", "Circle tall."], "Read both words aloud with a gesture.", "Show a tall bottle and a long pencil.",
          "Circling long. Response: “Long is for things lying flat.”",
          stuck="Gate: if long, short and tall are not known, run the instructional assistant pre-teach first.", tools=[HT("bottle", 7, "pencil", 3)]),
    ],
    "ido": [
        N("In this problem we compare a pen and a pencil.", "They start at the same line, so the one that goes further is longer.",
          ["Both start at the line.", "Look at the other ends.", "The pen goes further.", "The pen is longer."],
          "Frame: “The pen is longer than the pencil.”", "Real pen and pencil on a tape line.",
          "Looking at the start, not the end. Response: “Look at the other end.”", say="“The pen is longer. The pencil is shorter.”",
          student="“The pen is longer than the pencil.”", tools=[LEN("pen", 8, "pencil", 6)]),
        N("In this problem we find the shorter ribbon.", "B does not go as far, so B is shorter.",
          ["Both start at the line.", "B stops first.", "B is shorter.", "Say: “A is longer than B.”"],
          "Hands close for “shorter”.", "Real ribbons.", "Circling A (longer). Response: “Shorter: which stops first?”", tools=[LEN("A", 8, "B", 5)]),
        N("In this problem Sara and Mo compare heights.", "They stand on one floor, so the one whose head is higher is taller.",
          ["Both stand on the floor.", "Look at the heads.", "Sara is higher.", "Sara is taller."],
          "Frame: “Sara is taller than Mo.”", "Two children stand back to back.",
          "Saying Sara is longer. Response: “She stands up. We say taller.”", student="“Sara is taller than Mo.”", tools=[HT("Sara", 8, "Mo", 6)]),
    ],
    "wedo": [
        N("In this problem we compare cube trains.", "Same start, same size cubes: the train that goes further is longer.",
          ["Both start at the line.", "A goes further.", "Circle A."], "Partners say: “A is longer.”", "Build the trains with cubes.",
          "Counting the wrong train. Response: “Which goes further?”", tools=[LEN("A", 7, "B", 4, unit="cubes", units=True)]),
        N("In this problem we compare towers.", "Both towers stand on the line: B goes higher, so B is taller.",
          ["Both stand on the line.", "B goes higher.", "Circle B."], "Hand up for “taller”.", "Build both towers.",
          "Circling A. Response: “Which top is higher?”", tools=[HT("A", 4, "B", 6, unit="cubes", units=True)]),
        N("In this problem the ribbons are not lined up.", "We must line them up first. Then B goes further, so B is longer.",
          ["Do they start at the same place? No.", "Line A up at the start.", "B goes further.", "Tamim is not correct."],
          "Frame: “Tamim is not correct because ___.”", "Real ribbons: move A to the line.",
          "Agreeing with Tamim. Response: “Do they start at the same place?”", tools=[LEN("A", 4, "B", 5, aligned=False)]),
        N("In this problem we say it both ways.", "If A is longer than B, then B is shorter than A.",
          ["A goes further: A is longer than B.", "So B is shorter than A."], "Partners say one sentence each.", "Point to each train as you say it.",
          "Circling longer twice. Response: “Is B longer than A?”", tools=[LEN("A", 6, "B", 4, unit="cubes", units=True)]),
    ],
    "youdo": [
        N("In this problem we find the taller flower.", "★ Both stand on the line: B goes higher.",
          ["Look at the line.", "Look at the tops.", "Circle B."], "Hand up for “taller”.", "Point to each top.",
          "Circling A. Response: “Which goes higher?”", tell="“Look at the tops.”", tools=[HT("A", 4, "B", 6)]),
        N("In this problem we find the shorter tree.", "★ B does not go as high: B is shorter.",
          ["Look at the tops.", "B is lower.", "Circle B."], "Hands close for “shorter”.", "Point to each top.",
          "Circling the taller tree. Response: “Shorter: which is lower?”", tell="“Shorter means not as high.”", tools=[HT("A", 6, "B", 4)]),
        N("In this problem we find the longer ribbon.", "★ Both start at the line: B goes further.",
          ["Look at the start line.", "Look at the ends.", "Circle B."], "Hands far apart for “longer”.", "Run a finger along each ribbon.",
          "Circling A. Response: “Which goes further?”", tell="“Look at the other end.”", tools=[LEN("A", 5, "B", 8)]),
        N("In this problem we describe an elephant.", "★★ More than one word can fit: an elephant is heavy, large and long.",
          ["Read each word with the teacher.", "Ask: is an elephant heavy?", "Circle every word that fits."],
          "Pre-teach with gestures: " + DESC, "Read each word aloud; ask yes or no for each.",
          "Circling only one word. Response: “Circle ALL the words that fit.”", tell="“Circle all the words that fit, not just one.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"]}]),
        N("In this problem we write longer or shorter.", "★★ B goes further, so A is shorter than B and B is longer than A.",
          ["Both start at the line.", "B goes further.", "A is shorter.", "B is longer."],
          "Frame: “A is shorter than B.”", "Build the trains with cubes.",
          "Circling the same word twice. Response: “Say it the other way.”", tell="“Say it both ways.”", tools=[LEN("A", 3, "B", 5, unit="cubes", units=True)]),
        N("In this problem we compare Ali and a tree.", "★★ Both stand on the ground: the tree goes higher.",
          ["Look at the ground line.", "Look at the tops.", "Circle the tree."], "Frame: “The tree is taller than Ali.”", "Point to each top.",
          "Circling Ali (a person must be taller). Response: “Which top is higher?”", tell="“Look at the tops.”", tools=[HT("Ali", 4, "tree", 6)]),
        N("In this problem the pencils are not lined up.", "★★★ B starts further along. Lined up, A goes further: A is longer.",
          ["Do they start at the same place? No.", "Find each start.", "A is longer."],
          "Frame: “A is longer because ___.”", "Real pencils: move B to A's start.",
          "Circling B because its end sticks out. Response: “Line them up first.”", tell="“Check the start first.”",
          tools=[LEN("A", 6, "B", 5, aligned=False)], reveals="Knows a fair compare needs a start line. Skip if overloaded."),
        N("In this problem we draw a longer ribbon.", "★★★ Start at the line and go further than the first ribbon.",
          ["Put the pencil on the start line.", "Draw past the end of the first ribbon.", "Check: does it go further?"],
          "Frame: “My ribbon is longer.”", "Lay a real ribbon first, then draw.",
          "Starting after the line. Response: “Start at the line.”", tell="“Start at the line.”",
          tools=[LEN("ribbon", 5, "my ribbon", 7)], reveals="Makes a longer length. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we describe a butterfly.", "A butterfly is light, small and short.",
          ["Read each word.", "Is it light? Yes. Small? Yes. Short? Yes.", "Circle all 3."], "Read each word aloud once.", "No prompting.",
          "Circling one word only. Note who needs more “circle all” practice.", reveals="Describes an object with several attributes (K.MD.A.1).",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}]),
        N("In this problem we compare a crayon and a pencil.", "Both start at the line. The crayon does not go as far: shorter.",
          ["Both start at the line.", "The crayon stops first.", "Circle shorter."], "Read it aloud once.", "No prompting.",
          "Circling longer. Note it for tomorrow's warm-up.", reveals="Compares length with the right word.", tools=[LEN("crayon", 4, "pencil", 7)]),
    ],
})
done(L)
# K page cap 4 (Tim, Q5): 2 I Do problems so they share one row; "shorter" is said both ways in I Do 1 and We Do 4.
L["ido"].pop(1)

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

BAL = lambda a, b: {"k": "scale", "mode": "balance", "left": [a], "right": [b]}
add_support(L, {
    "prereq": [
        S(["Build towers of 3 and 7 cubes.", "Stand both on the table.", "Point to the top that is higher: 7."], ["Draw 3 squares and 7 squares up from one line.", "Ring the tower that goes higher."],
          "“Tall goes high up.”", [HT("A", 3, "B", 7, unit="cubes", units=True)]),
        S(["Lay a short and a long ribbon from the table edge.", "Run a finger to each end."], ["Draw 2 lines from one start mark.", "Ring the line that goes further."],
          "“Long goes far.”", [LEN("A", 3, "B", 7)]),
        S(["Stand a bottle up: “tall”.", "Lay a pencil flat: “long”."], ["Draw a bottle standing up and a pencil lying down.", "Write “tall” by the bottle."],
          "“Things that stand up are tall. Height is how high.”", [HT("bottle", 7, "pencil", 3)]),
    ],
    "ido": [
        S(["Put a pen and a pencil on a tape start line.", "Slide a finger to each end.", "The pen goes further: longer."], ["Draw a start line and 2 lines from it.", "Ring the end that goes further."],
          "“Same start. The pen goes further, so the pen is longer. The pencil is shorter.”", [LEN("pen", 8, "pencil", 6)]),
        S(["2 children stand back to back on the floor.", "Put a hand flat on each head.", "The higher hand is taller."], ["Draw a floor line and 2 people on it.", "Draw a line across the top of the taller head."],
          "“Same floor. Sara's head is higher, so Sara is taller than Mo.”", [HT("Sara", 8, "Mo", 6)]),
    ],
    "wedo": [
        S(["Build trains of 7 and 4 cubes from one line.", "Look at the other ends.", "7 goes further: longer."], ["Draw 7 squares and 4 squares from a line.", "Ring the longer train."],
          "“Same start, same cubes. A goes further.”", [LEN("A", 7, "B", 4, unit="cubes", units=True)]),
        S(["Build towers of 4 and 6 cubes on the table.", "Point to the higher top: 6."], ["Draw 4 and 6 squares up from a line.", "Ring the higher top."],
          "“Same base line. B goes higher, so B is taller.”", [HT("A", 4, "B", 6, unit="cubes", units=True)]),
        S(["Lay 2 ribbons with different starts.", "Slide ribbon A back to the start line.", "Now B goes further."], ["Draw the 2 ribbons again from one start line.", "Ring the one that goes further."],
          "“Line them up first. Then compare the ends.”", [LEN("A", 4, "B", 5, aligned=False)]),
        S(["Build trains of 6 and 4 cubes.", "Say: “A is longer than B.”", "Say: “B is shorter than A.”"], ["Draw the 2 trains.", "Point to A: longer. Point to B: shorter."],
          "“One compare, two sentences.”", [LEN("A", 6, "B", 4, unit="cubes", units=True)]),
    ],
    "youdo": [
        S(["Stand 2 cube towers of 4 and 6 for the flowers.", "Point to the higher top."], ["Draw a line over the top of each flower.", "Ring the higher line."], "“Look at the tops. B goes higher.”", [HT("A", 4, "B", 6)]),
        S(["Stand 2 cube towers of 6 and 4 for the trees.", "Point to the lower top."], ["Draw a line over the top of each tree.", "Ring the lower line."], "“Shorter means not as high.”", [HT("A", 6, "B", 4)]),
        S(["Lay 2 ribbons from the table edge.", "Slide a finger to each end."], ["Draw the start line.", "Ring the end that goes further."], "“Same start. B goes further: longer.”", [LEN("A", 5, "B", 8)]),
        S(["Lift a heavy book and a light leaf. Say heavy, light.", "Show big hands for large, small hands for small."], ["Draw the elephant next to a cat.", "Say each word. Thumbs up if it fits."],
          "“An elephant is heavy, large and long. We can circle more than 1 word.”", [BAL("teddy", "leaf")]),
        S(["Build trains of 3 and 5 cubes.", "A stops first: shorter."], ["Draw 3 squares and 5 squares from a line.", "Point to A: shorter."], "“A is shorter than B. B is longer than A.”", [LEN("A", 3, "B", 5, unit="cubes", units=True)]),
        S(["Stand a small doll next to a tall bottle.", "Point to each top."], ["Draw a ground line.", "Draw a line over the tree top and Ali's head."], "“Same ground. The tree goes higher: taller.”", [HT("Ali", 4, "tree", 6)]),
        S(["Lay 2 pencils with different starts.", "Slide B back to A's start.", "Now A goes further."], ["Draw both pencils again from one start line.", "Ring the longer one."], "“B only looked longer. Lined up, A is longer.”", [LEN("A", 6, "B", 5, aligned=False)]),
        S(["Lay a ribbon on the start line.", "Lay a second ribbon that goes past its end."], ["Put the pencil on the start line.", "Draw past the end of the first ribbon."], "“Start at the line. Go further.”", [LEN("ribbon", 5, "my ribbon", 7)]),
    ],
    "exit": [
        S(["Hold a leaf: light. Show small hands.", "Say each word. Does it fit the butterfly?"], ["Draw the butterfly next to an elephant.", "Thumbs up for each word that fits."], "“A butterfly is light, small and short.”", [BAL("leaf", "teddy")]),
        S(["Put a crayon and a pencil on one start line.", "The crayon stops first."], ["Draw 2 lines from one start mark.", "Ring the line that stops first."], "“The crayon is shorter than the pencil.”", [LEN("crayon", 4, "pencil", 7)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count the balls.", ["Touch each ball.", "Say one number for each ball.", "Write 9."], "The last number we say is how many: 9.",
       "Frame: “There are 9 balls.”", "Put a counter on each ball as you count.", "Counting a ball twice. Response: “Touch each ball once.”",
       [{"k": "objects", "kind": "ball", "n": 9}],
       S(["Put 9 counters in a line.", "Move each one as you count."], ["Draw 9 dots on a ten frame.", "Count: 9."], "“The last number tells how many.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we add 3 and 2.", ["Show 3 fingers.", "Show 2 more fingers.", "Count all: 5."], "Add means put together: 3 and 2 make 5.",
       "Frame: “3 and 2 make 5.”", "Use 3 red and 2 yellow counters.", "Writing 32. Response: “Put them together and count.”",
       [{"k": "fingers", "n": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}],
       S(["Put 3 red and 2 yellow counters together.", "Count all: 5."], ["Draw 3 dots and 2 dots.", "Count all the dots: 5."], "“3 and 2 make 5 in all.”", [{"k": "tenframe", "count": 5}])),
    WG("In this box we compare 8 and 5.", ["Build 8 cubes and 5 cubes.", "Which tower is taller?", "Circle 8."], "8 is greater than 5: 8 cubes make a taller tower.",
       "Frame: “8 is greater than 5.”", "Build the two cube towers.", "Circling 5. Response: “Which has more?”",
       [{"k": "compare", "a": 8, "b": 5}],
       S(["Build towers of 8 and 5 cubes.", "Stand them side by side."], ["Draw 8 dots and 5 dots in rows.", "Match them up. 8 has more."], "“8 is greater than 5.”", [{"k": "compare", "a": 8, "b": 5}])),
    WG("In this box we find the square.", ["Look at the 3 shapes.", "Count the sides.", "Circle the shape with 4 sides the same."],
       "A square has 4 straight sides, all the same length.", "Frame: “This is a square.”", "Trace each shape with a finger.",
       "Circling the triangle. Response: “Count the sides: 3 or 4?”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
       S(["Hold a circle, triangle and square block.", "Run a finger along the sides. Count."], ["Draw a square.", "Number its 4 sides."], "“4 sides, all the same: a square.”",
         [{"k": "shapes2d", "shape": "square", "show": ["sides"]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 9}, {"k": "countmat", "n": 9, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 9}],
        [{"k": "fingers", "n": 5}, {"k": "tenframe", "count": 5}, {"k": "flashdots", "n": 5, "style": "fingers", "seconds": 2}],
        [{"k": "cube", "towers": [8, 5, 8]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [8, 5, 8]}, {"k": "compare", "a": 8, "b": 5}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "prereq": [
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "red"}, {"name": "B", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 3, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [3, 7]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 3, "color": "red"}, {"name": "B", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 3, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [3, 7]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 7, "color": "red"}, {"name": "pencil", "len": 3, "color": "blue"}]}, {"k": "matchline", "a": 7, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [7, 3]}],
    ],
    "ido": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "pen", "len": 8, "color": "red"}, {"name": "pencil", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [8, 6]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "Sara", "len": 8, "color": "red"}, {"name": "Mo", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [8, 6]}],
    ],
    "wedo": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 7, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "matchline", "a": 7, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [7, 4]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "matchline", "a": 4, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [4, 6]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "aligned": False}, {"k": "matchline", "a": 4, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [4, 5]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "matchline", "a": 6, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [6, 4]}],
    ],
    "youdo": [
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 4, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [4, 6]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}]}, {"k": "matchline", "a": 6, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [6, 4]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 5, "color": "red"}, {"name": "B", "len": 8, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 8, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [5, 8]}],
        [{"k": "sorter", "items": ["heavy", "light", "large", "small", "long", "short"], "groups": ["fits", "does not fit"]}, {"k": "balance", "left": ["teddy"], "right": ["leaf"]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "elephant", "len": 10, "color": "red"}, {"name": "butterfly", "len": 2, "color": "blue"}], "unit": "cubes"}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 3, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "matchline", "a": 3, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [3, 5]}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 4, "color": "red"}, {"name": "tree", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 4, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [4, 6]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "aligned": False}, {"k": "matchline", "a": 6, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [6, 5]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 5, "color": "red"}, {"name": "my ribbon", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [5, 7]}],
    ],
    "exit": [
        [{"k": "sorter", "items": ["heavy", "light", "large", "small", "long", "short"], "groups": ["fits", "does not fit"]}, {"k": "balance", "left": ["leaf"], "right": ["teddy"]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "elephant", "len": 10, "color": "red"}, {"name": "butterfly", "len": 2, "color": "blue"}], "unit": "cubes"}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 4, "color": "red"}, {"name": "pencil", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [4, 7]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 9}),
        ({"k": "partmat", "whole": 5, "parts": [3, 2], "start": "parts"}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 2]}),
        ({"k": "cube", "towers": [8, 5]}, {"k": "compare", "a": 8, "b": 5}),
        ({"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [3, 7]}, {"k": "cube", "n": 3}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 3, "color": "red"}, {"name": "B", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 3, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "bottle", "len": 7, "color": "red"}, {"name": "pencil", "len": 3, "color": "blue"}]}),
    ],
    "ido": [
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "pen", "len": 8, "color": "red"}, {"name": "pencil", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "unitmeasure", "mode": "height", "items": [{"name": "Sara", "len": 8, "color": "red"}, {"name": "Mo", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 8, "b": 6, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [7, 4]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 7, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "cube", "towers": [4, 6]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "aligned": False}, {"k": "matchline", "a": 4, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "cube", "towers": [6, 4]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}], "unit": "cubes", "units": True}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [2, 4, 6]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 4, "color": "red"}, {"name": "B", "len": 6, "color": "blue"}]}),
        ({"k": "cube", "towers": [2, 6, 4]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 4, "color": "blue"}]}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 5, "color": "red"}, {"name": "B", "len": 8, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 8, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "balance", "left": ["teddy"], "right": ["leaf"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small", "long", "short"], "groups": ["fits", "does not fit"]}),
        ({"k": "cube", "towers": [3, 5]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 3, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "Ali", "len": 4, "color": "red"}, {"name": "tree", "len": 6, "color": "blue"}]}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 5, "color": "blue"}], "aligned": False}, {"k": "matchline", "a": 6, "b": 5, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "ribbon", "len": 5, "color": "red"}, {"name": "my ribbon", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
    ],
    "exit": [
        ({"k": "balance", "left": ["leaf"], "right": ["teddy"]}, {"k": "sorter", "items": ["heavy", "light", "large", "small", "long", "short"], "groups": ["fits", "does not fit"]}),
        ({"k": "unitmeasure", "mode": "length", "items": [{"name": "crayon", "len": 4, "color": "red"}, {"name": "pencil", "len": 7, "color": "blue"}]}, {"k": "matchline", "a": 4, "b": 7, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'objects', 'kind': 'ball', 'n': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'fingers', 'n': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 5], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'cube', 'towers': [8, 5, 8]}),
        dict(mode='point', prompt='Point to the square.', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'hideNames': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the tall tower.', at=2, correct_when='Points to B (7 cubes)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 3, 'color': 'red'}, {'name': 'B', 'len': 7, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the long ribbon.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 3, 'color': 'red'}, {'name': 'B', 'len': 7, 'color': 'blue'}]}),
        dict(mode='hold_up', card='word', prompt='Show the tall card or the long card.', choices=['tall', 'long'], answer='tall', correct_when='Shows tall: tall', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'bottle', 'len': 7, 'color': 'red'}, {'name': 'pencil', 'len': 3, 'color': 'blue'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the longer card or the shorter card.', choices=['longer', 'shorter'], answer='longer', correct_when='Shows longer: The pen is longer than the pencil.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'pen', 'len': 8, 'color': 'red'}, {'name': 'pencil', 'len': 6, 'color': 'blue'}]}),
        dict(mode='hold_up', card='word', prompt='Show the Sara card or the Mo card.', choices=['Sara', 'Mo'], answer='Sara', correct_when='Shows Sara: Sara is taller. Mo is shorter.', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Sara', 'len': 8, 'color': 'red'}, {'name': 'Mo', 'len': 6, 'color': 'blue'}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the longer train.', at=1, correct_when='Points to A (7 cubes)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 7, 'color': 'red'}, {'name': 'B', 'len': 4, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the taller tower.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 4, 'color': 'red'}, {'name': 'B', 'len': 6, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tamim correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Line them up first: then B goes further, so B is longer.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 4, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}], 'aligned': False}),
        dict(mode='hold_up', card='word', prompt='Show the longer card or the shorter card.', choices=['longer', 'shorter'], answer='longer', correct_when='Shows longer: A is longer than B. (B is shorter than A.)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 4, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the taller flower.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 4, 'color': 'red'}, {'name': 'B', 'len': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the shorter tree.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 4, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the longer ribbon.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 5, 'color': 'red'}, {'name': 'B', 'len': 8, 'color': 'blue'}]}),
        dict(mode='tap', card='word', prompt='Point to all the words for the elephant.', choices=['short', 'long', 'heavy', 'light', 'large', 'small'], answers=['heavy', 'large', 'long'], correct_when='Points to heavy, large, long', tool={'k': 'sorter', 'items': ['heavy', 'light', 'large', 'small', 'long', 'short'], 'groups': ['fits', 'does not fit']}),
        dict(mode='hold_up', card='word', prompt='Show the longer card or the shorter card.', choices=['longer', 'shorter'], answer='shorter', correct_when='Shows shorter: A is shorter than B. (B is longer than A.)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 3, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the taller one.', correct_when='Points to the tree', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Ali', 'len': 4, 'color': 'red'}, {'name': 'tree', 'len': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the is that longer.', at=1, correct_when='Points to A. B looks longer, but it starts further along. Lined up, A is longer.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 6, 'color': 'red'}, {'name': 'B', 'len': 5, 'color': 'blue'}], 'aligned': False}),
        dict(mode='build', prompt='Use cubes to show a ribbon that is longer than this ribbon.', correct_when='Builds it: Any ribbon from the start line that goes further than the first one.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'ribbon', 'len': 5, 'color': 'red'}, {'name': 'my ribbon', 'len': 7, 'color': 'blue'}]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to all the words for the butterfly.', choices=['short', 'long', 'heavy', 'light', 'large', 'small'], answers=['light', 'small', 'short'], correct_when='Points to light, small, short', tool={'k': 'sorter', 'items': ['heavy', 'light', 'large', 'small', 'long', 'short'], 'groups': ['fits', 'does not fit']}),
        dict(mode='hold_up', card='word', prompt='Show the longer card or the shorter card.', choices=['longer', 'shorter'], answer='shorter', correct_when='Shows shorter: shorter', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'crayon', 'len': 4, 'color': 'red'}, {'name': 'pencil', 'len': 7, 'color': 'blue'}]}),
    ],
})
