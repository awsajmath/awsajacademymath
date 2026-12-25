"""Grade 1 · Unit fractions.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 10 teaching slides, worksheet, answers, true or false, TA pre-teach,
TA worksheet, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: shapes split into equal parts with
1 part shaded, a tower of cubes, groups with 1 group circled, fraction cards and blank shapes to split, big and
uncluttered for SPED / ELL Grade 1 students. Year build yb18 (24 Nov)."""
import re
import svg
from defs._yb18 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, nc, W, towers, labeled,
                        rect_parts, square_grid, circle_parts, tri4, tri_unequal, kite2, blank, frac_cards, cbar, plates, unit_slots, nl100, INK, SHADE, F)
from defs._cc_b1 import obj
from lessons import yes_no
from defs._yb18 import SBOX, BOX
from defs._g2_numberline import nl as NL

# A stacked 1-over-box written with no spaces inside the fraction's tags ("<span/class=...>", valid HTML): the sheet
# renderer's no-wrap regex in render_sheet2._answers ((\S*\s*<span class="box...) otherwise starts inside the
# denominator tag and prints 'class="fd">' as text (seen on this sheet, 24 Nov). Overrides _yb18.fr for this lesson.
UNIT_BOX1 = '<span/class="sfrac"><span/class="fn">1</span><span/class="fd">' + SBOX + '</span></span>'


def fr(text):
    text = text.replace("1/{S}", UNIT_BOX1)
    return f'<p class="frame">{text.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


def frs(*texts):
    return "".join(fr(t) for t in texts)


def cube_tower(n, shaded=(0,), s=44):
    """a vertical tower of n cubes; shaded = cube indexes from the bottom."""
    b = ""
    for j in range(n):
        y = 4 + (n - 1 - j) * s
        b += f'<rect x="4" y="{y}" width="{s*1.3:.0f}" height="{s}" fill="{SHADE if j in shaded else "white"}" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    return svg._svg(s * 1.3 + 8, n * s + 8, b)


def ring_row(kind, n, ring=(0,), s=50, gap=22):
    """n pictures in a row; the ones in `ring` have a circle drawn around them."""
    b = ""
    for i in range(n):
        cx = 6 + s / 2 + i * (s + gap) + 6
        b += obj(kind, cx, 6 + s / 2 + 6, s * 0.85)
        if i in ring:
            b += f'<circle cx="{cx}" cy="{6+s/2+6}" r="{s*0.62}" fill="none" stroke="{INK}" stroke-width="2.6" data-cell="0"/>'
    return nc(svg._svg(24 + n * (s + gap) - gap, s + 24, b))


