"""G2 · Right angles. Support block lesson (G2 W24).
Sources: WRM Y3 Summer Block 4 (Shape) Step 2 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are our own: angles from 2 lines (right angles marked with the square
symbol, also turned), a paper right-angle checker, plain shapes to find right angles in, compass turns.
Degrees and the protractor are not used yet (WRM). Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (uniq, compass, angle, checker, shape_angles, lettered, row, blank_grid, fr, frs, big, calc, Wm, vis, W, choices,
                        tf_rows, big_boxes, finish, N, attach, finish_warm, guide, gd, nc, mc)

BIG = lambda s: uniq(W(s.replace(' data-cell="0"', "")))
YN = yes_no()
AN = lambda d, hide=True: {"k": "angle", "deg": d, "hideDeg": hide}
TU = lambda q, d="clockwise", s="up": {"k": "turns", "start": s, "turn": q, "dir": d}
SH = lambda name: {"k": "shapes2d", "shape": name, "show": ["angles"]}


def angles(*specs, gap=30):
    """lettered angles: each spec = (deg, rot)."""
    return lettered([angle(d, rot=r, L=110, arc=False, right_mark=False) for d, r in specs], gap=gap)


WARM4 = [
    calc("6 × 5 =", "30", "Multiply", "fluency"),
    Wm(f'The arrow makes a quarter turn clockwise. Which way does it face now?{vis(compass(None, ghost="N", turn=1, r=70))}{choices(["N", "E", "S", "W"])}',
       "E", "The arrow faces N. It makes a quarter turn clockwise. Which way does it face now?", "Turns", "last week"),
    calc("54 − 23 =", "31", "Subtract", "last month"),
    calc("36 + 42 =", "78", "Add", "last term"),
]

L = dict(
    id="G2_Right_angles", warm_h=30, check_h=46,
    tools=["angle", "turns", "shapes2d", "timer"],
    grade="Grade 2",
    title="Right angles",
    ican="I can find right angles. A right angle is a quarter turn.",
    ccss="2.G.A.1",
    wrm="WRM Year 3 · Summer Block 4 · Step 2",
    prereq=[
        dict(q=big("4 quarter turns make a {B} turn."), a="full", slide="4 quarter turns make a ___ turn."),
        dict(q=f'Count the corners.{vis(shape_angles("rect", s=110))}{big("{B}")}', a="4", slide="How many corners does a rectangle have?"),
        dict(q=big("2 quarter turns make a {B} turn."), a="half", slide="2 quarter turns make a ___ turn."),
    ],
    intro=dict(
        vocab=[("angle", "the turn between 2 lines that meet"), ("right angle", "a quarter turn: a square corner"),
               ("right-angle checker", "a folded paper corner to test angles")],
        svg=lettered([angle(90, L=130), angle(90, rot=40, L=130), checker(110)], letters=["right angle", "turned", "checker"], fs=24),
        rule="A right angle is a quarter turn. It is a square corner. Check it with a right-angle checker.",
        stem="This is a right angle because the checker fits. / This is not a right angle because ___.",
    ),
    ido=[
        dict(prompt="Is this a right angle? Use the checker.", svg=BIG(angle(90, rot=30, L=150, arc=False, right_mark=False)), work=YN, a="Yes. It is turned, but the checker fits."),
        dict(prompt="Complete.", work=frs("A quarter turn is {B} right angle.", "A full turn is {B} right angles."), a="1. 4."),
        dict(prompt="How many right angles does the rectangle have?", svg=BIG(shape_angles("rect", s=140)), work=fr("{B}"), a="4"),
    ],
    wedo=[
        dict(wide=True, prompt="Circle all the right angles.", svg=BIG(angles((90, 0), (60, 10), (90, 45), (125, 0))), a="A and C"),
        dict(prompt="How many right angles does the shape have?", svg=BIG(shape_angles("house", s=130)), work=fr("{B}"), a="2 (the 2 bottom corners)"),
        dict(prompt="Eman says this is not a right angle because it is turned. Is Eman right? Explain.", svg=BIG(angle(90, rot=45, L=140, arc=False, right_mark=False)), work=YN + lines(1),
             a="No. It is still a quarter turn. The checker fits."),
    ],
    youdo=[
        dict(stars=1, prompt="Is this a right angle?", svg=BIG(angle(90, rot=0, L=140, arc=False, right_mark=False)), work=YN, a="Yes"),
        dict(stars=1, prompt="Is this a right angle?", svg=BIG(angle(50, rot=10, L=140, arc=False, right_mark=False)), work=YN, a="No. It is smaller than a right angle."),
        dict(stars=1, wide=True, prompt="Circle all the right angles.", svg=BIG(angles((90, 90), (130, 0), (90, 200), (35, 20))), a="A and C"),
        dict(stars=2, prompt="How many right angles does the square have?", svg=BIG(shape_angles("square", s=130)), work=fr("{B}"), a="4"),
        dict(stars=2, prompt="How many right angles does the triangle have?", svg=BIG(shape_angles("tri", s=130)), work=fr("{B}"), a="1"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("A right angle is a quarter turn.", "A half turn is 2 right angles.", "A turned right angle is not a right angle."),
             a="True. True. False (it is still a right angle)."),
        dict(stars=3, prompt="Draw a shape with exactly 2 right angles.", svg=blank_grid(10, 6, cell=34, scale=None), a="Any, e.g. a house shape or a trapezoid with 2 square corners."),
        dict(stars=3, work=fr("{B} right angles"), multistep=True,
             prompt="Saad makes a quarter turn. Then Saad makes a half turn. How many right angles did Saad turn?",
             a="A quarter turn is 1 right angle. A half turn is 2. 1 + 2 = 3 right angles."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("A quarter turn is {B} right angle.", "A full turn is {B} right angles."), a="1. 4."),
        dict(wide=True, prompt="Is this a right angle? How do you know?", svg=BIG(angle(90, rot=60, L=130, arc=False, right_mark=False)), work=YN + lines(1), a="Yes. The checker fits. It is a quarter turn."),
    ],
)
L["student_intro"] = "In this lesson we will find right angles. A right angle is a quarter turn."

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 4 · Step 2 · Right angles"
L["guide_url"] = "https://drive.google.com/file/d/1tew2UsqG18krTbTf0xyc8RmmQz7SRL3i/view"
L["guide"] = guide(
    one="A right angle is the angle made by a quarter turn, a square corner, and it is still a right angle whichever way it faces: “This is a right angle because the checker fits.”",
    dnm="Quarter turn = 1 right angle; half turn = 2; full turn = 4. A turned square corner is still a right angle. Check with the checker, not by looking.",
    model="Make a right-angle checker: fold a paper circle in half, then in half again. Test corners in the room.",
    avoid="Degrees and the protractor (later). Calling only “L” shapes right angles.",
    strands=["multiply (fluency)", "turns (last week)", "subtract (last month)", "add (last term)"],
    checks=["4 quarter turns make a full turn.", "A rectangle has 4 corners.", "2 quarter turns make a half turn."],
    gate="if quarter and half turns are not secure, go back to turns (the last step). Run the instructional assistant pre-teach: make the checker and test the corners of a book.",
    vocab=[("angle", "the turn between 2 lines that meet"), ("right angle", "a quarter turn: a square corner"),
           ("right-angle checker", "a folded paper corner to test angles")],
    words=["“Does the checker fit exactly?”", "“Is it still a right angle when it is turned?”", "“How many right angles make a full turn?”",
           "“Where are the right angles in this shape?”"],
    routine="Put the checker's corner on the vertex, line up 1 side, look at the other side: fits = right angle; mark it with the square symbol.",
    route=["Recap: a quarter turn.", "A quarter turn makes a right angle: draw the square symbol.", "Right angles turned and sideways.",
           "Make and use the checker.", "Quarter, half, full turn = 1, 2, 4 right angles.", "Find right angles inside shapes."],
    ido_watch=["<b>Says a turned right angle is not one:</b> “Turn the paper. Does the checker still fit?”", "<b>Counts all corners as right angles:</b> “Test each corner with the checker.”"],
    talk="Partner A points to a corner. Partner B tests it with the checker and says “It is / is not a right angle because ___.” Swap.",
    wedo_watch=["<b>Agrees with Eman:</b> “Turn the page. Is it a square corner now?”", "<b>Says the roof corners are right angles:</b> “Test them. Does the checker fit?”"],
    stuck="Give a checker. Put its corner on the vertex and line up 1 side first.",
    indep="Check every student's first ★ problem within 2 minutes. A checker for every student. Read each question aloud. The ★★★ turn problem has grid paper.",
    skip="Protect: right angle = quarter turn, square corner, checker. Leave drawing shapes and the ★★★ problems until finding right angles is secure.",
    exits=["Quarter turn 1, full turn 4: links turns and right angles.", "A turned right angle: recognizes it in any position."],
    show="Show Eman's angle. “Eman says it is not a right angle. Test it. What do you notice?” (The checker fits.)",
    stems="“This is a right angle because the checker fits.” “This is not a right angle because ___.” “The shape has ___ right angles.”",
    support="Paper right-angle checkers, the angle tool, plain shapes cut from card.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; turn your body for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: angle, right angle and right-angle checker.",
                      point="A right angle is the turn of a quarter turn. It makes a square corner. Turning it does not change the turn, so it is still a right angle.",
                      ell="Make an L with arms: “right angle.” Turn your body and keep the arms: “still a right angle.” Students copy and echo.",
                      student="“This is a right angle because the checker fits.” Choral, partner, alone.",
                      tier2="Make the checker together: fold a paper circle in half, then in half again. Test the corner of a book.",
                      watch="Only L shapes count. Response: “Turn it. Does the checker still fit?”")

attach(L, {
    "prereq": [
        N("In this problem we join quarter turns.", "4 quarter turns go all the way around: a full turn.", ["Turn a quarter 4 times.", "You face the start again: full."],
          "Frame: “4 quarter turns make a full turn.”", "Stand and turn 4 times.", "Saying half. Response: “Count the quarters: 1, 2, 3, 4.”", tools=[TU(4)]),
        N("In this problem we count corners.", "A rectangle has 4 corners: we will test them for right angles.", ["Touch each corner.", "Count: 4."],
          "Frame: “A rectangle has 4 corners.”", "Touch each corner of a book.", "Counting sides and corners twice. Response: “Touch each corner once.”", tools=[SH("rectangle")]),
        N("In this problem we join 2 quarter turns.", "2 quarter turns make a half turn.", ["Turn a quarter twice.", "You face the back: half."],
          "Frame: “2 quarter turns make a half turn.”", "Stand and turn.", "Saying full. Response: “Count the quarters: 2.”",
          stuck="Gate: if turns are not secure, go back to the last step.", tools=[TU(2)]),
    ],
    "ido": [
        N("In this problem we test a turned angle.", "The lines make a quarter turn, so it is a right angle even when it is turned: the checker fits.",
          ["Put the checker's corner on the dot.", "Line up 1 side.", "The other side fits.", "Yes, a right angle."], "Frame: “This is a right angle because the checker fits.”",
          "Use a paper checker on the page.", "Saying no because it is tilted. Response: “Turn the page. Does it fit?”", say="“Does the checker fit exactly?”", tools=[AN(90)]),
        N("In this problem we link turns and right angles.", "1 quarter turn is 1 right angle, so 4 quarters (a full turn) is 4 right angles.",
          ["Quarter turn: 1 right angle.", "Half turn: 2.", "Full turn: 4."], "Frame: “A full turn is 4 right angles.”", "Turn your body and count the right angles.",
          "Writing 1 for a full turn. Response: “How many quarters in a full turn?”", say="“How many right angles make a full turn?”", tools=[TU(4)]),
        N("In this problem we find right angles in a shape.", "Every corner of a rectangle is a square corner: 4 right angles.", ["Test each corner.", "Mark each with the square symbol.", "Count: 4."],
          "Frame: “The rectangle has 4 right angles.”", "Test with the checker.", "Counting 2. Response: “Test all 4 corners.”", tools=[SH("rectangle")]),
    ],
    "wedo": [
        N("In this problem we circle all the right angles.", "A and C are quarter turns (C is turned); B is smaller; D is bigger.", ["Test A.", "Test B, C and D.", "Circle every one that fits."],
          "Frame: “A and C are right angles.”", "Use the checker on each.", "Missing C. Response: “Turn the page. Test again.”", tools=[AN(90), AN(60)]),
        N("In this problem we find right angles in a shape.", "The 2 bottom corners are square; the roof corners are not.", ["Test each corner.", "Mark the right angles.", "Count: 2."],
          "Frame: “The shape has 2 right angles.”", "Test with the checker.", "Counting all 5. Response: “Does it fit at the roof?”", tools=[SH("pentagon")]),
        N("In this problem we check what Eman says.", "Turning an angle does not change the amount of turn: it is still a right angle.", ["Test with the checker.", "It fits.", "Eman is not right."],
          "Frame: “Eman is not right because ___.”", "Turn the paper and test.", "Agreeing with Eman. Response: “Does the checker fit?”", tools=[AN(90)]),
    ],
    "youdo": [
        N("In this problem we test an angle.", "★ A square corner: yes.", ["Put the checker on.", "Does it fit?", "Circle Yes or No."], "Frame: “This is a right angle.”",
          "Use the checker.", "Circling No. Response: “Does it fit?”", tell="“Use your checker.”", tools=[AN(90)]),
        N("In this problem we test an angle.", "★ Smaller than the checker: no.", ["Put the checker on.", "It does not fit.", "Circle No."], "Frame: “This is not a right angle because ___.”",
          "Use the checker.", "Circling Yes. Response: “Is there a gap?”", tell="“If there is a gap, it is not a right angle.”", tools=[AN(50)]),
        N("In this problem we circle all the right angles.", "★ A and C are right angles (turned).", ["Test each one.", "Circle each one that fits."], "Frame: “___ and ___ are right angles.”",
          "Use the checker.", "Circling only A. Response: “Turn the page for C.”", tell="“Turned angles can be right angles.”", tools=[AN(90)]),
        N("In this problem we count right angles.", "★★ A square has 4 right angles.", ["Test each corner.", "Count."], "Frame: “The square has 4 right angles.”",
          "Use the checker.", "Writing 2. Response: “Test all 4.”", tell="“Test every corner.”", tools=[SH("square")]),
        N("In this problem we count right angles.", "★★ This triangle has 1 right angle.", ["Test each corner.", "Count."], "Frame: “The triangle has 1 right angle.”",
          "Use the checker.", "Writing 3. Response: “Test each corner.”", tell="“Triangles have 0 or 1 right angle.”", tools=[SH("right triangle")]),
        N("In this problem we check 3 sentences.", "★★ Quarter turn = right angle; half turn = 2; turned is still a right angle.", ["Read one sentence.", "Turn your body to check.", "Circle True or False."],
          "Teach True = right, False = not right.", "Turn for each one.", "Calling sentence 3 true. Response: “Turn the checker. Does it still fit?”",
          tell="“Turn your body to check.”", tools=[TU(2)]),
        N("In this problem we draw a shape.", "★★★ A shape with exactly 2 square corners, e.g. a house shape.", ["Draw 2 square corners on the grid.", "Join the top with slanted lines.", "Test each corner."],
          "Frame: “My shape has 2 right angles.”", "Use the grid lines for square corners.", "Drawing a rectangle (4). Response: “Exactly 2.”",
          tell="“Grid lines make square corners.”", reveals="Uses right angles. Skip if overloaded.", tools=[{"k": "grid", "cols": 10, "rows": 6}]),
        N("In this problem we solve a 2-step problem.", "★★★ Quarter turn 1 + half turn 2 = 3 right angles.", ["Quarter turn: 1.", "Half turn: 2.", "Add: 3."],
          "Frame: “Saad turned ___ right angles.”", "Turn your body and count.", "Writing 2. Response: “A half turn is 2 right angles.”",
          tell="“Step 1: each turn. Step 2: add.”", reveals="Links turns and right angles. Skip if overloaded.", tools=[TU(3)]),
    ],
    "exit": [
        N("In this problem we link turns and right angles.", "1 and 4.", ["Count the quarters."], "Read the question aloud.", "Read aloud.",
          "Writing 2 for a full turn. Note it; reteach.", reveals="Links turns and right angles."),
        N("In this problem we test a turned angle.", "Yes, the checker fits.", ["Use the checker."], "Read the question aloud.", "Read aloud.",
          "Saying no. Note it for tomorrow.", reveals="Recognizes a right angle in any position."),
    ],
})
big_boxes(L)
finish(L)

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _chk(deg, turned=False):
    """support card: test one angle with a paper right-angle checker"""
    fit = deg == 90
    return _S(["Fold a paper circle in half, then in half again: a right-angle checker.", "Put its corner on the angle's corner. Line up 1 side.",
               "Does the other side fit exactly?" + (" Yes: a right angle." if fit else (" No: there is a gap, so it is smaller." if deg < 90 else " No: the side goes past, so it is bigger."))],
              ["Trace the checker's corner on the picture.", "Draw the square symbol if it fits."],
              "“A right angle is a quarter turn." + (" Turning the page does not change the turn.”" if turned else "”"), AN(deg), {"k": "angle", "deg": 90, "hideDeg": True, "label": "Right angle (checker)"})


def _turns(q, total):
    return _S([f"Stand up. Face the board. Make {q}.", "Count the quarter turns on your fingers."], ["Draw a circle split in 4 quarters.", "Shade 1 quarter for each quarter turn."],
              f"“Each quarter turn is 1 right angle. {total}.”", TU(q if isinstance(q, int) else "quarter"), {"k": "fractionbar", "den": 4, "shaded": q if isinstance(q, int) else 1, "bars": 1})


def _shape(name, tool, n):
    return _S([f"Hold a card {name}.", "Test each corner with the right-angle checker.", f"Put a sticker on each corner that fits: {n}."],
              ["Draw the shape. Mark each square corner with the square symbol.", "Count the symbols."], f"“A square corner is a right angle. This {name} has {n}.”", SH(tool))


_sup(L, {
    "prereq": [_S(["Stand up. Make 4 quarter turns.", "You face the start again."], ["Draw a circle in 4 quarters. Shade all 4."], "“4 quarter turns go all the way around: a full turn.”", TU(4), {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
               _S(["Hold a book. Touch each corner.", "Count: 4."], ["Draw the rectangle. Dot each corner. Number them."], "“A rectangle has 4 corners.”", SH("rectangle")),
               _S(["Stand up. Make 2 quarter turns.", "You face the back."], ["Draw a circle in 4 quarters. Shade 2."], "“2 quarter turns make a half turn.”", TU(2), {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1})],
    "ido": [_chk(90, True),
            _S(["Stand up. Make a quarter turn: 1 right angle.", "Make 4 quarter turns: a full turn. Count: 4 right angles."], ["Draw a circle in 4 quarters. Each quarter is 1 right angle."],
               "“1 quarter turn is 1 right angle. A full turn is 4.”", TU(4), {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
            _shape("rectangle", "rectangle", 4)],
    "wedo": [_S(["Test A, B, C and D with the checker.", "Turn the page for C: it still fits."], ["Mark the square symbol on each angle that fits."], "“A right angle stays a right angle when it is turned.”",
                AN(90), AN(60), AN(125)),
             _shape("house shape", "pentagon", 2), _chk(90, True)],
    "youdo": [_chk(90), _chk(50),
              _S(["Test each angle with the checker.", "Turn the page for the turned ones."], ["Mark the square symbol on each angle that fits."], "“Check with the checker, not by looking.”", AN(90), AN(130), AN(35)),
              _shape("square", "square", 4), _shape("triangle", "right triangle", 1),
              _S(["Make each turn with your body: quarter, half.", "Hold the checker. Turn it: does it still fit?"], ["Draw a circle in quarters. Shade 1, then 2."], "“A turned right angle is still a right angle.”",
                 TU("half"), {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}),
              _S(["Make a shape with straws on a grid mat.", "Make 2 square corners at the bottom. Join the top with 2 slanted straws.", "Test each corner with the checker."],
                 ["Draw along the grid lines for the square corners.", "Mark the 2 square symbols."], "“Grid lines meet in square corners.”", {"k": "geoboard"}, {"k": "grid", "cols": 10, "rows": 6}),
              _turns(3, "1 + 2 = 3 right angles")],
    "exit": [_S(["Stand up. Make a quarter turn, then 4 quarter turns.", "Count the right angles."], ["Draw a circle in 4 quarters."], "“Quarter turn: 1 right angle. Full turn: 4.”",
                TU(4), {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
             _chk(90, True)],
})

L["warm4_guides"] = [
    gd(intro="We multiply by 5.", steps=["6 × 5 is 6 groups of 5.", "Count in 5s 6 times: 5, 10 ... 30.", "Write 30."],
       point="Multiplying counts equal groups: 6 fives make 30.", ell="Frame: “6 groups of 5 is ___.”", tier2="Count in 5s on hands.",
       watch="Writing 11 (added). Response: “× means groups.”", tools=[{"k": "array", "rows": 6, "cols": 5, "showTotal": True}],
       support=_S(["Make 6 towers of 5 cubes.", "Count in 5s."], ["Draw 6 rows of 5 dots.", "Count in 5s."], "“6 groups of 5 is 30.”", {"k": "equalgroups", "groups": 6, "each": 5, "total": 30})),
    gd(intro="We make a quarter turn.", steps=["The arrow faces N.", "Turn a quarter clockwise, the way clock hands go.", "It faces E."],
       point="A quarter turn is 1 of 4 equal turns around a full circle.", ell="Frame: “It faces ___.”", tier2="Stand and turn your body.",
       watch="Choosing W (turned the other way). Response: “Clockwise: the way the clock hands go.”", tools=[{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "around": ["N", "E", "S", "W"]}],
       support=_S(["Stand up facing N (the board).", "Make a quarter turn clockwise. What do you face?"], ["Draw a circle with N, E, S, W. Draw the quarter turn arrow."], "“A quarter turn clockwise from N faces E.”",
                  {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "around": ["N", "E", "S", "W"], "end": True})),
    gd(intro="We subtract 23 from 54.", steps=["Ones: 4 − 3 = 1.", "Tens: 5 − 2 = 3.", "Write 31."],
       point="We take ones from ones and tens from tens because they are different sizes.", ell="Frame: “54 take away 23 is ___.”", tier2="Build 54 with rods and cubes.",
       watch="Writing 77 (added). Response: “Take away.”", tools=[{"k": "column", "op": "-", "a": 54, "b": 23}],
       support=_S(["Build 54: 5 rods, 4 cubes.", "Take away 2 rods and 3 cubes."], ["Draw 5 sticks and 4 dots. Cross out 2 sticks and 3 dots."], "“Ones from ones, tens from tens.”", {"k": "bundles", "tens": 5, "ones": 4})),
    gd(intro="We add 36 and 42.", steps=["Ones: 6 + 2 = 8.", "Tens: 3 + 4 = 7.", "Write 78."],
       point="We add ones to ones and tens to tens because they are different sizes.", ell="Frame: “36 and 42 is ___.”", tier2="Build both with rods and cubes.",
       watch="Writing 87 (swapped). Response: “Tens on the left.”", tools=[{"k": "column", "op": "+", "a": 36, "b": 42}],
       support=_S(["Build 36 and 42.", "Push the cubes together, then the rods."], ["Draw sticks and dots for both. Count."], "“7 tens and 8 ones is 78.”", {"k": "bundles", "tens": 7, "ones": 8})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The angle maker (a square corner) first, then a quarter turn, then shapes with right angles.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "grid", "cols": 5, "rows": 6}],
        [{"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "around": ["N", "E", "S", "W"]}, {"k": "angle", "deg": 90}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "column", "op": "-", "a": 54, "b": 23}, {"k": "bundles", "tens": 5, "ones": 4}, {"k": "base10", "a": 54, "b": 23, "op": "-"}],
        [{"k": "column", "op": "+", "a": 36, "b": 42}, {"k": "bundles", "tens": 7, "ones": 8}, {"k": "base10", "a": 36, "b": 42, "op": "+"}],
    ],
    "prereq": [
        [{"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
        [{"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}],
    ],
    "ido": [
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
        [{"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}],
        [{"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}],
    ],
    "wedo": [
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["angles"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}],
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
    ],
    "youdo": [
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
        [{"k": "angle", "deg": 50, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
        [{"k": "shapes2d", "shape": "square", "show": ["angles"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}],
        [{"k": "shapes2d", "shape": "right triangle", "show": ["angles"]}, {"k": "dots"}],
        [{"k": "angle", "deg": 180}, {"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 2}],
        [{"k": "geoboard"}, {"k": "grid", "cols": 10, "rows": 6}],
        [{"k": "turns", "start": "up", "turn": 3, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 3}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}],
    ],
    "exit": [
        [{"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractioncircles", "den": 4, "shaded": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}],
        [{"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "shapes2d", "shapes": ["square", "rectangle"], "show": ["angles"]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise", "around": ["N", "E", "S", "W"]}, {"k": "angle", "deg": 90}),
        ([{"k": "base10", "a": 54, "b": 23, "op": "-"}, {"k": "pvchart", "digits": 54}], {"k": "bundles", "tens": 5, "ones": 4}),
        ([{"k": "base10", "a": 36, "b": 42, "op": "+"}, {"k": "pvchart", "digits": 36}], {"k": "bundles", "tens": 7, "ones": 8}),
    ],
    "prereq": [
        ({"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}]),
        ({"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}),
    ],
    "ido": [
        ({"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
        ({"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "rectangle", "show": ["angles"]}]),
    ],
    "wedo": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "angle", "deg": 90, "hideDeg": True}),
        ({"k": "shapes2d", "shape": "pentagon", "show": ["angles"]}, [{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "pentagon", "show": ["angles"]}]),
        ({"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
    ],
    "youdo": [
        ({"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "angle", "deg": 50, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "angle", "deg": 90, "hideDeg": True}),
        ({"k": "shapes2d", "shape": "square", "show": ["angles"]}, [{"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "square", "show": ["angles"]}]),
        ({"k": "shapes2d", "shape": "right triangle", "show": ["angles"]}, {"k": "shapes2d", "shape": "right triangle", "show": ["angles"]}),
        ({"k": "turns", "start": "up", "turn": 2, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 2, "bars": 1}),
        ([{"k": "geoboard"}, {"k": "grid", "cols": 10, "rows": 6}], {"k": "grid", "cols": 10, "rows": 6}),
        ({"k": "turns", "start": "up", "turn": 3, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}),
    ],
    "exit": [
        ({"k": "turns", "start": "up", "turn": 4, "dir": "clockwise"}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1}),
        ({"k": "angle", "deg": 90, "hideDeg": True}, {"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 5 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'array', 'rows': 6, 'cols': 5, 'showTotal': True}),
        dict(mode='point', prompt='Point to the one: which way does it face now?', correct_when='Points to E', tool={'k': 'turns', 'start': 'up', 'turn': 'quarter', 'dir': 'clockwise', 'around': ['N', 'E', 'S', 'W']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 54 − 23 with your number cards.', choices=[30, 31, 32], answer=31, correct_when='Shows 31 (the number cards): 31', tool={'k': 'bundles', 'tens': 5, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 42 with your number cards.', choices=[77, 78, 79], answer=78, correct_when='Shows 78 (the number cards): 78', tool={'k': 'bundles', 'tens': 7, 'ones': 8}),
    ],
    "prereq": [
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): full', tool={'k': 'turns', 'start': 'up', 'turn': 4, 'dir': 'clockwise'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many corners on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['angles']}),
        dict(mode='say', prompt='Tell me your answer.', frame='It is ___.', correct_when='Says it (or points while the adult says it): half', tool={'k': 'turns', 'start': 'up', 'turn': 2, 'dir': 'clockwise'}),
    ],
    "ido": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a right angle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. It is turned, but the checker fits.', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 and ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 1. 4.', tool={'k': 'turns', 'start': 'up', 'turn': 4, 'dir': 'clockwise'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many right angles on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'rectangle', 'show': ['angles']}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the right angles.', correct_when='Points to A and C', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many right angles on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 (the 2 bottom corners)', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['angles']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Eman right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It is still a quarter turn. The checker fits.', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a right angle?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is this a right angle?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It is smaller than a right angle.', tool={'k': 'angle', 'deg': 50, 'hideDeg': True}),
        dict(mode='point', prompt='Point to all the right angles.', correct_when='Points to A and C', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many right angles on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'shapes2d', 'shape': 'square', 'show': ['angles']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many right angles on your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1', tool={'k': 'shapes2d', 'shape': 'right triangle', 'show': ['angles']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. True. False (it is still a right angle).', tool={'k': 'angle', 'deg': 180}),
        dict(mode='build', prompt='Use the geoboard to show a shape with exactly 2 right angles.', correct_when='Builds it: Any, e.g. a house shape or a trapezoid with 2 square corners.', tool={'k': 'geoboard'}),
        dict(mode='say', prompt='Tell me your answer.', frame='A quarter turn is ___ right angle.', correct_when='Says it (or points while the adult says it): A quarter turn is 1 right angle. A half turn is 2. 1 + 2 = 3 right angles.', tool={'k': 'turns', 'start': 'up', 'turn': 3, 'dir': 'clockwise'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [0, 1, 2], 'answer': 1, 'card': 'fingers'}, {'prompt': '1 and ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 1. 4.', tool={'k': 'turns', 'start': 'up', 'turn': 4, 'dir': 'clockwise'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: how do you know?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. The checker fits. It is a quarter turn.', tool={'k': 'angle', 'deg': 90, 'hideDeg': True}),
    ],
})
