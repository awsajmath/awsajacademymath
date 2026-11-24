"""PK4 · Create own pattern rules (Summer Block 5 Step 2).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 2: the teaching slides (a puppet makes a pattern
with its own rule: "My pattern rule is green, blue, red." (diamonds); "stick, stone, stone"; "What is the pattern rule?"),
the step page (notes and guidance: model your own rules and say them as you make them, a puppet that can get it wrong,
patterns that start mid-repeat; key questions, sentence stems, adult-led activities: a puppet's rule to work out, partners
guess each other's rule, a jewelry workshop with beads, patterns around a paper plate) and its Guide D teaching guide.
All pictures are redrawn."""
from defs._pk_b9b import (fit, vline, dbox, says, pline, ubox, unit_card, plate_ring, _gd, V, side, stack, frame, choose, train,
                          beads, guide, attach, RED, YEL, GRN, BLUE, PUR, PNK)
from defs._pk_a import grid_of, pos
from defs._pk_b1 import bal
from defs._pk_b4 import ladybug

F = lambda s: frame(s, pad=10)
DG, DB, DR = ("diamond", GRN), ("diamond", BLUE), ("diamond", RED)
CR, CY, CB = ("counter", RED), ("counter", YEL), ("counter", BLUE)

L = dict(
    id="PK_Create_own_pattern_rules", warm_h=30, check_h=46,
    tools=["patternmaker", "cube", "counters", "objects"],
    grade="PK4",
    title="Create own pattern rules",
    ican="I can make a pattern with my own rule.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 2",
    student_intro="In this lesson we will make our own pattern.",
    warm4=[
        dict(q=f'Count the stars.{V(grid_of("star", 6, per=3, s=70, gap=18))}', a="6", slide="Count the stars.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the double.{V(side(F(ladybug(3, 3, s=130)), F(ladybug(3, 2, s=130)), gap=24))}',
             a="the first ladybug (3 and 3)", slide="Circle the double.", strand="Doubles", when="last week", calc=False),
        dict(q=f'Circle the ball <b>under</b> the table.{V(side(F(pos("ball", "on", "table", W=170, H=140)), F(pos("ball", "under", "table", W=170, H=140)), gap=24))}',
             a="the second picture (the ball is under the table)", slide="Circle the ball under the table.", strand="Position", when="last term", calc=False),
        dict(q=f'Circle the <b>heavier</b> one.{V(bal("apple", "melon", heavy="right"))}',
             a="the melon (its side is down)", slide="Circle the heavier one.", strand="Mass", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the repeat.{V(fit(stack(pline([CR, CR, CB] * 2, s=60), side(F(unit_card([CR, CR, CB], s=50)), F(unit_card([CR, CB], s=50)), gap=24), gap=26), 320))}',
             a="the red, red, blue card (on the left)", slide="Red, red, blue ... Circle the repeat."),
        dict(q=f'Circle what comes next.{V(stack(pline(["stone", "stick", "stone", "stick", "stone"], s=66, blanks=1, q=True), choose(["stone", "stick"], s=70, write=False), gap=20))}',
             a="the stick", slide="Stone, stick, stone, stick, stone ... Circle what comes next."),
    ],
    intro=dict(
        vocab=[("rule", "what I choose to repeat"), ("choose", "pick the things I want"), ("finish", "make it to the end")],
        svg=stack(says("My rule is green, blue, red.", s=110, fs=24), pline([DG, DB, DR] * 3, s=54), gap=16),
        rule="I choose a rule. I make it again and again.",
        stem="My rule is ___. I have made a ___ pattern.",
    ),
    ido=[
        dict(prompt="Find the rule of the pattern.", svg=stack(says("What is my rule?", s=120), pline([DG, DB, DR] * 3, s=74, u=3, loops=1), gap=20),
             a="“The rule is green, blue, red.”",
             notes="Use the class puppet. SAY (puppet): 'I made a pattern. Can you find my rule?' Point and chant: green, blue, red, green ... "
                   "Loop the first green, blue, red. SAY: 'Green, blue, red. Then it goes again. The puppet's rule is green, blue, red.'"),
        dict(prompt="Show my pattern. My rule is stick, stone, stone.", svg=stack(says("My rule is stick, stone, stone.", s=110, fs=24), pline(["stick", "stone", "stone"] * 3, s=70), gap=20),
             a="Yes: stick, stone, stone, again and again.",
             notes="SAY: 'I will make my own rule. I choose a stick and 2 stones.' Build it with real sticks and stones, saying each one: "
                   "'stick, stone, stone.' DO: Make it 3 times. SAY: 'My rule is stick, stone, stone. I have made a stick, stone, stone pattern.'"),
    ],
    wedo=[
        dict(prompt="Show a bracelet: red, red, blue.", svg=beads(9, s=60, cols=[RED, RED, BLUE] * 2, write=False),
             a="red, red, blue (the last 3 beads)",
             notes="Jewelry workshop: thread beads on a string. SAY each bead as it goes on: 'red, red, blue.' ASK: 'What do we need to finish my bracelet?' "
                   "Children say: 'I need red, red, blue to finish my pattern.'"),
        dict(prompt="Explain: is it a pattern?", svg=stack(says("My rule is cup, cup, spoon.", s=110, fs=24), pline(["cup9", "cup9", "spoon"], s=80, blanks=3, q=True), gap=20),
             a="Not yet. Do the rule again: cup, cup, spoon.",
             notes="The puppet makes the rule only once and stops. ASK: 'Is it a pattern?' SAY: 'A pattern goes again and again. Do the rule again.' "
                   "A child puts cup, cup, spoon. Then again. All say: 'The rule is cup, cup, spoon.'"),
        dict(prompt="Find the rule on the plate.", svg=plate_ring([CR, CY] * 4, R=110, s=56),
             a="red, yellow (or yellow, red: start anywhere)",
             notes="Put red and yellow counters around a paper plate. ASK: 'What is the rule?' Start at the top: red, yellow. "
                   "SAY: 'A circle has no end. We can start at yellow too: yellow, red.' Children make their own plate pattern with cubes."),
        dict(prompt="Find my rule.", svg=pline(["palm", "palm", ("camel", None)] * 3, s=78),
             a="palm, palm, camel",
             notes="Partner game: one child makes a pattern with picture cards, the partner guesses the rule. Model it first: palm, palm, camel. "
                   "ASK: 'What is my rule? How do you know?' Then partners swap."),
    ],
    youdo=[
        dict(stars=1, prompt="Color the plate: blue, yellow.", svg=fit(plate_ring([CB, CY], n=8, R=110, s=56), 280),
             a="blue, yellow, blue, yellow, blue, yellow around the plate"),
        dict(stars=1, wide=True, prompt="Circle the pattern with the rule: star, flower.",
             svg=side(F(unit_card(["star", "flower"], s=80)), stack(F(pline(["star", "flower"] * 2, s=70)), F(pline(["star", "star", "flower", "flower"], s=70)), gap=22), gap=50),
             a="the top line (star, flower, star, flower)"),
        dict(stars=2, prompt="1. Find 2 colors. 2. Color your rule 3 times.",
             svg=fit(stack(ubox(2, 2, s=74, circles=True, write=False), ubox(1, 2, s=74, circles=True, write=False), gap=16), 290),
             a="the same 2-color rule in all 3 boxes (e.g. green, yellow)"),
        dict(stars=3, wide=True, prompt="1. Find 3 colors. 2. Color your rule 2 times.",
             svg=stack(ubox(1, 3, s=84, cube=True, write=False), ubox(1, 3, s=84, cube=True, write=False), gap=24),
             a="the same 3-color rule in both boxes (e.g. red, blue, yellow)"),
    ],
    exit=[
        dict(wide=True, prompt="Color a necklace with your rule. Say: “My rule is ___.”",
             svg=plate_ring([], n=12, R=130, s=46, necklace=True), work="",
             a="any rule repeated (e.g. red, red, blue 3 times); child says “My rule is red, red, blue.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 2 · Create own pattern rules"
L["guide_url"] = "https://drive.google.com/file/d/1Qk5_5Lj8KRFEE7lgdU0iiVMfqrwoxK1b/view"
L["guide"] = guide(
    one_line="Children choose their own rule and repeat it to make a pattern, then say it: “My rule is ___. I have made a ___ pattern.”",
    dnm="say the rule aloud while you build, and repeat it at least 3 times.",
    model="A puppet makes a pattern and says its rule; then children make and say their own (beads on a string).",
    avoid="Letter codes (AB, AAB). Making the rule for the child: let them choose.",
    rotate="number, doubles, position, mass",
    check=["Find the repeat: red, red, blue.", "Continue a pattern: stone, stick."],
    gate="if a child cannot find the repeat in a pattern (Step 1), pull out repeats with cubes before they make their own rule.",
    words=["<b>rule</b> = what I choose to repeat", "<b>choose</b> = pick the things I want", "<b>finish</b> = make it to the end"],
    tw=["“What pattern have you made?”", "“What is your rule?”", "“How do you know?”", "“What do you need to finish your pattern?”"],
    routine="Choose 2 or 3 things, say the rule, build it, say it again, repeat it 3 times, then say the stem.",
    ido_route=["The puppet's diamonds: find the rule green, blue, red.", "Make my own rule: stick, stone, stone."],
    ido_watch=["<b>Makes a random line:</b> “Choose a rule. Then do it again.”"],
    wedo="A bead bracelet to finish, the puppet who stops after one go, a pattern around a plate (start anywhere), then a guess-my-rule partner game.",
    wedo_watch=["<b>Stops after one go:</b> “Now do your rule again, and again.”", "<b>Copies a friend:</b> use the puppet: “What rule shall we try?”"],
    youdo="Read each prompt aloud. Crayons, counters and cubes on the tables. Children say their rule to you as they work. Check every child's first ★ problem.",
    skip="Protect: repeat a rule and say it. Leave the 3-color rule (★★★) until 2-color rules are secure.",
    exit_items=["Child makes a pattern with beads or cubes. “What is your rule?” Child says it.",
                "The puppet makes a rule. “What is the puppet's rule?” Child says it."],
    showcall="Show a pattern around a paper plate. “What is the rule? Can we start somewhere else?” More than one start works.",
    sheet="Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“My rule is ___.” “I have made a ___ pattern.” “I need ___ to finish my pattern.”",
    support="Forced choice: “Will your rule be red, blue or red, red, blue?” Then thread it together.",
    resources="WRM Reception Summer Block 5 Step 2 slides and adult-led ideas (the class puppet, guess-my-rule pairs, a jewelry workshop, plate patterns). "
              "Get ready: a hand puppet, diamond tiles or cards, sticks and stones, beads and string, paper plates, counters, cubes, cups and spoons.",
)
L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                         "Rotate: number, doubles, position, mass.</p>")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each star; count the spots on each wing; put a real ball under a table; hold a real apple and melon.")
L["learn_guide"] = _gd(intro="In this lesson we will make our own pattern.", point="I choose a rule. I make it again and again.",
                       ell="Pre-teach 3 words: rule (loop one repeat with your hands), choose (point and pick), finish (sweep to the end of the line).",
                       student="“My rule is ___. I have made a ___ pattern.” Rehearse: choral, partner, on your own.",
                       tier2="Give 2 colors of beads only. Say the rule as each bead goes on.")
CUBE, CNT, OBJ, PM = {"k": "cube"}, {"k": "counters", "n": 8, "color": "red"}, {"k": "objects"}, {"k": "patternmaker"}
attach(L, {
    "prereq": [
        _gd(intro="In this problem we find the repeat: red, red, blue.",
            steps=["Say: red, red, blue, red, red, blue.", "Look at the 2 cards.", "Circle the card that matches."],
            tools=[CNT, PM], point="The repeat is the smallest part that goes again and again: red, red, blue.", ell="Frame: “The repeat is red, red, blue.”",
            tier2="Build it with real counters and pull out one repeat.", watch="Circling red, blue. Response: “Count the reds in the pattern: 1, 2. The repeat needs 2 reds.”",
            stuck="Gate: if a child cannot find the repeat, go back to pulling out repeats with cubes.", say="“Which card shows the repeat? How do you know?”"),
        _gd(intro="In this problem we find what comes next. Stone, stick.",
            steps=["Say: stone, stick, stone, stick, stone.", "Say what comes after stone.", "Circle the stick."],
            tools=[OBJ], point="The pattern repeats stone, stick. After stone comes stick.", ell="Frame: “The stick comes next.”", tier2="Real stones and sticks to continue.",
            watch="Circling the stone. Response: “Say it with me. After stone comes ...? Stick, every time.”", say="“What comes next? How do you know?”"),
    ],
    "ido": [
        _gd(intro="In this problem we find the puppet's rule.",
            steps=["Chant: green, blue, red ...", "Find where green comes again.", "Loop green, blue, red.", "Say: “The rule is green, blue, red.”"],
            tools=[PM, OBJ], point="A rule is the part the maker chose to repeat: green, blue, red. We find it by seeing what goes again.", say="“What is the puppet's rule? How do you know?”",
            student="“The rule is green, blue, red.”", ell="Point to each diamond as you say its color.",
            tier2="Real colored tiles; move one repeat to a tray.", watch="Saying green, blue. Response: “What comes after blue? Red. Then green again. So red is in the rule.”"),
        _gd(intro="In this problem I make my own rule: stick, stone, stone.",
            steps=["Choose: 1 stick, 2 stones.", "Build it and say it: stick, stone, stone.", "Do it again and again.", "Say: “My rule is stick, stone, stone.”"],
            tools=[OBJ, PM], point="Choose a rule, say it, then repeat it the same way each time: stick, stone, stone.", say="“I choose a stick and 2 stones. Is my pattern the same each time? How do you know?”",
            student="“My rule is stick, stone, stone. I have made a stick, stone, stone pattern.”", ell="Touch each object as you say it.",
            tier2="Real sticks and stones in a tray.", watch="Putting stick, stone, stick. Response: “My rule has 2 stones. Say it with me: stick, stone, stone.”"),
    ],
    "wedo": [
        _gd(intro="In this problem we finish the bracelet. The rule is red, red, blue.",
            steps=["Say the beads: red, red, blue ...", "Find what comes next: red.", "Finish: red, red, blue.", "Say: “I need red, red, blue to finish my pattern.”"],
            tools=[PM, CNT], point="The rule tells us what comes next: red, red, blue, so the last part is red, red, blue.", say="“What do we need to finish my bracelet? How do you know?”",
            student="“I need red, red, blue to finish my pattern.”", ell="Frame: “I need ___ to finish my pattern.”",
            tier2="Real beads on a string; say each bead.", watch="Adding blue next. Response: “Read it: red, red, blue, red, red, blue. The rule starts again with red.”"),
        _gd(intro="In this problem the puppet stopped after 1 go.",
            steps=["Read it: cup, cup, spoon.", "Ask: is it a pattern?", "Do the rule again: cup, cup, spoon.", "And again."],
            tools=[OBJ, PM], point="A pattern repeats the rule more than once. One cup, cup, spoon is just the rule, not yet a pattern.", say="“Is it a pattern? Why not yet? What do we need?”",
            student="“Do the rule again.”", ell="Roll your hands: again and again.", tier2="Real cups and spoons.",
            watch="Saying yes, it is a pattern. Response: “A pattern goes again and again. Does the rule go again?”"),
        _gd(intro="In this problem the pattern goes around a plate.",
            steps=["Start at the top: red, yellow.", "Go around: red, yellow ...", "Say the rule.", "Start at a yellow: yellow, red. It works too."],
            tools=[CNT, PM], point="A pattern around a circle has no end, so it can start anywhere: red, yellow or yellow, red.", say="“What is the rule? Can we start somewhere else?”",
            student="“The rule is red, yellow.”", ell="Trace around the plate with a finger as you say it.", tier2="A real paper plate and counters.",
            watch="Thinking it is wrong to start at yellow. Response: “Go around: yellow, red, yellow, red. It still repeats, so it is a pattern.”"),
        _gd(intro="In this problem we guess the rule.",
            steps=["Read it: palm, palm, camel ...", "Find where palm comes again.", "Say the rule.", "Say how you know."],
            tools=[OBJ, PM], point="Work out someone's rule: find the part that goes again and again. Palm, palm, camel.", say="“What is my rule? How do you know?”",
            student="“The rule is palm, palm, camel. It goes again.”", ell="Frame: “The rule is ___. I know because ___.”",
            tier2="Picture cards to move into one repeat.", watch="Saying palm, camel. Response: “Count the palms before each camel: 1, 2.”"),
    ],
    "youdo": [
        _gd(intro="In this problem we finish the plate. The rule is blue, yellow.",
            steps=["Start at the top: blue, yellow.", "Color the next circle blue.", "Then yellow. Go around."],
            tools=[{"k": "counters", "n": 8, "color": "blue"}, PM], point="Follow the rule blue, yellow all the way around, so it repeats.", ell="Frame: “My rule is blue, yellow.”", tier2="Put real counters on first, then color.",
            tell="“Go around. Blue, then yellow.”", watch="Two blues together. Response: “The rule is blue, yellow. What comes after blue?”"),
        _gd(intro="In this problem we find the pattern with the rule star, flower.",
            steps=["Say the rule: star, flower.", "Read each line.", "Circle the line that goes star, flower, star, flower."],
            tools=[PM], point="Match a pattern to its rule: the rule star, flower repeats again and again.", ell="Frame: “This one has the rule star, flower.”", tier2="Cover all but one line with a card.",
            tell="“Read each line aloud.”", watch="Circling star, star, flower, flower. Response: “Read it. Its rule is star, star, flower, flower. Is it star, flower?”"),
        _gd(intro="In this problem you choose your own rule with 2 colors.",
            steps=["Choose 2 colors.", "Color the first box. Say your rule.", "Color the next 2 boxes the same."],
            tools=[CUBE, PM], point="★★ Make your own rule and repeat it the same each time, so it is a pattern.", ell="Frame: “My rule is ___.”", tier2="Give only 2 crayons.",
            tell="“All 3 boxes are the same.”", watch="Different colors in each box. Response: “Say your rule. Is box 2 the same? A pattern repeats the same rule.”"),
        _gd(intro="In this problem you choose a rule with 3 colors.",
            steps=["Choose 3 colors.", "Color the first box. Say your rule.", "Color the next box the same."],
            tools=[CUBE, PM], point="★★★ A rule can have 3 parts. Repeat all 3 in the same order.", ell="Frame: “My rule is ___, ___, ___.”", tier2="Build it with 3 colors of cubes first.",
            tell="“Say your rule before you color.”", watch="Changing the order. Response: “Look at box 1. What is first? The rule stays the same.”",
            reveals="Can hold a 3-part rule. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="In this problem you make your own pattern and say your rule.",
            steps=["Choose your colors.", "Color or thread your rule.", "Do it again and again.", "Say: “My rule is ___.”"],
            tools=[CUBE, PM], point="Make a pattern from your own rule and say it; it repeats the same each time.",
            reveals="Makes and repeats a rule and says it. Note who makes a random line or stops after one go.",
            ell="Frame: “My rule is ___.”", tier2="Allow real beads or cubes.", watch="A random line. Note it; do not correct during the exit ticket."),
    ],
})
