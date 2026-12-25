"""PK4 · Represent 6, 7 and 8 (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 2: the teaching slides (represent the dots you see on a ten frame:
dot plates of 6, 8, 7, 7, 8, 6 in different arrangements, each filled five-wise on a ten frame; your turn: hold up a
dot plate, children make it on their ten frame and compare with a partner), the step page (notes and guidance,
adult-led ideas: make your own collections of 6, 7 and 8 and explain) and its Guide D teaching guide. Redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, numcards, numcard, line_of, balance, match
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, attach, tenframe, dotplate, vessel, shape, P6, P7, P8, arrow


def _show(pts, n, s=160, ts=56, filled=True):
    """a dot plate, an arrow, and the ten frame that shows it (five-wise)."""
    return side(dotplate(pts, s=s), arrow(70, 36), tenframe(n if filled else 0, s=ts), gap=24)


def _nums(*ns):
    return stack(*[numcard(n, w=56, h=62, fs=44) for n in ns], gap=10)


L = dict(
    id="PK_Represent_6_7_and_8", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack"],
    grade="PK4",
    title="Represent 6, 7 and 8",
    ican="I can show 6, 7 and 8 on a ten frame.",
    ccss="K.CC.A.3, K.CC.B.5",
    wrm="WRM Reception · Spring Block 3 · Step 2",
    warm_domains=["Number", "Capacity", "Mass", "Shape"],
    warm=[],
    prereq=[
        dict(q=f'Count the cars.{V(stack(line_of("car", 4, s=78, gap=18), line_of("car", 3, s=78, gap=18), gap=14))}', a="7", slide="Count the cars."),
        dict(q=f'How many? Do not count.{V(tenframe(5, s=64))}', a="5 (a full row)", slide="How many? Do not count."),
    ],
    intro=dict(
        vocab=[("ten frame", "2 rows of 5 boxes"), ("row", "one line across"), ("represent", "show it another way")],
        svg=_show(P7["5and2"], 7, s=150, ts=60),
        rule="Fill the top row first. A full row is 5.",
        stem="There are ___. 5 and ___ more.",
    ),
    ido=[
        dict(prompt="Show the dots on the ten frame.", svg=_show(P6["dice"], 6, s=190, ts=70), a="6: a full top row (5) and 1 more. “There are 6. 5 and 1 more.”",
             notes="SAY: 'How many dots?' Count: 6. DO: Put counters on the ten frame, top row first, left to right: 1 to 5. SAY: 'The top row is full. That is 5.' "
                   "Put 1 more below. All say: 'There are 6. 5 and 1 more.'"),
        dict(prompt="Show the dots on the ten frame.", svg=_show(P8["2x4"], 8, s=190, ts=70), a="8: 5 on top and 3 more. “There are 8. 5 and 3 more.”",
             notes="Count the dots: 8. Fill the top row: 'Full. 5.' Count on: '6, 7, 8.' SAY: 'There are 8. 5 and 3 more.'"),
    ],
    wedo=[
        dict(prompt="Show the dots on the ten frame.", svg=_show(P7["5and2"], 7, s=180, ts=66, filled=False), a="7: 5 on top and 2 more",
             notes="Children count the dots: 7. A child fills the class ten frame, top row first. ASK: 'The top row is full. How many?' (5) "
                   "Count on: '6, 7.' All say: 'There are 7. 5 and 2 more.'"),
        dict(prompt="Show the dots on the ten frame.", svg=_show(P7["7col"], 7, s=180, ts=66, filled=False), a="7 again: 5 on top and 2 more",
             notes="ASK: 'How many dots?' (7) 'Is it the same as before?' Fill the ten frame. SAY: 'The dots look different. The ten frame looks the same. Both are 7.'"),
        dict(prompt="Show the dots on the ten frame.", svg=_show(P8["ring"], 8, s=180, ts=66, filled=False), a="8: 5 on top and 3 more",
             notes="The dots are in a ring: children put a finger on one dot to start. Count: 8. Fill the ten frame. All say: 'There are 8. 5 and 3 more.'"),
        dict(prompt="Show the dots on the ten frame.", svg=_show(P6["4and2"], 6, s=180, ts=66, filled=False), a="6: 5 on top and 1 more",
             notes="Count the dots: 6. A child fills the ten frame. Partners compare their ten frames: 'Do they look the same?'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the counters. Circle the number.", svg=_w(side(tenframe(6, s=56), _nums(6, 7, 8), gap=40)), a="6"),
        dict(stars=1, prompt="Color 7. Fill the top row first.", svg=tenframe(0, s=64), a="the top row (5) and 2 in the bottom row colored"),
        dict(stars=2, prompt="Match the plate to the ten frame.", svg=match([dotplate(P8["4and4"], s=100), dotplate(P6["ring"], s=100)], [tenframe(6, s=40), tenframe(8, s=40)], gap=40, vgap=20),
             a="the plate of 8 to the ten frame of 8; the plate of 6 to the ten frame of 6"),
        dict(stars=3, prompt="Make 8. Draw more counters.", svg=_w(tenframe(6, s=64)), a="2 counters drawn in the bottom row (5 and 3 more = 8)"),
    ],
    exit=[
        # picture fixes (4 Dec): one paper task (draw); "how many in the top row?" is asked aloud (teacher note)
        dict(wide=True, prompt="Draw 7 counters on the ten frame. Fill the top row first.", svg=side(dotplate(P7["flower"], s=170), arrow(70, 36), tenframe(0, s=70), gap=30),
             work="", a="7: the top row full (5) and 2 below. Then ask: “The top row is full. How many is that?” (5)"),
    ],
)
L["warm4"] = [
    W("Count the dots.", die(5, s=130), "5", "Count the dots.", "Number", "fluency"),
    W("Circle the one that holds more.", side(F(vessel("eggcup", 0, s=1.6)), F(vessel("jug", 0, s=1.0)), gap=30, valign="bottom"),
      "the pitcher", "Circle the one that holds more.", "Capacity", "last week"),
    W("Circle the <b>heavier</b> one.", balance("bucket", "feather", heavy="left"), "the bucket (its side is down)", "Circle the heavier one.", "Mass", "last month"),
    W("Circle the circle.", side(F(shape("triangle", 70)), F(shape("square", 66)), F(shape("circle", 70)), gap=20),
      "the circle (on the right)", "Circle the circle.", "Shape", "last term"),
]
L["student_intro"] = "In this lesson we will show 6, 7 and 8 on a ten frame."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 2), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 2 · Represent 6, 7 and 8"
L["guide_url"] = "https://drive.google.com/file/d/19WkLd4ZJnVbl1ceDdC7VKqitOwzLatsu/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We show 6, 7 and 8 on a ten frame, top row first, and see each number as 5 and a bit: “There are 7. 5 and 2 more.”</p>
<div class="dnm"><b>Do not miss:</b> fill the top row first, left to right. A full row is 5: no recounting.</div>
<h4>Key model</h4><p>A dot plate and a ten frame filled five-wise.</p>
<h4>Avoid</h4><p>+ and = signs. 1 more and 1 less (later steps).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: dots (fluency), capacity (last week), mass (last month), shapes (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 7 cars.</li><li>See a full row as 5 without counting.</li></ul>
<div class="dnm"><b>Gate:</b> if a child recounts a full row every time, pause on the top row only: fill 5, “That's 5, a full row.” Then add the extra below.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten frame</b> = 2 rows of 5 boxes</li><li><b>row</b> = one line across</li><li><b>represent</b> = show it another way</li></ul>
<h4>Teacher words</h4><ul><li>“Represent the dots you can see on the ten frame.”</li><li>“The top row is full. How many is that?”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Count the dots, fill the top row, say 5, count on, say the stem.</p>
<h4>Resources</h4><p>Dot plates of 6, 7 and 8, a ten frame and counters for each child, a big class ten frame.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A plate of 6: fill the top row, 1 more below.</li><li>A plate of 8: 5 and 3 more.</li></ol>
<h4>Watch for</h4><ul><li><b>Fills randomly:</b> “Top row first, left to right.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Plates of 7, 7, 8 and 6 in new arrangements; partners compare ten frames.</p>
<h4>Watch for</h4><ul><li><b>New picture, new number:</b> “The dots look different. Both ten frames show 7.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. A ten frame and counters on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: fill the top row first, say 5 and a bit. Leave matching (★★) and making 8 (★★★) until this is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>On paper: the child draws 7 counters the five-wise way: top row 5 and 2 below.</li><li>“The top row is full. How many is that?” (5)</li></ul>
<h4>Show call</h4><p>Show a full top row and 2 below. “How many? How do you know?” Then: “How many ways can you show 7?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___. 5 and ___ more.” “The top row is full. That is 5.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 2 slides and adult-led ideas (dot plates, ten frames, partner compare), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; pour a real egg cup into a pitcher; hold a bucket and a feather; trace each shape with a finger.")
L["learn_guide"] = _gd(intro="In this lesson we will show 6, 7 and 8 on a ten frame.",
                       point="Fill the ten frame five-wise: a full top row is 5, then count on.",
                       ell="Pre-teach 3 words: ten frame (point to the boxes), row (sweep a hand across), represent (“show it another way”).",
                       student="“There are ___. 5 and ___ more.” Rehearse: choral, partner, on your own.",
                       tier2="Real ten frame and counters for every child. Cover the top row and say “5”.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the cars. How many?", steps=["Touch each car once.", "Count: 1 to 7.", "Say: “There are 7 cars.”"],
            tools=[{"k": "counters", "n": 7, "color": "red"}],
            point="Touch each car once and say one number. The last number tells how many: 7.", say="“How many cars?”", ell="Frame: “There are 7 cars.”",
            tier2="Put a counter on each car as you count.",
            watch="Missing a car. Response: “One touch, one number.”"),
        _gd(intro="In this problem we see a full row.", steps=["Look at the row.", "Do not count.", "Say: “5. A full row.”"],
            tools=[{"k": "tenframe", "count": 5}],
            point="A full row has 5 boxes, all full, so we know it is 5 without counting.", say="“How many? Do not count.”", ell="Frame: “A full row is 5.”",
            tier2="Flash a real five frame, then hide it.",
            watch="Counting each one. Response: “Every box is full. That is 5.”",
            stuck="Gate: if a child cannot see a full row as 5, fill the top row only and say “5” together before the lesson."),
    ],
    ido=[
        _gd(intro="In this problem we show 6 dots on a ten frame.", steps=["Count the dots: 6.", "Fill the top row: 5.", "Put 1 more below.", "Say: “There are 6. 5 and 1 more.”"],
            tools=[{"k": "tenframe", "count": 6}],
            point="Fill the top row first. A full top row is 5, so we can see 5 and count on.", say="“The top row is full. That is 5.”", student="“There are 6. 5 and 1 more.”",
            ell="Sweep a hand along the top row: “full”.", tier2="Each child fills a real ten frame.",
            watch="Filling the bottom row first. Response: “Top row first, left to right.”"),
        _gd(intro="In this problem we show 8 dots on a ten frame.", steps=["Count the dots: 8.", "Fill the top row: 5.", "Count on: 6, 7, 8.", "Say: “There are 8. 5 and 3 more.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="The full top row is 5. 3 more makes 8: 6, 7, 8.", say="“How many more after the top row?”", student="“There are 8. 5 and 3 more.”",
            ell="Frame: “5 and ___ more.”", tier2="Cover the top row: “5.” Count on the rest.",
            watch="Counting all from 1. Response: “The top row is 5. Count on: 6, 7, 8.”"),
    ],
    wedo=[
        _gd(intro="In this problem we show 7 dots on a ten frame.", steps=["Count the dots: 7.", "Fill the top row: 5.", "Put 2 more below.", "Say: “There are 7. 5 and 2 more.”"],
            tools=[{"k": "tenframe", "count": 7}],
            point="The full top row is 5. 2 more makes 7: 6, 7.", say="“The top row is full. How many?”", student="“There are 7. 5 and 2 more.”",
            ell="Frame: “There are ___.”", tier2="Fill a real ten frame with the child.",
            watch="Recounting the top row. Response: “A full row is always 5.”"),
        _gd(intro="In this problem we show 7 again. The dots look different.", steps=["Count the dots: 7.", "Fill the ten frame.", "Say: “It looks the same. Both are 7.”"],
            tools=[{"k": "tenframe", "count": 7}],
            point="The dots look different, but count them: still 7. The picture changes, not how many.", say="“Is it the same as before?”", student="“Both are 7.”",
            ell="Two hands level: “the same”.", tier2="Put the two plates side by side and count both.",
            watch="Thinking a new picture is a new number. Response: “Count both. Both are 7.”"),
        _gd(intro="In this problem we show 8 dots in a ring.", steps=["Put a finger on one dot.", "Count around: 1 to 8.", "Fill the ten frame.", "Say: “5 and 3 more.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="In a ring there is no end. Mark where you start, so you count each dot once.", say="“Where did you start?”", student="“There are 8. 5 and 3 more.”",
            ell="Frame: “I started here.”", tier2="Put a counter on each dot as it is counted.",
            watch="Counting around twice. Response: “Mark the first dot. Stop when you get back.”"),
        _gd(intro="In this problem we show 6 and compare with a partner.", steps=["Count the dots: 6.", "Fill the ten frame.", "Look at your partner's ten frame.", "Say: “They look the same.”"],
            tools=[{"k": "tenframe", "count": 6}],
            point="Filled top row first, 6 always looks the same: a full row of 5 and 1 more.", say="“Do they look the same? Why?”", student="“There are 6. 5 and 1 more.”",
            ell="Partner talk: “Mine shows 6.”", tier2="Fill the ten frame side by side with the teacher.",
            watch="A counter in the wrong box. Response: “Top row first. Then the next box.”"),
    ],
    youdo=[
        _gd(intro="In this problem we find how many on the ten frame.", steps=["The top row is full: 5.", "Count on: 6.", "Circle 6."],
            tools=[{"k": "tenframe", "count": 6}],
            point="The top row is full: 5. Count on the rest to find how many.", ell="Frame: “There are 6. 5 and 1 more.”", tier2="Cover the top row: “5.”",
            tell="“The top row is 5.”",
            watch="Circling 7. Response: “5 and how many more?”"),
        _gd(intro="In this problem we color 7 on the ten frame.", steps=["Color the top row: 5.", "Color 2 more below.", "Count: 7."],
            tools=[{"k": "tenframe", "count": 7}],
            point="Fill the top row first, left to right, so we can see 5.", ell="Frame: “5 and 2 more.”", tier2="Put real counters on the boxes first.",
            tell="“Top row first, left to right.”",
            watch="Coloring the bottom row first. Response: “Start at the top. Left to right.”"),
        _gd(intro="In this problem we match each plate to a ten frame.", steps=["Count the plate.", "Find the ten frame with the same number.", "Draw a line."],
            tools=[{"k": "tenframe", "count": 8}],
            point="★★ Count each picture. The same number can look different.", ell="Frame: “The plate has 8. The ten frame has 8.”", tier2="Count both with a finger.",
            tell="“Count first. Then draw a line.”",
            watch="Matching by how it looks. Response: “Count the plate. Count the ten frame.”"),
        _gd(intro="In this problem we make 8.", steps=["Count the counters: 6.", "Count on and draw: 7, 8.", "Say: “5 and 3 more.”"],
            tools=[{"k": "tenframe", "count": 6}],
            point="★★★ There are 6. Count on from 6: 7, 8. Draw 2 more.", ell="Frame: “Now there are 8.”", tier2="Add real counters to a ten frame.",
            tell="“Count on from 6.”",
            watch="Drawing 8 more. Response: “There are 6. We need 8. Count on.”", reveals="Counts on from 6 to make 8. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we draw 7 on the ten frame.", steps=["Count the dots: 7.", "Draw the top row: 5.", "Draw 2 more below.", "Say: “The top row is 5.”"],
            tools=[{"k": "tenframe", "count": 7}],
            point="Build 7 five-wise; see the full row as 5.", reveals="Fills the top row first, 2 below; says 5 for the full row without counting.",
            ell="Frame: “There are 7. 5 and 2 more.”", tier2="Allow real counters on a real ten frame.",
            watch="Filling randomly. Note it; do not correct during the exit ticket."),
    ],
)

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


TFn = lambda n: {"k": "tenframe", "count": n, "frames": 1}
DC = lambda n, lay="dice", **k: {"k": "dotcards", "n": n, "layout": lay, **k}


def _tf(n):
    """support card: put the dots on a ten frame, 5 first."""
    m = n - 5
    return _S([f"Put a counter on each dot: {n}.", "Move them to the ten frame. Fill the top row first: 5.", f"Put the rest below: {m}."],
              ["Point to the full top row: 5.", f"Count on below: {', '.join(str(5 + i) for i in range(1, m + 1))}."],
              f"“The full row is 5, so we count on: 5 and {m} more is {n}.”", [TFn(n), {"k": "fingers", "n": n}])


_add26(L, {
    "prereq": [
        _S(["Put a counter on each car.", "Move each counter as you count: 1 to 7."], ["Point to each car.", "Count the top row: 4. Count on: 5, 6, 7."],
           "“One number for each car. The last number is how many: 7.”", [{"k": "objects", "kind": "car", "n": 7}, TFn(7)]),
        _S(["Fill one row of a ten frame with 5 counters.", "Cover it. Show it fast. Say how many."], ["Point to the row: all 5 boxes full.", "A full row is 5."],
           "“A full row is 5. We do not need to count.”", [{"k": "tenframe", "count": 5, "frames": 1}, DC(5, "frame", flash=1.5)]),
    ],
    "ido": [_tf(6), _tf(8)],
    "wedo": [_tf(7), _tf(7), _tf(8), _tf(6)],
    "youdo": [
        _S(["Put 6 counters on a ten frame: 5 on top, 1 below.", "Say 5, then count on: 6.", "Find the 6 card."], ["Point to the full row: 5.", "1 more: 6. Circle 6."],
           "“5 and 1 more is 6.”", [TFn(6), {"k": "numcards", "from": 6, "to": 8}]),
        _S(["Put 5 counters in the top row.", "Put 2 more below.", "Count: 5, 6, 7."], ["Color the top row: 5.", "Color 2 below: 6, 7."],
           "“Top row first: 5. Then 2 more: 7.”", [TFn(7)]),
        _S(["Put counters on each plate's dots.", "Move each set to a ten frame, top row first.", "Match the frames that look the same."], ["Count each plate: 8 and 6.", "Find the ten frame with 5 and 3, then 5 and 1."],
           "“8 is 5 and 3 more. 6 is 5 and 1 more.”", [TFn(8), TFn(6)]),
        _S(["Put 6 counters on a ten frame.", "Add counters and count on: 7, 8. Stop."], ["Point to 6 counters.", "Draw 1 more: 7. Draw 1 more: 8."],
           "“6 and 2 more is 8: 5 on top and 3 below.”", [TFn(6), TFn(8)]),
    ],
    "exit": [_tf(7)],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Say the last number: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting the middle dot twice. Response: “Touch each dot once.”", tools=[DC(5)],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1 to 5."], ["Point to each dot.", "4 corners and 1 in the middle: 5."],
                     "“The last number is how many: 5.”", [DC(5), {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find the one that holds more.", steps=["Look at the egg cup and the pitcher.", "Which is bigger inside?", "Circle the pitcher."],
          point="A bigger container holds more water.", ell="Frame: “The pitcher holds more.”", tier2="Pour water from a full egg cup into a pitcher: the pitcher is not full.",
          watch="Circling the egg cup. Response: “Which one can we pour more water into?”", tools=[{"k": "jug", "scale": False, "jugs": [0.9, 0.2]}],
          support=_S(["Fill an egg cup with water.", "Pour it into a pitcher. The pitcher is not full.", "The pitcher holds more."], ["Point to the small egg cup.", "Point to the big pitcher."],
                     "“The pitcher holds more water.”", [{"k": "jug", "scale": False, "jugs": [0.9, 0.2]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the bucket."],
          point="The heavier thing pushes its side down.", ell="Frame: “The bucket is heavier.”", tier2="Hold a bucket of sand and a feather.",
          watch="Circling the feather. Response: “Which side is down? Down is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["cup", "cup", "cup"], "right": ["leaf"]}],
          support=_S(["Put 3 cups of sand on one pan and a leaf on the other.", "Watch the cup side go down."], ["Point to the low side: heavier.", "Circle what is on it."],
                     "“Down is heavier.”", [{"k": "scale", "mode": "balance", "left": ["cup", "cup", "cup"], "right": ["leaf"]}])),
    _gd26(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle the circle."],
          point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "hideNames": True}],
          support=_S(["Hold a triangle, a square and a circle block.", "Run a finger around each. Feel for corners."], ["Trace the circle: round all the way."],
                     "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"], "show": ["vertices"]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Represent 6, 7 and 8: the ten frame (fill the top row first: 5 and some more), the
# rekenrek (5 red beads and more), fingers (5 and more), flashdots (planned: see 5 and 2 at once) and numeralwrite.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, FG, RK, NW = bt.TF, bt.FG, bt.RK, bt.NW
F = lambda n: [TF(n), RK(n), FG(n)]
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [o("warm", 1), bt.JG(1, 0.4)],
             [o("warm", 2), bt.BAL(["cup"], ["cup"])], [o("warm", 3, show=["vertices"]), bt.S3("cylinder", show=["faces2d"])]],
    "prereq": [[bt.CM(7, "car", "line"), TF(7), bt.CT(7)], [bt.FD(5, "tenframe"), TF(5), FG(5)]],
    "ido": [F(6), F(8)],
    "wedo": [F(7), [TF(7), bt.FD(7, "tenframe", parts=[5, 2]), FG(7)], F(8), F(6)],
    "youdo": [[TF(6), bt.FD(6, "tenframe"), bt.NC(5, 8)], [TF(7), RK(7), NW(7)], [TF(8), bt.CM(8, "counter", "scatter"), TF(6)], [TF(6), TF(8), RK(8)]],
    "exit": [[TF(7), RK(7), FG(7)]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (o("warm", 1), o("warm", 1)), (o("warm", 2), o("warm", 2)), (bt.S3("cylinder", show=["faces2d"]), o("warm", 3))],
    "prereq": [(bt.CT(7), TF(7)), (TF(5), bt.FD(5, "tenframe"))],
    "ido": [(TF(6), RK(6)), (TF(8), RK(8))],
    "wedo": [(TF(7), FG(7)), (TF(7), bt.FD(7, "tenframe", parts=[5, 2])), (TF(8), RK(8)), (TF(6), FG(6))],
    "youdo": [(TF(6), bt.NC(5, 8)), (TF(7), RK(7)), (bt.CM(8, "counter", "scatter"), TF(8)), (TF(6), TF(8))],
    "exit": [(TF(7), FG(7))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the one that holds more.', correct_when='Points to the pitcher', tool={'k': 'jug', 'scale': False, 'jugs': [0.9, 0.2]}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the bucket (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cup', 'cup', 'cup'], 'right': ['leaf']}),
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle'], 'hideNames': True, 'show': ['vertices']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cars on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'car', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (a full row)', tool={'k': 'tenframe', 'count': 5}),
    ],
    "ido": [
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 6: a full top row (5) and 1 more. “There are 6. 5 and 1 more.”', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 8: 5 on top and 3 more. “There are 8. 5 and 3 more.”', tool={'k': 'tenframe', 'count': 8}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 7: 5 on top and 2 more', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 7 again: 5 on top and 2 more', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 8: 5 on top and 3 more', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='build', prompt='Show the dots on the ten frame.', correct_when='Builds it: 6: 5 on top and 1 more', tool={'k': 'tenframe', 'count': 6}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'tenframe', 'count': 6}),
        dict(mode='build', prompt='Use counters on the ten frame to show 7.', correct_when='Builds it: the top row (5) and 2 in the bottom row colored', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['plate of 8', 'ten frame of 8'], ['plate of 6', 'ten frame of 6']], correct_when='Moves or points each one to its match: plate of 8 to ten frame of 8; plate of 6 to ten frame of 6', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='build', prompt='Make 8.', correct_when='Builds it: 2 counters drawn in the bottom row (5 and 3 more = 8)', tool={'k': 'tenframe', 'count': 6}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7: top row 5 and 2 below; the full top row is 5', tool={'k': 'tenframe', 'count': 7}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do type): the top row of the ten frame is already full (5); children put the last 3
add_problem(L, "wedo", dict(prompt="Show the dots on the ten frame.", svg=side(dotplate(P8["4and4"], s=180), arrow(70, 36), tenframe(5, s=66), gap=24),
                            a="8: the top row is full (5). Put 3 more: 6, 7, 8. “There are 8. 5 and 3 more.”",
                            notes="Partly worked: the 8 dots are counted and the top row is full (5). Children put the last 3 counters below and say the stem."),
            dict(intro="In this problem we finish the last step.", point="The top row is full: 5. 8 dots, so count on 3 more below: 6, 7, 8.",
                 steps=["Point to the full top row: “5.”", "A child puts 1 counter below for each number: 6, 7, 8.", "All say: “There are 8. 5 and 3 more.”"],
                 say="“The top row is full. That is 5. We need 8. Count on: 6 ...”", student="“There are 8. 5 and 3 more.”",
                 ell="Frame: “5 and ___ more.”", tier2="A real ten frame with 5 counters already on the top row.",
                 watch="Counting the top row again from 1. Response: “A full row is 5. Start at 6.”",
                 stuck="Reteach the prerequisite: a full row is 5. Fill one row with the child and say “5” without counting.", tools=[TFn(8)]),
            _tf(8), best=F(8), tools=(TF(8), RK(8)),
            nopencil=dict(mode='build', prompt='Put the last counters on the ten frame to show 8.', correct_when='Builds it: the top row (5) and 3 more below: 8', tool={'k': 'tenframe', 'count': 5}),
            at=0)


# decision 7: 3 ★ problems of one type in a row (color n, top row first): the 7, then a new 6 and a new 8
move(L, "youdo", 1, 0)


def _color(n, at):
    m = n - 5
    add_problem(L, "youdo", dict(stars=1, prompt=f"Color {n}. Fill the top row first.", svg=tenframe(0, s=64),
                                 a=f"the top row (5) and {m} in the bottom row colored"),
                dict(intro=f"In this problem we color {n} on the ten frame.", steps=["Color the top row: 5.", f"Color {m} more below.", f"Count: {n}."],
                     point="★ Fill the top row first, left to right, so we can see 5.", ell=f"Frame: “5 and {m} more.”", tier2="Put real counters on the boxes first.",
                     tell="“Top row first, left to right.”", watch="Coloring the bottom row first. Response: “Start at the top. Left to right.”",
                     stuck="Reteach the prerequisite: a full row is 5. Fill the top row with counters, say “5”, then count on.", tools=[{"k": "tenframe", "count": n}]),
                _tf(n), best=[TF(n), RK(n), NW(n)], tools=(TF(n), RK(n)),
                nopencil=dict(mode='build', prompt=f'Use counters on the ten frame to show {n}.', correct_when=f'Builds it: the top row (5) and {m} in the bottom row', tool={'k': 'tenframe', 'count': n}),
                at=at)


_color(6, 1)
_color(8, 2)
_R5 = "Reteach the prerequisite: a full row is 5. Fill one row of a ten frame with the child and say “5” without counting."
_C = "Reteach the prerequisite: touch and count to 8. Move each counter as you count it."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: touch and count to 7. Move each counter as you count it."), (None, None)],
    "ido": [(None, _R5), (None, _R5)],
    "wedo": [(None, None), (None, _R5), (None, _C), (None, "Reteach the prerequisite: count in a ring. Put a sticker on the first dot, then count round to it."), (None, _R5)],
    "youdo": [(None, _R5), (None, None), (None, None), (None, _R5), (None, _C), (None, "Reteach the prerequisite: count on from 6. Put 6 counters, then add 1 at a time: 7, 8.")],
    "exit": [("“Draw 7. Fill the top row first. The top row is full. How many is that?”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Color n. Fill the top row first." problems
