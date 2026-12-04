"""PK4 · Create sorting rules (Block 1, W02).
Sources: WRM Reception Autumn Block 1 Step 6: the teaching slides ("Guess the rule." a pile of buttons: "My rule is ...
all the buttons are red", "all the buttons have 2 holes", "all the buttons are round"; play "Guess my rule", placing
buttons into the set one at a time), the step page (key questions, sentence stems, adult-led activities: Guess my rule,
sort picture cards, rules for pens and pencils, odd one out of four objects) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (choose_grid, btns, btngrid, one, choose, frame, side, stack, row, hoop, mixed, drawbox, _w, V, RED, BLU, YEL, GRN, PUR)

B = "btn_"


def myset(spec, s=70, w=300, h=170):
    """'my set': a hoop of buttons; spec = [(shape+holes, color)]."""
    return hoop([(B + k, c) for k, c in spec], w=w, h=h, s=s, col=PUR)


L = dict(
    id="PK_Create_sorting_rules", warm_h=30, check_h=46,
    tools=["counters", "objects"],
    grade="PK4",
    title="Create sorting rules",
    ican="I can make a sorting rule.",
    ccss="K.MD.B.3",
    wrm="WRM Reception · Autumn Block 1 · Step 6",
    warm_domains=["Sets", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the one that does not belong.{V(choose_grid(["sandwich", "juice", "apple", "car"], s=60, write=False))}', a="the car", slide="Circle the one that does not belong."),
             high=dict(q=f'Circle the one that does not belong.{V(choose_grid(["sandwich", "juice", "apple", "car"], s=60, write=False))}', a="the car", slide="Circle the one that does not belong.")),
        dict(low=dict(q=f'Circle all the small buttons.{V(_w(btngrid([("round4", BLU, 1.2), ("round2", RED, 0.6), ("round4", YEL, 1.2), ("round2", GRN, 0.6)], per=2, s=66, gap=24)))}', a="the 2 small buttons", slide="Circle all the small buttons."),
             high=dict(q=f'Circle all the small buttons.{V(_w(btngrid([("round4", BLU, 1.2), ("round2", RED, 0.6), ("round4", YEL, 1.2), ("round2", GRN, 0.6)], per=2, s=66, gap=24)))}', a="the 2 small buttons", slide="Circle all the small buttons.")),
    ],
    prereq=[
        dict(q=f'What is the same about all of these?{V(btns([("round4", RED, 1), ("square2", RED, 1), ("heart2", RED, 1)], s=90, gap=30))}', a="they are all red", slide="What is the same about all of these?"),
        dict(q=f'Show me: sort these another way.{V(btns([("round4", RED, 1.2), ("round2", BLU, 0.7), ("round4", BLU, 1.2), ("round2", RED, 0.7)], s=80, gap=30))}', a="by color, or by size, or by holes", slide="Show me: sort these another way."),
    ],
    intro=dict(
        vocab=[("rule", "what makes things belong together"), ("belong", "it goes in the group"), ("odd one out", "the one that does not belong")],
        svg=myset([("round4", RED), ("square2", RED), ("heart2", RED), ("round2", RED)], s=64),
        rule="A rule tells us what belongs in a group.",
        stem="My rule is: all the ___.",
    ),
    ido=[
        dict(prompt="Guess my rule.", svg=myset([("round4", RED), ("square2", RED), ("heart2", RED), ("star2", RED)], s=72, w=340, h=190),
             a="all the buttons are red",
             notes="Put buttons into your set one at a time. After each one ASK: 'What could my rule be?' After 4: SAY: 'My rule is: all the buttons are red.' "
                   "Hold up a blue button: 'Does it belong? No. It is not red.'"),
        dict(prompt="Guess my rule.", svg=myset([("round2", BLU), ("square2", YEL), ("heart2", RED), ("round2", GRN)], s=72, w=340, h=190),
             a="all the buttons have 2 holes",
             notes="Put buttons in one at a time. Children may say 'colors'. SAY: 'Look closely. Different colors. What is the same?' (2 holes). "
                   "SAY: 'My rule is: all the buttons have 2 holes.'"),
    ],
    wedo=[
        dict(prompt="Guess my rule.", svg=myset([("round4", RED), ("round2", YEL), ("round4", BLU), ("round2", GRN)], s=72, w=340, h=190),
             a="all the buttons are round",
             notes="Children whisper a guess to a partner, then share. SAY: 'My rule is: all the buttons are round.' ASK: 'Can a square button belong?'"),
        dict(prompt="Find the odd one out.", svg=choose(["apple", "pear", "orange", "car"], s=90),
             a="the car. It is not a fruit.",
             notes="Show 4 objects. ASK: 'Which is the odd one out? Why?' Children tell a partner. SAY: 'The car does not belong. My rule is: all fruit.'"),
        dict(prompt="Which button can go in my set?", svg=stack(myset([("square4", RED), ("square2", BLU), ("square4", YEL)], s=66, w=300, h=150),
                                                                 btns([("round4", GRN, 1), ("square2", PUR, 1), ("star2", RED, 1)], s=80, gap=40), gap=26),
             a="the square button (middle). My rule is: all square.",
             notes="ASK: 'What is my rule?' (all square). Hold up each button below: 'Does it belong?' A child adds the square one."),
        dict(prompt="Make a rule for pens and pencils.", svg=row(["pencil", "pen", "crayon", "pencil", "pen"], s=90, gap=30),
             a="for example: all pencils; all blue",
             notes="ASK: 'How could we sort the pens and pencils? What will the rule be?' A child makes a rule and sorts. Others guess the rule."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the odd one out.", svg=choose_grid(["duck", "duck", "ball", "duck"], s=90),
             a="the ball"),
        dict(stars=1, prompt="My rule is: all red. Circle the one that does not belong.", svg=_w(btns([("round4", RED, 1), ("square2", RED, 1), ("round2", BLU, 1), ("heart2", RED, 1)], s=88, gap=30)),
             a="the blue button"),
        dict(stars=2, prompt="My rule is: all round. Circle the one that belongs.", svg=_w(stack(myset([("round4", RED), ("round2", BLU), ("round4", YEL)], s=60, w=280, h=130),
                                                                                                btns([("square4", GRN, 1), ("star2", PUR, 1), ("round2", RED, 1)], s=84, gap=40), gap=24)),
             a="the round button (right)"),
        dict(stars=3, prompt="My rule is: all have 4 holes. Draw 1 more.", svg=_w(myset([("round4", RED), ("square4", BLU), ("round4", YEL)], s=70, w=380, h=210)),
             a="a button with 4 holes drawn in the hoop"),
    ],
    exit=[
        dict(wide=True, prompt="Find the odd one out. Say: “My rule is: all the ___.”", svg=btns([("star2", YEL, 1), ("star2", RED, 1), ("round2", BLU, 1), ("star2", GRN, 1)], s=100, gap=40), work="",
             a="the round button. “My rule is: all the buttons are stars.”"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Sets", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last week")]
L["student_intro"] = "In this lesson we will make a sorting rule and guess a rule."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 6 · Create sorting rules"
L["guide_url"] = "https://drive.google.com/file/d/1EqvP4_R9kVXq0QAm_Vz6HHocg6rzsm3y/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A rule tells us what belongs in a group. Children guess a rule, find the odd one out and say: “My rule is: all the ___.”</p>
<div class="dnm"><b>Do not miss:</b> ignore what is different and find the ONE thing that is the same in every object.</div>
<h4>Key model</h4><p>“Guess my rule”: put buttons into a set one at a time.</p>
<h4>Avoid</h4><p>Rules with two parts (red AND round). Counting.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: a lunch set (last week) and sort by size (last lesson). Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>What is the same about all of these? (all red)</li><li>Sort these another way.</li></ul>
<div class="dnm"><b>Gate:</b> hold up 3 red buttons: “What is the same? All red.” before playing Guess my rule.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>rule</b> = what makes things belong together</li><li><b>belong</b> = it goes in the group</li><li><b>odd one out</b> = the one that does not belong</li></ul>
<h4>Teacher words</h4><ul><li>“Can you guess my rule?”</li><li>“How do you know that is my rule?”</li><li>“Which is the odd one out?”</li></ul>
<h4>Routine</h4><p>Look at each one, find what is the same, say the rule, test one more.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Put buttons in my set one at a time.</li><li>Ask for guesses after each one.</li><li>Say the rule; test a button that does not belong.</li></ol>
<h4>Watch for</h4><ul><li><b>Names a difference, not the rule:</b> “Different colors. What is the same?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Guess my rule (all round), odd one out, which button can go in my set, make a rule for pens and pencils.</p>
<h4>Watch for</h4><ul><li><b>Picks an odd one out with no reason:</b> “Why does it not belong?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Buttons and a hoop on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find the odd one out and say why. Leave the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, buttons or picture)</h4><ul><li>Child finds the odd one out (the round button) and says: “My rule is: all the buttons are stars.”</li><li>If time: “Make a set. Say your rule.”</li></ul>
<h4>Show call</h4><p>Put out 3 heart buttons in different colors. “What is my rule? How do you know?” (all the buttons are hearts)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“My rule is: all the ___.” “This does not belong because ___.”</p><h4>Support</h4><p>Real buttons; a rule card (a color spot, a shape) to point to.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 6 slides and adult-led ideas (Guess my rule, picture cards, pens and pencils, odd one out). Materials: a big pile of buttons, a hoop, picture cards, pens, pencils and crayons.</p>""",
}
L["warm_guide"] = _gd(intro="We start with sets and sorting from last week.", point="Warm-up is review: a lunch set and sort by size.",
                      ell="Say “belong” and “small”, children repeat.", tier2="Hold a real small button next to the page.",
                      watch="Circling the big buttons. Response: “Small or big?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the buttons. What is the same?", steps=["Look at each button.", "Find what is the same: red.", "Say: “They are all red.”"],
        point="Look at each object for one thing that is the same in all of them: they are all red.", say="“What is the same about all of these? How do you know?”", ell="Frame: “They are all ___.”",
        tier2="Hold a red card next to each.", watch="Saying “buttons”. Response: “Yes. What else is the same in every one? Color?”",
        stuck="Gate: hold up 3 red buttons: “All red.” Then play."),
    _gd(intro="Sort these buttons another way.", steps=["Sort them one way.", "Tip them out.", "Sort them a new way."],
        point="The same things can be sorted more than one way, because each thing has a color, a size and holes.", say="“Sort these; now a different way. What is your rule?”", ell="Frame: “I sorted by ___.”",
        tier2="Offer 2 rule cards: color, size.", watch="Sorting the same way twice. Response: “That was color. What else can we look at? Try size.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will make a sorting rule and guess a rule.", point="A rule tells us what belongs in a group.",
                       ell="Pre-teach 3 words: rule (hold up a rule card), belong (put it in the hoop), odd one out (point and shake head).",
                       student="“My rule is: all the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Play with 3 buttons that are the same in only one way.",
                       watch="Making a rule that only some objects fit. Response: “Does every one fit your rule?”")
