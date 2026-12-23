"""PK4 · Find 4 and 5.
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 1: the teaching slides (How many? 4 chicks, dice 5,
5 strawberries, dice 4; Match the number; Which show 4? Which show 5?; There are 4 or 5 ___; sort cards into 2 hoops),
the step page (notes and guidance, key questions, sentence stems, adult-led activities: hoop sort, pairs game,
feely bag of 4 and 5 cube shapes) and its Guide D teaching guide. All pictures are redrawn."""
import svg
from lessons import _gd
from defs._w07_k import _size, _w
from defs._pk_a import (pkpic, line_of, dice, dice_of, scat, pot, frame, side, stack, numcards, caption, match,
                        hoops2, drawbox, cubes, feely, loop_around, touch_count, card, grid_of)


def _sizes(kind, sizes, gap=30, col=None):
    """the same picture in different sizes, standing on one line."""
    H = max(sizes)
    body, x = "", 4
    for s in sizes:
        body += pkpic(kind, x + s / 2, 4 + H - s / 2, s, col)
        x += s + gap
    return svg._svg(x - gap + 4, H + 8, body)


def _row(kinds, s=70, gap=34, col=None):
    """different pictures in a row, each in its own box (to circle one)."""
    return side(*[frame(svg._svg(s + 8, s + 8, pkpic(k, 4 + s / 2, 4 + s / 2, s, col)), pad=8) for k in kinds], gap=gap)


def _stones(n=5, w=100, h=60, gap=22, dy=40):
    """stepping stones on a zigzag path (to jump along and say the numbers)."""
    body = "".join(f'<ellipse cx="{4+w/2+i*(w+gap)}" cy="{4+h/2+(i%2)*dy}" rx="{w/2}" ry="{h/2}" fill="#c9ccd1" stroke="#222" stroke-width="2.4"/>' for i in range(n))
    return svg._svg(8 + n * (w + gap) - gap, h + dy + 8, body)


V = lambda s: f'<div class="vis">{s}</div>'

