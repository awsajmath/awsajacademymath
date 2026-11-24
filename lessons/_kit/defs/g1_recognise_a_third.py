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
    Wm(wq(f"Is {QUARTER} shaded? Circle.", square_grid(2, 2, (2,), s=96)) + yes_no(), "yes", "Is 1 quarter shaded?", "Fractions", "last month"),
    calc("70 − 30 =", "40", "Subtract tens", "last week"),
]

L = dict(
    id="G1_Recognise_a_third", warm_h=30, check_h=46,
    tools=["fractionbar", "shapes2d", "equalgroups", "counters"],
    grade="Grade 1",
    title="Recognise a third",
    ican="I can find 1 third of a shape. It is 1 of 3 equal parts.",
    ccss="",
    wrm="WRM Year 2 · Summer Block 1 · Step 7",
    prereq=[
        dict(q=wq("Are the parts equal? Circle.", rect_parts([1, 2, 1], w=230, h=80)) + yes_no(), a="no", slide="Are the parts equal?"),
        dict(q=wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=56)) + yes_no(), a="yes", slide="Is 1 half shaded?"),
        dict(q=wq("How many equal parts?", bar_parts(3, 0, w=230, h=80)) + big("{B}"), a="3", slide="How many equal parts?"),
    ],
    intro=dict(
        vocab=[("third", "1 of 3 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "the shape before it is split")],
        svg=bar_parts(3, 1, w=330, h=110),
        rule="Split the whole into 3 equal parts. 1 part is a third. We write 1 over 3: the 3 is the equal parts, the 1 is one part.",
        stem="The whole is split into 3 equal parts. Each part is 1 third.",
    ),
    ido=[
        dict(prompt="What fraction is shaded?", svg=pie(3, 1, r=100), work=fr("1/{S}"),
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
             notes="Test format. Count the equal parts: 3, so the parts are thirds. 2 parts: halves. 4 parts: quarters."),
        dict(prompt="How much is shaded? Circle.", svg=bar_parts(3, 1, w=330, h=100), work=mc("one half", "one third", "one quarter"),
             a="B. one third", notes="Test format: read all 3 choices aloud. Count the equal parts (3) and the shaded parts (1): one third."),
    ],
    youdo=[
        dict(stars=1, prompt="Color 1 third of the circle.", svg=pie(3, 0, r=80, write=True), a="Color any 1 of the 3 parts."),
        dict(stars=1, prompt="Is 1 third shaded? Circle.", svg=bar_parts(3, 1, w=300, h=90), work=yes_no(), a="yes"),
        dict(stars=1, prompt="How much is shaded? Circle.", svg=pie(2, 1, r=74), work=mc("one half", "one third", "one quarter"), a="A. one half"),
        dict(stars=2, prompt="Circle all the shapes with 1 third shaded.", wide=True,
             svg=labeled([SQ3((0,), s=140), rect_parts([2, 1, 1], (1,), w=190, h=110), poly_parts(3, (2,), r=80), bar_parts(4, 1, w=190, h=110)], gap=40, fs=34),
             a="A and C"),
        dict(stars=2, prompt="Is the shape split into halves, thirds or quarters? Circle.", svg=pie(4, 0, r=78),
             work=f'<p class="frame">{pick("halves", "thirds", "quarters")}</p>', a="quarters (4 equal parts)"),
        dict(stars=2, prompt="Draw 2 lines. Make 3 equal parts. Color 1 third.", svg=blank("rect", s=120), a="2 lines down: 3 equal parts, 1 colored."),
        dict(stars=3, prompt="This is 1 third of a shape. Draw the whole shape.", svg=piece_and_space(),
             a="3 of the pieces side by side (or in a column): a rectangle in 3 equal parts."),
        dict(stars=3, prompt="Tiny says: “1 third is bigger than 1 half.” Is Tiny right? Explain why.",
             svg=labeled([bar_parts(3, 1, w=260, h=70), bar_parts(2, 1, w=260, h=70)], gap=40),
             work=yes_no() + f'<p class="frame">1 half is {pick("bigger", "smaller")}.</p>',
             a="No. 1 half is bigger: the whole is split into 2 parts, so each part is bigger than 1 of 3 parts."),
    ],
    exit=[
        dict(wide=True, prompt="Does this show 1 third? Circle.", svg=bar_parts(3, 1, w=330, h=90), work=yes_no() + fr("1/{S}"),
             a="Yes. 3 equal parts, 1 shaded: 1 third."),
        dict(wide=True, prompt="Does this show a third? Circle.", svg=rect_parts([1, 1, 2], shaded=(2,), w=330, h=90), work=yes_no(),
             a="No. The parts are not equal."),
    ],
)
L["student_intro"] = "In this lesson we will find a third of a shape. A third is 1 of 3 equal parts."
finish_warm(L, WARM4, "Make 9 and 6 with cubes; build 47 with tens and ones; fold a paper square in 2 and in 2 again; count back in tens on a number line.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 7 · Recognise a third"
L["guide_url"] = "https://drive.google.com/file/d/1Xe06Ps57IXnWkj1Eli-McVf8mAUFPRSj/view"
L["guide"] = guide(
    one="A third is 1 of 3 equal parts of a whole, written 1 over 3: “The whole is split into 3 equal parts. Each part is 1 third.”",
    dnm="the 3 parts must be EQUAL. 3 parts that are not the same size are not thirds; 4 equal parts are quarters. Say “one third”, not “one over three”.",
    model="A paper strip or square folded into 3 equal parts, 1 part shaded; a fraction bar in thirds beside it.",
    avoid="Finding a third of an amount (next lesson). Two thirds (later). Saying “3 parts” without “equal”.",
    strands=["addition (fluency)", "place value (last term)", "fractions (last month)", "subtract tens (last week)"],
    checks=["3 parts of different sizes: not equal.", "1 of 2 equal parts shaded: 1 half.", "A bar in 3 equal parts."],
    gate="if students do not insist the parts are equal, stay here: run the TA pre-teach (share 12 cubes into 3 groups; “Is it equal? How do you know?”).",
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
        N("In this problem we check if the parts are equal.", "The middle part is bigger, so the parts are not equal.",
          ["Look at each part.", "Same size? No.", "Circle no."], "Frame: “The parts are not equal.”",
          "Cut the parts out of paper and lay them on top of each other.", "Circling yes (there are 3 parts). Response: “Same size?”",
          stuck="Gate: if equal parts is not secure, run the TA pre-teach first.", tools=[SH("rectangle")]),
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
        N("In this problem we name the parts.", "★★ 4 equal parts are quarters.", ["1. Count the parts: 4.", "2. Circle quarters."],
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
        N("In this problem we check Tiny's idea.", "★★★ 1 half is bigger: the same whole split into 2 parts makes bigger parts than split into 3.",
          ["1. Look at the 2 bars. Same size? Yes.", "2. Compare the shaded parts.", "3. Circle No. Circle bigger."],
          "Frame: “1 half is bigger. 2 parts are bigger than 3 parts.”", "Fold 2 same strips: 1 in 2, 1 in 3. Lay the parts on top.",
          "Agreeing with Tiny (3 is bigger than 2). Response: “More parts: are they bigger or smaller?”",
          tell="“Look at the size of the parts.”", reveals="Reasons 1 third is less than 1 half. Skip if overloaded.", tools=[FB(3), FB(2)]),
    ],
    "exit": [
        N("In this problem we check for 1 third and write it.", "3 equal parts, 1 shaded: 1 over 3.", ["Check the parts are equal.", "Circle yes.", "Write 1 over 3."],
          "Read the question aloud.", "Read aloud. Allow a paper strip.", "Writing 3 over 1. Note it; do not correct during the exit ticket.",
          reveals="Recognises and writes 1 third.", tools=[FB(3)]),
        N("In this problem the parts are not equal.", "3 parts, not equal: not a third.", ["Count the parts: 3.", "Same size? No.", "Circle no."],
          "Read the question aloud.", "Read aloud.", "Circling yes. Note it for tomorrow: equal parts again.", reveals="Insists on equal parts.", tools=[FB(3)]),
    ],
})
finish(L)
