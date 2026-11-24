"""G1 · Recognize a half (W16). Pacing title "Recognise a half": the title is in US spelling, the slug keeps the
pacing-title URL.
Sources: WRM Y2 Summer Block 1 Step 3 teaching slides, worksheet, answers, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Slides → I Do / We Do (the pizza in 2 equal parts: each part is one
half, written 1/2; does this show one half: 3 parts, 2 equal parts, 2 unequal parts; show one half many ways; only one
half of the shape is drawn; split the line in half), worksheet → You Do (tick the pictures with one half shaded, is one
half shaded, color one half, color one half of a square 2 ways, draw a cross halfway along a line, draw the missing
half, Tiny's shaded squares), Guide D exit ticket → Exit (split a shape into 2 equal parts and shade one; 2 unequal
parts: not one half). Only a half: no quarters or thirds. Pictures: defs/_b017.py and defs/_g1_shapes.paper."""
from lessons import BOX
from defs._cc_b1 import big, vis, choices
from defs._cc_b5 import guide, P, finish5, warm_note
from defs._wk14g1 import learn5
from defs._g1_shapes import paper
from defs._b017 import shape, vcuts, hcuts, box, spokes, sector, lrow, hstack, dotline, half_txt, AR, T
import svg

fr = lambda s: f'<p class="frame">{s}</p>'
YN = choices(["Yes", "No"])
GAP = '<span style="display:inline-block;min-width:22mm;border-bottom:1.5px solid #222"></span>'
PART = lambda shape_, parts, equal=True, **kw: dict({"k": "partition", "shape": shape_, "parts": parts, "equal": equal}, **kw)
FC = {"k": "fractioncircles", "den": 2, "shaded": 1}
FB = {"k": "fractionbar", "den": 2, "shaded": 1}
GRID = lambda c=8, r=6: {"k": "grid", "cols": c, "rows": r}
SQ8 = [(0, 0), (4, 0), (4, 2), (0, 2)]


def learn_pic():
    """a circle in 2 equal parts, one shaded, beside a big 1/2 and its words."""
    c = shape("circle", spokes([0, 180]), [sector(180, 360)], size=130)
    b = half_txt(60, 70, 54) + T(150, 50, "1 shaded part", 22, "400", anchor="start") + T(150, 110, "2 equal parts", 22, "400", anchor="start")
    return hstack(c, svg._svg(320, 150, b), gap=30)


