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
PMk = lambda pat, rep, blanks, items: {"k": "patternmaker", "pattern": pat, "repeats": rep, "blanks": blanks, "items": items}
CUB = lambda **c: {"k": "objects", "items": [{"kind": "cube", "n": n, "color": col} for col, n in c.items()]}
attach(L, {
    "prereq": [
        _gd(intro="In this problem we find the repeat: red, red, blue.",
            steps=["Say: red, red, blue, red, red, blue.", "Look at the 2 cards.", "Circle the card that matches."],
            tools=[PMk("AAB", 2, 0, "colors"), CUB(red=4, blue=2)], point="The repeat is the smallest part that goes again and again: red, red, blue.", ell="Frame: “The repeat is red, red, blue.”",
            tier2="Build it with real counters and pull out one repeat.", watch="Circling red, blue. Response: “Count the reds in the pattern: 1, 2. The repeat needs 2 reds.”",
            stuck="Gate: if a child cannot find the repeat, go back to pulling out repeats with cubes.", say="“Which card shows the repeat? How do you know?”"),
        _gd(intro="In this problem we find what comes next. Stone, stick.",
            steps=["Say: stone, stick, stone, stick, stone.", "Say what comes after stone.", "Circle the stick."],
            tools=[PMk("AB", 2, 2, "objects")], point="The pattern repeats stone, stick. After stone comes stick.", ell="Frame: “The stick comes next.”", tier2="Real stones and sticks to continue.",
            watch="Circling the stone. Response: “Say it with me. After stone comes ...? Stick, every time.”", say="“What comes next? How do you know?”"),
    ],
    "ido": [
        _gd(intro="In this problem we find the puppet's rule.",
            steps=["Chant: green, blue, red ...", "Find where green comes again.", "Loop green, blue, red.", "Say: “The rule is green, blue, red.”"],
            tools=[PMk("ABC", 3, 0, "colors"), CUB(green=3, blue=3, red=3)], point="A rule is the part the maker chose to repeat: green, blue, red. We find it by seeing what goes again.", say="“What is the puppet's rule? How do you know?”",
            student="“The rule is green, blue, red.”", ell="Point to each diamond as you say its color.",
            tier2="Real colored tiles; move one repeat to a tray.", watch="Saying green, blue. Response: “What comes after blue? Red. Then green again. So red is in the rule.”"),
        _gd(intro="In this problem I make my own rule: stick, stone, stone.",
            steps=["Choose: 1 stick, 2 stones.", "Build it and say it: stick, stone, stone.", "Do it again and again.", "Say: “My rule is stick, stone, stone.”"],
            tools=[PMk("ABB", 3, 0, "objects")], point="Choose a rule, say it, then repeat it the same way each time: stick, stone, stone.", say="“I choose a stick and 2 stones. Is my pattern the same each time? How do you know?”",
            student="“My rule is stick, stone, stone. I have made a stick, stone, stone pattern.”", ell="Touch each object as you say it.",
            tier2="Real sticks and stones in a tray.", watch="Putting stick, stone, stick. Response: “My rule has 2 stones. Say it with me: stick, stone, stone.”"),
    ],
    "wedo": [
        _gd(intro="In this problem we finish the bracelet. The rule is red, red, blue.",
            steps=["Say the beads: red, red, blue ...", "Find what comes next: red.", "Finish: red, red, blue.", "Say: “I need red, red, blue to finish my pattern.”"],
            tools=[PMk("AAB", 2, 3, "colors"), CUB(red=6, blue=3)], point="The rule tells us what comes next: red, red, blue, so the last part is red, red, blue.", say="“What do we need to finish my bracelet? How do you know?”",
            student="“I need red, red, blue to finish my pattern.”", ell="Frame: “I need ___ to finish my pattern.”",
            tier2="Real beads on a string; say each bead.", watch="Adding blue next. Response: “Read it: red, red, blue, red, red, blue. The rule starts again with red.”"),
        _gd(intro="In this problem the puppet stopped after 1 go.",
            steps=["Read it: cup, cup, spoon.", "Ask: is it a pattern?", "Do the rule again: cup, cup, spoon.", "And again."],
            tools=[{"k": "objects", "items": [{"kind": "cup", "n": 4, "color": "blue"}, {"kind": "spoon", "n": 2}]}, PMk("AAB", 1, 3, "objects")], point="A pattern repeats the rule more than once. One cup, cup, spoon is just the rule, not yet a pattern.", say="“Is it a pattern? Why not yet? What do we need?”",
            student="“Do the rule again.”", ell="Roll your hands: again and again.", tier2="Real cups and spoons.",
            watch="Saying yes, it is a pattern. Response: “A pattern goes again and again. Does the rule go again?”"),
        _gd(intro="In this problem the pattern goes around a plate.",
            steps=["Start at the top: red, yellow.", "Go around: red, yellow ...", "Say the rule.", "Start at a yellow: yellow, red. It works too."],
            tools=[{"k": "counters", "n": 8, "color": "red"}, PMk("AB", 4, 0, "colors")], point="A pattern around a circle has no end, so it can start anywhere: red, yellow or yellow, red.", say="“What is the rule? Can we start somewhere else?”",
            student="“The rule is red, yellow.”", ell="Trace around the plate with a finger as you say it.", tier2="A real paper plate and counters.",
            watch="Thinking it is wrong to start at yellow. Response: “Go around: yellow, red, yellow, red. It still repeats, so it is a pattern.”"),
        _gd(intro="In this problem we guess the rule.",
            steps=["Read it: palm, palm, camel ...", "Find where palm comes again.", "Say the rule.", "Say how you know."],
            tools=[PMk("AAB", 3, 0, "objects")], point="Work out someone's rule: find the part that goes again and again. Palm, palm, camel.", say="“What is my rule? How do you know?”",
            student="“The rule is palm, palm, camel. It goes again.”", ell="Frame: “The rule is ___. I know because ___.”",
            tier2="Picture cards to move into one repeat.", watch="Saying palm, camel. Response: “Count the palms before each camel: 1, 2.”"),
    ],
    "youdo": [
        _gd(intro="In this problem we finish the plate. The rule is blue, yellow.",
            steps=["Start at the top: blue, yellow.", "Color the next circle blue.", "Then yellow. Go around."],
            tools=[CUB(blue=4, yellow=4), PMk("AB", 1, 6, "colors")], point="Follow the rule blue, yellow all the way around, so it repeats.", ell="Frame: “My rule is blue, yellow.”", tier2="Put real counters on first, then color.",
            tell="“Go around. Blue, then yellow.”", watch="Two blues together. Response: “The rule is blue, yellow. What comes after blue?”"),
        _gd(intro="In this problem we find the pattern with the rule star, flower.",
            steps=["Say the rule: star, flower.", "Read each line.", "Circle the line that goes star, flower, star, flower."],
            tools=[PMk("AB", 2, 0, "shapes"), PMk("AABB", 1, 0, "shapes")], point="Match a pattern to its rule: the rule star, flower repeats again and again.", ell="Frame: “This one has the rule star, flower.”", tier2="Cover all but one line with a card.",
            tell="“Read each line aloud.”", watch="Circling star, star, flower, flower. Response: “Read it. Its rule is star, star, flower, flower. Is it star, flower?”"),
        _gd(intro="In this problem you choose your own rule with 2 colors.",
            steps=["Choose 2 colors.", "Color the first box. Say your rule.", "Color the next 2 boxes the same."],
            tools=[CUB(green=3, yellow=3), PMk("AB", 3, 0, "colors")], point="★★ Make your own rule and repeat it the same each time, so it is a pattern.", ell="Frame: “My rule is ___.”", tier2="Give only 2 crayons.",
            tell="“All 3 boxes are the same.”", watch="Different colors in each box. Response: “Say your rule. Is box 2 the same? A pattern repeats the same rule.”"),
        _gd(intro="In this problem you choose a rule with 3 colors.",
            steps=["Choose 3 colors.", "Color the first box. Say your rule.", "Color the next box the same."],
            tools=[CUB(red=2, blue=2, yellow=2), PMk("ABC", 2, 0, "colors")], point="★★★ A rule can have 3 parts. Repeat all 3 in the same order.", ell="Frame: “My rule is ___, ___, ___.”", tier2="Build it with 3 colors of cubes first.",
            tell="“Say your rule before you color.”", watch="Changing the order. Response: “Look at box 1. What is first? The rule stays the same.”",
            reveals="Can hold a 3-part rule. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="In this problem you make your own pattern and say your rule.",
            steps=["Choose your colors.", "Color or thread your rule.", "Do it again and again.", "Say: “My rule is ___.”"],
            tools=[CUB(red=8, blue=4), PMk("AAB", 4, 0, "colors")], point="Make a pattern from your own rule and say it; it repeats the same each time.",
            reveals="Makes and repeats a rule and says it. Note who makes a random line or stops after one go.",
            ell="Frame: “My rule is ___.”", tier2="Allow real beads or cubes.", watch="A random line. Note it; do not correct during the exit ticket."),
    ],
})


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
        (None, None, _S(["Build it with cubes: red, red, blue, red, red, blue.", "Break off the first red, red, blue.", "Put it under the next part. Same? Yes: that is the repeat."],
                        ["Loop red, red, blue on the line.", "Point to each card. Which card is the same as the loop?"],
                        "“The repeat is the part that goes again: red, red, blue.”", [PMk("AAB", 2, 0, "colors"), CUB(red=4, blue=2)])),
        (None, None, _S(["Lay real stones and sticks in a line: stone, stick, stone, stick, stone.", "Say it. Put the next one: a stick."],
                        ["Point to each picture and say it.", "Say the next word: stick."],
                        "“Stone, stick, stone, stick: after stone comes stick.”", [PMk("AB", 2, 2, "objects")])),
    ],
    "ido": [
        (None, None, _S(["Make the diamonds with green, blue and red cubes.", "Pull off the first green, blue, red.", "Hold it next to the next 3. Same? That is the rule."],
                        ["Loop the first green, blue, red.", "Find green again: the rule starts again."],
                        "“The rule is the part the puppet chose to repeat: green, blue, red.”", [PMk("ABC", 3, 0, "colors"), CUB(green=3, blue=3, red=3)])),
        (None, None, _S(["Put 1 stick and 2 stones on a tray: the rule.", "Make it again and again, saying it."],
                        ["Draw a line, a dot, a dot. Draw it 3 times.", "Loop each stick, stone, stone."],
                        "“I choose my rule. Then I make it the same every time.”", [PMk("ABB", 3, 0, "objects")])),
    ],
    "wedo": [
        (None, None, _S(["Thread beads: red, red, blue, red, red, blue.", "Say what comes next. Thread red, red, blue."],
                        ["Point to each bead and say it.", "Color the last 3: red, red, blue."],
                        "“The rule tells us what comes next: red, red, blue.”", [PMk("AAB", 2, 3, "colors"), CUB(red=6, blue=3)])),
        (None, None, _S(["Put 2 cups and 1 spoon in a line.", "Ask: does it go again? No.", "Put cup, cup, spoon again. Now it is a pattern."],
                        ["Draw cup, cup, spoon.", "Draw it again next to it."],
                        "“A pattern goes again and again. One go is only the rule.”", [{"k": "objects", "items": [{"kind": "cup", "n": 4, "color": "blue"}, {"kind": "spoon", "n": 2}]}, PMk("AAB", 1, 3, "objects")])),
        (None, None, _S(["Put red and yellow counters around a paper plate.", "Start at the top and say: red, yellow ...", "Start at a yellow: yellow, red ... still a pattern."],
                        ["Trace around the plate with a finger.", "Say the colors as you go."],
                        "“A circle has no end, so we can start anywhere.”", [{"k": "counters", "n": 8, "color": "red"}, PMk("AB", 4, 0, "colors")])),
        (None, None, _S(["Lay picture cards: palm, palm, camel, palm, palm, camel.", "Move the first 3 cards down. Same as the next 3?"],
                        ["Count the palms before each camel: 1, 2.", "Loop palm, palm, camel."],
                        "“The rule is the part that goes again: palm, palm, camel.”", [PMk("AAB", 3, 0, "objects")])),
    ],
    "youdo": [
        (None, None, _S(["Put blue and yellow counters around a real paper plate: blue, yellow ...", "Then color the same way."],
                        ["Point to each circle and say blue, yellow.", "Color as you say it."],
                        "“Blue, yellow, blue, yellow, all the way around.”", [CUB(blue=4, yellow=4), PMk("AB", 1, 6, "colors")])),
        (None, None, _S(["Make star, flower, star, flower with picture cards.", "Lay it on each line. Which one matches?"],
                        ["Read each line aloud.", "Circle the line that says star, flower, star, flower."],
                        "“The rule star, flower goes star, flower, again and again.”", [PMk("AB", 2, 0, "shapes"), PMk("AABB", 1, 0, "shapes")])),
        (None, None, _S(["Choose 2 colors of cubes. Make your rule.", "Make it 2 more times. Then color."],
                        ["Color the first box.", "Color box 2 and box 3 the same."],
                        "“Your rule is the same in every box.”", [CUB(green=3, yellow=3), PMk("AB", 3, 0, "colors")])),
        (None, None, _S(["Choose 3 colors of cubes. Make your rule.", "Make it again. Then color."],
                        ["Color the first box: 3 colors.", "Color box 2 in the same order."],
                        "“3 colors, the same order every time.”", [CUB(red=2, blue=2, yellow=2), PMk("ABC", 2, 0, "colors")])),
    ],
    "exit": [
        (None, None, _S(["Thread real beads with your rule, again and again.", "Say: “My rule is ___.”"],
                        ["Color the beads with your rule.", "Loop each repeat."],
                        "“Your rule goes again and again: that makes a pattern.”", [CUB(red=8, blue=4), PMk("AAB", 4, 0, "colors")])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the stars.", steps=["Touch each star.", "Say one number for each star.", "The last number is how many: 6."],
          point="The last number we say tells how many: 6 stars, 2 rows of 3.", ell="Frame: “There are 6 stars.”", tier2="Put a counter on each star.",
          watch="Counting a star twice. Response: “Touch each star once.”", tools=[{"k": "objects", "kind": "star", "n": 6}],
          support=_S(["Put a counter on each star.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Tick each dot as you count."],
                     "“The last number tells how many: 6.”", [{"k": "objects", "kind": "star", "n": 6}, {"k": "dotcards", "n": 6}])),
    _gd26(intro="In this box we find the double.", steps=["Count the spots on one wing.", "Count the spots on the other wing.", "Same? Circle it."],
          point="A double has the same number on each side: 3 and 3.", ell="Frame: “3 and 3. It is a double.”", tier2="Put counters on each wing.",
          watch="Circling 3 and 2. Response: “Are both sides the same?”", tools=[{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}],
          support=_S(["Put 3 counters on each wing of a paper ladybug.", "Are both sides the same? Yes: a double."], ["Draw 3 dots on each side of a line.", "Same on both sides."],
                     "“Same on both sides: a double.”", [{"k": "dotcards", "n": 6, "layout": "domino", "parts": [3, 3]}, {"k": "dice", "n": 2, "values": [3, 3]}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at each picture.", "Find the ball below the table.", "Circle that picture."],
          point="Under means below something: the table is over the ball.", ell="Frame: “The ball is under the table.”", tier2="Put a real ball on, then under, a table.",
          watch="Circling the ball on the table. Response: “Is the ball below the table?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table in each picture.", "Is the ball below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "ball", "hide": True}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the melon."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The melon is heavier.” Push a hand down for “heavier”.",
          tier2="Hold an apple in one hand and a melon in the other.", watch="Circling the apple, the side that is up. Response: “Heavy goes down.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}],
          support=_S(["Put an apple and a melon on a balance.", "Watch which side goes down: the melon."], ["Point to the low side of the balance.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["apple"], "right": ["ball"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.CM(6, "star", "array"), b.OB("star", 6), b.DC(6, "dice")],
        [b.DC(6, "domino", parts=[3, 3]), b.DI(3, 3, doubles=True), b.ML(3, 3, "spot", "spot")],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
        [b.BAL(["apple"], ["ball"]), b.BAL(["ball"], ["cube", "cube", "cube"])],
    ],
    "prereq": [b.PATB("AAB", 2, 0), b.PATB("AB", 2, 2, items="objects", colors=("brown", "green"))],
    "ido": [b.PATB("ABC", 3, 0, colors=("green", "blue", "red")), b.PATB("ABB", 3, 0, items="objects", colors=("brown", "blue"))],
    "wedo": [b.PATB("AAB", 2, 3), [b.OBI(("cup", 4, "blue"), ("spoon", 2)), b.PAT("AAB", items="objects", repeats=1, blanks=3), b.PAT("AAB", items="colors", repeats=2, blanks=0)],
             [b.PAT("AB", items="colors", repeats=4, blanks=0), b.CN(8, color="red"), b.OBI(("cube", 4, "red"), ("cube", 4, "yellow"))],
             b.PATB("AAB", 3, 0, items="objects", colors=("green", "brown"))],
    "youdo": [[b.PAT("AB", items="colors", repeats=1, blanks=6), b.OBI(("cube", 4, "blue"), ("cube", 4, "yellow"))],
              [b.PAT("AB", items="shapes", repeats=2, blanks=0), b.PAT("AABB", items="shapes", repeats=1, blanks=0), b.SORT(["star, flower, star, flower", "star, star, flower, flower"], ["rule: star, flower", "a different rule"], answers=["rule: star, flower", "a different rule"])],
              [b.PAT("AB", items="colors", repeats=3, blanks=0), b.OBI(("cube", 3, "green"), ("cube", 3, "yellow")), b.PAT("AB", items="shapes", repeats=3, blanks=0)],
              [b.PAT("ABC", items="colors", repeats=2, blanks=0), b.OBI(("cube", 2, "red"), ("cube", 2, "blue"), ("cube", 2, "yellow")), b.PAT("ABC", items="shapes", repeats=2, blanks=0)]],
    "exit": [[b.PAT("AAB", items="colors", repeats=4, blanks=0), b.OBI(("cube", 8, "red"), ("cube", 4, "blue")), b.PAT("AAB", items="shapes", repeats=4, blanks=0)]],
})
set_support_tools(L, {
    "warm": [(b.CM(6, "star", "array"), b.DC(6)), (b.ML(3, 3, "spot", "spot"), b.DC(6, "domino", parts=[3, 3])),
             (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="under"), b.POS("ball")), (b.BAL(["apple"], ["ball"]), b.BAL(["apple"], ["ball"]))],
    "prereq": [b.PATS("AAB", 2, 0), b.PATS("AB", 2, 2, items="objects", colors=("brown", "green"))],
    "ido": [b.PATS("ABC", 3, 0, colors=("green", "blue", "red")), b.PATS("ABB", 3, 0, items="objects", colors=("brown", "blue"))],
    "wedo": [b.PATS("AAB", 2, 3), (b.OBI(("cup", 4, "blue"), ("spoon", 2)), b.PAT("AAB", items="objects", repeats=2, blanks=0)),
             (b.CN(8, color="red"), b.PAT("AB", items="colors", repeats=4, blanks=0)), b.PATS("AAB", 3, 0, items="objects", colors=("green", "brown"))],
    "youdo": [(b.OBI(("cube", 4, "blue"), ("cube", 4, "yellow")), b.PAT("AB", items="colors", repeats=1, blanks=6)),
              (b.PAT("AB", items="shapes", repeats=2, blanks=0), [b.PAT("AB", items="shapes", repeats=2, blanks=0), b.PAT("AABB", items="shapes", repeats=1, blanks=0)]),
              (b.OBI(("cube", 3, "green"), ("cube", 3, "yellow")), b.PAT("AB", items="colors", repeats=3, blanks=0)),
              (b.OBI(("cube", 2, "red"), ("cube", 2, "blue"), ("cube", 2, "yellow")), b.PAT("ABC", items="colors", repeats=2, blanks=0))],
    "exit": [(b.OBI(("cube", 8, "red"), ("cube", 4, "blue")), b.PAT("AAB", items="colors", repeats=4, blanks=0))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'star', 'layout': 'array'}),
        dict(mode='point', prompt='Point to the double.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the first ladybug (3 and 3)', tool={'k': 'dotcards', 'n': 6, 'layout': 'domino', 'parts': [3, 3]}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the melon (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['apple'], 'right': ['ball']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the repeat.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the red, red, blue card (on the left)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['stone', 'stick'], answer='stick', correct_when='Points to or taps stick: the stick', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 2, 'repeats': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='Find the rule of the pattern.', frame='The rule is green, blue, ___.', correct_when='Points to it and says it (or points while the adult says it): “The rule is green, blue, red.”', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'blanks': 0, 'repeats': 3}),
        dict(mode='build', prompt='Show my pattern.', correct_when='Builds it: Yes: stick, stone, stone, again and again.', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'objects', 'blanks': 0, 'repeats': 3}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show a bracelet: red, red, blue.', correct_when='Builds it: red, red, blue (the last 3 beads)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'blanks': 3, 'repeats': 2}),
        dict(mode='say', prompt='Tell me: is it a pattern?', frame='It is ___.', correct_when='Says it (or points while the adult says it): Not yet. Do the rule again: cup, cup, spoon.', tool={'k': 'objects', 'items': [{'kind': 'cup', 'n': 4, 'color': 'blue'}, {'kind': 'spoon', 'n': 2}]}),
        dict(mode='point', prompt='Point to the rule on the plate.', correct_when='Points to red, yellow (or yellow, red: start anywhere)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 4}),
        dict(mode='point', prompt='Point to my rule.', correct_when='Points to palm, palm, camel', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'objects', 'blanks': 0, 'repeats': 3}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use cubes to show the plate: blue, yellow.', correct_when='Builds it: blue, yellow, blue, yellow, blue, yellow around the plate', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 6, 'repeats': 1}),
        dict(mode='point', prompt='Point to the pattern with the rule: star, flower.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top line (star, flower, star, flower)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'shapes', 'blanks': 0, 'repeats': 2}),
        dict(mode='build', prompt='Use cubes to show your rule 3 times.', correct_when='Builds it: the same 2-color rule in all 3 boxes (e.g. green, yellow)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'blanks': 0, 'repeats': 3}),
        dict(mode='build', prompt='Use cubes to show your rule 2 times.', correct_when='Builds it: the same 3-color rule in both boxes (e.g. red, blue, yellow)', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'blanks': 0, 'repeats': 2}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “My rule is ___.”?', frame='My rule is ___.', correct_when='Says it (or points while the adult says it): any rule repeated (e.g. red, red, blue 3 times); child says “My rule is red, red, blue.”', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'blanks': 0, 'repeats': 4}),
    ],
})
