"""PK4 · Explore sorting techniques (Block 1, W02).
Sources: WRM Reception Autumn Block 1 Step 5: the teaching slides (a mix of buttons: "How can you sort the buttons?",
sorted into 2 holes and 4 holes, round and not round; "How have the buttons been sorted?" red and not red, big and
small; explore a tray of buttons), the step page (key questions, sentence stems, adult-led activities: sort the same
buttons more than one way, pasta shapes, children sort themselves, small-world animals sorted many ways) and its Guide D
teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (btns, btngrid, one, choose, frame, side, stack, row, hoop, mixed, _w, V, RED, BLU, YEL, GRN, PUR, BRN)
from defs._pk_a import pkpic, apart
import svg

B = "btn_"


def hoops_btns(a, b, s=58, w=340, h=150):
    return side(hoop([(B + k, c) for k, c in a], w=w, h=h, s=s), hoop([(B + k, c) for k, c in b], w=w, h=h, s=s), gap=36)


def kid(hat=False, s=90):
    """a child (head and shoulders); hat = a party hat on the head (picture fixes, Dec: the hat is worn, not floating)."""
    from defs._w07_k import _place
    c = one("child", s)
    if not hat:
        return svg._svg(s + 8, s + 8 + s * 0.42, _place(c, 0, s * 0.42))
    h = one("hat", s * 0.5)
    return svg._svg(s + 8, s + 8 + s * 0.42, _place(c, 0, s * 0.42) + _place(h, (s + 8) / 2 - (s * 0.5 + 8) / 2, s * 0.02))


MIX = [("round4", RED), ("square2", GRN), ("heart2", RED), ("round2", PUR), ("star2", YEL), ("round4", BLU), ("square4", RED), ("round2", YEL)]

L = dict(
    id="PK_Explore_sorting_techniques", warm_h=30, check_h=46,
    tools=["counters", "objects"],
    grade="PK4",
    title="Explore sorting techniques",
    ican="I can sort in different ways.",
    ccss="K.MD.B.3",
    wrm="WRM Reception · Autumn Block 1 · Step 5",
    warm_domains=["Matching", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the card that matches.{V(apart(frame(one("cat", 80), pad=8, fill="#fff7d6", stroke="#c9a400"), choose(["dog", "cat", "cow"], s=66, write=False)))}', a="the cat (middle)", slide="Circle the card that matches."),
             high=dict(q=f'Circle the card that matches.{V(apart(frame(one("cat", 80), pad=8, fill="#fff7d6", stroke="#c9a400"), choose(["dog", "cat", "cow"], s=66, write=False)))}', a="the cat (middle)", slide="Circle the card that matches.")),
        dict(low=dict(q=f'Circle all the stones.{V(_w(mixed(["stone", "leaf", "stone", "acorn", "stone"], w=330, h=170, s=66, seed=2)))}', a="the 3 stones", slide="Circle all the stones."),
             high=dict(q=f'Circle all the stones.{V(_w(mixed(["stone", "leaf", "stone", "acorn", "stone"], w=330, h=170, s=66, seed=2)))}', a="the 3 stones", slide="Circle all the stones.")),
    ],
    prereq=[
        dict(q=f'Find all the red buttons.{V(btns([("round4", RED, 1), ("round4", BLU, 1), ("round2", RED, 1), ("round2", YEL, 1)], s=80))}', a="the 2 red buttons", slide="Find all the red buttons."),
        dict(q=f'Compare the buttons. Same or different?{V(btns([("round4", BLU, 1), ("square4", BLU, 1)], s=100, gap=60))}', a="different shape, same color", slide="Compare the buttons. Same or different?"),
    ],
    intro=dict(
        vocab=[("sort", "put things that are the same together"), ("way", "how we sort: color, size, shape"), ("another", "one more, a new one")],
        svg=side(frame(btns([("round4", RED, 1), ("round2", RED, 1), ("round4", BLU, 1), ("round2", BLU, 1)], s=56), pad=10), frame(btns([("round4", RED, 1.3), ("round4", BLU, 1.3), ("round2", RED, 0.7), ("round2", BLU, 0.7)], s=56), pad=10), gap=40),
        rule="We can sort the same things in different ways.",
        stem="I sorted by ___.",
    ),
    ido=[
        dict(prompt="How have the buttons been sorted?", svg=hoops_btns([("round4", RED), ("heart2", RED), ("square4", RED)], [("square2", GRN), ("round2", PUR), ("star2", YEL), ("round4", BLU)]),
             a="by color: red and not red",
             notes="Show the mix of buttons, then the two hoops. ASK: 'How have I sorted them?' Point to the red hoop. SAY: 'I sorted by color. These are red. These are not red.'"),
        dict(prompt="The same buttons. Sorted another way.", svg=side(hoop([(B + "round4", RED), (B + "square4", RED), (B + "round4", BLU)], w=320, h=150, s=74),
                                                                       hoop([(B + "round2", PUR), (B + "star2", YEL), (B + "heart2", RED), (B + "square2", GRN)], w=320, h=150, s=50), gap=36),
             a="by size: big and small",
             notes="Tip the buttons out and sort again. SAY: 'Now I sort by size. These are big. These are small.' SAY: 'The same buttons. Another way.'"),
    ],
    wedo=[
        dict(prompt="How have the buttons been sorted?", svg=hoops_btns([("round2", PUR), ("star2", YEL), ("heart2", RED), ("square2", GRN)], [("round4", RED), ("round4", BLU), ("square4", RED)]),
             a="by holes: 2 holes and 4 holes",
             notes="ASK: 'What is the same in this hoop?' Children look closely. A child says '2 holes'. All say: 'They are sorted by holes.'"),
        dict(prompt="How have the buttons been sorted?", svg=hoops_btns([("round4", RED), ("round2", PUR), ("round4", BLU), ("round2", YEL)], [("square2", GRN), ("star2", YEL), ("heart2", RED), ("square4", RED)]),
             a="by shape: round and not round",
             notes="ASK: 'What is the same in this hoop?' (round). All say: 'These are round. These are not round.'"),
        dict(prompt="Sort the animals. Find another way.", svg=mixed(["bird", "cow", "bee", "dog", "duck", "cat"], w=520, h=240, s=82, seed=3),
             a="for example: can fly (bird, bee, duck) and cannot fly; or 4 legs and not 4 legs",
             notes="ASK: 'How can we sort the animals?' Try 'can fly and cannot fly'. Then ASK: 'Is there another way?' Children explain their way to a partner."),
        dict(prompt="Line up if you are wearing a hat.", svg=side(kid(True), kid(), kid(True), kid(), gap=34),
             a="children sort themselves into 2 groups",
             notes="Children sort themselves: 'Stand here if you have a hat. Stand there if you do not.' Then sort another way: 'long hair and short hair'. "
                   "SAY: 'You can be in a group for one rule and a different group for another rule.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle all the big buttons.", svg=_w(btngrid([("round4", BLU, 1.25), ("round2", RED, 0.6), ("round4", YEL, 1.25), ("round2", GRN, 0.6), ("round4", RED, 1.25)], s=80)),
             a="the 3 big buttons"),
        dict(stars=1, prompt="Circle all the round buttons.", svg=_w(btngrid([("round4", RED, 1), ("square4", BLU, 1), ("round2", YEL, 1), ("star2", PUR, 1), ("round2", GRN, 1)])),
             a="the 3 round buttons"),
        dict(stars=2, prompt="Circle all the buttons with 2 holes.", svg=_w(btngrid([("round2", RED, 1), ("round4", RED, 1), ("square2", BLU, 1), ("square4", BLU, 1), ("round2", YEL, 1)], s=100)),
             a="the 3 buttons with 2 holes"),
        dict(stars=3, prompt="Red buttons. Blue buttons. Draw 1 more button in each hoop.", svg=_w(stack(hoop([(B + "round4", RED), (B + "round2", RED)], w=320, h=150, s=80), hoop([(B + "round4", BLU), (B + "round2", BLU)], w=320, h=150, s=80), gap=24)),
             a="a red button in the red hoop; a blue button in the blue hoop"),
    ],
    exit=[
        dict(wide=True, prompt="Sort the buttons. Say: “I sorted by ___.”", svg=frame(btns([("round4", RED, 1.25), ("square2", BLU, 0.7), ("round2", RED, 0.7), ("round4", YEL, 1.25), ("square4", RED, 1.25), ("round2", BLU, 0.7)], s=74, gap=26), pad=14), work="",
             a="any one way (color, size, shape or holes); then another way"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Matching", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last week")]
L["student_intro"] = "In this lesson we will sort the same things in different ways."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 1 · Step 5 · Explore sorting techniques"
L["guide_url"] = "https://drive.google.com/file/d/1GzQBUTW9J_IAYHnrkx3MAzKBcG5ceYbu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We can sort the same things in different ways. Children sort buttons and say: “I sorted by ___.”</p>
<div class="dnm"><b>Do not miss:</b> sort the SAME set again by a new rule (color, then size, then holes).</div>
<h4>Key model</h4><p>One set of buttons, two hoops, sorted again and again.</p>
<h4>Avoid</h4><p>Counting the groups. Sorting by two rules at once.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: match a picture, sort stones. Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find all the red buttons.</li><li>Same or different: a round and a square button.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot sort by one rule, return to sorting by one type first (red and not red).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>sort</b> = put things that are the same together</li><li><b>way</b> = how we sort: color, size, shape</li><li><b>another</b> = a new one</li></ul>
<h4>Teacher words</h4><ul><li>“How have you sorted the objects?”</li><li>“Is there a different way to sort them?”</li><li>“Can you sort them the same way as me?”</li></ul>
<h4>Routine</h4><p>Look at the hoop, find what is the same, say the way, sort again a new way.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Sort by color: red and not red.</li><li>Tip them out. Sort by size: big and small.</li><li>Say: “The same buttons. Another way.”</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks there is only one right way:</b> “Is this way right too?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Guess how the buttons were sorted (holes, then shape), sort animals two ways, children sort themselves.</p>
<h4>Watch for</h4><ul><li><b>Says color for every sort:</b> “Look closely. Same color? Same holes?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Buttons and two small hoops on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: sort by one way and say it. Leave the ★★★ drawing until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, buttons)</h4><ul><li>Child sorts the buttons and says: “I sorted by ___.”</li><li>Then: “Sort them another way.” “Another way is ___.”</li></ul>
<h4>Show call</h4><p>Show buttons sorted by holes. “How did I sort them?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I sorted by ___.” “Another way is ___.” “All my buttons are ___.”</p><h4>Support</h4><p>Real buttons in two hoops before the pictures.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 1 Step 5 slides and adult-led ideas (sort buttons more than one way, pasta shapes, children sort themselves, small-world animals). Materials: a tray of buttons (colors, sizes, shapes, 2 and 4 holes), pasta shapes, toy animals, two hoops.</p>""",
}
L["warm_guide"] = _gd(intro="We start with matching and sorting from last week.", point="Warm-up is review: match and sort by type.",
                      ell="Say “match” and “stone”, children repeat.", tier2="Give a real stone to compare.",
                      watch="Circling the acorn as a stone. Response: “Is it a stone? Look at the shape.”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the buttons. Find all the red ones.", steps=["Look at each button.", "Ask: “Is it red?”", "Touch the red ones."],
        point="Sort by one rule: every button that is red goes together.", say="“Put the red ones here. How do you know it is red?”", ell="Frame: “These are red.”", tier2="Give a red card to hold next to each.",
        watch="Touching only one red button. Response: “The rule is all the red ones. Is there another red one?”", stuck="Gate: return to one-rule sorting with real buttons."),
    _gd(intro="Look at the 2 buttons. Same or different?", steps=["Look at the color: same.", "Look at the shape: different."],
        point="Two things can be the same in one way and different in another: same color, different shape.", say="“How are these the same? How are they different?”", ell="Frame: “Same color. Different shape.”",
        tier2="Trace each button's edge with a finger.", watch="Saying “same” (both blue). Response: “Same color, yes. Trace them. Same shape?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will sort the same things in different ways.", point="We can sort the same things in different ways.",
                       ell="Pre-teach 3 words: sort, way (color, size, shape: point to each), another (hold up one more finger).",
                       student="“I sorted by ___.” Rehearse: choral, partner, on your own.",
                       tier2="Sort real buttons. Tip out and sort again with a new rule card (color, size, holes).",
                       watch="Mixing two rules in one sort. Response: “One rule at a time. Color or size?”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the 2 hoops. How have I sorted the buttons?", steps=["Look at one hoop.", "Find what is the same: red.", "Say: “I sorted by color.”"],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 3, "color": "red"}, {"kind": "ball", "n": 1, "color": "green"}, {"kind": "ball", "n": 1, "color": "purple"}, {"kind": "ball", "n": 1, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "blue"}]}], point="Find what is the same in each hoop to name the sorting way: color, red and not red.", say="“How have I sorted them? What is the same in this hoop?”", student="“These are red. These are not red.”",
        ell="Frame: “I sorted by ___.”", tier2="Use real buttons in real hoops.", watch="Saying “buttons”. Response: “Yes, all buttons. What is the same in this hoop only?”"),
    _gd(intro="The same buttons. Now I sort another way.", steps=["Tip them out.", "Sort by size: big and small.", "Say: “Another way is size.”"],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 2, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}, {"kind": "ball", "n": 1, "color": "purple", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow", "size": "small"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "green", "size": "small"}]}], point="The same set can be sorted a new way, because each button has a size as well as a color.", say="“The same buttons. Another way. What is the same in each hoop now?”", student="“These are big. These are small.”",
        ell="Gesture: big arms, small fingers.", tier2="Hold a big and a small button side by side.", watch="Saying it is wrong now. Response: “Both ways are right. Each way looks at a different thing.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Look closely at the buttons in each hoop.", steps=["Look at the holes.", "Count the holes: 2 or 4.", "Say: “They are sorted by holes.”"],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 1, "color": "purple", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow", "size": "small"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "green", "size": "small"}, {"kind": "ball", "n": 2, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue"}]}], point="Sort by holes: every button in a hoop has the same number of holes.", say="“What is the same in this hoop? How do you know?”", student="“These have 2 holes. These have 4 holes.”",
        ell="Point to each hole as you say it.", tier2="Give a magnifier and real buttons.", watch="Saying color. Response: “Different colors here, so color is not the rule. Look at the holes.”"),
    _gd(intro="What is the same in this hoop?", steps=["Trace each button.", "Find what is the same: round.", "Say: “These are round. These are not round.”"],
        tools=[{"k": "shapes2d", "shapes": ["circle", "square"]}], point="Sort by shape: round in one hoop, not round in the other.", say="“How have they been sorted? How do you know?”", student="“These are round. These are not round.”",
        ell="Draw a circle in the air: “round”.", tier2="Trace real buttons with a finger.", watch="Saying “circles and squares” for the second hoop. Response: “Hearts and stars are there too. They are all not round.”"),
    _gd(intro="Look at the animals. How can we sort them?", steps=["Try: can fly and cannot fly.", "Sort each animal.", "Find another way."],
        tools=[{"k": "datatable", "cols": ["can fly", "cannot fly"], "rows": ["animals"], "data": [["?", "?"]], "answers": [3, 3], "title": "Sort the animals"}], point="Animals can be sorted more than one way, because they are the same and different in many ways.", say="“Is there a different way to sort them? What is your rule?”", student="“Another way is ___.”",
        ell="Act it out: flap arms for fly.", tier2="Offer two rule cards to choose from.", watch="Using one way only. Response: “Good. What else can we look at? Legs? Flying?”"),
    _gd(intro="Now we sort ourselves.", steps=["Hat: stand here. No hat: stand there.", "Sort again: long hair and short hair."],
        tools=[{"k": "objects", "label": "Children", "items": [{"kind": "teddy", "n": 3, "color": "brown"}]}], point="We can sort people too: the rule decides which group you stand in.", say="“Stand here if you have a hat. Why are you in this group?”", student="“I have a hat.” “I do not have a hat.”",
        ell="Model each rule with a picture card.", tier2="Hold the child's hand and walk to the group.", watch="Standing in both groups. Response: “One rule at a time. Hat or no hat? You can only be one.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Find all the big buttons.", steps=["Look at each button.", "Ask: “Is it big?”", "Circle every big one."],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 1, "color": "blue"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "green", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}]}], point="★ Sort by size: big buttons together, whatever their color.", ell="Frame: “These are big.”", tier2="Put a real big button beside the page.",
        tell="“Look at the size, not the color.”", watch="Circling by color. Response: “Big or small?”"),
    _gd(intro="Find all the round buttons.", steps=["Look at each button.", "Trace it with a finger.", "Circle every round one."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "square"]}], point="★ Sort by shape: round buttons are like a circle.", ell="Frame: “These are round.”", tier2="Trace each shape first.",
        tell="“Round like a circle.”", watch="Circling the star. Response: “Trace it. Does it have points? Then it is not round.”"),
    _gd(intro="Find all the buttons with 2 holes.", steps=["Look at the holes.", "2 holes? Circle it.", "4 holes? Leave it."],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 2, "color": "red"}, {"kind": "ball", "n": 2, "color": "blue"}, {"kind": "ball", "n": 1, "color": "yellow"}]}], point="★★ Sort by holes: count the holes on each button.", ell="Frame: “These have 2 holes.”", tier2="Touch each hole and count to 2.",
        tell="“Look at the holes, not the shape.”", watch="Circling all the round ones. Response: “The rule is holes. How many holes?”"),
    _gd(intro="These hoops are sorted. Draw 1 more button in each.", steps=["Look at the first hoop: red.", "Draw a red button there.", "Look at the other hoop: blue.", "Draw a blue button there."],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 2, "color": "red"}, {"kind": "ball", "n": 2, "color": "blue"}]}], point="★★★ Find what is the same in each hoop, then add one that fits.", ell="Frame: “These are red. These are blue.”", tier2="Give crayons: red and blue only.",
        tell="“What is the same in each hoop?”", watch="Drawing a red button in the second hoop. Response: “What is the same in this hoop? Blue. Is yours blue?”",
        reveals="Finds the rule from the groups. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Sort these buttons.", steps=["Choose a way: color, size or shape.", "Sort the buttons.", "Say: “I sorted by ___.”", "Sort them another way."],
        tools=[{"k": "objects", "label": "Buttons", "items": [{"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue", "size": "small"}, {"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "yellow"}, {"kind": "ball", "n": 1, "color": "red"}, {"kind": "ball", "n": 1, "color": "blue", "size": "small"}]}], point="Sort and name the way; then sort the same things another way.", reveals="Sorts by one way, names it, then finds a second way.",
        ell="Frame: “I sorted by ___.” “Another way is ___.”", tier2="Give rule cards (color, size) to choose from.",
        watch="Cannot find a second way. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.color("apple", "green", ["red", "yellow"], 1), w.fingers(2), _E[0], _E[1]])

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


def _B(*sp):
    """picture counters standing for buttons: (color, n, big?)."""
    return {"k": "objects", "label": "Buttons", "items": [dict(kind="ball", n=n, color=c, **({} if big else {"size": "small"})) for c, n, big in sp]}


_BTN7 = _B(("red", 2, 1), ("blue", 1, 1), ("purple", 1, 0), ("yellow", 1, 0), ("red", 1, 0), ("green", 1, 0))
_sup26(L, {
    "prereq": [
        ([_B(("red", 2, 1), ("blue", 1, 1), ("yellow", 1, 1))],
         _S(["Put out 4 real buttons: 2 red, a blue, a yellow.", "Put each red one in a red pot."], ["Point to each button and say its color.", "Circle each red one."],
            "“Red, red: they go together.”", [_B(("red", 2, 1), ("blue", 1, 1), ("yellow", 1, 1))])),
        ([{"k": "shapes2d", "shapes": ["circle", "square"]}],
         _S(["Hold a round blue button and a square blue button.", "Feel the edges: round or straight?", "Look at the color: both blue."], ["Point to the color of each: same.", "Trace each shape: different."],
            "“Same color, different shape.”", [{"k": "shapes2d", "shapes": ["circle", "square"], "show": ["sides"]}])),
    ],
    "ido": [
        _S(["Put out the 7 buttons and 2 hoops.", "Put every red button in one hoop.", "Put the others in the other hoop."], ["Point to each button in the first hoop: red, red, red.", "Say what is the same: the color."],
           "“Everything in this hoop is red. I sorted by color.”", [_B(("red", 3, 1), ("green", 1, 1), ("purple", 1, 1), ("yellow", 1, 1), ("blue", 1, 1))]),
        _S(["Tip out the same 7 buttons.", "Put the big ones in one hoop, the small ones in the other."], ["Point to each button in one hoop: big, big, big.", "Say what is the same: the size."],
           "“Same buttons, another way: by size.”", [_BTN7]),
    ],
    "wedo": [
        _S(["Give each child a real button.", "Touch and count the holes: 2 or 4?", "Put it in the 2 holes hoop or the 4 holes hoop."], ["Count the holes on each button in a hoop.", "Say what is the same: 2 holes."],
           "“Every button here has 2 holes. They are sorted by holes.”", [_BTN7]),
        _S(["Roll each button: the round ones roll.", "Put round ones in one hoop, the others in the other."], ["Trace each button in the first hoop: round.", "Trace the others: not round."],
           "“These are round. These are not round. Sorted by shape.”", [{"k": "shapes2d", "shapes": ["circle", "square"]}]),
        _S(["Put out toy animals: bird, cow, bee, dog, duck, cat.", "Make them fly or walk.", "Put the ones that fly in a hoop."], ["Point to each animal: can it fly?", "Draw a ring around the ones that fly."],
           "“Can fly, cannot fly: that is one way. Is there another way?”", [{"k": "datatable", "cols": ["can fly", "cannot fly"], "rows": ["animals"], "data": [["?", "?"]], "answers": [3, 3]}]),
        _S(["Children stand in 2 hoops on the floor: hat, no hat.", "Then move to new hoops: long hair, short hair."], ["Point to each child in the picture.", "Say: hat or no hat?"],
           "“The rule tells you which group to stand in.”", [{"k": "objects", "label": "Children", "items": [{"kind": "teddy", "n": 3, "color": "brown"}]}]),
    ],
    "youdo": [
        _S(["Put a big and a small real button beside the page.", "Hold the big one over each button: the same size?"], ["Point to each button: big or small?", "Circle each big one."],
           "“Big buttons together, any color.”", [_B(("blue", 1, 1), ("red", 1, 0), ("yellow", 1, 1), ("green", 1, 0), ("red", 1, 1))]),
        _S(["Roll real buttons: the round ones roll."], ["Trace each button with a finger.", "Circle the round ones: like a circle."],
           "“Round like a circle: these go together.”", [{"k": "shapes2d", "shapes": ["circle", "square"]}]),
        _S(["Give out real buttons with 2 and 4 holes.", "Touch each hole and count: 1, 2."], ["Count the holes on each button.", "Circle each one with 2."],
           "“Count the holes: 2 holes go together.”", [_B(("red", 2, 1), ("blue", 2, 1), ("yellow", 1, 1))]),
        _S(["Put 2 red buttons in one hoop and 2 blue buttons in the other.", "Pick 1 more for each hoop: a red one, a blue one."], ["Say what is the same in each hoop: red, blue.", "Draw a red button and a blue button."],
           "“This hoop is red, so a red button fits. The other hoop is blue.”", [_B(("red", 2, 1), ("blue", 2, 1))]),
    ],
    "exit": [
        _S(["Give the child the 6 real buttons and 2 hoops.", "Sort them one way. Tip out and sort another way."], ["Point to a hoop and say what is the same.", "Say: “I sorted by ___.”"],
           "“The same buttons can be sorted another way.”", [_B(("red", 1, 1), ("blue", 1, 0), ("red", 1, 0), ("yellow", 1, 1), ("red", 1, 1), ("blue", 1, 0))]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the green apple.", steps=["Look at each apple.", "Say its color.", "Circle the green apple."],
          point="We look at the color: green.", ell="Frame: “This apple is green.” Point to something green in the room.", tier2="Hold real red, green and yellow apples.",
          watch="Circling a red apple. Response: “Is it green? Find green.”", tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "apple", "n": 1, "color": "yellow"}]}],
          support=_S(["Put out a red, a green and a yellow apple (or cubes).", "Hold up a green crayon. Find the apple that matches."], ["Point to each apple and say its color.", "Circle the green one."],
                     "“Green matches green.”", [{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "green"}, {"kind": "apple", "n": 1, "color": "yellow"}]}])),
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Say one number for each finger.", "The last number is how many: 2."],
          point="The last number we say tells how many fingers: 2.", ell="Frame: “There are 2 fingers.”", tier2="Children hold up the same fingers and count them.",
          watch="Saying 1, 2, 3. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 2}],
          support=_S(["Hold up 2 fingers.", "Touch each one as you count: 1, 2."], ["Draw 2 lines for the fingers.", "Check off each line as you count."],
                     "“The last number tells how many: 2.”", [{"k": "fingers", "n": 2, "hide": True}, {"k": "dotcards", "n": 2}])),
    _gd26(intro="In this box we find the card that matches.", steps=["Look at the cat at the top.", "Look at each card: dog, cat, cow.", "Circle the cat."],
          point="Match means find the same: a cat and a cat.", ell="Frame: “This matches. It is a cat.”", tier2="Match real picture cards.",
          watch="Circling the dog. Response: “Is it a cat? Look at the ears and the tail.”", tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "fish", "n": 1, "color": "orange"}]}],
          support=_S(["Hold a cat picture card.", "Put it on top of each card below: the same?"], ["Point to the top cat.", "Point to each card: same or not?"],
                     "“A cat matches a cat.”", [{"k": "objects", "items": [{"kind": "teddy", "n": 2, "color": "brown"}, {"kind": "fish", "n": 1, "color": "orange"}]}])),
    _gd26(intro="In this box we find all the stones.", steps=["Look at each thing.", "Find the stones.", "Circle all 3 stones."],
          point="We sort: all the stones go together. A leaf and an acorn are not stones.", ell="Frame: “These are stones.”", tier2="Sort real stones, leaves and acorns into 2 trays.",
          watch="Circling the acorn. Response: “Is it a stone? Feel a real one.”", tools=[{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "brown", "size": "small"}, {"kind": "leaf", "n": 1, "color": "green"}]}],
          support=_S(["Put out 3 stones, a leaf and an acorn.", "Put every stone in a tray."], ["Point to each picture: stone or not?", "Circle each stone."],
                     "“All the stones go together.”", [{"k": "objects", "items": [{"kind": "ball", "n": 3, "color": "brown", "size": "small"}, {"kind": "leaf", "n": 1, "color": "green"}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Sorting: picture counters with sorting hoops (built: this problem's buttons) and venn
# (planned: one rule, "red" and "not red", then a second rule), with shapes2d for round / not round.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
V = bt.VE
B7 = ["red button", "red button", "red button", "green button", "purple button", "yellow button", "blue button"]
_sb(L, {
    "warm": [[o("warm", 0), V(["green"], ["red apple", "green apple", "yellow apple"])],
             [bt.FG(2), bt.DC(2), bt.CM(2, "counter", "line")],
             [o("warm", 2), bt.OBS(("teddy", 1, "brown"), ("teddy", 1, "brown"))],
             [o("warm", 3), V(["stone"], ["stone", "stone", "stone", "leaf", "acorn"])]],
    "prereq": [[o("prereq", 0), V(["red"], ["red button", "red button", "blue button", "yellow button"])],
               [o("prereq", 1, show=["sides"]), bt.OBS(("ball", 1, "blue"), ("cube", 1, "blue"))]],
    "ido": [[o("ido", 0), V(["red"], B7)], [o("ido", 1), V(["big"], ["big button", "big button", "big button", "small button", "small button", "small button", "small button"])]],
    "wedo": [[o("wedo", 0), V(["2 holes"], ["2 holes", "2 holes", "2 holes", "4 holes", "4 holes", "4 holes", "4 holes"]), bt.DC(2, "line")],
             [o("wedo", 1, show=["sides"]), V(["round"], ["round button", "round button", "square button"])],
             [V(["can fly"], ["bird", "cow", "bee", "dog", "duck", "cat"]), o("wedo", 2)],
             [o("wedo", 3), V(["wearing a hat"], ["child with a hat", "child with a hat", "child, no hat"])]],
    "youdo": [[o("youdo", 0), V(["big"], ["big button", "small button", "big button", "small button", "big button"])],
              [o("youdo", 1, show=["sides"]), V(["round"], ["round button", "round button", "round button", "square button"])],
              [o("youdo", 2), V(["2 holes"], ["2 holes", "2 holes", "2 holes", "4 holes", "4 holes"]), bt.DC(2, "line")],
              [o("youdo", 3), V(["red"], ["red button", "red button", "blue button", "yellow button"])]],
    "exit": [[o("exit", 0), V(["red"], ["red button", "red button", "red button", "blue button", "blue button", "yellow button"])]],
})
_sst(L, {
    "warm": [(o("warm", 0), V(["green"], ["red apple", "green apple", "yellow apple"])), (bt.FG(2, hide=True), bt.DC(2)),
             (o("warm", 2), o("warm", 2)), (o("warm", 3), V(["stone"], ["stone", "stone", "stone", "leaf", "acorn"]))],
    "prereq": [(o("prereq", 0), V(["red"], ["red button", "red button", "blue button", "yellow button"])), (bt.OBS(("ball", 1, "blue"), ("cube", 1, "blue")), o("prereq", 1, show=["sides"]))],
    "ido": [(o("ido", 0), V(["red"], B7)), (o("ido", 1), V(["big"], ["big button", "big button", "big button", "small button", "small button", "small button", "small button"]))],
    "wedo": [(o("wedo", 0), bt.DC(2, "line")), (o("wedo", 1), o("wedo", 1, show=["sides"])), (bt.OBS(("teddy", 3, "brown"), ("fish", 3, "orange")), V(["can fly"], ["bird", "cow", "bee", "dog", "duck", "cat"])),
             (o("wedo", 3), V(["wearing a hat"], ["child with a hat", "child with a hat", "child, no hat"]))],
    "youdo": [(o("youdo", 0), V(["big"], ["big button", "small button", "big button", "small button", "big button"])), (o("youdo", 1), o("youdo", 1, show=["sides"])),
              (o("youdo", 2), bt.DC(2, "line")), (o("youdo", 3), V(["red"], ["red button", "red button", "blue button", "yellow button"]))],
    "exit": [(o("exit", 0), V(["red"], ["red button", "red button", "red button", "blue button", "blue button", "yellow button"]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the green apple.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the green apple (in the middle)', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'green'}, {'kind': 'apple', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2}),
        dict(mode='point', prompt='Point to the card that matches.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the cat (middle)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 2, 'color': 'brown'}, {'kind': 'fish', 'n': 1, 'color': 'orange'}]}),
        dict(mode='point', prompt='Point to all the stones.', correct_when='Points to the 3 stones', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 3, 'color': 'brown', 'size': 'small'}, {'kind': 'leaf', 'n': 1, 'color': 'green'}]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to all the red buttons.', correct_when='Points to the 2 red buttons', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 2, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='samediff', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='different', correct_when='Shows different: different shape, same color', tool={'k': 'shapes2d', 'shapes': ['circle', 'square'], 'show': ['sides']}),
    ],
    "ido": [
        dict(mode='say', prompt='How have the buttons been sorted?', frame='It is ___.', correct_when='Says it (or points while the adult says it): by color: red and not red', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 3, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'green'}, {'kind': 'ball', 'n': 1, 'color': 'purple'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
        dict(mode='say', prompt='How are the buttons sorted now?', frame='I sorted by ___.', correct_when='Says it (or points while the adult says it): by size: big and small', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 2, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'purple', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'yellow', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'green', 'size': 'small'}]}),
    ],
    "wedo": [
        dict(mode='say', prompt='How have the buttons been sorted?', frame='It is ___.', correct_when='Says it (or points while the adult says it): by holes: 2 holes and 4 holes', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 1, 'color': 'purple', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'yellow', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'green', 'size': 'small'}, {'kind': 'ball', 'n': 2, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}]}),
        dict(mode='say', prompt='How have the buttons been sorted?', frame='It is ___.', correct_when='Says it (or points while the adult says it): by shape: round and not round', tool={'k': 'shapes2d', 'shapes': ['circle', 'square'], 'show': ['sides']}),
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: for example: can fly (bird, bee, duck) and cannot fly; or 4 legs and not 4 legs', tool={'k': 'datatable', 'cols': ['can fly', 'cannot fly'], 'rows': ['animals'], 'data': [['?', '?']], 'answers': [3, 3], 'title': 'Sort the animals'}),
        dict(mode='point', prompt='Point to the children wearing a hat.', choices=[1, 2, 3, 4], at=[1, 3], answers=[1, 3], correct_when='Points to the 2 children with a hat (1st and 3rd); then the class lines up: hat and no hat'),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to all the big buttons.', correct_when='Points to the 3 big buttons', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'green', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red'}]}),
        dict(mode='point', prompt='Point to all the round buttons.', correct_when='Points to the 3 round buttons', tool={'k': 'shapes2d', 'shapes': ['circle', 'square'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to all the buttons with 2 holes.', correct_when='Points to the 3 buttons with 2 holes', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 2, 'color': 'red'}, {'kind': 'ball', 'n': 2, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
        dict(mode='build', prompt='Put 1 more counter in each hoop.', correct_when='Builds it: a red button in the red hoop; a button that is not red in the other hoop', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 2, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Sort them, then tell me your rule.', frame='I sorted by ___.', correct_when='Sorts by one rule and names it: any one way (color, size, shape or holes); then another way', tool={'k': 'objects', 'label': 'Buttons', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'yellow'}, {'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'blue', 'size': 'small'}]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_SAME = "Reteach the prerequisite: same and different: hold up 2 buttons. “Same color? Same size? Same shape?” Then find one more that is the same."
_ONE = "Reteach the prerequisite: sort by one rule: put out red and blue cubes. “Red ones here.” Children put every red cube in the red pot."
_RED4 = ["red button", "red button", "green button", "blue button", "yellow button"]
# a partly worked We Do 1 (the I Do 1 type): the buttons are sorted into red and not red, but 1 red button is still out; children put it in and say the rule
add_problem(L, "wedo", dict(prompt="Where does the last button go?",
                            svg=side(hoops_btns([("round4", RED), ("square2", RED)], [("round2", BLU), ("star2", YEL), ("square4", GRN)], w=300), btns([("heart2", RED, 1)], s=80), gap=30),
                            a="in the red hoop. “I sorted by color: red and not red.”",
                            notes="Partly worked: the buttons are sorted, red and not red. One red button is still out. Children put it in the red hoop and say: “I sorted by color.”"),
            dict(intro="In this problem we finish the last step.", point="The buttons are sorted by color: red and not red. The last button is red, so it goes with the red buttons.",
                 steps=["Point to the first hoop: all red.", "Point to the other hoop: not red.", "Children put the last button: red, so the red hoop.", "Say: “I sorted by color.”"],
                 say="“What is the same in this hoop? Where does the last button go?”", student="“I sorted by color: red and not red.”",
                 ell="Frame: “It is red. It goes here.”", tier2="Sort real buttons into 2 real hoops.",
                 watch="Putting it with the hearts or by shape. Response: “Look at this hoop. What is the same? Red. Is the last button red?”", stuck=_ONE,
                 tools=[_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1), ("green", 1, 1))]),
            _S(["Put 2 hoops on the floor: red buttons and not red buttons.", "Give a child the last button: red. Which hoop?"], ["Point to each button in a hoop: red, red.", "Draw a line from the last button to the red hoop."],
               "“Red goes with red. I sorted by color.”", [_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1), ("green", 1, 1))]),
            best=[_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1), ("green", 1, 1)), V(["red"], _RED4 + ["red button"])],
            tools=(_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1), ("green", 1, 1)), V(["red"], _RED4 + ["red button"])),
            nopencil=dict(mode='point', prompt='Point to where the last button goes.', choices=['left', 'right'], answer='left', at='left',
                          correct_when='Points to the red hoop (on the left): sorted by color', tool=_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1), ("green", 1, 1))), at=0)
