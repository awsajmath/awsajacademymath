"""PK4 · Conceptual subitising to 10 (Spring Block 5, Step 4). The title keeps the site's spelling; the text says "subitize".
Sources: WRM Reception Spring Block 5 (Building 9 and 10) Step 4: the teaching slides (what do you see, how do you see it:
4 and 2 is 6, 4 and 4 is 8, 6 and 3 is 9, 5 and 2 is 7, 9 and 1 is 10; a range of dot plates to 10), the step page
(key questions, sentence stems, adult-led ideas: flash a ten frame then hide it and build it, objects under a blanket
and swat the numeral, two-color dot plates with bingo dabbers) and its Guide D teaching guide. All pictures are redrawn."""
from lessons import _gd
from defs._pk_b5 import (V, finish, dotgroups, tenframe, shapes, lengths, numcards, side, stack, frame, caption, drawspace,
                         RED, BLU, GRN, YEL, PNK, PUR, ORG, INK, _w)
from defs._pk_a import dice

TF = lambda a, b=0: {"k": "tenframe", "count": a + b}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
F = lambda s: frame(s, pad=10)
NUMS = lambda ns: numcards(ns, w=60, h=70, fs=46, gap=22, write=False)

L = dict(
    id="PK_Conceptual_subitising_to_10", warm_h=30, check_h=46,
    tools=["dots", "tenframe", "partwhole", "counters"],
    grade="PK4",
    title="Conceptual subitizing to 10",
    slug="pk-conceptual-subitising-to-10",  # old title "Conceptual subitising to 10" (UK spelling): the slug keeps the live URL
    ican="I can see small groups and say how many in all.",
    ccss="K.CC.B.5, K.OA.A.3",
    wrm="WRM Reception · Spring Block 5 · Step 4",
    student_intro="In this lesson we will see small groups of dots.",
    warm_domains=["Shapes", "Length"],
    warm4=[
        dict(q=f'<p>Circle the shape with <b>3 sides</b>.</p>{V(shapes(["circle", "square", "triangle"], s=62, gap=14))}',
             a="the triangle (right)", slide="Circle the shape with 3 sides.", strand="Shapes", when="last term"),
        dict(q=f'<p>Circle the <b>shorter</b> ribbon.</p>{V(lengths([("ribbon", 300, PUR, 0), ("ribbon", 170, YEL, 0)]))}',
             a="the yellow ribbon (bottom)", slide="Circle the shorter ribbon.", strand="Length", when="last month"),
    ],
    prereq=[
        dict(q=f'<p>How many dots? Circle the number.</p>{V(stack(dice(4, s=90), NUMS([3, 4, 5]), gap=16))}',
             a="4", slide="How many dots? Do not count."),
        dict(q=f'<p>Count the red dots. Circle the number.</p>{V(stack(dotgroups([3, 2], cols=[RED, BLU], r=14, step=30, gap=50), NUMS([2, 3, 5]), gap=16))}',
             a="3", slide="Count the red dots. Circle the number."),
    ],
    intro=dict(
        vocab=[("part", "a small group"), ("whole", "all of them together"), ("in all", "the whole: all counted")],
        svg=dotgroups([4, 2], cols=[RED, BLU], r=22, step=46, gap=90),
        rule="See the small groups first. Then say the whole.",
        stem="I see ___ and ___. There are ___ in all.",
    ),
    ido=[
        dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([4, 2], r=24, step=52, gap=110),
             a="“I see 4 and 2. There are 6 in all.”",
             notes="Show the dots for 3 seconds, then hide them. ASK: 'What did you see?' SAY: 'I saw 4 here and 2 here.' "
                   "Show again and point to each group: '4 and 2. 6 in all.' Count all the dots to check."),
        dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([4, 4], r=24, step=52, gap=110),
             a="“I see 4 and 4. There are 8 in all.”",
             notes="Flash the dots again. SAY: 'I see 4 and 4. I know 4 and 4 is 8.' Children show 4 fingers on each hand. "
                   "All say: 'There are 8 in all.' Count to check."),
    ],
    wedo=[
        dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([6, 3], r=24, step=52, gap=110),
             a="“I see 6 and 3. There are 9 in all.”",
             notes="Flash, then show. ASK: 'How many in this part? In this part?' Children use the stem with a partner: "
                   "'I see 6 and 3. There are 9 in all.' Count to check."),
        dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([5, 2], r=24, step=52, gap=110),
             a="“I see 5 and 2. There are 7 in all.”",
             notes="Flash the dots. Some children may see 5 as a dice pattern. ASK: 'Did anyone see it a different way?' "
                   "Accept '5 and 2' or '4 and 3': the whole is 7 both ways."),
        dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([9, 1], r=22, step=48, gap=110),
             a="“I see 9 and 1. There are 10 in all.”",
             notes="Flash the dots. SAY: 'I see 9 and 1. 9 and 1 more is 10.' Show 10 fingers. All say: 'There are 10 in all.'"),
        dict(prompt="Show it on your ten frame.", svg=tenframe(5, s=80, col=RED, n2=3, col2=YEL),
             a="5 and 3: 8 counters in all",
             notes="Show the ten frame for a few seconds, then hide it. Children build what they saw on their own ten frames. "
                   "ASK: 'What number was it? How do you know?' ('5 on top and 3 more: 8.') Show it again to check."),
    ],
    youdo=[
        dict(stars=1, prompt="Count all the dots. Circle the number.", svg=_w(stack(F(dotgroups([3, 3], r=18, step=38, gap=70)), NUMS([5, 6, 7]), gap=24)),
             a="6 (3 and 3)"),
        dict(stars=1, prompt="Count all the counters. Circle the number.", svg=_w(stack(tenframe(5, s=60, n2=2, col2=BLU), NUMS([6, 7, 8]), gap=24)),
             a="7 (5 and 2)"),
        dict(stars=2, prompt="Circle the 2 plates that show 8.",
             svg=_w(stack(side(dotgroups([4, 4], r=12, step=28, gap=36, plate=True), dotgroups([6, 1], r=12, step=28, gap=36, plate=True), gap=24),
                          dotgroups([5, 3], r=12, step=28, gap=36, plate=True), gap=14)),
             a="4 and 4 (top left) and 5 and 3 (bottom); 6 and 1 is 7"),
        dict(stars=3, prompt="Draw 10 dots in 2 groups. Say your 2 parts.", svg=drawspace(420, 220, "10"),
             a="10 dots in two groups, for example 5 and 5, 6 and 4, or 9 and 1"),
    ],
    exit=[
        dict(prompt="Look at the plate. Say: “I see ___ and ___. There are ___.”",
             svg=dotgroups([6, 2], r=16, step=34, gap=40, plate=True), work="", multistep=False,
             a="“I see 6 and 2. There are 8 in all.”"),
        dict(prompt="Color the ten frame. Show 10 in 2 parts.",
             svg=tenframe(0, s=48), work="", multistep=False,
             a="10 shown in two parts in two colors, for example 9 and 1 or 5 and 5"),
    ],
)
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["sheet_skip"] = ["learn", "ido", "wedo"]
finish(L)

