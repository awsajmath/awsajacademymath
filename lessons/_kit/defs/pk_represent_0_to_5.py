"""PK4 · Represent 0 to 5 (WRM Reception Spring Block 1 Step 4).
Sources: the teaching slides (what number is shown here? how do you know? fingers and a feely bag: things that show
4, 3 and 5), the step page (notes and guidance, key questions, sentence stems, adult-led learning: a feely bag of
objects that show 0 to 5, a numeral bag with a task for each number, Five Little Monkeys on a five frame, make your own
collections, I Spy Numbers) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcard, numcards, fiveframe, hand, feely, bag, match, drawbox, INK
from defs._pk_b3 import V, opts, shape, dplate, fist, dotcard

L = dict(
    id="PK_Represent_0_to_5", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack", "dots"],
    grade="PK4",
    title="Represent 0 to 5",
    ican="I can show a number from 0 to 5 in different ways.",
    ccss="K.CC.A.3, K.CC.B.5",
    wrm="WRM Reception · Spring Block 1 · Step 4",
    warm_domains=["Shapes", "Number"],
    prereq=[
        dict(q=f'Count the ducks.{V(line_of("duck", 3, s=80, gap=26))}', a="3", slide="Count the ducks."),
        dict(q=f'Circle the 0.{V(numcards([2, 0, 4], w=80, h=100, fs=70, gap=36, write=False))}', a="0 (in the middle)", slide="Circle the 0."),
    ],
    intro=dict(
        vocab=[("show", "make a number with things"), ("five frame", "5 boxes in a row"), ("numeral", "the number we write")],
        svg=side(hand(3, 130), fiveframe(3, s=62), numcard(3, w=80, h=96, fs=66), gap=36),
        rule="We can show the same number in many ways.",
        stem="There are ___. I counted ___.",
    ),
    ido=[
        dict(prompt="Show 4 in 3 ways.", svg=side(hand(4, 150), fiveframe(4, s=70), numcard(4, w=90, h=110, fs=76), gap=40),
             a="4 fingers, 4 counters on the five frame, the numeral 4",
             notes="SAY: 'I can show 4.' Hold up 4 fingers. Put 4 counters on the five frame and count: '1, 2, 3, 4.' "
                   "Show the 4 card. SAY: 'They all show 4.' All say: 'There are 4.'"),
        dict(prompt="Show 0. The five frame is empty.", svg=side(fiveframe(0, s=70), fist(140), numcard(0, w=90, h=110, fs=76), gap=40),
             a="0: an empty five frame, a closed hand, the numeral 0",
             notes="Take all the counters off the five frame. ASK: 'How many now?' SAY: 'Zero. The five frame is empty.' "
                   "Show a closed hand and the 0 card. SAY: 'When it is full, it is 5. When it is empty, it is 0.'"),
    ],
    wedo=[
        dict(prompt="Show the number on your fingers.", svg=bag(n_out=2, kind="cube", s=200),
             a="2. “There are 2 cubes. I counted 2.”",
             notes="Take things out of the feely bag one at a time (2 cubes, a 5-pointed star, a 4-legged toy). ASK: 'What number does it show? How do you know?' "
                   "Children show it on fingers, then on a five frame with counters."),
        dict(prompt="Find 3 shells.", svg=side(numcard(3, w=100, h=120, fs=86), line_of("shell", 3, s=80, gap=24), gap=50),
             a="3 shells",
             notes="Pull a numeral from the numeral bag: 3. SAY: 'Find 3 shells and bring them back.' Count them together. "
                   "Repeat with other tasks: 2 claps, 4 jumps, 0 steps."),
        dict(prompt="Show the monkeys on the five frame.", svg=stack(*[side(fiveframe(n, s=56), numcard(n, w=56, h=66, fs=46), gap=24) for n in (5, 2, 0)], gap=14),
             a="5, then 2, then 0",
             notes="Sing Five Little Monkeys. A child changes the counters on the class five frame each verse. ASK: 'How many now? Find the numeral.' "
                   "Point out: 'Full is 5. Empty is 0.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 3 counters on the five frame.", svg=fiveframe(0, s=90, write=True), a="3 counters in 3 boxes"),
        dict(stars=1, prompt="Match the same number.", svg=match([fiveframe(2, s=40), hand(5, 90)], [5, 2], gap=50),
             a="the five frame of 2 to 2; 5 fingers to 5"),
        dict(stars=2, prompt="Circle the picture that shows 0.", svg=opts(fiveframe(0, s=40), hand(1, 100), dotcard(2, 90), gap=24, write=True),
             a="the empty five frame"),
        dict(stars=3, prompt="Draw 4 things.", svg=side(numcard(4, w=80, h=96, fs=66), drawbox(280, 170, write=False), gap=24, write=True),
             a="4 things drawn"),
    ],
    exit=[
        dict(wide=True, prompt="Count the apples. Circle the number.", svg=stack(line_of("apple", 3, s=90, gap=36), numcards([0, 1, 2, 3, 4, 5], w=60, h=72, fs=52, gap=14, write=False), gap=26, write=True), work="",
             a="3 (circle the 3)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the square.{V(opts(shape("tall", 80), shape("square", 80), shape("tri", 80)))}', a="the square (in the middle)",
         slide="Circle the square.", strand="Shapes", when="last month", calc=False),
    dict(q=f'Show how many dots. Do not count.{V(dplate(5, s=140))}', a="5", slide="Show how many dots. Do not count.", strand="Number", when="last week", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will show numbers from 0 to 5 in different ways."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 4 · Represent 0 to 5"
L["guide_url"] = "https://drive.google.com/file/d/1JUh9U2dIvcspT4dM4HOlz_8jtb8KgoXD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The same number (0 to 5) can be shown with objects, fingers, a five frame or a numeral: “There are ___. I counted ___.”</p>
<div class="dnm"><b>Do not miss:</b> ask “How do you know?” every time. A full five frame is 5; an empty one is 0.</div>
<h4>Key model</h4><p>A five frame with counters beside fingers and the numeral card.</p>
<h4>Avoid</h4><p>Accepting a numeral with no reason.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: the square, subitizing 5.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 3 ducks.</li><li>Point to the 0.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot match a numeral to an amount, match numeral cards to dot plates first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>show</b> = make a number with things</li><li><b>five frame</b> = 5 boxes in a row</li><li><b>numeral</b> = the number we write</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there?”</li><li>“How many ways can you show ___?”</li><li>“How do you know?”</li></ul>
<h4>Resources</h4><p>A feely bag of objects that show 0 to 5, a bag of numerals 0 to 5, five frames and counters, shells or pebbles, Five Little Monkeys rhyme, I Spy Numbers (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show 4: fingers, five frame, numeral.</li><li>Show 0: empty frame, closed hand, 0.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Only one way:</b> “Show me 4 another way.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: 3 is shown on fingers and on the five frame; children find the numeral and circle 3. Then the feely bag, the numeral bag with tasks, Five Little Monkeys on the five frame.</p>
<h4>Watch for</h4><ul><li><b>Counts the wrong thing (2 toys, not 4 legs):</b> “What are we counting?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Five frames and counters on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (how many? circle the number). Leave drawing on the five frame, the matching, the 0 pictures and drawing 4 things (Extra Practice) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, fingers, frame or card)</h4><ul><li>3 objects: “How many? Find the numeral.” 3.</li><li>An empty five frame: “What number is this?” 0.</li></ul>
<h4>Show call</h4><p>“Show me 5 three ways.” Fingers, a full five frame, the 5 card.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___.” “I counted ___.”</p><h4>Support</h4><p>Real counters on a five frame before drawing.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: count the sides; flash the plate again.")
for p, g in zip(L["prereq"], [
    _gd(intro="We count the ducks.", steps=["Touch each duck.", "Say one number for each.", "Say the last number: 3."],
        tools=[{"k": "counters", "n": 3, "color": "yellow"}],
        point="Touch each duck once. The last number we say tells how many: 3.", say="“How many ducks? How do you know?”", ell="Frame: “There are 3 ducks.”",
        tier2="Put a counter on each duck.", watch="Saying 4. Response: “Touch each one once.”"),
    _gd(intro="We find the numeral 0.", steps=["Point to each numeral.", "Say its name.", "Circle the 0."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 0}],
        point="0 means none. Find the round 0.", say="“Point to the 0.”", ell="Frame: “This is zero.”",
        tier2="Trace a 0 card.", watch="Circling 4. Response: “Zero is round.”",
        stuck="Gate: if numerals 0 to 5 are not known, match numeral cards to dot plates first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="One number, many ways to show it.",
                       ell="Pre-teach 3 words: show (hold up fingers), five frame (point to the 5 boxes), numeral (hold up a card).",
                       student="“There are ___. I counted ___.” Rehearse: choral, partner, on your own.",
                       tier2="Build each number with real counters first.")
for p, g in zip(L["ido"], [
    _gd(intro="We show 4 in 3 ways.",
        steps=["Hold up 4 fingers.", "Put 4 counters on the five frame.", "Show the 4 card.", "Say: “They all show 4.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 4}],
        point="Fingers, five frame and numeral can show the same number: count each one, and each is 4.", say="“How do you know it is 4?”", student="“I counted 4.”",
        ell="Point to each way and say “4”.", tier2="Build it with real counters.",
        watch="Thinking the card is different. Response: “Count the counters. 4. The card says 4.”"),
    _gd(intro="We show 0.",
        steps=["Take all the counters off.", "Say: “Zero. It is empty.”", "Show a closed hand.", "Show the 0 card."],
        tools=[{"k": "tenframe", "count": 0}],
        point="Take all the counters off. No counters means none: 0.", say="“How many now? How do you know?”", student="“There are 0.”",
        ell="Closed hand means zero.", tier2="Take the counters off one by one.",
        watch="Saying 5 because there are 5 boxes. Response: “Count the counters, not the boxes.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We take things out of the feely bag.",
        steps=["Take out the objects.", "Count them: 2.", "Show 2 on your fingers.", "Say: “There are 2.”"],
        tools=[{"k": "counters", "n": 2, "color": "red"}],
        point="Any objects can show a number. Count them: the last number tells how many.", say="“What number does it show? How do you know?”", student="“There are 2. I counted 2.”",
        ell="Frame: “It shows ___ because ___.”", tier2="Count each object as it comes out.",
        watch="Counting the bag. Response: “Count the things that came out.”"),
    _gd(intro="We find 3 shells.",
        steps=["Read the numeral: 3.", "Find 3 shells.", "Count them: 1, 2, 3."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="The card tells how many to find. Count to check it is the same.", say="“How many did you find? How do you know it is 3?”", student="“I counted 3.”",
        ell="Frame: “I found ___ shells.”", tier2="Count into a five frame.",
        watch="Bringing a handful. Response: “Count them. Is it 3?”"),
    _gd(intro="We show the monkeys on the five frame.",
        steps=["Start with 5: full.", "Take some off.", "Count: how many now?", "End at 0: empty."],
        tools=[{"k": "tenframe", "count": 5}],
        point="A five frame has 5 boxes. Full is 5; empty, no counters, is 0.", say="“How many now?”", student="“There are 2.”",
        ell="Children act the monkeys.", tier2="Use a floor five frame with children as counters.",
        watch="Losing count. Response: “Count the counters again.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we show 3 on a five frame.",
        steps=["Draw 1 counter in the first box.", "Draw 2 more.", "Count: 3."],
        tools=[{"k": "tenframe", "count": 3}],
        point="One counter in each box, and count as you go. Stop at 3.", ell="Frame: “There are 3.”", tier2="Put real counters on first.",
        tell="“One counter in each box.”", watch="Drawing 4. Response: “Count your counters.”"),
    _gd(intro="In this problem we match the same number.",
        steps=["Count the counters: 2.", "Draw a line to 2.", "Count the fingers: 5.", "Draw a line to 5."],
        tools=[{"k": "tenframe", "count": 2}],
        point="Count the counters or fingers, not the boxes. The numeral tells how many.", ell="Frame: “I counted ___.”", tier2="Do the first line together.",
        tell="“Count, then find the number.”", watch="Counting the boxes. Response: “Count the counters.”"),
    _gd(intro="In this problem we find 0.",
        steps=["Look at each picture.", "Find the one with none.", "Circle it."],
        tools=[{"k": "tenframe", "count": 0}],
        point="★★ An empty five frame has no counters. None is 0.", ell="Frame: “It is zero because it is empty.”", tier2="Show a real empty five frame.",
        tell="“Look for none.”", watch="Circling 1 finger. Response: “Is 1 the same as none?”"),
    _gd(intro="In this problem we draw 4 things.",
        steps=["Choose a thing to draw.", "Draw 4 of them.", "Count: 4."],
        tools=[{"k": "counters", "n": 4, "color": "red"}],
        point="★★★ Draw one circle for each, and count as you draw. Stop at 4.", ell="Frame: “I drew 4 ___.”", tier2="Draw circles, not pictures.",
        tell="“Count as you draw.”", watch="Drawing 5. Response: “Count them. Cross 1 out.”",
        reveals="Represents a numeral with a drawing."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Count the apples. Find the numeral.",
        steps=["Count the apples: 3.", "Circle 3.", "Show an empty five frame: 0."],
        tools=[{"k": "numbertrack", "from": 0, "to": 5, "marker": 3}],
        point="Match an amount to its numeral, including 0.", reveals="Circles 3 and names the empty five frame as 0.",
        ell="Frame: “There are ___.”", tier2="Let the child touch each apple.",
        watch="Circling 4. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([2, 3, 4]), _E[0], w.heavy("brick", "feather", "left", when="last term"), _E[1]])

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
from lessons import _gd as _gd26


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd26(support=sup)


TF5 = lambda n: {"k": "tenframe", "count": n, "frames": 1}
FG = lambda n: {"k": "fingers", "n": n}
NC5 = {"k": "numcards", "from": 0, "to": 5}
_add26(L, {
    "prereq": [
        _S(["Put a counter on each duck.", "Move each counter as you count: 1, 2, 3."], ["Point to each duck.", "Check off each one as you count."],
           "“One number for each duck. The last number is how many: 3.”", [{"k": "objects", "kind": "fish", "n": 3, "color": "yellow"}, FG(3)]),
        _S(["Hold up number cards 2, 0, 4.", "Show a closed hand: 0 means none."], ["Point to each card and say its name.", "Find the round 0."],
           "“0 means none. This is the numeral 0.”", [NC5, FG(0)]),
    ],
    "ido": [
        _S(["Hold up 4 fingers.", "Put 4 counters on a five frame.", "Hold up the 4 card next to them."], ["Point to the 4 fingers, the 4 counters, the 4 card.", "Count each: 4."],
           "“Fingers, counters and the card all show 4.”", [FG(4), TF5(4), NC5]),
        _S(["Take every counter off the five frame.", "Show a closed hand.", "Hold up the 0 card."], ["Point to each empty box.", "No counters: 0."],
           "“Nothing on the frame is 0. 0 means none.”", [TF5(0), FG(0)]),
    ],
    "wedo": [
        _S(["Tip 2 cubes out of the bag.", "Count them: 1, 2.", "Show 2 fingers."], ["Point to each cube.", "Match 1 finger to each cube."],
           "“2 cubes. I show 2 fingers. Same number.”", [{"k": "objects", "kind": "cube", "n": 2, "color": "red"}, FG(2)]),
        _S(["Read the card: 3.", "Take 3 shells or counters from a pile.", "Count them: 1, 2, 3. Stop."], ["Point to each shell.", "Count and stop at 3."],
           "“The card says 3, so I take 3 and stop.”", [{"k": "counters", "n": 3, "color": "yellow"}, {"k": "numbertrack", "from": 0, "to": 5, "marker": 3}]),
        _S(["Put 5 counters on a five frame: full.", "Take 3 off: 2 left.", "Take 2 off: empty, 0."], ["Point to the full frame: 5.", "Then 2. Then empty: 0."],
           "“5 is full. 2 is 2 counters. 0 is empty.”", [TF5(5), TF5(2), TF5(0)]),
    ],
    "youdo": [
        _S(["Put 3 counters on a five frame.", "Start at the first box.", "Count: 1, 2, 3. Stop."], ["Draw a counter in the first box.", "Draw 2 more. Count: 3."],
           "“3 counters in 3 boxes. 2 boxes are empty.”", [TF5(3)]),
        _S(["Put 2 counters on a five frame.", "Show 5 fingers.", "Count each and find the card."], ["Point to each counter: 2.", "Point to each finger: 5. Draw the lines."],
           "“2 counters match 2. 5 fingers match 5.”", [TF5(2), FG(5)]),
        _S(["Show an empty five frame, 1 finger and 2 dots.", "Count each one."], ["Point to each picture.", "Find the one with none: the empty frame."],
           "“0 means none. The empty frame shows 0.”", [TF5(0), FG(1), {"k": "dotcards", "n": 2}]),
        _S(["Put 4 counters in a line.", "Draw 1 circle for each counter.", "Count: 4."], ["Draw 1 circle at a time.", "Count as you draw. Stop at 4."],
           "“Count as you draw. Stop at 4.”", [{"k": "counters", "n": 4, "color": "red"}, TF5(4)]),
    ],
    "exit": [
        _S(["Put a counter on each apple.", "Count: 1, 2, 3.", "Find the 3 card."], ["Point to each apple.", "Circle the 3."],
           "“3 apples. The numeral 3 says how many.”", [{"k": "objects", "kind": "apple", "n": 3}, NC5]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say 2, 3, 4.", "Say the next number.", "Say 5."],
          point="Counting goes up by 1 each time. After 4 comes 5.", ell="Frame: “After 4 comes 5.”", tier2="Step along a floor number track.",
          watch="Saying 3. Response: “Count on: 2, 3, 4, ...?”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}],
          support=_S(["Show 4 fingers.", "Put up 1 more: 5."], ["Point to 2, 3, 4 on the track.", "Step 1 box along: 5."],
                     "“The next number is 1 more: 5.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}, FG(4)])),
    _gd26(intro="In this box we find the square.", steps=["Look at the 3 shapes.", "Find 4 sides, all the same.", "Circle the square."],
          point="A square has 4 straight sides that are the same length.", ell="Frame: “This is a square.”", tier2="Trace each shape with a finger. Count the sides.",
          watch="Circling the tall rectangle. Response: “Are all 4 sides the same?”",
          tools=[{"k": "shapes2d", "shapes": ["rectangle", "square", "triangle"], "hideNames": True}],
          support=_S(["Hold a long rectangle, a square and a triangle block.", "Run a finger along each side."], ["Point to each side of the square.", "4 sides, all the same."],
                     "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["rectangle", "square", "triangle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier thing pushes its side down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick and a feather, one in each hand.",
          watch="Circling the feather. Response: “Which side is down? Down is heavier.”",
          tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}],
          support=_S(["Put 3 cubes on one pan and a leaf on the other.", "Watch the cube side go down."], ["Point to the low side: heavier.", "Circle what is on it."],
                     "“Down is heavier.”", [{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}])),
    _gd26(intro="In this box we see how many dots without counting.", steps=["Look at the dots for a moment.", "See the pattern: like a die.", "Say 5."],
          point="We know some dot patterns at once, like the 5 on a die.", ell="Frame: “I see 5.”", tier2="Flash a 5 dice card again and again.",
          watch="Counting 1 by 1. Response: “Look at the pattern. Where have you seen it?”", tools=[{"k": "dotcards", "n": 5, "flash": 1.5}],
          support=_S(["Show a die with 5 face up.", "Cover it, then show it again quickly."], ["Point to the 4 corners and the middle.", "4 and 1 more: 5."],
                     "“4 corners and 1 in the middle make 5.”", [{"k": "dotcards", "n": 5, "flash": 1.5}, {"k": "dice", "n": 1, "value": 5}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Represent 0 to 5: the five frame, fingers and the numeral (numeralwrite, planned: the
# numeral beside its amount), countmat (planned) to count objects, and number cards / track to match.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
F5, FG, NW, NC, CM = bt.TF5, bt.FG, bt.NW, bt.NC, bt.CM
_sb(L, {
    "warm": [[o("warm", 0), bt.NC(1, 5, hide=[5]), FG(5)], [o("warm", 1), bt.PB(["square", "triangle"])],
             [o("warm", 2), bt.BAL(["leaf"], ["leaf"])], [bt.FD(5, "dice"), o("warm", 3), FG(5)]],
    "prereq": [[CM(3, "duck", "line"), F5(3), bt.CT(3, color="yellow")], [NC(0, 5), NW(0), o("prereq", 1)]],
    "ido": [[F5(4), FG(4), NW(4)], [F5(0), FG(0), NW(0)]],
    "wedo": [[CM(2, "cube", "line"), FG(2), F5(2)], [CM(3, "shell", "scatter", done_side=True), F5(3), NC(0, 5)],
             [F5(5), bt.SM("tree", "monkey", 5, 3, "leave"), bt.NT(5, 0, marker=5)]],
    "youdo": [[F5(3), bt.CT(3), NW(3)], [F5(2), FG(5), NC(0, 5)], [F5(0), FG(0), bt.DC(0)], [bt.CT(4), F5(4), NW(4)]],
    "exit": [[CM(3, "apple", "line"), NC(0, 5), F5(3)]],
})
_sst(L, {
    "warm": [(o("warm", 0), FG(5)), (bt.PB(["square", "triangle"]), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.CT(5), o("warm", 3))],
    "prereq": [(bt.CT(3, color="yellow"), F5(3)), (NW(0), NC(0, 5))],
    "ido": [(F5(4), FG(4)), (F5(0), FG(0))],
    "wedo": [(bt.CU(2), FG(2)), (CM(3, "shell", "scatter", done_side=True), F5(3)), (F5(5), bt.NT(5, 0, marker=5))],
    "youdo": [(bt.CT(3), F5(3)), (FG(5), F5(2)), (FG(0), F5(0)), (bt.CT(4), NW(4))],
    "exit": [(CM(3, "apple", "line"), NC(0, 5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'hide': [5], 'marker': 4}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['rectangle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube'], 'right': ['leaf']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'flash': 1.5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'duck', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the 0.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to 0 (in the middle)', tool={'k': 'numcards', 'from': 0, 'to': 5}),
    ],
    "ido": [
        dict(mode='build', prompt='Show 4 in 3 ways.', correct_when='Builds it: 4 fingers, 4 counters on the five frame, the numeral 4', tool={'k': 'tenframe', 'count': 4, 'five': True}),
        dict(mode='build', prompt='Show 0.', correct_when='Builds it: 0: an empty five frame, a closed hand, the numeral 0', tool={'k': 'tenframe', 'count': 0, 'five': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. “There are 2 cubes. I counted 2.”', tool={'k': 'countmat', 'n': 2, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to 3 shells.', correct_when='Points to 3 shells', tool={'k': 'countmat', 'n': 3, 'kind': 'shell', 'layout': 'scatter', 'done_side': True}),
        dict(mode='build', prompt='Show the monkeys on the five frame.', correct_when='Builds it: 5, then 2, then 0', tool={'k': 'tenframe', 'count': 5, 'five': True}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 3 counters on the five frame.', correct_when='Builds it: 3 counters in 3 boxes', tool={'k': 'tenframe', 'count': 3, 'five': True}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['five frame of 2', '2'], ['5 fingers', '5']], correct_when='Moves or points each one to its match: five frame of 2 to 2; 5 fingers to 5', tool={'k': 'tenframe', 'count': 2, 'five': True}),
        dict(mode='point', prompt='Point to the picture that shows 0.', correct_when='Points to the empty five frame', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='build', prompt='Put 4 counters.', correct_when='Builds it: 4 things drawn', tool={'k': 'counters', 'n': 4, 'color': 'red'}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 (circle the 3)', tool={'k': 'countmat', 'n': 3, 'kind': 'apple', 'layout': 'line'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type, show a number in 3 ways): 3 is shown on fingers and on the five frame; children find the numeral 3
add_problem(L, "wedo", dict(prompt="Show 3 in 3 ways. Circle the number.",
                            svg=stack(side(hand(3, 140), fiveframe(3, s=66), gap=50), numcards([2, 3, 4], w=80, h=96, fs=66, gap=30, write=False), gap=30),
                            a="3. “There are 3. I counted 3.”",
                            notes="Partly worked: 3 is shown 2 ways, on fingers and on the five frame. Children count, find the numeral and circle 3."),
            dict(intro="In this problem we finish the last step.", point="3 fingers and 3 counters are 2 ways to show 3. The numeral 3 is the third way.",
                 steps=["Count the fingers with me: 1, 2, 3.", "Count the counters: 1, 2, 3.", "Children circle the numeral 3."],
                 say="“Fingers show 3. The five frame shows 3. Which number shows 3? How do you know?”", student="“There are 3. I counted 3.”",
                 ell="Frame: “There are ___. I counted ___.”", tier2="Hold up 3 fingers and put 3 real counters on a five frame first.",
                 watch="Circling 4 (counts the empty boxes or the thumb). Response: “Count only the counters. 1, 2, 3.”",
                 stuck="Reteach the prerequisite: match a numeral to an amount. Put numeral cards 1 to 5 by dot plates.",
                 tools=[TF5(3), FG(3)]),
            _S(["Hold up 3 fingers. Put 3 counters on a five frame.", "Count each: 3.", "Children find the numeral card 3."],
               ["Point to the fingers and the counters: 3 and 3.", "Circle the 3 card."], "“3 fingers, 3 counters, the numeral 3. They all show 3.”", [TF5(3), FG(3)]),
            best=[F5(3), FG(3), NC(0, 5)], tools=(FG(3), F5(3)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows 3.', choices=[2, 3, 4], answer=3,
                          correct_when='Points to or taps 3: 3', tool={'k': 'tenframe', 'count': 3, 'five': True}),
            at=0)


def _howmany(pic, n, nums, what, tool, at):
    """a You Do ★ "How many? Circle the number." (a five frame, fingers or dots, then numeral cards) with its note, support card, best tools and No writing way."""
    add_problem(L, "youdo", dict(stars=1, prompt="How many? Circle the number.", svg=stack(pic, numcards(nums, w=70, h=84, fs=56, gap=24, write=False), gap=24), a=str(n)),
                dict(intro=f"In this problem we count the {what} and find the number.", steps=[f"Touch and count the {what}.", f"Say the last number: {n}.", f"Circle {n}."],
                     point=f"★ {n} {what} and the numeral {n} show the same number.", ell=f"Frame: “There are {n}. I counted {n}.”", tier2="Copy it with real counters or your fingers first.",
                     tell="“Count, then find the number.”", watch=f"Circling a number next to {n}. Response: “Touch each one once. What did you say last?”",
                     stuck="Reteach the prerequisite: match a numeral to an amount. Put numeral cards 1 to 5 by dot plates.", tools=[tool, NC5]),
                _S([f"Show {n} with real counters or fingers.", "Count them.", f"Find the numeral card {n}."], [f"Point to each of the {what} and count.", "Circle the number you said last."],
                   f"“There are {n}. The numeral {n} shows it too.”", [tool, NC5]),
                best=[tool, NC(0, 5), bt.CT(n)], tools=(bt.CT(n), tool),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=nums, answer=n, correct_when=f'Points to or taps {n}: {n}', tool=tool),
                at=at)


# decision 7: 3 ★ problems of one type in a row (how many? circle the number: read a five frame, fingers or dots as a numeral, the We Do 1 last step).
# "Draw 3 counters on the five frame" (a big write-in frame: only 1 such problem fits on the sheet) follows as ★★.
_howmany(fiveframe(4, s=56), 4, [3, 4, 5], "counters", F5(4), 0)
_howmany(hand(2, 110), 2, [1, 2, 3], "fingers", FG(2), 1)
_howmany(dotcard(5, 110), 5, [4, 5, 0], "dots", {"k": "dotcards", "n": 5, "layout": "dice"}, 2)
set_stars(L["youdo"][3], 2)          # "Draw 3 counters on the five frame." follows as ★★
set_stars(L["youdo"][4], 2)          # "Match the same number." follows as ★★
_NA = "Reteach the prerequisite: match a numeral to an amount. Put numeral cards 1 to 5 by dot plates."
_OT = "Reteach the prerequisite: one touch, one number. Put counters on a five frame one at a time and count."
fill_teacher(L, {
    "prereq": [(None, _OT), (None, None)],
    "ido": [(None, _NA), (None, "Reteach the prerequisite: zero means none. Take every counter off a five frame: “None. Zero.”")],
    "wedo": [(None, None), (None, _OT), (None, _OT), (None, "Reteach the prerequisite: a full five frame is 5. Fill it, then take 1 off at a time.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _OT), (None, _NA),
              (None, "Reteach the prerequisite: zero means none. Take every counter off a five frame: “None. Zero.”"), (None, _OT)],
    "exit": [("“Count the apples. Circle the number.”", _NA)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Draw counters on the five frame" problems
