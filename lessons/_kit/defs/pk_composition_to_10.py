"""PK4 · Composition to 10 (Spring Block 5, Step 7).
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 7: the teaching slides (turn over two dot cards that total
each number: 7, 10, 6, 9, 8), the step page (key questions, sentence stems, adult-led ideas: collect two dot plates that
total a spinner number, dough domino biscuits with up to 10 sprinkles, a magic number card game, the hidden bottom of a
dice) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, dotgroups, tenframe, domino, sandtimer, whole_parts, numcard, numcards, qbox, side, stack,
                         frame, caption, RED, BLU, GRN, YEL, PNK, PUR, ORG, _w)
from defs._pk_a import dice

TF = lambda a, b=0: {"k": "tenframe", "count": a + b}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
NUMS = lambda ns: numcards(ns, w=60, h=70, fs=46, gap=22, write=False)
NC = lambda n, k=1: numcard(n, w=int(90 * k), h=int(110 * k), fs=int(72 * k), fill="#fff3c4")


def P(n, r=13, step=30):
    """one paper dot plate showing n."""
    return dotgroups([n], r=r, step=step, plate=True)


def plates(*ns, gap=22, **k):
    return side(*[P(n, **k) for n in ns], gap=gap)


L = dict(
    id="PK_Composition_to_10", warm_h=30, check_h=46,
    tools=["partwhole", "tenframe", "dots", "counters"],
    grade="PK4",
    title="Composition to 10",
    ican="I can find 2 parts that make a whole to 10.",
    ccss="K.OA.A.3",
    wrm="WRM Reception · Spring Block 5 · Step 7",
    student_intro="In this lesson we will find 2 parts of a number.",
    warm_domains=["Time", "Compare numbers"],
    warm4=[
        dict(q=f'<p>Circle the timer that has <b>finished</b>.</p>{V(side(sandtimer(110, sand=0), sandtimer(110, sand=1), sandtimer(110, sand=0.5), gap=36))}',
             a="the middle timer", slide="Circle the timer that has finished.", strand="Time", when="last month"),
        dict(q=f'<p>Circle the ten frame with <b>more</b>.</p>{V(stack(tenframe(6, s=44), tenframe(8, s=44), gap=16))}',
             a="the bottom ten frame (8)", slide="Circle the ten frame with more.", strand="Compare numbers", when="last week"),
    ],
    prereq=[
        dict(q=f'<p>Count the dots. Circle the number.</p>{V(stack(dice(5, s=90), NUMS([4, 5, 6]), gap=16))}',
             a="5", slide="Count the dots. Circle the number."),
        dict(q=f'<p>Count the dots on <b>both</b> plates. Circle the number.</p>{V(stack(plates(4, 3, r=12, step=28), NUMS([6, 7, 8]), gap=16))}',
             a="7", slide="Count the dots on both plates. Circle the number."),
    ],
    intro=dict(
        vocab=[("whole", "all of it"), ("part", "one piece of the whole"), ("make", "two parts make the whole")],
        svg=side(plates(4, 3, r=18, step=40), whole_parts(7, 4, 3, r=44, fs=40), gap=50),
        rule="Two parts make the whole.",
        stem="The whole is ___. ___ and ___ make ___.",
    ),
    ido=[
        dict(prompt="Find 2 plates that make 7.", svg=side(NC(7), plates(4, 1, 3, r=18, step=40), gap=50),
             a="4 and 3: “The whole is 7. 4 and 3 make 7.”",
             notes="Spin a number: 7. SAY: 'I need two plates that make 7.' Pick up the 4 plate: 'I have 4. I need 3 more.' "
                   "Pick up the 3 plate. Count all the dots: 7. All say: 'The whole is 7. 4 and 3 make 7.'"),
        dict(prompt="Find 2 plates that make 10.", svg=side(NC(10), plates(6, 2, 4, r=18, step=40), gap=50),
             a="6 and 4: “The whole is 10. 6 and 4 make 10.”",
             notes="SAY: 'Now the whole is 10.' Pick up the 6 plate: 'I have 6. Count on to 10: 7, 8, 9, 10. I need 4.' "
                   "Pick up the 4 plate. Check on a ten frame: 6 and 4 fill it. All say: '6 and 4 make 10.'"),
    ],
    wedo=[
        dict(prompt="Find 2 plates that make 6.", svg=side(NC(6), plates(4, 5, 2, r=18, step=40), gap=50),
             a="4 and 2",
             notes="A child collects two plates. ASK: 'What is the whole? What are the parts?' Count all the dots to check: 6. "
                   "All say: 'The whole is 6. 4 and 2 make 6.'"),
        dict(prompt="Find 2 plates that make 9.", svg=side(NC(9), plates(3, 5, 4, r=18, step=40), gap=50),
             a="5 and 4",
             notes="ASK: 'If 5 is a part, what must the other part be?' Count on from 5: 6, 7, 8, 9: 4 more. "
                   "A child finds the 4 plate. All say: '5 and 4 make 9.'"),
        dict(prompt="Find 2 plates that make 8.", svg=side(NC(8), plates(2, 5, 6, r=18, step=40), gap=50),
             a="2 and 6",
             notes="Children work with a partner: one finds a part, the other finds the part that makes 8. "
                   "Check by counting all. Ask: 'Is there another way to make 8?' (4 and 4, 5 and 3)"),
        dict(prompt="Find the dots on the bottom. The top shows 4.", svg=side(dice(4, s=150), stack(NC(7, .8), qbox(80), gap=20), gap=60),
             a="3 (4 and 3 make 7; turn the dice to check)",
             notes="Roll a big dice. Turn it over and count top and bottom together: 7. Roll again and count again: 7. "
                   "ASK: 'Is it 7 every time? How do you know?' Then: 4 on top. '4 and what make 7?' Show 4 fingers, count on 5, 6, 7: 3 more fingers. Turn the dice over to check: 3."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle 2 plates that make 5.", svg=_w(stack(NC(5, .7), plates(3, 2, 4, r=13, step=30), gap=18)),
             a="3 and 2"),
        dict(stars=1, prompt="Draw the other part. The whole is 6.", svg=_w(stack(NC(6, .7), domino(4, 0, s=110), gap=18)),
             a="2 dots drawn on the empty side"),
        dict(stars=2, prompt="Circle 2 plates that make 10.", svg=_w(stack(NC(10, .7), plates(7, 5, 3, r=13, step=30), gap=18)),
             a="7 and 3"),
        dict(stars=3, prompt="Draw dots on both sides. Show 8.", svg=_w(stack(NC(8, .7), domino(0, 0, s=130), gap=18)),
             a="any two parts that make 8, for example 4 and 4, 5 and 3, 6 and 2"),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="Find 2 plates that make 8. Say: “The whole is 8. I see ___ and ___.”", svg=side(NC(8), plates(3, 4, 5, 2, r=14, step=32), gap=40), work="",
             a="3 and 5. Then: “The whole is 6 and one part is 4. What is the other part?” (2)"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 7 · Composition to 10"
L["guide_url"] = "https://drive.google.com/file/d/1QQ60l3i8yW7vcc449Qr6cWefthu-NuNy/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children find two parts that make a whole to 10: “The whole is ___. ___ and ___ make ___.”</p>
<div class="dnm"><b>Do not miss:</b> say the whole first, then the parts; count all to check.</div>
<h4>Key model</h4><p>Dot plates (two parts) and a part-whole picture; a ten frame to check.</p>
<h4>Avoid</h4><p>The + and = signs. Making children find every way at once.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: time, compare numbers.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>How many dots? (5 on a dice face)</li><li>Count the dots on both plates (4 and 3).</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot read a dot plate to 6, flash dot plates 1 to 6 and count to confirm before this lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = one piece of the whole</li><li><b>make</b> = two parts make the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What is the whole? What are the parts?”</li><li>“If ___ is a part, then the other part must be ___.”</li></ul>
<h4>Routine</h4><p>Say the whole, find one part, find the part that is missing, count all to check.</p>
<h4>Resources</h4><p>Dot plates 0 to 10, a spinner 5 to 10, ten frames, dice, picture cards 0 to 10 for the magic number game, play dough and sprinkles.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>The whole is 7: 4 and 3.</li><li>The whole is 10: 6 and 4 (count on from 6).</li></ol>
<h4>Watch for</h4><ul><li><b>Picks any two plates:</b> “Count all the dots. Is it the whole?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>Two plates that make 6, 9 and 8, then the magic dice (children count top and bottom and find they make 7).</p>
<h4>Watch for</h4><ul><li><b>Says only one part:</b> “What is the other part?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Dot plates, counters and ten frames on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: two plates that make a whole to 6. Leave 10 (★★) and drawing 8 two ways (★★★) until wholes to 6 are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Child finds two plates that make 8: “The whole is 8. I see 3 and 5.”</li><li>“The whole is 6 and one part is 4. What is the other part?” (2)</li></ul>
<h4>Show call</h4><p>Show 5 and 2 for a whole of 8. “Is that right? How do you know?” Count all: 7.</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“The whole is ___.” “___ and ___ make ___.” “If ___ is a part, then the other part must be ___.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 7 slides and adult-led ideas (dot plates and a spinner, domino biscuits, magic number game, magic dice), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at timers, and at which group has more.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Turn a real sand timer. Count both ten frames.")
for p, g in zip(L["prereq"], [
    _gd(intro="How many dots?",
        steps=["Look at the dice pattern.", "Say how many: 5.", "Circle 5."],
        tools=[{"k": "dots"}, TF(5)],
        point="A dot pattern shows the number without counting: the dice 5 is 4 corners and 1 in the middle.", say="“How many? How do you see it?”", ell="Frame: “I see 5.”",
        tier2="A real dice to touch.", watch="Counting one by one. Response: “It is the dice pattern for 5: 4 and 1 in the middle.”"),
    _gd(intro="Count the dots on both plates.",
        steps=["Count the first plate: 4.", "Count on: 5, 6, 7.", "Circle 7."],
        tools=[TF(4, 3), PW(7, 4, 3)],
        point="Count two groups together: both plates are the whole.", say="“Count the dots on both plates. How many altogether?”", ell="Frame: “There are 7 altogether.”",
        tier2="Put a counter on each dot.", watch="Counting one plate only. Response: “That is one part. Altogether means both plates.”",
        stuck="Gate: if a child cannot read a dot plate to 6, flash and count plates 1 to 6 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find 2 parts of a number.",
                       point="Two parts make the whole.",
                       ell="Pre-teach 3 words: whole (arms round it all), part (one hand on a piece), make (bring two hands together).",
                       student="“The whole is ___. ___ and ___ make ___.” Rehearse: choral, partner, on your own.",
                       tier2="A part-whole mat with two plates on it.")
for p, g in zip(L["ido"], [
    _gd(intro="The whole is 7. Find two plates.",
        steps=["Say the whole: 7.", "Take a plate: 4.", "Find 3 more: the 3 plate.", "Count all to check: 7."],
        tools=[PW(7, 4, 3), TF(4, 3)],
        point="4 and 3 make 7. I have 4, so I count on 3 more to reach 7.", say="“I have 4. I need 3 more. How do I know?”", student="“The whole is 7. 4 and 3 make 7.”",
        ell="Frame: “___ and ___ make ___.”", tier2="Lay the plates on a part-whole mat.", watch="Taking the 1 plate. Response: “4 and 1: count. Is it 7? 5. We need more.”"),
    _gd(intro="The whole is 10. Find two plates.",
        steps=["Say the whole: 10.", "Take the 6 plate.", "Count on to 10: 4 more.", "Take the 4 plate."],
        tools=[PW(10, 6, 4), TF(6, 4)],
        point="6 and 4 make 10: on a ten frame, 6 full and 4 empty boxes.", say="“Count on from 6 to 10. How many more?”", student="“6 and 4 make 10.”",
        ell="Fingers: 6, then count on.", tier2="Check on a ten frame: it is full.", watch="Taking the 2 plate. Response: “Put 6 and 2 on the ten frame. Is it full? No: 2 gaps.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="The whole is 6.",
        steps=["Say the whole: 6.", "Try two plates.", "Count all: 6?", "Say: “4 and 2 make 6.”"],
        tools=[PW(6, 4, 2), TF(4, 2)],
        point="4 and 2 make 6. The plates are the parts; all the dots are the whole.", say="“What is the whole? What are the parts? How do you know?”", student="“The whole is 6. 4 and 2 make 6.”",
        ell="Frame: “The whole is ___.”", tier2="Counters on the plates.", watch="Choosing 5 and 2. Response: “Count all. Is it 6? 7. Too many.”"),
    _gd(intro="The whole is 9.",
        steps=["Take the 5 plate.", "Count on to 9: 6, 7, 8, 9.", "That is 4 more.", "Take the 4 plate."],
        tools=[PW(9, 5, 4), TF(5, 4)],
        point="If 5 is a part of 9, the other part is 4: count on from 5 to 9.", say="“If 5 is a part, what must the other part be? How do you know?”", student="“5 and 4 make 9.”",
        ell="Frame: “If ___ is a part, the other part is ___.”", tier2="Count on with fingers.", watch="Counting from 1 each time. Response: “We know 5. Start at 5: 6, 7, 8, 9.”"),
    _gd(intro="The whole is 8.",
        steps=["One partner takes a plate.", "The other finds the part to make 8.", "Count all to check."],
        tools=[PW(8, 2, 6), TF(2, 6)],
        point="2 and 6 make 8. There are other ways, because 8 can be split many ways.", say="“Is there another way to make 8? How do you know?”", student="“2 and 6 make 8.”",
        ell="Partner talk with the stem.", tier2="Use 8 counters and split them.", watch="Thinking only one way works. Response: “Take 8 counters. Move them: 4 and 4. Still 8.”"),
    _gd(intro="In this problem we find the dots on the bottom.",
        steps=["The top shows 4.", "Count on to 7: 5, 6, 7.", "That is 3.", "Turn the dice: 3!"],
        tools=[PW(7, 4, "?"), {"k": "dots"}],
        point="7 is the whole and 4 is one part. The rest of 7 is the other part: 3.", say="“4 and what make 7? How do you know?”", student="“The bottom is 3.”",
        ell="Frame: “4 and ___ make 7.”", tier2="7 counters: cover 4, count the rest.", watch="Saying 4 again. Response: “4 is the part we see. Count on from 4 to 7: 3 more.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Find 2 plates that make 5.",
        steps=["Say the whole: 5.", "Try two plates.", "Count all to check.", "Circle 3 and 2."],
        tools=[PW(5, 3, 2), TF(3, 2)],
        point="Two parts make 5 when all the dots together are 5.", ell="Frame: “3 and 2 make 5.”", tier2="Counters on the plates.",
        tell="“Count all the dots to check.”", watch="Circling 4 and 3. Response: “Count all. Is it 5? 7. Too many.”"),
    _gd(intro="The whole is 6. One part is 4.",
        steps=["Count the dots: 4.", "Count on to 6: 5, 6.", "Draw 2 dots on the empty side."],
        tools=[PW(6, 4, "?"), TF(4, 2)],
        point="The whole is 6. 4 is a part; count on to 6: 2 more.", ell="Frame: “4 and 2 make 6.”", tier2="6 counters: cover 4, count the rest.",
        tell="“Count on from 4.”", watch="Drawing 6 dots. Response: “6 is the whole. There are 4. How many more after 4?”"),
    _gd(intro="Find 2 plates that make 10.",
        steps=["Say the whole: 10.", "Take 7: count on to 10.", "That is 3 more.", "Circle 7 and 3."],
        tools=[PW(10, 7, 3), TF(7, 3)],
        point="★★ Two parts make 10 when they fill a ten frame.", ell="Frame: “7 and 3 make 10.”", tier2="Fill a ten frame with two colors.",
        tell="“Check on a ten frame: full is 10.”", watch="Circling 5 and 3. Response: “Fill a ten frame with 5 and 3. Is it full? No: 2 gaps.”"),
    _gd(intro="Make 8 on the domino.",
        steps=["Draw some dots on one side.", "Count on to 8 on the other side.", "Count all to check: 8."],
        tools=[PW(8, 5, 3), TF(8)],
        point="★★★ Compose 8 your own way: any 2 parts that are 8 altogether.", ell="Frame: “___ and ___ make 8.”", tier2="Use 8 counters, split them onto the two sides.",
        tell="“Count all your dots: 8.”", watch="Drawing 8 on each side. Response: “8 is the whole, both sides together, not each part.”",
        reveals="Can compose 8 from two parts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find 2 plates that make 8.",
        steps=["Say the whole: 8.", "Find two plates.", "Count all to check.", "Say: “The whole is 8. I see 3 and 5.”"],
        tools=[PW(8, 3, 5), PW(6, 4, "?")],
        point="Compose a whole from two parts; find a missing part by counting on.", reveals="Finds 3 and 5 and uses the stem; finds the missing 2 of 6. Note who picks any two plates.",
        ell="Frame: “The whole is ___. I see ___ and ___.”", tier2="Allow counters.",
        watch="Picking any two plates. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([6, 7, 8]), _E[0], w.position("ball", "under", "table", "on", when="last term"), _E[1]])