# 3 ★ of one type in a row (circle all the ___ buttons: sort by one rule): big, round, and a new red; "2 holes" (★★) follows
_RB = [("round4", RED, 1), ("square2", BLU, 1), ("heart2", RED, 1), ("round2", YEL, 1), ("star2", RED, 1)]
add_problem(L, "youdo", dict(stars=1, prompt="Circle all the red buttons.", svg=_w(btngrid(_RB)), a="the 3 red buttons"),
            dict(intro="In this problem we find all the red buttons.", steps=["Look at each button.", "Is it red?", "Circle all 3 red buttons."],
                 point="★ Sort by color: all the red buttons go together.", tell="“Look at the color.”", ell="Frame: “This button is red.”",
                 tier2="Sort real buttons: red in a red pot.", watch="Circling the yellow button. Response: “Is it red? Find red.”", stuck=_ONE,
                 tools=[_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1))]),
            _S(["Put out 5 real buttons: 3 red, a blue, a yellow.", "Put each red one in a red pot."], ["Point to each button and say its color.", "Circle each red one."],
               "“Red, red, red: they go together.”", [_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1))]),
            best=[_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1)), V(["red"], ["red button", "red button", "red button", "blue button", "yellow button"])],
            tools=(_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1)), V(["red"], ["red button", "red button", "red button", "blue button", "yellow button"])),
            nopencil=dict(mode='point', prompt='Point to all the red buttons.', correct_when='Points to the 3 red buttons', tool=_B(("red", 3, 1), ("blue", 1, 1), ("yellow", 1, 1))), at=2)
fill_teacher(L, {
    "prereq": [(None, None), (None, _SAME)],
    "ido": [(None, _ONE), (None, "Reteach the prerequisite: big and small: hold a big ball and a small ball. “Which is big?” Then sort 4 real buttons: big, small.")],
    "wedo": [(None, None), (None, _SAME), (None, _SAME), (None, _ONE), (None, _ONE)],
    "youdo": [(None, "Reteach the prerequisite: big and small: put a big and a small button side by side. “Which is big?”"), (None, _SAME), (None, None), (None, _SAME), (None, _ONE)],
    "exit": [("“Sort the buttons. How did you sort?”", _ONE)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle all the ___ buttons" problems