for p, g in zip(L["ido"], [
    _gd(intro="I have a rule. Watch my set and guess.", steps=["Put in one button.", "Ask: “What could my rule be?”", "Add more.", "Say: “My rule is: all red.”"],
        tools=[{"k": "counters", "n": 4, "color": "red"}, {"k": "objects", "items": [{"kind": "cube", "n": 4, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}], "label": "Sorting hoops: 4 red, 1 blue"}], point="Guess the rule from the set: find what every button has.", say="“Can you guess my rule? How do you know?”", student="“Your rule is: all red.”",
        ell="Frame: “Your rule is ___.”", tier2="Use real buttons; add them slowly.", watch="Guessing “hearts” from one button. Response: “Wait. Look at the next one. Is it a heart too? What is the same in all?”"),
    _gd(intro="Here is a new set. Guess my rule.", steps=["Look: the colors are different.", "Look at the holes.", "Say: “My rule is: all have 2 holes.”"],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "green"}], "label": "Picture counters: 4 colors"}, {"k": "dotcards", "n": 2, "label": "Dot cards: 2 holes"}], point="Ignore the differences. Find what is the same in every one: 2 holes.", say="“Different colors. What is the same in every button?”", student="“All the buttons have 2 holes.”",
        ell="Point to the holes: “2 holes.”", tier2="Give a magnifier and real buttons.", watch="Saying “colors”. Response: “Are they all one color? No. What is the same in every one?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Guess my rule. Tell a partner first.", steps=["Look at each button.", "Find what is the same.", "Whisper to a partner.", "Share."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "circle", "circle", "circle"]}], point="The rule is what every button has: all are round, though the colors are different.", say="“What is my rule? How do you know?”", student="“My rule is: all the buttons are round.”",
        ell="Draw a circle in the air: round.", tier2="Trace each button.", watch="Saying “colors”. Response: “Different colors, so color is not the rule. What shape are they all?”"),
    _gd(intro="Look at the 4 things. One does not belong.", steps=["Name each thing.", "Find what is the same: fruit.", "Find the odd one out: the car."],
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "apple", "n": 1, "color": "orange"}, {"kind": "car", "n": 1, "color": "blue"}]}], point="The odd one out does not fit the rule. All the others are fruit; the car is not.", say="“Which is the odd one out? Why?”", student="“The car does not belong. It is not fruit.”",
        ell="Frame: “The ___ does not belong because ___.”", tier2="Use real fruit and a toy car.", watch="Picking the orange (a different color). Response: “Is it fruit? Then it fits the rule. It belongs.”"),
    _gd(intro="My set has a rule. Which button can go in?", steps=["Say the rule: all square.", "Look at each button below.", "Find the square one."],
        tools=[{"k": "shapes2d", "shapes": ["square", "square", "square", "circle", "square"]}], point="Use a rule to choose what belongs: only a button that is square fits.", say="“Does it belong? How do you know?”", student="“It belongs. It is square.”",
        ell="Thumbs up or down for each button.", tier2="Trace each shape first.", watch="Choosing the red star (red like the set). Response: “The rule is square, not red. Is it square?”"),
    _gd(intro="Make your own rule for pens and pencils.", steps=["Choose a rule.", "Sort to your rule.", "Say: “My rule is ___.”", "Friends guess."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 2, "color": "yellow"}, {"kind": "cube", "n": 2, "color": "blue"}, {"kind": "cube", "n": 1, "color": "red"}], "label": "Sorting hoops: 2 pencils, 2 pens, 1 crayon"}], point="A sorting rule must fit every thing in the group.", say="“What will the rule be? Does every one fit? How do you know?”", student="“My rule is: all pencils.”",
        ell="Frame: “My rule is: all ___.”", tier2="Offer 2 rule cards: pencils, blue.", watch="A rule that some do not fit. Response: “Check each one. Does it fit the rule?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 4 pictures. One does not belong.", steps=["Name each one.", "Find what is the same: ducks.", "Circle the odd one out."],
        tools=[{"k": "objects", "items": [{"kind": "fish", "n": 3, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "red"}]}], point="★ The ball is the odd one out: it is not a duck like the others.", ell="Frame: “The ball does not belong.”", tier2="Use 3 toy ducks and a ball.",
        tell="“Find the one that is different.”", watch="Circling a duck. Response: “Is it the same as the others? Then it belongs.”"),
    _gd(intro="My rule is: all red. One does not belong.", steps=["Say the rule: all red.", "Check each button: red?", "Circle the one that is not red."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}], "label": "Sorting hoops: 3 red, 1 blue"}], point="★ The rule is all red, so the blue button does not belong.", ell="Frame: “It is not red.”", tier2="Hold a red card next to each.",
        tell="“Look at the color only.”", watch="Circling the heart (a different shape). Response: “The rule is about color. Is it red? Then it belongs.”"),
    _gd(intro="My rule is: all round. Which button belongs?", steps=["Look at my set: all round.", "Look at each button below.", "Circle the round one."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "circle", "circle", "square", "circle"]}], point="★★ The rule is all round, so the round button belongs.", ell="Frame: “It belongs. It is round.”", tier2="Trace each button.",
        tell="“Round like a circle.”", watch="Circling the red button because of color. Response: “The rule is round. Is the square round?”"),
    _gd(intro="My rule is: all have 4 holes. Draw 1 more.", steps=["Look at the holes: 4.", "Draw a button.", "Draw 4 holes in it."],
        tools=[{"k": "dotcards", "n": 4, "label": "Dot cards: 4 holes"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Sorting hoops: the set"}], point="★★★ Add to a group by the rule: 4 holes. Color and shape do not matter.", ell="Frame: “It has 4 holes. It belongs.”", tier2="Give a real 4-hole button to copy.",
        tell="“Any color. Any shape. 4 holes.”", watch="Drawing 2 holes. Response: “Look at the rule: 4 holes. Count the holes on yours.”",
        reveals="Follows a rule to add to a group. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the buttons. One does not belong.", steps=["Find what is the same: stars.", "Find the odd one out.", "Say: “My rule is: all the buttons are stars.”"],
        tools=[{"k": "objects", "items": [{"kind": "star", "n": 1, "color": "yellow"}, {"kind": "star", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}, {"kind": "star", "n": 1, "color": "green"}]}], point="Find the odd one out and name the rule that every other one fits.", reveals="Finds the round button and says the rule.",
        ell="Frame: “My rule is: all the ___.”", tier2="Allow the child to sort real buttons first.",
        watch="Choosing by color. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
# odd one out and sorting by size are today's skill and what it builds on: matching and counting instead (QA)
w.w4(L, [w.color("car", "blue", ["red", "green"], 0), w.dots(2), w.same("teddy", ["ball", "car", "teddy"], when="last week"), w.fingers(4)])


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

_C = lambda col, n=1: {"kind": "cube", "n": n, "color": col}
_O = lambda items, label=None: dict(k="objects", items=items, **({"label": label} if label else {}))
_add26(L, {
    "prereq": [
        (None, [_O([_C("red", 3)], "Picture counters: 3 red")], _S(["Put 3 red buttons on a tray: round, square, heart.", "Hold a red card next to each one.", "Say: “They are all red.”"],
                        ["Point to each button.", "Say its color: red, red, red."], "“The shapes are different. The color is the same: all red.”", [_O([_C("red", 3)], "Picture counters: 3 red")])),
        (None, [_O([_C("red"), _C("blue"), _C("blue"), _C("red")], "Sorting hoops: 4 buttons")], _S(["Put 4 real buttons in 2 hoops by color.", "Tip them out.", "Sort them again by size: big, small."],
                        ["Draw 2 circles (hoops).", "Draw the big ones in one, the small ones in the other."], "“The same buttons can go in groups another way.”",
                        [_O([_C("red"), _C("blue"), _C("blue"), _C("red")], "Sorting hoops: 4 buttons")])),
    ],
    "ido": [
        (None, None, _S(["Put red buttons in a hoop, one at a time.", "After each one, ask: what is the same?", "Hold up a blue one: it does not belong."],
                        ["Point to each button in the set.", "Say its color: red."], "“Every button in my set is red. That is my rule.”", [_O([_C("red", 4), _C("blue")], "Sorting hoops: 4 red, 1 blue")])),
        (None, None, _S(["Give real buttons with 2 holes in 4 colors.", "Count the holes in each one: 2.", "Put them in the hoop."],
                        ["Point to the holes in each button.", "Count: 1, 2."], "“The colors are different. Every one has 2 holes.”", [{"k": "dotcards", "n": 2, "label": "Dot cards: 2 holes"}])),
    ],
    "wedo": [
        (None, None, _S(["Trace each button with a finger: round.", "Hold up a square button. Is it round? No."], ["Draw a circle around each button.", "All round."],
                        "“Different colors, all round. Round is the rule.”", [{"k": "shapes2d", "shapes": ["circle", "circle", "circle", "circle"]}])),
        (None, None, _S(["Put an apple, a pear, an orange and a toy car on a tray.", "Put the fruit together.", "The car is left: the odd one out."], ["Point to each picture: fruit?", "Circle the one that is not fruit."],
                        "“3 are fruit. The car is not fruit, so it does not belong.”", [_O([{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "apple", "n": 1, "color": "orange"}, {"kind": "car", "n": 1, "color": "blue"}])])),
        (None, None, _S(["Put square buttons in a hoop.", "Hold each button below next to the hoop: square?", "Put the square one in."], ["Trace each button below.", "Thumbs up for the square one."],
                        "“The rule is all square, so only a square button belongs.”", [{"k": "shapes2d", "shapes": ["square", "square", "square", "circle", "square"]}])),
        (None, None, _S(["Put pens, pencils and a crayon on the table.", "Choose a rule: all pencils.", "Put only the pencils in the hoop."], ["Draw a hoop.", "Draw the things that fit your rule in it."],
                        "“My rule must fit every one in the hoop.”", [_O([_C("yellow", 2), _C("blue", 2), _C("red")], "Sorting hoops: 2 pencils, 2 pens, 1 crayon")])),
    ],
    "youdo": [
        (None, None, _S(["Put 3 toy ducks and a ball in a line.", "Put the ducks together. The ball is left."], ["Point to each picture: duck?", "Circle the one that is not a duck."],
                        "“3 ducks are the same. The ball is the odd one out.”", [_O([{"kind": "fish", "n": 3, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "red"}], "Picture counters: 3 the same, 1 odd one out")])),
        (None, None, _S(["Put real buttons in a line: 3 red, 1 blue.", "Hold a red card next to each one."], ["Point to each button: red?", "Circle the one that is not red."],
                        "“The rule is all red. Blue does not belong.”", [_O([_C("red", 3), _C("blue")], "Sorting hoops: 3 red, 1 blue")])),
        (None, None, _S(["Put round buttons in a hoop.", "Try each button below: round?", "Put the round one in."], ["Trace each button below with a finger.", "Circle the round one."],
                        "“The rule is all round. Only the round one belongs.”", [{"k": "shapes2d", "shapes": ["circle", "circle", "circle", "square", "circle"]}])),
        (None, None, _S(["Give real buttons with 4 holes.", "Count the holes: 1, 2, 3, 4.", "Pick one more with 4 holes."], ["Draw a button.", "Draw 4 holes. Count them."],
                        "“Any color, any shape. It needs 4 holes.”", [{"k": "dotcards", "n": 4, "label": "Dot cards: 4 holes"}])),
    ],
    "exit": [
        (None, None, _S(["Put 3 star buttons and 1 round button in a line.", "Put the stars together. The round one is left."], ["Point to each button: star?", "Circle the one that is not a star."],
                        "“All stars, so the round button does not belong.”", [_O([{"kind": "star", "n": 1, "color": "yellow"}, {"kind": "star", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}, {"kind": "star", "n": 1, "color": "green"}])])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the blue car.", steps=["Look at the 3 cars.", "Say each color.", "Circle the blue car."],
          point="We look at the color only: the blue car.", ell="Frame: “This car is blue.”", tier2="Hold a blue card next to each car.",
          watch="Circling the green car. Response: “Is it blue? Look at the blue card.”", tools=[_O([{"kind": "car", "n": 1, "color": "blue"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "car", "n": 1, "color": "green"}])],
          support=_S(["Put a blue, a red and a green toy car on the table.", "Hold a blue card next to each one."], ["Point to each car and say its color.", "Circle the blue one."],
                     "“Blue like the card.”", [_O([{"kind": "car", "n": 1, "color": "blue"}, {"kind": "car", "n": 1, "color": "red"}, {"kind": "car", "n": 1, "color": "green"}])])),
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 2."],
          point="The last number we say tells how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
          watch="Saying 1, 2, 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
          support=_S(["Put a counter on each dot.", "Count: 1, 2."], ["Draw 2 dots.", "Tick each dot as you count."], "“The last number tells how many: 2.”",
                     [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the teddy.", "Look at the ball, the car, the teddy.", "Circle the teddy."],
          point="Matching means finding one that is the same: teddy and teddy.", ell="Frame: “The teddy is the same.”", tier2="Hold a real teddy next to each picture.",
          watch="Circling the ball. Response: “Is it a teddy? Same or different?”", tools=[_O([{"kind": "teddy", "n": 2}, {"kind": "ball", "n": 1}, {"kind": "car", "n": 1}])],
          support=_S(["Hold a toy teddy.", "Put it next to a ball, a car and a teddy.", "Which is the same?"], ["Point to the teddy, then each picture.", "Same? Circle it."],
                     "“Same means it looks the same: a teddy and a teddy.”", [_O([{"kind": "teddy", "n": 2}, {"kind": "ball", "n": 1}, {"kind": "car", "n": 1}])])),
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger that is up.", "Say one number for each finger.", "The last number is how many: 4."],
          point="Each finger up is one. The last number tells how many: 4.", ell="Frame: “There are 4 fingers.”", tier2="Show the same fingers on your hand.",
          watch="Counting the thumb that is down. Response: “Count only the fingers that are up.”", tools=[{"k": "fingers", "n": 4}],
          support=_S(["Show 4 fingers on your hand.", "Touch each one and count: 1, 2, 3, 4."], ["Draw 4 lines.", "Tick each one as you count."],
                     "“4 fingers up: the last number is 4.”", [{"k": "fingers", "n": 4}, {"k": "dotcards", "n": 4}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_O = lambda lab, *it: dict(b.OBI(*it), label=lab)
_R = lambda items, yes, rule: b.SORT(items, [rule, "not " + rule], answers=[rule if y else "not " + rule for y in yes])
set_best(L, {
    "warm": [
        [b.OBI(("car", 1, "blue"), ("car", 1, "red"), ("car", 1, "green")), _R(["blue car", "red car", "green car"], [1, 0, 0], "blue")],
        [b.DI(2), b.DC(2), b.FD(2, "dice")],
        [b.OBI(("teddy", 2), ("ball", 1), ("car", 1)), _R(["ball", "car", "teddy"], [0, 0, 1], "the same as teddy")],
        [b.FG(4), b.DC(4, "dice"), b.FD(4, "fingers")],
    ],
    "prereq": [
        [_O("Picture counters: 3 red", ("cube", 3, "red")), _R(["round button", "square button", "heart button"], [1, 1, 1], "red")],
        [_O("Sorting hoops: 4 buttons", ("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "blue"), ("cube", 1, "red")),
         b.SORT(["big red", "small blue", "big blue", "small red"], ["big", "small"], answers=["big", "small", "big", "small"])],
    ],
    "ido": [
        [_O("Sorting hoops: 4 red, 1 blue", ("cube", 4, "red"), ("cube", 1, "blue")), _R(["red", "red", "red", "red", "blue"], [1, 1, 1, 1, 0], "red"), b.CN(4, color="red")],
        [_O("Picture counters: 4 colors", ("cube", 1, "blue"), ("cube", 1, "yellow"), ("cube", 1, "red"), ("cube", 1, "green")), _R(["blue", "yellow", "red", "green"], [1, 1, 1, 1], "2 holes"), b.DC(2)],
    ],
    "wedo": [
        [b.S2("circle", "circle", "circle", "circle"), _R(["round", "round", "round", "square"], [1, 1, 1, 0], "round")],
        [_O("Picture counters: fruit and a car", ("apple", 1, "red"), ("apple", 1, "green"), ("apple", 1, "orange"), ("car", 1, "blue")), _R(["apple", "pear", "orange", "car"], [1, 1, 1, 0], "fruit")],
        [b.S2("square", "square", "square", "circle", "square"), _R(["square", "circle", "square"], [1, 0, 1], "square")],
        [_O("Sorting hoops: 2 pencils, 2 pens, 1 crayon", ("cube", 2, "yellow"), ("cube", 2, "blue"), ("cube", 1, "red")), _R(["pencil", "pencil", "pen", "pen", "crayon"], [1, 1, 0, 0, 0], "pencils")],
    ],
    "youdo": [
        [_O("Picture counters: 3 the same, 1 odd one out", ("fish", 3, "yellow"), ("ball", 1, "red")), _R(["duck", "duck", "ball", "duck"], [1, 1, 0, 1], "ducks")],
        [_O("Sorting hoops: 3 red, 1 blue", ("cube", 3, "red"), ("cube", 1, "blue")), _R(["red", "red", "blue", "red"], [1, 1, 0, 1], "red")],
        [b.S2("circle", "circle", "circle", "square", "circle"), _R(["square", "circle"], [0, 1], "round")],
        [b.DC(4), _O("Sorting hoops: the set", ("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "yellow")), _R(["4 holes", "2 holes", "4 holes"], [1, 0, 1], "4 holes")],
    ],
    "exit": [
        [_O("Picture counters: stars and a round button", ("star", 1, "yellow"), ("star", 1, "red"), ("ball", 1, "blue"), ("star", 1, "green")), _R(["star", "star", "round", "star"], [1, 1, 0, 1], "stars")],
    ],
})
set_support_tools(L, {
    "warm": [(b.OBI(("car", 1, "blue"), ("car", 1, "red"), ("car", 1, "green")), _R(["blue car", "red car", "green car"], [1, 0, 0], "blue")), (b.CN(2, color="red"), b.DC(2)),
             (b.OBI(("teddy", 2), ("ball", 1), ("car", 1)), b.OBI(("teddy", 2), ("ball", 1), ("car", 1))), (b.FG(4), b.DC(4, "line"))],
    "prereq": [(_O("Picture counters: 3 red", ("cube", 3, "red")), _R(["round button", "square button", "heart button"], [1, 1, 1], "red")),
               (_O("Sorting hoops: 4 buttons", ("cube", 1, "red"), ("cube", 1, "blue"), ("cube", 1, "blue"), ("cube", 1, "red")), b.SORT(["big red", "small blue", "big blue", "small red"], ["big", "small"], answers=["big", "small", "big", "small"]))],
    "ido": [(_O("Sorting hoops: 4 red, 1 blue", ("cube", 4, "red"), ("cube", 1, "blue")), _R(["red", "red", "red", "red", "blue"], [1, 1, 1, 1, 0], "red")),
            (b.DC(2), _R(["blue", "yellow", "red", "green"], [1, 1, 1, 1], "2 holes"))],
    "wedo": [(b.S2("circle", "circle", "circle", "circle"), _R(["round", "round", "round", "square"], [1, 1, 1, 0], "round")),
             (_O("Picture counters: fruit and a car", ("apple", 1, "red"), ("apple", 1, "green"), ("apple", 1, "orange"), ("car", 1, "blue")), _R(["apple", "pear", "orange", "car"], [1, 1, 1, 0], "fruit")),
             (b.S2("square", "square", "square", "circle", "square"), _R(["square", "circle", "square"], [1, 0, 1], "square")),
             (_O("Sorting hoops: 2 pencils, 2 pens, 1 crayon", ("cube", 2, "yellow"), ("cube", 2, "blue"), ("cube", 1, "red")), _R(["pencil", "pencil", "pen", "pen", "crayon"], [1, 1, 0, 0, 0], "pencils"))],
    "youdo": [(_O("Picture counters: 3 the same, 1 odd one out", ("fish", 3, "yellow"), ("ball", 1, "red")), _R(["duck", "duck", "ball", "duck"], [1, 1, 0, 1], "ducks")),
              (_O("Sorting hoops: 3 red, 1 blue", ("cube", 3, "red"), ("cube", 1, "blue")), _R(["red", "red", "blue", "red"], [1, 1, 0, 1], "red")),
              (b.S2("circle", "circle", "circle", "square", "circle"), _R(["square", "circle"], [0, 1], "round")), (b.DC(4), b.DC(4, "dice"))],
    "exit": [(_O("Picture counters: stars and a round button", ("star", 1, "yellow"), ("star", 1, "red"), ("ball", 1, "blue"), ("star", 1, "green")), _R(["star", "star", "round", "star"], [1, 1, 0, 1], "stars"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the blue car.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the blue car (on the left)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 1, 'color': 'blue'}, {'kind': 'car', 'n': 1, 'color': 'red'}, {'kind': 'car', 'n': 1, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 2}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the teddy (on the right)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 2}, {'kind': 'ball', 'n': 1}, {'kind': 'car', 'n': 1}]}),
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fingers', 'n': 4}),
    ],
    "prereq": [
        dict(mode='say', prompt='What is the same about all of these?', frame='It is ___.', correct_when='Says it (or points while the adult says it): they are all red', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 3, 'color': 'red'}], 'label': 'Picture counters: 3 red'}),
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: by color, or by size, or by holes', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'red'}], 'label': 'Sorting hoops: 4 buttons'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to all the buttons are red', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 4, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}], 'label': 'Sorting hoops: 4 red, 1 blue'}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to all the buttons have 2 holes', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'green'}], 'label': 'Picture counters: 4 colors'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to all the buttons are round', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'circle']}),
        dict(mode='point', prompt='Point to the odd one out.', correct_when='Points to the car. It is not a fruit.', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'green'}, {'kind': 'apple', 'n': 1, 'color': 'orange'}, {'kind': 'car', 'n': 1, 'color': 'blue'}], 'label': 'Picture counters: fruit and a car'}),
        dict(mode='point', prompt='Point to the button that can go in my set.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square button (middle). My rule is: all square.', tool={'k': 'shapes2d', 'shapes': ['square', 'square', 'square', 'circle', 'square']}),
        dict(mode='build', prompt='Make a rule for pens and pencils.', correct_when='Builds it: for example: all pencils; all blue', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 2, 'color': 'yellow'}, {'kind': 'cube', 'n': 2, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'red'}], 'label': 'Sorting hoops: 2 pencils, 2 pens, 1 crayon'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the odd one out.', correct_when='Points to the ball', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 3, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'red'}], 'label': 'Picture counters: 3 the same, 1 odd one out'}),
        dict(mode='point', prompt='Point to the one that does not belong.', correct_when='Points to the blue button', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 3, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}], 'label': 'Sorting hoops: 3 red, 1 blue'}),
        dict(mode='point', prompt='Point to the one that belongs.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the round button (right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'circle', 'circle', 'square', 'circle']}),
        dict(mode='build', prompt='Put 1 more counter.', correct_when='Builds it: a button with 4 holes drawn in the hoop', tool={'k': 'dotcards', 'n': 4}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “My rule is: all the ___.”?', frame='My rule is: all the ___.', correct_when='Says it (or points while the adult says it): the round button. “My rule is: all the buttons are stars.”', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 1, 'color': 'yellow'}, {'kind': 'star', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'star', 'n': 1, 'color': 'green'}], 'label': 'Picture counters: stars and a round button'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_SAME = "Reteach the prerequisite: what is the same: hold up 2 red cubes. “What is the same?” (red). Then 2 balls of different colors: “What is the same?” (balls)."
_ODD = "Reteach the prerequisite: the same and not the same: put out 3 spoons and 1 cup. “Which one is not a spoon?”"
# a partly worked We Do 1 (the I Do 1 type, guess my rule): the yellow buttons are in my set and the blue one is already out; children say the rule
add_problem(L, "wedo", dict(prompt="Guess my rule.", svg=side(myset([("round4", YEL), ("square2", YEL), ("heart2", YEL), ("star2", YEL)], s=64, w=320, h=180),
                                                              hoop([(B + "round2", BLU)], w=150, h=120, s=64, col="#9aa3ad"), gap=36),
                            a="all the buttons are yellow. The blue button does not belong.",
                            notes="Partly worked: the yellow buttons are in my set and the blue button is already out. Children say the rule: “My rule is: all the buttons are yellow.”"),
            dict(intro="In this problem we finish the last step.", point="All the buttons in my set are yellow. The blue one is out because it is not yellow. My rule is: all yellow.",
                 steps=["Point to each button in my set: yellow, yellow.", "Point to the button that is out: blue. It does not belong.", "Children say the rule."],
                 say="“The blue button is out. What is the same in my set?”", student="“My rule is: all the buttons are yellow.”",
                 ell="Frame: “My rule is: all ___.”", tier2="Put real buttons in a real hoop, one at a time.",
                 watch="Saying “buttons” or “round”. Response: “Are they all round? Look at the color. What is the same?”", stuck=_SAME,
                 tools=[_O("Sorting hoops: 4 yellow, 1 blue", ("cube", 4, "yellow"), ("cube", 1, "blue"))]),
            _S(["Put 4 yellow buttons in a hoop and 1 blue one out.", "Hold up each one: “Yellow? Yes.”"], ["Point to each button in the set: yellow.", "Point to the blue one: not yellow."],
               "“All yellow. My rule is: all the buttons are yellow.”", [_O("Sorting hoops: 4 yellow, 1 blue", ("cube", 4, "yellow"), ("cube", 1, "blue"))]),
            best=[_O("Sorting hoops: 4 yellow, 1 blue", ("cube", 4, "yellow"), ("cube", 1, "blue")), _R(["yellow", "yellow", "yellow", "yellow", "blue"], [1, 1, 1, 1, 0], "yellow")],
            tools=(_O("Sorting hoops: 4 yellow, 1 blue", ("cube", 4, "yellow"), ("cube", 1, "blue")), _R(["yellow", "yellow", "yellow", "yellow", "blue"], [1, 1, 1, 1, 0], "yellow")),
            nopencil=dict(mode='say', prompt='What is my rule?', frame='My rule is: all ___.', correct_when='Says it (or points while the adult says it): all the buttons are yellow',
                          tool=_O("Sorting hoops: 4 yellow, 1 blue", ("cube", 4, "yellow"), ("cube", 1, "blue"))), at=0)
# 3 ★ of one type in a row (circle the one that does not belong): ducks and a ball, a new 3 cars and an apple, the red buttons and a blue one
add_problem(L, "youdo", dict(stars=1, prompt="Circle the odd one out.", svg=choose_grid(["car", "car", "apple", "car"], s=90), a="the apple (bottom left)"),
            dict(intro="In this problem we find the odd one out.", steps=["Look at each picture.", "3 are cars. 1 is not a car.", "Circle the apple."],
                 point="★ The odd one out does not belong: the rule is all cars.", tell="“Which one is not the same?”", ell="Frame: “The apple does not belong.”",
                 tier2="Use 3 toy cars and a real apple.", watch="Circling a car. Response: “Is it a car? Find the one that is not a car.”", stuck=_ODD,
                 tools=[_O("Picture counters: 3 cars, 1 apple", ("car", 3, "red"), ("apple", 1, "green"))]),
            _S(["Put out 3 toy cars and an apple.", "“Which one is not a car?” Take it out."], ["Point to each picture: car, car, apple, car.", "Circle the one that is not a car."],
               "“3 cars. The apple does not belong.”", [_O("Picture counters: 3 cars, 1 apple", ("car", 3, "red"), ("apple", 1, "green"))]),
            best=[_O("Picture counters: 3 cars, 1 apple", ("car", 3, "red"), ("apple", 1, "green")), _R(["car", "car", "apple", "car"], [1, 1, 0, 1], "cars")],
            tools=(_O("Picture counters: 3 cars, 1 apple", ("car", 3, "red"), ("apple", 1, "green")), _R(["car", "car", "apple", "car"], [1, 1, 0, 1], "cars")),
            nopencil=dict(mode='point', prompt='Point to the odd one out.', correct_when='Points to the apple (bottom left)',
                          tool=_O("Picture counters: 3 cars, 1 apple", ("car", 3, "red"), ("apple", 1, "green"))), at=1)
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: sort by one rule: put out red and blue cubes. “Red ones here.” Then sort the same cubes by size.")],
    "ido": [(None, _SAME), (None, _SAME)],
    "wedo": [(None, None), (None, _SAME), (None, _ODD), (None, _SAME), (None, _SAME)],
    "youdo": [(None, _ODD), (None, None), (None, _ODD), (None, _SAME), (None, _SAME)],
    "exit": [("“Which one is the odd one out? What is your rule?”", _ODD)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "odd one out" problems
