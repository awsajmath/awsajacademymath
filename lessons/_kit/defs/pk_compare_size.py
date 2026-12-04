"""PK4 · Compare size (Block 2, W03).
Sources: WRM Reception Autumn Block 2 (Talk about measure and pattern) Step 1: the teaching slides (a small bear and a big
bear: "This bear is small/big.", "The big bear needs the big plate / spoon / cup / cake"; fill a picnic basket with items of
two sizes and match them to the bears), the step page (key questions, sentence stems, adult-led activities: teddy bears'
picnic, ribbons longer and shorter, wrapping objects, big and little houses, tall and short towers) and its Guide D
teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b1 import (one, choose, frame, side, stack, row, match, bigsmall, tower, ribbon, row, lined, _w, V, RED, BLU, YEL, GRN)
from defs._pk_a import pkpic, lettered
import svg


def bears(item=None, s_big=170, s_small=80):
    """the small bear and the big bear, each with an item of its size beside it (item=None: bears only)."""
    a = one("teddy", s_small)
    b = one("teddy", s_big)
    if item:
        a = side(a, one(item, s_small * 0.6), gap=10, valign="bottom")
        b = side(b, one(item, s_big * 0.55), gap=10, valign="bottom")
    return side(a, b, gap=70, valign="bottom")


def two_items(kind, big=130, small=60, gap=60, swap=False, col=None):
    a, b = one(kind, big, col), one(kind, small, col)
    return side(*((b, a) if swap else (a, b)), gap=gap, valign="bottom")


L = dict(
    id="PK_Compare_size", warm_h=30, check_h=46,
    tools=["unitmeasure", "objects"],
    grade="PK4",
    title="Compare size",
    ican="I can find the big one and the small one.",
    ccss="K.MD.A.2",
    wrm="WRM Reception · Autumn Block 2 · Step 1",
    warm_domains=["Compare amounts", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the set with more.{V(_w(lettered(frame(row(["star"] * 4, s=50, gap=12), pad=8), frame(row(["star"], s=50), pad=8), gap=14, vertical=True)))}', a="the 4 stars (top)", slide="Circle the set with more."),
             high=dict(q=f'Circle the set with more.{V(_w(lettered(frame(row(["star"] * 4, s=50, gap=12), pad=8), frame(row(["star"], s=50), pad=8), gap=14, vertical=True)))}', a="the 4 stars (top)", slide="Circle the set with more.")),
        dict(low=dict(q=f'Circle the odd one out.{V(_w(row(["apple", "apple", "car", "apple"], s=64, gap=20)))}', a="the car", slide="Circle the odd one out."),
             high=dict(q=f'Circle the odd one out.{V(_w(row(["apple", "apple", "car", "apple"], s=64, gap=20)))}', a="the car", slide="Circle the odd one out.")),
    ],
    prereq=[
        dict(q=f'Show me: the same or different?{V(two_items("ball", 120, 120, gap=60))}', a="the same", slide="Show me: the same or different?"),
        dict(q=f'Show me the big one.{V(two_items("ball", 140, 60, swap=True))}', a="the big ball (right)", slide="Show me the big one."),
    ],
    intro=dict(
        vocab=[("big", "large, takes a lot of space"), ("small", "little, takes not much space"), ("tall / short", "how high something is")],
        svg=bears(s_big=150, s_small=70),
        rule="Put them side by side. Look: which is bigger?",
        stem="The ___ is bigger than the ___.",
    ),
    ido=[
        dict(prompt="This bear is small. This bear is big.", svg=bears(),
             a="the left bear is small; the right bear is big",
             notes="Show a small teddy and a big teddy side by side. SAY: 'This bear is small. This bear is big.' "
                   "All say: 'The big bear is bigger than the small bear.' Children show big arms and small hands."),
        dict(prompt="Which plate is for the big bear?", svg=stack(two_items("plate", 120, 60, gap=80), bears(), gap=20),
             a="the big plate",
             notes="Unpack the picnic basket. Hold up the two plates. ASK: 'Which plate does the big bear need?' SAY: 'The big bear needs the big plate. The small bear needs the small plate.'"),
    ],
    wedo=[
        dict(prompt="Which cup is for the small bear?", svg=stack(two_items("mug", 110, 50, gap=80), bears(), gap=20),
             a="the small cup",
             notes="ASK: 'Which cup does the small bear need?' A child gives it to the small bear. All say: 'The small bear needs the small cup.'"),
        dict(prompt="Which spoon is for the big bear?", svg=stack(two_items("spoon", 50, 120, gap=80), bears(), gap=20),
             a="the big spoon (right)",
             notes="ASK: 'Which spoon is bigger?' A child gives it to the big bear. SAY: 'The big spoon is bigger than the small spoon.'"),
        dict(prompt="Which tower is taller?", svg=side(tower(6, 44, RED), tower(3, 44, BLU), gap=80, valign="bottom"),
             a="the red tower is taller; the blue tower is shorter",
             notes="Build two cube towers. Stand them side by side on the table. ASK: 'Which tower is taller?' SAY: 'The red tower is taller than the blue tower.'"),
        dict(prompt="Which ribbon is longer?", svg=stack(ribbon(380, RED), side(ribbon(180, BLU), svg._svg(200, 34, ""), gap=0), gap=30),
             a="the red ribbon is longer",
             notes="Lay two ribbons on the floor, ends lined up. ASK: 'Which ribbon is longer?' SAY: 'Line up the ends. The red ribbon is longer.' "
                   "Children find a partner with a longer or shorter ribbon."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the big ball.", svg=_w(two_items("ball", 70, 150, swap=False)),
             a="the big ball (right)"),
        dict(stars=1, prompt="Circle the small camel.", svg=_w(two_items("camel", 160, 80, gap=60)),
             a="the small camel (right)"),
        dict(stars=2, prompt="Match each bear to its cup. Draw a line.", svg=match([one("teddy", 140), one("teddy", 70)], [one("mug", 40), one("mug", 90)], gap=50),
             a="the big bear to the big cup; the small bear to the small cup"),
        dict(stars=3, prompt="Circle the tall tower.", svg=_w(side(tower(2, 44, GRN), tower(6, 44, YEL), tower(3, 44, RED), gap=60, valign="bottom")),
             a="the yellow tower (middle)"),
    ],
    exit=[
        dict(wide=True, prompt="Show the bigger one. Show the smaller one. Say: “The ___ is bigger than the ___.”", svg=two_items("apple", 160, 70, gap=100), work="",
             a="the left apple is bigger; the right apple is smaller"),
    ],
)
L["warm4"] = [dict(L["warm"][0]["low"], strand="Compare amounts", when="last week"), dict(L["warm"][1]["high"], strand="Sorting", when="last week")]
L["student_intro"] = "In this lesson we will find the big one and the small one."
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 2 · Step 1 · Compare size"
L["guide_url"] = "https://drive.google.com/file/d/16BYjCqlP8T6n8IQa8zbPEwyPlQT3ShkI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We compare size by looking side by side. Children say: “The ___ is bigger than the ___.”</p>
<div class="dnm"><b>Do not miss:</b> put the two objects close together. Then use tall/short and long/short.</div>
<h4>Key model</h4><p>A small bear and a big bear at a picnic: big plate for the big bear.</p>
<h4>Avoid</h4><p>Measuring with units. Objects close in size.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes from last week: compare amounts, odd one out. Read each prompt aloud.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Same or different: two balls.</li><li>Show me the big one.</li></ul>
<div class="dnm"><b>Gate:</b> if a child does not know “big”, point and name with two very different objects.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>big</b> = large</li><li><b>small</b> = little</li><li><b>tall / short</b> = how high</li></ul>
<h4>Teacher words</h4><ul><li>“Which is bigger? Which is smaller?”</li><li>“Which is taller? Which is longer?”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Put them side by side, look, say the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A small bear and a big bear.</li><li>The big bear needs the big plate.</li><li>Say: “The big plate is bigger than the small plate.”</li></ol>
<h4>Watch for</h4><ul><li><b>Says “big” for the one that is closer:</b> “Put them side by side.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Teddy bears' picnic (cup, spoon), tall and short towers, long and short ribbons.</p>
<h4>Watch for</h4><ul><li><b>Compares ribbons without lining up the ends:</b> “Line up the ends first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Check every child's first ★ problem within 2 minutes. Big and small objects on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: circle the big one, circle the small one. Leave the ★★★ towers until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, point and say)</h4><ul><li>Child points to the bigger apple, then the smaller: “The ___ is bigger than the ___.”</li><li>If time: “Which cup is for the small bear?”</li></ul>
<h4>Show call</h4><p>Hold up a long and a short pencil. “Which is longer? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The ___ is bigger than the ___.” “The ___ is taller than the ___.” “The ___ is longer than the ___.”</p><h4>Support</h4><p>Real objects side by side before the pictures.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 2 Step 1 slides and adult-led ideas (teddy bears' picnic, ribbons, wrapping, building). Materials: a big and a small teddy, picnic items in 2 sizes, cubes, ribbons.</p>""",
}
L["warm_guide"] = _gd(intro="We start with more and the odd one out.", point="Warm-up is review: compare amounts and sorting from last week.",
                      ell="Say “more” and “odd one out”, children repeat.", tier2="Line up counters for each set.",
                      watch="Circling the set of 1 (a big star). Response: “Which set has a lot?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Look at the 2 balls. Same or different?", steps=["Look at both balls.", "Say: “They are the same.”"],
        point="Same means they match in every way we look at: same size, same color, same shape.", say="“Are these the same or different? How do you know?”", ell="Gesture: hands together for same.",
        tier2="Hold 2 real balls side by side.", watch="Saying “different”. Response: “Check: same size? Same color? Same shape? Then they are the same.”"),
    _gd(intro="Look at the 2 balls. Show me the big one.", steps=["Look at both balls.", "Touch the big one."],
        point="Big takes up a lot of space. Put them side by side to see which is bigger.", say="“Show me the big one. How do you know?”", ell="Gesture: big arms.", tier2="Use a beach ball and a tennis ball.",
        watch="Touching the small ball. Response: “Big like this (arms wide). Put them side by side. Which one?”", stuck="Gate: point and name big and small with very different objects."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find the big one and the small one.", point="Put them side by side. Look: which is bigger?",
                       ell="Pre-teach 3 words: big (arms wide), small (fingers close), tall/short (hand high, hand low).",
                       student="“The ___ is bigger than the ___.” Rehearse: choral, partner, on your own.",
                       tier2="Use real objects side by side, very different in size.",
                       watch="Mixing up big and tall. Response: “Tall is how high. Big is all of it.”")
