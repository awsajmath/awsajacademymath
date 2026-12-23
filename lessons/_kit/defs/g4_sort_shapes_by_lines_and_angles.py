"""Grade 4 · Sort shapes by lines and angles (4.G.A.2: classify 2D shapes by parallel or perpendicular lines and by angles
of a given size; know right triangles as a group and find them).
Custom CCSS lesson from the Intervention pathway audit (Tim's yes, 23 Dec; mockup
/mnt/project-files/intervention-audit/mockups/7-new-lesson-g4-sort-shapes.png). It goes after Regular and irregular
polygons and before Lines of symmetry. 1 routine all the way: look at the sides (parallel pairs are red), then look at
the corners (a right angle is blue), then sort. In every shape here 2 sides that meet at a right angle are a pair of
perpendicular sides. A right triangle can be turned. The answer pictures are drawn by the tools (shapes2d, task props)
from the same points as the slides."""
import math
import svg
from defs._yb19 import sf
from defs._yb53 import N, attach, finish_warm, guide, gd, pick, wq, Wm, calc, fr, big, TF, row, nc, INK, F
from defs._yb48 import angle
from defs._gapg1 import S, add_support, warm_guides, W

RED, BLUE, PALE, SAND = "#c62828", "#1565c0", "#d5e1ef", "#ffe9a8"


def _reg(n, r=70, start=0):
    return [(round(r * math.sin(math.radians(start + 360 * k / n)), 2), round(-r * math.cos(math.radians(start + 360 * k / n)), 2)) for k in range(n)]


def _turn(p, d):
    c, s = math.cos(math.radians(d)), math.sin(math.radians(d))
    return [(round(x * c - y * s, 2), round(x * s + y * c, 2)) for x, y in p]


SQ = [(0, 0), (90, 0), (90, 90), (0, 90)]
RECT = [(0, 0), (140, 0), (140, 85), (0, 85)]
PARA = [(35, 0), (155, 0), (120, 85), (0, 85)]
RTRAP = [(0, 0), (90, 0), (150, 100), (0, 100)]
ITRAP = [(35, 0), (105, 0), (140, 85), (0, 85)]
RTRI = [(0, 0), (120, 95), (0, 95)]
RTRI2 = _turn([(0, 0), (120, 80), (0, 80)], 35)
KITE = [(45, 0), (90, 60), (45, 150), (0, 60)]
RHOMB = [(50, 0), (150, 0), (100, 86.6), (0, 86.6)]
EQT = [(60, 0), (120, 103.92), (0, 103.92)]
ACUTE = [(50, 0), (120, 100), (0, 100)]
OBT = [(0, 100), (75, 42), (170, 100)]
OBT2 = [(0, 0), (60, 90), (170, 90)]
HEX = _reg(6, 70, 30)


def pic(p, s=1.0, fill=PALE, par=(), ra=()):
    """1 polygon. par = [(side, color)], ra = corners with a blue right angle mark (only on the Learn picture)."""
    m = 8
    x0, y0 = min(x for x, _ in p), min(y for _, y in p)
    P = [((x - x0) * s + m, (y - y0) * s + m) for x, y in p]
    n = len(P)
    b = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>'
    for i, c in par:
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % n]
        b += f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
    for i in ra:
        (x, y), (x1, y1), (x2, y2) = P[i], P[i - 1], P[(i + 1) % n]
        u = lambda q, w: ((q - x) / math.hypot(q - x, w - y) * 20, (w - y) / math.hypot(q - x, w - y) * 20)
        (a, c), (d, e) = u(x1, y1), u(x2, y2)
        b += f'<path d="M{x+a:.1f} {y+c:.1f}l{d:.1f} {e:.1f}l{-a:.1f} {-c:.1f}" fill="none" stroke="{BLUE}" stroke-width="4"/>'
    return nc(svg._svg(round(max(x for x, _ in P) + m), round(max(y for _, y in P) + m), b))


def shapes(*ps, s=1.0, gap=44): return row([pic(p, s) for p in ps], gap=gap, fs=30)


def _t(x, y, t, fs=24, w=400): return f'<text x="{x}" y="{y}" {F} font-size="{fs}" font-weight="{w}" text-anchor="middle" fill="{INK}">{t}</text>'


def learn():
    b = (f'<path d="M40 40H220M40 100H220" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>' + _t(130, 164, "parallel lines", 27, 700)
         + _t(130, 198, "always the same") + _t(130, 226, "distance apart")
         + f'<path d="M320 105H510M415 22V105" stroke="{BLUE}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M415 83H437V105" fill="none" stroke="{BLUE}" stroke-width="4"/>'
         + _t(415, 164, "perpendicular lines", 27, 700) + _t(415, 198, "meet at a") + _t(415, 226, "right angle")
         + f'<polygon points="640,12 640,107 760,107" fill="{SAND}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M640 85H662V107" fill="none" stroke="{BLUE}" stroke-width="4"/>'
         + _t(700, 164, "right triangle", 27, 700) + _t(700, 198, "a triangle with") + _t(700, 226, "1 right angle"))
    return nc(svg._svg(820, 240, b))


