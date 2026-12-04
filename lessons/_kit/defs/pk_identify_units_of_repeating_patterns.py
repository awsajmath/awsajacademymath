"""PK4 · Identify units of repeating patterns (Summer Block 5 Step 1).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 1: the teaching slides ("What pattern can you
see? What is the repeat?": pink, yellow, blue buttons; red square and blue round buttons; large and small acorns;
apple, banana, pear; loops of 3 units pulled out), the step page (notes and guidance: pull out the unit of repeat from
a line of cubes, hear the repeat in songs and actions; key questions, sentence stems, adult-led activities: loose parts
and beads with at least 3 units of repeat, large movement patterns outside, a pattern station) and its Guide D
teaching guide. All pictures are redrawn."""
from defs._pk_b9b import (fit, vline, dbox, _gd, V, side, stack, frame, choose, pline, pulled, ubox, unit_card, train, cards, guide, attach,
                          RED, YEL, GRN, BLUE, PUR, PNK)
from defs._pk_a import dice, one
from defs._pk_b2 import two_plates
from defs._pk_b4 import thing
from defs._pk_b4 import shape

PB, YB, BB = ("button", PNK), ("button", YEL), ("button", "#2f9fd6")
RC, BC = ("counter", RED), ("counter", BLUE)
BIG, SML = ("acorn", None, 1.0), ("acorn", None, 0.6)
F = lambda s: frame(s, pad=10)

