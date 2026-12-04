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
        P(3, 2, pic=hands(3, 2, s=0.8), stars=1),
        P(5, 4, stars=1),
        P(8, 9, stars=2),
        dict(stars=2, prompt="Circle all the near doubles.", work=choices(["2 + 3", "5 + 5", "6 + 7", "1 + 4"]), a="2 + 3 and 6 + 7"),
        P(7, 6, stars=2),
        P(9, 10, stars=3),
        dict(stars=3, prompt="Is it true? 15 is double 7 and 1 more. Circle True or False.", svg=nd_rows(7, 8, r=18, gap=44),
             work=TF + AS(7, 7), a="True. Double 7 is 14. 1 more is 15."),
    ],
    exit=[
        P(7, 8),
        dict(wide=True, prompt="Is it true? 10 is double 4 and 1 more. Circle True or False.", svg=nd_rows(4, 5, r=20, gap=50),
             work=TF + AS(4, 4), a="False. Double 4 is 8. 1 more is 9."),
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
<div class="dnm"><b>Gate:</b> if doubles to 5 are not secure, near doubles cannot work. Run the instructional assistant pre-teach: build double 4 = 8, then add 1 more counter: 9.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>double</b> = 2 groups the same, added</li><li><b>1 more</b> = the next number</li><li><b>near double</b> = a double and 1 more</li></ul>
<h4>Teacher words</h4><ul><li>“Are the rows the same? Which counter is extra?”</li><li>“Double ___ is ___. 1 more is ___.”</li><li>“How do you know?”</li></ul>
<h4>Routine</h4><p>Build it, ring the extra one, say it, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recap: double 3 is 6.</li><li>3 + 4: the rows are 1 apart; ring the extra counter.</li><li>Double 3 is 6, 1 more is 7.</li><li>5 + 6 the same way: 11.</li><li>Say it: “5 + 6 is double 5 and 1 more.”</li></ol>
<h4>Watch for</h4><ul><li><b>Counting all from 1:</b> “Start from the double you know.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A builds a double with counters; B adds 1 more counter and says the near double: “3 + 4 is double 3 and 1 more.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Agreeing with Tiny (6 + 7 = 12):</b> “Look at the ringed counter. Did Tiny count it?”</li><li><b>Choosing 3 + 8:</b> “Are 3 and 8 only 1 apart?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: near doubles to 5 + 4 with counters. Leave 9 + 10 and the true or false (★★★) until doubles are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 + 8: double 7 is 14, 1 more is 15. Shows: uses a double.</li><li>10 is double 4 and 1 more: False (it is 9). Shows: reasons with a near double.</li></ul>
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
            watch="Writing 44. Response: “Count all the counters.”", stuck="Gate: if doubles are not secure, run the instructional assistant pre-teach first."),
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
    "youdo": [note(1, 2), note(3, 2), note(5, 4), note(8, 9),
              _gd(intro="In this problem we circle all the near doubles.", steps=["Look at each pair.", "Are they 1 apart?", "Circle 2 + 3 and 6 + 7."],
                  tools=[DOTS(2, 3)], tell="“There can be more than 1 answer.”", point="★★ Near doubles are 1 apart: 2 + 3 and 6 + 7. 5 + 5 is a double; 1 + 4 is not near.",
                  ell="Frame: “___ and ___ are 1 apart.”", tier2="Cubes for each pair.", watch="Circling 5 + 5. Response: “Is it 1 apart or the same?”"),
              note(7, 6),
              note(9, 10, reveals="Uses a bigger double. Skip if overloaded."),
              _gd(intro="In this problem we check: is 15 double 7 and 1 more?", steps=["Double 7 is 14.", "1 more is 15.", "Circle True."],
                  tools=[CNT(7, 8)], tell="“Find double 7 first.”", point="★★★ Double 7 is 14; 1 more is 15, so it is true.",
                  ell="Thumbs up for true. Frame: “Double 7 is 14. 1 more is 15.”", tier2="Count on from 14 on a number track.",
                  watch="Circling False (counts all and loses count). Response: “Start at 14.”", reveals="Reasons with a near double. Skip if overloaded.")],
    "exit": [note(7, 8, you=False, reveals="Uses double 7 and 1 more: 15."),
             _gd(intro="In this problem we check: is 10 double 4 and 1 more?", steps=["Double 4 is 8.", "1 more is 9, not 10.", "Circle False."], tools=[CNT(4, 5)],
                 point="Double 4 is 8, and 1 more than 8 is 9, so 10 is not double 4 and 1 more: False.", reveals="Reasons with a near double.", ell="Read the sentence aloud.",
                 tier2="Read aloud; allow counters.", watch="Circling True (doubles 5). Note it for tomorrow.")],
}
for sec, lst in notes.items():
    for p, g in zip(L[sec], lst):
        p["guide"] = g if isinstance(g, str) else _gd(**g)

