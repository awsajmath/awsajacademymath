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
        vocab=[("how many", "count them: the last number we say"), ("in all", "all of them"), ("same", "an equal amount")],
        svg=side(tenframe(6, s=70), F(grid_of("chick", 7, per=4, s=48, gap=10)), hands(8, s=100), gap=40),
        rule="Touch and count. The last number tells how many.",
        stem="There are ___.",
    ),
    ido=[
        dict(prompt="How many can you see?", svg=tenframe(8, s=100), a="8. “I can see 8.”",
             notes="SAY: 'How many counters?' Touch and count: 1 to 8. SAY: 'The last number is 8. There are 8 in all.' "
                   "All say: 'I can see 8.' Point out the full top row: 5, then 6, 7, 8."),
        dict(prompt="There are 6 chicks. Does the dot card show 6 too?", svg=side(F(grid_of("chick", 6, per=3, s=70, gap=16)), F(die(6, s=150), pad=8), gap=60),
             a="Yes. 6 chicks and 6 dots: both 6.",
             notes="Count the chicks together: 1 to 6. SAY: 'There are 6 chicks.' Count the dots on the dot card: 6. "
                   "SAY: 'Chicks and dots look different. Both are 6.'"),
    ],
    wedo=[
        dict(prompt="Count the fingers. How many?", svg=hands(7, s=150), a="7. “There are 7 fingers.”",
             notes="Children hold up 5 fingers, then 2 more. Count together: 1 to 7. All say: 'There are 7 fingers.'"),
        dict(prompt="Count the pencils. How many?", svg=pot(8, s=70), a="8. “There are 8 pencils.”",
             notes="A child points to each pencil while the class counts. ASK: 'How many in all?' All say: 'There are 8 pencils.'"),
        dict(prompt="Sort the cards: 6, 7 or 8?", svg=stack(side(card(tenframe(7, s=40), size=170), card(die(6, s=110), size=170), card(grid_of("chick", 8, per=4, s=36, gap=8), size=170), gap=30),
                                                             numcards([6, 7, 8], w=80, h=90, fs=60, gap=110, write=False), gap=30),
             a="ten frame: 7; dot card: 6; chicks: 8",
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
        dict(stars=2, prompt="Color 7 circles.", svg=_w(rings(10, per=4, s=56, gap=16)),
             a="7 circles colored; 3 left white"),
        dict(stars=3, prompt="Match each card to its number.",
             svg=match([die(6, s=90), hands(7, s=80), grid_of("fish", 8, per=4, s=36, gap=8)], [8, 6, 7], gap=50, vgap=18),
             a="dot card to 6; fingers to 7; fish to 8"),
    ],
    exit=[
        dict(wide=True, prompt="Count the dots. Point to the number.", svg=side(dotplate(P6["ring"], s=200), numcards([6, 7, 8], w=80, h=96, fs=64, gap=30, write=False), gap=70),
             work="", a="6 (points to the 6 card); then counts out 8 cubes from a pile"),
    ],
)
L["warm4"] = [
    W("Count the dots.", die(4, s=130), "4", "Count the dots.", "Number", "fluency"),
    W("How many dots? Do not count.", parts(3, 2, step=34, r=13), "5 (3 and 2)", "How many dots? Do not count.", "Number", "last week"),
    W("Circle the night picture.", side(sky(True, s=130), sky(False, s=130), gap=30), "the night (right)", "Circle the night picture.", "Time", "last month"),
    W("Circle the cat <b>under</b> the table.", side(F(pos("cat", "on", "table", W=170, H=140)), F(pos("cat", "under", "table", W=170, H=140)), gap=24),
      "the right picture", "Circle the cat under the table.", "Position", "last term"),
]
L["student_intro"] = "In this lesson we will find 6, 7 and 8."
L["sheet_skip"] = ["learn", "ido", "wedo"]