L["guide_src"] = "White Rose Teaching Guide (Guide D) · Reception · Spring · Block 5 · Step 4 · Conceptual subitizing to 10"
L["guide_url"] = "https://drive.google.com/file/d/1A8mQRk1x5twLdF7ScfJljrAtGBRrPwBX/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Children see the small groups (parts) inside a number to 10 and say the whole: “I see ___ and ___. There are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> say each part first, then the whole; count only to check.</div>
<h4>Key model</h4><p>Dot pictures with two clear groups, flashed for a few seconds; a ten frame with two colors.</p>
<h4>Avoid</h4><p>Counting every dot from 1 as the first strategy. The + and = signs.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Two picture boxes, easy then harder. Read each one aloud; children point, then circle. Rotate: shapes, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Say how many dots on a dice face without counting (4).</li><li>How many red dots? (a part)</li></ul>
<div class="dnm"><b>Gate:</b> if a child must count 3 or 4 dots one by one, practice dice and finger patterns to 5 before this lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = a small group</li><li><b>whole</b> = all of them together</li><li><b>in all</b> = the whole: all counted</li></ul>
<h4>Teacher words</h4><ul><li>“What do you see? How do you see it?”</li><li>“What is the whole? What are the parts?”</li></ul>
<h4>Routine</h4><p>Flash, hide, say the parts, say the whole, show again and count to check.</p>
<h4>Resources</h4><p>Dot plates to 10, ten frames and two-color counters, a blanket or bucket to hide objects, numeral cards 1 to 10, paper plates and two colors of bingo dabbers.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>4 and 2: 6 in all.</li><li>4 and 4: 8 in all.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every dot:</b> “Look fast. How many in this part?”</li></ul>""",
    "We Do": """<h4>Whole-class activities</h4><p>6 and 3, 5 and 2, 9 and 1, then flash a ten frame and build it.</p>
