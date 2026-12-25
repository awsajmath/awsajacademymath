"""G5 · Add and subtract simple fractions. WRM Y6 Autumn Block 3 (Fractions A) Step 5.
Sources: the step's Guide D teaching guide, teaching slides (same denominator flashback 7/9 − 4/9; 1/5 + 3/10 on a bar;
7/12 − 1/4 and 7/12 + 1/4 on bar models; 3/8 + ?/24 = 13/24; 1/2 − 3/16 − 1/4; Joud's 3/5 + 1/15 = 4/20) and worksheet
(add, subtract, difference, part-whole, juice). One denominator is a multiple of the other; no mixed numbers yet.
Pictures are our own: fraction bars of the same length; for subtraction the parts taken away are crossed out."""
from defs._yb17 import (WORK, BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2, C3,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, pas, n_as, subbars, addbars, eqs2, coord, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)
FL = lambda dens, marks=None: tools_fl(dens, 1, marks)

L = dict(
    id="G5_Add_and_subtract_simple_fractions", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "barmodel", "multchart"],
    grade="Grade 5",
    title="Add and subtract simple fractions",
    ican="I can add and subtract fractions by making the denominators the same.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 5",
    student_intro="In this lesson we will add and subtract fractions with different denominators.",
    warm4=[
        dict(q='<p class="big">9 × 8 =</p>', a="72", slide="9 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">(5 + 3) × 2 =</p>', a="16", slide="(5 + 3) × 2 = ___", strand="Expressions", when="last month", calc=True),
        dict(q=f'Write the coordinates of C.<div class="vis">{coord(2, 4, "C")}</div>', a="(2, 4)", slide="Write the coordinates of point C.",
             strand="Coordinates", when="last week"),
        dict(q='<p class="big">7,500 − 2,368 =</p>', a="5,132", slide="7,500 − 2,368 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">7/9 − 4/9 =</p>', a="3/9", slide="7/9 − 4/9 = ___", calc=True),
        dict(q=f'Complete.<div class="vis">{scale(1, 4, 3, n2=None)}</div>', a="3/12", slide="1/4 = ___/12"),
        dict(q=f'Is 12 a multiple of 4?{choices(["Yes", "No"])}', a="Yes (4 × 3 = 12)", slide="Is 12 a multiple of 4?"),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("equivalent fractions", "fractions with the same value: 1/4 = 3/12"),
               ("simplify", "divide the numerator and the denominator by the same number")],
        svg=stack(subbars((7, 12), (1, 4), unit=260), E((7, 12), "−", (3, 12), "=", (4, 12), "=", (1, 3), fs=32)),
        rule="Make the denominators the same. Add or subtract the numerators. The denominator stays the same. Simplify if you can.",
        stem="I change ___ to ___. ___ − ___ = ___. In its simplest form it is ___.",
    ),
    ido=[
        pas((1, 5), (3, 10), a="2/10 + 3/10 = 5/10 = 1/2"),
        pas((7, 12), (1, 4), "−", a="7/12 − 3/12 = 4/12 = 1/3"),
        pas((7, 12), (1, 4), a="7/12 + 3/12 = 10/12 = 5/6"),
    ],
    wedo=[
        pas((1, 3), (1, 6), a="2/6 + 1/6 = 3/6 = 1/2"),
        pas((5, 8), (1, 4), "−", a="5/8 − 2/8 = 3/8"),
        dict(prompt="Find the missing numerator.", svg=E((3, 8), "+", (None, 24), "=", (13, 24), fs=46), a="4 (3/8 = 9/24; 9/24 + 4/24 = 13/24)"),
        dict(prompt="Joud says 3/5 + 1/15 = 4/20. Is Joud right?", svg=col(E((3, 5), "+", (1, 15), "=", (None, 15), fs=38), E("=", (None, None), fs=38), gap=4),
             work=choices(["Yes", "No"]), a="No. 9/15 + 1/15 = 10/15 = 2/3."),
    ],
    youdo=[
        pas((1, 2), (1, 4), stars=1, split=True, simp_line=False, a="2/4 + 1/4 = 3/4"),
        pas((3, 4), (1, 8), "−", stars=1, a="6/8 − 1/8 = 5/8"),
        pas((1, 3), (2, 9), stars=1, a="3/9 + 2/9 = 5/9"),
        pas((5, 6), (1, 3), "−", stars=2, bars=False, a="5/6 − 2/6 = 3/6 = 1/2"),
        pas((7, 10), (1, 5), "−", stars=2, bars=False, a="7/10 − 2/10 = 5/10 = 1/2"),
        pas((3, 4), (3, 8), "−", stars=2, bars=False, prompt="A pitcher has 3/4 liter of juice. Mo drinks 3/8 liter. Find how much is left.",
            a="6/8 − 3/8 = 3/8 liter"),
        dict(stars=3, prompt="Find 1/2 − 3/16 − 1/4.", **WORK, svg=col(E((None, 16), "−", (3, 16), "−", (None, 16), fs=40), E("=", (None, 16), fs=40), gap=4),
             a="8/16 − 3/16 − 4/16 = 1/16"),
        dict(stars=3, prompt="The whole is 9/10. One part is 2/5. Find the other part.", **WORK,
             svg=stack(fbars([R(10, 9, fill=C1, lab=(9, 10)), R(5, 2, fill=C2, lab=(2, 5))], unit=230, h=44, fs=30), col(E((9, 10), "−", (None, 10), "=", (None, 10), fs=36), E("=", (None, None), fs=36), gap=4)),
             a="9/10 − 4/10 = 5/10 = 1/2"),
    ],
    exit=[
        pas((1, 3), (7, 12), bars=False, a="4/12 + 7/12 = 11/12"),
        pas((3, 4), (5, 8), "−", bars=False, a="6/8 − 5/8 = 1/8"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 5 · Add and subtract simple fractions"
L["guide_url"] = "https://drive.google.com/file/d/1TW3ReX-XC9QH63iNiHyIB-7Mcls8oK6E/view"
L["guide"] = guide(
    one="Fractions must have the same denominator before we add or subtract: change one fraction, add or subtract the numerators, keep the denominator, then simplify.",
    dnm="the denominator names the size of the parts: it does not get added or subtracted (1/2 + 1/4 is not 2/6). Simplify the answer when you can.",
    model="Two bars of the same length: cut the bigger parts to match (1/4 = 3/12), then combine; for subtraction cross out the parts taken away.",
    avoid="Adding or subtracting the denominators. Leaving 4/12 unsimplified. Mixed numbers (later steps).",
    strands=["multiply facts", "expressions", "coordinates", "subtract"],
    checks=["Same denominator: 7/9 − 4/9 = 3/9.", "Equivalent fractions: 1/4 = 3/12.", "Is 12 a multiple of 4?"],
    gate="if students cannot do 7/9 − 4/9 keeping the denominator, stay here: 2/5 + 1/5 on a bar of 5 and 5/6 − 2/6 on a bar of 6 (instructional assistant pre-teach).",
    vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("equivalent fractions", "same value: 1/4 = 3/12"),
           ("simplify", "divide the numerator and the denominator by the same number")],
    words=["“Do the fractions have the same denominator?”", "“Is one denominator a multiple of the other?”",
           "“Now the denominators match. Add or subtract the numerators.”", "“Can you simplify your answer? How do you know?”"],
    routine="Same denominator? Change one fraction, add or subtract the numerators, keep the denominator, simplify. Choral, partner, alone.",
    route=["1/5 + 3/10 on bars: 2/10 + 3/10 = 5/10 = 1/2.", "7/12 − 1/4: 1/4 = 3/12, cross out 3: 4/12 = 1/3.", "7/12 + 1/4 = 10/12 = 5/6."],
    ido_watch=["<b>Adding tops and bottoms</b> (1/2 + 1/4 = 2/6): “Do the parts change size? No.”", "<b>Not simplifying</b> (4/12): “Any common factor?”"],
    talk="Partner A changes one fraction, partner B adds or subtracts; together simplify. Stem: “I change ___ to ___.”",
    wedo_watch=["<b>Changing only the numerator</b>: “× top and bottom.”", "<b>Agreeing with Joud</b> (4/20): “15 is a multiple of 5. Change 3/5.”"],
    stuck="Forced choice: “Same denominator, or do we change one?” Then ask why.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: the bar model, change one fraction, add or subtract, simplify. Leave the three fractions and the part-whole problem for later.",
    exits=["1/3 + 7/12 = 4/12 + 7/12 = 11/12. Shows: changes one fraction and adds.", "3/4 − 5/8 = 6/8 − 5/8 = 1/8. Shows: changes one fraction and subtracts."],
    show="Show Joud's 3/5 + 1/15 = 4/20. “Explain the mistake. Find the right answer.” (9/15 + 1/15 = 10/15 = 2/3.)",
    stems="“I change ___ to ___.” · “___ + ___ = ___.” · “In its simplest form it is ___.”",
    support="Fraction strips, the Fraction bar tool, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "expressions", "coordinates", "subtract"],
                             "Give a multiplication chart for box 1. For box 4: “Ones first. 0 − 8: exchange from the tens, then the hundreds.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add and subtract fractions with different denominators.",
    point="Quarters are bigger than twelfths. Cut each quarter into 3: 1/4 = 3/12. Now the parts match: 7/12 − 3/12 = 4/12 = 1/3.",
    ell="Pre-teach denominator, equivalent fractions, simplify. Point to the crossed-out parts: “take away”. Frame: “I change ___ to ___.”",
    student="“1/4 = 3/12. 7/12 − 3/12 = 4/12. 4/12 = 1/3.” Choral, partner, alone.",
    tier2="Real fraction strips: lay the 1/4 strip on the twelfths and count 3.",
    watch="Students who subtract the denominators (6/8). Response: “Do the parts change size? Keep 12.”")

finish(L, {
    "prereq": [
        n_gen("We subtract ninths.", "Same denominator: 7 − 4 = 3, so 3/9 (= 1/3).", ["Both are ninths.", "7 − 4 = 3.", "Write 3/9."],
              "Frame: “7 ninths − 4 ninths = ___ ninths.”", "Bar of 9: shade 7, cross out 4.", "Writing 3/0. Response: “Ninths − ninths = ninths.”",
              [tools_fb(9, 7)], you=False, stuck="Gate: if this is not secure, practice on bars first."),
        n_gen("We write 1/4 with denominator 12.", "4 × 3 = 12, so × 3 top and bottom: 1/4 = 3/12.", ["4 × 3 = 12.", "1 × 3 = 3.", "Write 3/12."],
              "Frame: “1/4 = ___/12.”", "Fraction lines in quarters and twelfths.", "Writing 1/12. Response: “Same number, top and bottom.”", [FL([4, 12], ["1/4"])], you=False),
        n_gen("We check if 12 is a multiple of 4.", "4 × 3 = 12, so 12 is in the 4 times table: yes. So 12 can be the common denominator.",
              ["Count in 4s: 4, 8, 12.", "12 is there.", "Circle Yes."], "Frame: “12 is a multiple of 4 because 4 × ___ = 12.”",
              "Multiplication chart: column 4.", "Circling No. Response: “Count in 4s.”", [MC(4)], you=False),
    ],
    "ido": [
        n_as((1, 5), (3, 10), you=False, say="“Cut each fifth into 2. Now both are tenths.”", student="“2/10 + 3/10 = 5/10 = 1/2.”"),
        n_as((7, 12), (1, 4), "−", you=False, say="“1/4 is 3 twelfths. Cross out 3.”", student="“7/12 − 3/12 = 4/12 = 1/3.”"),
        n_as((7, 12), (1, 4), you=False, say="“Same change. Now add.”", student="“7/12 + 3/12 = 10/12 = 5/6.”"),
    ],
    "wedo": [
        n_as((1, 3), (1, 6), you=False),
        n_as((5, 8), (1, 4), "−", you=False),
        n_gen("We find the missing numerator.", "3/8 = 9/24. 9/24 + ___/24 = 13/24, so the missing numerator is 4.",
              ["Change 3/8 to 9/24.", "9 + ___ = 13.", "Write 4."], "Frame: “9 + ___ = 13.”", "Bar of 24: shade 9, count on to 13.",
              "Writing 10 (13 − 3). Response: “Change 3/8 first.”", [tools_fb(24, 13), MC(8, 3)], you=False),
        n_gen("We check what Joud says.", "Joud added the tops and the bottoms. 3/5 = 9/15. 9/15 + 1/15 = 10/15 = 2/3.",
              ["Change 3/5 to 9/15.", "9/15 + 1/15 = 10/15.", "Simplify: ÷ 5: 2/3.", "Circle No."], "Frame: “Joud is not right because ___.”",
              "Fraction lines in fifths and fifteenths.", "Agreeing because 3 + 1 = 4. Response: “Did the parts change size?”", [tools_fb(15, 10), FL([5])], you=False),
    ],
    "youdo": [
        n_as((1, 2), (1, 4), tell="“Change 1/2 to quarters.”"),
        n_as((3, 4), (1, 8), "−"),
        n_as((1, 3), (2, 9)),
        n_as((5, 6), (1, 3), "−"),
        n_as((7, 10), (1, 5), "−", tell="“Change 1/5 to tenths. Then simplify.”"),
        n_as((3, 4), (3, 8), "−", intro="We find how much juice is left.", tell="“Left means subtract. Write liter.”",
             ell="Frame: “There is ___ liter left.” Point to “drinks”: take away."),
        n_gen("We subtract three fractions.", "Make all the denominators 16: 8/16 − 3/16 − 4/16 = 1/16.",
              ["Change 1/2 to 8/16.", "Change 1/4 to 4/16.", "8 − 3 − 4 = 1.", "Write 1/16."], "Frame: “All the denominators are ___.”",
              "Bar of 16: shade 8, cross out 3, then 4.", "Changing only one fraction. Response: “Are all three in sixteenths?”",
              [tools_fb(16, 8), FL([2, 4, 8], ["1/2"])], tell="“Change every fraction to sixteenths first.”", reveals="Subtracts with three fractions."),
        n_gen("We find the other part.", "Whole − part = other part. 2/5 = 4/10. 9/10 − 4/10 = 5/10 = 1/2.",
              ["Change 2/5 to 4/10.", "9/10 − 4/10 = 5/10.", "Simplify: 1/2."], "Frame: “The other part is ___.”",
              "Bar of 10: shade 9, cross out 4.", "Adding the part to the whole. Response: “Whole minus part gives the other part.”",
              [{"k": "barmodel", "mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"]}, tools_fb(10, 9)], tell="“Whole minus part.”",
              reveals="Uses subtraction to find a missing part."),
    ],
    "exit": [
        n_as((1, 3), (7, 12), you=False, reveals="Changes one fraction and adds."),
        n_as((3, 4), (5, 8), "−", you=False, reveals="Changes one fraction and subtracts."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _fs(a, b, op="+"):
    """support for a op b where one denominator is a multiple of the other: strips, then a bar cut into the bigger denominator."""
    D = max(a[1], b[1]); x, y = a[0] * D // a[1], b[0] * D // b[1]; r = x + y if op == "+" else x - y
    A, B = f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"
    small = A if a[1] < D else B
    sm = a if a[1] < D else b
    act = "Put the parts together" if op == "+" else f"Take away {y}/{D}"
    return _sup([f"Lay fraction strips for {A} and {B}.", f"Lay {D}-part strips under {small}: {small} = {sm[0] * D // sm[1]}/{D}.", f"{act}. Count the parts: {r}/{D}."],
                [f"Draw a bar cut in {D}. Shade {x} parts for {A}.",
                 (f"Shade {y} more parts for {B}." if op == "+" else f"Cross out {y} parts for {B}."), f"Count: {r}/{D}. Can you simplify it?"],
                f"“Cut each {sm[1]}-part into {D // sm[1]}. Now the parts are the same size.”",
                [tools_fl([sm[1], D] if D <= 12 else [sm[1]], 1), tools_fb(D, r if op == "+" else x)])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s)


_add_support(L, {
    "prereq": [
        _sup(["Lay 7 ninth strips.", "Take 4 away.", "Count: 3 ninths."], ["Draw a bar cut in 9. Shade 7.", "Cross out 4. Count 3."],
             "“Ninths take away ninths leaves ninths.”", [tools_fb(9, 7)]),
        _sup(["Lay a 1/4 strip.", "Lay twelfths under it until they match: 3.", "1/4 = 3/12."], ["Draw a bar in 4, shade 1.", "Cut each quarter into 3: 12 parts, 3 shaded."],
             "“Each quarter is 3 twelfths. Same size, more parts.”", [FL([4, 12], ["1/4", "3/12"])]),
        _sup(["Make towers of 4 cubes: 4, 8, 12.", "3 towers make 12: yes."], ["Number line 0 to 12, jumps of 4.", "The jumps land on 12."],
             "“12 is in the 4 times table.”", [{"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}, MC(4)]),
    ],
    "ido": [_fs((1, 5), (3, 10)), _fs((7, 12), (1, 4), "−"), _fs((7, 12), (1, 4))],
    "wedo": [
        _fs((1, 3), (1, 6)), _fs((5, 8), (1, 4), "−"),
        _sup(["Lay 3/8 with strips. Cut each eighth into 3: 9/24.", "Count on 24ths from 9 to 13: 4."], ["Draw a bar in 24. Shade 9.", "Shade more parts up to 13: 4 more."],
             "“3/8 is 9/24. How many more twenty-fourths make 13?”", [tools_fb(24, 13), MC(8, 3)]),
        _sup(["Lay 3/5 strips. Cut each fifth into 3: 9/15.", "Add 1/15: 10/15.", "Compare with 4/20: much smaller than 3/5."],
             ["Draw a bar in 15. Shade 9, then 1 more: 10/15.", "Ring groups of 5 parts: 2 of 3 groups = 2/3."],
             "“The total must be more than 3/5. 4/20 is less, so Joud is not right.”", [tools_fb(15, 10), FL([3, 5])]),
    ],
    "youdo": [
        _fs((1, 2), (1, 4)), _fs((3, 4), (1, 8), "−"), _fs((1, 3), (2, 9)), _fs((5, 6), (1, 3), "−"), _fs((7, 10), (1, 5), "−"),
        _sup(["Use a pitcher and 8 cups of the same size: 3/4 liter is 6 cups.", "Take away 3 cups.", "3 cups left: 3/8 liter."],
             ["Bar in 8: shade 6 for 3/4.", "Cross out 3. Count 3/8."], "“Drinks means take away. Eighths from eighths.”",
             [tools_fb(8, 6), FL([4, 8], ["3/4"])]),
        _sup(["Lay a 1/2 strip: 8 sixteenths.", "Take away 3 sixteenths, then 4 sixteenths (1/4).", "1 sixteenth is left."],
             ["Bar in 16: shade 8.", "Cross out 3, then 4 more.", "1 part is left: 1/16."], "“Make every fraction sixteenths. Then take away.”",
             [tools_fb(16, 8), FL([2, 4, 8], ["1/2"])]),
        _sup(["Lay 9 tenth strips for the whole.", "Lay 2/5 under it: 4 tenths.", "The rest is 5 tenths = 1/2."],
             ["Bar model: whole 9/10, part 2/5, other part ?", "Bar in 10: shade 9, cross out 4: 5/10."], "“Whole minus part gives the other part.”",
             [{"k": "barmodel", "mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"], "answer": "1/2"}, tools_fb(10, 9)]),
    ],
    "exit": [_fs((1, 3), (7, 12)), _fs((3, 4), (5, 8), "−")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 8.", steps=["Find 10 × 8 = 80.", "Take away 1 eight: 80 − 8.", "Write 72."],
         point="9 × 8 is 9 groups of 8: 10 groups of 8 is 80, 1 group less is 72.", ell="Frame: “9 times 8 is 72.”",
         tier2="Multiplication chart: read down the 9s column to 8.", watch="Writing 81 or 63. Response: “10 eights take away 1 eight.”",
         tools=[{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}],
         support=_sup(["Make 10 rows of 8 counters: 80.", "Take away 1 row: 72."], ["Draw a 9 by 8 array.", "10 rows would be 80; 1 row less is 72."],
                      "“9 eights is 1 eight less than 10 eights.”", [{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    _gd0(intro="In this box we work out (5 + 3) × 2.", steps=["Parentheses first: 5 + 3 = 8.", "Then 8 × 2 = 16.", "Write 16."],
         point="Parentheses tell us what to do first. 5 + 3 is one group of 8, and we have 2 of them.", ell="Frame: “First 5 + 3. Then × 2.”",
         tier2="Cover × 2 with a finger. Do the parentheses, then uncover.", watch="Writing 11 (5 + 3 × 2). Response: “What do the parentheses tell you?”",
         tools=[{"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}],
         support=_sup(["Make 5 red and 3 yellow counters: 1 group of 8.", "Make the same group again: 2 groups.", "Count: 16."],
                      ["Draw 2 bars, each 5 + 3.", "Each bar is 8. 2 bars: 16."], "“The parentheses make one group. Then we double it.”",
                      [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}])),
    _gd0(intro="In this box we write the coordinates of C.", steps=["Start at 0.", "Go across to C: 2.", "Go up to C: 4. Write (2, 4)."],
         point="The first number is across (x), the second is up (y). Order matters: (4, 2) is a different point.", ell="Frame: “Across 2, up 4.”",
         tier2="Trace across with a finger, then up.", watch="Writing (4, 2). Response: “Across first, then up.”",
         tools=[{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[2, 4, "C"]]}],
         support=_sup(["Walk a counter along the x-axis 2 squares.", "Move it up 4 squares to C.", "Say “across 2, up 4”."],
                      ["Draw an arrow across, then an arrow up, to C.", "Label the arrows 2 and 4."], "“Along the hallway, then up the stairs.”",
                      [{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[2, 4, "C"]], "plot": True}])),
    _gd0(intro="In this box we subtract 7,500 − 2,368.", steps=["Ones: 0 − 8: exchange 1 ten. 10 − 8 = 2.", "Tens: 0 − 6: exchange 1 hundred. 9 − 6 = 3.", "Hundreds: 4 − 3 = 1.", "Thousands: 7 − 2 = 5. Write 5,132."],
         point="When the top digit is too small, exchange 1 from the next place for 10.", ell="Frame: “0 − 8? Not enough. I exchange.”",
         tier2="Place value counters on a Th H T O chart.", watch="Writing 5,268 (bottom minus top). Response: “Top minus bottom. Exchange first.”",
         tools=[{"k": "column", "op": "-", "a": "7,500", "b": "2,368"}],
         support=_sup(["Build 7,500 with place value counters.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 2,368. Read 5,132."],
                      ["Number line: 2,368 to 7,500. Jump 32 to 2,400, 100 to 2,500, 5,000 to 7,500.", "32 + 100 + 5,000 = 5,132."],
                      "“Exchange 1 for 10 when a column is not enough.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,500"},
                                                                          {"k": "numberline", "open": True, "from": 2368, "to": 7500, "jumps": [[2368, 2400, "+32"], [2400, 2500, "+100"], [2500, 7500, "+5,000"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionbar fractionlines numberline fractionstrips (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}, {"k": "barbuilder", "story": "(5 + 3) × 2 =", "target": {"mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16, "k": "barmodel"}}, {"k": "equalgroups", "groups": 2, "each": 8, "total": "?"}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[2, 4, "C"]]}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [2, 4], "mode": "arrows", "coords": True}],
        [{"k": "column", "op": "-", "a": "7,500", "b": "2,368"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,500"}, {"k": "base10", "a": 7500, "b": 2368, "op": "-"}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 9, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "7/9", "show": "?", "answer": "7/9"}]}, {"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 7}}],
        [{"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [4, 12], "to": 1, "marks": ["1/4"]}, {"k": "fractionstrips", "dens": [1, 4, 12], "line": "1/4"}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}, {"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "fractionlines", "dens": [5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "5/10", "show": "?", "answer": "5/10"}]}],
        [{"k": "fractionbar", "den": 12, "shaded": 7}, {"k": "fractionlines", "dens": [4, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "7/12", "show": "?", "answer": "7/12"}]}],
        [{"k": "fractionbar", "den": 12, "shaded": 10}, {"k": "fractionlines", "dens": [4, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "10/12", "show": "?", "answer": "10/12"}]}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 6, "shaded": 3}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "3/6", "show": "?", "answer": "3/6"}]}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "5/8", "show": "?", "answer": "5/8"}]}],
        [{"k": "fractionbar", "den": 24, "shaded": 13}, {"k": "fractionstrips", "dens": [1, 24], "shade": {"24": 13}}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}],
        [{"k": "fractionbar", "den": 15, "shaded": 10}, {"k": "fractionlines", "dens": [5], "to": 1}, {"k": "fractionstrips", "dens": [1, 5]}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionlines", "dens": [2, 4], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
        [{"k": "fractionbar", "den": 8, "shaded": 6}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "6/8", "show": "?", "answer": "6/8"}]}],
        [{"k": "fractionbar", "den": 9, "shaded": 5}, {"k": "fractionlines", "dens": [3, 9], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "5/9", "show": "?", "answer": "5/9"}]}],
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "5/6", "show": "?", "answer": "5/6"}]}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "fractionlines", "dens": [5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "7/10", "show": "?", "answer": "7/10"}]}],
        [{"k": "fractionbar", "den": 8, "shaded": 6}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "6/8", "show": "?", "answer": "6/8"}]}],
        [{"k": "fractionbar", "den": 16, "shaded": 8}, {"k": "fractionlines", "dens": [2, 4, 8], "to": 1, "marks": ["1/2"]}, {"k": "fractionstrips", "dens": [1, 2, 4, 8], "line": "1/2"}],
        [{"k": "barbuilder", "target": {"mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"], "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"]}, {"k": "fractionbar", "den": 10, "shaded": 9}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 12, "shaded": 11}, {"k": "fractionlines", "dens": [3, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "11/12", "show": "?", "answer": "11/12"}]}],
        [{"k": "fractionbar", "den": 8, "shaded": 6}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "6/8", "show": "?", "answer": "6/8"}]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}),
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": "?"}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": "?", "answer": 16}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[2, 4, "C"]], "plot": True}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [2, 4], "mode": "arrows", "coords": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7,500"}, {"k": "numberline", "open": True, "from": 2368, "to": 7500, "jumps": [[2368, 2400, "+32"], [2400, 2500, "+100"], [2500, 7500, "+5,000"]]}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 7}}, {"k": "fractionbar", "den": 9, "shaded": 7}),
        ({"k": "fractionbar", "den": 4, "shaded": 1, "bars": 1}, {"k": "fractionlines", "dens": [4, 12], "to": 1, "marks": ["1/4", "3/12"]}),
        ({"k": "numberline", "from": 0, "to": 12, "step": 1, "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}, {"k": "multchart", "col": 4}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 5}),
        ({"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 7}),
        ({"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 10}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 3}),
        ({"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 5}),
        ({"k": "fractionstrips", "dens": [1, 24], "shade": {"24": 13}}, {"k": "fractionbar", "den": 24, "shaded": 13}),
        ({"k": "fractionstrips", "dens": [1, 3, 5]}, {"k": "fractionbar", "den": 15, "shaded": 10}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 6}),
        ({"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 5}),
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 5}),
        ({"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 7}),
        ({"k": "fractionbar", "den": 8, "shaded": 6}, {"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": ["3/4"]}),
        ({"k": "fractionbar", "den": 16, "shaded": 8}, {"k": "fractionlines", "dens": [2, 4, 8], "to": 1, "marks": ["1/2"]}),
        ({"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 9}}, {"k": "barmodel", "mode": "partwhole", "whole": "9/10", "parts": ["2/5", "?"], "answer": "1/2"}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 12, "shaded": 11}),
        ({"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 6}),
    ],
})
