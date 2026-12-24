"""G5 · Subtract mixed numbers. WRM Y6 Autumn Block 3 (Fractions A) Step 8.
Sources: the step's Guide D teaching guide, teaching slides (5 3/4 − 1 3/8 with no break; Amal thinks 2 1/4 − 5/12 is
impossible; 4 7/20 − 2 7/10 breaks a whole; Ahmed, Amir and Khadija's methods) and worksheet (bars, calculations, Faisal's
potatoes). Denominators can be unrelated now. CCSS test items added: 4 1/3 − 1 5/9 (You Do and Exit type) and the word
problem 4 1/8 in − 2 1/2 in. Pictures are our own: the first number as bars cut into the common denominator, the second
crossed out. Year build yb33."""
from defs._yb20 import den_word
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G5_Subtract_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 5",
    title="Subtract mixed numbers",
    ican="I can subtract mixed numbers with different denominators.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 8",
    student_intro="In this lesson we will subtract mixed numbers, and break a whole when we need to.",
    warm4=[
        calc("7 × 9 =", "63", strand="Multiply", when="fluency"),
        dict(q=f'Complete.<div class="vis">{E(M(2, 2, 6), "+", M(1, 3, 6), "=", ("m", None, None, 6), fs=34)}</div>', a="3 5/6",
             slide="2 2/6 + 1 3/6 = ___", strand="Add mixed numbers", when="last week"),
        calc("4,375 + 2,846 =", "7,221", strand="Add", when="last month"),
        calc("2,016 ÷ 6 =", "336", strand="Divide", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E(M(3, 1, 4), "=", M(2, None, 4), fs=46)}</div>', a="2 5/4", slide="3 1/4 = 2 ___/4"),
        calc("5/6 − 1/4 =", "7/12"),
        dict(q=f'Is 3/8 enough to take 1/2?{choices(["Yes", "No"])}', a="No (1/2 = 4/8)", slide="Is 3/8 enough to take away 1/2?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 3 1/4"), ("common multiple", "a number in both times tables: 12 is in the 3s and the 4s"),
               ("difference", "the answer to a subtraction")],
        svg=col(take_bars(M(3, 1, 3), M(1, 1, 2)), E(M(3, 2, 6), "=", M(2, 8, 6), fs=30), E(M(2, 8, 6), "−", M(1, 3, 6), "=", M(1, 5, 6), fs=30), gap=6),
        rule="Change the parts to a common denominator. Is the first part big enough? If not, break 1 whole. Subtract the wholes, then the parts.",
        stem="The parts are ___ and ___. I (do / do not) break a whole. The answer is ___.",
    ),
    ido=[
        psub(M(5, 3, 4), M(1, 3, 8)),
        psub(M(3, 1, 3), M(1, 1, 2)),
        psub(M(4, 7, 20), M(2, 7, 10), bars_=False),
    ],
    wedo=[
        psub(M(4, 5, 6), M(2, 1, 4), bars_=False),
        psub(M(5, 1, 4), M(2, 2, 3), bars_=False),
        dict(prompt="Amal says 3 1/5 − 1 1/2 is impossible because 1/5 is less than 1/2. Is Amal right?", svg=work_sub(M(3, 1, 5), M(1, 1, 2)),
             work=choices(["Yes", "No"]), a="No. Break a whole: 3 2/10 = 2 12/10. 2 12/10 − 1 5/10 = 1 7/10."),
        psub(M(6, 2, 3), M(3, 3, 4), bars_=False),
    ],
    youdo=[
        psub(M(3, 3, 4), M(1, 1, 2), stars=1),
        psub(M(4, 5, 6), M(1, 1, 3), stars=1, bars_=False),
        dict(stars=1, prompt="Find 5 1/2 − 2 1/4. Circle the answer.", svg=E(M(5, 1, 2), "−", M(2, 1, 4), "=", "?", fs=44),
             work=choices(["3 1/4", "3 1/2", "7 3/4"]), a="3 1/4"),
        psub(M(4, 1, 3), M(1, 5, 9), stars=2, bars_=False),
        psub(M(6, 1, 5), M(1, 3, 4), stars=2, bars_=False),
        psub(M(4, 1, 8), M(2, 1, 2), stars=2, bars_=False, prompt="A plant is 4 1/8 in tall. Another plant is 2 1/2 in tall. Find how much taller the first plant is."),
        dict(stars=3, prompt="Faisal has 4 2/5 kg of potatoes. He uses 1 1/2 kg. He has 2 3/4 kg of carrots. Find how many more kg of potatoes than carrots he has now.", **WORK,
             svg=E((None, None), "kg", fs=34), a="4 2/5 − 1 1/2 = 4 4/10 − 1 5/10 = 2 9/10; 2 9/10 − 2 3/4 = 2 18/20 − 2 15/20 = 3/20 kg"),
        dict(stars=3, prompt="True or false? 7 1/6 − 2 2/3 is more than 5. Explain why.", svg=E(M(7, 1, 6), "−", M(2, 2, 3), fs=44),
             work=choices(["True", "False"]) + explain("It is not, because"), a="False. 1/6 is less than 4/6, so we break a whole: 6 7/6 − 2 4/6 = 4 3/6."),
    ],
    exit=[
        psub(M(4, 2, 5), M(2, 3, 4), bars_=False, prompt="Faisal has 4 2/5 kg of potatoes and 2 3/4 kg of carrots. Find how much heavier the potatoes are."),
        psub(M(5, 2, 3), M(1, 8, 9), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 8 · Subtract mixed numbers"
L["guide_url"] = gurl("G5", 3, 8)
L["guide"] = guide(
    one="Change the fraction parts to a common denominator, compare them, break 1 whole if the first part is too small, then subtract the wholes and the parts: “The first part is too small, so I break 1 whole.”",
    dnm="compare the parts AFTER making the denominators the same (1/5 = 2/10 is less than 1/2 = 5/10). Never take the small part from the big one the wrong way around.",
    model="Bars of the first number cut into the common denominator; cross out whole bars, then the parts from the right (the broken whole shows).",
    avoid="Saying it is impossible (Amal). Taking the parts in the wrong order. Always changing to improper fractions. Subtracting unlike parts.",
    strands=["multiply facts (fluency)", "add mixed numbers (last week)", "add (last month)", "divide (last term)"],
    checks=["Break a whole: 3 1/4 = 2 5/4.", "5/6 − 1/4 = 7/12.", "Compare parts: 3/8 is less than 4/8."],
    gate="if breaking a whole is shaky, run the instructional assistant pre-teach (bar model, one whole broken into parts) before unlike denominators.",
    vocab=[("mixed number", "a whole number and a fraction"), ("common multiple", "a number in both times tables"), ("difference", "the answer to a subtraction")],
    words=["“What number do both denominators go into?”", "“Is the first part big enough?”", "“Break 1 whole: how many parts is 1 whole?”",
           "“Check: add your answer back.”"],
    routine="Read it, change the parts, say “break” or “no break”, solve it, check by adding back. Choral, partner, alone.",
    route=["5 3/4 − 1 3/8: 6/8 − 3/8, no break: 4 3/8.", "3 1/3 − 1 1/2: 2/6 is less than 3/6: break, 2 8/6 − 1 3/6 = 1 5/6.",
           "4 7/20 − 2 7/10: 7/20 is less than 14/20: break, 3 27/20 − 2 14/20 = 1 13/20."],
    ido_watch=["<b>Taking 2/6 from 3/6</b> the wrong way: “Can you take 3 from 2?”", "<b>Forgetting the broken whole</b>: “We used 1 whole. Count the wholes again.”"],
    talk="Partner A changes the parts, partner B says “break” or “no break” and why. Stem: “The first part is ___, so ___.”",
    wedo_watch=["<b>Agreeing with Amal</b>: “Can we break a whole?”", "<b>Not changing to twelfths</b> before comparing: “Same-size parts first.”"],
    stuck="Forced choice: “Break a whole: yes or no?” Then shade the bar and cross out one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts, fraction strips and the Mixed numbers tool ready.",
    skip="Protect: no-break subtraction, then one break on bars. Leave Faisal's 2-step problem and the true or false (★★★) for later.",
    exits=["Faisal: 4 2/5 − 2 3/4 = 4 8/20 − 2 15/20 = 3 28/20 − 2 15/20 = 1 13/20 kg. Shows: breaks a whole in a word problem.",
           "5 2/3 − 1 8/9 = 5 6/9 − 1 8/9 = 4 15/9 − 1 8/9 = 3 7/9. Shows: CCSS assessment type (like 4 1/3 − 1 5/9)."],
    show="Show 5 3/4 − 1 3/8 and 4 7/20 − 2 7/10: “Which needs breaking a whole? How do you know?” (The second: 7/20 is less than 14/20.)",
    stems="“The parts are ___ and ___.” · “The first part is too small, so I break 1 whole.” · “The difference is ___.”",
    support="Multiplication chart, fraction strips (several wholes), the Mixed numbers tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add mixed numbers", "add", "divide"],
                             "Give a multiplication chart for box 1, fraction strips for box 2, a place value chart for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract mixed numbers, and break a whole when we need to.",
    point="3 1/3 − 1 1/2: in sixths, 3 2/6 − 1 3/6. 2/6 is less than 3/6, so break 1 whole into 6/6: 2 8/6. Then 2 − 1 = 1 and 8/6 − 3/6 = 5/6: 1 5/6.",
    ell="Pre-teach mixed number, common multiple, difference. Act out “break”: swap 1 whole strip for 6 sixths. Frame: “The first part is too small, so I break 1 whole.”",
    student="“3 2/6 = 2 8/6. 2 8/6 − 1 3/6 = 1 5/6.” Choral, partner, alone.",
    tier2="Fraction strips: build 3 1/3 in sixths, swap a whole for 6 sixths, take away 1 whole and 3 sixths.",
    watch="Students who write 2 1/6 (took 2/6 from 3/6). Response: “Is 2/6 enough to take 3/6? Break a whole.”")

finish(L, {
    "prereq": [
        n_gen("We break 1 whole of 3 1/4.", "1 whole = 4/4. 3 1/4 = 2 + 4/4 + 1/4 = 2 5/4. The value is the same.",
              ["Take 1 whole from the 3.", "1 whole = 4/4.", "4/4 + 1/4 = 5/4.", "Write 2 5/4."], "Frame: “1 whole = ___ quarters.”",
              "Strips: swap 1 whole for 4 quarters.", "Writing 2 1/4. Response: “Where did the whole go?”", [tools_mx(3, 1, 4)], you=False,
              stuck="Gate: if breaking a whole is not secure, run the instructional assistant pre-teach first."),
        n_gen("We find 5/6 − 1/4.", "6 and 4 both go into 12: 10/12 − 3/12 = 7/12.", ["6 and 4 both go into 12.", "10/12 − 3/12.", "Write 7/12."],
              "Frame: “6 and 4 both go into ___.”", "Strips in twelfths.", "Writing 4/2. Response: “Same-size parts first.”", [tools_fl([4, 6, 12])], you=False),
        n_gen("We decide if 3/8 is enough to take 1/2.", "1/2 = 4/8. 3/8 is less than 4/8, so it is not enough: we would break a whole.",
              ["1/2 = 4/8.", "Compare 3/8 and 4/8.", "3 is less than 4: circle No."], "Frame: “3/8 is less than ___, so ___.”",
              "Strips: lay 3/8 next to 1/2.", "Saying Yes (3 is more than 1). Response: “Same-size parts first.”", [tools_fl([2, 8])], you=False),
    ],
    "ido": [
        n_sub(M(5, 3, 4), M(1, 3, 8), you=False, say="“3/4 = 6/8. Is 6/8 enough to take 3/8? Yes.”", student="“5 − 1 = 4. 6/8 − 3/8 = 3/8. 4 3/8.”"),
        n_sub(M(3, 1, 3), M(1, 1, 2), you=False, say="“Sixths: 2/6 and 3/6. Not enough. Break a whole.”", student="“2 8/6 − 1 3/6 = 1 5/6.”"),
        n_sub(M(4, 7, 20), M(2, 7, 10), you=False, say="“7/10 = 14/20. Is 7/20 enough? No.”", student="“3 27/20 − 2 14/20 = 1 13/20.”"),
    ],
    "wedo": [
        n_sub(M(4, 5, 6), M(2, 1, 4), you=False),
        n_sub(M(5, 1, 4), M(2, 2, 3), you=False),
        n_gen("We check Amal's idea.", "It is possible: break a whole. 3 2/10 = 2 12/10. 2 12/10 − 1 5/10 = 1 7/10.",
              ["1/5 = 2/10, 1/2 = 5/10.", "2/10 is not enough: break a whole.", "2 12/10 − 1 5/10 = 1 7/10.", "Circle No."],
              "Frame: “Amal is not right because we can ___.”", "Strips in tenths: swap a whole for 10 tenths.",
              "Agreeing with Amal. Response: “Can we break a whole into tenths?”", [tools_mx(3, 2, 10), tools_fb(10, 32, 4)], you=False),
        n_sub(M(6, 2, 3), M(3, 3, 4), you=False),
    ],
    "youdo": [
        n_sub(M(3, 3, 4), M(1, 1, 2)),
        n_sub(M(4, 5, 6), M(1, 1, 3)),
        n_gen("We find 5 1/2 − 2 1/4 and circle the answer.", "1/2 = 2/4. Wholes 5 − 2 = 3. Parts 2/4 − 1/4 = 1/4. Answer 3 1/4.",
              ["1/2 = 2/4.", "Wholes: 5 − 2 = 3.", "Parts: 2/4 − 1/4 = 1/4.", "Circle 3 1/4."], "Frame: “I subtract the wholes. Then the parts.”",
              "Strips in quarters.", "Circling 7 3/4 (added). Response: “Point to the sign.”", [tools_mx(5, 2, 4)], tell="“Same-size parts first.”"),
        n_sub(M(4, 1, 3), M(1, 5, 9), reveals="CCSS assessment item: 4 1/3 − 1 5/9 = 2 7/9."),
        n_sub(M(6, 1, 5), M(1, 3, 4)),
        n_sub(M(4, 1, 8), M(2, 1, 2), intro="We find how much taller the first plant is.", ell="Frame: “The first plant is ___ in taller.” Point to “taller”: find the difference.",
              reveals="CCSS assessment item: word problem, 1 5/8 in."),
        n_gen("We find how many more kg of potatoes than carrots after Faisal uses some.", "Step 1: 4 2/5 − 1 1/2 = 4 4/10 − 1 5/10: break, 3 14/10 − 1 5/10 = 2 9/10. Step 2: 2 9/10 − 2 3/4 = 2 18/20 − 2 15/20 = 3/20 kg.",
              ["4 2/5 − 1 1/2 = 2 9/10.", "2 9/10 = 2 18/20, 2 3/4 = 2 15/20.", "2 − 2 = 0. 18/20 − 15/20 = 3/20.", "Write 3/20 kg."],
              "Frame: “First ___. Then ___. ___ kg more.”", "Bars: first the potatoes, then compare with the carrots.",
              "Comparing before using 1 1/2 kg. Response: “What happens first?”", [tools_fl([2, 4, 5, 10])],
              tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We decide if 7 1/6 − 2 2/3 is more than 5 and explain.", "2/3 = 4/6. 1/6 is less than 4/6, so we break a whole: 6 7/6 − 2 4/6 = 4 3/6. That is less than 5. False.",
              ["2/3 = 4/6.", "1/6 is not enough: break a whole.", "6 7/6 − 2 4/6 = 4 3/6.", "Circle False. Explain: we break a whole."],
              "Frame: “It is not, because ___.”", "Strips in sixths.", "Circling True (7 − 2 = 5). Response: “Is 1/6 enough to take 4/6?”",
              [tools_mx(7, 1, 6)], tell="“Explain with the word ‘break’.”", reveals="Reasons about breaking a whole (assessment format: explain why)."),
    ],
    "exit": [
        n_sub(M(4, 2, 5), M(2, 3, 4), you=False, intro="We find how much heavier the potatoes are.", reveals="Breaks a whole in a word problem: 1 13/20 kg."),
        n_sub(M(5, 2, 3), M(1, 8, 9), you=False, reveals="CCSS assessment type: unlike denominators with a break, 3 7/9."),
    ],
})


# ---------- 26 Nov (qw7): visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd as _gd_s


def _S(concrete, visual, say, tools, ideas=None, pt=None):
    """pt: the problem's own tools (pre-loaded), added in front of the note when the note has none."""
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if pt: d["_pt"] = pt
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            pt = s.pop("_pt", None)
            top = _gd_s(tools=pt) if pt and "gtools" not in str(g) else ""
            ng = type(g)(top + g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


from math import gcd as _gcd


def _ms(w, n, d):
    return f"{w} {n}/{d}" if n else f"{w}"


def _subS(a, b, unit=""):
    """support card for a − b (each (whole, num, den)): strips in the common denominator, break a whole if needed."""
    (w1, n1, d1), (w2, n2, d2) = a, b
    D = d1 * d2 // _gcd(d1, d2)
    p1, p2 = n1 * D // d1, n2 * D // d2
    u = f" {unit}" if unit else ""
    nm = {4: "quarters", 6: "sixths", 8: "eighths", 9: "ninths", 10: "tenths", 12: "twelfths", 20: "twentieths"}.get(D) or den_word(D)
    wh = f"{w2} whole" + ("s" if w2 != 1 else "")
    same = "" if d1 == d2 == D else f"Change to {nm}: {_ms(w1, p1, D)} and {_ms(w2, p2, D)}."
    steps = [f"Build {_ms(w1, n1, d1)} with whole strips and fraction strips."] + ([same] if same else [])
    if p1 < p2:
        steps += [f"{p1}/{D} is not enough to take {p2}/{D}: break 1 whole into {D}/{D}. Now {_ms(w1 - 1, p1 + D, D)}.",
                  f"Take away {wh} and {p2}/{D}: {_ms(w1 - 1 - w2, p1 + D - p2, D)}{u}."]
        vis = [f"Number line from {w2} to {w1 + 1} in {nm}.", f"Count up from {_ms(w2, p2, D)} to {_ms(w1, p1, D)}: the jump is {_ms(w1 - 1 - w2, p1 + D - p2, D)}."]
        say = "“Not enough parts? Break a whole into parts. The value stays the same.”"
        mx = {"k": "mixedfrac", "whole": w1 - 1, "num": p1 + D, "den": D} if p1 + D <= 12 and D <= 12 else {"k": "fractionbar", "den": D, "shaded": w1 * D + p1, "bars": w1 + 1}
    else:
        steps += [f"Take away {wh} and {p2}/{D}: {_ms(w1 - w2, p1 - p2, D)}{u}."]
        vis = [f"Number line from {w2} to {w1 + 1} in {nm}.", f"Count up from {_ms(w2, p2, D)} to {_ms(w1, p1, D)}: the jump is {_ms(w1 - w2, p1 - p2, D)}."]
        say = "“Same-size parts first. Then wholes from wholes, parts from parts.”"
        mx = {"k": "mixedfrac", "whole": w1, "num": p1, "den": D} if D <= 12 else {"k": "fractionbar", "den": D, "shaded": w1 * D + p1, "bars": w1 + 1}
    fl = {"k": "fractionlines", "dens": sorted({d1, d2, D}) if D <= 12 else sorted({d1, d2}), "to": 1}
    nl = {"k": "numberline", "from": w2, "to": w1 + 1, "den": D, "marks": [_ms(w2, p2, D), _ms(w1, p1, D)]}
    return _S(steps, vis, say, [mx, fl if D <= 12 else nl, nl] if D <= 12 else [mx, nl])


_add_support(L, {
    "prereq": [
        _S(["Build 3 1/4 with 3 whole strips and 1 quarter strip.", "Swap 1 whole strip for 4 quarter strips.", "Now 2 wholes and 5 quarters: 2 5/4."],
           ["Draw 3 bars and 1 quarter.", "Cut one whole bar into 4 quarters: 2 5/4."], "“Breaking a whole does not change the amount.”",
           [{"k": "mixedfrac", "whole": 2, "num": 5, "den": 4}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}]),
        _S(["Lay strips of 5/6 and 1/4.", "Find strips that fit both: twelfths. 5/6 = 10/12, 1/4 = 3/12.", "10/12 − 3/12 = 7/12."],
           ["Fraction lines in 4ths, 6ths and 12ths.", "Mark 10/12 and 3/12. The gap is 7/12."], "“Same-size parts first, then subtract.”",
           [{"k": "fractionlines", "dens": [4, 6, 12], "marks": ["5/6", "1/4"]}]),
        _S(["Lay 3 eighth strips next to a half strip.", "The half is 4 eighths: 3 eighths is shorter.", "Not enough."], ["Fraction lines: 3/8 and 1/2.", "3/8 is before 4/8."],
           "“1/2 is 4/8. 3/8 is less.”", [{"k": "fractionlines", "dens": [2, 8], "marks": ["3/8", "1/2"]}]),
    ],
    "ido": [_subS((5, 3, 4), (1, 3, 8)), _subS((3, 1, 3), (1, 1, 2)), _subS((4, 7, 20), (2, 7, 10))],
    "wedo": [_subS((4, 5, 6), (2, 1, 4)), _subS((5, 1, 4), (2, 2, 3)), _subS((3, 1, 5), (1, 1, 2)), _subS((6, 2, 3), (3, 3, 4))],
    "youdo": [_subS((3, 3, 4), (1, 1, 2)), _subS((4, 5, 6), (1, 1, 3)), _subS((5, 1, 2), (2, 1, 4)), _subS((4, 1, 3), (1, 5, 9)),
              _subS((6, 1, 5), (1, 3, 4)), _subS((4, 1, 8), (2, 1, 2), "in"),
              _S(["Build 4 2/5 kg with strips in tenths: 4 4/10.", "Break a whole and take away 1 5/10: 2 9/10 kg left.", "Change to 20ths: 2 18/20 and 2 15/20. The difference: 3/20 kg."],
                 ["Bar model step 1: 4 2/5 − 1 1/2 = 2 9/10.", "Bar model step 2: compare 2 9/10 and 2 3/4."], "“First what Faisal uses. Then compare with the carrots.”",
                 [{"k": "fractionlines", "dens": [2, 4, 5, 10], "marks": ["2/5", "1/2", "9/10", "3/4"]}, {"k": "numberline", "from": 2, "to": 3, "den": 20, "marks": ["2 15/20", "2 18/20"]}]),
              _subS((7, 1, 6), (2, 2, 3))],
    "exit": [_subS((4, 2, 5), (2, 3, 4), "kg"), _subS((5, 2, 3), (1, 8, 9))],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply 7 × 9.", steps=["Think 7 × 10 = 70.", "Take away one 7: 63.", "Write 63."],
          point="9 groups of 7 is one group less than 10 groups of 7.", ell="Frame: “7 times 9 is ___.”", tier2="Multiplication chart: column 9, row 7.",
          watch="Writing 56 or 72. Response: “10 sevens is 70. Take one 7 away.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9}],
          support=_S(["Make 7 rows of 9 counters.", "Count 7 rows of 10, take 7 away."], ["Draw an array 7 by 9."], "“7 × 9 is 7 equal rows of 9.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd_s(intro="In this box we add 2 2/6 and 1 3/6.", steps=["Add the wholes: 2 + 1 = 3.", "Add the sixths: 2/6 + 3/6 = 5/6.", "Write 3 5/6."],
          point="Same denominator: wholes with wholes, sixths with sixths.", ell="Frame: “3 wholes and 5 sixths.”", tier2="Fraction strips in sixths.",
          watch="Writing 3 5/12. Response: “The parts stay sixths.”", tools=[{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6}],
          support=_S(["Build 2 2/6 and 1 3/6 with strips.", "Put the wholes together: 3. Put the sixths together: 5/6."], ["Number line in sixths: from 2 2/6 jump 1, then 3/6.", "Land on 3 5/6."],
                     "“Wholes with wholes, parts with parts.”", [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6}, {"k": "numberline", "from": 2, "to": 4, "den": 6, "marks": ["2 2/6", "3 5/6"]}])),
    _gd_s(intro="In this box we add 4,375 and 2,846.", steps=["Ones: 5 + 6 = 11: write 1, exchange 1.", "Tens: 7 + 4 + 1 = 12: write 2, exchange 1.", "Hundreds: 3 + 8 + 1 = 12: write 2, exchange 1.", "Thousands: 4 + 2 + 1 = 7. Write 7,221."],
          point="10 of a place make 1 of the next place, so we exchange.", ell="Frame: “4,375 plus 2,846 is ___.”", tier2="Place value counters for both numbers.",
          watch="Writing 6,111 (no exchanges). Response: “11 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": "4,375", "b": "2,846"}],
          support=_S(["Show 4,375 and 2,846 with place value counters.", "Join each column. Exchange each 10 for 1 of the next column."], ["Bar model: parts 4,375 and 2,846, whole ?."],
                     "“10 ones make 1 ten; 10 tens make 1 hundred.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7221}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4375, 2846], "answer": 7221}])),
    _gd_s(intro="In this box we divide 2,016 by 6.", steps=["20 hundreds ÷ 6 = 3 hundreds r 2.", "21 tens ÷ 6 = 3 tens r 3.", "36 ones ÷ 6 = 6.", "Write 336."],
          point="We share each place into 6 equal groups and exchange what is left.", ell="Frame: “2,016 divided by 6 is ___.”", tier2="Place value counters shared into 6 rows.",
          watch="Writing 36 (missing the hundreds). Response: “2 thousands is 20 hundreds: share them.”", tools=[{"k": "column", "op": "÷", "a": "2,016", "b": 6, "layout": "short"}],
          support=_S(["Show 2,016 with counters.", "Exchange 2 thousands for 20 hundreds. Share into 6 groups.", "Exchange the leftovers and keep sharing."], ["Draw 6 circles. Share hundreds, tens, ones.", "Each circle: 336."],
                     "“We share equally, one place at a time.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2016}, {"k": "barmodel", "mode": "share", "total": 2016, "groups": 6, "each": "?", "answer": 336}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# mixedfrac fractionlines numberline fractionbar (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "hit": [7, 9]}, {"k": "array", "rows": 7, "cols": 9}, {"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}],
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6}, {"k": "numberline", "from": 2, "to": 4, "den": 6, "marks": ["2 2/6", "3 5/6"]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}],
        [{"k": "column", "op": "+", "a": "4,375", "b": "2,846"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7221}, {"k": "base10", "a": 4375, "b": 2846, "op": "+"}],
        [{"k": "column", "op": "÷", "a": "2,016", "b": 6, "layout": "short"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2016}, {"k": "base10", "a": 2016, "op": "show"}],
    ],
    "prereq": [
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "13/4", "show": "?", "answer": "13/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}],
        [{"k": "fractionlines", "dens": [4, 6, 12], "to": 1}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}, {"k": "fractionstrips", "dens": [1, 4, 6, 12]}],
        [{"k": "fractionlines", "dens": [2, 8], "to": 1}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}, {"k": "fractionstrips", "dens": [1, 2, 8]}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 5, "num": 6, "den": 8, "shape": "square"}, {"k": "fractionlines", "dens": [4, 8], "to": 3}, {"k": "numberline", "from": 1, "to": 6, "den": 8, "marks": ["1 3/8", "5 6/8"]}],
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [2, 3], "to": 3}, {"k": "numberline", "from": 1, "to": 4, "den": 6, "marks": ["1 3/6", "3 2/6"]}],
        [{"k": "mixedfrac", "num": 87, "den": 20}, {"k": "fractionlines", "dens": [10], "to": 3}, {"k": "numberline", "from": 2, "to": 5, "den": 20, "marks": ["2 14/20", "4 7/20"]}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 4, "num": 10, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [4, 6], "to": 3}, {"k": "numberline", "from": 2, "to": 5, "den": 12, "marks": ["2 3/12", "4 10/12"]}],
        [{"k": "mixedfrac", "whole": 5, "num": 3, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 3}, {"k": "numberline", "from": 2, "to": 6, "den": 12, "marks": ["2 8/12", "5 3/12"]}],
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 10, "shape": "square"}, {"k": "fractionlines", "dens": [2, 5, 10], "to": 1}, {"k": "numberline", "from": 1, "to": 4, "den": 10, "marks": ["1 5/10", "3 2/10"]}],
        [{"k": "mixedfrac", "whole": 6, "num": 8, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 3}, {"k": "numberline", "from": 3, "to": 7, "den": 12, "marks": ["3 9/12", "6 8/12"]}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 3, "num": 3, "den": 4, "shape": "square"}, {"k": "fractionlines", "dens": [2, 4], "to": 3}, {"k": "numberline", "from": 1, "to": 4, "den": 4, "marks": ["1 2/4", "3 3/4"]}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [3, 6], "to": 3}, {"k": "numberline", "from": 1, "to": 5, "den": 6, "marks": ["1 2/6", "4 5/6"]}],
        [{"k": "mixedfrac", "whole": 5, "num": 2, "den": 4, "shape": "square"}, {"k": "fractionlines", "dens": [2, 4], "to": 1}, {"k": "numberline", "from": 2, "to": 6, "den": 4, "marks": ["2 1/4", "5 2/4"]}],
        [{"k": "mixedfrac", "whole": 4, "num": 3, "den": 9, "shape": "square"}, {"k": "fractionlines", "dens": [3, 9], "to": 3}, {"k": "numberline", "from": 1, "to": 5, "den": 9, "marks": ["1 5/9", "4 3/9"]}],
        [{"k": "mixedfrac", "num": 124, "den": 20}, {"k": "fractionlines", "dens": [4, 5], "to": 3}, {"k": "numberline", "from": 1, "to": 7, "den": 20, "marks": ["1 15/20", "6 4/20"]}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 8, "shape": "square"}, {"k": "fractionlines", "dens": [2, 8], "to": 3}, {"k": "numberline", "from": 2, "to": 5, "den": 8, "marks": ["2 4/8", "4 1/8"]}],
        [{"k": "fractionlines", "dens": [2, 4, 5, 10], "to": 1}, {"k": "numberline", "from": 2, "to": 3, "den": 20, "marks": ["2 15/20", "2 18/20"]}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}],
        [{"k": "mixedfrac", "whole": 7, "num": 1, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 2, "to": 8, "den": 6, "marks": ["2 4/6", "7 1/6"]}],
    ],
    "exit": [
        [{"k": "mixedfrac", "num": 88, "den": 20}, {"k": "fractionlines", "dens": [4, 5], "to": 3}, {"k": "numberline", "from": 2, "to": 5, "den": 20, "marks": ["2 15/20", "4 8/20"]}],
        [{"k": "mixedfrac", "whole": 5, "num": 6, "den": 9, "shape": "square"}, {"k": "fractionlines", "dens": [3, 9], "to": 3}, {"k": "numberline", "from": 1, "to": 6, "den": 9, "marks": ["1 8/9", "5 6/9"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 63, "rows": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 6]}, {"k": "numberline", "from": 2, "to": 4, "den": 6, "marks": ["2 2/6", "3 5/6"]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 7221}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4375, 2846], "answer": 7221}),
        ({"k": "barmodel", "mode": "share", "total": 2016, "groups": 6, "each": "?", "answer": 336}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2016}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12], "line": "5/6"}, {"k": "fractionbar", "den": 6, "shaded": 5, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 2, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3, "bars": 1}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "numberline", "from": 1, "to": 6, "den": 8, "marks": ["1 3/8", "5 6/8"]}),
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "numberline", "from": 1, "to": 4, "den": 6, "marks": ["1 3/6", "3 2/6"]}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "numberline", "from": 2, "to": 5, "den": 20, "marks": ["2 14/20", "4 7/20"]}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "numberline", "from": 2, "to": 5, "den": 12, "marks": ["2 3/12", "4 10/12"]}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "numberline", "from": 2, "to": 6, "den": 12, "marks": ["2 8/12", "5 3/12"]}),
        ({"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "numberline", "from": 1, "to": 4, "den": 10, "marks": ["1 5/10", "3 2/10"]}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "numberline", "from": 3, "to": 7, "den": 12, "marks": ["3 9/12", "6 8/12"]}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "numberline", "from": 1, "to": 4, "den": 4, "marks": ["1 2/4", "3 3/4"]}),
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "numberline", "from": 1, "to": 5, "den": 6, "marks": ["1 2/6", "4 5/6"]}),
        ({"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "numberline", "from": 2, "to": 6, "den": 4, "marks": ["2 1/4", "5 2/4"]}),
        ({"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "numberline", "from": 1, "to": 5, "den": 9, "marks": ["1 5/9", "4 3/9"]}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "numberline", "from": 1, "to": 7, "den": 20, "marks": ["1 15/20", "6 4/20"]}),
        ({"k": "fractionstrips", "dens": [1, 2, 8]}, {"k": "numberline", "from": 2, "to": 5, "den": 8, "marks": ["2 4/8", "4 1/8"]}),
        ({"k": "fractionstrips", "dens": [1, 2, 4, 5], "line": "2/5"}, {"k": "fractionbar", "den": 5, "shaded": 2, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "numberline", "from": 2, "to": 8, "den": 6, "marks": ["2 4/6", "7 1/6"]}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "numberline", "from": 2, "to": 5, "den": 20, "marks": ["2 15/20", "4 8/20"]}),
        ({"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "numberline", "from": 1, "to": 6, "den": 9, "marks": ["1 8/9", "5 6/9"]}),
    ],
})