L = dict(
    id="PK_Find_4_and_5", warm_h=30, check_h=46,
    tools=["counters", "dots", "cube", "tenframe"],
    grade="PK4",
    title="Find 4 and 5",
    ican="I can find 4 and 5 and count them.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Reception · Autumn Block 5 · Step 1",
    warm_domains=["Size", "Sorting"],
    warm=[
        dict(low=dict(q=f'Circle the <b>big</b> ball.{V(_sizes("ball", [56, 120], gap=60))}', a="the big ball (on the right)", slide="Circle the big ball."),
             high=dict(q=f'Circle the <b>smallest</b> car.{V(_sizes("car", [100, 52, 76], gap=40))}', a="the middle car", slide="Circle the smallest car.")),
        dict(low=dict(q=f'Circle the 2 that <b>match</b>.{V(_row(["car", "apple", "car"]))}', a="the 2 cars", slide="Circle the 2 that match."),
             high=dict(q=f'Circle the one that does <b>not</b> belong.{V(_row(["orange", "apple", "car", "pear"], s=70, gap=20))}', a="the car (the others are fruit)", slide="Circle the one that does not belong.")),
    ],
    prereq=[
        dict(q=f'Touch each stone. Say a number on each one.{V(_stones())}', a="1, 2, 3, 4, 5", slide="Touch each stone. Say a number on each one."),
        dict(q=f'How many apples? Touch each one.{V(line_of("apple", 3, s=70, gap=26))}', a="3", slide="How many apples? Touch each one and count."),
    ],
    intro=dict(
        vocab=[("count", "touch each one, say a number"), ("in all", "all of them"), ("same amount", "the same how many")],
        svg=side(caption(touch_count("button", 4, s=70, gap=16), "count"),
                 caption(loop_around(dice_of("flower", 5, s=170, ps=58)), "in all"),
                 caption(side(grid_of("fish", 4, per=2, s=62, gap=14), line_of("fish", 4, s=56, gap=10), gap=36), "same amount"), gap=56),
        rule="Touch each one and say a number. The last number tells how many.",
        stem="There are 4 ___. I counted 4.",
    ),
    ido=[
        dict(prompt="How many chicks? Count with me.", svg=line_of("chick", 4, s=120, gap=34),
             a="4 chicks. “There are 4 chicks.”",
             notes="SAY: 'Let's count the chicks. Touch each one.' DO: Point to each chick, slowly: 1, 2, 3, 4. Children count with you and show a finger for each. "
                   "SAY: 'The last number tells how many. There are 4 chicks.' Count again and stop on 4. All say: 'There are 4 chicks.' Children hold up 4 fingers."),
        dict(prompt="How many strawberries? How many dots?", svg=side(scat("strawberry", 5, w=360, h=250, s=76, seed=11), dice(5, s=170), gap=70),
             a="5 strawberries. 5 dots. The same amount.",
             notes="DO: Touch and count the strawberries with the class: 1, 2, 3, 4, 5. 'There are 5 strawberries.' Show a real dice on 5 for 2 seconds, then the slide: "
                   "'How many dots? We know this pattern.' Count the dots to check: 5. SAY: 'They look different. Same amount: 5.' Children clap 5 times."),
    ],
    wedo=[
        dict(prompt="Match the number.", svg=match([dice(5, s=130), pot(4, s=62)], [4, 5], gap=80),
             a="The dice goes to 5. The pencil pot goes to 4.",
             notes="Put number cards 4 and 5 on the board. ASK: 'How many dots?' A child comes up, touches each dot, counts: 5. They draw a line to 5 with the pen. "
                   "Same for the pencils: count 4, line to 4. All say: 'There are 5 dots. There are 4 pencils.'"),
        dict(prompt="Which show 4? Which show 5? Sort the cards.",
             svg=stack(side(card(grid_of("car", 4, per=2, s=56, gap=16)), card(dice_of("bird", 5, s=150, ps=40)),
                            card(scat("frog", 4, w=180, h=180, s=60, seed=4)), card(grid_of("bee", 5, per=3, s=62, gap=12)), gap=26),
                       hoops2((4, 5), w=290, h=130), gap=30),
             a="4: the cars and the frogs. 5: the birds and the bees.",
             notes="Lay 2 hoops on the floor with number cards 4 and 5. Show one picture card at a time. Children count it together, touching the air. "
                   "'Stand up if it shows 5. Sit down if it shows 4.' A child puts the card in the right hoop. On the slide, point to each card, count, then point to its hoop."),
        dict(prompt="Say the sentence: There are ___ ___.", svg=line_of("pencil", 5, s=110, gap=30, col=["#2f6fd1", "#d33", "#3f9b3a", "#f2c300", "#7b4bb7"]),
             a="“There are 5 pencils.”",
             notes="ASK: 'How many pencils? What are they?' Touch and count together: 5. Say the stem slowly, children fill the gaps: 'There are 5 pencils.' "
                   "Choral, then partners say it to each other, then 2 children say it alone. Then show 4 real counters: 'There are 4 counters.'"),
        dict(prompt="Find the shape with 4 cubes. No peeking!",
             svg=side(feely(220), cubes([(0, 0), (0, 1), (0, 2), (1, 2)], s=50), cubes([(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], s=50, col="#2f6fd1"), gap=60),
             a="The red shape (4 cubes). The blue line has 5 cubes.",
             notes="Before the lesson, join 4 cubes into an L and 5 cubes into a line. Put both in a feely bag. A child feels inside, counts the cubes with their fingers and pulls out "
                   "the 4. The class counts the cubes to check: 'There are 4 cubes.' ASK: 'How did you know?' Repeat with other children for the 5."),
    ],
    youdo=[
        dict(stars=1, prompt="How many ducks? Circle the number.",
             svg=stack(grid_of("duck", 5, per=3, s=86, gap=24), numcards([4, 5], w=80, h=92, fs=62, gap=70), gap=34, write=True),
             a="5"),
        dict(stars=1, prompt="Color 4 balls.", svg=_w(grid_of("ball", 5, per=3, s=92, gap=26, col="white")),
             a="4 balls colored, 1 ball left white"),
        dict(stars=2, prompt="Circle the box with 5 stars.",
             svg=stack(frame(svg._svg(300, 210, "".join(pkpic("star", x, y, 82) for x, y in ((55, 52), (245, 60), (70, 160), (232, 158)))), pad=10),
                      frame(svg._svg(300, 210, "".join(pkpic("star", 150 + dx, 105 + dy, 44) for dx, dy in ((-56, -28), (0, -28), (56, -28), (-28, 22), (28, 22)))), pad=10),
                      gap=26, write=True),
             a="the bottom box (5 small stars)"),
        dict(stars=3, prompt="Draw the same number of dots as the dice.", svg=side(dice(4, s=140), drawbox(240, 240, write=False), gap=44, write=True),
             a="4 dots"),
    ],
    exit=[
        dict(wide=True, prompt="Count the cookies out loud. How many?", svg=line_of("cookie", 5, s=92, gap=30), work="",
             a="5 (touches each cookie once and says “5 in all”)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list (the same as the set {"learn", "ido", "wedo"}) so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 1 · Find 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1B5yA97I4RtC9CaoZ2XqaST11HSmh_C7d/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>4 and 5 can look different but still be the same amount. Children check by touching and counting each one: “There are 4 or 5 ___. I counted 4 or 5.”</p>
<div class="dnm"><b>Do not miss:</b> the last number you say tells how many. A spread-out 4 is not more than a close-together 5: count to check.</div>
<h4>Key model</h4><p>Picture cards (chicks, dice, pencils) sorted into a 4 hoop and a 5 hoop.</p>
<h4>Avoid</h4><p>Adding or taking away, writing numerals, and counting past 5. Calling a bigger or spread-out picture “more” without counting.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud; children point first, then circle. Rotate: size, sorting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Say the number names 1 to 5 in order: touch 5 stones.</li><li>Touch and count 3 apples; the last number tells how many: 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 4 objects touching each one once, pause. Count real objects one by one, moving each into a line, before any dice or pictures.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count</b> = touch each one and say a number</li><li><b>in all</b> = all of them</li><li><b>same amount</b> = the same how many</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there in all?”</li><li>“How many did you count?”</li><li>“Where can you see 4 or 5?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, check it. Chant 1 to 5 first, then touch and count; stress the last number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Chant 1 to 5 together.</li><li>Touch and count each set: 4 chicks.</li><li>Say the last number: “There are 4 chicks.”</li><li>Count 5 strawberries, then see 5 on a dice: same amount.</li></ol>
<h4>Watch for</h4><ul><li><b>Skips or touches one twice:</b> “Touch each one. One number for each.” Move the objects into a line.</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: 3 fish are counted (1, 2, 3); children count on 4, 5 and circle 5. Then match a picture to the number 4 or 5, sort picture cards into 2 hoops (stand up for 5, sit for 4), say the sentence, then the feely bag.</p>
<h4>Watch for</h4><ul><li><b>Counts again when asked how many:</b> “You said 5, so there are 5.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the picture. Check every child's first ★ problem within 2 minutes. Counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (count, then circle 4 or 5). Leave coloring 4, the spread-out stars and the dice drawing (Extra Practice) until counting 4 and 5 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Count 5 cookies aloud: touches each once and says “5 in all”.</li><li>If time: “Give me 4 counters. Now point to a card that also shows 4.”</li></ul>
<h4>Show call</h4><p>Hold up two picture cards: 4 cups and 5 spoons. “Which shows 5? How do you know?” A child counts to prove it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I counted ___.” “There are 4 or 5 ___.” “There are ___ in all.” “I can see ___.”</p><h4>Support</h4><p>Counters, a five frame and fingers to count out 4 and 5.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 1 slides and adult-led ideas (hoop sort, picture cards, feely bag); sheet ideas from the MW4K Count the Pictures and Identifying Number 4s sheets, redrawn. Materials: 2 hoops, picture cards showing 4 and 5, multilink cubes, a feely bag, counters, a big dice.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: hold up a real big ball and a small ball; line up 3 toy cars; put real fruit and a toy car on the table and ask “Can we eat it?”")
for p, g in zip(L["prereq"], [
    _gd(intro="Here are 5 stones. We say a number on each one.", steps=["Touch the first stone: 1.", "Touch the next stone: 2.", "Go on: 3, 4, 5."], tools=[{"k": "numbertrack", "from": 1, "to": 5, "marker": 1}], point="Say the number names 1 to 5 in order: each number is 1 more, one for each stone.", say="“Touch a stone, say a number. Next stone, next number.”", ell="Choral count 1 to 5 with a clap on each number, then alone.",
        tier2="Put 5 real mats on the floor; the child jumps from mat to mat and says each number.",
        watch="Saying numbers out of order (1, 2, 4). Response: chant 1 to 5 slowly together, pointing to each stone."),
    _gd(intro="Here are some apples. How many?", steps=["Touch each apple once.", "Say 1, 2, 3.", "The last number is how many: 3."], tools=[{"k": "objects", "items": [{"kind": "apple", "n": 3}]}, {"k": "tenframe", "count": 3}], point="Touch each one; the last number tells how many.", say="“How many apples in all? How do you know?”", ell="Frame: “There are 3 apples.”",
        tier2="Give 3 real counters; the child moves each one as they count.",
        watch="Counting again from 1 when asked how many. Response: “You said 3 last. The last number tells how many. So there are 3.”",
        stuck="Gate: if a child cannot count 4 objects touching each once, count real objects in a line before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Touch each one and say a number. The last number tells how many.",
                       ell="Pre-teach 3 words: count (touch and say), in all (arms around the group), same amount (two hands level).",
                       student="“There are 4 ___. I counted 4.” Rehearse: choral, partner, on your own.",
                       tier2="Model first with real objects on a five frame or in a line. Leave them out while the child says the total.")
for p, g in zip(L["ido"], [
    _gd(intro="Here are some chicks. We count them together.", steps=["Touch each chick: 1, 2, 3, 4.", "Stop on the last chick.", "Say: “There are 4 chicks.”"], tools=[{"k": "counters", "n": 4, "color": "yellow"}, {"k": "fingers", "n": 4}], point="Touch and count 4 chicks; the last number is how many.", say="“Touch each one. One number for each. How many? How do you know?”", student="“There are 4 chicks.”",
        ell="Children echo each number and show a finger for each chick.", tier2="Count 4 toy animals moved one by one into a line.",
        watch="Skipping a chick or saying 5. Response: “Touch each one once. Let's count again together.”"),
    _gd(intro="Here are strawberries and a dice. How many of each?", steps=["Touch and count the strawberries: 5.", "Count the dots on the dice: 5.", "Say: “Same amount: 5.”"], tools=[{"k": "dotcards", "n": 5, "layout": "scatter"}, {"k": "dice", "n": 1, "value": 5}], point="5 looks different as strawberries and as a dice, but it is the same amount.", say="“How many dots? We know this pattern. Count to check.”",
        student="“There are 5 strawberries. There are 5 dots.”", ell="Gesture “same”: two hands level.", tier2="Count the strawberries first; cover the dice until then.",
        watch="Thinking the spread-out strawberries are more. Response: “Count them. 5 and 5. Same amount.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Here are a dice and a pencil pot. Match each one to its number.", steps=["Count the dots: 5.", "Draw a line to 5.", "Count the pencils: 4. Draw a line to 4."], tools=[{"k": "dice", "n": 1, "value": 5}, {"k": "numcards", "from": 4, "to": 5}], point="Match a picture to 4 or 5: count it, because big things are not always more.", say="“This shows ___. How do you know?”", student="“There are 5 dots.” “There are 4 pencils.”",
        ell="Say the number word as you point to the card: four, five.", tier2="Forced choice: “Is this 4 or 5?” before “How do you know?”",
        watch="Joining the pencil pot to 5 because it is big. Response: “Count the pencils. Touch each one.”"),
    _gd(intro="Here are 4 picture cards. Which show 4? Which show 5?", steps=["Count a card.", "Say 4 or 5.", "Put it in the 4 hoop or the 5 hoop."], tools=[{"k": "objects", "items": [{"kind": "car", "n": 4}, {"kind": "fish", "n": 4, "color": "green"}, {"kind": "star", "n": 5}, {"kind": "flower", "n": 5}]}, {"k": "numcards", "from": 4, "to": 5}], point="Count each card, then sort it into the 4 hoop or the 5 hoop.", say="“Does it show 4 or 5? Count to check.”", student="“It shows 5. It goes in the 5 hoop.”",
        ell="Stand up for 5, sit down for 4. Say “4” or “5” together.", tier2="Start with 4 only (find the cards that show 4), then add 5.",
        watch="Guessing from a glance at a new pattern. Response: “We know dice patterns. For the others, count to check.”"),
    _gd(intro="Here are some pencils. We say a sentence about them.", steps=["Touch and count the pencils: 5.", "Say what they are: pencils.", "Say: “There are 5 pencils.”"], tools=[{"k": "counters", "n": 5, "color": "red"}, {"k": "tenframe", "count": 5}], point="Say the total in a sentence: the number and what we counted.", say="“How many pencils? Say it all.”", student="“There are 5 pencils.”",
        ell="Stem on the board: “There are ___ ___.” Choral, partner, then alone.", tier2="Touch real pencils while the class counts.",
        watch="Saying only “5”. Response: “5 what? There are 5 ...”"),
    _gd(intro="Two cube shapes are in the bag. Find the one with 4 cubes.", steps=["Feel a shape in the bag.", "Count the cubes with your fingers.", "Pull out the shape with 4."], tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "red", "len": 4, "color": "red"}, {"name": "blue", "len": 5, "color": "blue"}], "units": True}], point="Count by touch, without looking.", say="“How do you know it has 4 cubes?”", student="“I counted 4.”",
        ell="Teach “feel” and “no peeking”: hand in the bag, eyes on me.", tier2="First count the two shapes on the table, then put them in the bag.",
        watch="Pulling out the bigger shape. Response: “Count the cubes with your fingers. 4 or 5?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Here are some ducks. How many?", tools=[{"k": "counters", "n": 5, "color": "yellow"}, {"k": "numcards", "from": 4, "to": 5}], point="Count 5 ducks and find the number 5.", ell="Frame: “There are 5 ducks.”", tier2="Put a counter on each duck as you count.",
        steps=["Touch each duck.", "Say 1, 2, 3, 4, 5.", "The last number is 5.", "Circle 5."], tell="“Touch each one. The last number tells how many.”",
        watch="Circling 4 (missed a duck). Response: “Touch each duck again, slowly.”"),
    _gd(intro="Here are 5 balls. Color 4 of them.", tools=[{"k": "counters", "n": 4, "color": "red"}, {"k": "tenframe", "count": 4}], point="Count out 4 from a group of 5: stop when you say 4, because 4 is how many we need.", ell="Say “color 4” and show 4 fingers.", tier2="Count out 4 real counters first and put one on each ball.",
        steps=["Touch a ball, say 1, color it.", "Then 2, 3, 4.", "Stop at 4.", "One ball stays white."], tell="“Stop when you say 4.”",
        watch="Coloring all 5. Response: “How many did you color? We need 4. Stop at 4.”"),
    _gd(intro="Here are 2 boxes of stars. Which box has 5?", tools=[{"k": "dotcards", "n": 4, "layout": "scatter"}, {"k": "dotcards", "n": 5, "layout": "dice"}], point="★★ A spread-out 4 is not more than a close-together 5.", ell="Frame: “There are 5 stars.”", tier2="Put a counter on each star, then line the counters up.",
        steps=["Count the big stars: 4.", "Count the small stars: 5.", "Circle the box with 5."], tell="“Big stars are not more stars. Count them.”",
        watch="Circling the big stars. Response: “Count them. Is it 4 or 5?”"),
    _gd(intro="Here is a dice. Draw the same number of dots.", tools=[{"k": "dice", "n": 1, "value": 4}, {"k": "dotcards", "n": 4}], point="★★★ Show the same amount as a dice: 4.", ell="Frame: “I drew 4 dots.”", tier2="Put 4 counters in the box first, then draw a dot on each place.",
        steps=["Count the dots on the dice: 4.", "Draw one dot.", "Count as you draw: 2, 3, 4.", "Count your dots to check."], tell="“Same amount: 4 dots and 4 dots.”",
        watch="Drawing 5 or more. Response: “Count your dots. Do you have 4? Cross one out.”", reveals="Can count out a set to match. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Here are some cookies. Count them out loud.", steps=["Touch each cookie once.", "Say 1, 2, 3, 4, 5.", "Say: “5 in all.”"], tools=[{"k": "counters", "n": 5, "color": "yellow"}, {"k": "tenframe", "count": 5}], point="Count a set of 5 aloud; the last number tells how many.", reveals="Counts to 5 one to one and says “5 in all”. Note who touches twice or counts again.",
        ell="Frame: “There are 5 cookies.”", tier2="Allow the child to move each cookie card as they count.",
        watch="Touching one cookie twice (says 6). Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.old(L, 0, "last month"), w.shape_pick("circle", ["triangle", "square", "circle"], "circle", when="last week"), w.old(L, 1, "last term")])


# ---- qw7 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add26(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sup in zip(L[sec], lst):
            p["guide"] = str(p.get("guide", "")) + _gd(support=sup)


_TF = lambda n: {"k": "tenframe", "count": n}
_add26(L, {
    "prereq": [
        _S(["Put 5 mats on the floor in a line.", "Jump on each mat and say a number: 1 to 5."], ["Point to each stone in the picture.", "Say the next number on each one."],
           "“One stone, one number. Each number is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 5, "marker": 1}]),
        _S(["Put 3 real apples or counters on the table.", "Move each one into a line as you count.", "Say the last number: 3."], ["Put a counter on each apple.", "Count the counters: 1, 2, 3."],
           "“The last number tells how many: 3.”", [{"k": "objects", "items": [{"kind": "apple", "n": 3}]}, _TF(3)]),
    ],
    "ido": [
        _S(["Line up 4 toy animals.", "Touch each one and count: 1, 2, 3, 4.", "Hold up 4 fingers."], ["Put a counter in a five frame for each chick.", "Count the counters: 4. 1 box is empty."],
           "“4 chicks, 4 counters, 4 fingers. The last number is 4.”", [_TF(4), {"k": "fingers", "n": 4}]),
        _S(["Put 5 counters on the strawberries, 5 on the dice dots.", "Line up both sets side by side.", "They match 1 to 1: same amount."], ["Draw a line from each strawberry to a dot.", "None left over: same amount."],
           "“They look different. Both are 5.”", [{"k": "dotcards", "n": 5, "layout": "scatter"}, {"k": "dice", "n": 1, "value": 5}]),
    ],
    "wedo": [
        _S(["Put number cards 4 and 5 on the table.", "Count real pencils out of a pot: 4.", "Put the pencils by the 4 card."], ["Touch each dot and pencil in the picture.", "Draw a line to the number you said last."],
           "“Count first. Big is not always more.”", [{"k": "numcards", "from": 4, "to": 5}, {"k": "dice", "n": 1, "value": 5}]),
        _S(["Put 2 hoops with the cards 4 and 5.", "Count each picture card with a counter on each picture.", "Put it in its hoop."], ["Point to each card and count.", "Draw a line to the 4 hoop or the 5 hoop."],
           "“We count to check, then sort.”", [{"k": "objects", "items": [{"kind": "car", "n": 4}, {"kind": "star", "n": 5}]}, {"k": "numcards", "from": 4, "to": 5}]),
        _S(["Give 5 real pencils.", "Count them into a line.", "Say: “There are 5 pencils.”"], ["Put a counter in a five frame for each pencil: full.", "Say the number and the thing."],
           "“5 what? There are 5 pencils.”", [_TF(5), {"k": "counters", "n": 5, "color": "red"}]),
        _S(["Join 4 cubes into an L and 5 cubes into a line.", "Count each one on the table first.", "Then feel in the bag and count with fingers."], ["Build both towers on the screen.", "Count the cubes in each: 4 and 5."],
           "“Count with your fingers. Stop at 4.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "red", "len": 4, "color": "red"}, {"name": "blue", "len": 5, "color": "blue"}], "units": True}]),
    ],
    "youdo": [
        _S(["Put a counter on each duck.", "Move the counters into a five frame: full, 5."], ["Cross off each duck as you count.", "Circle the number you said last."],
           "“The last number tells how many: 5.”", [_TF(5), {"k": "numcards", "from": 4, "to": 5}]),
        _S(["Count out 4 counters.", "Put 1 counter on a ball, then the next, to 4.", "Color the balls with counters."], ["Color a ball and say 1.", "Go on to 4. Stop."],
           "“We need 4. Stop when you say 4.”", [{"k": "counters", "n": 4, "color": "red"}, _TF(4)]),
        _S(["Put a counter on each star in both boxes.", "Line up the counters in 2 rows.", "The row with 5 is longer."], ["Count the big stars: 4.", "Count the small stars: 5. Circle that box."],
           "“Big stars are not more stars. Count them.”", [{"k": "dotcards", "n": 4, "layout": "scatter"}, {"k": "dotcards", "n": 5, "layout": "dice"}]),
        _S(["Roll a real dice to 4.", "Put a counter on each dot.", "Move the counters into the box and draw a dot for each."], ["Draw one dot for each dot on the dice.", "Count your dots: 4."],
           "“Same amount: 4 dots and 4 dots.”", [{"k": "dice", "n": 1, "value": 4}, {"k": "dotcards", "n": 4}]),
    ],
    "exit": [
        _S(["Give 5 real cookies or cookie cards.", "Move each one as you count it."], ["Touch each cookie once.", "Say the last number: 5."],
           "“One touch, one number. 5 in all.”", [_TF(5), {"k": "counters", "n": 5, "color": "yellow"}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 3."],
        point="The last number we say tells how many: 3.", ell="Frame: “There are 3 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 3}],
        support=_S(["Put a counter on each dot.", "Count: 1, 2, 3."], ["Draw 3 dots like the dice.", "Tick each dot as you count."], "“The last number tells how many: 3.”",
                   [{"k": "dotcards", "n": 3}, {"k": "fingers", "n": 3}])),
    _gd(intro="In this box we find the big ball.", steps=["Look at the 2 balls.", "Which one takes up more space?", "Circle the big ball."],
        point="Big means it takes up more space.", ell="Frame: “This ball is big.” Open arms wide for big.", tier2="Hold a big and a small real ball.",
        watch="Circling the small ball. Response: “Show me big with your arms. Which ball is like that?”",
        tools=[{"k": "objects", "items": [{"kind": "ball", "n": 1, "size": "small"}, {"kind": "ball", "n": 1}]}],
        support=_S(["Hold a big ball and a small ball.", "Put them side by side. Which is bigger?"], ["Point to each ball.", "Circle the one that is bigger."],
                   "“Big takes up more space.”", [{"k": "objects", "items": [{"kind": "ball", "n": 1, "size": "small"}, {"kind": "ball", "n": 1}]}])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."],
        point="A circle is round. It has no sides and no corners.", ell="Frame: “This is a circle.” Draw a circle in the air.", tier2="Feel a circle, a square and a triangle card.",
        watch="Circling the square. Response: “Does it have corners? A circle is round.”", tools=[{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}],
        support=_S(["Give a circle, a square and a triangle card.", "Run a finger around each edge.", "Find the one with no corners."], ["Point to each shape.", "Circle the round one."],
                   "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["triangle", "square", "circle"]}])),
    _gd(intro="In this box we find the 2 that match.", steps=["Look at the 3 pictures.", "Find 2 the same.", "Circle the 2 cars."],
        point="Things that match are the same: 2 cars. The apple is different.", ell="Frame: “The 2 cars match.”", tier2="Use 2 toy cars and a real apple.",
        watch="Circling the apple. Response: “Is it the same as a car?”", tools=[{"k": "objects", "items": [{"kind": "car", "n": 2}, {"kind": "apple", "n": 1}]}],
        support=_S(["Put 2 toy cars and an apple on the table.", "Put the 2 the same together."], ["Point to each picture: car, apple, car.", "Circle the 2 cars."],
                   "“The same go together: 2 cars.”", [{"k": "objects", "items": [{"kind": "car", "n": 2}, {"kind": "apple", "n": 1}]}])),
]

L["student_intro"] = "In this lesson we will find 4 and 5. We touch and count each one."


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find 4 and 5: countmat (planned: touch each one once, the last number is how many), the
# five frame (4 has 1 empty box, 5 is full), dot cards and dice, matchline (planned) for "the same amount".
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
CM, TF5 = bt.CM, bt.TF5
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(3), CM(3, "counter", "line")],
             [o("warm", 1), bt.OBS(("teddy", 1, None, "small"), ("teddy", 1))],
             [o("warm", 2), o("warm", 2, show=["sides", "vertices"])],
             [o("warm", 3), bt.VE(["car"], ["car", "car", "apple"])]],
    "prereq": [[o("prereq", 0), CM(5, "stone", "line"), bt.FG(5)], [CM(3, "apple", "line"), o("prereq", 1), bt.TF5(3)]],
    "ido": [[CM(4, "chick", "line"), TF5(4), bt.FG(4)], [bt.ML(5, 5, "strawberry", "dot"), o("ido", 1, 0), o("ido", 1, 1)]],
    "wedo": [[o("wedo", 0, 0), o("wedo", 0, 1), CM(4, "pencil", "line")], [o("wedo", 1, 0), o("wedo", 1, 1), TF5(4)],
             [CM(5, "pencil", "line"), TF5(5), bt.CT(5)], [o("wedo", 3), bt.CU(4, 5), CM(4, "cube", "line")]],
    "youdo": [[CM(5, "duck", "scatter"), TF5(5), bt.NC(4, 5)], [bt.CT(4), TF5(4), CM(4, "ball", "line")],
              [bt.ML(4, 5, "star"), o("youdo", 2, 0), o("youdo", 2, 1)], [o("youdo", 3, 0), o("youdo", 3, 1), TF5(4)]],
    "exit": [[CM(5, "cookie", "line"), TF5(5), bt.CT(5, color="yellow")]],
})
_sst(L, {
    "warm": [(bt.CT(3), bt.DC(3)), (o("warm", 1), o("warm", 1)), (o("warm", 2), o("warm", 2, show=["sides", "vertices"])), (o("warm", 3), bt.VE(["car"], ["car", "car", "apple"]))],
    "prereq": [(CM(5, "stone", "line"), o("prereq", 0)), (o("prereq", 1, 0), bt.TF5(3))],
    "ido": [(CM(4, "chick", "line"), TF5(4)), (bt.ML(5, 5, "strawberry", "dot"), o("ido", 1, 0))],
    "wedo": [(CM(4, "pencil", "line"), o("wedo", 0, 1)), (o("wedo", 1, 0), o("wedo", 1, 1)), (CM(5, "pencil", "line"), TF5(5)), (bt.CU(4, 5), o("wedo", 3))],
    "youdo": [(TF5(5), bt.NC(4, 5)), (bt.CT(4), TF5(4)), (bt.ML(4, 5, "star"), o("youdo", 2, 1)), (o("youdo", 3, 0), o("youdo", 3, 1))],
    "exit": [(CM(5, "cookie", "line"), TF5(5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
from defs._pk_a import np_pic  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'dice', 'n': 1, 'value': 3}),
        dict(mode='point', prompt='Point to the big ball.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the big ball (on the right)', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 1, 'size': 'small'}, {'kind': 'ball', 'n': 1}]}),
        dict(mode='point', prompt='Point to the circle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'circle']}),
        dict(mode='point', prompt='Point to the 2 that match.', correct_when='Points to the 2 cars', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 2}, {'kind': 'apple', 'n': 1}]}),
    ],
    "prereq": [
        dict(mode='say', prompt='Point to each stone and tell me a number on each one.', frame='It is ___.', correct_when='Says it (or points while the adult says it): 1, 2, 3, 4, 5', tool={'k': 'numbertrack', 'from': 1, 'to': 5, 'marker': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples on your fingers.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'countmat', 'n': 3, 'kind': 'apple', 'layout': 'line'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 chicks. “There are 4 chicks.”', tool={'k': 'countmat', 'n': 4, 'kind': 'chick', 'layout': 'line'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 strawberries. 5 dots. The same amount.', tool={'k': 'matchline', 'a': 5, 'b': 5, 'kind_a': 'strawberry', 'kind_b': 'dot'}),
    ],
    "wedo": [
        dict(mode='match', prompt='Move each one to its match.', pairs=[['dice', '5'], ['pencil pot', '4']], pics={'dice': np_pic(dice(5, s=130)), 'pencil pot': np_pic(pot(4, s=62))}, correct_when='Moves or points each one to its match: dice to 5; pencil pot to 4', tool={'k': 'dice', 'n': 1, 'value': 5}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'4': ['cars', 'frogs'], '5': ['birds', 'bees']}, pics={'cars': np_pic(grid_of('car', 4, per=2, s=56, gap=16)), 'birds': np_pic(dice_of('bird', 5, s=150, ps=40)), 'frogs': np_pic(scat('frog', 4, w=180, h=180, s=60, seed=4)), 'bees': np_pic(grid_of('bee', 5, per=3, s=62, gap=12))}, correct_when='Moves or points each one to its group: 4: cars, frogs; 5: birds, bees', tool={'k': 'objects', 'items': [{'kind': 'car', 'n': 4}, {'kind': 'fish', 'n': 4, 'color': 'green'}, {'kind': 'star', 'n': 5}, {'kind': 'flower', 'n': 5}]}),
        dict(mode='say', prompt='Show it with counters and say it.', frame='There are ___ ___.', correct_when='Shows it and says it: “There are 5 pencils.”', tool={'k': 'countmat', 'n': 5, 'kind': 'pencil', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the shape with 4 cubes.', correct_when='Points to The red shape (4 cubes). The blue line has 5 cubes.', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'red', 'len': 4, 'color': 'red'}, {'name': 'blue', 'len': 5, 'color': 'blue'}], 'units': True}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'countmat', 'n': 5, 'kind': 'duck', 'layout': 'scatter'}),
        dict(mode='build', prompt='Put a counter on 4 balls.', correct_when='Builds it: 4 balls colored, 1 ball left white', tool={'k': 'counters', 'n': 4, 'color': 'red'}),
        dict(mode='point', prompt='Point to the box with 5 stars.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom box (5 small stars)', tool={'k': 'matchline', 'a': 4, 'b': 5, 'kind_a': 'star', 'kind_b': 'star'}),
        dict(mode='build', prompt='Make the same with counters.', correct_when='Builds it: 4 dots', tool={'k': 'dice', 'n': 1, 'value': 4}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cookies on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (touches each cookie once and says “5 in all”)', tool={'k': 'countmat', 'n': 5, 'kind': 'cookie', 'layout': 'line'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs import _pk_a as _A  # noqa: E402


def _counted(kind, n, k, s=80, gap=24):
    """n pictures in a line; the first k are already counted (their numbers under them, in blue, like touch_count)."""
    body = _A._pics(kind, [(6 + s / 2 + i * (s + gap), 6 + s / 2) for i in range(n)], s)
    body += "".join(f'<text x="{6+s/2+i*(s+gap)}" y="{s+46}" {_A._F} font-size="30" font-weight="700" fill="{_A.BLU}" text-anchor="middle">{i+1}</text>'
                    for i in range(k))
    return svg._svg(12 + n * (s + gap) - gap, s + 56, body)


_NC45 = lambda: numcards([4, 5], w=80, h=92, fs=62, gap=70)
# decision 7: a partly worked We Do 1 (the I Do 1 type, count how many): 3 fish are counted, children count on 4, 5 and circle 5
add_problem(L, "wedo", dict(prompt="How many fish? Circle the number.", svg=stack(_counted("fish", 5, 3, s=86, gap=26), _NC45(), gap=30),
                            a="5. “There are 5 fish.”", notes="Partly worked: the first 3 fish are counted (1, 2, 3). Children count on: 4, 5, and circle 5."),
            dict(intro="In this problem we finish the last step.", point="3 fish are counted: 1, 2, 3. Count on: 4, 5. The last number tells how many: 5.",
                 steps=["Read the numbers with me: 1, 2, 3.", "Touch the next fish: 4. The last fish: 5.", "Children circle 5."],
                 say="“1, 2, 3 are counted. Touch the next fish. What comes next? How many fish?”", student="“There are 5 fish.”",
                 ell="Frame: “There are ___ fish.”", tier2="Put a counter on each fish, then move the counters into a five frame.",
                 watch="Starting again at 1 on the fourth fish. Response: “We said 1, 2, 3. What comes next?”",
                 stuck="Reteach the prerequisite: say the numbers 1 to 5 in order. Jump on 5 mats and say a number on each.",
                 tools=[{"k": "counters", "n": 5, "color": "yellow"}, {"k": "numcards", "from": 4, "to": 5}]),
            _S(["Put 5 toy fish in a line. Count 3 with the class: 1, 2, 3.", "Children touch the next fish: 4, then 5.", "Find the number card 5."],
               ["Point to the blue numbers 1, 2, 3.", "Point to the next fish: 4, 5. Circle 5."], "“1, 2, 3 ... 4, 5. The last number tells how many: 5.”",
               [_TF(5), {"k": "numcards", "from": 4, "to": 5}]),
            best=[CM(5, "fish", "line"), TF5(5), bt.NC(4, 5)], tools=(CM(5, "fish", "line"), bt.NC(4, 5)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many fish.', choices=[4, 5, 6], answer=5,
                          correct_when='Points to or taps 5: 5 fish', tool={'k': 'countmat', 'n': 5, 'kind': 'fish', 'layout': 'line'}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (how many? circle the number): new apples (4), cars (5) and flowers (4), then the ducks (5)
for _k, _pl, _n, _at in (("apple", "apples", 4, 1), ("car", "cars", 5, 2), ("flower", "flowers", 4, 3)):
    add_problem(L, "youdo", dict(stars=1, prompt=f"How many {_pl}? Circle the number.",
                                 svg=stack(line_of(_k, _n, s=70, gap=18), _NC45(), gap=30), a=str(_n)),
                dict(intro=f"Here are some {_pl}. How many?", steps=[f"Touch each {_k}.", "Say " + ", ".join(str(i + 1) for i in range(_n)) + ".", f"The last number is {_n}.", f"Circle {_n}."],
                     point=f"★ Count {_n} {_pl} and find the number {_n}.", ell=f"Frame: “There are {_n} {_pl}.”", tier2=f"Put a counter on each {_k} as you count.",
                     tell="“Touch each one. The last number tells how many.”",
                     watch=f"Circling {9 - _n} (missed or counted a {_k} twice). Response: “Touch each {_k} again, slowly.”",
                     stuck="Reteach the prerequisite: one touch, one number. Move 5 real counters into a line as you count them.",
                     tools=[{"k": "counters", "n": _n, "color": "red"}, {"k": "numcards", "from": 4, "to": 5}]),
                _S([f"Put a counter on each {_k}.", "Move the counters into a five frame." + (" 1 box is empty: 4." if _n == 4 else " Full: 5.")],
                   [f"Cross off each {_k} as you count.", "Circle the number you said last."], f"“The last number tells how many: {_n}.”",
                   [_TF(_n), {"k": "numcards", "from": 4, "to": 5}]),
                best=[CM(_n, _k, "line"), TF5(_n), bt.NC(4, 5)], tools=(TF5(_n), bt.NC(4, 5)),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that shows how many {_pl}.', choices=[4, 5, 6], answer=_n,
                              correct_when=f'Points to or taps {_n}: {_n}', tool={'k': 'countmat', 'n': _n, 'kind': _k, 'layout': 'line'}),
                at=_at)
move(L, "youdo", 0, 3)               # the ducks (3 and 2 in rows, too tall for a third problem on the sheet) go fourth: ★, Extra Practice
set_stars(L["youdo"][4], 2)          # "Color 4 balls" (count out 4 and stop) follows as ★★
_O = "Reteach the prerequisite: one touch, one number. Move 5 real counters into a line as you count them."
_N = "Reteach the prerequisite: say the numbers 1 to 5 in order. Jump on 5 mats and say a number on each."
fill_teacher(L, {
    "prereq": [(None, _N), (None, None)],
    "ido": [(None, _O), (None, "Reteach the prerequisite: same amount. Match 5 counters to 5 dots, 1 to 1: none left over.")],
    "wedo": [(None, None), (None, "Reteach the prerequisite: count a set, then find the number. Count 4 counters, then point to the card 4."),
             (None, "Reteach the prerequisite: 4 or 5? Put a counter on each picture and fill a five frame: 4 has 1 empty box."),
             (None, "Reteach the prerequisite: the last number tells how many. Count 3 cubes, then ask “How many?”"),
             (None, "Reteach the prerequisite: count cubes by touch. Count the 2 shapes on the table first, then in the bag.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _O),
              (None, "Reteach the prerequisite: count out and stop. Give me 3 counters from a pile, then 4."),
              (None, "Reteach the prerequisite: big is not more. Count 2 big blocks and 3 small blocks: which has more?"),
              (None, "Reteach the prerequisite: same amount. Put a counter on each dice dot, then draw a dot for each counter.")],
    "exit": [("“Count the cookies out loud. Touch each one. How many?”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many? Circle the number." problems
