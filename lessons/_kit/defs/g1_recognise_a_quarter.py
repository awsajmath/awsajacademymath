"""Grade 1 · Recognise a quarter.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: squares, circles and bars in 4 equal (and not
equal) parts, 3 and 5 part shapes to reject, a square cut on both diagonals, big and uncluttered for SPED / ELL
Grade 1 students. Test formats added (CCSS Geometry test, 1.G.A.3): "How much is shaded?" word multiple choice
(one quarter, two quarters, one half, one whole), circle all, explain why. Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, W, labeled, rect_parts,
                        square_grid, square_x, plates, bar_parts, pie, blank, mc, pick, QUARTER, HALF, INK, SHADE)

Q = QUARTER


def quarter_piece(s=70, area=230):
    """a small shaded square (1 quarter of a shape) on the left of an empty dotted drawing area."""
    b = (f'<rect x="6" y="{area / 2 - s / 2:.1f}" width="{s}" height="{s}" fill="{SHADE}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
         f'<rect x="{s + 40}" y="6" width="{area}" height="{area}" fill="white" stroke="#999" stroke-width="1.6" stroke-dasharray="6 6" data-cell="1"/>')
    return W(svg._svg(s + 46 + area, area + 12, b))


WARM4 = [
    calc("8 + 8 =", "16", "Addition", "fluency"),
    Wm(big("5 tens and 3 ones = {B}"), "53", "5 tens and 3 ones = ___", "Place value", "last term"),
    Wm(wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=50)) + yes_no(), "yes", "Is 1 half shaded?", "Fractions", "last week"),
    calc("45 − 20 =", "25", "Subtract tens", "last month"),
]

L = dict(
    id="G1_Recognise_a_quarter", warm_h=30, check_h=46,
    tools=["fractionbar", "shapes2d", "equalgroups", "counters"],
    grade="Grade 1",
    title="Recognise a quarter",
    ican="I can find 1 quarter of a shape. It is 1 of 4 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 5",
    prereq=[
        dict(q=wq("Are the parts equal? Circle.", rect_parts([1, 2, 1, 3], w=220, h=80)) + yes_no(), a="no", slide="Are the parts equal?"),
        dict(q=wq("How many equal parts?", square_grid(2, 2, s=110)) + big("{B}"), a="4", slide="How many equal parts?"),
        dict(q=wq(f"Is {HALF} shaded? Circle.", bar_parts(2, 1, w=200, h=70)) + yes_no(), a="yes", slide="Is 1 half shaded?"),
    ],
    intro=dict(
        vocab=[("quarter", "1 of 4 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "the shape before it is split")],
        svg=square_grid(2, 2, shaded=(0,), s=150),
        rule="Split the whole into 4 equal parts. 1 part is a quarter. We write 1 over 4: the 4 is the equal parts, the 1 is one part.",
        stem="The whole is split into 4 equal parts. 1 part is a quarter.",
    ),
    ido=[
        dict(prompt="What fraction is shaded?", svg=pie(4, 1, r=78), work=frs("{B} equal parts", "{B} part shaded", "1/{S}"),
             a="4 equal parts. 1 part shaded. 1 quarter.",
             notes="SAY: “The whole is split into 4 equal parts. 1 part is shaded. 1 part is a quarter.” Write 1 on top, 4 on the bottom."),
        dict(prompt="Does this show a quarter? Circle.", svg=rect_parts([1, 2, 1, 2], shaded=(0,), w=320, h=90), work=yes_no(),
             a="No. There are 4 parts, but they are not equal.",
             notes="ASK: “How many parts?” (4.) “Are they the same size?” (No.) “A quarter needs 4 EQUAL parts.”"),
        dict(prompt="Does this show a quarter? Circle.", svg=square_x(shaded=(0,), s=150), work=yes_no(),
             a="Yes. 4 equal triangles. 1 is shaded.",
             notes="Cut a paper square on both diagonals. Lay the 4 triangles on each other: same size. 1 shaded: a quarter."),
    ],
    wedo=[
        dict(prompt="Color 1 quarter of the square.", svg=square_grid(2, 2, s=150), a="Color any 1 of the 4 parts.",
             notes="ASK: “How many equal parts?” (4.) “How many do we color for 1 quarter?” (1.) Any part is fine."),
        dict(prompt="Does this show a quarter? Circle.", svg=bar_parts(5, 1, w=320, h=80), work=yes_no(), a="No. There are 5 equal parts, not 4.",
             notes="Count the parts together: 5. “A quarter is 1 of 4 equal parts. This is 1 of 5.”"),
        dict(prompt="Ali and Mona each color 1 quarter. Are they both right? Circle.", svg=labeled([square_grid(2, 2, (0,), s=120), square_grid(2, 2, (3,), s=120)]),
             work=yes_no(), a="Yes. Any 1 of the 4 equal parts is a quarter.",
             notes="ASK: “Same shape? 4 equal parts? 1 shaded?” Both yes. “The quarter can be any of the 4 parts.”"),
        dict(prompt="How much is shaded? Circle.", svg=pie(4, 1, r=66), work=mc("one quarter", "two quarters", "one half", "one whole"),
             a="A. one quarter", notes="Test format: read all 4 choices aloud. Count the equal parts (4) and the shaded parts (1): one quarter."),
    ],
    youdo=[
        dict(stars=1, prompt="Color 1 quarter of the circle.", svg=pie(4, 0, r=72, write=True), a="Color any 1 of the 4 parts."),
        dict(stars=1, prompt="Is 1 quarter shaded? Circle.", svg=rect_parts([1, 1, 1, 1], shaded=(2,), w=300, h=80), work=yes_no(), a="yes"),
        dict(stars=1, prompt="How much is shaded? Circle.", svg=square_grid(2, 2, (1,), s=120), work=mc("one half", "one quarter", "one whole"),
             a="B. one quarter"),
        dict(stars=2, prompt="Circle all the shapes with 1 quarter shaded.", wide=True,
             svg=labeled([square_grid(2, 2, (0,), s=96), rect_parts([1, 1, 2, 1], (0,), w=130, h=70), bar_parts(3, 1, w=120, h=70), square_x((1,), s=96)]),
             a="A and D"),
        dict(stars=2, prompt="How much is shaded? Circle.", svg=bar_parts(4, 4, w=300, h=80), work=mc("one quarter", "two quarters", "one half", "one whole"),
             a="D. one whole"),
        dict(stars=2, prompt="Draw lines. Make 4 equal parts. Color 1 quarter.", svg=blank("rect", s=110), a="2 lines (or 3 lines down): 4 equal parts, 1 colored."),
        dict(stars=3, prompt="This square is 1 quarter of a shape. Draw the whole shape.", svg=quarter_piece(),
             a="4 of the squares: a big square (2 by 2) or a long rectangle (4 in a row)."),
        dict(stars=3, prompt="Tiny says: “This shows 1 quarter. It has 4 parts.” Is Tiny right? Explain why.",
             svg=rect_parts([1, 2, 1, 2], shaded=(0,), w=300, h=80), work=yes_no() + f'<p class="frame">The parts are {pick("equal", "not equal")}.</p>',
             a="No. The parts are not equal."),
    ],
    exit=[
        dict(wide=True, prompt="Color 1 quarter. Write the fraction.", svg=square_grid(2, 2, s=130), work=fr("1/{S}"), a="1 part colored. 1 quarter."),
        dict(wide=True, prompt="Does this show a quarter? Circle.", svg=rect_parts([2, 1, 1, 2], shaded=(1,), w=320, h=80), work=yes_no(),
             a="No. The parts are not equal."),
    ],
)
L["student_intro"] = "In this lesson we will find a quarter of a shape. A quarter is 1 of 4 equal parts."
finish_warm(L, WARM4, "Make the double with cubes; build 53 with tens and ones; fold a paper circle in 2; count back in tens on a number line.")

# ---------- Guide D (Y2 Sum B1 Step 5), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 5 · Recognise a quarter"
L["guide_url"] = "https://drive.google.com/file/d/1NvQehzfU1OFC6lHhDDm2PdQQwkv0o1rb/view"
L["guide"] = guide(
    one="A quarter is 1 of 4 equal parts of a whole: “The whole is split into 4 equal parts. 1 part is a quarter.”",
    dnm="the 4 parts must be EQUAL. 3 parts or 5 parts is not quarters. Any 1 of the 4 equal parts is a quarter: the place does not matter.",
    model="A paper square folded in half and in half again: 4 equal parts, 1 shaded.",
    avoid="Finding a quarter of an amount (next lesson). Saying “4 parts” without “equal”.",
    strands=["addition (fluency)", "place value (last term)", "fractions (last week)", "subtract tens (last month)"],
    checks=["4 parts of different sizes: not equal.", "A square in 4 equal parts.", "A bar with 1 of 2 equal parts shaded: 1 half."],
    gate="if a student cannot tell equal from not equal parts, a quarter will not make sense. Run the TA pre-teach: 20 counters on 4 plates, equal and not equal.",
    vocab=[("quarter", "1 of 4 equal parts"), ("equal parts", "the same size"), ("whole", "the shape before it is split")],
    words=["“How many equal parts is the whole split into?”", "“Are the 4 parts the same size?”",
           "“1 out of 4 equal parts: what is it called?”", "“Does this show a quarter? How do you know?”"],
    routine="See it, fold it, count the parts, say it.",
    route=["Recap equal parts.", "Split a shape into 4 equal parts; shade 1: a quarter.", "Write 1 over 4: 4 equal parts, 1 part.",
           "Test it: 4 parts not equal, 3 parts, 5 parts are not quarters.", "Any part can be the quarter; then draw the whole from a quarter."],
    ido_watch=["<b>Says yes to 4 parts that are not equal:</b> “4 parts, but are they the same size?”",
               "<b>Writes 4 over 1:</b> “The bottom is the 4 equal parts. The top is 1 part.”"],
    talk="Partner A counts the parts and checks they are equal. Partner B says “It is a quarter” or “It is not a quarter.” Swap.",
    wedo_watch=["<b>Says 1 of 5 parts is a quarter:</b> “Count: a quarter needs 4 equal parts.”",
                "<b>Thinks only the top left part can be the quarter:</b> “Any 1 of the 4 equal parts is a quarter.”"],
    stuck="Start from half: fold a paper square in 2, then fold again. Count 4 equal parts.",
    indep="Check every student's first ★ problem within 2 minutes. Paper shapes to fold on the tables. Read each question aloud.",
    skip="Protect: 1 of 4 equal parts is a quarter. Leave the ★★★ problems (draw the whole, explain Tiny) until this is secure.",
    exits=["Color 1 quarter and write 1 over 4: recognises and writes a quarter.", "4 parts that are not equal: not a quarter. Insists on equal parts."],
    show="Show 3 shapes: 4 equal parts, 4 parts not equal, 3 parts. “Which shows a quarter? How do you know?”",
    stems="“The whole is split into 4 equal parts.” “1 part is a quarter.” “It is not a quarter: the parts are not equal.”",
    support="Paper squares, circles and strips to fold; counters and 4 plates.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: quarter, equal parts, whole.",
                      point="A quarter is 1 of 4 equal parts, so the parts must be the same size before we name it. The 4 on the bottom counts the equal parts.",
                      ell="Pre-teach 3 words with a paper square: whole (show it), equal parts (fold twice), quarter (point to 1 part). Say “one quarter”.",
                      student="“The whole is split into 4 equal parts. 1 part is a quarter.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper square in half and in half again before any picture. Keep it on the desk to check each shape.",
                      watch="Students who count parts but do not check they are equal. Response: “Same size? Lay them on top of each other.”")

FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
SH = lambda *s: {"k": "shapes2d", "shapes": list(s)}
attach(L, {
    "prereq": [
        N("In this problem we check if the parts are equal.", "The parts are different sizes, so they are not equal.",
          ["Look at each part.", "Same size? No.", "Circle no."], "Frame: “The parts are not equal.”",
          "Cut the parts out of paper and lay them on top of each other.", "Circling yes (there are 4 parts). Response: “Same size?”",
          stuck="Gate: if equal parts is not secure, run the TA pre-teach first.", tools=[SH("rectangle")]),
        N("In this problem we count the equal parts.", "The 2 lines split the square into 4 equal parts.",
          ["Touch each part.", "Count: 1, 2, 3, 4.", "Write 4."], "Frame: “There are 4 equal parts.”", "Put a counter on each part as you count.",
          "Writing 2 (the lines). Response: “Count the parts, not the lines.”", tools=[SH("square"), FB(4, 0)]),
        N("In this problem we check if 1 half is shaded.", "2 equal parts and 1 is shaded: 1 half.",
          ["Count the equal parts: 2.", "1 is shaded.", "Circle yes."], "Frame: “It is 1 half.”", "Fold a paper strip in 2.",
          "Circling no. Response: “2 equal parts, 1 shaded: that is half.”", tools=[FB(2)]),
    ],
    "ido": [
        N("In this problem we name the shaded part of a circle.", "4 equal parts and 1 is shaded, so 1 quarter is shaded.",
          ["Check: the 4 parts are equal.", "Count the equal parts: 4.", "Count the shaded parts: 1.", "Write 1 over 4."],
          "Point to each part as you count. Say “one quarter”.", "Fold a paper circle in 2, then in 2 again; shade 1 part.",
          "Writing 4 over 1. Response: “The bottom is all the equal parts: 4.”", say="“1 out of 4 equal parts: what is it called?”",
          student="“The whole is split into 4 equal parts. 1 part is a quarter.”", tools=[FB(4), SH("circle")]),
        N("In this problem 4 parts are not the same size.", "A quarter needs 4 EQUAL parts; these parts are not equal, so it is not a quarter.",
          ["Count the parts: 4.", "Same size? No.", "Circle no."], "Frame: “It is not a quarter. The parts are not equal.”",
          "Lay a paper strip in 4 equal parts above it to compare.", "Saying yes because there are 4 parts. Response: “4 parts, but are they the same size?”",
          say="“Does this show a quarter? How do you know?”", tools=[FB(4)]),
        N("In this problem a square is cut into 4 triangles.", "The 4 triangles are the same size, so 1 triangle is a quarter.",
          ["Count the parts: 4.", "Check: same size? Yes.", "1 is shaded.", "Circle yes."], "Frame: “It is a quarter.”",
          "Cut a paper square on both diagonals; lay the triangles on top of each other.", "Circling no (the parts are triangles). Response: “Equal parts can be any shape.”",
          tools=[SH("square"), FB(4)]),
    ],
    "wedo": [
        N("In this problem we color 1 quarter of a square.", "4 equal parts; 1 part is a quarter.",
          ["Count the equal parts: 4.", "Color 1 part.", "Say “1 quarter”."], "Frame: “I colored 1 quarter.”",
          "Fold a paper square into 4 and color 1.", "Coloring 4 parts. Response: “A quarter is 1 part.”", tools=[SH("square"), FB(4)]),
        N("In this problem a bar has 5 parts.", "A quarter is 1 of 4 equal parts; this is 1 of 5, so it is not a quarter.",
          ["Count the parts: 5.", "A quarter needs 4.", "Circle no."], "Frame: “It is not a quarter. There are 5 parts.”",
          "Count with a finger on each part.", "Circling yes (1 is shaded). Response: “How many parts? A quarter needs 4.”", tools=[FB(5), FB(4)]),
        N("In this problem 2 children color different parts.", "Any 1 of the 4 equal parts is a quarter, so both are right.",
          ["Look at Ali's square: 1 of 4.", "Look at Mona's square: 1 of 4.", "Both are quarters: circle yes."],
          "Partners: A points to Ali's quarter, B points to Mona's.", "Turn the paper square: the quarter moves.",
          "Circling no (different place). Response: “Count the equal parts. Is 1 shaded?”", tools=[SH("square"), FB(4)]),
        N("In this problem we choose the words for the shaded part.", "4 equal parts and 1 is shaded: one quarter.",
          ["Count the equal parts: 4.", "Count the shaded parts: 1.", "Read the 4 choices.", "Circle A, one quarter."],
          "Read each choice aloud; students point to it.", "Cover the choices; ask “Is it one quarter?” first.",
          "Circling one half. Response: “Half is 2 equal parts. Here there are 4.”", tools=[FB(4)]),
    ],
    "youdo": [
        N("In this problem we color 1 quarter of a circle.", "The circle has 4 equal parts; 1 part is a quarter.",
          ["Count the equal parts: 4.", "Color 1 part."], "Frame: “I colored 1 quarter.”", "Fold a paper circle into 4.",
          "Coloring 2 parts. Response: “A quarter is 1 part.”", tell="“Color only 1 part.”", tools=[SH("circle"), FB(4)]),
        N("In this problem we check if 1 quarter is shaded.", "4 equal parts, 1 shaded: yes, any part can be the quarter.",
          ["Count the equal parts: 4.", "1 is shaded.", "Circle yes."], "Frame: “It is a quarter.”", "Put a counter on each part.",
          "Circling no (it is not the first part). Response: “Any 1 of the 4 parts is a quarter.”", tell="“Check: 4 equal parts? 1 shaded?”", tools=[FB(4)]),
        N("In this problem we choose the words for the shaded part.", "4 equal parts, 1 shaded: one quarter.",
          ["Count the equal parts: 4.", "Count the shaded parts: 1.", "Circle one quarter."], "Read the 3 choices aloud.",
          "Fold a paper square to match.", "Circling one half. Response: “Count the parts: 4.”", tell="“Count the parts first.”", tools=[FB(4)]),
        N("In this problem we find all the shapes with 1 quarter shaded.", "★★ A quarter needs 4 EQUAL parts and 1 shaded: A and D.",
          ["Look at each shape.", "Count the parts: 4?", "Check: equal?", "Circle all that match."],
          "Frame: “A shows a quarter. The parts are equal.”", "Cover 3 shapes; check one at a time.",
          "Circling B (4 parts, not equal) or C (3 parts). Response: “4 parts? The same size?”", tell="“Circle ALL the quarters. Check 4 equal parts.”",
          tools=[SH("square", "rectangle"), FB(4)]),
        N("In this problem all 4 parts are shaded.", "★★ All 4 of the 4 equal parts are shaded, so the whole is shaded: one whole.",
          ["Count the equal parts: 4.", "Count the shaded parts: 4.", "All of it: circle one whole."], "Frame: “All of it is shaded. It is one whole.”",
          "Fold a strip into 4 and color every part.", "Circling one quarter (sees quarters). Response: “How many parts are shaded? All of them.”",
          tell="“Is part of it shaded, or all of it?”", tools=[FB(4, 4)]),
        N("In this problem we split a rectangle into 4 equal parts.", "★★ Lines must make 4 parts the same size.",
          ["Draw 1 line down the middle.", "Draw 1 line across the middle.", "Check: 4 equal parts.", "Color 1 part."],
          "Frame: “I made 4 equal parts. I colored 1 quarter.”", "Fold a paper rectangle in 2 and in 2 again; copy the folds.",
          "Parts not equal. Response: “Fold it. Do the parts fit on top of each other?”", tell="“Make the 4 parts the same size.”",
          tools=[SH("rectangle"), FB(4)]),
        N("In this problem the small square is 1 quarter of a shape.", "★★★ The whole is 4 of these quarters, so draw 4 squares the same size together.",
          ["The square is 1 quarter.", "The whole has 4 quarters.", "Draw 3 more squares the same size.", "Join them: 2 by 2, or 4 in a row."],
          "Frame: “The whole is 4 quarters.”", "Give 4 paper squares of this size to put together.",
          "Drawing 1 big square around it. Response: “How many quarters make the whole?”", tell="“The whole has 4 parts the same size.”",
          reveals="Builds the whole from a quarter. Skip if overloaded.", tools=[SH("square"), FB(4)]),
        N("In this problem we check Tiny's idea.", "★★★ The 4 parts are not equal, so it is not a quarter.",
          ["Count the parts: 4.", "Are they the same size? No.", "Circle no.", "Circle “not equal”."], "Frame: “Tiny is wrong. The parts are not equal.”",
          "Lay a strip in 4 equal parts above it.", "Agreeing with Tiny. Response: “4 parts, but are they the same size?”",
          tell="“4 parts is not enough. They must be equal.”", reveals="Explains why the parts must be equal. Skip if overloaded.", tools=[FB(4)]),
    ],
    "exit": [
        N("In this problem we color 1 quarter and write it.", "4 equal parts, 1 colored: 1 over 4.", ["Color 1 part.", "Write 1 on top, 4 on the bottom."],
          "Read the question aloud.", "Read aloud. Allow a paper square.", "Writing 4 over 1. Note it; do not correct during the exit ticket.",
          reveals="Recognises and writes 1 quarter.", tools=[FB(4)]),
        N("In this problem the parts are not equal.", "4 parts, not equal: not a quarter.", ["Count the parts: 4.", "Same size? No.", "Circle no."],
          "Read the question aloud.", "Read aloud.", "Circling yes. Note it for tomorrow: equal parts again.", reveals="Insists on equal parts.", tools=[FB(4)]),
    ],
})
finish(L)