L = dict(
    id="PK_Identify_units_of_repeating_patterns", warm_h=30, check_h=46,
    tools=["patternmaker", "cube", "counters", "objects"],
    grade="PK4",
    title="Identify units of repeating patterns",
    ican="I can find the repeat in a pattern.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 1",
    student_intro="In this lesson we will find the repeat.",
    warm4=[
        dict(q=f'Count the dots.{V(dice(5, s=130, face="#fff6dc"))}', a="5", slide="Count the dots.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the longer pencil.{V(stack(F(thing("pencil", L=300)), F(thing("pencil", L=170)), gap=20))}',
             a="the top pencil", slide="Circle the longer pencil.", strand="Length", when="last month", calc=False),
        dict(q=f'Circle the fair share.{V(stack(F(two_plates(3, 3, "date", s=54, pw=190)), F(two_plates(4, 2, "date", s=46, pw=190)), gap=16))}',
             a="the top plates (3 and 3)", slide="Circle the fair share.", strand="Sharing", when="last week", calc=False),
        dict(q=f'Circle the shape with 4 sides.{V(side(F(shape("circle", 100)), F(shape("triangle", 100)), F(shape("square", 100)), gap=18))}',
             a="the square (on the right)", slide="Circle the shape with 4 sides.", strand="Shape", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(pline([RC, BC, RC, BC, RC], s=70, blanks=1, q=True), choose(["counter", "counter"], s=70, col=[RED, BLUE], write=False), gap=20))}',
             a="the blue counter", slide="Red, blue, red, blue, red ... Circle what comes next."),
        dict(q=f'Circle the small shell.{V(side(F(one("shell", 130)), F(one("shell", 70)), gap=40))}',
             a="the small shell (on the right)", slide="Circle the small shell."),
    ],
    intro=dict(
        vocab=[("pattern", "it goes again and again"), ("repeat", "the part that comes back"), ("again", "one more time")],
        svg=pulled([RC, BC, BC] * 3, 3, s=56),
        rule="The repeat is the part that comes again and again.",
        stem="This is a ___ pattern. The repeat is ___.",
    ),
    ido=[
        dict(prompt="Find the pattern. Find the repeat.", svg=pulled([PB, YB, BB] * 3, 3, s=80),
             a="“This is a pink, yellow, blue pattern. The repeat is pink, yellow, blue.”",
             notes="SAY: 'Point and say it with me: pink, yellow, blue, pink, yellow, blue ...' DO: Lift the first 3 buttons down into a box. "
                   "SAY: 'Pink, yellow, blue. Then it goes again.' Pull down the next 3: 'Do they match?' Yes. All say: 'The repeat is pink, yellow, blue.'"),
        dict(prompt="Find the repeat: big acorn, small acorn.", svg=pulled([BIG, SML] * 4, 2, s=86),
             a="“This is a big, small pattern. The repeat is big acorn, small acorn.”",
             notes="SAY: 'All the acorns are the same color. What changes?' Point: 'big, small, big, small.' DO: Pull out big, small. "
                   "SAY: 'The repeat is big, small. It goes again and again.' Children show big (arms wide) and small (hands close)."),
    ],
    wedo=[
        dict(prompt="Find the repeat. Show it.", svg=pline([("apple", None), ("banana", None), ("pear", None)] * 3, s=80),
             a="apple, banana, pear",
             notes="ASK: 'What pattern can you see?' Chant the fruit together. A child moves one repeat down (real fruit or fruit cards). "
                   "ASK: 'Does the next one match?' A child moves it. All say: 'The repeat is apple, banana, pear.'"),
        dict(prompt="Find the repeat: clap, clap, jump.", svg=cards(["clap", "clap", "jump"] * 2, s=80),
             a="clap, clap, jump",
             notes="Do the movement pattern outside or on the carpet: clap, clap, jump, clap, clap, jump. ASK: 'What is the repeat?' "
                   "Children say it and do it once: 'clap, clap, jump.' SAY: 'Now again!' The class does it 3 times."),
        dict(prompt="Show the repeat 3 times: red, yellow, yellow.", svg=stack(train([RED, YEL, YEL] * 3, s=56), ubox(3, 3, s=50, cube=True, write=False), gap=26),
             a="3 repeats of red, yellow, yellow",
             notes="Show a cube train: red, yellow, yellow, again and again. A child snaps off one repeat: 'red, yellow, yellow.' "
                   "Lay the 3 repeats side by side: 'They are all the same.' Children build one repeat each at their tables."),
        dict(prompt="Find where the repeat starts again.", svg=pline([("drum", None), ("bell", None), ("bell", None)] * 3, s=78, u=3, loops=1),
             a="after drum, bell, bell: the next drum",
             notes="Play it with a drum and a bell: drum, bell, bell. ASK: 'Where does it start again?' A child points to the second drum. "
                   "Loop the repeat with a finger. All say: 'The repeat is drum, bell, bell.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the repeat.",
             svg=fit(stack(pline([("stone", None), ("shell", None)] * 2, s=80), side(F(unit_card(["stone", "shell"], s=60)), F(unit_card(["stone", "stone"], s=60)), gap=30), gap=30)),
             a="the stone, shell card (on the left)"),
        dict(stars=1, prompt="Draw a loop around 1 repeat.", svg=side(train([YEL, YEL, GRN] * 2, s=70, vertical=True), gap=0, write=True),
             a="a loop around yellow, yellow, green"),
        dict(stars=2, prompt="Color the repeat. Then color it again.",
             svg=stack(train([GRN, RED, BLUE] * 2, s=46), ubox(1, 3, s=72, cube=True, write=False), ubox(1, 3, s=72, cube=True, write=False), gap=22),
             a="green, red, blue; green, red, blue"),
        dict(stars=3, prompt="Draw the repeat: big ball, small ball.", svg=side(vline([("ball", None, 1.0), ("ball", None, 0.55)] * 3, s=90), stack(dbox(130), dbox(130), gap=24), gap=60, write=True),
             a="a big ball then a small ball"),
    ],
    exit=[
        dict(wide=True, prompt="Show the repeat. Say: “The repeat is ___.”",
             svg=stack(train([RED, BLUE, BLUE] * 3, s=64), ubox(1, 3, s=64, cube=True, write=False), gap=30), work="",
             a="red, blue, blue (“The repeat is red, blue, blue.”)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 1 · Identify units of repeating patterns"
L["guide_url"] = "https://drive.google.com/file/d/10e6HbUk5RLhVgwf0jHUFKvFZBjxWJo3E/view"
L["guide"] = guide(
    one_line="A repeating pattern is made of a repeat that comes again and again. Children pull out the repeat and say: “This is a ___ pattern. The repeat is ___.”",
    dnm="pull out the WHOLE repeat and check the next one matches. Do not just say the next one.",
    model="Pull each repeat down from a line of cubes or buttons into its own box.",
    avoid="Letter codes (AB, ABC). Asking children to make up their own rule (that is Steps 2 and 3).",
    rotate="number, length, sharing, shape",
    check=["Continue an AB pattern: say what comes next.", "Name colors and sizes: big and small."],
    gate="if a child cannot copy and continue an AB pattern, copy it with real objects under the model first.",
    words=["<b>pattern</b> = it goes again and again", "<b>repeat</b> = the part that comes back", "<b>again</b> = one more time"],
    tw=["“What pattern can you see?”", "“What is the repeat?”", "“Pull out one repeat. Does the next one match?”"],
    routine="Point and say the pattern together, find where it starts again, pull out one repeat, check the next matches, say the stem.",
    ido_route=["Buttons: pink, yellow, blue. Pull out 3 repeats.", "Acorns: big, small. The color is the same; the size changes."],
    ido_watch=["<b>Says only the next one:</b> “Pull out the whole repeat. Now do that part again.”",
               "<b>Thinks all acorns are the same:</b> “Same color. Look at the size.”"],
    wedo="Fruit (apple, banana, pear), an action pattern (clap, clap, jump), a cube train to snap into repeats, and a drum and bell sound pattern.",
    wedo_watch=["<b>Cuts the repeat in the wrong place:</b> line the repeats up: “Do these match?”"],
    youdo="Read each prompt aloud. Cubes, stones and shells on the tables. Check every child's first ★ problem within 2 minutes.",
    skip="Protect: find and say the repeat. Leave drawing the size pattern (★★★) until colors are secure.",
    exit_items=["Show a red, blue, blue cube train. “Pull out the repeat.” Child snaps off red, blue, blue.",
                "Child says: “This is a red, blue, blue pattern. The repeat is red, blue, blue.”"],
    showcall="Outside, do a big movement pattern: arms up, arms out, arms out. “What is the repeat?” Children copy it 3 times.",
    sheet="Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“This is a ___ pattern.” “The repeat is ___.” “The ___ comes next in the pattern.”",
    support="A cube pattern strip to copy under. Forced choice: “Is the repeat red, blue or red, blue, blue?”",
    resources="WRM Reception Summer Block 5 Step 1 slides and adult-led ideas (loose parts and beads, movement patterns, a pattern station). "
              "Get ready: buttons (pink, yellow, blue), acorn or big and small cards, fruit cards, multilink cubes, a drum and a bell, stones and shells.",
)
L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                         "Rotate: number, length, sharing, shape.</p>")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; lay 2 real pencils side by side; share real dates onto 2 plates; trace each shape's sides.")
L["learn_guide"] = _gd(intro="In this lesson we will find the repeat.", point="The repeat is the part that comes again and again.",
                       ell="Pre-teach 3 words: pattern (point along the line), repeat (pull a part down), again (roll your hands: one more time).",
                       student="“This is a ___ pattern. The repeat is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Pull real cubes down from a line into a box.")
CUBE, CNT, OBJ, PM = {"k": "cube"}, {"k": "counters", "n": 6, "color": "red"}, {"k": "objects"}, {"k": "patternmaker"}
attach(L, {
    "prereq": [
        _gd(intro="In this problem we find what comes next. Red, blue, red, blue, red.",
            steps=["Point and say: red, blue, red, blue, red.", "Say what comes after red.", "Circle the blue counter."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "colors", "repeats": 2, "blanks": 2}], point="The part red, blue repeats, so after red comes blue.", ell="Frame: “Blue comes next.”",
            tier2="Build it with real red and blue counters.", watch="Circling red. Response: “Say it with me. After red comes ...? Blue, every time.”",
            stuck="Gate: if a child cannot continue, copy the pattern with real counters under the model.", say="“What comes next? How do you know?”"),
        _gd(intro="In this problem we find the small shell.",
            steps=["Look at both shells.", "Show big with your arms.", "Circle the small one."],
            tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "blue"}, {"kind": "ball", "n": 1, "color": "blue", "size": "small"}]}], point="Big and small: put them side by side; the small one takes up less space.", ell="Gesture: arms wide for big, hands close for small.",
            tier2="Hold a big and a small real shell.", watch="Circling the big one. Response: “Show me small with your hands. Which one?”", say="“Which one is small? How do you know?”"),
    ],
    "ido": [
        _gd(intro="In this problem we find the repeat in a button pattern.",
            steps=["Point and say: pink, yellow, blue ...", "Find where pink comes again.", "Pull out pink, yellow, blue.", "Check the next 3 match.", "Say: “The repeat is pink, yellow, blue.”"],
            tools=[{"k": "patternmaker", "pattern": "ABC", "items": "colors", "repeats": 3, "blanks": 0}], point="A pattern is one repeat again and again. The repeat is pink, yellow, blue: then it starts again.", say="“What is the repeat? How do you know where it stops?”",
            student="“This is a pink, yellow, blue pattern. The repeat is pink, yellow, blue.”",
            ell="Point to each button as you say its color.", tier2="Use real buttons; move each repeat into a bowl.",
            watch="Pulling out only pink, yellow. Response: “Does the next one start with blue? No, pink. So blue is in the repeat.”"),
        _gd(intro="In this problem the acorns change size. What is the repeat?",
            steps=["Say: big, small, big, small.", "Pull out big, small.", "Check the next 2 match.", "Say: “The repeat is big, small.”"],
            tools=[{"k": "objects", "items": [{"kind": "ball", "n": 4, "color": "blue"}, {"kind": "ball", "n": 4, "color": "blue", "size": "small"}]}, {"k": "patternmaker", "pattern": "AB", "items": "shape", "repeats": 4, "blanks": 0}], point="A pattern can repeat by size, not color: big, small, big, small.", say="“What changes? What is the repeat?”", student="“The repeat is big acorn, small acorn.”",
            ell="Arms wide: big. Hands close: small.", tier2="Big and small real objects (2 sizes of ball).",
            watch="Saying there is no pattern. Response: “Same color. Look at the size: big, small, again and again.”"),
    ],
    "wedo": [
        _gd(intro="In this problem we pull out the fruit repeat.",
            steps=["Chant: apple, banana, pear ...", "Move one repeat down.", "Move the next one down. Do they match?", "Say the repeat."],
            tools=[{"k": "patternmaker", "pattern": "ABC", "items": "objects", "repeats": 3, "blanks": 0}], point="Pull out a repeat of 3: it ends just before apple comes again.", say="“Does the next one match? So where does the repeat end?”", student="“The repeat is apple, banana, pear.”",
            ell="Hold up each fruit card as you say it.", tier2="Real fruit or fruit cards to move.",
            watch="Moving apple, banana only. Response: “Look: pear is next, not apple. The repeat is 3 fruits.”"),
        _gd(intro="In this problem we do a movement pattern.",
            steps=["Do it: clap, clap, jump.", "Stop. Say the repeat.", "Do the repeat 3 times."],
            tools=[{"k": "patternmaker", "pattern": "AAB", "items": "colors", "repeats": 2, "blanks": 0}], point="Hear and feel the repeat: clap, clap, jump, then it starts again.", say="“What is the repeat? How do you know?”", student="“Clap, clap, jump.”",
            ell="Say each action as you do it.", tier2="Hold the child's hands for the claps.",
            watch="Saying clap, jump. Response: “Count the claps with me: 1, 2. Then jump.”"),
        _gd(intro="In this problem we snap the cube train into repeats.",
            steps=["Say: red, yellow, yellow ...", "Snap off red, yellow, yellow.", "Snap off the next one.", "Lay them side by side: the same."],
            tools=[{"k": "patternmaker", "pattern": "ACC", "items": "colors", "repeats": 3, "blanks": 0}], point="Each repeat is the same: red, yellow, yellow every time.", say="“Are they all the same? How do you know?”", student="“The repeat is red, yellow, yellow.”",
            ell="Frame: “The repeat is ___.”", tier2="Build one repeat with the child, then they copy it.",
            watch="Snapping off 2 cubes. Response: “Is the next cube red? No, yellow. So it is still in the repeat.”"),
        _gd(intro="In this problem we listen. Where does it start again?",
            steps=["Play: drum, bell, bell.", "Point to where drum comes again.", "Loop the repeat with your finger.", "Say the repeat."],
            tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 3, "blanks": 0}], point="The repeat starts again when the first sound comes back: drum.", say="“Where does it start again? How do you know?”", student="“The repeat is drum, bell, bell.”",
            ell="Play each sound as you say it.", tier2="A real drum and bell; child plays one repeat.",
            watch="Looping drum, bell. Response: “Listen: drum, bell, bell. Then drum again. That is where it starts again.”"),
    ],
    "youdo": [
        _gd(intro="In this problem we find the repeat: stone, shell.",
            steps=["Say: stone, shell, stone, shell.", "Look at the 2 cards.", "Circle the card that matches the repeat."],
            tools=[{"k": "patternmaker", "pattern": "AB", "items": "objects", "repeats": 2, "blanks": 0}], point="The repeat is the part that goes again and again: stone, shell.", ell="Frame: “The repeat is stone, shell.”", tier2="Real stones and shells to match.",
            tell="“Say the pattern first.”", watch="Circling stone, stone. Response: “Is there stone, stone in the pattern? Read it.”"),
        _gd(intro="In this problem we circle 1 repeat in the tower.",
            steps=["Start at the top. Say: yellow, yellow, green ...", "Find where yellow starts again.", "Draw a loop around yellow, yellow, green."],
            tools=[{"k": "patternmaker", "pattern": "CCD", "items": "colors", "repeats": 2, "blanks": 0}], point="One whole repeat ends just before it starts again: yellow, yellow, green.", ell="Frame: “The repeat is yellow, yellow, green.”", tier2="Build the tower with real cubes; snap off the repeat.",
            tell="“Stop when it starts again.”", watch="Looping 2 cubes. Response: “Is the green cube in your loop? The repeat stops before the next yellow, yellow.”"),
        _gd(intro="In this problem we color the repeat 2 times.",
            steps=["Say: green, red, blue.", "Color the first box: green, red, blue.", "Color the next box the same."],
            tools=[{"k": "patternmaker", "pattern": "DAB", "items": "colors", "repeats": 2, "blanks": 3}], point="★★ Each repeat is the same, so both boxes match: green, red, blue.", ell="Say each color as you color.", tier2="Build it with cubes first.",
            tell="“Both boxes are the same.”", watch="Colors out of order. Response: “Look at the train. What is first? Each repeat is the same.”"),
        _gd(intro="In this problem we draw the repeat: big ball, small ball.",
            steps=["Say: big, small, big, small.", "Draw a big ball.", "Draw a small ball."],
            tools=[{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "blue"}, {"kind": "ball", "n": 3, "color": "blue", "size": "small"}]}], point="★★★ A size repeat: big, then small. The sizes must look different.", ell="Arms wide: big. Hands close: small.", tier2="Trace around a big and a small real ball.",
            tell="“Draw big first, then small.”", watch="Two balls the same size. Response: “Which one is small? Make one big and one small.”",
            reveals="Sees size as the repeat. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="In this problem we show the repeat: red, blue, blue.",
            steps=["Say the pattern.", "Snap off or color one repeat.", "Say: “The repeat is red, blue, blue.”"],
            tools=[{"k": "patternmaker", "pattern": "ABB", "items": "colors", "repeats": 3, "blanks": 0}], point="Pull out the repeat and say it; it ends just before the repeat starts again.",
            reveals="Pulls out a whole repeat and says it. Note who pulls out only red, blue.",
            ell="Frame: “The repeat is ___.”", tier2="Allow real cubes.", watch="Pulling out red, blue. Note it; do not correct during the exit ticket."),
    ],
})


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


