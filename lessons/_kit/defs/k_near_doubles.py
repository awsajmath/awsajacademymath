"""Kindergarten · Near doubles.
Sources: WRM Y1 Spring Block 2 (Addition and subtraction within 20) Step 5 teaching slides, worksheet, TA pre-teach,
true or false, answers and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: a near double
is a double and 1 more (3 + 4 is double 3 and 1 more). Mostly within 10; double 8 and 1 less in I Do only.
Pictures are our own: 2 rows of counters lined up from the left with the extra counter ringed, dominoes, hands.
Year build yb33."""
from lessons import _gd
from defs._yb01 import (w4, wcount, wshape, wcmp, wtrack, domino, dbl_frame, hands, vis, big, fr, frs, choices, TF)
from defs._yb33 import nd_rows
from defs._k_w09 import trk


def DS(n="{B}", r="{B}"):
    return fr(f"Double {n} is {r}.")


MORE = fr("1 more is {B}.")
LESS = fr("1 less is {B}.")


def AS(a, b):
    return fr(f"{a} + {b} = {{B}}")


def P(a, b, prompt="Complete the sentences.", pic=None, less=False, **kw):
    """a near-double problem: the picture, then 'Double __ is __. 1 more is __. a + b = __'."""
    lo = max(a, b) if less else min(a, b)
    d = dict(prompt=prompt, svg=pic or nd_rows(a, b), work=AS(lo, lo) + AS(a, b),
             a=f"{lo} + {lo} = {2 * lo}. 1 {'less' if less else 'more'}: {a} + {b} = {a + b}.")
    d.update(kw)
    return d


TFK = lambda n: {"k": "tenframe", "count": n}
CNT = lambda a, b: {"k": "counters", "n": a + b, "rows": max(a, b)}
DOTS = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}


def note(a, b, you=True, less=False, **kw):
    lo = max(a, b) if less else min(a, b)
    word = "less" if less else "more"
    steps = [f"Find the double: double {lo} is {2 * lo}.", f"{a} + {b} is 1 {word}.", f"Count 1 {word}: {a + b}.", f"Write {2 * lo} and {a + b}."]
    if you:
        steps = [f"{i + 1}. {s}" for i, s in enumerate(steps)]
    d = dict(intro=f"In this problem we find {a} + {b}.", steps=steps, tools=[CNT(a, b), TFK(min(a + b, 20))],
             point=(f"{a} and {b} are 1 apart. {lo} + {lo} is a double ({2 * lo}); {a} + {b} has 1 {word} counter, so {a + b}. "
                    f"We use a double we know, so we do not count all."),
             ell=f"Frame: “Double {lo} is {2 * lo}. 1 {word} is {a + b}.” Point to the ringed counter: “1 {word}.”",
             tier2=f"Build {lo} and {lo} with real counters in 2 rows, then {'take away' if less else 'add'} 1. Count on from {2 * lo}.",
             watch=f"Writing {2 * lo} (forgot the 1 {word}). Response: “Look at the ringed counter. Count 1 {word}.”")
    if you:
        d["tell"] = "“Find the double first. Then 1 more.”"
    d.update(kw)
    return d


W4, WARM = w4([
    wcount(8),
    wshape("circle", ("circle", "square", "tri"), "the circle (1st shape)"),
    wtrack("What comes after 89?", [87, 88, 89, None], 90, strand="Count to 100", when="last month"),
    wcmp("bigger", [15, 51], 51),
])

