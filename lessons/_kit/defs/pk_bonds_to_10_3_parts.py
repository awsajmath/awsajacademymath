"""PK4 · Bonds to 10 (3 parts) (Spring Block 5, Step 10).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 10: the teaching slides (10 ducks on a log, in a pond and
on the grass: 4, 5 and 1; 2, 5 and 3; 3, 3 and 4; 0, 8 and 2; "There are ___ here, ___ there and ___ there. There are
___ in all."), the step page (notes and guidance, key questions, sentence stems, adult-led activities: beans in 3
colors, a ten frame or egg box in 3 colors, a 10-piece number shape, the duck pond, a dice-sticker train with 3
train cars) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, pos
from defs._pk_b6 import scene, train, tenframe, pombox, rows_of, numcards

V = lambda s: f'<div class="vis">{s}</div>'
F = lambda s: frame(s, pad=8)
RYB = lambda r, y, b: ["R"] * r + ["Y"] * y + ["B"] * b

def _pic(s):
    """a ten frame as a picture: its squares are not write-in boxes (keeps the check cell from being sized as a number track)."""
    return s.replace('<rect ', '<rect data-cell="0" ')


L = dict(
    id="PK_Bonds_to_10_3_parts", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "numbertrack"],
    grade="PK4",
    title="Bonds to 10 (3 parts)",
    ican="I can make 10 with 3 parts.",
    ccss="K.OA.A.1, K.OA.A.4",
    wrm="WRM Reception · Spring Block 5 · Step 10",
    warm_domains=["Position", "Number"],
    prereq=[
        dict(q=f'Count the gaps. Circle how many more make 10.{V(stack(_pic(tenframe(6, s=60)), numcards([3, 4, 5], w=60, h=72, fs=46), gap=18))}', a="4",
             slide="Count the gaps. Circle how many more make 10."),
        dict(q=f'Count all the ducks.{V(rows_of([5, 5], "duck", s=56, gap=12))}', a="10", slide="Count all the ducks."),
    ],
    intro=dict(
        vocab=[("part", "some of them"), ("in all", "all of them"), ("none", "not any: 0")],
        svg=scene(4, 5, 1, W=560, H=236, s=38),
        rule="10 can be made of 3 parts.",
        stem="There are ___ here, ___ there and ___ there. There are ___ in all.",
    ),
    ido=[
        dict(prompt="Count the ducks. Explain what you see.", svg=scene(4, 5, 1),
             a="“There are 4 here, 5 there and 1 there. There are 10 in all.”",
             notes="SAY: 'What do you see?' Point to the log: count 4. The pond: 5. The grass: 1. Sweep all 3 places: '10 in all.' "
                   "All say the stem. SAY: '3 parts, still 10.'"),
        dict(prompt="Count the ducks again. Explain what you see.", svg=scene(2, 5, 3),
             a="“There are 2 here, 5 there and 3 there. There are 10 in all.”",
             notes="SAY: 'The ducks moved.' Count each place: 2 on the log, 5 in the pond, 3 on the grass. Count all from 1: 10. "
                   "SAY: 'A different way. Still 10 in all.'"),
    ],
    wedo=[
        dict(prompt="Count each part. Find 3 parts.", svg=scene(3, 3, 4),
             a="“There are 3 here, 3 there and 4 there. There are 10 in all.”",
             notes="A child points and counts the log: 3. Another counts the pond: 3. Another the grass: 4. "
                   "ASK: 'How many in all?' Count all together: 10. All say the stem."),
        dict(prompt="Count the ducks. Explain: is it still 10?", svg=scene(0, 8, 2),
             a="“There are 0 here, 8 there and 2 there. There are 10 in all.”",
             notes="ASK: 'How many on the log?' (none, 0) 'In the pond?' 8. 'On the grass?' 2. "
                   "SAY: 'None on the log. That part is 0. Still 10 in all.'"),
        dict(prompt="Count red and yellow. How many blue make 10?", svg=tenframe(8, s=72, cols=RYB(5, 3, 0)),
             a="2 blue. “5 red, 3 yellow and 2 blue. 10 in all.”",
             notes="Children shake 10 beans or counters in 3 colors and drop them. On the class ten frame: 5 red, 3 yellow. "
                   "ASK: 'How many gaps?' (2) A child fills them with blue. Count all: 10."),
        dict(prompt="Find the dots for the last train car. Make 10.", svg=train([4, 3, None], s=110),
             a="3 dots. “4, 3 and 3 make 10.”",
             notes="Count the dots on train car 1 (4) and train car 2 (3): 7 so far. Count on with fingers to 10: 8, 9, 10. "
                   "ASK: 'How many dots on the last train car?' (3) Children build it with counters, then check: 10 dots."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the ducks in each place. Circle how many in all.",
             svg=stack(scene(2, 3, 5, W=400, H=260, s=28), numcards([3, 5, 10], w=60, h=72, fs=46), gap=16),
             a="10"),
        dict(stars=1, prompt="Color 6 red, 2 yellow, 2 blue.", svg=tenframe(10, "ring", s=40),
             a="6 red, 2 yellow and 2 blue: 10 in all"),
        dict(stars=2, prompt="Count the red and the yellow. Draw blue counters to make 10.",
             svg=stack(side(pombox(["R"], s=40, kind="counter"), pombox(["YYY", "YY"], s=40, kind="counter"), gap=16), pombox(["   ", "   "], s=40, kind="counter"), gap=16),
             a="4 blue counters drawn"),
        dict(stars=3, prompt="Draw 10 ducks. Draw some on the log, pond and grass.", svg=scene(0, 0, 0, W=600, H=260).replace('<svg ', '<svg data-write="1" ', 1),
             a="any 3 parts that make 10, for example 3, 5 and 2"),
    ],
    exit=[
        dict(wide=True, prompt="Explain: “___ here, ___ there and ___ there. ___ in all.”",
             svg=side(pombox(["RRR", "RRR"], s=56, kind="counter"), pombox(["YYY"], s=56, kind="counter"), pombox(["B"], s=56, kind="counter"), gap=40), work="",
             a="“6 here, 3 there and 1 there. 10 in all.”"),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the cat <b>under</b> the table.{V(side(F(pos("cat", "on", "table", W=170, H=140)), F(pos("cat", "under", "table", W=170, H=140)), gap=24))}',
         a="picture 2", slide="Circle the cat under the table.", strand="Position", when="last term", calc=False),
    dict(q=f'Count 5 and 5. Find how many altogether.{V(stack(side(rows_of([3, 2], "apple", s=48, gap=10), rows_of([3, 2], "apple", s=48, gap=10), gap=40), numcards([5, 9, 10], w=60, h=72, fs=46), gap=16))}',
         a="10", slide="Count 5 and 5. Find how many altogether.", strand="Number", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will make 10 with 3 parts."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B5 Step 10), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 10 · Bonds to 10 (3 parts)"
L["guide_url"] = "https://drive.google.com/file/d/15qGSIrdpcaNYe89EBjMC2IUe8z4H-ui8/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 can be made of 3 parts. Children say: “There are ___ here, ___ there and ___ there. There are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> count all 3 parts; a part can be 0.</div>
<h4>Key model</h4><p>A small-world scene in 3 places (log, pond, grass) with 10 ducks; a ten frame or egg box in 3 colors.</p>
<h4>Avoid</h4><p>The + and = signs. Only ever using 2 parts.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (under the table), box 2 is harder (5 and 5 in all). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>6 and how many make 10 (ten frame).</li><li>Touch and count 10 ducks.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say “6 and 4 make 10” on a ten frame, go back to bonds to 10 in 2 parts before 3 parts.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of them (point to one place)</li><li><b>in all</b> = all of them (sweep all 3 places)</li><li><b>none</b> = not any: 0</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“How many here? How many there? And there?”</li><li>“Is it still 10? How do you know?”</li></ul>
<h4>Resources</h4><p>10 toy ducks and a small-world pond with a log and grass, beans or counters in 3 colors, ten frames or egg boxes, dice-pattern stickers on toy train train cars.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: 6 and 4 make 10.</li><li>Ducks 4, 5 and 1: say the stem.</li><li>Move the ducks: 2, 5 and 3, still 10.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts only 2 places:</b> “And here? Count all 3 parts.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Ducks 3, 3 and 4; ducks 0, 8 and 2 (a part of 0); beans in 3 colors on a ten frame; the dice-sticker train.</p>
<h4>Watch for</h4><ul><li><b>Will not accept a part of 0:</b> “None on the log. That part is 0. Still 10.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Red, yellow and blue crayons and counters on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: count 3 parts, say 10 in all. Start with 2 parts filled and ask how many more make 10. Leave the ★★★ drawing until 3 parts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, objects or point and say)</h4><ul><li>3 groups: 6, 3 and 1. “6 here, 3 there and 1 there. 10 in all.”</li><li>If time: empty one group and move them: “Still 10? A part can be 0.”</li></ul>
<h4>Show call</h4><p>Show 10 in 3 parts (3, 3 and 4), then move some to a new split. “Is it still 10? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___ here, ___ there and ___ there.” “There are ___ in all.” “10 is made of ___, ___ and ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 10 slides and adult-led ideas (duck pond, beans in 3 colors, a 10-piece number shape, a dice-sticker train), redrawn. Materials: toy ducks, counters in 3 colors, ten frames, crayons.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: position (last term) and 5 and 5 make 10 (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: put a toy cat under a real table; count the apples with a finger.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find how many more make 10.",
        steps=["Count the counters: 6.", "Count the empty boxes: 4.", "Say: “6 and 4 make 10.”", "Circle 4."],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [6, "?"], "answer": 4}],
        point="6 and 4 make 10. The empty boxes show the other part, because a full frame is 10.", say="“6 and how many make 10? How do you know?”", ell="Frame: “6 and ___ make 10.”",
        tier2="Fill the gaps with real counters, then count them.",
        watch="Circling 6. Response: “6 is the part we can see. The empty boxes are the other part. Count them.”",
        stuck="Gate: if a child cannot find the missing part on a ten frame, go back to bonds to 10 in 2 parts."),
    _gd(intro="In this problem we count all the ducks.",
        steps=["Touch each duck once.", "Say one number for each duck.", "Say the last number: 10."],
        tools=[{"k": "counters", "n": 10, "color": "yellow", "rows": 5}, {"k": "tenframe", "count": 10}],
        point="Count all 10, touching each once. Keep going past the first row: the whole is every duck.", say="“Count them all. How do you know you got every one?”", ell="Frame: “There are 10 ducks.”",
        tier2="Put a counter on each duck as you count.",
        watch="Stopping at the end of the first row: 5. Response: “That is one row. The whole is all the ducks. Keep going.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: part, in all, none.", point="10 can be made of 3 parts.",
                       ell="Pre-teach 3 words: part (point to one place), in all (sweep all 3), none (show an empty hand: 0).",
                       student="“There are ___ here, ___ there and ___ there. There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Put 10 real ducks or counters in 3 hoops before showing the picture.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the ducks in 3 places.",
        steps=["Count the log: 4.", "Count the pond: 5.", "Count the grass: 1.", "Sweep all 3 and count: 10 in all."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [4, 5, 1]}, {"k": "tenframe", "count": 10}],
        point="3 parts can make a whole. 4, 5 and 1 make 10 because together they are all the ducks.", say="“What do you see? How do you see it?”",
        student="“There are 4 here, 5 there and 1 there. There are 10 in all.”",
        ell="Point for “here” and “there”; sweep all 3 for “in all”.", tier2="Move real ducks into 3 hoops: 4, 5, 1.",
        watch="Missing the 1 duck on the grass. Response: “And there? Every part counts. Count all 3 parts.”"),
    _gd(intro="In this problem we see the ducks move to new places.",
        steps=["Count the log: 2.", "Count the pond: 5.", "Count the grass: 3.", "Count all: still 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [2, 5, 3]}, {"k": "tenframe", "count": 10}],
        point="The ducks moved into new parts. It is still 10, because no duck came or went.", say="“The ducks moved. Is it still 10? How do you know?”",
        student="“There are 2 here, 5 there and 3 there. There are 10 in all.”",
        ell="Forced choice first: “Still 10: yes or no?”", tier2="Move the real ducks yourself while children watch, then count.",
        watch="Thinking a new split is a new total. Response: “I only moved them. Did any go away? Count again: still 10.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count 3 parts: log, pond, grass.",
        steps=["Count the log: 3.", "Count the pond: 3.", "Count the grass: 4.", "Count all: 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [3, 3, 4]}, {"k": "tenframe", "count": 10}],
        point="3, 3 and 4 make 10. Count each part, then count all: the parts make the whole.", say="“How many here? How many there? And there? How many in all?”",
        student="“There are 3 here, 3 there and 4 there. There are 10 in all.”",
        ell="Frame: “There are ___ here.” Sweep all 3 parts for “in all”.", tier2="Count one place, hold the number on fingers, then the next.",
        watch="Losing count across 3 places. Response: “Count one place. Hold it on your fingers. Then count on.”"),
    _gd(intro="In this problem we see a place with no ducks.",
        steps=["Count the log: 0, none.", "Count the pond: 8.", "Count the grass: 2.", "Say: “0, 8 and 2 make 10.”"],
        tools=[{"k": "partwhole", "whole": 10, "parts": [0, 8, 2]}, {"k": "tenframe", "count": 10}],
        point="A part can be 0. The log has no ducks, but it is still a part. 0, 8 and 2 make 10.", say="“None on the log. Is it still 10? How do you know?”",
        student="“There are 0 here, 8 there and 2 there. There are 10 in all.”",
        ell="Show an empty hand: “none, 0”.", tier2="Use 3 hoops; leave one hoop empty.",
        watch="Saying there are only 2 parts. Response: “The log is a part too. It has 0 ducks.”"),
    _gd(intro="In this problem we find how many blue make 10.",
        steps=["Count the red: 5.", "Count the yellow: 3.", "Count the empty boxes: 2.", "Fill them with blue: 10."],
        tools=[{"k": "tenframe", "count": 8}, {"k": "partwhole", "whole": 10, "parts": [5, 3, "?"], "answer": 2}],
        point="The empty boxes show the third part. 5 red and 3 yellow fill 8 boxes, so 2 boxes are left for blue.", say="“How many gaps? So how many blue do we need? Why?”",
        student="“5 red, 3 yellow and 2 blue. 10 in all.”",
        ell="Name the colors: red, yellow, blue.", tier2="Fill the gaps with real blue counters.",
        watch="Counting all the boxes again (10). Response: “10 is the whole. The blue part is only the empty boxes.”"),
    _gd(intro="In this problem we find the dots for the last train car.",
        steps=["Count train car 1: 4.", "Count train car 2: 3.", "Count on to 10: 8, 9, 10.", "3 dots on the last train car."],
        tools=[{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 7}],
        point="4 and 3 dots are 7. 3 more make 10, so the last train car needs 3.", say="“We have 7 dots. How many more to make 10? How do you know?”",
        student="“4, 3 and 3 make 10.”",
        ell="Count on with fingers: 8, 9, 10.", tier2="Put counters on each dot, then add counters to 10.",
        watch="Starting again from 1 and losing count. Response: “We know there are 7. Start at 7: 8, 9, 10. 3 more.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the ducks in 3 places.",
        steps=["Count the log: 2.", "Count the pond: 3.", "Count the grass: 5.", "Count all and circle 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [2, 3, 5]}, {"k": "tenframe", "count": 10}],
        point="2, 3 and 5 make 10 in all. In all means all the parts.", ell="Frame: “There are 10 in all.”", tier2="Put a counter on each duck as you count.",
        tell="“Count all 3 places.”",
        watch="Circling 3 or 5 (one part). Response: “That is one part. In all means all the ducks. Count them all.”"),
    _gd(intro="In this problem we color 3 parts.",
        steps=["Color 6 red.", "Color 2 yellow.", "Color 2 blue.", "Count all: 10."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [6, 2, 2]}],
        point="6, 2 and 2 make 10. Each color is a part; all the colors fill the whole frame.", ell="Point to each crayon: red, yellow, blue.", tier2="Put real counters in each color first.",
        tell="“Count as you color. Stop at 6.”",
        watch="Coloring 7 red. Response: “Count the red: 1, 2, 3, 4, 5, 6. Stop. Red is a part of 6.”"),
    _gd(intro="In this problem we draw blue counters to make 10.",
        steps=["Count the red: 1.", "Count on the yellow: 2, 3, 4, 5, 6.", "Count on to 10 as you draw: 7, 8, 9, 10.", "4 blue counters in the empty tray."],
        tools=[{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 10, "parts": [1, 5, "?"], "answer": 4}],
        point="★★ 1 red and 5 yellow are 6. The third part is how many more make 10: 4.", ell="Frame: “1, 5 and ___ make 10.”", tier2="Put 6 counters on a ten frame; fill the gaps with blue first.",
        tell="“Count on from 6. Stop at 10.”",
        watch="Drawing 10 blue counters. Response: “We have 6 already. They count. Count on: 7, 8, 9, 10. Just 4.”"),
    _gd(intro="In this problem we put 10 ducks in 3 places.",
        steps=["Draw some ducks on the log.", "Draw some in the pond.", "Draw some on the grass.", "Count all: stop at 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": ["?", "?", "?"]}, {"k": "counters", "n": 10, "color": "yellow"}],
        point="★★★ Make your own 3 parts of 10. Any parts work if all the ducks together are 10.", ell="Frame: “There are ___ here, ___ there and ___ there.”",
        tier2="Place 10 counters on the picture first, then draw a duck for each.",
        tell="“Count all your ducks. Stop at 10.”",
        watch="Drawing more than 10. Response: “Count them all. The whole is 10. Cross out the extra.”", reveals="Can make and describe a 3-part bond to 10. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we say 3 parts and how many in all.",
        steps=["Count the red: 6.", "Count the yellow: 3.", "Count the blue: 1.", "Say: “6 here, 3 there and 1 there. 10 in all.”"],
        tools=[{"k": "partwhole", "whole": 10, "parts": [6, 3, 1]}, {"k": "tenframe", "count": 10}],
        point="Read 3 parts and the whole; the parts together make the whole.",
        reveals="Says all 3 parts and 10 in all. Note who counts only 2 parts or loses count.",
        ell="Frame: “___ here, ___ there and ___ there. ___ in all.”", tier2="Allow the child to touch and move real counters.",
        watch="Missing the part of 1. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
# qw7: box 4 was "Count 5 and 5. Find how many in all" (a bond to 10: today's area) -> an AB pattern (last month)
w.w4(L, [w.dots(4), _E[0], w.heavy("feather", "teddy", "right", when="last term"),
          w.pattern_next(["car", "ball", "car", "ball"], ["ball", "car", "star"], "car", when="last month")])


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


PW3 = lambda *ps, **k: {"k": "partwhole", "whole": 10, "parts": list(ps), **k}
TF = lambda n: {"k": "tenframe", "count": n}
NT = lambda m, **k: {"k": "numbertrack", "from": 1, "to": 10, "marker": m, **k}


def _three(a, b, c):
    return _S([f"Put 3 hoops or plates on the table: log, pond, grass.", f"Put {a}, {b} and {c} counters in them.", "Push them all together. Count: 10."],
              [f"Fill a ten frame: {a} red, {b} yellow, {c} blue.", "It is full: 10."], f"“{a} here, {b} there and {c} there. 10 in all.”",
              [PW3(a, b, c), TF(10)])


_add26(L, {
    "prereq": [
        (None, None, _S(["Put 6 counters on a ten frame.", "Put a finger in each empty box: 4."], ["Point to each empty box in the picture.", "Count them: 4."],
                        "“The empty boxes show how many more make 10: 4.”", [TF(6), PW3(6, "?", answer=4)])),
        (None, None, _S(["Put 5 ducks or counters in a row, and 5 more under it.", "Count all: 1 to 10."], ["Point to each duck in the picture.", "Count on from 5: 6, 7, 8, 9, 10."],
                        "“5 and 5 more: 10 ducks.”", [{"k": "counters", "n": 10, "color": "yellow", "rows": 5}, {"k": "fingers", "n": 10}])),
    ],
    "ido": [
        (None, None, _three(4, 5, 1)),
        (None, None, _three(2, 5, 3)),
    ],
    "wedo": [
        (None, None, _three(3, 3, 4)),
        (None, None, _S(["Put 3 plates: log, pond, grass.", "Put 0 counters on the log, 8 in the pond, 2 on the grass.", "Count all: 10."],
                        ["Fill a ten frame: 8 yellow, 2 blue. No red.", "It is full: 10."], "“None on the log is 0. 0, 8 and 2: still 10.”", [PW3(0, 8, 2), TF(10)])),
        (None, None, _S(["Put 5 red and 3 yellow counters on a ten frame.", "Fill the empty boxes with blue: 2.", "Count all: 10."],
                        ["Point to each empty box: 2.", "Color them blue."], "“The empty boxes are the blue part: 2.”", [TF(8), PW3(5, 3, "?", answer=2)])),
        (None, None, _S(["Make train car 1 with 4 counters and train car 2 with 3.", "Count on to 10 with new counters: 8, 9, 10.", "The new counters go on train car 3: 3."],
                        ["Point to 7 on a number track.", "Step on to 10: 3 steps."], "“4 and 3 is 7. 3 more make 10.”", [NT(7), PW3(4, 3, "?", answer=3)])),
    ],
    "youdo": [
        (None, None, _three(2, 3, 5)),
        (None, None, _S(["Put 6 red, 2 yellow and 2 blue counters on a ten frame.", "Count each color."], ["Color 6 boxes red.", "Then 2 yellow, then 2 blue."],
                        "“6, 2 and 2 fill the frame: 10.”", [TF(10), PW3(6, 2, 2)])),
        (None, None, _S(["Put 1 red and 5 yellow counters on a ten frame.", "Fill the empty boxes with blue, counting: 4."], ["Count the red and yellow: 6.", "Count on to 10: 7, 8, 9, 10. Draw 4 blue."],
                        "“1 and 5 is 6. 4 more make 10.”", [TF(6), PW3(1, 5, "?", answer=4)])),
        (None, None, _S(["Take 10 duck counters.", "Put some on the log, some in the pond, some on the grass.", "Count all: 10."],
                        ["Draw your ducks.", "Count each place, then all: 10."], "“Any 3 parts are fine if they make 10.”", [PW3("?", "?", "?"), {"k": "counters", "n": 10, "color": "yellow"}])),
    ],
    "exit": [
        (None, None, _three(6, 3, 1)),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 4."],
          point="We see 4 dots like a die: one in each corner.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 4}],
          support=_S(["Put 4 counters on the dots.", "Move each one as you count: 1 to 4."], ["Draw the 4 dots.", "Check off each one as you count."],
                     "“The last number tells how many: 4.”", [{"k": "dotcards", "n": 4}, {"k": "fingers", "n": 4}])),
    _gd26(intro="In this box we find the cat under the table.", steps=["Look at each picture.", "Find the cat below the table top.", "Circle picture 2."],
          point="Under means below something: the table top is over the cat.", ell="Frame: “The cat is under the table.” Point down for “under”.",
          tier2="Put a toy on, then under, a table.", watch="Circling the cat on the table. Response: “On is on top. Under is below.”",
          tools=[{"k": "position", "obj": "teddy", "hide": True}],
          support=_S(["Put a toy on a table. Say “on”.", "Put it under the table. Say “under”."], ["Point to the table top in each picture.", "Is the cat above or below it?"],
                     "“Under means below.”", [{"k": "position", "obj": "teddy", "hide": True}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the teddy."],
          point="The heavier one pushes its side of the balance down.", ell="Frame: “The teddy is heavier.”", tier2="Hold a teddy in one hand and a feather in the other.",
          watch="Circling the side that is up. Response: “Heavy goes down.”", tools=[{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}],
          support=_S(["Put a feather and a teddy on a balance.", "The teddy side goes down."], ["Point to the low side.", "Circle what is on it."],
                     "“The heavier side goes down.”", [{"k": "scale", "mode": "balance", "left": ["leaf"], "right": ["teddy"]}])),
    _gd26(intro="In this box we find what comes next in the pattern.", steps=["Say the pattern: car, ball, car, ball.", "Say what comes next: car.", "Circle the car."],
          point="A pattern repeats: car, ball, car, ball, so a car comes next.", ell="Say it together with a clap: car, ball, car, ball, car.",
          tier2="Make the pattern with toy cars and balls.", watch="Circling the ball. Response: “What came after the last ball before? A car.”",
          tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}],
          support=_S(["Lay out toy car, ball, car, ball.", "Say it. Put the next one: car."], ["Point to each picture and say it.", "Draw what comes next."],
                     "“Car, ball repeats. Next is car.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "objects"}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_P3 = lambda *p, **k: b.PW(10, list(p), **k)
_M3 = lambda *p, **k: b.MAT(10, list(p), kind=k.pop("kind", "duck"), **k)
_TF = lambda a, c: b.TF(a, c)
set_best(L, {
    "warm": [
        [b.DI(4), b.DC(4, "dice"), b.FD(4, "dice")],
        [b.POS("teddy"), b.PS("table", [["cat", "under", "table"]], ask="under")],
        [b.BAL(["leaf"], ["teddy"]), b.BAL(["teddy"], ["cube", "cube", "cube"])],
        [b.PAT("AB", repeats=2, blanks=1, items="objects"), b.PAT("AB", repeats=2, blanks=1, items="colors")],
    ],
    "prereq": [
        [b.TF(6), b.PW(10, [6, "?"], answer=4), b.FG(6)],
        [b.CN(10, rows=5, color="yellow"), b.TF(5, 5), b.CM(10, "duck", "array")],
    ],
    "ido": [
        [_M3(4, 5, 1), _P3(4, 5, 1), _TF(4, 6)],
        [_M3(2, 5, 3), _P3(2, 5, 3), _TF(2, 8)],
    ],
    "wedo": [
        [_M3(3, 3, 4), _P3(3, 3, 4), _TF(3, 7)],
        [_M3(0, 8, 2), _P3(0, 8, 2), _TF(8, 2)],
        [_TF(5, 3), _P3(5, 3, "?", answer=2), b.NT(1, 10, marker=8)],
        [_P3(4, 3, "?", answer=3), b.NT(1, 10, marker=7, hide=[10]), _TF(4, 3)],
    ],
    "youdo": [
        [_P3(2, 3, 5), _M3(2, 3, 5), _TF(2, 8)],
        [b.TF(10), _P3(6, 2, 2), b.CT(6, 2)],
        [_TF(1, 5), _P3(1, 5, "?", answer=4), b.NT(1, 10, marker=6)],
        [_M3(3, 5, 2, start="parts"), _P3("?", "?", "?"), b.CN(10, color="yellow")],
    ],
    "exit": [
        [_P3(6, 3, 1), _M3(6, 3, 1), _TF(6, 4)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(4, color="red"), b.DC(4, "dice")), (b.PS("table", [["cat", "on", "table"], ["cat", "under", "table"]], ask="under"), b.POS("teddy")),
             (b.BAL(["leaf"], ["teddy"]), b.BAL(["leaf"], ["teddy"])), (b.PAT("AB", repeats=2, blanks=1, items="objects"), b.PAT("AB", repeats=2, blanks=1, items="objects"))],
    "prereq": [(b.TF(6), b.PW(10, [6, "?"], answer=4)), (b.CN(10, rows=5, color="yellow"), b.TF(5, 5))],
    "ido": [(_M3(4, 5, 1, kind="counter"), _TF(4, 6)), (_M3(2, 5, 3, kind="counter"), _TF(2, 8))],
    "wedo": [(_M3(3, 3, 4, kind="counter"), _TF(3, 7)), (_M3(0, 8, 2, kind="counter"), _TF(8, 2)), (_TF(5, 3), b.TF(8)),
             (b.CN(7, color="red"), b.NT(1, 10, marker=7))],
    "youdo": [(_M3(2, 3, 5, kind="counter"), _TF(2, 8)), (b.TF(10), _P3(6, 2, 2)), (_TF(1, 5), b.NT(1, 10, marker=6)), (_M3(3, 5, 2, start="parts"), _P3("?", "?", "?"))],
    "exit": [(_M3(6, 3, 1, kind="counter"), _TF(6, 4))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dice', 'n': 1, 'value': 4}),
        dict(mode='point', prompt='Point to the cat under the table.', correct_when='Points to picture 2', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the teddy (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['leaf'], 'right': ['teddy']}),
        dict(mode='tap', card='picture', prompt='Point to what comes next.', choices=['car', 'ball'], answer='car', correct_when='Points to or taps car: the car (in the middle)', tool={'k': 'patternmaker', 'pattern': 'AB', 'items': 'objects', 'blanks': 1, 'repeats': 2}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many gaps.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'counters', 'n': 10, 'rows': 5, 'color': 'yellow'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me what you see.', frame='There are 4 here, 5 there and 1 there. There are ___ in all.', correct_when='Says it (or points while the adult says it): “There are 4 here, 5 there and 1 there. There are 10 in all.”', tool={'k': 'partmat', 'whole': 10, 'parts': [4, 5, 1], 'start': 'whole', 'kind': 'duck'}),
        dict(mode='say', prompt='Tell me what you see.', frame='There are 2 here, 5 there and 3 there. There are ___ in all.', correct_when='Says it (or points while the adult says it): “There are 2 here, 5 there and 3 there. There are 10 in all.”', tool={'k': 'partmat', 'whole': 10, 'parts': [2, 5, 3], 'start': 'whole', 'kind': 'duck'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Find 3 parts.', frame='There are 3 here, 3 there and 4 there. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “There are 3 here, 3 there and 4 there. There are 10 in all.”', tool={'k': 'partmat', 'whole': 10, 'parts': [3, 3, 4], 'start': 'whole', 'kind': 'duck'}),
        dict(mode='say', prompt='Tell me: is it still 10?', frame='There are 0 here, 8 there and 2 there. There are ___ in all.', correct_when='Says it (or points while the adult says it): “There are 0 here, 8 there and 2 there. There are 10 in all.”', tool={'k': 'partmat', 'whole': 10, 'parts': [0, 8, 2], 'start': 'whole', 'kind': 'duck'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 blue. “5 red, 3 yellow and 2 blue. 10 in all.”', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
        dict(mode='build', prompt='Make 10.', correct_when='Builds it: 3 dots. “4, 3 and 3 make 10.”', tool={'k': 'partwhole', 'whole': 10, 'parts': [4, 3, '?'], 'answer': 3}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [2, 3, 5]}),
        dict(mode='build', prompt='Make 6 red, 2 yellow and 2 blue cubes.', correct_when='Builds it: 6 red, 2 yellow and 2 blue: 10 in all', tool={'k': 'objects', 'items': [{'kind': 'cube', 'n': 0, 'color': 'red'}, {'kind': 'cube', 'n': 0, 'color': 'yellow'}, {'kind': 'cube', 'n': 0, 'color': 'blue'}]}),   # picture fixes (4 Dec): the ten frame tool has no blue; picture counters: a red, a yellow and a blue cube in the tray
        dict(mode='build', prompt='Put blue counters to make 10.', correct_when='Builds it: 4 blue counters drawn', tool={'k': 'tenframe', 'count': 1, 'count2': 5}),
        dict(mode='build', prompt='Put 10 counters.', correct_when='Builds it: any 3 parts that make 10, for example 3, 5 and 2', tool={'k': 'partmat', 'whole': 10, 'parts': [3, 5, 2], 'start': 'parts', 'kind': 'duck'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ here.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '___ there and ... there.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 there and ___ there.', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '___ in all.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): “6 here, 3 there and 1 there. 10 in all.”', tool={'k': 'partwhole', 'whole': 10, 'parts': [6, 3, 1]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import svg  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402
_BLUE = "#2f6fd1"


def _counted(pic, xs, labels, fs=30):
    """the picture with numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-22}" y="{h+6}" width="44" height="44" rx="8" fill="white" stroke="{_BLUE}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{_BLUE}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{_BLUE}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 56, body)


