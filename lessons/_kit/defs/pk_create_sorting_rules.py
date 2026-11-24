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
        tools=[{"k": "counters", "n": 4, "color": "red"}], point="Guess the rule from the set: find what every button has.", say="“Can you guess my rule? How do you know?”", student="“Your rule is: all red.”",
        ell="Frame: “Your rule is ___.”", tier2="Use real buttons; add them slowly.", watch="Guessing “hearts” from one button. Response: “Wait. Look at the next one. Is it a heart too? What is the same in all?”"),
    _gd(intro="Here is a new set. Guess my rule.", steps=["Look: the colors are different.", "Look at the holes.", "Say: “My rule is: all have 2 holes.”"],
        tools=[{"k": "objects"}], point="Ignore the differences. Find what is the same in every one: 2 holes.", say="“Different colors. What is the same in every button?”", student="“All the buttons have 2 holes.”",
        ell="Point to the holes: “2 holes.”", tier2="Give a magnifier and real buttons.", watch="Saying “colors”. Response: “Are they all one color? No. What is the same in every one?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Guess my rule. Tell a partner first.", steps=["Look at each button.", "Find what is the same.", "Whisper to a partner.", "Share."],
        tools=[{"k": "shapes2d", "shapes": ["circle"]}], point="The rule is what every button has: all are round, though the colors are different.", say="“What is my rule? How do you know?”", student="“My rule is: all the buttons are round.”",
        ell="Draw a circle in the air: round.", tier2="Trace each button.", watch="Saying “colors”. Response: “Different colors, so color is not the rule. What shape are they all?”"),
    _gd(intro="Look at the 4 things. One does not belong.", steps=["Name each thing.", "Find what is the same: fruit.", "Find the odd one out: the car."],
        tools=[{"k": "objects"}], point="The odd one out does not fit the rule. All the others are fruit; the car is not.", say="“Which is the odd one out? Why?”", student="“The car does not belong. It is not fruit.”",
        ell="Frame: “The ___ does not belong because ___.”", tier2="Use real fruit and a toy car.", watch="Picking the orange (a different color). Response: “Is it fruit? Then it fits the rule. It belongs.”"),
    _gd(intro="My set has a rule. Which button can go in?", steps=["Say the rule: all square.", "Look at each button below.", "Find the square one."],
        tools=[{"k": "shapes2d", "shapes": ["square", "circle"]}], point="Use a rule to choose what belongs: only a button that is square fits.", say="“Does it belong? How do you know?”", student="“It belongs. It is square.”",
        ell="Thumbs up or down for each button.", tier2="Trace each shape first.", watch="Choosing the red star (red like the set). Response: “The rule is square, not red. Is it square?”"),
    _gd(intro="Make your own rule for pens and pencils.", steps=["Choose a rule.", "Sort to your rule.", "Say: “My rule is ___.”", "Friends guess."],
        tools=[{"k": "objects"}], point="A sorting rule must fit every thing in the group.", say="“What will the rule be? Does every one fit? How do you know?”", student="“My rule is: all pencils.”",
        ell="Frame: “My rule is: all ___.”", tier2="Offer 2 rule cards: pencils, blue.", watch="A rule that some do not fit. Response: “Check each one. Does it fit the rule?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 4 pictures. One does not belong.", steps=["Name each one.", "Find what is the same: ducks.", "Circle the odd one out."],
        tools=[{"k": "objects"}], point="★ The ball is the odd one out: it is not a duck like the others.", ell="Frame: “The ball does not belong.”", tier2="Use 3 toy ducks and a ball.",
        tell="“Find the one that is different.”", watch="Circling a duck. Response: “Is it the same as the others? Then it belongs.”"),
    _gd(intro="My rule is: all red. One does not belong.", steps=["Say the rule: all red.", "Check each button: red?", "Circle the one that is not red."],
        tools=[{"k": "counters", "n": 4, "color": "red"}], point="★ The rule is all red, so the blue button does not belong.", ell="Frame: “It is not red.”", tier2="Hold a red card next to each.",
        tell="“Look at the color only.”", watch="Circling the heart (a different shape). Response: “The rule is about color. Is it red? Then it belongs.”"),
    _gd(intro="My rule is: all round. Which button belongs?", steps=["Look at my set: all round.", "Look at each button below.", "Circle the round one."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "square"]}], point="★★ The rule is all round, so the round button belongs.", ell="Frame: “It belongs. It is round.”", tier2="Trace each button.",
        tell="“Round like a circle.”", watch="Circling the red button because of color. Response: “The rule is round. Is the square round?”"),
    _gd(intro="My rule is: all have 4 holes. Draw 1 more.", steps=["Look at the holes: 4.", "Draw a button.", "Draw 4 holes in it."],
        tools=[{"k": "objects"}], point="★★★ Add to a group by the rule: 4 holes. Color and shape do not matter.", ell="Frame: “It has 4 holes. It belongs.”", tier2="Give a real 4-hole button to copy.",
        tell="“Any color. Any shape. 4 holes.”", watch="Drawing 2 holes. Response: “Look at the rule: 4 holes. Count the holes on yours.”",
        reveals="Follows a rule to add to a group. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the buttons. One does not belong.", steps=["Find what is the same: stars.", "Find the odd one out.", "Say: “My rule is: all the buttons are stars.”"],
        tools=[{"k": "objects"}], point="Find the odd one out and name the rule that every other one fits.", reveals="Finds the round button and says the rule.",
        ell="Frame: “My rule is: all the ___.”", tier2="Allow the child to sort real buttons first.",
        watch="Choosing by color. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
# odd one out and sorting by size are today's skill and what it builds on: matching and counting instead (QA)
w.w4(L, [w.color("car", "blue", ["red", "green"], 0), w.dots(2), w.same("teddy", ["ball", "car", "teddy"], when="last week"), w.fingers(4)])
