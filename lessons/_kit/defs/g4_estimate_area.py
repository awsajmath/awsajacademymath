"""G4 · Estimate area. Support block lesson (G4 W23).
Sources: WRM Y5 Spring Block 4 (Perimeter and area) Step 6 teaching slides, worksheet, TA pre-teach, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are our own: curved shapes on a 1 cm grid (the area of
each is worked out from the drawing, so the answers are right), right triangles that cut squares in half, a map grid
where 1 square is 100 m². Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (grid_shape, blank_grid, coverage, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish,
                        N, attach, finish_warm, guide, gd, nc, mc, sf, rect_lab, lettered)

GR = lambda c, r: {"k": "grid", "cols": c, "rows": r}


def est(cols, rows, pts, curved=True, cell=40, scale="1 cm", nums=None):
    s, a = grid_shape(cols, rows, pts, cell=cell, curved=curved, scale=scale, nums=nums)
    return s, a


def about(a, unit="cm²", k=2):
    n = round(a)
    return f"about {n} {unit} (accept {n - k} to {n + k})"


# shapes (grid units); the answers come from the drawings
B_LEARN = [(1, 1), (3.5, 0.5), (5.6, 1.6), (5.2, 4), (2.6, 4.5), (0.6, 3)]
B_I1 = [(1.2, 1.1), (3.8, 0.6), (5.7, 1.8), (4.9, 4.3), (2.1, 4.6), (0.7, 2.8)]
B_W1 = [(0.8, 0.8), (3, 0.4), (5.5, 1.2), (6.4, 3.4), (4.2, 4.7), (1.6, 4.2)]
B_W2 = [(0.5, 0.5), (3.5, 0.6), (3.6, 3.6), (0.6, 3.5)]          # touches many squares, few whole
B_W3 = [(1, 0.7), (3.4, 0.5), (4.6, 2.2), (3.3, 3.6), (1.2, 3.3)]
B_Y1 = [(0.8, 0.6), (3.6, 0.8), (4.4, 2.8), (2.4, 3.6), (0.6, 2.6)]
B_Y4 = [(1, 1), (4, 0.4), (6.6, 1.2), (7.2, 3.6), (5, 5.3), (2.4, 5), (0.6, 3.2)]
B_A = [(0.6, 0.8), (3, 0.5), (4.2, 2.4), (2.6, 4.2), (0.8, 3.4)]
B_B = [(0.5, 0.6), (4.4, 0.4), (5.4, 2.2), (4.6, 4.4), (1.4, 4.4), (0.4, 2.6)]
B_E1 = [(0.8, 0.8), (3.2, 0.5), (4.4, 2.2), (3.4, 3.7), (1, 3.4)]
B_E2 = [(0.6, 0.6), (3.4, 0.4), (6.3, 1), (6.6, 3.2), (4.8, 4.6), (2, 4.4), (0.5, 2.6)]

S_learn, A_learn = est(7, 5, B_LEARN)
S_i1, A_i1 = est(7, 5, B_I1)
TRI_I2 = [(1, 1), (1, 5), (5, 5)]
S_i2, A_i2 = est(6, 6, TRI_I2, curved=False)
S_i3, A_i3 = est(8, 6, [(1, 1), (4, 0.4), (6.6, 1.2), (7.2, 3.6), (5, 5.3), (2.4, 5), (0.6, 3.2)], scale="10 m")
S_w1, A_w1 = est(7, 5, B_W1)
S_w2, A_w2 = est(4, 4, B_W2, curved=True, cell=46)
S_w3, A_w3 = est(5, 4, B_W3, cell=46)
S_w4, A_w4 = est(8, 6, B_Y4, scale="10 m")
S_y1, A_y1 = est(5, 4, B_Y1, cell=46)
TRI_Y2 = [(1, 1), (1, 4), (4, 4)]
S_y2, A_y2 = est(5, 5, TRI_Y2, curved=False, cell=46)
S_y3, A_y3 = est(5, 4, B_W3, cell=46)
S_y4, A_y4 = est(8, 6, B_Y4)
S_ya, A_ya = est(5, 5, B_A, cell=32)
S_yb, A_yb = est(6, 5, B_B, cell=32)
S_e1, A_e1 = est(5, 4, B_E1, cell=44)
S_e2, A_e2 = est(7, 5, B_E2, cell=40, scale="10 m")

W_ = lambda: coverage(7, 5, B_W1)
cov_i1 = coverage(7, 5, B_I1)
cov_w2 = coverage(4, 4, B_W2)
TOUCH_W2 = sum(cov_w2[:3])

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    calc("6 tenths + 3 hundredths =", "0.63", "Decimals", "last month"),
    Wm(f'Find the perimeter.{vis(rect_lab(6, 4, w=240, hpx=110))}{big("{B} cm")}', "20 cm", "A rectangle is 6 cm long and 4 cm wide. Find the perimeter.",
       "Perimeter", "last week"),
    Wm(big(sf(2, 3) + " = " + sf("{B}", 6)), "4", "2/3 = ___ sixths", "Fractions", "last term"),
]

L = dict(
    id="G4_Estimate_area", warm_h=30, check_h=46,
    tools=["grid", "dots", "multchart", "timer"],
    grade="Grade 4",
    title="Estimate area",
    ican="I can estimate the area of a curved shape by counting squares.",
    ccss="3.MD.C.5, 3.MD.C.6, 4.MD.A.3",
    wrm="WRM Year 5 · Spring Block 4 · Step 6",
    prereq=[
        dict(q=f'Count the squares. Write the area.{vis(est(5, 3, [(1, 0), (4, 0), (4, 2), (1, 2)], curved=False, cell=40)[0])}{big("{B} cm²")}',
             a="6 cm²", slide="Count the squares. Write the area."),
        dict(q=f'2 half squares make how many whole squares?{vis(est(3, 1, [(0, 0), (1, 0), (0, 1)], curved=False, cell=60, scale=None)[0])}'
               f'{big("2 half squares = {B} whole square")}', a="1", slide="2 half squares make ___ whole square."),
        dict(q=f'Find the area of the rectangle.{vis(rect_lab(4, 3, w=220, hpx=150))}{big("{B} cm²")}', a="12 cm²", slide="A rectangle is 4 cm by 3 cm. Find the area."),
    ],
    intro=dict(
        vocab=[("estimate", "a close answer, not exact: say “about”"), ("area", "the space inside a flat shape, in squares"),
               ("square centimeter (cm²)", "a square 1 cm long and 1 cm wide")],
        svg=S_learn,
        rule="Count the whole squares. Put part squares together to make whole squares. Say “about”.",
        stem="There are ___ whole squares and ___ part squares. The area is about ___ cm².",
    ),
    ido=[
        dict(prompt="Estimate the area. Count the whole squares first.", svg=S_i1,
             work=frs("whole: {B}", "about {B} cm²"), a=f"{cov_i1[0]} whole squares. Area {about(A_i1)}."),
        dict(prompt="The line cuts some squares in half. Find the area.", svg=S_i2,
             work=frs("whole: {B}&nbsp; halves: {B}", "Area = {B} cm²"),
             a="6 whole squares. 4 half squares = 2 whole squares. Area = 8 cm²."),
        dict(prompt="1 square is 10 m by 10 m. That is 100 m². Estimate the area of the field.", svg=S_i3,
             work=fr("{B} squares, about {B} m²"), a=f"about {round(A_i3)} squares, so about {round(A_i3) * 100:,} m² (accept {(round(A_i3) - 2) * 100:,} to {(round(A_i3) + 2) * 100:,})"),
    ],
    wedo=[
        dict(prompt="Estimate the area.", svg=S_w1, work=fr("about {B} cm²"), a=f"Area {about(A_w1)}."),
        dict(prompt=f"Tiny says the shape touches {TOUCH_W2} squares, so the area is {TOUCH_W2} cm². Is Tiny right? Explain.", svg=S_w2,
             work=yes_no() + lines(1), a=f"No. Only {cov_w2[0]} squares are whole. The part squares make about {round(A_w2) - cov_w2[0]} more. Area {about(A_w2, k=1)}."),
        dict(prompt="Circle the best estimate for the area.", svg=S_w3,
             work=mc([f"{round(A_w3) - 6 if round(A_w3) > 6 else 2} cm²", f"{round(A_w3)} cm²", f"{round(A_w3) + 10} cm²"]),
             a=f"b) {round(A_w3)} cm²"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Estimate the area.", svg=S_y1, work=fr("about {B} cm²"), a=f"Area {about(A_y1)}."),
        dict(stars=1, prompt="Find the area. 2 half squares make 1 whole square.", svg=S_y2,
             work=frs("whole: {B}&nbsp; halves: {B}", "Area = {B} cm²"), a="3 whole squares. 3 half squares. Area = 3 + 1 and a half = 4 and a half cm²."),
        dict(stars=1, prompt="Circle the best estimate for the area.", svg=S_y3,
             work=mc(["4 cm²", f"{round(A_y3)} cm²", "20 cm²"]), a=f"b) {round(A_y3)} cm²"),
        dict(stars=2, prompt="Estimate the area.", svg=S_y4, work=fr("about {B} cm²"), a=f"Area {about(A_y4)}."),
        dict(stars=2, prompt="Estimate the area of each island. Circle the island with the greater area.",
             svg=lettered([S_ya, S_yb], gap=30), work=fr("A: {B} cm²&nbsp; B: {B} cm²"),
             a=f"A {about(A_ya)}. B {about(A_yb)}. B has the greater area."),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("2 half squares make 1 whole square.", "Count every square the shape touches as 1 whole square.",
                          "An estimate is close to the exact area."),
             a="True. False (put part squares together). True."),
        dict(stars=3, prompt="Draw a curved shape with an area of about 10 cm².", svg=blank_grid(8, 5, cell=38),
             a="Any curved shape: about 10 squares when whole and part squares are put together (accept 8 to 12)."),
        dict(stars=3, work=True, multistep=True,
             prompt="A park covers about 14 squares on a map. 1 square is 100 m². Estimate the area of the park.",
             a="14 × 100 = 1,400. The park is about 1,400 m²."),
    ],
    exit=[
        dict(wide=True, prompt="Estimate the area.", svg=S_e1, work=fr("about {B} cm²"), a=f"Area {about(A_e1)}."),
        dict(wide=True, prompt="1 square is 100 m². Estimate the area of the lake.", svg=S_e2, work=fr("about {B} m²"),
             a=f"about {round(A_e2)} squares, so about {round(A_e2) * 100:,} m² (accept {(round(A_e2) - 2) * 100:,} to {(round(A_e2) + 2) * 100:,})"),
    ],
)
assert A_yb > A_ya + 3
L["student_intro"] = "In this lesson we will estimate the area of curved shapes by counting squares."

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 4 · Step 6 · Estimate area"
L["guide_url"] = "https://drive.google.com/file/d/1qo1kgVgPiNCcZox_VultxMMRw6yC8jHE/view"
L["guide"] = guide(
    one="The area of a curved shape on a grid is estimated by counting the whole squares, then putting part squares together to make whole squares: “There are ___ whole squares and ___ part squares, so the area is about ___ cm².”",
    dnm="Count whole squares first, then put part squares together. The answer is an estimate: say “about”. A partner's answer that is close is also right.",
    model="The shape on a 1 cm grid: number each whole square as you count it, then pair up the part squares.",
    avoid="Counting every square the shape touches as a whole square. Asking for one exact number. Area formulas for curves.",
    strands=["multiply (fluency)", "decimals (last month)", "perimeter (last week)", "fractions (last term)"],
    checks=["Count squares: area 6 cm².", "2 half squares make 1 whole square.", "Area of a 4 cm by 3 cm rectangle: 12 cm²."],
    gate="if counting squares to find area is not secure, stay here. Run the TA pre-teach: count and mark the squares of 6-square shapes, then a shape with half squares.",
    vocab=[("estimate", "a close answer, not exact: say “about”"), ("area", "the space inside a flat shape, in squares"),
           ("square centimeter (cm²)", "a square 1 cm long and 1 cm wide")],
    words=["“How many whole squares are covered?”", "“Are there part squares you can put together?”", "“Is this square more or less than half covered?”",
           "“Why is this an estimate, not exact?”"],
    routine="Count the whole squares (number them), find the part squares, put them together, say “about ___ cm²”.",
    route=["Recap: count squares for area.", "Number the whole squares inside a curved shape.", "Pair part squares to make whole squares; add them on.",
           "A straight line through the corners cuts squares exactly in half: 2 halves make 1.", "Scale: 1 square can be 100 m²."],
    ido_watch=["<b>Counts every touched square:</b> “Is that square full? Put 2 small parts together to make 1.”",
               "<b>Gives an exact answer:</b> “The edge is curved. Say ‘about ___ cm²’.”"],
    talk="Partner A counts the whole squares and says the number. Partner B pairs the part squares. Together say “The area is about ___ cm².” Compare: close is fine.",
    wedo_watch=["<b>Agrees with Tiny:</b> “How many squares are full? Count only those first.”", "<b>Forgets the scale:</b> “What does 1 square stand for here? 100 m².”"],
    stuck="Give a forced choice for each edge square: “Is this more or less than half covered?” Count a square if it is half or more.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and colored pencils on the tables. Read each question aloud. The ★★★ map problem has grid paper.",
    skip="Protect: count whole squares, put parts together, say “about”. Leave the islands and the ★★★ problems until simple estimates are secure.",
    exits=[f"Curved shape: {about(A_e1)}. Shows: counts wholes and puts parts together.", f"Scaled grid: about {round(A_e2) * 100:,} m². Shows: uses 1 square = 100 m²."],
    show=f"Show the We Do shape that touches {TOUCH_W2} squares. “Tiny says {TOUCH_W2} cm². Do you agree? Why is a smaller number a better estimate?”",
    stems="“There are ___ whole squares.” “These 2 part squares make 1 whole square.” “The area is about ___ cm².” “It is an estimate because the edge is curved.”",
    support="1 cm grid paper, colored pencils to mark squares, cut paper squares to show 2 halves make 1.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; a decimal grid for box 2; grid paper for box 3; fraction bars for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, area and square centimeter.",
                      point="Area is how many squares cover a shape. A curved edge cuts squares, so we count whole squares and put the part squares together: the answer is an estimate, close but not exact.",
                      ell="Point to a whole square: “whole square.” Point to an edge square: “part square.” Students echo. Say “about” before the number every time.",
                      student="“There are ___ whole squares. The area is about ___ cm².” Choral, partner, alone.",
                      tier2="Color the whole squares first, one color. Then color the part squares another color and pair them.",
                      watch="Counting every touched square. Response: “Is that square full? Put 2 parts together to make 1.”")

GRID = lambda: GR(10, 8)
attach(L, {
    "prereq": [
        N("In this problem we count squares to find the area.", "Area is the number of squares inside: 6 squares, so 6 cm².", ["Count each square once.", "Write 6 cm²."],
          "Frame: “The area is 6 square centimeters.”", "Mark each square with a dot as you count.", "Counting the outside edges. Response: “Count the squares inside, not the lines.”",
          tools=[GR(5, 3)]),
        N("In this problem we put 2 half squares together.", "A half square is 1 of 2 equal parts of a square, so 2 half squares fill 1 whole square.",
          ["Look at the 2 halves.", "Push them together in your mind.", "They make 1 whole square."], "Frame: “2 half squares make 1 whole square.”",
          "Cut a paper square in half along the diagonal; put it back together.", "Saying 2. Response: “2 halves, but how many whole squares?”", tools=[GR(3, 2)]),
        N("In this problem we find the area of a rectangle.", "4 squares in each row and 3 rows: 4 × 3 = 12 squares, 12 cm².", ["Count the squares in 1 row: 4.", "Count the rows: 3.", "4 × 3 = 12."],
          "Frame: “The area is 12 cm².”", "Draw it on grid paper and count.", "Adding 4 + 3. Response: “3 rows of 4: multiply.”",
          stuck="Gate: if counting squares for area is not secure, run the TA pre-teach first.", tools=[GR(4, 3)]),
    ],
    "ido": [
        N("In this problem we estimate the area of a curved shape.", "The curved edge cuts squares, so we count whole squares, then add the part squares put together: an estimate.",
          ["Number each whole square.", "Find the part squares on the edge.", "Put 2 small parts together to make 1.", "Add them on. Say “about”."],
          "Frame: “There are ___ whole squares. The area is about ___ cm².”", "Color the whole squares first.",
          "Counting every touched square. Response: “Is that square full? Pair it with another part.”", say="“How many whole squares are covered?”",
          student="“The area is about ___ cm² because the edge is curved.”", tools=[GR(7, 5)]),
        N("In this problem we use half squares.", "The straight line goes corner to corner, so it cuts squares exactly in half: 4 halves make 2 whole squares, 6 + 2 = 8 cm². This one is exact.",
          ["Count the whole squares: 6.", "Count the half squares: 4.", "4 halves = 2 wholes.", "6 + 2 = 8 cm²."],
          "Frame: “___ half squares make ___ whole squares.”", "Shade the half squares and pair them.", "Counting 4 halves as 4. Response: “2 halves make 1 whole.”",
          say="“How many half squares make 1 whole square?”", tools=[GR(6, 6)]),
        N("In this problem 1 square stands for 100 m².", "Each square is 10 m by 10 m = 100 m², so we estimate the squares, then multiply by 100.",
          ["Estimate the squares as before.", "1 square = 100 m².", "Squares × 100 = the area in m²."], "Frame: “1 square is 100 m². ___ squares is about ___ m².”",
          "Write 100 m² in one square as a reminder.", "Writing the number of squares as the area. Response: “What does 1 square stand for here?”",
          say="“What does 1 square stand for?”", tools=[GR(8, 6)]),
    ],
    "wedo": [
        N("In this problem we estimate the area together.", "Whole squares first, then pair the part squares: the answer is an estimate.",
          ["Number the whole squares.", "Pair the part squares.", "Add them on.", "Say “about ___ cm²”."], "Frame: “The area is about ___ cm².”",
          "One partner colors whole squares, one pairs part squares.", "Two partners with different answers. Response: “Close answers are both right. It is an estimate.”", tools=[GR(7, 5)]),
        N("In this problem we check what Tiny says.", "Touching a square is not covering it. Most edge squares are only part covered, so the area is less than the squares it touches.",
          ["Count the whole squares.", "Look at the part squares: small parts.", "Pair them up.", "The area is smaller than Tiny says."],
          "Frame: “Tiny is not right because ___.”", "Color only the squares that are full.", "Agreeing with Tiny. Response: “Is every square full? Count the full ones first.”",
          tools=[GR(4, 4)]),
        N("In this problem we circle the best estimate.", "Count the whole squares, then think how many the parts make: the best estimate is close to that.",
          ["Count the whole squares.", "Add about how many the parts make.", "Circle the closest choice."], "Read each choice aloud.",
          "Cross out the choices that are much too small or too big.", "Picking the biggest number. Response: “Count the whole squares. Is 20 close?”", tools=[GR(5, 4)]),
    ],
    "youdo": [
        N("In this problem we estimate the area.", "★ Whole squares first, then pair the part squares.", ["Number the whole squares.", "Pair the part squares.", "Add. Say “about”."],
          "Frame: “The area is about ___ cm².”", "Color the whole squares first.", "Counting every touched square. Response: “Is it full?”",
          tell="“Count whole squares first. Then put parts together.”", tools=[GR(5, 4)]),
        N("In this problem we use half squares.", "★ The line goes corner to corner: each cut square is exactly half. 3 wholes and 3 halves = 4 and a half cm².",
          ["Count the whole squares: 3.", "Count the half squares: 3.", "2 halves make 1. 3 halves make 1 and a half.", "Add."],
          "Frame: “___ whole squares and ___ half squares.”", "Shade the half squares and pair them.", "Writing 6. Response: “Are the halves whole squares?”",
          tell="“2 half squares make 1 whole square.”", tools=[GR(5, 5)]),
        N("In this problem we circle the best estimate.", "★ Count the whole squares, then add the parts: choose the closest.", ["Count the whole squares.", "Add the parts.", "Circle the closest."],
          "Read each choice aloud.", "Cross out the choices too far away.", "Picking 20. Response: “How many whole squares? Is 20 close?”",
          tell="“Count first. Then circle the closest.”", tools=[GR(5, 4)]),
        N("In this problem we estimate a bigger area.", "★★ More squares, same routine: whole squares first, then pairs of part squares.",
          ["Number the whole squares in rows.", "Pair the part squares.", "Add. Say “about”."], "Frame: “There are ___ whole squares. The area is about ___ cm².”",
          "Tick each square as you count it.", "Counting a square twice. Response: “Tick each square once.”", tell="“Count row by row. Tick each square.”", tools=[GR(8, 6)]),
        N("In this problem we compare 2 islands.", "★★ Estimate each area the same way, then compare the 2 estimates.", ["Estimate island A.", "Estimate island B.", "Circle the greater area."],
          "Frame: “Island ___ has the greater area.”", "Color the whole squares of each island.", "Choosing the taller island. Response: “Count the squares, not the height.”",
          tell="“Estimate both. Then compare the numbers.”", tools=[GR(6, 5)]),
        N("In this problem we check 3 sentences.", "★★ 2 halves make 1 whole; touched squares are not all whole; an estimate is close.",
          ["Read one sentence.", "Think of a grid picture.", "Circle True or False."], "Teach True = right, False = not right.",
          "Show each sentence on a grid.", "Calling sentence 2 true. Response: “Is a small part a whole square?”", tell="“Picture the grid for each sentence.”", tools=[GR(4, 4)]),
        N("In this problem we draw a shape.", "★★★ Draw a curve round about 10 squares: some whole, some part squares that pair up.",
          ["Draw a curved shape.", "Count the whole squares.", "Pair the parts.", "Change the shape until it is about 10."],
          "Frame: “My shape has an area of about 10 cm².”", "Start from a 3 by 3 block of whole squares, then curve round it.",
          "Drawing 10 squares that only touch the line. Response: “Count whole squares first.”", tell="“Count as you draw. Aim for about 10.”",
          reveals="Uses the estimate routine backwards. Skip if overloaded.", tools=[GR(8, 5)]),
        N("In this problem we solve a 2-step problem.", "★★★ Step 1: about 14 squares. Step 2: 1 square is 100 m², so 14 × 100 = 1,400 m².",
          ["Read: 14 squares.", "1 square = 100 m².", "14 × 100 = 1,400.", "Write about 1,400 m²."], "Frame: “The park is about ___ m².”",
          "Draw 14 squares and write 100 in each.", "Writing 14 m². Response: “What does 1 square stand for?”", tell="“Step 1: count squares. Step 2: × 100.”",
          reveals="Applies the scale. Skip if overloaded.", tools=[GR(10, 8)]),
    ],
    "exit": [
        N("In this problem we estimate the area.", f"{about(A_e1)}.", ["Count whole squares.", "Pair the parts."], "Read the question aloud.", "Read aloud.",
          "Counting every touched square. Note it; reteach pairing.", reveals="Counts wholes and puts parts together."),
        N("In this problem 1 square is 100 m².", f"about {round(A_e2) * 100:,} m².", ["Estimate the squares.", "Multiply by 100."], "Read the question aloud.", "Read aloud.",
          "Writing the number of squares. Note it for tomorrow.", reveals="Applies a scale to an estimate."),
    ],
})
big_boxes(L)
finish(L)
