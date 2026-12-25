"""PK4 · Composition of 1 - 5 (Block 5 Step 7). Title as the site spells it.
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 7: the teaching slides (How many beanbags can you see? 5;
children throw beanbags at a hoop: How many landed inside? How many outside? The whole is ___; beanbags and a hoop to
explore numbers 1 to 5), the step page (notes and guidance, key questions, sentence stems, adult-led activities:
number shapes, Anno's Counting Book, beanbags and a hoop, Five Little Teddy Bears hidden under a blanket) and its Guide D
teaching guide. All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, row, hoop, ff2, train, boxshapes, numcards, line_of, blanket, guide,
                         WARM_GUIDE, attach, A)

PALE = "#fffdf7"
NC = lambda nums=(1, 2, 3, 4, 5): numcards(list(nums), w=56, h=66, fs=44, gap=12)

L = dict(
    id="PK_Composition_of_1_5", warm_h=30, check_h=46,
    tools=["partwhole", "tenframe", "counters", "fingers"],
    grade="PK4",
    title="Composition of 1 - 5",
    ican="I can find the parts of numbers to 5.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Autumn Block 5 · Step 7",
    student_intro="In this lesson we will find the parts of numbers to 5.",
    warm4=[
        dict(q=f'<p>Circle the shape with no corners.</p>{V(boxshapes([("triangle", None, 0), ("circle", None, 0), ("tri_right", "#ffd84a", 0)], s=90))}',
             a="the circle (middle)", slide="Circle the shape with no corners.", strand="Shapes", when="last month"),
        dict(q=f'<p>Count the balls. Circle the number.</p>{V(stack(line_of("ball", 4, s=70, gap=20), NC((3, 4, 5)), gap=18))}',
             a="4", slide="Count the balls. Circle the number.", strand="Numbers to 5", when="last week"),
    ],
    prereq=[
        dict(q=f'Count the red counters.{V(ff2(3, 2, s=80).replace('fill="white"', 'fill="#fffdf7"'))}', a="3", slide="Count the red counters."),
        dict(q=f'Touch and count the beanbags.{V(row(["beanbag"] * 4, s=70, gap=24))}', a="4", slide="Touch and count the beanbags."),
    ],
    intro=dict(
        vocab=[("part", "some of them"), ("whole", "all of them"), ("inside", "in the hoop")],
        svg=hoop(3, 2, s=50, w=240, h=130),
        rule="The parts make the whole.",
        stem="___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="5 beanbags. How many are inside the hoop? How many are outside?", svg=hoop(3, 2, s=70, w=330, h=180),
             a="3 inside, 2 outside. “3 is a part and 2 is a part. The whole is 5.”",
             notes="Count the whole first: 5 beanbags. A child throws them at the hoop. Count inside: 3. Count outside: 2. "
                   "SAY: '3 is a part and 2 is a part. The whole is 5.' Put them back together and count: still 5."),
        dict(prompt="Throw again. How many are inside? How many are outside?", svg=hoop(4, 1, s=70, w=360, h=180),
             a="“4 is a part and 1 is a part. The whole is 5.”",
             notes="Throw the same 5 beanbags again. Count each part. ASK: 'Is the whole still 5?' Count all to check."),
    ],
    wedo=[
        dict(prompt="4 beanbags. How many are inside? How many are outside?", svg=hoop(2, 2, s=70, w=260, h=170),
             a="“2 is a part and 2 is a part. The whole is 4.”",
             notes="A child chooses 4 beanbags: the whole is 4. Throw them. The class counts each part and says the stem. Repeat to find another way."),
        dict(prompt="3 beanbags. How many are inside? How many are outside?", svg=hoop(1, 2, s=70, w=220, h=160),
             a="“1 is a part and 2 is a part. The whole is 3.”",
             notes="Now the whole is 3. Throw. Count each part. All say: '1 is a part and 2 is a part. The whole is 3.'"),
        dict(prompt="5 beanbags. They all land inside. How many are outside?", svg=hoop(5, 0, s=60, w=360, h=170),
             a="none: “5 is a part and 0 is a part. The whole is 5.”",
             notes="Put all 5 inside. ASK: 'How many are outside?' (none, 0). SAY: '0 is a part too. 5 is a part and 0 is a part.'"),
        dict(prompt="5 teddies. Some hide under the blanket. How many are hiding?", svg=blanket(3, 2, s=80),
             a="2 are hiding. “3 is a part and 2 is a part. The whole is 5.”",
             notes="Sing Five Little Teddy Bears. Children close their eyes; hide 2 under a blanket. ASK: 'How many can you see? How many are hiding?' "
                   "Count on with fingers from 3: 4, 5. Lift the blanket to check."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the beanbags outside. Circle the number.", svg=side(hoop(3, 1, s=50, w=240, h=130), NC(), gap=40),
             a="1"),
        dict(stars=1, prompt="Count all the beanbags. Circle the number.", svg=stack(hoop(1, 2, s=56, w=220, h=140), NC(), gap=24),
             a="3"),
        dict(stars=2, wide=True, prompt="The whole is 4. Color 2 parts.", svg=train([], s=80, blanks=4),
             a="any 2 parts of 4 in 2 colors, e.g. 1 and 3 or 2 and 2"),
        dict(stars=3, prompt="The whole is 5. Draw the beanbags outside.", svg=A._w(hoop(2, 0, s=56, w=300, h=170, room=140)),
             a="3 beanbags drawn outside (2 and 3 make 5)"),
    ],
    exit=[
        dict(wide=True, prompt="5 beanbags. 1 is inside. How many are outside? Circle the number.", svg=side(hoop(1, 0, s=70, w=340, h=180), NC((3, 4, 5)), gap=40), work="",
             a="4. “1 is a part and 4 is a part. The whole is 5.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 7 · Composition of 1 - 5"
L["guide_url"] = "https://drive.google.com/file/d/19iWy5wo6cyQxdqNLaQYPXtS_SXTtvkwK/view"
L["guide"] = guide(
    one_line="Any number 1 to 5 can be split into 2 parts and put back together to make the whole. Children say: “___ is a part and ___ is a part. The whole is ___.”",
    dnm="count the whole first, then each part, then put the parts back: still the whole.",
    model="Beanbags thrown at a hoop: inside is one part, outside is the other part.",
    avoid="Plus and equals signs. Numbers past 5.",
    rotate="shapes, numbers to 5",
    check=["Count the red part of a five frame.", "Touch and count 4 beanbags."],
    gate="if a child cannot split 4 and 5 into 2 parts, go back to the five frame and red and yellow counters (last lesson).",
    words=["<b>part</b> = some of them", "<b>whole</b> = all of them", "<b>inside</b> = in the hoop (outside = not in the hoop)"],
    tw=["“How many inside? How many outside?”", "“What is the whole?”", "“Can you find another way?”"],
    routine="Choose the whole, throw, count each part, say the stem, put the parts back and count the whole.",
    ido_route=["5 beanbags: 3 inside, 2 outside.", "Throw again: 4 and 1. Still 5."],
    ido_watch=["<b>Says a part is the whole:</b> “That is one part. What is the whole?”"],
    wedo="Wholes of 4 and 3, all 5 inside (5 and 0), then Five Little Teddy Bears hidden under a blanket.",
    wedo_watch=["<b>Forgets the 0 part:</b> “How many outside? None. That is a part too.”"],
    youdo="Read each prompt aloud. Beanbags, a hoop and counters on the tables. Check every child's first ★ problem.",
    skip="Protect: find one part. Leave the ★★★ (missing part) until saying both parts is secure.",
    exit_items=["Child throws 5 beanbags and says: “___ is a part and ___ is a part.”", "“1 landed inside. How many are outside?” (4) “What is the whole?” (5)"],
    showcall="Show 4 inside and 1 outside, then 1 inside and 4 outside. “Same whole? What are the parts?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“___ is a part and ___ is a part.” “The whole is ___.” “If ___ is a part, the other part is ___.”",
    support="Fewer beanbags (a whole of 3); count the whole every time.",
    resources="WRM Reception Autumn Block 5 Step 7 slides and adult-led ideas (number shapes, beanbags and a hoop, Five Little Teddy Bears under a blanket). "
              "Get ready: 5 beanbags, a hoop, 5 teddies and a blanket, five frames, red and yellow counters, cubes.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find the parts of numbers to 5.",
                       point="The parts make the whole.",
                       ell="Pre-teach 3 words: part (one hand), whole (both hands together), inside (point into the hoop).",
                       student="“___ is a part and ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real beanbags and a hoop; count the whole every time.")
PW = lambda w, a, b: [{"k": "partwhole", "whole": w, "parts": [a, b]}, {"k": "tenframe", "count": w}]
attach(L, {
    "prereq": [
        _gd(intro="Look at the five frame. How many red counters?", steps=["Look at the red counters.", "Count them: 3.", "Say: “3 is a part.”"],
            tools=[{"k": "dotcards", "n": 5, "layout": "frame", "parts": [3, 2]}], point="The red counters are one part of 5. The yellow ones are the other part.", ell="Name the colors first: red, yellow.",
            tier2="Point to each red counter.", watch="Saying 5. Response: “5 is all of them, the whole. Red is one part. How many red?”", say="“How many red? Are the red ones all of them, or a part?”"),
        _gd(intro="Here are some beanbags. Touch and count.", steps=["Touch each beanbag.", "Count: 1, 2, 3, 4.", "Say: “4.”"],
            tools=[{"k": "counters", "n": 4, "color": "red"}], point="Count to 5: one touch, one number. The last number tells how many.", ell="Count together on fingers.",
            tier2="Move each beanbag as you count.", watch="Counting one twice. Response: “One touch, one number. Move it as you count.”",
            stuck="Gate: if a child cannot split 4 and 5, go back to the five frame and counters first.", say="“Touch and count. How many? How do you know?”"),
    ],
    "ido": [
        _gd(intro="5 beanbags. Some are inside the hoop. Some are outside.", steps=["Count the whole: 5.", "Count inside: 3.", "Count outside: 2.", "Say the stem."],
            tools=PW(5, 3, 2), point="5 is made of 3 and 2. Inside is one part, outside is the other part; all the beanbags are the whole.", say="“How many inside? How many outside? How many in all?”",
            student="“3 is a part and 2 is a part. The whole is 5.”", ell="Point in for inside, out for outside.",
            tier2="Real beanbags and a hoop.", watch="Saying the whole is 3. Response: “That is a part, the ones inside. The whole is all of them. Count them all.”"),
        _gd(intro="Throw the 5 beanbags again.", steps=["Count inside: 4.", "Count outside: 1.", "Say the stem.", "Count all: still 5."],
            tools=PW(5, 4, 1), point="Same whole, new parts: 4 and 1. We threw the same 5 beanbags, so the whole is still 5.", say="“Is the whole still 5? How do you know?”",
            student="“4 is a part and 1 is a part. The whole is 5.”", ell="Frame: “The whole is ___.”",
            tier2="Put the parts back together and count.", watch="Thinking the whole changed. Response: “Did we add or take any? No. Count them all again: 5.”"),
    ],
    "wedo": [
        _gd(intro="The whole is 4. Throw the beanbags.", steps=["Count the whole: 4.", "Count inside: 2.", "Count outside: 2.", "Say the stem."],
            tools=PW(4, 2, 2), point="4 is made of 2 and 2. Inside and outside are the parts.", say="“What is the whole? What are the parts?”", student="“2 is a part and 2 is a part. The whole is 4.”",
            ell="Partners say the stem together.", tier2="Use 4 beanbags only.", watch="Counting a beanbag twice. Response: “Move it when you count it, so you know it is counted.”"),
        _gd(intro="The whole is 3. Throw the beanbags.", steps=["Count the whole: 3.", "Count inside: 1.", "Count outside: 2.", "Say the stem."],
            tools=PW(3, 1, 2), point="3 is made of 1 and 2. All the beanbags are the whole.", say="“Can you find another way? Is it still 3? Why?”", student="“1 is a part and 2 is a part. The whole is 3.”",
            ell="Frame: “___ is a part.”", tier2="Place the beanbags by hand.", watch="Saying the whole is 2. Response: “2 is a part. The whole is all the beanbags. Count all of them.”"),
        _gd(intro="All 5 beanbags land inside.", steps=["Count inside: 5.", "Count outside: none.", "Say: “5 is a part and 0 is a part.”"],
            tools=PW(5, 5, 0), point="0 is a part too. All 5 land inside, so 5 and 0 make 5.", say="“How many outside? Is that still a part? Why?”", student="“5 is a part and 0 is a part. The whole is 5.”",
            ell="Show an empty hand: “none, 0.”", tier2="Point to the empty floor: “none.”",
            watch="Saying there is no part. Response: “Outside has none. None is a part: 0.”"),
        _gd(intro="5 teddies. Some hide under the blanket.", steps=["Count the teddies we can see: 3.", "Count on: 4, 5.", "2 are hiding.", "Lift the blanket to check."],
            tools=PW(5, 3, 2), point="We can find a hidden part: 5 in all, 3 we can see, so 2 are hiding.", say="“How many are hiding? How do you know?”", student="“3 is a part and 2 is a part. The whole is 5.”",
            ell="Frame: “If 3 is a part, the other part is ___.”", tier2="Count on with fingers from 3.",
            watch="Saying 5 are hiding. Response: “5 in all. 3 we can see. Count on from 3 to 5: 2 more.”"),
    ],
    "youdo": [
        _gd(intro="Look at the hoop. How many beanbags are outside?", steps=["Look outside the hoop.", "Count: 1.", "Circle 1."],
            tools=PW(4, 3, 1), point="Outside is one part: 1 beanbag.", ell="Frame: “1 is a part.”", tier2="Put a finger on the outside beanbag.",
            tell="“Count only outside.”", watch="Circling 3. Response: “Is that inside or outside? We want the outside part.”"),
        _gd(intro="Look at the hoop. How many beanbags in all?", steps=["Count inside: 1.", "Count outside: 2.", "Count all: 3. Circle 3."],
            tools=PW(3, 1, 2), point="The whole is both parts together: count all the beanbags.", ell="Frame: “The whole is 3.”", tier2="Touch each beanbag once.",
            tell="“Count all of them.”", watch="Circling 2. Response: “That is a part. The whole is all of them. Count them all.”"),
        _gd(intro="The whole is 4. Color 2 parts.", steps=["Color some cubes red.", "Color the rest blue.", "Say the parts."],
            tools=PW(4, 2, 2), point="★★ Make your own 2 parts of 4: each color is a part, all 4 is the whole.", ell="Frame: “___ is a part and ___ is a part.”", tier2="Build a tower of 4 in 2 colors first.",
            tell="“Color all 4. Use 2 colors.”", watch="Using 1 color. Response: “That is 4 and 0. Can you use 2 colors to show 2 parts?”"),
        _gd(intro="The whole is 5. 2 are inside.", steps=["Count inside: 2.", "Count on as you draw: 3, 4, 5.", "Draw 3 beanbags outside."],
            tools=PW(5, 2, 3), point="★★★ 2 are inside. 3 more make 5, so 3 are outside.", ell="Frame: “If 2 is a part, the other part is 3.”", tier2="Use 5 counters and a paper hoop.",
            tell="“5 in all.”", watch="Drawing 5 outside. Response: “5 is the whole, all the beanbags. Count all of them.”", reveals="Finds a missing part. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="5 beanbags. 1 is inside.", steps=["Count inside: 1.", "Count on: 2, 3, 4, 5.", "Say: “4 are outside. The whole is 5.”"],
            tools=PW(5, 1, 4), point="Find the other part of 5: count on from the part you know to the whole.", reveals="Says 4 and names the whole. Note who says 5 for outside.",
            ell="Frame: “1 is a part and ___ is a part.”", tier2="Allow 5 real beanbags.",
            watch="Saying 1. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([2, 3, 4]), _E[1], _E[0], w.heavy("feather", "brick", "right", when="last term")])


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


PWT = lambda w, *parts, **k: {"k": "partwhole", "whole": w, "parts": list(parts), **k}
DC = lambda *parts: {"k": "dotcards", "n": sum(parts), "layout": "line", "parts": list(parts)}


def HOOP(a, b, w=None):
    w = w if w is not None else a + b
    return _S([f"Put a hoop on the floor. Count {w} beanbags.", f"Put {a} inside and {b} outside.", f"Count all again: {w}."],
              [f"Draw a ring with {a} dots inside and {b} dots outside.", f"Count all the dots: {w}."],
              f"“{a} is a part and {b} is a part. The whole is {w}.”", [PWT(w, a, b), DC(a, b)])


_add26(L, {
    "prereq": [
        (None, _S(["Put 3 red and 2 yellow counters on a five frame.", "Count only the red: 3."], ["Color 3 dots red and 2 dots yellow.", "Count the red dots: 3."],
                  "“The red counters are one part: 3.”", [{"k": "dotcards", "n": 5, "layout": "frame", "parts": [3, 2]}, PWT(5, 3, 2)])),
        (None, _S(["Line up 4 beanbags.", "Move each one as you count: 1, 2, 3, 4."], ["Draw 4 dots.", "Check off each dot as you count."], "“One touch, one number: 4.”",
                  [{"k": "counters", "n": 4, "color": "red"}, {"k": "fingers", "n": 4}])),
    ],
    "ido": [(None, HOOP(3, 2)), (None, HOOP(4, 1))],
    "wedo": [
        (None, HOOP(2, 2)), (None, HOOP(1, 2)), (None, HOOP(5, 0)),
        (None, _S(["Put 5 teddies out. Hide 2 under a cloth.", "Count the ones you see: 3. Count on with fingers: 4, 5.", "Lift the cloth: 2."],
                  ["Draw 3 teddies and 2 boxes for the hidden ones.", "Count on: 4, 5."], "“5 in all. 3 we can see, so 2 are hiding.”",
                  [PWT(5, 3, "?", answers=[2]), {"k": "fingers", "n": 5}])),
    ],
    "youdo": [
        (None, _S(["Put 3 beanbags in a hoop and 1 outside.", "Point only outside. Count: 1."], ["Draw the ring and the dots.", "Circle the dot outside: 1."],
                  "“Outside is one part: 1.”", [PWT(4, 3, 1), DC(3, 1)])),
        (None, HOOP(1, 2)),
        (None, _S(["Build a tower of 4 cubes in 2 colors.", "Count each color, then all: 4."], ["Color some cubes red and the rest blue.", "Say the 2 parts."],
                  "“Each color is a part. The whole is 4.”", [PWT(4, 2, 2), PWT(4, 1, 3)])),
        (None, _S(["Put 2 counters in a paper hoop.", "Add counters outside, counting on: 3, 4, 5.", "Count the outside ones: 3."], ["Draw 2 dots inside.", "Draw dots outside: 3, 4, 5. Stop at 5."],
                  "“2 is a part. The other part is 3. The whole is 5.”", [PWT(5, 2, "?", answers=[3]), {"k": "tenframe", "count": 2, "frames": 1}])),
    ],
    "exit": [
        (None, _S(["Put 1 beanbag in the hoop. Hold up 1 finger.", "Count on with fingers to 5: 2, 3, 4, 5.", "4 more fingers: 4 are outside."],
                  ["Draw 1 dot inside the ring.", "Draw dots outside, counting on to 5."], "“1 is a part and 4 is a part. The whole is 5.”",
                  [PWT(5, 1, "?", answers=[4]), {"k": "fingers", "n": 5}])),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find the next number.", steps=["Say the numbers: 2, 3, 4.", "Say the next one: 5.", "Point to 5."],
        point="Counting on: the next number is 1 more. After 4 comes 5.", ell="Frame: “After 4 comes 5.”", tier2="Step along a floor number track: 2, 3, 4, 5.",
        watch="Saying 3. Response: “Say it with me: 2, 3, 4 ... 5.”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "marker": 4, "hide": [5]}],
        support=_S(["Stand on 2 on a floor track.", "Step on: 3, 4, 5."], ["Point to 2, 3, 4 on the track.", "Step 1 box along: 5."],
                   "“After 4 comes 5: 1 more.”", [{"k": "numbertrack", "from": 1, "to": 5, "marker": 4, "hide": [5]}, {"k": "fingers", "n": 4}])),
    _gd(intro="In this box we count the balls.", steps=["Touch each ball.", "Count: 1, 2, 3, 4.", "Circle 4."],
        point="One number for each ball. The last number is how many: 4.", ell="Frame: “There are 4 balls.”", tier2="Put a counter on each ball.",
        watch="Counting a ball twice. Response: “Touch each ball once.”", tools=[{"k": "objects", "kind": "ball", "n": 4, "color": "red"}],
        support=_S(["Put a counter on each ball.", "Move each one as you count: 1 to 4."], ["Draw 4 dots.", "Check off each dot as you count."],
                   "“The last number tells how many: 4.”", [{"k": "counters", "n": 4, "color": "red"}, {"k": "numcards", "from": 3, "to": 5}])),
    _gd(intro="In this box we find the shape with no corners.", steps=["Look at the 3 shapes.", "Count the corners of each.", "Circle the circle: 0 corners."],
        point="A circle is round: it has no corners. Triangles have 3 corners.", ell="Frame: “The circle has no corners.”", tier2="Trace each shape with a finger.",
        watch="Circling a triangle. Response: “Count its corners: 3. We want no corners.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "right triangle"], "show": ["vertices"]}],
        support=_S(["Hold a triangle and a circle tile.", "Touch each corner. The circle has none."], ["Dot the corners on each shape.", "The shape with no dots is the circle."],
                   "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "right triangle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
        point="The heavier one pushes its side of the balance down.", ell="Frame: “The brick is heavier.” Push a hand down for “heavier”.",
        tier2="Hold a feather in one hand and a brick in the other.", watch="Circling the side that is up. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}],
        support=_S(["Put a feather and a brick on a balance.", "Watch which side goes down: the brick."], ["Point to the low side of the balance.", "Circle what is on it."],
                   "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["cube", "cube", "cube"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_M = lambda w, p, **k: b.MAT(w, p, kind=k.pop("kind", "beanbag"), **k)
_P = lambda w, p, **k: b.PW(w, p, **k)
_DL = lambda w, p: b.DC(w, "line", parts=list(p))
set_best(L, {
    "warm": [
        [b.NT(1, 5, marker=4, hide=[5]), b.FG(4), b.NC(1, 5, hide=[5])],
        [b.CM(4, "ball", "line"), b.OB("ball", 4, "red"), b.NC(3, 5)],
        [b.S2("triangle", "circle", "right triangle", show=["vertices"], hide=True), b.HUNT(["plate", "clock", "pizza slice"], ["circle"], mode="2d", ask="circle")],
        [b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube"])],
    ],
    "prereq": [
        [b.FV(3, 2), b.DC(5, "frame", parts=[3, 2]), _P(5, [3, 2])],
        [b.CM(4, "beanbag", "line"), b.CN(4, color="red"), b.FG(4)],
    ],
    "ido": [
        [_M(5, [3, 2]), _P(5, [3, 2]), b.FV(3, 2)],
        [_M(5, [4, 1]), _P(5, [4, 1]), b.FV(4, 1)],
    ],
    "wedo": [
        [_M(4, [2, 2]), _P(4, [2, 2]), b.FV(2, 2)],
        [_M(3, [1, 2]), _P(3, [1, 2]), b.FV(1, 2)],
        [_M(5, [5, 0]), _P(5, [5, 0]), b.FV(5)],
        [_M(5, [3, 2], kind="teddy", hide="part"), _P(5, [3, "?"], answers=[2]), b.FG(5)],
    ],
    "youdo": [
        [_P(4, [3, 1]), _M(4, [3, 1], start="parts"), b.FV(3, 1)],
        [_P(3, [1, 2]), _M(3, [1, 2], start="parts"), b.FV(1, 2)],
        [b.CT(2, 2), _P(4, [2, 2]), b.FV(2, 2)],
        [b.FV(2), _P(5, [2, "?"], answers=[3]), _M(5, [2, 3], hide="part")],
    ],
    "exit": [
        [_P(5, [1, "?"], answers=[4]), b.FG(5), _M(5, [1, 4], hide="part")],
    ],
})
set_support_tools(L, {
    "warm": [(b.FG(4), b.NT(1, 5, marker=4, hide=[5])), (b.CN(4, color="red"), b.NC(3, 5)), (b.PB(["triangle"]), b.S2("triangle", "circle", "right triangle", show=["vertices"])),
             (b.BAL(["leaf"], ["cube", "cube", "cube"]), b.BAL(["leaf"], ["cube", "cube", "cube"]))],
    "prereq": [(b.FV(3, 2), b.DC(5, "frame", parts=[3, 2])), (b.CM(4, "beanbag", "line"), b.FG(4))],
    "ido": [(_M(5, [3, 2]), _DL(5, [3, 2])), (_M(5, [4, 1]), _DL(5, [4, 1]))],
    "wedo": [(_M(4, [2, 2]), _DL(4, [2, 2])), (_M(3, [1, 2]), _DL(3, [1, 2])), (_M(5, [5, 0]), _DL(5, [5, 0])), (_M(5, [3, 2], kind="teddy", hide="part"), b.FG(5))],
    "youdo": [(_M(4, [3, 1]), _DL(4, [3, 1])), (_M(3, [1, 2]), _DL(3, [1, 2])), (b.CT(2, 2), [_P(4, [2, 2]), _P(4, [1, 3])]), (b.FV(2), _P(5, [2, "?"], answers=[3]))],
    "exit": [(b.FG(5), _P(5, [1, "?"], answers=[4]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 4, 'hide': [5]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many balls.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'countmat', 'n': 4, 'kind': 'ball', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the shape with no corners.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the circle (middle)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'right triangle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 3, 'count2': 2, 'five': True}),
        dict(mode='point', prompt='Point to and count the beanbags.', correct_when='Points to 4', tool={'k': 'countmat', 'n': 4, 'kind': 'beanbag', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 inside, 2 outside. “3 is a part and 2 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='say', prompt='How many are inside and outside?', frame='___ is a part and ___ is a part. The whole is 5.', correct_when='Points to it and says it (or points while the adult says it): “4 is a part and 1 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [4, 1], 'start': 'whole', 'kind': 'beanbag'}),
    ],
    "wedo": [
        dict(mode='say', prompt='How many are inside and outside?', frame='___ is a part and ___ is a part. The whole is 4.', correct_when='Points to it and says it (or points while the adult says it): “2 is a part and 2 is a part. The whole is 4.”', tool={'k': 'partmat', 'whole': 4, 'parts': [2, 2], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='say', prompt='How many are inside and outside?', frame='___ is a part and ___ is a part. The whole is 3.', correct_when='Points to it and says it (or points while the adult says it): “1 is a part and 2 is a part. The whole is 3.”', tool={'k': 'partmat', 'whole': 3, 'parts': [1, 2], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card that shows how many.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the 0 card): none: “5 is a part and 0 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [5, 0], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 are hiding. “3 is a part and 2 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole', 'kind': 'teddy', 'hide': 'part'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many beanbags.', choices=[0, 1, 2], answer=1, correct_when='Points to or taps 1: 1', tool={'k': 'partwhole', 'whole': 4, 'parts': [3, 1]}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many beanbags.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'partwhole', 'whole': 3, 'parts': [1, 2]}),
        dict(mode='build', prompt='Put a counter on 2 parts.', correct_when='Builds it: any 2 parts of 4 in 2 colors, e.g. 1 and 3 or 2 and 2', tool={'k': 'cube', 'towers': [2, 2]}),
        dict(mode='build', prompt='Use counters on the ten frame to show the beanbags outside.', correct_when='Builds it: 3 beanbags drawn outside (2 and 3 make 5)', tool={'k': 'tenframe', 'count': 2, 'five': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “1 is a part and 4 is a part. The whole is 5.”', tool={'k': 'partwhole', 'whole': 5, 'parts': [1, '?'], 'answers': [4]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the whole and the inside part are counted; students count the outside part
add_problem(L, "wedo", dict(prompt="5 beanbags. How many are inside? How many are outside?", svg=hoop(2, 3, s=60, w=220, h=140),
                            work=_fr("Inside: 2. Outside: ___"), a="3 outside. “2 is a part and 3 is a part. The whole is 5.”",
                            notes="Partly worked: the whole (5) and the inside part (2) are already counted. Students count the outside part and say the stem."),
            dict(intro="In this problem we finish the last step.", point="5 is made of 2 and 3. The inside part is counted: 2. The outside part is 3.",
                 steps=["Read the first line: inside, 2.", "Count the beanbags outside: 1, 2, 3.", "Say the stem."],
                 say="“2 are inside. We counted them. How many are outside? Say the stem.”", student="“2 is a part and 3 is a part. The whole is 5.”",
                 ell="Point in for inside, out for outside.", tier2="Real beanbags and a hoop: 2 inside, 3 outside.",
                 watch="Saying 5 are outside. Response: “5 is all of them. Count only outside.”",
                 stuck="Reteach the prerequisite: count to 5 with one touch for each beanbag. Move each beanbag as you count it.", tools=PW(5, 2, 3)),
            HOOP(2, 3), best=[_M(5, [2, 3]), _P(5, [2, 3]), b.FV(2, 3)], tools=(_M(5, [2, 3]), _DL(5, [2, 3])),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many are outside on your fingers.', choices=[2, 3, 4], answer=3,
                          correct_when='Shows 3 (fingers or the 3 card): “2 is a part and 3 is a part. The whole is 5.”',
                          tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'whole', 'kind': 'beanbag'}), at=0)
# decision 7: 3 ★ problems of one type in a row (count the beanbags in the hoop picture, circle the number): outside, all, and a new inside
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Count the beanbags inside. Circle the number.", svg=side(hoop(2, 3, s=50, w=200, h=130), NC(), gap=40), a="2"),
            dict(intro="Look at the hoop. How many beanbags are inside?", steps=["Look inside the hoop.", "Count: 1, 2.", "Circle 2."],
                 point="★ Inside is one part: 2 beanbags.", ell="Frame: “2 is a part.”", tier2="Put a finger on each beanbag inside.",
                 tell="“Count only inside.”", watch="Circling 3. Response: “Is that inside or outside? We want the inside part.”",
                 stuck="Reteach the prerequisite: inside and outside. Stand inside a hoop, then step outside.", tools=PW(5, 2, 3)),
            HOOP(2, 3), best=[_P(5, [2, 3]), _M(5, [2, 3], start="parts"), b.FV(2, 3)], tools=(_M(5, [2, 3]), _DL(5, [2, 3])),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many beanbags are inside.', choices=[1, 2, 3], answer=2,
                          correct_when='Points to or taps 2: 2', tool={'k': 'partwhole', 'whole': 5, 'parts': [2, 3]}), at=2)
_C = "Reteach the prerequisite: count to 5 with one touch for each object. Move each beanbag as you count it."
_P2 = "Reteach the prerequisite: part and whole. Put 5 beanbags in a line. Cover some with your hand: a part. Lift your hand: the whole."
_Z = "Reteach the prerequisite: 0 means none. Show an empty hand: 0 beanbags."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count the red counters only. Point to each red counter and say 1 number."), (None, None)],
    "ido": [(None, _C), (None, _P2)],
    "wedo": [(None, None), (None, _C), (None, _C), (None, _Z), (None, "Reteach the prerequisite: count on from 3. Hold up 3 fingers and say 4, 5.")],
    "youdo": [(None, _C), (None, _C), (None, _C), (None, _P2), (None, "Reteach the prerequisite: count on from 2 to 5 with fingers: 3, 4, 5.")],
    "exit": [("“Count the inside part. How many are outside?”", "Reteach the prerequisite: count on from 1 to 5 with fingers: 2, 3, 4, 5.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count the beanbags. Circle the number." problems
