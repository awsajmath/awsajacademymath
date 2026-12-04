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
        vocab=[("whole", "all of it"), ("part", "some of the whole"), ("make", "two parts make the whole")],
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
        dict(wide=True, prompt="Find 2 plates that make 8. Say: “The whole is 8. I see ___ and ___.”", svg=side(NC(8, 1.3), plates(3, 4, 5, 2, r=22, step=50), gap=40), work="", multistep=False,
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
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>whole</b> = all of it</li><li><b>part</b> = some of the whole</li><li><b>make</b> = two parts make the whole</li></ul>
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
        tools=[{"k": "dotcards", "n": 5, "layout": "dice"}, TF(5)],
        point="A dot pattern shows the number without counting: the dice 5 is 4 corners and 1 in the middle.", say="“How many? How do you see it?”", ell="Frame: “I see 5.”",
        tier2="A real dice to touch.", watch="Counting one by one. Response: “It is the dice pattern for 5: 4 and 1 in the middle.”"),
    _gd(intro="Count the dots on both plates.",
        steps=["Count the first plate: 4.", "Count on: 5, 6, 7.", "Circle 7."],
        tools=[TF(4, 3), PW(7, 4, 3)],
        point="Count two groups together: both plates are the whole.", say="“Count the dots on both plates. How many in all?”", ell="Frame: “There are 7 in all.”",
        tier2="Put a counter on each dot.", watch="Counting one plate only. Response: “That is one part. “In all” means both plates.”",
        stuck="Gate: if a child cannot read a dot plate to 6, flash and count plates 1 to 6 first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will find 2 parts of a number.",
                       point="Two parts make the whole.",
                       ell="Pre-teach 3 words: whole (arms around it all), part (one hand on a piece), make (bring two hands together).",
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
        tools=[dict(PW(7, 4, "?"), answer=3), {"k": "dice", "n": 1, "value": 4}],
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
        tools=[dict(PW(6, 4, "?"), answer=2), TF(4, 2)],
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
        point="★★★ Compose 8 your own way: any 2 parts that are 8 in all.", ell="Frame: “___ and ___ make 8.”", tier2="Use 8 counters, split them onto the two sides.",
        tell="“Count all your dots: 8.”", watch="Drawing 8 on each side. Response: “8 is the whole, both sides together, not each part.”",
        reveals="Can compose 8 from two parts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Find 2 plates that make 8.",
        steps=["Say the whole: 8.", "Find two plates.", "Count all to check.", "Say: “The whole is 8. I see 3 and 5.”"],
        tools=[PW(8, 3, 5), dict(PW(6, 4, "?"), answer=2)],
        point="Compose a whole from two parts; find a missing part by counting on.", reveals="Finds 3 and 5 and uses the stem; finds the missing 2 of 6. Note who picks any two plates.",
        ell="Frame: “The whole is ___. I see ___ and ___.”", tier2="Allow counters.",
        watch="Picking any two plates. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([6, 7, 8]), _E[0], w.position("ball", "under", "table", "on", when="last term"), _E[1]])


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


def _plates(w, a, b, others):
    """find the 2 plates (a and b) that make w, among plates a, b and others."""
    return _S([f"Put counters on 3 paper plates, like the picture: {others[0]}, {others[1]} and {others[2]}.", f"Say the whole: {w}.",
               f"Push 2 plates together: {a} and {b}. Count all: {w}.", "Try another pair: count all. Not the whole? Try again."],
              [f"Color {a} boxes red and {b} boxes yellow on a ten frame.", f"Count every box: {w}. The 2 plates make the whole."],
              f"“The whole is {w}. {a} and {b} make {w}.”",
              [PW(w, a, b), {"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b]}])


def _miss(w, a, b, thing="domino"):
    return _S([f"Count out {w} counters: the whole.", f"Put {a} on one side of a paper {thing}.", f"Count on from {a} to {w} as you put the rest on the other side: {b}."],
              [f"Draw a ten frame: color {a} boxes.", f"Count on to {w}: color {b} more. The new boxes are the other part."],
              f"“The whole is {w}. {a} is a part, so the other part is {b}.”",
              [dict(PW(w, a, "?"), answer=b), {"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b]}])


_add26(L, {
    "prereq": [
        _S(["Make 5 dots with counters, like the dice: 4 corners and 1 in the middle.", "Count to check: 5."], ["Look at the dice: 4 corners and 1 in the middle.", "Circle 5."],
           "“4 and 1 in the middle: 5. We can see it.”", [{"k": "dotcards", "n": 5, "layout": "dice", "flash": 2}, {"k": "numcards", "from": 4, "to": 6}]),
        _S(["Put 4 counters on one plate and 3 on another.", "Push the plates together. Count all: 7."], ["Point to each dot on both plates.", "Count on from 4: 5, 6, 7."],
           "“4 and 3 make 7. Count both plates.”", [PW(7, 4, 3), {"k": "dotcards", "n": 7, "layout": "frame", "parts": [4, 3]}]),
    ],
    "ido": [_plates(7, 4, 3, [4, 1, 3]), _plates(10, 6, 4, [6, 2, 4])],
    "wedo": [_plates(6, 4, 2, [4, 5, 2]), _plates(9, 5, 4, [3, 5, 4]), _plates(8, 2, 6, [2, 5, 6]),
             _S(["Roll a big dice. Count the top and the bottom: 7.", "Turn it to 4 on top.", "Show 4 fingers. Count on to 7: 5, 6, 7. That is 3 more fingers.", "Turn the dice over: 3."],
                ["Draw 7 dots in a ten frame: 4 red, then 3 yellow.", "The yellow dots are the bottom: 3."],
                "“The top and the bottom always make 7. 4 and 3 make 7.”", [dict(PW(7, 4, "?"), answer=3), {"k": "dice", "n": 1, "value": 4}, {"k": "fingers", "n": 7}])],
    "youdo": [_plates(5, 3, 2, [3, 2, 4]), _miss(6, 4, 2), _plates(10, 7, 3, [7, 5, 3]),
              _S(["Count out 8 counters.", "Put some on one side of a paper domino, the rest on the other side.", "Count all: 8. Move 1 across: still 8."],
                 ["Draw 8 dots in a ten frame in 2 colors, for example 5 and 3.", "Count all: 8."],
                 "“The whole is 8. 5 and 3 make 8. 4 and 4 make 8 too.”", [PW(8, 5, 3), PW(8, 4, 4), {"k": "dotcards", "n": 8, "layout": "domino", "parts": [5, 3]}])],
    "exit": [_S(["Put dot plates on the table, like the picture.", "Say the whole: 8.", "Push 2 plates together: 3 and 5. Count all: 8.", "Then: 6 counters, cover 4. How many are hidden? 2."],
                ["Color 3 boxes red and 5 yellow on a ten frame: 8.", "Draw 6 dots: 4 and 2."],
                "“The whole is 8. I see 3 and 5.” “The whole is 6. 4 is a part, so the other part is 2.”",
                [PW(8, 3, 5), dict(PW(6, 4, "?"), answer=2), {"k": "dotcards", "n": 8, "layout": "frame", "parts": [3, 5]}])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Point to 6, 7, 8.", "Say the next number.", "Write 9."],
          point="Each number is 1 more than the one before. After 8 comes 9.", ell="Frame: “After 8 comes 9.”", tier2="Step along a floor number track: 6, 7, 8, 9.",
          watch="Saying 8 again or 10. Response: “8 is here. What comes just after 8?”", tools=[{"k": "numbertrack", "from": 1, "to": 10, "hide": [9], "marker": 8}],
          support=_S(["Make towers of 6, 7 and 8 cubes.", "Build the next tower: 1 more cube. Count: 9."], ["Point along the number track: 6, 7, 8.", "The next box is 9."],
                     "“After 8 comes 9. It is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 10, "hide": [9], "marker": 8}, {"k": "cube", "towers": [6, 7, 8, 9]}])),
    _gd26(intro="In this box we find the timer that has finished.", steps=["Look at the sand in each timer.", "Find the timer with all the sand at the bottom.", "Circle it."],
          point="A timer has finished when all the sand is at the bottom.", ell="Frame: “This timer has finished.”", tier2="Turn a real sand timer and watch it.",
          watch="Circling the half timer. Response: “Is there sand still at the top?”", tools=[{"k": "timer"}],
          support=_S(["Turn a real sand timer over.", "Watch the sand fall. All at the bottom: finished."], ["Point to the top of each timer.", "No sand at the top: finished. Circle it."],
                     "“All the sand is at the bottom. The time has finished.”", [{"k": "timer"}])),
    _gd26(intro="In this box we find the ball under the table.", steps=["Look at both pictures.", "Find the ball below the table top.", "Circle it."],
          point="Under means below. On means on top.", ell="Frame: “The ball is under the table.”", tier2="Put a real ball on and under a table.",
          watch="Circling the ball on the table. Response: “Is the ball on top or below?”", tools=[{"k": "position", "obj": "ball"}],
          support=_S(["Put a ball on a table. Say “on”.", "Put the ball under the table. Say “under”."], ["Point to the table top in each picture.", "Circle the ball below it."],
                     "“Under is below. On is on top.”", [{"k": "position", "obj": "ball"}])),
    _gd26(intro="In this box we find the ten frame with more.", steps=["Count the top ten frame: 6.", "Count the bottom ten frame: 8.", "Circle the one with more: 8."],
          point="More means a bigger number. 8 is more than 6: the frame has fewer empty boxes.", ell="Frame: “8 is more than 6.”", tier2="Build both ten frames with counters and line them up.",
          watch="Circling 6. Response: “Line them up. Which has counters left over?”", tools=[{"k": "tenframe", "count": 6}, {"k": "compare", "a": 6, "b": 8}],
          support=_S(["Make 6 counters and 8 counters in 2 lines.", "Match them one to one.", "8 has 2 left over: 8 is more."], ["Count each ten frame: 6 and 8.", "The frame with fewer empty boxes has more: 8."],
                     "“8 is more than 6.”", [{"k": "tenframe", "count": 6}, {"k": "tenframe", "count": 8}, {"k": "compare", "a": 6, "b": 8}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
set_best(L, {
    "warm": [
        [b.NT(1, 10, marker=8, hide=[9]), b.CT(6, 7, 8, 9), b.FG(8)],
        [{"k": "timer"}, b.SEQ("day and night", 2, ask="first")],
        [b.POS("ball"), b.PS("table", [["ball", "under", "table"]], ask="under")],
        [b.ML(6, 8), b.TF(6, 8, frames=2), b.CMP(6, 8)],
    ],
    "prereq": [
        [b.DC(5, "dice"), b.FD(5, "dice"), b.TF(5)],
        [b.MAT(7, [4, 3], start="parts"), b.PW(7, [4, 3]), b.TF(4, 3)],
    ],
    "ido": [b.PWB(7, 4), b.PWB(10, 6)],
    "wedo": [b.PWB(6, 4), b.PWB(9, 5), b.PWB(8, 2), [b.DI(4), b.PW(7, [4, "?"], answer=3), b.FG(7)]],
    "youdo": [b.PWB(5, 3), b.PWB(6, 4, q=True), b.PWB(10, 7), [b.MAT(8, [5, 3]), b.PW(8, [5, 3]), b.DC(8, "domino", parts=[5, 3])]],
    "exit": [[b.PW(8, [3, 5]), b.MAT(6, [4, 2], hide="part"), b.TF(3, 5)]],
})
set_support_tools(L, {
    "warm": [(b.CT(6, 7, 8, 9), b.NT(1, 10, marker=8, hide=[9])), ({"k": "timer"}, {"k": "timer"}),
             (b.PS("table", [["ball", "on", "table"], ["ball", "under", "table"]], ask="under"), b.POS("ball")), (b.ML(6, 8, "counter", "counter"), [b.TF(6), b.TF(8)])],
    "prereq": [(b.DC(5, "dice", flash=2), b.NC(4, 6)), b.PWS(7, 4)],
    "ido": [b.PWS(7, 4), b.PWS(10, 6)],
    "wedo": [b.PWS(6, 4), b.PWS(9, 5), b.PWS(8, 2), (b.FG(7), b.TF(4, 3))],
    "youdo": [b.PWS(5, 3), b.PWS(6, 4), b.PWS(10, 7), (b.MAT(8, [5, 3]), b.DC(8, "frame", parts=[5, 3]))],
    "exit": [(b.MAT(8, [3, 5]), [b.DC(8, "frame", parts=[3, 5]), b.DC(6, "frame", parts=[4, 2])])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[8, 9, 10], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 8, 'hide': [9]}),
        dict(mode='point', prompt='Point to the timer that has finished.', choices=['left', 'middle', 'right'], answer='middle', at='middle', correct_when='Points to the middle timer', tool={'k': 'timer'}),
        dict(mode='point', prompt='Point to the ball under the table.', answer=2, at=2, correct_when='Points to the second picture (the ball is under the table)', tool={'k': 'position', 'obj': 'ball', 'hide': True}),
        dict(mode='point', prompt='Point to the ten frame with more.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the bottom ten frame (8)', tool={'k': 'matchline', 'a': 6, 'b': 8}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[4, 5, 6], answer=5, correct_when='Points to or taps 5: 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'partmat', 'whole': 7, 'parts': [4, 3], 'start': 'parts'}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to 2 plates that make 7.', correct_when='Points to 4 and 3: “The whole is 7. 4 and 3 make 7.”', tool={'k': 'partmat', 'whole': 7, 'parts': [4, 3], 'start': 'whole'}),
        dict(mode='point', prompt='Point to 2 plates that make 10.', correct_when='Points to 6 and 4: “The whole is 10. 6 and 4 make 10.”', tool={'k': 'partmat', 'whole': 10, 'parts': [6, 4], 'start': 'whole'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to 2 plates that make 6.', correct_when='Points to 4 and 2', tool={'k': 'partmat', 'whole': 6, 'parts': [4, 2], 'start': 'whole'}),
        dict(mode='point', prompt='Point to 2 plates that make 9.', correct_when='Points to 5 and 4', tool={'k': 'partmat', 'whole': 9, 'parts': [5, 4], 'start': 'whole'}),
        dict(mode='point', prompt='Point to 2 plates that make 8.', correct_when='Points to 2 and 6', tool={'k': 'partmat', 'whole': 8, 'parts': [2, 6], 'start': 'whole'}),
        dict(mode='point', prompt='Point to the dots on the bottom.', correct_when='Points to 3 (4 and 3 make 7; turn the dice to check)', tool={'k': 'dice', 'n': 1, 'value': 4}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to 2 plates that make 5.', correct_when='Points to 3 and 2', tool={'k': 'partmat', 'whole': 5, 'parts': [3, 2], 'start': 'whole'}),
        dict(mode='build', prompt='Use counters on the mat to show the other part.', correct_when='Builds it: 2 dots drawn on the empty side', tool={'k': 'partmat', 'whole': 6, 'parts': [4, 2], 'start': 'whole', 'hide': 'part'}),
        dict(mode='point', prompt='Point to 2 plates that make 10.', correct_when='Points to 7 and 3', tool={'k': 'partmat', 'whole': 10, 'parts': [7, 3], 'start': 'whole'}),
        dict(mode='build', prompt='Put counters on both sides.', correct_when='Builds it: any two parts that make 8, for example 4 and 4, 5 and 3, 6 and 2', tool={'k': 'partmat', 'whole': 8, 'parts': [5, 3], 'start': 'whole'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say: “The whole is 8?', frame='The whole is 8. I see ___ and ___.', correct_when='Says it (or points while the adult says it): 3 and 5. Then: “The whole is 6 and one part is 4. What is the other part?” (2)', tool={'k': 'partwhole', 'whole': 8, 'parts': [3, 5]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the whole is 7 and the 5 plate is picked; students find the other plate
add_problem(L, "wedo", dict(prompt="Find 2 plates that make 7.", svg=side(NC(7), plates(5, 1, 2, r=18, step=40), gap=50),
                            work=_fr("One plate: 5. The other plate: ___"), a="5 and 2: “The whole is 7. 5 and 2 make 7.”",
                            notes="Partly worked: the whole (7) and the first plate (5) are already found. Students count on from 5 to 7 (6, 7), find the 2 plate and say the stem."),
            dict(intro="In this problem we finish the last step.", point="7 is made of 5 and 2. We have the 5 plate. Count on from 5 to 7: 2 more.",
                 steps=["Read the first line: one plate, 5.", "Count on from 5 to 7: 6, 7. That is 2.", "Find the 2 plate. Say the stem."],
                 say="“We have 5. The whole is 7. Count on: 6, 7. Which plate do we need?”", student="“The whole is 7. 5 and 2 make 7.”",
                 ell="Frame: “If 5 is a part, the other part is ___.”", tier2="Real paper plates with counters; count all to check.",
                 watch="Picking the 1 plate. Response: “Count all the dots: 5 and 1 is 6. We need 7. Count on from 5: 6, 7.”",
                 stuck="Reteach the prerequisite: count on from 5. Hold up 5 fingers and say 6, 7.", tools=[PW(7, 5, 2), TF(5, 2)]),
            _plates(7, 5, 2, [5, 1, 2]), best=b.PWB(7, 5), tools=b.PWS(7, 5),
            nopencil=dict(mode='point', prompt='Point to the other plate that makes 7.', correct_when='Points to the 2 plate: “The whole is 7. 5 and 2 make 7.”',
                          tool={'k': 'partmat', 'whole': 7, 'parts': [5, 2], 'start': 'whole'}), at=0)
# decision 7: 3 ★ problems of one type in a row (circle 2 plates that make the whole): 5, a new 6, a new 7
for _w0, _a, _c, _ns, _at in ((6, 2, 4, (2, 5, 4), 1), (7, 3, 4, (3, 6, 4), 2)):
    add_problem(L, "youdo", dict(stars=1, prompt=f"Circle 2 plates that make {_w0}.", svg=_w(stack(NC(_w0, .7), plates(*_ns, r=13, step=30), gap=18)), a=f"{_a} and {_c}"),
                dict(intro=f"In this problem we find 2 plates that make {_w0}.", steps=[f"Say the whole: {_w0}.", f"Try 2 plates. Count all the dots: {_a} and {_c} make {_w0}.", "Circle the 2 plates."],
                     tools=[PW(_w0, _a, _c), TF(_a, _c)],
                     point=f"★ The 2 plates are the parts. {_a} and {_c} make {_w0}.", ell=f"Frame: “The whole is {_w0}. {_a} and {_c} make {_w0}.”", tier2="Put a counter on each dot.",
                     tell=f"“Count all the dots on the 2 plates. Is it {_w0}?”", watch=f"Circling only 1 plate. Response: “We need 2 plates. Together they make {_w0}.”",
                     stuck="Reteach the prerequisite: count the dots on 2 plates. Touch each dot once and say 1 number."),
                _plates(_w0, _a, _c, list(_ns)), best=b.PWB(_w0, _a), tools=b.PWS(_w0, _a),
                nopencil=dict(mode='point', prompt=f'Point to 2 plates that make {_w0}.', correct_when=f'Points to {_a} and {_c}', tool={'k': 'partmat', 'whole': _w0, 'parts': [_a, _c], 'start': 'whole'}), at=_at)
set_stars(L["youdo"][3], 2)     # "Draw the other part. The whole is 6." (a missing part) follows as ★★
finish(L)                       # flatten the new pictures like the rest
_C = "Reteach the prerequisite: count the dots on 2 plates. Touch each dot once and say 1 number."
_O = "Reteach the prerequisite: count on from a part. Hold up 6 fingers and count on to 10: 7, 8, 9, 10."
_D = "Reteach the prerequisite: read a dot plate to 6. Flash plates 1 to 6 and count to check."
fill_teacher(L, {
    "prereq": [(None, _D), (None, None)],
    "ido": [(None, _C), (None, _O)],
    "wedo": [(None, None), (None, _C), (None, _O), (None, _C), (None, "Reteach the prerequisite: count on from 4 to 7 with fingers: 5, 6, 7.")],
    "youdo": [(None, _C), (None, _C), (None, _C), (None, "Reteach the prerequisite: count on from 4 to 6 with fingers: 5, 6."), (None, _O),
              (None, "Reteach the prerequisite: 2 parts make 8. Put 8 counters on a paper domino, some on each side.")],
    "exit": [("“Say the whole first. Which 2 plates make 8?”", _C)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the ★ "Circle 2 plates that make ..." problems