_PM = lambda pat, rep, bl, items="colors": {"k": "patternmaker", "pattern": pat, "items": items, "repeats": rep, "blanks": bl}
_BS = lambda n: {"k": "objects", "items": [{"kind": "ball", "n": n, "color": "blue"}, {"kind": "ball", "n": n, "color": "blue", "size": "small"}]}
_add26(L, {
    "prereq": [
        _S(["Lay real counters: red, blue, red, blue, red.", "Say the colors. Add the next one."], ["Point to each counter and say its color.", "Circle the color that comes after red."],
           "“After red comes blue, every time.”", [_PM("AB", 2, 2)]),
        _S(["Hold a big shell and a small shell.", "Which one fits in your closed hand?"], ["Point to each shell.", "Circle the one that takes up less space."],
           "“This shell is small.”", [_BS(1)]),
    ],
    "ido": [
        _S(["Lay buttons: pink, yellow, blue, 3 times.", "Pull the first 3 down into a box.", "Pull the next 3 down. Do they match?"], ["Point and say each color.", "Loop each pink, yellow, blue."],
           "“Pink, yellow, blue. Then it goes again.”", [_PM("ABC", 3, 0)]),
        _S(["Lay big and small balls: big, small, big, small.", "Pull out big, small."], ["Point: big, small, big, small.", "Loop each big, small."],
           "“Same color. The size changes: big, small.”", [_BS(4)]),
    ],
    "wedo": [
        _S(["Lay fruit cards: apple, banana, pear, 3 times.", "Move one repeat down. Move the next. Match?"], ["Point and say each fruit.", "Loop each apple, banana, pear."],
           "“Apple, banana, pear. Then apple again.”", [_PM("ABC", 3, 0, "objects")]),
        _S(["Do it: clap, clap, jump.", "Put down cubes: red, red, blue for each repeat."], ["Point to each card and say it.", "Loop clap, clap, jump."],
           "“Clap, clap, jump. Now again!”", [_PM("AAB", 2, 0)]),
        _S(["Build a cube train: red, yellow, yellow, 3 times.", "Snap off each repeat.", "Lay the 3 side by side."], ["Loop each red, yellow, yellow.", "Count the loops: 3."],
           "“3 repeats. They are all the same.”", [_PM("ACC", 3, 0)]),
        _S(["Play a drum and a bell: drum, bell, bell.", "Put down a cube for each sound."], ["Point to each picture as you play.", "Point to the next drum: it starts again."],
           "“Drum, bell, bell. Then drum again.”", [_PM("ABB", 3, 0)]),
    ],
    "youdo": [
        _S(["Lay real stones and shells: stone, shell, stone, shell.", "Put the first 2 next to each card."], ["Say the pattern.", "Circle the card that matches: stone, shell."],
           "“The repeat is stone, shell.”", [_PM("AB", 2, 0, "objects")]),
        _S(["Build the tower: yellow, yellow, green, yellow, yellow, green.", "Snap off the top 3."], ["Start at the top. Say each color.", "Loop the first yellow, yellow, green."],
           "“Yellow, yellow, green. Then it starts again.”", [_PM("CCD", 2, 0)]),
        _S(["Build green, red, blue with cubes.", "Build it again. Lay both on the boxes."], ["Color the first box: green, red, blue.", "Color the next box the same."],
           "“Each repeat is the same: green, red, blue.”", [_PM("DAB", 2, 3)]),
        _S(["Trace around a big ball, then a small ball.", "Say: big, small."], ["Draw a big ball in the top box.", "Draw a small ball in the next box."],
           "“Big, small. That is the repeat.”", [_BS(3)]),
    ],
    "exit": [
        _S(["Build red, blue, blue, 3 times.", "Snap off one repeat."], ["Point and say each color.", "Color the box: red, blue, blue."],
           "“The repeat is red, blue, blue.”", [_PM("ABB", 3, 0)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1, 2, 3, 4, 5.", "Say: “5.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 5, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them and count: 1 to 5."], ["Point to each dot and count.", "Show 5 fingers to match."],
                     "“5 dots. 5 fingers. The same.”", [{"k": "dotcards", "n": 5, "layout": "dice"}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find the longer pencil.", steps=["Look at the 2 pencils.", "Line up the ends.", "Circle the longer one."],
          point="Line up the ends. The longer one goes further.", ell="Frame: “This pencil is longer.”", tier2="Lay 2 real pencils side by side.",
          watch="Not looking at the ends. Response: “Start at the same line. Which one goes further?”",
          tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 9, "color": "orange"}, {"name": "bottom pencil", "len": 5, "color": "blue"}], "unit": "cubes"}],
          support=_S(["Lay a long and a short pencil on the table.", "Line up the ends on one side.", "Which one sticks out?"], ["Draw a line at the start of both pencils.", "Circle the one that goes further."],
                     "“The ends line up. This one goes further. It is longer.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 9, "color": "orange"}, {"name": "bottom pencil", "len": 5, "color": "blue"}], "unit": "cubes"}])),
    _gd26(intro="In this box we find the fair share.", steps=["Count the dates on each plate.", "Top: 3 and 3. Bottom: 4 and 2.", "Circle the plates that are the same."],
          point="A fair share means each plate has the same amount.", ell="Frame: “It is fair. They both have 3.”", tier2="Share 6 real counters onto 2 plates.",
          watch="Circling the bottom plates. Response: “Count each plate. Are they the same?”",
          tools=[{"k": "counters", "n": 6, "color": "red", "rows": 3}],
          support=_S(["Share 6 counters onto 2 plates: 1 for you, 1 for you.", "Count each plate: 3 and 3."], ["Count the dates on each plate.", "Circle the 2 plates with the same."],
                     "“3 and 3. It is fair.”", [{"k": "counters", "n": 6, "color": "red", "rows": 3}])),
    _gd26(intro="In this box we find the shape with 4 sides.", steps=["Look at each shape.", "Count the sides.", "Circle the square."],
          point="Count the straight sides: the square has 4.", ell="Frame: “The square has 4 sides.”", tier2="Trace each real shape tile.",
          watch="Circling the triangle. Response: “Count its sides: 3. We need 4.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}],
          support=_S(["Hold each shape tile.", "Put a sticker on each side and count."], ["Count the sides of each shape.", "Circle the one with 4."],
                     "“1, 2, 3, 4. The square has 4 sides.”", [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. The unit of repeat: patternmaker (built: ring the repeat, then build it again), the same
# repeat in cubes or pictures, and actionpattern (planned: clap / jump it, see the repeat start again).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
P, A = bt.PM, bt.AP
BS = lambda r: P("AB", "shape", r, 0)
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [o("warm", 1), bt.ML(9, 5, "pencil", mode="lengths")],
             [bt.EG(2, 3, 6, "counters"), o("warm", 2), bt.ML(3, 3, "counter")], [o("warm", 3, show=["sides", "vertices"]), bt.PB(["square", "triangle"])]],
    "prereq": [[o("prereq", 0), A("AB", 2, 2)], [o("prereq", 1), bt.ML(5, 2, "shell", mode="lengths")]],
    "ido": [[o("ido", 0), P("ABC", "colors", 1, 6), A("ABC", 3)], [o("ido", 1, 0), o("ido", 1, 1), A("AB", 4, acts=["big clap", "small clap"])]],
    "wedo": [[o("wedo", 0), P("ABC", "colors", 3, 0), A("ABC", 3)], [A("AAB", 2, acts=["clap", "clap", "jump"]), o("wedo", 1)],
             [o("wedo", 2), P("ACC", "colors", 1, 6), A("ABB", 3)], [A("ABB", 3, show="letters", acts=["drum", "bell", "bell"]), o("wedo", 3)]],
    "youdo": [[o("youdo", 0), P("AB", "colors", 2, 0), A("AB", 2)], [o("youdo", 1), A("AAB", 2)],
              [o("youdo", 2), P("DAB", "colors", 1, 3)], [o("youdo", 3), BS(3)]],
    "exit": [[o("exit", 0), P("ABB", "colors", 3, 0), A("ABB", 3, show="letters")]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (o("warm", 1), bt.ML(9, 5, "pencil", mode="lengths")), (o("warm", 2), bt.EG(2, 3, 6, "counters")), (bt.PB(["square", "triangle"]), o("warm", 3))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (o("prereq", 1), o("prereq", 1))],
    "ido": [(P("ABC", "colors", 1, 6), o("ido", 0)), (o("ido", 1, 0), o("ido", 1, 1))],
    "wedo": [(P("ABC", "colors", 3, 0), o("wedo", 0)), (A("AAB", 2, acts=["clap", "clap", "jump"]), o("wedo", 1)), (P("ACC", "colors", 1, 6), o("wedo", 2)), (A("ABB", 3, acts=["drum", "bell", "bell"]), o("wedo", 3))],
    "youdo": [(P("AB", "objects", 2, 2), o("youdo", 0)), (P("CCD", "colors", 1, 3), o("youdo", 1)), (P("DAB", "colors", 1, 3), o("youdo", 2)), (o("youdo", 3), BS(3))],
    "exit": [(P("ABB", "colors", 1, 6), o("exit", 0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the longer pencil.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top pencil', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top pencil', 'len': 9, 'color': 'orange'}, {'name': 'bottom pencil', 'len': 5, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='point', prompt='Point to the fair share.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top plates (3 and 3)', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': 6, 'item': 'counters'}),
        dict(mode='point', prompt='Point to the shape with 4 sides.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides', 'vertices']}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['red', 'blue'], answer='blue', correct_when='Points to or taps blue: the blue counter', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 2}),
        dict(mode='point', prompt='Point to the small shell.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the small shell (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'blue', 'size': 'small'}]}),
    ],
    "ido": [
        dict(mode='say', prompt='Find the repeat.', frame='This is a pink, yellow, blue pattern. The repeat is pink, yellow, ___.', correct_when='Points to it and says it (or points while the adult says it): “This is a pink, yellow, blue pattern. The repeat is pink, yellow, blue.”', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='say', prompt='Find the repeat: big acorn, small acorn.', frame='This is a big, small pattern. The repeat is big acorn, small ___.', correct_when='Points to it and says it (or points while the adult says it): “This is a big, small pattern. The repeat is big acorn, small acorn.”', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 4, 'color': 'blue'}, {'kind': 'ball', 'n': 4, 'color': 'blue', 'size': 'small'}]}),
    ],
    "wedo": [
        # picture fixes (4 Dec): no pattern maker here; its pictures (apple, ball, star) do not match apple, banana, pear
        dict(mode='build', prompt='Show it.', correct_when='Builds it with fruit cards: apple, banana, pear'),
        dict(mode='point', prompt='Point to the repeat: clap, clap, jump.', correct_when='Points to clap, clap, jump', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'repeats': 2, 'blanks': 0}),
        dict(mode='build', prompt='Show the repeat 3 times: red, yellow, yellow.', correct_when='Builds it: 3 repeats of red, yellow, yellow', tool={'k': 'patternmaker', 'pattern': 'ACC', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='point', prompt='Point to where the repeat starts again.', correct_when='Points to after drum, bell, bell: the next drum', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the repeat.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the stone, shell card (on the left)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 0}),
        dict(mode='point', prompt='Point to 1 repeat.', correct_when='Points to or traces a loop around yellow, yellow, green', tool={'k': 'patternmaker', 'pattern': 'CCD', 'items': 'colors', 'repeats': 2, 'blanks': 0}),
        dict(mode='build', prompt='Use cubes to show the repeat.', correct_when='Builds it: green, red, blue; green, red, blue', tool={'k': 'patternmaker', 'pattern': 'DAB', 'items': 'colors', 'repeats': 2, 'blanks': 3}),
        dict(mode='build', prompt='Use real objects to show the repeat: big ball, small ball.', correct_when='Builds it: a big ball then a small ball', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'blue'}, {'kind': 'ball', 'n': 3, 'color': 'blue', 'size': 'small'}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “The repeat is ___.”?', frame='The repeat is ___.', correct_when='Says it (or points while the adult says it): red, blue, blue (“The repeat is red, blue, blue.”)', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
    ],
})