def twolines(kind):
    d = {"par": "M20 30L190 60M20 100L190 130", "perp0": "M20 120L190 90M60 20L130 130"}[kind]
    return nc(svg._svg(210, 150, f'<path d="{d}" stroke="{INK}" stroke-width="7" stroke-linecap="round" fill="none"/>'))


def sort_table(ps, cols, rows, cw=205, rh=92, fs=27):
    """the shapes to sort on the left (3 over 2), the table with empty boxes on the right."""
    w0, x0 = 235, 470
    b = ""
    for i, p in enumerate(ps):
        X, Y = [x for x, _ in p], [y for _, y in p]
        s = min(118 / (max(X) - min(X)), 84 / (max(Y) - min(Y)))
        cx, cy = (78 + 150 * i, 52) if i < 3 else (153 + 150 * (i - 3), 194)
        q = " ".join(f"{cx + (x - (max(X) + min(X)) / 2) * s:.1f},{cy + (y - (max(Y) + min(Y)) / 2) * s:.1f}" for x, y in p)
        b += f'<polygon points="{q}" fill="{PALE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round" data-cell="0"/>' + _t(cx, cy + 76, "ABCDE"[i], 30, 700)
    b += (f'<rect x="{x0+w0}" y="2" width="{2*cw}" height="{rh}" fill="#dcebfa"/><rect x="{x0}" y="{rh+2}" width="{w0}" height="{rh*2}" fill="#dcebfa"/>'
          f'<path d="M{x0} 2H{x0+w0+2*cw}V{rh*3+2}H{x0}ZM{x0+w0} 2V{rh*3+2}M{x0+w0+cw} 2V{rh*3+2}M{x0} {rh+2}H{x0+w0+2*cw}M{x0} {rh*2+2}H{x0+w0+2*cw}" fill="none" stroke="{INK}" stroke-width="3"/>')
    for k in (0, 1):
        for j, w in enumerate(cols[k].split("|")): b += _t(x0 + w0 + cw * (k + .5), 2 + rh * .42 + j * 32, w, fs, 700)
        for j, w in enumerate(rows[k].split("|")): b += _t(x0 + w0 / 2, 2 + rh * (k + 1.42) + j * 32, w, fs, 700)
    return nc(svg._svg(x0 + w0 + 2 * cw + 3, rh * 3 + 5, b))


CIRC = lambda n: fr(", ".join(["{S}"] * n))
CNT = fr("Pairs of parallel sides: {S}") + fr("Right angles: {S}")
CNT3 = CNT + fr("Pairs of perpendicular sides: {S}")
YN = fr(pick("yes", "no"))

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication", "fluency"),
    Wm(wq("Is this angle acute? Circle.", angle(50, R=95, mark=False, arc=False), pick("yes", "no")), "yes", "Is this angle acute?", "Angles", "last week"),
    Wm(big(sf(3, 4) + " = " + sf("{B}", 8)), "6", "3/4 = ___/8", "Equal fractions", "last month"),
    calc("6,000 − 2,450 =", "3,550", "Subtraction", "last term"),
]

