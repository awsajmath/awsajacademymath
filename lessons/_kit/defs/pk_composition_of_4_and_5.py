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
        vocab=[("part", "some of them"), ("whole", "all of them"), ("altogether", "all of them counted")],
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
        dict(wide=True, prompt="There are 5 frogs. 2 are on the log. How many are in the pool?", svg=side(log_pond(2, 0, s=56, W=380, H=230), ff2(2, 0, s=70), gap=40), work="",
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
    words=["<b>part</b> = some of them", "<b>whole</b> = all of them", "<b>altogether</b> = all of them counted"],
    tw=["“How many frogs are on the log? In the pool?”", "“What is the whole?”", "“Can you find another way?”"],
    routine="Count the whole, count each part, show it on the five frame, say the stem, count the whole again.",
    ido_route=["5 frogs: 4 on the log and 1 in the pool.", "1 more jumps in: 3 and 2. Still 5."],
    ido_watch=["<b>Says the part is the whole:</b> “That is one part. How many altogether?”"],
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
                       ell="Pre-teach 3 words: part (one hand), whole (both hands together), altogether (sweep over all).",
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
            tools=PW(5, 4, 1), point="5 is made of 4 and 1. The log is one part, the pool is the other; all the frogs are the whole.", say="“How many on the log? In the pool? How many altogether?”",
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
            tell="“4 frogs altogether.”", watch="Drawing 4 in the pool. Response: “4 is the whole, all the frogs. Count all the frogs.”"),
        _gd(intro="Color the five frame red and yellow.", steps=["Color some boxes red.", "Color the rest yellow.", "Say the parts."],
            tools=PW(5, 3, 2), point="★★ Make your own 2 parts of 5: each color is a part; the full five frame is the whole.", ell="Frame: “___ is a part and ___ is a part.”", tier2="Flip real counters on a five frame first.",
            tell="“Color every box. Use 2 colors.”", watch="Leaving boxes empty. Response: “The whole is 5. Color all 5.”"),
        _gd(intro="The whole is 4. 1 apple is a part.", steps=["Count the apple: 1.", "Count on to 4: 2, 3, 4.", "Draw 3 apples."],
            tools=PW(4, 1, 3), point="★★★ 1 is a part. 3 more make 4, so the other part is 3.", ell="Frame: “If 1 is a part, the other part is 3.”", tier2="Use 4 counters on 2 plates.",
            tell="“4 apples altogether.”", watch="Drawing 4 apples. Response: “4 is the whole. Count both plates.”", reveals="Finds a missing part. Skip if overloaded."),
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
