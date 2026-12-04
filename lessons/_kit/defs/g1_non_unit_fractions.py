"""Grade 1 · Non-unit fractions.
Sources: WRM Y2 Summer Block 1 (Fractions) Step 11 teaching slides and its Guide D teaching guide (Curriculum Hub).
Grade 1 support-block lesson (follows Unit fractions). Pictures are redrawn: shapes, bars and cube towers split into
equal parts with more than 1 part shaded, groups with some circled, fraction cards (always stacked, never a slash).
Year build yb23 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb23 import (N, attach, finish_warm, guide, gd, vis, big, fr, frs, frf, pick, choices, TF, wq, Wm, calc, nc, W,
                        rect_parts, circle_parts, tri4, square_grid, frac_cards, labeled, slots, cards, F, INK)
from defs.g1_unit_fractions import cube_tower, ring_row
from defs._k_w09 import trk

FR3 = (frs("{S} equal parts", "{S} parts shaded") + frf("{F}"))


def sq4(shaded=(), s=130, write=False):
    out = square_grid(2, 2, shaded=shaded, s=s)
    return W(out) if write else out


WARM4 = [
    calc("10 − 4 =", "6", "Subtraction", "fluency"),
    Wm(wq("Count the money: 10 dh and 5 dh.") + fr("{B} dh"), "15", "10 dh + 5 dh = ___ dh", "Money", "last term"),
    Wm(wq("Write in order. Smallest first.", cards([45, 54, 40], w=80, h=60, fs=32), None) + vis(slots(3)), "40, 45, 54", "Order 45, 54, 40. Smallest first.", "Order", "last month"),
    Wm(wq("Count in 10s.", trk([30, 40, 50, None], cell=60, h=56, fs=28)), "60", "Count in 10s: 30, 40, 50, ___", "Counting", "last week"),
]

L = dict(
    id="G1_Non_unit_fractions", warm_h=30, check_h=46,
    tools=["fractionbar", "shapes2d", "counters", "fractionlines"],
    grade="Grade 1",
    title="Non-unit fractions",
    ican="I can name and write a fraction with more than 1 part shaded.",
    ccss="1.G.A.3, 3.NF.A.1",
    wrm="WRM Year 2 · Summer Block 1 · Step 11",
    prereq=[
        dict(q=wq("How many equal parts?", rect_parts([1, 1, 1], w=210, h=80), "{B}"), a="3", slide="How many equal parts?"),
        dict(q=wq("How many parts are shaded?", tri4(shaded=(0, 1, 2), s=110), "{B}"), a="3", slide="How many parts are shaded?"),
        dict(q=wq("Are the parts equal? Circle.", rect_parts([1, 2], w=180, h=80)) + yes_no(), a="no", slide="Are the parts equal?"),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: parts shaded"), ("denominator", "the bottom number: equal parts"),
               ("non-unit fraction", "more than 1 part, top number greater than 1")],
        svg=tri4(shaded=(0, 1, 2), s=150),
        rule="Count all the equal parts: that is the bottom number (4). Count the shaded parts: that is the top number (3). 3/4 is shaded.",
        stem="There are ___ equal parts. ___ parts are shaded.",
    ),
    ido=[
        dict(prompt="Write the shaded fraction.", svg=tri4(shaded=(0, 1, 2), s=160), work=FR3, a="4 equal parts. 3 parts shaded. 3/4 is shaded.",
             notes="Check the parts are equal. Count all of them: 4, the bottom number. Count the shaded parts: 3, the top number. 3/4."),
        dict(prompt="Write the shaded fraction.", svg=rect_parts([1, 1, 1], shaded=(0, 2), w=120, h=240, vertical=False), work=frf("{F}"),
             a="3 equal parts. 2 parts shaded. 2/3 is shaded.", notes="The shaded parts do not have to touch. Count them: 2. 2/3."),
        dict(prompt="Which is a non-unit fraction? Circle A or B.", svg=labeled([rect_parts([1, 1, 1], (0,), w=200, h=80), rect_parts([1, 1, 1], (0, 1), w=200, h=80)], gap=50),
             work=choices(["A", "B"]), a="B: 2/3. A is 1/3, a unit fraction.",
             notes="A: 1 part shaded, 1/3, a unit fraction. B: 2 parts shaded, 2/3. The top number is more than 1: a non-unit fraction."),
    ],
    wedo=[
        dict(prompt="Write the circled fraction.", svg=ring_row("ball", 3, ring=(0, 1)), work=frf("{F}"),
             a="3 equal parts. 2 circled. 2/3 is circled.", notes="3 balls: 3 equal parts. 2 are circled: 2/3."),
        dict(prompt="Write the shaded fraction.", svg=cube_tower(4, shaded=(0, 1), s=46), work=frf("{F}"), a="2/4",
             notes="4 equal cubes. 2 are shaded: 2/4."),
        dict(prompt="Circle the non-unit fractions.", svg=labeled([circle_parts([90, 90, 90, 90], (0, 1), r=52), circle_parts([90, 90, 90, 90], (0,), r=52),
                                                                    rect_parts([1, 1, 1, 1, 1], (0, 1, 2), w=170, h=70)], gap=40),
             a="A (2/4) and C (3/5). B is 1/4.", notes="Count the shaded parts. More than 1? A: 2, yes. B: 1, no. C: 3, yes."),
        dict(prompt="Shade 3/4 of the square.", svg=sq4(write=True), a="any 3 of the 4 parts shaded",
             notes="4 equal parts: the bottom number. Shade 3 of them: the top number."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the shaded fraction.", svg=rect_parts([1, 1, 1, 1, 1], shaded=(0, 1, 2), w=260, h=80), work=frf("{F}"),
             a="5 equal parts. 3 shaded. 3/5"),
        dict(stars=1, prompt="Write the shaded fraction.", svg=circle_parts([120, 120, 120], shaded=(0, 1), r=62), work=frf("{F}"), a="2/3"),
        dict(stars=1, prompt="Write the shaded fraction.", svg=cube_tower(4, shaded=(0, 1, 2), s=42), work=frf("{F}"), a="3/4"),
        dict(stars=2, prompt="Circle the non-unit fractions.", svg=frac_cards([(1, 2), (3, 4), (2, 3), (1, 5), (4, 5)]), a="3/4, 2/3 and 4/5"),
        dict(stars=2, prompt="Write the circled fraction.", svg=ring_row("apple", 4, ring=(0, 1, 2), s=46, gap=16), work=frf("{F}"), a="3/4"),
        dict(stars=2, prompt="Shade 2/5 of the bar.", svg=rect_parts([1, 1, 1, 1, 1], w=280, h=80, write=True), a="any 2 of the 5 parts shaded"),
        dict(stars=3, prompt="Tiny says: “3/3 is not a fraction.” Circle True or False.", svg=circle_parts([120, 120, 120], shaded=(0, 1, 2), r=56),
             work=TF, a="False. 3/3 is a fraction: 3 of 3 equal parts, the whole."),
        dict(stars=3, prompt="Circle the shape that shows 2/4.", svg=labeled([sq4((0, 3), s=100), rect_parts([1, 2, 1], (0, 1), w=150, h=80),
                                                                              circle_parts([90, 90, 90, 90], (0,), r=50)], gap=36),
             work=choices(["A", "B", "C"]), a="A. B has parts that are not equal. C shows 1/4."),
    ],
    exit=[
        dict(wide=True, prompt="5 equal parts. 4 parts are shaded. Write the fraction.", svg=rect_parts([1, 1, 1, 1, 1], shaded=(0, 1, 2, 3), w=280, h=90), work=frf("{F}"), a="4/5"),
        dict(wide=True, prompt="Circle the non-unit fraction.", svg=frac_cards([(1, 3), (2, 3), (1, 2)]), a="2/3"),
    ],
)
L["student_intro"] = "In this lesson we will write fractions with more than 1 part shaded. The top number is greater than 1."
finish_warm(L, WARM4, "Count back on fingers from 10; count the coins: 10, then 5 more; build each number with rods and cubes; count in 10s on the hundred square.")

# ---------- Guide D (Y2 Sum B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 1 · Step 11 · Non-unit fractions"
L["guide_url"] = "https://drive.google.com/file/d/1mfH8jsTQnorq7t0eg4yy_B-UHpw37gZI/view"
L["guide"] = guide(
    one="A non-unit fraction has more than 1 equal part shaded, so its top number is greater than 1: “There are ___ equal parts. ___ parts are shaded. ___/___ is shaded.”",
    dnm="count ALL the equal parts for the bottom number and only the shaded parts for the top number. 3/3 is a fraction: the whole.",
    model="Shapes, bars and cube towers split into equal parts with several parts shaded; side by side with the unit fraction.",
    avoid="Counting only 1 shaded part. Saying 3/3 is not a fraction. Naming a fraction when the parts are not equal.",
    strands=["subtraction (fluency)", "money (last term)", "order (last month)", "counting (last week)"],
    checks=["A bar in 3 equal parts.", "3 parts shaded.", "1 big and 1 small part: not equal."],
    gate="if students cannot count equal parts and shaded parts, fold paper strips again (Unit fractions) before writing non-unit fractions.",
    vocab=[("numerator", "the top number: parts shaded"), ("denominator", "the bottom number: equal parts"),
           ("non-unit fraction", "more than 1 part, top number greater than 1")],
    words=["“How many equal parts altogether?”", "“How many parts are shaded?”", "“Is it a unit fraction or a non-unit fraction? How do you know?”"],
    routine="Check equal, count all, count shaded, say it, write it.",
    route=["Check the parts are equal.", "Count all the equal parts: the bottom number.", "Count the shaded parts: the top number.",
           "Say the stem; write 3/4.", "Compare with a unit fraction: what is the same, what is different?"],
    ido_watch=["<b>Writes 1/4 for 3 shaded:</b> “Count every shaded part. How many?”",
               "<b>Writes 3/1 or 4/3:</b> “Top: the shaded parts. Bottom: all the equal parts.”"],
    talk="Partner A counts all the parts. Partner B counts the shaded parts. Together say the stem and write the fraction. Swap.",
    wedo_watch=["<b>Calls 1/4 a non-unit fraction:</b> “How many parts are shaded? 1. So it is a unit fraction.”",
                "<b>Shades 4 parts for 3/4:</b> “The top number tells how many to shade.”"],
    stuck="Use a paper strip folded into equal parts; color the parts one at a time while counting.",
    indep="Check every student's first ★ problem within 2 minutes. Keep paper strips, shapes and counters on the tables. Read each question aloud.",
    skip="Protect: count all parts, count shaded parts, write the fraction. Leave the ★★★ problems until that is secure.",
    exits=["4/5: counts shaded and all parts.", "2/3: tells a non-unit fraction from a unit fraction."],
    show="Show a bar with 2 of 3 shaded and a circle with 1 of 4 shaded. “Which is a non-unit fraction? How do you know?”",
    stems="“There are ___ equal parts.” “___ parts are shaded.” “___/___ is shaded.” “It is a non-unit fraction because the top number is more than 1.”",
    support="Paper strips, paper shapes, counters and fraction cards on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: numerator, denominator, non-unit fraction.",
                      point="The denominator tells how many equal parts make the whole. The numerator tells how many of them we count. 3/4 is 3 of 4 equal parts.",
                      ell="Point to the top number: “numerator, the parts shaded”. Point to the bottom: “denominator, all the equal parts”. Say “three quarters”, not “three over four”.",
                      student="“There are 4 equal parts. 3 parts are shaded. 3/4 is shaded.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper strip into 4, color 3 parts one at a time while counting 1, 2, 3, then write 3/4.")

FB = lambda d, s: {"k": "fractionbar", "den": d, "shaded": s}
SH = lambda shape: {"k": "shapes2d", "shape": shape}
attach(L, {
    "prereq": [
        N("In this problem we count equal parts.", "The bar is split into 3 equal parts.", ["Check they are the same size.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “There are 3 equal parts.”", "Put a counter on each part.", "Writing 2 (counting the lines). Response: “Count the parts, not the lines.”",
          tools=[FB(3, 0)]),
        N("In this problem we count shaded parts.", "3 of the parts are shaded.", ["Touch each shaded part.", "Count: 1, 2, 3.", "Write 3."],
          "Frame: “3 parts are shaded.”", "Put a counter on each shaded part.", "Writing 4 (all parts). Response: “Only the shaded parts.”",
          tools=[SH("triangle")]),
        N("In this problem we check if the parts are equal.", "One part is bigger, so the parts are not equal: we cannot name a fraction yet.",
          ["Look at the 2 parts.", "Same size? No.", "Circle no."], "Frame: “The parts are not equal.”",
          "Cut the 2 parts out of paper and lay one on the other.", "Circling yes because there are 2 parts. Response: “Same size? Check.”",
          stuck="Gate: if equal parts is not secure, revisit Unit fractions first.", tools=[SH("rectangle")]),
    ],
    "ido": [
        N("In this problem a triangle has 3 parts shaded.", "4 equal parts and 3 are shaded, so 3/4 is shaded.",
          ["Check the parts are equal.", "Count all the parts: 4.", "Count the shaded parts: 3.", "Write 3/4."], "Say “three quarters”.",
          "Fold a paper triangle into 4; color 3.", "Writing 1/4 (one shaded part). Response: “Count every shaded part.”",
          say="“How many equal parts altogether? How many are shaded?”", student="“3/4 is shaded.”", tools=[SH("triangle"), FB(4, 3)]),
        N("In this problem the shaded parts do not touch.", "2 of 3 equal parts are shaded: 2/3. They do not need to be next to each other.",
          ["Count all the parts: 3.", "Count the shaded parts: 2.", "Write 2/3."], "Say “two thirds”.",
          "Cover the white part with a hand.", "Writing 1/3 (counting one block). Response: “Count the shaded parts one by one.”", tools=[FB(3, 2)]),
        N("In this problem we compare 1/3 and 2/3.", "Both have 3 equal parts. 1/3 has 1 shaded: a unit fraction. 2/3 has 2: a non-unit fraction.",
          ["A: 1 shaded, 1/3.", "B: 2 shaded, 2/3.", "Top number more than 1: B.", "Circle B."], "Frame: “2/3 is a non-unit fraction because 2 parts are shaded.”",
          "Lay 2 paper strips side by side.", "Circling A. Response: “Which has more than 1 part shaded?”", tools=[{"k": "fractionlines", "dens": [3, 3]}, FB(3, 2)]),
    ],
    "wedo": [
        N("In this problem 2 balls of 3 are circled.", "3 balls are 3 equal parts. 2 circled: 2/3.", ["Count the balls: 3.", "Count the circled balls: 2.", "Write 2/3."],
          "Partner A counts all, partner B counts circled.", "Use 3 counters; circle 2 with a loop.", "Writing 2/1. Response: “Bottom: all the balls.”",
          tools=[{"k": "counters", "n": 3}, FB(3, 2)]),
        N("In this problem 2 cubes of 4 are shaded.", "4 equal cubes, 2 shaded: 2/4.", ["Count all the cubes: 4.", "Count the shaded cubes: 2.", "Write 2/4."],
          "Say “two quarters”.", "Build a tower: 2 red, 2 white.", "Writing 2/2 (counting the white). Response: “Count ALL the cubes.”", tools=[FB(4, 2)]),
        N("In this problem we find non-unit fractions.", "A non-unit fraction has more than 1 part shaded: A (2/4) and C (3/5).",
          ["A: 2 shaded. Yes.", "B: 1 shaded. No.", "C: 3 shaded. Yes.", "Circle A and C."], "Thumbs up for yes, down for no.",
          "Cover 2 shapes; look at one at a time.", "Circling B. Response: “How many parts are shaded?”", tools=[FB(4, 2), FB(5, 3)]),
        N("In this problem we shade 3/4.", "The bottom number 4 is the equal parts; the top number 3 is how many to shade.",
          ["The square has 4 equal parts.", "Shade 1, 2, 3 parts.", "Say “3/4 is shaded.”"], "Frame: “I shaded 3 of 4 equal parts.”",
          "Color 3 parts of a paper square.", "Shading 4 parts. Response: “The top number says how many.”", tools=[FB(4, 3)]),
    ],
    "youdo": [
        N("In this problem a bar has 5 parts.", "5 equal parts, 3 shaded: 3/5.", ["Count all the parts: 5.", "Count the shaded parts: 3.", "Write 3/5."],
          "Say “three fifths”.", "Put a counter on each part.", "Writing 3/2 (shaded and white). Response: “Bottom: ALL the parts.”",
          tell="“Count all the parts first.”", tools=[FB(5, 3)]),
        N("In this problem a circle has 3 parts.", "3 equal parts, 2 shaded: 2/3.", ["Count all the parts: 3.", "Count the shaded parts: 2.", "Write 2/3."],
          "Say “two thirds”.", "Fold a paper circle into 3.", "Writing 1/3. Response: “How many are shaded?”",
          tell="“Count every shaded part.”", tools=[FB(3, 2)]),
        N("In this problem a tower has 4 cubes.", "4 equal cubes, 3 shaded: 3/4.", ["Count all the cubes: 4.", "Count the shaded cubes: 3.", "Write 3/4."],
          "Say “three quarters”.", "Build the tower with cubes.", "Writing 3/1. Response: “Bottom: all the cubes.”",
          tell="“Top: shaded. Bottom: all.”", tools=[FB(4, 3)]),
        N("In this problem we find the non-unit fractions.", "A non-unit fraction has a top number greater than 1: 3/4, 2/3, 4/5.",
          ["Look at each top number.", "Is it more than 1?", "Circle 3/4, 2/3 and 4/5."], "Point to each top number and say it.",
          "Cover the bottom numbers with a card.", "Circling 1/2 or 1/5. Response: “Is the top number more than 1?”",
          tell="“Look at the top number only.”", tools=[FB(4, 3), FB(5, 4)]),
        N("In this problem 3 apples of 4 are circled.", "4 apples are 4 equal parts. 3 circled: 3/4.", ["Count the apples: 4.", "Count the circled apples: 3.", "Write 3/4."],
          "Frame: “3/4 is circled.”", "Use 4 counters; circle 3.", "Writing 3/1 or 1/4. Response: “Count all; count circled.”",
          tell="“Count every apple, circled or not.”", tools=[{"k": "counters", "n": 4}, FB(4, 3)]),
        N("In this problem we shade 2/5.", "The bar has 5 equal parts; shade 2 of them.", ["Count the parts: 5.", "Shade 2 parts.", "Say “2/5 is shaded.”"],
          "Frame: “I shaded 2 of 5 equal parts.”", "Color 2 parts of a paper strip.", "Shading 5 or 3. Response: “The top number says how many.”",
          tell="“The top number tells how many to shade.”", tools=[FB(5, 2)]),
        N("In this problem we check Tiny's idea.", "3/3 is a fraction: 3 of 3 equal parts, the whole shape.",
          ["Count all the parts: 3.", "Count the shaded parts: 3.", "3/3 is a fraction. Circle False."], "Frame: “False. 3/3 is the whole.”",
          "Fold a paper circle into 3; color all 3.", "Circling True. Response: “How many parts? How many shaded? Write it.”",
          tell="“All parts shaded is still a fraction.”", reveals="Knows 3/3 is the whole. Skip if overloaded.", tools=[FB(3, 3)]),
        N("In this problem we find 2/4.", "A: 4 equal parts, 2 shaded: 2/4. B: parts not equal. C: 1/4.",
          ["Check each shape: equal parts?", "Count all and shaded.", "A is 2/4. Circle A."], "Frame: “A shows 2/4 because ___.”",
          "Cut out the shapes and fold.", "Circling B (2 shaded). Response: “Are B's parts equal?”",
          tell="“Check the parts are equal first.”", reveals="Checks equal parts and both numbers. Skip if overloaded.", tools=[FB(4, 2)]),
    ],
    "exit": [
        N("In this problem 4 parts of 5 are shaded.", "5 equal parts, 4 shaded: 4/5.", ["Count all: 5.", "Count shaded: 4.", "Write 4/5."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 1/5 or 5/4. Note it for tomorrow.", reveals="4/5.", tools=[FB(5, 4)]),
        N("In this problem we find the non-unit fraction.", "2/3 has a top number greater than 1.", ["Look at the top numbers.", "Circle 2/3."],
          "Read the question aloud.", "Read aloud.", "Circling 1/3. Note it.", reveals="2/3.", tools=[FB(3, 1), FB(3, 2)]),
    ],
})


# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)



def NAME(n, d, what="shape", shaded="shaded"):
    return SUP([f"Fold a paper {what} into {d} equal parts (or use {d} cubes).", f"Color {n} parts, counting 1 to {n}.", f"All parts: {d}, the bottom number. Colored: {n}, the top number."],
               [f"Draw a bar with {d} equal parts.", f"Shade {n} parts.", f"Write {d} on the bottom and {n} on top."],
               f"“There are {d} equal parts. {n} parts are {shaded}. {n} out of {d} equal parts: the top number counts the parts, the bottom number names their size.”",
               [FB(d, n), {"k": "fractionlines", "dens": [d], "marks": [{"den": d, "num": n}]}])


def SHADE(n, d, what):
    return SUP([f"Fold a paper {what} into {d} equal parts.", f"Color {n} of them, counting 1 to {n}."], [f"Count the parts on the picture: {d}.", f"Shade {n}, one at a time."],
               f"“The bottom number {d} is the equal parts. The top number {n} says how many to shade.”", [FB(d, n)])


add_support(L, {
    "prereq": [
        SUP(["Fold a paper strip into 3 equal parts.", "Put a counter on each part: 3."], ["Number the parts on the picture: 1, 2, 3."], "“We count the parts, not the lines.”", [FB(3, 0)]),
        SUP(["Put a counter on each shaded part of a paper triangle.", "Count the counters: 3."], ["Tick each shaded part as you count."], "“Only the shaded parts: 3.”", [FB(4, 3)]),
        SUP(["Cut the 2 parts out of paper.", "Lay one on the other: not the same size."], ["Draw the line in the middle: the parts do not match."], "“Equal parts are the same size. These are not.”",
            [FB(2, 0)]),
    ],
    "ido": [NAME(3, 4, "triangle"), NAME(2, 3, "strip"),
            SUP(["Fold 2 paper strips into 3 equal parts.", "Color 1 part of A and 2 parts of B.", "B has more than 1 part colored: non-unit."], ["Put the 2 bars one above the other.", "Count the shaded parts: 1 and 2."],
                "“Same equal parts. 1 shaded is a unit fraction; more than 1 shaded is a non-unit fraction.”", [{"k": "fractionlines", "dens": [3, 3], "marks": [{"den": 3, "num": 1}, {"den": 3, "num": 2}]}, FB(3, 2)])],
    "wedo": [NAME(2, 3, "plate with 3 balls", "circled"), NAME(2, 4, "cube tower"),
             SUP(["Build each fraction with fraction strips: 2 quarters, 1 quarter, 3 fifths.", "More than 1 part: non-unit."], ["Write the top number under each picture: 2, 1, 3.", "Ring the ones more than 1."],
                 "“A non-unit fraction has more than 1 part: A and C.”", [FB(4, 2), FB(4, 1), FB(5, 3)]),
             SHADE(3, 4, "square")],
    "youdo": [NAME(3, 5, "strip"), NAME(2, 3, "circle"), NAME(3, 4, "cube tower"),
              SUP(["Build each card with fraction strips.", "Look at the top number: more than 1?"], ["Underline each top number.", "Ring 3/4, 2/3 and 4/5."],
                  "“The top number counts the parts: more than 1 makes a non-unit fraction.”", [{"k": "fractionlines", "dens": [2, 3, 4, 5], "marks": [{"den": 4, "num": 3}, {"den": 3, "num": 2}, {"den": 5, "num": 4}]}]),
              NAME(3, 4, "plate with 4 apples", "circled"), SHADE(2, 5, "strip"),
              SUP(["Fold a paper circle into 3 equal parts.", "Color all 3: the whole circle.", "Write it: 3 out of 3."], ["Draw a bar of 3 parts; shade all 3.", "It is 1 whole."],
                  "“3/3 is a fraction: all 3 of 3 equal parts, the whole.”", [FB(3, 3)]),
              SUP(["Cut out A, B and C from paper and fold each.", "B's parts are not the same size.", "A has 2 of 4 equal parts shaded."], ["Check equal parts first, then count shaded: A 2/4, C 1/4."],
                  "“Equal parts first, then count: only A is 2 out of 4 equal parts.”", [FB(4, 2)])],
    "exit": [NAME(4, 5, "strip"),
             SUP(["Build 1/3, 2/3 and 1/2 with fraction strips.", "Only 2/3 has more than 1 part."], ["Underline each top number; ring the one more than 1."],
                 "“2/3 is a non-unit fraction: 2 parts.”", [FB(3, 1), FB(3, 2), FB(2, 1)])],
})
L["warm4_guides"] = [
    gd(intro="In this box we subtract 4 from 10.", steps=["Start with 10.", "Take away 4.", "6 are left."], point="10 is 6 and 4, so 10 take away 4 leaves 6.",
       ell="Frame: “10 take away 4 is 6.”", tier2="A full ten frame; take 4 away.", watch="Writing 14 (added). Response: “Take away.”", tools=[{"k": "tenframe", "count": 10}],
       support=SUP(["Fill a ten frame with 10 counters.", "Take 4 away.", "Count what is left: 6."], ["Jump back 4 on a number line from 10: 6."], "“10 is 6 and 4. Take the 4: 6 is left.”",
                   [{"k": "numberline", "from": 0, "to": 10, "marks": [10, 6], "jumps": [[10, 6, "−4"]]}])),
    gd(intro="In this box we count money.", steps=["10 dh.", "5 dh more: 15 dh."], point="We count the value of each coin: 10 and 5 more is 15.", ell="Frame: “There are 15 dirhams.”",
       tier2="Use play coins.", watch="Writing 2 (the coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [10, 5]}],
       support=SUP(["Lay a 10 dh and a 5 dh play coin.", "Count on: 10, 15."], ["Jump 10, then 5 on a number line: 15."], "“Count the value, not the coins.”",
                   [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 10, "+10"], [10, 15, "+5"]]}])),
    gd(intro="In this box we order 3 numbers.", steps=["Look at the tens first.", "40 and 45 have 4 tens; 54 has 5.", "40, 45, 54."],
       point="We compare tens first because a ten is worth more than any ones; then the ones.", ell="Frame: “40 is the smallest.”", tier2="Build each number with rods and cubes.",
       watch="Writing 54 first (sees 4). Response: “Tens first.”", tools=[{"k": "numberline", "from": 35, "to": 60, "step": 5, "labels": "all", "marks": [40, 45, 54]}],
       support=SUP(["Build 45, 54 and 40 with rods and cubes.", "Line them up by the rods, then the cubes."], ["Mark 40, 45 and 54 on a number line.", "Read them left to right."],
                   "“Tens first, then ones: 40, 45, 54.”", [{"k": "bundles", "tens": 4, "ones": 5}])),
    gd(intro="In this box we count in 10s.", steps=["Say 30, 40, 50.", "Next: 60."], point="Each step adds 1 ten, so after 50 comes 60.", ell="Frame: “After 50 comes 60.”",
       tier2="Lay ten rods.", watch="Writing 51. Response: “We count in 10s.”", tools=[{"k": "hundred", "multiples": 10}],
       support=SUP(["Lay 3 ten rods: 30.", "Add 1 rod at a time: 40, 50, 60."], ["Jump in 10s on a number line to 60."], "“One more ten each time.”",
                   [{"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"]]}])),
]

from defs._yb24 import finish as _finish  # teacher wording: fractions in words, never a slash
_finish(L)

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 1 CCSS: Non-unit fractions are Grade 3 (3.NF.A.1)."

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 4 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'coins', 'coins': [10, 5]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}], correct_when='Says 40, 45 and 54 (or holds up the cards): 40, 45, 54', tool={'k': 'numberline', 'from': 35, 'to': 60, 'step': 5, 'labels': 'all', 'marks': [40, 45, 54]}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'hundred', 'multiples': 10}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many equal parts on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'fractionbar', 'den': 3, 'shaded': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many parts on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the parts equal?', choices=['yes', 'no'], answer='no', correct_when='Shows no: no', tool={'k': 'shapes2d', 'shape': 'rectangle'}),
    ],
    "ido": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: 4 equal parts. 3 parts shaded. three quarters is shaded.', tool={'k': 'shapes2d', 'shape': 'triangle'}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 3 equal parts. 2 parts shaded. two thirds is shaded.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Count in thirds with the fraction cards, one at a time.', steps=[{'prompt': 'Show fraction 1.', 'choices': ['1 third', '2 thirds', '3 thirds'], 'answer': '2 thirds', 'card': 'picture'}, {'prompt': 'Show fraction 2.', 'choices': ['0 thirds', '1 third', '2 thirds'], 'answer': '1 third', 'card': 'picture'}], correct_when='Taps each fraction in turn: B: two thirds. A is a third, a unit fraction.', tool={'k': 'fractionlines', 'dens': [3, 3]}),
    ],
    "wedo": [
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '1 half'], answer='2 thirds', correct_when='Points to or taps 2 thirds: 3 equal parts. 2 circled. two thirds is circled.', tool={'k': 'counters', 'n': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='2 quarters', correct_when='Points to or taps 2 quarters: two quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='point', prompt='Point to the non-unit fractions.', correct_when='Points to A (two quarters) and C (three fifths). B is a quarter.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
        dict(mode='build', prompt='Use fraction strips to show three quarters of the square.', correct_when='Builds it: any 3 of the 4 parts shaded', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
    ],
    "youdo": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['2 fifths', '3 fifths', '4 fifths'], answer='3 fifths', correct_when='Points to or taps 3 fifths: 5 equal parts. 3 shaded. three fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 third', '2 thirds', '1 half'], answer='2 thirds', correct_when='Points to or taps 2 thirds: two thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 2}),
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='point', prompt='Point to the non-unit fractions.', correct_when='Points to three quarters, two thirds and four fifths', tool={'k': 'fractionbar', 'den': 4, 'shaded': 3}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 quarter', '2 quarters', '3 quarters'], answer='3 quarters', correct_when='Points to or taps 3 quarters: three quarters', tool={'k': 'counters', 'n': 4}),
        dict(mode='build', prompt='Use fraction strips to show two fifths of the bar.', correct_when='Builds it: any 2 of the 5 parts shaded', tool={'k': 'fractionbar', 'den': 5, 'shaded': 2}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. three thirds is a fraction: 3 of 3 equal parts, the whole.', tool={'k': 'fractionbar', 'den': 3, 'shaded': 3}),
        dict(mode='point', prompt='Point to the shape that shows two quarters.', at=1, correct_when='Points to A. B has parts that are not equal. C shows a quarter.', tool={'k': 'fractionbar', 'den': 4, 'shaded': 2}),
    ],
    "exit": [
        dict(mode='tap', card='picture', prompt='Point to the fraction that is shaded.', choices=['3 fifths', '4 fifths', '5 fifths'], answer='4 fifths', correct_when='Points to or taps 4 fifths: four fifths', tool={'k': 'fractionbar', 'den': 5, 'shaded': 4}),
        dict(mode='tap', card='picture', prompt='Point to the right fraction.', choices=['1 third', '2 thirds', '1 half'], answer='2 thirds', correct_when='Points to or taps 2 thirds: two thirds', tool={'k': 'fractionbar', 'den': 3, 'shaded': 1}),
    ],
})
