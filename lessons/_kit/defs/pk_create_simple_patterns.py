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
        dict(prompt="Find the mistake.", svg=row(["ball", "car", "ball", "car", "car", "ball", "car"], s=80),
             a="the second car in a row (the 5th picture) is extra",
             notes="SAY: 'We have a problem. My pattern is not right.' Read it aloud, pointing: 'ball, car, ball, car, car ...' "
                   "Stop: 'Car, car? After car comes ball.' Take the extra car away. Read it again. SAY: 'The car is in the wrong place.'"),
    ],
    wedo=[
        dict(prompt="Make an action pattern. Choose 2 actions.", svg=stack(tray(["clap", "jump"], s=90), cards([], s=80, blanks=4), gap=30),
             a="any AB action pattern, e.g. clap, jump, clap, jump",
             notes="Children choose 2 action cards. A child lays them out: clap, jump, clap, jump. The class acts it out together. "
                   "ASK: 'What will come next?' Repeat with new actions (stamp, wave)."),
        dict(prompt="Find the mistake.", svg=row(["flower", "star", "flower", "flower", "star", "flower", "star"], s=80),
             a="a star is missing between the 2 flowers (3rd and 4th pictures)",
             notes="Read it aloud: 'flower, star, flower, flower ...' Stop. ASK: 'What is wrong?' A star is missing. A child puts a star "
                   "between the 2 flowers. Read it again: 'flower, star, flower, star ...' All say: 'I need a star to fix my pattern.'"),
        dict(prompt="Make a cube pattern. Choose 2 colors.", svg=stack(tray(["cube", "cube"], s=70, col=[RED, GRN]), train([], s=70, blanks=6), gap=30),
             a="any AB cube pattern, e.g. red, green, red, green, red, green",
             notes="Each child chooses 2 colors and builds a cube train: A, B, A, B, A, B. Partners check: 'Is it a pattern? Read it.' "
                   "SAY: 'I have used red and green to make my pattern.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Color a pattern. Use 2 colors.", svg=train([], s=74, blanks=6, write=True),
             a="any AB pattern in 2 colors, e.g. red, blue, red, blue, red, blue"),
        dict(stars=1, prompt="Circle the mistake.", svg=row(["apple", "banana", "apple", "banana", "banana", "apple"], s=80, write=True),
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
attach(L, {
    "prereq": [
        _gd(intro="Look at the star and ball. What comes next?", steps=["Read it: star, ball ...", "The last one is star.", "Circle the ball."],
            point="The part star, ball repeats. After star comes ball.", ell="Frame: “The ball comes next.”", tier2="Point to each picture with them.",
            watch="Circling the star. Response: “After star comes ...? Ball, every time.”", say="“What comes next? How do you know?”"),
        _gd(intro="We copy the cubes.", steps=["Look at the first cube: red.", "Color your first cube red.", "Keep going: yellow, red, yellow."],
            tools=[{"k": "cube"}], point="Copy an AB pattern item under item: same color, same order.", ell="Say the colors as you color.", tier2="Build it with real cubes first.",
            watch="Colors out of order. Response: “Look at mine. Check each one. Same?”",
            stuck="Gate: if a child cannot copy, go back to copying with real objects before making a pattern.", say="“Is your pattern the same as mine? How do you know?”"),
    ],
    "ido": [
        _gd(intro="I make a fruit pattern. I choose 2 fruits.", steps=["Choose 2 fruits: strawberry, banana.", "Put strawberry, then banana.", "Again and again.", "Say: “I have used strawberry and banana.”"],
            tools=[{"k": "objects"}], point="Choose 2 things, then repeat them in the same order again and again.", say="“What are you going to use? What comes after the banana? Why?”",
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
            tools=[{"k": "cube"}], point="Make your own cube pattern, then read it to check it repeats.", say="“What pattern have you made? How do you know it is a pattern?”",
            student="“I have used red and green to make my pattern.”", ell="Partners say the pattern together.",
            tier2="Give 3 red and 3 green cubes only.", watch="Building all red, then all green. Response: “That does not repeat. Red, then green, then red ...”"),
    ],
    "youdo": [
        _gd(intro="Use 2 colors. Color a pattern.", steps=["Choose 2 colors.", "Color the first cube.", "Color the next cube the other color.", "Again and again."],
            tools=[{"k": "cube"}], point="An AB pattern uses 2 colors again and again in the same order.", ell="Frame: “I have used ___ and ___.”", tier2="Give only 2 crayons.",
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
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Make your own AB pattern and say the part that repeats.", reveals="Makes A, B, A, B and names the 2 things. Note who puts A, A, B.",
            ell="Frame: “I have used ___ to make my pattern.”", tier2="Allow real counters.",
            watch="Putting the colors at random. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(2), _E[0], w.big("ball", when="last week"), _E[1]])
