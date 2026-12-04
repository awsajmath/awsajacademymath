"""PK4 · Composition of 4 and 5 (Block 5 Step 6).
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 6: the teaching slides (Five Little Speckled Frogs: How many
frogs are on the log? In the pool? with a five frame of red and yellow counters, "___ is a part and ___ is a part."; the
same with 4 frogs), the step page (notes and guidance, key questions, sentence stems, adult-led activities: act out the
rhyme, yes and no hoops, towers of 4 or 5 in 2 colors, pebbles hidden between 2 buckets) and its Guide D teaching guide.
All pictures are redrawn."""
from defs._pk_b2 import (_gd, V, side, stack, row, log_pond, ff2, ff, train, two_plates, boxshapes, dplate, numcards,
                         line_of, guide, WARM_GUIDE, attach, RED, YEL, A)

PALE = "#fffdf7"
LP = lambda a, b, s=56, W=420, H=250: side(log_pond(a, b, s=s, W=W, H=H), ff2(a, b, s=70), gap=40)

L = dict(
    id="PK_Composition_of_4_and_5", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "partwhole", "fingers"],
    grade="PK4",
    title="Composition of 4 and 5",
    ican="I can find the parts of 4 and 5.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Autumn Block 5 · Step 6",
    student_intro="In this lesson we will find 2 parts that make 4 and 5.",
    warm4=[
        dict(q=f'<p>Color the triangles.</p>{V(boxshapes([("triangle", PALE, 0), ("circle", PALE, 0), ("triangle", PALE, 180)], s=90))}',
             a="the 1st and 3rd shapes", slide="Color the triangles.", strand="Shapes", when="last month"),
        dict(q=f'<p>Circle the cat on the box.</p>{V(side(A.pos("cat", "in", "box", W=200, H=220, s=110), A.pos("cat", "on", "box", W=200, H=220, s=90), gap=50))}',
             a="the picture on the right", slide="Circle the cat on the box.", strand="Position", when="last month"),
    ],
    prereq=[
        dict(q=f'Touch and count the frogs.{V(line_of("frog", 5, s=70, gap=20))}', a="5", slide="Touch and count the frogs."),
        dict(q=f'How many dots? Circle the number.{V(side(A.plate(A.PLATES["4sq"], s=130, dot="#222").replace('fill="white"', 'fill="#fffdf7"', 1), numcards([3, 4, 5], w=60, h=70, fs=48, gap=16), gap=30))}',
             a="4", slide="How many dots? Circle the number."),
    ],
    intro=dict(
        vocab=[("part", "some of them"), ("whole", "all of them"), ("in all", "all of them counted")],
        svg=LP(3, 2, s=44, W=300, H=180),
        rule="5 is made of 2 parts. The parts make the whole.",
        stem="___ is a part and ___ is a part. The whole is ___.",
    ),
    ido=[
        dict(prompt="How many frogs are on the log? How many are in the pool?", svg=LP(4, 1),
             a="4 on the log, 1 in the pool. “4 is a part and 1 is a part. The whole is 5.”",
             notes="Sing Five Little Speckled Frogs. Count the whole first: 5 frogs. Count the log: 4. Count the pool: 1. "
                   "Show it on the five frame: 4 red (log), 1 yellow (pool). SAY: '4 is a part and 1 is a part. The whole is 5.'"),
        dict(prompt="One more frog jumps in. How many on the log now?", svg=LP(3, 2),
             a="3 on the log, 2 in the pool. “3 is a part and 2 is a part. The whole is 5.”",
             notes="Move 1 frog into the pool. Flip 1 counter to yellow. Count each part. SAY: '3 is a part and 2 is a part.' "
                   "Count all: 'The whole is still 5.'"),
    ],
    wedo=[
        dict(prompt="All the frogs jump in. How many are on the log? How many are in the pool?", svg=LP(0, 5),
             a="“0 is a part and 5 is a part. The whole is 5.”",
             notes="Every frog jumps into the pool. The class counts each part: none on the log (0), 5 in the pool. A child flips every counter on the five frame to yellow. All say the stem."),
        dict(prompt="How many frogs are on the log? How many are in the pool?", svg=LP(1, 4),
             a="“1 is a part and 4 is a part. The whole is 5.”",
             notes="Act out the rhyme with 5 children as frogs. Children on the 'log' (chairs) and in the 'pool' (a blue mat). "
                   "Count each part, then all: 'The whole is 5.'"),
        dict(prompt="Now there are 4 frogs. How many on the log? How many in the pool?", svg=LP(3, 1),
             a="“3 is a part and 1 is a part. The whole is 4.”",
             notes="Do the same with 4 frogs. Count the whole first: 4. Then each part. ASK: 'Can you find another way?' (2 and 2, 1 and 3.)"),
        dict(prompt="Build a tower of 4. Use 2 colors.", svg=side(train([RED, RED, YEL, YEL], s=56, vertical=True), train([RED, YEL, YEL, YEL], s=56, vertical=True),
                                                             train([RED, RED, RED, YEL], s=56, vertical=True), gap=70),
             a="2 and 2, 1 and 3, 3 and 1: all make 4",
             notes="Each child builds a tower of 4 with 2 colors. Compare towers. ASK: 'What parts can you see?' "
                   "Student: '2 is a part and 2 is a part. The whole is 4.'"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the frogs in the pool. Circle the number.",
             svg=side(log_pond(1, 3, s=52, W=360, H=210), numcards([1, 2, 3, 4, 5], w=56, h=66, fs=44, gap=12), gap=40),
             a="3"),
        dict(stars=1, prompt="The whole is 4. Draw the frogs in the pool.", svg=A._w(log_pond(2, 0, s=60, W=380, H=260)),
             a="2 frogs drawn in the pool (2 and 2 make 4)"),
        dict(stars=2, wide=True, prompt="Color the five frame red and yellow.", svg=ff(0, s=90),
             a="any 2 parts of 5, e.g. 3 red and 2 yellow"),
        dict(stars=3, prompt="The whole is 4. Draw the other part.", svg=A._w(two_plates(1, 0, kind="apple", s=60, pw=190)),
             a="3 apples on the empty plate (1 and 3 make 4)"),
    ],
    exit=[
        dict(wide=True, prompt="There are 5 frogs. 2 are on the log. How many are in the pool? Circle the number.", svg=side(log_pond(2, 0, s=56, W=380, H=230), stack(ff2(2, 0, s=60), numcards([2, 3, 4], w=56, h=66, fs=44, gap=12), gap=24), gap=40), work="",
             a="3. “2 is a part and 3 is a part. The whole is 5.”"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 6 · Composition of 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1D4O5MqpY2BBsm8yYvzm18Gj0VBBwHP-6/view"
L["guide"] = guide(
    one_line="4 and 5 can be split into 2 parts and are still the same whole. Children say: “___ is a part and ___ is a part. The whole is ___.”",
    dnm="count the whole first, then each part, then the whole again.",
    model="Five Little Speckled Frogs with a five frame of double-sided counters: red on the log, yellow in the pool.",
    avoid="Plus and equals signs. Numbers past 5.",
    rotate="shapes, position",
    check=["Touch and count 5 frogs.", "See 4 dots and find the numeral 4."],
    gate="if a child cannot count 5 objects, go back to counting and subitizing 4 and 5 first.",
    words=["<b>part</b> = some of them", "<b>whole</b> = all of them", "<b>in all</b> = all of them counted"],
    tw=["“How many frogs are on the log? In the pool?”", "“What is the whole?”", "“Can you find another way?”"],
    routine="Count the whole, count each part, show it on the five frame, say the stem, count the whole again.",
    ido_route=["5 frogs: 4 on the log and 1 in the pool.", "1 more jumps in: 3 and 2. Still 5."],
    ido_watch=["<b>Says the part is the whole:</b> “That is one part. How many in all?”"],
    wedo="More splits of 5 (0 and 5, 1 and 4), then 4 frogs, then towers of 4 in 2 colors.",
    wedo_watch=["<b>New split, new total:</b> “Count them all again. Still 5.”"],
    youdo="Read each prompt aloud. Five frames, red and yellow counters on the tables. Check every child's first ★ problem.",
    skip="Protect: find the other part of 5. Leave the ★★★ (whole of 4) until 5 is secure.",
    exit_items=["Child splits 5 counters into 2 parts and says the stem.", "“2 are on the log. How many in the pool?” (3) “What is the whole?” (5)"],
    showcall="Show 4 red and 1 yellow, then 1 red and 4 yellow. “Are they both 5? What are the parts?”",
    sheet="Page 1: warm-up and check. Page 2: You Do and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.",
    stems="“___ is a part and ___ is a part.” “The whole is ___.” “If ___ is a part, the other part is ___.”",
    support="A five frame and double-sided counters: flip one counter at a time.",
    resources="WRM Reception Autumn Block 5 Step 6 slides and adult-led ideas (Five Little Speckled Frogs, yes and no hoops, towers in 2 colors, pebbles in 2 buckets). "
              "Get ready: 5 toy frogs, a log and a blue mat, five frames, double-sided counters, cubes in 2 colors, 2 buckets and pebbles.",
)
L["warm_guide"] = WARM_GUIDE
L["learn_guide"] = _gd(intro="In this lesson we will find 2 parts that make 4 and 5.",
                       point="The parts make the whole.",
                       ell="Pre-teach 3 words: part (one hand), whole (both hands together), in all (sweep over all).",
                       student="“___ is a part and ___ is a part. The whole is ___.” Rehearse: choral, partner, on your own.",
                       tier2="A five frame with double-sided counters; count the whole every time.")
PW = lambda w, a, b: [{"k": "partwhole", "whole": w, "parts": [a, b]}, {"k": "tenframe", "count": w}]
attach(L, {
    "prereq": [
        _gd(intro="Here are some frogs. Touch and count.", steps=["Touch each frog.", "Count: 1, 2, 3, 4, 5.", "Say: “5.”"],
            tools=[{"k": "counters", "n": 5, "color": "red"}], point="Count 5: one touch, one number. The last number is how many.", ell="Count together on fingers.",
            tier2="Put a counter on each frog.", watch="Counting a frog twice. Response: “One touch, one number. Put a counter on each.”", say="“How many frogs? How do you know?”"),
        _gd(intro="Look at the plate. How many dots?", steps=["Look at the dots.", "Say how many: 4.", "Circle 4."],
            tools=[{"k": "dotcards", "n": 4}], point="We can see 4 at a glance: 2 and 2 make a square shape.", ell="Frame: “There are 4 dots.”",
            tier2="Count the dots to check.", watch="Circling 5. Response: “Look again. Count to check: 4.”",
            stuck="Gate: if a child cannot count 5 objects, go back to counting and subitizing 4 and 5.", say="“How many dots? How did you see it?”"),
    ],
    "ido": [
        _gd(intro="5 frogs. Some are on the log. Some are in the pool.", steps=["Count all the frogs: 5.", "Count the log: 4.", "Count the pool: 1.", "Say the stem."],
            tools=PW(5, 4, 1), point="5 is made of 4 and 1. The log is one part, the pool is the other; all the frogs are the whole.", say="“How many on the log? In the pool? How many in all?”",
            student="“4 is a part and 1 is a part. The whole is 5.”", ell="One hand for each part, both hands for the whole.",
            tier2="Real frogs and a five frame with counters.", watch="Saying the whole is 4. Response: “That is a part, the log. Count them all: the whole is 5.”"),
        _gd(intro="One more frog jumps into the pool.", steps=["Move 1 frog.", "Flip 1 counter.", "Count the parts: 3 and 2.", "Count all: still 5."],
            tools=PW(5, 3, 2), point="Same whole, new parts: 3 and 2. One frog moved, but no frog came or went, so still 5.", say="“Is the whole still 5? How do you know?”",
            student="“3 is a part and 2 is a part. The whole is 5.”", ell="Frame: “___ is a part and ___ is a part.”",
            tier2="Move the real frog.", watch="Thinking there are now 6. Response: “The frog only moved. Count them all: still 5.”"),
    ],
    "wedo": [
        _gd(intro="Look at the frogs. Find the parts.", steps=["Count the log: 0, none.", "Count the pool: 5.", "Say the stem."],
            tools=PW(5, 0, 5), point="5 is made of 0 and 5. The log and the pool are the parts, even when one part is empty.", say="“What is the whole? What are the parts? Is 0 a part?”", student="“0 is a part and 5 is a part. The whole is 5.”",
            ell="Partners say the stem together.", tier2="Flip counters on a five frame.", watch="Counting one part only. Response: “And the other part? Both parts make the whole.”"),
        _gd(intro="Act it out: 5 frogs.", steps=["5 children are frogs.", "Count on the log: 1.", "Count in the pool: 4.", "Say the stem."],
            tools=PW(5, 1, 4), point="5 is made of 1 and 4.", say="“How many in the pool? How many on the log? Is it still 5?”", student="“1 is a part and 4 is a part. The whole is 5.”",
            ell="Jump into the pool as you count.", tier2="Stand by the child and point.", watch="Counting a child twice. Response: “Touch each frog once.”"),
        _gd(intro="Now there are 4 frogs.", steps=["Count the whole: 4.", "Count the log: 3.", "Count the pool: 1.", "Say the stem."],
            tools=PW(4, 3, 1), point="4 is made of 3 and 1. Now the whole is 4 frogs.", say="“Can you find another way? What is the whole now?”", student="“3 is a part and 1 is a part. The whole is 4.”",
            ell="Frame: “The whole is 4.”", tier2="Use 4 counters only.", watch="Saying the whole is 5. Response: “There are 4 frogs now. Count the frogs: 4.”"),
        _gd(intro="Build a tower of 4. Use 2 colors.", steps=["Take 4 cubes in 2 colors.", "Build a tower.", "Say the parts."],
            tools=PW(4, 2, 2), point="Different towers, same whole: 2 and 2, 1 and 3, 3 and 1 all make 4.", say="“What parts can you see? Is it still 4? How do you know?”", student="“2 is a part and 2 is a part. The whole is 4.”",
            ell="Name the colors first.", tier2="Give 2 red and 2 yellow cubes.", watch="Building 5 cubes. Response: “The whole is 4. Count your tower.”"),
    ],
    "youdo": [
        _gd(intro="4 frogs. How many are in the pool?", steps=["Look at the pool.", "Count: 3.", "Circle 3."],
            tools=PW(4, 1, 3), point="The pool is one part: 3 frogs. The log is the other part: 1.", ell="Frame: “3 is a part.”", tier2="Put a counter on each frog in the pool.",
            tell="“Count only the pool.”", watch="Circling 4. Response: “4 is the whole. We want the pool part. How many in the pool?”"),
        _gd(intro="The whole is 4. 2 frogs are on the log.", steps=["Count the log: 2.", "Count on: 3, 4.", "Draw 2 frogs in the pool."],
            tools=PW(4, 2, 2), point="2 are on the log. 2 more make 4, so 2 are in the pool.", ell="Frame: “If 2 is a part, the other part is 2.”", tier2="Use 4 counters: put 2, then the rest.",
            tell="“4 frogs in all.”", watch="Drawing 4 in the pool. Response: “4 is the whole, all the frogs. Count all the frogs.”"),
        _gd(intro="Color the five frame red and yellow.", steps=["Color some boxes red.", "Color the rest yellow.", "Say the parts."],
            tools=PW(5, 3, 2), point="★★ Make your own 2 parts of 5: each color is a part; the full five frame is the whole.", ell="Frame: “___ is a part and ___ is a part.”", tier2="Flip real counters on a five frame first.",
            tell="“Color every box. Use 2 colors.”", watch="Leaving boxes empty. Response: “The whole is 5. Color all 5.”"),
        _gd(intro="The whole is 4. 1 apple is a part.", steps=["Count the apple: 1.", "Count on to 4: 2, 3, 4.", "Draw 3 apples."],
            tools=PW(4, 1, 3), point="★★★ 1 is a part. 3 more make 4, so the other part is 3.", ell="Frame: “If 1 is a part, the other part is 3.”", tier2="Use 4 counters on 2 plates.",
            tell="“4 apples in all.”", watch="Drawing 4 apples. Response: “4 is the whole. Count both plates.”", reveals="Finds a missing part. Skip if overloaded."),
    ],
    "exit": [
        _gd(intro="5 frogs. 2 are on the log.", steps=["Count the log: 2.", "Count on: 3, 4, 5.", "Say: “3 are in the pool. The whole is 5.”"],
            tools=PW(5, 2, 3), point="Find the other part of 5: count on from the part you know to the whole.", reveals="Says 3 and names the whole. Note who says 5 for the pool.",
            ell="Frame: “2 is a part and ___ is a part.”", tier2="Allow 5 counters.",
            watch="Saying 2. Note it; do not correct during the exit ticket."),
    ],
})

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([1, 2, 3]), _E[0], _E[1], w.full("cup", "empty", when="last term")])


