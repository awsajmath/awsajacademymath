"""PK4 · Conceptual subitising to 5 (WRM Reception Spring Block 1 Step 8).
Sources: the teaching slides (a hand opens to show counters of 2 colors: “I can see ___ red and ___ yellow. There are
___ altogether.”; double-sided counters dropped on the floor: describe the parts), the step page (notes and guidance,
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
    title="Conceptual subitising to 5",
    ican="I can see 2 small groups and say how many altogether.",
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
        vocab=[("part", "a small group in the whole"), ("altogether", "all of them together"), ("see", "look and know how many")],
        svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y, Y], s=200),
        rule="I see small groups. I put them together. I do not count.",
        stem="I see ___ and ___. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Show what you see. How many altogether?", svg=counters2([R, R, Y, Y, Y], s=84),
             a="“I see 2 red and 3 yellow. There are 5 altogether.”",
             notes="Close your hand around 5 counters, then open it for 2 seconds. SAY: 'I see 2 red. I see 3 yellow. I did not count.' "
                   "'2 and 3. There are 5 altogether.' All say the stem."),
        dict(prompt="Show what you see. How many altogether?", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)], cols=[R, Y, Y, Y], s=200),
             a="“I see 1 red and 3 yellow. There are 4 altogether.”",
             notes="Flash the dot plate. ASK: 'What do you see? How do you see it?' SAY: 'I see 1 red and 3 yellow. 4 altogether.'"),
    ],
    wedo=[
        dict(prompt="Flip the pancakes. Find the parts.", svg=counters2([PAN, PAN, PAN, PN2, PN2], s=80),
             a="3 light and 2 dark. There are 5 altogether.",
             notes="Act out Five Crispy Pancakes with card pancakes (one color each side). Children flip them. "
                   "ASK: 'How many are light? How many are dark? How many altogether?' Flip again: new parts, still 5."),
        dict(prompt="Show what you see. Is it the same?", svg=side(dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y, Y], s=170),
                                                                   dplate(pts=[(-0.7, 0), (-0.2, -0.6), (0.6, -0.4), (0.1, 0.5), (0.7, 0.5)], cols=[R, Y, R, Y, Y], s=170), gap=50),
             a="Yes. 2 red and 3 yellow on both plates. 5 altogether.",
             notes="Lay dot plates on the floor. Pairs find 2 plates with the same parts in a new arrangement. "
                   "ASK: 'How do you know they are the same?' Frame: 'I see 2 and 3 on both.'"),
        dict(prompt="Find the groups. How many altogether?", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (0, 0), (-0.6, 0.6), (0.6, 0.6)], s=200),
             a="“I see 4 and 1.” or “I see 2 and 3.” There are 5 altogether.",
             notes="Show a plate of 5 in one color. ASK: 'Can you see small groups?' Circle the corners with a finger: '4.' The middle: '1.' "
                   "SAY: 'I see 4 and 1. 5 altogether.' Accept other groups children see."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle how many altogether.", svg=stack(counters2([R, R, Y], s=74), numcards([2, 3, 4], w=56, h=70, fs=50, gap=14, write=False), gap=22),
             a="3 (2 red and 1 yellow)"),
        dict(stars=1, prompt="Circle how many altogether.", svg=stack(dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (-0.6, 0.6), (0.6, 0.6)], cols=[R, R, Y, Y], s=150),
                                                                        numcards([3, 4, 5], w=56, h=70, fs=50, gap=14, write=False), gap=16),
             a="4 (2 red and 2 yellow)"),
        dict(stars=2, prompt="Color 1 red. Color 3 blue.", svg=_w(_rings(4, s=70, gap=18)), a="1 red and 3 blue; 4 altogether"),
        dict(stars=3, prompt="Draw 2 red dots and 2 blue dots.", svg=_w(frame(dplate(0, s=210), pad=6)), a="2 red and 2 blue dots; 4 altogether"),
    ],
    exit=[
        dict(wide=True, prompt="Show what you see.", svg=dplate(pts=[(-0.6, -0.6), (0.6, -0.6), (0, 0), (-0.6, 0.6), (0.6, 0.6)], cols=[Y, Y, R, Y, Y], s=200), work="", multistep=False,
             a="“I see 1 and 4. There are 5 altogether.” Moved: still 5."),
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
L["student_intro"] = "In this lesson we will see small groups and say how many altogether."

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 1 · Step 8 · Conceptual subitising to 5"
L["guide_url"] = "https://drive.google.com/file/d/1EHS1CQG7MukWgGSsykY3qVkLZPy0CaYe/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We see 2 small groups inside a set and put them together without counting: “I see ___ and ___. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> flash it, then hide it, so children see the groups and do not count one by one.</div>
<h4>Key model</h4><p>Two-color counters and two-color dot plates: the colors show the parts.</p>
<h4>Avoid</h4><p>Counting each dot. The + sign and number sentences.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>2 boxes, 3 minutes. Read each question aloud; children point first, then circle. Review: zero, heavier.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Point to the plate with 3 dots (no counting).</li><li>4 and 1: “What is the whole?” 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot see 1 to 3 at a glance, flash 1 to 3 dots first; if parts of 5 are new, redo Step 7 with real objects.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = a small group in the whole</li><li><b>altogether</b> = all of them together</li><li><b>see</b> = look and know how many</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“What are the parts?”</li><li>“How many altogether?”</li></ul>
<h4>Resources</h4><p>5 double-sided counters per child, two-color dot plates, card pancakes with 2 colored sides, paper plates and dabbers, Five Crispy Pancakes rhyme.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Open a hand: 2 red and 3 yellow, 5 altogether.</li><li>Flash a plate: 1 red and 3 yellow, 4 altogether.</li><li>Say the stem each time.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every dot from 1:</b> flash it faster: “Just look. How many red?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Five Crispy Pancakes, find 2 plates with the same parts, see groups in a one-color plate.</p>
<h4>Watch for</h4><ul><li><b>Cannot see groups in one color:</b> circle each small group with a finger: “See 4 here, 1 here.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Two-color counters on the tables. Check every child's first ★ within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: how many altogether. Leave the drawing (★★★) for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, on the carpet)</h4><ul><li>Flash a plate of 1 red and 4 yellow: “What do you see?” “I see 1 and 4. 5 altogether.”</li><li>Move the counters: “Is it still 5?” Yes.</li></ul>
<h4>Show call</h4><p>Pairs find 2 dot plates with the same parts in a new arrangement. “How do you know they are the same?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and check. Page 2: You Do and the exit ticket. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I see ___ and ___.” “There are ___ altogether.”</p><h4>Support</h4><p>Red and yellow counters to copy the picture.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.",
                      tier2="Read every question aloud. Let children point first. Help: “Which plate has none?”; “Which side is down?”")
for p, g in zip(L["prereq"], [
    _gd(intro="We find 3 dots.", steps=["Look at each plate.", "Do not count.", "Circle the plate with 3."],
        tools=[{"k": "dots", "n": 3}],
        point="We see 1, 2 and 3 at a glance: 3 dots make a line or a triangle.", say="“Which plate has 3? Do not count. How did you know?”", ell="Show 3 fingers.",
        tier2="Flash real dot plates 1 to 3.", watch="Counting each dot. Response: “Just look. What shape? A triangle of dots is 3.”",
        stuck="Gate: if a child cannot see 1 to 3 at a glance, practice flashing 1 to 3 first."),
    _gd(intro="We find the whole.", steps=["Count the first part: 4.", "Look at the other part: 1.", "Circle the whole: 5."],
        tools=[{"k": "counters", "n": 5}],
        point="4 and 1 make the whole, 5. The whole is all of them together.", say="“What is the whole? How do you know?”", ell="Frame: “The whole is 5.”",
        tier2="Use real apples or counters.", watch="Circling 4. Response: “4 is a part. The whole is all of them. Count all of them.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will see small groups and say how many altogether.",
                       point="See small groups, put them together. The colors show the parts, so we see them without counting.",
                       ell="Pre-teach 3 words: part (one hand), altogether (clap hands together), see (point to your eyes).",
                       student="“I see ___ and ___. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Use 2 colors of counters for every example.")
for p, g in zip(L["ido"], [
    _gd(intro="We see 2 colors in a hand.",
        steps=["Open the hand for 2 seconds.", "Say: “I see 2 red.”", "Say: “I see 3 yellow.”", "Say: “5 altogether.”"],
        tools=[{"k": "counters", "n": 5}],
        point="We see 2 red and 3 yellow without counting. Put the parts together: 5 altogether.", say="“What do you see? How do you see it?”", student="“I see 2 and 3. There are 5 altogether.”",
        ell="Point to each group as you say it.", tier2="Lay the counters in 2 lines first.",
        watch="Counting 1, 2, 3, 4, 5. Response: “Just look at the red. How many? Now the yellow. Put them together.”"),
    _gd(intro="We see 2 colors on a plate.",
        steps=["Flash the plate.", "Say: “1 red.”", "Say: “3 yellow.”", "Say: “4 altogether.”"],
        tools=[{"k": "dots", "n": 4}],
        point="1 and 3 is 4 altogether. Each color is a part we can see.", say="“How do you see it?”", student="“I see 1 and 3.”",
        ell="Frame: “I see ___ and ___.”", tier2="Cover one color, then the other.",
        watch="Saying only “3”. Response: “That is one group. What is the other group? Both make the whole.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We flip the pancakes.",
        steps=["Flip 5 pancakes.", "Say how many light: 3.", "Say how many dark: 2.", "Say: “5 altogether.”"],
        tools=[{"k": "counters", "n": 5}],
        point="The parts change when we flip; the whole stays 5, because no pancake came or went.", say="“How many altogether? Is it still 5? Why?”", student="“I see 3 and 2. 5 altogether.”",
        ell="Frame: “___ light and ___ dark.”", tier2="Sort the pancakes into 2 lines.",
        watch="Thinking the whole changed. Response: “We only flipped them. Count them all. Still 5.”"),
    _gd(intro="We find 2 plates with the same parts.",
        steps=["Look at the first plate: 2 red, 3 yellow.", "Look at the next plate.", "Say: “Same: 2 and 3.”"],
        tools=[{"k": "dots", "n": 5}],
        point="Same parts in a new place: 2 red and 3 yellow. Moving dots does not change how many.", say="“How do you know they are the same?”", student="“I see 2 and 3 on both.”",
        ell="Forced choice: “same or different?”", tier2="Put counters on the plates and move them.",
        watch="Saying different because the dots moved. Response: “How many red? How many yellow? The same parts, so the same.”"),
    _gd(intro="We find groups in one color.",
        steps=["Look at the plate.", "Find a small group.", "Find the other group.", "Say: “I see 4 and 1.”"],
        tools=[{"k": "dots", "n": 5}],
        point="We can see groups without colors: find a group we know, like 4 or 2.", say="“Can you see small groups? How many altogether?”", student="“I see 4 and 1.”",
        ell="Trace each group with a finger.", tier2="Cover part of the plate with a card.",
        watch="Counting each dot. Response: “Look for a group you know. Then the rest.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we see 2 groups.",
        steps=["See the red: 2.", "See the yellow: 1.", "Circle how many altogether: 3."],
        tools=[{"k": "counters", "n": 3}],
        point="2 red and 1 yellow: the parts make 3 altogether.", ell="Frame: “I see 2 and 1.”", tier2="Copy with real counters.",
        tell="“See each color.”", watch="Circling 2. Response: “2 is the red part. What about the yellow?”"),
    _gd(intro="In this problem we see 2 groups on a plate.",
        steps=["See the red: 2.", "See the yellow: 2.", "Circle how many altogether: 4."],
        tools=[{"k": "dots", "n": 4}],
        point="2 and 2 is 4 altogether: 2 red and 2 yellow.", ell="Frame: “I see 2 and 2.”", tier2="Cover one color first.",
        tell="“Look. Do not count.”", watch="Circling 5. Response: “Look again: 2 and 2. Show it on your fingers.”"),
    _gd(intro="In this problem we color 2 parts.",
        steps=["Color 1 circle red.", "Color 3 circles blue.", "Say: “1 and 3. 4 altogether.”"],
        tools=[{"k": "counters", "n": 4}],
        point="★★ Make 2 parts of 4: 1 red and 3 blue. All 4 is the whole.", ell="Frame: “I see 1 and 3.”", tier2="Put real counters on first.",
        tell="“Count as you color.”", watch="Coloring 2 red. Response: “How many red? Just 1. Red is one part.”"),
    _gd(intro="In this problem we draw 2 groups.",
        steps=["Draw 2 red dots together.", "Draw 2 blue dots together.", "Say: “2 and 2. 4 altogether.”"],
        tools=[{"k": "dots", "n": 4}],
        point="★★★ Make a plate with 2 parts: keep each color together so we can see each part.", ell="Frame: “I see ___ and ___.”", tier2="Use dabbers or stickers.",
        tell="“Keep each color together.”", watch="Mixing the colors. Response: “Put the red together, so we can see the red part.”",
        reveals="Makes and names 2 parts of 4."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Show what you see.",
        steps=["Flash the plate.", "Child says: “I see 1 and 4.”", "Child says: “5 altogether.”", "Move the counters. Ask: “Still 5?”"],
        tools=[{"k": "dots", "n": 5}],
        point="See 2 groups and combine them; moving the dots does not change the whole.", reveals="Sees 1 and 4 without counting; knows it is still 5 when moved.",
        ell="Frame: “I see ___ and ___. There are ___ altogether.”", tier2="Let the child use counters.",
        watch="Counting one by one. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([2, 3, 4]), _E[0], w.shape_pick("square", ["triangle", "circle", "square"], "square", when="last month"), _E[1]])
