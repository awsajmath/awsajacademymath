"""PK4 · Conceptual subitising to 5 (WRM Reception Spring Block 1 Step 8).
Sources: the teaching slides (a hand opens to show counters of 2 colors: “I can see ___ red and ___ yellow. There are
___ in all.”; double-sided counters dropped on the floor: describe the parts), the step page (notes and guidance,
key questions, sentence stems, adult-led learning: shake and drop 5 double-sided counters, Five Crispy Pancakes with
2-color card pancakes, two-color dot plates, find 2 plates with the same parts in a new arrangement, make dot plates
with dabbers) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import frame, side, stack, caption, line_of, numcards, balance, INK
from defs._pk_b3 import V, opts, dplate, counters2, dish, RED, YEL, BLU, PAPER
from defs._w07_k import _w
import svg

PAN = "#e0a050"     # pancake, one side
PN2 = "#8a5a2b"     # pancake, other side
R, Y = RED, YEL


def _rings(n, s=70, gap=18, per=2):
    """n empty circles to color, in rows of per."""
    rows = (n + per - 1) // per
    return svg._svg(8 + per * (s + gap) - gap, 8 + rows * (s + gap) - gap,
                    "".join(f'<circle cx="{4+s/2+(i%per)*(s+gap)}" cy="{4+s/2+(i//per)*(s+gap)}" r="{s*0.44}" fill="white" stroke="{INK}" stroke-width="2.6"/>' for i in range(n)))


L = dict(
    id="PK_Conceptual_subitising_to_5", warm_h=30, check_h=46,
    tools=["counters", "dots", "tenframe"],
    grade="PK4",
    title="Conceptual subitizing to 5",
    slug="pk-conceptual-subitising-to-5",  # old title "Conceptual subitising to 5" (UK spelling): the slug keeps the live URL
    ican="I can see 2 small groups and say how many in all.",
    ccss="K.CC.B.5, K.OA.A.3",
    wrm="WRM Reception · Spring Block 1 · Step 8",
    warm_domains=["Number", "Mass"],
    prereq=[
        dict(q=f'Circle the plate with 3 dots.{V(opts(dplate(2, s=120), dplate(3, s=120), gap=24))}', a="the plate on the right (3 dots)",
             slide="Circle the plate with 3 dots."),
        dict(q=f'Count the parts. Circle the whole.{V(stack(side(line_of("apple", 4, s=48, gap=8), line_of("apple", 1, s=48), gap=40), numcards([4, 5], w=56, h=70, fs=50, gap=30, write=False), gap=16))}',
             a="5 (4 and 1)", slide="4 and 1. Circle the whole."),
    ],
    intro=dict(
        vocab=[("part", "a small group in the whole"), ("in all", "all of them together"), ("see", "look and know how many")],
        svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y, Y], s=200),
        rule="I see small groups. I put them together. I do not count.",
        stem="I see ___ and ___. There are ___ in all.",
    ),
    ido=[
        dict(prompt="Show what you see. How many in all?", svg=counters2([R, R, Y, Y, Y], s=84),
             a="“I see 2 red and 3 yellow. There are 5 in all.”",
             notes="Close your hand around 5 counters, then open it for 2 seconds. SAY: 'I see 2 red. I see 3 yellow. I did not count.' "
                   "'2 and 3. There are 5 in all.' All say the stem."),
        dict(prompt="Show what you see. How many in all?", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)], cols=[R, Y, Y, Y], s=200),
             a="“I see 1 red and 3 yellow. There are 4 in all.”",
             notes="Flash the dot plate. ASK: 'What do you see? How do you see it?' SAY: 'I see 1 red and 3 yellow. 4 in all.'"),
    ],
    wedo=[
        dict(prompt="Flip the pancakes. Find the parts.", svg=counters2([PAN, PAN, PAN, PN2, PN2], s=80),
             a="3 light and 2 dark. There are 5 in all.",
             notes="Act out Five Crispy Pancakes with card pancakes (one color each side). Children flip them. "
                   "ASK: 'How many are light? How many are dark? How many in all?' Flip again: new parts, still 5."),
        dict(prompt="Show what you see. Is it the same?", svg=side(dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y, Y], s=170),
                                                                   dplate(pts=[(-0.7, 0), (-0.2, -0.6), (0.6, -0.4), (0.1, 0.5), (0.7, 0.5)], cols=[R, Y, R, Y, Y], s=170), gap=50),
             a="Yes. 2 red and 3 yellow on both plates. 5 in all.",
             notes="Lay dot plates on the floor. Pairs find 2 plates with the same parts in a new arrangement. "
                   "ASK: 'How do you know they are the same?' Frame: 'I see 2 and 3 on both.'"),
        dict(prompt="Find the groups. How many in all?", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (0, 0), (-0.6, 0.6), (0.6, 0.6)], s=200),
             a="“I see 4 and 1.” or “I see 2 and 3.” There are 5 in all.",
             notes="Show a plate of 5 in one color. ASK: 'Can you see small groups?' Circle the corners with a finger: '4.' The middle: '1.' "
                   "SAY: 'I see 4 and 1. 5 in all.' Accept other groups children see."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle how many in all.", svg=stack(counters2([R, R, Y], s=74), numcards([2, 3, 4], w=56, h=70, fs=50, gap=14, write=False), gap=22),
             a="3 (2 red and 1 yellow)"),
        dict(stars=1, prompt="Circle how many in all.", svg=stack(dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y], s=150),
                                                                        numcards([3, 4, 5], w=56, h=70, fs=50, gap=14, write=False), gap=16),
             a="4 (2 red and 2 yellow)"),
        dict(stars=2, prompt="Color 1 red. Color 3 blue.", svg=_w(_rings(4, s=70, gap=18)), a="1 red and 3 blue; 4 in all"),
        dict(stars=3, prompt="Draw 2 red dots and 2 blue dots.", svg=_w(frame(dplate(0, s=210), pad=6)), a="2 red and 2 blue dots; 4 in all"),
    ],
    exit=[
        dict(wide=True, prompt="Look at the plate. Say: “I see ___ and ___. There are ___.”", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (0, 0), (-0.6, 0.6), (0.6, 0.6)], cols=[Y, Y, R, Y, Y], s=200), work="", multistep=False,
             a="“I see 1 and 4. There are 5 in all.” Moved: still 5."),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]
L["warm4"] = [
    dict(q=f'Circle the plate with <b>zero</b>.{V(opts(dish(2, s=50, W=170, H=100), dish(0, W=170, H=100), gap=26))}', a="the empty plate (on the right)",
         slide="Circle the plate with zero.", strand="Number", when="last month", calc=False),
    dict(q=f'Circle the <b>heavier</b> one.{V(balance("ball", "brick", heavy="right"))}', a="the brick (its side is down)",
         slide="Circle the heavier one.", strand="Mass", when="last term", calc=False),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][1])]
L["student_intro"] = "In this lesson we will see small groups and say how many in all."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 8 · Conceptual subitizing to 5"
L["guide_url"] = "https://drive.google.com/file/d/1EHS1CQG7MukWgGSsykY3qVkLZPy0CaYe/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We see 2 small groups inside a set and put them together without counting: “I see ___ and ___. There are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> flash it, then hide it, so children see the groups and do not count one by one.</div>
<h4>Key model</h4><p>Two-color counters and two-color dot plates: the colors show the parts.</p>
<h4>Avoid</h4><p>Counting each dot. The + sign and number sentences.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: zero, heavier.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the plate with 3 dots (no counting).</li><li>4 and 1: “What is the whole?” 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot see 1 to 3 at a glance, flash 1 to 3 dots first; if parts of 5 are new, redo Step 7 with real objects.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = a small group in the whole</li><li><b>in all</b> = all of them together</li><li><b>see</b> = look and know how many</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“What are the parts?”</li><li>“How many in all?”</li></ul>
<h4>Resources</h4><p>5 double-sided counters per child, two-color dot plates, card pancakes with 2 colored sides, paper plates and dabbers, Five Crispy Pancakes rhyme.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Open a hand: 2 red and 3 yellow, 5 in all.</li><li>Flash a plate: 1 red and 3 yellow, 4 in all.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every dot from 1:</b> flash it faster: “Just look. How many red?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Five Crispy Pancakes, find 2 plates with the same parts, see groups in a one-color plate.</p>
<h4>Watch for</h4><ul><li><b>Cannot see groups in one color:</b> circle each small group with a finger: “See 4 here, 1 here.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Two-color counters on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: how many in all. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, on the carpet)</h4><ul><li>Flash a plate of 1 red and 4 yellow: “What do you see?” “I see 1 and 4. 5 in all.”</li><li>Move the counters: “Is it still 5?” Yes.</li></ul>
<h4>Show call</h4><p>Pairs find 2 dot plates with the same parts in a new arrangement. “How do you know they are the same?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I see ___ and ___.” “There are ___ in all.”</p><h4>Support</h4><p>Red and yellow counters to copy the picture.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: “Which plate has none?”; “Which side is down?”")
for p, g in zip(L["prereq"], [
    _gd(intro="We find 3 dots.", steps=["Look at each plate.", "Do not count.", "Circle the plate with 3."],
        tools=[{"k": "dotcards", "n": 3, "layout": "dice", "flash": 2}],
        point="We see 1, 2 and 3 at a glance: 3 dots make a line or a triangle.", say="“Which plate has 3? Do not count. How did you know?”", ell="Show 3 fingers.",
        tier2="Flash real dot plates 1 to 3.", watch="Counting each dot. Response: “Just look. What shape? A triangle of dots is 3.”",
        stuck="Gate: if a child cannot see 1 to 3 at a glance, practice flashing 1 to 3 first."),
    _gd(intro="We find the whole.", steps=["Count the first part: 4.", "Look at the other part: 1.", "Circle the whole: 5."],
        tools=[{"k": "partwhole", "whole": 5, "parts": [4, 1]}, {"k": "objects", "kind": "apple", "n": 5}],
        point="4 and 1 make the whole, 5. The whole is all of them together.", say="“What is the whole? How do you know?”", ell="Frame: “The whole is 5.”",
        tier2="Use real apples or counters.", watch="Circling 4. Response: “4 is a part. The whole is all of them. Count all of them.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will see small groups and say how many in all.",
                       point="See small groups, put them together. The colors show the parts, so we see them without counting.",
                       ell="Pre-teach 3 words: part (one hand), in all (clap hands together), see (point to your eyes).",
                       student="“I see ___ and ___. There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Use 2 colors of counters for every example.")
for p, g in zip(L["ido"], [
    _gd(intro="We see 2 colors in a hand.",
        steps=["Open the hand for 2 seconds.", "Say: “I see 2 red.”", "Say: “I see 3 yellow.”", "Say: “5 in all.”"],
        tools=[{"k": "dotcards", "n": 5, "layout": "line", "parts": [2, 3], "flash": 2}, {"k": "counters", "n": 5, "color": "red"}],
        point="We see 2 red and 3 yellow without counting. Put the parts together: 5 in all.", say="“What do you see? How do you see it?”", student="“I see 2 and 3. There are 5 in all.”",
        ell="Point to each group as you say it.", tier2="Lay the counters in 2 lines first.",
        watch="Counting 1, 2, 3, 4, 5. Response: “Just look at the red. How many? Now the yellow. Put them together.”"),
    _gd(intro="We see 2 colors on a plate.",
        steps=["Flash the plate.", "Say: “1 red.”", "Say: “3 yellow.”", "Say: “4 in all.”"],
        tools=[{"k": "dotcards", "n": 4, "layout": "dice", "parts": [1, 3], "flash": 2}],
        point="1 and 3 is 4 in all. Each color is a part we can see.", say="“How do you see it?”", student="“I see 1 and 3.”",
        ell="Frame: “I see ___ and ___.”", tier2="Cover one color, then the other.",
        watch="Saying only “3”. Response: “That is one group. What is the other group? Both make the whole.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We flip the pancakes.",
        steps=["Flip 5 pancakes.", "Say how many light: 3.", "Say how many dark: 2.", "Say: “5 in all.”"],
        tools=[{"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2], "flash": 2}, {"k": "counters", "n": 5}],
        point="The parts change when we flip; the whole stays 5, because no pancake came or went.", say="“How many in all? Is it still 5? Why?”", student="“I see 3 and 2. 5 in all.”",
        ell="Frame: “___ light and ___ dark.”", tier2="Sort the pancakes into 2 lines.",
        watch="Thinking the whole changed. Response: “We only flipped them. Count them all. Still 5.”"),
    _gd(intro="We find 2 plates with the same parts.",
        steps=["Look at the first plate: 2 red, 3 yellow.", "Look at the next plate.", "Say: “Same: 2 and 3.”"],
        tools=[{"k": "dotcards", "n": 5, "layout": "dice", "parts": [2, 3], "flash": 2}],
        point="Same parts in a new place: 2 red and 3 yellow. Moving dots does not change how many.", say="“How do you know they are the same?”", student="“I see 2 and 3 on both.”",
        ell="Forced choice: “same or different?”", tier2="Put counters on the plates and move them.",
        watch="Saying different because the dots moved. Response: “How many red? How many yellow? The same parts, so the same.”"),
    _gd(intro="We find groups in one color.",
        steps=["Look at the plate.", "Find a small group.", "Find the other group.", "Say: “I see 4 and 1.”"],
        tools=[{"k": "dotcards", "n": 5, "layout": "dice", "flash": 2}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}],
        point="We can see groups without colors: find a group we know, like 4 or 2.", say="“Can you see small groups? How many in all?”", student="“I see 4 and 1.”",
        ell="Trace each group with a finger.", tier2="Cover part of the plate with a card.",
        watch="Counting each dot. Response: “Look for a group you know. Then the rest.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we see 2 groups.",
        steps=["See the red: 2.", "See the yellow: 1.", "Circle how many in all: 3."],
        tools=[{"k": "dotcards", "n": 3, "layout": "line", "parts": [2, 1], "flash": 2}],
        point="2 red and 1 yellow: the parts make 3 in all.", ell="Frame: “I see 2 and 1.”", tier2="Copy with real counters.",
        tell="“See each color.”", watch="Circling 2. Response: “2 is the red part. What about the yellow?”"),
    _gd(intro="In this problem we see 2 groups on a plate.",
        steps=["See the red: 2.", "See the yellow: 2.", "Circle how many in all: 4."],
        tools=[{"k": "dotcards", "n": 4, "layout": "dice", "parts": [2, 2], "flash": 2}],
        point="2 and 2 is 4 in all: 2 red and 2 yellow.", ell="Frame: “I see 2 and 2.”", tier2="Cover one color first.",
        tell="“Look. Do not count.”", watch="Circling 5. Response: “Look again: 2 and 2. Show it on your fingers.”"),
    _gd(intro="In this problem we color 2 parts.",
        steps=["Color 1 circle red.", "Color 3 circles blue.", "Say: “1 and 3. 4 in all.”"],
        tools=[{"k": "dotcards", "n": 4, "layout": "line", "parts": [1, 3], "flash": 2}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}],
        point="★★ Make 2 parts of 4: 1 red and 3 blue. All 4 is the whole.", ell="Frame: “I see 1 and 3.”", tier2="Put real counters on first.",
        tell="“Count as you color.”", watch="Coloring 2 red. Response: “How many red? Just 1. Red is one part.”"),
    _gd(intro="In this problem we draw 2 groups.",
        steps=["Draw 2 red dots together.", "Draw 2 blue dots together.", "Say: “2 and 2. 4 in all.”"],
        tools=[{"k": "dotcards", "n": 4, "layout": "dice", "parts": [2, 2], "flash": 2}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}],
        point="★★★ Make a plate with 2 parts: keep each color together so we can see each part.", ell="Frame: “I see ___ and ___.”", tier2="Use dabbers or stickers.",
        tell="“Keep each color together.”", watch="Mixing the colors. Response: “Put the red together, so we can see the red part.”",
        reveals="Makes and names 2 parts of 4."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Show what you see.",
        steps=["Flash the plate.", "Child says: “I see 1 and 4.”", "Child says: “5 in all.”", "Move the counters. Ask: “Still 5?”"],
        tools=[{"k": "dotcards", "n": 5, "layout": "dice", "parts": [1, 4], "flash": 2}, {"k": "partwhole", "whole": 5, "parts": [1, 4]}],
        point="See 2 groups and combine them; moving the dots does not change the whole.", reveals="Sees 1 and 4 without counting; knows it is still 5 when moved.",
        ell="Frame: “I see ___ and ___. There are ___ in all.”", tier2="Let the child use counters.",
        watch="Counting one by one. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([2, 3, 4]), _E[0], w.shape_pick("square", ["triangle", "circle", "square"], "square", when="last month"), _E[1]])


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


def _see(a, b, ca="red", cb="yellow", lay="line"):
    w = a + b
    return _S([f"Hold {a} {ca} and {b} {cb} counters in a closed hand.", "Open your hand for 2 seconds. Close it.", f"Say: “I see {a} and {b}.” Open it again and count to check: {w}."],
              [f"Draw a loop around the {ca} dots: {a}. Draw a loop around the {cb} dots: {b}.", f"Both loops together: {w}."],
              f"“I see {a} and {b}. There are {w} in all.” We see the small groups, so we do not count in ones.",
              [{"k": "dotcards", "n": w, "layout": lay, "parts": [a, b], "flash": 2}, {"k": "partwhole", "whole": w, "parts": [a, b]}])


_add26(L, {
    "prereq": [
        _S(["Make 2 dots and 3 dots on 2 paper plates with counters.", "Cover them. Lift your hand. Which plate is 3?"], ["Look at the dots: 3 make a line or a triangle.", "Circle the plate with 3."],
           "“I see 3 at once. I do not count.”", [{"k": "dotcards", "n": 3, "layout": "dice", "flash": 2}, {"k": "dotcards", "n": 2, "layout": "dice"}]),
        _S(["Put 4 toy apples in a line and 1 apple on its own.", "Push them together. Count all: 5."], ["Point to the 4, then the 1.", "Count on from 4: 5. Circle 5."],
           "“4 and 1 make 5. The whole is 5.”", [{"k": "partwhole", "whole": 5, "parts": [4, 1]}, {"k": "objects", "kind": "apple", "n": 5}]),
    ],
    "ido": [_see(2, 3), _see(1, 3, lay="dice")],
    "wedo": [_S(["Make 5 card pancakes, a light side and a dark side.", "Flip some: 3 light and 2 dark.", "Count each color, then all: 5. Flip again: new parts, still 5."],
                ["Draw 5 circles. Color 3 light and 2 dark.", "Loop each color: 3 and 2. All: 5."],
                "“I see 3 and 2. There are 5 in all.” Flipping makes new parts, not a new whole.",
                [{"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2], "flash": 2}, {"k": "counters", "n": 5}]),
             _S(["Make both plates with counters: 2 red and 3 yellow each.", "Move the counters on one plate to new places.", "Count each color: still 2 and 3."],
                ["Loop the red dots and the yellow dots on each plate.", "Both plates: 2 and 3, 5."],
                "“I see 2 and 3 on both. Moving the dots does not change how many.”",
                [{"k": "dotcards", "n": 5, "layout": "dice", "parts": [2, 3], "flash": 2}, {"k": "dotcards", "n": 5, "layout": "scatter", "parts": [2, 3]}]),
             _S(["Make 5 like a dice with 1 color of counters.", "Cover the middle counter: 4 corners. Lift: 4 and 1."],
                ["Loop the 4 corners. Loop the middle: 1.", "4 and 1: 5."],
                "“I see 4 and 1. There are 5 in all.” Other groups are fine: 2 and 3.",
                [{"k": "dotcards", "n": 5, "layout": "dice", "flash": 2}, {"k": "partwhole", "whole": 5, "parts": [4, 1]}])],
    "youdo": [_see(2, 1), _see(2, 2, lay="dice"),
              _S(["Take 1 red and 3 blue counters.", "Put them on the 4 circles.", "Count each color, then all: 4."],
                 ["Color 1 circle red and 3 circles blue.", "Say: “I see 1 and 3. 4 in all.”"],
                 "“1 and 3 make 4.”", [{"k": "dotcards", "n": 4, "layout": "line", "parts": [1, 3]}, {"k": "partwhole", "whole": 4, "parts": [1, 3]}]),
              _S(["Put 2 red and 2 blue counters on a paper plate.", "Count each color, then all: 4."],
                 ["Draw 2 red dots and 2 blue dots on the plate.", "Loop each color: 2 and 2, 4."],
                 "“2 and 2 make 4.”", [{"k": "dotcards", "n": 4, "layout": "dice", "parts": [2, 2]}, {"k": "partwhole", "whole": 4, "parts": [2, 2]}])],
    "exit": [_see(1, 4, ca="red", cb="yellow", lay="dice")],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Point to 2, 3, 4.", "Say the next number.", "Write 5."],
          point="Each number is 1 more than the one before. After 4 comes 5.", ell="Frame: “After 4 comes 5.”", tier2="Step along a floor number track: 2, 3, 4, 5.",
          watch="Saying 4 again. Response: “4 is here. What comes after 4?”", tools=[{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}],
          support=_S(["Make towers of 2, 3 and 4 cubes.", "Build the next tower: 1 more cube. Count: 5."], ["Point along the number track: 2, 3, 4.", "The next box is 5."],
                     "“After 4 comes 5. It is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 5, "hide": [5], "marker": 4}, {"k": "cube", "towers": [2, 3, 4, 5]}])),
    _gd26(intro="In this box we find the plate with zero.", steps=["Look at both plates.", "Find the plate with nothing on it.", "Circle it."],
          point="Zero means none: nothing is there.", ell="Frame: “This plate has zero.”", tier2="Show a real empty plate.",
          watch="Circling the plate with 2. Response: “Zero means none. Which plate has none?”", tools=[{"k": "tenframe", "count": 0}],
          support=_S(["Put 2 counters on one plate. Leave one plate empty.", "Say: “This plate has 0.”"], ["Point to each plate.", "No food: 0. Circle it."],
                     "“Zero means none.”", [{"k": "tenframe", "count": 0}, {"k": "tenframe", "count": 2}])),
    _gd26(intro="In this box we find the square.", steps=["Look at each shape.", "Find 4 sides that are the same.", "Circle the square."],
          point="A square has 4 sides that are the same length and 4 corners.", ell="Frame: “It has 4 sides. It is a square.”", tier2="Trace each shape with a finger.",
          watch="Circling the triangle. Response: “Count the sides: 3. A square has 4.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}],
          support=_S(["Hold a real square, triangle and circle.", "Count the sides of each with a finger."], ["Number the sides in the picture: 1, 2, 3, 4.", "Circle the square."],
                     "“4 sides the same: a square.”", [{"k": "shapes2d", "shapes": ["triangle", "circle", "square"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier side goes down. The lighter side goes up.", ell="Frame: “The brick is heavier.”", tier2="Hold a ball and a brick, one in each hand.",
          watch="Circling the ball. Response: “Which side is down? Down is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}],
          support=_S(["Hold a ball in one hand and a brick in the other.", "Which hand goes down? The brick: heavier."], ["Point to the low pan of the balance.", "Circle what is in it: the brick."],
                     "“The heavier one goes down.”", [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["cube", "cube", "cube"]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SB = lambda w, a, lay="dice", s=2: [b.FD(w, lay, s, parts=[a, w - a]), b.DC(w, lay, parts=[a, w - a], flash=s), b.PW(w, [a, w - a])]
_SS = lambda w, a, lay="dice", s=2: (b.DC(w, lay, parts=[a, w - a], flash=s), b.PW(w, [a, w - a]))
set_best(L, {
    "warm": [
        [b.NT(1, 5, marker=4, hide=[5]), b.CT(2, 3, 4, 5), b.FG(4)],
        [b.FV(0), b.NT(0, 5, marker=0), b.FG(0)],
        [b.S2("triangle", "circle", "square", show=["sides"], hide=True), b.GB([[[0, 0], [2, 0], [2, 2], [0, 2]]], show=["sides"]), b.PB(["square"])],
        [b.BAL(["ball"], ["cube", "cube", "cube"]), b.BAL(["ball"], ["cube"])],
    ],
    "prereq": [
        [b.FD(3, "dice", 2), b.DC(3, "dice", flash=2), b.DC(2, "dice")],
        [b.MAT(5, [4, 1], kind="apple", start="parts"), b.PW(5, [4, 1]), b.FV(4, 1)],
    ],
    "ido": [_SB(5, 2, "line"), _SB(4, 1)],
    "wedo": [[b.CN(5), b.FD(5, "random", 2, parts=[3, 2]), b.PW(5, [3, 2])], [b.DC(5, "dice", parts=[2, 3], flash=2), b.DC(5, "scatter", parts=[2, 3]), b.FD(5, "random", 2, parts=[2, 3])],
             [b.FD(5, "dice", 2, parts=[4, 1]), b.DC(5, "dice", flash=2), b.PW(5, [4, 1])]],
    "youdo": [_SB(3, 2, "line"), _SB(4, 2), [b.DC(4, "line", parts=[1, 3]), b.PW(4, [1, 3]), b.FV(1, 3)], [b.DC(4, "dice", parts=[2, 2]), b.PW(4, [2, 2]), b.FV(2, 2)]],
    "exit": [_SB(5, 1)],
})
set_support_tools(L, {
    "warm": [(b.CT(2, 3, 4, 5), b.NT(1, 5, marker=4, hide=[5])), (b.FV(2), b.FV(0)), (b.PB(["square", "triangle"]), b.S2("triangle", "circle", "square", show=["sides"])),
             (b.BAL(["ball"], ["cube", "cube", "cube"]), b.BAL(["ball"], ["cube", "cube", "cube"]))],
    "prereq": [(b.DC(3, "dice", flash=2), b.DC(2, "dice")), (b.MAT(5, [4, 1], kind="apple", start="parts"), b.PW(5, [4, 1]))],
    "ido": [_SS(5, 2, "line"), _SS(4, 1)],
    "wedo": [(b.CN(5), b.DC(5, "line", parts=[3, 2])), (b.DC(5, "dice", parts=[2, 3], flash=2), b.DC(5, "scatter", parts=[2, 3])), (b.DC(5, "dice", flash=2), b.PW(5, [4, 1]))],
    "youdo": [_SS(3, 2, "line"), _SS(4, 2), (b.DC(4, "line", parts=[1, 3]), b.PW(4, [1, 3])), (b.DC(4, "dice", parts=[2, 2]), b.PW(4, [2, 2]))],
    "exit": [_SS(5, 1)],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 4, 'hide': [5]}),
        dict(mode='point', prompt='Point to the plate with zero.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty plate (on the right)', tool={'k': 'tenframe', 'count': 0, 'five': True}),
        dict(mode='point', prompt='Point to the square.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the square (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'circle', 'square'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['cube', 'cube', 'cube']}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the plate with 3 dots.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the plate on the right (3 dots)', tool={'k': 'dotcards', 'n': 3, 'layout': 'dice', 'flash': 2}),
        dict(mode='point', prompt='Point to the whole.', correct_when='Points to 5 (4 and 1)', tool={'k': 'partmat', 'whole': 5, 'parts': [4, 1], 'start': 'parts', 'kind': 'apple'}),
    ],
    "ido": [
        dict(mode='say', prompt='How many in all?', frame='I see 2 red and 3 yellow. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “I see 2 red and 3 yellow. There are 5 in all.”', tool={'k': 'dotcards', 'n': 5, 'layout': 'line', 'parts': [2, 3], 'flash': 2}),
        dict(mode='say', prompt='How many in all?', frame='I see 1 red and 3 yellow. There are ___ in all.', correct_when='Points to it and says it (or points while the adult says it): “I see 1 red and 3 yellow. There are 4 in all.”', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'parts': [1, 3], 'flash': 2}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the parts.', correct_when='Points to 3 light and 2 dark. There are 5 in all.', tool={'k': 'counters', 'n': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it the same?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 2 red and 3 yellow on both plates. 5 in all.', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'parts': [2, 3], 'flash': 2}),
        dict(mode='say', prompt='How many in all?', frame='I see 4 and ___.', correct_when='Points to it and says it (or points while the adult says it): “I see 4 and 1.” or “I see 2 and 3.” There are 5 in all.', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'flash': 2}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3 (2 red and 1 yellow)', tool={'k': 'dotcards', 'n': 3, 'layout': 'line', 'parts': [2, 1], 'flash': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=4, correct_when='Points to or taps 4: 4 (2 red and 2 yellow)', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'parts': [2, 2], 'flash': 2}),
        dict(mode='build', prompt='Put a counter on 1 red.', correct_when='Builds it: 1 red and 3 blue; 4 in all', tool={'k': 'dotcards', 'n': 4, 'layout': 'line', 'parts': [1, 3]}),
        dict(mode='build', prompt='Use counters to show 2 red dots and 2 blue dots.', correct_when='Builds it: 2 red and 2 blue dots; 4 in all', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'parts': [2, 2]}),
    ],
    "exit": [
        dict(mode='build', prompt='Show what you see.', correct_when='Builds it: “I see 1 and 4. There are 5 in all.” Moved: still 5.', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice', 'parts': [1, 4], 'flash': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the 2 parts are seen and said (3 red, 1 yellow); students say how many in all
add_problem(L, "wedo", dict(prompt="Show what you see. How many in all?", svg=counters2([R, R, R, Y], s=84),
                            work=_fr("I see 3 red and 1 yellow.") + _fr("There are ___ in all."), a="“I see 3 red and 1 yellow. There are 4 in all.”",
                            notes="Partly worked: the 2 parts are already seen and said: 3 red and 1 yellow. Students put them together and say the whole: 4."),
            dict(intro="In this problem we finish the last step.", point="3 and 1 is 4. The parts are said. Put them together: 4 in all.",
                 steps=["Read the first line: 3 red and 1 yellow.", "Hold up 3 fingers, then 1 more: 4.", "Say: “There are 4 in all.”"],
                 say="“We see 3 red and 1 yellow. How many in all?”", student="“I see 3 red and 1 yellow. There are 4 in all.”",
                 ell="Frame: “There are ___ in all.”", tier2="Hold 3 red and 1 yellow counter in your hand. Open it.",
                 watch="Saying 3. Response: “3 is the red part. Put the red and the yellow together.”",
                 stuck="Reteach the prerequisite: see 1, 2 and 3 without counting. Flash 1, 2 or 3 counters and say how many.", tools=[{"k": "partwhole", "whole": 4, "parts": [3, 1]}]),
            _see(3, 1), best=_SB(4, 3, "line"), tools=_SS(4, 3, "line"),
            nopencil=dict(mode='say', prompt='How many in all?', frame='I see 3 red and 1 yellow. There are ___ in all.',
                          correct_when='Points to it and says it (or points while the adult says it): “I see 3 red and 1 yellow. There are 4 in all.”',
                          tool={'k': 'dotcards', 'n': 4, 'layout': 'line', 'parts': [3, 1], 'flash': 2}), at=0)
# decision 7: 3 ★ problems of one type in a row (circle how many in all): 2 and 1, 2 and 2, and a new 3 and 2
add_problem(L, "youdo", dict(stars=1, prompt="Circle how many in all.", svg=stack(counters2([R, R, R, Y, Y], s=74), numcards([3, 4, 5], w=56, h=70, fs=50, gap=14, write=False), gap=22),
                             a="5 (3 red and 2 yellow)"),
            dict(intro="In this problem we see 2 groups and say how many in all.", steps=["See the red: 3.", "See the yellow: 2.", "Circle how many in all: 5."],
                 tools=[{"k": "partwhole", "whole": 5, "parts": [3, 2]}], point="★ 3 red and 2 yellow: the parts make 5 in all.", ell="Frame: “I see 3 and 2.”",
                 tier2="Copy with real counters.", tell="“See the red, then the yellow.”", watch="Circling 3. Response: “That is the red part. Count all of them.”",
                 stuck="Reteach the prerequisite: see 1, 2 and 3 without counting. Flash 1, 2 or 3 counters and say how many."),
            _see(3, 2), best=_SB(5, 3, "line"), tools=_SS(5, 3, "line"),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[3, 4, 5], answer=5,
                          correct_when='Points to or taps 5: 5 (3 red and 2 yellow)', tool={'k': 'dotcards', 'n': 5, 'layout': 'line', 'parts': [3, 2], 'flash': 2}), at=2)
_S3 = "Reteach the prerequisite: see 1, 2 and 3 without counting. Flash 1, 2 or 3 counters and say how many."
_P2 = "Reteach the prerequisite: put 2 groups together. Make 2 red and 1 yellow. Push them together and count: 3."
fill_teacher(L, {
    "prereq": [(None, None), (None, _P2)],
    "ido": [(None, _S3), (None, _S3)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: the whole stays the same. Flip 1 pancake and count all again: still 5."),
             (None, "Reteach the prerequisite: same parts, new places. Move 2 red and 3 yellow counters around. Count again: still 5."), (None, _S3)],
    "youdo": [(None, _P2), (None, _S3), (None, _S3), (None, "Reteach the prerequisite: 1 and 3 make 4. Hold up 1 finger, then 3 more."),
              (None, "Reteach the prerequisite: 2 and 2 make 4. Show 2 fingers on each hand.")],
    "exit": [("“What do you see? Say the 2 groups, then how many in all.”", _S3)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Circle how many in all." problems