from lessons import _gd
# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    """these notes are plain _gd strings: the card is appended; _ptools adds a Tools row first if the note has none."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            c = dict(c); g = p.get("guide", "")
            pt = c.pop("_ptools", None)
            if pt and not g.startswith('<div class="gtools"'):
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=c)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)



def ND(a, b, say=None):
    lo = min(a, b)
    return S([f"Make 2 cube towers of {lo} (double {lo}).", f"Count both: {2 * lo}.", f"Add 1 cube to one tower: {a} and {b}.", f"Count on 1 from {2 * lo}: {a + b}."],
             [f"Draw 2 rows of {lo} dots, lined up.", f"Add 1 more dot to one row and ring it.", f"Write double {lo} is {2 * lo}, then 1 more is {a + b}."],
             say or f"“{a} + {b} is double {lo} and 1 more, so {a + b}.”", [CNT(a, b), DOTS(a, b) if a + b <= 10 else TFK(a + b)])


add_support(L, {
    "prereq": [
        S(["Put 4 counters on the top row of a ten frame.", "Put 4 on the bottom row.", "Count all: 8."], ["Draw 4 dots and 4 dots under them.", "Count all: 8."],
          "“Double 4 is 4 and 4 again.”", [TFK(8), {"k": "fingers", "n": 8}]),
        S(["Build a tower of 6 cubes.", "Add 1 cube.", "Count: 7."], ["Draw a number track 5 to 8.", "Ring 6, hop 1 step on: 7."], "“1 more is the next number.”",
          [{"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [7]}]),
        S(["Build a tower of 9 cubes.", "Take 1 cube off.", "Count: 8."], ["Draw a number track 7 to 10.", "Ring 9, hop 1 step back: 8."], "“1 less is the number before.”",
          [{"k": "numbertrack", "from": 1, "to": 10, "marker": 9, "hide": [8]}]),
    ],
    "ido": [ND(3, 4), ND(5, 6, "“Double 5 is 10, a full ten frame. 1 more is 11.”")],
    "wedo": [
        ND(2, 3), ND(4, 5),
        S(["Make towers of 6 and 7 cubes side by side.", "Snap 1 cube off the 7: now double 6 is 12.", "Put it back: 13. Tiny forgot it."],
          ["Draw 2 rows: 6 dots and 7 dots.", "Ring the extra dot.", "12 and the ringed dot: 13. Circle False."], "“Tiny found the double but forgot the 1 more.”", [CNT(6, 7)]),
        S(["Build each pair with 2 cube towers: 3 and 3, 3 and 4, 3 and 8.", "Stand the towers side by side.", "Only 3 and 4 differ by 1 cube."],
          ["Draw dot rows for each pair.", "Line them up.", "Ring the pair with 1 extra dot: 3 + 4."], "“A near double has 2 numbers 1 apart.”", [DOTS(3, 4), {"k": "compare", "a": 3, "b": 4}]),
    ],
    "youdo": [
        ND(1, 2), ND(3, 2), ND(5, 4), ND(8, 9),
        S(["Build each pair with 2 cube towers.", "Find the pairs where one tower has just 1 more.", "2 + 3 and 6 + 7."],
          ["Draw dot rows for each pair.", "Ring the pairs with exactly 1 extra dot."], "“5 + 5 is a double. 1 + 4 is not 1 apart.”", [DOTS(2, 3), CNT(6, 7)]),
        ND(7, 6), ND(9, 10, "“Double 9 is 18. 1 more is 19.”"),
        S(["Make 2 towers of 7: 14.", "Add 1 cube: 15.", "So 15 is double 7 and 1 more: True."], ["Draw 7 dots and 7 dots.", "Add 1 ringed dot.", "Count on from 14: 15."],
          "“Double 7 is 14. 1 more is 15.”", [CNT(7, 8), TFK(15)]),
    ],
    "exit": [
        ND(7, 8, "“Double 7 is 14. 1 more is 15.” (Reteach after the exit ticket.)"),
        S(["Make 2 towers of 4: 8.", "Add 1 cube: 9, not 10.", "(Reteach after the exit ticket.)"], ["Draw 4 dots and 4 dots, then 1 ringed dot.", "Count: 9. Circle False."],
          "“Double 4 and 1 more is 9.”", [CNT(4, 5), DOTS(4, 5)]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count.", ["Touch each one once.", "Say one number for each.", "Write 8."], "Each object gets one number. The last number tells how many.",
       "Frame: “There are ___.”", "Cross out each one as you count.", "Counting one twice. Response: “Touch each one once.”", [{"k": "counters", "n": 8, "rows": 4}],
       S(["Put 8 counters in 2 rows of 4.", "Touch and count each."], ["Draw 8 dots.", "Number them 1 to 8."], "“The last number tells how many.”", [{"k": "counters", "n": 8, "rows": 4}])),
    WG("In this box we find the circle.", ["Look at the 3 shapes.", "Find the round one with no corners.", "Circle it."], "A circle is round: no straight sides, no corners.",
       "Frame: “It is a circle.”", "Trace each shape with a finger.", "Circling the square. Response: “Does it have corners?”",
       [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}],
       S(["Hold a circle, square and triangle tile.", "Feel for corners.", "Hold up the one with none."], ["Draw the 3 shapes.", "Dot each corner: no dots is the circle."],
         "“A circle has no corners.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}])),
    WG("In this box we find the number after 89.", ["Read 87, 88, 89.", "Say the next number: 90.", "Write 90."], "After 89 the ones go back to 0 and we get a new ten: 90.",
       "Frame: “After 89 comes ___.”", "Point along the hundred square.", "Writing 810. Response: “8 tens and 9, then 9 tens.”", [{"k": "hundred", "window": [81, 90], "hide": [90]}],
       S(["Show 8 bundles of 10 and 9 straws.", "Add 1 straw: 10 loose make a new bundle.", "9 bundles: 90."], ["Draw the row 81 to 90 of a hundred square.", "Point to 89, then the next box: 90."],
         "“89 and 1 more is 90.”", [{"k": "bundles", "tens": 8, "ones": 9}])),
    WG("In this box we find the bigger number.", ["Read 15 and 51.", "Look at the tens: 1 ten or 5 tens.", "Circle 51."], "The tens digit tells how many tens: 5 tens is more than 1 ten.",
       "Frame: “51 is bigger than 15.”", "Build both with tens and ones.", "Circling 15 (same digits). Response: “How many tens in each?”", [{"k": "compare", "a": 15, "b": 51}],
       S(["Build 15 (1 ten stick, 5 cubes) and 51 (5 ten sticks, 1 cube).", "Compare the ten sticks.", "51 has more tens: bigger."], ["Draw 1 stick and 5 dots; 5 sticks and 1 dot.", "Circle the one with more sticks."],
         "“The same digits, but 51 has 5 tens.”", [{"k": "bundles", "tens": 5, "ones": 1}, {"k": "compare", "a": 15, "b": 51}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Near doubles (5 + 6, 7 + 8) is a Grade 1 strategy within 20 (1.OA.C.6); Kindergarten adds within 10."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# A near double is a double and 1 more: the two rows lined up (counters in rows, the page's picture) first; then the
# two cube towers side by side (the extra cube sticks out: snap it off, double, put it back); then the number line:
# a jump of the double and a hop of +1. Within 10 a two-colour domino; past 10 the double ten frame.
from lessons import set_best, set_support_tools  # noqa: E402
RW = lambda a, b: {"k": "counters", "n": a + b, "rows": max(a, b)}
TW = lambda a, b: {"k": "cube", "towers": [a, b]}
NL = lambda a, b: {"k": "numberline", "from": 0, "to": max(10, a + b + 1), "jumps": [[0, 2 * min(a, b), f"double {min(a, b)}"], [2 * min(a, b), a + b, "+1"]], "marks": [{"at": a + b, "show": "?", "answer": a + b}]}
DOM = lambda a, b: {"k": "dotcards", "n": a + b, "layout": "domino", "parts": [a, b]}
TF = lambda a, b: dict({"k": "tenframe", "count": a, "count2": b}, **({"frames": 2} if a + b > 10 else {}))
V3 = lambda a, b: DOM(a, b) if a + b <= 10 else TF(a, b)
ND = lambda a, b: [RW(a, b), TW(a, b), NL(a, b)]
set_best(L, {
    "warm": [
        [{"k": "counters", "n": 8, "rows": 4}, {"k": "countmat", "n": 8, "kind": "cube", "layout": "array"}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "hundred", "window": [81, 90], "hide": [90]}, {"k": "bundles", "tens": 8, "ones": 9}, {"k": "numbertrack", "from": 85, "to": 92, "hide": [90], "marker": 89}],
        [{"k": "bundles", "tens": 5, "ones": 1}, {"k": "compare", "a": 15, "b": 51}, {"k": "hundred", "shade": [15, 51]}],
    ],
    "prereq": [
        [TF(4, 4), TW(4, 4), {"k": "fingers", "n": 8}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 6, "hide": [7]}, {"k": "cube", "n": 6}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 7, "+1"]]}],
        [{"k": "numbertrack", "from": 1, "to": 10, "marker": 9, "hide": [8]}, {"k": "cube", "n": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 8, "-1"]]}],
    ],
    "ido": [ND(3, 4), [RW(5, 6), TW(5, 6), TF(5, 6)]],
    "wedo": [
        ND(2, 3),
        ND(4, 5),
        [TW(6, 7), RW(6, 7), NL(6, 7)],
        [{"k": "cube", "towers": [3, 4]}, DOM(3, 4), {"k": "compare", "a": 3, "b": 4}],
    ],
    "youdo": [
        [RW(1, 2), TW(1, 2), DOM(1, 2)],
        ND(3, 2),
        ND(5, 4),
        [RW(8, 9), TW(8, 9), TF(8, 9)],
        [TW(2, 3), TW(6, 7), DOM(1, 4)],
        [RW(7, 6), TW(7, 6), NL(7, 6)],
        [RW(9, 10), TW(9, 10), TF(9, 10)],
        [TW(7, 8), TF(7, 8), NL(7, 8)],
    ],
    "exit": [
        [RW(7, 8), TW(7, 8), NL(7, 8)],
        [TW(4, 5), DOM(4, 5), NL(4, 5)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "dotcards", "n": 8, "layout": "line"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["vertices"]}),
        ({"k": "bundles", "tens": 8, "ones": 9}, {"k": "hundred", "window": [81, 90], "hide": [90]}),
        ({"k": "bundles", "tens": 5, "ones": 1}, {"k": "compare", "a": 15, "b": 51}),
    ],
    "prereq": [(TF(4, 4), RW(4, 4)), ({"k": "cube", "n": 6}, {"k": "numbertrack", "from": 5, "to": 8, "marker": 6}),
               ({"k": "cube", "n": 9}, {"k": "numbertrack", "from": 7, "to": 10, "marker": 9})],
    "ido": [(TW(3, 4), RW(3, 4)), (TW(5, 6), RW(5, 6))],
    "wedo": [(TW(2, 3), RW(2, 3)), (TW(4, 5), RW(4, 5)), (TW(6, 7), RW(6, 7)), (TW(3, 4), DOM(3, 4))],
    "youdo": [(TW(1, 2), RW(1, 2)), (TW(3, 2), RW(3, 2)), (TW(5, 4), RW(5, 4)), (TW(8, 9), RW(8, 9)),
              ([TW(2, 3), TW(6, 7)], [DOM(2, 3), RW(6, 7)]), (TW(7, 6), RW(7, 6)), (TW(9, 10), RW(9, 10)), (TW(7, 8), RW(7, 8))],
    "exit": [(TW(7, 8), RW(7, 8)), (TW(4, 5), RW(4, 5))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'counters', 'n': 8, 'rows': 4}),
        dict(mode='point', prompt='Point to the circle.', at=1, correct_when='Points to the circle (1st shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[89, 90, 91], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'hundred', 'window': [81, 90], 'hide': [90]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 51], answer=51, correct_when='Points to or taps 51: 51', tool={'k': 'bundles', 'tens': 5, 'ones': 1}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 4, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 6, 'hide': [7]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numbertrack', 'from': 1, 'to': 10, 'marker': 9, 'hide': [8]}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the number sentence.', frame='3 + 3 = ___.', correct_when='Says it (or points while the adult says it): 3 + 3 = 6. 1 more: 3 + 4 = 7.', tool={'k': 'counters', 'n': 7, 'rows': 4}),
        dict(mode='say', prompt='Say the number sentence.', frame='5 + 5 = ___.', correct_when='Says it (or points while the adult says it): 5 + 5 = 10. 1 more: 5 + 6 = 11.', tool={'k': 'counters', 'n': 11, 'rows': 6}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the number sentence.', frame='2 + 2 = ___.', correct_when='Says it (or points while the adult says it): 2 + 2 = 4. 1 more: 2 + 3 = 5.', tool={'k': 'counters', 'n': 5, 'rows': 3}),
        dict(mode='say', prompt='Say the number sentence.', frame='4 + 4 = ___.', correct_when='Says it (or points while the adult says it): 4 + 4 = 8. 1 more: 4 + 5 = 9.', tool={'k': 'counters', 'n': 9, 'rows': 5}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Double 6 is 12. 1 more is 13. 6 + 7 = 13.', tool={'k': 'cube', 'towers': [6, 7]}),
        dict(mode='point', prompt='Point to the near double.', correct_when='Points to 3 + 4', tool={'k': 'cube', 'towers': [3, 4]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the number sentence.', frame='1 + 1 = ___.', correct_when='Says it (or points while the adult says it): 1 + 1 = 2. 1 more: 1 + 2 = 3.', tool={'k': 'counters', 'n': 3, 'rows': 2}),
        dict(mode='say', prompt='Say the number sentence.', frame='2 + 2 = ___.', correct_when='Says it (or points while the adult says it): 2 + 2 = 4. 1 more: 3 + 2 = 5.', tool={'k': 'counters', 'n': 5, 'rows': 3}),
        dict(mode='say', prompt='Say the number sentence.', frame='4 + 4 = ___.', correct_when='Says it (or points while the adult says it): 4 + 4 = 8. 1 more: 5 + 4 = 9.', tool={'k': 'counters', 'n': 9, 'rows': 5}),
        dict(mode='say', prompt='Say the number sentence.', frame='8 + 8 = ___.', correct_when='Says it (or points while the adult says it): 8 + 8 = 16. 1 more: 8 + 9 = 17.', tool={'k': 'counters', 'n': 17, 'rows': 9}),
        dict(mode='point', prompt='Point to all the near doubles.', correct_when='Points to 2 + 3 and 6 + 7', tool={'k': 'cube', 'towers': [2, 3]}),
        dict(mode='say', prompt='Say the number sentence.', frame='6 + 6 = ___.', correct_when='Says it (or points while the adult says it): 6 + 6 = 12. 1 more: 7 + 6 = 13.', tool={'k': 'counters', 'n': 13, 'rows': 7}),
        dict(mode='say', prompt='Say the number sentence.', frame='9 + 9 = ___.', correct_when='Says it (or points while the adult says it): 9 + 9 = 18. 1 more: 9 + 10 = 19.', tool={'k': 'counters', 'n': 19, 'rows': 10}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. Double 7 is 14. 1 more is 15.', tool={'k': 'cube', 'towers': [7, 8]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the number sentence.', frame='7 + 7 = ___.', correct_when='Says it (or points while the adult says it): 7 + 7 = 14. 1 more: 7 + 8 = 15.', tool={'k': 'counters', 'n': 15, 'rows': 8}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. Double 4 is 8. 1 more is 9.', tool={'k': 'cube', 'towers': [4, 5]}),
    ],
})
