"""PK4 · Explore own pattern rules (Summer Block 5 Step 3).
Sources: WRM Reception Summer Block 5 (Visualise, build and map) Step 3: the teaching slides (a child makes a pattern with
items found in the sand: pebble, shell; "Can you help me to copy the pattern?": "First, ... needs a pebble. Next, ..."; a
purple, red, green jewel pattern, copied one repeat at a time: "Continue to copy each unit of repeat"), the step page
(notes and guidance: describe your own and other children's patterns, "My pattern is a ___ pattern. I know this
because ...", "The rule is ___."; adult-led activities: show the same rule with different items, beach loose parts in a
sand tray, sound patterns on a stage, a pattern inside a paper plate copied round the outside) and its Guide D teaching
guide. All pictures are redrawn."""
from defs._pk_b9b import (fit, sand, pline, ubox, unit_card, plate_ring, train, _gd, V, side, stack, frame, choose, guide, attach,
                          RED, YEL, GRN, BLUE, PUR)
from defs._pk_a import hand, container, line_of
from defs._pk_b3 import skycard

F = lambda s: frame(s, pad=10)
# qw7: pattern maker opened with this problem's own rule, repeats and blanks
_PM = lambda pat, rep, bl, items="objects": {"k": "patternmaker", "pattern": pat, "repeats": rep, "blanks": bl, "items": items}
JP, JR, JG = ("jewel", PUR), ("jewel", RED), ("jewel", GRN)
ST, SH = ("stone", None), ("shell", None)

