"""PK4 · Identify a set (Block 1, W01).
Sources: WRM Reception Autumn Block 1 Step 3: the teaching slides (a lunch box with a sandwich, an apple and a drink:
"This is a set."; does one set match another; a set with a football and a pencil is not a lunch set; pack a lunch box so
everyone has the same set), the step page (key questions, sentence stems, adult-led activities: sets in story pictures,
find a red, blue and yellow button, pack lunch boxes, sets with missing objects, an incorrect lunch box) and its Guide D
teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (find_side, one, choose, frame, side, stack, card, row, target, lunchbox, drawbox, _w, V, RED, BLU, YEL, GRN)

LB = ["sandwich", "apple", "juice"]


def btnset(cols, s=64):
    return frame(row([("btn_round4", c) for c in cols], s=s, gap=16), pad=10)


L = dict(
    id="PK_Identify_a_set", warm_h=30, check_h=46,
    tools=["counters", "timer"],
    grade="PK4",
    title="Identify a set",
    ican="I can find a set.",
    ccss="K.MD.B.3 (readiness)",
    wrm="WRM Reception · Autumn Block 1 · Step 3",
    warm_domains=["Matching", "Matching"],
    warm=[
        dict(low=dict(q=f'Circle the match.{V(stack(target("car", 80), choose(["car", "duck", "ball"], s=66, write=False), gap=16))}', a="the car (left)", slide="Circle the match."),
             high=dict(q=f'Circle the match.{V(stack(target("car", 80), choose(["car", "duck", "ball"], s=66, write=False), gap=16))}', a="the car (left)", slide="Circle the match.")),
        dict(low=dict(q=f'Circle the card that matches.{V(stack(target("fish", 80), side(*[card(one(k, 56), size=78) for k in ("cat", "frog", "fish")], gap=16), gap=16))}', a="the fish card (right)", slide="Circle the card that matches."),
             high=dict(q=f'Circle the card that matches.{V(stack(target("fish", 80), side(*[card(one(k, 56), size=78) for k in ("cat", "frog", "fish")], gap=16), gap=16))}', a="the fish card (right)", slide="Circle the card that matches.")),
    ],
    prereq=[
        dict(q=f'What is this? Say: “I can see a ___.”{V(one("sandwich", 150))}', a="“I can see a sandwich.”", slide="What is this? Say: “I can see a ___.”"),
        dict(q=f'Circle the one that is the same.{V(find_side("juice", ["apple", "juice", "mug"]))}', a="the drink (middle)", slide="Circle the one that is the same."),
    ],
    intro=dict(
        vocab=[("set", "things that go together"), ("same", "alike, looks the same"), ("missing", "not there")],
        svg=lunchbox(LB, W=330, H=190, s=74),
        rule="A set is a group of things that go together.",
        stem="The ___ and the ___ are a set.",
    ),
    ido=[
        dict(prompt="This lunch box is a set.", svg=lunchbox(LB, W=380, H=220, s=86),
             a="a sandwich, an apple and a drink: a lunch set",
             notes="Show a real lunch box. Take out each item and name it: 'a sandwich, an apple, a drink.' SAY: 'They go together. This is a set.' "
                   "Put them back. All say: 'The sandwich, the apple and the drink are a set.'"),
        dict(prompt="Is this set the same as my set?", svg=side(lunchbox(LB, W=300, H=180, s=66), lunchbox(LB, W=300, H=180, s=66), gap=40),
             a="yes. Both have a sandwich, an apple and a drink.",
             notes="Point to each item in the first box, then the same item in the second box. SAY: 'Sandwich, sandwich. Apple, apple. Drink, drink.' "
                   "SAY: 'The sets are the same.'"),
    ],
    wedo=[
        dict(prompt="Is this a lunch set?", svg=lunchbox(["sandwich", "ball", "pencil"], W=380, H=220, s=86),
             a="no. We do not eat a ball or a pencil.",
             notes="ASK: 'Is this a lunch set?' Children show thumbs up or down. ASK: 'What does not belong?' (the ball, the pencil). "
                   "A child swaps them for an apple and a drink. SAY: 'Now it is a set.'"),
        dict(prompt="What is missing from the set?", svg=lunchbox(["sandwich", "juice"], W=380, H=220, s=86, blank=1),
             a="the apple",
             notes="ASK: 'Sandwich? Yes. Drink? Yes. What is missing?' A child puts in an apple. All say: 'The sandwich, the apple and the drink are a set.'"),
        dict(prompt="Find a set: a red, a blue and a yellow button.", svg=frame(row([("btn_round4", c) for c in (BLU, GRN, RED, YEL, RED, BLU)], s=80, gap=22), pad=12),
             a="any red, blue and yellow button",
             notes="Put buttons on a tray. Each child finds a red, a blue and a yellow button. ASK: 'Have you got your set? How do you know?' "
                   "Children hold up their sets: 'Have we all got the same?'"),
        dict(prompt="Which set does not match?", svg=side(btnset([RED, BLU, YEL], 56), btnset([RED, BLU, YEL], 56), btnset([RED, RED, YEL], 56), gap=24),
             a="the last set (it has 2 red buttons, no blue)",
             notes="ASK: 'Which set is different?' A child points to the last set. ASK: 'What is wrong?' (no blue button). A child fixes it."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the lunch box that is a set.", svg=_w(side(lunchbox(["sandwich", "car", "juice"], W=270, H=170, s=62), lunchbox(LB, W=270, H=170, s=62), gap=40)),
             a="the second lunch box (sandwich, apple, drink)"),
        dict(stars=1, prompt="Draw the missing apple.", svg=_w(lunchbox(["sandwich", "juice"], W=340, H=200, s=76, blank=1)),
             a="an apple drawn in the empty space"),
        dict(stars=2, prompt="Circle the one that does not belong.", svg=_w(choose(["sandwich", "apple", "juice", "pencil"], s=80)),
             a="the pencil"),
        dict(stars=3, prompt="Circle the set that matches mine.", svg=_w(stack(frame(row([("btn_round4", c) for c in (RED, BLU, YEL)], s=60, gap=14), pad=10, fill="#fff7d6", stroke="#c9a400"),
                                                                              side(btnset([RED, YEL, YEL], 52), btnset([RED, BLU, YEL], 52), gap=40), gap=26)),
             a="the set with red, blue and yellow (right)"),
    ],
    exit=[
        dict(wide=True, prompt="Is it a set? Say why.", svg=lunchbox(["sandwich", "apple", "pencil"], W=380, H=220, s=86), work="",
             a="no. The pencil does not belong. Take it out and put in a drink."),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Matching", when="last week"), dict(L["warm"][1]["high"], strand="Matching", when="last week")]
L["student_intro"] = "In this lesson we will find sets of things that go together."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 3 · Identify a set"
L["guide_url"] = "https://drive.google.com/file/d/1nB4FK4Uq3CzqA-5TsYKukYZWfawzstd-/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A set is a group of things that go together. Children find a set, spot what does not belong, and say: “The ___ and the ___ are a set.”</p>
<div class="dnm"><b>Do not miss:</b> make deliberate mistakes (a pencil in the lunch box) for children to correct.</div>
<h4>Key model</h4><p>A lunch box with a sandwich, an apple and a drink.</p>
<h4>Avoid</h4><p>Counting the items. Sorting a big mix into groups (next lesson).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: match objects, match a picture card. Read each prompt aloud. Children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a sandwich.</li><li>Find one the same: a drink.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot name the lunch items, name real snack items together first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>set</b> = things that go together</li><li><b>same</b> = alike</li><li><b>missing</b> = not there</li></ul>
<h4>Teacher words</h4><ul><li>“How do you know this is a set?”</li><li>“Why is this not a set?”</li><li>“What else do you need to make it a set?”</li></ul>
<h4>Routine</h4><p>Name each thing, ask “Does it belong?”, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Unpack a real lunch box and name each item.</li><li>“They go together. This is a set.”</li><li>Compare two lunch boxes item by item.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks any group is a set:</b> “Do they go together? Do we eat a pencil?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Fix a wrong lunch box, find what is missing, make a button set (red, blue, yellow), then find the set that does not match.</p>
<h4>Watch for</h4><ul><li><b>Does not notice a missing item:</b> check item by item: “Sandwich? Apple? Drink?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Real lunch items or pictures on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: find the lunch set, spot what does not belong. Leave the ★★★ button sets until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Show the lunch box with a pencil. “Is it a set?” Child says no and takes out the pencil.</li><li>If time: “Point to a set. Say: These are a set because ___.”</li></ul>
<h4>Show call</h4><p>Show a cup, a spoon and a toy car. “Is this a set for breakfast? What do we change?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ and the ___ are a set.” “The ___ is not in the set because ___.”</p><h4>Support</h4><p>A real lunch box and items to check item by item.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 3 slides and adult-led ideas (sets in story pictures, button sets, lunch boxes, missing objects). Materials: lunch boxes, a sandwich, an apple and a drink (real or pictures), red, blue and yellow buttons, a tray.</p>""",
}
L["warm_guide"] = _gd(intro="We start with matching from last week.", point="Warm-up is review: match objects and pictures.",
                      ell="Say “match”, children repeat, then point.", tier2="Give a real toy car to hold next to each picture.",
                      watch="Circling a different toy. Response: “Is it the same? Look again.”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look. What is this?", steps=["Look at the picture.", "Say: “I can see a sandwich.”"],
        point="Name the lunch things first, so we can say which go together.", say="“What is this? How do you know?”", ell="Frame: “I can see a ___.”", tier2="Show a real sandwich or a toy one.",
        watch="Calling it “bread”. Response: “Yes, bread. It is a sandwich.”", stuck="Gate: name real snack items together first."),
    _gd(intro="Here is a drink. Find one the same.", steps=["Look at the drink in the yellow box.", "Circle the one that is the same."],
        point="Match same to same: the same thing, the same shape.", say="“Find one the same as mine. How do you know it is the same?”", ell="Frame: “The drink matches the drink.”",
        tier2="Use a real juice box.", watch="Touching the mug (also a drink). Response: “Both are drinks, but are they the same thing? Look again.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find sets of things that go together.", point="A set is a group of things that go together.",
                       ell="Pre-teach 3 words: set (hug the items together), same (point to both), missing (open empty hands).",
                       student="“The ___ and the ___ are a set.” Rehearse: choral, partner, on your own.",
                       tier2="Use a real lunch box. Children take each item out and put it back.",
                       watch="Calling any pile a set. Response: “Do they go together?”")
