"""G4 · Subtract two mixed numbers. WRM Y5 Autumn Block 4 (Fractions A) Step 17.
Sources: the step's Guide D teaching guide, teaching slides (3 3/5 − 1 8/15 by break apart: wholes, then parts;
5 9/14 − 3 2/7 and 2 1/2 − 1 1/6; Khadija's wrong-order error 4 3/7 − 2 11/14; 2 1/4 − 1 5/8 breaking a whole) and
worksheet (methods, dog food, ribbon). CCSS test item added: 3 1/4 − 2 3/4 (mixed minus mixed with a break), and a
"circle all that apply" item. Pictures are our own: bars of the first number cut into the common denominator; the
second number crossed out (whole bars with an X, parts from the right). Year build yb33."""
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
import svg
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Subtract_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Subtract two mixed numbers",
    ican="I can subtract two mixed numbers: the wholes, then the parts.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 17",
    student_intro="In this lesson we will subtract two mixed numbers.",
    warm4=[
        calc("6 × 7 =", "42", strand="Multiply", when="fluency"),
        calc("9 − 4 =", "5", strand="Subtract", when="fluency"),
        dict(q='A rectangle is 7 cm by 3 cm. Find the area.<p class="big"><span class="box"></span></p>', a="21 square cm",
             slide="A rectangle is 7 cm by 3 cm. Find the area. ___", strand="Area", when="earlier grade"),
        calc("58 × 4 =", "232", strand="Multiply", when="last term"),
    ],
    prereq=[
        calc("4 − 1 =", "3"),
        calc("7/8 − 1/4 =", "5/8 (1/4 = 2/8)"),
        dict(q=f'Complete.<div class="vis">{E(M(2, 1, 6), "=", M(1, None, 6), fs=46)}</div>', a="1 7/6", slide="2 1/6 = 1 ___/6"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 3 3/5"), ("partition", "split a number into parts: 3 3/5 = 3 + 3/5"),
               ("difference", "how much more one number is than another: the answer to a subtraction")],
        svg=col(take_bars(M(3, 4, 5), M(1, 1, 5)), E("3", "−", "1", "=", "2", fs=30), E((4, 5), "−", (1, 5), "=", (3, 5), fs=30),
                E(M(3, 4, 5), "−", M(1, 1, 5), "=", M(2, 3, 5), fs=30), gap=6),
        rule="Break apart both mixed numbers. Subtract the wholes. Subtract the parts. If the parts are not enough, break 1 whole first.",
        stem="I subtract the wholes: ___. I subtract the parts: ___. The answer is ___.",
    ),
    ido=[
        psub(M(4, 2, 3), M(1, 4, 9)),
        psub(M(5, 9, 14), M(3, 2, 7), bars_=False),
        psub(M(3, 1, 4), M(1, 5, 8)),
    ],
    wedo=[
        psub(M(4, 5, 6), M(2, 1, 6)),
        psub(M(2, 1, 2), M(1, 1, 6), bars_=False),
        dict(prompt="Khadija says 4 3/7 − 2 11/14 = 2 5/14. Is Khadija right?", svg=work_sub(M(4, 3, 7), M(2, 11, 14)), work=choices(["Yes", "No"]),
             a="No. 6/14 is not enough to take 11/14. 4 6/14 = 3 20/14; 3 20/14 − 2 11/14 = 1 9/14."),
        psub(M(3, 1, 3), M(1, 2, 3)),
    ],
    youdo=[
        psub(M(5, 7, 8), M(2, 3, 8), stars=1),
        psub(M(4, 4, 5), M(1, 1, 5), stars=1),
        dict(stars=1, prompt="Find 3 5/6 − 1 1/6. Circle the answer.", svg=E(M(3, 5, 6), "−", M(1, 1, 6), "=", "?", fs=44),
             work=choices(["2 4/6", "4 4/6", "2 6/6"]), a="2 4/6"),
        psub(M(6, 3, 4), M(2, 1, 8), stars=2, bars_=False),
        psub(M(2, 1, 4), M(1, 5, 8), stars=2, bars_=False),
        psub(M(4, 1, 3), M(1, 2, 3), stars=2, bars_=False, prompt="A bag has 4 1/3 kg of dog food. The dog eats 1 2/3 kg. Find how much is left."),
        psub(M(6, 1, 4), M(2, 3, 4), stars=3, bars_=False, **WORK,
             prompt="A ribbon is 6 1/4 m long. Saad cuts off 2 3/4 m. Then Saad cuts off 1 2/4 m. Find how much is left.",
             svg=E("box", "m", fs=34), a="6 1/4 − 2 3/4 = 3 2/4; 3 2/4 − 1 2/4 = 2 m"),
        dict(stars=3, prompt="Circle all that apply. Which subtractions break a whole?",
             svg=col(svg.side_by_side(E("A", " ", M(3, 1, 5), "−", M(1, 3, 5), fs=44), E("B", " ", M(4, 7, 8), "−", M(2, 3, 8), fs=44), gap=50),
                     svg.side_by_side(E("C", " ", M(5, 1, 4), "−", M(2, 1, 2), fs=44), E("D", " ", M(6, 5, 6), "−", M(1, 1, 3), fs=44), gap=50), gap=10), wide=True,
             work=choices(["A", "B", "C", "D"]), a="A and C (1/5 &lt; 3/5; 1/2 = 2/4 and 1/4 &lt; 2/4)"),
    ],
    exit=[
        psub(M(3, 3, 5), M(1, 8, 15), bars_=False),
        psub(M(3, 1, 4), M(2, 3, 4), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 17 · Subtract two mixed numbers"
L["guide_url"] = gurl("G4", 4, 17)
L["guide"] = guide(
    one="Break apart both mixed numbers: subtract the wholes, then the parts in the same denominator, and break a whole only if the parts are not enough: “Wholes, then parts.”",
    dnm="check before subtracting the parts: is the first fraction big enough? If not, break 1 whole of the first number (2 2/8 = 1 10/8). Never take the parts in the wrong order (Khadija).",
    model="Bars of the first number cut into the common denominator; cross out the second number: whole bars with an X, then the parts from the right.",
    avoid="Always changing to improper fractions (big numbers, more mistakes). Subtracting the denominators.",
    strands=["multiply facts (fluency)", "subtract facts (fluency)", "area (earlier grade)", "multiply 2 digits by 1 digit (last term)"],
    checks=["4 − 1 = 3.", "7/8 − 1/4 = 5/8.", "Break a whole: 2 1/6 = 1 7/6."],
    gate="if students cannot break a whole in 2 1/6 − 4/6 (yesterday), run the instructional assistant pre-teach on bars before two mixed numbers.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split a number into parts"), ("difference", "the answer to a subtraction")],
    words=["“Can we subtract the wholes and the parts on their own?”", "“Are the denominators the same?”",
           "“Is the first fraction big enough? Break a whole or not?”", "“Which way is easier here?”"],
    routine="Read it, bar it, say “break” or “no break”, solve it, check it by adding back. Choral, partner, alone.",
    route=["4 2/3 − 1 4/9: 2/3 = 6/9; 4 − 1 = 3; 6/9 − 4/9 = 2/9: 3 2/9.", "5 9/14 − 3 2/7: 2/7 = 4/14; 2; 5/14: 2 5/14.",
           "3 1/4 − 1 5/8: 3 2/8, not enough eighths: 2 10/8 − 1 5/8 = 1 5/8."],
    ido_watch=["<b>Taking the parts the wrong way</b> (2/8 from 5/8): “Can you take 5/8 from 2/8?”", "<b>Forgetting the broken whole</b>: “We used 1 whole. Count the wholes again.”"],
    talk="Partner A subtracts the wholes, partner B the parts; together decide “break” or “no break”. Stem: “I subtract the wholes: ___.”",
    wedo_watch=["<b>Agreeing with Khadija</b>: “Is 6/14 enough to take 11/14?”", "<b>2 1/2 − 1 1/6 = 1 0/6</b>: “Change halves to sixths first.”"],
    stuck="Forced choice: “Break a whole: yes or no?” Then cross out on the bar one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: no-break subtraction with the same denominator, then one break on bars. Leave the ribbon and “circle all” (★★★) for later.",
    exits=["3 3/5 − 1 8/15 = 2 1/15. Shows: breaks apart and makes the same denominator, no break.",
           "3 1/4 − 2 3/4 = 2/4. Shows: breaks a whole (assessment format: mixed minus mixed with a break)."],
    show="Show Khadija's work: 4 3/7 − 2 11/14 = 2 5/14. “What mistake has Khadija made?” (She took the parts the wrong way. Break a whole: 1 9/14.)",
    stems="“I subtract the wholes: ___. I subtract the parts: ___.” · “There are not enough ___, so I break 1 whole.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "subtract facts", "area", "multiply 2 digits by 1 digit"],
                             "Give a multiplication chart for box 1, squared paper for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract two mixed numbers.",
    point="3 4/5 − 1 1/5: wholes 3 − 1 = 2, parts 4/5 − 1/5 = 3/5, so 2 3/5. We can split the subtraction because 3 4/5 is 3 + 4/5 and 1 1/5 is 1 + 1/5.",
    ell="Pre-teach mixed number, break apart, difference. Point to the crossed whole bar (“1 whole”) and the crossed part (“1 fifth”). Frame: “I subtract the wholes: ___.”",
    student="“3 − 1 = 2. 4/5 − 1/5 = 3/5. The answer is 2 3/5.” Choral, partner, alone.",
    tier2="Real fraction strips: build 3 4/5, take away 1 whole strip and 1 fifth, read what is left.",
    watch="Students who add instead of subtract the parts. Response: “Point to the minus sign. Take away.”")

