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
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the first lunch box is checked (the ball is crossed out: not a set); children check the second box and circle it. Then fix a wrong lunch box, find what is missing, make a button set (red, blue, yellow), then find the set that does not match.</p>
<h4>Watch for</h4><ul><li><b>Does not notice a missing item:</b> check item by item: “Sandwich? Apple? Drink?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Real lunch items or pictures on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (circle the lunch box that is a set). Leave the missing apple, the odd one out and the button sets (Extra Practice) until this is secure.</p>""",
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
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "cup", "n": 1}], "label": "Lunch set: apple and drink (add a sandwich card)"}], point="A set is things that go together. A lunch set has a sandwich, an apple and a drink because we eat them at lunch.", say="“They go together. Why? This is a set.”", student="“The sandwich, the apple and the drink are a set.”",
        ell="Point and name each item; children echo.", tier2="Unpack a real lunch box.", watch="Naming only one item. Response: “What else is in the box? A set has all the things.”"),
    _gd(intro="Look at 2 lunch boxes. Are the sets the same?", steps=["Point to the sandwich, then the other sandwich.", "Do the apple, then the drink.", "Say: “The sets are the same.”"],
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "cup", "n": 1}, {"kind": "apple", "n": 1}, {"kind": "cup", "n": 1}], "label": "2 lunch sets: apple and drink each"}], point="Compare 2 sets item by item: if each item has a match, the sets are the same.", say="“Does this set match my set? How do you know?”", student="“The sets are the same.”",
        ell="Frame: “Both have a ___.”", tier2="Put the 2 real boxes side by side.", watch="Looking at the boxes, not the items. Response: “The box is not the set. Look inside. Item by item.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look in this lunch box. Is it a set?", steps=["Name each thing.", "Ask: “Do we eat it?”", "Take out what does not belong."],
        tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1}, {"kind": "star", "n": 1}], "label": "Not lunch: ball and pencil (star)"}], point="A thing does not belong when it does not go with the others: we do not eat a ball or a pencil.", say="“Why is this not a set?”", student="“The ball is not in the set because we do not eat it.”",
        ell="Thumbs up or down for each item.", tier2="Hold up each item: “Eat it? Yes or no?”", watch="Saying yes because it is full. Response: “Full is not a set. Do we eat a pencil?”"),
    _gd(intro="Something is missing. What is it?", steps=["Check: sandwich? Yes.", "Check: drink? Yes.", "Check: apple? Missing.", "Put in the apple."],
        tools=[{"k": "objects", "items": [{"kind": "cup", "n": 1}], "label": "Lunch set: the apple is missing"}], point="Find the missing item: compare with the full set to see what is not there.", say="“What else do you need to make it a set? How do you know?”", student="“The apple is missing.”",
        ell="Teach “missing” with empty hands.", tier2="Show the full set next to it to compare.", watch="Pointing to the empty space only. Response: “What goes there? Look at the full set.”"),
    _gd(intro="Make a set: a red, a blue and a yellow button.", steps=["Find a red button.", "Find a blue button.", "Find a yellow button.", "Check: “Have we all got the same?”"],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}], "label": "Buttons (cubes): blue, green, red, yellow, red, blue"}], point="The same set has the same things: one red, one blue and one yellow button.", say="“Have you got your set? How do you know?”", student="“I have a red, a blue and a yellow button.”",
        ell="Say each color as children pick it up.", tier2="Give a card with the 3 colors to match onto.", watch="Taking 2 red buttons. Response: “Is there a blue one in your set? Check each color.”"),
    _gd(intro="Look at 3 button sets. One does not match.", steps=["Check each set: red, blue, yellow?", "Find the set without blue.", "Fix it."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Set: red, blue, yellow"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Set: red, red, yellow"}], point="Find the set that is different: check each color against the rule.", say="“Is this set correct?”", student="“This set is different. It has no blue.”",
        ell="Frame: “This set is different because ___.”", tier2="Use real buttons in 3 small trays.", watch="Choosing a correct set. Response: “Check each color. Red? Blue? Yellow? All there, so it matches.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at 2 lunch boxes. One is a set.", steps=["Look in each box.", "Find the car.", "Circle the box with sandwich, apple, drink."],
        tools=[{"k": "objects", "items": [{"kind": "car", "n": 1}, {"kind": "cup", "n": 1}], "label": "Box 1: sandwich, car, drink"}, {"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "cup", "n": 1}], "label": "Box 2: sandwich, apple, drink"}], point="★ The lunch set has only things we eat.", ell="Frame: “This is a set.”", tier2="Cover one box at a time.",
        tell="“Do we eat everything in it?”", watch="Circling the box with the car. Response: “Do we eat a car? Then it does not go in a lunch set.”"),
    _gd(intro="The apple is missing. Draw it.", steps=["Find the empty space.", "Draw an apple there."],
        tools=[{"k": "objects", "items": [{"kind": "cup", "n": 1}, {"kind": "apple", "n": 1}], "label": "Lunch set: add the apple"}], point="★ The set needs a sandwich, a drink and an apple. The apple is missing.", ell="Say: “apple”, then draw.", tier2="Give a real apple to look at.",
        tell="“Draw in the dashed circle.”", watch="Drawing a second sandwich. Response: “There is a sandwich already. What is missing? Apple.”"),
    _gd(intro="One of these is not lunch.", steps=["Name each one.", "Ask: “Do we eat it?”", "Circle the pencil."],
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "cup", "n": 1}, {"kind": "star", "n": 1}], "label": "Sandwich, apple, drink, pencil (star)"}], point="★★ The pencil does not belong, because we do not eat it.", ell="Frame: “The pencil does not belong.”", tier2="Use real items to hold.",
        tell="“Which one do we not eat?”", watch="Circling the drink. Response: “Do we have a drink at lunch? Then it belongs.”"),
    _gd(intro="My set is red, blue, yellow. Find the same set.", steps=["Look at my set.", "Check each color in the sets below.", "Circle the set that matches."],
        tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "My set: red, blue, yellow"}, {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "yellow"}], "label": "Set: red, yellow, yellow"}], point="★★★ A matching set has the same things: red, blue and yellow.", ell="Say the colors: red, blue, yellow.", tier2="Give real buttons to copy my set.",
        tell="“Check each color.”", watch="Circling the set with 2 yellows. Response: “Is there a blue one? Check each color.”",
        reveals="Compares sets item by item. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look in this lunch box. Is it a set?", steps=["Name each thing.", "Find the pencil.", "Say: “It is not a set. The pencil does not belong.”"],
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "star", "n": 1}], "label": "Sandwich, apple, pencil (star)"}], point="Identify a set and say why each thing belongs or does not belong.", reveals="Spots the pencil and says why. Note who needs the real box.",
        ell="Frame: “It is not a set because ___.”", tier2="Allow the child to unpack a real lunch box.",
        watch="Saying “yes, it is a set”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("balloon", "red", ["green", "blue"], 1), w.dots(2), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards, head_tools=None):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for i, (p, sup) in enumerate(zip(L[sec], lst)):
            g = str(p.get("guide", ""))
            if head_tools and sec in head_tools and "gtools" not in g:
                g = _gd(tools=head_tools[sec][i]) + g
            p["guide"] = g + _gd(support=sup)


_O = lambda items, lab: {"k": "objects", "items": items, "label": lab}
_it = lambda k, n=1, c=None: dict({"kind": k, "n": n}, **({"color": c} if c else {}))
_LUNCH = [_it("apple"), _it("cup")]
_B = lambda cols, lab: _O([_it("cube", 1, c) for c in cols], lab)
_add26(L, {
    "prereq": [
        _S(["Hold up a real sandwich (or a picture card).", "Children touch it and say: “I can see a sandwich.”"], ["Point to the picture.", "Say the word with the class."],
           "“I can see a sandwich.”", [_O([_it("apple"), _it("cup")], "Lunch things: apple, drink")]),
        _S(["Put a juice box, an apple and a mug on the table.", "Hold up a second juice box. Find the one the same."], ["Point to the drink in the yellow box.", "Point to each picture. Circle the one the same."],
           "“The same thing, the same shape.”", [_O([_it("apple"), _it("cup"), _it("cup", 1, "blue")], "Find the same: apple, drink, mug")]),
    ],
    "ido": [
        _S(["Unpack a real lunch box: sandwich, apple, drink.", "Put them back together: one set."], ["Point to each thing in the box.", "Draw a ring around all 3."],
           "“They go together. This is a set.”", [_O(_LUNCH, "Lunch set: apple and drink (add a sandwich card)")]),
        _S(["Put 2 real lunch boxes side by side.", "Take out the sandwiches and pair them. Then the apples, then the drinks."], ["Draw a line from each thing to the same thing in the other box.", "Every thing has a match."],
           "“Each thing has a match, so the sets are the same.”", [_O(_LUNCH + _LUNCH, "2 lunch sets: apple and drink each")]),
    ],
    "wedo": [
        _S(["Put a sandwich, a ball and a pencil in a lunch box.", "Ask for each one: “Do we eat it?”", "Take out the ball and the pencil."], ["Point to each thing.", "Cross out what we do not eat."],
           "“We do not eat a ball or a pencil. It is not a lunch set.”", [_O([_it("ball"), _it("star")], "Not lunch: ball and pencil (star)")]),
        _S(["Show a full lunch box, then one with the apple gone.", "Check each thing: sandwich, drink, apple?"], ["Point to the empty space.", "Say what goes there: the apple."],
           "“Sandwich, drink ... the apple is missing.”", [_O([_it("cup")], "Lunch set: the apple is missing")]),
        _S(["Put out a pile of real buttons.", "Find 1 red, 1 blue and 1 yellow.", "Lay them in a row: a set."], ["Point to a red, a blue and a yellow button.", "Ring the 3 you chose."],
           "“Red, blue, yellow: that is our set.”", [_B(["blue", "green", "red", "yellow", "red", "blue"], "Buttons (cubes): blue, green, red, yellow, red, blue")]),
        _S(["Make 3 button sets with real buttons.", "Check each set: red? blue? yellow?"], ["Point to each button in a set and say its color.", "Find the set with no blue."],
           "“This set has 2 red and no blue. It does not match.”", [_B(["red", "blue", "yellow"], "Set: red, blue, yellow"), _B(["red", "red", "yellow"], "Set: red, red, yellow")]),
    ],
    "youdo": [
        _S(["Pack 2 lunch boxes: one with a toy car, one with an apple.", "Ask: “Do we eat it?”"], ["Point to each thing in each box.", "Circle the box with only lunch things."],
           "“Sandwich, apple, drink: a lunch set.”", [_O([_it("car"), _it("cup")], "Box 1: sandwich, car, drink"), _O(_LUNCH, "Box 2: sandwich, apple, drink")]),
        _S(["Put a real apple in the empty space of a lunch box.", "Then draw it."], ["Point to the empty space.", "Draw a round apple there."],
           "“The set needs an apple.”", [_O([_it("cup"), _it("apple")], "Lunch set: add the apple")]),
        _S(["Put a sandwich, an apple, a drink and a pencil on a tray.", "Ask for each: “Do we eat it?”"], ["Point to each picture.", "Circle the one we do not eat."],
           "“We do not eat a pencil. It does not belong.”", [_O([_it("apple"), _it("cup"), _it("star")], "Sandwich, apple, drink, pencil (star)")]),
        _S(["Make my set with real buttons: red, blue, yellow.", "Lay each set under it and match color to color."], ["Draw a line from each of my buttons to the same color.", "Circle the set where all 3 match."],
           "“Red, blue, yellow: every color matches.”", [_B(["red", "blue", "yellow"], "My set: red, blue, yellow"), _B(["red", "yellow", "yellow"], "Set: red, yellow, yellow")]),
    ],
    "exit": [
        _S(["Put a sandwich, an apple and a pencil in a lunch box.", "Child takes out what does not belong and puts in a drink."], ["Point to each thing.", "Point to the one we do not eat."],
           "“The pencil does not belong. We do not eat it.”", [_O([_it("apple"), _it("star")], "Sandwich, apple, pencil (star)")]),
    ],
}, head_tools={"prereq": [
    [_O([_it("apple"), _it("cup")], "Lunch things: apple, drink")],
    [_O([_it("apple"), _it("cup"), _it("cup", 1, "blue")], "Find the same: apple, drink, mug")],
]})

L["warm4_guides"] = [
    _gd(intro="In this box we find the red balloon.", steps=["Look at the 3 balloons.", "Find the red one.", "Circle it."],
        point="Color is one way things are different: only 1 balloon is red.", ell="Frame: “This balloon is red.” Point to something red in the room.",
        tier2="Hold up a red crayon to match.", watch="Circling the blue balloon. Response: “Is it red like the crayon?”",
        tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "green"}, {"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}],
        support=_S(["Put a green, a red and a blue cube on the table.", "Hold a red crayon next to each one.", "Pick the one that matches."], ["Point to each balloon.", "Say its color. Circle the red one."],
                   "“Same color as the crayon: red.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "green"}, {"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}])),
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 2."],
        point="The last number we say tells how many: 2.", ell="Frame: “There are 2 dots.”", tier2="Put a counter on each dot.",
        watch="Saying 1, 2, 3. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 2}],
        support=_S(["Put a counter on each dot.", "Count: 1, 2."], ["Draw 2 dots.", "Check off each dot as you count."], "“The last number tells how many: 2.”",
                   [{"k": "dotcards", "n": 2}, {"k": "fingers", "n": 2}])),
    _gd(intro="In this box we find the match.", steps=["Look at the car in the box.", "Look at the 3 pictures.", "Circle the car."],
        point="A match is the same thing: car and car.", ell="Frame: “The car matches.”", tier2="Use 2 toy cars, a duck and a ball.",
        watch="Circling the ball. Response: “Is it the same as the car?”", tools=[{"k": "objects", "items": [{"kind": "car", "n": 2}, {"kind": "ball", "n": 1}]}],
        support=_S(["Hold up a toy car.", "Put a car, a duck and a ball on the table.", "Put the car next to its match."], ["Point to the car in the box.", "Point to each picture. Circle the car."],
                   "“Same thing: car and car.”", [{"k": "objects", "items": [{"kind": "car", "n": 2}, {"kind": "ball", "n": 1}]}])),
    _gd(intro="In this box we find the card that matches.", steps=["Look at the fish in the box.", "Look at each card.", "Circle the fish card."],
        point="Match same to same: fish and fish.", ell="Frame: “The fish card matches.”", tier2="Use picture cards: cat, frog, fish.",
        watch="Circling the frog. Response: “Is it a fish?”", tools=[{"k": "objects", "items": [{"kind": "fish", "n": 2}, {"kind": "teddy", "n": 1}]}],
        support=_S(["Lay cat, frog and fish cards.", "Hold up a fish card. Put it on the one the same."], ["Point to the fish in the box.", "Point to each card. Circle the fish."],
                   "“Same picture: fish and fish.”", [{"k": "objects", "items": [{"kind": "fish", "n": 2}, {"kind": "teddy", "n": 1}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Identify a set: picture counters of this set (built), venn (planned: "belongs to the lunch
# set" or not) and matchline (planned: pair each thing with the same thing in the other set).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
LUNCH = ["sandwich", "apple", "drink"]
V = lambda things: bt.VE(["lunch set"], things)
_sb(L, {
    "warm": [[o("warm", 0), bt.VE(["red"], ["green balloon", "red balloon", "blue balloon"])], [o("warm", 1), bt.DC(2), bt.CM(2, "counter", "line")],
             [o("warm", 2), bt.ML(1, 1, "car")], [o("warm", 3), bt.ML(1, 1, "fish")]],
    "prereq": [[o("prereq", 0), V(LUNCH)], [o("prereq", 1), bt.ML(1, 1, "drink")]],
    "ido": [[o("ido", 0), V(LUNCH)], [bt.ML(3, 3, "lunch thing"), o("ido", 1)]],
    "wedo": [[V(["sandwich", "ball", "pencil"]), o("wedo", 0)], [o("wedo", 1), bt.ML(3, 2, "lunch thing")],
             [o("wedo", 2), bt.VE(["red", "blue", "yellow"], ["red button", "blue button", "yellow button", "green button"])],
             [bt.ML(3, 3, "button"), o("wedo", 3, 0), o("wedo", 3, 1)]],
    "youdo": [[V(["sandwich", "car", "drink", "sandwich", "apple", "drink"]), o("youdo", 0, 0), o("youdo", 0, 1)], [o("youdo", 1), bt.ML(3, 2, "lunch thing")],
              [V(["sandwich", "apple", "drink", "pencil"]), o("youdo", 2)], [bt.ML(3, 3, "button"), o("youdo", 3, 0), o("youdo", 3, 1)]],
    "exit": [[V(["sandwich", "apple", "pencil"]), o("exit", 0)]],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (bt.CT(2), bt.DC(2)), (o("warm", 2), bt.ML(1, 1, "car")), (o("warm", 3), bt.ML(1, 1, "fish"))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (o("prereq", 1), bt.ML(1, 1, "drink"))],
    "ido": [(o("ido", 0), V(LUNCH)), (bt.ML(3, 3, "lunch thing"), o("ido", 1))],
    "wedo": [(o("wedo", 0), V(["sandwich", "ball", "pencil"])), (o("wedo", 1), bt.ML(3, 2, "lunch thing")), (o("wedo", 2), o("wedo", 2)), (o("wedo", 3, 0), bt.ML(3, 3, "button"))],
    "youdo": [(o("youdo", 0, 0), V(["sandwich", "car", "drink"])), (o("youdo", 1), o("youdo", 1)), (o("youdo", 2), V(["sandwich", "apple", "drink", "pencil"])), (o("youdo", 3, 0), bt.ML(3, 3, "button"))],
    "exit": [(o("exit", 0), V(["sandwich", "apple", "pencil"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the red balloon.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the red balloon (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'green'}, {'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'dice', 'n': 1, 'value': 2}),
        dict(mode='point', prompt='Point to the match.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the car (left)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 2}, {'kind': 'ball', 'n': 1}]}),
        dict(mode='point', prompt='Point to the card that matches.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the fish card (right)', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 2}, {'kind': 'teddy', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='say', prompt='Tell me your answer.', frame='I can see a ___.', correct_when='Says it (or points while the adult says it): “I can see a sandwich.”', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'cup', 'n': 1}], 'label': 'Lunch things: apple, drink'}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the drink (middle)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'cup', 'n': 1}, {'kind': 'cup', 'n': 1, 'color': 'blue'}], 'label': 'Find the same: apple, drink, mug'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to a sandwich, an apple and a drink: a lunch set', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'cup', 'n': 1}], 'label': 'Lunch set: apple and drink (add a sandwich card)'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this set the same as my set?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): yes. Both have a sandwich, an apple and a drink.', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'lunch thing', 'kind_b': 'lunch thing'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a lunch set?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no. We do not eat a ball or a pencil.', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1}, {'kind': 'star', 'n': 1}], 'label': 'Not lunch: ball and pencil (star)'}),
        dict(mode='say', prompt='What is missing from the set?', frame='It is ___.', correct_when='Says it (or points while the adult says it): the apple', tool={'k': 'objects', 'items': [{'kind': 'cup', 'n': 1}], 'label': 'Lunch set: the apple is missing'}),
        dict(mode='point', prompt='Point to a set: a red, a blue and a yellow button.', correct_when='Points to any red, blue and yellow button', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}], 'label': 'Buttons (cubes): blue, green, red, yellow, red, blue'}),
        dict(mode='point', prompt='Point to the set that does not match.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the last set (it has 2 red buttons, no blue)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'button', 'kind_b': 'button'}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the lunch box that is a set.', answer=2, at=2, correct_when='Points to the second lunch box (sandwich, apple, drink)', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 1}, {'kind': 'cup', 'n': 1}], 'label': 'Box 1: sandwich, car, drink'}),
        dict(mode='build', prompt='Use real objects to show the missing apple.', correct_when='Builds it: an apple drawn in the empty space', tool={'k': 'objects', 'items': [{'kind': 'cup', 'n': 1}, {'kind': 'apple', 'n': 1}], 'label': 'Lunch set: add the apple'}),
        dict(mode='point', prompt='Point to the one that does not belong.', correct_when='Points to the pencil', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'cup', 'n': 1}, {'kind': 'star', 'n': 1}], 'label': 'Sandwich, apple, drink, pencil (star)'}),
        dict(mode='point', prompt='Point to the set that matches mine.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the set with red, blue and yellow (right)', tool={'k': 'matchline', 'a': 3, 'b': 3, 'kind_a': 'button', 'kind_b': 'button'}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a set?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): no. The pencil does not belong. Take it out and put in a drink.', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'star', 'n': 1}], 'label': 'Sandwich, apple, pencil (star)'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402


def _crossed(items, cross, W=270, H=170, s=62):
    """a lunch box (the def's own lunchbox) with item number cross already crossed out in red: it does not belong."""
    t = lunchbox(items, W=W, H=H, s=s)
    gap = (W - 40 - len(items) * s) / max(len(items) - 1, 1)
    cx, cy, r = 20 + s / 2 + cross * (s + gap), H * 0.58 - s / 2, s * 0.5
    x = (f'<line x1="{cx-r}" y1="{cy-r}" x2="{cx+r}" y2="{cy+r}" stroke="#d33" stroke-width="7" stroke-linecap="round"/>'
         f'<line x1="{cx+r}" y1="{cy-r}" x2="{cx-r}" y2="{cy+r}" stroke="#d33" stroke-width="7" stroke-linecap="round"/>')
    return t[:t.rfind("</svg>")] + x + "</svg>"


# decision 7: a partly worked We Do 1 (the I Do 1 type, find the lunch set): box 1 is checked (the ball is crossed out); children check box 2 and circle it
add_problem(L, "wedo", dict(prompt="Circle the lunch box that is a set.",
                            svg=side(_crossed(["sandwich", "ball", "juice"], 1, W=330, H=200, s=76), lunchbox(LB, W=330, H=200, s=76), gap=50),
                            a="the second lunch box (sandwich, apple, drink)",
                            notes="Partly worked: the first box is checked. The ball is crossed out: we do not eat a ball, so it is not a set. Children check the second box and circle it."),
            dict(intro="In this problem we finish the last step.", point="The first box is checked: the ball does not belong, so it is not a lunch set. In the second box we eat every thing: it is a set.",
                 steps=["Look at the first box: the ball is crossed out. Not a set.", "Check the second box: sandwich? apple? drink? We eat them all.", "Children circle the second box."],
                 say="“The first box has a ball. We do not eat a ball. Now check the second box. Is it a set?”", student="“The sandwich, the apple and the drink are a set.”",
                 ell="Thumbs up or down for each thing in the second box.", tier2="Pack 2 real lunch boxes, one with a ball.",
                 watch="Circling the first box. Response: “Look: the ball is crossed out. Do we eat a ball?”",
                 stuck="Reteach the prerequisite: name the lunch things. Hold up a real sandwich, apple and drink: “Do we eat it?”",
                 tools=[_O([_it("ball"), _it("cup")], "Box 1: sandwich, ball, drink"), _O(_LUNCH, "Box 2: sandwich, apple, drink")]),
            _S(["Pack 2 lunch boxes: one with a ball, one with an apple.", "Take out the ball: “We do not eat it.”", "Check the other box: we eat every thing."],
               ["Point to the crossed-out ball.", "Point to each thing in the second box. Circle it."], "“We eat every thing in it. It is a set.”",
               [_O([_it("ball"), _it("cup")], "Box 1: sandwich, ball, drink"), _O(_LUNCH, "Box 2: sandwich, apple, drink")]),
            best=[V(["sandwich", "ball", "drink", "sandwich", "apple", "drink"]), _O(_LUNCH, "Box 2: sandwich, apple, drink")],
            tools=(_O(_LUNCH, "Box 2: sandwich, apple, drink"), V(["sandwich", "ball", "drink"])),
            nopencil=dict(mode='point', prompt='Point to the lunch box that is a set.', choices=['left', 'right'], answer='right', at='right',
                          correct_when='Points to the second lunch box (sandwich, apple, drink)', tool=_O(_LUNCH, "Box 2: sandwich, apple, drink")),
            at=0)


def _setbox(left, right, odd, at):
    """a You Do ★ "Circle the lunch box that is a set." with its note, support card, best tools and No writing way; odd = the thing we do not eat."""
    good = "left" if left == LB else "right"
    bad_items = right if good == "left" else left
    lab_bad = "Box: " + ", ".join("drink" if k == "juice" else k for k in bad_items)
    add_problem(L, "youdo", dict(stars=1, prompt="Circle the lunch box that is a set.",
                                 svg=side(lunchbox(left, W=270, H=170, s=72), lunchbox(right, W=270, H=170, s=72), gap=40),
                                 a=f"the {'first' if good == 'left' else 'second'} lunch box (sandwich, apple, drink)"),
                dict(intro="Look at 2 lunch boxes. One is a set.", steps=["Look in each box.", f"Find the {odd}.", "Circle the box with sandwich, apple, drink."],
                     point="★ The lunch set has only things we eat.", ell="Frame: “This is a set.”", tier2="Cover one box at a time.",
                     tell="“Do we eat everything in it?”", watch=f"Circling the box with the {odd}. Response: “Do we eat a {odd}? Then it does not go in a lunch set.”",
                     stuck="Reteach the prerequisite: name the lunch things. Hold up a real sandwich, apple and drink: “Do we eat it?”",
                     tools=[_O([_it(odd), _it("cup")], lab_bad), _O(_LUNCH, "Lunch set: sandwich, apple, drink")]),
                _S([f"Pack 2 lunch boxes: one with a toy {odd}, one with an apple.", "Ask: “Do we eat it?”"], ["Point to each thing in each box.", "Circle the box with only lunch things."],
                   "“Sandwich, apple, drink: a lunch set.”", [_O([_it(odd), _it("cup")], lab_bad), _O(_LUNCH, "Lunch set: sandwich, apple, drink")]),
                best=[V(["sandwich", "apple", "drink", odd]), _O(_LUNCH, "Lunch set: sandwich, apple, drink")],
                tools=(_O(_LUNCH, "Lunch set: sandwich, apple, drink"), V(["sandwich", "apple", "drink", odd])),
                nopencil=dict(mode='point', prompt='Point to the lunch box that is a set.', choices=['left', 'right'], answer=good, at=good,
                              correct_when=f"Points to the {'first' if good == 'left' else 'second'} lunch box (sandwich, apple, drink)",
                              tool=_O(_LUNCH, "Lunch set: sandwich, apple, drink")),
                at=at)


# decision 7: 3 ★ problems of one type in a row (circle the lunch box that is a set): 3 new ones (a pencil, a duck, a teddy), then the car box
# (★, taller on the sheet: it goes to Extra Practice)
_setbox(LB, ["sandwich", "pencil", "juice"], "pencil", 0)
_setbox(["duck", "apple", "juice"], LB, "duck", 1)
_setbox(LB, ["sandwich", "teddy", "juice"], "teddy", 2)
set_stars(L["youdo"][4], 2)          # "Draw the missing apple" follows as ★★
_N = "Reteach the prerequisite: name the lunch things. Hold up a real sandwich, apple and drink: “Do we eat it?”"
_M = "Reteach the prerequisite: same and not the same. Hold up 2 cups, then a cup and a ball: “Same?”"
fill_teacher(L, {
    "prereq": [(None, None), (None, "Reteach the prerequisite: match the same thing. Hold 2 real cups and an apple: “Find one the same.”")],
    "ido": [(None, _N), (None, _M)],
    "wedo": [(None, None), (None, _N), (None, "Reteach the prerequisite: what is missing. Show a full lunch box, then take the apple out: “What is gone?”"),
             (None, "Reteach the prerequisite: name the colors red, blue and yellow. Hold up a cube of each color."),
             (None, _M)],
    "youdo": [(None, None), (None, None), (None, None), (None, _N),
              (None, "Reteach the prerequisite: what is missing. Show a full lunch box, then take the apple out: “What is gone?”"),
              (None, _N), (None, _M)],
    "exit": [("“Is it a set? Say why.”", _N)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle the lunch box that is a set" problems