def ring_plates(groups, kind="ball", per=1, s=36, ring=0):
    """plates() with a thick ring drawn round plate `ring` (the circled group)."""
    pic = plates(groups, kind=kind, per=per, s=s)
    pw = per * (s + 6) + 26
    ph = max((n + per - 1) // per for n in groups) * (s + 4) + 30
    x = 4 + ring * (pw + 16)
    ell = (f'<ellipse cx="{x+pw/2}" cy="{4+ph/2}" rx="{pw/2+3}" ry="{ph/2+3}" fill="none" stroke="{INK}" '
           f'stroke-width="5" data-cell="0"/>')
    # 4 units of room on every side, or the edge cuts the ring
    pic = re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', lambda m: f'viewBox="-4 -4 {float(m[1]) + 8:g} {float(m[2]) + 8:g}"', pic, count=1)
    return pic.replace("</svg>", ell + "</svg>", 1)


def hexagon(r=60):
    import math
    pts = " ".join(f"{4+r+r*math.cos(math.radians(60*i)):.1f},{4+r*0.87+r*math.sin(math.radians(60*i)):.1f}" for i in range(6))
    return svg._svg(2 * r + 8, 2 * r * 0.87 + 8, f'<polygon points="{pts}" fill="#fdf0c8" stroke="{INK}" stroke-width="3" data-cell="0"/>')


WARM4 = [
    calc("7 + 7 =", "14", "Addition", "fluency"),
    Wm(wq("Count the sides.", hexagon()) + fr("{B}"), "6", "Count the sides of the shape.", "Shape", "last term"),
    Wm(wq("Write the number.") + fr("60 + 2 = {B}"), "62", "Write the number: 60 + 2 = ___", "Place value", "last month"),
    Wm(wq("Write the number the arrow is on.", nl100(90), "{B}"), "90", "Write the number the arrow is on.", "Number line", "last week"),
]

FRAC3 = ("{S} parts", "{S} shaded", "1/{S}")

L = dict(
    id="G1_Unit_fractions", warm_h=30, check_h=46,
    tools=["fractionbar", "shapes2d", "counters", "equalgroups"],
    grade="Grade 1",
    title="Unit fractions",
    ican="I can name and write a unit fraction.",
    ccss="1.G.A.3",
    wrm="WRM Year 2 · Summer Block 1 · Step 10",
    prereq=[
        dict(q=wq("Count the equal parts.", tri4(), "{B}"), a="4", slide="Count the equal parts."),
        dict(q=wq("Find 1/2 of 10.", cbar(2, fill=[5, 5]), "{B}"), a="5", slide="Find 1/2 of 10."),
        dict(q=wq("Are the parts equal? Circle Yes or No.", rect_parts([1, 2], w=180, h=90)) + yes_no(), a="no", slide="Are the parts equal? Circle Yes or No."),
    ],
    intro=dict(
        vocab=[("equal parts", "parts that are the same size"), ("unit fraction", "1 equal part of a whole"), ("numerator", "the top number")],
        svg=rect_parts([1, 1, 1], shaded=(0,), w=240, h=90),
        rule="Count the equal parts: that is the bottom number (3). 1 part is shaded: the top number is 1. 1/3 is a unit fraction.",
        stem="There are ___ equal parts. 1 part is shaded. One ___ is shaded.",
    ),
    ido=[
        dict(prompt="Amir shades 1 part. Write the fraction that is shaded.", svg=tri4(shaded=(0,)),
             work=frs(*FRAC3), a="4 equal parts. 1 part shaded. 1/4 is shaded.",
             notes="Check the parts are equal. Count them: 4. 1 part is shaded. Write 1 on top, 4 on the bottom: 1/4."),
        dict(prompt="Write the fraction that is shaded.", svg=cube_tower(3, shaded=(0,)),
             work=frs(*FRAC3), a="3 equal parts. 1 part shaded. 1/3 is shaded.",
             notes="3 equal cubes. 1 is shaded. 1/3 is shaded. Say “one third”."),
        dict(prompt="Write each fraction. Explain what is the same.", svg=labeled([rect_parts([1, 1], (0,), w=90, h=150, vertical=False),
                                                                     rect_parts([1, 1, 1], (0,), w=90, h=150, vertical=False),
                                                                     rect_parts([1, 1, 1, 1], (0,), w=90, h=150, vertical=False)]),
             work=vis(unit_slots()), a="1/2, 1/3, 1/4. All have 1 on top. More parts, so each part is smaller.",
             notes="All 3 have 1 part shaded: the top number is 1. The bottom numbers are 2, 3, 4. More equal parts means each part is smaller."),
    ],
    wedo=[
        dict(prompt="Write the fraction that is circled.", svg=ring_row("ball", 3, ring=(0,)),
             work=frs("{S} parts", "1/{S}"), a="3 equal parts. 1/3 is circled.",
             notes="3 balls: 3 equal parts. 1 is circled. 1/3 is circled."),
        dict(prompt="2/4 is shaded. Is it a unit fraction? Circle yes or no.", svg=circle_parts([90, 90, 90, 90], shaded=(0, 1)),
             work=yes_no(), a="No. 2 parts are shaded. A unit fraction has 1 on top.",
             notes="Count the shaded parts: 2. The top number is 2, not 1. So 2/4 is not a unit fraction."),
        dict(prompt="1/4 is shaded. Is it a unit fraction? Circle yes or no.", svg=circle_parts([90, 90, 90, 90], shaded=(0,)),
             work=yes_no(), a="Yes. 1 part of 4 equal parts. 1 is on top.",
             notes="4 equal parts, 1 shaded. 1 on top: a unit fraction."),
        dict(prompt="Split the square into 2 equal parts. Shade 1 part. Write the fraction.", svg=blank("square", s=100),
             work=fr("1/{S}"), a="1/2 (one line through the middle, 1 part shaded)",
             notes="Draw 1 line through the middle: 2 equal parts. Shade 1. Write 1/2."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=kite2(), work=frs(*FRAC3), a="2 equal parts. 1 part shaded. 1/2 is shaded."),
        dict(stars=1, prompt="Write the fraction that is circled.", svg=ring_row("apple", 4, ring=(0,), s=46, gap=16), work=frs("{S} parts", "1/{S}"),
             a="4 equal parts. 1/4 is circled."),
        dict(stars=1, prompt="Write the fraction that is shaded.", svg=rect_parts([1, 1, 1, 1, 1], shaded=(0,), w=260, h=80), work=fr("1/{S}"), a="1/5 (5 equal parts, 1 shaded)"),
        dict(stars=2, prompt="Circle the shapes with 1 equal part shaded.", svg=labeled([rect_parts([1, 1], (0,), w=150, h=100), tri_unequal((0,), s=140),
                                                                                        circle_parts([90, 90, 90, 90], (0,), r=62)]),
             a="A and C. B has 1 part shaded, but the parts are not equal."),
        dict(stars=2, prompt="Circle the unit fractions.", svg=frac_cards([(1, 2), (2, 3), (3, 4), (1, 4), (1, 3)]), a="1/2, 1/4 and 1/3"),
        dict(stars=2, prompt="1 group is circled. Write the fraction that is circled.", svg=ring_plates([2, 2, 2], kind="ball", per=1, s=36),
             work=frs("{S} groups", "1/{S}"), a="3 equal groups. 1/3 is circled (the first group)."),
        dict(stars=3, prompt="Split the square into 4 equal parts. Shade 1 part. Write the fraction.", svg=blank("square", s=110),
             work=fr("1/{S}"), a="1/4 (4 equal parts, 1 shaded)"),
        dict(stars=3, prompt="Nouf says: “2/3 is a unit fraction.” Is Nouf right? Circle yes or no.", svg=rect_parts([1, 1, 1], shaded=(0, 1), w=240, h=80),
             work=yes_no(), a="No. 2 parts are shaded. A unit fraction has 1 on top."),
    ],
    exit=[
        dict(wide=True, prompt="3 equal parts. 1 part is shaded. Write the fraction.", svg=circle_parts([120, 120, 120], shaded=(0,), r=55),
             work=fr("1/{S}"), a="1/3 (3 equal parts, 1 shaded)"),
        dict(wide=True, prompt="Circle the unit fractions.", svg=frac_cards([(1, 2), (2, 3), (1, 4), (3, 4)]), a="1/2 and 1/4"),
    ],
)
L["student_intro"] = "In this lesson we will find unit fractions. A unit fraction is 1 equal part of a whole. It has 1 on top."
finish_warm(L, WARM4, "Make a double with fingers or cubes; put a counter on each side as you count; build 6 rods and 2 cubes; count in 10s along the line.")

# ---------- Guide D (Y2 Sum B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 10 · Unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1coW1edHMdEfdHv8kXS5Hq9_OVKZMuRVO/view"
L["guide"] = guide(
    one="A unit fraction is 1 of the equal parts of a whole, so it always has 1 on top: “There are ___ equal parts. 1 part is shaded. One ___ is shaded.”",
    dnm="the parts must be equal before we name a fraction. The bottom number is how many equal parts; the top number is 1.",
    model="A shape or bar split into equal parts with 1 part shaded: 1/2, 1/3, 1/4.",
    avoid="Naming a fraction when the parts are not equal. Teaching non-unit fractions (2/3) as new learning: only to say “not a unit fraction”.",
    strands=["addition (fluency)", "shape (last term)", "place value (last month)", "number line (last week)"],
    checks=["A triangle in 4 equal parts.", "1/2 of 10 = 5.", "1 big and 1 small part: not equal."],
    gate="if equal parts is not secure, a fraction cannot be named. Run the instructional assistant pre-teach: fold a paper strip into equal parts, shade 1.",
    vocab=[("equal parts", "the same size"), ("unit fraction", "1 equal part"), ("numerator", "the top number")],
    words=["“Are the parts equal? How many equal parts?”", "“How many parts are shaded?”", "“What goes on top? What goes on the bottom?”",
           "“Is this a unit fraction? How do you know?”"],
    routine="Fold it, shade it, say it, write it.",
    route=["Check the parts are equal.", "Count the equal parts: the bottom number.", "1 part shaded: the top number is 1.",
           "Say the stem; write 1/4.", "Compare 1/2, 1/3, 1/4: all 1 on top. Then define “unit fraction”."],
    ido_watch=["<b>Writes 4/1:</b> “Top is the shaded part: 1. Bottom is all the equal parts: 4.”",
               "<b>Thinks 1/4 is bigger than 1/2 (4 is bigger):</b> lay the bars side by side: more parts, smaller parts."],
    talk="Partner A points to each equal part and counts. Partner B says the stem and writes the fraction. Swap.",
    wedo_watch=["<b>Says 2/4 is a unit fraction:</b> “How many parts are shaded? 2. So not a unit fraction.”",
                "<b>Draws the line away from the middle:</b> fold the paper square first."],
    stuck="Use a paper strip: fold it into 2, 3 or 4 equal parts, shade 1, count the parts together.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper strips, shapes and counters on the tables. Read each question aloud.",
    skip="Protect: equal parts, 1 shaded, write the unit fraction with 1 on top. Leave the ★★★ problems until the first model is secure.",
    exits=["1/3: reads the equal parts and writes a unit fraction.", "1/2 and 1/4: knows a unit fraction has 1 on top."],
    show="Show a circle in 2 equal parts, 1 shaded, and 3 stars with 2 circled. “Which is a unit fraction? How do you know?” (1/2: 1 on top. 2/3 is not.)",
    stems="“There are ___ equal parts.” “1 part is shaded.” “One ___ is shaded.” (one half, one third, one quarter) “It is a unit fraction because it has 1 on top.”",
    support="Paper strips to fold, paper shapes, counters and fraction cards on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: equal parts, unit fraction, numerator.",
                      point="The bottom number tells how many equal parts the whole has. 1 shaded part is a unit fraction: the top number is 1.",
                      ell="Pre-teach 3 words with a paper strip: fold it (equal parts), shade 1 (unit fraction), point to the top number (numerator). Say “one third”, not “one over three”.",
                      student="“There are 3 equal parts. 1 part is shaded. 1/3 is shaded.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper strip into equal parts and shade 1 before writing any fraction. Keep it on the desk.")

FB = lambda d, s=1: {"k": "fractionbar", "den": d, "shaded": s}
attach(L, {
    "prereq": [
        N("In this problem we count the equal parts of a triangle.", "All 4 triangles are the same size: 4 equal parts.",
          ["Check the parts are the same size.", "Count: 1, 2, 3, 4.", "Write 4."], "Frame: “There are 4 equal parts.”",
          "Put a counter on each part.", "Writing 3 (missing the middle part). Response: “Is the middle a part too?”",
          tools=[{"k": "shapes2d", "shape": "triangle"}]),
        N("In this problem we find 1/2 of 10.", "1/2 means 2 equal parts: 10 shared into 2 is 5 in each.",
          ["Look at the 2 equal parts.", "Count one part: 5.", "Write 5."], "Frame: “1/2 of 10 is 5.”",
          "Share 10 counters onto 2 plates.", "Writing 10 or 2. Response: “How many in ONE part?”",
          tools=[{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}]),
        N("In this problem we check if the parts are equal.", "One part is bigger, so the parts are not equal.",
          ["Look at the 2 parts.", "Same size? No.", "Circle no."], "Frame: “The parts are not equal.”",
          "Cut the 2 parts out of paper and lay one on the other.", "Circling yes because there are 2 parts. Response: “Same size? Check.”",
          stuck="Gate: if equal parts is not secure, run the instructional assistant pre-teach first.", tools=[{"k": "shapes2d", "shape": "rectangle"}]),
    ],
    "ido": [
        N("In this problem Amir shades 1 part of a triangle.", "The triangle has 4 equal parts and 1 is shaded, so 1/4 is shaded.",
          ["Check: the 4 parts are equal.", "Count the equal parts: 4.", "Count the shaded parts: 1.", "Write 1/4."],
          "Say “one quarter”. Frame: “1/4 is shaded.”", "Fold a paper triangle into 4; shade 1.",
          "Writing 4/1. Response: “The top is the shaded part. The bottom is all the parts.”", say="“There are 4 equal parts. 1 part is shaded. 1/4 is shaded.”",
          student="“1/4 is shaded.”", tools=[{"k": "shapes2d", "shape": "triangle"}, FB(4)]),
        N("In this problem 1 cube of 3 is shaded.", "3 equal cubes, 1 shaded: 1/3. Each cube is 1 equal part of the tower.",
          ["Count the cubes: 3 equal parts.", "1 cube is shaded.", "Write 1/3."], "Say “one third”.",
          "Build a tower of 3 cubes: 1 red, 2 white.", "Writing 1/2 (counting only the white cubes). Response: “Count ALL the cubes.”",
          student="“1/3 is shaded.”", tools=[FB(3), {"k": "counters", "n": 3}]),
        N("In this problem we compare 1/2, 1/3 and 1/4.", "All have 1 on top: unit fractions. More equal parts means each part is smaller.",
          ["Name each: 1/2, 1/3, 1/4.", "Same: 1 on top.", "Different: the bottom number.", "More parts, smaller parts."],
          "Frame: “They all have 1 on top.”", "Lay 3 paper strips side by side: halves, thirds, quarters.",
          "Thinking 1/4 is biggest (4 is biggest). Response: “Look at the shaded parts. Which is smallest?”",
          student="“1/4 is smaller than 1/2.”", tools=[{"k": "fractionlines", "dens": [2, 3, 4]}, FB(2)]),
    ],
    "wedo": [
        N("In this problem 1 ball of 3 is circled.", "3 balls are 3 equal parts. 1 is circled: 1/3.",
          ["Count the balls: 3 equal parts.", "1 is circled.", "Write 1/3."], "Partner A counts, partner B writes.",
          "Use 3 real balls or counters; circle 1 with a hoop.", "Writing 1/2 (1 circled, 2 not). Response: “The bottom is ALL the parts: 3.”",
          tools=[{"k": "counters", "n": 3}, FB(3)]),
        N("In this problem 2 parts of 4 are shaded.", "A unit fraction has 1 on top. 2/4 has 2 on top, so it is not a unit fraction.",
          ["Count the shaded parts: 2.", "Top number: 2.", "Not 1, so circle no."], "Thumbs down for no. Frame: “It is not a unit fraction.”",
          "Cover the shaded parts and count them.", "Circling yes. Response: “How many parts are shaded?”", tools=[FB(4, 2)]),
        N("In this problem 1 part of 4 is shaded.", "1 equal part is shaded, so 1/4 is a unit fraction.",
          ["Check the parts are equal.", "1 part is shaded.", "1 on top: circle yes."], "Frame: “It is a unit fraction because it has 1 on top.”",
          "Use a paper circle folded into 4.", "Circling no because the bottom is 4. Response: “Look at the top number.”", tools=[FB(4, 1)]),
        N("In this problem we make 1/2.", "1 line through the middle makes 2 equal parts. 1 shaded part is 1/2.",
          ["Draw 1 line through the middle.", "Check the 2 parts are equal.", "Shade 1 part.", "Write 1/2."],
          "Frame: “1/2 is shaded.”", "Fold a paper square in half first.", "Drawing the line away from the middle. Response: “Fold it. Do the parts fit?”",
          tools=[{"k": "shapes2d", "shape": "square"}, FB(2)]),
    ],
    "youdo": [
        N("In this problem a kite has 2 parts.", "2 equal parts, 1 shaded: 1/2.", ["Check the 2 parts are equal.", "Count: 2 equal parts.", "1 is shaded.", "Write 1/2."],
          "Frame: “1/2 is shaded.”", "Fold a paper kite down the middle.", "Writing 2/1. Response: “Shaded part on top.”",
          tell="“Count all the parts first. That is the bottom number.”", tools=[FB(2)]),
        N("In this problem 1 apple of 4 is circled.", "4 apples are 4 equal parts. 1 circled is 1/4.", ["Count the apples: 4.", "1 is circled.", "Write 4, then 1/4."],
          "Frame: “1/4 is circled.”", "Use 4 counters; circle 1.", "Writing 1/3 (only the others). Response: “Count ALL the apples.”",
          tell="“Count every apple, circled or not.”", tools=[{"k": "counters", "n": 4}, FB(4)]),
        N("In this problem a bar has 5 parts.", "5 equal parts, 1 shaded: 1/5.", ["Count the parts: 5.", "1 is shaded.", "Write 1/5."],
          "Say “one fifth”.", "Put a counter on each part.", "Writing 1/4 (missing the shaded part). Response: “Count the shaded part too.”",
          tell="“Count all 5 parts.”", tools=[FB(5)]),
        N("In this problem we check the parts first.", "B has 1 part shaded, but its parts are not equal, so it is not 1/2.",
          ["Look at A: equal parts? Yes.", "Look at B: equal parts? No.", "Look at C: equal parts? Yes.", "Circle A and C."],
          "Frame: “B has parts that are not equal.”", "Cover 2 shapes; check one at a time.", "Circling B. Response: “Are B's parts the same size?”",
          tell="“Check the parts are equal first.”", tools=[{"k": "shapes2d", "shapes": ["rectangle", "triangle", "circle"]}]),
        N("In this problem we find the unit fractions.", "A unit fraction has 1 on top: 1/2, 1/4, 1/3.",
          ["Look at the top number of each card.", "Is it 1?", "Circle 1/2, 1/4 and 1/3."], "Point to each top number and say it.",
          "Cover the bottom numbers with a card.", "Circling 3/4 (bottom 4). Response: “Look at the TOP number.”",
          tell="“Look at the top number only.”", tools=[FB(2, 1), FB(4, 1), FB(3, 1)]),
        N("In this problem 1 group of 3 is circled.", "3 equal groups; 1 group is 1/3 of all the balls.",
          ["Count the groups: 3.", "Are they equal? Yes, 2 in each.", "1 group: write 1/3."], "Frame: “1/3 is circled.”",
          "Put counters on 3 plates, 2 on each.", "Writing 1/6 (counting balls). Response: “Count the groups, not the balls.”",
          tell="“Count the groups.”", tools=[{"k": "equalgroups", "groups": 3, "each": 2, "item": "balls"}]),
        N("In this problem we make 1/4.", "2 lines through the middle make 4 equal parts. 1 shaded is 1/4.",
          ["Draw 1 line down the middle.", "Draw 1 line across the middle.", "Shade 1 part.", "Write 1/4."],
          "Frame: “1/4 is shaded.”", "Fold a paper square in half, then in half again.", "Parts not equal. Response: “Fold it. Do they fit?”",
          tell="“Make 4 parts the same size.”", reveals="Makes a unit fraction. Skip if overloaded.", tools=[{"k": "shapes2d", "shape": "square"}, FB(4)]),
        N("In this problem we check Nouf's idea.", "2/3 has 2 parts shaded, so it is not a unit fraction.",
          ["Count the shaded parts: 2.", "Top number: 2.", "Not 1. Circle no."], "Frame: “Nouf is wrong. 2 parts are shaded.”",
          "Cover the shaded parts and count.", "Agreeing with Nouf. Response: “What is the top number?”",
          tell="“A unit fraction has 1 on top.”", reveals="Rejects a non-unit fraction. Skip if overloaded.", tools=[FB(3, 2)]),
    ],
    "exit": [
        N("In this problem 1 part of 3 is shaded.", "3 equal parts, 1 shaded: 1/3.", ["Count the equal parts: 3.", "1 is shaded.", "Write 1/3."],
          "Read the question aloud.", "Read aloud.", "Writing 3/1 or 1/2. Note it; do not correct during the exit ticket.", reveals="1/3.",
          tools=[{"k": "shapes2d", "shape": "circle"}, FB(3)]),
        N("In this problem we find the unit fractions.", "A unit fraction has 1 on top.", ["Look at the top numbers.", "Circle 1/2 and 1/4."],
          "Read the question aloud.", "Read aloud.", "Circling 3/4. Note it for tomorrow.", reveals="1/2 and 1/4.",
          tools=[FB(2, 1), FB(3, 2), FB(4, 1), FB(4, 3)]),
    ],
})


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
from lessons import _gd


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


_EQ = "Equal parts are the same size, so each part is a fair share of the whole."
for _p, _s in zip(L["prereq"], [
    (["Give a paper triangle cut into 4.", "Lay the 4 parts on top of each other: same size.", "Put a counter on each part. Count: 4."],
     ["Draw the big triangle.", "Dot each small triangle as you count: 1, 2, 3, 4."],
     "“All 4 parts are the same size. There are 4 equal parts.”", [{"k": "shapes2d", "shape": "triangle"}, FB(4, 0)]),
    (["Put 10 counters in a line.", "Share them onto 2 plates, 1 at a time.", "Count one plate: 5."],
     ["Draw 2 boxes.", "Draw 10 dots, 1 in each box in turn.", "Count the dots in one box: 5."],
     "“Half means 2 equal parts. 10 shared into 2 is 5 in each.”", [{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}, {"k": "counters", "n": 10}]),
    (["Cut out the 2 parts of the paper rectangle.", "Put one part on top of the other.", "They do not match: not equal."],
     ["Draw the rectangle.", "Color the small part red, the big part blue.", "Same size? No."],
     "“One part is bigger. The parts are not equal.”", [{"k": "shapes2d", "shape": "rectangle"}, FB(2, 0)]),
]):
    _sup(_p, *_s)
for _p, _s in zip(L["ido"], [
    (["Fold a paper triangle into 4 equal parts.", "Shade 1 part.", "Count all the parts: 4 (bottom). Count shaded: 1 (top)."],
     ["Draw a fraction bar of 4 parts.", "Shade 1 part.", "Write 1 over 4."],
     "“4 equal parts. 1 part is shaded. 1/4 is shaded.” " + _EQ, [{"k": "shapes2d", "shape": "triangle"}, FB(4)]),
    (["Build a tower of 3 cubes: 1 red, 2 white.", "Count all the cubes: 3.", "Count the red cube: 1. Say “one third”."],
     ["Draw 3 boxes in a tower.", "Shade 1 box.", "Write 1 over 3."],
     "“3 equal cubes. 1 is shaded. 1/3 is shaded.”", [FB(3), {"k": "counters", "n": 3}]),
    (["Fold 3 paper strips: halves, thirds, quarters.", "Shade 1 part of each.", "Lay them side by side. Which shaded part is smallest?"],
     ["Draw 3 bars the same length.", "Split them into 2, 3 and 4 equal parts.", "Shade 1 part of each; compare."],
     "“All have 1 on top. More equal parts, so each part is smaller.”", [{"k": "fractionlines", "dens": [2, 3, 4]}, FB(2), FB(3), FB(4)]),
]):
    _sup(_p, *_s)
for _p, _s in zip(L["wedo"], [
    (["Put 3 balls (or counters) in a row.", "Put a hoop around 1 ball.", "Count all: 3. Count in the hoop: 1."],
     ["Draw 3 circles.", "Ring 1 circle.", "Write 1 over 3."],
     "“3 balls are 3 equal parts. 1 is circled: 1/3.”", [{"k": "counters", "n": 3}, FB(3)]),
    (["Fold a paper circle into 4 equal parts.", "Shade 2 parts.", "Count the shaded parts: 2. Is it 1?"],
     ["Draw a bar of 4 parts.", "Shade 2.", "Write 2 over 4. Top is 2, not 1."],
     "“A unit fraction has 1 on top. 2/4 has 2 on top.”", [FB(4, 2)]),
    (["Fold a paper circle into 4 equal parts.", "Shade 1 part.", "Count the shaded parts: 1."],
     ["Draw a bar of 4 parts.", "Shade 1.", "Write 1 over 4. Top is 1."],
     "“1 equal part is shaded. 1 on top: a unit fraction.”", [FB(4, 1)]),
    (["Fold a paper square in half: the edges meet.", "Open it: 2 equal parts.", "Shade 1 part."],
     ["Draw a square.", "Draw 1 line through the middle.", "Shade 1 part. Write 1 over 2."],
     "“The parts fit on top of each other, so they are equal. 1 of 2 is 1/2.”", [{"k": "shapes2d", "shape": "square"}, FB(2)]),
]):
    _sup(_p, *_s)
for _p, _s in zip(L["youdo"], [
    (["Fold a paper kite down the middle.", "The 2 halves match: equal parts.", "Shade 1 part."],
     ["Draw a bar of 2 parts.", "Shade 1.", "Write 1 over 2."],
     "“2 equal parts. 1 shaded. 1/2.”", [FB(2)]),
    (["Put 4 counters in a row.", "Put a ring around 1.", "Count all: 4. In the ring: 1."],
     ["Draw 4 circles.", "Ring 1.", "Write 1 over 4."],
     "“4 apples are 4 equal parts. 1 is circled: 1/4.”", [{"k": "counters", "n": 4}, FB(4)]),
    (["Make a strip of 5 cubes: 1 red, 4 white.", "Count all: 5.", "Count red: 1."],
     ["Draw a bar of 5 equal parts.", "Shade 1.", "Write 1 over 5."],
     "“5 equal parts. 1 shaded. One fifth.”", [FB(5)]),
    (["Cut out the parts of each paper shape.", "Lay the parts on top of each other.", "Match: equal. Do not match: not equal."],
     ["Draw each shape.", "Put a tick mark on the shapes with equal parts.", "Circle A and C."],
     "“B has 1 part shaded, but the parts are not equal, so it is not a unit fraction.”", [{"k": "shapes2d", "shapes": ["rectangle", "triangle", "circle"]}, FB(2), FB(4)]),
    (["Make fraction cards with paper strips: 1/2, 2/3, 3/4, 1/4, 1/3.", "Count the shaded parts on each.", "1 shaded: a unit fraction."],
     ["Draw a bar for each card.", "Shade the top number of parts.", "Circle the bars with 1 part shaded."],
     "“A unit fraction has 1 on top: 1 equal part.”", [FB(2, 1), FB(3, 2), FB(4, 3), FB(4, 1), FB(3, 1)]),
    (["Put 2 counters on each of 3 plates.", "Put a hoop around 1 plate.", "Count the plates: 3. In the hoop: 1 plate."],
     ["Draw 3 circles with 2 dots each.", "Ring 1 circle.", "Write 1 over 3."],
     "“We count the groups, not the balls. 3 equal groups. 1 group is 1/3.”", [{"k": "equalgroups", "groups": 3, "each": 2, "item": "balls"}, FB(3)]),
    (["Fold a paper square in half, then in half again.", "Open it: 4 equal parts.", "Shade 1 part."],
     ["Draw a square.", "Draw 1 line down and 1 line across the middle.", "Shade 1. Write 1 over 4."],
     "“4 parts that are the same size. 1 of 4 is 1/4.”", [{"k": "shapes2d", "shape": "square"}, FB(4)]),
    (["Make a strip of 3 cubes: 2 red, 1 white.", "Count the red cubes: 2.", "2 on top, not 1."],
     ["Draw a bar of 3 parts.", "Shade 2.", "Write 2 over 3."],
     "“2 parts are shaded, so the top is 2. Not a unit fraction.”", [FB(3, 2)]),
]):
    _sup(_p, *_s)
for _p, _s in zip(L["exit"], [
    (["Fold a paper circle into 3 equal parts.", "Shade 1 part.", "Count all: 3. Shaded: 1."],
     ["Draw a bar of 3 parts.", "Shade 1.", "Write 1 over 3."],
     "“3 equal parts. 1 shaded. 1/3.”", [{"k": "shapes2d", "shape": "circle"}, FB(3)]),
    (["Make each card with a paper strip.", "Count the shaded parts.", "1 shaded: circle it."],
     ["Draw a bar for each card: 1/2, 2/3, 1/4, 3/4.", "Shade the top number of parts.", "Circle 1/2 and 1/4."],
     "“1 on top means 1 equal part: a unit fraction.”", [FB(2, 1), FB(3, 2), FB(4, 1), FB(4, 3)]),
]):
    _sup(_p, *_s)

L["warm4_guides"] = [
    _gd(intro="In this box we double 7.", steps=["Show 7 on each hand (5 and 2).", "Put the 5s together: 10.", "Add the 2s: 4. 10 and 4 is 14."],
        point="7 + 7 is 5 + 5 and 2 + 2: 10 and 4 make 14.", ell="Frame: “Double 7 is 14.”", tier2="Use two ten frames with 7 counters each.",
        watch="Writing 13 or 15. Response: “Fill one frame to 10. How many left?”",
        tools=[{"k": "tenframe", "count": 7, "count2": 7}],
        support=dict(concrete=["Put 7 counters on each of 2 ten frames.", "Move 3 to fill the first frame.", "10 and 4 is 14."],
                     visual=["Draw a number line 0 to 20.", "Jump 7 to 7, then 3 to 10, then 4 to 14."],
                     say="“Double 7: 7 and 7. Make 10, then 4 more.”",
                     tools=[{"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 7, "+7"], [7, 10, "+3"], [10, 14, "+4"]]}])),
    _gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on 1 side.", "Count each side once, going around.", "Write 6."],
        point="A side is a straight edge. Mark where you start so you count each side once.", ell="Frame: “It has 6 sides.”", tier2="Trace a paper hexagon with a finger.",
        watch="Counting a side twice (7). Response: “Mark the first side with a dot.”",
        tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
        support=dict(concrete=["Give a pattern-block hexagon.", "Put a lolly stick on each side.", "Count the sticks: 6."],
                     visual=["Draw the hexagon.", "Number each side 1 to 6 as you count."],
                     say="“Each straight edge is 1 side. 6 sides.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    _gd(intro="In this box we write the number 60 + 2.", steps=["60 is 6 tens.", "2 is 2 ones.", "6 tens and 2 ones is 62."],
        point="The tens digit tells the tens and the ones digit tells the ones, so 6 tens and 2 ones is 62.", ell="Frame: “6 tens and 2 ones is 62.”",
        tier2="Build 6 rods and 2 cubes.", watch="Writing 602. Response: “6 tens: the 6 goes in the tens place.”",
        tools=[{"k": "bundles", "tens": 6, "ones": 2}],
        support=dict(concrete=["Build 6 rods of 10 and 2 cubes.", "Count the rods in 10s: 10, 20 ... 60.", "Count on the cubes: 61, 62."],
                     visual=["Draw 6 sticks and 2 dots.", "Write 6 under the sticks, 2 under the dots: 62."],
                     say="“60 is 6 tens. 2 more ones: 62.”", tools=[{"k": "bundles", "tens": 6, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 62}])),
    _gd(intro="In this box we read a number line in 10s.", steps=["Find 0.", "Count the jumps in 10s: 10, 20 ... 90.", "The arrow is on 90. Write 90."],
        point="Each mark is 10 more, so we count in 10s to the arrow.", ell="Frame: “The arrow is on 90.”", tier2="Count in 10s with a finger on each mark.",
        watch="Writing 9 (counting the marks). Response: “Each mark is 10. Count in 10s.”",
        tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 90, "show": "?"}]}],
        support=dict(concrete=["Lay 10 rods of 10 in a line.", "Count in 10s along the rods.", "Stop at the 9th rod: 90."],
                     visual=["Draw a line 0 to 100 with marks every 10.", "Jump 10 at a time to the arrow: 90."],
                     say="“Each jump is 10. 10, 20, 30 ... 90.”",
                     tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 90, "show": "?"}]}, {"k": "bundles", "tens": 9, "ones": 0}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 7, "+7"], [7, 10, "+3"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 7], "answer": 14}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "bundles", "tens": 6, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 62}, {"k": "base10", "a": 60, "b": 2, "op": "+", "cols": ["T", "O"], "answer": 62}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 90, "show": "?"}]}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "base10", "a": 90, "op": "show", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "paperfold", "shape": "strip", "parts": 4}],
        [{"k": "equalgroups", "groups": 2, "each": 5, "item": "counters"}, {"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "counters", "n": 10}],
        [{"k": "fractionbar", "den": 2, "shaded": 0}, {"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "paperfold", "shape": "strip", "parts": 2}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 5, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 5, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}],
        [{"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 2}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 2}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 3, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[0, 7, "+7"], [7, 10, "+3"], [10, 14, "+4"]]}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "base10", "a": 60, "b": 2, "op": "+", "cols": ["T", "O"], "answer": 62}, {"k": "bundles", "tens": 6, "ones": 2}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": 90, "show": "?"}]}, {"k": "bundles", "tens": 9, "ones": 0}),
    ],
    "prereq": [
        ({"k": "partition", "shape": "rectangle", "parts": 4}, {"k": "shapes2d", "shape": "triangle"}),
        ({"k": "sharemat", "total": 10, "groups": 2, "mode": "share"}, {"k": "dotcards", "n": 10, "layout": "scatter"}),
        ({"k": "partition", "shape": "rectangle", "parts": 2}, {"k": "fractionbar", "den": 2, "shaded": 0}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "fractionbar", "den": 3, "shaded": 1}, {"k": "counters", "n": 3}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "wedo": [
        ({"k": "counters", "n": 3}, {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 2}, {"k": "fractionbar", "den": 4, "shaded": 2}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "counters", "n": 4}, {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "fractionbar", "den": 5, "shaded": 1}, {"k": "fractioncircles", "den": 5, "shaded": 1}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "shapes2d", "shapes": ["rectangle", "triangle", "circle"]}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "shapes2d", "shape": "square"}),
        ({"k": "fractionbar", "den": 3, "shaded": 2}, {"k": "fractioncircles", "den": 3, "shaded": 2}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "fractionbar", "den": 3, "shaded": 1}),
        ({"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 7 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'count2': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 + 2 with your number cards.', choices=[61, 62, 63], answer=62, correct_when='Shows 62 (the number cards): 62', tool={'k': 'bundles', 'tens': 6, 'ones': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[89, 90, 91], answer=90, correct_when='Points to or taps 90: 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 90, 'show': '?'}]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'fractionbar', 'den': 4, 'shaded': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'equalgroups', 'groups': 2, 'each': 5, 'item': 'counters'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'fractionbar', 'den': 2, 'shaded': 0}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 4 equal parts. 1 part shaded. a quarter is shaded.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='1 third', correct_when='Points to or taps 1 third: 3 equal parts. 1 part shaded. a third is shaded.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___/___, ___/___, ___/___. All have ___ on top. More parts, so each part is smaller.', correct_when='Says a half, a third, a quarter. All have 1 on top. More parts, so each part is smaller. (or holds up the cards): a half ...', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='1 third', correct_when='Points to or taps 1 third: 3 equal parts. a third is circled.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a unit fraction?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 2 parts are shaded. A unit fraction has 1 on top.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a unit fraction?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 1 part of 4 equal parts. 1 is on top.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: a half (one line through the middle, 1 part shaded)', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 half', '1 third', '1 quarter'], answer='1 half', correct_when='Points to or taps 1 half: 2 equal parts. 1 part shaded. a half is shaded.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: 4 equal parts. a quarter is circled.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '1 quarter', '1 fifth'], answer='1 fifth', correct_when='Points to or taps 1 fifth: a fifth (5 equal parts, 1 shaded)', tool={'k': 'fractionbar', 'den': 5, 'shaded': 1}),
        dict(mode='point', prompt='Point to the shapes with 1 equal part shaded.', correct_when='Points to A and C. B has 1 part shaded, but the parts are not equal.', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='point', prompt='Point to the unit fractions.', correct_when='Points to a half, a quarter and a third', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='1 third', correct_when='Points to or taps 1 third: 3 equal groups. a third is circled (the first group).', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='1 quarter', correct_when='Points to or taps 1 quarter: a quarter (4 equal parts, 1 shaded)', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nouf right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 2 parts are shaded. A unit fraction has 1 on top.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='1 third', correct_when='Points to or taps 1 third: a third (3 equal parts, 1 shaded)', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
        dict(mode='point', prompt='Point to the unit fractions.', correct_when='Points to a half and a quarter', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
    ],
})
