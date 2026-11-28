"""PK4 · Deepen understanding (WRM Reception Summer Block 6 Step 1).
Sources: the teaching slides (a boat made from tin foil: how many marbles will the boat hold while staying afloat?
The boat could hold 4 marbles before it sank. How could we change the boat so that it will hold more marbles? Your turn:
make foil or clay boats; whose boat holds the most marbles?), the step page (notes and guidance, key questions, sentence
stems "There are ___ altogether.", "I can see ___ here and ___ there.", "The ___ worked because ...", "I used ___
because ...", adult-led learning: number stories from a small-world scene, collect an animal and draw its legs on a ten
frame, How Many Legs?) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._pk_a import pos, frame, numcards, pkpic
from defs._pk_b3 import shape
from defs._pk_b10 import V, boat, marbles, tenframe, animal, legged, side, stack, caption, opts, arrow, INK

F = lambda s: frame(s, pad=10, fill="#fefefe")   # near-white: not taken for a write-in box (QA)


def _bowl(n, s=170, kind="fish"):
    """a round fish bowl with n fish."""
    W, H = s, s * 0.85
    body = (f'<path d="M{W*0.2},{H*0.12} Q{-W*0.05},{H*0.55} {W*0.22},{H*0.95} L{W*0.78},{H*0.95} Q{W*1.05},{H*0.55} {W*0.8},{H*0.12} Z" fill="#cfeafc" stroke="{INK}" stroke-width="2.6"/>'
            f'<line x1="{W*0.12}" y1="{H*0.3}" x2="{W*0.88}" y2="{H*0.3}" stroke="#7cc4f0" stroke-width="3"/>')
    pts = [(0.33, 0.45), (0.66, 0.45), (0.33, 0.75), (0.66, 0.75), (0.5, 0.6)][:n]
    for fx, fy in pts:
        body += pkpic(kind, W * fx, H * fy, s * 0.26)
    return svg._svg(W, H, body)


def _plate(n, s=180):
    W, H = s, s * 0.7
    body = f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-4}" ry="{H/2-4}" fill="#fefefe" stroke="{INK}" stroke-width="2.6"/>'
    r = s * 0.075
    pts = [(-1, -0.6), (0, -0.6), (1, -0.6), (-1, 0.6), (0, 0.6), (1, 0.6)][:n]
    for i, (dx, dy) in enumerate(pts):
        cx, cy = W / 2 + dx * r * 2.6, H / 2 + dy * r * 1.9
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{["#e8524a", "#5b8def", "#3fae5a", "#f2c300", "#7b4bb7", "#f28c28"][i]}" stroke="{INK}" stroke-width="1.4"/>'
    return svg._svg(W, H, body)


def _ducks(a, b, W=520, H=230):
    """a pond with a ducks on the left and b ducks on the right (a number story: here and there)."""
    body = (f'<ellipse cx="{W/2}" cy="{H/2}" rx="{W/2-6}" ry="{H/2-6}" fill="#7cc4f0" stroke="{INK}" stroke-width="2.6"/>'
            f'<line x1="{W/2}" y1="{H*0.15}" x2="{W/2}" y2="{H*0.85}" stroke="white" stroke-width="3" stroke-dasharray="10 8"/>')
    for i in range(a):
        body += pkpic("duck", W * 0.16 + (i % 2) * W * 0.15, H * 0.36 + (i // 2) * H * 0.32, 64)
    for i in range(b):
        body += pkpic("duck", W * 0.64 + (i % 2) * W * 0.15, H * 0.36 + (i // 2) * H * 0.32, 64)
    return svg._svg(W, H, body)


def _pic(s):
    """a ten frame to color: its squares are not write-in number boxes (keeps the check cell from being sized as a number track)."""
    return s.replace('<rect ', '<rect data-cell="0" ')


L = dict(
    id="PK_Deepen_understanding", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack"],
    grade="PK4",
    title="Deepen understanding",
    ican="I can solve a problem and say how.",
    ccss="",
    wrm="WRM Reception · Summer Block 6 · Step 1",
    warm_domains=["Position", "Shape"],
    prereq=[
        dict(q=f'Circle the plate with more.{V(side(F(_plate(3, 200)), F(_plate(5, 200)), gap=24))}',
             a="the right plate (5 marbles)", slide="Circle the plate with more marbles."),
        dict(q=f'Color 4 boxes.{V(stack(numcards([4], w=70, h=84, fs=56, write=False), tenframe(0, s=46, write=True).replace('fill="white"', 'fill="#fefefe"'), gap=16))}',
             a="4 boxes colored", slide="Show 4 on the ten frame. Color 4 boxes."),
    ],
    intro=dict(
        vocab=[("float", "stay on top of the water"), ("sink", "go down under the water"), ("altogether", "all of them counted")],
        svg=side(caption(boat(4, W=260, H=150), "float"), caption(boat(5, W=260, H=150, sink=True), "sink"), gap=40),
        rule="We try. We count. We change it and try again.",
        stem="There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Count the marbles in the boat.",
             svg=side(caption(boat(4, W=300, H=170), "4 marbles"), arrow(), caption(boat(5, W=300, H=170, sink=True), "5 marbles"), gap=24),
             a="4. “The boat held 4 marbles before it sank.”",
             notes="Make a small foil boat and float it in a water tray. SAY: 'I think it will hold 3 marbles.' Add marbles one at a time and count together: 1, 2, 3, 4. "
                   "Add the 5th: it sinks. SAY: 'The boat held 4 marbles before it sank.' Show 4 on a ten frame."),
        dict(prompt="Show a boat that holds more.",
             svg=side(caption(boat(4, W=240, H=160), "small boat"), arrow(), caption(boat(8, W=340, H=180, size=1.25), "big boat"), gap=24),
             a="make the boat bigger or wider, with higher sides; then count again",
             notes="ASK: 'Why did it sink? How can we change it?' Take ideas. Make a bigger, wider boat. Try again: add marbles and count. "
                   "SAY: 'The big boat worked because it is wider.' Children say: 'The ___ worked because ...'"),
    ],
    wedo=[
        dict(prompt="Color a box for each leg. Count them.",
             svg=stack(side(animal("hen", 2, 130), animal("goat", 4, 130), gap=40), tenframe(0, s=58, write=True), gap=20),
             a="6 legs (2 and 4). “There are 6 legs altogether.”",
             notes="Children close their eyes and pick an animal from a bag (a hen, then a goat). ASK: 'How many legs?' Count the hen's legs: 2. Color 2 boxes. "
                   "Count the goat's legs: 4. Color 4 more. Count all: 6. All say: 'There are 6 legs altogether.'"),
        dict(prompt="Count all the ducks.", svg=_ducks(3, 2),
             a="5. “I can see 3 here and 2 there. There are 5 altogether.”",
             notes="Show a small-world pond. ASK: 'What can you see?' A child points: 3 ducks here, 2 ducks there. Count all: 5. "
                   "All say: 'I can see 3 here and 2 there. There are 5 altogether.' Ask: 'What other number story can you make?'"),
        dict(prompt="Find the boat with the most marbles.",
             svg=side(caption(boat(3, W=220, H=150), "Ali"), caption(boat(6, W=220, H=150), "Mona"), caption(boat(4, W=220, H=150), "Sara"), gap=20),
             a="Mona's boat (6 marbles). 6 is the most.",
             notes="Count the marbles in each boat together: 3, 6, 4. ASK: 'Whose boat held the most?' (Mona's) 'How do you know?' Line up the marbles in 3 rows to compare. "
                   "ASK: 'Why do you think it held more?'"),
        dict(prompt="Count all the legs. A fish has 0.",
             svg=stack(side(animal("fish", 0, 120), animal("hen", 2, 130), gap=40), tenframe(0, s=58, write=True), gap=20),
             a="2. The fish has 0 legs, the hen has 2. “There are 2 legs altogether.”",
             notes="Read How Many Legs? ASK: 'How many legs does a fish have?' (0, none) Color 0 boxes. 'The hen?' (2) Color 2 boxes. "
                   "Count: 2 altogether. SAY: 'Zero means none.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the marbles. Circle the number.", svg=stack(boat(5, W=320, H=180), numcards([4, 5, 6], w=64, h=76, fs=50, gap=22, write=False), gap=16, write=True),
             a="5"),
        dict(stars=1, prompt="Circle the boat with the most marbles.", svg=stack(F(boat(3, W=280, H=150)), F(boat(7, W=280, H=150)), F(boat(5, W=280, H=150)), gap=14, write=True),
             a="the middle boat (7 marbles)"),
        dict(stars=2, prompt="Count the legs. Color a box for each leg.", svg=stack(side(animal("hen", 2, 120), animal("hen", 2, 120), gap=30), tenframe(0, s=56, write=True).replace('fill="white"', 'fill="#fefefe"'), gap=18),
             a="4 boxes colored (2 legs and 2 legs)"),
        dict(stars=3, prompt="Count all the fish. Circle the number.", svg=stack(side(_bowl(4, 160), _bowl(3, 160), gap=30), numcards([6, 7, 8], w=64, h=76, fs=50, gap=22, write=False), gap=16, write=True),
             a="7 (4 here and 3 there)"),
    ],
    exit=[
        dict(wide=True, prompt="Count the marbles. Color 1 box for each marble.", svg=side(boat(6, W=340, H=190), tenframe(0, s=56, write=True), gap=40), work="", multistep=False,
             a="6. “There are 6 altogether.” Then: “I would make the boat bigger because ...”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the ball <b>under</b> the table.{V(side(F(pos("ball", "on", "table", W=170, H=140)), F(pos("ball", "under", "table", W=170, H=140)), gap=24))}',
         a="the second picture (the ball is under the table)", slide="Circle the ball under the table.", strand="Position", when="last week", calc=False),
    dict(q=f'Circle the <b>triangle</b>.{V(stack(opts(shape("square", 90), shape("tri", 90), gap=24), opts(shape("circle", 90)), gap=18))}',
         a="the triangle (top right)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will solve problems. We will count and say how."

# ---------- Guide D (Reception Sum B6 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Summer · Block 6 · Step 1 · Deepen understanding"
L["guide_url"] = "https://drive.google.com/file/d/1R5kv0HvyQKB23odi7t9v4NW3pseKRZ43/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We solve a real problem: predict, try, count, change it and try again, and say how: “There are ___ altogether.” “The ___ worked because ...”</p>
<div class="dnm"><b>Do not miss:</b> the try again. Ask “Why did it sink? How can we change it?” before moving on.</div>
<h4>Key model</h4><p>A foil boat in a water tray, marbles added one at a time, the count kept on a ten frame.</p>
<h4>Avoid</h4><p>One right answer or one way to record. A spoken reason is enough.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each box aloud; children point first, then circle. Review: position (under), shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Which plate has more?</li><li>Show 4 on a ten frame.</li></ul>
<div class="dnm"><b>Gate:</b> if counting or comparing is not secure, use the simpler problem (How Many Legs? counting) instead of the open boat investigation.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>float</b> = stay on top of the water</li><li><b>sink</b> = go down under the water</li><li><b>altogether</b> = all of them counted</li></ul>
<h4>Teacher words</h4><ul><li>“What can you see? How do you see it?”</li><li>“Why do you think that happened?”</li><li>“How can we try again?”</li></ul>
<h4>Routine</h4><p>Predict it, try it, count it, say why, change it, try again.</p>
<h4>Resources</h4><p>Tin foil or modeling clay, marbles, a water tray, ten frames and counters, small-world animals in a bag, a small-world pond with ducks.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Predict: “How many marbles will it hold?”</li><li>Add marbles one at a time and count. It sinks at 5: it held 4.</li><li>Change the boat and try again.</li></ol>
<h4>Watch for</h4><ul><li><b>Gives up when it sinks:</b> “Why did it sink? How can we change it?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Count animal legs on a ten frame, make a number story from a pond, compare 3 boats (most), a fish with 0 legs.</p>
<h4>Watch for</h4><ul><li><b>Miscounts:</b> “Touch and count each one.” Use the ten frame.</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Real marbles, counters and ten frames on the tables. The real investigation (make and test a boat) runs in small groups with an adult.</p>
<h4>Skip if overloaded</h4><p>Protect: count, say “There are ___ altogether.”, try again. Leave the ★★★ fish until counting 2 groups is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time, at the child's boat)</h4><ul><li>“How many marbles did your boat hold?” Child says: “There are ___ altogether.”</li><li>“What did you change?” Child says: “I used ___ because ...”</li></ul>
<h4>Show call</h4><p>Show two boats' results. “Whose held the most? Why do you think that happened? How could we try again?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ altogether.” “I can see ___ here and ___ there.” “The ___ worked because ...” “I used ___ because ...”</p>
<h4>Support</h4><p>A ten frame and real counters to hold the count.</p>
<h4>Resources</h4><p>WRM Reception Summer Block 6 Step 1 slides and adult-led ideas (foil boats and marbles, legs on a ten frame, number stories from a small-world scene). Books: Who Sank the Boat?, Mr Gumpy's Outing, Billy's Bucket, How Many Legs?</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.",
    steps=["Read each box aloud.", "Children point first.", "Then they circle.", "Check the answers together."],
    point="Warm-up is review, not new learning. Box 1 is easier. Box 2 is harder.",
    tier2="Act “under” with a real ball and a table. Trace each shape with a finger and count the corners.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find the plate with more marbles.",
        steps=["Count the marbles on each plate.", "Say: 3 and 5.", "Circle the plate with more."],
        tools=[{"k": "counters", "n": 5, "color": "red"}, {"k": "numbertrack", "from": 1, "to": 5}],
        point="Count each plate and compare: the bigger number has more. Matching one to one shows it too.", say="“Which plate has more? How do you know?”", ell="Frame: “This plate has more.”",
        tier2="Match the marbles one to one with real counters.",
        watch="Circling the bigger-looking plate. Response: “Looking big is not more. Count them. Which number is more?”"),
    _gd(intro="In this problem we show 4 on a ten frame.",
        steps=["Start at the top left box.", "Color 1 box for each number: 1, 2, 3, 4.", "Stop at 4."],
        tools=[{"k": "tenframe", "count": 4}],
        point="Record a count on a ten frame: 1 box for each thing, so 4 boxes show 4.", say="“Show me 4. How do you know you colored 4?”", ell="Count aloud as each box is colored.",
        tier2="Put 4 real counters on the frame first.",
        watch="Coloring 5 boxes. Response: “Count the boxes you colored. Is it 4? 1 box for each.”",
        stuck="Gate: if a child cannot show 4 on a ten frame, practice filling a ten frame one by one first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: float, sink, altogether.", point="We try, count, change it and try again.",
                       ell="Pre-teach 3 words: float (flat hand on top), sink (hand goes down), altogether (sweep both arms in).",
                       student="“There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Float and sink real things in a water tray: a cork, a stone.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find how many marbles the boat can hold.",
        steps=["Predict: “I think 3.”", "Add 1 marble at a time and count.", "It sinks at 5.", "Say: “The boat held 4 marbles.”"],
        tools=[{"k": "tenframe", "count": 4}, {"k": "counters", "n": 5, "color": "red"}],
        point="Predict, try and count. The boat held 4: the 5th marble made it sink, so we count the ones before.", say="“How many do you think? Let's try. How many before it sank? How do you know?”", student="“The boat held 4 marbles before it sank.”",
        ell="Float and sink gestures with each marble.", tier2="A child adds the marbles; the class counts.",
        watch="Counting the marble that sank. Response: “It sank at 5. That one was too many. How many before it sank?”"),
    _gd(intro="In this problem we change the boat to hold more.",
        steps=["Ask: “Why did it sink?”", "Make the boat bigger and wider.", "Try again and count.", "Say why it worked."],
        tools=[{"k": "tenframe", "count": 8}],
        point="Change one thing and try again: a bigger boat has more room, so it can hold more marbles.", say="“How can we change it? Why will that help?”", student="“The big boat worked because it is wider.”",
        ell="Frame: “The ___ worked because ...”", tier2="Forced choice: “a bigger boat or a smaller boat?”",
        watch="Repeating the same boat. Response: “The same boat holds the same. What will you change?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count the legs of a hen and a goat.",
        steps=["Count the hen's legs: 2. Color 2 boxes.", "Count the goat's legs: 4. Color 4 more.", "Count all the colored boxes: 6."],
        tools=[{"k": "tenframe", "count": 6}],
        point="A box for each leg: 2 and 4 make 6 legs. The ten frame keeps the count for us.", say="“How many legs altogether? How do you know?”", student="“There are 6 legs altogether.”",
        ell="Frame: “There are ___ legs altogether.”", tier2="Touch each leg on a toy animal while counting.",
        watch="Counting the goat's legs as 2. Response: “Touch each leg. 1, 2, 3, 4. One box for each leg.”"),
    _gd(intro="In this problem we make a number story with ducks.",
        steps=["Count the ducks here: 3.", "Count the ducks there: 2.", "Count them all: 5.", "Say the number story."],
        tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 5, "color": "yellow"}],
        point="See 2 groups, then put them together: 3 and 2 make 5 ducks altogether.", say="“What can you see? How do you see it?”", student="“I can see 3 here and 2 there. There are 5 altogether.”",
        ell="Frame: “I can see ___ here and ___ there.”", tier2="Put yellow counters on the ducks and count them.",
        watch="Saying 3 and 2 only. Response: “Those are the groups. How many altogether? Count them all.”"),
    _gd(intro="In this problem we find whose boat held the most.",
        steps=["Count each boat: 3, 6, 4.", "Line the marbles up to compare.", "Find the most: 6.", "Say whose boat."],
        tools=[{"k": "numbertrack", "from": 1, "to": 6}, {"k": "counters", "n": 6, "color": "red"}],
        point="Compare 3 results: the biggest number is the most. 6 is more than the others.", say="“Whose boat held the most? How do you know?”", student="“Mona's boat held the most. 6 is the most.”",
        ell="Frame: “___'s boat held the most.”", tier2="Make 3 towers of cubes and compare the heights.",
        watch="Choosing the biggest-looking boat. Response: “Big boat is not most marbles. Count the marbles. Which number is most?”"),
    _gd(intro="In this problem we count legs. A fish has no legs.",
        steps=["Count the fish's legs: 0. Color no boxes.", "Count the hen's legs: 2. Color 2 boxes.", "Count all: 2."],
        tools=[{"k": "tenframe", "count": 2}],
        point="Zero means none. A fish has 0 legs, so only the hen's 2 legs count.", say="“How many legs does a fish have? So how many legs altogether?”", student="“The fish has 0 legs. There are 2 legs altogether.”",
        ell="Show an empty hand for 0: “none”.", tier2="Hold a toy fish: “Find a leg. None.”",
        watch="Counting the fins as legs. Response: “Fins help it swim. Legs help it walk. The fish has 0 legs.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the marbles in the boat.",
        steps=["Touch each marble.", "Count: 1, 2, 3, 4, 5.", "Circle 5."],
        tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 5, "color": "red"}],
        point="Count the marbles: one number each. The last number is how many.", ell="Frame: “There are 5 altogether.”", tier2="Put a counter on each marble.",
        tell="“Touch each one once.”",
        watch="Counting one marble twice. Response: “One number for each marble. Touch it as you count.”"),
    _gd(intro="In this problem we find the boat with the most marbles.",
        steps=["Count each boat: 3, 7, 5.", "Find the biggest number: 7.", "Circle that boat."],
        tools=[{"k": "numbertrack", "from": 1, "to": 7}],
        point="Count each boat, then compare: 7 is the most.", ell="Frame: “This boat has the most.”", tier2="Build a cube tower for each boat.",
        tell="“Count each boat first.”",
        watch="Circling the last boat counted. Response: “Which number is most: 3, 7 or 5? Line them up as towers.”"),
    _gd(intro="In this problem we count the legs of 2 hens.",
        steps=["Count the legs of hen 1: 2.", "Count the legs of hen 2: 2.", "Color 1 box for each leg: 4."],
        tools=[{"k": "tenframe", "count": 4}],
        point="★★ 1 box for each leg: 2 legs and 2 legs fill 4 boxes.", ell="Frame: “There are 4 legs altogether.”", tier2="Touch each leg and color a box straight away.",
        tell="“1 box for each leg.”",
        watch="Coloring 2 boxes (one per hen). Response: “We count the legs, not the hens. Each hen has 2.”"),
    _gd(intro="In this problem we count the fish in 2 bowls.",
        steps=["Count the fish here: 4.", "Count the fish there: 3.", "Count them all: 7.", "Circle 7."],
        tools=[{"k": "tenframe", "count": 7}, {"k": "counters", "n": 7, "color": "red"}],
        point="★★★ 4 fish and 3 fish make 7 altogether.", ell="Frame: “I can see 4 here and 3 there. There are 7 altogether.”", tier2="Put a counter on each fish, then count the counters.",
        tell="“Count both bowls.”",
        watch="Circling 4 (one bowl). Response: “That is one bowl. Altogether is both bowls. Count all the fish.”", reveals="Joins 2 groups and counts all to 7."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the marbles in the boat.",
        steps=["Count the marbles: 6.", "Color 6 boxes.", "Say: “There are 6 altogether.”", "Say what you would change."],
        tools=[{"k": "tenframe", "count": 6}],
        point="Count a result and explain a change: say why it will hold more.", reveals="Counts 6 and gives a reason (“I would make it bigger because ...”). Note who cannot say why.",
        ell="Frames: “There are ___ altogether.” “I used ___ because ...”", tier2="Allow pointing and counting with the teacher.",
        watch="Saying 5. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([7, 8, 9]), _E[1], w.night(when="last term"), _E[0]])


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

_TF = lambda n: {"k": "tenframe", "count": n, "frames": 1}
_OB = lambda kind, n, col=None: {"k": "objects", "kind": kind, "n": n, **({"color": col} if col else {})}
_add26(L, {
    "prereq": [
        (None, None, _S(["Put 3 counters on one plate and 5 on the other.", "Line them up in 2 rows, one under one.", "The row that goes on is more: 5."],
                        ["Draw a line from each marble to one on the other plate.", "The plate with marbles left over has more."], "“5 is more than 3: it has some left over.”",
                        [{"k": "compare", "a": 3, "b": 5}, _TF(5)])),
        (None, None, _S(["Put 4 counters on a ten frame, one in each box.", "Count: 1, 2, 3, 4. Stop."], ["Color 1 box, say 1.", "Keep going and stop at 4."],
                        "“One box for each number. Stop at 4.”", [_TF(4), {"k": "fingers", "n": 4}])),
    ],
    "ido": [
        (None, None, _S(["Float a small foil boat in a tub.", "Add marbles one at a time and count.", "It sinks at 5: it held 4."], ["Point to the floating boat: count 4.", "Point to the sinking boat: 5 is too many."],
                        "“The boat held 4. The 5th made it sink.”", [_TF(4), _TF(5)])),
        (None, None, _S(["Make a bigger foil boat with higher sides.", "Add marbles one at a time and count.", "It holds more: 8."], ["Point to the small boat: 4.", "Point to the big boat: 8. 8 is more."],
                        "“A bigger boat holds more marbles.”", [_TF(8), {"k": "compare", "a": 4, "b": 8}])),
    ],
    "wedo": [
        (None, None, _S(["Put a counter on each leg: hen 2, goat 4.", "Move the counters onto a ten frame.", "Count them all: 6."], ["Color 2 boxes for the hen, 4 for the goat.", "Count all the colored boxes: 6."],
                        "“2 legs and 4 legs make 6 legs altogether.”", [_TF(6), {"k": "partwhole", "whole": 6, "parts": [2, 4]}])),
        (None, None, _S(["Put 3 toy ducks here and 2 there.", "Count them all, touching each one: 5."], ["Draw 3 dots and 2 dots.", "Count all the dots: 5."],
                        "“3 here and 2 there: 5 altogether.”", [_TF(5), {"k": "dotcards", "n": 5, "layout": "frame", "parts": [3, 2]}])),
        (None, None, _S(["Make 3 towers of cubes: Ali 3, Mona 6, Sara 4.", "Stand them side by side. The tallest has the most."], ["Point to each boat and count: 3, 6, 4.", "Find 6 on the number track: the furthest along."],
                        "“6 is the most: it comes last when we count.”", [{"k": "numbertrack", "from": 1, "to": 6, "marker": 6}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "Ali", "len": 3, "color": "red"}, {"name": "Mona", "len": 6, "color": "blue"}, {"name": "Sara", "len": 4, "color": "yellow"}]}])),
        (None, None, _S(["Put a counter on each leg: the fish has none, the hen has 2.", "Count the counters: 2."], ["Color 0 boxes for the fish, 2 for the hen.", "Count: 2."],
                        "“0 and 2 make 2 legs altogether.”", [_TF(2), {"k": "partwhole", "whole": 2, "parts": [0, 2]}])),
    ],
    "youdo": [
        (None, None, _S(["Put a counter on each marble.", "Count the counters: 5."], ["Touch each marble and count.", "Circle 5."],
                        "“The last number tells how many: 5.”", [_TF(5), {"k": "numcards", "from": 4, "to": 6}])),
        (None, None, _S(["Make cube towers for each boat: 3, 7, 5.", "Stand them side by side. The tallest has the most: 7."], ["Count each boat: 3, 7, 5.", "Find which comes last on the track: 7."],
                        "“7 is the most.”", [{"k": "numbertrack", "from": 1, "to": 7, "marker": 7}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "boat 1", "len": 3, "color": "red"}, {"name": "boat 2", "len": 7, "color": "blue"}, {"name": "boat 3", "len": 5, "color": "yellow"}]}])),
        (None, None, _S(["Put a counter on each hen leg: 2 and 2.", "Move them onto a ten frame. Count: 4."], ["Color 1 box for each leg.", "Count the colored boxes: 4."],
                        "“2 legs and 2 legs make 4 legs.”", [_TF(4), {"k": "partwhole", "whole": 4, "parts": [2, 2]}])),
        (None, None, _S(["Put 4 counters in one bowl and 3 in the other.", "Count them all: 7."], ["Draw 4 dots and 3 dots.", "Count all the dots: 7. Circle 7."],
                        "“4 here and 3 there: 7 altogether.”", [_TF(7), {"k": "dotcards", "n": 7, "layout": "frame", "parts": [4, 3]}])),
    ],
    "exit": [
        (None, None, _S(["Put a counter on each marble.", "Move each one onto a ten frame. Count: 6."], ["Color 1 box for each marble.", "Count the colored boxes: 6."],
                        "“One box for each marble: 6 altogether.”", [_TF(6), _OB("ball", 6)])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Say the numbers: 7, 8, 9.", "Say the next number.", "It is 10."],
          point="The next number is 1 more: after 9 comes 10.", ell="Frame: “After 9 comes 10.”", tier2="Step along a floor number track.",
          watch="Saying 8. Response: “Count on from 9.”", tools=[{"k": "numbertrack", "from": 6, "to": 11, "marker": 9, "hide": [10]}],
          support=_S(["Walk on a floor number track: 7, 8, 9.", "Step 1 more and say it: 10."], ["Point to 7, 8, 9 on the track.", "Step 1 box along: 10."],
                     "“1 more than 9 is 10.”", [{"k": "numbertrack", "from": 6, "to": 11, "marker": 9, "hide": [10]}, _TF(9)])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 corners.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Count the corners: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
          support=_S(["Hold a circle, a square and a triangle block.", "Touch each corner and count."], ["Draw a triangle.", "Dot its 3 corners."],
                     "“3 corners, 3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the night picture.", steps=["Look at both pictures.", "Find the moon.", "Circle the night picture."],
          point="At night it is dark and we see the moon and stars.", ell="Frame: “It is night. I see the moon.”", tier2="Talk about day and night: sun, moon.",
          watch="Circling the sunny picture. Response: “Do we see the sun at night?”", tools=[{"k": "clock", "time": "8:00"}],
          support=_S(["Hold up a sun card and a moon card.", "Act: wake up (sun), sleep (moon)."], ["Point to the sun: day.", "Point to the moon: night. Circle it."],
                     "“Night is dark. We see the moon.”", [{"k": "clock", "time": "8:00"}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at each picture.", "Find the ball below the table.", "Circle that picture."],
          point="Under means below something: the table is over the ball.", ell="Frame: “The ball is under the table.”", tier2="Put a real ball on, then under, a table.",
          watch="Circling the ball on the table. Response: “Is the ball below the table?”", tools=[{"k": "position", "obj": "ball", "hide": True}],
          support=_S(["Put a ball on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table in each picture.", "Is the ball below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "ball", "hide": True}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_UH = lambda *it: b.UM(*it, mode="height", unit="cubes", units=True)
set_best(L, {
    "warm": [
        [b.NT(6, 11, marker=9, hide=[10]), b.TF(9), b.FG(9)],
        [b.S2("circle", "square", "triangle", show=["vertices"], hide=True), b.PB(["triangle"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
        [b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00"}],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
    ],
    "prereq": [
        [b.ML(3, 5, "marble", "marble"), b.CMP(3, 5), b.FV(5)],
        [b.TF(4), b.CM(4, "counter", "line"), b.FG(4)],
    ],
    "ido": [
        [b.CM(4, "marble", "line"), b.FV(4), b.FV(5)],
        [b.TF(8), b.CMP(4, 8), b.CT(4, 8)],
    ],
    "wedo": [
        [b.MAT(6, [2, 4], kind="leg", start="parts"), b.TF(2, 4), b.PW(6, [2, 4])],
        [b.MAT(5, [3, 2], kind="duck", start="parts"), b.TF(3, 2), b.DC(5, "frame", parts=[3, 2])],
        [_UH(("Ali", 3, "red"), ("Mona", 6, "blue"), ("Sara", 4, "green")), b.NT(1, 6, marker=6), b.CT(3, 6, 4)],
        [b.PW(2, [0, 2]), b.TF(0, 2), b.MAT(2, [0, 2], kind="leg", start="parts")],
    ],
    "youdo": [
        [b.CM(5, "marble", "scatter"), b.TF(5), b.NC(4, 6)],
        [_UH(("boat 1", 3, "red"), ("boat 2", 7, "blue"), ("boat 3", 5, "green")), b.NT(1, 7, marker=7), b.CT(3, 7, 5)],
        [b.TF(2, 2), b.MAT(4, [2, 2], kind="leg", start="parts"), b.PW(4, [2, 2])],
        [b.MAT(7, [4, 3], kind="fish", start="parts"), b.TF(4, 3), b.DC(7, "frame", parts=[4, 3])],
    ],
    "exit": [
        [b.CM(6, "marble", "scatter"), b.TF(6), b.OB("ball", 6)],
    ],
})
set_support_tools(L, {
    "warm": [(b.NT(6, 11, marker=9, hide=[10]), b.TF(9)), (b.PB(["triangle", "square"]), b.S2("circle", "square", "triangle", show=["vertices"])),
             (b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00"}), (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="under"), b.POS("ball"))],
    "prereq": [(b.ML(3, 5, "counter", "counter"), b.ML(3, 5, "marble", "marble")), (b.FV(4), b.FG(4))],
    "ido": [(b.CM(4, "marble", "line"), b.FV(5)), (b.TF(8), b.CMP(4, 8))],
    "wedo": [(b.MAT(6, [2, 4], kind="leg", start="parts"), b.PW(6, [2, 4])), (b.MAT(5, [3, 2], kind="duck", start="parts"), b.DC(5, "frame", parts=[3, 2])),
             (b.CT(3, 6, 4), _UH(("Ali", 3, "red"), ("Mona", 6, "blue"), ("Sara", 4, "green"))), (b.FV(2), b.PW(2, [0, 2]))],
    "youdo": [(b.CM(5, "marble", "scatter"), b.NC(4, 6)), (b.CT(3, 7, 5), _UH(("boat 1", 3, "red"), ("boat 2", 7, "blue"), ("boat 3", 5, "green"))),
              (b.TF(2, 2), b.PW(4, [2, 2])), (b.MAT(7, [4, 3], kind="fish", start="parts"), b.DC(7, "frame", parts=[4, 3]))],
    "exit": [(b.CM(6, "marble", "scatter"), b.TF(6))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 6, 'to': 11, 'marker': 9, 'hide': [10]}),
        dict(mode='point', prompt='Point to the triangle.', choices=['top', 'bottom'], answer='top', at='top', correct_when='Points to the triangle (top right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['vertices'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the moon)', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the plate with more marbles.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right plate (5 marbles)', tool={'k': 'matchline', 'a': 3, 'b': 5, 'kind_a': 'marble', 'kind_b': 'marble'}),
        dict(mode='build', prompt='Show 4 on the ten frame.', correct_when='Builds it: 4 boxes colored', tool={'k': 'tenframe', 'count': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many marbles on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. “The boat held 4 marbles before it sank.”', tool={'k': 'countmat', 'n': 4, 'kind': 'marble', 'layout': 'line'}),
        dict(mode='build', prompt='Show a boat that holds more.', correct_when='Builds it: make the boat bigger or wider, with higher sides; then count again', tool={'k': 'tenframe', 'count': 8}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 legs (2 and 4). “There are 6 legs altogether.”', tool={'k': 'partmat', 'whole': 6, 'parts': [2, 4], 'start': 'parts', 'kind': 'leg'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. “I can see 3 here and 2 there. There are 5 altogether.”', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'parts', 'kind': 'duck'}),
        dict(mode='point', prompt='Point to the boat with the most marbles.', correct_when="Points to Mona's boat (6 marbles). 6 is the most.", tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Ali', 'len': 3, 'color': 'red'}, {'name': 'Mona', 'len': 6, 'color': 'blue'}, {'name': 'Sara', 'len': 4, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many legs on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2. The fish has 0 legs, the hen has 2. “There are 2 legs altogether.”', tool={'k': 'partwhole', 'whole': 2, 'parts': [0, 2]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many marbles.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'countmat', 'n': 5, 'kind': 'marble', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the boat with the most marbles.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle boat (7 marbles)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'boat 1', 'len': 3, 'color': 'red'}, {'name': 'boat 2', 'len': 7, 'color': 'blue'}, {'name': 'boat 3', 'len': 5, 'color': 'green'}], 'unit': 'cubes', 'units': True}),
        dict(mode='build', prompt='Put a counter on a box for each leg.', correct_when='Builds it: 4 boxes colored (2 legs and 2 legs)', tool={'k': 'tenframe', 'count': 2, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7 (4 here and 3 there)', tool={'k': 'partmat', 'whole': 7, 'parts': [4, 3], 'start': 'parts', 'kind': 'fish'}),
    ],
    "exit": [
        dict(mode='build', prompt='Put a counter on 1 box for each marble.', correct_when='Builds it: 6. “There are 6 altogether.” Then: “I would make the boat bigger because ...”', tool={'k': 'countmat', 'n': 6, 'kind': 'marble', 'layout': 'scatter'}),
    ],
})
