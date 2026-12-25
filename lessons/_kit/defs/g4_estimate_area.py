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
B_Y3 = [(0.7, 0.4), (3.9, 0.8), (4.5, 2.5), (3.1, 3.6), (0.5, 2.9)]
S_y3, A_y3 = est(5, 4, B_Y3, cell=46)
B_Y4b = [(0.8, 0.7), (3.4, 0.5), (6.8, 1.4), (7.4, 4.2), (4.6, 5.5), (1.6, 4.8), (0.5, 2.6)]
S_y4, A_y4 = est(8, 6, B_Y4b)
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
    calc("456 + 278 =", "734", "Addition", "last month"),
    Wm(f'Round 347 to the nearest 10.{big("{B}")}', "350", "Round 347 to the nearest 10.", "Rounding", "last term"),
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
        dict(q=f'Complete.{vis(est(3, 1, [(0, 0), (1, 0), (0, 1)], curved=False, cell=60, scale=None)[0])}'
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
        dict(prompt=f"Reem says the shape touches {TOUCH_W2} squares, so the area is {TOUCH_W2} cm². Is Reem right? Explain.", svg=S_w2,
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
    strands=["multiply (fluency)", "addition (last month)", "rounding (last term)", "fractions (last term)"],
    checks=["Count squares: area 6 cm².", "2 half squares make 1 whole square.", "Area of a 4 cm by 3 cm rectangle: 12 cm²."],
    gate="if counting squares to find area is not secure, stay here. Run the instructional assistant pre-teach: count and mark the squares of 6-square shapes, then a shape with half squares.",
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
    wedo_watch=["<b>Agrees with Reem:</b> “How many squares are full? Count only those first.”", "<b>Forgets the scale:</b> “What does 1 square stand for here? 100 m².”"],
    stuck="Give a forced choice for each edge square: “Is this more or less than half covered?” Count a square if it is half or more.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper and colored pencils on the tables. Read each question aloud. The ★★★ map problem has grid paper.",
    skip="Protect: count whole squares, put parts together, say “about”. Leave the islands and the ★★★ problems until simple estimates are secure.",
    exits=[f"Curved shape: {about(A_e1)}. Shows: counts wholes and puts parts together.", f"Scaled grid: about {round(A_e2) * 100:,} m². Shows: uses 1 square = 100 m²."],
    show=f"Show the We Do shape that touches {TOUCH_W2} squares. “Reem says {TOUCH_W2} cm². Do you agree? Why is a smaller number a better estimate?”",
    stems="“There are ___ whole squares.” “These 2 part squares make 1 whole square.” “The area is about ___ cm².” “It is an estimate because the edge is curved.”",
    support="1 cm grid paper, colored pencils to mark squares, cut paper squares to show 2 halves make 1.",
)
finish_warm(L, WARM4, "Multiplication chart for box 1; place value counters for box 2; a number line for box 3; fraction bars for box 4.")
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
          stuck="Gate: if counting squares for area is not secure, run the instructional assistant pre-teach first.", tools=[GR(4, 3)]),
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
        N("In this problem we check what Reem says.", "Touching a square is not covering it. Most edge squares are only part covered, so the area is less than the squares it touches.",
          ["Count the whole squares.", "Look at the part squares: small parts.", "Pair them up.", "The area is smaller than Reem says."],
          "Frame: “Reem is not right because ___.”", "Color only the squares that are full.", "Agreeing with Reem. Response: “Is every square full? Count the full ones first.”",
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
          "Check off each square as you count it.", "Counting a square twice. Response: “Check off each square once.”", tell="“Count row by row. Check off each square.”", tools=[GR(8, 6)]),
        N("In this problem we compare 2 islands.", "★★ Estimate each area the same way, then compare the 2 estimates.", ["Estimate island A.", "Estimate island B.", "Circle the greater area."],
          "Frame: “Island ___ has the greater area.”", "Color the whole squares of each island.", "Choosing the taller island. Response: “Count the squares, not the height.”",
          tell="“Estimate both. Then compare the numbers.”", tools=[GR(6, 5)]),
        N("In this problem we check 3 sentences.", "★★ 2 halves make 1 whole; touched squares are not all whole; an estimate is close.",
          ["Read one sentence.", "Think of a grid picture.", "Circle True or False."], "Teach True = right, False = not right.",
          "Show each sentence on a grid.", "Calling sentence 2 true. Response: “Is a small part a whole square?”", tell="“Picture the grid for each sentence.”", tools=[GR(4, 4)]),
        N("In this problem we draw a shape.", "★★★ Draw a curve round about 10 squares: some whole, some part squares that pair up.",
          ["Draw a curved shape.", "Count the whole squares.", "Pair the parts.", "Change the shape until it is about 10."],
          "Frame: “My shape has an area of about 10 cm².”", "Start from a 3 by 3 block of whole squares, then curve around it.",
          "Drawing 10 squares that only touch the line. Response: “Count whole squares first.”", tell="“Count as you draw. Aim for about 10.”",
          reveals="Uses the estimate routine backward. Skip if overloaded.", tools=[GR(8, 5)]),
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