L = dict(
    id="G4_Sort_shapes_by_lines_and_angles", warm_h=30, check_h=46,
    tools=["shapes2d", "angle", "geoboard", "patternblocks"],
    grade="Grade 4",
    title="Sort shapes by lines and angles",
    ican="I can sort shapes by parallel sides, perpendicular sides and right angles. I can find right triangles.",
    ccss="4.G.A.2",
    wrm="Custom CCSS lesson · sort shapes by lines and angles",
    prereq=[
        dict(q=wq("Are these lines parallel? Circle.", twolines("par"), pick("yes", "no")), a="yes", slide="Are these lines parallel?"),
        dict(q=wq("Is this a right angle? Circle.", angle(90, R=95, mark=False, arc=False), pick("yes", "no")), a="yes", slide="Is this a right angle?"),
        dict(q=wq("Are these lines perpendicular? Circle.", twolines("perp0"), pick("yes", "no")), a="no", slide="Are these lines perpendicular?"),
    ],
    intro=dict(
        vocab=[("parallel", "always the same distance apart"), ("perpendicular", "meet at a right angle"), ("right triangle", "a triangle with 1 right angle")],
        svg=learn(),
        rule="Look at the sides. Then look at the corners. Then sort.",
        stem="This shape has ___ pairs of parallel sides and ___ right angles.",
    ),
    ido=[
        dict(wide=True, prompt="Check the sides. Then check the corners. Write the numbers.", svg=pic(RTRAP, 2), work=CNT3, a="1; 2; 2",
             notes="Sides first: the top and the bottom are parallel: 1 pair. Corners next: a paper corner fits the 2 corners on the left: 2 right angles. At each right angle 2 sides are perpendicular: 2 pairs."),
        dict(wide=True, prompt="Which shapes have parallel sides? Write the letters.", svg=shapes(PARA, KITE, RTRI, ITRAP), work=CIRC(2), a="A, D",
             notes="A has 2 pairs. D has 1 pair. In the kite and the triangle no 2 sides are parallel."),
        dict(wide=True, prompt="Is this a right triangle? Circle.", svg=pic(RTRI2, 2), work=YN, a="yes",
             notes="The triangle is turned. Turn the paper corner too. It fits 1 corner, so it is a right triangle."),
    ],
    wedo=[
        dict(wide=True, prompt="Sort the shapes. Write the letters in the table.", svg=sort_table([RECT, PARA, RTRI, KITE, ITRAP], ["parallel|sides", "no parallel|sides"], ["has a|right angle", "no|right angle"]),
             work="", a="right angle: A | C; no right angle: B, E | D"),
        dict(wide=True, prompt="Which are right triangles? Write the letters.", svg=shapes(RTRI, EQT, RTRI2, OBT), work=CIRC(2), a="A, C"),
        dict(wide=True, prompt="Check this regular hexagon. Write the numbers.", svg=pic(HEX, 2), work=CNT, a="3; 0"),
        dict(wide=True, prompt="Sara says: “A triangle can have parallel sides.” Circle True or False.", svg=pic(EQT, 2), work=TF, a="False. Each side meets the other 2 sides."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Check this rectangle. Write the numbers.", svg=pic(RECT, 2), work=CNT, a="2; 4"),
        dict(stars=1, wide=True, prompt="Which one is a right triangle? Write the letter.", svg=shapes(EQT, RTRI, OBT), work=CIRC(1), a="B"),
        dict(stars=1, wide=True, prompt="Which shape has no parallel sides? Write the letter.", svg=shapes(ITRAP, KITE, SQ), work=CIRC(1), a="B"),
        dict(stars=2, wide=True, prompt="Which shapes have parallel sides? Write all the letters.", svg=shapes(SQ, EQT, RTRAP, PARA), work=CIRC(3), a="A, C, D"),
        dict(stars=2, wide=True, prompt="Which shape has 1 pair of parallel sides and 2 right angles? Write the letter.", svg=shapes(RECT, RTRAP, ITRAP), work=CIRC(1), a="B"),
        dict(stars=2, wide=True, prompt="Which shapes have perpendicular sides? Write all the letters.", svg=shapes(SQ, RHOMB, RTRI, HEX), work=CIRC(2), a="A, C"),
        dict(stars=3, wide=True, prompt="Hamad says: “Parallel sides means there are right angles.” Check this parallelogram. Is Hamad right?", svg=pic(PARA, 2),
             work=CNT + fr("Hamad is right: " + pick("yes", "no")), a="2; 0; no"),
        dict(stars=3, wide=True, prompt="Draw a shape with 4 sides. It has 2 right angles and only 1 pair of parallel sides.", multistep=True, a="a trapezoid with 2 right angles"),
    ],
    exit=[
        dict(wide=True, prompt="Which shape has parallel sides and no right angles? Write the letter.", svg=shapes(RECT, PARA, RTRI), work=CIRC(1), a="B"),
        dict(wide=True, prompt="Which one is a right triangle? Write the letter.", svg=shapes(ACUTE, OBT2, RTRI2), work=CIRC(1), a="C"),
    ],
)
L["student_intro"] = "In this lesson we will sort shapes. We look at the sides, then we look at the corners."
finish_warm(L, WARM4, "Give a 7 by 8 array for box 1, a paper corner for box 2, fraction strips for box 3 and a place value chart for box 4.")

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.G.A.2"
L["guide_url"] = ""
L["guide"] = guide(
    one="To sort a shape, check 2 things in order: first the sides (which ones are parallel?), then the corners (which ones are right angles?): “This shape has 1 pair of parallel sides and 2 right angles.”",
    dnm="check the sides first, then the corners, with a tool. Parallel sides do not mean right angles. A right triangle is a right triangle when it is turned too.",
    model="Paper shapes, a paper corner (a right angle) and 2 rulers. On the pictures the parallel sides are red and the right angles are blue.",
    avoid="Judging by look only. Naming the shape and guessing its parts from the name.",
    strands=["multiplication (fluency)", "angles (last week)", "equal fractions (last month)", "subtraction (last term)"],
    checks=["Yes: the lines stay the same distance apart.", "Yes: a paper corner fits.", "No: the lines do not make a right angle."],
    gate="if a student can not say which lines are parallel or which corner is a right angle, re-teach those 2 words with 2 rulers and a paper corner first.",
    vocab=[("parallel", "always the same distance apart"), ("perpendicular", "meet at a right angle"), ("right triangle", "a triangle with 1 right angle")],
    words=["“Which sides are parallel? Show me with 2 rulers.”", "“Put the paper corner in each corner. Does it fit?”", "“Where does this shape go? Why?”"],
    routine="Look at the sides: count the pairs of parallel sides. Look at the corners: count the right angles. Say the sentence. Then sort.",
    route=["Parallel lines, perpendicular lines, a right triangle.", "1 shape: sides, then corners.", "Many shapes: only the parallel sides.",
           "A right triangle that is turned.", "A table with 2 rules.", "Test a claim: Hamad and Sara."],
    ido_watch=["<b>Counts parallel sides, not pairs:</b> “2 sides make 1 pair.”", "<b>Misses the right angle in the turned triangle:</b> “Turn the paper corner too.”"],
    talk="Partner A checks the sides. Partner B checks the corners. Both say “This shape has ___ pairs of parallel sides and ___ right angles.” Swap.",
    wedo_watch=["<b>Puts the parallelogram with the right angles:</b> “Put the paper corner in. Does it fit?”", "<b>Agrees with Sara:</b> “Pick any 2 sides. Do they meet?”"],
    stuck="Give paper shapes. Lay 1 ruler on a side and slide a second ruler to the other side. Then use a paper corner.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper corners and rulers on the tables. Read each question aloud.",
    skip="Protect: sides first, then corners. Leave the ★★★ problems until 1 shape at a time is secure.",
    exits=["B: the parallelogram has parallel sides, and the paper corner does not fit.", "C: the right triangle is turned."],
    show="Show the parallelogram. “It has parallel sides. Does it have right angles? How do you know?”",
    stems="“This shape has ___ pairs of parallel sides.” “This shape has ___ right angles.” “It is a right triangle because it has 1 right angle.”",
    support="Paper shapes, paper corners, 2 rulers, a red pencil and a blue pencil, geoboards.",
)
L["learn_guide"] = gd(intro="In this part we learn how to check a shape.",
                      point="Parallel sides are always the same distance apart. Perpendicular sides meet at a right angle. A right triangle has 1 right angle.",
                      ell="Show the words with 2 arms: “parallel”, then “perpendicular”. Students copy the action and echo.",
                      student="“Parallel: the same distance apart. Perpendicular: a right angle.” Rehearse: choral, partner, on your own.",
                      tier2="Students find 1 parallel pair and 1 right angle on the board, the door and a book.",
                      watch="Students who call slanted lines “not parallel”. Response: “Are they the same distance apart all the way?”")

attach(L, {
    "prereq": [
        N("In this problem we check 2 lines.", "The lines are slanted, and they stay the same distance apart all the way. So they are parallel.", ["Look at the space at the left end.", "Look at the space at the right end.", "The same space: circle yes."],
          "Frame: “They are parallel because they stay the same distance apart.”", "Lay 2 pencils on the lines.", "Circling no because they are slanted. Response: “Is the space the same?”"),
        N("In this problem we check an angle.", "A paper corner fits, so it is a right angle.", ["Put a paper corner on the angle.", "Both sides match.", "Circle yes."],
          "Frame: “It is a right angle because the paper corner fits.”", "Use the corner of a sheet of paper.", "Circling no. Response: “Put the paper corner on it.”"),
        N("In this problem we check where 2 lines meet.", "The lines cross, but they do not make a right angle. So they are not perpendicular.", ["Put a paper corner where the lines meet.", "It does not fit.", "Circle no."],
          "Frame: “They are not perpendicular because there is no right angle.”", "Use a paper corner.", "Circling yes because the lines cross. Response: “Does the paper corner fit?”"),
    ],
    "ido": [
        N("In this problem we check 1 shape.", "Sides first: the top and the bottom are parallel, 1 pair. Then the corners: 2 right angles. The 2 sides at a right angle are perpendicular, so there are 2 pairs of perpendicular sides.",
          ["Sides: the top and the bottom are parallel. Write 1.", "Corners: the paper corner fits 2 times. Write 2.", "Each right angle is 1 pair of perpendicular sides. Write 2."],
          "Frame: “This shape has 1 pair of parallel sides and 2 right angles.”", "Color the parallel sides red. Mark the right angles blue.", "Writing 2 pairs of parallel sides. Response: “2 sides make 1 pair.”", say="“First the sides. Then the corners.”"),
        N("In this problem we look only at the sides.", "A has 2 pairs of parallel sides and D has 1 pair. B and C have no parallel sides.", ["A: 2 pairs. Yes.", "B: no parallel sides.", "C: every side meets the others.", "D: 1 pair. Yes."],
          "Frame: “___ has parallel sides.”", "Lay 2 rulers on 2 sides. Do they stay the same distance apart?", "Leaving out D because it has only 1 pair. Response: “1 pair is enough.”"),
        N("In this problem the triangle is turned.", "The paper corner fits 1 corner, so it is a right triangle. It does not matter how it is turned.", ["Put the paper corner in each corner.", "It fits 1 corner.", "Circle yes."],
          "Frame: “It is a right triangle because it has 1 right angle.”", "Turn the page until 1 side is flat.", "Circling no because it looks slanted. Response: “Turn the paper corner too.”", say="“Turn the paper corner. Does it fit?”"),
    ],
    "wedo": [
        N("In this problem we sort by 2 rules.", "Check the corners to choose the row. Check the sides to choose the column.", ["Right angles: A and C. The others have none.", "Parallel sides: A, B and E.", "A: both. C: a right angle only. B and E: parallel sides only. D: none."],
          "Frame: “___ goes here because it has ___.”", "Sort paper shapes on a big table.", "Putting B with the right angles. Response: “Put the paper corner in.”"),
        N("In this problem we find the right triangles.", "A right triangle has 1 right angle. A and C have 1. C is turned.", ["Put the paper corner in each triangle.", "It fits A and C.", "Write A and C."],
          "Frame: “___ is a right triangle.”", "Turn the page to check C.", "Writing only A. Response: “Turn the paper corner. Try C.”"),
        N("In this problem we check a hexagon.", "Each side has a partner across the shape: 3 pairs. No paper corner fits: 0 right angles.", ["Sides: count 3 pairs.", "Corners: the paper corner is too small. Write 0."],
          "Frame: “A regular hexagon has 3 pairs of parallel sides.”", "Color each pair a different color.", "Writing 6. Response: “Count pairs, not sides.”"),
        N("In this problem we check Sara.", "In a triangle each side meets the other 2 sides. Lines that meet are not parallel. So Sara is wrong.", ["Pick 1 side.", "It meets the other 2 sides.", "So no sides are parallel. Circle False."],
          "Frame: “False. The sides of a triangle always meet.”", "Make a triangle with 3 pencils.", "Circling True. Response: “Show me 2 sides that never meet.”"),
    ],
    "youdo": [
        N("In this problem we check a rectangle.", "The top and the bottom are parallel. The left and the right are parallel. All 4 corners are right angles.", ["Sides: 2 pairs.", "Corners: 4 right angles."],
          "Frame: “A rectangle has 2 pairs of parallel sides and 4 right angles.”", "Use a book as a real rectangle.", "Writing 4 pairs. Response: “2 sides make 1 pair.”", tell="“First the sides. Then the corners.”"),
        N("In this problem we find a right triangle.", "The paper corner fits 1 corner of B.", ["Check each triangle with a paper corner.", "It fits B.", "Write B."],
          "Frame: “B is a right triangle.”", "Use a paper corner.", "Writing C (a big angle). Response: “Does the paper corner fit?”", tell="“Use the paper corner.”"),
        N("In this problem we look for no parallel sides.", "A has 1 pair and C has 2 pairs. The kite has none.", ["A: 1 pair.", "B: no parallel sides.", "C: 2 pairs. Write B."],
          "Frame: “B has no parallel sides.”", "Lay 2 rulers on the sides.", "Writing A. Response: “Look at the top and the bottom of A.”", tell="“Read the word: no.”"),
        N("In this problem we find all the shapes with parallel sides.", "A has 2 pairs, C has 1 pair and D has 2 pairs. The triangle has none.", ["A: yes.", "B: no.", "C: yes.", "D: yes. Write A, C and D."],
          "Frame: “___ has parallel sides.”", "Color the parallel sides red.", "Leaving out C. Response: “1 pair is enough.”", tell="“Check every shape.”"),
        N("In this problem we need 2 things.", "B has 1 pair of parallel sides and 2 right angles. A has 2 pairs. C has no right angles.", ["A: 2 pairs. No.", "B: 1 pair and 2 right angles. Yes.", "C: 1 pair and no right angles. No."],
          "Frame: “B has 1 pair of parallel sides and 2 right angles.”", "Check the sides first. Cross out A.", "Writing C. Response: “Now check the corners.”", tell="“Both parts must be true.”"),
        N("In this problem we look for perpendicular sides.", "Perpendicular sides meet at a right angle. A has 4 right angles and C has 1. B and D have none.", ["Use the paper corner on each shape.", "It fits A and C.", "Write A and C."],
          "Frame: “___ has perpendicular sides because it has a right angle.”", "Mark each right angle blue.", "Writing B. Response: “Put the paper corner in B.”", tell="“Perpendicular sides make a right angle.”"),
        N("In this problem we check Hamad.", "The parallelogram has 2 pairs of parallel sides and 0 right angles. So parallel sides do not mean right angles.", ["Sides: 2 pairs.", "Corners: the paper corner does not fit. 0.", "Hamad is not right. Circle no."],
          "Frame: “Hamad is not right because ___.”", "Lean a paper frame: the sides stay parallel, the corners change.", "Circling yes. Response: “Put the paper corner in.”", tell="“Check it. Then decide.”",
          reveals="Uses 1 shape to test a claim. Skip if overloaded."),
        N("In this problem we draw a shape.", "Draw 1 side straight up. Draw the top and the bottom from it at right angles. Make them different lengths. Then join the ends.", ["Draw a line straight up.", "Draw the top. Draw a longer bottom.", "Join the 2 ends with a slanted side.", "Check: 1 pair of parallel sides, 2 right angles."],
          "Frame: “My shape has 1 pair of parallel sides and 2 right angles.”", "Draw on squared paper.", "Drawing a rectangle. Response: “That has 2 pairs. Make the bottom longer.”", tell="“Start with 1 straight side.”",
          reveals="Builds a shape from its parts. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we need 2 things.", "The parallelogram has parallel sides, and its corners are not right angles.", ["Check the sides.", "Check the corners.", "Write B."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing A. Note it.", reveals="Checks the sides and the corners."),
        N("In this problem we find a right triangle.", "C has 1 right angle. It is turned.", ["Check each corner.", "Write C."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing B (a big angle). Note it.", reveals="Knows a right triangle when it is turned."),
    ],
})


# ---- the tools: the slide's own shapes, checked in the same order: the sides, then the corners
def PR(ps, look, eq, fin, why, echo, pick=None, **say):
    t = dict(t="props", S=[dict(l="ABCDE"[i], p=[list(q) for q in p]) for i, p in enumerate(ps)], look=look, eq=list(eq), fin=fin, why=why, echo=echo)
    if pick: t["pick"] = pick
    if say: t["say"] = say
    return {"k": "shapes2d", "shapes": SHN(ps), "show": ["sides", "angles"], "task": t}


NAMES = [(SQ, "square"), (RECT, "rectangle"), (PARA, "parallelogram"), (RTRAP, "trapezoid"), (ITRAP, "trapezoid"), (RTRI, "right triangle"), (RTRI2, "right triangle"),
         (KITE, "kite"), (RHOMB, "rhombus"), (EQT, "equilateral triangle"), (ACUTE, "isosceles triangle"), (OBT, "scalene triangle"), (OBT2, "scalene triangle"), (HEX, "regular hexagon")]


def SHN(ps): return [next(n for q, n in NAMES if q is p) for p in ps]


T_ = [
    PR([RTRAP], ["par", "ra"], ("The numbers", "1, 2, 2"), "[1] pair of parallel sides and [2] right angles. Each right angle is 1 pair of perpendicular sides: [2].", "Perpendicular sides meet at a right angle.", "<b>1</b> pair of parallel sides, <b>2</b> right angles."),
    PR([PARA, KITE, RTRI, ITRAP], ["par"], ("Parallel sides", "A, D"), "A has 2 pairs and D has 1 pair. Write [A, D].", "1 pair is enough.", "A and D have <b>parallel sides</b>.", ["A", "D"]),
    PR([RTRI2], ["ra"], ("A right triangle?", "yes"), "It has 1 right angle, so it is a right triangle. Circle [yes].", "A right triangle can be turned.", "<b>1</b> right angle: a <b>right triangle</b>.", ra="Turn ~the square corner~. Put it in each corner. It fits ~1 time~.", start="This {triangle} is turned."),
]
W_ = [
    PR([RECT, PARA, RTRI, KITE, ITRAP], ["par", "ra"], ("Sorted", "A | C | B, E | D"), "Both: [A]. Only a right angle: [C]. Only parallel sides: [B, E]. None: [D].", "Every shape fits its row and its column.", "Check the <b>sides</b>. Then check the <b>corners</b>."),
    PR([RTRI, EQT, RTRI2, OBT], ["ra"], ("Right triangles", "A, C"), "A and C have 1 right angle. Write [A, C].", "C is turned, but it has 1 right angle too.", "A right triangle has <b>1 right angle</b>.", ["A", "C"]),
    PR([HEX], ["par", "ra"], ("The numbers", "3, 0"), "[3] pairs of parallel sides and [0] right angles.", "Each side has a partner across the shape.", "A regular hexagon: <b>3 pairs</b>, <b>0</b> right angles.", ra="Put ~a square corner~ in each corner. It does not fit."),
    PR([EQT], ["par"], ("True or false?", "False"), "Sides that meet are not parallel. So Sara is wrong. Circle [False].", "Each side meets the other 2 sides.", "A triangle has <b>no</b> parallel sides.", par="Pick any side. It |meets| the other 2 sides.", start="Look at the 3 {sides}."),
]
Y_ = [
    PR([RECT], ["par", "ra"], ("The numbers", "2, 4"), "[2] pairs of parallel sides and [4] right angles.", "The top goes with the bottom. The left goes with the right.", "A rectangle: <b>2 pairs</b>, <b>4</b> right angles."),
    PR([EQT, RTRI, OBT], ["ra"], ("The right triangle", "B"), "B has 1 right angle. Write [B].", "The square corner fits only B.", "A right triangle has <b>1 right angle</b>.", ["B"]),
    PR([ITRAP, KITE, SQ], ["par"], ("No parallel sides", "B"), "B has 0 pairs. Write [B].", "A has 1 pair. C has 2 pairs.", "The kite has <b>no</b> parallel sides.", ["B"]),
    PR([SQ, EQT, RTRAP, PARA], ["par"], ("Parallel sides", "A, C, D"), "A, C and D have parallel sides. Write [A, C, D].", "1 pair is enough.", "The triangle has <b>no</b> parallel sides.", ["A", "C", "D"]),
    PR([RECT, RTRAP, ITRAP], ["par", "ra"], ("Both parts", "B"), "B has 1 pair and 2 right angles. Write [B].", "A has 2 pairs. C has no right angles.", "Both parts are true for <b>B</b>.", ["B"]),
    PR([SQ, RHOMB, RTRI, HEX], ["ra"], ("Perpendicular sides", "A, C"), "A and C have right angles, so they have perpendicular sides. Write [A, C].", "Perpendicular sides meet at a right angle.", "A right angle means <b>perpendicular</b> sides.", ["A", "C"]),
    PR([PARA], ["par", "ra"], ("Is Hamad right?", "no"), "[2] pairs of parallel sides and [0] right angles. So Hamad is not right. Circle [no].", "This shape has parallel sides and no right angles.", "Parallel sides do <b>not</b> mean right angles.", ra="Put ~a square corner~ in each corner. It does not fit."),
    PR([RTRAP], ["par", "ra"], ("One way", "a trapezoid"), "It has 4 sides, 1 pair of parallel sides and 2 right angles. It is [a trapezoid].", "The top and the bottom have different lengths, so the last side is slanted.", "<b>1</b> pair of parallel sides, <b>2</b> right angles.", start="Here is {one way} to draw it."),
]
E_ = [
    PR([RECT, PARA, RTRI], ["par", "ra"], ("Both parts", "B"), "B has parallel sides and 0 right angles. Write [B].", "A has right angles. C has no parallel sides.", "Check the <b>sides</b>. Then check the <b>corners</b>.", ["B"]),
    PR([ACUTE, OBT2, RTRI2], ["ra"], ("The right triangle", "C"), "C has 1 right angle. Write [C].", "A right triangle can be turned.", "A right triangle has <b>1 right angle</b>.", ["C"]),
]
CORNER = {"k": "angle", "deg": 90}


def card(tool, only=None, extra=None):
    """1 support card: 2 rulers for the sides, a paper corner for the corners, then color."""
    sid, cor = "Lay a ruler on 1 side. Slide a second ruler to the other side. The same space all the way: parallel.", "Put a paper corner in each corner. Count the ones that fit."
    c = [sid] if only == "par" else [cor] if only == "ra" else [sid, cor]
    v = {"par": ["Color each parallel pair 1 color.", "Find the shapes with a color."], "ra": ["Mark each right angle with a small blue square."]}.get(only, ["Color each parallel pair 1 color.", "Mark each right angle with a small blue square."])
    say = {"par": "“The same distance apart: parallel.”", "ra": "“The paper corner fits: a right angle.”"}.get(only, "“First the sides. Then the corners.”")
    return S(c + ([extra] if extra else []), v, say, [tool])


add_support(L, {
    "prereq": [
        S(["Lay 2 pencils on the 2 lines.", "Look at the space at both ends.", "The same space: parallel."], ["Draw 3 short lines from 1 line to the other. All the same length."], "“The same distance apart: parallel.”", [CORNER]),
        S(["Tear a sheet of paper. Keep 1 corner.", "Put the corner on the angle.", "It fits."], ["Draw a small square in the corner."], "“The paper corner fits: a right angle.”", [CORNER]),
        S(["Put a paper corner where the lines meet.", "It does not fit."], ["Draw 2 lines that make a right angle. Compare."], "“No right angle: not perpendicular.”", [CORNER]),
    ],
    "ido": [card(T_[0]), card(T_[1], "par"), card(T_[2], "ra", "Turn the paper corner to match the triangle.")],
    "wedo": [card(W_[0], extra="Put each paper shape in its box in the table."), card(W_[1], "ra", "Turn the paper corner for C."), card(W_[2]),
             S(["Make a triangle with 3 pencils.", "Touch 1 pencil. It meets the other 2."], ["Draw a triangle. Make each side longer. They still cross."], "“Sides that meet are not parallel.”", [W_[3]])],
    "youdo": [card(Y_[0]), card(Y_[1], "ra"), card(Y_[2], "par"), card(Y_[3], "par"), card(Y_[4]), card(Y_[5], "ra"), card(Y_[6]),
              S(["Take a paper rectangle. Cut 1 end with a slanted cut, from the top to the bottom.", "Check with 2 rulers and a paper corner."], ["Draw a side straight up on squared paper.", "Draw a short top and a long bottom. Join the ends."], "“1 pair of parallel sides. 2 right angles.”", [Y_[7]])],
    "exit": [card(E_[0]), card(E_[1], "ra")],
})

ACU = {"k": "shapes2d", "shapes": ["square"], "task": {"t": "corner", "ask": "acute", "list": [[0, 50]]}}
ARR = {"k": "array", "rows": 7, "cols": 8, "showTotal": True}
FB = {"k": "fractionlines", "dens": [4, 8], "marks": ["3/4", "6/8"]}
CM = {"k": "column", "op": "-", "a": 6000, "b": 2450}
warm_guides(L, [
    W("In this box we multiply 7 by 8.", ["Think of 7 rows of 8.", "5 rows are 40. 2 rows are 16.", "40 + 16 = 56."], "7 × 8 is 5 × 8 and 2 × 8 together.",
      "Frame: “7 × 8 = 56.”", "Draw 7 rows of 8 dots. Split them after 5 rows.", "Writing 54 (6 × 9). Response: “Start with 5 × 8.”", [ARR],
      S(["Make 7 rows of 8 counters.", "Split them: 5 rows and 2 rows.", "40 and 16 is 56."], ["Draw a 7 by 8 rectangle. Split it after 5 rows."], "“5 eights and 2 eights.”", [ARR])),
    W("In this box we check an angle.", ["A right angle is a square corner.", "Put a paper corner on the angle.", "The angle opens less: acute. Circle yes."], "An acute angle is smaller than a right angle.",
      "Frame: “It is acute because it is smaller than a right angle.”", "Use a paper corner.", "Circling no. Response: “Put the paper corner on it.”", [ACU],
      S(["Hold a paper corner on the angle.", "The angle is smaller."], ["Draw a right angle. Draw an acute angle inside it."], "“Acute is smaller than a right angle.”", [ACU])),
    W("In this box we find an equal fraction.", ["Fourths to eighths: cut each part in 2.", "3 parts are now 6 parts.", "Write 6."], "Multiply the top and the bottom by the same number: 2.",
      "Frame: “3 fourths is equal to 6 eighths.”", "Fold a strip into fourths, then fold it again.", "Writing 7 (adding 4). Response: “Each part is cut in 2.”", [FB],
      S(["Fold a paper strip into 4 parts. Color 3.", "Fold it 1 more time.", "Count the colored parts: 6."], ["Draw 2 bars of the same length: fourths and eighths."], "“The same size, more parts.”", [FB])),
    W("In this box we subtract.", ["Line up the places.", "Exchange 1 thousand for 10 hundreds.", "6,000 − 2,450 = 3,550."], "There are no hundreds, so exchange 1 thousand first.",
      "Frame: “6,000 − 2,450 = 3,550.”", "Use a place value chart.", "Writing 4,450. Response: “Check: 4,450 + 2,450 is more than 6,000.”", [CM],
      S(["Put 6 thousands on a place value chart.", "Trade 1 thousand for 10 hundreds. Trade 1 hundred for 10 tens.", "Take away 2,450."], ["Draw a number line from 2,450. Jump 550 to 3,000. Jump 3,000 more."], "“Trade first. Then take away.”", [CM])),
])

from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402

RA = lambda *p: {"k": "geoboard", "size": 6, "shapes": [[list(q) for q in s] for s in p], "show": ["sides", "angles"]}
BEST = {
    "warm": [
        [ARR, {"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "countingstick", "step": 8}],
        [ACU, {"k": "angle", "deg": 50}, {"k": "protractor", "deg": 50}],
        [FB, {"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [CM, {"k": "numberline", "from": 2000, "to": 6000, "step": 1000, "jumps": [[2450, 3000, "+550"], [3000, 6000, "+3,000"]]}, {"k": "barmodel", "mode": "compare", "a": 6000, "b": 2450}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["square"], "task": dict(t="lines", ask="par", sets=[dict(l="", a=[[0, 0], [6, 1]], b=[[0, 2.4], [6, 3.4]])], eq=["Parallel?", "yes"], fin="They stay the same distance apart. Circle [yes].", why="Slanted lines can be parallel too.", echo="The same distance apart: <b>parallel</b>.")}],
        [CORNER, {"k": "protractor", "deg": 90}],
        [{"k": "shapes2d", "shapes": ["square"], "task": dict(t="lines", ask="perp", sets=[dict(l="", a=[[0, 3.4], [5.8, 2.4]], b=[[1.4, 0], [3.8, 3.8]])], eq=["Perpendicular?", "no"], fin="The square corner does not fit. Circle [no].", why="Perpendicular lines make a right angle.", echo="No right angle: <b>not</b> perpendicular.")}],
    ],
    "ido": [[t] for t in T_], "wedo": [[t] for t in W_], "youdo": [[t] for t in Y_], "exit": [[t] for t in E_],
}
_sb(L, BEST)
_sst(L, {k: [tuple((v + v)[:2]) for v in rows] for k, rows in BEST.items()})
