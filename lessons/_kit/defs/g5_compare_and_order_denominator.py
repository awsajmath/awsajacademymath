"""G5 · Compare and order (denominator). WRM Y6 Autumn Block 3 (Fractions A) Step 3.
Sources: the step's Guide D teaching guide, teaching slides (same denominator: compare the numerators; Badr's error
11/18 > 2/3; one denominator a multiple of the other: change one; neither: find a common multiple and change both;
Reem and Amir's cakes 5/6 and 4/5) and worksheet (compare, order sets, explain). Pictures are our own: two bars of the
same length cut into the common denominator, so the parts line up; a < > = circle to write in."""
from defs._yb17 import (WORK, BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2, C3,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, pcmp, cmp_bars, cmp_work, order_row,
                        coord, flist, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)
FL = lambda dens, marks=None: tools_fl(dens, 1, marks)


def order3(fr, D, asc=True):
    """three fractions: the change line (to D) and the order row."""
    given = []
    for t in fr:
        given += [t, ","]
    lines = [xeq(given[:-1], fs=40, write=False, gap=16)]          # the 3 fractions to order (qw6: 3/8, 5/9, 7/9 were not shown)
    lines += [xeq([t, "=", (None, D)], fs=34) for t in fr if t[1] != D]
    lines.append(order_row(3, "<" if asc else ">", fs=36, asc=asc))
    return W(col(*lines, gap=8))