for p, g in zip(L["ido"], [
    _gd(intro="Look at the 2 bears.", steps=["Put the bears side by side.", "Say: “This bear is small.”", "Say: “This bear is big.”"],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}], "label": "Picture counters: small bear, big bear"}], point="Big and small: we compare them side by side. One bear takes up more space, so it is big.", say="“This bear is small. This bear is big. How can we tell?”", student="“The big bear is bigger than the small bear.”",
        ell="Gesture big and small with each word.", tier2="Use real teddies.", watch="Calling the big bear “tall” only. Response: “Yes, tall, and big all round: it takes more space.”"),
    _gd(intro="The bears have a picnic. Which plate is for the big bear?", steps=["Look at the 2 plates.", "Find the big plate.", "Give it to the big bear."],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "cup", "n": 1, "color": "blue"}, {"kind": "cup", "n": 1, "color": "blue", "size": "small"}], "label": "Picture counters: bears and plates"}], point="Match by size: the big bear needs the big plate, because it is big enough for him.", say="“The big bear needs the big plate. Why?”", student="“The big bear needs the big plate.”",
        ell="Frame: “The big bear needs the big ___.”", tier2="Use real plates.", watch="Giving the small plate. Response: “Is it big enough for the big bear? Put them side by side.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Which cup is for the small bear?", steps=["Look at the 2 cups.", "Find the small cup.", "Give it to the small bear."],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "cup", "n": 1, "color": "red"}, {"kind": "cup", "n": 1, "color": "red", "size": "small"}], "label": "Picture counters: bears and cups"}], point="Match small to small: the small cup fits the small bear.", say="“Which cup does the small bear need? Why?”", student="“The small bear needs the small cup.”",
        ell="Frame: “The small bear needs the small ___.”", tier2="Use real cups.", watch="Choosing the big cup. Response: “Is it small? Put the cups side by side. Which is small?”"),
    _gd(intro="Which spoon is for the big bear?", steps=["Put the spoons side by side.", "Find the big spoon.", "Say: “The big spoon is bigger.”"],
        tools=[{"k": "objects", "items": [{"kind": "spoon", "n": 1, "color": "purple", "size": "small"}, {"kind": "spoon", "n": 1, "color": "purple"}], "label": "Picture counters: small spoon, big spoon"}], point="Compare two spoons side by side: the one that takes more space is bigger.", say="“Which spoon is bigger? How do you know?”", student="“The big spoon is bigger than the small spoon.”",
        ell="Frame: “The ___ is bigger than the ___.”", tier2="Use real spoons.", watch="Pointing to the left spoon first. Response: “Look at both, side by side. Which is bigger?”"),
    _gd(intro="Look at the 2 towers.", steps=["Stand them side by side.", "Look at the tops.", "Say: “The red tower is taller.”"],
        tools=[{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "red tower", "len": 6, "color": "red"}, {"name": "blue tower", "len": 3, "color": "blue"}]}], point="For height we say taller and shorter. Stand both on the floor; the higher top is taller.", say="“Which tower is taller? How do you know?”", student="“The red tower is taller than the blue tower.”",
        ell="Gesture: hand high for tall, low for short.", tier2="Build real cube towers.", watch="Saying “bigger”. Response: “Yes. For height we say taller: it reaches up higher.”"),
    _gd(intro="Look at the 2 ribbons.", steps=["Line up the ends.", "Look at the other ends.", "Say: “The red ribbon is longer.”"],
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "red ribbon", "len": 10, "color": "red"}, {"name": "blue ribbon", "len": 5, "color": "blue"}]}], point="For length we say longer and shorter. Start at the same place; the one that goes further is longer.", say="“Which ribbon is longer? How do you know?”", student="“The red ribbon is longer than the blue ribbon.”",
        ell="Gesture: hands apart for long.", tier2="Use real ribbons on the floor.", watch="Ends not lined up. Response: “Start at the same place, so it is fair. Then look at the other end.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Look at the 2 balls. Find the big ball.", steps=["Look at both balls.", "Find the big one.", "Circle it."],
        tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "color": "red", "size": "small"}, {"kind": "ball", "n": 1, "color": "red"}], "label": "Picture counters: small ball, big ball"}], point="★ The big ball takes up more space.", ell="Frame: “This ball is big.”", tier2="Hold a real big ball.",
        tell="“Big like this (arms wide).”", watch="Circling the small ball. Response: “Big or small? Which takes up more space?”"),
    _gd(intro="Look at the 2 camels. Find the small camel.", steps=["Look at both camels.", "Find the small one.", "Circle it."],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}], "label": "Picture counters: big and small (the camels)"}], point="★ The small camel takes up less space.", ell="Frame: “This camel is small.”", tier2="Use toy animals in 2 sizes.",
        tell="“Small like this (fingers close).”", watch="Circling the big camel. Response: “Small or big? Which takes up less space?”"),
    _gd(intro="Each bear needs a cup.", steps=["Find the big bear.", "Draw a line to the big cup.", "Do the small bear."],
        tools=[{"k": "objects", "items": [{"kind": "teddy", "n": 1, "color": "brown"}, {"kind": "teddy", "n": 1, "color": "brown", "size": "small"}, {"kind": "cup", "n": 1, "color": "red", "size": "small"}, {"kind": "cup", "n": 1, "color": "red"}], "label": "Picture counters: bears and cups"}], point="★★ Match by size: a big bear needs a big cup; a small bear needs a small cup.", ell="Frame: “The big bear needs the big cup.”", tier2="Use real teddies and cups.",
        tell="“Big with big. Small with small.”", watch="Crossing the lines wrong. Response: “Is that cup big? Does it go with the big bear?”"),
    _gd(intro="Look at the 3 towers. Find the tall tower.", steps=["Look at the tops.", "Find the highest one.", "Circle it."],
        tools=[{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "green tower", "len": 2, "color": "green"}, {"name": "yellow tower", "len": 6, "color": "yellow"}, {"name": "red tower", "len": 3, "color": "red"}]}], point="★★★ The tallest of 3 reaches up highest. Compare the tops.", ell="Frame: “This tower is tall.”", tier2="Build the 3 towers with cubes.",
        tell="“Tall goes up high.”", watch="Circling the middle-sized red tower. Response: “Look at the tops. Which goes highest?”",
        reveals="Compares height. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Look at the 2 apples.", steps=["Show the bigger apple.", "Show the smaller apple.", "Say: “The big apple is bigger than the small apple.”"],
        tools=[{"k": "objects", "items": [{"kind": "apple", "n": 1, "color": "red"}, {"kind": "apple", "n": 1, "color": "red", "size": "small"}], "label": "Picture counters: big apple, small apple"}], point="Compare size side by side and say the stem; if one is bigger, the other is smaller.", reveals="Points to bigger and smaller and says the stem.",
        ell="Frame: “The ___ is bigger than the ___.”", tier2="Allow real apples.",
        watch="Mixing up bigger and smaller. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.fingers(2), w.same("star", ["star", "balloon", "fish"]), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): intro + pre-loaded tools + Visual / concrete support card on every problem; warm4_guides
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    """cards: {section: [(tools, support), ...]}; adds tools at the top (if the note has none) and the support card."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, sup) in zip(L[sec], lst):
            g = str(p.get("guide", ""))
            head = _gd26(tools=tools) if tools and "gtools" not in g else ""
            p["guide"] = head + g + _gd26(support=sup)


import re as _re, json as _json, html as _html


def _tl(sec, i):
    """the tools already on this problem's note (pre-loaded above), reused for its support card."""
    m = _re.search(r'class="gtools" data-tools="([^"]*)"', str(L[sec][i]["guide"]))
    return _json.loads(_html.unescape(m.group(1))) if m else []


