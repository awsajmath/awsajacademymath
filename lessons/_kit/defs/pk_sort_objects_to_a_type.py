"""PK4 · Sort objects to a type (Block 1, W01).
Sources: WRM Reception Autumn Block 1 Step 4: the teaching slides (a mix of leaves, acorns, sticks, pine cones and stones:
"How can you sort the objects?", "These are leaves. These are not leaves.", "These are brown. These are not brown.",
"These are smooth."; go outside, collect natural objects and sort them), the step page (key questions, sentence stems,
adult-led activities: The Button Box, mixed-up farm and wild animals, loose parts, two sets such as leaves and not leaves)
and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, hoop, mixed, lunchbox, find_side, _w, V, RED, BLU, YEL, GRN, BRN)

NAT = ["leaf", "acorn", "stone", "leaf", "stick", "acorn", "leaf", "stone"]


def two_hoops(a, b, la=None, lb=None, s=56, w=250, h=150):
    return side(hoop(a, w=w, h=h, s=s, label=la), hoop(b, w=w, h=h, s=s, label=lb), gap=36)


L = dict(
    id="PK_Sort_objects_to_a_type", warm_h=30, check_h=46,
    tools=["counters", "objects"],
    grade="PK4",
    title="Sort objects to a type",
    ican="I can sort objects.",
    ccss="K.MD.B.3",
    wrm="WRM Reception · Autumn Block 1 · Step 4",
    warm_domains=["Sets", "Matching"],
    warm=[
        dict(low=dict(q=f'Circle the one that does not belong.{V(choose(["sandwich", "apple", "ball"], s=72, write=False))}', a="the ball", slide="Circle the one that does not belong."),
             high=dict(q=f'Circle the one that does not belong.{V(choose(["sandwich", "apple", "ball"], s=72, write=False))}', a="the ball", slide="Circle the one that does not belong.")),
        dict(low=dict(q=f'Circle the match.{V(find_side("frog", ["cat", "frog"], s=66, ts=76))}', a="the frog", slide="Circle the match."),
             high=dict(q=f'Circle the match.{V(find_side("frog", ["cat", "frog"], s=66, ts=76))}', a="the frog", slide="Circle the match.")),
    ],
    prereq=[
        dict(q=f'Compare the leaf and the stone. Show same or different.{V(side(one("leaf", 100), one("stone", 100), gap=60))}', a="different", slide="Compare the leaf and the stone. Show same or different."),
        dict(q=f'Find the color of each leaf.{V(side(one("leaf", 110, GRN), one("leaf", 110, "#d9412b"), gap=60))}', a="green; red", slide="Find the color of each leaf."),
    ],
    intro=dict(
        vocab=[("sort", "put things that are the same together"), ("group", "things that are together"), ("not", "it is not this")],
        svg=two_hoops(["leaf", "leaf", ("leaf", "#d9412b")], ["acorn", "stone", "stick"], la="leaf", s=50, w=220, h=130),
        rule="We sort things that are the same into a group.",
        stem="These are ___. These are not ___.",
    ),
    ido=[
        dict(prompt="Find a way to sort these.", svg=mixed(NAT, w=520, h=260, s=72, seed=4),
             a="leaves and not leaves (or any one rule)",
             notes="Tip out natural objects. SAY: 'Let's sort. I will find all the leaves.' Put each leaf in one hoop. Put the rest in the other hoop. "
                   "Point: 'These are leaves. These are not leaves.'"),
        dict(prompt="These are leaves. These are not leaves.", svg=two_hoops(["leaf", "leaf", "leaf"], ["acorn", "stone", "stick", "acorn", "stone"], la="leaf"),
             a="3 leaves in one hoop; the rest in the other",
             notes="Point to each hoop. All say: 'These are leaves. These are not leaves.' SAY: 'Now I sort them another way: brown and not brown.'"),
    ],
    wedo=[
        dict(prompt="Sort: brown and not brown.", svg=mixed([("leaf", BRN), "acorn", "stick", ("leaf", GRN), "stone", ("leaf", "#d9412b")], w=520, h=240, s=76, seed=7),
             a="brown: brown leaf, acorn, stick. Not brown: green leaf, stone, red leaf.",
             notes="A child picks up one object: 'Is it brown?' Put it in the brown hoop or the not brown hoop. All say: 'These are brown. These are not brown.'"),
        dict(prompt="Sort: red and not red.", svg=mixed([("btn_round4", RED), ("btn_round2", BLU), ("btn_round4", RED), ("btn_round2", YEL), ("btn_round4", GRN), ("btn_round2", RED)], w=500, h=230, s=76, seed=2),
             a="red: 3 buttons. Not red: blue, yellow, green.",
             notes="ASK: 'How can you sort the buttons?' Model red and not red. Children take turns. All say: 'These are red. These are not red.'"),
        dict(prompt="Tidy up: animals in one box, cars in the other.", svg=mixed(["cow", "car", "sheep", "car", "cat", "car"], w=500, h=230, s=80, seed=9),
             a="animals: cow, sheep, cat. Cars: 3 cars.",
             notes="Muddle toy animals and cars. ASK: 'Help me sort. Where does this go?' Children put each toy in the right box. SAY: 'These are animals. These are not animals.'"),
        dict(prompt="Sort another way.", svg=mixed(["leaf", "stone", "stone", ("leaf", BRN), "stone", "acorn"], w=500, h=230, s=76, seed=11),
             a="for example stones and not stones; smooth and not smooth",
             notes="ASK: 'How else can we sort?' Take children's ideas: stones and not stones, smooth and not smooth. SAY: 'We can sort the same things in a new way.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle all the acorns.", svg=_w(mixed(["acorn", "stone", ("leaf", BRN), "acorn", "stick", "acorn"], w=400, h=230, s=86, seed=3)),
             a="the 3 acorns"),
        dict(stars=1, prompt="Circle all the star buttons.", svg=_w(mixed([("btn_star4", BLU), ("btn_round4", BLU), ("btn_star2", BLU), ("btn_heart4", BLU), ("btn_star4", BLU)], w=400, h=220, s=86, seed=6)),
             a="the 3 star buttons"),
        dict(stars=2, prompt="Match each one to its hoop. Draw a line.", svg=_w(stack(row(["stone", "leaf", "stone"], s=86, gap=70), two_hoops([], [], la="leaf", lb="stone", w=190, h=100), gap=50)),
             a="leaves to the leaf hoop, stones to the stone hoop"),
        dict(stars=3, prompt="Draw 1 more that belongs.", svg=_w(hoop(["apple", "pear", "banana"], w=380, h=210, s=74)),
             a="any fruit drawn in the hoop"),
    ],
    exit=[
        dict(wide=True, prompt="Sort. Say: “These are ___. These are not ___.”", svg=mixed(["car", "duck", "car", "ball", "car", "teddy"], w=480, h=240, s=92, seed=5), work="",
             a="cars and not cars (or any one clear rule)"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Sets", when="last week"), dict(L["warm"][1]["high"], strand="Matching", when="last week")]
L["student_intro"] = "In this lesson we will sort objects into groups."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 4 · Sort objects to a type"
L["guide_url"] = "https://drive.google.com/file/d/1TBiEh2YEhv4ujrmXadnGfja7q7KjthLI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We sort things that are the same into a group. Children sort by one rule and say: “These are ___. These are not ___.”</p>
<div class="dnm"><b>Do not miss:</b> sort by one thing at a time (leaves and not leaves), and not only by color.</div>
<h4>Key model</h4><p>Two hoops on the floor: one for “leaves”, one for “not leaves”.</p>
<h4>Avoid</h4><p>Counting the groups. Sorting by two rules at once.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: find what does not belong in a lunch set, match objects. Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Same or different: a leaf and a stone.</li><li>Name a color: green, red.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say same or different, compare two objects and name one thing that is the same.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put things that are the same together</li><li><b>group</b> = things that are together</li><li><b>not</b> = it is not this</li></ul>
<h4>Teacher words</h4><ul><li>“How can you sort the objects?”</li><li>“How do you know they are the same?”</li><li>“How could you sort them a different way?”</li></ul>
<h4>Routine</h4><p>Pick one, ask “Is it a ___?”, put it in a hoop, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Tip out a mix of natural objects.</li><li>Find all the leaves: one hoop. The rest: the other hoop.</li><li>Say: “These are leaves. These are not leaves.”</li></ol>
<h4>Watch for</h4><ul><li><b>Makes a group of “things I like”:</b> “What is the same about all of them?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Sort brown and not brown, red buttons and not red, tidy up animals and cars, then sort another way.</p>
<h4>Watch for</h4><ul><li><b>Only ever sorts by color:</b> “Can we sort by what it is? Leaves, stones?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Loose parts and two small hoops on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: sort by one rule and say the stem. Leave the ★★★ drawing until sorting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child sorts the toys into two groups and says: “These are cars. These are not cars.”</li><li>If time: “Now sort them a different way.”</li></ul>
<h4>Show call</h4><p>Show two groups sorted by the teacher. “How did I sort them?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“These are ___. These are not ___.” “I have sorted the objects by ___.”</p><h4>Support</h4><p>Real objects and two hoops before the pictures.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 4 slides and adult-led ideas (The Button Box, mixed-up animals, loose parts). Materials: leaves, acorns, stones and sticks from the playground, buttons, toy animals and cars, two hoops.</p>""",
}
L["warm_guide"] = _gd(intro="We start with sets and matching from last week.", point="Warm-up is review: a lunch set and matching.",
                      ell="Say “belong” and “match”, children repeat.", tier2="Hold up each real item: “Do we eat it?”",
                      watch="Circling the apple. Response: “Do we eat an apple? Do we eat a ball?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the leaf and the stone. Same or different?", tools=[{"k": "objects", "label": "Picture counters: a leaf and a stone", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "cube", "n": 1, "color": "brown"}]}], steps=["Look at both.", "Say: “They are different.”"],
        point="Look at shape and color. Things are the same when they match in that way.", say="“What is the same? What is different?”", ell="Gesture: hands together same, apart different.",
        tier2="Give a real leaf and stone to hold.", watch="Saying “same” because both are from outside. Response: “Same shape? Same color?”",
        stuck="Gate: compare two objects and name one thing that is the same."),
    _gd(intro="Look at the leaves. What color?", tools=[{"k": "objects", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "leaf", "n": 1, "color": "red"}]}], steps=["Point to the first leaf: “green”.", "Point to the second leaf: “red”."],
        point="Name a color, so we can sort by it. The color word is the rule.", say="“What color is it?”", ell="Frame: “It is ___.”", tier2="Hold a color card next to each leaf.",
        watch="Naming the object, not the color. Response: “Yes, a leaf. What color?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will sort objects into groups.", point="We sort things that are the same into a group.",
                       ell="Pre-teach 3 words: sort (move hands to two sides), group (circle hands), not (shake head).",
                       student="“These are ___. These are not ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use two real hoops and real objects. One rule at a time.",
                       watch="Putting one object in both hoops. Response: “It goes in one hoop. Is it a leaf?”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at all these things. How can we sort them?", steps=["Pick up one thing.", "Ask: “Is it a leaf?”", "Yes: leaf hoop. No: other hoop."],
        tools=[{"k": "objects", "label": "Picture counters: 3 leaves, 5 not leaves", "items": [{"kind": "leaf", "n": 3, "color": "green"}, {"kind": "cube", "n": 5, "color": "brown"}]}], point="Sort by one rule: leaf or not a leaf. Every object fits in one hoop.", say="“Is it a leaf? Yes or no?”", student="“It is a leaf.” “It is not a leaf.”",
        ell="Name each object as you pick it up.", tier2="Use real objects and two hoops.", watch="Leaving some objects out. Response: “Every one goes in a hoop.”"),
    _gd(intro="Look at our 2 hoops.", steps=["Point to the leaf hoop: “These are leaves.”", "Point to the other hoop: “These are not leaves.”"],
        tools=[{"k": "objects", "label": "Picture counters: 3 leaves, 5 not leaves", "items": [{"kind": "leaf", "n": 3, "color": "green"}, {"kind": "cube", "n": 5, "color": "brown"}]}], point="The rule tells why each thing is in its hoop: leaves, and not leaves.", say="“How have I sorted them?”", student="“These are leaves. These are not leaves.”",
        ell="Frame: “These are ___. These are not ___.”", tier2="Put a leaf card above the leaf hoop.", watch="Calling the second hoop “stones”. Response: “Stones and acorns and sticks: not leaves.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Now we sort: brown and not brown.", steps=["Pick one thing.", "Ask: “Is it brown?”", "Put it in a hoop."],
        tools=[{"k": "objects", "label": "Picture counters: brown and not brown", "items": [{"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "cube", "n": 2, "color": "brown"}, {"kind": "leaf", "n": 1, "color": "green"}, {"kind": "leaf", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}], point="Today the rule is brown. Only the color matters, not what the thing is.", say="“Is it brown? How do you know?”", student="“These are brown. These are not brown.”",
        ell="Hold a brown card. “Brown? Yes or no?”", tier2="Only 4 objects at first.", watch="Putting the green leaf with the leaves. Response: “Today we sort by brown.”"),
    _gd(intro="Look at the buttons. Sort: red and not red.", steps=["Pick one button.", "Ask: “Is it red?”", "Put it in a group."],
        tools=[{"k": "objects", "label": "Picture counters: 3 red, 3 not red", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "cube", "n": 1, "color": "green"}]}], point="One rule makes 2 groups: red and not red.", say="“How can you sort the buttons?”", student="“These are red. These are not red.”",
        ell="Echo: “red”, “not red”.", tier2="Give a red card to match against.", watch="Making a group for each color. Response: “Just 2 groups: red and not red.”"),
    _gd(intro="It is tidy-up time. Animals in one box, cars in the other.", steps=["Pick one toy.", "Ask: “Is it an animal?”", "Put it in the right box."],
        tools=[{"k": "objects", "label": "Picture counters: 3 animals, 3 cars", "items": [{"kind": "fish", "n": 3}, {"kind": "car", "n": 3}]}], point="Sort by type: is it an animal? The color does not matter for this rule.", say="“Where does this go? Why?”", student="“These are animals. These are not animals.”",
        ell="Name each toy first.", tier2="Picture labels on the 2 boxes.", watch="Putting a red car with a red cat. Response: “Is it an animal?”"),
    _gd(intro="Can we sort these a new way?", steps=["Look at the things.", "Choose a rule: stones and not stones.", "Sort them."],
        tools=[{"k": "objects", "label": "Picture counters: sort another way", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "cube", "n": 4, "color": "brown"}]}], point="The same things can be sorted another way. A new rule makes new groups.", say="“How could you sort them a different way?”", student="“These are stones. These are not stones.”",
        ell="Frame: “I have sorted by ___.”", tier2="Offer 2 rules to choose from.", watch="Using the old rule again. Response: “That was leaves. What else?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find all the acorns.", steps=["Look at each thing.", "Ask: “Is it an acorn?”", "Circle every acorn."],
        tools=[{"k": "objects", "label": "Picture counters: 3 acorns, 3 not acorns", "items": [{"kind": "cube", "n": 3, "color": "brown"}, {"kind": "leaf", "n": 1, "color": "brown"}, {"kind": "ball", "n": 1, "color": "brown"}, {"kind": "spoon", "n": 1}]}], point="★ The rule is acorns. Each thing is an acorn or not an acorn, so we check every one.", ell="Frame: “These are acorns. These are not acorns.”", tier2="Give real acorns to compare.",
        tell="“Find every acorn.”", watch="Circling the stone (also round and brown). Response: “Is it an acorn? Look at its hat.”"),
    _gd(intro="In this problem we find all the star buttons.", steps=["Look at each button.", "Ask: “Is it a star?”", "Circle every star button."],
        tools=[{"k": "objects", "label": "Picture counters: 3 stars, 2 not stars", "items": [{"kind": "star", "n": 3, "color": "blue"}, {"kind": "ball", "n": 1, "color": "blue"}, {"kind": "flower", "n": 1, "color": "blue"}]}], point="★ The buttons are all blue, so color cannot sort them. The rule is shape: stars and not stars.", ell="Frame: “These are stars. These are not stars.”", tier2="Trace each button shape with a finger.",
        tell="“Only the star buttons.”", watch="Circling every button. Response: “Is this one a star?”"),
    _gd(intro="Put each one in its hoop.", steps=["Touch one thing.", "Is it a leaf or a stone?", "Draw a line to that hoop.", "Do the next one."],
        tools=[{"k": "objects", "label": "Picture counters: leaves and stones", "items": [{"kind": "leaf", "n": 1, "color": "green"}, {"kind": "cube", "n": 2, "color": "brown"}]}], point="★★ The picture on each hoop shows its rule. Leaf or stone?", ell="Frame: “It is a stone. It goes here.”", tier2="Do the first line together.",
        tell="“Look at the picture on each hoop.”", watch="Lines to the nearest hoop. Response: “Leaf or stone? Look at the hoop picture.”"),
    _gd(intro="This hoop has fruit. Draw 1 more that belongs.", steps=["Look at the hoop.", "Say: “These are fruit.”", "Draw 1 more fruit."],
        tools=[{"k": "objects", "label": "Picture counters: fruit", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "apple", "n": 1, "color": "yellow"}]}], point="★★★ The group is fruit: things we eat that grow on plants. Draw one more of the same type.", ell="Frame: “These are fruit.”", tier2="Show real fruit to choose from.",
        tell="“Draw something that is the same type.”", watch="Drawing a ball. Response: “Is it fruit? Do we eat it?”",
        reveals="Knows the sorting rule. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Sort these toys into 2 groups.", steps=["Choose a rule: cars and not cars.", "Sort each toy.", "Say: “These are cars. These are not cars.”"],
        tools=[{"k": "objects", "label": "Picture counters: 3 cars, 3 not cars", "items": [{"kind": "car", "n": 3}, {"kind": "fish", "n": 1, "color": "yellow"}, {"kind": "ball", "n": 1}, {"kind": "teddy", "n": 1}]}], point="Sort by one rule and say it.", reveals="Sorts by one rule and says it. Note who needs the rule given.",
        ell="Frame: “These are ___. These are not ___.”", tier2="Give the rule: “Find the cars.”",
        watch="Mixing rules (a car and the yellow duck). Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("crayon", "green", ["red", "blue"], 2), w.fingers(2), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_T = lambda sec, i=0: [t for t in __import__("json").loads(__import__("html").unescape(__import__("re").search(r'data-tools="([^"]*)"', L[sec][i]["guide"]).group(1)))]
_add26(L, {
    "prereq": [
        _S(["Hold a real leaf in one hand, a stone in the other.", "Feel them: flat or hard? Look: green or gray?"], ["Point to the leaf, then the stone.", "Say one thing that is not the same."],
           "“Not the same shape, not the same color: they are different.”", _T("prereq", 0)),
        _S(["Hold a green and a red color card.", "Put each leaf on the card it matches."], ["Point to each leaf.", "Say its color."],
           "“The color is green. The color is red.”", _T("prereq", 1)),
    ],
    "ido": [
        _S(["Put 2 real hoops on the floor.", "Pick up each thing: “Is it a leaf?”", "Yes: leaf hoop. No: the other hoop."], ["Draw 2 rings.", "Put a dot in the leaf ring for each leaf, a dot in the other ring for the rest."],
           "“One rule: leaf or not a leaf. Every thing goes in one hoop.”", _T("ido", 0)),
        _S(["Point to each leaf in the leaf hoop: all leaves.", "Point to each thing in the other hoop: not leaves."], ["Put a leaf card above one hoop and a crossed-out leaf card above the other."],
           "“These are leaves. These are not leaves.”", _T("ido", 1)),
    ],
    "wedo": [
        _S(["Hold a brown card.", "Hold each thing next to it: brown or not brown?", "Put it in a hoop."], ["Point to each picture.", "Say: brown, or not brown."],
           "“Today only the color matters: brown, or not brown.”", _T("wedo", 0)),
        _S(["Put a red card down.", "Pick each button: is it red like the card?", "Make 2 groups: red, not red."], ["Point to each button.", "Circle the red ones."],
           "“Just 2 groups: red and not red.”", _T("wedo", 1)),
        _S(["Put toy animals and cars in a muddle.", "Pick one: “Is it an animal?”", "Put it in the animal box or the car box."], ["Point to each toy.", "Say: animal, or car."],
           "“Sort by what it is, not by color.”", _T("wedo", 2)),
        _S(["Put the same things back in a pile.", "Choose a new rule: stones and not stones.", "Sort again."], ["Point to each stone.", "Say: stone, or not a stone."],
           "“Same things, new rule, new groups.”", _T("wedo", 3)),
    ],
    "youdo": [
        _S(["Hold a real acorn: it has a hat.", "Check each thing: does it have a hat?"], ["Point to each picture.", "Circle every one with a hat: 3 acorns."],
           "“The rule is acorns. Check every one.”", _T("youdo", 0)),
        _S(["Sort real buttons: stars in one pile, the rest in the other.", "Trace each shape with a finger."], ["Point to each button.", "Circle the ones with 5 points."],
           "“They are all blue, so we sort by shape: star or not star.”", _T("youdo", 1)),
        _S(["Put a leaf card and a stone card by 2 hoops.", "Put each real leaf or stone in its hoop."], ["Point to a picture, then the hoop picture that matches.", "Draw the line."],
           "“The picture on the hoop tells its rule.”", _T("youdo", 2)),
        _S(["Put real fruit in a hoop: apple, pear, banana.", "Choose 1 more fruit to add."], ["Point to each fruit: we eat them.", "Draw 1 more fruit."],
           "“These are fruit. I add 1 more fruit.”", _T("youdo", 3)),
    ],
    "exit": [
        _S(["Give the child the real toys and 2 hoops.", "Ask: “Is it a car?” for each toy."], ["Point to each toy.", "Say: car, or not a car."],
           "“These are cars. These are not cars.”", _T("exit", 0)),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find the green crayon.", steps=["Look at the 3 crayons.", "Find the green one.", "Circle it."],
        point="Color is one way things are different: only 1 crayon is green.", ell="Frame: “This crayon is green.”", tier2="Hold a real green crayon to match.",
        watch="Circling the blue one. Response: “Is it green like grass?”", tools=[{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "green"}]}],
        support=_S(["Put a red, a blue and a green crayon on the table.", "Hold a green leaf next to each one."], ["Point to each crayon. Say its color.", "Circle the green one."],
                   "“Same color as the leaf: green.”", [{"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}, {"kind": "cube", "n": 1, "color": "green"}]}])),
    _gd(intro="In this box we count the fingers.", steps=["Touch each finger that is up.", "Count: 1, 2.", "Say: “2.”"],
        point="Count only the fingers that stand up. The last number is how many.", ell="Show 2 fingers and say “2”.", tier2="Copy the hand with your own fingers.",
        watch="Counting folded fingers. Response: “Count only the ones that stand up.”", tools=[{"k": "fingers", "n": 2}],
        support=_S(["Copy the hand: lift 2 fingers.", "Touch each one: 1, 2."], ["Point to each finger that is up.", "Say the last number: 2."],
                   "“2 fingers up: 2.”", [{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 2}])),
    _gd(intro="In this box we find the one that does not belong.", steps=["Name each one: sandwich, apple, ball.", "Ask: “Do we eat it?”", "Circle the ball."],
        point="The sandwich and the apple are food for lunch. The ball is not food, so it does not belong.", ell="Frame: “The ball does not belong. We do not eat it.”", tier2="Hold up each real item: “Do we eat it?”",
        watch="Circling the apple. Response: “Do we eat an apple? Do we eat a ball?”", tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "ball", "n": 1, "color": "yellow"}]}],
        support=_S(["Put a lunch box, an apple and a ball on the table.", "Ask for each: “Do we eat it?”"], ["Point to each picture.", "Cross out the one we do not eat."],
                   "“We eat these. We do not eat a ball, so it does not belong.”", [{"k": "objects", "items": [{"kind": "apple", "n": 1}, {"kind": "ball", "n": 1, "color": "yellow"}]}])),
    _gd(intro="In this box we find the match.", steps=["Look at the frog in the yellow box.", "Look at the 2 cards.", "Circle the frog."],
        point="A match is the same: same animal, same look.", ell="Frame: “This is the same.”", tier2="Lay a real picture card on top of each one.",
        watch="Circling the cat. Response: “Is it a frog?”", tools=[{"k": "objects", "items": [{"kind": "fish", "n": 1}, {"kind": "teddy", "n": 1}, {"kind": "fish", "n": 1}]}],
        support=_S(["Put 2 matching picture cards and 1 different card on the table.", "Lay the card on top of each one: same?"], ["Point to the frog, then each card.", "Circle the same one."],
                   "“Same animal: it is a match.”", [{"k": "objects", "label": "Picture counters: find the match", "items": [{"kind": "fish", "n": 1}, {"kind": "teddy", "n": 1}, {"kind": "fish", "n": 1}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Sort to a type: picture counters with sorting hoops (built: this problem's things) and
# venn (planned: one rule, "leaves" and "not leaves"; then sort another way).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
V = bt.VE
NAT = ["green leaf", "red leaf", "brown leaf", "stone", "stone", "acorn", "stick", "pine cone"]
_sb(L, {
    "warm": [[o("warm", 0), V(["green"], ["red crayon", "blue crayon", "green crayon"])], [bt.FG(2), bt.DC(2), bt.CM(2, "counter", "line")],
             [o("warm", 2), V(["fruit"], ["apple", "banana", "ball"])], [o("warm", 3), bt.ML(1, 1, "frog")]],
    "prereq": [[o("prereq", 0), V(["leaf"], ["leaf", "stone"])], [o("prereq", 1), V(["green"], ["green leaf", "red leaf"])]],
    "ido": [[o("ido", 0), V(["leaf"], NAT)], [V(["leaf"], NAT), o("ido", 1)]],
    "wedo": [[o("wedo", 0), V(["brown"], ["brown leaf", "acorn", "stick", "green leaf", "stone", "red leaf"])],
             [o("wedo", 1), V(["red"], ["red button", "red button", "red button", "blue button", "yellow button", "green button"])],
             [o("wedo", 2), V(["animal"], ["cow", "sheep", "cat", "car", "car", "car"])], [V(["stone", "smooth"], NAT, type="carroll"), o("wedo", 3)]],
    "youdo": [[o("youdo", 0), V(["acorn"], ["acorn", "acorn", "acorn", "leaf", "pine cone", "stone"])],
              [o("youdo", 1), V(["star button"], ["star button", "star button", "star button", "round button", "flower button"])],
              [V(["leaf", "stone"], ["leaf", "stone", "stone"]), o("youdo", 2)], [o("youdo", 3), V(["fruit"], ["red apple", "green apple", "banana"])]],
    "exit": [[o("exit", 0), V(["car"], ["car", "car", "car", "fish", "ball", "teddy"])]],
})
_sst(L, {
    "warm": [(o("warm", 0), o("warm", 0)), (bt.FG(2), bt.DC(2)), (o("warm", 2), V(["fruit"], ["apple", "banana", "ball"])), (o("warm", 3), bt.ML(1, 1, "frog"))],
    "prereq": [(o("prereq", 0), o("prereq", 0)), (o("prereq", 1), o("prereq", 1))],
    "ido": [(o("ido", 0), V(["leaf"], NAT)), (o("ido", 1), V(["leaf"], NAT))],
    "wedo": [(o("wedo", 0), V(["brown"], ["brown leaf", "acorn", "stick", "green leaf", "stone", "red leaf"])), (o("wedo", 1), V(["red"], ["red button", "blue button", "yellow button"])),
             (o("wedo", 2), V(["animal"], ["cow", "sheep", "cat", "car", "car", "car"])), (o("wedo", 3), V(["stone"], NAT))],
    "youdo": [(o("youdo", 0), V(["acorn"], ["acorn", "acorn", "acorn", "leaf", "pine cone", "stone"])), (o("youdo", 1), o("youdo", 1)), (o("youdo", 2), V(["leaf", "stone"], ["leaf", "stone", "stone"])), (o("youdo", 3), o("youdo", 3))],
    "exit": [(o("exit", 0), V(["car"], ["car", "car", "car", "fish", "ball", "teddy"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the green crayon.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the green crayon (on the right)', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 1, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='point', prompt='Point to the one that does not belong.', correct_when='Points to the ball', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the match.', correct_when='Points to the frog', tool={'k': 'objects', 'items': [{'kind': 'fish', 'n': 1}, {'kind': 'teddy', 'n': 1}, {'kind': 'fish', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='samediff', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='different', correct_when='Shows different: different', tool={'k': 'objects', 'label': 'Picture counters: a leaf and a stone', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'cube', 'n': 1, 'color': 'brown'}]}),
        dict(mode='point', prompt='Point to the color of each leaf.', correct_when='Points to green; red', tool={'k': 'objects', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'leaf', 'n': 1, 'color': 'red'}]}),
    ],
    "ido": [
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: leaves and not leaves (or any one rule)', tool={'k': 'objects', 'label': 'Picture counters: 3 leaves, 5 not leaves', 'items': [{'kind': 'leaf', 'n': 3, 'color': 'green'}, {'kind': 'cube', 'n': 5, 'color': 'brown'}]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to 3 leaves in one hoop; the rest in the other', tool={'k': 'objects', 'label': 'Picture counters: 3 leaves, 5 not leaves', 'items': [{'kind': 'leaf', 'n': 3, 'color': 'green'}, {'kind': 'cube', 'n': 5, 'color': 'brown'}]}),
    ],
    "wedo": [
        dict(mode='sort', prompt='Put each one in its group.', groups={'brown': ['brown leaf', 'acorn', 'stick'], 'Not brown': ['green leaf', 'stone', 'red leaf']}, correct_when='Moves or points each one to its group: brown: brown leaf, acorn, stick; Not brown: green leaf, stone, red leaf', tool={'k': 'objects', 'label': 'Picture counters: brown and not brown', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'brown'}, {'kind': 'cube', 'n': 2, 'color': 'brown'}, {'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'leaf', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'red': ['3 buttons'], 'Not red': ['blue', 'yellow', 'green']}, correct_when='Moves or points each one to its group: red: 3 buttons; Not red: blue, yellow, green', tool={'k': 'objects', 'label': 'Picture counters: 3 red, 3 not red', 'items': [{'kind': 'cube', 'n': 3, 'color': 'red'}, {'kind': 'cube', 'n': 1, 'color': 'blue'}, {'kind': 'cube', 'n': 1, 'color': 'yellow'}, {'kind': 'cube', 'n': 1, 'color': 'green'}]}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to animals: cow, sheep, cat. Cars: 3 cars.', tool={'k': 'objects', 'label': 'Picture counters: 3 animals, 3 cars', 'items': [{'kind': 'fish', 'n': 3}, {'kind': 'car', 'n': 3}]}),
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: for example stones and not stones; smooth and not smooth', tool={'k': 'objects', 'label': 'Picture counters: sort another way', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'leaf', 'n': 1, 'color': 'brown'}, {'kind': 'cube', 'n': 4, 'color': 'brown'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to all the acorns.', correct_when='Points to the 3 acorns', tool={'k': 'objects', 'label': 'Picture counters: 3 acorns, 3 not acorns', 'items': [{'kind': 'cube', 'n': 3, 'color': 'brown'}, {'kind': 'leaf', 'n': 1, 'color': 'brown'}, {'kind': 'ball', 'n': 1, 'color': 'brown'}, {'kind': 'spoon', 'n': 1}]}),
        dict(mode='point', prompt='Point to all the star buttons.', correct_when='Points to the 3 star buttons', tool={'k': 'objects', 'label': 'Picture counters: 3 stars, 2 not stars', 'items': [{'kind': 'star', 'n': 3, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'flower', 'n': 1, 'color': 'blue'}]}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['leaves', 'leaf hoop'], ['stones', 'stone hoop']], correct_when='Moves or points each one to its match: leaves to leaf hoop; stones to stone hoop', tool={'k': 'objects', 'label': 'Picture counters: leaves and stones', 'items': [{'kind': 'leaf', 'n': 1, 'color': 'green'}, {'kind': 'cube', 'n': 2, 'color': 'brown'}]}),
        dict(mode='build', prompt='Use real objects to show 1 more that belongs.', correct_when='Builds it: any fruit drawn in the hoop', tool={'k': 'objects', 'label': 'Picture counters: fruit', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'green'}, {'kind': 'apple', 'n': 1, 'color': 'yellow'}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: cars and not cars (or any one clear rule)', tool={'k': 'objects', 'label': 'Picture counters: 3 cars, 3 not cars', 'items': [{'kind': 'car', 'n': 3}, {'kind': 'fish', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1}, {'kind': 'teddy', 'n': 1}]}),
    ],
})
