"""PK4 · Composition (WRM Reception Spring Block 1 Step 7).
Sources: the teaching slides (what do you see? how do you see it? pea pods, tomatoes, apples, pears and plums in groups:
“I can see ...”), the step page (notes and guidance, key questions, sentence stems: the whole is ___, ___ is a part and
___ is a part; adult-led learning: photos of objects in groups, Room on the Broom potion with 5 bean bags in and out of
a cauldron, two-color butter beans shaken and dropped, dabbed dot pictures) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcard, numcards, loop_around, dice, drawbox, INK
from defs._pk_b3 import V, opts, shape, dish, dplate, two_groups, counters2, bucket_in, RED, YEL, PAPER
from defs._w07_k import _w
import svg


def _rings(n, s=70, gap=18):
    """n empty circles to color (parts)."""
    return svg._svg(8 + n * (s + gap) - gap, s + 8, "".join(f'<circle cx="{4+s/2+i*(s+gap)}" cy="{4+s/2}" r="{s*0.44}" fill="white" stroke="{INK}" stroke-width="2.6"/>' for i in range(n)))


def _loops(a, b, kind, s=64):
    """two groups, each with a loop round it (the parts)."""
    from defs._pk_a import grid_of
    return side(loop_around(grid_of(kind, a, per=a if a < 4 else 2, s=s, gap=10)), loop_around(grid_of(kind, b, per=b if b < 4 else 2, s=s, gap=10)), gap=40)


L = dict(
    id="PK_Composition", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "dots"],
    grade="PK4",
    title="Composition",
    ican="I can see the parts that make a whole.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Spring Block 1 · Step 7",
    warm_domains=["Number", "Shapes"],
    prereq=[
        dict(q=f'Show how many dots. Do not count.{V(dplate(3, s=150))}', a="3", slide="Show how many dots. Do not count."),
        dict(q=f'Count the apples.{V(line_of("apple", 5, s=62, gap=18))}', a="5", slide="Count the apples."),
    ],
    intro=dict(
        vocab=[("whole", "all of them together"), ("part", "some of the whole"), ("altogether", "all together")],
        svg=_loops(2, 3, "apple"),
        rule="A whole is made of parts.",
        stem="The whole is ___. ___ is a part and ___ is a part.",
    ),
    ido=[
        dict(prompt="Find the parts. The whole is 5.", svg=_loops(2, 3, "apple", s=80),
             a="2 is a part and 3 is a part. The whole is 5.",
             notes="SHOW the apples. ASK: 'What do you see? How do you see it?' SAY: 'I see 2 here and 3 here.' Draw a loop round each group. "
                   "Count all: 'The whole is 5.' All say: 'The whole is 5. 2 is a part and 3 is a part.'"),
        dict(prompt="Find the parts. The whole is 4.", svg=_loops(1, 3, "pear", s=80),
             a="1 is a part and 3 is a part. The whole is 4.",
             notes="SHOW the pears. ASK: 'How do you see it?' SAY: 'I see 1 and 3.' Loop each group. "
                   "SAY: 'There are 4 altogether. The whole is 4.'"),
    ],
    wedo=[
        dict(prompt="Count the bean bags in and out.", svg=bucket_in(3, 2),
             a="3 in and 2 out. The whole is 5.",
             notes="Read Room on the Broom. Children throw 5 bean bag 'ingredients' at the cauldron (a bucket). Count in: 3. Count out: 2. "
                   "ASK: 'Do we still have 5?' All say: 'The whole is 5. 3 is a part and 2 is a part.'"),
        dict(prompt="Shake and drop 5 beans. Find the parts.", svg=counters2([RED, RED, RED, RED, YEL], s=70),
             a="4 red and 1 yellow. The whole is 5.",
             notes="Shake 5 two-color beans (or counters) in a cup and drop them. ASK: 'How many red? How many yellow?' "
                   "Frame: '4 is a part and 1 is a part.' Drop again: new parts, the whole is still 5."),
        dict(prompt="Find 3 parts. The whole is 5.", svg=side(loop_around(line_of("plum", 2, s=64, gap=10)), loop_around(line_of("plum", 2, s=64, gap=10)), loop_around(line_of("plum", 1, s=64)), gap=24),
             a="2, 2 and 1. The whole is 5.",
             notes="SHOW the plums. ASK: 'How do you see it?' Loop 3 groups. SAY: '2 is a part, 2 is a part and 1 is a part. The whole is 5.'"),
        dict(prompt="Find the parts. Is 0 a part?", svg=side(dish(4, "date", s=58, W=280, H=150), dish(0, W=200, H=150), gap=30),
             a="4 is a part and 0 is a part. The whole is 4.",
             notes="Put 4 dates on one plate and none on the other. ASK: 'How many here? And here?' SAY: '4 is a part and 0 is a part. The whole is 4.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the whole. Circle the number.", svg=stack(_loops(3, 2, "apple", s=56), numcards([3, 4, 5], w=56, h=70, fs=50, gap=14, write=False), gap=20),
             a="5"),
        dict(stars=1, prompt="Draw a loop round each part.", svg=two_groups("duck", 2, 2, s=60, gap=70), a="a loop round each group of 2"),
        dict(stars=2, prompt="Color 2 red. Color 3 yellow.", svg=_rings(5, s=62, gap=14), a="2 red and 3 yellow; the whole is 5"),
        dict(stars=3, prompt="Draw the other part. Make 5.", svg=dish(3, "date", s=54, W=330, H=170), a="2 dates drawn (3 and 2 make 5)"),
    ],
    exit=[
        dict(wide=True, prompt="Show the parts of 5.", svg=line_of("counter", 5, s=80, gap=30), work="",
             a="any 2 parts, for example 3 and 2: “The whole is 5. 3 is a part and 2 is a part.” Moved: still 5."),
    ],
)
L["youdo"][1]["svg"] = _w(L["youdo"][1]["svg"])
L["youdo"][2]["svg"] = _w(L["youdo"][2]["svg"])
L["youdo"][3]["svg"] = _w(L["youdo"][3]["svg"])
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the 0.{V(numcards([3, 0, 1], w=76, h=94, fs=66, gap=32, write=False))}', a="0 (in the middle)", slide="Circle the 0.", strand="Number", when="last week", calc=False),
    dict(q=f'Circle the rectangle.{V(opts(shape("square", 80), shape("rect", 90), shape("circle", 80)))}', a="the rectangle (in the middle)",
         slide="Circle the rectangle.", strand="Shapes", when="last month", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will find the parts that make a whole."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 7 · Composition"
L["guide_url"] = "https://drive.google.com/file/d/1_yrfPmv94ls31W9116AiMX16WKi9Fm4X/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A whole is made of smaller parts, and the same whole can look different: “The whole is ___. ___ is a part and ___ is a part.”</p>
<div class="dnm"><b>Do not miss:</b> when the parts move, the whole stays the same.</div>
<h4>Key model</h4><p>Real objects in 2 groups; draw or place a loop round each part.</p>
<h4>Avoid</h4><p>Number sentences and the + sign. Counting from 1 every time.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: 0, the rectangle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Flash 3 dots: “How many? Do not count.”</li><li>Count 5 apples.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot subitise small amounts, go back to Step 3 dot plates, 1 to 3 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of them together</li><li><b>part</b> = some of the whole</li><li><b>altogether</b> = all together</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“What is the whole?”</li><li>“What are the parts?”</li></ul>
<h4>Resources</h4><p>Real fruit or toys, hoops or string loops, 5 bean bags and a bucket (cauldron), two-color beans or counters in a cup, dabbers and paper, Room on the Broom (book).</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>5 apples: 2 and 3.</li><li>4 pears: 1 and 3.</li><li>Loop each part, say the stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Names only one part:</b> “That is one part. What is the other part?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Bean bags in and out of the cauldron, shake and drop 5 beans, 3 parts of 5, a part of 0.</p>
<h4>Watch for</h4><ul><li><b>Thinks the whole changes when parts move:</b> “Count them all. Still 5.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Counters on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: count the whole, loop the parts. Leave drawing the other part (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, on the carpet)</h4><ul><li>5 counters: child splits them and says “The whole is 5. ___ is a part and ___ is a part.”</li><li>Move them: “Is it still 5?” Yes.</li></ul>
<h4>Show call</h4><p>Drop 5 bean bags at the bucket. “How many in? How many out? Still 5?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The whole is ___.” “___ is a part and ___ is a part.”</p><h4>Support</h4><p>Real counters to move into 2 groups.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: “Zero is round.”; count the sides.")
for p, g in zip(L["prereq"], [
    _gd(intro="We see how many dots.", steps=["Look at the plate.", "Show fingers.", "Say: “3.”"],
        tools=[{"k": "dots", "n": 3}],
        point="We can see 3 without counting: 3 dots make a triangle shape.", say="“How many? Do not count. How did you see it?”", ell="Frame: “I can see 3.”",
        tier2="Flash a real dot plate.", watch="Counting each dot. Response: “Just look. What shape do the dots make? A triangle is 3.”",
        stuck="Gate: if subitising to 3 is not secure, flash dot plates 1 to 3 first."),
    _gd(intro="We count the apples.", steps=["Touch each apple.", "Say one number for each.", "Say the last number: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}],
        point="Count 5 objects: one number for each apple. The last number is how many.", say="“How many apples? How do you know?”", ell="Frame: “There are 5 apples.”",
        tier2="Put a counter on each apple.", watch="Missing one. Response: “Put a counter on each one as you count. Is every apple covered?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A whole is made of parts.",
                       ell="Pre-teach 3 words: whole (arms in a big circle), part (one hand), altogether (clap hands together).",
                       student="“The whole is ___. ___ is a part and ___ is a part.” Rehearse: choral, partner, on your own.",
                       tier2="Move real objects into 2 hoops.")
for p, g in zip(L["ido"], [
    _gd(intro="We find the parts of 5.",
        steps=["Look at the apples.", "Loop 2. Loop 3.", "Count all: 5.", "Say the stem."],
        tools=[{"k": "tenframe", "count": 5}, {"k": "counters", "n": 5, "color": "red"}],
        point="5 is made of 2 and 3. The parts are the small groups; together they are the whole.", say="“How do you see it? What are the parts? What is the whole?”", student="“The whole is 5. 2 is a part and 3 is a part.”",
        ell="Point to each part as you say it.", tier2="Move real apples into 2 hoops.",
        watch="Saying only “3”. Response: “That is one part. What is the other part? Both parts make the whole.”"),
    _gd(intro="We find the parts of 4.",
        steps=["Look at the pears.", "Loop 1. Loop 3.", "Say: “The whole is 4.”"],
        tools=[{"k": "tenframe", "count": 4}],
        point="4 is made of 1 and 3. The whole is all of them together.", say="“What is the whole? How do you know?”", student="“1 is a part and 3 is a part.”",
        ell="Frame: “I see ___ and ___.”", tier2="Use real objects.",
        watch="Counting the whole as 3. Response: “3 is one part. The whole is all of them. Count all of them.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We count the bean bags in and out.",
        steps=["Count the bean bags in: 3.", "Count the bean bags out: 2.", "Count all: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}],
        point="In and out are the parts; all 5 bean bags are the whole. Throwing does not change the whole.", say="“Do we still have 5? How do you know?”", student="“3 is a part and 2 is a part.”",
        ell="Gesture in and out.", tier2="Collect the bean bags into 2 piles.",
        watch="Counting only the ones in. Response: “The ones out are a part too. What about them?”"),
    _gd(intro="We drop 5 beans and find the parts.",
        steps=["Shake and drop.", "Count the red: 4.", "Count the yellow: 1.", "Say: “The whole is 5.”"],
        tools=[{"k": "counters", "n": 5}],
        point="Colors show the parts: 4 red and 1 yellow. All the beans are still 5, the whole.", say="“How many red? How many yellow? How many altogether?”", student="“4 is a part and 1 is a part.”",
        ell="Frame: “___ red and ___ yellow.”", tier2="Sort the beans into 2 lines.",
        watch="Thinking the whole changed. Response: “We only dropped them. Count them all. Still 5.”"),
    _gd(intro="We find 3 parts.",
        steps=["Loop 2.", "Loop 2.", "Loop 1.", "Say: “The whole is 5.”"],
        tools=[{"k": "counters", "n": 5}],
        point="A whole can have 3 parts: 2, 2 and 1 make 5.", say="“How many parts? Is the whole still 5? How do you know?”", student="“2, 2 and 1.”",
        ell="Count the parts on fingers.", tier2="Use 3 hoops.",
        watch="Looping all 5 together. Response: “That is the whole. Make smaller groups for the parts.”"),
    _gd(intro="We find a part of 0.",
        steps=["Count the dates: 4.", "Look at the empty plate: 0.", "Say: “4 is a part and 0 is a part.”"],
        tools=[{"k": "tenframe", "count": 4}],
        point="0 can be a part. One plate has 4, one has 0. The whole is still 4.", say="“How many on this plate? Is it still a part? Why?”", student="“0 is a part.”",
        ell="Frame: “___ is a part and 0 is a part.”", tier2="Move real dates between 2 plates.",
        watch="Saying there is only 1 part. Response: “This plate has 0. It is still a part, with none on it.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the whole.",
        steps=["Count the first part: 3.", "Count on the next part: 4, 5.", "Circle 5."],
        tools=[{"k": "tenframe", "count": 5}],
        point="The whole is both parts together: count all the apples.", ell="Frame: “The whole is 5.”", tier2="Put a counter on each apple.",
        tell="“Count both parts.”", watch="Circling 3. Response: “3 is one part. The whole is all the apples. Count all.”"),
    _gd(intro="In this problem we show the parts.",
        steps=["Find one group.", "Draw a loop round it.", "Draw a loop round the other group."],
        tools=[{"k": "counters", "n": 4}],
        point="A loop shows a part: each group of 2 is a part. Together they make the whole.", ell="Frame: “2 is a part and 2 is a part.”", tier2="Trace the loop with a finger first.",
        tell="“One loop for each part.”", watch="One loop round all. Response: “One loop round all is the whole. Make 2 loops for the parts.”"),
    _gd(intro="In this problem we color the parts.",
        steps=["Color 2 circles red.", "Color 3 circles yellow.", "Say: “The whole is 5.”"],
        tools=[{"k": "counters", "n": 5}],
        point="★★ Colors show 2 parts of 5: 2 red and 3 yellow. All 5 is the whole.", ell="Frame: “2 is a part and 3 is a part.”", tier2="Put real red and yellow counters on first.",
        tell="“Count as you color.”", watch="Coloring 3 red. Response: “Count the red: is it 2? Red is one part.”"),
    _gd(intro="In this problem we draw the other part.",
        steps=["Count the dates: 3.", "Draw dates and count on: 4, 5.", "Stop at 5."],
        tools=[{"k": "tenframe", "count": 3}],
        point="★★★ 3 is a part. 2 more make 5, so the other part is 2.", ell="Frame: “If 3 is a part, the other part is ___.”", tier2="Use counters to make 5 first.",
        tell="“Stop at 5.”", watch="Drawing 5 more. Response: “5 is the whole, all the dates. Count all of them. Stop at 5.”",
        reveals="Finds a missing part of 5."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Show the parts of 5.",
        steps=["Split the 5 counters into 2 groups.", "Say: “The whole is 5. ___ is a part and ___ is a part.”", "Move them. Ask: “Still 5?”"],
        tools=[{"k": "counters", "n": 5}],
        point="See a whole and 2 parts; the whole stays the same when the parts change.", reveals="Names both parts and keeps the whole at 5.",
        ell="Frame: “The whole is ___.”", tier2="Let the child use 2 hoops.",
        watch="Naming only one part. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], _E[1], w.full("cup", "full", when="last term")])