# ---------- QA qw5 b03 (27 Nov): Visual / concrete support card on every problem, warm-up notes + tools (Tim, 25 Nov 1-3)
def SP(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def CS(c, r, n, extra=None):
    """the curved-shape support card: cover with 1 cm squares, then color wholes and pair parts."""
    return SP(["Lay 1 cm paper squares on the shape (on grid paper).", "Put a counter on each whole square.", "Cut part squares and push 2 parts together to make 1."] + ([extra] if extra else []),
              ["Color the whole squares blue.", "Color part squares yellow and join them in pairs with a line.", f"Count blue, then pairs: about {n}."],
              "“Whole squares first. 2 parts make about 1 whole. It is an estimate: say about.”", [GR(c, r)])


SUP = {
    "prereq": [SP(["Cover the rectangle with 6 paper squares.", "Count them: 6."], ["Dot each square as you count it."], "“Area is the number of squares inside.”", [GR(5, 3), {"k": "array", "rows": 2, "cols": 3, "showTotal": True}]),
               SP(["Cut a paper square on the diagonal.", "Put the 2 halves back together: 1 square."], ["Shade the 2 halves in 2 colors. They fill 1 square."], "“2 halves make 1 whole.”", [{"k": "fractionbar", "den": 2, "shaded": 2}, GR(3, 2)]),
               SP(["Make 3 rows of 4 cubes.", "Count in 4s: 4, 8, 12."], ["Draw 3 rows of 4 squares on grid paper."], "“3 rows of 4 is 12 squares.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, GR(4, 3)])],
    "ido": [CS(7, 5, round(A_i1)),
            SP(["Cover the triangle with paper squares and halves.", "6 whole squares, 4 halves.", "Push the halves into pairs: 2 more squares."], ["Shade whole squares blue, half squares yellow.", "Join halves in pairs: 6 + 2 = 8."], "“The line cuts exactly in half, so this area is exact.”", [GR(6, 6), {"k": "fractionbar", "den": 2, "shaded": 4, "bars": 2}]),
            SP(["Estimate the squares as before: about " + str(round(A_i3)) + ".", "Put a 100 card on each square.", "Count in 100s."], ["Write 100 in each counted square.", f"{round(A_i3)} × 100 = {round(A_i3) * 100:,} m²."], "“Each square stands for 100 m².”", [GR(8, 6), {"k": "pvchart", "digits": round(A_i3) * 100}])],
    "wedo": [CS(7, 5, round(A_w1)),
             SP(["Put a counter only on the full squares: " + str(cov_w2[0]) + ".", "Lay paper parts on the edge squares: most are small."], ["Color full squares one color.", "Color touched squares another: they are not full."], "“Touching a square is not covering it.”", [GR(4, 4)]),
             CS(5, 4, round(A_w3), "Cross out the choices that are far away.")],
    "youdo": [CS(5, 4, round(A_y1)),
              SP(["Cover the triangle: 3 whole squares and 3 halves.", "2 halves make 1. 1 half is left."], ["Shade halves yellow, join 2 of them.", "3 + 1 + a half = 4 and a half."], "“2 half squares make 1 whole square.”", [GR(5, 5)]),
              CS(5, 4, round(A_y3), "Then circle the closest choice."),
              CS(8, 6, round(A_y4)),
              SP(["Cover island A, then island B with paper squares.", "Count each: wholes first, then pairs of parts."], ["Color the whole squares of each island.", "Write the 2 estimates. Compare."], "“Compare the number of squares, not the height.”", [GR(5, 5), GR(6, 5)]),
              SP(["Cut a square in half: 2 halves make 1 (true).", "Lay a tiny paper part on a square: not a whole (false)."], ["Draw each sentence on a small grid."], "“An estimate is close, not exact.”", [GR(4, 4), {"k": "fractionbar", "den": 2, "shaded": 2}]),
              SP(["Lay 9 paper squares in a 3 by 3 block.", "Add a curved edge around it with small parts."], ["Draw a 3 by 3 block, then curve around it.", "Count wholes, pair parts: about 10."], "“Build 9 whole squares, then parts make about 1 more.”", [GR(8, 5)]),
              SP(["Lay 14 cards, each labeled 100 m².", "Count in 100s to 1,400."], ["Draw 14 squares. Write 100 in each.", "14 × 100 = 1,400."], "“14 squares, each 100 m²: 14 hundreds.”", [{"k": "equalgroups", "groups": 14, "each": 100, "total": 1400}, {"k": "pvchart", "digits": 1400}])],
    "exit": [CS(5, 4, round(A_e1)),
             SP(["Estimate the squares: about " + str(round(A_e2)) + ".", "Count in 100s."], ["Write 100 in each counted square.", f"{round(A_e2)} × 100 = {round(A_e2) * 100:,} m²."], "“Each square is 100 m².”", [GR(7, 5)])],
}
for sec, cards in SUP.items():
    assert len(cards) == len(L[sec])
    for p, c in zip(L[sec], cards):
        kw = dict(p["guide"].kw); kw["support"] = c
        p["guide"] = gd(**kw)

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 by 8.", steps=["Think 7 × 4 = 28.", "Double it: 56."], point="7 × 8 is double 7 × 4, because 8 is double 4.",
       ell="Frame: “7 groups of 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 54 or 58. Response: “Double 28.”",
       tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True, "split": 4}],
       support=SP(["Make 7 rows of 8 counters.", "Split each row into 4 and 4: 28 and 28."], ["Draw a 7 by 8 array with a line after 4 columns.", "28 + 28 = 56."], "“Double 7 fours is 7 eights.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4}])),
    gd(intro="In this box we add 456 and 278.", steps=["Ones: 6 + 8 = 14, exchange 10 ones for 1 ten.", "Tens: 5 + 7 + 1 = 13, exchange 10 tens for 1 hundred.", "Hundreds: 4 + 2 + 1 = 7. 734."],
       point="When a column has 10 or more, exchange 10 for 1 in the next place.", ell="Frame: “10 ones make 1 ten.”", tier2="Place value counters.",
       watch="Writing 6,214 (no exchange). Response: “Only 1 digit in each place. Exchange.”", tools=[{"k": "column", "op": "+", "a": 456, "b": 278}, {"k": "pvchart", "digits": 456}],
       support=SP(["Build 456 and 278 with place value counters.", "Join them. Exchange 10 ones for 1 ten, 10 tens for 1 hundred."], ["Number line: 456 + 200 = 656, + 70 = 726, + 8 = 734."], "“Exchanging keeps the value the same.”",
                  [{"k": "pvchart", "digits": 734}, {"k": "numberline", "from": 456, "to": 734, "open": True, "jumps": [[456, 656, "+200"], [656, 726, "+70"], [726, 734, "+8"]]}])),
    gd(intro="In this box we round 347 to the nearest 10.", steps=["347 is between 340 and 350.", "Halfway is 345.", "347 is past halfway: 350."], point="Round to the ten that is closer on the number line.",
       ell="Frame: “347 is closer to ___.”", tier2="Number line 340 to 350.", watch="Writing 340 or 300. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": [340, 345, 350], "marks": [347]}],
       support=SP(["Build 347: 3 hundreds, 4 tens, 7 ones.", "7 ones is more than half a ten."], ["Draw 340 to 350. Mark 345 and 347.", "347 is closer to 350."], "“Past halfway, so it rounds up to 350.”", [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [347]}, {"k": "pvchart", "digits": 347}])),
    gd(intro="In this box we find sixths equal to 2/3.", steps=["Split each third into 2.", "2 thirds become 4 sixths.", "Write 4."], point="Each third is 2 sixths, so 2 thirds is 4 sixths.",
       ell="Frame: “2 thirds is ___ sixths.”", tier2="Fraction strips: thirds and sixths.", watch="Writing 5 (added 3). Response: “Split each third into 2.”",
       tools=[{"k": "fractionlines", "dens": [3, 6], "marks": ["2/3", "4/6"]}],
       support=SP(["Lay 2 third strips on sixth strips.", "They cover 4 sixths."], ["Draw a bar in thirds. Shade 2.", "Split each third in 2: 4 of 6."], "“Same amount, more equal parts.”", [{"k": "fractionbar", "den": 6, "shaded": 4}, {"k": "fractionbar", "den": 3, "shaded": 2}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]):
    w["guide"] = g
big_boxes(L)
finish(L)


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True, "split": 4}, {"k": "countingstick", "step": 8}],
        [{"k": "column", "op": "+", "a": 456, "b": 278}, {"k": "base10", "a": 456, "b": 278, "op": "+"}, {"k": "pvchart", "digits": 456}],
        [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": [340, 345, 350], "marks": [347]}, {"k": "pvchart", "digits": 347}],
        [{"k": "fractionlines", "dens": [3, 6], "marks": ["2/3", "4/6"]}, {"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 6, "shaded": 4}],
    ],
    "prereq": [
        [{"k": "grid", "cols": 5, "rows": 3}, {"k": "areatiles", "cols": 5, "rows": 3}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}],
        [{"k": "grid", "cols": 3, "rows": 2}, {"k": "areatiles", "cols": 3, "rows": 2}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}],
        [{"k": "grid", "cols": 4, "rows": 3}, {"k": "areatiles", "cols": 4, "rows": 3}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}],
    ],
    "ido": [
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
        [{"k": "grid", "cols": 6, "rows": 6}, {"k": "areatiles", "cols": 6, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "areatiles", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
        [{"k": "grid", "cols": 4, "rows": 4}, {"k": "areatiles", "cols": 4, "rows": 4}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}],
        [{"k": "grid", "cols": 5, "rows": 4}, {"k": "areatiles", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
    ],
    "youdo": [
        [{"k": "grid", "cols": 5, "rows": 4}, {"k": "areatiles", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        [{"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}, {"k": "array", "rows": 5, "cols": 5, "showTotal": True}],
        [{"k": "grid", "cols": 5, "rows": 4}, {"k": "areatiles", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        [{"k": "grid", "cols": 8, "rows": 6}, {"k": "areatiles", "cols": 8, "rows": 6}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}],
        [{"k": "grid", "cols": 6, "rows": 5}, {"k": "areatiles", "cols": 6, "rows": 5}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "grid", "cols": 4, "rows": 4}, {"k": "areatiles", "cols": 4, "rows": 4}, {"k": "array", "rows": 4, "cols": 4, "showTotal": True}],
        [{"k": "grid", "cols": 8, "rows": 5}, {"k": "areatiles", "cols": 8, "rows": 5}, {"k": "array", "rows": 5, "cols": 8, "showTotal": True}],
        [{"k": "grid", "cols": 10, "rows": 8}, {"k": "areatiles", "cols": 10, "rows": 8}, {"k": "array", "rows": 8, "cols": 10, "showTotal": True}],
    ],
    "exit": [
        [{"k": "grid", "cols": 5, "rows": 4}, {"k": "areatiles", "cols": 5, "rows": 4}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}],
        [{"k": "grid", "cols": 7, "rows": 5}, {"k": "areatiles", "cols": 7, "rows": 5}, {"k": "array", "rows": 5, "cols": 7, "showTotal": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4}, {"k": "array", "rows": 7, "cols": 8, "split": 4}),
        ({"k": "pvchart", "digits": 734}, {"k": "numberline", "from": 456, "to": 734, "open": True, "jumps": [[456, 656, "+200"], [656, 726, "+70"], [726, 734, "+8"]]}),
        ({"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [347]}, {"k": "pvchart", "digits": 347}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "2/3"}, {"k": "fractionbar", "den": 6, "shaded": 4}], {"k": "fractionbar", "den": 6, "shaded": 4}),
    ],
    "prereq": [
        ({"k": "grid", "cols": 5, "rows": 3}, {"k": "grid", "cols": 5, "rows": 3}),
        ({"k": "fractionbar", "den": 2, "shaded": 2}, {"k": "grid", "cols": 3, "rows": 2}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 3}),
    ],
    "ido": [
        ({"k": "grid", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "grid", "cols": 6, "rows": 6}, {"k": "grid", "cols": 6, "rows": 6}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
    ],
    "wedo": [
        ({"k": "grid", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
        ({"k": "array", "rows": 4, "cols": 4, "showTotal": True}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "grid", "cols": 5, "rows": 4}, {"k": "grid", "cols": 5, "rows": 4}),
    ],
    "youdo": [
        ({"k": "grid", "cols": 5, "rows": 4}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "grid", "cols": 5, "rows": 5}, {"k": "areatiles", "cols": 5, "rows": 5}),
        ({"k": "grid", "cols": 5, "rows": 4}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "grid", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "grid", "cols": 5, "rows": 5}, {"k": "grid", "cols": 5, "rows": 5}),
        ({"k": "grid", "cols": 4, "rows": 4}, {"k": "grid", "cols": 4, "rows": 4}),
        ({"k": "grid", "cols": 8, "rows": 5}, {"k": "areatiles", "cols": 8, "rows": 5}),
        ({"k": "equalgroups", "groups": 14, "each": 100, "total": 1400}, {"k": "grid", "cols": 10, "rows": 8}),
    ],
    "exit": [
        ({"k": "grid", "cols": 5, "rows": 4}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "grid", "cols": 7, "rows": 5}, {"k": "grid", "cols": 7, "rows": 5}),
    ],
})
# ---- end best tools ----
