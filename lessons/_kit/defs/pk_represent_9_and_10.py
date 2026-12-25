"""PK4 · Represent 9 and 10 (Spring Block 5, Step 3).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 3: the teaching slides (how many dots, show the number on
your fingers: 5 and 4, 5 and 5; represent 9 and 10 on a bead string; represent 10 and 9 on a ten frame), the step page
(key questions, sentence stems, adult-led ideas: 9 and 10 on fingers, bead strings, cubes and buttons; numeral cards and
actions; order digit cards 1 to 10 and find the missing one; a class counting book) and its Guide D teaching guide.
All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, tenframe, hands, beads, dotgroups, numcard, numcards, cards, line_of, tens_of, qbox, side, stack,
                         frame, caption, drawspace, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)
from defs._pk_a import match, track

TF = lambda n: {"k": "tenframe", "count": n}
CT = lambda n: {"k": "counters", "n": n, "color": "red", "rows": 5}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
F = lambda s: frame(s, pad=10)
NC = lambda n, k=1: numcard(n, w=int(90 * k), h=int(110 * k), fs=int(72 * k), fill="#fff3c4")

L = dict(
    id="PK_Represent_9_and_10", warm_h=30, check_h=46,
    tools=["tenframe", "rekenrek", "counters", "numbertrack"],
    grade="PK4",
    title="Represent 9 and 10",
    ican="I can show 9 and 10 in different ways.",
    ccss="K.CC.A.3, K.CC.B.5",
    wrm="WRM Reception · Spring Block 5 · Step 3",
    student_intro="In this lesson we will show 9 and 10.",
    warm_domains=["Order and sequence", "1 more"],
    warm4=[
        dict(q=f'<p>Circle what happens first.</p>{V(cards(["chick", "egg"], s=110, gap=30))}',
             a="the egg (right)", slide="Circle what happens first: egg or chick.", strand="Order and sequence", when="last week"),
        dict(q=f'<p>Count 6 apples and 1 more. Circle the number.</p>{V(stack(side(line_of("apple", 6, s=34, gap=6), line_of("apple", 1, s=34, col="#3f9b3a"), gap=24), numcards([6, 7, 8], w=56, h=66, fs=44, gap=20, write=False), gap=16))}',
             a="7", slide="Count 6 apples and 1 more. Circle the number.", strand="1 more", when="last month"),
    ],
    prereq=[
        dict(q=f'<p>Count the stars. Circle the number.</p>{V(stack(tens_of("star", 10, s=34, gap=8), numcards([8, 9, 10], w=56, h=66, fs=44, gap=20, write=False), gap=14))}',
             a="10", slide="Count the stars. Circle the number."),
        dict(q=f'<p>Count all the fingers. Circle the number.</p>{V(stack(hands(8, s=110), numcards([7, 8, 9], w=56, h=66, fs=44, gap=20, write=False), gap=14))}',
             a="8", slide="Count all the fingers. Circle the number."),
    ],
    intro=dict(
        vocab=[("show", "make the number with things"), ("ten frame", "10 boxes: 2 rows of 5"), ("full", "no gaps")],
        svg=side(caption(tenframe(9, s=52), "9", fs=40), caption(beads(10, r=18), "10", fs=40), gap=50),
        rule="Count to check. The last number we say is how many.",
        stem="There are 9 in all. There are 10 in all.",
    ),
    ido=[
        dict(prompt="Count the dots. Show the number on your fingers.",
             svg=side(stack(side(dotgroups([5], plate=True), dotgroups([4], plate=True), gap=20), hands(9, s=120), gap=20), gap=0),
             a="9: 5 and 4. Show 5 fingers and 4 fingers.",
             notes="SAY: 'I see 5 here and 4 here.' Count all the dots: 1 to 9. Hold up 5 fingers, then 4 more: 'This is 9. "
                   "One finger is down.' Children copy. Then show 10 fingers: 'All my fingers: 10.'"),
        dict(prompt="Show 10 on the ten frame.", svg=side(NC(10), tenframe(10, s=78), gap=50),
             a="10 counters: the ten frame is full",
             notes="Hold up the card 10. Put counters on a real ten frame one at a time; the class counts. "
                   "'1, 2, 3, 4, 5: the top row is full. 6, 7, 8, 9, 10: the bottom row is full. 10 is a full ten frame.'"),
    ],
    wedo=[
        dict(prompt="Show 9 on the bead string.", svg=stack(NC(9, .8), beads(9, r=26), gap=20),
             a="9 beads pushed across: 5 red and 4 blue",
             notes="A child pushes beads across while the class counts. Stop at 9. ASK: 'How do you know it is 9?' "
                   "SAY: '5 red and 4 blue. One blue bead is left.' All say: 'There are 9 beads.'"),
        dict(prompt="Show 10 on the bead string.", svg=stack(NC(10, .8), beads(10, r=26), gap=20),
             a="10 beads: 5 red and 5 blue",
             notes="Push all the beads across. ASK: 'Do we need to count them all?' (5 red and 5 blue: 10) "
                   "All say: 'There are 10 beads.' Then push one back: 'Now?' (9)"),
        dict(prompt="Count the cubes. Find the number card.", svg=side(tens_of("cube", 9, s=60, gap=14), numcards([8, 9, 10], w=70, h=84, fs=56, gap=18, write=False), gap=50),
             a="9: 5 and 4. Find the card 9.",
             notes="Build 9 cubes in a row of 5 and a row of 4. ASK: 'How many? How do you know?' "
                   "SAY: '5 on top, then 6, 7, 8, 9.' A child finds the card 9. All say: 'There are 9 cubes in all.'"),
        dict(prompt="Find the missing number card.", svg=side(*[NC(n, .55) for n in range(1, 9)], qbox(52), NC(10, .55), gap=8),
             a="9",
             notes="Children order cards 1 to 10 together. Hide one card. ASK: 'Which number is missing?' "
                   "Count along: '... 7, 8, ?, 10.' A child finds 9. Then: 'Do 9 jumps!' and '10 claps!'"),
    ],
    youdo=[
        dict(stars=1, prompt="Draw 9 counters on the ten frame.", svg=_w(tenframe(0, s=70)),
             a="9 counters drawn, one box empty"),
        dict(stars=1, prompt="Match each picture to its number.", svg=match([tenframe(10, s=60), hands(9, s=120)], [9, 10]),
             a="ten frame to 10; fingers to 9"),
        dict(stars=2, prompt="Circle the bead string that shows 9.", svg=_w(stack(F(beads(10, r=16)), F(beads(9, r=16)), gap=24)),
             a="the bottom bead string (9 beads pushed across, 1 left)"),
        dict(stars=3, prompt="Draw 10 things.", svg=_w(stack(NC(10, .7), drawspace(400, 300), gap=16)),
             a="10 things drawn (for example 2 rows of 5)"),
    ],
    exit=[
        # picture fixes (4 Dec): one paper task (draw 9); "show 10, then make it 9" with real counters is in the teacher note
        dict(wide=True, prompt="Draw 9 counters on the ten frame.", svg=tenframe(0, s=80), work="",
             a="9 counters: the top row full (5) and 4 below; 1 box is empty. Then with real counters: fill it (10), take 1 off (9)"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 3 · Represent 9 and 10"
L["guide_url"] = "https://drive.google.com/file/d/12qrECRagT0ATztXnDBciTybmR2c8bM4U/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children make 9 and 10 on fingers, bead strings and ten frames, and count to check: “There are 9 in all.” or “There are 10 in all.”</p>
<div class="dnm"><b>Do not miss:</b> 10 is a full ten frame or all our fingers; 9 is one less.</div>
<h4>Key model</h4><p>A ten frame and a bead string in fives (5 red, 5 blue).</p>
<h4>Avoid</h4><p>Writing number sentences. Numbers past 10.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: order and sequence, 1 more.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Touch and count 10 stars.</li><li>Count 8 fingers: how many in all?</li></ul>
<div class="dnm"><b>Gate:</b> if a child recounts from 1 when asked “how many?”, re-teach: the last number we say is how many.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>show</b> = make the number with things</li><li><b>ten frame</b> = 10 boxes: 2 rows of 5</li><li><b>full</b> = no gaps</li></ul>
<h4>Teacher words</h4><ul><li>“How many are there? How many are there now?”</li><li>“How many different ways can you show 9? 10?”</li></ul>
<h4>Routine</h4><p>Make the number, count to check, say “There are ___ in all.”</p>
<h4>Resources</h4><p>Ten frames, counters, bead strings (5 red, 5 blue), number cards 1 to 10, cubes, buttons, a drum for counting beats.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Dots 5 and 4: show 9 on fingers (one finger down).</li><li>Fill a ten frame: 10 is full.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts all the fingers each time:</b> “Show 5 at once. Then 4 more.”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>9 and 10 on a bead string, 9 cubes in rows of 5, then find the missing number card.</p>
<h4>Watch for</h4><ul><li><b>Skips a bead or a box:</b> “Move each one as you count.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Counters, ten frames and bead strings on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: 9 and 10 on a ten frame. Leave crossing out (★★) and drawing 10 (★★★) until making 9 and 10 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>On paper: the child draws 9 counters on the ten frame: “1 box is empty. 9.”</li><li>Then with real counters: fill the frame (“10. It is full.”), take one off (“Now there are 9.”)</li></ul>
<h4>Show call</h4><p>Show 9 on fingers. “Is this 10? How do you know?” (one finger is down)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“There are 9 in all.” “There are 10 in all.” “There are ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 3 slides and adult-led ideas (fingers, bead strings, cards 1 to 10 with one missing, actions, a counting book), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at first and next, and at 1 more.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Act out the egg and the chick. Count the apples with counters.")
for p, g in zip(L["prereq"], [
    _gd(intro="Touch and count the stars.",
        steps=["Count the top row: 5.", "Count on the bottom row: 6 to 10.", "Circle 10."],
        tools=[CT(10), TF(10)],
        point="Touch each star once and say one number, so we count every star once.", say="“Touch and count these. How do you know you counted each one?”", ell="Frame: “There are 10 stars.”",
        tier2="Move a counter onto each star.", watch="Missing a star. Response: “Touch each star once.”"),
    _gd(intro="How many fingers in all?",
        steps=["Count the fingers on the first hand: 5.", "Count on: 6, 7, 8.", "Circle 8."],
        tools=[TF(8)],
        point="The last number we say is how many.", say="“So how many in all?”", ell="Frame: “There are 8 fingers.”",
        tier2="Show the same fingers on your own hands.", watch="Recounting from 1 when asked how many. Response: “What was the last number you said?”",
        stuck="Gate: if a child recounts, re-teach that the last number is how many before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will show 9 and 10.",
                       point="We can show 9 and 10 in many ways; count to check.",
                       ell="Pre-teach 3 words: show (hold it up), ten frame (trace the 2 rows), full (no gaps: pat every box).",
                       student="“There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Real ten frames, counters and bead strings for every child.")
for p, g in zip(L["ido"], [
    _gd(intro="How many dots? Show it on your fingers.",
        steps=["See 5 dots and 4 dots.", "Count all: 9.", "Show 5 fingers and 4 fingers.", "Say: “There are 9 in all.”"],
        tools=[TF(9), RK(9)],
        point="9 is 5 and 4. On 10 fingers, one is down: 1 less than 10.", say="“Do you need to count your fingers?”", student="“There are 9 in all.”",
        ell="Show and say: “5 ... and 4.”", tier2="Fingers touch the dots one by one.", watch="Showing 10 fingers. Response: “How many dots? Count again.”"),
    _gd(intro="Show 10 on the ten frame.",
        steps=["Fill the top row: 5.", "Fill the bottom row: 6 to 10.", "The ten frame is full.", "Say: “There are 10 in all.”"],
        tools=[TF(10)],
        point="A ten frame has 10 boxes. Every box full means 10.", say="“Is it full? How do you know it is 10?”", student="“There are 10 in all. It is full.”",
        ell="Pat each box: “full”.", tier2="Put counters on a real frame.", watch="Leaving a gap. Response: “Is every box full?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="Show 9 on the bead string.",
        steps=["Push 5 red beads.", "Push 4 blue beads: 6, 7, 8, 9.", "Say: “There are 9 beads.”"],
        tools=[RK(9)],
        point="9 is 5 and 4 on a bead string: 5 of one color, then 4 more.", say="“How do you know it is 9?”", student="“5 red and 4 blue: 9.”",
        ell="Frame: “There are 9 beads.”", tier2="Push each bead and count aloud.", watch="Pushing all 10. Response: “Stop at 9. One stays back.”"),
    _gd(intro="Show 10 on the bead string.",
        steps=["Push 5 red beads.", "Push 5 blue beads.", "Say: “There are 10 beads.”"],
        tools=[RK(10)],
        point="10 is 5 and 5. We see 5 red, so we count on the blue: 6, 7, 8, 9, 10.", say="“Do we need to count them all?”", student="“5 and 5 is 10.”",
        ell="Two hands of 5.", tier2="Push one color, then the other.", watch="Counting every bead from 1. Response: “5 red is 5. Count on the blue.”"),
    _gd(intro="In this problem we count 9 cubes and find the card.",
        steps=["Look at the top row: 5.", "Count on: 6, 7, 8, 9.", "Find the card 9.", "Say: “There are 9 cubes in all.”"],
        tools=[TF(9), CT(9)],
        point="A row of 5 is 5, so we count on from 5. 5 and 4 is 9, the same as on our fingers.", say="“How many? How do you know?”", student="“There are 9 cubes in all.”",
        ell="Frame: “There are ___ cubes.”", tier2="Build it with real cubes and touch each one.", watch="Picking 10. Response: “Count on from 5 again: 6, 7, 8, 9.”"),
    _gd(intro="Which number card is missing?",
        steps=["Count along the cards: 1 to 8.", "Next comes the gap.", "Then 10.", "The missing number is 9."],
        tools=[{"k": "numbertrack", "from": 1, "to": 10, "hide": [9]}],
        point="Count on: 7, 8, 9, 10. 9 comes after 8 and before 10.", say="“Which number is missing?”", student="“9 is missing.”",
        ell="Count along together.", tier2="Real number cards to touch.", watch="Saying 11. Response: “Count again: 7, 8, ...”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Draw 9 counters on the ten frame.",
        steps=["Draw 5 in the top row.", "Draw 4 in the bottom row.", "Count: 9. One box is empty."],
        tools=[TF(9)],
        point="Fill the top row first: 5. Then 4 more. One box stays empty: 9.", ell="Frame: “I drew 9.”", tier2="Put real counters on first, then draw.",
        tell="“Fill the top row first.”", watch="Filling all 10 boxes. Response: “Count them. Stop at 9.”"),
    _gd(intro="Join each picture to its number.",
        steps=["Count the ten frame: 10.", "Join it to 10.", "Count the fingers: 9.", "Join them to 9."],
        tools=[TF(10), TF(9)],
        point="Count each picture first. The numeral tells how many we counted.", ell="Frame: “This shows ___.”", tier2="Count with a finger on each one.",
        tell="“Count each picture first.”", watch="Joining both to the same number. Response: “Count them again.”"),
    _gd(intro="In this problem we find the bead string that shows 9.",
        steps=["Look at the red beads: 5.", "Count on the next beads.", "Find the string with 1 bead left back.", "Circle it: 9."],
        tools=[RK(9), RK(10)],
        point="★★ 5 red, then count on. 9 is one less than 10, so 1 bead stays back.", ell="Frame: “This one shows 9.”", tier2="Use a real bead string.",
        tell="“Count on from 5.”", watch="Circling the top string (10). Response: “Are any beads left back? Count them.”"),
    _gd(intro="Draw 10 things.",
        steps=["Choose something easy to draw.", "Draw 5 in a row.", "Draw 5 more under them.", "Count to check: 10."],
        tools=[TF(10), CT(10)],
        point="★★★ Two rows of 5 is 10, like a full ten frame.", ell="Frame: “I drew 10 ___.”", tier2="Draw dots in two rows of 5.",
        tell="“Two rows of 5 is 10.”", watch="Drawing 9 or 11. Response: “Count with me, touch each one.”",
        reveals="Can make 10 and check by counting. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Draw 9 counters on the ten frame.",
        steps=["Draw the top row: 5.", "Draw 4 more below: 6, 7, 8, 9.", "Say: “1 box is empty. There are 9.”"],
        tools=[TF(10), TF(9)],
        point="Represent 10 and 9; link a full frame to 10.", reveals="Fills the frame without gaps and takes one off for 9. Note who recounts from 1.",
        ell="Frame: “There are ___.”", tier2="Allow real counters.",
        watch="Leaving gaps in the frame. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.dots(5), w.heavy("brick", "feather", "left", when="last term"), _E[0], _E[1]])

# ---- qw7 b18 (26 Nov additions): Visual / concrete support card on every problem; warm4_guides with tools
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


TF = lambda n: {"k": "tenframe", "count": n}
FG = lambda n: {"k": "fingers", "n": n}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
NC10 = {"k": "numcards", "from": 1, "to": 10}
_add26(L, {
    "prereq": [
        _S(["Put a counter on each star.", "Move them to a ten frame: 5 on top, 5 below.", "The frame is full: 10."], ["Point to the top row: 5.", "Count on the bottom row: 6 to 10."],
           "“5 and 5 more is 10. A full ten frame is 10.”", [TF(10), {"k": "objects", "kind": "star", "n": 10, "color": "yellow"}]),
        _S(["Show 5 fingers on one hand and 3 on the other.", "Say 5, count on: 6, 7, 8."], ["Point to the full hand: 5.", "Count on the other hand: 6, 7, 8."],
           "“A full hand is 5. 5 and 3 more is 8.”", [FG(8), TF(8)]),
    ],
    "ido": [
        _S(["Put 5 counters in the top row and 4 below.", "Show 5 fingers and 4 fingers.", "Count all: 9."], ["Point to the 5 dots, then the 4 dots.", "Count on: 6, 7, 8, 9."],
           "“5 and 4 more is 9.”", [TF(9), FG(9)]),
        _S(["Fill the top row of a ten frame: 5.", "Fill the bottom row: 6 to 10.", "No gaps: full."], ["Point to each box.", "Every box has a counter: 10."],
           "“A full ten frame is 10.”", [TF(10), FG(10)]),
    ],
    "wedo": [
        _S(["Push 5 red beads across.", "Push 4 blue beads: 6, 7, 8, 9.", "1 bead is left back."], ["Point to the 5 red beads.", "Count on the next 4: 9."],
           "“5 red and 4 more is 9.”", [RK(9), FG(9)]),
        _S(["Push 5 red beads across.", "Push 5 more: 6 to 10.", "No beads left back on that row."], ["Point to 5 red and 5 more.", "Count on: 10."],
           "“5 and 5 is 10.”", [RK(10), TF(10)]),
        _S(["Build the cubes: a row of 5 and a row of 4.", "Say 5, count on: 6, 7, 8, 9.", "Find the 9 card."], ["Point to the row of 5.", "Count on the next row: 9. Circle 9."],
           "“5 and 4 more is 9 cubes.”", [TF(9), {"k": "numcards", "from": 8, "to": 10}]),
        _S(["Lay number cards 1 to 10 in order.", "Turn one face down.", "Count along. Which number is hidden?"], ["Point to each card and say it.", "After 8 and before 10 comes 9."],
           "“After 8 comes 9, then 10.”", [{"k": "numbertrack", "from": 1, "to": 10, "hide": [9]}, {"k": "numcards", "from": 1, "to": 10, "hide": [9]}]),
    ],
    "youdo": [
        _S(["Put 5 counters in the top row.", "Put 4 below. Count: 9.", "1 box is empty."], ["Draw 5 in the top row.", "Draw 4 below. 1 box stays empty."],
           "“9 is 1 gap from full.”", [TF(9)]),
        _S(["Fill a ten frame: 10.", "Show 9 fingers.", "Match each to its card."], ["Count the frame: 10. Join it to 10.", "Count the fingers: 9. Join them to 9."],
           "“Full frame is 10. 9 fingers is 1 less.”", [TF(10), FG(9), NC10]),
        _S(["Push 10 beads across on one row.", "Push 9 on another row.", "Find the row with 1 bead left back."], ["Point to the 5 red beads on each string.", "Count on. Find 9."],
           "“9 beads: 1 bead is left back.”", [RK(9), RK(10)]),
        _S(["Put 10 counters in 2 rows of 5.", "Draw 1 thing for each counter."], ["Draw 5 in a row.", "Draw 5 more under them. Count: 10."],
           "“2 rows of 5 make 10.”", [TF(10), {"k": "counters", "n": 10, "color": "red", "rows": 5}]),
    ],
    "exit": [
        _S(["Fill a ten frame: 10.", "Take 1 counter off.", "Count: 9."], ["Point to each box: full is 10.", "1 box empty: 9."],
           "“Full is 10. Take 1 off: 9.”", [TF(10), TF(9)]),
    ],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we count dots.", steps=["Touch each dot once.", "Say one number for each dot.", "Say the last number: 5."],
          point="The last number we say tells how many: 5.", ell="Frame: “There are 5 dots.”", tier2="Put a counter on each dot as you count.",
          watch="Counting a dot twice. Response: “Touch each dot once.”", tools=[{"k": "dotcards", "n": 5}],
          support=_S(["Put a counter on each dot.", "Move each counter as you count: 1 to 5."], ["Point to each dot.", "Check off each dot as you count."],
                     "“The last number is how many: 5.”", [{"k": "dotcards", "n": 5}, FG(5)])),
    _gd26(intro="In this box we find the heavier one.", steps=["Look at the balance.", "Find the side that is down.", "Circle the brick."],
          point="The heavier thing pushes its side down.", ell="Frame: “The brick is heavier.”", tier2="Hold a brick and a feather, one in each hand.",
          watch="Circling the feather. Response: “Which side is down? Down is heavier.”", tools=[{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}],
          support=_S(["Put 3 cubes on one pan and a leaf on the other.", "Watch the cube side go down."], ["Point to the low side: heavier.", "Circle what is on it."],
                     "“Down is heavier.”", [{"k": "scale", "mode": "balance", "left": ["cube", "cube", "cube"], "right": ["leaf"]}])),
    _gd26(intro="In this box we find what happens first.", steps=["Look at the chick and the egg.", "Ask: which comes first?", "Circle the egg."],
          point="The chick grows inside the egg, so the egg comes first.", ell="Frame: “First the egg. Then the chick.”", tier2="Act it out: curl up (egg), then hatch (chick).",
          watch="Circling the chick. Response: “Where does the chick come from?”", tools=[{"k": "numcards", "from": 1, "to": 2}],
          support=_S(["Put a toy egg and a toy chick on the table.", "Put card 1 by the egg and card 2 by the chick."], ["Point: first the egg.", "Then the chick."],
                     "“First the egg, then the chick.”", [{"k": "numcards", "from": 1, "to": 2}])),
    _gd26(intro="In this box we find 1 more than 6.", steps=["Count the 6 apples.", "Count on 1 more: 7.", "Circle 7."],
          point="1 more is the next number: after 6 comes 7.", ell="Frame: “6 and 1 more is 7.”", tier2="Put 6 counters, then 1 more. Count on.",
          watch="Circling 6. Response: “There is 1 more apple. Count on.”", tools=[{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6}],
          support=_S(["Put 6 counters on a ten frame.", "Put 1 more. Count on from 6: 7."], ["Point to 6 on the track.", "Step 1 box along: 7."],
                     "“6 and 1 more is 7.”", [{"k": "tenframe", "count": 7}, {"k": "numbertrack", "from": 1, "to": 10, "marker": 6}])),
]


# ---- best tools (Tim, 27 Nov; handoff/team/BESTTOOLS.md): 2-3 ranked tools per problem, then the support card's
# concrete and visual tools. Represent 9 and 10: the ten frame (9 has 1 empty box, 10 is full), the bead string /
# rekenrek (5 red and 4 white), fingers (5 and 4), number cards and numeralwrite (planned) for 9 and 10.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
import defs._bestpkb as bt  # noqa: E402
o = lambda s, i, j=0, **k: bt.own(L, s, i, j, **k)
TF, FG, RK, NW, NC = bt.TF, bt.FG, bt.RK, bt.NW, bt.NC
_sb(L, {
    "warm": [[o("warm", 0), bt.FD(5, "dice"), bt.CM(5, "counter", "line")], [o("warm", 1), bt.BAL(["leaf"], ["leaf"])],
             [bt.SQ(["egg", "chick"], slots=["First", "Then"]), o("warm", 2)], [TF(6, 1), bt.NT(1, 10, marker=6), RK(7)]],
    "prereq": [[bt.CM(10, "star", "scatter"), TF(10), bt.CT(10, rows=5)], [FG(8), TF(8), NC(6, 10)]],
    "ido": [[TF(9), RK(9), FG(9)], [TF(10), FG(10), NW(10)]],
    "wedo": [[RK(9), TF(9), FG(9)], [RK(10), TF(10), FG(10)], [bt.CM(9, "cube", "scatter"), TF(9), NC(1, 10)], [NC(1, 10, hide=[9]), bt.NT(1, 10, hide=[9]), NW(9)]],
    "youdo": [[TF(9), NW(9), RK(9)], [TF(10), FG(9), NC(9, 10)], [RK(9), RK(10), TF(9)], [bt.CT(10, rows=5), TF(10), bt.DC(10, "domino", parts=[5, 5])]],
    "exit": [[TF(10), TF(9), RK(10)]],
})
_sst(L, {
    "warm": [(bt.CT(5), o("warm", 0)), (o("warm", 1), o("warm", 1)), (bt.SQ(["egg", "chick"], slots=["First", "Then"]), o("warm", 2)), (TF(6, 1), bt.NT(1, 10, marker=6))],
    "prereq": [(TF(10), bt.CM(10, "star", "scatter")), (FG(8), TF(8))],
    "ido": [(FG(9), TF(9)), (TF(10), NW(10))],
    "wedo": [(RK(9), TF(9)), (RK(10), TF(10)), (bt.CT(9, rows=5), NC(1, 10)), (NC(1, 10, hide=[9]), bt.NT(1, 10, hide=[9]))],
    "youdo": [(bt.CT(9, rows=5), TF(9)), (FG(9), TF(10)), (RK(9), RK(10)), (bt.CT(10, rows=5), TF(10))],
    "exit": [(TF(10), TF(9))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5}),
        dict(mode='point', prompt='Point to the heavier one.', correct_when='Points to the brick (its side is down)', tool={'k': 'scale', 'mode': 'balance', 'left': ['cube', 'cube', 'cube'], 'right': ['leaf']}),
        dict(mode='hold_up', card='word', prompt='Show the egg card or the chick card.', choices=['egg', 'chick'], answer='egg', correct_when='Shows egg: the egg (right)', tool={'k': 'numcards', 'from': 1, 'to': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'tenframe', 'count': 6, 'count2': 1}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many stars.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'countmat', 'n': 10, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many fingers.', choices=[7, 8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'fingers', 'n': 8}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9: 5 and 4. Show 5 fingers and 4 fingers.', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='build', prompt='Show 10 on the ten frame.', correct_when='Builds it: 10 counters: the ten frame is full', tool={'k': 'tenframe', 'count': 10}),
    ],
    "wedo": [
        dict(mode='build', prompt='Show 9 on the bead string.', correct_when='Builds it: 9 beads pushed across: 5 red and 4 blue', tool={'k': 'rekenrek', 'beads': 20, 'show': 9}),
        dict(mode='build', prompt='Show 10 on the bead string.', correct_when='Builds it: 10 beads: 5 red and 5 blue', tool={'k': 'rekenrek', 'beads': 20, 'show': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes on your fingers.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9: 5 and 4. Find the card 9.', tool={'k': 'countmat', 'n': 9, 'kind': 'cube', 'layout': 'scatter'}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numcards', 'from': 1, 'to': 10, 'hide': [9]}),
    ],
    "youdo": [
        dict(mode='build', prompt='Put 9 counters on the ten frame.', correct_when='Builds it: 9 counters drawn, one box empty', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='match', prompt='Move each one to its match.', pairs=[['ten frame', '10'], ['fingers', '9']], correct_when='Moves or points each one to its match: ten frame to 10; fingers to 9', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to the bead string that shows 9.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom bead string (9 beads pushed across, 1 left)', tool={'k': 'rekenrek', 'beads': 20, 'show': 9}),
        dict(mode='build', prompt='Put 10 counters.', correct_when='Builds it: 10 things drawn (for example 2 rows of 5)', tool={'k': 'counters', 'n': 10, 'color': 'red', 'rows': 5}),
    ],
    "exit": [
        dict(mode='build', prompt='Show 9 on the ten frame.', correct_when='Builds it: 9 counters, 1 box empty', tool={'k': 'tenframe', 'count': 0}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

# decision 7: a partly worked We Do 1 (the I Do 1 type): the first plate is counted (5); children count on the second plate and show 10
add_problem(L, "wedo", dict(prompt="Count the dots. Show the number on your fingers.",
                            svg=side(caption(dotgroups([5], plate=True), "5", fs=44), dotgroups([5], plate=True), hands(5, s=120), gap=30),
                            a="10: 5 and 5. Show all 10 fingers.",
                            notes="Partly worked: the first plate is counted (5) and 5 fingers are up. Children count on along the second plate: 6, 7, 8, 9, 10, and show 10 fingers."),
            dict(intro="In this problem we finish the last step.", point="The first plate is 5. Count on along the second plate: 6, 7, 8, 9, 10. All my fingers: 10.",
                 steps=["Point to the first plate: “5.” Show 5 fingers.", "Touch each dot on the second plate: 6, 7, 8, 9, 10.", "Show 10 fingers. All say: “There are 10 in all.”"],
                 say="“This plate is 5. Count on: 6 ...”", student="“There are 10. 5 and 5.”",
                 ell="Hold up one hand: “5.” Then the other: “10.”", tier2="Put a counter on each dot of the second plate as you count on.",
                 watch="Counting the first plate again from 1. Response: “This plate is 5. Start at 6.”",
                 stuck="Reteach the prerequisite: count to 10 in order. Count 10 fingers one at a time, then 10 cubes.", tools=[TF(10), RK(10), FG(10)]),
            dict(concrete=["Put 5 counters on one plate and 5 on another.", "Say “5” for the first plate.", "Count on along the second: 6 to 10."],
                 visual=["Point to the 5 under the first plate.", "Touch each dot on the second plate: 6, 7, 8, 9, 10."],
                 say="“5 and 5 more is 10. All my fingers.”", tools=[FG(10), TF(10)]),
            best=[TF(10), RK(10), FG(10)], tools=(FG(10), TF(10)),
            nopencil=dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[9, 10], answer=10,
                          correct_when='Shows 10 (fingers or the 10 card): 5 and 5', tool={'k': 'dotcards', 'n': 10, 'layout': 'domino', 'parts': [5, 5]}),
            at=0)


# decision 7: 3 ★ problems of one type in a row (how many? circle the number): a ten frame of 9, 10 fingers, 9 cubes (all new)
def _count_circle(what, n, pic, best, at, wide=False):
    add_problem(L, "youdo", dict(stars=1, wide=wide, prompt=f"How many {what}? Circle the number.",
                                 svg=(side if wide else stack)(pic, numcards([8, 9, 10], w=56, h=66, fs=44, gap=20, write=False), gap=60 if wide else 18), a=str(n)),
                dict(intro=f"In this problem we count the {what} and find the number.", point=f"★ Count each one once. 5 and {n - 5} more is {n}. Find that numeral.",
                     steps=["Count the first 5.", f"Count on: {', '.join(str(i) for i in range(6, n + 1))}.", f"Circle {n}."], tell="“5, then count on.”",
                     ell=f"Frame: “There are {n} {what}.”", tier2="Put a counter on each one, then count the counters on a ten frame.",
                     watch=f"Circling {n - 1 if n == 10 else n + 1}. Response: “Touch each one once. How many?”",
                     stuck="Reteach the prerequisite: count to 10 with one touch for each. Fill a ten frame with counters, one at a time.", tools=[TF(n), RK(n)]),
                dict(concrete=["Put a counter on each one.", "Move the counters onto a ten frame: 5 on top.", f"Count on: {n}. Find the card."],
                     visual=["Point to the first 5.", f"Count on to {n}. Circle {n}."], say=f"“5 and {n - 5} more is {n}.”", tools=[TF(n), {"k": "numcards", "from": 8, "to": 10}]),
                best=best, tools=(bt.CT(n, rows=5), TF(n)),
                nopencil=dict(mode='tap', card='number', prompt=f'Point to the number that shows how many {what}.', choices=[8, 9, 10], answer=n,
                              correct_when=f'Points to or taps {n}', tool={'k': 'tenframe', 'count': n}),
                at=at)


_count_circle("counters", 9, tens_of("counter", 9, s=40, gap=10, col=RED), [TF(9), NC(8, 10), RK(9)], 0)
_count_circle("fingers", 10, hands(10, s=84), [FG(10), NC(8, 10), TF(10)], 1)
_count_circle("cubes", 9, tens_of("cube", 9, s=38, gap=8), [bt.CM(9, "cube", "line"), NC(8, 10), TF(9)], 2, wide=True)
_T = "Reteach the prerequisite: count to 10 with one touch for each. Fill a ten frame with counters, one at a time."
_F5 = "Reteach the prerequisite: a full row is 5. Fill one row of a ten frame and say “5”, then count on."
fill_teacher(L, {
    "prereq": [(None, _T), (None, None)],
    "ido": [(None, _F5), (None, _T)],
    "wedo": [(None, None), (None, _F5), (None, _F5), (None, _F5), (None, "Reteach the prerequisite: say 1 to 10 in order. Count along a number track with a finger.")],
    "youdo": [(None, None), (None, None), (None, None), (None, _F5), (None, _T), (None, _F5), (None, "Reteach the prerequisite: 10 is 2 rows of 5. Fill a ten frame, then draw the same.")],
    "exit": [("“Draw 9 counters on the ten frame.” Then: “Show me 10. Now make it 9.”", None)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many? Circle the number" problems