# ---- qw7 b13 (26 Nov additions): Visual / concrete support card on every problem (tools pre-loaded); warm4_guides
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


def _pw(w, a, b, here="on the log", there="in the pool", what="toy frogs", miss=False):
    """split the whole w into parts a (here) and b (there); miss: b is the part to find."""
    pw = {"k": "partwhole", "whole": w, "parts": [a, "?" if miss else b]}
    if miss: pw["answer"] = b
    return _S([f"Put {w} {what} on the table. Count them: the whole is {w}.", f"Put {a} {here}." + ("" if miss else f" Put {b} {there}."),
               (f"Count on from {a} to {w}: the rest go {there}. That is {b}." if miss else f"Count each part: {a} and {b}."),
               f"Push them back together. Count again: still {w}."],
              [f"Show a five frame: {a} red and {b} yellow.", f"Count the red: {a}. Count the yellow: {b}. Count all: {w}."],
              f"“{a} is a part and {b} is a part. The whole is {w}.” The parts make the whole.",
              [pw, {"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b]}])


_add26(L, {
    "prereq": [
        _S(["Put a counter on each frog.", "Move each counter as you count: 1 to 5."], ["Point to each frog in the picture.", "Say one number for each frog. The last number is 5."],
           "“One touch, one number. The last number tells how many: 5.”", [{"k": "counters", "n": 5, "color": "red"}, {"k": "tenframe", "count": 5}]),
        _S(["Make 4 dots with counters: 2 on top, 2 below.", "Cover them. Lift your hand. Say how many."], ["Look at the plate: 2 and 2 make a square.", "Count to check: 4. Circle 4."],
           "“2 and 2 make a square: 4. We see it without counting.”", [{"k": "dotcards", "n": 4, "flash": 2}, {"k": "numcards", "from": 3, "to": 5}]),
    ],
    "ido": [_pw(5, 4, 1), _pw(5, 3, 2)],
    "wedo": [_pw(5, 0, 5), _S(["5 children are frogs. Count them: the whole is 5.", "1 frog sits on the chairs (the log). 4 frogs stand on the blue mat (the pool).", "Count each part: 1 and 4.", "All come back together. Count again: still 5."],
                ["Show a five frame: 1 red and 4 yellow.", "Count the red: 1. Count the yellow: 4. Count all: 5."],
                "“1 is a part and 4 is a part. The whole is 5.” The parts make the whole.",
                [{"k": "partwhole", "whole": 5, "parts": [1, 4]}, {"k": "dotcards", "n": 5, "layout": "frame", "parts": [1, 4]}]), _pw(4, 3, 1),
             _S(["Take 2 red and 2 yellow cubes.", "Build a tower of 4.", "Snap it into 2 colors: 2 and 2. Change it: 1 and 3."],
                ["Draw the tower: 4 squares.", "Color 2 red and 2 yellow. Count all: 4."],
                "“2 is a part and 2 is a part. The whole is 4.” A new tower is still 4.", [{"k": "cube", "towers": [2, 2], "label": "Cube towers: 2 and 2"}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}])],
    "youdo": [_pw(4, 1, 3, miss=True), _pw(4, 2, 2, miss=True), _pw(5, 3, 2, here="red", there="yellow", what="counters"),
              _pw(4, 1, 3, here="on one plate", there="on the other plate", what="toy apples", miss=True)],
    "exit": [_pw(5, 2, 3, miss=True)],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Point to 1, 2, 3.", "Say the next number.", "Write 4."],
          point="Each number is 1 more than the one before. After 3 comes 4.", ell="Frame: “After 3 comes 4.”", tier2="Step along a floor number track: 1, 2, 3, 4.",
          watch="Saying 3 again. Response: “3 is here. What comes after 3?”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}],
          support=_S(["Make towers of 1, 2 and 3 cubes.", "Build the next tower: 1 more cube. Count: 4."], ["Point along the number track: 1, 2, 3.", "The next box is 4."],
                     "“After 3 comes 4. It is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [4], "marker": 3}, {"k": "cube", "towers": [1, 2, 3, 4]}])),
    _gd26(intro="In this box we color the triangles.", steps=["Look at each shape.", "Count the corners.", "Color the shapes with 3 corners."],
          point="A triangle has 3 sides and 3 corners. It is still a triangle when it is turned.", ell="Frame: “It has 3 corners. It is a triangle.”", tier2="Trace each shape with a finger.",
          watch="Missing the upside-down triangle. Response: “Count its corners: 3. It is a triangle too.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", {"name": "triangle", "rotate": 180}], "show": ["vertices"]}],
          support=_S(["Hold a real triangle and a circle.", "Feel the corners: the triangle has 3, the circle has none.", "Turn the triangle over: still 3 corners."],
                     ["Put a dot on each corner in the picture.", "3 dots: a triangle. Color it."], "“3 sides, 3 corners: a triangle.”",
                     [{"k": "shapes2d", "shapes": ["triangle", "circle", {"name": "triangle", "rotate": 180}], "show": ["vertices"]}])),
    _gd26(intro="In this box we find the cat on the box.", steps=["Look at both pictures.", "Find the cat on top of the box.", "Circle it."],
          point="On means on top of. In means inside.", ell="Frame: “The cat is on the box.”", tier2="Put a toy on a real box, then in it.",
          watch="Circling the cat in the box. Response: “Is the cat on top or inside?”", tools=[{"k": "position", "obj": "teddy", "label": "Position: on, in"}],
          support=_S(["Put a toy on a box. Say “on”.", "Put the toy in the box. Say “in”."], ["Point to the top of the box in each picture.", "Circle the cat on top."],
                     "“On is on top. In is inside.”", [{"k": "position", "obj": "teddy", "label": "Position: on, in"}])),
    _gd26(intro="In this box we find the empty cup.", steps=["Look at both cups.", "Find the cup with nothing inside.", "Circle it."],
          point="Empty means nothing is inside. Full means it is filled to the top.", ell="Frame: “This cup is empty.”", tier2="Show a real full cup and an empty cup.",
          watch="Circling the full cup. Response: “Is there water inside? Empty has none.”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Fill a cup with water to the top: full.", "Pour it all out: empty."], ["Point to the water in each cup.", "No water: empty. Circle it."],
                     "“Full is to the top. Empty has nothing in it.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_F = "frog"
set_best(L, {
    "warm": [
        [b.NT(1, 5, marker=3, hide=[4]), b.CT(1, 2, 3, 4), b.FG(3)],
        [b.S2("triangle", "circle", {"name": "triangle", "rotate": 180}, show=["vertices"]), b.PB(["triangle"]), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"])],
        [b.POS("teddy"), b.PS("table", [["cat", "on", "box"]], ask="on")],
        [b.JUG(1, 0), b.POUR(["cup", "cup"], [1, 0], ask="empty")],
    ],
    "prereq": [
        [b.CM(5, "frog", "scatter"), b.CN(5, color="red"), b.FV(5)],
        [b.FD(4, "dice"), b.DC(4, flash=2), b.NC(3, 5)],
    ],
    "ido": [b.PWB(5, 4, _F), b.PWB(5, 3, _F)],
    "wedo": [b.PWB(5, 0, _F), b.PWB(5, 1, _F), b.PWB(4, 3, _F), [b.CT(2, 2), b.PW(4, [2, 2]), b.MAT(4, [2, 2], kind="cube")]],
    "youdo": [b.PWB(4, 1, _F, q=True), b.PWB(4, 2, _F, q=True), b.PWB(5, 3), b.PWB(4, 1, "apple", q=True)],
    "exit": [b.PWB(5, 2, _F, q=True)],
})
set_support_tools(L, {
    "warm": [(b.CT(1, 2, 3, 4), b.NT(1, 5, marker=3, hide=[4])), (b.PB(["triangle"]), b.S2("triangle", "circle", {"name": "triangle", "rotate": 180}, show=["vertices"])),
             (b.PS("table", [["cat", "on", "box"], ["cat", "in", "box"]], ask="on"), b.POS("teddy")), (b.POUR(["cup"], [1], ask="empty"), b.JUG(1, 0))],
    "prereq": [(b.CM(5, "frog", "scatter"), b.FV(5)), (b.FD(4, "dice"), b.NC(3, 5))],
    "ido": [b.PWS(5, 4, _F), b.PWS(5, 3, _F)],
    "wedo": [b.PWS(5, 0, _F), b.PWS(5, 1, _F), b.PWS(4, 3, _F), (b.CT(2, 2), b.PW(4, [2, 2]))],
    "youdo": [b.PWS(4, 1, _F), b.PWS(4, 2, _F), b.PWS(5, 3), b.PWS(4, 1, "apple")],
    "exit": [b.PWS(5, 2, _F)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 3, 'hide': [4]}),
        dict(mode='point', prompt='Point to the triangles.', correct_when='Points to the 1st and 3rd shapes', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', {'name': 'triangle', 'rotate': 180}], 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the cat on the box.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right', tool={'k': 'position', 'obj': 'teddy', 'hide': True}),
        dict(mode='point', prompt='Point to the empty cup.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty cup (on the right)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to and count the frogs.', correct_when='Points to 5', tool={'k': 'countmat', 'n': 5, 'kind': 'frog', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4', tool={'k': 'dotcards', 'n': 4, 'flash': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many frogs on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 on the log, 1 in the pool. “4 is a part and 1 is a part. The whole ...', tool={'k': 'partmat', 'whole': 5, 'parts': [4, 1], 'start': 'whole', 'kind': 'frog'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 on the log, 2 in the pool. “3 is a part and 2 is a part. The whole ...', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole', 'kind': 'frog'}),
    ],
    "wedo": [
        dict(mode='say', prompt='How many are on the log and in the pool?', frame='___ on the log and ___ in the pool. The whole is 5.', correct_when='Points to it and says it (or points while the adult says it): “0 is a part and 5 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [0, 5], 'start': 'whole', 'kind': 'frog'}),
        dict(mode='say', prompt='How many are on the log and in the pool?', frame='___ on the log and ___ in the pool. The whole is 5.', correct_when='Points to it and says it (or points while the adult says it): “1 is a part and 4 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [1, 4], 'start': 'whole', 'kind': 'frog'}),
        dict(mode='say', prompt='How many are on the log and in the pool?', frame='___ on the log and ___ in the pool. The whole is 4.', correct_when='Points to it and says it (or points while the adult says it): “3 is a part and 1 is a part. The whole is 4.”', tool={'k': 'partmat', 'whole': 4, 'parts': [3, 1], 'start': 'whole', 'kind': 'frog'}),
        dict(mode='build', prompt='Build a tower of 4, then use 2 colors.', correct_when='Builds it: 2 and 2, 1 and 3, 3 and 1: all make 4', tool={'k': 'cube', 'towers': [2, 2]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many frogs.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'partmat', 'whole': 4, 'parts': [1, 3], 'start': 'whole', 'kind': 'frog', 'hide': 'part'}),
        dict(mode='build', prompt='Use counters on the mat to show the frogs in the pool.', correct_when='Builds it: 2 frogs drawn in the pool (2 and 2 make 4)', tool={'k': 'partmat', 'whole': 4, 'parts': [2, 2], 'start': 'whole', 'kind': 'frog', 'hide': 'part'}),
        dict(mode='build', prompt='Use counters on the mat to show the five frame red and yellow.', correct_when='Builds it: any 2 parts of 5, e.g. 3 red and 2 yellow', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole'}),
        dict(mode='build', prompt='Use counters on the mat to show the other part.', correct_when='Builds it: 3 apples on the empty plate (1 and 3 make 4)', tool={'k': 'partmat', 'whole': 4, 'parts': [1, 3], 'start': 'whole', 'kind': 'apple', 'hide': 'part'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. “2 is a part and 3 is a part. The whole is 5.”', tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'whole', 'kind': 'frog', 'hide': 'part'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
_NC5 = lambda: numcards([1, 2, 3, 4, 5], w=56, h=66, fs=44, gap=12)
# decision 7: a partly worked We Do 1 (the I Do 1 type): the frogs on the log are counted; students count the pool and say the stem
add_problem(L, "wedo", dict(prompt="How many frogs are on the log? How many are in the pool?", svg=LP(2, 3, s=52, W=380, H=230),
                            work=_fr("On the log: 2. In the pool: ___"), a="3 in the pool. “2 is a part and 3 is a part. The whole is 5.”",
                            notes="Partly worked: the frogs on the log are already counted (2). Students count the frogs in the pool and say the stem."),
            dict(intro="In this problem we finish the last step.", point="5 is made of 2 and 3. The log part is counted: 2. The pool part is 3.",
                 steps=["Read the first line: on the log, 2.", "Count the frogs in the pool: 1, 2, 3.", "Say the stem."],
                 say="“2 are on the log. We counted them. How many are in the pool? Say the stem.”", student="“2 is a part and 3 is a part. The whole is 5.”",
                 ell="One hand for each part, both hands for the whole.", tier2="Real frogs and a five frame: 2 red, 3 yellow.",
                 watch="Saying 5 are in the pool. Response: “5 is all the frogs. Count only the pool.”",
                 stuck="Reteach the prerequisite: count to 5 with one touch for each frog. Put a counter on each frog as you count.", tools=PW(5, 2, 3)),
            _pw(5, 2, 3), best=b.PWB(5, 2, _F), tools=b.PWS(5, 2, _F),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many are in the pool on your fingers.', choices=[2, 3, 4], answer=3,
                          correct_when='Shows 3 (fingers or the 3 card): “2 is a part and 3 is a part. The whole is 5.”',
                          tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'whole', 'kind': 'frog'}), at=0)
# decision 7: 3 ★ problems of one type in a row (count the frogs in one place, circle the number): pool, a new log, a new pool
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Count the frogs on the log. Circle the number.",
                             svg=side(log_pond(4, 1, s=52, W=380, H=210), _NC5(), gap=40), a="4"),
            dict(intro="5 frogs. How many are on the log?", steps=["Look at the log.", "Count: 1, 2, 3, 4.", "Circle 4."],
                 point="★ The log is one part: 4 frogs.", ell="Frame: “4 is a part.”", tier2="Put a counter on each frog on the log.",
                 tell="“Count only the log.”", watch="Circling 1. Response: “That is the pool. We want the log.”",
                 stuck="Reteach the prerequisite: count to 5 with one touch for each frog. Put a counter on each frog as you count.", tools=PW(5, 4, 1)),
            _pw(5, 4, 1), best=b.PWB(5, 4, _F), tools=b.PWS(5, 4, _F),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many frogs are on the log.', choices=[3, 4, 5], answer=4,
                          correct_when='Points to or taps 4: 4', tool={'k': 'partmat', 'whole': 5, 'parts': [4, 1], 'start': 'whole', 'kind': 'frog'}), at=1)
add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Count the frogs in the pool. Circle the number.",
                             svg=side(log_pond(3, 2, s=52, W=380, H=210), _NC5(), gap=40), a="2"),
            dict(intro="5 frogs. How many are in the pool?", steps=["Look at the pool.", "Count: 1, 2.", "Circle 2."],
                 point="★ The pool is one part: 2 frogs.", ell="Frame: “2 is a part.”", tier2="Put a counter on each frog in the pool.",
                 tell="“Count only the pool.”", watch="Circling 3. Response: “That is the log. We want the pool.”",
                 stuck="Reteach the prerequisite: on and in. Put a toy frog on a box, then in a cup.", tools=PW(5, 3, 2)),
            _pw(5, 3, 2), best=b.PWB(5, 3, _F), tools=b.PWS(5, 3, _F),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many frogs are in the pool.', choices=[1, 2, 3], answer=2,
                          correct_when='Points to or taps 2: 2', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole', 'kind': 'frog'}), at=2)
set_stars(L["youdo"][3], 2)     # "The whole is 4. Draw the frogs in the pool." (a missing part) follows as ★★
_C = "Reteach the prerequisite: count to 5 with one touch for each frog. Put a counter on each frog as you count."
_P2 = "Reteach the prerequisite: part and whole. Put 5 frogs in a line. Cover some with your hand: a part. Lift your hand: the whole."
_O = "Reteach the prerequisite: count on from a part. Hold up 2 fingers and count on to 4: 3, 4."
fill_teacher(L, {
    "prereq": [(None, _C), (None, None)],
    "ido": [(None, _C), (None, _P2)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: 0 means none. Show an empty log: 0 frogs."), (None, _C), (None, _P2),
             (None, "Reteach the prerequisite: build a tower of 4 cubes. Count the cubes: 1, 2, 3, 4.")],
    "youdo": [(None, _C), (None, _C), (None, _C), (None, _O), (None, "Reteach the prerequisite: 2 colors show 2 parts. Put 3 red and 2 yellow counters in a line."), (None, _O)],
    "exit": [("“Count the frogs on the log. How many are in the pool?”", "Reteach the prerequisite: count on from 2 to 5 with fingers: 3, 4, 5.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the ★ "Count the frogs. Circle the number." problems
