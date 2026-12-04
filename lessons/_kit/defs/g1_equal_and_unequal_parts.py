"""Grade 1 · Equal and unequal parts.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach,
TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: plates of sweets, shapes split
into equal and unequal parts (squares, rectangles, circles, a triangle, a pentagon) and blank shapes to split, big and
uncluttered for SPED / ELL Grade 1 students. No fraction words yet (next steps). Year build yb18 (24 Nov)."""
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, choices, wq, Wm, calc, nc, W,
                        towers, plates, rect_parts, square_grid, square_x, circle_parts, tri4, poly_parts, blank, labeled,
                        pencils, nl100, obj_rows)
from lessons import yes_no
import svg
from defs._g2_numberline import nl as NL

YN = pick("equal", "unequal")

WARM4 = [
    calc("9 + 4 =", "13", "Addition", "fluency"),
    Wm(wq("Circle the <b>longer</b> pencil.", pencils(150, 230)), "the bottom pencil", "Circle the longer pencil.", "Length", "last term"),
    Wm(wq("Write the number.") + fr("40 + 3 = {B}"), "43", "Write the number: 40 + 3 = ___", "Place value", "last month"),
    Wm(wq("Write the number the arrow is on.", nl100(40), "{B}"), "40", "Write the number the arrow is on.", "Number line", "last week"),
]

L = dict(
    id="G1_Equal_and_unequal_parts", warm_h=30, check_h=46,
    tools=["shapes2d", "equalgroups", "counters", "grid"],
    grade="Grade 1",
    title="Equal and unequal parts",
    ican="I can tell if a shape has equal parts.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 2",
    prereq=[
        dict(q=wq("Are the groups equal? Circle yes or no.", plates([3, 3, 3], per=2, s=34), None) + yes_no(), a="yes (3 on each plate)", slide="Are the groups equal? Circle yes or no."),
        dict(q=wq("Count the candies on each plate.", plates([4, 4], per=2, s=34), "{B}"), a="4", slide="Count the candies on each plate."),
        dict(q=wq("Circle the 2 towers that are equal.", towers(3, 5, 3)), a="the 1st and 3rd towers (3 cubes each)", slide="Circle the 2 towers that are equal."),
    ],
    intro=dict(
        vocab=[("equal parts", "parts that are the same size"), ("unequal parts", "parts that are not the same size"), ("whole", "all of the shape")],
        svg=labeled([square_grid(2, 2), rect_parts([1, 2, 1])]),
        rule="Equal parts are the same size. Fold or lay one part on another to check. A has 4 equal parts. B has unequal parts.",
        stem="There are ___ equal parts. The parts are unequal because they are not the same size.",
    ),
    ido=[
        dict(prompt="1. Count the groups. 2. Count the candies in each group.", svg=plates([3, 3, 3, 3], kind="sweet", per=2, s=40),
             work=frs("{S} groups", "{S} in each"), a="4 equal groups. 3 in each group.",
             notes="Count each plate: 3, 3, 3, 3. Every group has 3, so the groups are equal. Say: “There are 4 equal groups.”"),
        dict(prompt="1. Circle equal or unequal. 2. Count the parts.", svg=square_grid(2, 2, shaded=(0,)),
             work=fr(YN) + fr("{S} parts"), a="Equal. 4 equal parts.",
             notes="Lay the shaded part on each other part: it fits every time. The parts are equal. There are 4 equal parts."),
        dict(prompt="Circle equal or unequal.", svg=rect_parts([1, 1, 2]),
             work=fr(YN), a="Unequal. The last part is bigger.",
             notes="Lay the first part on the last part: it does not fit. The parts are not the same size. They are unequal."),
    ],
    wedo=[
        dict(multistep=False, prompt="1. Draw 12 counters in 2 equal groups. 2. Write how many in each.", svg=W(svg._svg(440, 190, "".join(f'<circle cx="{110 + 220*i}" cy="95" r="88" fill="#f4f4f4" stroke="#222" stroke-width="3"/>' for i in range(2)))),
             work=fr("{S} in each"), a="6 in each group (6 and 6).",
             notes="Share the 12 counters one at a time: one for this plate, one for that plate. Each plate gets 6."),
        dict(prompt="Circle equal or unequal.", svg=square_x(shaded=(0,)),
             work=fr(YN), a="Equal. 4 equal parts.",
             notes="The parts are triangles, not squares. Fold on the lines: every triangle fits on the others. Equal."),
        dict(prompt="Count the equal parts.", svg=circle_parts([120, 120, 120]),
             work=fr("{S} parts"), a="3 equal parts.",
             notes="Check the parts are equal first: they are the same size. Count them: 1, 2, 3. There are 3 equal parts."),
        dict(prompt="Draw 1 line. Split the rectangle into 2 equal parts.", svg=blank("rect", s=90),
             a="One line down the middle, across the middle, or corner to corner.",
             notes="Ask for a second way: down the middle, across the middle or corner to corner. Each makes 2 equal parts."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the shapes with equal parts.", svg=labeled([rect_parts([1, 1], w=170, h=120), rect_parts([1, 3], w=170, h=120), circle_parts([90, 90, 90, 90], r=62)]),
             a="A and C"),
        dict(stars=1, prompt="Count the equal parts.", svg=rect_parts([1, 1], shaded=(0,), w=200, h=100), work=fr("{S} parts"), a="2"),
        dict(stars=1, prompt="Count the equal parts.", svg=poly_parts(5), work=fr("{S} parts"), a="5"),
        dict(stars=2, prompt="1. Count the groups. 2. Count the candies in each group.", svg=plates([2, 2, 2], kind="sweet", per=1, s=40), work=frs("{S} groups", "{S} in each"), a="3 equal groups. Each group has 2."),
        dict(stars=2, prompt="Circle the shape with equal parts.", svg=labeled([circle_parts([150, 90, 120], r=50), circle_parts([90, 90, 90, 90], r=50), circle_parts([200, 160], r=50)]),
             a="B"),
        dict(stars=2, prompt="The bread is cut into 3 parts. Circle equal or unequal.", svg=rect_parts([3, 1, 2], w=260, h=70), work=fr(YN),
             a="Unequal. The parts are not the same size."),
        dict(stars=3, prompt="Draw lines. Split the square into 2 parts that are <b>not</b> equal.", svg=blank("square", s=110),
             a="Any line that makes 2 parts of different sizes (not through the middle)."),
        dict(stars=3, prompt="Tiny says: “The groups look different, so they are unequal.” Is Tiny right? Circle Yes or No.", svg=svg.side_by_side(plates([4], kind="sweet", per=2, s=40), plates([4], kind="sweet", per=4, s=40), gap=30),
             work=yes_no() + fr("{S} in each"), a="No. Each group has 4. The groups are equal."),
    ],
    exit=[
        dict(wide=True, prompt="Draw 1 line. Split the square into 2 equal parts.", svg=blank("square", s=70), a="A line down the middle, across the middle or corner to corner."),
        dict(wide=True, prompt="Circle equal or unequal.", svg=rect_parts([1, 3, 2], w=240, h=60), work=fr(YN), a="Unequal. The parts are different sizes."),
    ],
)
L["student_intro"] = "In this lesson we will find equal parts. Equal parts are the same size. We check by folding or laying one part on another."
finish_warm(L, WARM4, "Count on from 9 with fingers; lay real pencils side by side; build 4 rods and 3 cubes; count in 10s along the line to the arrow.")

