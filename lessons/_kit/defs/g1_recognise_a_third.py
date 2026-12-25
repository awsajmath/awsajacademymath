"""Grade 1 · Recognise a third.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). A third is 1 of 3 equal parts of a whole, written 1 over 3; the 3 parts
must be equal; thirds, quarters and halves are told apart by counting the equal parts; 1 third is less than 1 half
(more equal parts, smaller parts). Finding a third of an amount is the next step (not here). Support-block lesson: the
site lists no CCSS code (thirds of shapes are 2.G.A.3). Test formats practised: Yes / No, word multiple choice (one
third, one half, one quarter), "halves, thirds or fourths?", circle all, Explain why. Pictures are our own: bars,
squares, circles and triangles in 3 equal (and not equal) parts. Year build yb57."""
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, wq, Wm, calc, labeled, rect_parts,
                        square_grid, bar_parts, pie, blank, mc, pick, poly_parts, SF, HALF, QUARTER)
from defs._yb57 import piece_and_space

THIRD = SF(1, 3)
FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
SH = lambda *s: {"k": "shapes2d", "shapes": list(s)}
SQ3 = lambda shaded=(), s=150: rect_parts([1, 1, 1], shaded=shaded, w=s, h=s)

WARM4 = [
    calc("9 + 6 =", "15", "Addition", "fluency"),
    Wm(big("4 tens and 7 ones = {B}"), "47", "4 tens and 7 ones = ___", "Place value", "last term"),
    Wm("Count in 10s." + fr("20, 30, {B}"), "40", "Count in 10s: 20, 30, ___", "Count in 10s", "last month"),
    calc("70 − 30 =", "40", "Subtract tens", "last week"),
]