L = dict(
    id="G5_Compare_and_order_denominator", warm_h=30, check_h=48,
    tools=["fractionlines", "fractionbar", "multchart", "compare"],
    grade="Grade 5",
    title="Compare and order (denominator)",
    ican="I can compare and order fractions by making the denominators the same.",
    ccss="4.NF.A.2",
    wrm="WRM Year 6 · Autumn Block 3 · Step 3",
    student_intro="In this lesson we will compare and order fractions with the same denominator.",
    warm4=[
        dict(q='<p class="big">7 × 12 =</p>', a="84", slide="7 × 12 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">(12 − 4) × 3 =</p>', a="24", slide="(12 − 4) × 3 = ___", strand="Order of operations", when="last month", calc=True),
        dict(q=f'Write the coordinates of B.<div class="vis">{coord(5, 1, "B")}</div>', a="(5, 1)", slide="Write the coordinates of point B.",
             strand="Coordinates", when="last week"),
        dict(q=f'Round 4.67 to the nearest tenth.{choices(["4.6", "4.7", "5.0"])}', a="4.7", slide="Round 4.67 to the nearest tenth.",
             strand="Decimals", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{scale(2, 5, 4, n2=None)}</div>', a="8/20", slide="2/5 = ___/20"),
        dict(q=f'Circle the first common multiple of 4 and 6.{choices(["10", "12", "18", "24"])}', a="12",
             slide="First common multiple of 4 and 6: 10, 12, 18 or 24?"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{E((3, 8), "o", (5, 8), fs=44)}</div>', a="3/8 &lt; 5/8", slide="3/8 ___ 5/8"),
    ],
    intro=dict(
        vocab=[("compare", "find which is greater or less"), ("multiple", "a number in a times table: 12 is a multiple of 4"),
               ("equivalent fractions", "fractions with the same value: 2 thirds = 8 twelfths")],
        svg=stack(cmp_bars((2, 3), (3, 4), 12, unit=300), E((8, 12), "&lt;", (9, 12), fs=34)),
        rule="Make the denominators the same. Then compare the numerators: the greater numerator is the greater fraction.",
        stem="I can use ___ as the denominator. ___ is greater than ___.",
    ),
    ido=[
        pcmp((2, 3), (11, 18), 18, bars=False, a="2/3 = 12/18, so 2/3 &gt; 11/18"),
        pcmp((2, 3), (3, 4), 12, a="8/12 &lt; 9/12, so 2/3 &lt; 3/4"),
        dict(prompt="Order from smallest to greatest.", svg=order3([(1, 2), (3, 8), (3, 4)], 8), a="4/8, 3/8, 6/8: 3/8, 1/2, 3/4"),
    ],
    wedo=[
        pcmp((3, 5), (7, 10), 10, a="6/10 &lt; 7/10, so 3/5 &lt; 7/10"),
        pcmp((5, 6), (7, 12), 12, bars=False, a="10/12 &gt; 7/12, so 5/6 &gt; 7/12"),
        pcmp((2, 3), (4, 5), 15, bars=False, a="10/15 &lt; 12/15, so 2/3 &lt; 4/5"),
        dict(prompt="Khawla says 7/12 &gt; 2/3 because 7 &gt; 2. Is Khawla right?", svg=cmp_bars((7, 12), (2, 3), 12), work=choices(["Yes", "No"]),
             a="No. 2/3 = 8/12 and 7/12 &lt; 8/12."),
    ],
    youdo=[
        pcmp((1, 2), (3, 8), 8, stars=1, a="4/8 &gt; 3/8, so 1/2 &gt; 3/8"),
        pcmp((2, 5), (3, 10), 10, stars=1, a="4/10 &gt; 3/10, so 2/5 &gt; 3/10"),
        pcmp((3, 4), (7, 8), 8, stars=1, a="6/8 &lt; 7/8, so 3/4 &lt; 7/8"),
        pcmp((5, 6), (2, 3), 6, stars=2, bars=False, a="5/6 &gt; 4/6, so 5/6 &gt; 2/3"),
        pcmp((3, 4), (5, 6), 12, stars=2, bars=False, a="9/12 &lt; 10/12, so 3/4 &lt; 5/6"),
        dict(stars=2, prompt="Order from smallest to greatest.", svg=order3([(2, 3), (5, 9), (7, 9)], 9), a="6/9, 5/9, 7/9: 5/9, 2/3, 7/9"),
        dict(stars=3, prompt="Amir eats 5/6 of a cake. Reem eats 4/5 of the same size cake. Who eats more?", **WORK,
             svg=cmp_work((5, 6), (4, 5), 30), a="25/30 &gt; 24/30. Amir eats more."),
        dict(stars=3, prompt="Order from smallest to greatest.", svg=order3([(3, 4), (5, 8), (7, 12)], 24), **WORK,
             a="18/24, 15/24, 14/24: 7/12, 5/8, 3/4"),
    ],
    exit=[
        pcmp((3, 5), (2, 3), 15, bars=False, a="9/15 &lt; 10/15, so 3/5 &lt; 2/3"),
        dict(prompt="True or false? With the same denominator, the greater numerator is the greater fraction.", work=choices(["True", "False"]),
             a="True (for example 3/5 &gt; 2/5)"),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    pcmp((1, 3), (4, 9), 9, stars=1, extra=True, a="3/9 &lt; 4/9, so 1/3 &lt; 4/9"),
    pcmp((4, 5), (7, 10), 10, stars=1, extra=True, a="8/10 &gt; 7/10, so 4/5 &gt; 7/10"),
    pcmp((5, 6), (7, 9), 18, stars=2, extra=True, bars=False, a="15/18 &gt; 14/18, so 5/6 &gt; 7/9"),
    dict(stars=2, extra=True, prompt="Order from smallest to greatest.", svg=order3([(1, 2), (5, 12), (7, 12)], 12), a="6/12, 5/12, 7/12: 5/12, 1/2, 7/12"),
    dict(stars=3, extra=True, prompt="Noor runs 3/4 of a km. Ali runs 4/5 of a km. Who runs farther?", **WORK,
         svg=cmp_work((3, 4), (4, 5), 20), a="15/20 &lt; 16/20. Ali runs farther."),
]
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 3 · Compare and order (denominator)"
L["guide_url"] = "https://drive.google.com/file/d/12Z0EVGEGeQU2urEv3SlbvIcdUZJGXlK9/view"
L["guide"] = guide(
    one="To compare fractions with different denominators, make the denominators the same, then compare the numerators: “I can use 12 as the denominator. 9/12 is greater than 8/12.”",
    dnm="compare the numerators only when the denominators match. Is one denominator a multiple of the other? Change one fraction. If not, find a common multiple and change both.",
    model="Two bars of the same length cut into the same number of parts, so the parts line up; then × arrows to the common denominator.",
    avoid="Comparing numerators before the denominators match (Khawla: 7 > 2). “Bigger denominator, bigger fraction.” Cross-multiplying tricks.",
    strands=["multiply facts", "order of operations", "coordinates", "round decimals"],
    checks=["Equivalent fractions: 2/5 = 8/20.", "First common multiple of 4 and 6: 12.", "Same denominator: 3/8 < 5/8."],
    gate="if students cannot make equivalent fractions, they cannot reach a common denominator: rebuild × top and bottom (Step 1) first.",
    vocab=[("compare", "find which is greater or less"), ("multiple", "a number in a times table"), ("equivalent fractions", "same value: 2 thirds = 8 twelfths")],
    words=["“Look at the denominators first. Are they the same?”", "“Is one denominator a multiple of the other?”",
           "“What denominator can we use? What do we multiply by?”", "“Now the denominators match. Which numerator is greater?”"],
    routine="Denominators same? If not, find the common denominator, change, compare the numerators, write the sign. Choral, partner, alone.",
    route=["2/3 and 11/18: 18 is a multiple of 3; 2/3 = 12/18 > 11/18.", "2/3 and 3/4: list multiples, 12; 8/12 < 9/12.", "Order 1/2, 3/8, 3/4: change all to eighths."],
    ido_watch=["<b>Comparing numerators first</b> (11 > 2): “Are the denominators the same?”", "<b>Using 3 × 4 = 12 every time</b>: fine, but look for a smaller one first."],
    talk="Partner A finds the common denominator, partner B changes the fractions; together write the sign. Stem: “I can use ___ as the denominator.”",
    wedo_watch=["<b>Changing only the numerator</b>: “× the top and the bottom.”", "<b>Agreeing with Khawla</b>: line up the bars."],
    stuck="Forced choice: “Is one denominator a multiple of the other, yes or no?” Then ask the next step.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: change one fraction, compare. Leave ordering three fractions and the cake problem for later.",
    exits=["3/5 and 2/3: 9/15 < 10/15. Shows: finds a common denominator for both.", "True. Shows: states the rule."],
    show="Show Badr: “11/18 > 2/3 because 11 > 2.” “Agree? Prove it.” (2/3 = 12/18 > 11/18.)",
    stems="“I am comparing ___ and ___.” · “I can use ___ as the denominator.” · “___ is greater than ___.”",
    support="Fraction strips, the Compare fraction lines tool, multiplication chart for multiples.",
)
L["warm_guide"] = warm_guide(["multiply facts", "order of operations", "coordinates", "round decimals"],
                             "Give a multiplication chart for box 1. For box 2: “Parentheses first.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will compare and order fractions with the same denominator.",
    point="Cut both bars into 12 equal parts: 2/3 = 8/12 and 3/4 = 9/12. Now the parts are the same size, so 9 parts is more than 8 parts.",
    ell="Pre-teach compare, multiple, equivalent fractions. Point to the two bars. Frame: “___ is greater than ___.”",
    student="“I can use 12 as the denominator. 8/12 is less than 9/12, so 2/3 is less than 3/4.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 2/3 and 3/4 one under the other; then the twelfths strip.",
    watch="Students who say 3/4 < 2/3 because 4 > 3. Response: “Make the parts the same size first.”")


def nc(a, b, D, you=True, **kw):
    """note for comparing a and b with denominator D."""
    x, y = a[0] * D // a[1], b[0] * D // b[1]
    s = "&lt;" if x < y else ("&gt;" if x > y else "=")
    w = "less than" if x < y else ("greater than" if x > y else "equal to")
    chg = [t for t in (a, b) if t[1] != D]
    st = [f"Look at the denominators: {a[1]} and {b[1]}."]
    st.append(f"Use {D}: " + ", ".join(f"{t[0]}/{t[1]} = {t[0] * D // t[1]}/{D}" for t in chg) + ".")
    st.append(f"Compare the numerators: {x} and {y}.")
    st.append(f"Write {a[0]}/{a[1]} {s} {b[0]}/{b[1]}.")
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    one_mult = (D == max(a[1], b[1]))
    d = dict(intro=f"We compare {a[0]}/{a[1]} and {b[0]}/{b[1]}.",
             point=(f"{D} is a multiple of {min(a[1], b[1])}, so change one fraction. " if one_mult else f"Neither denominator is a multiple of the other; {D} is a common multiple, so change both. ")
                   + f"{x}/{D} is {w} {y}/{D}: the parts are the same size, so compare how many.",
             steps=st, ell=f"Frame: “I can use {D} as the denominator. ___ is {w} ___.”",
             tier2=f"Bars cut into {D}: shade {x} and {y}. Which is longer?",
             watch=kw.pop("watch", f"Comparing {a[0]} and {b[0]} before changing. Response: “Are the denominators the same yet?”"),
             tools=[{"k": "fractionlines", "dens": sorted({a[1], b[1], D}) if D <= 12 else sorted({a[1], b[1]}), "to": 1, "marks": [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]}, MC(min(a[1], b[1]))])
    if you:
        d["tell"] = kw.pop("tell", "“Same denominator first. Then compare the numerators.”")
    d.update(kw)
    return d


def no(fr, D, you=True, **kw):
    cv = [(t, t[0] * D // t[1]) for t in fr]
    order = [t for t, _ in sorted(cv, key=lambda z: z[1])]
    st = [f"Use {D} for all: " + ", ".join(f"{t[0]}/{t[1]} = {n}/{D}" for t, n in cv) + ".", "Order the numerators: smallest first.",
          "Write the fractions in that order: " + ", ".join(f"{t[0]}/{t[1]}" for t in order) + "."]
    if you:
        st = [f"{i + 1}. {t}" for i, t in enumerate(st)]
    d = dict(intro="We order the fractions from smallest to greatest.",
             point=f"Change all to {D}ths so the parts are the same size, then order the numerators: " + ", ".join(f"{t[0]}/{t[1]}" for t in order) + ".",
             steps=st, ell="Frame: “The smallest is ___. The greatest is ___.”", tier2=f"Write each one on a card as ___/{D}, then put the cards in order.",
             watch="Ordering by the denominators. Response: “Change them all first. Then look at the numerators.”",
             tools=[{"k": "fractionlines", "dens": sorted({t[1] for t in fr}), "to": 1, "marks": [f"{t[0]}/{t[1]}" for t in fr]}])
    if you:
        d["tell"] = kw.pop("tell", "“Change them all to the same denominator first.”")
    d.update(kw)
    return d


finish(L, {
    "prereq": [
        n_gen("We write 2/5 with denominator 20.", "5 × 4 = 20, so × 4 top and bottom: 2/5 = 8/20.", ["5 × 4 = 20.", "2 × 4 = 8.", "Write 8/20."],
              "Frame: “2/5 = ___/20.”", "Multiplication chart: column 5, down to 20.", "Writing 2/20. Response: “Same number, top and bottom.”", [MC(5, 4)], you=False),
        n_gen("We find the first common multiple of 4 and 6.", "Multiples of 4: 4, 8, 12. Multiples of 6: 6, 12. 12 is the first in both lists.",
              ["Count in 4s: 4, 8, 12.", "Count in 6s: 6, 12.", "Circle 12."], "Frame: “___ is a multiple of 4 and of 6.”",
              "Multiplication chart: columns 4 and 6; find the first number in both.", "Circling 24 (4 × 6). Response: “Is there a smaller one in both lists?”",
              [MC(4), MC(6)], you=False, stuck="Gate: if multiples are not secure, practice counting in steps first."),
        n_gen("We compare 3/8 and 5/8.", "Same denominator: the parts are the same size. 3 parts is less than 5 parts, so 3/8 < 5/8.",
              ["The denominators are the same.", "Compare 3 and 5.", "Write &lt;."], "Frame: “3/8 is less than 5/8.”", "Shade 3 and 5 parts on two bars of 8.",
              "Writing &gt;. Response: “Which bar has more parts shaded?”", [FL([8], ["3/8", "5/8"])], you=False),
    ],
    "ido": [
        nc((2, 3), (11, 18), 18, you=False, say="“Badr says 11 > 2. Are the denominators the same? No. Change 2/3.”", student="“2/3 = 12/18. 12/18 is greater than 11/18.”"),
        nc((2, 3), (3, 4), 12, you=False, say="“Multiples of 3: 3, 6, 9, 12. Multiples of 4: 4, 8, 12.”", student="“8/12 is less than 9/12.”"),
        no([(1, 2), (3, 8), (3, 4)], 8, you=False, say="“Eighths for all: 4/8, 3/8, 6/8.”"),
    ],
    "wedo": [
        nc((3, 5), (7, 10), 10, you=False),
        nc((5, 6), (7, 12), 12, you=False),
        nc((2, 3), (4, 5), 15, you=False),
        n_gen("We check what Khawla says.", "2/3 = 8/12. 7/12 < 8/12, so Khawla is not right: compare only when the denominators match.",
              ["Change 2/3 to 8/12.", "Compare 7 and 8.", "7/12 &lt; 2/3.", "Circle No."], "Frame: “Khawla is not right because ___.”",
              "Look at the two bars: which is longer?", "Agreeing because 7 > 2. Response: “Are the parts the same size?”", [FL([3, 12], ["7/12", "2/3"])], you=False),
    ],
    "youdo": [
        nc((1, 2), (3, 8), 8),
        nc((2, 5), (3, 10), 10),
        nc((3, 4), (7, 8), 8),
        nc((5, 6), (2, 3), 6),
        nc((3, 4), (5, 6), 12, tell="“Find a common multiple of 4 and 6.”"),
        no([(2, 3), (5, 9), (7, 9)], 9),
        nc((5, 6), (4, 5), 30, intro="We find who eats more cake.", tell="“Find a common multiple of 6 and 5.”",
           ell="Frame: “___ eats more because ___ is greater than ___.”", reveals="Compares in a context with both fractions changed."),
        no([(3, 4), (5, 8), (7, 12)], 24, tell="“Find a common multiple of 4, 8 and 12: 24.”", reveals="Orders three fractions with a common denominator."),
        nc((1, 3), (4, 9), 9),
        nc((4, 5), (7, 10), 10),
        nc((5, 6), (7, 9), 18, tell="“Find a common multiple of 6 and 9.”"),
        no([(1, 2), (5, 12), (7, 12)], 12),
        nc((3, 4), (4, 5), 20, intro="We find who runs farther.", tell="“Find a common multiple of 4 and 5.”",
           ell="Frame: “___ runs farther because ___ is greater than ___.”", reveals="Compares in a context with both fractions changed."),
    ],
    "exit": [
        nc((3, 5), (2, 3), 15, you=False, reveals="Finds a common denominator and compares."),
        n_gen("We decide true or false.", "True: with the same denominator the parts are the same size, so more parts is greater (3/5 > 2/5).",
              ["Think of 3/5 and 2/5.", "The parts are the same size.", "Circle True."], "Frame: “It is true because ___.”",
              "Show 3/5 and 2/5 on bars.", "Circling False. Response: “Same size parts: which has more?”", [FL([5], ["2/5", "3/5"])], you=False,
              reveals="States the same-denominator rule."),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


def _fbar(D, k):
    return {"k": "fractionbar", "den": D, "shaded": k, "bars": 1}


def SC(a, b, D):
    """support card: compare a and b with denominator D."""
    x, y = a[0] * D // a[1], b[0] * D // b[1]
    w = "less than" if x < y else ("greater than" if x > y else "equal to")
    chg = [t for t in (a, b) if t[1] != D]
    m = " and ".join(f"{t[0]}/{t[1]} into {D} parts (each part cut into {D // t[1]})" for t in chg)
    return _sup([f"Take fraction strips: {a[0]}/{a[1]} and {b[0]}/{b[1]}, one under the other.", f"Cut (or swap for) {m}.",
                 f"Count the parts: {x} and {y}.", f"{x}/{D} is {w} {y}/{D}."],
                [f"Draw 2 bars of the same length, both cut into {D}.", f"Shade {x} and {y}. The longer shading is the greater fraction."],
                f"“Same size parts first. Then {x} parts and {y} parts: which is more?”",
                [FL(sorted({a[1], b[1], D}) if D <= 12 else sorted({a[1], b[1]}), [f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"]), _fbar(D, x), _fbar(D, y)])


def SO(fr, D):
    """support card: order fractions with denominator D."""
    cv = [(t, t[0] * D // t[1]) for t in fr]
    order = [t for t, _ in sorted(cv, key=lambda z: z[1])]
    return _sup([f"Make each fraction with fraction strips cut into {D}: " + ", ".join(f"{t[0]}/{t[1]} = {n}/{D}" for t, n in cv) + ".",
                 "Line the strips up at the left.", "Order them from shortest to longest: " + ", ".join(f"{t[0]}/{t[1]}" for t in order) + "."],
                [f"Number line 0 to 1 in {D}ths.", "Mark each fraction. The one on the left is the smallest."],
                "“When the parts are the same size, the fewest parts is the smallest.”",
                [FL(sorted({t[1] for t in fr} | ({D} if D <= 12 else set())), [f"{t[0]}/{t[1]}" for t in fr]),
                 {"k": "numberline", "from": 0, "to": 1, "den": D, "marks": [f"{t[0]}/{t[1]}" for t in fr]}])


_cards("prereq", [
    _sup(["Take a 2/5 strip.", "Cut each fifth into 4 equal parts.", "Count: 8 parts out of 20."], ["Bar in 5 parts, 2 shaded. Draw lines to make 20 parts: 8 shaded."],
         "“4 times as many parts, and 4 times as many shaded. The same amount.”", [_fbar(5, 2), _fbar(20, 8)]),
    _sup(["Build towers of 4 cubes and towers of 6 cubes.", "Stand them side by side and add towers.", "First same height: 12."],
         ["Number line 0 to 24: jumps of 4 above, jumps of 6 below. They meet first at 12."], "“A common multiple is in both lists.”",
         [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 6, 8, 12, 16, 18, 20, 24], "marks": [12]}, {"k": "multchart", "col": 4}]),
    _sup(["Take 2 strips cut into 8.", "Shade 3 and 5.", "5 parts is more."], ["Two bars of 8: 3 shaded and 5 shaded."], "“Same size parts. 3 parts is less than 5 parts.”",
         [FL([8], ["3/8", "5/8"]), _fbar(8, 3), _fbar(8, 5)]),
])
_cards("ido", [SC((2, 3), (11, 18), 18), SC((2, 3), (3, 4), 12), SO([(1, 2), (3, 8), (3, 4)], 8)])
_cards("wedo", [SC((3, 5), (7, 10), 10), SC((5, 6), (7, 12), 12), SC((2, 3), (4, 5), 15), SC((7, 12), (2, 3), 12)])
_cards("youdo", [SC((1, 2), (3, 8), 8), SC((2, 5), (3, 10), 10), SC((3, 4), (7, 8), 8), SC((5, 6), (2, 3), 6), SC((3, 4), (5, 6), 12),
                 SO([(2, 3), (5, 9), (7, 9)], 9), SC((5, 6), (4, 5), 30), SO([(3, 4), (5, 8), (7, 12)], 24),
                 SC((1, 3), (4, 9), 9), SC((4, 5), (7, 10), 10), SC((5, 6), (7, 9), 18), SO([(1, 2), (5, 12), (7, 12)], 12), SC((3, 4), (4, 5), 20)])
_cards("exit", [SC((3, 5), (2, 3), 15),
                _sup(["Take 2 strips cut into 5.", "Shade 3 and 2.", "The same size parts: 3 parts is more."], ["Two bars of 5: 3 shaded and 2 shaded."],
                     "“Same denominator, same size parts. More parts is greater.”", [FL([5], ["2/5", "3/5"])])])

L["warm4_guides"] = [
    _gd(intro="In this box we use a times fact.", steps=["7 × 12 is 7 × 10 and 7 × 2.", "70 + 14 = 84."], point="12 groups of 7 split into 10 groups and 2 groups.",
        ell="Frame: “7 times 12 is ___.”", tier2="Multiplication chart: row 7, column 12.", watch="Writing 74 or 72.", tools=[{"k": "multchart", "row": 7, "col": 12}],
        support=dict(concrete=["Make 7 rows of 12 counters.", "Split after 10 columns.", "70 + 14 = 84."], visual=["Array 7 by 12 split into 10 and 2."],
                     say="“10 sevens and 2 sevens.”", tools=[{"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="In this box we use parentheses.", steps=["Parentheses first: 12 − 4 = 8.", "Then 8 × 3 = 24."], point="Parentheses group a part we do first: 8 groups of 3.",
        ell="Frame: “First I ___, then I ___.”", tier2="Circle the parentheses first.", watch="Writing 0 (12 − 12) by doing 4 × 3 first.",
        tools=[{"k": "expression", "expr": "(12 − 4) × 3"}],
        support=dict(concrete=["Take 12 cubes. Take 4 away: 8.", "Make 3 groups of 8.", "Count: 24."], visual=["Bar of 12 with 4 crossed out; then 3 bars of 8."],
                     say="“Parentheses first. Then 3 groups of 8.”", tools=[{"k": "equalgroups", "groups": 3, "each": 8, "total": 24}])),
    _gd(intro="In this box we read coordinates.", steps=["Start at 0.", "Go across to B: 5.", "Go up to B: 1.", "Write (5, 1)."], point="The first number is across, the second is up.",
        ell="Frame: “Across ___, up ___.”", tier2="Finger walks along the x-axis first.", watch="Writing (1, 5).",
        tools=[{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[5, 1, "B"]]}],
        support=dict(concrete=["Put a counter at 0 on a floor grid.", "Walk 5 squares across, then 1 up.", "That is B: (5, 1)."], visual=["Draw an arrow across, then up."],
                     say="“Along the corridor, then up the stairs.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[5, 1, "B"]], "plot": True}])),
    _gd(intro="In this box we round to the nearest tenth.", steps=["4.67 is between 4.6 and 4.7.", "Look at the hundredths: 7.", "7 is 5 or more: 4.7."],
        point="4.67 is 3 hundredths from 4.7 and 7 hundredths from 4.6, so it is closer to 4.7.", ell="Frame: “4.67 is closer to ___.”",
        tier2="Number line from 4.6 to 4.7 in hundredths.", watch="Choosing 5.0.",
        tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}],
        support=dict(concrete=["Shade 4.67 on decimal grids: 4 wholes and 67 hundredths.", "67 is closer to 70 than to 60.", "So 4.7."],
                     visual=["Number line 4.6 to 4.7. Mark 4.67. Count steps to each end."], say="“Which tenth is closer?”",
                     tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}, {"k": "decimalgrid", "shaded": 67}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionstrips fractionlines fractionbar numberline multchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "row": 7, "col": 12}, {"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}, {"k": "areamodel", "a": 7, "b": 12, "split": "place"}],
        [{"k": "expression", "expr": "(12 − 4) × 3"}, {"k": "equalgroups", "groups": 3, "each": 8, "total": 24}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[5, 1, "B"]]}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [5, 1], "mode": "arrows", "coords": True}],
        [{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}, {"k": "decimalgrid", "shaded": 67}, {"k": "zoomline", "n": "4.67", "round": "0.1"}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 5, 20], "shade": {"5": 2, "20": 8}}, {"k": "fractionlines", "dens": [5, 20]}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}],
        [{"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 6, 8, 12, 16, 18, 20, 24], "marks": [12]}, {"k": "multchart", "col": 4}, {"k": "hundred", "start": 1, "end": 100, "multiples": 4, "shade": [12, 24, 36, 48, 60, 72, 84, 96]}],
        [{"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionlines", "dens": [8], "to": 1, "marks": ["3/8", "5/8"]}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 3, 18], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 18], "to": 1, "marks": ["2/3", "11/18"]}, {"k": "fractionbar", "den": 18, "shaded": 12, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 4, 12], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 4, 12], "to": 1, "marks": ["2/3", "3/4"]}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 2, 4, 8], "line": "1/2"}, {"k": "fractionlines", "dens": [2, 4, 8], "to": 1, "marks": ["1/2", "3/8", "3/4"]}, {"k": "fractionbar", "den": 8, "shaded": 8, "bars": 1}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 5, 10], "line": "3/5"}, {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["3/5", "7/10"]}, {"k": "fractionbar", "den": 10, "shaded": 6, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 6, 12], "line": "5/6"}, {"k": "fractionlines", "dens": [6, 12], "to": 1, "marks": ["5/6", "7/12"]}, {"k": "fractionbar", "den": 12, "shaded": 10, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 5], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 5], "to": 1, "marks": ["2/3", "4/5"]}, {"k": "fractionbar", "den": 15, "shaded": 10, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 12], "line": "7/12"}, {"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["7/12", "2/3"]}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 2, 8], "line": "1/2"}, {"k": "fractionlines", "dens": [2, 8], "to": 1, "marks": ["1/2", "3/8"]}, {"k": "fractionbar", "den": 8, "shaded": 4, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5, 10], "line": "2/5"}, {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["2/5", "3/10"]}, {"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": ["3/4", "7/8"]}, {"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 6], "line": "5/6"}, {"k": "fractionlines", "dens": [3, 6], "to": 1, "marks": ["5/6", "2/3"]}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 6, 12], "to": 1, "marks": ["3/4", "5/6"]}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 3, 9], "line": "2/3"}, {"k": "fractionlines", "dens": [3, 9], "to": 1, "marks": ["2/3", "5/9", "7/9"]}, {"k": "fractionbar", "den": 9, "shaded": 9, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5, 6], "line": "5/6"}, {"k": "fractionlines", "dens": [5, 6], "to": 1, "marks": ["5/6", "4/5"]}, {"k": "fractionbar", "den": 30, "shaded": 25, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 8, 12], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 8, 12], "to": 1, "marks": ["3/4", "5/8", "7/12"]}, {"k": "fractionbar", "den": 24, "shaded": 24, "bars": 1}],

        [{"k": "fractionstrips", "dens": [1, 3, 9], "line": "1/3"}, {"k": "fractionlines", "dens": [3, 9], "to": 1, "marks": ["1/3", "4/9"]}, {"k": "fractionbar", "den": 9, "shaded": 3, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5, 10], "line": "4/5"}, {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["4/5", "7/10"]}, {"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 6, 9], "line": "5/6"}, {"k": "fractionlines", "dens": [6, 9], "to": 1, "marks": ["5/6", "7/9"]}, {"k": "fractionbar", "den": 18, "shaded": 15, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 2, 12], "line": "1/2"}, {"k": "fractionlines", "dens": [2, 12], "to": 1, "marks": ["1/2", "5/12", "7/12"]}, {"k": "fractionbar", "den": 12, "shaded": 6, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 4, 5], "line": "3/4"}, {"k": "fractionlines", "dens": [4, 5], "to": 1, "marks": ["3/4", "4/5"]}, {"k": "fractionbar", "den": 20, "shaded": 15, "bars": 1}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 3, 5], "line": "3/5"}, {"k": "fractionlines", "dens": [3, 5], "to": 1, "marks": ["3/5", "2/3"]}, {"k": "fractionbar", "den": 15, "shaded": 9, "bars": 1}],
        [{"k": "fractionstrips", "dens": [1, 5], "line": "2/5"}, {"k": "fractionlines", "dens": [5], "to": 1, "marks": ["2/5", "3/5"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 84, "rows": 12}, {"k": "array", "rows": 7, "cols": 12, "split": 10, "showTotal": True}),
        ({"k": "sharemat", "total": 24, "groups": 3, "mode": "share"}, {"k": "equalgroups", "groups": 3, "each": 8, "total": 24}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[5, 1, "B"]], "plot": True}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [5, 1], "mode": "arrows", "coords": True}),
        ({"k": "decimalgrid", "shaded": 67}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 1, "labels": [0, 4, 6, 8, 12, 16, 18, 20, 24], "marks": [12]}, {"k": "multchart", "col": 4}),
        ({"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 3, 18], "line": "2/3"}, {"k": "fractionbar", "den": 18, "shaded": 12, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12], "line": "2/3"}, {"k": "fractionbar", "den": 12, "shaded": 8, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 2, 4, 8], "line": "1/2"}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "marks": ["1/2", "3/8", "3/4"]}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 5, 10], "line": "3/5"}, {"k": "fractionbar", "den": 10, "shaded": 6, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 6, 12], "line": "5/6"}, {"k": "fractionbar", "den": 12, "shaded": 10, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 5], "line": "2/3"}, {"k": "fractionbar", "den": 15, "shaded": 10, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 12], "line": "7/12"}, {"k": "fractionbar", "den": 12, "shaded": 7, "bars": 1}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 2, 8], "line": "1/2"}, {"k": "fractionbar", "den": 8, "shaded": 4, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 5, 10], "line": "2/5"}, {"k": "fractionbar", "den": 10, "shaded": 4, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/4"}, {"k": "fractionbar", "den": 8, "shaded": 6, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 6], "line": "5/6"}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "3/4"}, {"k": "fractionbar", "den": 12, "shaded": 9, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 9], "line": "2/3"}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "marks": ["2/3", "5/9", "7/9"]}),
        ({"k": "fractionstrips", "dens": [1, 5, 6], "line": "5/6"}, {"k": "fractionbar", "den": 30, "shaded": 25, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 4, 8, 12], "line": "3/4"}, {"k": "numberline", "from": 0, "to": 1, "den": 24, "marks": ["3/4", "5/8", "7/12"]}),

        ({"k": "fractionstrips", "dens": [1, 3, 9], "line": "1/3"}, {"k": "fractionbar", "den": 9, "shaded": 3, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 5, 10], "line": "4/5"}, {"k": "fractionbar", "den": 10, "shaded": 8, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 6, 9], "line": "5/6"}, {"k": "fractionbar", "den": 18, "shaded": 15, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 2, 12], "line": "1/2"}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "marks": ["1/2", "5/12", "7/12"]}),
        ({"k": "fractionstrips", "dens": [1, 4, 5], "line": "3/4"}, {"k": "fractionbar", "den": 20, "shaded": 15, "bars": 1}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 3, 5], "line": "3/5"}, {"k": "fractionbar", "den": 15, "shaded": 9, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 5], "line": "2/5"}, {"k": "fractionlines", "dens": [5], "to": 1, "marks": ["2/5", "3/5"]}),
    ],
})
