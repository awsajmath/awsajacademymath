"""PK4 · Find 9 and 10 (Spring Block 5, Step 1).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 1: the teaching slides (how many on a ten frame; match the
picture to the numeral 9 or 10; sort cards that show 9 and not 9, then 10 and not 10), the step page (key questions,
sentence stems, adult-led ideas: Ten Little Fingers and Ten Little Toes, a number hunt outside, find 9 and 10 in picture
books, sort 9 and not 9) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, tenframe, hands, domino, beads, cards, heights, numcards, line_of, grid_of, tens_of, side, stack,
                         frame, caption, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)
from defs._pk_a import scat

TF = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n, "color": "red", "rows": 5}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
F = lambda s: frame(s, pad=10)

L = dict(
    id="PK_Find_9_and_10", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "rekenrek", "numbertrack"],
    grade="PK4",
    title="Find 9 and 10",
    ican="I can find 9 and 10.",
    ccss="K.CC.B.4, K.CC.B.5",
    wrm="WRM Reception · Spring Block 5 · Step 1",
    student_intro="In this lesson we will find 9 and 10.",
    warm_domains=["Day and night", "Height"],
    warm4=[
        dict(q=f'<p>Circle the <b>day</b> picture.</p>{V(cards(["night", "noon"], s=110, gap=30))}',
             a="the picture with the sun (right)", slide="Circle the day picture.", strand="Day and night", when="last term"),
        dict(q=f'<p>Circle the <b>shortest</b> tower.</p>{V(heights([("tower", 4, BLU), ("tower", 5, YEL), ("tower", 2, RED)], gap=46))}',
             a="the red tower (right)", slide="Circle the shortest tower.", strand="Height", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Count the stars. Circle the number.</p>{V(stack(line_of("star", 8, s=40, gap=8), numcards([6, 7, 8], w=56, h=66, fs=44, gap=20, write=False), gap=16))}',
             a="8", slide="Count the stars. Circle the number."),
        dict(q=f'<p>Count the counters. Circle the number.</p>{V(stack(tenframe(7, s=48), numcards([6, 7, 8], w=56, h=66, fs=44, gap=20, write=False), gap=16))}',
             a="7", slide="Count the counters on the ten frame. Circle the number."),
    ],
    intro=dict(
        vocab=[("nine", "9: one less than ten"), ("ten", "10: a full ten frame"), ("altogether", "all of them counted")],
        svg=side(caption(tenframe(9, s=56), "9", fs=40), caption(tenframe(10, s=56), "10", fs=40), gap=50),
        rule="Touch and count. The last number we say is how many.",
        stem="I counted ___. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Count the counters.", svg=tenframe(9, s=86),
             a="9. “There are 9 altogether.”",
             notes="SAY: 'I touch each counter once.' Touch and count slowly: 1 to 9. 'The last number I say is 9. There are 9 altogether.' "
                   "Point to the empty box: 'One box is empty. 9 is one less than a full ten frame.'"),
        dict(prompt="Match the picture to 9 or 10.", svg=side(F(tenframe(10, s=62)), numcards([9, 10], w=90, h=110, fs=72, gap=40, write=False), gap=70),
             a="10: the ten frame is full",
             notes="SAY: 'Is it 9 or 10?' Touch and count together: 1 to 10. 'The frame is full. A full ten frame is 10.' "
                   "Point to the card 10. All say: 'There are 10 altogether.'"),
    ],
    wedo=[
        dict(prompt="Find the cards that show 9.",
             svg=side(F(tenframe(9, s=40)), F(tens_of("apple", 9, s=36, gap=8)), F(hands(8, s=90)), F(domino(4, 5, s=56)), gap=20),
             a="9: the ten frame, the apples and the domino; not 9: the hands (8)",
             notes="Show the cards one at a time. Children touch and count each. ASK: 'Is it 9?' Sort into two hoops: '9' and 'not 9'. "
                   "For the hands: 'Count the fingers: 8. Not 9.'"),
        dict(prompt="Find the cards that show 10.",
             svg=side(F(hands(10, s=90)), F(tenframe(9, s=40)), F(tens_of("car", 10, s=38, gap=8)), F(domino(5, 5, s=56)), gap=20),
             a="10: the hands, the cars and the domino; not 10: the ten frame (9)",
             notes="Repeat with 10. Hold up ten fingers: 'Ten fingers, 10.' Count the cars together. "
                   "For the ten frame: 'One box is empty. It is 9, not 10.' Sort into '10' and 'not 10'."),
        dict(prompt="Count all the ducks.", svg=scat("duck", 10, w=520, h=260, s=70, seed=5),
             a="10 ducks",
             notes="SAY: 'The ducks are all mixed up. How can we count them?' Model touching each duck and crossing it off (or putting a counter on it). "
                   "Count together: 1 to 10. All say: 'There are 10 ducks altogether.'"),
        dict(prompt="Count the beads on the left.", svg=beads(9, r=24),
             a="9 beads (5 red and 4 blue)",
             notes="Push beads across a real bead string one at a time while children count. Stop at 9. "
                   "SAY: '5 red and 4 more. 9 beads.' ASK: 'How many more to make 10?' (1) Push it: '10.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the ten frame that shows 9.", svg=_w(stack(tenframe(10, s=54), tenframe(9, s=54), tenframe(8, s=54), gap=20)),
             a="the middle ten frame"),
        dict(stars=1, prompt="Count the cookies. Circle the number.", svg=_w(stack(tens_of("cookie", 10, s=50, gap=12), numcards([8, 9, 10], w=64, h=76, fs=50, gap=26, write=False), gap=24)),
             a="10"),
        dict(stars=2, prompt="Circle every card that shows 10.",
             svg=_w(stack(side(F(hands(10, s=80)), F(tens_of("star", 9, s=30, gap=6)), gap=24), side(F(tenframe(10, s=34)), F(domino(4, 4, s=50)), gap=24), gap=20)),
             a="the hands and the ten frame"),
        dict(stars=3, prompt="Color 9 circles.", svg=_w(grid_of("ring", 10, per=5, s=62, gap=14)),
             a="9 circles colored, 1 left white"),
    ],
    exit=[
        dict(wide=True, prompt="1. Count the strawberries. 2. Find the picture with 10.",
             svg=side(tens_of("strawberry", 9, s=56, gap=12), F(tenframe(10, s=46)), F(hands(8, s=96)), gap=46), work="",
             a="9 strawberries (“nine”); the full ten frame shows 10"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 1 · Find 9 and 10"
L["guide_url"] = "https://drive.google.com/file/d/1JsILgqFPERYRsX7ucU7iz4VsPgkFBmzv/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children say “nine” and “ten”, touch and count groups of 9 and 10, and find 9 and 10 in pictures: “There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> the last number we say is how many.</div>
<h4>Key model</h4><p>A ten frame: 9 is one box empty, 10 is full. Ten fingers.</p>
<h4>Avoid</h4><p>Making the groups (that is Represent 9 and 10). Numbers past 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: day and night, height.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 8 stars.</li><li>Count 7 on a ten frame.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot say “nine” and “ten” after “eight”, chant 1 to 10 together on the fingers before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>nine</b> = 9: one less than ten</li><li><b>ten</b> = 10: a full ten frame</li><li><b>altogether</b> = all of them counted</li></ul>
<h4>Teacher words</h4><ul><li>“Where can you see 9? Where can you see 10?”</li><li>“How many are there altogether?”</li></ul>
<h4>Routine</h4><p>Touch each one once, say one number for each, the last number is how many.</p>
<h4>Resources</h4><p>Ten frames and counters, a bead string, dominoes, picture cards of 9, 10 and not 9, two hoops, Ten Little Fingers and Ten Little Toes, a camera for the number hunt.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>9 on a ten frame: touch and count, one box empty.</li><li>A full ten frame: match it to 10.</li></ol>
<h4>Watch for</h4><ul><li><b>Says the next number after the last object:</b> “Stop when you touch the last one.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>We Do 1 is partly worked: the top row of a ten frame is counted (1 to 5); children count on 6 to 10 and circle 10. Then sort 9 and not 9, sort 10 and not 10, a duck number hunt, then 9 beads on a bead string.</p>
<h4>Watch for</h4><ul><li><b>Loses track in a mixed-up group:</b> “Put a counter on each one as you count.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Counters and ten frames on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: the 3 ★ problems (count, then circle the number). Leave the cookies, the ten frame that shows 9, sorting cards and coloring 9 (Extra Practice) until counting to 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes, one child at a time)</h4><ul><li>Child counts 9 strawberries: “There are 9 altogether.”</li><li>Child points to the picture that shows 10 (the full ten frame).</li></ul>
<h4>Show call</h4><p>Show 9 counters on a ten frame. “Is it 10? How do you know?” (One box is empty.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I counted ___.” “I see ___.” “There are 9 / 10 ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 1 slides and adult-led ideas (number hunt, picture books, sort 9 and not 9), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at day and night, and at height.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Talk about the sun and the moon. Build the towers with cubes.")
for p, g in zip(L["prereq"], [
    _gd(intro="Touch and count the stars.",
        steps=["Touch each star once.", "Say one number for each.", "The last number is how many: 8."],
        tools=[CT(8), TF(8)],
        point="Count 8 one to one: each star gets one number. The last number is how many.", say="“Touch and count these. How many? How do you know?”", ell="Frame: “There are 8 stars.”",
        tier2="Move a counter onto each star as you count.", watch="Touching one star twice. Response: “One number for each star. Move a counter on.”"),
    _gd(intro="Count the counters on the ten frame.",
        steps=["Count the top row: 5.", "Count on along the bottom: 6, 7.", "Circle 7."],
        tools=[TF(7)],
        point="Count a ten frame to 7: count the counters, not the boxes.", say="“How many counters? How do you know?”", ell="Frame: “There are 7 counters.”",
        tier2="Touch each counter.", watch="Counting the empty boxes. Response: “Empty boxes have nothing. Count only the counters.”",
        stuck="Gate: if a child cannot say the numbers to 10, chant 1 to 10 on the fingers first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find 9 and 10.",
                       point="Touch each object once; the last number we say is how many.",
                       ell="Pre-teach 3 words: nine (9 fingers), ten (10 fingers), altogether (arms around the whole group).",
                       student="“There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="A ten frame and counters; move each counter as you count.")
for p, g in zip(L["ido"], [
    _gd(intro="How many counters are on the ten frame?",
        steps=["Touch each counter once.", "Count: 1 to 9.", "Say: “There are 9 altogether.”", "Point to the empty box."],
        tools=[TF(9)],
        point="9 is one box empty on a ten frame: 1 less than full.", say="“The last number I say is how many. Is the frame full? So is it 10?”", student="“There are 9 altogether.”",
        ell="Count together on fingers.", tier2="Real counters to move.", watch="Saying 10. Response: “Is the frame full? One box is empty, so it is 1 less than 10: 9.”"),
    _gd(intro="Is it 9 or 10?",
        steps=["Touch and count: 1 to 10.", "The frame is full.", "Point to 10."],
        tools=[TF(10), {"k": "numbertrack", "from": 1, "to": 10, "marker": 10}],
        point="A full ten frame is 10: 10 boxes, every one full.", say="“Is it 9 or 10? How do you know?”", student="“It is 10. The frame is full.”",
        ell="Point to the numeral and say “ten”.", tier2="Match real counters to the card.", watch="Choosing 9. Response: “Is there an empty box? No. Full is 10.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Some cards show 9. Some do not.",
        steps=["Count each card.", "Is it 9?", "Put it in the 9 hoop or the not 9 hoop."],
        tools=[TF(9), CT(9)],
        point="9 can look different: a ten frame, a row, a domino. Count each one to check.", say="“Is it 9? How do you know?”", student="“It is 9. I counted.”",
        ell="Frame: “It is 9.” / “It is not 9.”", tier2="Count each card with counters on top.", watch="Calling 8 fingers 9. Response: “Count again, touch each finger: 8.”"),
    _gd(intro="Some cards show 10. Some do not.",
        steps=["Count each card.", "Is it 10?", "Sort: 10 or not 10."],
        tools=[TF(10), CT(10)],
        point="10 can look different: fingers, a row, a domino. Each counts to 10.", say="“Is it 10? How do you know?”", student="“It is 10. I counted.”",
        ell="Frame: “It is 10.” / “It is not 10.”", tier2="Hold up 10 fingers to compare.", watch="Calling the 9 frame 10. Response: “Is the frame full? One empty box means 9.”"),
    _gd(intro="The ducks are mixed up. How many altogether?",
        steps=["Put a counter on each duck.", "Count the counters: 1 to 10.", "Say: “There are 10 ducks.”"],
        tools=[CT(10), TF(10)],
        point="In a mixed-up group, mark each one as you count, so none is counted twice or missed.", say="“How can we count them so we do not miss one? Why does that help?”", student="“There are 10 ducks altogether.”",
        ell="Frame: “There are ___ ducks.”", tier2="Cross off each duck as you count.", watch="Counting a duck twice. Response: “Put a counter on each one. Then you know which are counted.”"),
    _gd(intro="How many beads did I push across?",
        steps=["Count the red beads: 5.", "Count on the blue beads: 6, 7, 8, 9.", "Say: “9 beads.”", "One more makes 10."],
        tools=[RK(9)],
        point="9 is 5 and 4; 1 more makes 10.", say="“How many more to make 10? How do you know?”", student="“There are 9 beads.”",
        ell="Count together.", tier2="A real bead string in the child's hands.", watch="Counting the gray bead too. Response: “Count only the beads on the left. 5 red and 4 blue.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Three ten frames. Which shows 9?",
        steps=["Look for one empty box.", "Count to check: 9.", "Circle that ten frame."],
        tools=[TF(9)],
        point="9 on a ten frame has one empty box: 1 less than full.", ell="Frame: “This one shows 9.”", tier2="Count each frame with a finger.",
        tell="“9 is 1 less than full: one empty box.”", watch="Circling the full frame. Response: “Full is 10. 9 has one empty box.”"),
    _gd(intro="Count the cookies.",
        steps=["Count the top row: 5.", "Count on the bottom row: 6 to 10.", "Circle 10."],
        tools=[CT(10), TF(10)],
        point="Count 10 cookies, one touch each.", ell="Frame: “There are 10 cookies.”", tier2="Put a counter on each cookie.",
        tell="“Touch each cookie once.”", watch="Circling 9 (missed one). Response: “Count again, touch each one. Put a counter on it.”"),
    _gd(intro="Which cards show 10?",
        steps=["Count each card.", "Find the ones that are 10.", "Circle every one."],
        tools=[TF(10), CT(10)],
        point="★★ 10 can look different: count every card to find each 10.", ell="Frame: “This shows 10.”", tier2="Count each card with counters.",
        tell="“Count every card. More than one shows 10.”", watch="Circling the 9 stars. Response: “Count them. Is it 10? 9.”"),
    _gd(intro="There are 10 circles. Color 9.",
        steps=["Color one circle and count: 1.", "Keep coloring and counting.", "Stop at 9.", "One is left white."],
        tools=[TF(9), CT(9)],
        point="★★★ Count out 9 from 10: stop when you say 9. 1 is left.", ell="Frame: “I colored 9.”", tier2="Put counters on 9 circles first.",
        tell="“Stop when you say 9.”", watch="Coloring all 10. Response: “Count again. Stop when you say 9.”",
        reveals="Can count out 9 from a larger group. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Count the strawberries, then find 10.",
        steps=["Touch and count the strawberries: 9.", "Say: “There are 9 altogether.”", "Point to the picture that shows 10."],
        tools=[TF(9), TF(10)],
        point="Count 9; tell 9 from 10 by the empty box.", reveals="Counts to 9 and says “nine”; finds the full ten frame. Note who counts on past the last object.",
        ell="Frame: “There are ___ altogether.”", tier2="Allow counters on the strawberries.",
        watch="Saying 10 for 9 strawberries. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(6), _E[0], w.full("bottle", "empty", when="last month"), _E[1]])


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


_NC = lambda a, b: {"k": "numcards", "from": a, "to": b}
_add26(L, {
    "prereq": [
        _S(["Put a counter on each star.", "Move the counters into a ten frame: 5 on top, 3 below."], ["Cross off each star as you count.", "Circle the last number you say: 8."],
           "“5 and 3 more: 8.”", [TF(8), _NC(6, 8)]),
        _S(["Put 7 counters in a real ten frame.", "Count the top row: 5. Count on: 6, 7."], ["Point to the full top row: 5.", "Count on the bottom: 6, 7. Circle 7."],
           "“5 and 2 more: 7.”", [TF(7), _NC(6, 8)]),
    ],
    "ido": [
        _S(["Fill a real ten frame with 9 counters.", "Touch and count: 1 to 9.", "Point to the 1 empty box."], ["Look at the full top row: 5.", "Count on: 6, 7, 8, 9. 1 box is empty."],
           "“9 is 1 less than a full ten frame.”", [TF(9), {"k": "fingers", "n": 9}]),
        _S(["Fill a real ten frame: every box has a counter.", "Lay number cards 9 and 10. Put the frame by 10."], ["Point to each box: no box is empty.", "Point to 10."],
           "“A full ten frame is 10.”", [TF(10), _NC(9, 10)]),
    ],
    "wedo": [
        _S(["Put 2 hoops: “9” and “not 9”.", "Put a counter on each thing on a card and count.", "Put the card in its hoop."], ["Point to each card and count.", "The hands show 8: not 9."],
           "“Count to check: 9 or not 9.”", [TF(9), {"k": "dotcards", "n": 9, "layout": "domino", "parts": [4, 5]}, {"k": "fingers", "n": 8}]),
        _S(["Put 2 hoops: “10” and “not 10”.", "Count each card with counters.", "Put it in its hoop."], ["Point to each card and count.", "The ten frame has 1 empty box: 9, not 10."],
           "“A full ten frame is 10. One empty box is 9.”", [TF(10), {"k": "fingers", "n": 10}, {"k": "dotcards", "n": 10, "layout": "domino", "parts": [5, 5]}]),
        _S(["Put a counter on each duck.", "Move the counters into a ten frame.", "It is full: 10."], ["Cross off each duck as you count.", "Say the last number: 10."],
           "“Every duck has a counter. The frame is full: 10 ducks.”", [CT(10), TF(10)]),
        _S(["Slide 5 red and 4 white beads on a real bead string.", "Count: 5, then 6, 7, 8, 9.", "Slide 1 more: 10."], ["Point to the 5 red beads.", "Count on the blue beads: 6, 7, 8, 9."],
           "“5 and 4 more: 9. 1 more makes 10.”", [RK(9), TF(9)]),
    ],
    "youdo": [
        _S(["Fill 3 real ten frames: 10, 9 and 8.", "Find the one with just 1 empty box."], ["Point to the empty boxes in each frame.", "Circle the frame with 1 empty box."],
           "“9 is 1 less than 10: 1 empty box.”", [TF(9), TF(8)]),
        _S(["Put a counter on each cookie.", "Move them into a ten frame: full."], ["Count the top row: 5.", "Count on: 6 to 10. Circle 10."],
           "“5 and 5 more: 10.”", [TF(10), _NC(8, 10)]),
        _S(["Count each card with counters.", "Put the cards with 10 in a hoop."], ["Point to each card and count.", "Circle every card where you say 10 last."],
           "“10 can look different: fingers, a full frame.”", [{"k": "fingers", "n": 10}, TF(10), {"k": "dotcards", "n": 8, "layout": "domino", "parts": [4, 4]}]),
        _S(["Count out 9 counters.", "Put 1 counter on a circle, then the next, to 9.", "Color the circles with counters."], ["Color a circle and say 1.", "Go on to 9. Stop. 1 is white."],
           "“We need 9. Stop when you say 9.”", [CT(9), TF(9)]),
    ],
    "exit": [
        _S(["Put a counter on each strawberry: 9.", "Count each picture card. Find the full frame: 10."], ["Touch each strawberry once.", "Point to the frame with no empty box."],
           "“9 strawberries. A full ten frame is 10.”", [TF(9), TF(10), {"k": "fingers", "n": 8}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots.", steps=["Touch each dot.", "Say one number for each dot.", "The last number is how many: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.",
        watch="Counting a dot twice. Response: “One touch, one number.”", tools=[{"k": "dice", "n": 1, "value": 6}],
        support=_S(["Put a counter on each dot.", "Count: 1 to 6."], ["Draw 6 dots like the dice.", "Tick each dot as you count."], "“The last number tells how many: 6.”",
                   [{"k": "dotcards", "n": 6}, {"k": "fingers", "n": 6}])),
    _gd(intro="In this box we find the day picture.", steps=["Look at the 2 skies.", "Find the sun.", "Circle the day picture."],
        point="In the day the sky is light and we see the sun.", ell="Frame: “It is day. I see the sun.”", tier2="Show a day photo and a night photo.",
        watch="Circling the moon picture. Response: “Do we see the moon in the day?”", tools=[{"k": "clock", "time": "12:00"}],
        support=_S(["Act night: sleep. Act day: wake up, play.", "Hold up a sun card and a moon card."], ["Point to the moon and the sun.", "Circle the sky with the sun."],
                   "“Light sky, sun: day.”", [{"k": "clock", "time": "12:00"}])),
    _gd(intro="In this box we find the empty bottle.", steps=["Look at the 2 bottles.", "Which has nothing inside?", "Circle the empty bottle."],
        point="Empty means nothing is inside.", ell="Frame: “This bottle is empty.”", tier2="Hold a real full bottle and an empty bottle.",
        watch="Circling the full bottle. Response: “Is there water inside? Empty has none.”", tools=[{"k": "jug", "scale": False, "jugs": [1, 0]}],
        support=_S(["Fill one bottle with water. Leave one empty.", "Turn the empty one upside down: nothing comes out."], ["Point to the water in each bottle.", "Circle the bottle with no water."],
                   "“Empty: nothing inside.”", [{"k": "jug", "scale": False, "jugs": [1, 0]}])),
    _gd(intro="In this box we find the shortest tower.", steps=["Look at the 3 towers.", "They all start on the floor.", "Circle the one that stops lowest."],
        point="Shortest means it is the least tall: it stops lowest.", ell="Frame: “The red tower is the shortest.” Hand low for short.", tier2="Build 3 real cube towers: 4, 5 and 2.",
        watch="Circling the tallest tower. Response: “Which one stops lowest?”",
        tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "yellow", "len": 5, "color": "yellow"}, {"name": "red", "len": 2, "color": "red"}]}],
        support=_S(["Build towers of 4, 5 and 2 cubes.", "Stand them side by side on the table.", "Point to the one that stops lowest."], ["Draw a line across the top of each tower.", "Circle the lowest one."],
                   "“They start together. The shortest stops first.”", [{"k": "unitmeasure", "mode": "height", "items": [{"name": "blue", "len": 4, "color": "blue"}, {"name": "yellow", "len": 5, "color": "yellow"}, {"name": "red", "len": 2, "color": "red"}]}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Find 9 and 10: the ten frame (9 has 1 empty box, 10 is full), countmat (planned: touch each
# one once), the rekenrek (5 and 4 more), fingers (10 is all fingers) and dominoes.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
CM, TF, RK, FG, NC = bt.CM, bt.TF, bt.RK, bt.FG, bt.NC
_sb(L, {
    "warm": [[o("warm", 0), bt.DC(6), CM(6, "counter", "line")],
             [bt.SQ(["moon", "sun"], mode="sort", groups=["day", "night"]), o("warm", 1)],
             [o("warm", 2), bt.JG(1, 0.5, 0)],
             [o("warm", 3), bt.CU(4, 5, 2)]],
    "prereq": [[CM(8, "star", "scatter"), TF(8), NC(6, 8)], [TF(7), RK(7), NC(6, 8)]],
    "ido": [[TF(9), RK(9), FG(9)], [TF(10), NC(9, 10), FG(10)]],
    "wedo": [[TF(9), bt.DC(9, "domino", parts=[4, 5]), FG(8)], [TF(10), FG(10), bt.DC(10, "domino", parts=[5, 5])],
             [CM(10, "duck", "scatter"), TF(10), bt.CT(10, rows=5)], [RK(9), TF(9), FG(9)]],
    "youdo": [[TF(9), TF(8), TF(10)], [CM(10, "cookie", "scatter"), TF(10), NC(8, 10)],
              [FG(10), TF(10), bt.DC(8, "domino", parts=[4, 4])], [bt.CT(9, rows=5), TF(9), CM(9, "counter", "line")]],
    "exit": [[CM(9, "strawberry", "scatter"), TF(9), TF(10)]],
})
_sst(L, {
    "warm": [(bt.CT(6), bt.DC(6)), (o("warm", 1), bt.SQ(["moon", "sun"], mode="sort", groups=["day", "night"])), (o("warm", 2), o("warm", 2)), (bt.CU(4, 5, 2), o("warm", 3))],
    "prereq": [(TF(8), NC(6, 8)), (TF(7), NC(6, 8))],
    "ido": [(TF(9), FG(9)), (TF(10), NC(9, 10))],
    "wedo": [(bt.CT(9, rows=5), TF(9)), (bt.CT(10, rows=5), FG(10)), (bt.CT(10, rows=5), TF(10)), (RK(9), TF(9))],
    "youdo": [(TF(9), TF(8)), (TF(10), NC(8, 10)), (FG(10), TF(10)), (bt.CT(9, rows=5), TF(9))],
    "exit": [(TF(9), TF(10))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dice', 'n': 1, 'value': 6}),
        dict(mode='point', prompt='Point to the day picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture with the sun (right)', tool={'k': 'clock', 'time': '12:00'}),
        dict(mode='point', prompt='Point to the empty bottle.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the empty bottle (on the right)', tool={'k': 'jug', 'scale': False, 'jugs': [1, 0]}),
        dict(mode='point', prompt='Point to the shortest tower.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the red tower (right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'blue', 'len': 4, 'color': 'blue'}, {'name': 'yellow', 'len': 5, 'color': 'yellow'}, {'name': 'red', 'len': 2, 'color': 'red'}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stars.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'countmat', 'n': 8, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9. “There are 9 altogether.”', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to show your answer.', correct_when='Points to 10: the ten frame is full', tool={'k': 'tenframe', 'count': 10}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the cards that show 9.', correct_when='Points to 9: the ten frame, the apples and the domino; not 9: the hands (8)', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='point', prompt='Point to the cards that show 10.', correct_when='Points to 10: the hands, the cars and the domino; not 10: the ten frame (9)', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ducks on your fingers.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10 ducks', tool={'k': 'countmat', 'n': 10, 'kind': 'duck', 'layout': 'scatter'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many beads on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 beads (5 red and 4 blue)', tool={'k': 'rekenrek', 'beads': 20, 'show': 9}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the ten frame that shows 9.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle ten frame', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many cookies.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'countmat', 'n': 10, 'kind': 'cookie', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to every card that shows 10.', correct_when='Points to the hands and the ten frame', tool={'k': 'fingers', 'n': 10}),
        dict(mode='build', prompt='Put a counter on 9 circles.', correct_when='Builds it: 9 circles colored, 1 left white', tool={'k': 'counters', 'n': 9, 'color': 'red', 'rows': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many strawberries on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 strawberries (“nine”); the full ten frame shows 10', tool={'k': 'countmat', 'n': 9, 'kind': 'strawberry', 'layout': 'scatter'}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402
from defs import _pk_a as _A  # noqa: E402


def _tf_counted(n, k, s=62):
    """a ten frame of n counters; the first k already counted (their numbers written on them, white on the counter)."""
    t = tenframe(n, s=s)
    nums = "".join(f'<text x="{4+(i%5)*s+s/2}" y="{4+(i//5)*s+s/2+s*0.15}" {_A._F} font-size="{s*0.42:.0f}" font-weight="700" fill="white" text-anchor="middle">{i+1}</text>'
                   for i in range(k))
    return t[:t.rfind("</svg>")] + nums + "</svg>"


_CC = lambda pic: stack(pic, numcards([8, 9, 10], w=64, h=72, fs=50, gap=26, write=False), gap=22)
_one = lambda sec, prob: finish({sec: [prob]})[sec][0]      # the lesson's own picture clean-up (finish) for a new problem
# decision 7: a partly worked We Do 1 (the I Do 1 type, count the counters): the top row is counted 1 to 5, children count on 6 to 10 and circle 10
add_problem(L, "wedo", _one("wedo", dict(prompt="Count the counters. Circle the number.", svg=_CC(_tf_counted(10, 5, s=86)),
                                         a="10. “There are 10 altogether.”", notes="Partly worked: the top row is counted (1 to 5). Children count on: 6 to 10, and circle 10.")),
            dict(intro="In this problem we finish the last step.", point="The top row is counted: 1 to 5. Count on the bottom row: 6, 7, 8, 9, 10. The frame is full: 10.",
                 steps=["Read the numbers with me: 1 to 5.", "Touch the bottom row: 6, 7, 8, 9, 10.", "Children circle 10."],
                 say="“The top row is counted: 5. Touch the next counter. What comes next? How many altogether?”", student="“There are 10 altogether.”",
                 ell="Frame: “There are ___ altogether.”", tier2="Fill a real ten frame: 5 on top, then 5 below.",
                 watch="Starting again at 1 on the bottom row. Response: “The top row is 5. Count on: 6, 7, 8, 9, 10.”",
                 stuck="Reteach the prerequisite: count on from 5. Show 5 fingers, then lift the other hand's fingers: 6, 7, 8, 9, 10.", tools=[TF(10)]),
            _S(["Fill a real ten frame with 10 counters.", "Count the top row with the class: 1 to 5.", "Children count on: 6 to 10. Find the card 10."],
               ["Point to the numbers 1 to 5 on the top row.", "Point to the bottom row: 6 to 10. Circle 10."], "“5 and 5 more: 10. A full ten frame is 10.”",
               [TF(10), _NC(8, 10)]),
            best=[TF(10), RK(10), NC(8, 10)], tools=(bt.CT(10, rows=5), TF(10)),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[8, 9, 10], answer=10,
                          correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 10}),
            at=0)


def _count(prompt, pic, n, kind, intro, pl, at):
    """a You Do ★ "Count the ___. Circle the number." (8, 9 or 10) with its note, support card, best tools and No writing way."""
    tf = kind == "counter"
    add_problem(L, "youdo", _one("youdo", dict(stars=1, prompt=prompt, svg=_CC(pic), a=str(n))),
                dict(intro=intro, steps=["Count the top row: 5.", f"Count on: 6 to {n}.", f"Circle {n}."],
                     point=f"★ Count {n} {pl}, one touch each, and find the number {n}." + (" 1 box is empty: 9." if tf and n == 9 else ""),
                     ell=f"Frame: “There are {n} {pl}.”", tier2=f"Put a counter on each {kind}." if not tf else "Build it on a real ten frame.",
                     tell="“The top row is 5. Count on.”", watch=f"Circling {19 - n}. Response: “Touch each one once. 5, then count on.”",
                     stuck="Reteach the prerequisite: count on from 5. Show 5 fingers, then lift the other hand's fingers: 6, 7, 8, 9, 10.",
                     tools=[TF(n), CT(n)]),
                _S([f"Put a counter on each {kind}." if not tf else f"Build {n} on a real ten frame.", "Count the top row: 5. Count on."],
                   ["Point to the top row: 5.", f"Count on: 6 to {n}. Circle {n}."], f"“5 and {n - 5} more: {n}.”", [TF(n), _NC(8, 10)]),
                best=[TF(n), RK(n), NC(8, 10)] if tf else [CM(n, kind, "line"), TF(n), NC(8, 10)], tools=(bt.CT(n, rows=5), TF(n)),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that shows how many {pl}.', choices=[8, 9, 10], answer=n,
                              correct_when=f'Points to or taps {n}: {n}', tool={'k': 'tenframe', 'count': n} if tf else {'k': 'countmat', 'n': n, 'kind': kind, 'layout': 'line'}),
                at=at)


# decision 7: 3 ★ problems of one type in a row (count, then circle the number): new ten frame (9), apples (10) and ducks (9); the cookies (10) follow
_count("Count the counters. Circle the number.", tenframe(9, s=56), 9, "counter", "In this problem we count the counters on the ten frame.", "counters", 0)
_count("Count the apples. Circle the number.", tens_of("apple", 10, s=44, gap=10), 10, "apple", "In this problem we count the apples.", "apples", 1)
_count("Count the ducks. Circle the number.", tens_of("duck", 9, s=44, gap=10), 9, "duck", "In this problem we count the ducks.", "ducks", 2)
move(L, "youdo", 4, 3)               # the cookies (count, circle 10; tall on the sheet) go fourth: ★, Extra Practice
set_stars(L["youdo"][4], 2)          # "Circle the ten frame that shows 9" (compare 3 ten frames) follows as ★★
_O = "Reteach the prerequisite: one touch, one number. Move 10 counters into a ten frame, one at a time."
_E = "Reteach the prerequisite: a full ten frame is 10; 1 empty box is 9. Fill a real ten frame, then take 1 away."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count to 8 with one touch each. Move 8 counters into a ten frame."),
               (None, "Reteach the prerequisite: the full top row is 5. Fill it together: 1 to 5, then count on: 6, 7.")],
    "ido": [(None, _E), (None, _E)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: count a set, then say is it 9. Count 9 counters, then 8: “Is it 9?”"),
             (None, "Reteach the prerequisite: 10 fingers is 10. Count your fingers, then a full ten frame."), (None, _O),
             (None, "Reteach the prerequisite: 5 and some more. Count 5 red beads, then count on.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _O), (None, _E),
              (None, "Reteach the prerequisite: 10 can look different. Count 10 fingers, then 10 counters."),
              (None, "Reteach the prerequisite: count out and stop. Color 5 circles, then 7.")],
    "exit": [("“Count the strawberries. Then point to the picture that shows 10.”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count, then circle the number" problems
