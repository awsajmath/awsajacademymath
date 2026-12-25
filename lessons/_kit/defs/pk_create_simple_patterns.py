"""PK4 · Create simple patterns (Block 2 Step 6).
Sources: WRM Reception Autumn Block 2 (Talk about measure and pattern) Step 6: the teaching slides (action patterns:
"What pattern can you see? Copy the pattern."; "Let's create our own pattern. What will come next?"; action image cards
for a partner pattern), the step page (notes and guidance, key questions, sentence stems, adult-led activities: action
images, a fruit snack pattern and fruit kebabs, sound patterns with instruments, AB patterns with deliberate mistakes: an
extra item, then a missing item) and its Guide D teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, row, train, cards, tray, beads, kebab, balance, guide, WARM_GUIDE, attach,
                         choose, RED, YEL, BLU, GRN)

L = dict(
    id="PK_Create_simple_patterns", warm_h=30, check_h=46,
    tools=["cube", "counters", "objects"],
    grade="PK4",
    title="Create simple patterns",
    ican="I can make my own pattern.",
    ccss="",
    wrm="WRM Reception · Autumn Block 2 · Step 6",
    student_intro="In this lesson we will make our own pattern and find mistakes.",
    warm4=[
        dict(q=f'<p>Circle the one that is different.</p>{V(choose(["teddy", "teddy", "ball", "teddy"], s=80, gap=18, write=False))}',
             a="the ball (third)", slide="Circle the one that is different.", strand="Sorting", when="last month"),
        dict(q=f'<p>Circle the heavier one.</p>{V(balance("feather", "brick", heavy="right", s=100))}',
             a="the brick (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last week"),
    ],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(row(["star", "ball", "star"], s=80, blanks=1), choose(["star", "ball"], s=66, write=False), gap=20))}',
             a="the ball", slide="Circle what comes next."),
        dict(q=f'Color to copy the pattern.{V(side(train([RED, YEL] * 2, s=60), train([], s=60, blanks=4), gap=50).replace('fill="white"', 'fill="#fffdf7"'))}', a="red, yellow, red, yellow",
             slide="Color to copy the pattern."),
    ],
    intro=dict(
        vocab=[("make", "build it yourself"), ("pattern", "the same things again and again"), ("mistake", "something is wrong")],
        svg=side(tray(["strawberry", "banana"], s=70), row(["strawberry", "banana"] * 3, s=70), gap=40),
        rule="Choose 2 things. Put them again and again.",
        stem="I have used ___ and ___ to make my pattern.",
    ),
    ido=[
        dict(prompt="Make a pattern. Choose 2 fruits.", svg=stack(tray(["strawberry", "banana"], s=90), kebab(["strawberry", "banana"] * 3, s=80), gap=30),
             a="strawberry, banana, strawberry, banana, strawberry, banana",
             notes="SAY: 'I choose 2 fruits: strawberry and banana.' Put them on a stick: strawberry, banana, again and again. "
                   "Say each one aloud. SAY: 'I have used strawberry and banana to make my pattern.' Read it to the end."),
        dict(prompt="Find the mistake.", svg=row(["ball", "car", "ball", "car", "car"], s=80),
             a="the second car in a row (the 5th picture) is extra",
             notes="SAY: 'We have a problem. My pattern is not right.' Read it aloud, pointing: 'ball, car, ball, car, car ...' "
                   "Stop: 'Car, car? After car comes ball.' Take the extra car away. Read it again. SAY: 'The car is in the wrong place.'"),
    ],
    wedo=[
        dict(prompt="Make an action pattern. Choose 2 actions.", svg=stack(tray(["clap", "jump"], s=90), cards([], s=80, blanks=4), gap=30),
             a="any AB action pattern, e.g. clap, jump, clap, jump",
             notes="Children choose 2 action cards. A child lays them out: clap, jump, clap, jump. The class acts it out together. "
                   "ASK: 'What will come next?' Repeat with new actions (stamp, wave)."),
        dict(prompt="Find the mistake.", svg=row(["flower", "star", "flower", "star", "flower", "flower"], s=80),
             a="a star is missing between the 2 flowers (5th and 6th pictures)",
             notes="Read it aloud: 'flower, star, flower, star, flower, flower.' Stop. ASK: 'What is wrong?' A star is missing. A child puts a star "
                   "between the 2 flowers. Read it again: 'flower, star, flower, star ...' All say: 'I need a star to fix my pattern.'"),
        dict(prompt="Make a cube pattern. Choose 2 colors.", svg=stack(tray(["cube", "cube"], s=70, col=[RED, GRN]), train([], s=70, blanks=6), gap=30),
             a="any AB cube pattern, e.g. red, green, red, green, red, green",
             notes="Each child chooses 2 colors and builds a cube train: A, B, A, B, A, B. Partners check: 'Is it a pattern? Read it.' "
                   "SAY: 'I have used red and green to make my pattern.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Color a pattern. Use 2 colors.", svg=train([], s=74, blanks=6, write=True),
             a="any AB pattern in 2 colors, e.g. red, blue, red, blue, red, blue"),
        dict(stars=1, prompt="Circle the mistake.", svg=row(["apple", "banana", "apple", "banana", "banana"], s=80, write=True),
             a="the second banana in a row (the 5th picture)"),
        dict(stars=2, prompt="Color the beads. Make a pattern.", svg=beads(6, s=70),
             a="any AB pattern in 2 colors"),
        dict(stars=3, prompt="Draw your own pattern.", svg=row([], s=80, blanks=6, q=False, write=True),
             a="any AB pattern, e.g. circle, line, circle, line, circle, line"),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="Color a pattern. Use these 2 colors.", svg=stack(tray(["counter", "counter"], s=80, col=[RED, YEL]), train([], s=80, blanks=6), gap=30),
             work="", a="any AB pattern: red, yellow, red, yellow ... “I have used red and yellow to make my pattern.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 6 · Create simple patterns"
L["guide_url"] = "https://drive.google.com/file/d/15cEQW2UXMekSq6WZ8C1wzSYJx2mgbBjn/view"
L["guide"] = guide(
    one_line="Children make their own AB pattern (2 things, again and again), check it and fix mistakes, saying: “I have used ___ to make my pattern.”",
    dnm="choose 2 things first, then say the pattern aloud as you make it.",
    model="A tray with only 2 things, and a line to build on, left to right.",
    avoid="ABC or AAB patterns. Too many things to choose from.",
    rotate="sorting, mass",
    check=["Continue a pattern: say what comes next.", "Copy red, yellow, red, yellow."],
    gate="if a child cannot copy and continue an AB pattern, go back to copying with real objects before making their own.",
    words=["<b>make</b> = build it yourself", "<b>pattern</b> = the same things again and again", "<b>mistake</b> = something is wrong"],
    tw=["“What are you going to use to make your pattern?”", "“What pattern have you made?”", "“What mistake can you see? How can we fix it?”"],
    routine="Choose 2 things, put A, B, A, B, say it aloud, check it to the end.",
    ido_route=["Fruit kebab: choose 2 fruits, make A, B, A, B.", "Find the mistake: an extra car."],
    ido_watch=["<b>Uses 3 things:</b> “Only 2 things. Put this one back.”"],
    wedo="An action pattern with 2 action cards, a pattern with a missing star, then cube trains in 2 colors.",
    wedo_watch=["<b>Puts A, A, B:</b> “Read it: after A comes ...?”"],
    youdo="Read each prompt aloud. Crayons in 2 colors only on each table, and cubes. Check every child's first ★ problem.",
    skip="Protect: color a 2-color pattern. Leave the drawing (★★★) until the colored patterns are secure.",
    exit_items=["Child makes an AB pattern with red and yellow counters.", "Child says: “I have used red and yellow to make my pattern.”"],
    showcall="Show a pattern you made with a mistake (an extra or missing thing). “What mistake can you see? How can we fix it?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“I have used ___ to make my pattern.” “Next, I need ___.” “The ___ is in the wrong place.”",
    support="Give only 2 colors or 2 objects. Start the pattern for the child (A, B), then they continue.",
    resources="WRM Reception Autumn Block 2 Step 6 slides and adult-led ideas (action image cards, fruit kebabs, instruments, patterns with mistakes). "
              "Get ready: action cards (clap, jump, stamp, wave), cubes, counters (red and yellow), fruit and sticks, a drum and shakers.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will make our own pattern and find mistakes.",
                       point="Choose 2 things. Put them again and again.",
                       ell="Pre-teach 3 words: make (build with hands), pattern (point along), mistake (shake head: wrong).",
                       student="“I have used ___ and ___ to make my pattern.” Rehearse: choral, partner, on your own.",
                       tier2="Give only 2 objects in a tray. Start the pattern for them.")
PMk = lambda pat, rep, blanks, items, **k: {"k": "patternmaker", "pattern": pat, "repeats": rep, "blanks": blanks, "items": items, **k}
CUB = lambda **c: {"k": "objects", "items": [{"kind": "cube", "n": n, "color": col} for col, n in c.items()]}
attach(L, {
    "prereq": [
        _gd(intro="Look at the star and ball. What comes next?", steps=["Read it: star, ball ...", "The last one is star.", "Circle the ball."],
            point="The part star, ball repeats. After star comes ball.", ell="Frame: “The ball comes next.”", tier2="Point to each picture with them.",
            watch="Circling the star. Response: “After star comes ...? Ball, every time.”", say="“What comes next? How do you know?”"),
        _gd(intro="We copy the cubes.", steps=["Look at the first cube: red.", "Color your first cube red.", "Keep going: yellow, red, yellow."],
            tools=[CUB(red=2, yellow=2), PMk("AB", 2, 0, "colors")], point="Copy an AB pattern item under item: same color, same order.", ell="Say the colors as you color.", tier2="Build it with real cubes first.",
            watch="Colors out of order. Response: “Look at mine. Check each one. Same?”",
            stuck="Gate: if a child cannot copy, go back to copying with real objects before making a pattern.", say="“Is your pattern the same as mine? How do you know?”"),
    ],
    "ido": [
        _gd(intro="I make a fruit pattern. I choose 2 fruits.", steps=["Choose 2 fruits: strawberry, banana.", "Put strawberry, then banana.", "Again and again.", "Say: “I have used strawberry and banana.”"],
            tools=[{"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 3, "color": "yellow"}]}, PMk("AB", 3, 0, "objects")], point="Choose 2 things, then repeat them in the same order again and again.", say="“What are you going to use? What comes after the banana? Why?”",
            student="“I have used strawberry and banana to make my pattern.”", ell="Hold up each fruit as you name it.",
            tier2="Use real fruit pieces on a stick.", watch="Adding a third fruit. Response: “Only 2 fruits in this pattern, so it can repeat.”"),
        _gd(intro="My pattern has a mistake. Find it.", steps=["Read it aloud: ball, car, ball, car ...", "Stop at car, car.", "Take the extra car away.", "Read it again."],
            point="Read a pattern to check it: the part must repeat the same each time. Two cars together breaks it.", say="“What mistake can you see? How do you know?”", student="“The car is in the wrong place.”",
            ell="Shake your head at the mistake: “wrong.”", tier2="Touch each picture as you read.",
            watch="Not seeing the mistake. Response: “Read with me. After car comes ...? Is it there?”"),
    ],
    "wedo": [
        _gd(intro="Choose 2 actions. Make a pattern.", steps=["Choose 2 cards: clap, jump.", "Lay them out: clap, jump, clap, jump.", "Act it out together."],
            point="An action pattern repeats 2 actions in the same order.", say="“What will come next? How do you know?”", student="“Clap, jump, clap, jump.”",
            ell="Do the actions as you say the words.", tier2="Only 2 cards to choose from.",
            watch="Two claps together. Response: “The part is clap, jump. After clap comes ...?”"),
        _gd(intro="This pattern has a mistake. Something is missing.", steps=["Read it aloud.", "Stop at flower, flower.", "Put a star between them.", "Read it again."],
            point="The part flower, star repeats. Two flowers together means a star is missing.", say="“How can we fix it? Why does that fix it?”", student="“I need a star to fix my pattern.”",
            ell="Frame: “I need ___.”", tier2="Use real flowers and stars to fix it.",
            watch="Taking a flower away. Response: “That works too! Or put a star. Read it again: does it repeat?”"),
        _gd(intro="Choose 2 colors. Make a cube pattern.", steps=["Choose 2 colors.", "Build A, B, A, B, A, B.", "Read it to a partner."],
            tools=[CUB(red=3, green=3), PMk("AB", 3, 0, "colors")], point="Make your own cube pattern, then read it to check it repeats.", say="“What pattern have you made? How do you know it is a pattern?”",
            student="“I have used red and green to make my pattern.”", ell="Partners say the pattern together.",
            tier2="Give 3 red and 3 green cubes only.", watch="Building all red, then all green. Response: “That does not repeat. Red, then green, then red ...”"),
    ],
    "youdo": [
        _gd(intro="Use 2 colors. Color a pattern.", steps=["Choose 2 colors.", "Color the first cube.", "Color the next cube the other color.", "Again and again."],
            tools=[CUB(red=3, blue=3), PMk("AB", 3, 0, "colors")], point="An AB pattern uses 2 colors again and again in the same order.", ell="Frame: “I have used ___ and ___.”", tier2="Give only 2 crayons.",
            tell="“2 colors only. Again and again.”", watch="Using 3 colors. Response: “Only 2 colors in this pattern, so the same part repeats.”"),
        _gd(intro="This pattern has a mistake. Find it.", steps=["Read it: apple, banana ...", "Stop at banana, banana.", "Circle the extra banana."],
            point="The part apple, banana repeats. Two bananas together is the mistake.", ell="Frame: “The banana is in the wrong place.”", tier2="Touch each picture as you read.",
            tell="“Read it aloud. Stop at the mistake.”", watch="Circling an apple. Response: “Read again: after banana comes ...? Apple. Where does it break?”"),
        _gd(intro="Color the beads. Make a pattern.", steps=["Choose 2 colors.", "Color the beads: A, B, A, B.", "Read your pattern."],
            point="★★ Make a pattern on a bead string: 2 colors in the same order again and again.", ell="Say each color as you color.", tier2="Thread real beads first.",
            tell="“2 colors, again and again.”", watch="Coloring at random. Response: “Read it. Does the same part repeat? Is it a pattern?”"),
        _gd(intro="Draw your own pattern.", steps=["Choose 2 shapes to draw.", "Draw A, then B.", "Again and again."],
            point="★★★ Draw your own pattern: 2 easy pictures, repeated in the same order.", ell="Frame: “I have used ___ and ___.”", tier2="Draw the first 2 for them.",
            tell="“Easy pictures: a dot and a line.”", watch="Drawing different things each time. Response: “Only 2 things, so they can repeat.”",
            reveals="Makes an AB pattern without a model. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="Make a pattern with red and yellow.", steps=["Choose red and yellow counters.", "Put red, yellow, red, yellow.", "Say: “I have used red and yellow.”"],
            tools=[{"k": "counters", "n": 6, "color": "red"}, PMk("AB", 3, 0, "colors")],
            point="Make your own AB pattern and say the part that repeats.", reveals="Makes A, B, A, B and names the 2 things. Note who puts A, A, B.",
            ell="Frame: “I have used ___ to make my pattern.”", tier2="Allow real counters.",
            watch="Putting the colors at random. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(2), _E[0], w.big("ball", when="last week"), _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(intro, tools, support), ...]}; adds an intro and tools at the top (if the note has none) and the card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (intro, tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(intro=intro if "<h4>Introduce</h4>" not in g else None,
                         tools=tools if "gtools" not in g.split("gsupport")[0] else None)
            p["guide"] = head + g + _gd26(support=sup)

_add26(L, {
    "prereq": [
        (None, [PMk("AB", 2, 2, "shapes")], _S(["Lay real things: a star, a ball, a star.", "Say it. Put the next one: a ball."], ["Point to each picture and say it.", "Say the next word: ball."],
                        "“Star, ball, star ... after star comes ball.”", [PMk("AB", 2, 2, "shapes")])),
        (None, None, _S(["Build red, yellow, red, yellow with cubes.", "Build a second train under it, cube under cube."], ["Point to a cube on top, then the box under it.", "Color it the same."],
                        "“Copy means the same color in the same place.”", [CUB(red=2, yellow=2), PMk("AB", 2, 0, "colors")])),
    ],
    "ido": [
        (None, None, _S(["Put only a strawberry and a banana in a tray.", "Thread strawberry, banana on a stick, again and again."], ["Draw a red dot, a yellow line, again and again.", "Read it to the end."],
                        "“2 things, the same order, again and again.”", [PMk("AB", 3, 0, "objects")])),
        (None, [PMk("AB", 3, 0, "objects", mistake=5)], _S(["Lay toy balls and cars: ball, car, ball, car, car.", "Read it, touching each one.", "Take the extra car away."],
                        ["Point and read along the row.", "Cross out the second car of car, car."], "“After car comes ball. Car, car breaks the pattern.”",
                        [PMk("AB", 3, 0, "objects", mistake=5)])),
    ],
    "wedo": [
        (None, [PMk("AB", 2, 2, "shapes")], _S(["Lay 2 action cards: clap, jump.", "Lay them again: clap, jump.", "Act it out."], ["Draw a hand, a leg, a hand, a leg.", "Point and act each one."],
                        "“Clap, jump, clap, jump: 2 actions again and again.”", [PMk("AB", 2, 2, "shapes")])),
        (None, [PMk("AB", 3, 0, "shapes", mistake=6)], _S(["Lay flower and star cards with a star missing.", "Read along. Stop at flower, flower.", "Put a star between them."],
                        ["Point and read along the row.", "Draw a star between the 2 flowers."], "“After flower comes star. A star is missing.”",
                        [PMk("AB", 3, 0, "shapes", mistake=6)])),
        (None, None, _S(["Give 3 red and 3 green cubes.", "Build red, green, red, green, red, green."], ["Color 6 squares: red, green, again and again.", "Read it to a partner."],
                        "“2 colors, the same order, again and again.”", [CUB(red=3, green=3), PMk("AB", 3, 0, "colors")])),
    ],
    "youdo": [
        (None, None, _S(["Build a cube train in 2 colors first: red, blue, red, blue.", "Then color the same."], ["Color the first cube.", "Color the next the other color. Keep going."],
                        "“2 colors, again and again.”", [CUB(red=3, blue=3), PMk("AB", 3, 0, "colors")])),
        (None, [PMk("AB", 3, 0, "objects", mistake=5)], _S(["Lay apple and banana cards like the picture.", "Read along. Stop at banana, banana."], ["Touch each picture and say it.", "Circle the second banana."],
                        "“After banana comes apple. Banana, banana is the mistake.”", [PMk("AB", 3, 0, "objects", mistake=5)])),
        (None, [PMk("AB", 3, 0, "colors")], _S(["Thread 6 real beads in 2 colors, again and again.", "Then color the beads the same."], ["Color bead 1, then bead 2 the other color.", "Keep going."],
                        "“2 colors, the same order, again and again.”", [PMk("AB", 3, 0, "colors"), CUB(red=3, yellow=3)])),
        (None, [PMk("AB", 3, 0, "shapes")], _S(["Make the pattern with 2 kinds of blocks first.", "Then draw it."], ["Draw a dot, a line, a dot, a line.", "Keep going to the end."],
                        "“2 easy pictures, again and again.”", [PMk("AB", 3, 0, "shapes")])),
    ],
    "exit": [
        (None, None, _S(["Put red and yellow counters in a line: red, yellow, red, yellow."], ["Color the boxes red, yellow, again and again."],
                        "“Red, yellow, red, yellow: 2 colors, again and again.”", [{"k": "counters", "n": 6, "color": "red"}, PMk("AB", 3, 0, "colors")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 2."],
          point="The last number we say tells how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Saying 1, 2, 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2."], ["Draw 2 dots.", "Check off each dot as you count."], "“The last number tells how many: 2.”",
                     [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the one that is different.", steps=["Look at each picture.", "3 are teddies.", "Circle the ball: it is different."],
          point="Things that are the same go together; the ball is not a teddy, so it is different.", ell="Frame: “The ball is different.”", tier2="Use 3 real teddies and a ball.",
          watch="Circling a teddy. Response: “Is it the same as the others?”", tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "ball", "n": 1}]}],
          support=_S(["Put 3 teddies and 1 ball in a line.", "Move the ones that are the same together.", "The one left is different."], ["Point to each picture: teddy, teddy, ball, teddy.", "Circle the ball."],
                     "“The same go together. The ball is different.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 3}, {"kind": "ball", "n": 1}]}])),
    _gd26(intro="In this box we find the big ball.", steps=["Look at the 2 balls.", "Which one takes up more space?", "Circle the big ball."],
          point="Big means it takes up more space.", ell="Frame: “This ball is big.” Open arms wide for big.", tier2="Hold a big and a small real ball.",
          watch="Circling the small ball. Response: “Which one is bigger? Show me with your arms.”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}],
          support=_S(["Hold a big ball and a small ball.", "Put them side by side. Which is bigger?"], ["Point to each ball.", "Circle the one that is bigger."],
                     "“Big takes up more space.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
          tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the feather, the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.DI(2), b.DC(2), b.FD(2, "dice")],
        [b.OBI(("teddy", 3), ("ball", 1)), b.SORT(["teddy", "teddy", "ball", "teddy"], ["the same", "different"], answers=["the same", "the same", "different", "the same"])],
        [{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}, b.UM(("big ball", 6, "red"), ("small ball", 3, "blue"), mode="height")],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
    ],
    "prereq": [b.PATB("AB", 2, 2, items="shapes"), [b.PAT("AB", items="colors", repeats=2, blanks=0), b.OBI(("cube", 2, "red"), ("cube", 2, "yellow")), b.CT(4)]],
    "ido": [[b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.PAT("AB", items="objects", repeats=3, blanks=0), b.PAT("AB", items="colors", repeats=3, blanks=0)],
            b.PATB("AB", 3, 0, items="objects", mistake=5)],
    "wedo": [[b.PAT("AB", items="shapes", repeats=2, blanks=2), b.PAT("AB", items="objects", repeats=2, blanks=2)], b.PATB("AB", 3, 0, items="shapes", mistake=6),
             [b.OBI(("cube", 3, "red"), ("cube", 3, "green")), b.PAT("AB", items="colors", repeats=3, blanks=0), b.CT(6)]],
    "youdo": [[b.OBI(("cube", 3, "red"), ("cube", 3, "blue")), b.PAT("AB", items="colors", repeats=3, blanks=0), b.PAT("AB", items="shapes", repeats=3, blanks=0)],
              b.PATB("AB", 3, 0, items="objects", mistake=5, colors=("red", "yellow")),
              [b.PAT("AB", items="colors", repeats=3, blanks=0), b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.PAT("AB", items="objects", repeats=3, blanks=0)],
              [b.PAT("AB", items="shapes", repeats=3, blanks=0), b.PB(["square", "triangle"]), b.PAT("AB", items="colors", repeats=3, blanks=0)]],
    "exit": [[b.PAT("AC", items="colors", repeats=3, blanks=0), b.CN(6, color="red"), b.OBI(("cube", 3, "red"), ("cube", 3, "yellow"))]],
})
set_support_tools(L, {
    "warm": [(b.CN(2, color="red"), b.DC(2)), (b.OBI(("teddy", 3), ("ball", 1)), b.SORT(["teddy", "teddy", "ball", "teddy"], ["the same", "different"], answers=["the same", "the same", "different", "the same"])),
             ({"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "ball", "n": 1, "size": "small"}]}, b.UM(("big ball", 6, "red"), ("small ball", 3, "blue"), mode="height")),
             (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"]))],
    "prereq": [b.PATS("AB", 2, 2, items="shapes"), (b.OBI(("cube", 2, "red"), ("cube", 2, "yellow")), b.PAT("AB", items="colors", repeats=2, blanks=0))],
    "ido": [(b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.PAT("AB", items="objects", repeats=3, blanks=0)), b.PATS("AB", 3, 0, items="objects", mistake=5)],
    "wedo": [(b.PAT("AB", items="objects", repeats=2, blanks=2), b.PAT("AB", items="shapes", repeats=2, blanks=2)), b.PATS("AB", 3, 0, items="shapes", mistake=6),
             (b.OBI(("cube", 3, "red"), ("cube", 3, "green")), b.PAT("AB", items="colors", repeats=3, blanks=0))],
    "youdo": [(b.OBI(("cube", 3, "red"), ("cube", 3, "blue")), b.PAT("AB", items="colors", repeats=3, blanks=0)), b.PATS("AB", 3, 0, items="objects", mistake=5, colors=("red", "yellow")),
              (b.OBI(("cube", 3, "red"), ("cube", 3, "yellow")), b.PAT("AB", items="colors", repeats=3, blanks=0)), (b.PB(["square", "triangle"]), b.PAT("AB", items="shapes", repeats=3, blanks=0))],
    "exit": [(b.CN(6, color="red"), b.PAT("AC", items="colors", repeats=3, blanks=0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 2}),
        dict(mode='point', prompt='Point to the one that is different.', answer=3, at=3, correct_when='Points to the ball (third)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 3}, {'kind': 'ball', 'n': 1}]}),
        dict(mode='point', prompt='Point to the big ball.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the big ball (on the left)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1}, {'kind': 'ball', 'n': 1, 'size': 'small'}]}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to what comes next.', correct_when='Points to the ball', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 2, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to copy the pattern.', correct_when='Builds it: red, yellow, red, yellow', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to 2 fruits.', correct_when='Points to strawberry, banana, strawberry, banana, strawberry, banana', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 3, 'color': 'red'}, {'kind': 'cube', 'n': 3, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the mistake.', answer=5, at=5, correct_when='Points to the second car in a row (the 5th picture): it is extra', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 0, 'mistake': 5, 'repeats': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Make an action pattern with clap and jump.', frame='clap, jump, ___, ___.', correct_when='Does it and says it (or points while the adult says it): any AB action pattern, e.g. clap, jump, clap, jump'),
        dict(mode='point', prompt='Point to the mistake.', answer=6, at=6, correct_when='Points to the last flower: a star is missing between the 2 flowers (5th and 6th pictures)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0, 'mistake': 6, 'repeats': 3}),
        dict(mode='build', prompt='Use red and green cubes to make a pattern.', correct_when='Builds it: any AB cube pattern, e.g. red, green, red, green, red, green', tool={'k': 'patternmaker', 'pattern': 'AD', 'items': 'colors', 'blanks': 4, 'repeats': 1}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use cubes to make a pattern with 2 colors.', correct_when='Builds it: any AB pattern in 2 colors, e.g. red, blue, red, blue, red, blue', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 4, 'repeats': 1}),
        dict(mode='point', prompt='Point to the mistake.', answer=5, at=5, correct_when='Points to the second banana in a row (the 5th picture)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 0, 'mistake': 5, 'repeats': 3}),
        dict(mode='build', prompt='Use cubes to show the beads.', correct_when='Builds it: any AB pattern in 2 colors', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 3}),
        dict(mode='build', prompt='Use cubes to show your own pattern.', correct_when='Builds it: any AB pattern, e.g. circle, line, circle, line, circle, line', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0, 'repeats': 3}),
    ],
    "exit": [
        dict(mode='build', prompt='Use red and yellow cubes to make a pattern.', correct_when='Builds it: any AB pattern: red, yellow, red, yellow ... “I have used red and yellow to make my ...', tool={'k': 'patternmaker', 'pattern': 'AC', 'items': 'colors', 'blanks': 0, 'repeats': 3}),
    ],
})