L = dict(
    id="PK_Explore_own_pattern_rules", warm_h=30, check_h=46,
    tools=["patternmaker", "cube", "counters", "objects"],
    grade="PK4",
    title="Explore own pattern rules",
    ican="I can copy a pattern and say its rule.",
    ccss="",
    wrm="WRM Reception · Summer Block 5 · Step 3",
    student_intro="In this lesson we will find a pattern rule.",
    warm4=[
        dict(q=f'Count the fingers.{V(hand(4, s=150))}', a="4", slide="Count the fingers.", strand="Number", when="fluency", calc=False),
        dict(q=f'Circle the <b>full</b> cup.{V(side(container("cup", 0.2, s=100), container("cup", 0.95, s=100), container("cup", 0.5, s=100), gap=26))}',
             a="the middle cup", slide="Circle the full cup.", strand="Capacity", when="last month", calc=False),
        dict(q=f'Count the groups of 2.{V(fit(stack(side(F(line_of("apple", 2, s=56, gap=10)), F(line_of("apple", 2, s=56, gap=10)), gap=16), F(line_of("apple", 2, s=56, gap=10)), gap=16), 260))}',
             a="3 groups", slide="Count the groups of 2.", strand="Grouping", when="last week", calc=False),
        dict(q=f'Circle the night.{V(side(F(skycard(False, s=130)), F(skycard(True, s=130)), gap=30))}',
             a="the second picture (the moon and stars)", slide="Circle the night.", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Circle what comes next.{V(stack(pline(["fish", "duck", "fish", "duck", "fish"], s=64, blanks=1, q=True), choose(["fish", "duck"], s=70, write=False), gap=20))}',
             a="the duck", slide="Fish, duck, fish, duck, fish ... Circle what comes next."),
        dict(q=f'Circle the repeat.{V(fit(stack(pline(["flower", "flower", "leaf"] * 2, s=58), side(F(unit_card(["flower", "flower", "leaf"], s=50)), F(unit_card(["flower", "leaf"], s=50)), gap=24), gap=26), 320))}',
             a="the flower, flower, leaf card (on the left)", slide="Flower, flower, leaf ... Circle the repeat."),
    ],
    intro=dict(
        vocab=[("rule", "the part we copy again and again"), ("copy", "make it the same"), ("same", "it matches")],
        svg=stack(pline([ST, SH] * 3, s=60), pline([ST, SH, ST], s=60, blanks=3), gap=20),
        rule="To copy a pattern, copy the rule again and again.",
        stem="My pattern is a ___ pattern. The rule is ___.",
    ),
    ido=[
        dict(prompt="Find the pattern in the sand.", svg=stack(sand([ST, SH, ST, SH, ST], s=60), pline([ST, SH] * 3, s=76, u=2, loops=1), gap=20),
             a="“This is a stone, shell pattern. The rule is stone, shell.”",
             notes="Tell the story: 'At the beach, a child finds stones and shells in the sand and makes a pattern.' Point and say: stone, shell, stone, shell. "
                   "Loop the first stone, shell. SAY: 'The rule is stone, shell. It goes again and again.'"),
        dict(prompt="Show the same pattern. Find what is next.", svg=stack(pline([ST, SH] * 3, s=72), pline([ST, SH, ST], s=72, blanks=3, q=True), gap=24),
             a="a shell (then stone, shell)",
             notes="SAY: 'Let's copy it. First we need a stone. Next we need a shell. Next we need a stone.' Point to the gap: 'Next we need a ___?' (shell). "
                   "Finish the copy with real stones and shells. Check: 'Is it the same? Yes, the rule is stone, shell.'"),
    ],
    wedo=[
        dict(prompt="Show each repeat: purple, red, green.", svg=stack(pline([JP, JR, JG] * 3, s=60), pline([JP, JR, JG], s=60, blanks=6), gap=24),
             a="purple, red, green; purple, red, green",
             notes="Show the jewel pattern. ASK: 'What is the rule?' (purple, red, green). A child copies one repeat at a time: 'First purple, next red, next green.' "
                   "SAY: 'One repeat, then copy it again.' All say: 'The rule is purple, red, green.'"),
        dict(prompt="Show the same rule with cubes.", svg=stack(pline([SH, SH, ST] * 2, s=66), train([RED, RED, BLUE], s=60, blanks=3), gap=24),
             a="red, red, blue (any 2 colors: same, same, different)",
             notes="Show shell, shell, stone. ASK: 'Can we show the same rule with cubes?' SAY: 'Shell, shell, stone ... red, red, blue.' "
                   "A child finishes the train. SAY: 'New things, same rule.'"),
        dict(prompt="Show the same pattern around the plate.", svg=plate_ring([("counter", RED), ("counter", YEL)], n=8, R=120, s=50,
                                                                                         inner=[("counter", RED), ("counter", YEL)] * 2, inner_R=48),
             a="red, yellow, red, yellow, red, yellow, red, yellow (6 more counters)",
             notes="A child makes red, yellow inside the plate. A second child copies it around the outside. ASK: 'The outside is bigger. Is the pattern finished?' "
                   "SAY: 'We need more repeats: red, yellow, red, yellow.' Count the counters on the outside: 8."),
        dict(prompt="Explain: is it a pattern?", svg=stack(F(pline([SH, ST] * 3, s=64)), F(pline([SH, SH, ST, SH, ST, ST], s=64)), gap=24),
             a="the top line is a pattern (shell, stone again and again); the bottom line is not",
             notes="Show two children's lines (as photos). ASK: 'Which one is a pattern? How do you know?' "
                   "Children answer: 'My pattern is a shell, stone pattern. I know this because it goes again and again.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the same pattern.", svg=fit(stack(pline([SH, ST] * 2, s=70), ubox(1, 2, s=84, write=False), ubox(1, 2, s=84, write=False), gap=18), 300),
             a="shell, stone, shell, stone"),
        dict(stars=1, wide=True, prompt="Circle the pattern.",
             svg=stack(F(pline(["cup9", "spoon"] * 3, s=70)), F(pline(["cup9", "cup9", "spoon", "cup9", "spoon", "spoon"], s=70)), gap=26),
             a="the top line (cup, spoon, again and again)"),
        dict(stars=2, prompt="Color the jewels. Show the same pattern.", svg=fit(stack(pline([JP, JR, JG] * 2, s=50, gap=8), ubox(1, 3, s=74, circles=True, fill=[JP, JR, JG], write=False), ubox(1, 3, s=74, circles=True, write=False), gap=18), 300),
             a="purple, red, green"),
        dict(stars=3, wide=True, prompt="Color the cubes. Use the same rule.", svg=stack(pline([SH, SH, ST] * 2, s=70), ubox(2, 3, s=70, cube=True, write=False), gap=30),
             a="2 colors: same, same, different (e.g. red, red, blue; red, red, blue)"),
    ],
    exit=[
        dict(wide=True, prompt="Show the same pattern. Explain: “The rule is ___.”",
             svg=stack(pline([ST, SH, SH] * 2, s=78), ubox(2, 3, s=78, write=False), gap=30), work="",
             a="stone, shell, shell; stone, shell, shell (“The rule is stone, shell, shell.”)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 5 · Step 3 · Explore own pattern rules"
L["guide_url"] = "https://drive.google.com/file/d/1tp9HwCyNEfiUBZ-BMJPnqlWUCpzojzKX/view"
L["guide"] = guide(
    one_line="A pattern rule is the repeat you keep copying. Children copy, make and describe patterns: “My pattern is a ___ pattern. The rule is ___.”",
    dnm="copy the whole repeat each time and say the rule aloud.",
    model="Real loose parts (stones, shells, jewels) in a line; copy one repeat at a time underneath.",
    avoid="Letter codes (AB, ABC). Accepting a random line as a pattern.",
    rotate="number, capacity, grouping, time",
    check=["Continue a pattern: fish, duck.", "Find the repeat: flower, flower, leaf."],
    gate="if a child cannot find the repeat (Steps 1 and 2), practice copying one repeat before they make their own.",
    words=["<b>rule</b> = the part we copy again and again", "<b>copy</b> = make it the same", "<b>same</b> = it matches"],
    tw=["“What pattern can you see?”", "“What is the rule?”", "“Next we need a ___.”", "“Can you show the same rule with different things?”"],
    routine="Read the pattern, say the rule, copy it one repeat at a time, check it is the same, describe it with the stem.",
    ido_route=["Stones and shells from the sand: say the rule stone, shell.", "Copy it: “First a stone. Next a shell.”"],
    ido_watch=["<b>Copies only one item:</b> loop the repeat: “Copy the whole repeat.”"],
    wedo="Copy a jewel pattern one repeat at a time, show the same rule with cubes, copy a plate pattern around the outside, then decide which line is a pattern.",
    wedo_watch=["<b>Stuck on 3-part rules:</b> copy each repeat slowly; chant all 3.", "<b>Names colors, not the rule:</b> “What keeps repeating? That is the rule.”"],
    youdo="Read each prompt aloud. Stones, shells and cubes on the tables. Check every child's first ★ problem within 2 minutes.",
    skip="Protect: copy a pattern and say the rule. Leave “same rule, new things” (★★★) until copying is secure.",
    exit_items=["Child copies stone, shell, shell with real loose parts.", "Child says: “The rule is stone, shell, shell.”"],
    showcall="Show photos of two children's patterns. “Can you guess the rule? How do you know?” Praise a child who says the whole rule.",
    sheet="Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“My pattern is a ___ pattern.” “I know this because ___.” “The rule is ___.” “Next we need a ___.”",
    support="Keep the model pattern out while the child copies. My turn, your turn: build one repeat each.",
    resources="WRM Reception Summer Block 5 Step 3 slides and adult-led ideas (beach loose parts in a sand tray, the same rule with new items, sound patterns, plate patterns). "
              "Get ready: a sand tray, stones and shells, colored jewels or beads, cubes, paper plates, counters, cups and spoons.",
)
L["guide"]["Warm-up"] = ("<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. "
                         "Rotate: number, capacity, grouping, time.</p>")
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each finger; fill a real cup with water; put real apples in groups of 2; talk about what we see at night.")
L["learn_guide"] = _gd(intro="In this lesson we will find a pattern rule.", point="To copy a pattern, copy the rule again and again.",
                       ell="Pre-teach 3 words: rule (loop the repeat with your hands), copy (my turn, your turn), same (put 2 things together: they match).",
                       student="“My pattern is a ___ pattern. The rule is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real stones and shells; copy one repeat under the model.")
CUBE, CNT, OBJ, PM = {"k": "cube"}, {"k": "counters", "n": 8, "color": "red"}, {"k": "objects"}, {"k": "patternmaker"}
attach(L, {
    "prereq": [
        _gd(intro="In this problem we find what comes next. Fish, duck.",
            steps=["Say: fish, duck, fish, duck, fish.", "Say what comes after fish.", "Circle the duck."],
            tools=[_PM("AB", 2, 2)], point="The part fish, duck repeats, so after fish comes duck.", ell="Frame: “The duck comes next.”", tier2="Picture cards to continue.",
            watch="Circling the fish. Response: “Say it with me. After fish comes ...? Duck, every time.”", say="“What comes next? How do you know?”"),
        _gd(intro="In this problem we find the repeat: flower, flower, leaf.",
            steps=["Say: flower, flower, leaf ...", "Look at the 2 cards.", "Circle the card that matches."],
            tools=[_PM("AAB", 2, 1)], point="The repeat is the part that goes again and again: flower, flower, leaf.", ell="Frame: “The repeat is flower, flower, leaf.”", tier2="Cover the line after the first 3.",
            watch="Circling flower, leaf. Response: “Count the flowers before each leaf: 1, 2.”",
            stuck="Gate: if a child cannot find the repeat, practice pulling out repeats with cubes first.", say="“Which card shows the repeat? How do you know?”"),
    ],
    "ido": [
        _gd(intro="In this problem we find the rule in a sand pattern.",
            steps=["Point and say: stone, shell, stone, shell.", "Find where stone comes again.", "Loop stone, shell.", "Say: “The rule is stone, shell.”"],
            tools=[_PM("AB", 3, 0)], point="The rule is the part that repeats: stone, shell, again and again.", say="“What pattern can you see? What repeats?”",
            student="“This is a stone, shell pattern. The rule is stone, shell.”", ell="Hold up a real stone and a real shell as you say them.",
            tier2="Real stones and shells in a sand tray.", watch="Saying stone, stone. Response: “Touch each one: stone, shell. What comes after stone?”"),
        _gd(intro="In this problem we copy the pattern. What do we need next?",
            steps=["Say the rule: stone, shell.", "Copy: first a stone, next a shell.", "Point to the gap: “Next we need a ___.”", "Check: is it the same?"],
            tools=[_PM("AB", 2, 3)], point="Copy a pattern by its rule: the rule tells us what comes next.", say="“Next we need a ___. How do you know?”", student="“Next we need a shell.”",
            ell="Frame: “Next we need a ___.”", tier2="Lay each real object under the one it copies.",
            watch="Putting a stone. Response: “Look up. What is above the gap? The rule is stone, shell.”"),
    ],
    "wedo": [
        _gd(intro="In this problem we copy each repeat: purple, red, green.",
            steps=["Say the rule: purple, red, green.", "Copy one repeat.", "Copy it again.", "Say: “The rule is purple, red, green.”"],
            tools=[_PM("ABC", 3, 0, "colors"), _PM("ABC", 1, 6, "colors")], point="Copy a 3-part rule one repeat at a time, in the same order: purple, red, green.", say="“First purple, next ...? How do you know?”",
            student="“The rule is purple, red, green.”", ell="Chant the 3 colors with a clap for each.", tier2="Real jewels or beads; copy one repeat at a time.",
            watch="Copying purple, green. Response: “Look again: purple, red, green. Red is in the rule. Chant it.”"),
        _gd(intro="In this problem we show the same rule with cubes.",
            steps=["Say: shell, shell, stone.", "Choose 2 colors: red, blue.", "Make red, red, blue.", "Say: “New things, same rule.”"],
            tools=[_PM("AAB", 2, 0), _PM("AAB", 1, 3, "colors")], point="The same rule can use different things: same, same, different. Shell, shell, stone is red, red, blue.", say="“Can you show the same rule with cubes? How is it the same?”",
            student="“Shell, shell, stone. Red, red, blue.”", ell="Point to a shell, then a red cube: “same place.”", tier2="Put each cube under the object it matches.",
            watch="Making red, blue, red. Response: “How many shells first? 2. So 2 reds, then 1 different.”"),
        _gd(intro="In this problem we copy the plate pattern around the outside.",
            steps=["Say the inside rule: red, yellow.", "Copy it around the outside.", "Keep going: red, yellow.", "Count the counters: 8."],
            tools=[_PM("AB", 2, 6, "colors"), CNT], point="A bigger space needs more repeats of the rule, until it is full.", say="“Is the pattern finished? How do you know?”", student="“We need more red, yellow.”",
            ell="Trace around the plate as you say the rule.", tier2="A real paper plate and counters.",
            watch="Stopping after 4 counters. Response: “Is the outside full? Keep copying the rule.”"),
        _gd(intro="In this problem we say which line is a pattern.",
            steps=["Read the top line aloud.", "Read the bottom line aloud.", "Find the line that goes again and again.", "Say how you know."],
            tools=[_PM("AB", 3, 0)], point="A pattern has a rule that repeats; a random line has no part that goes again.", say="“Which one is a pattern? How do you know?”",
            student="“My pattern is a shell, stone pattern. I know this because it goes again and again.”",
            ell="Frame: “I know this because ___.”", tier2="Loop the repeat with a finger on each line.",
            watch="Choosing the bottom line. Response: “Read it. Does the same part go again and again?”"),
    ],
    "youdo": [
        _gd(intro="In this problem we copy the pattern: shell, stone.",
            steps=["Say: shell, stone, shell, stone.", "Draw a shell, then a stone.", "Draw them again."],
            tools=[_PM("AB", 2, 4)], point="Copy a pattern: the rule shell, stone repeats.", ell="Frame: “The rule is shell, stone.”", tier2="Copy with real objects first, then draw.",
            tell="“Draw it the same.”", watch="Drawing shell, shell. Response: “Look up. The rule is shell, stone. What is next?”"),
        _gd(intro="In this problem we find the pattern.",
            steps=["Read the top line: cup, spoon ...", "Read the bottom line.", "Circle the line that goes again and again."],
            tools=[_PM("AB", 3, 0), {"k": "objects", "items": [{"kind": "cup", "n": 3, "color": "blue"}, {"kind": "spoon", "n": 3, "color": "green"}]}], point="A pattern repeats the same part: cup, spoon, again and again.", ell="Frame: “This one is a pattern.”", tier2="Real cups and spoons to lay out.",
            tell="“A pattern goes again and again.”", watch="Circling the bottom line. Response: “Read it with me. Is the same part there each time?”"),
        _gd(intro="In this problem we finish the copy of the jewels.",
            steps=["Say: purple, red, green.", "Look at the box that is done.", "Color purple, red, green."],
            tools=[_PM("ABC", 2, 3, "colors")], point="★★ Copy the 3-part rule in the same order: purple, red, green.", ell="Say each color as you color.", tier2="Give only 3 crayons: purple, red, green.",
            tell="“Copy the whole rule.”", watch="Coloring red, purple, green. Response: “What is first in the rule? Purple.”"),
        _gd(intro="In this problem we show the same rule with cubes.",
            steps=["Say: shell, shell, stone.", "Choose 2 colors.", "Color same, same, different.", "Do it again."],
            tools=[_PM("AAB", 2, 0), _PM("AAB", 1, 3, "colors")], point="★★★ Same rule, new things: 2 the same, then 1 different.", ell="Frame: “Shell, shell, stone. Red, red, blue.”", tier2="Build it with real cubes first.",
            tell="“2 the same, then 1 different.”", watch="Using 3 colors. Response: “The rule has 2 kinds of things. Choose 2 colors.”",
            reveals="Sees the rule apart from the things. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="In this problem we copy the pattern and say the rule.",
            steps=["Say: stone, shell, shell.", "Copy it one repeat at a time.", "Say: “The rule is stone, shell, shell.”"],
            tools=[_PM("ABB", 2, 3)], point="Copy a pattern by its rule and say the rule.",
            reveals="Copies whole repeats and says the rule. Note who copies item by item without the rule.",
            ell="Frame: “The rule is ___.”", tier2="Allow real stones and shells.", watch="Copying stone, shell. Note it; do not correct during the exit ticket."),
    ],
})

# ---- qw7 b15 (26 Nov additions): pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _sup26(L, cards):
    """cards: {section: [support or (tools, support), ...]}; puts tools first in a note that has none and adds the
    support card at the end of each problem's note."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            tools, sup = c if isinstance(c, tuple) else (None, c)
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


_sup26(L, {
    "prereq": [
        _S(["Lay picture cards: fish, duck, fish, duck, fish.", "Say each one and clap.", "Say what comes after fish: duck."], ["Point to each picture and say it.", "Loop fish, duck: the part that repeats."],
           "“Fish, duck repeats. After fish comes duck.”", [_PM("AB", 2, 2, "colors")]),
        _S(["Lay real flowers and leaves: flower, flower, leaf, flower, flower, leaf.", "Put a ring around the first 3."], ["Loop the first flower, flower, leaf.", "Find the card that matches the loop."],
           "“Flower, flower, leaf goes again and again: that is the repeat.”", [_PM("AAB", 2, 1, "colors")]),
    ],
    "ido": [
        _S(["Lay real stones and shells in a sand tray: stone, shell, stone, shell.", "Put a ring around stone, shell."], ["Loop the first stone and shell.", "Point along: the loop goes again and again."],
           "“Stone, shell is the rule. It repeats.”", [_PM("AB", 3, 0, "colors")]),
        _S(["Copy with real stones and shells, one at a time.", "Say: first stone, next shell, next stone.", "Next we need a shell."], ["Point to each picture in the top line, then the copy below.", "Say the next one: shell."],
           "“The rule stone, shell tells us what comes next.”", [_PM("AB", 2, 3, "colors")]),
    ],
    "wedo": [
        _S(["Give out purple, red and green beads or cubes.", "Copy one repeat: purple, red, green.", "Copy it again."], ["Loop each purple, red, green in the top line.", "Color the copy one loop at a time."],
           "“One repeat, then copy it again.”", [_PM("ABC", 1, 6, "colors")]),
        _S(["Lay shell, shell, stone.", "Under each, put a cube: red, red, blue.", "Keep going: red, red, blue."], ["Write 1, 1, 2 under shell, shell, stone.", "Color the cubes 1, 1, 2 the same way."],
           "“New things, same rule: same, same, different.”", [_PM("AAB", 1, 3, "colors")]),
        _S(["Put red, yellow, red, yellow counters in a paper plate.", "Copy round the outside: red, yellow, again and again.", "Stop when the circle is full: 8."], ["Point to each counter on the outside and say its color.", "Say the next color in each gap."],
           "“A bigger space needs more repeats.”", [_PM("AB", 2, 6, "colors"), {"k": "counters", "n": 8, "color": "red", "rows": 2}]),
        _S(["Lay both lines with real shells and stones.", "Try to put a ring around a part that goes again and again."], ["Loop shell, stone in the top line: it goes again.", "Try in the bottom line: it does not repeat."],
           "“A pattern has a rule that goes again and again.”", [_PM("AB", 3, 0, "colors")]),
    ],
    "youdo": [
        _S(["Copy the line with real shells and stones."], ["Point to each picture and say it.", "Draw the same in each box: shell, stone, shell, stone."],
           "“Copy the rule: shell, stone.”", [_PM("AB", 2, 4, "colors")]),
        _S(["Lay cups and spoons like both lines.", "Try to ring a part that repeats."], ["Loop cup, spoon in each line.", "Circle the line where it goes again and again."],
           "“Cup, spoon, cup, spoon: it repeats. That is a pattern.”", [_PM("AB", 3, 0), {"k": "objects", "items": [{"kind": "cup", "n": 3, "color": "blue"}, {"kind": "spoon", "n": 3, "color": "green"}]}]),
        _S(["Give out a purple, a red and a green crayon only.", "Point to each jewel and pick its crayon."], ["Color the boxes in order: purple, red, green.", "Check each box against the line above."],
           "“Same order every time: purple, red, green.”", [_PM("ABC", 2, 3, "colors")]),
        _S(["Build the rule with real cubes: red, red, blue.", "Build it again: red, red, blue."], ["Write 1, 1, 2 under shell, shell, stone.", "Color the cubes the same way: same, same, different."],
           "“Shell, shell, stone is same, same, different, like red, red, blue.”", [_PM("AAB", 1, 3, "colors")]),
    ],
    "exit": [
        _S(["Copy the line with real stones and shells.", "Put a ring around stone, shell, shell."], ["Loop the first stone, shell, shell.", "Draw the same in each box."],
           "“The rule is stone, shell, shell.”", [_PM("ABB", 2, 3, "colors")]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 4."],
          point="The last number we say tells how many fingers: 4.", ell="Frame: “There are 4 fingers.”", tier2="Children hold up the same fingers and count them.",
          watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 4}],
          support=_S(["Hold up 4 fingers.", "Touch each one as you count: 1, 2, 3, 4."], ["Draw 4 lines for the fingers.", "Check off each line as you count."],
                     "“The last number tells how many: 4.”", [{"k": "fingers", "n": 4, "hide": True}, {"k": "counters", "n": 4, "color": "red"}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at the water in each cup.", "Find the cup with water to the top.", "Circle it."],
          point="Full means the water is at the top.", ell="Frame: “This cup is full.” Hand flat at the top: full.", tier2="Fill a real cup to the top.",
          watch="Circling the half full cup. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [0.2, 0.95, 0.5]}],
          support=_S(["Pour water into 3 cups: a little, to the top, half.", "Touch the top of each cup: is the water there?"], ["Point to the top of each cup.", "Circle the cup with water at the top."],
                     "“Water right to the top: full.”", [{"k": "jug", "scale": False, "jugs": [0.2, 0.95, 0.5]}])),
    _gd26(intro="In this box we count the groups of 2.", steps=["Point to each box: 2 apples.", "Count the boxes: 1, 2, 3.", "There are 3 groups of 2."],
          point="We count the groups, not the apples: 3 groups.", ell="Frame: “There are 3 groups of 2.”", tier2="Put a counter on each box as you count.",
          watch="Saying 6 (the apples). Response: “Count the groups. How many boxes?”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "apples"}],
          support=_S(["Put 2 cubes on each of 3 plates.", "Touch each plate and count: 1, 2, 3 groups."], ["Draw a loop around each 2 apples.", "Count the loops: 3."],
                     "“Each group has 2. We count the groups: 3.”", [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "apples"}, {"k": "counters", "n": 6, "color": "red", "rows": 2}])),
    _gd26(intro="In this box we find the night picture.", steps=["Look at each picture.", "Find the moon and stars.", "Circle the night."],
          point="At night the sky is dark: we see the moon and stars. In the day we see the sun.", ell="Frame: “It is night. I see the moon.”", tier2="Show a sun card and a moon card.",
          watch="Circling the sun picture. Response: “Is the sky dark? Can you see the moon?”", tools=[{"k": "clock", "time": "8:00", "digital": False}],
          support=_S(["Close the curtains and turn off the lights: dark like night.", "Open them: light like day."], ["Point to the sun in one picture, the moon in the other.", "Circle the moon: night."],
                     "“The moon and stars come out at night.”", [{"k": "clock", "time": "8:00", "digital": False}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Patterns: patternmaker with this problem's objects (the slide), the same rule in cubes
# (colors), and actionpattern (planned: clap / stamp the rule, then see it as colors and letters).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
P, A = bt.PM, bt.AP
_sb(L, {
    "warm": [[bt.FG(4), bt.CM(4, "counter", "line"), bt.DC(4, "line")],
             [bt.JG(0.2, 0.95, 0.5), bt.JG(1, 0)],
             [bt.EG(3, 2, 6, "apples"), bt.CT(6, rows=2), bt.DC(6, "domino")],
             [bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), bt.CL("8:00", digital=False)]],
    "prereq": [[P("AB", "objects", 2, 2), A("AB", 2, 2), P("AB", "colors", 2, 2)],
               [P("AAB", "objects", 2, 1), A("AAB", 2, 1), P("AAB", "colors", 2, 1)]],
    "ido": [[P("AB", "objects", 3, 0), A("AB", 3, show="letters"), P("AB", "colors", 3, 0)],
            [P("AB", "objects", 2, 3), P("AB", "colors", 2, 3), A("AB", 2, 3)]],
    "wedo": [[P("ABC", "colors", 3, 0), P("ABC", "colors", 1, 6), A("ABC", 2)],
             [P("AAB", "objects", 2, 0), P("AAB", "colors", 1, 3), A("AAB", 2, show="letters")],
             [P("AB", "colors", 2, 6), bt.CM(8, "counter", "ring"), bt.CT(8, rows=8)],
             [P("AB", "objects", 3, 0), P("AB", "objects", 3, 0, mistake=4), A("AB", 3, mistake=4)]],
    "youdo": [[P("AB", "objects", 2, 4), P("AB", "colors", 2, 4), A("AB", 2, 4)],
              [P("AB", "objects", 3, 0), bt.OBS(("cup", 3, "blue"), ("spoon", 3, "green")), P("AB", "objects", 3, 0, mistake=3)],
              [P("ABC", "colors", 2, 3), A("ABC", 2, 3)],
              [P("AAB", "colors", 1, 3), P("AAB", "objects", 2, 0), A("AAB", 2, show="letters")]],
    "exit": [[P("ABB", "objects", 2, 3), P("ABB", "colors", 2, 3), A("ABB", 2, 3)]],
})
_sst(L, {
    "warm": [(bt.FG(4, hide=True), bt.DC(4, "line")), (bt.JG(0.2, 0.95, 0.5), bt.JG(0.2, 0.95, 0.5)),
             (bt.CT(6, rows=2), bt.EG(3, 2, 6, "apples")), (bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), bt.CL("8:00", digital=False))],
    "prereq": [(A("AB", 2, 2), P("AB", "objects", 2, 2)), (P("AAB", "objects", 2, 1), P("AAB", "colors", 2, 1))],
    "ido": [(P("AB", "objects", 3, 0), P("AB", "colors", 3, 0)), (P("AB", "objects", 2, 3), P("AB", "colors", 2, 3))],
    "wedo": [(P("ABC", "colors", 1, 6), P("ABC", "colors", 3, 0)), (P("AAB", "colors", 1, 3), A("AAB", 2, show="letters")),
             (bt.CT(8, rows=8), P("AB", "colors", 2, 6)), (P("AB", "objects", 3, 0, mistake=4), P("AB", "objects", 3, 0))],
    "youdo": [(P("AB", "objects", 2, 4), P("AB", "colors", 2, 4)), (bt.OBS(("cup", 3, "blue"), ("spoon", 3, "green")), P("AB", "objects", 3, 0)),
              (P("ABC", "colors", 2, 3), P("ABC", "colors", 2, 3)), (P("AAB", "colors", 1, 3), A("AAB", 2, show="letters"))],
    "exit": [(P("ABB", "objects", 2, 3), P("ABB", "colors", 2, 3))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle cup', tool={'k': 'jug', 'scale': False, 'jugs': [0.2, 0.95, 0.5]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 groups', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'apples'}),
        dict(mode='point', prompt='Point to the night.', answer=2, at=2, correct_when='Points to the second picture (the moon and stars)', tool={'k': 'clock', 'time': '8:00', 'digital': False}),
    ],
    "prereq": [
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['fish', 'duck'], answer='duck', correct_when='Points to or taps duck: the duck', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 2}),
        dict(mode='point', prompt='Point to the repeat.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the flower, flower, leaf card (on the left)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'objects', 'repeats': 2, 'blanks': 1}),
    ],
    "ido": [
        dict(mode='say', prompt='Find the pattern in the sand.', frame='This is a stone, shell pattern. The rule is stone, ___.', correct_when='Points to it and says it (or points while the adult says it): “This is a stone, shell pattern. The rule is stone, shell.”', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 3, 'blanks': 0}),
        dict(mode='point', prompt='Point to what is next.', correct_when='Points to a shell (then stone, shell)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 3}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show each repeat: purple, red, green.', correct_when='Builds it: purple, red, green; purple, red, green', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'repeats': 3, 'blanks': 0}),
        dict(mode='build', prompt='Show the same rule with cubes.', correct_when='Builds it: red, red, blue (any 2 colors: same, same, different)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'objects', 'repeats': 2, 'blanks': 0}),
        dict(mode='build', prompt='Show the same pattern around the plate.', correct_when='Builds it: red, yellow, red, yellow, red, yellow, red, yellow (6 more counters)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'colors', 'repeats': 2, 'blanks': 6}),
        dict(mode='point', prompt='Point to show your answer.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top line is a pattern (shell, stone again and again); the bottom line is not', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 3, 'blanks': 0}),
    ],
    "youdo": [
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: shell, stone, shell, stone', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 2, 'blanks': 4}),
        dict(mode='point', prompt='Point to the pattern.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the top line (cup, spoon, again and again)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'repeats': 3, 'blanks': 0}),
        dict(mode='build', prompt='Use cubes to show the jewels.', correct_when='Builds it: purple, red, green', tool={'k': 'patternmaker', 'pattern': 'ABC', 'items': 'colors', 'repeats': 2, 'blanks': 3}),
        dict(mode='build', prompt='Use cubes to show the cubes.', correct_when='Builds it: 2 colors: same, same, different (e.g. red, red, blue; red, red, blue)', tool={'k': 'patternmaker', 'pattern': 'AAB', 'items': 'colors', 'repeats': 1, 'blanks': 3}),
    ],
    "exit": [
        dict(mode='say', prompt='Explain: “The rule is ___.”?', frame='The rule is ___.', correct_when='Says it (or points while the adult says it): stone, shell, shell; stone, shell, shell (“The rule is stone, shell, shell.”)', tool={'k': 'patternmaker', 'pattern': 'ABB', 'items': 'objects', 'repeats': 2, 'blanks': 3}),
    ],
})