<h4>Watch for</h4><ul><li><b>Says only the parts:</b> “And how many in all?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Read each prompt aloud. Dot plates, ten frames and counters on the tables. Check every child's first ★ problem within 2 minutes.</p>
<h4>Skip if overloaded</h4><p>Protect: see two parts and say the whole. Leave finding plates of 8 (★★) and drawing 10 in parts (★★★) until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes, one child at a time)</h4><ul><li>Flash a plate of 6 and 2: “I see 6 and 2. There are 8 in all.”</li><li>“Show 10 a different way and say the parts.” (for example 9 and 1)</li></ul>
<h4>Show call</h4><p>Show 4 and 3 on a plate. “Did anyone see it a different way?” (5 and 2: still 7)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Page 2: You Do from ★, and the exit ticket with the teacher. Learn, I Do and We Do are on the slides only.</p>
<h4>Sentence stems</h4><p>“I see ___ and ___.” “There are ___ in all.” “The whole is ___. ___ is a part and ___ is a part.”</p>
<h4>Resources</h4><p>WRM Reception Spring Block 5 Step 4 slides and adult-led ideas (dot plates, flash and build, swat the numeral, bingo dabber plates), redrawn.</p>""",
}
L["warm_guide"] = _gd(intro="We look back at shapes and at shorter ribbons.", point="Warm-up is review, not new learning.",
                      tier2="Read each box aloud. Count the sides with a finger. Lay two real ribbons on a start line.")
for p, g in zip(L["prereq"], [
    _gd(intro="How many dots? Say it fast.",
        steps=["Look at the dots.", "Say how many without counting: 4.", "Circle 4."],
        tools=[{"k": "dotcards", "n": 4, "layout": "dice", "flash": 2}, TF(4)],
        point="Subitize up to 5: a square of 4 dots is 4 without counting.", say="“How many? Quick! How did you know?”", ell="Frame: “I see 4.”",
        tier2="Show the same pattern on a real dice.", watch="Counting one by one. Response: “Look at the shape: a square is 4.”"),
    _gd(intro="Some dots are red. How many red dots?",
        steps=["Find the red part.", "Say how many: 3.", "Circle 3."],
        tools=[PW(5, 3, 2), {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}],
        point="A part is some of the group. The red dots are one part.", say="“Show me a part. How many in the red part?”", ell="Point and say: “part.”",
        tier2="Sort red and blue counters into two groups.", watch="Counting all the dots. Response: “That is the whole. Only the red part.”",
        stuck="Gate: if a child cannot subitize to 5, practice dice and finger patterns before the lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this lesson we will see small groups of dots.",
                       point="See the parts, then say the whole.",
                       ell="Pre-teach 3 words: part (cup one hand around a group), whole (arms around all of it), in all (bring hands together).",
                       student="“I see ___ and ___. There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Use two colors of counters so the parts stand out.")
for p, g in zip(L["ido"], [
    _gd(intro="What do you see? How do you see it?",
        steps=["Look at each part: 4 and 2.", "Say: “I see 4 and 2.”", "Say the whole: 6.", "Count to check."],
        tools=[PW(6, 4, 2), TF(4, 2)],
        point="See the small groups 4 and 2, then put them together: 6 in all.", say="“What do you see? How do you see it?”", student="“I see 4 and 2. There are 6 in all.”",
        ell="Frame: “I see ___ and ___.”", tier2="Build it with two colors on a ten frame.", watch="Counting from 1. Response: “How many in this part? Quick! You know 4. Then 2 more.”"),
    _gd(intro="What do you see? How do you see it?",
        steps=["Look at each part: 4 and 4.", "Show 4 fingers on each hand.", "Say: “There are 8 in all.”"],
        tools=[PW(8, 4, 4), TF(4, 4)],
        point="4 and 4 is 8. Each part is a square of 4; two squares make 8.", say="“I see 4 and 4. I know 4 and 4 is 8. How do you see it?”", student="“I see 4 and 4. There are 8 in all.”",
        ell="Fingers: 4 and 4.", tier2="Two plates of 4 counters.", watch="Saying 4. Response: “That is one part. Both parts together are the whole?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="What do you see? How do you see it?",
        steps=["See the parts: 6 and 3.", "Say the whole: 9.", "Count to check."],
        tools=[PW(9, 6, 3), TF(6, 3)],
        point="6 and 3 is 9. We see the parts first, then the whole.", say="“How many in this part? In this part? So how many in all?”", student="“I see 6 and 3. There are 9 in all.”",
        ell="Partner talk with the stem.", tier2="Cover one part, then the other.", watch="Saying 6 and 3 only. Response: “Those are the parts. And in all?”"),
    _gd(intro="What do you see? Did anyone see it a different way?",
        steps=["See the parts: 5 and 2.", "Say the whole: 7.", "Listen for other ways: 4 and 3."],
        tools=[PW(7, 5, 2), TF(5, 2)],
        point="One whole can have different parts: 5 and 2, or 4 and 3. Both are 7.", say="“Did anyone see it a different way? Is it still 7? How do you know?”", student="“I see 5 and 2. There are 7 in all.”",
        ell="Frame: “I see ___ and ___.”", tier2="Circle each part with a finger.", watch="Thinking a different way is wrong. Response: “Is the whole still 7? Then both ways are right.”"),
    _gd(intro="What do you see? How do you see it?",
        steps=["See the parts: 9 and 1.", "9 and 1 more is 10.", "Say: “There are 10 in all.”"],
        tools=[PW(10, 9, 1), TF(9, 1)],
        point="9 and 1 is 10: 1 more fills the ten frame.", say="“9 and 1 more is ...? How do you know?”", student="“I see 9 and 1. There are 10 in all.”",
        ell="Show 10 fingers.", tier2="A ten frame: 9 and 1 more fills it.", watch="Saying 9. Response: “Look, there is 1 more. 1 more than 9 is 10.”"),
    _gd(intro="Look at the ten frame. Then build it.",
        steps=["Look for a few seconds.", "Build it on your ten frame.", "Say the parts: 5 and 3.", "Say the whole: 8."],
        tools=[TF(5, 3), {"k": "dotcards", "n": 8, "layout": "frame", "parts": [5, 3], "flash": 3}],
        point="Remember the parts to rebuild the whole: a full row of 5 and 3 more is 8.", say="“What number was it? How do you know?”", student="“5 on top and 3 more: 8.”",
        ell="Frame: “5 and 3 is 8.”", tier2="Show it for longer, or keep it in view.", watch="Building 5 only. Response: “Look again at the bottom row. 5 and how many more?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="Two groups of dots. How many in all?",
        steps=["See the parts: 3 and 3.", "Say the whole: 6.", "Circle 6."],
        tools=[PW(6, 3, 3), TF(3, 3)],
        point="Say the whole from two parts: 3 and 3 is 6.", ell="Frame: “I see 3 and 3. There are 6.”", tier2="Put counters on the dots.",
        tell="“See each part, then the whole.”", watch="Circling 5. Response: “See each part: 3 and 3. Count to check.”"),
    _gd(intro="Red and blue counters. How many in all?",
        steps=["See the parts: 5 red and 2 blue.", "Say the whole: 7.", "Circle 7."],
        tools=[PW(7, 5, 2), TF(5, 2)],
        point="The full top row is 5, so 5 and 2 is 7.", ell="Frame: “5 and 2 is 7.”", tier2="Count on from 5: 6, 7.",
        tell="“The top row is 5.”", watch="Circling 2. Response: “That is a part. The top row is 5. How many in all?”"),
    _gd(intro="Which 2 plates show 8?",
        steps=["Say the parts on each plate.", "Say each whole.", "Circle the plates that make 8."],
        tools=[PW(8, 4, 4), PW(8, 5, 3)],
        point="★★ Different parts can make the same whole: 4 and 4, and 5 and 3, both make 8.", ell="Frame: “4 and 4 is 8. 5 and 3 is 8.”", tier2="Build each plate with counters.",
        tell="“Two plates show 8.”", watch="Circling 6 and 1. Response: “6 and 1: count to check. Is it 8? 7.”"),
    _gd(intro="Draw 10 dots in 2 groups.",
        steps=["Draw one group.", "Draw the other group.", "Count all: 10.", "Say: “I see ___ and ___.”"],
        tools=[PW(10, 5, 5), TF(10)],
        point="★★★ Make 10 from two parts: any 2 groups that are 10 in all.", ell="Frame: “I see ___ and ___. There are 10 in all.”", tier2="Use 10 counters in two colors first.",
        tell="“Leave a gap between your 2 groups.”", watch="Drawing 10 in one group. Response: “That is the whole. Make 2 groups for 2 parts.”",
        reveals="Can partition 10 into two parts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="Say the parts and the whole.",
        steps=["See the parts: 6 and 2.", "Say: “I see 6 and 2.”", "Say: “There are 8 in all.”"],
        tools=[PW(8, 6, 2), TF(8)],
        point="See parts to name the whole without counting every dot.", reveals="Names the parts and the whole without counting all. Note who counts each dot.",
        ell="Frame: “I see ___ and ___. There are ___ in all.”", tier2="Allow counters in two colors.",
        watch="Counting every dot. Note it; do not correct during the exit ticket."),
    _gd(intro="Show 10 in 2 parts.",
        steps=["Color some boxes in one color.", "Color the rest in another color.", "Say the parts: “I see ___ and ___.”"],
        tools=[PW(10, 9, 1), TF(10)],
        point="10 can be made from two parts in different ways: still 10.", reveals="Can show 10 in two parts. Note who colors fewer or more than 10.",
        ell="Frame: “I see ___ and ___. There are 10.”", tier2="Allow counters in two colors.",
        watch="Coloring all 10 in one color. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- 4-box warm-up, 2x2, easy to hard (Tim, 24 Nov: PK uses 4 boxes like other grades) ----------
from defs import _pk_w4 as w
_E = L["warm4"]
w.w4(L, [w.nextnum([7, 8, 9]), _E[0], w.night(when="last term"), _E[1]])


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


def _see(a, b, frame=False):
    w = a + b
    if frame:
        c = [f"Put {a} red counters in a ten frame, then {b} yellow.", "Cover it. Lift your hand for 3 seconds. Say what you saw.", f"Count all to check: {w}."]
    else:
        c = [f"Make 2 groups with counters: {a} red and {b} yellow, a gap between.", "Cover them. Lift your hand for 3 seconds. Say what you saw.", f"Push the groups together. Count to check: {w}."]
    return _S(c, [f"Draw a loop around the {a}. Draw a loop around the {b}.", f"Color {a} boxes and then {b} boxes on a ten frame: {w}."],
              f"“I see {a} and {b}. There are {w} in all.” We see small groups we know, so we do not count in ones.",
              [{"k": "dotcards", "n": w, "layout": "frame", "parts": [a, b], "flash": 3}, PW(w, a, b)])


_add26(L, {
    "prereq": [
        _S(["Make 4 with counters, like the dice: a square.", "Cover it. Lift your hand for a second. Say how many."], ["Look at the dice: 2 on top, 2 below.", "A square is 4. Circle 4."],
           "“2 and 2 make a square: 4. We see it without counting.”", [{"k": "dotcards", "n": 4, "layout": "dice", "flash": 2}, {"k": "dice", "n": 1, "value": 4}]),
        _S(["Make 3 red counters and 2 blue counters.", "Point to the red ones only. Count: 3."], ["Draw a loop around the red dots.", "Count only inside the loop: 3."],
           "“3 red dots. The blue dots are another group.”", [{"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}, PW(5, 3, 2)]),
    ],
    "ido": [_see(4, 2), _see(4, 4)],
    "wedo": [_see(6, 3), _see(5, 2), _see(9, 1), _see(5, 3, frame=True)],
    "youdo": [_see(3, 3), _see(5, 2, frame=True),
              _S(["Make the 3 plates with counters: 4 and 4, 6 and 1, 5 and 3.", "Count each plate to check: 8, 7, 8."],
                 ["Say each plate: 4 and 4 is 8. 6 and 1 is 7. 5 and 3 is 8.", "Circle the 2 plates that make 8."],
                 "“4 and 4 make 8. 5 and 3 make 8. 6 and 1 make 7, not 8.”",
                 [PW(8, 4, 4), PW(8, 5, 3), {"k": "dotcards", "n": 7, "layout": "frame", "parts": [6, 1]}]),
              _S(["Take 10 counters.", "Put them in 2 groups, for example 5 and 5 or 6 and 4.", "Count all to check: 10."],
                 ["Draw a ten frame. Color 5 boxes red and 5 blue.", "Say your 2 parts."],
                 "“I see 5 and 5. There are 10 in all.” Other parts make 10 too.",
                 [PW(10, 5, 5), {"k": "dotcards", "n": 10, "layout": "frame", "parts": [6, 4]}, TF(10)])],
    "exit": [_S(["Make 6 and 2 with counters on a plate.", "Say: “I see 6 and 2. There are 8.”"],
                ["Draw a loop around 6 and around 2."],
                "“I see 6 and 2. There are 8 in all.”",
                [{"k": "dotcards", "n": 8, "layout": "frame", "parts": [6, 2], "flash": 3}, PW(8, 6, 2)]),
             _S(["Take 10 counters. Put them in 2 groups on the ten frame."],
                ["Color 10 boxes in 2 colors."],
                "“I see 9 and 1. There are 10.”",
                [TF(10), PW(10, 9, 1)])],
})

L["warm4_guides"] = [
    _gd26(intro="In this box we find the next number.", steps=["Point to 7, 8, 9.", "Say the next number.", "Write 10."],
          point="Each number is 1 more than the one before. After 9 comes 10.", ell="Frame: “After 9 comes 10.”", tier2="Step along a floor number track: 7, 8, 9, 10.",
          watch="Saying 9 again. Response: “9 is here. What comes just after 9?”", tools=[{"k": "numbertrack", "from": 1, "to": 10, "hide": [10], "marker": 9}],
          support=_S(["Put 9 counters in a ten frame.", "Add 1 more: the frame is full. Count: 10."], ["Point along the number track: 7, 8, 9.", "The next box is 10."],
                     "“After 9 comes 10. It is 1 more.”", [{"k": "numbertrack", "from": 1, "to": 10, "hide": [10], "marker": 9}, {"k": "tenframe", "count": 10}])),
    _gd26(intro="In this box we find the shape with 3 sides.", steps=["Look at each shape.", "Count the sides.", "Circle the shape with 3 sides."],
          point="A triangle has 3 straight sides. A square has 4. A circle has no straight sides.", ell="Frame: “It has 3 sides. It is a triangle.”", tier2="Trace each side with a finger.",
          watch="Circling the square. Response: “Count the sides: 4. We want 3.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}],
          support=_S(["Hold a real circle, square and triangle.", "Run a finger along each side and count."], ["Number the sides in the picture.", "3 sides: the triangle."],
                     "“3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd26(intro="In this box we find the night picture.", steps=["Look at the 2 pictures.", "Find the moon.", "Circle the night picture."],
          point="At night we see the moon and it is dark. In the day we see the sun.", ell="Frame: “This is night. I see the moon.”", tier2="Show a sun card and a moon card.",
          watch="Circling the sun. Response: “What do we see at night?”", tools=[{"k": "clock", "time": "8:00", "digital": False}],
          support=_S(["Hold up a sun card and a moon card.", "Say “day” for the sun and “night” for the moon."], ["Point to the dark sky.", "Circle the picture with the moon."],
                     "“Moon is night. Sun is day.”", [{"k": "clock", "time": "8:00", "digital": False}])),
    _gd26(intro="In this box we find the shorter ribbon.", steps=["Look at the 2 ribbons.", "Line up the ends.", "Circle the shorter one."],
          point="Line up the ends at the start. The one that stops first is shorter.", ell="Frame: “The yellow ribbon is shorter.”", tier2="Put 2 real ribbons side by side.",
          watch="Circling the longer ribbon. Response: “Which one stops first?”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "purple ribbon", "len": 9, "color": "purple"}, {"name": "yellow ribbon", "len": 5, "color": "yellow"}]}],
          support=_S(["Lay 2 real ribbons side by side.", "Line up the ends.", "The one that stops first is shorter."], ["Draw a line where each ribbon ends.", "Circle the shorter one: yellow."],
                     "“Line up the ends. The yellow ribbon is shorter.”", [{"k": "unitmeasure", "mode": "length", "items": [{"name": "purple ribbon", "len": 9, "color": "purple"}, {"name": "yellow ribbon", "len": 5, "color": "yellow"}]}])),
]


# ---------- best tools (handoff/team/BESTTOOLS.md, Tim 27 Nov): each problem's 2-3 best tools, ranked, pre-loaded with its
# values (rank 1 = the lesson's own model, then the bridge, then another view), and the support card's concrete / visual tools
from lessons import set_best, set_support_tools  # noqa: E402
from defs import _bpka as b  # noqa: E402
_SB = lambda w, a, s=3: [b.FD(w, "random", s, parts=[a, w - a]), b.DC(w, "frame", parts=[a, w - a], flash=s), b.TF(a, w - a)]
_SS = lambda w, a, s=3: (b.DC(w, "frame", parts=[a, w - a], flash=s), b.PW(w, [a, w - a]))
set_best(L, {
    "warm": [
        [b.NT(1, 10, marker=9, hide=[10]), b.TF(9), b.FG(9)],
        [b.S2("circle", "square", "triangle", show=["sides"], hide=True), b.GB([[[0, 0], [4, 0], [2, 3]]], show=["sides"]), b.PB(["triangle"])],
        [b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00", "digital": False}],
        [b.UM(("purple ribbon", 9, "purple"), ("yellow ribbon", 5, "yellow")), b.ML(9, 5, mode="lengths"), b.CT(9, 5)],
    ],
    "prereq": [
        [b.FD(4, "dice", 2), b.DC(4, "dice", flash=2), b.DI(4)],
        [b.DC(5, "line", parts=[3, 2]), b.PW(5, [3, 2]), b.CN(5)],
    ],
    "ido": [_SB(6, 4), _SB(8, 4)],
    "wedo": [_SB(9, 6), _SB(7, 5), _SB(10, 9), [b.TF(5, 3), b.FD(8, "tenframe", 3, parts=[5, 3]), b.DC(8, "frame", parts=[5, 3], flash=3)]],
    "youdo": [_SB(6, 3), [b.TF(5, 2), b.FD(7, "tenframe", 3, parts=[5, 2]), b.PW(7, [5, 2])],
              [b.DC(8, "frame", parts=[4, 4]), b.DC(8, "frame", parts=[5, 3]), b.PW(7, [6, 1])],
              [b.TF(5, 5), b.PW(10, [5, 5]), b.MAT(10, [6, 4])]],
    "exit": [[b.FD(8, "random", 3, parts=[6, 2]), b.DC(8, "frame", parts=[6, 2], flash=3), b.PW(8, [6, 2])],
             [b.TF(6, 4), b.PW(10, [6, 4]), b.MAT(10, [6, 4])]],
})
set_support_tools(L, {
    "warm": [(b.TF(9), b.NT(1, 10, marker=9, hide=[10])), (b.PB(["square", "triangle"]), b.S2("circle", "square", "triangle", show=["sides"])),
             (b.SEQ("day and night", 2, ask="night"), {"k": "clock", "time": "8:00", "digital": False}), (b.UM(("purple ribbon", 9, "purple"), ("yellow ribbon", 5, "yellow")), b.ML(9, 5, mode="lengths"))],
    "prereq": [(b.DC(4, "dice", flash=2), b.DI(4)), (b.CN(5), b.PW(5, [3, 2]))],
    "ido": [_SS(6, 4), _SS(8, 4)],
    "wedo": [_SS(9, 6), _SS(7, 5), _SS(10, 9), (b.TF(5, 3), b.PW(8, [5, 3]))],
    "youdo": [_SS(6, 3), (b.TF(5, 2), b.PW(7, [5, 2])), ([b.DC(8, "frame", parts=[4, 4]), b.DC(8, "frame", parts=[5, 3])], [b.PW(8, [4, 4]), b.PW(8, [5, 3])]), (b.TF(5, 5), b.DC(10, "frame", parts=[6, 4]))],
    "exit": [(b.DC(8, "frame", parts=[6, 2], flash=3), b.PW(8, [6, 2])), (b.TF(5, 5), [b.PW(10, [9, 1]), b.TF(9, 1)])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[9, 10, 11], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9, 'hide': [10]}),
        dict(mode='point', prompt='Point to the shape with 3 sides.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the triangle (right)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the night picture.', choices=['left', 'right'], answer='right', at='right', correct_when='Points to the picture on the right (the moon)', tool={'k': 'clock', 'time': '8:00', 'digital': False}),
        dict(mode='point', prompt='Point to the shorter ribbon.', choices=['top', 'bottom'], answer='bottom', at='bottom', correct_when='Points to the yellow ribbon (bottom)', tool={'k': 'unitmeasure', 'items': [{'name': 'purple ribbon', 'len': 9, 'color': 'purple'}, {'name': 'yellow ribbon', 'len': 5, 'color': 'yellow'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots on your fingers.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'dotcards', 'n': 4, 'layout': 'dice', 'flash': 2}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'dotcards', 'n': 5, 'layout': 'line', 'parts': [3, 2]}),
    ],
    "ido": [
        dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 4 and 2. There are ___ in all.', correct_when='Says it (or points while the adult says it): “I see 4 and 2. There are 6 in all.”', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [4, 2], 'flash': 3}),
        dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 4 and 4. There are ___ in all.', correct_when='Says it (or points while the adult says it): “I see 4 and 4. There are 8 in all.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [4, 4], 'flash': 3}),
    ],
    "wedo": [
        dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 6 and 3. There are ___ in all.', correct_when='Says it (or points while the adult says it): “I see 6 and 3. There are 9 in all.”', tool={'k': 'dotcards', 'n': 9, 'layout': 'frame', 'parts': [6, 3], 'flash': 3}),
        dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 5 and 2. There are ___ in all.', correct_when='Says it (or points while the adult says it): “I see 5 and 2. There are 7 in all.”', tool={'k': 'dotcards', 'n': 7, 'layout': 'frame', 'parts': [5, 2], 'flash': 3}),
        dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 9 and 1. There are ___ in all.', correct_when='Says it (or points while the adult says it): “I see 9 and 1. There are 10 in all.”', tool={'k': 'dotcards', 'n': 10, 'layout': 'frame', 'parts': [9, 1], 'flash': 3}),
        dict(mode='build', prompt='Show it on your ten frame.', correct_when='Builds it: 5 and 3: 8 counters in all', tool={'k': 'tenframe', 'count': 5, 'count2': 3}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[5, 6, 7], answer=6, correct_when='Points to or taps 6: 6 (3 and 3)', tool={'k': 'dotcards', 'n': 6, 'layout': 'frame', 'parts': [3, 3], 'flash': 3}),
        dict(mode='tap', card='number', prompt='Point to the number that shows how many counters.', choices=[6, 7, 8], answer=7, correct_when='Points to or taps 7: 7 (5 and 2)', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='point', prompt='Point to the 2 plates that show 8.', choices=[1, 2, 3], answer=1, answers=[1, 3], at=[1, 3], correct_when='Points to 4 and 4 (top left) and 5 and 3 (bottom); 6 and 1 is 7', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [4, 4]}),
        dict(mode='say', prompt='Tell me your 2 parts.', frame='It is ___.', correct_when='Says it (or points while the adult says it): 10 dots in two groups, for example 5 and 5, 6 and 4, or 9 and 1', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='I see ___ and ___. There are ___.', correct_when='Says it (or points while the adult says it): “I see 6 and 2. There are 8 in all.”', tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [6, 2], 'flash': 3}),
        dict(mode='build', prompt='Use counters on the ten frame to show 10 in 2 parts.', correct_when='Builds it: 10 counters in two colors, for example 9 and 1 or 5 and 5', tool={'k': 'tenframe', 'count': 5, 'count2': 5}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_fr = lambda t: f'<p class="frame">{t}</p>'
# decision 7: a partly worked We Do 1 (the I Do 1 type): the small groups are found and said (5 and 3); students say how many in all
add_problem(L, "wedo", dict(prompt="Find the small groups. Explain what you see.", svg=dotgroups([5, 3], r=24, step=52, gap=110),
                            work=_fr("I see 5 and 3.") + _fr("There are ___ in all."), a="“I see 5 and 3. There are 8 in all.”",
                            notes="Partly worked: the 2 small groups are already found and said: 5 and 3. Students put them together and say the whole: 8."),
            dict(intro="In this problem we finish the last step.", point="5 and 3 is 8. The parts are said. Put them together: 8 in all.",
                 steps=["Read the first line: I see 5 and 3.", "Hold up 5 fingers, then 3 more: 8.", "Say: “There are 8 in all.”"],
                 say="“We see 5 and 3. How many in all? How do you know?”", student="“I see 5 and 3. There are 8 in all.”",
                 ell="Frame: “There are ___ in all.”", tier2="Make 5 and 3 with counters in 2 colors. Push them together and count.",
                 watch="Saying 5 or 3. Response: “That is a part. Put both parts together: how many in all?”",
                 stuck="Reteach the prerequisite: 5 and some more. Show 5 on a ten frame, add 3 counters and count on: 6, 7, 8.", tools=[PW(8, 5, 3), TF(5, 3)]),
            _see(5, 3), best=_SB(8, 5), tools=_SS(8, 5),
            nopencil=dict(mode='say', prompt='Point to the small groups and tell me what you see.', frame='I see 5 and 3. There are ___ in all.',
                          correct_when='Says it (or points while the adult says it): “I see 5 and 3. There are 8 in all.”',
                          tool={'k': 'dotcards', 'n': 8, 'layout': 'frame', 'parts': [5, 3], 'flash': 3}), at=0)
# decision 7: 3 ★ problems of one type in a row (count all, circle the number): 3 and 3, 5 and 2, and a new 4 and 5
add_problem(L, "youdo", dict(stars=1, prompt="Count all the dots. Circle the number.", svg=_w(stack(F(dotgroups([4, 5], r=18, step=38, gap=70)), NUMS([8, 9, 10]), gap=24)),
                             a="9 (4 and 5)"),
            dict(intro="Two groups of dots. How many in all?", steps=["See the parts: 4 and 5.", "Put them together: 9.", "Circle 9."],
                 tools=[PW(9, 4, 5), TF(4, 5)], point="★ See the small groups 4 and 5, then put them together: 9 in all.", ell="Frame: “I see 4 and 5. There are 9 in all.”",
                 tier2="Copy the dots with counters.", tell="“Find the small groups first.”", watch="Circling 8. Response: “Count all the dots to check: 9.”",
                 stuck="Reteach the prerequisite: see 4 and 5 without counting. Flash a dice of 4 and a dice of 5. Say each one."),
            _see(4, 5), best=_SB(9, 4), tools=_SS(9, 4),
            nopencil=dict(mode='tap', card='number', prompt='Point to the number that shows how many dots.', choices=[8, 9, 10], answer=9,
                          correct_when='Points to or taps 9: 9 (4 and 5)', tool={'k': 'dotcards', 'n': 9, 'layout': 'frame', 'parts': [4, 5], 'flash': 3}), at=2)
finish(L)                       # flatten the new pictures like the rest
_S5 = "Reteach the prerequisite: see small groups to 5 without counting. Flash dice faces 1 to 5. Say each one."
_P2 = "Reteach the prerequisite: put 2 groups together. Make 4 and 2 with counters. Push them together and count: 6."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: see 1 to 5 on a dice. Flash dice faces and say each one."), (None, None)],
    "ido": [(None, _S5), (None, "Reteach the prerequisite: 4 and 4 make 8. Show 4 fingers on each hand.")],
    "wedo": [(None, None), (None, _P2), (None, _S5), (None, "Reteach the prerequisite: 9 and 1 more is 10. Fill a ten frame with 9 counters, add 1."),
             (None, "Reteach the prerequisite: a full row of a ten frame is 5. Fill the top row and count: 5.")],
    "youdo": [(None, _P2), (None, "Reteach the prerequisite: a full row of a ten frame is 5. Fill the top row and count: 5."), (None, _S5),
              (None, _P2), (None, "Reteach the prerequisite: 10 in 2 parts. Fill a ten frame with 2 colors: 5 and 5.")],
    "exit": [("“What do you see? Say the 2 groups, then how many in all.”", _S5),
             (None, "Reteach the prerequisite: 10 in 2 parts. Fill a ten frame with 2 colors: 5 and 5.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count all ... Circle the number." problems
