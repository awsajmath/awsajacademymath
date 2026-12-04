"""PK4 · Make arrangements of 10 (Spring Block 5, Step 9).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 9: the teaching slides (pom-poms in two trays: 5 and 5,
7 and 3, 6 and 4, 9 and 1, "I can see ___ here and ___ here. There are ___ altogether."; loose parts in different
arrangements), the step page (notes and guidance, key questions, sentence stems, adult-led activities: arrangements of
10 objects, ten frames, loose parts, Ten Black Dots, a barrier game) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, caption, towers, line_of, one
from defs._pk_b6 import pombox, tenframe, ring_of, rows_of, numcards, arrow, drawbox

V = lambda s: f'<div class="vis">{s}</div>'
# QA: tenframe's <g data-cell="0"> marker does not stop the sheet sizing its squares as write-in cells; mark each rect
_pic = lambda s: s.replace('<rect ', '<rect data-cell="0" ')


def _two(a, b, s=50):
    """two trays side by side: a and b = rows of color letters."""
    return side(pombox(a, s=s), pombox(b, s=s), gap=40)


TEN_RING = ring_of(10, "pompom", s=46, cols=list("GBYGBYGBYG"))

def _pic(s):
    """a ten frame as a picture: its squares are not write-in boxes (keeps the check cell from being sized as a number track)."""
    return s.replace('<rect ', '<rect data-cell="0" ')


L = dict(
    id="PK_Make_arrangements_of_10", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "numbertrack"],
    grade="PK4",
    title="Make arrangements of 10",
    ican="I can make 10 in different ways.",
    ccss="K.CC.B.5, K.OA.A.3",
    wrm="WRM Reception · Spring Block 5 · Step 9",
    warm_domains=["Height", "Number"],
    prereq=[
        dict(q=f'Count the stars.{V(rows_of([5, 5], "star", s=58, gap=16))}', a="10", slide="Count the stars."),
        dict(q=f'Circle the ten frame with <b>10</b>.{V(_pic(stack(frame(tenframe(9, s=44), pad=8), frame(tenframe(10, s=44), pad=8), gap=12)))}', a="the full frame", slide="Circle the ten frame with 10."),
    ],
    intro=dict(
        vocab=[("altogether", "all of them"), ("arrangement", "the way we lay them out"), ("the same", "not changed")],
        svg=side(pombox(["GBG", "BG"], s=40), pombox(["YBG", "BG"], s=40), arrow(), TEN_RING, gap=18),
        rule="10 is still 10, however we lay it out.",
        stem="I can see ___ here and ___ here. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Count the 10. Explain what you see.", svg=_two(["GB", "BG", "Y"], ["B", "YB", "GG"], s=62),
             a="“I can see 5 here and 5 here. There are 10 altogether.”",
             notes="SAY: 'What do you see?' Point to the first tray and count: 1 to 5. Then the second tray: 1 to 5. "
                   "Sweep both trays with your hand: 'altogether 10.' All say: 'I can see 5 here and 5 here. There are 10 altogether.'"),
        dict(prompt="Count again. Explain: is it still 10?", svg=side(tenframe(10, "pompom", s=56, cols=list("GBYGBYGBYG")), arrow(), TEN_RING, gap=26),
             a="Yes. Still 10: we only moved them.",
             notes="Fill a ten frame with 10 pom-poms and count them together. DO: Move them into a circle while children watch. "
                   "ASK: 'Is it still 10?' Count again, starting at a new pom-pom. SAY: 'I moved them, but there are still 10 altogether.'"),
    ],
    wedo=[
        dict(prompt="Count each part. Count all of them.", svg=_two(["YBG", "GG", "BY"], ["G", "G", "Y"], s=58),
             a="“7 here and 3 here. 10 altogether.”",
             notes="ASK: 'How many in this tray?' A child touches and counts: 7. 'And here?' 3. Sweep both: 'How many altogether?' "
                   "Count all from 1: 10. All say the stem. 'A different way, still 10.'"),
        dict(prompt="Count each part. Count all of them.", svg=_two(["GB", "BG", "GY"], ["GB", "YG"], s=58),
             a="“6 here and 4 here. 10 altogether.”",
             notes="Children count each tray with you: 6, then 4. A child counts all 10, starting from any pom-pom. "
                   "ASK: 'Did it change when we started in a new place?' (No, still 10.) All say the stem."),
        dict(prompt="Count each part. Count all of them.", svg=_two(["YYY", "YYY", "BBB"], ["G"], s=58),
             a="“9 here and 1 here. 10 altogether.”",
             notes="ASK: 'What do you see?' 9 in a big tray and 1 on its own. Count: 9 and 1. Sweep: 10 altogether. "
                   "ASK: 'Is 10 always 5 and 5?' (No: 7 and 3, 6 and 4, 9 and 1 are 10 too.)"),
        dict(prompt="Compare the 2 pictures. Count each one.", svg=side(frame(rows_of([4, 3, 2, 1], "dot", s=40, gap=12), pad=14),
                                                                                   frame(rows_of([5, 5], "dot", s=40, gap=12), pad=14), gap=50),
             a="Both are 10. They look different: one is a triangle, one is 2 rows of 5.",
             notes="Read Ten Black Dots (or show the two pictures). Children count each set of dots with you: 10 and 10. "
                   "ASK: 'What is the same? What is different?' Then partners play the barrier game: one makes 10 their way, the other copies it."),
    ],
    youdo=[
        dict(stars=1, prompt="Count 5 and 5. Circle how many.",
             svg=stack(_two(["GB", "BG", "Y"], ["BY", "GB", "G"], s=52), numcards([5, 10]), gap=26),
             a="10"),
        dict(stars=1, prompt="Count the pom-poms in the circle. Circle the number.",
             svg=stack(side(tenframe(10, "pompom", s=46, cols=list("BBBBBYYYYY")), arrow(), ring_of(10, "pompom", s=40, cols=list("BBBBBYYYYY")), gap=20),
                       numcards([8, 9, 10]), gap=22),
             a="10 (still 10)"),
        dict(stars=2, prompt="Circle every group of 10.",
             svg=stack(side(frame(rows_of([5, 5], "button", s=52, gap=12), pad=12), frame(rows_of([4, 4], "button", s=52, gap=12), pad=12), gap=30),
                      frame(ring_of(10, "button", s=46), pad=8), gap=22),
             a="2 groups: the 2 rows of 5 and the circle (not the 8)"),
        dict(stars=3, prompt="Draw 10 dots your way.", svg=drawbox(420, 210),
             a="any arrangement of 10 dots"),
    ],
    exit=[
        dict(wide=True, prompt="1. Explain: “___ and ___. ___ altogether.” 2. Count again.",
             svg=side(_two(["GB", "BG", "GY"], ["GB", "YG"], s=50), arrow(), ring_of(10, "pompom", s=40, cols=list("GBBGGYGBYG")), gap=24), work="",
             a="“6 here and 4 here. 10 altogether.” Still 10 when moved."),
    ],
)
L["warm4"] = [
    dict(q=f'Circle the <b>taller</b> tower.{V(towers([2, 5], s=44, gap=60))}', a="the blue tower",
         slide="Circle the taller tower.", strand="Measures: height", when="last month", calc=False),
    dict(q=f'Count 7 balls and 1 more. Circle the number.{V(stack(side(rows_of([4, 3], "ball", s=60, gap=12), one("ball", 64, "#3f9b3a"), gap=30), numcards([7, 8, 9], w=64, h=76, fs=48), gap=18))}',
         a="8", slide="Count 7 balls and 1 more. Circle the number.", strand="Number: 1 more", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will show 10 in different ways."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B5 Step 9), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 9 · Make arrangements of 10"
L["guide_url"] = "https://drive.google.com/file/d/1ltWE84qRtDkllyP5T11HaqZ9c5OoM7vk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 can be laid out in many ways and it is still 10. Children say: “I can see ___ here and ___ here. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> moving the objects does not change how many.</div>
<h4>Key model</h4><p>10 pom-poms in two trays (5 and 5, 7 and 3, 6 and 4, 9 and 1) and a ten frame.</p>
<h4>Avoid</h4><p>The + and = signs. Only ever showing 5 and 5.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes: box 1 is easier (taller tower), box 2 is harder (1 more than 7). Read each one aloud; children point first, then circle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 10 stars.</li><li>Find the full ten frame: 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a child counts 10 and gets a different total each time, pause. Practice touch and count with 10 cubes in a line before arranging.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>altogether</b> = all of them (sweep a big circle round the set)</li><li><b>arrangement</b> = the way we lay them out</li><li><b>the same</b> = not changed</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“I moved them. Is it still 10?”</li><li>“Show me a different way to make 10.”</li></ul>
<h4>Resources</h4><p>10 pom-poms or counters per pair, two trays, ten frames, loose parts (shells, buttons, conkers), the book Ten Black Dots.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 here and 5 here: 10 altogether.</li><li>Move the same 10 into a circle and recount: still 10.</li></ol>
<h4>Watch for</h4><ul><li><b>Thinks moving changes how many:</b> “Watch, I only moved them. Count again.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the first tray is counted (8); children count the second tray (2), count all of them and circle 10. Then 7 and 3, 6 and 4, 9 and 1 in two trays; Ten Black Dots and the barrier game.</p>
<h4>Watch for</h4><ul><li><b>Counts one tray only:</b> “And these? Count them all: altogether.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Loose parts and a ten frame on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (count 2 trays, circle how many), say the stem. Leave the circle of pom-poms, the groups of 10 and the drawing (Extra Practice) until one arrangement is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, objects or point and say)</h4><ul><li>6 and 4 in two trays: “6 here and 4 here. 10 altogether.”</li><li>Move them into a circle: “How many now?” Still 10: “I just moved them.”</li></ul>
<h4>Show call</h4><p>Make one arrangement of 10, then move some pieces in front of the class. “Is it still 10? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I can see ___ here and ___ here.” “There are ___ altogether.” “It is still 10. I just moved them.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 9 slides and adult-led ideas (arrangements of 10 objects, ten frames, loose parts, Ten Black Dots, the barrier game), redrawn. Materials: pom-poms or counters, trays, ten frames, loose parts.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 2 skills from before.", point="Warm-up is review, not new learning: height (last month) and 1 more (last week).",
                      tier2="Read each box aloud. Let children point before they circle. Help: build the 2 towers with cubes; show 7 fingers, then 1 more.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the stars. How many?",
        steps=["Touch each star once.", "Say one number for each star.", "Say the last number: 10."],
        tools=[{"k": "counters", "n": 10, "color": "yellow", "rows": 5}, {"k": "tenframe", "count": 10}],
        point="Touch each star once and say one number. The last number tells how many: 10.", say="“How many stars? How do you know?”", ell="Frame: “There are 10 stars.”",
        tier2="Put a counter on each star as you count.",
        watch="Touching one star twice. Response: “One number for each star.”"),
    _gd(intro="In this problem we find the ten frame with 10.",
        steps=["Look for an empty box.", "A full frame is 10.", "Circle the full frame."],
        tools=[{"k": "tenframe", "count": 10}],
        point="A ten frame has 10 boxes. Full, no empty box, means 10.", say="“Is it full? Then it is 10.”", ell="Pat each box: “full”.",
        tier2="Count the counters with a finger. Point to the empty box: that is why this one is not 10.",
        watch="Circling the 9 frame. Response: “Look: one box is empty. Is it full?”",
        stuck="Gate: if a child cannot count 10 the same way twice, practice touch and count with 10 cubes before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: altogether, arrangement, the same.",
                       point="10 is still 10, however we lay it out.",
                       ell="Pre-teach 3 words: altogether (sweep a big circle), arrangement (lay them out), the same (not changed).",
                       student="“I can see ___ here and ___ here. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Give 10 real pom-poms in two groups before showing the picture. Keep them on the table all lesson.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we see 10 pom-poms in 2 trays.",
        steps=["Count this tray: 5.", "Count that tray: 5.", "Sweep both and count all: 10.", "Say: “5 here and 5 here. 10 altogether.”"],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [5, 5]}],
        point="Read two parts and the whole: 5 here and 5 here, 10 altogether.", say="“What do you see? How do you see it?”",
        student="“I can see 5 here and 5 here. There are 10 altogether.”",
        ell="Point to each tray for “here”; sweep both for “altogether”.", tier2="Give 10 real pom-poms in 2 trays to touch.",
        watch="Saying 5 for the total. Response: “That is one part. Count them all: altogether.”"),
    _gd(intro="In this problem we move the same 10. Is it still 10?",
        steps=["Count the full ten frame: 10.", "Move them into a circle.", "Count again from a new place: 10.", "Say: “Still 10. I just moved them.”"],
        tools=[{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "color": "red"}],
        point="Moving the objects does not change how many.", say="“I moved them. Is it still 10? How do you know?”",
        student="“It is still 10. I just moved them.”",
        ell="Forced choice first: “Still 10: yes or no?”", tier2="Child moves the real pom-poms and counts again.",
        watch="Thinking a circle is more. Response: “Did we add any? Did we take any away? Count again.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we see 10 pom-poms in 2 trays: 7 and 3.",
        steps=["Count this tray: 7.", "Count that tray: 3.", "Count all: 10.", "Say: “7 here and 3 here. 10 altogether.”"],
        tools=[{"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "tenframe", "count": 10}],
        point="7 here and 3 here. Put the 2 parts together: 10. It is another way to make 10.", say="“How many here? How many here? How many altogether?”",
        student="“I can see 7 here and 3 here. There are 10 altogether.”",
        ell="Frame: “I can see ___ here and ___ here.”", tier2="Move each counted pom-pom to one side, so children see what is counted and what is not.",
        watch="Counting only the big tray. Response: “And these? Count them all.”"),
    _gd(intro="In this problem we see 10 pom-poms in 2 trays: 6 and 4.",
        steps=["Count this tray: 6.", "Count that tray: 4.", "Count all from a new place: 10.", "Say: “6 here and 4 here. 10 altogether.”"],
        tools=[{"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "tenframe", "count": 10}],
        point="Start counting anywhere: still 10, because we count each pom-pom once.", say="“Did it change when we started in a new place?”",
        student="“I can see 6 here and 4 here. There are 10 altogether.”",
        ell="Choral, then partner: say the stem.", tier2="Touch each pom-pom once; put a counter on each.",
        watch="Counting one twice and getting 11. Response: “Touch each one once. Move it as you count.”"),
    _gd(intro="In this problem we see 10 pom-poms: 9 and 1.",
        steps=["Count the big tray: 9.", "Count the small tray: 1.", "Count all: 10.", "Say: “9 here and 1 here. 10 altogether.”"],
        tools=[{"k": "partwhole", "whole": 10, "parts": [9, 1]}, {"k": "tenframe", "count": 10}],
        point="10 is not always 5 and 5: 9 and 1 is 10 too.", say="“Is 10 always 5 and 5? How do you know?”",
        student="“I can see 9 here and 1 here. There are 10 altogether.”",
        ell="Frame: “There are ___ altogether.”", tier2="Build it on a ten frame: 9, then 1 more fills it.",
        watch="Thinking 10 must be 5 and 5. Response: “Count it. 9 and 1. Still 10.”"),
    _gd(intro="In this problem we look at 2 sets of dots. Are both 10?",
        steps=["Count the first set: 10.", "Count the second set: 10.", "Say what is the same: both 10.", "Say what is different: the way they look."],
        tools=[{"k": "counters", "n": 10, "color": "red"}, {"k": "tenframe", "count": 10}],
        point="The dots look different, but each set has 10. The shape changes; how many does not.", say="“What is the same? What is different?”",
        student="“Both are 10. They look different.”",
        ell="Point and say: “same” (both 10), “different” (the shape).", tier2="Copy each picture with 10 counters. Then move one set into the other shape: still 10.",
        watch="Thinking the bigger-looking set has more. Response: “Count both. 10 and 10.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count 5 and 5. How many altogether?",
        steps=["Count this tray: 5.", "Count that tray: 5.", "Count all: 10.", "Circle 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [5, 5]}, {"k": "tenframe", "count": 10}],
        point="5 in one tray and 5 in the other. The 2 parts together make 10 altogether.", ell="Frame: “There are 10 altogether.”", tier2="Count real pom-poms in 2 trays first.",
        tell="“Count them all, not just one tray.”",
        watch="Circling 5. Response: “That is one tray. Count both.”"),
    _gd(intro="In this problem we see 10 that moved. How many now?",
        steps=["Count the ten frame: 10.", "Look: I only moved them.", "Count the circle: 10.", "Circle 10."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "counters", "n": 10, "color": "yellow"}],
        point="We did not add any or take any away, so it is still 10.", ell="Frame: “It is still 10.”", tier2="Move 10 real counters from a ten frame into a circle.",
        tell="“Did we add any? Did we take any away?”",
        watch="Circling 9 or 8 after a miscount. Response: “Put a finger on one. Count round to it.”"),
    _gd(intro="In this problem we find every group of 10 buttons.",
        steps=["Count each group.", "Say the number: 10, 8, 10.", "Circle every group of 10."],
        tools=[{"k": "counters", "n": 10, "color": "red"}, {"k": "tenframe", "count": 10}],
        point="★★ 10 can look different: rows or a circle. Count each group to check.", ell="Frame: “This group has ___.”", tier2="Put a counter on each button as you count.",
        tell="“There may be more than one group of 10.”",
        watch="Circling only the rows of 5. Response: “Count the circle too. Is it 10?”"),
    _gd(intro="In this problem we draw 10 dots in our own way.",
        steps=["Draw 1 dot at a time.", "Count as you draw: 1, 2, 3 ... 10.", "Stop at 10.", "Say: “I can see ___ here and ___ here.”"],
        tools=[{"k": "counters", "n": 10, "color": "red"}, {"k": "tenframe", "count": 0}],
        point="★★★ Make your own arrangement of 10.", ell="Frame: “I drew 10 dots. I can see ___ here and ___ here.”",
        tier2="Lay out 10 counters first, then draw one dot for each.",
        tell="“Count as you draw. Stop at 10.”",
        watch="Drawing 9 or 11. Response: “Touch each dot and count. Put a counter on each dot. Is it 10?”", reveals="Can make and describe an arrangement of 10. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count 6 and 4. Then we move them.",
        steps=["Count each tray: 6 and 4.", "Say: “6 here and 4 here. 10 altogether.”", "Watch the teacher move them.", "Say how many now: still 10."],
        tools=[{"k": "partwhole", "whole": 10, "parts": [6, 4]}, {"k": "counters", "n": 10, "color": "red"}],
        point="Read a part and part arrangement of 10; it stays 10 when moved.",
        reveals="Says the stem and knows it is still 10 without recounting. Note who recounts or gets a new total.",
        ell="Frame: “___ here and ___ here. ___ altogether.”", tier2="Allow the child to touch and count real pom-poms.",
        watch="Recounting to a different total. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), w.shape_pick("triangle", ["circle", "square", "triangle"], "triangle", when="last term"), _E[0], _E[1]])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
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


_TF = lambda n: {"k": "tenframe", "count": n}
_PW = lambda a, b: {"k": "partwhole", "whole": 10, "parts": [a, b]}
_C = lambda n=10, **k: dict({"k": "counters", "n": n, "color": "red"}, **k)
_add26(L, {
    "prereq": [
        _S(["Put a counter on each star.", "Move the counters into a ten frame.", "Count: 1 to 10."], ["Touch each star in the top row: 5.", "Touch the bottom row: 6 to 10."],
           "“5 and 5. 10 stars.”", [_C(10, rows=5), _TF(10)]),
        _S(["Fill a ten frame with counters, one by one.", "Is every box full? Then it is 10."], ["Look for an empty box in each frame.", "Circle the frame with no empty box."],
           "“Every box is full. It is 10.”", [_TF(9), _TF(10)]),
    ],
    "ido": [
        _S(["Put 5 pom-poms in one hoop and 5 in another.", "Count each hoop: 5 and 5.", "Count all: 10."], ["Count the pom-poms in each box.", "Fill the part-whole model: 5 and 5, 10."],
           "“I can see 5 here and 5 here. There are 10 altogether.”", [_PW(5, 5), _TF(10)]),
        _S(["Put 10 counters in a ten frame.", "Move them into a circle.", "Count again: still 10."], ["Count the frame: 10.", "Count the circle: 10."],
           "“We only moved them. It is still 10.”", [_TF(10), _C(10)]),
    ],
    "wedo": [
        _S(["Put 7 counters in one hoop and 3 in another.", "Count each hoop. Count all: 10."], ["Count each part in the picture.", "Write 7 and 3 in the part-whole model."],
           "“7 here and 3 here. 10 altogether.”", [_PW(7, 3), _TF(10)]),
        _S(["Put 6 counters in one hoop and 4 in another.", "Count each hoop. Count all: 10."], ["Count each part in the picture.", "Write 6 and 4 in the part-whole model."],
           "“6 here and 4 here. 10 altogether.”", [_PW(6, 4), _TF(10)]),
        _S(["Put 9 counters in one hoop and 1 in another.", "Count each hoop. Count all: 10."], ["Count each part in the picture.", "Write 9 and 1 in the part-whole model."],
           "“9 here and 1 here. 10 altogether.”", [_PW(9, 1), _TF(10)]),
        _S(["Make 10 counters in rows of 4, 3, 2, 1.", "Make 10 counters in 2 rows of 5.", "Count each: 10 and 10."], ["Count the dots in each picture.", "Say what is the same and what is different."],
           "“They look different. Both are 10.”", [_C(10, rows=5), _TF(10)]),
    ],
    "youdo": [
        _S(["Put 5 counters in each hoop.", "Count all: 10."], ["Count each part: 5 and 5.", "Circle 10."],
           "“5 and 5 is 10 altogether.”", [_PW(5, 5), _TF(10)]),
        _S(["Fill a ten frame with 10 pom-poms.", "Move them into a circle and count."], ["Count the pom-poms in the circle.", "Circle the number."],
           "“We moved them. Still 10.”", [_TF(10), _C(10)]),
        _S(["Make 3 groups of counters: 5 and 5, 4 and 4, a circle of 10.", "Count each group."], ["Count each group of buttons.", "Circle the groups with 10."],
           "“This group is 10. That group is 8, not 10.”", [_C(10, rows=5), _C(8, rows=4), _TF(10)]),
        _S(["Put 10 counters on the table your way.", "Count them: 10.", "Draw a dot for each counter."], ["Draw 10 dots.", "Count them to check: 10."],
           "“My 10 looks like this. It is still 10.”", [_C(10), _TF(0)]),
    ],
    "exit": [
        _S(["Put 6 counters in one hoop and 4 in another.", "Count all: 10.", "Move them into a circle. Count again."], ["Count each part: 6 and 4.", "Count the circle: 10."],
           "“6 and 4. 10 altogether. Still 10.”", [_PW(6, 4), _C(10)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1 to 6.", "Say: “6.”"],
          point="Touch each dot once. The last number we say is how many.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “One touch, one number.”",
          tools=[{"k": "dotcards", "n": 6, "layout": "dice"}],
          support=_S(["Put a counter on each dot.", "Move them into a ten frame and count: 6."], ["Point to each dot and count.", "Say the last number."],
                     "“There are 6 dots.”", [{"k": "dotcards", "n": 6, "layout": "dice"}, _TF(6)])),
    _gd26(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the corners.", "Circle the shape with 3 corners."],
          point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.”", tier2="Trace a real triangle tile.",
          watch="Circling the square. Response: “Count its corners: 4. A triangle has 3.”",
          tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides", "vertices"]}],
          support=_S(["Hold a triangle tile.", "Touch each corner: 1, 2, 3."], ["Put a dot on each corner of each shape.", "Circle the one with 3 dots."],
                     "“3 corners. It is a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides", "vertices"]}])),
    _gd26(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Start at the bottom line.", "Circle the one that goes higher."],
          point="Taller means it goes higher from the same bottom line.", ell="Frame: “The blue tower is taller.”", tier2="Build 2 real cube towers: 2 and 5.",
          watch="Circling the short tower. Response: “Which one goes up higher?”",
          tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "red tower", "len": 2, "color": "red"}, {"name": "blue tower", "len": 5, "color": "blue"}], "unit": "cubes"}],
          support=_S(["Build towers of 2 cubes and 5 cubes.", "Stand them side by side on the table."], ["Count the cubes in each tower.", "Circle the tower that goes higher."],
                     "“Same bottom. The blue tower goes higher. It is taller.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "red tower", "len": 2, "color": "red"}, {"name": "blue tower", "len": 5, "color": "blue"}], "unit": "cubes"}])),
    _gd26(intro="In this box we count 7 balls and 1 more.", steps=["Count the 7 balls.", "Count 1 more: 8.", "Circle 8."],
          point="1 more is the next number: after 7 comes 8.", ell="Frame: “7 and 1 more is 8.”", tier2="Put 7 counters, then add 1.",
          watch="Circling 7. Response: “Count the green ball too. What is next after 7?”",
          tools=[_TF(7), {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}],
          support=_S(["Put 7 counters in a ten frame.", "Add 1 more. Count: 8."], ["Point to 7 on a number track.", "Step 1 more: 8."],
                     "“7 and 1 more is 8.”", [_TF(8), {"k": "numbertrack", "from": 0, "to": 10, "marker": 7}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Arrangements of 10: the ten frame in two colors (5 and 5, 7 and 3), partwhole / partmat
# (planned: drag the 10 counters into 2 parts and back), and countmat (planned) in a line, a ring or scattered: still 10.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, PW, PM, CM = bt.TF, bt.PW, bt.PMAT, bt.CM
P2 = lambda a, b: [TF(a, b), PM(10, [a, b], start="whole"), PW(10, [a, b])]
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(6, "dice"), CM(6, "counter", "line")], [o("warm", 1), bt.PB(["triangle"])],
             [o("warm", 2), bt.ML(2, 5, "cube", mode="towers")], [TF(7, 1), bt.NT(0, 10, marker=7), bt.RK(8)]],
    "prereq": [[CM(10, "star", "scatter"), TF(10), bt.CT(10, rows=5, color="yellow")], [TF(10), TF(8), bt.FG(10)]],
    "ido": [P2(5, 5), [CM(10, "counter", "ring"), TF(10), bt.DC(10, "scatter")]],
    "wedo": [P2(7, 3), P2(6, 4), P2(9, 1), [bt.DC(10, "scatter"), TF(5, 5), CM(10, "counter", "array")]],
    "youdo": [[TF(5, 5), PW(10, [5, 5]), bt.FG(10)], [CM(10, "pom-pom", "ring"), TF(10), bt.NC(8, 10)],
              [bt.DC(10, "domino", parts=[5, 5]), bt.DC(8, "scatter"), TF(10)], [bt.CT(10), TF(0), bt.DC(10, "scatter")]],
    "exit": [[TF(6, 4), PM(10, [6, 4], start="whole"), CM(10, "counter", "scatter")]],
})
S2 = lambda a, b: (PM(10, [a, b], start="whole"), TF(a, b))
_sst(L, {
    "warm": [(bt.CT(6), o("warm", 0)), (bt.PB(["triangle"]), o("warm", 1)), (bt.CU(2, 5), o("warm", 2)), (TF(7, 1), bt.NT(0, 10, marker=7))],
    "prereq": [(TF(10), CM(10, "star", "scatter")), (TF(10), TF(8))],
    "ido": [S2(5, 5), (CM(10, "counter", "ring"), TF(10))],
    "wedo": [S2(7, 3), S2(6, 4), S2(9, 1), (CM(10, "counter", "array"), bt.DC(10, "scatter"))],
    "youdo": [S2(5, 5), (CM(10, "pom-pom", "ring"), bt.NC(8, 10)), (bt.CT(10, rows=5), bt.DC(10, "domino", parts=[5, 5])), (bt.CT(10), bt.DC(10, "scatter"))],
    "exit": [S2(6, 4)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the triangle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (on the right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides', 'vertices']}),
        dict(mode='point', prompt='Point to the taller tower.', correct_when='Points to the blue tower', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red tower', 'len': 2, 'color': 'red'}, {'name': 'blue tower', 'len': 5, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'tenframe', 'count': 7, 'count2': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars on your fingers.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'countmat', 'n': 10, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the ten frame with 10.', correct_when='Points to the full frame', tool={'k': 'tenframe', 'count': 10}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me what you see.', frame='I can see 5 here and 5 here. There are ___ altogether.', correct_when='Says it (or points while the adult says it): “I can see 5 here and 5 here. There are 10 altogether.”', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it still 10?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. Still 10: we only moved them.', tool={'k': 'countmat', 'n': 10, 'kind': 'counter', 'layout': 'ring'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Count all of them.', frame='7 here and 3 here. ___ altogether.', correct_when='Points to it and says it (or points while the adult says it): “7 here and 3 here. 10 altogether.”', tool={'k': 'tenframe', 'count': 7, 'count2': 3}),
        dict(mode='say', prompt='Count all of them.', frame='6 here and 4 here. ___ altogether.', correct_when='Points to it and says it (or points while the adult says it): “6 here and 4 here. 10 altogether.”', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
        dict(mode='say', prompt='Count all of them.', frame='9 here and 1 here. ___ altogether.', correct_when='Points to it and says it (or points while the adult says it): “9 here and 1 here. 10 altogether.”', tool={'k': 'tenframe', 'count': 9, 'count2': 1}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to Both are 10. They look different: one is a triangle, one is 2 rows of 5.', tool={'k': 'dotcards', 'n': 10, 'layout': 'scatter'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10 (still 10)', tool={'k': 'countmat', 'n': 10, 'kind': 'pom-pom', 'layout': 'ring'}),
        dict(mode='point', prompt='Point to every group of 10.', correct_when='Points to 2 groups: the 2 rows of 5 and the circle (not the 8)', tool={'k': 'dotcards', 'n': 10, 'layout': 'domino', 'parts': [5, 5]}),
        dict(mode='build', prompt='Put 10 counters your way.', correct_when='Builds it: any arrangement of 10 dots', tool={'k': 'counters', 'n': 10, 'color': 'red'}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='___ and ___. ___ altogether.', correct_when='Says it (or points while the adult says it): “6 here and 4 here. 10 altogether.” Still 10 when moved.', tool={'k': 'tenframe', 'count': 6, 'count2': 4}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
_NC = lambda: numcards([8, 9, 10])
# decision 7: a partly worked We Do 1 (the I Do 1 type, ___ here and ___ here, ___ altogether): the first tray is counted (8); children count the 2 and all 10
add_problem(L, "wedo", dict(prompt="Count each part. Count all of them. Circle how many.",
                            svg=stack(side(caption(pombox(["GBG", "BYB", "GY"], s=58), "8", fs=44), caption(pombox(["Y", "B"], s=58), "?", fs=44), gap=40), _NC(), gap=24),
                            a="10. “8 here and 2 here. 10 altogether.”",
                            notes="Partly worked: the first tray is counted (8). Children count the second tray: 2. Then they count all of them: 10, and circle 10."),
            dict(intro="In this problem we finish the last step.", point="The first tray is counted: 8. The second tray has 2. Count all of them: 10. 8 and 2 is another way to make 10.",
                 steps=["Read the first tray with me: 8.", "Count the second tray: 1, 2.", "Count all of them: 1 to 10. Children circle 10."],
                 say="“8 here. How many here? How many altogether?”", student="“I can see 8 here and 2 here. There are 10 altogether.”",
                 ell="Frame: “I can see ___ here and ___ here. There are ___ altogether.”", tier2="Put 8 and 2 real pom-poms in 2 trays. Move them into a ten frame.",
                 watch="Saying 2 as the answer (counts only one tray). Response: “Count them all. Sweep both trays.”",
                 stuck="Reteach the prerequisite: count 10 the same way twice. Count 10 cubes into a ten frame, then count again.",
                 tools=[_TF(8), _PW(8, 2)]),
            _S(["Put 8 pom-poms in one tray and 2 in the other.", "Count the first tray with the class: 8.", "Children count the 2, then all of them: 10."],
               ["Point to the 8 under the first tray.", "Count the second tray: 2. Count all: 10. Circle 10."], "“8 here and 2 here. 10 altogether.”",
               [_TF(8), _PW(8, 2)]),
            best=P2(8, 2), tools=S2(8, 2),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many altogether.', choices=[8, 9, 10], answer=10,
                          correct_when='Points to or taps 10: “8 here and 2 here. 10 altogether.”', tool={'k': 'tenframe', 'count': 8, 'count2': 2}),
            at=0)


def _trays(a, rows_a, b, rows_b, at):
    """a You Do ★ "Count each tray. Circle how many." (a and b make 10), with its note, support card, best tools and No writing way."""
    add_problem(L, "youdo", dict(stars=1, prompt="Count each tray. Circle how many.", svg=stack(_two(rows_a, rows_b, s=52), _NC(), gap=26), a="10"),
                dict(intro=f"In this problem we count {a} and {b}.", steps=[f"Count the first tray: {a}.", f"Count the second tray: {b}.", "Count all of them: 10.", "Circle 10."],
                     point=f"★ {a} here and {b} here: 10 altogether. Count them all.", ell="Frame: “I can see ___ here and ___ here. There are ___ altogether.”",
                     tier2="Put a counter on each pom-pom, then move the counters into a ten frame.", tell="“Count them all, not just one tray.”",
                     watch="Circling 8 or 9 (missed or skipped a pom-pom). Response: “Count both trays. Touch each one once.”",
                     stuck="Reteach the prerequisite: count 10 the same way twice. Count 10 cubes into a ten frame, then count again.", tools=[_TF(a), _PW(a, b)]),
                _S([f"Put {a} pom-poms in one tray and {b} in the other.", "Count each tray, then count all of them."], ["Count each tray.", "Count all of them. Circle the number."],
                   f"“{a} here and {b} here. 10 altogether.”", [_TF(a), _PW(a, b)]),
                best=P2(a, b), tools=S2(a, b),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many altogether.', choices=[8, 9, 10], answer=10,
                              correct_when=f'Points to or taps 10: {a} and {b}, 10 altogether', tool={'k': 'tenframe', 'count': a, 'count2': b}),
                at=at)


# decision 7: 3 ★ problems of one type in a row (count 2 trays, circle how many): 5 and 5, then new 7 and 3 and 6 and 4
_trays(7, ["GBY", "BYG", "G"], 3, ["B", "YG"], 1)
_trays(6, ["YG", "BY", "GB"], 4, ["GB", "YG"], 2)
set_stars(L["youdo"][3], 2)          # "Count the pom-poms in the circle" (still 10 when moved) follows as ★★
_C10 = "Reteach the prerequisite: count 10 the same way twice. Count 10 cubes into a ten frame, then count again."
_M = "Reteach the prerequisite: moving them does not change how many. Count 5 cubes, spread them out, count again: still 5."
fill_teacher(L, {
    "prereq": [(None, _C10), (None, None)],
    "ido": [(None, _C10), (None, _M)],
    "wedo": [(None, None), (None, _C10), (None, _C10), (None, _C10),
             (None, "Reteach the prerequisite: count 10 in a pattern. Count 10 dots in 2 rows of 5, then in a line.")],
    "youdo": [(None, _C10), (None, None), (None, None), (None, _M),
              (None, "Reteach the prerequisite: 10 or not 10? Count 8 counters, then 10. “Is it 10?”"),
              (None, "Reteach the prerequisite: count out and stop. Put down 10 counters, one at a time; stop at 10.")],
    "exit": [("“What do you see? How many altogether? Now count again.”", _M)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count each tray. Circle how many." problems
