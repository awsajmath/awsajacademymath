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
    """two groups, each with a loop around it (the parts)."""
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
        vocab=[("whole", "all of them together"), ("part", "some of the whole"), ("in all", "count all of them")],
        svg=_loops(2, 3, "apple"),
        rule="A whole is made of parts.",
        stem="The whole is ___. ___ is a part and ___ is a part.",
    ),
    ido=[
        dict(prompt="Find the parts. The whole is 5.", svg=_loops(2, 3, "apple", s=80),
             a="2 is a part and 3 is a part. The whole is 5.",
             notes="SHOW the apples. ASK: 'What do you see? How do you see it?' SAY: 'I see 2 here and 3 here.' Draw a loop around each group. "
                   "Count all: 'The whole is 5.' All say: 'The whole is 5. 2 is a part and 3 is a part.'"),
        dict(prompt="Find the parts. The whole is 4.", svg=_loops(1, 3, "pear", s=80),
             a="1 is a part and 3 is a part. The whole is 4.",
             notes="SHOW the pears. ASK: 'How do you see it?' SAY: 'I see 1 and 3.' Loop each group. "
                   "SAY: 'There are 4 in all. The whole is 4.'"),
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
        dict(stars=1, prompt="Count the whole. Circle the number.", svg=stack(_loops(1, 2, "apple", s=56), numcards([2, 3, 4], w=56, h=70, fs=50, gap=14, write=False), gap=20),
             a="3"),
        dict(stars=1, prompt="Draw a loop around each part.", svg=two_groups("duck", 2, 2, s=60, gap=70), a="a loop around each group of 2"),
        dict(stars=2, prompt="Color 1 red. Color 4 yellow.", svg=_rings(5, s=62, gap=14), a="1 red and 4 yellow; the whole is 5"),
        dict(stars=3, prompt="Draw the other part. Make 5.", svg=dish(1, "date", s=54, W=330, H=170), a="4 dates drawn (1 and 4 make 5)"),
    ],
    exit=[
        dict(wide=True, prompt="Show 2 parts of 5. Color some red. Color the rest yellow.", svg=_rings(5, s=80, gap=24), work="",
             a="any 2 parts, for example 3 red and 2 yellow: “The whole is 5. 3 is a part and 2 is a part.”"),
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
<h4>Key model</h4><p>Real objects in 2 groups; draw or place a loop around each part.</p>
<h4>Avoid</h4><p>Number sentences and the + sign. Counting from 1 every time.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: 0, the rectangle.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Flash 3 dots: “How many? Do not count.”</li><li>Count 5 apples.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot subitize small amounts, go back to Step 3 dot plates, 1 to 3 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of them together</li><li><b>part</b> = some of the whole</li><li><b>in all</b> = count all of them</li></ul>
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
        stuck="Gate: if subitizing to 3 is not secure, flash dot plates 1 to 3 first."),
    _gd(intro="We count the apples.", steps=["Touch each apple.", "Say one number for each.", "Say the last number: 5."],
        tools=[{"k": "counters", "n": 5, "color": "red"}],
        point="Count 5 objects: one number for each apple. The last number is how many.", say="“How many apples? How do you know?”", ell="Frame: “There are 5 apples.”",
        tier2="Put a counter on each apple.", watch="Missing one. Response: “Put a counter on each one as you count. Is every apple covered?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A whole is made of parts.",
                       ell="Pre-teach 3 words: whole (arms in a big circle), part (one hand), in all (clap hands together).",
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
        point="Colors show the parts: 4 red and 1 yellow. All the beans are still 5, the whole.", say="“How many red? How many yellow? How many in all?”", student="“4 is a part and 1 is a part.”",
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
        steps=["Count the first part: 1.", "Count on the next part: 2, 3.", "Circle 3."],
        tools=[{"k": "tenframe", "count": 3}],
        point="The whole is both parts together: count all the apples.", ell="Frame: “The whole is 3.”", tier2="Put a counter on each apple.",
        tell="“Count both parts.”", watch="Circling 2. Response: “2 is one part. The whole is all the apples. Count all.”"),
    _gd(intro="In this problem we show the parts.",
        steps=["Find one group.", "Draw a loop around it.", "Draw a loop around the other group."],
        tools=[{"k": "counters", "n": 4}],
        point="A loop shows a part: each group of 2 is a part. Together they make the whole.", ell="Frame: “2 is a part and 2 is a part.”", tier2="Trace the loop with a finger first.",
        tell="“One loop for each part.”", watch="One loop around all. Response: “One loop around all is the whole. Make 2 loops for the parts.”"),
    _gd(intro="In this problem we color the parts.",
        steps=["Color 1 circle red.", "Color 4 circles yellow.", "Say: “The whole is 5.”"],
        tools=[{"k": "counters", "n": 5}],
        point="★★ Colors show 2 parts of 5: 1 red and 4 yellow. All 5 is the whole.", ell="Frame: “1 is a part and 4 is a part.”", tier2="Put real red and yellow counters on first.",
        tell="“Count as you color.”", watch="Coloring 2 red. Response: “Count the red: is it 1? Red is one part.”"),
    _gd(intro="In this problem we draw the other part.",
        steps=["Count the dates: 1.", "Draw dates and count on: 2, 3, 4, 5.", "Stop at 5."],
        tools=[{"k": "tenframe", "count": 1}],
        point="★★★ 1 is a part. 4 more make 5, so the other part is 4.", ell="Frame: “If 1 is a part, the other part is ___.”", tier2="Use counters to make 5 first.",
        tell="“Stop at 5.”", watch="Drawing 5 more. Response: “5 is the whole, all the dates. Count all of them. Stop at 5.”",
        reveals="Finds a missing part of 5."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Show the parts of 5.",
        steps=["Color some counters red.", "Color the rest yellow.", "Say: “The whole is 5. ___ is a part and ___ is a part.”", "With real counters: move them. Ask: “Still 5?”"],
        tools=[{"k": "counters", "n": 5}],
        point="See a whole and 2 parts; the whole stays the same when the parts change.", reveals="Names both parts and keeps the whole at 5.",
        ell="Frame: “The whole is ___.”", tier2="Let the child use 2 hoops.",
        watch="Naming only one part. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), _E[0], _E[1], w.full("cup", "full", when="last term")])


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


PW = lambda whole, *parts, **k: {"k": "partwhole", "whole": whole, "parts": list(parts), **k}
DC = lambda *parts: {"k": "dotcards", "n": sum(parts), "layout": "line", "parts": list(parts)}
HOOP = lambda a, b, w: _S([f"Put {w} counters on the table.", f"Move {a} into one hoop and {b} into the other.", f"Count all: {w}."],
                          [f"Draw {a} dots and {b} dots.", "Draw a loop around each group."], f"“The whole is {w}. {a} is a part and {b} is a part.”", [PW(w, a, b), DC(a, b)])
_add26(L, {
    "prereq": [
        (None, _S(["Flash a plate with 3 dots.", "Children show 3 fingers. Then check: touch and count."], ["Draw the 3 dots.", "Join them: a triangle shape is 3."],
                  "“3 dots make a triangle shape. I can see 3.”", [{"k": "dotcards", "n": 3, "flash": 1.5}, {"k": "fingers", "n": 3}])),
        (None, _S(["Put a counter on each apple.", "Count: 1 to 5."], ["Draw 5 dots.", "Check off each dot as you count."], "“The last number is how many: 5.”",
                  [{"k": "counters", "n": 5, "color": "red"}, {"k": "tenframe", "count": 5, "frames": 1}])),
    ],
    "ido": [
        (None, HOOP(2, 3, 5)),
        (None, HOOP(1, 3, 4)),
    ],
    "wedo": [
        (None, _S(["Throw 5 bean bags at a bucket.", "Make a pile of the ones in (3) and the ones out (2).", "Count all: 5."], ["Draw the bucket with 3 dots in it and 2 dots outside.", "Loop each part."],
                  "“3 in and 2 out. The whole is still 5.”", [PW(5, 3, 2), DC(3, 2)])),
        (None, _S(["Shake 5 two-color counters in a cup and drop them.", "Put the red in one line (4) and the yellow in another (1)."], ["Color 4 dots red and 1 dot yellow.", "Count all: 5."],
                  "“4 is a part and 1 is a part. The whole is 5.”", [{"k": "counters", "n": 5, "color": "red"}, PW(5, 4, 1), DC(4, 1)])),
        (None, _S(["Put 5 counters out.", "Make 3 groups: 2, 2 and 1.", "Count all: 5."], ["Draw 5 dots.", "Loop 2, loop 2, loop 1."],
                  "“2, 2 and 1 are the parts. The whole is 5.”", [PW(5, 2, 2, 1)])),
        (None, _S(["Put 4 dates on one plate and none on the other.", "Count each plate: 4 and 0."], ["Draw 2 plates: 4 dots and no dots.", "Write 4 and 0."],
                  "“4 is a part and 0 is a part. The whole is 4.”", [PW(4, 4, 0), {"k": "tenframe", "count": 4, "frames": 1}])),
    ],
    "youdo": [
        (None, _S(["Put 1 counter and 2 counters in 2 hoops.", "Count all: 1, 2, 3."], ["Draw 1 dot and 2 dots.", "Count all the dots: 3."],
                  "“1 and 2 make the whole: 3.”", [PW(3, 1, 2), DC(1, 2)])),
        (None, HOOP(2, 2, 4)),
        (None, _S(["Put 1 red and 4 yellow counters in a line.", "Count the red: 1. Count the yellow: 4. Count all: 5."], ["Color 1 circle red.", "Color 4 circles yellow."],
                  "“1 is a part and 4 is a part. The whole is 5.”", [PW(5, 1, 4), DC(1, 4)])),
        (None, _S(["Put 1 counter on a five frame.", "Add counters until it is full: 4 more.", "Count the new ones: 4."], ["Draw 1 date.", "Draw dates and count on: 2, 3, 4, 5. Stop at 5."],
                  "“1 is a part. The other part is 4. The whole is 5.”", [PW(5, 1, "?", answers=[4]), {"k": "tenframe", "count": 1, "frames": 1}])),
    ],
    "exit": [
        (None, _S(["Give the child 5 counters and 2 hoops.", "Move some into each hoop. Count each part.", "Move them again: still 5."], ["Draw 5 dots.", "Loop 2 parts."],
                  "“The whole is 5. ___ is a part and ___ is a part.”", [PW(5, 3, 2), {"k": "counters", "n": 5, "color": "red"}])),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count the dots.", steps=["Touch each dot.", "Count: 1 to 5.", "Say 5."],
          point="5 dots on a die: 4 corners and 1 in the middle. The last number is how many.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dice", "n": 1, "value": 5}],
          support=_S(["Put a counter on each dot.", "Count: 1 to 5."], ["Draw 5 dots like a die.", "Check off each dot as you count."],
                     "“4 corners and 1 in the middle: 5.”", [{"k": "dotcards", "n": 5}, {"k": "fingers", "n": 5}])),
    _gd26(intro="In this box we find 0.", steps=["Look at the 3 number cards.", "Find 0: none.", "Circle it."],
          point="0 means none: nothing is there.", ell="Frame: “This is 0. Zero means none.”", tier2="Show an empty plate: 0.",
          watch="Circling 1. Response: “1 is one thing. 0 is nothing.”", tools=[{"k": "numcards", "from": 0, "to": 3}],
          support=_S(["Put 3 counters on a plate. Take them all away.", "Now there are 0."], ["Draw an empty plate.", "Write 0 under it."],
                     "“None left: 0.”", [{"k": "numcards", "from": 0, "to": 3}, {"k": "tenframe", "count": 0, "frames": 1}])),
    _gd26(intro="In this box we find the rectangle.", steps=["Look at the 3 shapes.", "Find 4 sides: 2 long and 2 short.", "Circle the rectangle."],
          point="A rectangle has 4 straight sides: 2 long and 2 short. A square has 4 sides the same.", ell="Frame: “This is a rectangle.”", tier2="Trace each shape with a finger.",
          watch="Circling the square. Response: “Are all the sides the same? A rectangle has 2 long sides.”", tools=[{"k": "shapes2d", "shapes": ["square", "rectangle", "circle"], "hideNames": True}],
          support=_S(["Hold a square, a rectangle and a circle tile.", "Run a finger along the sides: long, short, long, short."], ["Draw a rectangle.", "Color the 2 long sides."],
                     "“2 long sides and 2 short sides: a rectangle.”", [{"k": "shapes2d", "shapes": ["square", "rectangle", "circle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the full cup.", steps=["Look at the 2 cups.", "Find the cup with water to the top.", "Circle it."],
          point="Full means it cannot hold any more: the water is at the top.", ell="Frame: “This cup is full.”", tier2="Show a real full cup and an empty cup.",
          watch="Circling the empty cup. Response: “Is the water at the top?”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
          support=_S(["Fill a real cup to the top.", "Pour it out: now it is empty."], ["Draw 2 cups.", "Color water to the top of one: full."],
                     "“Full: the water is at the top.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_M = lambda w, p, **k: b.MAT(w, p, **k)
_P = lambda w, p, **k: b.PW(w, p, **k)
_DL = lambda w, p: b.DC(w, "line", parts=list(p))
set_best(L, {
    "warm": [
        [b.DI(5), b.DC(5, "dice"), b.FD(5, "dice")],
        [b.NC(0, 3), b.FV(0), b.NT(0, 5, marker=0)],
        [b.S2("square", "rectangle", "circle", show=["sides"], hide=True), b.GB([[[0, 0], [4, 0], [4, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
        [b.JUG(1, 0), b.POUR(["cup", "cup"], [1, 0], ask="full")],
    ],
    "prereq": [
        [b.FD(3, "dice"), b.DC(3, "dice", flash=1.5), b.FG(3)],
        [b.CM(5, "apple", "line"), b.CN(5, color="red"), b.FV(5)],
    ],
    "ido": [
        [_M(5, [2, 3]), _P(5, [2, 3]), b.FV(2, 3)],
        [_M(4, [1, 3]), _P(4, [1, 3]), b.FV(1, 3)],
    ],
    "wedo": [
        [_M(5, [3, 2], kind="beanbag"), _P(5, [3, 2]), _DL(5, [3, 2])],
        [b.CN(5), _P(5, [4, 1]), b.FV(4, 1)],
        [_M(5, [2, 2, 1]), _P(5, [2, 2, 1]), b.CN(5)],
        [_M(4, [4, 0], kind="date"), _P(4, [4, 0]), b.FV(4)],
    ],
    "youdo": [
        [_P(3, [1, 2]), _M(3, [1, 2], start="parts"), b.FV(1, 2)],
        [_M(4, [2, 2]), _DL(4, [2, 2]), _P(4, [2, 2])],
        [b.FV(1, 4), _P(5, [1, 4]), b.CN(5)],
        [b.FV(1), _P(5, [1, "?"], answers=[4]), _M(5, [1, 4], hide="part")],
    ],
    "exit": [
        [_M(5, [3, 2]), _P(5, [3, 2]), b.FV(3, 2)],
    ],
})
set_support_tools(L, {
    "warm": [(b.CN(5, color="red"), b.DC(5, "dice")), (b.FV(0), b.NC(0, 3)), (b.PB(["square"]), b.S2("square", "rectangle", "circle", show=["sides"])),
             (b.POUR(["cup"], [1], ask="full"), b.JUG(1, 0))],
    "prereq": [(b.FD(3, "dice"), b.FG(3)), (b.CM(5, "apple", "line"), b.FV(5))],
    "ido": [(_M(5, [2, 3]), _DL(5, [2, 3])), (_M(4, [1, 3]), _DL(4, [1, 3]))],
    "wedo": [(_M(5, [3, 2], kind="beanbag"), _DL(5, [3, 2])), (b.CN(5), _DL(5, [4, 1])), (_M(5, [2, 2, 1]), _P(5, [2, 2, 1])), (_M(4, [4, 0], kind="date"), b.FV(4))],
    "youdo": [(_M(3, [1, 2]), _DL(3, [1, 2])), (_M(4, [2, 2]), _DL(4, [2, 2])), (b.CN(5), _DL(5, [1, 4])), (b.FV(1), _P(5, [1, "?"], answers=[4]))],
    "exit": [(_M(5, [3, 2]), _DL(5, [3, 2]))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='point', prompt='Point to the 0.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to 0 (in the middle)', tool={'k': 'numcards', 'from': 0, 'to': 3}),
        dict(mode='point', prompt='Point to the rectangle.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the rectangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'rectangle', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the full cup.', choices=['left', 'right'], answer='left', at='left', correct_when='Points to the full cup (on the left)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice', 'flash': 1.5}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'apple', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the parts.', correct_when='Points to 2 is a part and 3 is a part. The whole is 5.', tool={'k': 'partmat', 'whole': 5, 'parts': [2, 3], 'start': 'whole'}),
        dict(mode='point', prompt='Point to the parts.', correct_when='Points to 1 is a part and 3 is a part. The whole is 4.', tool={'k': 'partmat', 'whole': 4, 'parts': [1, 3], 'start': 'whole'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many bean bags are in the bucket.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 in and 2 out. The whole is 5.', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole', 'kind': 'beanbag'}),
        dict(mode='point', prompt='Point to the parts.', correct_when='Points to 4 red and 1 yellow. The whole is 5.', tool={'k': 'counters', 'n': 5}),
        dict(mode='point', prompt='Point to 3 parts.', correct_when='Points to 2, 2 and 1. The whole is 5.', tool={'k': 'partmat', 'whole': 5, 'parts': [2, 2, 1], 'start': 'whole'}),
        dict(mode='hold_up', card='yesno', prompt='Is 0 a part?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: 4 is a part and 0 is a part. The whole is 4.', tool={'k': 'partmat', 'whole': 4, 'parts': [4, 0], 'start': 'whole', 'kind': 'date'}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'partwhole', 'whole': 3, 'parts': [1, 2]}),
        dict(mode='point', prompt='Point to each part.', correct_when='Points to or traces a loop around each group of 2', tool={'k': 'partmat', 'whole': 4, 'parts': [2, 2], 'start': 'whole'}),
        dict(mode='build', prompt='Build 1 red and 4 yellow.', correct_when='Builds it: 1 red and 4 yellow; the whole is 5', tool={'k': 'tenframe', 'count': 1, 'count2': 4, 'five': True}),
        dict(mode='build', prompt='Use counters on the ten frame to show the other part.', correct_when='Builds it: 4 dates drawn (1 and 4 make 5)', tool={'k': 'tenframe', 'count': 1, 'five': True}),
    ],
    "exit": [
        dict(mode='build', prompt='Show the parts of 5.', correct_when='Builds it: any 2 parts, for example 3 and 2: “The whole is 5. 3 is a part and 2 is a part.”', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole'}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._pk_a import grid_of, loop_around, BLU  # noqa: E402
from defs._w07_k import _place, _size  # noqa: E402


def _counted(pic, xs, labels, fs=30):
    """the picture with numbers under it (x centers xs); a None label is a dashed ? box: the step children do."""
    w, h = _size(pic)
    body = _place(pic, 0, 0)
    for x, t in zip(xs, labels):
        if t is None:
            body += (f'<rect x="{x-22}" y="{h+6}" width="44" height="44" rx="8" fill="white" stroke="{BLU}" stroke-width="3" stroke-dasharray="7 5"/>'
                     f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">?</text>')
        else:
            body += f'<text x="{x}" y="{h+40}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="{BLU}" text-anchor="middle">{t}</text>'
    return svg._svg(w, h + 56, body)


# decision 7: a partly worked We Do 1 (the I Do type): the 2 parts are looped and the first part is counted (4); children count the other part
_w1 = _size(loop_around(grid_of("plum", 4, per=2, s=80, gap=10)))[0]
_w2 = _size(loop_around(grid_of("plum", 1, per=1, s=80, gap=10)))[0]
add_problem(L, "wedo", dict(prompt="Find the parts. The whole is 5.", svg=_counted(_loops(4, 1, "plum", s=80), [_w1 / 2, _w1 + 40 + _w2 / 2], ["4", None]),
                            a="4 is a part and 1 is a part. The whole is 5.",
                            notes="Partly worked: the 2 parts are looped and the first part is counted: 4. Children count the other part. "
                                  "SAY: 'The whole is 5. 4 is a part. How many in this part?' (1) All say: 'The whole is 5. 4 is a part and 1 is a part.'"),
            dict(intro="In this problem we finish the last step.", point="The whole is 5. One part is 4. Count the other part: 1. 4 and 1 make 5.",
                 steps=["The whole is 5 plums.", "Each part has a loop. This part is counted: 4.", "Children count the other part: 1."],
                 say="“The whole is 5. 4 is a part. How many in the other part?”", student="“4 is a part and 1 is a part.”",
                 ell="Frame: “___ is a part and ___ is a part.” One hand for each part.", tier2="Put 5 counters in 2 hoops: 4 and 1. Count each hoop.",
                 watch="Saying 5 (counts the whole). Response: “5 is the whole. Count only this loop: 1.”",
                 stuck="Reteach the prerequisite: count a small group: touch each one once and say one number for each. The last number is how many.",
                 tools=[PW(5, 4, 1), DC(4, 1)]),
            HOOP(4, 1, 5),
            best=[_M(5, [4, 1]), _P(5, [4, 1]), b.FV(4, 1)], tools=(_M(5, [4, 1]), _DL(5, [4, 1])),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show the other part on your fingers.', choices=[1, 2, 3], answer=1,
                          correct_when='Shows 1 (fingers or the 1 card): 4 is a part and 1 is a part. The whole is 5.', tool={'k': 'partwhole', 'whole': 5, 'parts': [4, 1]}),
            at=0)


# decision 7: 3 ★ problems of one type in a row: count the whole, circle the number (1 and 2, then 2 and 2, 3 and 2 new)
def _whole(a, c, kind, nums, at):
    w = a + c
    prob = dict(stars=1, prompt="Count the whole. Circle the number.", svg=stack(_loops(a, c, kind, s=56), numcards(nums, w=56, h=70, fs=50, gap=14, write=False), gap=20), a=f"{w}")
    note = dict(intro=f"In this problem we count 2 parts: {a} and {c}. How many in all?", point=f"★ {a} is a part and {c} is a part. Count all of them: the whole is {w}.",
                steps=[f"Count this part: {a}.", f"Count that part: {c}.", f"Count all: {w}.", f"Circle {w}."],
                tell="“Count all of them.”", ell=f"Frame: “The whole is {w}.”", tier2="Put a counter on each one, then count the counters.",
                watch=f"Circling {max(a, c)} (one part). Response: “That is one part. The whole is all of them.”",
                stuck="Reteach the prerequisite: count a small group: touch each one once and say one number for each. The last number is how many.",
                tools=[PW(w, a, c), DC(a, c)])
    add_problem(L, "youdo", prob, note, HOOP(a, c, w), best=[_P(w, [a, c]), _M(w, [a, c], start="parts"), b.FV(a, c)], tools=(_M(w, [a, c]), _DL(w, [a, c])),
                nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=list(nums), answer=w,
                              correct_when=f'Points to or taps {w}: {w}', tool={'k': 'partwhole', 'whole': w, 'parts': [a, c]}),
                at=at)


_whole(2, 2, "pear", [3, 4, 5], 1)
_whole(3, 2, "plum", [4, 5, 6], 2)
# PK4 sheet page 2 holds 2 You Do problems beside the exit ticket: the first 2 ★ are on the sheet, the third ★ starts Extra Practice
_C = "Reteach the prerequisite: count a small group: touch each one once and say one number for each. The last number is how many."
_S3 = "Reteach the prerequisite: see small groups without counting: flash 1, 2 and 3 dots on dice cards. Say how many."
_Z = "Reteach the prerequisite: zero: an empty plate has 0. Show an empty hand: none."
fill_teacher(L, {
    "prereq": [(None, None), (None, _C)],
    "ido": [(None, _S3), (None, _S3)],
    "wedo": [(None, None), (None, _C), (None, _C), (None, _S3), (None, _Z)],
    "youdo": [(None, _C), (None, None), (None, None), (None, _S3), (None, _C), (None, "Reteach the prerequisite: count on to 5: put 1 counter down and add counters, 2, 3, 4, 5.")],
    "exit": [("“Show me 2 parts of 5. What is the whole? What are the parts?”", _C)],
})
for _p in L["youdo"][2:]: _p["extra"] = True       # the main sheet's You Do: 2 ★ "Count the whole. Circle the number." (all that fit beside the exit ticket)
