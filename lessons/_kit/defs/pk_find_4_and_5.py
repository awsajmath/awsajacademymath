"""PK4 · Find 4 and 5.
Sources: WRM Reception Autumn Block 5 (1, 2, 3, 4, 5) Step 1: the teaching slides (How many? 4 chicks, dice 5,
5 strawberries, dice 4; Match the number; Which show 4? Which show 5?; There are 4 / 5 ___; sort cards into 2 hoops),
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
        vocab=[("count", "touch each one, say a number"), ("altogether", "all of them"), ("same amount", "the same how many")],
        svg=side(caption(touch_count("button", 4, s=70, gap=16), "count"),
                 caption(loop_around(dice_of("flower", 5, s=170, ps=58)), "altogether"),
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
             a="5 (touches each cookie once and says “5 altogether”)"),
    ],
)
L["sheet_skip"] = ["learn", "ido", "wedo"]   # a list (the same as the set {"learn", "ido", "wedo"}) so the lesson stays JSON-safe

# ---------- Guide D (Reception Aut B5 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Autumn · Block 5 · Step 1 · Find 4 and 5"
L["guide_url"] = "https://drive.google.com/file/d/1B5yA97I4RtC9CaoZ2XqaST11HSmh_C7d/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>4 and 5 can look different but still be the same amount. Children check by touching and counting each one: “There are 4 / 5 ___. I counted 4 / 5.”</p>
<div class="dnm"><b>Do not miss:</b> the last number you say tells how many. A spread-out 4 is not more than a close-together 5: count to check.</div>
<h4>Key model</h4><p>Picture cards (chicks, dice, pencils) sorted into a 4 hoop and a 5 hoop.</p>
<h4>Avoid</h4><p>Adding or taking away, writing numerals, and counting past 5. Calling a bigger or spread-out picture “more” without counting.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud; children point first, then circle. Rotate: size, sorting.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Say the number names 1 to 5 in order: touch 5 stones.</li><li>Touch and count 3 apples; the last number tells how many: 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 4 objects touching each one once, pause. Count real objects one by one, moving each into a line, before any dice or pictures.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count</b> = touch each one and say a number</li><li><b>altogether</b> = all of them</li><li><b>same amount</b> = the same how many</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there altogether?”</li><li>“How many did you count?”</li><li>“Where can you see 4 / 5?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, check it. Chant 1 to 5 first, then touch and count; stress the last number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Chant 1 to 5 together.</li><li>Touch and count each set: 4 chicks.</li><li>Say the last number: “There are 4 chicks.”</li><li>Count 5 strawberries, then see 5 on a dice: same amount.</li></ol>
<h4>Watch for</h4><ul><li><b>Skips or touches one twice:</b> “Touch each one. One number for each.” Move the objects into a line.</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Match a picture to the number 4 or 5, sort picture cards into 2 hoops (stand up for 5, sit for 4), say the sentence, then the feely bag.</p>
<h4>Watch for</h4><ul><li><b>Counts again when asked how many:</b> “You said 5, so there are 5.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the picture. Check every child's first ★ problem within 2 minutes. Counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count, recognize, find 4 and 5. Do 4 before 5. Leave the spread-out stars (★★) and the dice drawing (★★★) until counting 4 and 5 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Count 5 cookies aloud: touches each once and says “5 altogether”.</li><li>If time: “Give me 4 counters. Now point to a card that also shows 4.”</li></ul>
<h4>Show call</h4><p>Hold up two picture cards: 4 cups and 5 spoons. “Which shows 5? How do you know?” A child counts to prove it.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4-box warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I counted ___.” “There are 4 / 5 ___.” “There are ___ altogether.” “I can see ___.”</p><h4>Support</h4><p>Counters, a five frame and fingers to count out 4 and 5.</p>
<h4>Resources</h4><p>WRM Reception Autumn Block 5 Step 1 slides and adult-led ideas (hoop sort, picture cards, feely bag); sheet ideas from the MW4K Count the Pictures and Identifying Number 4s sheets, redrawn. Materials: 2 hoops, picture cards showing 4 and 5, multilink cubes, a feely bag, counters, a big dice.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
                      tier2="Read every question aloud. Let children point before they circle. Help: hold up a real big ball and a small ball; line up 3 toy cars; put real fruit and a toy car on the table and ask “Can we eat it?”")
for p, g in zip(L["prereq"], [
    _gd(point="Say the number names 1 to 5 in order: each number is 1 more, one for each stone.", say="“Touch a stone, say a number. Next stone, next number.”", ell="Choral count 1 to 5 with a clap on each number, then alone.",
        tier2="Put 5 real mats on the floor; the child jumps from mat to mat and says each number.",
        watch="Saying numbers out of order (1, 2, 4). Response: chant 1 to 5 slowly together, pointing to each stone."),
    _gd(point="Touch each one; the last number tells how many.", say="“How many apples altogether? How do you know?”", ell="Frame: “There are 3 apples.”",
        tier2="Give 3 real counters; the child moves each one as they count.",
        watch="Counting again from 1 when asked how many. Response: “You said 3 last. The last number tells how many. So there are 3.”",
        stuck="Gate: if a child cannot count 4 objects touching each once, count real objects in a line before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Touch each one and say a number. The last number tells how many.",
                       ell="Pre-teach 3 words: count (touch and say), altogether (arms round the group), same amount (two hands level).",
                       student="“There are 4 ___. I counted 4.” Rehearse: choral, partner, on your own.",
                       tier2="Model first with real objects on a five frame or in a line. Leave them out while the child says the total.")
for p, g in zip(L["ido"], [
    _gd(point="Touch and count 4 chicks; the last number is how many.", say="“Touch each one. One number for each. How many? How do you know?”", student="“There are 4 chicks.”",
        ell="Children echo each number and show a finger for each chick.", tier2="Count 4 toy animals moved one by one into a line.",
        watch="Skipping a chick or saying 5. Response: “Touch each one once. Let's count again together.”"),
    _gd(point="5 looks different as strawberries and as a dice, but it is the same amount.", say="“How many dots? We know this pattern. Count to check.”",
        student="“There are 5 strawberries. There are 5 dots.”", ell="Gesture “same”: two hands level.", tier2="Count the strawberries first; cover the dice until then.",
        watch="Thinking the spread-out strawberries are more. Response: “Count them. 5 and 5. Same amount.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Match a picture to 4 or 5: count it, because big things are not always more.", say="“This shows ___. How do you know?”", student="“There are 5 dots.” “There are 4 pencils.”",
        ell="Say the number word as you point to the card: four, five.", tier2="Forced choice: “Is this 4 or 5?” before “How do you know?”",
        watch="Joining the pencil pot to 5 because it is big. Response: “Count the pencils. Touch each one.”"),
    _gd(point="Count each card, then sort it into the 4 hoop or the 5 hoop.", say="“Does it show 4 or 5? Count to check.”", student="“It shows 5. It goes in the 5 hoop.”",
        ell="Stand up for 5, sit down for 4. Say “4” or “5” together.", tier2="Start with 4 only (find the cards that show 4), then add 5.",
        watch="Guessing from a glance at a new pattern. Response: “We know dice patterns. For the others, count to check.”"),
    _gd(point="Say the total in a sentence: the number and what we counted.", say="“How many pencils? Say it all.”", student="“There are 5 pencils.”",
        ell="Stem on the board: “There are ___ ___.” Choral, partner, then alone.", tier2="Touch real pencils while the class counts.",
        watch="Saying only “5”. Response: “5 what? There are 5 ...”"),
    _gd(point="Count by touch, without looking.", say="“How do you know it has 4 cubes?”", student="“I counted 4.”",
        ell="Teach “feel” and “no peeking”: hand in the bag, eyes on me.", tier2="First count the two shapes on the table, then put them in the bag.",
        watch="Pulling out the bigger shape. Response: “Count the cubes with your fingers. 4 or 5?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count 5 ducks and find the number 5.", ell="Frame: “There are 5 ducks.”", tier2="Put a counter on each duck as you count.",
        steps="1. Touch each duck. 2. Say 1, 2, 3, 4, 5. 3. The last number is 5. 4. Circle 5.", tell="“Touch each one. The last number tells how many.”",
        watch="Circling 4 (missed a duck). Response: “Touch each duck again, slowly.”"),
    _gd(point="Count out 4 from a group of 5: stop when you say 4, because 4 is how many we need.", ell="Say “color 4” and show 4 fingers.", tier2="Count out 4 real counters first and put one on each ball.",
        steps="1. Touch a ball, say 1, color it. 2. Then 2, 3, 4. 3. Stop at 4. 4. One ball stays white.", tell="“Stop when you say 4.”",
        watch="Coloring all 5. Response: “How many did you color? We need 4. Stop at 4.”"),
    _gd(point="★★ A spread-out 4 is not more than a close-together 5.", ell="Frame: “There are 5 stars.”", tier2="Put a counter on each star, then line the counters up.",
        steps="1. Count the big stars: 4. 2. Count the small stars: 5. 3. Circle the box with 5.", tell="“Big stars are not more stars. Count them.”",
        watch="Circling the big stars. Response: “Count them. Is it 4 or 5?”"),
    _gd(point="★★★ Show the same amount as a dice: 4.", ell="Frame: “I drew 4 dots.”", tier2="Put 4 counters in the box first, then draw a dot on each place.",
        steps="1. Count the dots on the dice: 4. 2. Draw one dot. 3. Count as you draw: 2, 3, 4. 4. Count your dots to check.", tell="“Same amount: 4 dots and 4 dots.”",
        watch="Drawing 5 or more. Response: “Count your dots. Do you have 4? Cross one out.”", reveals="Can count out a set to match. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count a set of 5 aloud; the last number tells how many.", reveals="Counts to 5 one to one and says “5 altogether”. Note who touches twice or counts again.",
        ell="Frame: “There are 5 cookies.”", tier2="Allow the child to move each cookie card as they count.",
        watch="Touching one cookie twice (says 6). Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
w.w4(L, [w.dots(3), w.old(L, 0, "last month"), w.shape_pick("circle", ["triangle", "square", "circle"], "circle", when="last week"), w.old(L, 1, "last term")])
