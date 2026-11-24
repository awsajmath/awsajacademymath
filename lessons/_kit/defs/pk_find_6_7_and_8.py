"""PK4 · Find 6, 7 and 8 (Block 9).
Sources: WRM Reception Spring Block 3 (6, 7, 8) Step 1: the teaching slides (how many can you see? a ten frame of 8;
sort the cards into 6, 7 and 8: dice, chicks, fingers, ten frames, pencils; "There are 6 chicks.", "There are 7
fingers.", "There are 8 pencils."; your turn: sort picture cards into three hoops), the step page (notes and guidance,
adult-led ideas) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_a import side, stack, frame, numcards, numcard, line_of, grid_of, dice, pos, pot, match, scat, card
from defs._w07_k import _w
from defs._pk_b4 import V, W, F, die, pick, rings, attach, tenframe, hands, sky, parts, jug, dotplate, P6



L = dict(
    id="PK_Find_6_7_and_8", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "numbertrack"],
    grade="PK4",
    title="Find 6, 7 and 8",
    ican="I can find 6, 7 and 8.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Reception · Spring Block 3 · Step 1",
    warm_domains=["Number", "Number", "Time", "Position"],
    warm=[],
    prereq=[
        dict(q=f'Count the ducks. How many?{V(line_of("duck", 5, s=64, gap=20))}', a="5", slide="Count the ducks. How many?"),
        dict(q=f'Circle the 5.{V(numcards([4, 5, 2], w=70, h=80, fs=56, gap=30, write=False))}', a="the middle card (5)", slide="Circle the 5."),
    ],
    intro=dict(
        vocab=[("how many", "count them: the last number we say"), ("altogether", "all of them"), ("same", "an equal amount")],
        svg=side(tenframe(7, s=70), F(die(6, s=110), pad=6), F(grid_of("chick", 8, per=4, s=48, gap=10)), gap=40),
        rule="Touch and count. The last number tells how many.",
        stem="There are ___.",
    ),
    ido=[
        dict(prompt="How many can you see?", svg=tenframe(8, s=100), a="8. “I can see 8.”",
             notes="SAY: 'How many counters?' Touch and count: 1 to 8. SAY: 'The last number is 8. There are 8 altogether.' "
                   "All say: 'I can see 8.' Point out the full top row: 5, then 6, 7, 8."),
        dict(prompt="There are 6 chicks. Is the dice 6 too?", svg=side(F(grid_of("chick", 6, per=3, s=70, gap=16)), F(die(6, s=150), pad=8), gap=60),
             a="Yes. 6 chicks and 6 dots: both 6.",
             notes="Count the chicks together: 1 to 6. SAY: 'There are 6 chicks.' Count the dots on the dice: 6. "
                   "SAY: 'Chicks and dots look different. Both are 6.'"),
    ],
    wedo=[
        dict(prompt="Count the fingers. How many?", svg=hands(7, s=150), a="7. “There are 7 fingers.”",
             notes="Children hold up 5 fingers, then 2 more. Count together: 1 to 7. All say: 'There are 7 fingers.'"),
        dict(prompt="Count the pencils. How many?", svg=pot(8, s=70), a="8. “There are 8 pencils.”",
             notes="A child points to each pencil while the class counts. ASK: 'How many altogether?' All say: 'There are 8 pencils.'"),
        dict(prompt="Sort the cards: 6, 7 or 8?", svg=stack(side(card(tenframe(7, s=40), size=170), card(die(6, s=110), size=170), card(grid_of("chick", 8, per=4, s=36, gap=8), size=170), gap=30),
                                                             numcards([6, 7, 8], w=80, h=90, fs=60, gap=110, write=False), gap=30),
             a="ten frame: 7; dice: 6; chicks: 8",
             notes="Put 3 hoops on the floor with the numbers 6, 7 and 8. A child counts each card and puts it in the right hoop. "
                   "ASK: 'How do you know?' Children say: 'There are 7. I counted.'"),
        dict(prompt="Count out 6 buttons from the pile.", svg=scat("button", 10, w=460, h=230, s=60, seed=5), a="6 buttons counted out (4 left in the pile)",
             notes="Put a pile of real buttons on a tray. A child moves one at a time and counts to 6, then stops. "
                   "ASK: 'Why did you stop?' SAY: 'We stop at 6.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the strawberries. Circle the number.",
             svg=_w(side(grid_of("strawberry", 6, per=3, s=60, gap=16), stack(*[numcard(n, w=56, h=62, fs=44) for n in (6, 7, 8)], gap=10), gap=50)),
             a="6"),
        dict(stars=1, prompt="Circle the ten frame with 8.", svg=_w(stack(F(tenframe(7, s=40)), F(tenframe(8, s=40)), gap=14)),
             a="the bottom ten frame (8)"),
        dict(stars=2, prompt="Color 7 balls.", svg=_w(rings(10, per=4, s=56, gap=16)),
             a="7 balls colored; 3 left white"),
        dict(stars=3, prompt="Match each card to its number.",
             svg=match([die(6, s=90), hands(7, s=80), grid_of("fish", 8, per=4, s=36, gap=8)], [8, 6, 7], gap=50, vgap=18),
             a="dice to 6; fingers to 7; fish to 8"),
    ],
    exit=[
        dict(wide=True, prompt="Count the dots. Point to the number.", svg=side(dotplate(P6["ring"], s=200), numcards([6, 7, 8], w=80, h=96, fs=64, gap=30, write=False), gap=70),
             work="", a="6 (points to the 6 card); then counts out 8 cubes from a pile"),
    ],
)
L["warm4"] = [
    W("Count the dots.", die(4, s=130), "4", "Count the dots.", "Number", "fluency"),
    W("How many dots? Do not count.", parts(3, 2, step=34, r=13), "5 (3 and 2)", "How many dots? Do not count.", "Number", "last week"),
    W("Circle the night picture.", side(sky(True, s=130), sky(False, s=130), gap=30), "the dark picture with the moon (on the right)", "Circle the night picture.", "Time", "last month"),
    W("Circle the cat <b>under</b> the table.", side(F(pos("cat", "on", "table", W=170, H=140)), F(pos("cat", "under", "table", W=170, H=140)), gap=24),
      "the picture on the right (the cat is under the table)", "Circle the cat under the table.", "Position", "last term"),
]
L["student_intro"] = "In this lesson we will find 6, 7 and 8."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 1 · Find 6, 7 and 8"
L["guide_url"] = "https://drive.google.com/file/d/1pObWlBopEXPuMQTcGKQB38p_laP07EsS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>6, 7 and 8 can be found in many pictures: dice, dots, fingers, chicks, pencils. “There are 7 fingers.”</p>
<div class="dnm"><b>Do not miss:</b> one touch, one number. The last number tells how many.</div>
<h4>Key model</h4><p>A ten frame: a full top row (5), then 6, 7, 8 below.</p>
<h4>Avoid</h4><p>Numbers past 8. Writing numbers. Mixing up “how many” and “which number”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: dots (fluency), see 5 as 3 and 2 (last week), day and night (last month), position (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 5 ducks.</li><li>Point to the numeral 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects with one touch each, stay inside 5: count 5 objects into a bowl together.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>how many</b> = count them: the last number we say</li><li><b>altogether</b> = all of them</li><li><b>same</b> = an equal amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many can you see?”</li><li>“How many altogether?”</li><li>“Where else can you find 7?”</li></ul>
<h4>Routine</h4><p>Touch, count, say the last number, say the stem.</p>
<h4>Resources</h4><p>Ten frames, counters, dice, picture cards of 6, 7 and 8, 3 hoops, numeral cards 6, 7, 8, a pencil pot, buttons.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 8 on a ten frame: “I can see 8.”</li><li>6 chicks and a dice of 6: both 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Recounts to answer “how many”:</b> “You said 8 last. There are 8.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Count 7 fingers, 8 pencils, sort cards into 6, 7 and 8 hoops, count out 6 from a pile.</p>
<h4>Watch for</h4><ul><li><b>Spread out means more:</b> spread 6 buttons, then bunch them. “Count: still 6.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and a ten frame on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: count and circle the number. Leave the coloring (★★) and matching (★★★) until counting to 8 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>The child counts the dots on the plate and points to 6.</li><li>The child counts out 8 cubes from a pile: “There are 8 altogether.”</li></ul>
<h4>Show call</h4><p>Flash a dot plate of 7. “How many? Where else can you find 7 in the room?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___.” “I can see ___.” “There are ___ altogether.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 1 slides and adult-led ideas (picture cards and three hoops), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; cover the 2 and say 3; look out of the window; use a real table and a toy cat.")
L["learn_guide"] = _gd(intro="In this lesson we will find 6, 7 and 8.",
                       point="We count to find how many. The last number tells how many.",
                       ell="Pre-teach 3 words: how many (open hands, shrug), altogether (sweep arms round all of them), same (two hands level).",
                       student="“There are ___.” Rehearse: choral, partner, on your own.",
                       tier2="Real objects to touch and move. Say “six”, “seven”, “eight” before showing the numeral card.")
attach(L,
    prereq=[
        _gd(intro="In this problem we count the ducks. How many?", steps=["Touch each duck once.", "Say one number for each.", "Say the last number: 5."],
            tools=[{"k": "counters", "n": 5, "color": "yellow"}],
            point="Count 5 with one touch each: each duck gets one number. The last number is how many.", say="“How many ducks? How do you know?”", ell="Frame: “There are 5 ducks.”",
            tier2="Put a counter on each duck as you count.",
            watch="Skipping a duck. Response: “One touch, one number. Put a counter on each duck.”"),
        _gd(intro="In this problem we find the number 5.", steps=["Look at each card.", "Say each number.", "Circle 5."],
            tools=[{"k": "numbertrack", "from": 1, "to": 5, "marker": 5}],
            point="The numeral 5 stands for 5 things: 5 fingers, 5 dots.", say="“Show me the 5. How many fingers is that?”", ell="Hold up 5 fingers and say “five”.",
            tier2="Match a dice of 5 to the 5 card.",
            watch="Circling 2. Response: “Count 5 fingers. Which card says five?”",
            stuck="Gate: if numerals to 5 are not secure, match dot plates to numeral cards 1 to 5 first."),
    ],
    ido=[
        _gd(intro="In this problem we count the counters on the ten frame.", steps=["Touch each counter.", "Count: 1 to 8.", "Say: “I can see 8.”"],
            tools=[{"k": "tenframe", "count": 8}],
            point="The last number tells how many, because we gave each counter one number.", say="“How many can you see? How do you know?”", student="“I can see 8.”",
            ell="Frame: “I can see ___.”", tier2="Build 8 on a real ten frame.",
            watch="Counting a counter twice. Response: “Touch each one once. Then the last number is how many.”"),
        _gd(intro="In this problem we count chicks and dots.", steps=["Count the chicks: 6.", "Count the dots: 6.", "Say: “Both are 6.”"],
            tools=[{"k": "counters", "n": 6, "color": "yellow"}],
            point="Different pictures can show the same number: 6 chicks and 6 dots are both 6.", say="“Is it 6 too? How do you know?”", student="“There are 6 chicks. There are 6 dots.”",
            ell="Two hands level: “the same”.", tier2="Put a counter on each chick and each dot.",
            watch="Thinking different pictures are different numbers. Response: “Count both. 6 and 6. Match them: none left over.”"),
    ],
    wedo=[
        _gd(intro="In this problem we count fingers.", steps=["Show 5 fingers.", "Show 2 more.", "Count: 1 to 7.", "Say: “There are 7 fingers.”"],
            tools=[{"k": "tenframe", "count": 7}],
            point="7 is 5 and 2 more: a full hand and 2 fingers.", say="“How many fingers? How do you know?”", student="“There are 7 fingers.”",
            ell="Frame: “There are ___ fingers.”", tier2="Touch each finger to the table as you count.",
            watch="Counting the thumb twice. Response: “Touch each finger once. One hand is 5. Then 6, 7.”"),
        _gd(intro="In this problem we count the pencils.", steps=["Point to each pencil.", "Count: 1 to 8.", "Say: “There are 8 pencils.”"],
            tools=[{"k": "counters", "n": 8, "color": "red"}],
            point="Count to 8, one touch each. Moving each pencil shows it is counted.", say="“How many altogether? How do you know you got them all?”", student="“There are 8 pencils.”",
            ell="Frame: “There are ___ pencils.”", tier2="Take each pencil out of a real pot as you count.",
            watch="Losing track. Response: “Move each pencil as you count it, so you know it is counted.”"),
        _gd(intro="In this problem we sort the cards into 6, 7 and 8.", steps=["Count the card.", "Say the number.", "Put it with its number."],
            tools=[{"k": "tenframe", "count": 7}, {"k": "counters", "n": 8, "color": "yellow"}],
            point="Count each card, then match the amount to 6, 7 or 8.", say="“Where does this card go? How do you know?”", student="“There are 7. It goes in the 7 hoop.”",
            ell="Frame: “It goes with ___.”", tier2="Sort 2 cards first (6 and 8), then add 7.",
            watch="Guessing without counting. Response: “Count it first. Then you know.”"),
        _gd(intro="In this problem we count out 6 from a pile.", steps=["Move one button at a time.", "Count: 1 to 6.", "Stop at 6."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count out a number and stop: the last number we say is how many we have.", say="“Give me 6. How do you know you have 6?”", student="“Here are 6.”",
            ell="Frame: “Here are ___ buttons.”", tier2="Move each button onto a ten frame.",
            watch="Not stopping at 6. Response: “What number do we stop at? When you say 6, you have 6.”"),
    ],
    youdo=[
        _gd(intro="In this problem we count the strawberries.", steps=["Touch each strawberry.", "Count: 1 to 6.", "Circle 6."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count 6 strawberries, one touch each, and find the number 6.", ell="Frame: “There are 6 strawberries.”", tier2="Put a counter on each strawberry.",
            tell="“Touch each one once.”",
            watch="Circling 7. Response: “Count again. One touch each.”"),
        _gd(intro="In this problem we find the ten frame with 8.", steps=["Count each ten frame.", "Find 8.", "Circle it."],
            tools=[{"k": "tenframe", "count": 8}],
            point="The full top row is 5. 5 and 3 more is 8.", ell="Frame: “This ten frame has 8.”", tier2="Say “5” for the full row, then count on.",
            tell="“The top row is 5.”",
            watch="Circling 7. Response: “The top row is 5. Count on the bottom row: 6, 7, 8.”"),
        _gd(intro="In this problem we color 7 balls.", steps=["Color one ball.", "Count as you color.", "Stop at 7."],
            tools=[{"k": "counters", "n": 7, "color": "red"}],
            point="★★ Count out 7 and stop: when you say 7, you have 7.", ell="Frame: “I colored 7 balls.”", tier2="Put counters on 7 balls first.",
            tell="“Stop at 7.”",
            watch="Coloring all 10. Response: “Count. Stop when you say 7.”"),
        _gd(intro="In this problem we match each card to its number.", steps=["Count the first card.", "Draw a line to its number.", "Do the next card."],
            tools=[{"k": "counters", "n": 8, "color": "yellow"}],
            point="★★★ Count each card, then join it to its numeral.", ell="Frame: “There are ___. It goes with ___.”", tier2="Do one card with the teacher.",
            tell="“Count first. Then draw a line.”",
            watch="Matching by position, not by count. Response: “Count the dots. Find that number.”", reveals="Links quantity to the numeral. Skip if overloaded."),
    ],
    exit=[
        _gd(intro="In this problem we count the dots and find the number.", steps=["Touch each dot: 1 to 6.", "Point to 6.", "Count out 8 cubes from a pile."],
            tools=[{"k": "counters", "n": 6, "color": "red"}],
            point="Count to find how many; link to the numeral; count out 8 and stop.", reveals="Counts the plate (6), points to 6, counts out 8 and stops. Note who recounts.",
            ell="Frame: “There are 6.”", tier2="Allow the child to touch the dots.",
            watch="Losing the start on the ring of dots. Note it; do not correct during the exit ticket."),
    ],
)