L = dict(
    id="G1_Recognise_a_half", warm_h=30, check_h=46,
    tools=["partition", "fractioncircles", "fractionbar", "grid"],
    grade="Grade 1",
    title="Recognize a half",
    slug="g1-recognise-a-half",  # keep the pacing-title URL; title in US spelling
    ican="I can find one half. One half is 1 of 2 equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 3",
    student_intro="In this lesson we will find one half. We split a whole into 2 equal parts. Each part is one half.",
    warm4=[
        dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", strand="Add facts", when="fluency", calc=True),
        dict(q=f'Circle the <b>smaller</b> number.{choices([71, 17])}', a="17", slide="Circle the smaller number: 71 or 17.", strand="Compare", when="last term"),
        dict(q=f'Count in 2s.{fr(f"12, 14, {BOX}")}', a="16", slide="Count in 2s: 12, 14, ___", strand="Count in 2s", when="last month"),
        dict(q='<p class="big">73 − 41 =</p>', a="32", slide="73 − 41 = ___", strand="Subtract", when="last month", calc=True),
    ],
    prereq=[
        dict(q=f'Are the 2 parts equal?{vis(shape("rect", vcuts([.5]), size=60))}{YN}', a="No", slide="Are the 2 parts equal?"),
        dict(q=f'How many equal parts?{vis(shape("circle", spokes([0, 180]), size=70, color="yellow"))}{fr(f"{BOX} parts")}', a="2", slide="How many equal parts?"),
        dict(q=f'Split the square into 2 equal parts.{vis(shape("square", size=70, write=True))}', a="One line through the middle.", slide="Split the square into 2 equal parts."),
    ],
    intro=dict(
        vocab=[("half", "1 of 2 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of a thing")],
        svg=learn_pic(),
        rule="Split the whole into 2 equal parts. Each part is one half. We write one half as 1/2.",
        stem="1 out of 2 equal parts is one half.",
    ),
    ido=[
        dict(prompt="Here is a cake. Complete the sentences.", svg=shape("circle", spokes([0, 180]), [sector(0, 180)], color="yellow", sh="#e98b2a"),
             work=fr(f"There are {BOX} equal parts.") + fr(f"Each part is one {GAP}."), a="2 equal parts. Each part is one half (1/2)."),
        dict(prompt="Does this show one half?", svg=shape("rect", vcuts([1.7/3, 3.4/3]), [box(0, 1.7/3)], size=90), work=YN,
             a="No. There are 3 equal parts, not 2."),
        dict(prompt="Does this show one half?", svg=shape("rect", vcuts([1.15]), [box(1.15, 2)], size=90), work=YN,
             a="No. The 2 parts are not equal."),
    ],
    wedo=[
        dict(prompt="Is one half shaded?", svg=shape("rect", hcuts([.5], 1.7), [box(-1, 3, .5, 2)], size=100), work=YN,
             a="Yes. There are 2 equal parts. 1 part is shaded."),
        dict(prompt="Color one half of the triangle.", svg=shape("triangle", [((.55, 0), (.55, 1))], size=140, write=True),
             a="Color one of the 2 parts (left or right)."),
        dict(prompt="Draw a cross halfway along the line.", svg=dotline(8, unit=44), a="On the middle dot: 4 spaces from each end."),
        dict(prompt="Only one half of the shape is drawn. Draw the other half.",
             svg=paper(8, 6, 30, draw=[dict(p=[(2, 1), (4, 1), (4, 5), (2, 5)], fill="blue")], vline=4),
             a="A rectangle 2 squares wide on the other side of the line: the whole is 4 squares wide and 4 tall."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shapes with one half shaded.",
             svg=lrow([shape("square", vcuts([.5]), [box(.5, 2)], size=80), shape("circle", hcuts([.5], 1), [box(-1, 2, .5, 2)], size=80),
                       shape("triangle", [((-1, .45), (2, .45))], [box(-1, 2, -1, .45)], size=80)], gap=30),
             a="A and B. (C: the 2 parts are not equal.)"),
        dict(stars=1, prompt="Is one half shaded?", svg=shape("rect", vcuts([1.15]), [box(0, 1.15)], size=100, sh="#f6c445"), work=YN,
             a="No. The 2 parts are not equal."),
        dict(stars=1, prompt="Color one half of the circle.", svg=shape("circle", spokes([0, 180]), size=140, write=True),
             a="Color one of the 2 equal parts."),
        dict(stars=2, prompt="Color one half of the square.", svg=shape("square", size=140, write=True),
             a="Split the square into 2 equal parts (down, across or corner to corner). Color 1 part."),
        dict(stars=2, prompt="Sam colored one half like this. Color one half a different way.",
             svg=lrow([shape("square", vcuts([.5]), [box(0, .5)], size=90), shape("square", size=90)], labels=["Sam", "you"], letters=False, gap=50, write=True),
             a="e.g. split across the middle or corner to corner, then color 1 part."),
        dict(stars=2, prompt="Draw a cross halfway along the line.", svg=dotline(10, unit=36), a="On the middle dot: 5 spaces from each end."),
        dict(stars=3, prompt="Only one half of the shape is drawn. Draw the missing half.",
             svg=paper(8, 6, 30, draw=[dict(p=[(4, 1), (1, 1), (1, 2), (3, 2), (3, 5), (4, 5)], fill="green")], vline=4),
             a="A T shape: the top bar 3 squares on each side of the line, the stem 1 square on each side."),
        dict(stars=3, prompt="Tiny says: “One half is not shaded.” Is Tiny right?",
             svg=shape(SQ8, vcuts([1, 2, 3], 2) + hcuts([1], 4), [box(0, 1, 0, 1), box(3, 4, 0, 1), box(1, 3, 1, 2)], size=220, sh="#f6c445"),
             work=YN + fr(f"{BOX} of 8 squares are shaded."), a="No. 4 of the 8 squares are shaded, 4 are not: one half is shaded."),
    ],
    exit=[
        dict(wide=True, prompt="Split the rectangle into 2 equal parts. Color one half.", svg=shape("long", size=150, write=True),
             a="One line through the middle (down or across). 1 part colored."),
        dict(wide=True, prompt="Is one half shaded?", svg=shape("long", vcuts([.9], .8), [box(0, .9)], size=150), work=YN,
             a="No. The 2 parts are not equal."),
    ],
)

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 3 · Recognize a half"
L["guide_url"] = "https://drive.google.com/file/d/11UJgcY60h15rHORgn6xNl9TdwjidyWhP/view"
L["guide"] = guide(
    one="One half is 1 of 2 equal parts of a whole, written 1/2 (the 2: equal parts; the 1: the shaded part): “1 out of 2 equal parts is one half.”",
    dnm="a half needs 2 EQUAL parts. 2 unequal parts are not halves; 3 equal parts are not halves. There is no “bigger half”.",
    model="A paper shape folded into 2 equal parts, one part shaded, then 1/2 written beside it. A line with dots to find the middle.",
    avoid="Quarters and thirds (later). The words numerator and denominator.",
    strands=["add facts", "compare", "count in 2s", "subtract"],
    checks=["Equal or unequal: No.", "Count equal parts: 2.", "Split a square into 2 equal parts."],
    gate="if students judge halves by looks or accept unequal parts, stop. Go back to equal parts (fold and lay one part on the other) before writing 1/2. TA pre-teach: share 10 cubes onto 2 plates.",
    vocab=[("half", "1 of 2 equal parts"), ("equal parts", "parts that are the same size"), ("whole", "all of a thing")],
    words=["“How many equal parts? Is 1 part shaded?”", "“1 out of 2 equal parts: what is that?”",
           "“The 2 tells how many equal parts. The 1 tells how many are shaded.”", "“Are the 2 parts the same size? Then each part is one half.”"],
    routine="Fold it, check it is equal, shade one part, say “1 out of 2 equal parts”, write 1/2.",
    route=["Recall equal parts: fold and check.", "Split a whole into 2 equal parts; each is one half.",
           "Write 1/2: say what the 2 and the 1 mean.", "Is this a half? Equal? 2 parts? 1 shaded?",
           "Show a half many ways; draw the missing half; split a line."],
    ido_watch=["<b>Calls 3 equal parts a half:</b> “A half needs exactly 2 equal parts.”",
               "<b>“The bigger half”:</b> “Halves are equal. Fold it: same size?”"],
    talk="A folds a paper shape into 2 parts. B checks: “equal?” A shades one part and says the stem. Swap.",
    wedo_watch=["<b>Thinks only the left part can be the half:</b> “Either part is one half. They are equal.”",
                "<b>Cross not in the middle:</b> “Count the spaces from each end. Same number?”"],
    stuck="Start with a paper strip folded straight down the middle. Then go back to the picture.",
    indep="Check every student's first ★ problem within 2 minutes. Paper shapes, a ruler and squared paper on every table.",
    skip="Protect: a half is 1 of 2 equal parts; recognize and color one half. Leave the missing half and Tiny's squares until secure.",
    exits=["A rectangle split into 2 equal parts, 1 part colored. Shows: makes one half.",
           "No: the 2 parts are not equal. Shows: judges a half by equal parts."],
    show="Show Tiny's squares. “Is one half shaded? How do you know?” (Yes: 4 of 8 squares; the shaded squares match the white squares.)",
    stems="“There are 2 equal parts.” “1 out of 2 equal parts is one half.” “It is not a half because the parts are not equal.”",
    support="Paper shapes to fold, cubes and 2 paper plates, squared paper, a ruler.",
)
L["warm_guide"] = warm_note(["add facts", "compare", "count in 2s", "subtract"],
                            "Read every box aloud. Allow cubes for box 1, a 100 square for boxes 2 and 3, and grid paper for box 4.")