L = dict(
    id="K_Near_doubles", warm_h=30, check_h=48,
    tools=["counters", "tenframe", "dotcards", "numbertrack"],
    grade="Kindergarten",
    title="Near doubles",
    ican="I can use a double to add a near double.",
    ccss="K.OA.A.1, 1.OA.C.6",
    wrm="WRM Year 1 · Spring Block 2 · Step 5",
    warm_domains=["Counting", "Shape", "Count to 100", "Compare"],
    warm4=W4, warm=WARM,
    student_intro="In this lesson we will use a double to add a near double: 3 + 4 is double 3 and 1 more.",
    prereq=[
        dict(q=f'Double 4 is{vis(dbl_frame(4, cell=34))}{big("{B}")}', a="8", slide="Double 4 is ___"),
        dict(q=f'Find 1 more than 6.{vis(trk([6, None], cell=62, h=58, fs=27))}', a="7", slide="1 more than 6 is ___"),
        dict(q=f'Find 1 less than 9.{vis(trk([None, 9], cell=62, h=58, fs=27))}', a="8", slide="1 less than 9 is ___"),
    ],
    intro=dict(
        vocab=[("double", "2 groups the same, added"), ("1 more", "the next number: 1 more than 6 is 7"), ("near double", "a double and 1 more: 3 + 4")],
        svg=nd_rows(3, 4, r=28, gap=70),
        rule="3 + 4 is a near double. Double 3 is 6. 1 more is 7. So 3 + 4 = 7.",
        stem="Double ___ is ___. 1 more is ___.",
    ),
    ido=[
        P(3, 4),
        P(5, 6),
    ],
    wedo=[
        P(2, 3, pic=domino(2, 3)),
        P(4, 5),
        dict(prompt="Tiny says 6 + 7 = 12. Circle True or False.", svg=nd_rows(6, 7), work=TF + AS(6, 7),
             a="False. Double 6 is 12. 1 more is 13. 6 + 7 = 13."),
        dict(prompt="Circle the near double.", svg=None, work=choices(["3 + 3", "3 + 4", "3 + 8"]), a="3 + 4"),
    ],
    youdo=[
        P(1, 2, pic=domino(1, 2), stars=1),
        P(2, 3, pic=hands(2, 3, s=0.8), stars=1),
        P(4, 5, stars=1),
        P(5, 6, stars=2),
        dict(stars=2, prompt="Circle all the near doubles.", work=choices(["2 + 3", "5 + 5", "6 + 7", "1 + 4"]), a="2 + 3 and 6 + 7"),
        P(6, 7, stars=2),
        P(9, 10, stars=3),
        dict(stars=3, prompt="Is it true? 15 is double 7 and 1 more. Circle True or False.", svg=nd_rows(7, 8, r=18, gap=44),
             work=TF + AS(7, 7), a="True. Double 7 is 14. 1 more is 15."),
    ],
    exit=[
        P(7, 8),
        dict(wide=True, prompt="Is it true? 11 is double 5 and 1 more. Circle True or False.", svg=nd_rows(5, 6, r=20, gap=50),
             work=TF + AS(5, 5), a="True. Double 5 is 10. 1 more is 11."),
    ],
)
for k in ("wedo", "youdo"):
    for p in L[k]:
        if p.get("svg") is None:
            p.pop("svg", None)

L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 2 · Step 5 · Near doubles"
from defs._yb33 import gurl
L["guide_url"] = gurl("K", 5, 5)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A near double is a double and 1 more (or 1 less): “3 + 4 is double 3 and 1 more.”</p>
<div class="dnm"><b>Do not miss:</b> the 2 numbers are 1 apart. Find the double you know, then count 1 more. Line the rows up so the extra counter shows.</div>
<h4>Key model</h4><p>2 rows of counters lined up from the left; the extra counter is ringed. Dominoes and fingers too.</p>
<h4>Avoid</h4><p>Counting all from 1. The × sign. Doubling the wrong number (double 4 for 3 + 4 then adding 1).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), count to 100 (last month), compare (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Double 4 is 8.</li><li>1 more than 6 is 7.</li><li>1 less than 9 is 8.</li></ul>
<div class="dnm"><b>Gate:</b> if doubles to 5 are not secure, near doubles cannot work. Run the TA pre-teach: build double 4 = 8, then add 1 more counter: 9.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = 2 groups the same, added</li><li><b>1 more</b> = the next number</li><li><b>near double</b> = a double and 1 more</li></ul>
<h4>Teacher words</h4><ul><li>“Are the rows the same? Which counter is extra?”</li><li>“Double ___ is ___. 1 more is ___.”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Build it, ring the extra one, say it, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: double 3 is 6.</li><li>3 + 4: the rows are 1 apart; ring the extra counter.</li><li>Double 3 is 6, 1 more is 7.</li><li>5 + 6 the same way: 11.</li><li>Say it: “5 + 6 is double 5 and 1 more.”</li></ol>
<h4>Watch for</h4><ul><li><b>Counting all from 1:</b> “Start from the double you know.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A builds a double with counters; B adds 1 more counter and says the near double: “3 + 4 is double 3 and 1 more.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Tiny (6 + 7 = 12):</b> “Look at the ringed counter. Did Tiny count it?”</li><li><b>Choosing 3 + 8:</b> “Are 3 and 8 only 1 apart?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: near doubles to 5 + 6 with counters. Leave 9 + 10 and the true or false (★★★) until doubles are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 + 8: double 7 is 14, 1 more is 15. Shows: uses a double.</li><li>11 is double 5 and 1 more: True. Shows: reasons with a near double.</li></ul>
<h4>Show call</h4><p>Show Tiny's 6 + 7 = 12: “True or false? How do you know?” (False: double 6 is 12, and 7 is 1 more than 6, so 13.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Double ___ is ___.” “1 more is ___.” “___ + ___ is double ___ and 1 more.”</p><h4>Support</h4><p>Counters in 2 colors, ten frames, dominoes, a number track.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is bigger.”",
    tier2="Touch each counter once; trace each shape; count on a hundred square from 87; build 15 and 51 with tens and ones.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: double, 1 more, near double.",
    point="3 + 4 is almost a double: 3 and 3 is 6, and the 4 has 1 more, so 7. We use a double we know instead of counting all.",
    ell="Pre-teach double, 1 more, near double with counters. Point to the ringed counter: “1 more.”",
    student="“Double 3 is 6. 1 more is 7. 3 + 4 = 7.” Choral, partner, on your own.",
    tier2="Build 3 and 3 with real counters, then add 1 counter to the bottom row. Count on from 6.",
    watch="Students who count all from 1. Response: “You know double 3. Start at 6.”")