# ---------- Guide D (Y2 Sum B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 2 · Equal and unequal parts"
L["guide_url"] = "https://drive.google.com/file/d/1pkiPMM0oT-NX38zM_wx7irvV650h5otl/view"
L["guide"] = guide(
    one="A whole is split into equal parts only when every part is the same size. We test by folding or laying one part on another, not by looks: “There are ___ equal parts.” “The parts are unequal because ___.”",
    dnm="judge by size, not by looks. Parts can be a different shape and still be equal (the triangles in the square).",
    model="A paper shape folded and laid on itself; one part slid onto each other part to check.",
    avoid="Fraction words (half, quarter) and 1/2: they come in the next steps. Calling parts equal just because there are several.",
    strands=["addition (fluency)", "length (last term)", "place value (last month)", "number line (last week)"],
    checks=["3, 3, 3 on the plates: equal groups.", "4 on each plate.", "2 towers of 3 are equal."],
    gate="if equal groups is not secure, stay with groups (plates and counters) before parts of shapes. Run the instructional assistant pre-teach.",
    vocab=[("equal parts", "the same size"), ("unequal parts", "not the same size"), ("whole", "all of the shape")],
    words=["“Are the parts equal or unequal? How do you know?”", "“Does this part fit exactly on that part?”",
           "“They look different. Are they the same size?”", "“Split it into 2 equal parts. Show me another way.”"],
    routine="Fold it, lay it on, say “equal” or “unequal”, complete the sentence.",
    route=["Equal groups: count each group.", "Parts of a shape: “Equal parts?”", "Test: lay one part on each other part.",
           "Equal parts can look different (triangles in a square).", "Make 2 equal parts, more than one way."],
    ido_watch=["<b>Judges by looks:</b> “Lay one part on the other. Does it fit?”", "<b>Counts parts without checking size:</b> “Are they the same size first?”"],
    talk="Partner A points to 2 parts and asks “Same size?” Partner B checks by folding and says “equal” or “unequal”. Swap.",
    wedo_watch=["<b>Calls the 4 triangles unequal:</b> fold the paper square on its diagonals; the triangles cover each other.",
                "<b>Draws a line that is not in the middle:</b> fold the paper rectangle; draw on the fold."],
    stuck="Start with a paper rectangle folded down the middle: 2 parts that match. Then go back to the sheet.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper shapes, scissors and counters on the tables. Read each question aloud.",
    skip="Protect: look, test by folding, say equal or unequal. Leave the ★★★ problems until the fold test is secure.",
    exits=["Splits the square into 2 equal parts (any of 4 lines).", "Unequal: the parts are different sizes."],
    show="Show a rectangle split into 4 parts of different widths. “Equal or unequal? How do you know?” (Unequal: the parts are not the same size.)",
    stems="“There are ___ equal parts.” “The parts are unequal because they are not the same size.” “They are equal because each part is the same size.”",
    support="Paper squares, rectangles and circles to fold, scissors, counters and plates on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal parts, unequal parts, whole.",
                      point="Equal parts are the same size. We check by laying one part on another: if it fits exactly, they are equal.",
                      ell="Pre-teach 3 words with paper: fold a square (equal parts), tear a strip unevenly (unequal parts), hold it all up (whole).",
                      student="“There are 4 equal parts.” “The parts are unequal.” Rehearse: choral, partner, on your own.",
                      tier2="Fold real paper shapes before looking at pictures. Keep the folded shape on the desk.")

