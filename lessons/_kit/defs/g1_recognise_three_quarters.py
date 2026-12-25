"""Grade 1 · Recognise three quarters.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 13 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Three quarters is 3 of the 4 equal parts of a whole; which 3 parts does not matter;
the parts must be equal; 3 quarters shaded leaves 1 quarter not shaded. The written fraction is always stacked (3 over
4). CCSS test type added (gaps_by_lesson.md, 1.G.A.3 G Q6): multiple choice with WORD options (one quarter, two
quarters, three quarters, one whole), including a fully shaded whole. Pictures are our own. Year build yb38."""
from defs._yb38 import (N, attach, finish_warm, guide, gd, vis, big, fr, frf, choices, pick, TF, wq, Wm, calc, nc, labeled,
                        mc, W, bar4, rect_parts, circle_parts, square_grid, tri4, cubes_row, dots_row, glass, svg, RED, BLU)

Q4 = [90, 90, 90, 90]
WRITE = frf("{F}")
P = lambda *w: '<p class="frame">' + pick(*w) + '</p>'


def cube3d(s=110):
    """a plain cube drawing (3D shape)."""
    a = s * 0.3
    b = (f'<rect x="4" y="{4+a}" width="{s}" height="{s}" fill="#cfe3f7" stroke="#222" stroke-width="3"/>'
         f'<polygon points="4,{4+a} {4+a},4 {4+a+s},4 {4+s},{4+a}" fill="#e6f0fb" stroke="#222" stroke-width="3"/>'
         f'<polygon points="{4+s},{4+a} {4+a+s},4 {4+a+s},{4+s} {4+s},{4+a+s}" fill="#9ec3e8" stroke="#222" stroke-width="3"/>')
    return nc(svg._svg(8 + s + a, 8 + s + a, b))


WARM4 = [
    calc("14 − 6 =", "8", "Subtract within 20", "fluency"),
    Wm(wq("Find 10 more.", None, "10 more than 34 is {B}."), "44", "10 more than 34 is ___.", "Place value", "last term"),
    Wm(wq("Write the number of faces on a cube.", cube3d(), "{B} faces"), "6 faces", "How many faces does a cube have?", "3D shapes", "last month"),
    Wm("Count in 2s." + fr("2, 4, 6, 8, {B}"), "10", "Count in 2s: 2, 4, 6, 8, ___", "Count in 2s", "last week"),
]