notes = {
    "prereq": [
        _gd(intro="In this problem we find double 4.", steps=["Count the top row: 4.", "Count the bottom row: 4.", "Count all: 8."], tools=[TFK(8)],
            point="Double 4 is 4 and 4 more: 8.", ell="Frame: “Double 4 is 8.”", tier2="Build it on a real ten frame.",
            watch="Writing 44. Response: “Count all the counters.”", stuck="Gate: if doubles are not secure, run the TA pre-teach first."),
        _gd(intro="In this problem we find 1 more than 6.", steps=["Find 6 on the number track.", "Move 1 step on.", "Say 7."],
            tools=[{"k": "numbertrack", "from": 1, "to": 10, "marks": [6]}], point="1 more is the next number when we count.",
            ell="Frame: “1 more than 6 is 7.”", tier2="6 cubes, add 1 cube, count on.", watch="Writing 5. Response: “More: count on, not back.”"),
        _gd(intro="In this problem we find 1 less than 9.", steps=["Find 9 on the number track.", "Move 1 step back.", "Say 8."],
            tools=[{"k": "numbertrack", "from": 1, "to": 10, "marks": [9]}], point="1 less is the number before.",
            ell="Frame: “1 less than 9 is 8.”", tier2="9 cubes, take 1 away, count.", watch="Writing 10. Response: “Less: count back.”"),
    ],
    "ido": [note(3, 4, you=False, say="“3 and 3 is double 3: 6. Look: 1 more counter. 7.”"),
            note(5, 6, you=False, say="“Double 5 is 10: a full ten frame. 1 more is 11.”")],
    "wedo": [note(2, 3, you=False),
             note(4, 5, you=False),
             _gd(intro="In this problem Tiny says 6 + 7 = 12.", steps=["Double 6 is 12.", "7 is 1 more than 6.", "1 more than 12 is 13.", "Circle False."],
                 tools=[CNT(6, 7)], point="Tiny found the double but forgot the extra counter: 6 + 7 is double 6 and 1 more, 13.",
                 ell="Thumbs down for false. Frame: “Tiny is wrong. 6 + 7 = 13.”", tier2="Build 6 and 7 in 2 rows; touch the extra counter.",
                 watch="Agreeing with Tiny. Response: “Count the ringed counter too.”"),
             _gd(intro="In this problem we find the near double.", steps=["Look at each pair.", "Find 2 numbers 1 apart.", "3 and 4: circle 3 + 4."],
                 tools=[DOTS(3, 4)], point="A near double has 2 numbers that are 1 apart. 3 + 3 is a double; 3 + 8 is not near.",
                 ell="Frame: “3 and 4 are 1 apart.”", tier2="Build each pair with cubes and compare the towers.",
                 watch="Circling 3 + 3. Response: “That is a double. A near double is 1 apart.”")],
    "youdo": [note(1, 2), note(2, 3), note(4, 5), note(5, 6),
              _gd(intro="In this problem we circle all the near doubles.", steps=["1. Look at each pair.", "2. Are they 1 apart?", "3. Circle 2 + 3 and 6 + 7."],
                  tools=[DOTS(2, 3)], tell="“There can be more than 1 answer.”", point="★★ Near doubles are 1 apart: 2 + 3 and 6 + 7. 5 + 5 is a double; 1 + 4 is not near.",
                  ell="Frame: “___ and ___ are 1 apart.”", tier2="Cubes for each pair.", watch="Circling 5 + 5. Response: “Is it 1 apart or the same?”"),
              note(6, 7),
              note(9, 10, reveals="Uses a bigger double. Skip if overloaded."),
              _gd(intro="In this problem we check: is 15 double 7 and 1 more?", steps=["1. Double 7 is 14.", "2. 1 more is 15.", "3. Circle True."],
                  tools=[CNT(7, 8)], tell="“Find double 7 first.”", point="★★★ Double 7 is 14; 1 more is 15, so it is true.",
                  ell="Thumbs up for true. Frame: “Double 7 is 14. 1 more is 15.”", tier2="Count on from 14 on a number track.",
                  watch="Circling False (counts all and loses count). Response: “Start at 14.”", reveals="Reasons with a near double. Skip if overloaded.")],
    "exit": [note(7, 8, you=False, reveals="Uses double 7 and 1 more: 15."),
             _gd(intro="In this problem we check: is 11 double 5 and 1 more?", steps=["Double 5 is 10.", "1 more is 11.", "Circle True."], tools=[CNT(5, 6)],
                 point="Double 5 is 10; 1 more is 11. True.", reveals="Reasons with a near double.", ell="Read the sentence aloud.",
                 tier2="Read aloud; allow counters.", watch="Circling False. Note it for tomorrow.")],
}
for sec, lst in notes.items():
    for p, g in zip(L[sec], lst):
        p["guide"] = g if isinstance(g, str) else _gd(**g)