T_SQ = {"k": "shapes2d", "shape": "square"}
T_RE = {"k": "shapes2d", "shape": "rectangle"}
T_CI = {"k": "shapes2d", "shape": "circle"}
attach(L, {
    "prereq": [
        N("In this problem we check if the groups are equal.", "Groups are equal when each group has the same number.",
          ["Count each plate: 3, 3, 3.", "All the same? Yes.", "Circle yes."], "Frame: “The groups are equal. Each has 3.”",
          "Put real counters on 3 paper plates.", "Circling no because the candies are in different places. Response: “Count each plate. Same number?”",
          tools=[{"k": "equalgroups", "groups": 3, "each": 3, "item": "sweets"}]),
        N("In this problem we count how many on each plate.", "Equal groups have the same number in each group.",
          ["Count the first plate: 4.", "Count the second plate: 4.", "Write 4."], "Frame: “There are 4 on each plate.”",
          "Touch each sweet once.", "Writing 8 (all of them). Response: “How many on ONE plate?”",
          tools=[{"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}]),
        N("In this problem we find 2 towers that are equal.", "Equal means the same: the same number of cubes.",
          ["Count each tower: 3, 5, 3.", "Find 2 the same: 3 and 3.", "Circle them."], "Hands level for “equal”.",
          "Build the towers with real cubes and stand them together.", "Circling the tallest tower. Response: “Equal means the same. Which 2 are the same?”",
          stuck="Gate: if “equal” is not secure, run the instructional assistant pre-teach before the lesson.", tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "green"}, {"name": "B", "len": 5, "color": "yellow"}, {"name": "C", "len": 3, "color": "blue"}], "unit": "cubes", "units": True}]),
    ],
    "ido": [
        N("In this problem we check if 4 plates are equal groups.", "Each plate has 3, so every group is the same: equal groups.",
          ["Count each plate: 3, 3, 3, 3.", "All the same, so equal.", "Write 4 groups.", "Write 3 in each group."],
          "Point to each plate as you say “group”.", "Give 4 paper plates and 12 counters to copy the picture.",
          "Writing 12 for “in each group”. Response: “Count ONE plate.”", say="“There are 4 equal groups. There are 3 in each group.”",
          student="“There are 4 equal groups.”", tools=[{"k": "equalgroups", "groups": 4, "each": 3, "item": "sweets"}]),
        N("In this problem we check the parts of a square.", "Each part fits exactly on every other part, so the 4 parts are equal.",
          ["Look at the shaded part.", "Lay it on each other part: it fits.", "Circle equal.", "Count the parts: 4."],
          "Do the fold with a paper square: fold in half, then in half again.", "Fold a real paper square into 4 and open it.",
          "Saying “4 parts” without checking size. Response: “Same size? Check first.”", student="“There are 4 equal parts.”",
          tools=[T_SQ, {"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "grid", "cols": 2, "rows": 2}]),
        N("In this problem we check the parts of a rectangle.", "The last part is bigger, so the parts are not the same size: unequal.",
          ["Lay the first part on the last part.", "It does not fit: the last part is bigger.", "Circle unequal."],
          "Frame: “The parts are unequal because they are not the same size.”", "Cut the 3 strips from paper and lay them on top of each other.",
          "Saying equal because there are 3 parts. Response: “Do all the parts fit on each other?”",
          student="“The parts are unequal.”", tools=[T_RE, {"k": "grid", "cols": 4, "rows": 2}]),
    ],
    "wedo": [
        N("In this problem we share 12 counters into 2 equal groups.", "Sharing one at a time keeps the groups equal: 6 and 6.",
          ["Take 12 counters.", "Give 1 to each plate, again and again.", "Count each plate: 6.", "Write 6."],
          "Say “one for you, one for you” as you share.", "Give 12 real counters and 2 paper plates.",
          "Putting 7 and 5. Response: “Count each plate. Are they the same?”", tools=[{"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}, {"k": "counters", "n": 12}]),
        N("In this problem the parts are triangles.", "The parts are triangles, not squares, but each one fits on the others: they are equal.",
          ["Fold a paper square on both diagonals.", "Lay one triangle on another: it fits.", "Circle equal."],
          "Frame: “They are equal even though they are triangles.”", "Fold a real paper square corner to corner, twice.",
          "Circling unequal because the parts are triangles. Response: “Fold it. Do they fit?”", tools=[T_SQ]),
        N("In this problem we count the equal parts of a circle.", "The 3 parts are the same size, so the circle has 3 equal parts: check the size first, then count.",
          ["Are the parts the same size? Yes.", "Count the parts: 1, 2, 3.", "Write 3."], "Frame: “There are 3 equal parts.”",
          "Give a paper circle cut into 3 equal parts to lay on each other.", "Writing 4 (counting a line). Response: “Count the parts, not the lines.”",
          tools=[T_CI]),
        N("In this problem we split a rectangle into 2 equal parts.", "One line through the middle makes 2 equal parts. There is more than one way.",
          ["Fold a paper rectangle in half.", "Open it: the fold is the middle.", "Draw 1 line on the middle.", "Find another way."],
          "Frame: “I split it into 2 equal parts.”", "Fold paper first; draw on the fold.",
          "Drawing the line near one end. Response: “Fold it. Do the 2 parts fit?”", tools=[T_RE, {"k": "grid", "cols": 4, "rows": 2}, {"k": "fractionbar", "den": 2}]),
    ],
    "youdo": [
        N("In this problem we find shapes with equal parts.", "Equal parts are the same size. B has a small part and a big part.",
          ["Look at A. Same size? Yes.", "Look at B. Same size? No.", "Look at C. Same size? Yes.", "Circle A and C."],
          "Say “equal” or “unequal” for each shape.", "Cover 2 shapes; check one at a time.",
          "Circling B. Response: “Lay one part of B on the other. Does it fit?”", tell="“Check every part is the same size.”",
          tools=[T_RE, T_CI, {"k": "fractionbar", "den": 2}]),
        N("In this problem we count equal parts.", "The rectangle is split into 2 parts of the same size.",
          ["Check the parts are the same size.", "Count the parts: 2.", "Write 2."], "Frame: “There are 2 equal parts.”",
          "Fold a paper rectangle in half.", "Writing 1 (only the shaded part). Response: “Count all the parts.”",
          tell="“Count all the parts, shaded or not.”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}]),
        N("In this problem the shape has 5 parts.", "Every part is the same size, so there are 5 equal parts.",
          ["Check the parts are the same size.", "Count the parts: 1, 2, 3, 4, 5.", "Write 5."], "Frame: “There are 5 equal parts.”",
          "Put a counter on each part as you count.", "Counting a part twice. Response: “Put a counter on each part.”",
          tell="“Start at the top part. Go round.”", tools=[{"k": "shapes2d", "shape": "pentagon"}]),
        N("In this problem we describe equal groups.", "3 plates with 2 on each: 3 equal groups of 2.",
          ["Count the plates: 3.", "Count each plate: 2, 2, 2.", "Write 3, then 2."], "Frame: “There are 3 equal groups. Each group has 2.”",
          "Copy the picture with plates and counters.", "Writing 6 for “each group has”. Response: “Count ONE plate.”",
          tell="“First count the groups. Then count one group.”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "item": "sweets"}]),
        N("In this problem we find the circle with equal parts.", "Only B has 4 parts that are all the same size.",
          ["Look at each circle.", "Are the parts the same size?", "Only B: circle it."], "Frame: “B has equal parts.”",
          "Lay a paper quarter circle on each part.", "Circling A because it has 3 parts. Response: “Same size? Check.”",
          tell="“Look at the size, not how many parts.”", tools=[T_CI]),
        N("In this problem we check the parts of the bread.", "The 3 pieces are different lengths, so the parts are unequal.",
          ["Look at each piece.", "Are they the same length? No.", "Circle unequal."], "Frame: “The parts are unequal because they are not the same size.”",
          "Cut 3 paper strips of these sizes and lay them together.", "Circling equal because there are 3 pieces. Response: “Same size? Line them up.”",
          tell="“Compare the size of each piece.”", tools=[T_RE, {"k": "grid", "cols": 6, "rows": 1}]),
        N("In this problem we make 2 parts that are not equal.", "A line away from the middle makes 1 big part and 1 small part.",
          ["Draw 1 line, not on the middle.", "Check: is one part bigger?", "Yes: the parts are unequal."], "Frame: “The parts are unequal.”",
          "Fold a paper square NOT in half and open it.", "Drawing a line on the middle (equal). Response: “Do the parts fit? Make one bigger.”",
          tell="“Make one part big and one part small.”", reveals="Can make unequal parts on purpose. Skip if overloaded.", tools=[T_SQ, {"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we check Tiny's idea.", "The candies are in different places, but each plate has 4: the groups are equal.",
          ["Count the first plate: 4.", "Count the second plate: 4.", "Same number: equal.", "Circle no."],
          "Frame: “Tiny is wrong. Each group has 4.”", "Move the candies into the same shape to see they match.",
          "Agreeing with Tiny. Response: “Count each plate. Is it the same number?”", tell="“Count. Do not judge by looks.”",
          reveals="Judges equal by amount, not looks. Skip if overloaded.", tools=[{"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}]),
    ],
    "exit": [
        N("In this problem we split a square into 2 equal parts.", "One line through the middle makes 2 equal parts.",
          ["Find the middle.", "Draw 1 line.", "Check the parts are the same size."], "Read the question aloud.",
          "Read aloud; allow a paper square to fold.", "A line away from the middle. Note it; do not correct during the exit ticket.",
          reveals="Can make 2 equal parts (down, across or corner to corner).", tools=[T_SQ, {"k": "grid", "cols": 4, "rows": 4}]),
        N("In this problem we say if the parts are equal.", "The parts are different sizes, so they are unequal.",
          ["Look at each part.", "Same size? No.", "Circle unequal."], "Read the question aloud.",
          "Read aloud.", "Circling equal. Note it for tomorrow.", reveals="Judges parts by size.", tools=[T_RE, {"k": "grid", "cols": 6, "rows": 1}]),
    ],
})

# ---------- Visual / concrete support cards (Tim, 26 Nov): one per problem, pre-loaded tools ----------
from lessons import _gd
def _s(concrete, visual, say, tools): return dict(concrete=concrete, visual=visual, say=say, tools=tools)
_EG = lambda g, e, item="sweets": {"k": "equalgroups", "groups": g, "each": e, "item": item}
_SUP = {
 "prereq": [
  _s(["Put 3 paper plates out.", "Put 3 counters on each plate.", "Count each plate: 3, 3, 3. All the same."],
     ["Draw 3 circles.", "Draw 3 dots in each. Write 3 under each."], "“Same number on every plate: equal groups.”", [_EG(3, 3)]),
  _s(["Put 4 counters on each of 2 plates.", "Touch and count ONE plate: 4."],
     ["Draw 2 circles with 4 dots each.", "Write 4 under one circle."], "“How many on one plate? 4.”", [_EG(2, 4), {"k": "counters", "n": 8, "rows": 4}]),
  _s(["Build towers of 3, 5 and 3 cubes.", "Stand them side by side.", "Find the 2 that are the same height."],
     ["Draw the 3 towers on squared paper.", "Write 3, 5, 3 under them."], "“Equal means the same: 3 and 3.”",
     [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "green"}, {"name": "B", "len": 5, "color": "yellow"}, {"name": "C", "len": 3, "color": "blue"}], "unit": "cubes", "units": True}]),
 ],
 "ido": [
  _s(["Put 4 paper plates out.", "Share 12 counters: 3 on each.", "Count each plate: 3, 3, 3, 3."],
     ["Draw 4 circles.", "Draw 3 dots in each. Write 3 under each."], "“4 groups, 3 in each. Same number: equal.”", [_EG(4, 3), {"k": "counters", "n": 12, "rows": 3}]),
  _s(["Fold a paper square in half, then in half again.", "Open it: 4 parts.", "Cut 1 part out. Lay it on the others: it fits."],
     ["Draw a square on grid paper, 2 by 2.", "Shade 1 part. Count 4 same-size parts."], "“It fits on every part, so the parts are equal.”",
     [{"k": "grid", "cols": 2, "rows": 2}, {"k": "fractionbar", "den": 4, "shaded": 1}]),
  _s(["Cut a paper strip 4 squares long into 1, 1 and 2 squares.", "Lay a small part on the big part.", "It does not cover it: unequal."],
     ["Draw a 4-square strip on grid paper.", "Split it 1, 1, 2. Count squares in each part."], "“The last part has 2 squares. The others have 1. Not the same size.”",
     [{"k": "grid", "cols": 4, "rows": 1}, T_RE]),
 ],
 "wedo": [
  _s(["Take 12 counters and 2 plates.", "Give 1 to each plate, again and again.", "Count each plate: 6 and 6."],
     ["Draw 2 circles.", "Draw dots 1 at a time in each, to 12.", "Count: 6 in each."], "“One for you, one for you. Same number: equal.”", [_EG(2, 6, "counters"), {"k": "counters", "n": 12, "rows": 6}]),
  _s(["Fold a paper square corner to corner, both ways.", "Open it: 4 triangles.", "Cut 1 out. Lay it on each other triangle: it fits."],
     ["Draw a square with both corner-to-corner lines.", "Shade 1 triangle. Trace it and turn it on the others."], "“They are triangles, but they fit: equal parts.”",
     [T_SQ, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}]),
  _s(["Take a paper circle cut into 3 same-size parts.", "Lay the parts on top of each other: they match.", "Count the parts: 3."],
     ["Draw a circle split into 3 like the picture.", "Put a dot in each part. Count the dots: 3."], "“Same size first. Then count: 3 equal parts.”",
     [T_CI, {"k": "fractionbar", "den": 3}]),
  _s(["Fold a paper rectangle in half.", "Open it and draw on the fold.", "Fold it a new way. Draw again."],
     ["Draw a 4 by 2 rectangle on grid paper.", "Draw 1 line after 2 squares.", "Count: 4 squares each side."], "“Each part has the same number of squares: equal.”",
     [{"k": "grid", "cols": 4, "rows": 2}, {"k": "fractionbar", "den": 2}]),
 ],
 "youdo": [
  _s(["Cut paper shapes like A, B and C.", "Fold each on its lines.", "Do the parts fit? A yes, B no, C yes."],
     ["Draw each shape on grid paper.", "Count the squares in each part."], "“Same size? Then equal.”", [T_RE, T_CI, {"k": "fractionbar", "den": 2}]),
  _s(["Fold a paper rectangle in half.", "Open it. Count the parts: 2."],
     ["Draw a rectangle split in the middle.", "Put a dot in each part. Count: 2."], "“Count all the parts, shaded or not.”", [{"k": "fractionbar", "den": 2, "shaded": 1}]),
  _s(["Give a paper pentagon cut into 5 parts.", "Lay the parts on each other: they match.", "Put a counter on each part: 5."],
     ["Draw a dot in each part of the picture.", "Count the dots: 5."], "“1 counter on each part. 5 parts, all the same size.”", [{"k": "shapes2d", "shape": "pentagon"}, {"k": "counters", "n": 5}]),
  _s(["Put 3 plates out.", "Put 2 counters on each plate.", "Count the plates: 3. Count one plate: 2."],
     ["Draw 3 circles with 2 dots each.", "Write 3 groups, 2 in each."], "“3 groups. 2 in each group.”", [_EG(3, 2), {"k": "counters", "n": 6, "rows": 2}]),
  _s(["Cut 3 paper circles into parts like A, B and C.", "Lay the parts of each on top of each other.", "Only B's 4 parts all match."],
     ["Draw circles A, B and C.", "Color one part of each. Is it the same as the others?"], "“Look at the size, not how many parts.”", [T_CI, {"k": "fractionbar", "den": 4}]),
  _s(["Cut a paper strip into 3, 1 and 2 squares long.", "Line the pieces up.", "They are different lengths: unequal."],
     ["Draw a 6-square strip on grid paper.", "Split it 3, 1, 2. Count the squares in each part."], "“3, 1 and 2 squares are not the same size.”", [{"k": "grid", "cols": 6, "rows": 1}, T_RE]),
  _s(["Fold a paper square, but NOT in half.", "Open it: 1 big part and 1 small part.", "Lay them on each other: they do not fit."],
     ["Draw a 4 by 4 square on grid paper.", "Draw a line after 1 square: 4 squares and 12 squares."], "“One part big, one part small: unequal.”", [{"k": "grid", "cols": 4, "rows": 4}, T_SQ]),
  _s(["Put 4 counters on a plate in 2 rows.", "Put 4 counters in a line on another plate.", "Count each: 4 and 4. Same number."],
     ["Draw both groups.", "Write 4 under each."], "“Different look, same number: equal groups.”", [_EG(2, 4), {"k": "counters", "n": 8, "rows": 4}]),
 ],
 "exit": [
  _s(["Fold a paper square in half.", "Open it and draw on the fold."],
     ["Draw a 4 by 4 square on grid paper.", "Draw a line after 2 squares: 8 and 8."], "“Fold it. Do the 2 parts fit?”", [{"k": "grid", "cols": 4, "rows": 4}, {"k": "fractionbar", "den": 2}]),
  _s(["Cut a paper strip 6 squares long into 1, 3 and 2 squares.", "Lay the pieces side by side."],
     ["Draw a 6-square strip on grid paper.", "Split it 1, 3, 2. Count the squares in each part."], "“1, 3 and 2 squares: not the same size.”", [{"k": "grid", "cols": 6, "rows": 1}, T_RE]),
 ],
}
for _k, _cards in _SUP.items():
    assert len(_cards) == len(L[_k]), _k
    for _p, _c in zip(L[_k], _cards): _p["guide"] = gd(**{**_p["guide"].kw, "support": _c})

L["warm4_guides"] = [
    _gd(intro="In this box we add 9 and 4.", steps=["Show 9 on a ten frame.", "Move 1 of the 4 to fill the frame.", "10 and 3 is 13. Write 13."],
        point="Make 10 first: 9 + 1 = 10, then 3 more. 4 is 1 and 3.", ell="Frame: “9 + 4 = ___.”", tier2="Count on from 9 with fingers: 10, 11, 12, 13.",
        watch="Answer 12 (counting 9 as the first count). Response: “Start at 9. The first count is 10.”",
        tools=[{"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}],
        support=dict(concrete=["Put 9 red counters and 4 yellow on two ten frames.", "Move 1 yellow to fill the first frame.", "Count: 10 and 3 is 13."],
                     visual=["Draw a number line 0 to 20.", "Jump from 9 to 10, then 3 more to 13."],
                     say="“Make 10 first. 10 and 3 is 13.”", tools=[{"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}])),
    _gd(intro="In this box we find the longer pencil.", steps=["Look: both pencils start at the same place.", "Find the end that goes further.", "Circle the bottom pencil."],
        point="Line up the starts. The one that goes further is longer.", ell="Frame: “The ___ pencil is longer.”", tier2="Lay 2 real pencils side by side.",
        watch="Looking at the thicker pencil. Response: “Same start. Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "yellow"}, {"name": "bottom", "len": 9, "color": "blue"}], "unit": "cubes"}],
        support=dict(concrete=["Line up 2 real pencils on a desk edge.", "Point to the end that sticks out.", "Count cubes along each one."],
                     visual=["Draw a start line.", "Draw one pencil 6 cubes long, one 9 cubes long."],
                     say="“Same start. The bottom one goes further, so it is longer.”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "yellow"}, {"name": "bottom", "len": 9, "color": "blue"}], "unit": "cubes", "units": True}])),
    _gd(intro="In this box we write 40 + 3 as a number.", steps=["40 is 4 tens.", "3 is 3 ones.", "4 tens and 3 ones is 43. Write 43."],
        point="40 + 3 is 4 tens and 3 ones, so the number is 43.", ell="Frame: “4 tens and 3 ones is ___.”", tier2="Build it with 4 rods and 3 cubes.",
        watch="Writing 403. Response: “4 tens and 3 ones. 2 digits: 43.”",
        tools=[{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}],
        support=dict(concrete=["Show 4 bundles of 10 straws: 40.", "Add 3 loose straws.", "Count: 40, 41, 42, 43."],
                     visual=["Draw 4 tens sticks and 3 dots.", "Write 43: 4 in the tens, 3 in the ones."],
                     say="“40 is 4 tens. 3 more ones: 43.”", tools=[{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}])),
    _gd(intro="In this box we read a number line in 10s.", steps=["Start at 0.", "Count the 10s: 10, 20, 30, 40.", "The arrow is on 40. Write 40."],
        point="Each step on this line is 10 more, so we count in 10s to the arrow.", ell="Frame: “The arrow is on ___.”", tier2="Count in 10s with a finger on each mark.",
        watch="Writing 4 (counting the marks). Response: “Each mark is 10 more. Count in 10s.”",
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 40, "show": "?"}], "answer": 40}],
        support=dict(concrete=["Lay 10 bundles of 10 in a line.", "Count bundles in 10s to the 4th one: 40."],
                     visual=["Draw a line 0 to 100 in 10s.", "Draw jumps of 10 from 0 to the arrow: 10, 20, 30, 40."],
                     say="“Each jump is 10. 4 jumps is 40.”", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}, {"k": "bundles", "tens": 4, "ones": 0}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 4], "answer": 13}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "yellow"}, {"name": "bottom", "len": 9, "color": "blue"}], "unit": "cubes"}, {"k": "numrods", "rods": [6, 9]}, {"k": "cube", "towers": [6, 9]}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "base10", "a": 40, "b": 3, "op": "+", "cols": ["T", "O"], "answer": 43}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 40, "show": "?"}], "answer": 40}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 3, "item": "sweets"}, {"k": "sharemat", "total": 9, "groups": 3, "mode": "share"}, {"k": "counters", "n": 9, "rows": 5}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 4}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "green"}, {"name": "B", "len": 5, "color": "yellow"}, {"name": "C", "len": 3, "color": "blue"}], "unit": "cubes", "units": True}, {"k": "numrods", "rods": [3, 5, 3]}, {"k": "cube", "towers": [3, 5, 3]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "item": "sweets"}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "counters", "n": 12, "rows": 3}],
        [{"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 4, "rows": 2}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 2, "each": 6, "item": "counters"}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12}],
        [{"k": "shapes2d", "shape": "square"}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "partition", "shape": "rectangle", "parts": 3}, {"k": "fractionbar", "den": 3}, {"k": "paperfold", "shape": "strip", "parts": 3}],
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2}, {"k": "paperfold", "shape": "strip", "parts": 2}],
    ],
    "youdo": [
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "shapes2d", "shape": "pentagon"}, {"k": "counters", "n": 5}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}],
        [{"k": "equalgroups", "groups": 3, "each": 2, "item": "sweets"}, {"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "counters", "n": 6, "rows": 2}],
        [{"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "fractionbar", "den": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 6, "rows": 1}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [{"k": "shapes2d", "shape": "square"}, {"k": "grid", "cols": 4, "rows": 4}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}, {"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "counters", "n": 8, "rows": 4}],
    ],
    "exit": [
        [{"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2}, {"k": "paperfold", "shape": "strip", "parts": 2}],
        [{"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 6, "rows": 1}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9, "count2": 4}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[9, 10, "+1"], [10, 13, "+3"]]}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top", "len": 6, "color": "yellow"}, {"name": "bottom", "len": 9, "color": "blue"}], "unit": "cubes", "units": True}),
        ({"k": "bundles", "tens": 4, "ones": 3}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 9, "groups": 3, "mode": "share"}, {"k": "counters", "n": 9, "rows": 5}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
        ({"k": "cube", "towers": [3, 5, 3]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 3, "color": "green"}, {"name": "B", "len": 5, "color": "yellow"}, {"name": "C", "len": 3, "color": "blue"}], "unit": "cubes", "units": True}),
    ],
    "ido": [
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "counters", "n": 12, "rows": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "grid", "cols": 2, "rows": 2}),
        ({"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 4, "rows": 1}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 6}),
        ({"k": "shapes2d", "shape": "square"}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 3}, {"k": "fractionbar", "den": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "grid", "cols": 4, "rows": 2}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "shapes2d", "shape": "rectangle"}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "shapes2d", "shape": "pentagon"}, {"k": "dotcards", "n": 5, "layout": "scatter"}),
        ({"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "dotcards", "n": 6, "layout": "scatter"}),
        ({"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "fractionbar", "den": 4}),
        ({"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 6, "rows": 1}),
        ({"k": "shapes2d", "shape": "square"}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "sharemat", "total": 8, "groups": 2, "mode": "share"}, {"k": "equalgroups", "groups": 2, "each": 4, "item": "sweets"}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 2}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "shapes2d", "shape": "rectangle"}, {"k": "grid", "cols": 6, "rows": 1}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 4 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 9, 'count2': 4}),
        dict(mode='point', prompt='Point to the longer pencil.', at='bottom', correct_when='Points to the bottom pencil', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top', 'len': 6, 'color': 'yellow'}, {'name': 'bottom', 'len': 9, 'color': 'blue'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 3 with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 40, 'show': '?'}], 'answer': 40}),
    ],
    "prereq": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the groups equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes (3 on each plate)', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'item': 'sweets'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'sweets'}),
        dict(mode='point', prompt='Point to the 2 towers that are equal.', correct_when='Points to the 1st and 3rd towers (3 cubes each)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 3, 'color': 'green'}, {'name': 'B', 'len': 5, 'color': 'yellow'}, {'name': 'C', 'len': 3, 'color': 'blue'}], 'unit': 'cubes', 'units': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '___ in each.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 and 3 (or holds up the cards): 4 equal groups. 3 in each group.', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'item': 'sweets'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='equal', correct_when='Shows equal: Equal. 4 equal parts.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4, 'shade': 1}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='unequal', correct_when='Shows unequal: Unequal. The last part is bigger.', tool={'k': 'shapes2d', 'shape': 'rectangle'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 in each group (6 and 6).', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'item': 'counters'}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='equal', correct_when='Shows equal: Equal. 4 equal parts.', tool={'k': 'shapes2d', 'shape': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 equal parts.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 3}),
        dict(mode='build', prompt='Fold a paper rectangle to split it into 2 equal parts.', correct_when='Builds it: One line down the middle, across the middle, or corner to corner.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the shapes with equal parts.', correct_when='Points to A and C', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2, 'shade': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'shapes2d', 'shape': 'pentagon'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ groups.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '___ in each.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 3 and 2 (or holds up the cards): 3 equal groups. Each group has 2.', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'item': 'sweets'}),
        dict(mode='point', prompt='Point to the shape with equal parts.', at=2, correct_when='Points to B', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 4}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='unequal', correct_when='Shows unequal: Unequal. The parts are not the same size.', tool={'k': 'shapes2d', 'shape': 'rectangle'}),
        dict(mode='build', prompt='Fold a paper square to split it into 2 parts that are not equal.', correct_when='Builds it: Any line that makes 2 parts of different sizes (not through the middle).', tool={'k': 'shapes2d', 'shape': 'square'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Each group has 4. The groups are equal.', tool={'k': 'equalgroups', 'groups': 2, 'each': 4, 'item': 'sweets'}),
    ],
    "exit": [
        dict(mode='build', prompt='Fold a paper square to split it into 2 equal parts.', correct_when='Builds it: A line down the middle, across the middle or corner to corner.', tool={'k': 'partition', 'shape': 'rectangle', 'parts': 2}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['equal', 'unequal'], answer='unequal', correct_when='Shows unequal: Unequal. The parts are different sizes.', tool={'k': 'shapes2d', 'shape': 'rectangle'}),
    ],
})