L = dict(
    id="G1_Recognise_three_quarters", warm_h=30, check_h=46,
    tools=["fractionbar", "fractioncircles", "partition"],
    grade="Grade 1",
    title="Recognize three quarters",
    slug="g1-recognise-three-quarters",  # old title "Recognise three quarters" (UK spelling): the slug keeps the live URL
    ican="I can find and shade three quarters: 3 of 4 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 13",
    prereq=[
        dict(q=wq("Circle the shape with 4 equal parts.", labeled([bar4(widths=(1, 1, 1, 1), w=150, h=70), bar4(widths=(1, 2, 1, 3), w=150, h=70)], gap=30))
             + choices(["A", "B"]), a="A", slide="Which shape has 4 equal parts?"),
        dict(q=wq("Circle the shape with 1 quarter shaded.", labeled([circle_parts(Q4, shaded=(0,), r=48), circle_parts([180, 180], shaded=(0,), r=48)], gap=30))
             + choices(["A", "B"]), a="A", slide="Which circle has 1 quarter shaded?"),
        dict(q=wq("Count the shaded quarters.", bar4((0, 1), w=200, h=70), "{B}"), a="2", slide="How many quarters are shaded?"),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal parts"), ("equal parts", "parts that are the same size"), ("three quarters", "3 of 4 equal parts")],
        svg=nc(svg.side_by_side(bar4((0, 1, 2), w=260, h=90), circle_parts(Q4, shaded=(0, 1, 2), r=55), gap=50)),
        rule="The whole has 4 equal parts. 3 parts are shaded. That is three quarters: 3/4.",
        stem="The whole has 4 equal parts. 3 parts are shaded. This is three quarters.",
    ),
    ido=[
        dict(prompt="Complete the sentences.", svg=bar4((0, 1, 2), w=320, h=100),
             work=fr("The whole has {B} equal parts.") + fr("{B} parts are shaded."), a="4 equal parts. 3 parts are shaded: three quarters.",
             notes="Shade 1 part: 1 quarter. 2 parts: 2 quarters. 3 parts: 3 quarters."),
        dict(prompt="Write the fraction that is shaded.", svg=circle_parts(Q4, shaded=(0, 1, 2), r=80), work=WRITE, a="3/4",
             notes="3 shaded parts: the numerator 3. 4 equal parts: the denominator 4."),
        dict(prompt="Does this show three quarters? Circle yes or no.", svg=bar4((0, 1, 2), widths=(1, 1, 2, 1), w=320, h=100),
             work=choices(["yes", "no"]), a="no. The parts are not equal.",
             notes="4 parts, 3 shaded, but the parts are not equal: they are not quarters."),
    ],
    wedo=[
        dict(prompt="Circle the words.", svg=square_grid(2, 2, shaded=(0, 1, 3), s=170), work=P("one quarter", "three quarters"), a="three quarters"),
        dict(prompt="Color three quarters of the bar.", svg=bar4(w=340, h=100, write=True), work="", a="any 3 of the 4 parts colored"),
        dict(prompt="Khawla says: “This is three quarters.” Circle True or False.", svg=bar4((0, 1), w=320, h=100),
             work=TF, a="False. 2 parts are shaded: two quarters."),
        dict(prompt="Complete the sentence.", svg=cubes_row([RED, RED, RED, BLU], s=80), work=fr("{B} of the 4 cubes are red."),
             a="3. Three quarters of the cubes are red."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the shaded quarters.", svg=bar4((1, 2, 3), w=320, h=100), work=fr("{B} quarters"), a="3 quarters"),
        dict(stars=1, prompt="Color three quarters of the square.", svg=W(nc(square_grid(2, 2, s=170))), work="",
             a="any 3 of the 4 parts colored"),
        dict(stars=1, prompt="How much is shaded? Circle it.", svg=bar4((0, 1, 2, 3), w=320, h=100),
             work=mc(["one quarter", "two quarters", "three quarters", "one whole"]), a="d) one whole"),
        dict(stars=2, wide=True, prompt="Circle all the shapes that show three quarters.",
             svg=labeled([circle_parts(Q4, shaded=(1, 2, 3), r=50), bar4((0, 1, 2), widths=(1, 2, 1, 1), w=120, h=100),
                          square_grid(2, 2, shaded=(0, 2, 3), s=100), bar4((0, 1), w=120, h=100)], gap=24),
             work=choices(["A", "B", "C", "D"]), a="A and C (B has unequal parts; D is two quarters)"),
        dict(stars=2, prompt="How much is shaded? Circle it.", svg=tri4((0, 1, 3), s=170),
             work=mc(["one quarter", "two quarters", "three quarters", "one whole"]), a="c) three quarters"),
        dict(stars=2, prompt="Write the fraction that is shaded.", svg=square_grid(1, 4, shaded=(0, 2, 3), s=220),
             work=WRITE, a="3/4"),
        dict(stars=3, prompt="3 quarters are shaded. How much is not shaded? Circle it.", svg=bar4((0, 1, 2), w=320, h=100),
             work=mc(["one quarter", "two quarters", "three quarters"]), a="a) one quarter"),
        dict(stars=3, prompt="Ahmed says: “This shape has three quarters shaded.” Explain why Ahmed is wrong.",
             svg=bar4((0, 1, 2), widths=(1, 3, 1, 1), w=320, h=100), work=fr("The parts are not {B}."), a="equal"),
    ],
    exit=[
        dict(wide=True, prompt="1. Color three quarters of the circle. 2. Write the fraction.", svg=W(circle_parts(Q4, r=80)), work=WRITE,
             a="any 3 parts colored; 3/4"),
        dict(wide=True, prompt="3 parts are shaded. How much is not shaded? Circle it.", svg=circle_parts(Q4, shaded=(0, 1, 2), r=70),
             work=mc(["one quarter", "three quarters", "one whole"]), a="a) one quarter"),
    ],
)
L["student_intro"] = "In this lesson we will find three quarters. Three quarters is 3 of 4 equal parts."
finish_warm(L, WARM4, "Give cubes for box 1, base ten for box 2, a cube to hold for box 3 and pairs of cubes for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 13 · Recognize three-quarters"
L["guide_url"] = "https://drive.google.com/file/d/1YEgaCifadLVul74dO_T8TDFiqgWyp7H-/view"
L["guide"] = guide(
    one="Three quarters is 3 of the 4 equal parts of a whole: “The whole has 4 equal parts. 3 parts are shaded. This is three quarters.”",
    dnm="the 4 parts must be equal, and any 3 of them make three quarters. 3 quarters shaded leaves 1 quarter not shaded.",
    model="A paper strip folded into 4 equal parts: shade 1, 2, then 3 parts, counting “one quarter, two quarters, three quarters”.",
    avoid="Finding three quarters of an amount (next step); “3 out of 4” as a score.",
    strands=["subtract within 20 (fluency)", "place value (last term)", "3D shapes (last month)", "count in 2s (last week)"],
    checks=["4 equal parts.", "1 quarter shaded.", "2 quarters shaded."],
    gate="if “equal parts” is shaky, three quarters falls apart: check “Are the 4 parts the same size?” first.",
    vocab=[("quarter", "1 of 4 equal parts"), ("equal parts", "parts that are the same size"), ("three quarters", "3 of 4 equal parts")],
    words=["“Are the 4 parts equal? How do you know?”", "“How many equal parts? How many are shaded?”",
           "“Three of the four parts are shaded: this is three quarters.”"],
    routine="Fold into 4, check equal, shade 3, say and write three quarters.",
    route=["Recap a bar of 4 equal parts: each is a quarter.", "Shade 1, then 2 parts: one quarter, two quarters.", "Shade a third part: three quarters.",
           "Write it stacked: 3 shaded over 4 equal parts.", "Non-examples: are the parts equal? How many shaded?", "Any 3 parts; 1 quarter is not shaded."],
    ido_watch=["<b>Calls 4 unequal parts quarters:</b> “Are all 4 parts the same size? Then they are not quarters.”",
               "<b>Writes the fraction upside down:</b> “Top: shaded parts (3). Bottom: equal parts (4).”"],
    talk="Partner A shades 3 parts of a strip. Partner B checks equal parts and says the stem. Swap.",
    wedo_watch=["<b>Agrees with Khawla (2 shaded):</b> “Count the shaded parts. 2? Then it is two quarters.”",
                "<b>Thinks only the first 3 parts count:</b> “Any 3 of the 4 parts make three quarters.”"],
    stuck="Circle 3 of 4 cubes to make “3 of 4” concrete, then go back to the shape.",
    indep="Check every student's first ★ problem within 2 minutes. Paper strips and fraction circles on the tables. Read each question aloud.",
    skip="Protect: 4 equal parts, shade 3, name three quarters. Leave “not shaded” and Explain why until naming is secure.",
    exits=["Colors 3 parts and writes 3 over 4.", "One quarter: knows the part not shaded."],
    show="Show Ahmed's shape: 3 of 4 parts shaded, parts not equal. “Do you agree with Ahmed? Why not?”",
    stems="“The whole has 4 equal parts.” “3 parts are shaded.” “This is three quarters.”",
    support="Paper strips, fraction circles, cubes in 2 colors, crayons.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter, equal parts, three quarters.",
                      point="Three quarters is 3 of 4 equal parts: the parts must be the same size, and we count the shaded quarters.",
                      ell="Fold a strip into 4. Point to each part: “a quarter”. Shade 3, counting “one quarter, two quarters, three quarters”. Students echo.",
                      student="“The whole has 4 equal parts. 3 parts are shaded. This is three quarters.”",
                      tier2="Students fold and shade their own strip before they look at any picture.",
                      watch="Students who accept unequal parts. Response: “Are the parts the same size?”")

FB = lambda sh: {"k": "fractionbar", "den": 4, "shaded": sh}
FC = lambda sh: {"k": "fractioncircles", "den": 4, "shaded": sh}
attach(L, {
    "prereq": [
        N("In this problem we find 4 equal parts.", "Equal parts are the same size.", ["Look at A and B.", "Which parts are the same size?", "Circle A."],
          "Frame: “A has 4 equal parts.”", "Fold paper into 4.", "Circling B. Response: “Are the parts the same size?”", tools=[FB(0)]),
        N("In this problem we find 1 quarter shaded.", "1 of 4 equal parts is a quarter.", ["Count the parts.", "4 parts, 1 shaded.", "Circle A."],
          "Frame: “A has 1 quarter shaded.”", "Use fraction circles.", "Circling B (a half). Response: “How many parts?”", tools=[FC(1)]),
        N("In this problem we count quarters.", "2 of 4 equal parts are shaded: 2 quarters.", ["Count shaded parts.", "Write 2."],
          "Frame: “2 quarters are shaded.”", "Shade a strip.", "Writing 4. Response: “Only the shaded parts.”", tools=[FB(2)]),
    ],
    "ido": [
        N("In this problem we build three quarters.", "Count the equal parts (4), then the shaded parts (3).", ["Count the parts: 4.", "Are they equal? Yes.", "Count shaded: 3."],
          "Frame: “The whole has 4 equal parts. 3 parts are shaded.”", "Shade a strip part by part.", "Saying 3 equal parts. Response: “Count every part.”",
          say="“How many equal parts? How many are shaded?”", tools=[FB(3)]),
        N("In this problem we write the fraction.", "The denominator counts the equal parts (4); the numerator counts the shaded parts (3).",
          ["Count the equal parts: 4. Write it under the bar.", "Count the shaded parts: 3. Write it on top."], "Frame: “3 is the numerator. 4 is the denominator.”",
          "Point to top then bottom.", "Writing 4 over 3. Response: “Top: shaded. Bottom: equal parts.”", tools=[FC(3)]),
        N("In this problem the parts are not equal.", "3 of 4 parts are shaded, but unequal parts are not quarters.", ["Count the parts: 4.", "Are they equal? No.", "Circle no."],
          "Frame: “No. The parts are not equal.”", "Cut the bar and compare the parts.", "Circling yes. Response: “Are all 4 parts the same size?”", tools=[FB(3)]),
    ],
    "wedo": [
        N("In this problem 3 of 4 parts are shaded.", "3 equal parts shaded: three quarters.", ["Count the parts: 4.", "Count shaded: 3.", "Circle three quarters."],
          "Partner says the stem.", "Use fraction squares.", "Circling one quarter (counts the white). Response: “Count the shaded parts.”", tools=[FB(3)]),
        N("In this problem we color three quarters.", "Any 3 of the 4 equal parts.", ["Count the parts: 4.", "Color 3.", "Say “three quarters”."],
          "Count aloud: one quarter, two quarters, three quarters.", "Color with the teacher, 1 part at a time.", "Coloring all 4. Response: “Stop at 3.”", tools=[FB(0)]),
        N("In this problem we check Khawla's idea.", "Only 2 of the 4 parts are shaded: two quarters.", ["Count shaded: 2.", "Circle False."],
          "Frame: “False. It is two quarters.”", "Point to each shaded part.", "Circling True. Response: “Count the shaded parts.”", tools=[FB(2)]),
        N("In this problem 3 of 4 cubes are red.", "3 of 4 equal cubes: three quarters are red.", ["Count the cubes: 4.", "Count red: 3.", "Write 3."],
          "Frame: “Three quarters of the cubes are red.”", "Use real cubes.", "Writing 1 (blue). Response: “How many red?”",
          tools=[{"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}]),
    ],
    "youdo": [
        N("In this problem we count quarters.", "3 of 4 equal parts are shaded.", ["Count shaded parts.", "Write 3."], "Frame: “3 quarters are shaded.”",
          "Point to each shaded part.", "Writing 4. Response: “Only the shaded parts.”", tell="“Count only the shaded parts.”", tools=[FB(3)]),
        N("In this problem we color three quarters of a square.", "Any 3 of the 4 equal parts.", ["Count the parts: 4.", "Color 3."],
          "Count aloud as you color.", "Color 1 part at a time.", "Coloring 4. Response: “Stop at 3.”", tell="“Color 3 parts, not 4.”", tools=[FB(0)]),
        N("In this problem all 4 parts are shaded.", "4 of 4 quarters is one whole.", ["Count shaded: 4.", "4 quarters make 1 whole.", "Circle d)."],
          "Frame: “All 4 parts are shaded. It is one whole.”", "Shade a full strip.", "Circling three quarters. Response: “Is any part white?”",
          tell="“Read all 4 answers first.”", tools=[FB(4)]),
        N("In this problem we find every three quarters.", "A: 3 of 4 equal. B: parts not equal. C: 3 of 4 equal. D: 2 of 4.",
          ["Check equal parts.", "Count shaded.", "Circle A and C."], "Frame: “A and C show three quarters.”",
          "Cover each shape in turn.", "Circling B. Response: “Are the parts equal?”", tell="“There can be more than 1 answer.”", tools=[FB(3), FC(3)]),
        N("In this problem a triangle has 4 equal parts.", "3 of the 4 equal parts are shaded: three quarters.", ["Count the parts: 4.", "Count shaded: 3.", "Circle c)."],
          "Frame: “It is three quarters.”", "Trace each part.", "Circling one quarter. Response: “Count the shaded parts.”",
          tell="“Count the parts first.”", tools=[FB(3)]),
        N("In this problem we write the fraction.", "3 shaded of 4 equal parts: 3 over 4.", ["Count parts: 4 (bottom).", "Count shaded: 3 (top)."],
          "Frame: “3 is the numerator. 4 is the denominator.”", "Point top, then bottom.", "Writing 4 over 3. Response: “Top: shaded.”",
          tell="“Shaded on top. All the equal parts below.”", tools=[FB(3)]),
        N("In this problem we find the part not shaded.", "3 quarters shaded, so 1 quarter is not shaded; together they make the whole.",
          ["Count white parts: 1.", "1 of 4 is one quarter.", "Circle a)."], "Frame: “One quarter is not shaded.”",
          "Cover the shaded parts.", "Circling three quarters. Response: “Look at the white part.”", tell="“Look at the white parts.”",
          reveals="3 quarters and 1 quarter make 1 whole. Skip if overloaded.", tools=[FB(3)]),
        N("In this problem Ahmed is wrong.", "Quarters must be equal parts; Ahmed's parts are not equal.", ["Look at the parts.", "Are they the same size? No.", "Write equal."],
          "Frame: “The parts are not equal.”", "Cut out the parts and compare.", "Saying “3 are shaded, so it is right”. Response: “Are they quarters?”",
          tell="“Check the parts are the same size.”", reveals="Explains why. Skip if overloaded.", tools=[FB(3)]),
    ],
    "exit": [
        N("In this problem we color and write three quarters of a circle.", "3 of 4 equal parts; 3 over 4.", ["Color 3.", "Write 3 over 4."], "Read both steps aloud.",
          "Read aloud; no prompting.", "Coloring 4 or writing 4 over 3. Note it.", reveals="Shows and writes three quarters.", tools=[FC(0)]),
        N("In this problem we find what is not shaded.", "1 quarter.", ["Count the white part."], "Read the choices aloud.",
          "Read aloud.", "Circling three quarters. Note it.", reveals="Knows 3 quarters and 1 quarter make a whole.", tools=[FC(3)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S34(shape, k=3, ask="shade"):
    """support card: fold a paper shape into 4 equal parts and shade k, counting in quarters."""
    cnt = ", ".join(["one quarter", "two quarters", "three quarters", "four quarters"][:k]) if k else "no quarters"
    return S([f"Fold a paper {shape} in half, then in half again: 4 equal parts.", "Lay the parts on top of each other: same size.",
              f"Color {k} part{'s' if k != 1 else ''}, counting: {cnt}."],
             [f"Draw the {shape} with 4 equal parts.", f"Shade {k}. Write {k} under the bar and 4 under it: {k} of 4 equal parts."],
             f"“4 equal parts make the whole. {k} of them shaded is {['no quarters', 'one quarter', 'two quarters', 'three quarters', 'one whole'][k]}.”",
             [FB(k), FC(k)])


def S_uneq():
    return S(["Cut a paper strip into the 4 parts in the picture.", "Lay the parts on top of each other: they do not match.", "So they are not quarters."],
             ["Draw a bar in 4 equal parts above the picture.", "Compare the lines: they do not line up."],
             "“Quarters must be equal parts. These parts are not equal.”", [FB(3), FB(0)])


SUPPORT = {
    "prereq": [S(["Fold a paper strip into 4.", "Cut a second strip into 4 different sizes.", "Lay the parts on top of each other: only the folded strip matches."],
                 ["Draw both bars.", "Check each part with a ruler: same length?"], "“Equal parts are the same size.”", [FB(0)]),
               S34("circle", 1), S34("rectangle", 2)],
    "ido": [S34("rectangle"), S34("circle"), S_uneq()],
    "wedo": [S34("square"), S34("rectangle"),
             S(["Fold a strip into 4. Color 2 parts like Khawla.", "Count the colored parts: 2.", "2 quarters, not 3."], ["Draw the bar.", "Write 1, 2 on the shaded parts.", "Write 2 quarters."],
               "“Only 2 of 4 parts are shaded: two quarters.”", [FB(2)]),
             S(["Make a row of 3 red cubes and 1 blue cube.", "Count all: 4. Count red: 3.", "3 of the 4 cubes are red."], ["Draw 4 squares.", "Color 3 red.", "Write 3 of 4."],
               "“The 4 cubes are the whole. 3 of them is three quarters.”", [{"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}, FB(3)])],
    "youdo": [S34("rectangle"), S34("square"), S34("rectangle", 4),
              S(["Make each shape from paper.", "Check: 4 equal parts? 3 colored?", "Keep the ones with both."], ["Write the parts and shaded parts under each shape.", "Check 4 equal parts and 3 shaded."],
                "“Three quarters needs 4 EQUAL parts and 3 shaded.”", [FB(3), FC(3), FB(2)]),
              S34("triangle"), S34("rectangle"),
              S(["Fold a strip into 4. Color 3 parts.", "Count the white part: 1.", "Put a finger on it: one quarter."], ["Draw the bar.", "Shade 3. Write 1 on the white part."],
                "“3 quarters and 1 quarter make 4 quarters: the whole.”", [FB(3), {"k": "partwhole", "whole": 4, "parts": [3, 1]}]),
              S_uneq()],
    "exit": [S34("circle"),
             S(["Fold a paper circle into 4. Color 3.", "Count the white part: 1."], ["Draw the circle. Shade 3.", "Write 1 on the white part."],
               "“3 quarters shaded leaves 1 quarter.”", [FC(3)])],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we subtract 6 from 14.", steps=["Start at 14.", "Take 4 to get to 10.", "Take 2 more: 8.", "Write 8."],
          point="6 is 4 and 2. 14 − 4 = 10, then 10 − 2 = 8: we stop at 10 first.", ell="Frame: “14 take away 6 is ___.”",
          tier2="Show 14 on 2 ten frames and take away 6.", watch="Writing 7. Response: “Count back carefully: 13, 12, 11, 10, 9, 8.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}],
          support=S(["Put 14 counters on 2 ten frames.", "Take away the 4 on the second frame.", "Take 2 more from the full frame: 8."],
                    ["Draw a number line 5 to 15.", "Jump back 4 to 10.", "Jump back 2 to 8."], "“Take away to 10 first, then the rest.”",
                    [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}])),
    _gd_s(intro="In this box we find 10 more than 34.", steps=["34 is 3 tens and 4 ones.", "Add 1 ten: 4 tens.", "Write 44."],
          point="10 more adds 1 ten: the tens digit goes up by 1 and the ones stay the same.", ell="Frame: “10 more than 34 is ___.”",
          tier2="Build 34 with rods and add a rod.", watch="Writing 35. Response: “10 more, not 1 more: add a rod.”",
          tools=[{"k": "bundles", "tens": 4, "ones": 4}, {"k": "hundred", "shade": [34, 44]}],
          support=S(["Build 34: 3 rods and 4 cubes.", "Add 1 rod.", "Count: 10, 20, 30, 40, 41 ... 44."], ["Find 34 on a hundred square.", "Move down 1 row: 44."],
                    "“1 more ten: 3 tens become 4 tens.”", [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "hundred", "shade": [34, 44]}])),
    _gd_s(intro="In this box we count the faces of a cube.", steps=["Hold a cube.", "Touch each face once: top, bottom, 4 sides.", "Write 6."],
          point="A face is a flat surface. A cube has 6 faces, but the picture shows only 3: the others are at the back.", ell="Frame: “A cube has ___ faces.”",
          tier2="Put a sticker on each face as you count.", watch="Writing 3 (only the faces you see). Response: “Turn the cube. What is at the back?”",
          tools=[{"k": "shapes3d", "shape": "cube", "show": ["faces"]}],
          support=S(["Hold a real cube.", "Put a sticker on each face.", "Count the stickers: 6."], ["Draw the net of a cube: 6 squares.", "Number them 1 to 6."],
                    "“Some faces are hidden at the back. A cube has 6 faces.”", [{"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}])),
    _gd_s(intro="In this box we count in 2s.", steps=["Say 2, 4, 6, 8.", "2 more is 10.", "Write 10."],
          point="Counting in 2s adds 2 each time: 8 and 2 more is 10.", ell="Frame: “After 8 comes ___ in 2s.”", tier2="Count pairs of cubes.",
          watch="Writing 9. Response: “We jump 2 each time.”", tools=[{"k": "numberline", "from": 0, "to": 12, "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}],
          support=S(["Make 5 pairs of cubes.", "Count each pair: 2, 4, 6, 8, 10."], ["Draw a number line 0 to 12.", "Draw jumps of 2."],
                    "“Each jump is 2 more.”", [{"k": "counters", "n": 10, "rows": 2}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}],
        [{"k": "bundles", "tens": 4, "ones": 4}, {"k": "hundred", "shade": [34, 44]}, {"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}],
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}],
        [{"k": "numberline", "from": 0, "to": 12, "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}, {"k": "counters", "n": 10, "rows": 2}, {"k": "numbertrack", "from": 0, "to": 12}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 4}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 4}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "partition", "shape": "circle", "parts": 4, "shade": 3}, {"k": "fractioncircles", "den": 4, "shaded": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "base10", "a": 44, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [34, 44]}),
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}, {"k": "shapes3d", "shape": "cube", "show": ["faces"]}),
        ({"k": "counters", "n": 10, "rows": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 0}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "fractionbar", "den": 4, "shaded": 2}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "fractionbar", "den": 4, "shaded": 2}),
        ({"k": "objects", "items": [{"kind": "cube", "n": 3, "color": "red"}, {"kind": "cube", "n": 1, "color": "blue"}]}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "partition", "shape": "rectangle", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 44', tool={'k': 'bundles', 'tens': 4, 'ones': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 faces', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[8, 10, 12], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'jumps': [[6, 8, '+2'], [8, 10, '+2']]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the shape with 4 equal parts.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='point', prompt='Point to the shape with 1 quarter shaded.', at=1, correct_when='Points to A', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The whole has ___ equal parts.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ parts are shaded.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 and 3 (or holds up the cards): 4 equal parts. 3 parts are shaded: three quarters.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this show three quarters?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no. The parts are not equal.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='build', prompt='Use fraction strips to show three quarters of the bar.', correct_when='Builds it: any 3 of the 4 parts colored', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 2 parts are shaded: two quarters.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. Three quarters of the cubes are red.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='build', prompt='Use fraction strips to show three quarters of the square.', correct_when='Builds it: any 3 of the 4 parts colored', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters', '1 whole'], answer='1 whole', correct_when='Points to or taps 1 whole: d) one whole', tool={'k': 'fractionbar', 'den': 4, 'shaded': 4}),
        dict(mode='point', prompt='Point to all the shapes that show three quarters.', correct_when='Points to A and C (B has unequal parts; D is two quarters)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters', '1 whole'], answer='3 quarters', correct_when='Points to or taps 3 quarters: c) three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: a) one quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='say', prompt='Tell me the answer and how you know.', frame='The parts are not ___.', correct_when='Says it (or points while the adult says it): equal', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: any 3 parts colored; three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '3 quarters', '1 whole'], answer='1 quarter', correct_when='Points to or taps 1 quarter: a) one quarter', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
})