L["learn_guide"] = learn5(
    ["half", "equal parts", "whole"], "Split the whole into 2 equal parts. Each part is one half: 1/2.",
    say="“I fold the circle. 2 equal parts. I shade 1 part. 1 out of 2 equal parts is one half.”", student="“1 out of 2 equal parts is one half.”",
    tier2="Share 10 cubes onto 2 plates: 5 and 5. Each plate is one half. Then fold a paper circle.",
    watch="“The bigger half.” Response: “Halves are always equal. Fold it to check.”")

finish5(L, {
    "prereq": [
        P("In this problem we check if 2 parts are equal.", "Equal parts are the same size.", ["Look at the 2 parts.", "One part is small. One part is big.", "Circle No."],
          "“Are the 2 parts the same size?”", "“No. The parts are not equal.”", "Gesture: small and big with hands. " + AR("equal parts", "unequal parts"),
          "Cut a paper rectangle the same way. Lay one part on the other.", "Circling Yes (there are 2 parts). Response: “Are they the same size?”",
          [PART("rectangle", 2, equal=False)], stuck="Gate: if this is shaky, go back to equal parts (fold and check) first."),
        P("In this problem we count the equal parts of a circle.", "Count the parts, not the lines.", ["Touch each part.", "Count: 1, 2.", "Write 2."],
          "“How many equal parts?”", "“There are 2 equal parts.”", "Count aloud together. " + AR("equal parts", "circle"),
          "Fold a paper circle in 2.", "Writing 1 (the line). Response: “Count the parts.”",
          [FC, PART("circle", 2)]),
        P("In this problem we split a square into 2 equal parts.", "A line through the middle makes 2 equal parts.", ["Find the middle of the top side.", "Draw a line down.", "Fold to check."],
          "“Where is the middle?”", "“There are 2 equal parts.”", "Model the fold. " + AR("split", "square"),
          "Fold a paper square first.", "A line near the edge. Response: “Fold it. Do the parts match?”",
          [PART("square", 2, dir="vertical")]),
    ],
    "ido": [
        P("In this problem we name the parts of a cake.", "2 equal parts: each part is one half.",
          ["Count the equal parts: 2.", "Say: “Each part is one half.”", "Write 2. Write “half”.", "Show 1/2: 2 equal parts, 1 shaded."],
          "“The whole is split into 2 equal parts. Each part is one half.”", "“1 out of 2 equal parts is one half.”",
          "Write “half” and 1/2 on the board. " + AR("half", "equal parts", "whole"),
          "Fold a paper circle. Shade 1 part.", "Writing 1 for the equal parts. Response: “Count all the parts: 2.”",
          [FC, PART("circle", 2, shaded=1)]),
        P("In this problem we check if a shape shows one half.", "A half needs exactly 2 equal parts.",
          ["Count the equal parts: 3.", "A half needs 2 equal parts.", "3 is not 2. Circle No."],
          "“How many equal parts? Is it 2?”", "“No. There are 3 equal parts, not 2.”",
          "Hold up 2 fingers, then 3. " + AR("half", "equal parts"),
          "Fold a paper strip in 3, then in 2. Compare.", "Circling Yes (1 part is shaded). Response: “Count the parts. Is it 2?”",
          [PART("rectangle", 3, shaded=1), FB]),
        P("In this problem we check if 2 parts show one half.", "2 parts are not enough. They must be equal.",
          ["Count the parts: 2.", "Lay one part on the other. They do not match.", "Not equal. Circle No."],
          "“Are the 2 parts equal?”", "“It is not a half because the parts are not equal.”",
          "Frame on the board. " + AR("half", "unequal parts"),
          "Cut a paper strip into 2 unequal parts. Lay them together.", "Circling Yes (2 parts). Response: “Are they the same size?”",
          [PART("rectangle", 2, equal=False, shaded=1)]),
    ],
    "wedo": [
        P("In this problem we check if one half is shaded.", "2 equal parts, 1 shaded: one half.",
          ["Count the parts: 2.", "Check: the parts are equal.", "1 part is shaded. Circle Yes."],
          "“2 equal parts? 1 shaded?”", "“Yes. 1 out of 2 equal parts is one half.”",
          "Partners: A counts, B checks equal. " + AR("half", "equal parts"),
          "Fold a paper rectangle across. Shade the bottom.", "Circling No (it is the bottom). Response: “Top or bottom, it is still 1 of 2 equal parts.”",
          [PART("rectangle", 2, dir="horizontal", shaded=1), FB]),
        P("In this problem we color one half of a triangle.", "Either part can be the half.",
          ["Check: the line makes 2 equal parts.", "Color 1 part only.", "Say: “1 out of 2 equal parts.”"],
          "“Which part will you color?”", "“I colored one half.”",
          "Model coloring one part. " + AR("half", "triangle"),
          "Fold a paper triangle. Color one side.", "Coloring both parts. Response: “One half is 1 part.”",
          [PART("triangle", 2, shaded=1)]),
        P("In this problem we find the middle of a line.", "Halfway: the same number of spaces from each end.",
          ["Count the spaces: 8.", "Count 4 from one end.", "Check: 4 from the other end. Draw a cross."],
          "“Count the spaces from each end. Same number?”", "“The cross is halfway. 4 spaces and 4 spaces.”",
          "Gesture: two hands, same distance. " + AR("middle", "line"),
          "Fold a paper strip of 8 squares in half.", "A cross on dot 4 (counting dots). Response: “Count the spaces, not the dots.”",
          [{"k": "numberline", "from": 0, "to": 8, "marks": [{"at": 4, "show": "?"}], "answer": 4}, GRID(8, 1)]),
        P("In this problem we draw the other half of a shape.", "The other half is the same size, on the other side of the line.",
          ["Count the squares from the line: 2.", "Count 2 squares on the other side.", "Draw the top, side and bottom."],
          "“How many squares from the line?”", "“The other half is 2 squares wide.”",
          "Count aloud, finger on each square. " + AR("half", "line"),
          "Use the mirror and symmetry tool first.", "Drawing it 1 square wide. Response: “Count the squares again: 2.”",
          [{"k": "symmetry", "cols": 8, "rows": 6, "cells": [[2, 1], [3, 1], [2, 2], [3, 2], [2, 3], [3, 3], [2, 4], [3, 4]]}, GRID()]),
    ],
    "youdo": [
        P("In this problem we find the shapes with one half shaded.", "★ 2 equal parts, 1 shaded.",
          ["Look at A: 2 equal parts, 1 shaded.", "Look at B: 2 equal parts, 1 shaded.", "Look at C: the parts are not equal.", "Circle A and B."],
          "“2 equal parts? 1 shaded?”", "“A shows one half. C does not.”",
          "Point to each shape. Say “equal” or “not equal”. " + AR("half", "equal parts"),
          "Give paper copies to fold and check.", "Circling C. Response: “Are the 2 parts of C the same size?”",
          [PART("square", 2, shaded=1), PART("triangle", 2, equal=False, shaded=1)], tell="“Check the parts are equal first.”"),
        P("In this problem we check if one half is shaded.", "★ The shaded part is bigger. The parts are not equal.",
          ["Count the parts: 2.", "Check: the parts are not the same size.", "Circle No."],
          "“Are the parts equal?”", "“It is not a half because the parts are not equal.”",
          "Frame on the board. " + AR("half", "unequal parts"),
          "Lay a paper copy of each part on top of the other.", "Circling Yes (2 parts). Response: “Same size?”",
          [PART("rectangle", 2, equal=False, shaded=1)], tell="“2 parts is not enough. They must be equal.”"),
        P("In this problem we color one half of a circle.", "★ Color 1 of the 2 equal parts.",
          ["Check: 2 equal parts.", "Color 1 part.", "Say: “1 out of 2 equal parts.”"],
          "“How many parts will you color?”", "“I colored one half.”",
          "Model on the board. " + AR("half", "circle"),
          "Fold a paper circle. Color one side.", "Coloring both parts. Response: “One half is 1 part.”",
          [FC], tell="“Color 1 part only.”"),
        P("In this problem we color one half of a square.", "★★ First split it into 2 equal parts. Then color 1.",
          ["Draw a line through the middle.", "Check: 2 equal parts.", "Color 1 part."],
          "“Split it first. Then color.”", "“There are 2 equal parts. I colored one half.”",
          "Model the fold. " + AR("half", "split", "square"),
          "Fold a paper square first. Draw on the fold.", "Coloring a small corner. Response: “Split it into 2 equal parts first.”",
          [PART("square", 2, dir="vertical", shaded=1)], tell="“Draw the line through the middle first.”"),
        P("In this problem we color one half a different way.", "★★ There are many ways to show one half.",
          ["Look: Sam split the square down.", "Split yours across, or corner to corner.", "Color 1 part."],
          "“Can you show one half a different way?”", "“I split it across. I colored one half.”",
          "Model 2 ways on the board. " + AR("half", "different"),
          "Fold paper squares in different ways.", "Copying Sam's way. Response: “Turn your line. Try across.”",
          [PART("square", 2, dir="horizontal", shaded=1), PART("square", 2, dir="vertical", shaded=1)], tell="“Your line must go a different way from Sam's.”"),
        P("In this problem we find the middle of a line.", "★★ Halfway: the same number of spaces from each end.",
          ["Count the spaces: 10.", "Count 5 from one end.", "Check: 5 from the other end. Draw a cross."],
          "“Count from each end.”", "“The cross is halfway. 5 spaces and 5 spaces.”",
          "Count aloud. " + AR("middle", "line"),
          "Fold a paper strip of 10 squares in half.", "A cross on dot 5 from the left (4 spaces). Response: “Count the spaces, not the dots.”",
          [{"k": "numberline", "from": 0, "to": 10, "marks": [{"at": 5, "show": "?"}], "answer": 5}], tell="“Count the spaces between the dots.”"),
        P("In this problem we draw the missing half of a shape.", "★★★ Count the squares from the line for each side.",
          ["Top: 3 squares from the line. Draw 3.", "Stem: 1 square from the line. Draw 1.", "Join the sides. Check both halves match."],
          "“How many squares from the line?”", "“The top is 3 squares. The stem is 1 square.”",
          "Count aloud, finger on each square. " + AR("half", "square"),
          "Use the mirror and symmetry tool. Do the top first.", "Making the top 2 squares. Response: “Count the top again from the line.”",
          [{"k": "symmetry", "cols": 8, "rows": 6, "cells": [[1, 1], [2, 1], [3, 1], [3, 2], [3, 3], [3, 4]]}, GRID()],
          tell="“Count each part from the line.”", reveals="Completes one half to make the whole. Skip if overloaded."),
        P("In this problem we check Tiny's idea.", "★★★ The shaded squares are in different places. Count them.",
          ["Count all the squares: 8.", "Count the shaded squares: 4.", "4 shaded, 4 not: equal. Tiny is wrong."],
          "“How many squares are shaded? How many are not?”", "“Tiny is wrong. 4 of 8 squares are shaded. That is one half.”",
          "Frame on the board. " + AR("half", "count"),
          "Cut out the 4 shaded squares. Lay them on the white squares.", "Agreeing with Tiny (not one piece). Response: “Count the shaded and the white. Same?”",
          [GRID(4, 2), PART("rectangle", 2, shaded=1)], tell="“Count the shaded squares and the white squares.”", reveals="Knows a half by equal amount, not one piece. Skip if overloaded."),
    ],
    "exit": [
        P("In this problem we make one half.", "Split into 2 equal parts. Color 1 part.",
          ["Draw a line through the middle.", "Check: 2 equal parts.", "Color 1 part."],
          "“Split it. Then color one half.”", "“1 out of 2 equal parts is one half.”",
          "Read the prompt aloud. " + AR("half", "split"), "Read aloud. Allow a paper rectangle to fold.",
          "A line near the edge. Response: note it; tomorrow fold first.",
          [PART("rectangle", 2, dir="vertical", shaded=1)], reveals="2 equal parts, 1 colored. Makes one half."),
        P("In this problem we check if one half is shaded.", "The parts are not equal, so it is not one half.",
          ["Count the parts: 2.", "Check: not the same size.", "Circle No."],
          "“Is one half shaded?”", "“It is not a half because the parts are not equal.”",
          "Read the prompt aloud. " + AR("half", "unequal parts"), "Read aloud. Forced choice.",
          "Circling Yes. Response: note it; tomorrow lay the parts on top of each other.",
          [PART("rectangle", 2, equal=False, shaded=1)], reveals="No. Judges a half by equal parts."),
    ],
})