L = dict(
    id="G1_Recognise_a_third", warm_h=30, check_h=46,
    tools=["fractionbar", "shapes2d", "equalgroups", "counters"],
    grade="Grade 1",
    title="Recognize a third",
    slug="g1-recognise-a-third",  # old title "Recognise a third" (UK spelling): the slug keeps the live URL
    ican="I can find 1 third of a shape. It is 1 of 3 equal parts.",
    ccss="",
    wrm="WRM Year 2 · Summer Block 1 · Step 7",
    prereq=[
        dict(q=wq("Are the parts equal? Circle.", rect_parts([1, 3, 2], w=230, h=80)) + yes_no(), a="no", slide="Are the parts equal?"),
        dict(q=wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=56)) + yes_no(), a="yes", slide="Is 1 half shaded?"),
        dict(q=wq("Count the equal parts.", bar_parts(3, 0, w=230, h=80)) + big("{B}"), a="3", slide="How many equal parts?"),
    ],
    intro=dict(
        vocab=[("third", "1 of 3 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "the shape before it is split")],
        svg=bar_parts(3, 1, w=330, h=110),
        rule="Split the whole into 3 equal parts. 1 part is a third. We write 1 over 3: the 3 is the equal parts, the 1 is one part.",
        stem="The whole is split into 3 equal parts. Each part is 1 third.",
    ),
    ido=[
        dict(prompt="Write the fraction that is shaded.", svg=pie(3, 1, r=100), work=fr("1/{S}"),
             a="3 equal parts. 1 third.",
             notes="SAY: “The whole is split into 3 equal parts. 1 part is shaded. Each part is 1 third.” Write 1 on top, 3 on the bottom."),
        dict(prompt="Does this show a third? Circle.", svg=rect_parts([1, 2, 1], shaded=(0,), w=330, h=100), work=yes_no(),
             a="No. There are 3 parts, but they are not equal.",
             notes="ASK: “How many parts?” (3.) “Are they the same size?” (No.) “A third needs 3 EQUAL parts.”"),
    ],
    wedo=[
        dict(prompt="Color 1 third of the square.", svg=SQ3(s=170), a="Color any 1 of the 3 parts.",
             notes="ASK: “How many equal parts?” (3.) “How many do we color for 1 third?” (1.) Any part is fine."),
        dict(prompt="Does this show a third? Circle.", svg=square_grid(2, 2, (0,), s=150), work=yes_no(), a="No. There are 4 equal parts. It is 1 quarter.",
             notes="Count the parts together: 4. “A third is 1 of 3 equal parts. This is 1 of 4: a quarter.”"),
        dict(prompt="Is the shape split into halves, thirds or quarters? Circle.", svg=poly_parts(3, (), r=120),
             work=f'<p class="frame">{pick("halves", "thirds", "quarters")}</p>', a="thirds (3 equal parts)",
             notes="Assessment format. Count the equal parts: 3, so the parts are thirds. 2 parts: halves. 4 parts: quarters."),
        dict(prompt="How much is shaded? Circle.", svg=bar_parts(3, 1, w=330, h=100), work=mc("one half", "one third", "one quarter"),
             a="B. one third", notes="Assessment format: read all 3 choices aloud. Count the equal parts (3) and the shaded parts (1): one third."),
    ],
    youdo=[
        dict(stars=1, prompt="Color 1 third of the circle.", svg=pie(3, 0, r=80, write=True), a="Color any 1 of the 3 parts."),
        dict(stars=1, prompt="Is 1 third shaded? Circle.", svg=rect_parts([1, 1, 1], shaded=(2,), w=240, h=160), work=yes_no(), a="yes"),
        dict(stars=1, prompt="How much is shaded? Circle.", svg=pie(2, 1, r=74), work=mc("one half", "one third", "one quarter"), a="A. one half"),
        dict(stars=2, prompt="Circle all the shapes with 1 third shaded.", wide=True,
             svg=labeled([SQ3((0,), s=140), rect_parts([2, 1, 1], (1,), w=190, h=110), poly_parts(3, (2,), r=80), bar_parts(4, 1, w=190, h=110)], gap=40, fs=34),
             a="A and C"),
        dict(stars=2, prompt="Is the shape split into halves, thirds or fourths? Circle.", svg=pie(4, 0, r=78),
             work=f'<p class="frame">{pick("halves", "thirds", "fourths")}</p>', a="fourths (4 equal parts)"),
        dict(stars=2, prompt="Draw 2 lines. Make 3 equal parts. Color 1 third.", svg=blank("rect", s=120), a="2 lines down: 3 equal parts, 1 colored."),
        dict(stars=3, prompt="This is 1 third of a shape. Draw the whole shape.", svg=piece_and_space(),
             a="3 of the pieces side by side (or in a column): a rectangle in 3 equal parts."),
        dict(stars=3, prompt="Amna says: “1 third is bigger than 1 half.” Is Amna right? Explain why.",
             svg=labeled([bar_parts(3, 1, w=260, h=70), bar_parts(2, 1, w=260, h=70)], gap=40),
             work=yes_no() + f'<p class="frame">1 half is {pick("bigger", "smaller")}.</p>',
             a="No. 1 half is bigger: the whole is split into 2 parts, so each part is bigger than 1 of 3 parts."),
    ],
    exit=[
        dict(wide=True, prompt="Does this show 1 third? Circle.", svg=rect_parts([1, 1, 1], shaded=(1,), w=330, h=90), work=yes_no() + fr("1/{S}"),
             a="Yes. 3 equal parts, 1 shaded: 1 third."),
        dict(wide=True, prompt="Does this show a third? Circle.", svg=rect_parts([1, 1, 2], shaded=(2,), w=330, h=90), work=yes_no(),
             a="No. The parts are not equal."),
    ],
)
L["student_intro"] = "In this lesson we will find a third of a shape. A third is 1 of 3 equal parts."
finish_warm(L, WARM4, "Make 9 and 6 with cubes; build 47 with tens and ones; count bundles of 10 straws; count back in tens on a number line.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 7 · Recognize a third"
L["guide_url"] = "https://drive.google.com/file/d/1Xe06Ps57IXnWkj1Eli-McVf8mAUFPRSj/view"
L["guide"] = guide(
    one="A third is 1 of 3 equal parts of a whole, written 1 over 3: “The whole is split into 3 equal parts. Each part is 1 third.”",
    dnm="the 3 parts must be EQUAL. 3 parts that are not the same size are not thirds; 4 equal parts are quarters. Say “one third”, not “one over three”.",
    model="A paper strip or square folded into 3 equal parts, 1 part shaded; a fraction bar in thirds beside it.",
    avoid="Finding a third of an amount (next lesson). Two thirds (later). Saying “3 parts” without “equal”.",
    strands=["addition (fluency)", "place value (last term)", "count in 10s (last month)", "subtract tens (last week)"],
    checks=["3 parts of different sizes: not equal.", "1 of 2 equal parts shaded: 1 half.", "A bar in 3 equal parts."],
    gate="if students do not insist the parts are equal, stay here: run the instructional assistant pre-teach (share 12 cubes into 3 groups; “Is it equal? How do you know?”).",
    vocab=[("third", "1 of 3 equal parts"), ("equal parts", "the same size"), ("whole", "the shape before it is split")],
    words=["“How many parts is it split into?”", "“Are the parts equal? How do you know?”",
           "“3 equal parts: what is 1 part called?”", "“Does this show 1 third? Why or why not?”"],
    routine="Count the parts, check they are equal, say “one third”, write 1 over 3.",
    route=["Count the parts.", "Check the parts are equal.", "3 equal parts: each part is 1 third.", "Write 1 over 3: 3 equal parts, 1 part.",
           "Test it: 3 parts not equal, 4 equal parts are not thirds.", "Halves, thirds or quarters: count the equal parts. Then 1 third is less than 1 half."],
    ido_watch=["<b>Says yes to 3 parts that are not equal:</b> “3 parts, but are they the same size?”",
               "<b>Writes 3 over 1:</b> “The bottom is the 3 equal parts. The top is 1 part.”"],
    talk="Partner A counts the parts and checks they are equal. Partner B says “It is 1 third” or “It is not a third.” Swap.",
    wedo_watch=["<b>Calls 1 of 4 parts a third:</b> “Count: 3 parts are thirds, 4 parts are quarters.”",
                "<b>Picks “thirds” for any shape with lines:</b> “Count the equal parts first.”"],
    stuck="Fold a paper strip into 3 equal parts (roll it like a letter), open it and count. Lay it on each shape.",
    indep="Check every student's first ★ problem within 2 minutes. Paper strips to fold on the tables. Read each question aloud.",
    skip="Protect: 1 of 3 equal parts is a third; count parts to tell halves, thirds and quarters. Leave the ★★★ problems until this is secure.",
    exits=["3 equal parts, 1 shaded: yes, 1 third, and writes 1 over 3.", "3 parts that are not equal: not a third. Insists on equal parts."],
    show="Show a bar in 3 equal parts and one in 3 unequal parts, both with 1 shaded. “Which shows 1 third? How do you know?”",
    stems="“The whole is split into 3 equal parts.” “Each part is 1 third.” “It is not a third because the parts are not equal.”",
    support="Paper strips, squares and circles to fold; fraction bars; 12 cubes and 3 plates.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: third, equal parts, whole.",
                      point="A third is 1 of 3 equal parts, so the parts must be the same size before we name it. The 3 on the bottom counts the equal parts.",
                      ell="Pre-teach 3 words with a paper strip: whole (show it), equal parts (fold in 3), third (point to 1 part). Say “one third”.",
                      student="“The whole is split into 3 equal parts. Each part is 1 third.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper strip into 3 equal parts before any picture. Keep it on the desk to check each shape.",
                      watch="Students who count parts but do not check they are equal. Response: “Same size? Lay them on top of each other.”")

attach(L, {
    "prereq": [
        N("In this problem we check if the parts are equal.", "The parts are different sizes, so the parts are not equal.",
          ["Look at each part.", "Same size? No.", "Circle no."], "Frame: “The parts are not equal.”",
          "Cut the parts out of paper and lay them on top of each other.", "Circling yes (there are 3 parts). Response: “Same size?”",
          stuck="Gate: if equal parts is not secure, run the instructional assistant pre-teach first.", tools=[SH("rectangle")]),
        N("In this problem we check if 1 half is shaded.", "2 equal parts and 1 is shaded: 1 half.",
          ["Count the equal parts: 2.", "1 is shaded.", "Circle yes."], "Frame: “It is 1 half.”", "Fold a paper circle in 2.",
          "Circling no. Response: “2 equal parts, 1 shaded: that is half.”", tools=[FB(2)]),
        N("In this problem we count the equal parts.", "The 2 lines split the bar into 3 equal parts.",
          ["Touch each part.", "Count: 1, 2, 3.", "Write 3."], "Frame: “There are 3 equal parts.”", "Put a counter on each part as you count.",
          "Writing 2 (the lines). Response: “Count the parts, not the lines.”", tools=[FB(3, 0)]),
    ],
    "ido": [
        N("In this problem we name the shaded part of a circle.", "3 equal parts and 1 is shaded, so 1 third is shaded.",
          ["Check: the 3 parts are equal.", "Count the equal parts: 3.", "1 part is shaded.", "Write 1 over 3."],
          "Point to each part as you count. Say “one third”.", "A paper circle cut into 3 equal parts; lay them on top of each other.",
          "Writing 3 over 1. Response: “The bottom is all the equal parts: 3.”", say="“3 equal parts: what is 1 part called?”",
          student="“The whole is split into 3 equal parts. Each part is 1 third.”", tools=[FB(3), SH("circle")]),
        N("In this problem 3 parts are not the same size.", "A third needs 3 EQUAL parts; the middle part is bigger, so it is not a third.",
          ["Count the parts: 3.", "Same size? No.", "Circle no."], "Frame: “It is not a third. The parts are not equal.”",
          "Lay a paper strip in 3 equal parts above it to compare.", "Saying yes because there are 3 parts. Response: “3 parts, but are they the same size?”",
          say="“Does this show a third? How do you know?”", tools=[FB(3)]),
    ],
    "wedo": [
        N("In this problem we color 1 third of a square.", "3 equal parts; 1 part is a third.",
          ["Count the equal parts: 3.", "Color 1 part.", "Say “1 third”."], "Frame: “I colored 1 third.”",
          "Fold a paper square into 3 and color 1.", "Coloring 3 parts. Response: “A third is 1 part.”", tools=[SH("square"), FB(3)]),
        N("In this problem a square has 4 parts.", "A third is 1 of 3 equal parts; this is 1 of 4 equal parts, a quarter, so it is not a third.",
          ["Count the parts: 4.", "A third needs 3.", "Circle no."], "Frame: “It is not a third. There are 4 parts.”",
          "Count with a finger on each part.", "Circling yes (1 is shaded). Response: “How many parts? A third needs 3.”", tools=[FB(4), FB(3)]),
        N("In this problem we name the parts.", "We count the equal parts to name them: 3 equal parts are thirds.",
          ["Count the parts: 3.", "Check: equal? Yes.", "3 parts: circle thirds."], "Word card: 2 halves, 3 thirds, 4 quarters.",
          "Match the shape to fraction bars in 2, 3 and 4 parts.", "Circling quarters (it is a triangle). Response: “Count the parts.”",
          tools=[SH("triangle"), FB(3)]),
        N("In this problem we choose the words for the shaded part.", "3 equal parts and 1 is shaded: one third.",
          ["Count the equal parts: 3.", "Count the shaded parts: 1.", "Read the 3 choices.", "Circle B, one third."],
          "Read each choice aloud and point.", "Cover 2 choices; ask yes or no for each.", "Circling one quarter. Response: “How many equal parts? 3 or 4?”",
          tools=[FB(3)]),
    ],
    "youdo": [
        N("In this problem we color 1 third of a circle.", "3 equal parts; color 1 part.", ["1. Count the parts: 3.", "2. Color 1 part."],
          "Frame: “I colored 1 third.”", "Cut a paper circle into 3.", "Coloring 2 parts. Response: “1 third is 1 part.”",
          tell="“Color 1 part only.”", tools=[SH("circle"), FB(3)]),
        N("In this problem we check if 1 third is shaded.", "3 equal parts, 1 shaded: yes.", ["1. Count the parts: 3.", "2. Equal? Yes.", "3. 1 shaded: circle yes."],
          "Frame: “It is 1 third.”", "Lay a fraction bar in thirds on top.", "Circling no. Response: “3 equal parts, 1 shaded?”",
          tell="“Count the parts. Check they are equal.”", tools=[FB(3)]),
        N("In this problem we choose the words.", "2 equal parts, 1 shaded: one half.", ["1. Count the equal parts: 2.", "2. 1 is shaded.", "3. Circle A."],
          "Read the choices aloud.", "Fold a paper circle in 2.", "Circling one third. Response: “Count the parts: 2 or 3?”",
          tell="“Count the parts first.”", tools=[FB(2)]),
        N("In this problem we circle all the thirds.", "★★ A and C have 3 equal parts with 1 shaded. B has parts that are not equal; D has 4 parts.",
          ["1. Count the parts in each shape.", "2. Check they are equal.", "3. Circle A and C."], "Frame: “A is 1 third. B is not.”",
          "Check each shape with a paper strip in 3.", "Circling B. Response: “Are the parts equal?”", tell="“There can be more than 1 answer.”",
          tools=[FB(3)]),
        N("In this problem we name the parts.", "★★ 4 equal parts are fourths (quarters).", ["1. Count the parts: 4.", "2. Circle fourths."],
          "Word card: 2 halves, 3 thirds, 4 quarters.", "Point to each part as you count.", "Circling thirds. Response: “Count again: 4.”",
          tell="“Count the parts, then name them.”", tools=[FB(4)]),
        N("In this problem we make 3 equal parts.", "★★ 2 lines down, evenly spaced, make 3 equal parts.",
          ["1. Draw 2 lines down.", "2. Make the parts the same size.", "3. Color 1 part."], "Frame: “3 equal parts. I colored 1 third.”",
          "Give a paper strip folded in 3 to copy.", "3 lines (4 parts). Response: “Count the parts you made.”",
          tell="“2 lines make 3 parts.”", tools=[FB(3, 0)]),
        N("In this problem we draw the whole.", "★★★ 1 third is 1 of 3 equal parts, so the whole is 3 of these pieces.",
          ["1. Draw the same piece 3 times.", "2. Join them.", "3. Count: 3 equal parts."], "Frame: “The whole has 3 equal parts.”",
          "Give 3 paper pieces the same size to put together.", "Drawing 2 pieces. Response: “How many thirds make a whole?”",
          tell="“The whole has 3 parts like this.”", reveals="Knows 3 thirds make the whole. Skip if overloaded.", tools=[FB(3)]),
        N("In this problem we check Amna's idea.", "★★★ 1 half is bigger: the same whole split into 2 parts makes bigger parts than split into 3.",
          ["1. Look at the 2 bars. Same size? Yes.", "2. Compare the shaded parts.", "3. Circle No. Circle bigger."],
          "Frame: “1 half is bigger. 2 parts are bigger than 3 parts.”", "Fold 2 same strips: 1 in 2, 1 in 3. Lay the parts on top.",
          "Agreeing with Amna (3 is bigger than 2). Response: “More parts: are they bigger or smaller?”",
          tell="“Look at the size of the parts.”", reveals="Reasons 1 third is less than 1 half. Skip if overloaded.", tools=[FB(3), FB(2)]),
    ],
    "exit": [
        N("In this problem we check for 1 third and write it.", "3 equal parts, 1 shaded: 1 over 3.", ["Check the parts are equal.", "Circle yes.", "Write 1 over 3."],
          "Read the question aloud.", "Read aloud. Allow a paper strip.", "Writing 3 over 1. Note it; do not correct during the exit ticket.",
          reveals="Recognizes and writes 1 third.", tools=[FB(3)]),
        N("In this problem the parts are not equal.", "3 parts, not equal: not a third.", ["Count the parts: 3.", "Same size? No.", "Circle no."],
          "Read the question aloud.", "Read aloud.", "Circling yes. Note it for tomorrow: equal parts again.", reveals="Insists on equal parts.", tools=[FB(3)]),
    ],
})
finish(L)


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def S3(shape):
    """support card: fold a paper shape into 3 equal parts, check, shade 1."""
    return S([f"Take a paper {shape}. Fold it into 3 equal parts (roll it like a letter).", "Open it. Lay the parts on top of each other: same size.",
              "Color 1 part: 1 third."],
             [f"Draw the {shape} with 2 lines.", "Number the parts 1, 2, 3.", "Shade 1 part. Write 1 of 3 equal parts."],
             "“3 equal parts. 1 part is a third, because 3 of them make the whole.”", [FB(3), SH(shape)])


def S_no(parts, why):
    return S([f"Cut a paper strip into the {parts} parts in the picture.", "Lay the parts on top of each other.", why],
             ["Draw a bar in 3 equal parts above the picture.", "Compare the lines: they do not line up."],
             "“A third needs 3 EQUAL parts.”", [FB(3), FB(parts if isinstance(parts, int) else 3)])


SUPPORT = {
    "prereq": [S_no(3, "They do not match: not equal."),
               S(["Fold a paper circle in half.", "Check the 2 parts match.", "Color 1 part: 1 half."], ["Draw a circle with 1 line.", "Shade 1 part. Write 1 of 2."],
                 "“2 equal parts. 1 is shaded: 1 half.”", [FB(2)]),
               S(["Fold a paper strip into 3.", "Put 1 counter on each part.", "Count the counters: 3."], ["Draw the bar.", "Number the parts 1, 2, 3."],
                 "“Count the parts, not the lines: 2 lines make 3 parts.”", [FB(3, 0), {"k": "counters", "n": 3}])],
    "ido": [S3("circle"), S_no(3, "The middle part is bigger: not a third.")],
    "wedo": [S3("square"),
             S(["Fold a paper square in half and in half again: 4 parts.", "Fold a strip into 3 parts.", "Compare: 4 parts are quarters, not thirds."], ["Draw the square. Number the parts 1 to 4.", "Draw a bar in 3 parts under it."],
               "“1 of 4 equal parts is a quarter, not a third.”", [FB(4), FB(3)]),
             S(["Cut a paper triangle into its 3 parts.", "Lay them on top of each other: same size.", "3 equal parts: thirds."], ["Draw the triangle.", "Number the parts.", "Match: 2 halves, 3 thirds, 4 quarters."],
               "“We name the parts by counting them: 3 equal parts are thirds.”", [SH("triangle"), FB(3)]),
             S3("rectangle")],
    "youdo": [S3("circle"), S3("rectangle"),
              S(["Fold a paper circle in half.", "Count the parts: 2.", "1 part is 1 half."], ["Draw the circle with 1 line.", "Shade 1. Write 1 of 2 equal parts."],
                "“2 equal parts make halves, not thirds.”", [FB(2), FB(3)]),
              S(["Make each shape from paper.", "Count the parts. Lay them on top of each other.", "Keep the shapes with 3 equal parts and 1 colored."], ["Write the number of parts under each shape.", "Check the ones with 3 equal parts."],
                "“A third needs 3 parts AND equal parts.”", [FB(3), FB(4), SH("square", "triangle")]),
              S(["Fold a paper circle in half and in half again.", "Count: 4 parts.", "4 equal parts are quarters."], ["Draw the circle.", "Number the parts 1 to 4."],
                "“4 equal parts: quarters.”", [FB(4)]),
              S3("rectangle"),
              S(["Give 3 paper pieces the same size as the picture.", "Put them side by side.", "That is the whole: 3 thirds."], ["Draw the piece.", "Draw 2 more the same size next to it.", "Count: 3 thirds."],
                "“1 third is 1 of 3 parts, so the whole is 3 of these.”", [FB(3, 1)]),
              S(["Fold 2 strips the same length: one in 2, one in 3.", "Cut out 1 half and 1 third.", "Lay them on top of each other: the half is bigger."], ["Draw 2 bars the same length.", "Split one in 2, one in 3.", "Shade 1 part of each. Compare."],
                "“The same whole in more parts makes smaller parts. 1 half is bigger than 1 third.”", [FB(2), FB(3)])],
    "exit": [S3("rectangle"), S_no(3, "The last part is bigger: not a third.")],
}
for _sec, _lst in SUPPORT.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd_s(support=_s)

L["warm4_guides"] = [
    _gd_s(intro="In this box we add 9 and 6.", steps=["Start at 9.", "Make 10: 9 and 1.", "5 more: 15.", "Write 15."],
          point="6 is 1 and 5. 9 + 1 makes 10, then 5 more is 15.", ell="Frame: “9 and 6 is ___.”", tier2="Fill a ten frame with 9, then add 6 counters.",
          watch="Writing 14. Response: “Count the counters on the second frame.”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 15, "+5"]]}],
          support=S(["Put 9 counters on a ten frame.", "Add 6: 1 fills the frame, 5 go on the next.", "10 and 5 is 15."], ["Draw a number line 5 to 20.", "Jump 1 to 10.", "Jump 5 to 15."],
                    "“Make 10 first. 10 and 5 is 15.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 5}, {"k": "partwhole", "whole": 6, "parts": [1, 5]}])),
    _gd_s(intro="In this box we make 4 tens and 7 ones.", steps=["4 tens is 40.", "7 ones is 7.", "Write 47."],
          point="4 tens and 7 ones is 47: the tens digit is 4, the ones digit is 7.", ell="Frame: “4 tens and 7 ones is ___.”",
          tier2="Build it with rods and cubes.", watch="Writing 11 or 74. Response: “Tens first: forty-seven.”",
          tools=[{"k": "bundles", "tens": 4, "ones": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}],
          support=S(["Take 4 rods and 7 cubes.", "Count: 10, 20, 30, 40, then 41 ... 47."], ["Draw 4 sticks and 7 dots.", "Write 47."],
                    "“4 tens is 40. 7 more ones is 47.”", [{"k": "bundles", "tens": 4, "ones": 7}])),
    _gd_s(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "10 more is 40.", "Write 40."],
          point="Counting in 10s adds 1 ten each time: 3 tens and 1 more ten is 4 tens, 40.", ell="Frame: “After 30 comes ___ in 10s.”",
          tier2="Count bundles of 10 straws.", watch="Writing 31. Response: “We jump 10 each time.”",
          tools=[{"k": "hundred", "multiples": 10}, {"k": "bundles", "tens": 4, "ones": 0}],
          support=S(["Lay out bundles of 10 straws one at a time.", "Count: 10, 20, 30, 40."], ["Draw a number line 0 to 50.", "Jump 10 each time.", "Write where you land."],
                    "“Each bundle is 10. 4 bundles is 40.”", [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[30, 40, "+10"]]}])),
    _gd_s(intro="In this box we subtract 30 from 70.", steps=["70 is 7 tens.", "Take away 3 tens.", "4 tens is 40.", "Write 40."],
          point="7 − 3 = 4, so 7 tens − 3 tens = 4 tens, 40.", ell="Frame: “7 tens take away 3 tens is ___ tens.”", tier2="Take 3 rods away from 7 rods.",
          watch="Writing 4. Response: “4 what? 4 tens is 40.”",
          tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[70, 60, "−10"], [60, 50, "−10"], [50, 40, "−10"]]}],
          support=S(["Take 7 bundles of 10 straws.", "Take away 3 bundles.", "Count in tens: 40."], ["Draw 7 sticks.", "Cross out 3.", "Count in tens: 10, 20, 30, 40."],
                    "“7 tens take away 3 tens leaves 4 tens.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Thirds are Grade 2 (2.G.A.3); Grade 1 has halves and fourths (1.G.A.3)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 6 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'hundred', 'multiples': 10}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 30 with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'shapes2d', 'shapes': ['rectangle']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='1 third', correct_when='Points to or taps 1 third: 3 equal parts. 1 third.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this show a third?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. There are 3 parts, but they are not equal.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
    "wedo": [
        dict(mode='build', prompt='Use shape cards to show 1 third of the square.', correct_when='Builds it: Color any 1 of the 3 parts.', tool={'k': 'shapes2d', 'shapes': ['square']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this show a third?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. There are 4 equal parts. It is 1 quarter.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['halves', 'thirds', 'quarters'], answer='thirds', correct_when='Points to or taps thirds: thirds (3 equal parts)', tool={'k': 'shapes2d', 'shapes': ['triangle']}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 third', correct_when='Points to or taps 1 third: B. one third', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use shape cards to show 1 third of the circle.', correct_when='Builds it: Color any 1 of the 3 parts.', tool={'k': 'shapes2d', 'shapes': ['circle']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 1 third shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: A. one half', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='point', prompt='Point to all the shapes with 1 third shaded.', correct_when='Points to A and C', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['halves', 'thirds', 'fourths'], answer='fourths', correct_when='Points to or taps fourths: fourths (4 equal parts)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='build', prompt='Use fraction strips to show 1 third.', correct_when='Builds it: 2 lines down: 3 equal parts, 1 colored.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='build', prompt='Use fraction strips to show the whole shape.', correct_when='Builds it: 3 of the pieces side by side (or in a column): a rectangle in 3 equal parts.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 1 half is bigger: the whole is split into 2 parts, so each part is bigger than 1 of 3 parts.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
    "exit": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this show 1 third?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 3 equal parts, 1 shaded: 1 third.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does this show a third?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The parts are not equal.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
})