# ---------- Guide D (Reception Spr B3 Step 1), keyed to problem types ----------
L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 3 · Step 1 · Find 6, 7 and 8"
L["guide_url"] = "https://drive.google.com/file/d/1pObWlBopEXPuMQTcGKQB38p_laP07EsS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>6, 7 and 8 can be found in many pictures: dot cards, fingers, chicks, pencils. “There are 7 fingers.”</p>
<div class="dnm"><b>Do not miss:</b> one touch, one number. The last number tells how many.</div>
<h4>Key model</h4><p>A ten frame: a full top row (5), then 6, 7, 8 below.</p>
<h4>Avoid</h4><p>Numbers past 8. Writing numbers. Mixing up “how many” and “which number”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: dots (fluency), see 5 as 3 and 2 (last week), day and night (last month), position (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 5 ducks.</li><li>Point to the numeral 5.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count 5 objects with one touch each, stay inside 5: count 5 objects into a bowl together.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>how many</b> = count them: the last number we say</li><li><b>in all</b> = all of them</li><li><b>same</b> = an equal amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many can you see?”</li><li>“How many in all?”</li><li>“Where else can you find 7?”</li></ul>
<h4>Routine</h4><p>Touch, count, say the last number, say the stem.</p>
<h4>Resources</h4><p>Ten frames, counters, dot cards, picture cards of 6, 7 and 8, 3 hoops, numeral cards 6, 7, 8, a pencil pot, buttons.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 8 on a ten frame: “I can see 8.”</li><li>6 chicks and a dot card with 6: both 6.</li></ol>
<h4>Watch for</h4><ul><li><b>Recounts to answer “how many”:</b> “You said 8 last. There are 8.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the top row of a ten frame is counted (1 to 5); children count on 6, 7 and circle 7. Then count 7 fingers, 8 pencils, sort cards into 6, 7 and 8 hoops, count out 6 from a pile.</p>
<h4>Watch for</h4><ul><li><b>Spread out means more:</b> spread 6 buttons, then bunch them. “Count: still 6.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud and point to the pictures. Counters and a ten frame on each table.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (count, then circle the number). Leave the ten frame of 8, the coloring and the matching (Extra Practice) until counting to 8 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>The child counts the dots on the plate and points to 6.</li><li>The child counts out 8 cubes from a pile: “There are 8 in all.”</li></ul>
<h4>Show call</h4><p>Flash a dot plate of 7. “How many? Where else can you find 7 in the room?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are ___.” “I can see ___.” “There are ___ in all.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 3 Step 1 slides and adult-led ideas (picture cards and three hoops), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Children do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Children point first, then circle. Help: touch each dot; cover the 2 and say 3; look out of the window; use a real table and a toy cat.")
L["learn_guide"] = _gd(intro="In this lesson we will find 6, 7 and 8.",
                       point="We count to find how many. The last number tells how many.",
                       ell="Pre-teach 3 words: how many (open hands, shrug), in all (sweep arms round all of them), same (two hands level).",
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
            tier2="Match a dot card with 5 to the 5 card.",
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
            point="Count to 8, one touch each. Moving each pencil shows it is counted.", say="“How many in all? How do you know you got them all?”", student="“There are 8 pencils.”",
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
        _gd(intro="In this problem we color 7 circles.", steps=["Color one circle.", "Count as you color.", "Stop at 7."],
            tools=[{"k": "counters", "n": 7, "color": "red"}],
            point="★★ Count out 7 and stop: when you say 7, you have 7.", ell="Frame: “I colored 7 circles.”", tier2="Put counters on 7 circles first.",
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
_NC = {"k": "numcards", "from": 6, "to": 8}
_add26(L, {
    "prereq": [
        _S(["Line up 5 toy ducks or counters.", "Touch and move each one: 1 to 5."], ["Put a counter on each duck.", "Say the last number: 5."],
           "“The last number tells how many: 5.”", [_TF(5), {"k": "fingers", "n": 5}]),
        _S(["Lay number cards 4, 5 and 2.", "Hold up 5 fingers. Find the card that says 5."], ["Point along a number track: 1, 2, 3, 4, 5.", "Find 5. Circle the card with 5."],
           "“This is 5. 5 is one hand.”", [{"k": "numcards", "from": 1, "to": 5}, {"k": "fingers", "n": 5}]),
    ],
    "ido": [
        _S(["Put 8 counters in a real ten frame: 5 on top, 3 below.", "Count: 5, then 6, 7, 8."], ["Point to the full top row: 5.", "Count on: 6, 7, 8."],
           "“5 and 3 more: 8. The last number is 8.”", [_TF(8), {"k": "fingers", "n": 8}]),
        _S(["Put a counter on each chick, then on each dot.", "Line up the 2 rows side by side: they match."], ["Draw a line from each chick to a dot.", "None left over: both 6."],
           "“They look different. Both are 6.”", [{"k": "dotcards", "n": 6, "layout": "dice"}, _TF(6)]),
    ],
    "wedo": [
        _S(["Hold up 5 fingers on one hand and 2 on the other.", "Count each finger: 1 to 7."], ["Put a counter in a ten frame for each finger.", "5 on top, 2 below: 7."],
           "“5 and 2 more: 7 fingers.”", [{"k": "fingers", "n": 7}, _TF(7)]),
        _S(["Take the 8 pencils out of the pot.", "Lay them in a line and count: 1 to 8."], ["Put a counter on each pencil.", "Move the counters to a ten frame: 8."],
           "“There are 8 pencils in all.”", [_TF(8), {"k": "counters", "n": 8, "color": "red"}]),
        _S(["Put 3 hoops with the cards 6, 7 and 8.", "Put a counter on each thing on a card and count.", "Put the card in its hoop."], ["Point to each card and count.", "Point to the number you said last."],
           "“Count it, then sort it: 7, 6, 8.”", [_TF(7), {"k": "dotcards", "n": 6, "layout": "dice"}, _NC]),
        _S(["Put a pile of 10 real buttons on a tray.", "Move 1 button at a time into a ten frame.", "Stop when you say 6."], ["Put 6 counters in a ten frame: 5 and 1 more.", "Stop at 6."],
           "“We need 6. Stop when you say 6.”", [_TF(6), {"k": "counters", "n": 10, "color": "red"}]),
    ],
    "youdo": [
        _S(["Put a counter on each strawberry.", "Move them to a ten frame: 5 and 1 more."], ["Cross off each strawberry as you count.", "Circle the last number you say."],
           "“The last number tells how many: 6.”", [_TF(6), _NC]),
        _S(["Fill 2 real ten frames: 7 and 8 counters.", "Count each one."], ["Look at the full top row: 5.", "Count on: 6, 7, 8. Circle the frame with 8."],
           "“5 and 3 more: 8.”", [_TF(8), _TF(7)]),
        _S(["Count out 7 counters.", "Put 1 counter on a circle, then the next, to 7.", "Color the circles with counters."], ["Color a circle and say 1.", "Go on to 7. Stop."],
           "“We need 7. Stop when you say 7.”", [{"k": "counters", "n": 7, "color": "red"}, _TF(7)]),
        _S(["Put cards 6, 7 and 8 on the table.", "Count each picture with counters.", "Put the picture by its number."], ["Count one card. Cover the others.", "Draw a line to the number you said last."],
           "“Count first. Then find that number.”", [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "fingers", "n": 7}, _NC]),
    ],
    "exit": [
        _S(["Put a counter on each dot.", "Count: 1 to 6. Find the 6 card.", "Then count out 8 cubes from a pile."], ["Touch each dot once.", "Point to the number you said last."],
           "“One touch, one number. 6.”", [{"k": "dotcards", "n": 6, "layout": "scatter"}, _NC]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 4."],
        point="The last number we say tells how many: 4.", ell="Frame: “There are 4 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dotcards", "n": 4, "layout": "dice"}],
        support=_S(["Put a counter on each dot.", "Count: 1, 2, 3, 4."], ["Draw 4 dots like the dot card.", "Tick each dot as you count."], "“The last number tells how many: 4.”",
                   [{"k": "dotcards", "n": 4}, {"k": "fingers", "n": 4}])),
    _gd(intro="In this box we see how many without counting.", steps=["Look at the 2 groups.", "See 3 and see 2.", "Say: “5.”"],
        point="We know small groups by sight: 3 and 2 make 5.", ell="Frame: “I see 3 and 2. That is 5.”", tier2="Flash 3 fingers and 2 fingers.",
        watch="Counting from 1. Response: “Look: 3 here, 2 here. 3 and 2 is 5.”", tools=[{"k": "dotcards", "n": 5, "parts": [3, 2], "flash": 2}],
        support=_S(["Show 3 red and 2 blue counters for 2 seconds.", "Cover them. Ask: “How many?”", "Uncover and check: 5."], ["Look at the 3 dots, then the 2 dots.", "Say 3, then 4, 5."],
                   "“3 and 2 make 5.”", [{"k": "dotcards", "n": 5, "parts": [3, 2], "flash": 2}, {"k": "fingers", "n": 5}])),
    _gd(intro="In this box we find the night picture.", steps=["Look at the 2 skies.", "Find the moon and the dark sky.", "Circle the night picture."],
        point="At night the sky is dark and we see the moon.", ell="Frame: “It is night. I see the moon.”", tier2="Show a day photo and a night photo.",
        watch="Circling the sunny picture. Response: “Do we see the sun at night?”", tools=[{"k": "clock", "time": "8:00"}],
        support=_S(["Act day: wake up, play. Act night: sleep.", "Hold up a sun card and a moon card."], ["Point to the sun and the moon.", "Circle the dark sky with the moon."],
                   "“Dark sky, moon: night.”", [{"k": "clock", "time": "8:00"}])),
    _gd(intro="In this box we find the cat under the table.", steps=["Look at the 2 pictures.", "Find the cat below the table.", "Circle it."],
        point="Under means below something.", ell="Frame: “The cat is under the table.” Point down.", tier2="Put a toy under a real table.",
        watch="Circling the cat on the table. Response: “Is it on top or below?”", tools=[{"k": "position", "obj": "teddy"}],
        support=_S(["Put a teddy on a table, then under it.", "Say: “on”, then “under”."], ["Point to each cat.", "Circle the one below the table."],
                   "“Under: below the table.”", [{"k": "position", "obj": "teddy"}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find 6, 7 and 8: countmat (planned: touch each one once), the ten frame (5 and some more),
# the rekenrek (5 red beads, then count on), fingers and number cards.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
CM, TF, RK, FG, NC = bt.CM, bt.TF, bt.RK, bt.FG, bt.NC
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(4), CM(4, "counter", "line")],
             [bt.FD(5, "dice", parts=[3, 2]), o("warm", 1), FG(5)],
             [bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"]), o("warm", 2)],
             [o("warm", 3), bt.TV([[1, 1, "table"], [1, 1, "cat"]], cols=3, rows=3, view="side", words=True)]],
    "prereq": [[CM(5, "duck", "line"), bt.TF5(5), FG(5)], [NC(1, 5), bt.NT(1, 5, marker=5), FG(5)]],
    "ido": [[TF(8), RK(8), FG(8)], [bt.ML(6, 6, "chick", "dot"), bt.DI(6), TF(6)]],
    "wedo": [[FG(7), TF(7), RK(7)], [CM(8, "pencil", "line"), TF(8), bt.CT(8)],
             [TF(7), bt.DI(6), NC(6, 8)], [CM(6, "button", "scatter", done_side=True), TF(6), bt.CT(10)]],
    "youdo": [[CM(6, "strawberry", "scatter"), TF(6), NC(6, 8)], [TF(8), TF(7), RK(8)],
              [bt.CT(7), TF(7), CM(7, "counter", "line")], [NC(6, 8), bt.DI(6), FG(7)]],
    "exit": [[bt.DC(6, "scatter"), NC(6, 8), CM(8, "cube", "scatter", done_side=True)]],
})
_sst(L, {
    "warm": [(bt.CT(4), bt.DC(4)), (o("warm", 1), FG(5)), (o("warm", 2), bt.SQ(["sun", "moon"], mode="sort", groups=["day", "night"])), (o("warm", 3), o("warm", 3))],
    "prereq": [(CM(5, "duck", "line"), bt.TF5(5)), (FG(5), NC(1, 5))],
    "ido": [(TF(8), FG(8)), (bt.ML(6, 6, "chick", "dot"), TF(6))],
    "wedo": [(FG(7), TF(7)), (bt.CT(8), TF(8)), (bt.CT(8), NC(6, 8)), (bt.CT(10), TF(6))],
    "youdo": [(TF(6), NC(6, 8)), (TF(8), TF(7)), (bt.CT(7), TF(7)), (bt.CT(8), NC(6, 8))],
    "exit": [(bt.CT(6), bt.DC(6, "scatter"))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
from defs._pk_a import np_pic  # noqa: E402
from defs._hands import ahand  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={"k": "dotcards", "n": 4, "layout": "dice"}),
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 (3 and 2)', tool={'k': 'dotcards', 'n': 5, 'parts': [3, 2], 'flash': 2}),
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the night (right)', tool={'k': 'clock', 'time': '8:00'}),
        dict(mode='point', prompt='Point to the cat under the table.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the right picture', tool={'k': 'position', 'obj': 'teddy'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'countmat', 'n': 5, 'kind': 'duck', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the 5.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle card (5)', tool={'k': 'numcards', 'from': 1, 'to': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. “I can see 8.”', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does the dot card show 6 too?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 6 chicks and 6 dots: both 6.', tool={'k': 'matchline', 'a': 6, 'b': 6, 'kind_a': 'chick', 'kind_b': 'dot'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Hold up the same number of fingers.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. “There are 7 fingers.”', tool={'k': 'fingers', 'n': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many pencils on your fingers.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. “There are 8 pencils.”', tool={'k': 'countmat', 'n': 8, 'kind': 'pencil', 'layout': 'line'}),
        dict(mode='sort', prompt='Put each one in its group.', groups={'6': ['dot card'], '7': ['ten frame'], '8': ['chicks']}, pics={'ten frame': np_pic(tenframe(7, s=40)), 'dot card': np_pic(die(6, s=110)), 'chicks': np_pic(grid_of('chick', 8, per=4, s=36, gap=8))}, correct_when='Moves or points each one to its group: the ten frame to 7; the dot card to 6; the chicks to 8', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='build', prompt='Count out 6 buttons from the pile.', correct_when='Builds it: 6 buttons counted out (4 left in the pile)', tool={'k': 'countmat', 'n': 6, 'kind': 'button', 'layout': 'scatter', 'done_side': True}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many strawberries.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6', tool={'k': 'countmat', 'n': 6, 'kind': 'strawberry', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the ten frame with 8.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom ten frame (8)', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='build', prompt='Put a counter on 7 circles.', correct_when='Builds it: 7 circles colored; 3 left white', tool={'k': 'counters', 'n': 7, 'color': 'red'}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['dot card', '6'], ['fingers', '7'], ['fish', '8']], pics={'dot card': np_pic(die(6, s=90)), 'fingers': np_pic(side(ahand(5, 120, tone='brown', side='L'), ahand(2, 120, tone='brown'), gap=6)), 'fish': np_pic(grid_of('fish', 8, per=4, s=36, gap=8))}, correct_when='Moves or points each one to its match: dot card to 6; fingers to 7; fish to 8', tool={'k': 'numcards', 'from': 6, 'to': 8}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 (points to the 6 card); then counts out 8 cubes from a pile', tool={'k': 'dotcards', 'n': 6, 'layout': 'scatter'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs import _pk_a as _A  # noqa: E402


def _tf_counted(n, k, s=70):
    """a ten frame of n counters; the first k already counted (their numbers written on them, white on the counter)."""
    t = tenframe(n, s=s)
    nums = "".join(f'<text x="{4+(i%5)*s+s/2}" y="{4+(i//5)*s+s/2+s*0.15}" {_A._F} font-size="{s*0.42:.0f}" font-weight="700" fill="white" text-anchor="middle">{i+1}</text>'
                   for i in range(k))
    return t[:t.rfind("</svg>")] + nums + "</svg>"


_CC = lambda pic: stack(pic, numcards([6, 7, 8], w=64, h=72, fs=50, gap=26, write=False), gap=22)
# decision 7: a partly worked We Do 1 (the I Do 1 type, how many on a ten frame): the top row is counted 1 to 5, children count on 6, 7 and circle 7
add_problem(L, "wedo", dict(prompt="How many can you see? Circle the number.", svg=_CC(_tf_counted(7, 5, s=90)),
                            a="7. “I can see 7.”", notes="Partly worked: the top row is counted (1 to 5). Children count on: 6, 7, and circle 7."),
            dict(intro="In this problem we finish the last step.", point="The top row is counted: 1 to 5. Count on the bottom row: 6, 7. The last number tells how many: 7.",
                 steps=["Read the numbers with me: 1, 2, 3, 4, 5.", "Touch the bottom row: 6, 7.", "Children circle 7."],
                 say="“The top row is counted: 5. Touch the next counter. What comes next? How many can you see?”", student="“I can see 7.”",
                 ell="Frame: “I can see ___.”", tier2="Build 7 on a real ten frame: 5 on top, 2 below.",
                 watch="Starting again at 1 on the bottom row. Response: “The top row is 5. Count on: 6, 7.”",
                 stuck="Reteach the prerequisite: count 5 with one touch each. Fill the top row of a ten frame together: 1 to 5.",
                 tools=[{"k": "tenframe", "count": 7}]),
            _S(["Put 7 counters in a real ten frame: 5 on top, 2 below.", "Count the top row with the class: 1 to 5.", "Children count on: 6, 7. Find the card 7."],
               ["Point to the numbers 1 to 5 on the top row.", "Point to the bottom row: 6, 7. Circle 7."], "“5 and 2 more: 6, 7. The last number is 7.”",
               [_TF(7), _NC]),
            best=[TF(7), RK(7), NC(6, 8)], tools=(bt.CT(7), TF(7)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7,
                          correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 7}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (count, then circle the number): a new ten frame (7), new ducks (8) and new apples (6); the strawberries (6) follow
add_problem(L, "youdo", dict(stars=1, prompt="Count the counters. Circle the number.", svg=_CC(tenframe(7, s=56)), a="7"),
            dict(intro="In this problem we count the counters on the ten frame.", steps=["Touch the top row: 1 to 5.", "Count on: 6, 7.", "Circle 7."],
                 point="★ The full top row is 5. Count on: 6, 7.", ell="Frame: “There are 7.”", tier2="Build 7 on a real ten frame.", tell="“The top row is 5. Count on.”",
                 watch="Circling 8. Response: “Touch each counter once. 5, then 6, 7.”",
                 stuck="Reteach the prerequisite: count 5 with one touch each. Fill the top row of a ten frame together: 1 to 5.", tools=[{"k": "tenframe", "count": 7}]),
            _S(["Put 7 counters in a real ten frame: 5 on top, 2 below.", "Count: 5, then 6, 7."], ["Point to the full top row: 5.", "Count on: 6, 7. Circle 7."],
               "“5 and 2 more: 7.”", [_TF(7), _NC]),
            best=[TF(7), RK(7), NC(6, 8)], tools=(bt.CT(7), TF(7)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7,
                          correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 7}), at=1)
add_problem(L, "youdo", dict(stars=1, prompt="Count the ducks. Circle the number.", svg=_CC(grid_of("duck", 8, per=4, s=56, gap=14)), a="8"),
            dict(intro="In this problem we count the ducks.", steps=["Touch each duck.", "Count: 1 to 8.", "Circle 8."],
                 point="★ Count 8 ducks, one touch each, and find the number 8.", ell="Frame: “There are 8 ducks.”", tier2="Put a counter on each duck.",
                 tell="“Touch each one once.”", watch="Circling 7 (missed a duck). Response: “Count again. One touch each.”",
                 stuck="Reteach the prerequisite: one touch, one number. Move 8 counters into a ten frame, one at a time.", tools=[{"k": "counters", "n": 8, "color": "yellow"}]),
            _S(["Put a counter on each duck.", "Move them to a ten frame: 5 and 3 more."], ["Cross off each duck as you count.", "Circle the last number you say."],
               "“The last number tells how many: 8.”", [_TF(8), _NC]),
            best=[CM(8, "duck", "line"), TF(8), NC(6, 8)], tools=(TF(8), NC(6, 8)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many ducks.', choices=[6, 7, 8], answer=8,
                          correct_when='Points to or taps 8: 8', tool={'k': 'countmat', 'n': 8, 'kind': 'duck', 'layout': 'line'}), at=2)
add_problem(L, "youdo", dict(stars=1, prompt="Count the apples. Circle the number.", svg=_CC(line_of("apple", 6, s=56, gap=12)), a="6"),
            dict(intro="In this problem we count the apples.", steps=["Touch each apple.", "Count: 1 to 6.", "Circle 6."],
                 point="★ Count 6 apples, one touch each, and find the number 6.", ell="Frame: “There are 6 apples.”", tier2="Put a counter on each apple.",
                 tell="“Touch each one once.”", watch="Circling 7. Response: “Count again. One touch each.”",
                 stuck="Reteach the prerequisite: one touch, one number. Move 6 counters into a ten frame, one at a time.", tools=[{"k": "counters", "n": 6, "color": "red"}]),
            _S(["Put a counter on each apple.", "Move them to a ten frame: 5 and 1 more."], ["Cross off each apple as you count.", "Circle the last number you say."],
               "“The last number tells how many: 6.”", [_TF(6), _NC]),
            best=[CM(6, "apple", "line"), TF(6), NC(6, 8)], tools=(TF(6), NC(6, 8)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many apples.', choices=[5, 6, 7], answer=6,
                          correct_when='Points to or taps 6: 6', tool={'k': 'countmat', 'n': 6, 'kind': 'apple', 'layout': 'line'}), at=3)
move(L, "youdo", 0, 3)               # the strawberries (tall, with the numbers down the side) go fourth: ★, Extra Practice
set_stars(L["youdo"][4], 2)          # "Circle the ten frame with 8" (compare 2 ten frames) follows as ★★
_O = "Reteach the prerequisite: one touch, one number. Move 6 counters into a ten frame, one at a time."
fill_teacher(L, {
    "prereq": [(None, _O), (None, None)],
    "ido": [(None, "Reteach the prerequisite: count 5 with one touch each. Fill the top row of a ten frame together: 1 to 5."),
            (None, "Reteach the prerequisite: same amount. Put a counter on each chick and each dot. Match them: none left over.")],
    "wedo": [(None, None), (None, "Reteach the prerequisite: one hand is 5. Show 5 fingers, then count on: 6, 7."), (None, _O),
             (None, "Reteach the prerequisite: count a set, then find the number. Count 6 counters, then point to the card 6."),
             (None, "Reteach the prerequisite: count out and stop. Give me 3 buttons from a pile, then 5.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _O), (None, "Reteach the prerequisite: the full top row is 5. Fill it together: 1 to 5, then count on."),
              (None, "Reteach the prerequisite: count out and stop. Color 3 circles, then 5."),
              (None, "Reteach the prerequisite: count a set, then find the number. Match one card at a time.")],
    "exit": [("“Count the dots. Point to the number.” Then: “Give me 8 cubes.”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count, then circle the number" problems