OBJ = lambda *its: {"k": "objects", "items": [dict(kind=k, n=1, color=c, **({"size": "small"} if sz == "s" else {})) for k, c, sz in its]}
SIDE = "Put them side by side."
_add26(L, {
    "prereq": [
        ([OBJ(("ball", "red", "b"), ("ball", "red", "b"))],
         _S(["Hold 2 balls that match.", "Check: same size, same color, same shape."], ["Draw round one ball.", "Put the other ball in the drawing: it fits."],
            "“Same size, same color, same shape: the same.”", [OBJ(("ball", "red", "b"), ("ball", "red", "b"))])),
        ([OBJ(("ball", "red", "s"), ("ball", "red", "b"))],
         _S(["Hold a small ball and a big ball.", SIDE, "Touch the one that takes more space."], ["Draw round both balls.", "Point to the bigger drawing."],
            "“The big ball takes up more space.”", [OBJ(("ball", "red", "s"), ("ball", "red", "b"))])),
    ],
    "ido": [
        (None, _S(["Stand a small and a big teddy " + "side by side.", "Hold your arms wide for big, hands close for small."], ["Draw round both teddies.", "Point to the bigger drawing."],
                  "“This bear is small. This bear is big.”", _tl("ido", 0))),
        (None, _S(["Put a big and a small plate in front of the bears.", "Put the big plate next to the big bear: it fits."], ["Draw a line from the big bear to the big plate.", "Draw a line from the small bear to the small plate."],
                  "“Big with big. The big bear needs the big plate.”", _tl("ido", 1))),
    ],
    "wedo": [
        (None, _S(["Put a big and a small cup in front of the bears.", "Give the small cup to the small bear."], ["Draw a line from the small bear to the small cup."],
                  "“Small with small. The small bear needs the small cup.”", _tl("wedo", 0))),
        (None, _S(["Lay 2 spoons " + "side by side.", "Find the one that takes more space. Give it to the big bear."], ["Draw round both spoons.", "Circle the bigger drawing."],
                  "“The big spoon is bigger than the small spoon.”", _tl("wedo", 1))),
        (None, _S(["Build towers of 6 and 3 cubes.", "Stand them on the table. Look at the tops."], ["Draw both towers.", "Count the cubes: 6 and 3."],
                  "“6 cubes reaches higher. The red tower is taller.”", _tl("wedo", 2))),
        (None, _S(["Lay 2 ribbons on the floor.", "Line up the ends. Look at the other ends."], ["Draw a start line.", "Draw both ribbons from it. Circle the longer one."],
                  "“Same start. The red ribbon goes further: longer.”", _tl("wedo", 3))),
    ],
    "youdo": [
        (None, _S(["Hold a small ball and a big ball.", SIDE], ["Draw round both balls.", "Circle the bigger drawing."], "“The big ball takes up more space.”", _tl("youdo", 0))),
        (None, _S(["Stand a big and a small toy animal " + "side by side.", "Touch the one that takes less space."], ["Draw round both.", "Circle the smaller drawing."],
                  "“The small camel takes up less space.”", _tl("youdo", 1))),
        (None, _S(["Give a big and a small teddy a cup each.", "Big cup to the big bear, small cup to the small bear."], ["Draw a line big to big.", "Draw a line small to small."],
                  "“Big with big. Small with small.”", _tl("youdo", 2))),
        (None, _S(["Build towers of 2, 6 and 3 cubes.", "Lay a book on each top. The highest book is the tall tower."], ["Draw a line across the highest top.", "Circle the tower that touches it."],
                  "“6 cubes reaches highest. The yellow tower is tall.”", _tl("youdo", 3))),
    ],
    "exit": [
        (None, _S(["Give the child a big and a small apple.", SIDE, "Point to the bigger, then the smaller."], ["Draw round both apples.", "Point to the bigger drawing."],
                  "“The big apple is bigger than the small apple.”", _tl("exit", 0))),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the fingers.", steps=["Touch each finger.", "Count: 1, 2.", "Say 2."],
          point="One number for each finger. The last number is how many: 2.", ell="Frame: “There are 2 fingers.”", tier2="Show 2 fingers and count them together.",
          watch="Saying 3. Response: “Touch each finger once.”", tools=[{"k": "fingers", "n": 2, "hide": True}],
          support=_S(["Hold up 2 fingers.", "Touch each one and count: 1, 2."], ["Draw 2 dots.", "Tick each dot as you count."],
                     "“The last number tells how many: 2.”", [{"k": "fingers", "n": 2}, {"k": "dotcards", "n": 2}])),
    _gd26(intro="In this box we find the one that is the same.", steps=["Look at the star at the top.", "Look at the 3 pictures.", "Circle the star."],
          point="The same means it looks just like it: same shape, same kind.", ell="Frame: “This is the same. It is a star.”", tier2="Hold up a real star shape to match.",
          watch="Circling the fish. Response: “Is it a star? Look at its points.”", tools=[OBJ(("star", "yellow", "b"), ("fish", "orange", "b"), ("star", "yellow", "b"))],
          support=_S(["Put a star card next to a star, a balloon and a fish.", "Find the one that looks just like it."], ["Draw a line from the star to the same star.", "Cross out the others."],
                     "“Same shape, same kind: it matches.”", [OBJ(("star", "yellow", "b"), ("fish", "orange", "b"), ("star", "yellow", "b"))])),
    _gd26(intro="In this box we find the set with more.", steps=["Count each set: 4 and 1.", "Find the set with a lot.", "Circle the 4 stars."],
          point="More means a bigger number. Match the stars one to one: the set with some left over has more.", ell="Frame: “4 is more than 1.”", tier2="Line up counters for each set.",
          watch="Circling the 1 star. Response: “Which set has a lot?”", tools=[{"k": "compare", "a": 4, "b": 1}],
          support=_S(["Put 4 counters in one row and 1 under it.", "Match one to one: 3 are left over."], ["Draw lines from each star to a star.", "The set with stars left over has more."],
                     "“4 is more than 1.”", [{"k": "compare", "a": 4, "b": 1}, OBJ(("star", "yellow", "b"), ("star", "yellow", "b"), ("star", "yellow", "b"), ("star", "yellow", "b"))])),
    _gd26(intro="In this box we find the odd one out.", steps=["Say each picture: apple, apple, car, apple.", "Find the one that is not like the others.", "Circle the car."],
          point="The odd one out does not belong: 3 are apples, 1 is a car.", ell="Frame: “The car is the odd one out.”", tier2="Sort real apples and a toy car.",
          watch="Circling an apple. Response: “Are the others apples? Which one is not?”", tools=[OBJ(("apple", "red", "b"), ("apple", "red", "b"), ("car", "blue", "b"), ("apple", "red", "b"))],
          support=_S(["Put 3 apples and 1 toy car on a tray.", "Sort: apples in a hoop. The car is left out."], ["Draw a ring round the apples.", "The one outside is the odd one out."],
                     "“3 apples and a car. The car does not belong.”", [OBJ(("apple", "red", "b"), ("apple", "red", "b"), ("car", "blue", "b"), ("apple", "red", "b"))])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_O = lambda lab, *it: dict(b.OBI(*[(i[0], 1, i[1]) for i in it]), label=lab, items=[dict({"kind": i[0], "n": 1, "color": i[1]}, **({"size": "small"} if len(i) > 2 else {})) for i in it])
_BS = lambda big, small: b.SORT([f"big {big}", f"small {small}"], ["big", "small"], answers=["big", "small"])
_UH = lambda *it: b.UM(*it, mode="height", unit="cubes", units=True)
set_best(L, {
    "warm": [
        [b.FG(2, hide=True), b.DC(2, "dice"), b.FD(2, "fingers")],
        [_O("Picture counters", ("star", "yellow"), ("fish", "orange"), ("star", "yellow")), b.SORT(["star", "balloon", "fish"], ["the same as star", "not the same"], answers=["the same as star", "not the same", "not the same"])],
        [b.ML(4, 1, "star", "star"), b.CMP(4, 1), b.CT(4, 1)],
        [_O("Picture counters", ("apple", "red"), ("apple", "red"), ("car", "blue"), ("apple", "red")), b.SORT(["apple", "apple", "car", "apple"], ["apples", "odd one out"], answers=["apples", "apples", "odd one out", "apples"])],
    ],
    "prereq": [
        [_O("Picture counters: the same?", ("ball", "red"), ("ball", "red")), b.ML(1, 1, "ball", "ball")],
        [_O("Picture counters: small ball, big ball", ("ball", "red", "s"), ("ball", "red")), _UH(("small ball", 3, "red"), ("big ball", 6, "red"))],
    ],
    "ido": [
        [_O("Picture counters: small bear, big bear", ("teddy", "brown", "s"), ("teddy", "brown")), _UH(("small bear", 3, "brown"), ("big bear", 7, "brown")), _BS("bear", "bear")],
        [_O("Picture counters: bears and plates", ("teddy", "brown", "s"), ("teddy", "brown"), ("cup", "blue"), ("cup", "blue", "s")),
         b.SORT(["big plate", "small plate"], ["big bear", "small bear"], answers=["big bear", "small bear"])],
    ],
    "wedo": [
        [_O("Picture counters: bears and cups", ("teddy", "brown", "s"), ("teddy", "brown"), ("cup", "red"), ("cup", "red", "s")),
         b.SORT(["big cup", "small cup"], ["big bear", "small bear"], answers=["big bear", "small bear"])],
        [_O("Picture counters: small spoon, big spoon", ("spoon", "purple", "s"), ("spoon", "purple")), b.UM(("small spoon", 3, "purple"), ("big spoon", 6, "purple"))],
        [_UH(("red tower", 6, "red"), ("blue tower", 3, "blue")), b.CT(6, 3), b.ML(6, 3, mode="towers")],
        [b.UM(("red ribbon", 10, "red"), ("blue ribbon", 5, "blue")), b.ML(10, 5, mode="lengths"), b.CT(10, 5)],
    ],
    "youdo": [
        [_O("Picture counters: small ball, big ball", ("ball", "red", "s"), ("ball", "red")), _UH(("small ball", 3, "red"), ("big ball", 6, "red"))],
        [_O("Picture counters: big and small (the camels)", ("teddy", "brown"), ("teddy", "brown", "s")), _UH(("big camel", 7, "brown"), ("small camel", 3, "brown"))],
        [_O("Picture counters: bears and cups", ("teddy", "brown"), ("teddy", "brown", "s"), ("cup", "red", "s"), ("cup", "red")),
         b.SORT(["big cup", "small cup"], ["big bear", "small bear"], answers=["big bear", "small bear"])],
        [_UH(("green tower", 2, "green"), ("yellow tower", 6, "yellow"), ("red tower", 3, "red")), b.CT(2, 6, 3)],
    ],
    "exit": [
        [_O("Picture counters: big apple, small apple", ("apple", "red"), ("apple", "red", "s")), _UH(("big apple", 6, "red"), ("small apple", 3, "red")), _BS("apple", "apple")],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(2), b.DC(2, "dice")), (_O("Picture counters", ("star", "yellow"), ("fish", "orange"), ("star", "yellow")), b.ML(1, 1, "star", "star")),
             (b.ML(4, 1, "counter", "counter"), b.ML(4, 1, "star", "star")),
             (_O("Picture counters", ("apple", "red"), ("apple", "red"), ("car", "blue"), ("apple", "red")), b.SORT(["apple", "apple", "car", "apple"], ["apples", "odd one out"], answers=["apples", "apples", "odd one out", "apples"]))],
    "prereq": [(_O("Picture counters: the same?", ("ball", "red"), ("ball", "red")), b.ML(1, 1, "ball", "ball")),
               (_O("Picture counters: small ball, big ball", ("ball", "red", "s"), ("ball", "red")), _UH(("small ball", 3, "red"), ("big ball", 6, "red")))],
    "ido": [(_O("Picture counters: small bear, big bear", ("teddy", "brown", "s"), ("teddy", "brown")), _UH(("small bear", 3, "brown"), ("big bear", 7, "brown"))),
            (_O("Picture counters: bears and plates", ("teddy", "brown", "s"), ("teddy", "brown"), ("cup", "blue"), ("cup", "blue", "s")), b.SORT(["big plate", "small plate"], ["big bear", "small bear"], answers=["big bear", "small bear"]))],
    "wedo": [(_O("Picture counters: bears and cups", ("teddy", "brown", "s"), ("teddy", "brown"), ("cup", "red"), ("cup", "red", "s")), b.SORT(["big cup", "small cup"], ["big bear", "small bear"], answers=["big bear", "small bear"])),
             (_O("Picture counters: small spoon, big spoon", ("spoon", "purple", "s"), ("spoon", "purple")), b.UM(("small spoon", 3, "purple"), ("big spoon", 6, "purple"))),
             (b.CT(6, 3), _UH(("red tower", 6, "red"), ("blue tower", 3, "blue"))), (b.UM(("red ribbon", 10, "red"), ("blue ribbon", 5, "blue")), b.ML(10, 5, mode="lengths"))],
    "youdo": [(_O("Picture counters: small ball, big ball", ("ball", "red", "s"), ("ball", "red")), _UH(("small ball", 3, "red"), ("big ball", 6, "red"))),
              (_O("Picture counters: big and small (the camels)", ("teddy", "brown"), ("teddy", "brown", "s")), _UH(("big camel", 7, "brown"), ("small camel", 3, "brown"))),
              (_O("Picture counters: bears and cups", ("teddy", "brown"), ("teddy", "brown", "s"), ("cup", "red", "s"), ("cup", "red")), b.SORT(["big cup", "small cup"], ["big bear", "small bear"], answers=["big bear", "small bear"])),
              (b.CT(2, 6, 3), _UH(("green tower", 2, "green"), ("yellow tower", 6, "yellow"), ("red tower", 3, "red")))],
    "exit": [(_O("Picture counters: big apple, small apple", ("apple", "red"), ("apple", "red", "s")), _UH(("big apple", 6, "red"), ("small apple", 3, "red")))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fingers', 'n': 2, 'hide': True}),
        dict(mode='point', prompt='Point to the one that is the same.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the star (on the left)', tool={'k': 'objects', 'items': [{'kind': 'star', 'n': 1, 'color': 'yellow'}, {'kind': 'fish', 'n': 1, 'color': 'orange'}, {'kind': 'star', 'n': 1, 'color': 'yellow'}], 'label': 'Picture counters'}),
        dict(mode='point', prompt='Point to the set with more.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the 4 stars (top)', tool={'k': 'matchline', 'a': 4, 'b': 1, 'kind_a': 'star', 'kind_b': 'star'}),
        dict(mode='point', prompt='Point to the odd one out.', correct_when='Points to the car', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'car', 'n': 1, 'color': 'blue'}, {'kind': 'apple', 'n': 1, 'color': 'red'}], 'label': 'Picture counters'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='word', prompt='Show the same card or the different card.', choices=['same', 'different'], answer='same', correct_when='Shows same: the same', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red'}, {'kind': 'ball', 'n': 1, 'color': 'red'}], 'label': 'Picture counters: the same?'}),
        dict(mode='build', prompt='Show me the big one.', correct_when='Builds it: the big ball (right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red'}], 'label': 'Picture counters: small ball, big ball'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to show your answer.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left bear is small; the right bear is big', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}], 'label': 'Picture counters: small bear, big bear'}),
        dict(mode='point', prompt='Point to the plate that is for the big bear.', correct_when='Points to the big plate', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'cup', 'n': 1, 'color': 'blue'}, {'kind': 'cup', 'n': 1, 'color': 'blue', 'size': 'small'}], 'label': 'Picture counters: bears and plates'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cup that is for the small bear.', correct_when='Points to the small cup', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}, {'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'cup', 'n': 1, 'color': 'red'}, {'kind': 'cup', 'n': 1, 'color': 'red', 'size': 'small'}], 'label': 'Picture counters: bears and cups'}),
        dict(mode='point', prompt='Point to the spoon that is for the big bear.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big spoon (right)', tool={'k': 'objects', 'items': [{'kind': 'spoon', 'n': 1, 'color': 'purple', 'size': 'small'}, {'kind': 'spoon', 'n': 1, 'color': 'purple'}], 'label': 'Picture counters: small spoon, big spoon'}),
        dict(mode='point', prompt='Point to the tower that is taller.', correct_when='Points to the red tower is taller; the blue tower is shorter', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red tower', 'len': 6, 'color': 'red'}, {'name': 'blue tower', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
        dict(mode='point', prompt='Point to the ribbon that is longer.', correct_when='Points to the red ribbon is longer', tool={'k': 'unitmeasure', 'items': [{'name': 'red ribbon', 'len': 10, 'color': 'red'}, {'name': 'blue ribbon', 'len': 5, 'color': 'blue'}]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the big ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big ball (right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'ball', 'n': 1, 'color': 'red'}], 'label': 'Picture counters: small ball, big ball'}),
        dict(mode='point', prompt='Point to the small camel.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the small camel (right)', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}], 'label': 'Picture counters: big and small (the camels)'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['big bear', 'big cup'], ['small bear', 'small cup']], correct_when='Moves or points each one to its match: big bear to big cup; small bear to small cup', tool={'k': 'objects', 'items': [{'kind': 'teddy', 'n': 1, 'color': 'brown'}, {'kind': 'teddy', 'n': 1, 'color': 'brown', 'size': 'small'}, {'kind': 'cup', 'n': 1, 'color': 'red', 'size': 'small'}, {'kind': 'cup', 'n': 1, 'color': 'red'}], 'label': 'Picture counters: bears and cups'}),
        dict(mode='point', prompt='Point to the tall tower.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the yellow tower (middle)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'green tower', 'len': 2, 'color': 'green'}, {'name': 'yellow tower', 'len': 6, 'color': 'yellow'}, {'name': 'red tower', 'len': 3, 'color': 'red'}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to show your answer.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the left apple is bigger; the right apple is smaller', tool={'k': 'objects', 'items': [{'kind': 'apple', 'n': 1, 'color': 'red'}, {'kind': 'apple', 'n': 1, 'color': 'red', 'size': 'small'}], 'label': 'Picture counters: big apple, small apple'}),
    ],
})