# decision 7: a partly worked We Do 1 (the I Do type): the log (4) and the pond (3) are counted; children count the grass and say the sentence
add_problem(L, "wedo", dict(prompt="Count the ducks. 4 here, 3 there and ___ there.", svg=_counted(scene(4, 3, 3), [640 * 0.18, 640 * 0.52, 640 * 0.85], ["4", "3", None]),
                            a="3. “There are 4 here, 3 there and 3 there. There are 10 in all.”",
                            notes="Partly worked: the log (4) and the pond (3) are counted. Children count the ducks on the grass, then say the whole sentence. "
                                  "SAY: '4 on the log. 3 in the pond. How many on the grass?' (3) All say: 'There are 4 here, 3 there and 3 there. There are 10 in all.'"),
            dict(intro="In this problem we finish the last step.", point="2 parts are counted: 4 and 3. Count the last part: 3. 4, 3 and 3 make 10.",
                 steps=["Read the counted parts: 4 on the log, 3 in the pond.", "Children count the grass: 3.", "Sweep all 3 places: 10 in all."],
                 say="“4 here. 3 there. How many there? How many in all?”", student="“There are 4 here, 3 there and 3 there. There are 10 in all.”",
                 ell="Frame: “There are ___ there.” Point for “here” and “there”.", tier2="Put 10 counters in 3 hoops: 4, 3 and 3. Count each hoop.",
                 watch="Saying 7 for the grass (counts the log and pond again). Response: “Only the grass. Touch each duck on the grass.”",
                 stuck="Reteach the prerequisite: count a small group: touch each duck once and say one number for each. The last number is how many.",
                 tools=[PW3(4, 3, 3), TF(10)]),
            _three(4, 3, 3),
            best=[_M3(4, 3, 3), _P3(4, 3, 3), _TF(4, 6)], tools=(_M3(4, 3, 3, kind="counter"), _TF(4, 6)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many on the grass on your fingers.', choices=[2, 3, 4], answer=3,
                          correct_when='Shows 3 (fingers or the 3 card): “There are 4 here, 3 there and 3 there. There are 10 in all.”',
                          tool={'k': 'partmat', 'whole': 10, 'parts': [4, 3, 3], 'start': 'parts', 'kind': 'duck'}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count the ducks in each place, circle how many in all (2, 3, 5; then 1, 6, 3 and 3, 4, 3)
def _ducks(a, c, d, cards, at):
    prob = dict(stars=1, prompt="Count the ducks in each place. Circle how many in all.",
                svg=stack(scene(a, c, d, W=400, H=260, s=28), numcards(cards, w=60, h=72, fs=46), gap=16), a="10")
    note = dict(intro=f"In this problem we count the ducks in 3 places: {a}, {c} and {d}.", point=f"★ {a}, {c} and {d} make 10 in all. Count every duck.",
                steps=[f"Count the log: {a}.", f"Count the pond: {c}.", f"Count the grass: {d}.", "Count all: 10. Circle 10."],
                tell="“Count every duck.”", ell="Frame: “There are 10 in all.”", tier2="Put a counter on each duck as you count.",
                watch=f"Circling {max(a, c, d)} (one part). Response: “That is one place. In all means every duck.”",
                stuck="Reteach the prerequisite: count to 10: touch each duck once and say one number for each. The last number is how many.",
                tools=[PW3(a, c, d), TF(10)])
    add_problem(L, "youdo", prob, note, _three(a, c, d), best=[_P3(a, c, d), _M3(a, c, d), _TF(a, 10 - a)], tools=(_M3(a, c, d, kind="counter"), _TF(a, 10 - a)),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=sorted(cards), answer=10,
                              correct_when='Points to or taps 10: 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [a, c, d]}),
                at=at)


_ducks(1, 6, 3, [3, 6, 10], 1)
_ducks(3, 4, 3, [4, 10, 3], 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_C = "Reteach the prerequisite: count to 10: touch each duck once and say one number for each. The last number is how many."
_G = "Reteach the prerequisite: how many more make 10: put counters on a ten frame and count the empty boxes."
fill_teacher(L, {
    "prereq": [(None, None), (None, _C)],
    "ido": [(None, _C), (None, _C)],
    "wedo": [(None, None), (None, _C), (None, "Reteach the prerequisite: zero: an empty plate has 0. Show an empty hand: none."), (None, _G), (None, _G)],
    "youdo": [(None, _C), (None, None), (None, None), (None, "Reteach the prerequisite: color by number: color 2 boxes red, then count the rest."), (None, _G), (None, _C)],
    "exit": [("“Tell me: how many here, how many there and there? How many in all?”", _C)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Circle how many in all" (all that fit beside the exit ticket)