for p, g in zip(L["ido"], [
    _gd(intro="Look in the lunch box.", steps=["Name each thing: sandwich, apple, drink.", "Say: “They go together.”", "Say: “This is a set.”"],
        tools=[{"k": "objects"}], point="A set is things that go together. A lunch set has a sandwich, an apple and a drink because we eat them at lunch.", say="“They go together. Why? This is a set.”", student="“The sandwich, the apple and the drink are a set.”",
        ell="Point and name each item; children echo.", tier2="Unpack a real lunch box.", watch="Naming only one item. Response: “What else is in the box? A set has all the things.”"),
    _gd(intro="Look at 2 lunch boxes. Are the sets the same?", steps=["Point to the sandwich, then the other sandwich.", "Do the apple, then the drink.", "Say: “The sets are the same.”"],
        tools=[{"k": "objects"}], point="Compare 2 sets item by item: if each item has a match, the sets are the same.", say="“Does this set match my set? How do you know?”", student="“The sets are the same.”",
        ell="Frame: “Both have a ___.”", tier2="Put the 2 real boxes side by side.", watch="Looking at the boxes, not the items. Response: “The box is not the set. Look inside. Item by item.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look in this lunch box. Is it a set?", steps=["Name each thing.", "Ask: “Do we eat it?”", "Take out what does not belong."],
        tools=[{"k": "objects"}], point="A thing does not belong when it does not go with the others: we do not eat a ball or a pencil.", say="“Why is this not a set?”", student="“The ball is not in the set because we do not eat it.”",
        ell="Thumbs up or down for each item.", tier2="Hold up each item: “Eat it? Yes or no?”", watch="Saying yes because it is full. Response: “Full is not a set. Do we eat a pencil?”"),
    _gd(intro="Something is missing. What is it?", steps=["Check: sandwich? Yes.", "Check: drink? Yes.", "Check: apple? Missing.", "Put in the apple."],
        tools=[{"k": "objects"}], point="Find the missing item: compare with the full set to see what is not there.", say="“What else do you need to make it a set? How do you know?”", student="“The apple is missing.”",
        ell="Teach “missing” with empty hands.", tier2="Show the full set next to it to compare.", watch="Pointing to the empty space only. Response: “What goes there? Look at the full set.”"),
    _gd(intro="Make a set: a red, a blue and a yellow button.", steps=["Find a red button.", "Find a blue button.", "Find a yellow button.", "Check: “Have we all got the same?”"],
        tools=[{"k": "counters", "n": 3}], point="The same set has the same things: one red, one blue and one yellow button.", say="“Have you got your set? How do you know?”", student="“I have a red, a blue and a yellow button.”",
        ell="Say each color as children pick it up.", tier2="Give a card with the 3 colors to match onto.", watch="Taking 2 red buttons. Response: “Is there a blue one in your set? Check each color.”"),
    _gd(intro="Look at 3 button sets. One does not match.", steps=["Check each set: red, blue, yellow?", "Find the set without blue.", "Fix it."],
        tools=[{"k": "objects"}], point="Find the set that is different: check each color against the rule.", say="“Is this set correct?”", student="“This set is different. It has no blue.”",
        ell="Frame: “This set is different because ___.”", tier2="Use real buttons in 3 small trays.", watch="Choosing a correct set. Response: “Check each color. Red? Blue? Yellow? All there, so it matches.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at 2 lunch boxes. One is a set.", steps=["Look in each box.", "Find the car.", "Circle the box with sandwich, apple, drink."],
        tools=[{"k": "objects"}], point="★ The lunch set has only things we eat.", ell="Frame: “This is a set.”", tier2="Cover one box at a time.",
        tell="“Do we eat everything in it?”", watch="Circling the box with the car. Response: “Do we eat a car? Then it does not go in a lunch set.”"),
    _gd(intro="The apple is missing. Draw it.", steps=["Find the empty space.", "Draw an apple there."],
        tools=[{"k": "objects"}], point="★ The set needs a sandwich, a drink and an apple. The apple is missing.", ell="Say: “apple”, then draw.", tier2="Give a real apple to look at.",
        tell="“Draw in the dashed circle.”", watch="Drawing a second sandwich. Response: “There is a sandwich already. What is missing? Apple.”"),
    _gd(intro="One of these is not lunch.", steps=["Name each one.", "Ask: “Do we eat it?”", "Circle the pencil."],
        tools=[{"k": "objects"}], point="★★ The pencil does not belong, because we do not eat it.", ell="Frame: “The pencil does not belong.”", tier2="Use real items to hold.",
        tell="“Which one do we not eat?”", watch="Circling the drink. Response: “Do we have a drink at lunch? Then it belongs.”"),
    _gd(intro="My set is red, blue, yellow. Find the same set.", steps=["Look at my set.", "Check each color in the sets below.", "Circle the set that matches."],
        tools=[{"k": "objects"}], point="★★★ A matching set has the same things: red, blue and yellow.", ell="Say the colors: red, blue, yellow.", tier2="Give real buttons to copy my set.",
        tell="“Check each color.”", watch="Circling the set with 2 yellows. Response: “Is there a blue one? Check each color.”",
        reveals="Compares sets item by item. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look in this lunch box. Is it a set?", steps=["Name each thing.", "Find the pencil.", "Say: “It is not a set. The pencil does not belong.”"],
        tools=[{"k": "objects"}], point="Identify a set and say why each thing belongs or does not belong.", reveals="Spots the pencil and says why. Note who needs the real box.",
        ell="Frame: “It is not a set because ___.”", tier2="Allow the child to unpack a real lunch box.",
        watch="Saying “yes, it is a set”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("balloon", "red", ["green", "blue"], 1), w.dots(2), _E[0], _E[1]])