finish(L, {
    "prereq": [
        n_gen("We find 4 − 1.", "Take 1 whole from 4 wholes: 3.", ["Start at 4.", "Take 1.", "Write 3."], "Frame: “4 − 1 = ___.”",
              "Fingers or 4 cubes.", "Writing 5. Response: “Point to the sign: take away.”", [{"k": "numberline", "from": 0, "to": 5, "jumps": [[4, 3, "−1"]]}], you=False),
        n_gen("We find 7/8 − 1/4.", "1/4 = 2/8, so the parts are the same size: 7/8 − 2/8 = 5/8.",
              ["1/4 = 2/8.", "7 − 2 = 5.", "Write 5/8."], "Frame: “1/4 = ___/8.”", "Strips: lay eighths under 1/4.",
              "Writing 6/4. Response: “Same-size parts first.”", [tools_fl([4, 8])], you=False),
        n_gen("We break 1 whole of 2 1/6.", "1 whole = 6/6. 2 1/6 = 1 + 6/6 + 1/6 = 1 7/6. The value is the same.",
              ["Take 1 whole from the 2.", "1 whole = 6/6.", "6/6 + 1/6 = 7/6.", "Write 1 7/6."], "Frame: “1 whole = ___ sixths.”",
              "Bars: swap 1 whole bar for 6 sixths.", "Writing 1 1/6. Response: “Where did the whole go?”", [tools_mx(2, 1, 6)], you=False,
              stuck="Gate: if breaking a whole is not secure, run the instructional assistant pre-teach first."),
    ],
    "ido": [
        n_sub(M(4, 2, 3), M(1, 4, 9), you=False, say="“2/3 = 6/9. Wholes: 4 − 1 = 3. Parts: 6/9 − 4/9 = 2/9.”", student="“The answer is 3 2/9.”"),
        n_sub(M(5, 9, 14), M(3, 2, 7), you=False, say="“2/7 = 4/14. Is 9/14 enough to take 4/14? Yes.”", student="“2 5/14.”"),
        n_sub(M(3, 1, 4), M(1, 5, 8), you=False, say="“1/4 = 2/8. Is 2/8 enough to take 5/8? No. Break a whole.”", student="“3 2/8 = 2 10/8. 2 10/8 − 1 5/8 = 1 5/8.”"),
    ],
    "wedo": [
        n_sub(M(4, 5, 6), M(2, 1, 6), you=False),
        n_sub(M(2, 1, 2), M(1, 1, 6), you=False),
        n_gen("We check Khadija's answer.", "Khadija took 6/14 from 11/14 (the wrong way). 6/14 is not enough: 4 6/14 = 3 20/14. 3 20/14 − 2 11/14 = 1 9/14.",
              ["3/7 = 6/14.", "Is 6/14 enough to take 11/14? No.", "Break a whole: 3 20/14.", "Wholes 3 − 2 = 1. Parts 20 − 11 = 9: 1 9/14. Circle No."],
              "Frame: “Khadija is not right because ___.”", "Bars cut in 14: cross out 2 wholes, then 11 parts one at a time.",
              "Agreeing with Khadija. Response: “Which fraction is first? Can you take 11 from 6?”", [tools_fb(14, 62, 5)], you=False),
        n_sub(M(3, 1, 3), M(1, 2, 3), you=False),
    ],
    "youdo": [
        n_sub(M(5, 7, 8), M(2, 3, 8)),
        n_sub(M(4, 4, 5), M(1, 1, 5)),
        n_gen("We find 3 5/6 − 1 1/6 and circle the answer.", "Wholes 3 − 1 = 2. Parts 5/6 − 1/6 = 4/6. The answer is 2 4/6.",
              ["Wholes: 3 − 1 = 2.", "Parts: 5/6 − 1/6 = 4/6.", "Circle 2 4/6."], "Frame: “I subtract the wholes. Then the parts.”",
              "Bars: cross out 1 whole and 1 sixth.", "Circling 4 4/6 (added the wholes). Response: “Point to the sign.”",
              [tools_mx(3, 5, 6)], tell="“Wholes, then parts.”"),
        n_sub(M(6, 3, 4), M(2, 1, 8)),
        n_sub(M(2, 1, 4), M(1, 5, 8), tell="“Is 2/8 enough to take 5/8?”"),
        n_sub(M(4, 1, 3), M(1, 2, 3), intro="We find how much dog food is left.", ell="Frame: “___ kg is left.” Point to “left”: subtract."),
        n_gen("We find how much ribbon is left after 2 cuts.", "Cut 1: 6 1/4 − 2 3/4 breaks a whole: 5 5/4 − 2 3/4 = 3 2/4. Cut 2: 3 2/4 − 1 2/4 = 2. The grid holds both steps.",
              ["6 1/4 = 5 5/4.", "5 5/4 − 2 3/4 = 3 2/4.", "3 2/4 − 1 2/4 = 2.", "Write 2 m."], "Frame: “First ___. Then ___. ___ m is left.”",
              "Bars in quarters: cross out 2 3/4, then 1 2/4.", "Adding the 2 cuts wrong. Response: “One cut at a time.”",
              [tools_mx(6, 1, 4), tools_fb(4, 25, 6)], tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We circle all the subtractions that break a whole.", "Compare the first fraction with the second in the same denominator: A 1/5 &lt; 3/5 (break), B 7/8 &gt; 3/8, C 1/4 &lt; 2/4 (break), D 5/6 &gt; 2/6.",
              ["A: 1/5 and 3/5: break.", "B: 7/8 and 3/8: no break.", "C: 1/2 = 2/4, and 1/4 &lt; 2/4: break.", "D: 1/3 = 2/6, and 5/6 &gt; 2/6: no break.", "Circle A and C."],
              "Frame: “___ breaks a whole because ___ is less than ___.”", "Strips for each pair of fraction parts.",
              "Circling only one (in an assessment, “all that apply” can be more than 1). Response: “Check every one.”", [tools_fl([4, 5, 6, 8])],
              tell="“There can be more than 1 answer.”", reveals="Decides when to break the whole (assessment format: circle all that apply)."),
    ],
    "exit": [
        n_sub(M(3, 3, 5), M(1, 8, 15), you=False, reveals="Breaks apart and makes the same denominator, no break."),
        n_sub(M(3, 1, 4), M(2, 3, 4), you=False, reveals="Breaks a whole (CCSS assessment format): 2/4."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0
from defs._yb33 import calc as _mcalc, parts as _parts, ft as _ft, mt as _mt

_DN = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths",
       11: "elevenths", 12: "twelfths", 14: "fourteenths", 15: "fifteenths", 16: "sixteenths"}


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _ms_tools(a, b):
    """pre-loaded tools for a − b: the mixed number in the common denominator, a fraction bar, a number line marking a and the answer."""
    r = _mcalc(a, b); D = r["D"]
    w1 = _parts(a)[0]
    res = _mt(r["W"], r["n"], D)
    top = w1 + (1 if r["x"] else 0)
    out = []
    if D <= 12 and top <= 6:
        out.append({"k": "mixedfrac", "whole": w1, "num": r["x"], "den": D, "shape": "square"})
    out.append({"k": "fractionbar", "den": D, "shaded": w1 * D + r["x"], "bars": top})
    lo = r["W"]
    out.append({"k": "numberline", "from": lo, "to": max(top, lo + 1), "den": D, "marks": [_ft(a) if r["x"] else str(w1), res]})
    return out


def sup_sub(a, b, ctx=None):
    """the Visual / concrete support card for a − b (a mixed, b whole / fraction / mixed), worked by breaking apart."""
    r = _mcalc(a, b); D = r["D"]
    w1, n1, d1 = _parts(a); w2, n2, d2 = _parts(b)
    A, B = _ft(a), _ft(b)
    res = _mt(r["W"], r["n"], D)
    nm = _DN.get(D, f"parts of {D}")
    one = lambda k: ("half" if D == 2 else nm[:-1]) if k == 1 else nm
    con = [f"Build {A} with fraction strips: {w1} whole strip{'s' if w1 != 1 else ''} and {n1}/{d1}." if n1 else f"Build {w1} whole strips."]
    if n1 and d1 != D:
        con.append(f"Lay {nm} under the {n1}/{d1}: {n1}/{d1} = {r['x']}/{D}.")
    if n2 and d2 != D:
        con.append(f"Change {n2}/{d2} too: {n2}/{d2} = {r['y']}/{D}.")
    if isinstance(b, int):
        con.append(f"Take away {b} whole strip{'s' if b > 1 else ''}. The {n1}/{d1} stays.")
        say = f"“We take wholes, so only the wholes change. {A} − {b} = {res}.”"
    elif r["brk"]:
        con.append(f"Not enough {nm} to take {r['y']} {one(r['y'])}. Swap 1 whole strip for {D} {nm}: {w1 - 1} whole{'s' if w1 - 1 != 1 else ''} and {r['x'] + D}/{D}.")
        con.append((f"Take away {w2} whole strip{'s' if w2 > 1 else ''} and {r['y']} {one(r['y'])}." if w2 else f"Take away {r['y']} {one(r['y'])}."))
        say = f"“There are not enough {nm}, so I break 1 whole into {D} {nm}.”"
    else:
        con.append((f"Take away {w2} whole strip{'s' if w2 > 1 else ''}, then {r['y']} {one(r['y'])}." if w2 else f"Take away {r['y']} {one(r['y'])}. The {w1} whole{'s' if w1 != 1 else ''} stay."))
        say = (f"“Wholes from wholes, {nm} from {nm}.”" if w2 else f"“We take {nm}, so the wholes stay the same.”")
    con.append(f"Count what is left: {res}.")
    top = w1 + (1 if r["x"] else 0)
    vis = [f"Draw {top} bar{'s' if top > 1 else ''}, each cut into {D} equal parts. Shade {A}.",
           (f"Cross out {b} whole bar{'s' if b > 1 else ''}." if isinstance(b, int) else f"Cross out {B} from the right{' (cross into the next whole)' if r['brk'] else ''}."),
           f"Or: a number line from {r['W']} to {max(top, r['W'] + 1)} in {nm}. Start at {A} and jump back {B} to {res}."]
    if ctx: con.insert(0, ctx)
    return _sup(con, vis, say, _ms_tools(a, b))


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s)

FB = lambda den, sh, nb=None: dict({"k": "fractionbar", "den": den, "shaded": sh}, **({"bars": nb} if nb else {}))
_add_support(L, {
    "prereq": [
        _sup(["Lay 4 whole strips.", "Take 1 away.", "Count: 3 wholes."], ["Number line 0 to 5. Start at 4, jump back 1."],
             "“4 wholes take away 1 whole is 3 wholes.”", [{"k": "numberline", "from": 0, "to": 5, "marks": [4, 3], "jumps": [[4, 3, "−1"]]}]),
        _sup(["Lay 7 eighth strips.", "Lay 1/4 above eighths: it matches 2 eighths.", "Take 2 eighths away: 5 eighths."],
             ["Draw a bar in quarters and one in eighths.", "Shade 7/8. Cross out 2/8 (= 1/4)."],
             "“Same-size parts first. 1/4 = 2/8.”", [tools_fl([4, 8], marks=["7/8", "1/4"]), FB(8, 7)]),
        _sup(["Lay 2 whole strips and 1 sixth.", "Swap 1 whole strip for 6 sixths.", "Now 1 whole and 7 sixths: 1 7/6."],
             ["Draw 2 bars in sixths. Shade 2 1/6.", "Ring 1 whole bar and the 1/6: 7 sixths."],
             "“1 whole is 6 sixths. The amount does not change.”", [tools_mx(2, 1, 6), FB(6, 13, 3)]),
    ],
    "ido": [sup_sub(M(4, 2, 3), M(1, 4, 9)), sup_sub(M(5, 9, 14), M(3, 2, 7)), sup_sub(M(3, 1, 4), M(1, 5, 8))],
    "wedo": [sup_sub(M(4, 5, 6), M(2, 1, 6)), sup_sub(M(2, 1, 2), M(1, 1, 6)),
             sup_sub(M(4, 3, 7), M(2, 11, 14), ctx="Khadija took 6/14 from 11/14. Build it to see why that is wrong."), sup_sub(M(3, 1, 3), M(1, 2, 3))],
    "youdo": [sup_sub(M(5, 7, 8), M(2, 3, 8)), sup_sub(M(4, 4, 5), M(1, 1, 5)), sup_sub(M(3, 5, 6), M(1, 1, 6)), sup_sub(M(6, 3, 4), M(2, 1, 8)),
              sup_sub(M(2, 1, 4), M(1, 5, 8)), sup_sub(M(4, 1, 3), M(1, 2, 3), ctx="Use bag drawings: each whole is 1 kg."),
              _sup(["Lay 6 whole strips and 1 quarter for 6 1/4 m.", "Cut 1: not enough quarters to take 3. Swap 1 whole for 4 quarters: 5 5/4. Take 2 3/4: 3 2/4.",
                    "Cut 2: take 1 whole and 2 quarters: 2."],
                   ["Draw 7 bars in quarters. Shade 6 1/4.", "Cross out 2 3/4, then 1 2/4.", "Number line 2 to 7 in quarters: jump back 2 3/4, then 1 2/4."],
                   "“One cut at a time. 2 m is left.”", [{"k": "numberline", "from": 2, "to": 7, "den": 4, "marks": ["6 1/4", "3 2/4", "2"]}, FB(4, 25, 7)]),
              _sup(["For each one, lay strips for the 2 fraction parts in the same denominator.", "Is the first part smaller than the part we take? Then we break a whole.",
                    "A: 1/5 and 3/5. C: 1/4 and 2/4 (1/2 = 2/4)."],
                   ["Draw 2 short bars for each pair. Shade both fraction parts.", "Ring the pairs where the first is shorter: A and C."],
                   "“Compare the fraction parts. Less than what we take? Break a whole.”", [tools_fl([4, 5], marks=["1/5", "3/5", "1/4", "2/4"]), tools_fl([3, 6, 8], marks=["5/6", "1/3", "7/8", "3/8"])])],
    "exit": [sup_sub(M(3, 3, 5), M(1, 8, 15)), sup_sub(M(3, 1, 4), M(2, 3, 4))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 7.", steps=["Think 6 groups of 7.", "5 sevens are 35.", "1 more seven: 42."],
         point="6 × 7 is 6 groups of 7: 5 sevens are 35 and 1 more seven makes 42.", ell="Frame: “6 groups of 7 is 42.”",
         tier2="Use the multiplication chart: read down the 7 column to row 6.", watch="Writing 48 or 36. Response: “Count 6 groups of 7.”",
         tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
         support=_sup(["Make 6 rows of 7 counters.", "Count 5 rows: 35. Add the last row: 42."], ["Draw a 6 by 7 array. Split it after 5 rows."],
                      "“5 sevens and 1 more seven.”", [{"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we subtract 9 − 4.", steps=["Start at 9.", "Count back 4: 8, 7, 6, 5.", "Write 5."],
         point="Subtracting finds what is left: 4 + 5 = 9, so 9 − 4 = 5.", ell="Frame: “9 take away 4 is 5.”",
         tier2="Use a ten frame with 9 counters.", watch="Writing 13 (added). Response: “Point to the sign: take away.”",
         tools=[{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "marks": [9, 5], "jumps": [[9, 5, "−4"]]}],
         support=_sup(["Put 9 counters on a ten frame.", "Take 4 away. Count: 5."], ["Number line 0 to 10. Jump back 4 from 9."],
                      "“4 and 5 make 9, so 9 − 4 = 5.”", [{"k": "tenframe", "count": 9}])),
    _gd0(intro="In this box we find the area of a rectangle.", steps=["The rectangle is 7 cm by 3 cm.", "3 rows of 7 squares.", "7 × 3 = 21 square cm."],
         point="Area is the number of unit squares that cover the shape: 3 rows of 7 is 21 squares.", ell="Frame: “The area is 21 square cm.”",
         tier2="Draw it on squared paper and count the squares.", watch="Writing 20 (the perimeter) or 10. Response: “Count the squares inside.”",
         tools=[{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "grid", "cols": 7, "rows": 3}],
         support=_sup(["Cover a 7 by 3 rectangle with square tiles.", "Count the rows: 3 rows of 7."], ["Draw it on squared paper. Count: 21 squares."],
                      "“Area counts the squares inside.”", [{"k": "grid", "cols": 7, "rows": 3}])),
    _gd0(intro="In this box we multiply 58 × 4.", steps=["Tens: 50 × 4 = 200.", "Ones: 8 × 4 = 32.", "200 + 32 = 232."],
         point="58 is 5 tens and 8 ones. 4 groups of 5 tens is 20 tens, and 4 groups of 8 is 32: 232.", ell="Frame: “4 groups of 58 is 232.”",
         tier2="Base 10: build 58 four times.", watch="Writing 202 (no regrouping). Response: “32 ones: regroup 3 tens.”",
         tools=[{"k": "column", "op": "x", "a": 58, "b": 4}, {"k": "array", "rows": 4, "cols": 58, "split": 50, "showTotal": True}],
         support=_sup(["Build 58 four times with base 10.", "Count the tens: 20 tens = 200. The ones: 32.", "200 + 32 = 232."],
                      ["Area model: 4 by 50 and 4 by 8.", "200 + 32 = 232."],
                      "“Multiply the tens, then the ones, then add.”", [{"k": "array", "rows": 4, "cols": 58, "split": 50, "showTotal": True}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "tenframe", "count": 9}, {"k": "decimalgrid", "grid": 10, "shaded": 9}, {"k": "partwhole", "whole": 9, "parts": [4, "?"], "answer": 5}],
        [{"k": "array", "rows": 3, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [3, 7]}, {"k": "grid", "cols": 7, "rows": 3}],
        [{"k": "column", "op": "x", "a": 58, "b": 4}, {"k": "areamodel", "a": 58, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 58, "split": 50, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 5, "jumps": [[4, 3, "−1"]]}, {"k": "partwhole", "whole": 4, "parts": [1, "?"], "answer": 3}, {"k": "pvchart", "digits": "4"}],
        [{"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8"}], "jumps": [["7/8", "5/8", "−1/4"]]}, {"k": "fractionbar", "den": 8, "shaded": 7}],
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "13/6"}]}, {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 4, "num": 6, "den": 9, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 9, "labels": "ends", "marks": [{"at": "4 6/9"}], "jumps": [["4 6/9", "3 2/9", "−1 4/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 42, "bars": 5}],
        [{"k": "fractionbar", "den": 14, "shaded": 79, "bars": 6}, {"k": "numberline", "from": 2, "to": 6, "den": 14, "labels": "ends", "marks": [{"at": "5 9/14"}], "jumps": [["5 9/14", "2 5/14", "−3 2/7"]]}, {"k": "fractionstrips", "dens": [1, 7, 14]}],
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 8, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "3 2/8"}], "jumps": [["3 2/8", "1 5/8", "−1 5/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 26, "bars": 4}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 6, "shape": "square"}, {"k": "numberline", "from": 2, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "4 5/6"}], "jumps": [["4 5/6", "2 4/6", "−2 1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 29, "bars": 5}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 6, "shape": "square"}, {"k": "numberline", "from": 1, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "2 3/6"}], "jumps": [["2 3/6", "1 2/6", "−1 1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 15, "bars": 3}],
        [{"k": "fractionbar", "den": 14, "shaded": 62, "bars": 5}, {"k": "numberline", "from": 1, "to": 5, "den": 14, "labels": "ends", "marks": [{"at": "4 6/14"}], "jumps": [["4 6/14", "1 9/14", "−2 11/14"]]}, {"k": "fractionstrips", "dens": [1, 7, 14]}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "3 1/3"}], "jumps": [["3 1/3", "1 2/3", "−1 2/3"]]}, {"k": "fractionbar", "den": 3, "shaded": 10, "bars": 4}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 5, "num": 7, "den": 8, "shape": "square"}, {"k": "numberline", "from": 2, "to": 6, "den": 8, "labels": "ends", "marks": [{"at": "5 7/8"}], "jumps": [["5 7/8", "3 4/8", "−2 3/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 47, "bars": 6}],
        [{"k": "mixedfrac", "whole": 4, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 5, "labels": "ends", "marks": [{"at": "4 4/5"}], "jumps": [["4 4/5", "3 3/5", "−1 1/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 24, "bars": 5}],
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 6, "labels": "ends", "marks": [{"at": "3 5/6"}], "jumps": [["3 5/6", "2 4/6", "−1 1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}],
        [{"k": "mixedfrac", "whole": 6, "num": 6, "den": 8, "shape": "square"}, {"k": "numberline", "from": 2, "to": 7, "den": 8, "labels": "ends", "marks": [{"at": "6 6/8"}], "jumps": [["6 6/8", "4 5/8", "−2 1/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 54, "bars": 7}],
        [{"k": "mixedfrac", "whole": 2, "num": 2, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 8, "labels": "ends", "marks": [{"at": "2 2/8"}], "jumps": [["2 2/8", "5/8", "−1 5/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 18, "bars": 3}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 2, "to": 5, "den": 3, "marks": ["4 1/3", "2 2/3"]}, {"k": "fractionbar", "den": 3, "shaded": 13, "bars": 5}],
        [{"k": "mixedfrac", "whole": 6, "num": 1, "den": 4, "shape": "square"}, {"k": "numberline", "from": 2, "to": 7, "den": 4, "marks": ["6 1/4", "3 2/4", "2"]}, {"k": "fractionbar", "den": 4, "shaded": 25, "bars": 6}],
        [{"k": "fractionlines", "dens": [4, 5, 6, 8], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4, 5, 6]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 15, "shaded": 54, "bars": 4}, {"k": "numberline", "from": 1, "to": 4, "den": 15, "labels": "ends", "marks": [{"at": "3 9/15"}], "jumps": [["3 9/15", "2 1/15", "−1 8/15"]]}, {"k": "fractionstrips", "dens": [1, 5, 15]}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "3 1/4"}], "jumps": [["3 1/4", "2/4", "−2 3/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": "9"}, {"k": "numberline", "from": 0, "to": 10, "marks": [9, 5], "jumps": [[9, 5, "−4"]]}),
        ({"k": "areatiles", "cols": 7, "rows": 3}, {"k": "grid", "cols": 7, "rows": 3}),
        ({"k": "array", "rows": 4, "cols": 58, "split": 50, "showTotal": True}, [{"k": "areamodel", "a": 58, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 58, "split": 50, "showTotal": True}]),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 5, "marks": [4, 3], "jumps": [[4, 3, "−1"]]}, {"k": "numberline", "from": 0, "to": 5, "marks": [4, 3], "jumps": [[4, 3, "−1"]]}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "5/8"}, {"k": "fractionbar", "den": 8, "shaded": 7}], {"k": "fractionbar", "den": 8, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}], {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 42, "bars": 5}], {"k": "numberline", "from": 3, "to": 5, "den": 9, "marks": ["4 2/3", "3 2/9"]}),
        ([{"k": "fractionstrips", "dens": [1, 7, 14]}, {"k": "fractionbar", "den": 14, "shaded": 79, "bars": 6}], {"k": "numberline", "from": 2, "to": 6, "den": 14, "marks": ["5 9/14", "2 5/14"]}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 26, "bars": 4}], {"k": "numberline", "from": 1, "to": 4, "den": 8, "marks": ["3 1/4", "1 5/8"]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 6]}, {"k": "fractionbar", "den": 6, "shaded": 29, "bars": 5}], {"k": "numberline", "from": 2, "to": 5, "den": 6, "marks": ["4 5/6", "2 4/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 2, 6]}, {"k": "fractionbar", "den": 6, "shaded": 15, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 6, "marks": ["2 1/2", "1 2/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 7, 14]}, {"k": "fractionbar", "den": 14, "shaded": 62, "bars": 5}], {"k": "numberline", "from": 1, "to": 5, "den": 14, "marks": ["4 3/7", "1 9/14"]}),
        ([{"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 10, "bars": 4}], {"k": "numberline", "from": 1, "to": 4, "den": 3, "marks": ["3 1/3", "1 2/3"]}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "fractionbar", "den": 8, "shaded": 47, "bars": 6}], {"k": "numberline", "from": 3, "to": 6, "den": 8, "marks": ["5 7/8", "3 4/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 24, "bars": 5}], {"k": "numberline", "from": 3, "to": 5, "den": 5, "marks": ["4 4/5", "3 3/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 6]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 6, "marks": ["3 5/6", "2 4/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 54, "bars": 7}], {"k": "numberline", "from": 4, "to": 7, "den": 8, "marks": ["6 3/4", "4 5/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "5/8"}, {"k": "fractionbar", "den": 8, "shaded": 18, "bars": 3}], {"k": "numberline", "from": 0, "to": 3, "den": 8, "marks": ["2 1/4", "5/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 13, "bars": 5}], {"k": "numberline", "from": 2, "to": 5, "den": 3, "marks": ["4 1/3", "2 2/3"]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 25, "bars": 6}], {"k": "fractionbar", "den": 4, "shaded": 25, "bars": 7}),
        ([{"k": "fractionstrips", "dens": [1, 4, 5, 6, 8]}, {"k": "fractionlines", "dens": [4, 5, 6, 8], "to": 1}], {"k": "fractionlines", "dens": [4, 5], "to": 1, "marks": ["1/5", "3/5", "1/4", "2/4"]}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 5, 15]}, {"k": "fractionbar", "den": 15, "shaded": 54, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 15, "marks": ["3 3/5", "2 1/15"]}),
        ([{"k": "fractionstrips", "dens": [1, 4], "line": "2/4"}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}], {"k": "numberline", "from": 0, "to": 4, "den": 4, "marks": ["3 1/4", "2/4"]}),
    ],
})
# ---- end best tools ----
