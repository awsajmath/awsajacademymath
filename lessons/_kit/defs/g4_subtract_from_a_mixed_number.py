"""G4 · Subtract from a mixed number. WRM Y5 Autumn Block 4 (Fractions A) Step 15.
Sources: the step's Guide D teaching guide, teaching slides (2 1/3 − 1/12 and 2 1/3 − 1 on bar models, Rashid's
1 3/4 − 5/8, the difference 8 − 7 5/8 by counting on, Luay converting to an improper fraction) and worksheet.
Break apart the mixed number: subtract a whole (keep the fraction) or a fraction (keep the whole); no breaking a whole
yet (next step). Pictures are our own: every whole is one bar cut into the common denominator; what we take away is
crossed out. Year build yb33."""
from fractions import Fraction as Fr
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, nl_seg, tools_mx, tools_fb, tools_fl, gurl, BOX)
from defs._cc_b5 import guide, learn_guide, calc, vis
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices, flist

E = lambda *it, fs=40: xeq(list(it), fs=fs)
WORK = {"work": True, "multistep": True}

L = dict(
    id="G4_Subtract_from_a_mixed_number", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "numberline"],
    grade="Grade 4",
    title="Subtract from a mixed number",
    ican="I can subtract a whole or a fraction from a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 15",
    student_intro="In this lesson we will subtract a whole or a fraction from a mixed number.",
    warm4=[
        calc("9 × 6 =", "54", strand="Multiply", when="fluency"),
        dict(q=f'Is 7 a factor of 42?{choices(["Yes", "No"])}', a="Yes (7 × 6 = 42)", slide="Is 7 a factor of 42?", strand="Factors", when="last month"),
        dict(q='A square has sides of 5 cm. Find the perimeter.<p class="big"><span class="box"></span> cm</p>', a="20",
             slide="A square has sides of 5 cm. Find the perimeter. ___ cm", strand="Perimeter", when="earlier grade"),
        calc("723 − 458 =", "265", strand="Subtract", when="last term"),
    ],
    prereq=[
        dict(q=f'Break apart the mixed number.<div class="vis">{E(M(3, 4, 5), "=", "box", "+", (None, 5), fs=40)}</div>', a="3 + 4/5",
             slide="3 4/5 = ___ + ___"),
        calc("4/5 − 1/5 =", "3/5"),
        dict(q=f'Complete.<div class="vis">{E((1, 4), "=", (None, 8), fs=44)}</div>', a="2/8", slide="1/4 = ___/8"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/3"), ("partition", "split a number into parts: 2 1/3 = 2 + 1/3"),
               ("subtract", "take away: −")],
        svg=col(take_bars(M(2, 1, 3), 1), E(M(2, 1, 3), "−", "1", "=", M(1, 1, 3), fs=34), gap=16),
        rule="Break apart the mixed number. Take a whole from the wholes, or a fraction from the fraction. The other part stays the same.",
        stem="I subtract from the ___. The ___ stays the same.",
    ),
    ido=[
        psub(M(2, 1, 3), (1, 12)),
        psub(M(2, 1, 3), 1),
        psub(M(1, 3, 4), (5, 8), prompt="Rashid finds 1 3/4 − 5/8. Find the answer."),
    ],
    wedo=[
        psub(M(3, 4, 5), 2),
        psub(M(2, 4, 5), (1, 5)),
        psub(M(3, 1, 2), (3, 10), bars_=False),
        dict(prompt="Luay says: “To find 2 5/14 − 4/14, I must change 2 5/14 to an improper fraction.” Is Luay right?",
             svg=work_sub(M(2, 5, 14), (4, 14)), work=choices(["Yes", "No"]), a="No. Keep the whole: 5/14 − 4/14 = 1/14, so 2 1/14."),
    ],
    youdo=[
        psub(M(3, 2, 5), 1, stars=1),
        psub(M(2, 3, 4), (1, 4), stars=1),
        dict(stars=1, prompt="Find 4 5/6 − 2. Circle the answer.", svg=E(M(4, 5, 6), "−", "2", "=", "?", fs=44),
             work=choices(["2 5/6", "4 3/6", "2 3/6"]), a="2 5/6"),
        psub(M(3, 7, 10), (2, 5), stars=2, bars_=False),
        psub(M(3, 5, 6), (1, 3), stars=2, bars_=False),
        psub(M(5, 3, 4), (1, 8), stars=2, bars_=False, prompt="A bag has 5 3/4 kg of rice. Ali uses 1/8 kg. Find how much is left."),
        psub(M(4, 5, 8), 1, stars=3, bars_=False, **WORK,
             prompt="Sara has 4 5/8 m of ribbon. Sara uses 1 m. Then Sara uses 3/8 m. Find how much is left.",
             svg=E(("m", None, None, 8), "m", fs=34),
             a="4 5/8 − 1 = 3 5/8; 3 5/8 − 3/8 = 3 2/8 m"),
        dict(stars=3, prompt="Find the difference between 7 5/8 and 8. Count on.",
             svg=col(nl_seg(7, 8, 8, marks=[(Fr(61, 8), M(7, 5, 8))], w=460, fs=40), E("8", "−", M(7, 5, 8), "=", (None, 8), fs=44), gap=10),
             a="3/8 (count on 3 eighths from 7 5/8 to 8)"),
    ],
    exit=[
        psub(M(3, 4, 5), 2, bars_=False),
        psub(M(2, 2, 3), (1, 6), bars_=False),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 15 · Subtract from a mixed number"
L["guide_url"] = gurl("G4", 4, 15)
L["guide"] = guide(
    one="A mixed number is a whole part and a fraction part: subtract from just one part and leave the other: “I subtract from the ___. The ___ stays the same.”",
    dnm="decide first: are we taking a whole or a fraction? Make the denominators the same before taking a fraction. No breaking a whole today.",
    model="Bars: one bar for each whole, cut into the common denominator; cross out what we take away. A number line to count on for a difference.",
    avoid="Changing the whole mixed number to an improper fraction (not needed here). Taking a whole from the numerator.",
    strands=["multiply facts (fluency)", "factors (last month)", "perimeter (earlier grade)", "column subtraction (last term)"],
    checks=["Break apart 3 4/5 = 3 + 4/5.", "Subtract the same denominator: 4/5 − 1/5.", "Equivalent: 1/4 = 2/8."],
    gate="if breaking apart or same-denominator subtraction is shaky, run the instructional assistant pre-teach (2 1/4 − 1, then 2 4/5 − 1/5) on bars first.",
    vocab=[("mixed number", "a whole number and a fraction"), ("partition", "split a number into parts"), ("subtract", "take away")],
    words=["“How can we break apart the mixed number?”", "“Are we subtracting a whole or a fraction?”",
           "“Are the denominators the same? What do we do first?”", "“What stays the same?”"],
    routine="Point, then say: point to the part we take from, say “whole” or “fraction”, then work. Choral, partner, alone.",
    route=["2 1/3 − 1/12: 1/3 = 4/12, take 1/12, keep the 2: 2 3/12.", "2 1/3 − 1: take 1 whole, keep 1/3: 1 1/3.",
           "Rashid: 1 3/4 − 5/8 = 1 6/8 − 5/8 = 1 1/8."],
    ido_watch=["<b>Taking from the wrong part</b>: “Is 1 a whole or a fraction?”", "<b>Not changing to eighths</b>: “Are the parts the same size?”"],
    talk="Partner A says “whole” or “fraction”; partner B says what stays the same. Swap. Stem: “I subtract from the ___. The ___ stays the same.”",
    wedo_watch=["<b>2 5/14 − 4/14 = 1/14</b> (dropped the whole): “Where did the 2 go?”", "<b>Agreeing with Luay</b>: “Is there an easier way?”"],
    stuck="Forced choice: “Are we subtracting a whole or a fraction?” Then point to that part on the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: take a whole, then a fraction with the same denominator. Leave the ribbon and the difference problems (★★★) for later.",
    exits=["3 4/5 − 2 = 1 4/5. Shows: subtracts a whole, keeps the fraction.", "2 2/3 − 1/6 = 2 3/6 (= 2 1/2). Shows: changes thirds to sixths, keeps the whole."],
    show="True or false: “2 − 3/7 is less than 1.” (False: we take away less than 1 whole, so more than 1 is left: 1 4/7.)",
    stems="“I subtract from the ___. The ___ stays the same.” · “I change ___ to ___.”",
    support="Fraction strips, the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "factors", "perimeter", "column subtraction"],
                             "Give a multiplication chart for boxes 1 and 2, a ruler and squared paper for box 3 and place value counters for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will subtract a whole or a fraction from a mixed number.",
    point="2 1/3 is 2 wholes and 1/3. Taking 1 whole changes only the wholes: 1 1/3. The fraction stays because we did not take any thirds.",
    ell="Pre-teach mixed number, break apart, subtract. Point to the whole bars, then the part bar. Frame: “I subtract from the wholes.”",
    student="“2 1/3 − 1 = 1 1/3. I subtract from the wholes. The fraction stays the same.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 2 wholes and 1/3, take 1 whole strip away, read what is left.",
    watch="Students who take 1 from the numerator (2 0/3). Response: “Is 1 a whole or a third? Take it from the wholes.”")

finish(L, {
    "prereq": [
        n_gen("We break apart 3 4/5.", "A mixed number is a whole part and a fraction part: 3 4/5 = 3 + 4/5.",
              ["Find the whole number: 3.", "Find the fraction: 4/5.", "Write 3 + 4/5."], "Frame: “The whole is ___. The fraction is ___.”",
              "Bars: 3 full bars and 4/5 of a bar.", "Writing 3 + 4. Response: “4 what? 4 fifths.”", [tools_mx(3, 4, 5)], you=False),
        n_gen("We subtract fifths.", "Same denominator: 4 fifths − 1 fifth = 3 fifths, 3/5.", ["Both are fifths.", "4 − 1 = 3.", "Write 3/5."],
              "Frame: “4 fifths − 1 fifth = ___ fifths.”", "Shade 4 parts of a bar of 5, cross out 1.",
              "Writing 3/0. Response: “Fifths − fifths = fifths.”", [tools_fb(5, 4)], you=False,
              stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
        n_gen("We change 1/4 to eighths.", "Each quarter splits into 2 eighths: × 2 top and bottom, 2/8.", ["8 = 4 × 2.", "× 2 top and bottom.", "Write 2/8."],
              "Frame: “1 quarter = ___ eighths.”", "Fraction strips: lay eighths under a quarter.", "Writing 1/8. Response: “Is 1/8 as big as 1/4?”",
              [tools_fl([4, 8])], you=False),
    ],
    "ido": [
        n_sub(M(2, 1, 3), (1, 12), you=False, say="“Thirds and twelfths: not the same size. 1/3 = 4/12.”", student="“2 4/12 − 1/12 = 2 3/12.”"),
        n_sub(M(2, 1, 3), 1, you=False, say="“We take a whole. Which part changes?”", student="“2 1/3 − 1 = 1 1/3. The fraction stays.”"),
        n_sub(M(1, 3, 4), (5, 8), you=False, say="“3/4 = 6/8. Is 6/8 enough to take 5/8? Yes.”", student="“1 6/8 − 5/8 = 1 1/8.”"),
    ],
    "wedo": [
        n_sub(M(3, 4, 5), 2, you=False),
        n_sub(M(2, 4, 5), (1, 5), you=False),
        n_sub(M(3, 1, 2), (3, 10), you=False),
        n_gen("We check Luay's idea.", "We only take fourteenths, so the whole 2 stays: 5/14 − 4/14 = 1/14, answer 2 1/14. Changing to 33/14 works but is harder.",
              ["Look: we take a fraction.", "Keep the whole: 2.", "5/14 − 4/14 = 1/14.", "Write 2 1/14. Circle No."],
              "Frame: “Luay is not right because ___.”", "Bars cut in 14: cross out 4 parts of the last bar.",
              "Circling Yes. Response: “Do we need to change the whole? Which part changes?”", [tools_fb(14, 33, 3)], you=False),
    ],
    "youdo": [
        n_sub(M(3, 2, 5), 1),
        n_sub(M(2, 3, 4), (1, 4)),
        n_gen("We find 4 5/6 − 2 and circle the answer.", "We take 2 wholes, so only the wholes change: 4 − 2 = 2. The 5/6 stays: 2 5/6.",
              ["Take the wholes: 4 − 2 = 2.", "Keep 5/6.", "Circle 2 5/6."], "Frame: “I subtract from the wholes. 5/6 stays.”",
              "Bars: 4 wholes and 5/6, cross out 2 whole bars.", "Circling 4 3/6 (took 2 from the numerator). Response: “Is 2 a whole or a sixth?”",
              [tools_mx(4, 5, 6)], tell="“Is it a whole or a fraction?”"),
        n_sub(M(3, 7, 10), (2, 5)),
        n_sub(M(3, 5, 6), (1, 3)),
        n_sub(M(5, 3, 4), (1, 8), intro="We find how much rice is left.", ell="Frame: “___ kg is left.” Point to “left”: subtract."),
        n_gen("We find how much ribbon is left after 2 cuts.", "2 steps: take the whole (4 5/8 − 1 = 3 5/8), then the fraction (3 5/8 − 3/8 = 3 2/8). The working grid holds both steps.",
              ["Read: start 4 5/8 m.", "Take 1 whole: 3 5/8.", "Take 3/8: 5/8 − 3/8 = 2/8.", "Write 3 2/8 m."],
              "Frame: “First ___. Then ___. ___ m is left.”", "Bars: 4 5/8 shaded; cross out 1 whole, then 3 eighths.",
              "Taking 1 3/8 from the fraction only. Response: “Step 1 is a whole. Step 2 is a fraction.”", [tools_mx(4, 5, 8), tools_fb(8, 37, 5)],
              tell="“Two steps. Do one at a time.”", reveals="Multi-step: whole, then fraction."),
        n_gen("We find the difference between 7 5/8 and 8.", "Count on from 7 5/8 to 8 in eighths: 6/8, 7/8, 8/8. That is 3 jumps, so the difference is 3/8.",
              ["Find 7 5/8 on the line.", "Count on to 8 in eighths.", "3 jumps: write 3/8."], "Frame: “From 7 5/8 to 8 is ___ eighths.”",
              "Count each tick mark with a finger from the dot to 8.", "Writing 5/8 (the part shaded). Response: “How far is it to 8?”",
              [{"k": "numberline", "from": 7, "to": 8, "den": 8, "marks": ["7 5/8"]}], tell="“Count on to the next whole.”",
              reveals="Finds a difference by counting on."),
    ],
    "exit": [
        n_sub(M(3, 4, 5), 2, you=False, reveals="Subtracts a whole and keeps the fraction."),
        n_sub(M(2, 2, 3), (1, 6), you=False, reveals="Changes thirds to sixths and keeps the whole (2 3/6 = 2 1/2)."),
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
        _sup(["Build 3 4/5 with fraction strips: 3 whole strips and 4 fifths.", "Push the 3 wholes to one side, the 4 fifths to the other.", "Say: 3 and 4/5."],
             ["Draw 3 full bars and 1 bar with 4 of 5 parts shaded.", "Draw a part-whole model: whole 3 4/5, parts 3 and 4/5."],
             "“A mixed number is wholes and a fraction. 3 4/5 = 3 + 4/5.”", [tools_mx(3, 4, 5), FB(5, 19, 4)]),
        _sup(["Lay 4 fifth strips.", "Take 1 away.", "Count the fifths left: 3."],
             ["Draw a bar of 5 parts. Shade 4. Cross out 1.", "3 shaded parts are left: 3/5."],
             "“4 fifths take away 1 fifth is 3 fifths. The parts stay fifths.”", [FB(5, 4), {"k": "numberline", "from": 0, "to": 1, "den": 5, "marks": ["4/5", "3/5"]}]),
        _sup(["Lay a 1/4 strip.", "Lay eighth strips under it until they match: 2 eighths."],
             ["Draw a bar in quarters and a bar in eighths, the same length.", "Shade 1 quarter. Shade the eighths under it: 2."],
             "“Each quarter splits into 2 eighths. 1/4 = 2/8.”", [tools_fl([4, 8], marks=["1/4", "2/8"])]),
    ],
    "ido": [sup_sub(M(2, 1, 3), (1, 12)), sup_sub(M(2, 1, 3), 1), sup_sub(M(1, 3, 4), (5, 8))],
    "wedo": [sup_sub(M(3, 4, 5), 2), sup_sub(M(2, 4, 5), (1, 5)), sup_sub(M(3, 1, 2), (3, 10)),
             sup_sub(M(2, 5, 14), (4, 14), ctx="We do not need an improper fraction: the whole 2 stays.")],
    "youdo": [sup_sub(M(3, 2, 5), 1), sup_sub(M(2, 3, 4), (1, 4)), sup_sub(M(4, 5, 6), 2), sup_sub(M(3, 7, 10), (2, 5)),
              sup_sub(M(3, 5, 6), (1, 3)), sup_sub(M(5, 3, 4), (1, 8), ctx="Use a 1 kg bag drawing: the rice is 5 3/4 bags."),
              _sup(["Lay 4 whole strips and 5 eighths for 4 5/8 m.", "Step 1: take away 1 whole strip: 3 5/8.", "Step 2: take away 3 eighths: 3 2/8."],
                   ["Draw 5 bars in eighths. Shade 4 5/8.", "Cross out 1 whole bar, then 3 eighths.", "Number line 3 to 5 in eighths: jump back 1, then 3/8."],
                   "“2 steps: a whole first, then a fraction. 3 2/8 m is left.”",
                   [tools_mx(4, 5, 8), {"k": "numberline", "from": 3, "to": 5, "den": 8, "marks": ["4 5/8", "3 5/8", "3 2/8"]}]),
              _sup(["Lay 7 whole strips and 5 eighths for 7 5/8.", "Add eighths one at a time until you make 8: 6/8, 7/8, 8/8.", "You added 3 eighths."],
                   ["Number line 7 to 8 in eighths. Mark 7 5/8.", "Jump 1 eighth at a time to 8: 3 jumps."],
                   "“The difference is how far it is from 7 5/8 to 8: 3/8.”",
                   [{"k": "numberline", "from": 7, "to": 8, "den": 8, "marks": ["7 5/8"]}, FB(8, 5)])],
    "exit": [sup_sub(M(3, 4, 5), 2), sup_sub(M(2, 2, 3), (1, 6))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 6.", steps=["Think 9 groups of 6.", "10 sixes are 60.", "Take 1 six away: 54."],
         point="9 × 6 is 9 groups of 6. 10 groups are 60, so 9 groups are 6 less: 54.", ell="Frame: “9 groups of 6 is 54.”",
         tier2="Use the multiplication chart: read down the 6 column to row 9.", watch="Writing 56 or 45. Response: “10 sixes take away 1 six.”",
         tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
         support=_sup(["Make 9 rows of 6 counters.", "Count 5 rows: 30. Then 4 more rows: 24. 30 + 24 = 54."], ["Draw a 9 by 6 array. Split it after 5 rows."],
                      "“9 sixes. 5 sixes and 4 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we check if 7 is a factor of 42.", steps=["Count in 7s: 7, 14, 21, 28, 35, 42.", "42 is in the 7s.", "Circle Yes."],
         point="A factor divides a number with nothing left over. 6 × 7 = 42, so 7 is a factor of 42.", ell="Frame: “7 is a factor of 42 because 6 × 7 = 42.”",
         tier2="Go down the 7 column of the multiplication chart to 42.", watch="Circling No. Response: “Count in 7s. Do you land on 42?”",
         tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
         support=_sup(["Take 42 counters.", "Make rows of 7.", "6 full rows, none left: 7 is a factor."], ["Draw a 6 by 7 array: 42 with no counters left over."],
                      "“Nothing left over, so 7 is a factor.”", [{"k": "equalgroups", "groups": 6, "each": 7, "total": 42}])),
    _gd0(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "Add the sides: 5 + 5 + 5 + 5.", "Write 20 cm."],
         point="Perimeter is the distance all the way around. A square has 4 sides of 5 cm: 4 × 5 = 20 cm.", ell="Frame: “The perimeter is 20 cm.”",
         tier2="Walk a finger around the square and count each side.", watch="Writing 25 (the area) or 10. Response: “Go all the way around: 4 sides.”",
         tools=[{"k": "grid", "cols": 7, "rows": 7}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}],
         support=_sup(["Make a square with 4 straws of 5 cm.", "Lay the straws end to end on a ruler: 20 cm."], ["Draw the square on cm squared paper.", "Label each side 5 cm. Count around: 20."],
                      "“Perimeter is all the way around.”", [{"k": "grid", "cols": 7, "rows": 7}])),
    _gd0(intro="In this box we subtract 723 − 458.", steps=["Ones: 3 − 8: exchange 1 ten. 13 − 8 = 5.", "Tens: 1 − 5: exchange 1 hundred. 11 − 5 = 6.", "Hundreds: 6 − 4 = 2. Write 265."],
         point="When the top digit is too small, exchange 1 from the next place for 10. 723 keeps its value.", ell="Frame: “I exchange 1 ten for 10 ones.”",
         tier2="Base 10 on a place value chart.", watch="Writing 335 (smaller from bigger). Response: “Top minus bottom. Is 3 big enough?”",
         tools=[{"k": "column", "op": "-", "a": 723, "b": 458}],
         support=_sup(["Build 723 with base 10.", "Swap 1 ten for 10 ones. Take 8 ones.", "Swap 1 hundred for 10 tens. Take 5 tens, then 4 hundreds: 265."],
                      ["Count up on a number line: 458 to 460 to 700 to 723.", "2 + 240 + 23 = 265."],
                      "“Not enough ones, so we exchange.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 723},
                                                            {"k": "numberline", "from": 450, "to": 730, "step": 10, "open": True, "jumps": [[458, 460, "2"], [460, 700, "240"], [700, 723, "23"]]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6}],
        [{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 7, "total": 42}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "array", "rows": 7, "cols": 7, "showTotal": True}, {"k": "areatiles", "cols": 7, "rows": 7}],
        [{"k": "column", "op": "-", "a": 723, "b": 458}, {"k": "base10", "a": 723, "b": 458, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 723}],
    ],
    "prereq": [
        [{"k": "mixedfrac", "whole": 3, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "19/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "4/5"}], "jumps": [["4/5", "3/5", "−1/5"]]}, {"k": "fractionstrips", "dens": [1, 5], "line": "3/5"}],
        [{"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "fractionstrips", "dens": [1, 4, 8]}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 2, "num": 4, "den": 12, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 12, "labels": "ends", "marks": [{"at": "2 4/12"}], "jumps": [["2 4/12", "2 3/12", "−1/12"]]}, {"k": "fractionbar", "den": 12, "shaded": 28, "bars": 3}],
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 1, "to": 3, "den": 3, "marks": ["2 1/3", "1 1/3"]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}],
        [{"k": "mixedfrac", "whole": 1, "num": 6, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "1 6/8"}], "jumps": [["1 6/8", "1 1/8", "−5/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 14, "bars": 2}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 3, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 5, "marks": ["3 4/5", "1 4/5"]}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}],
        [{"k": "mixedfrac", "whole": 2, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 5, "labels": "ends", "marks": [{"at": "2 4/5"}], "jumps": [["2 4/5", "2 3/5", "−1/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 14, "bars": 3}],
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 10, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 10, "labels": "ends", "marks": [{"at": "3 5/10"}], "jumps": [["3 5/10", "3 2/10", "−3/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 35, "bars": 4}],
        [{"k": "fractionbar", "den": 14, "shaded": 33, "bars": 3}, {"k": "numberline", "from": 0, "to": 3, "den": 14, "labels": "ends", "marks": [{"at": "2 5/14"}], "jumps": [["2 5/14", "2 1/14", "−4/14"]]}, {"k": "fractionstrips", "dens": [1, 14]}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 5, "shape": "square"}, {"k": "numberline", "from": 2, "to": 4, "den": 5, "marks": ["3 2/5", "2 2/5"]}, {"k": "fractionbar", "den": 5, "shaded": 17, "bars": 4}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "2 3/4"}], "jumps": [["2 3/4", "2 2/4", "−1/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 6, "shape": "square"}, {"k": "numberline", "from": 2, "to": 5, "den": 6, "marks": ["4 5/6", "2 5/6"]}, {"k": "fractionbar", "den": 6, "shaded": 29, "bars": 5}],
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 10, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 10, "labels": "ends", "marks": [{"at": "3 7/10"}], "jumps": [["3 7/10", "3 3/10", "−2/5"]]}, {"k": "fractionbar", "den": 10, "shaded": 37, "bars": 4}],
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 6, "labels": "ends", "marks": [{"at": "3 5/6"}], "jumps": [["3 5/6", "3 3/6", "−1/3"]]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}],
        [{"k": "mixedfrac", "whole": 5, "num": 6, "den": 8, "shape": "square"}, {"k": "numberline", "from": 5, "to": 6, "den": 8, "marks": ["5 3/4", "5 5/8"]}, {"k": "fractionbar", "den": 8, "shaded": 46, "bars": 6}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 8, "shape": "square"}, {"k": "numberline", "from": 3, "to": 5, "den": 8, "marks": ["4 5/8", "3 5/8", "3 2/8"]}, {"k": "fractionbar", "den": 8, "shaded": 37, "bars": 5}],
        [{"k": "numberline", "from": 7, "to": 8, "den": 8, "marks": ["7 5/8"]}, {"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionstrips", "dens": [1, 8], "line": "7 5/8"}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 3, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 5, "marks": ["3 4/5", "1 4/5"]}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}],
        [{"k": "mixedfrac", "whole": 2, "num": 4, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "2 4/6"}], "jumps": [["2 4/6", "2 3/6", "−1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 16, "bars": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "split": 5, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 20}, {"k": "grid", "cols": 7, "rows": 7}),
        ([{"k": "base10", "a": 723, "b": 458, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 723}], {"k": "numberline", "from": 450, "to": 730, "step": 10, "open": True, "jumps": [[458, 460, "2"], [460, 700, "240"], [700, 723, "23"]]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}], {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}),
        ([{"k": "fractionstrips", "dens": [1, 5], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionlines", "dens": [4, 8], "to": 1}], {"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": ["1/4", "2/8"]}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 12, "shaded": 28, "bars": 3}], {"k": "numberline", "from": 2, "to": 3, "den": 12, "marks": ["2 1/3", "2 3/12"]}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 3, "marks": ["2 1/3", "1 1/3"]}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 14, "bars": 2}], {"k": "numberline", "from": 1, "to": 2, "den": 8, "marks": ["1 3/4", "1 1/8"]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}], {"k": "numberline", "from": 1, "to": 4, "den": 5, "marks": ["3 4/5", "1 4/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 14, "bars": 3}], {"k": "numberline", "from": 2, "to": 3, "den": 5, "marks": ["2 4/5", "2 3/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 2, 10]}, {"k": "fractionbar", "den": 10, "shaded": 35, "bars": 4}], {"k": "numberline", "from": 3, "to": 4, "den": 10, "marks": ["3 1/2", "3 2/10"]}),
        ([{"k": "fractionstrips", "dens": [1, 14]}, {"k": "fractionbar", "den": 14, "shaded": 33, "bars": 3}], {"k": "numberline", "from": 2, "to": 3, "den": 14, "marks": ["2 5/14", "2 1/14"]}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 17, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 5, "marks": ["3 2/5", "2 2/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 11, "bars": 3}], {"k": "numberline", "from": 2, "to": 3, "den": 4, "marks": ["2 3/4", "2 2/4"]}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 29, "bars": 5}], {"k": "numberline", "from": 2, "to": 5, "den": 6, "marks": ["4 5/6", "2 5/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 37, "bars": 4}], {"k": "numberline", "from": 3, "to": 4, "den": 10, "marks": ["3 7/10", "3 3/10"]}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}], {"k": "numberline", "from": 3, "to": 4, "den": 6, "marks": ["3 5/6", "3 3/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 46, "bars": 6}], {"k": "numberline", "from": 5, "to": 6, "den": 8, "marks": ["5 3/4", "5 5/8"]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 37, "bars": 5}], {"k": "fractionbar", "den": 8, "shaded": 37, "bars": 5}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "7 5/8"}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "numberline", "from": 7, "to": 8, "den": 8, "marks": ["7 5/8"]}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 19, "bars": 4}], {"k": "numberline", "from": 1, "to": 4, "den": 5, "marks": ["3 4/5", "1 4/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 16, "bars": 3}], {"k": "numberline", "from": 2, "to": 3, "den": 6, "marks": ["2 2/3", "2 3/6"]}),
    ],
})
# ---- end best tools ----
