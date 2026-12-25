"""G4 · Add two mixed numbers. WRM Y5 Autumn Block 4 (Fractions A) Step 13.
Sources: the step's Guide D teaching guide, teaching slides (2 1/5 + 3 3/5 two ways, break apart method on bars,
1 2/3 + 2 7/9 crossing a whole) and worksheet (Talal and Mo, Rashid's error 2 3/5 + 1 7/10 = 3 13/10, ribbons, totals).
We teach the way to break apart method (wholes, then parts, then put back together); the improper-fraction method is mentioned in
the guide only. Pictures are our own: whole bars and part bars for each mixed number."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        n_gen, tools_fb, tools_fl, tools_mx, tools_imp, stack, MC, markall, vis, M, mixbars, mwork, pmix,
                        n_mix, flist, W)
from defs._cc_b5 import rect_sides

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Add_two_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add two mixed numbers",
    ican="I can add two mixed numbers: the wholes, then the parts.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 13",
    student_intro="In this lesson we will add two mixed numbers.",
    warm4=[
        dict(q='<p class="big">8 × 4 =</p>', a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Complete the factors of 20.<div class="vis">{flist(20, [1, 2, None, 5, None, 20], fs=34)}</div>', a="4, 10",
             slide="Factors of 20: 1, 2, ___, 5, ___, 20", strand="Factors", when="last month"),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("7 cm", "3 cm", W=260, H=130, fs=30)}</div><p class="frame">{BOX} cm</p>',
             a="20 cm", slide="Find the perimeter of a rectangle 7 cm by 3 cm.", strand="Measurement", when="last term"),
        dict(q='<p class="big">547 + 286 =</p>', a="833", slide="547 + 286 = ___", strand="Addition", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E(M(4, 1, 3), "+", "2", "=", ("m", None, None, 3), fs=40)}</div>', a="6 1/3", slide="4 1/3 + 2 = ___"),
        dict(q='<p class="big">2/7 + 3/7 =</p>', a="5/7", slide="2/7 + 3/7 = ___", calc=True),
        dict(q=f'Write 13/9 as a mixed number.<div class="vis">{E((13, 9), "=", ("m", None, None, 9), fs=40)}</div>', a="1 4/9",
             slide="Write 13/9 as a mixed number."),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
               ("improper fraction", "the numerator is greater than the denominator: 13/9")],
        svg=stack(mixbars(M(2, 1, 5), M(3, 3, 5)), col(E("2", "+", "3", "=", "5", fs=30), E((1, 5), "+", (3, 5), "=", (4, 5), fs=30),
                                                       E("=", M(5, 4, 5), fs=30), gap=2)),
        rule="Break apart both mixed numbers. Add the wholes. Add the parts. Put them back together.",
        stem="I add the wholes: ___. I add the parts: ___. The total is ___.",
    ),
    ido=[
        pmix(M(2, 1, 5), M(3, 3, 5), a="2 + 3 = 5; 1/5 + 3/5 = 4/5; 5 4/5"),
        pmix(M(1, 2, 3), M(2, 7, 9), bars=False, a="1 + 2 = 3; 6/9 + 7/9 = 13/9 = 1 4/9; 4 4/9"),
        pmix(M(1, 4, 5), M(2, 3, 10), bars=False, a="1 + 2 = 3; 8/10 + 3/10 = 11/10 = 1 1/10; 4 1/10"),
    ],
    wedo=[
        pmix(M(1, 1, 4), M(2, 2, 4), a="1 + 2 = 3; 1/4 + 2/4 = 3/4; 3 3/4"),
        pmix(M(3, 1, 6), M(1, 1, 3), bars=False, a="3 + 1 = 4; 1/6 + 2/6 = 3/6; 4 3/6"),
        pmix(M(2, 3, 4), M(1, 3, 4), a="2 + 1 = 3; 3/4 + 3/4 = 6/4 = 1 2/4; 4 2/4"),
        dict(prompt="Rashid says 2 3/5 + 1 7/10 = 3 13/10. Is Rashid finished?", svg=E(M(3, 13, 10), "=", ("m", None, None, 10), fs=44),
             work=choices(["Yes", "No"]), a="No. 13/10 = 1 3/10, so 3 13/10 = 4 3/10."),
    ],
    youdo=[
        pmix(M(1, 1, 3), M(2, 1, 3), stars=1, a="1 + 2 = 3; 1/3 + 1/3 = 2/3; 3 2/3"),
        pmix(M(2, 2, 5), M(1, 1, 5), stars=1, a="2 + 1 = 3; 2/5 + 1/5 = 3/5; 3 3/5"),
        pmix(M(3, 1, 8), M(1, 4, 8), stars=1, bars=False, a="3 + 1 = 4; 1/8 + 4/8 = 5/8; 4 5/8"),
        pmix(M(2, 1, 4), M(1, 3, 8), stars=2, bars=False, a="2 + 1 = 3; 2/8 + 3/8 = 5/8; 3 5/8"),
        pmix(M(4, 1, 2), M(2, 3, 10), stars=2, bars=False, a="4 + 2 = 6; 5/10 + 3/10 = 8/10; 6 8/10"),
        pmix(M(1, 3, 4), M(2, 1, 8), stars=2, bars=False, prompt="A red ribbon is 1 3/4 m. A blue ribbon is 2 1/8 m. Find the total length.",
             a="1 + 2 = 3; 6/8 + 1/8 = 7/8; 3 7/8 m"),
        pmix(M(2, 5, 6), M(1, 2, 3), stars=3, bars=False, a="2 + 1 = 3; 5/6 + 4/6 = 9/6 = 1 3/6; 4 3/6"),
        dict(stars=3, prompt="Find the missing mixed number.", svg=E(M(1, 2, 5), "+", ("m", None, None, 5), "=", M(4, 4, 5), fs=46),
             a="3 2/5 (1 + 3 = 4; 2/5 + 2/5 = 4/5)"),
    ],
    exit=[
        pmix(M(2, 2, 5), M(2, 3, 10), bars=False, a="2 + 2 = 4; 4/10 + 3/10 = 7/10; 4 7/10"),
        pmix(M(3, 2, 3), M(2, 7, 12), bars=False, a="3 + 2 = 5; 8/12 + 7/12 = 15/12 = 1 3/12; 6 3/12"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 13 · Add two mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1XyxpeK0wrasmJbEFAgBHsuA-RE-nZT9x/view"
L["guide"] = guide(
    one="Break apart both mixed numbers, add the wholes, add the parts, then put them back together: “I add the wholes, then the parts, then I put them together.”",
    dnm="when the parts add to more than 1, change them to a mixed number and add the new whole (3 13/10 = 4 3/10). Make the denominators the same before adding the parts.",
    model="Fraction bars: full bars for the wholes, part bars for the fractions. The working has 3 lines: wholes, parts, total.",
    avoid="Leaving an improper fraction part (3 13/10). Adding the denominators. Saying you must change to improper fractions first: break apart is often quicker.",
    strands=["multiply facts", "factors", "perimeter", "add 3-digit numbers"],
    checks=["Add a whole: 4 1/3 + 2.", "Add the same denominator: 2/7 + 3/7.", "Improper to mixed: 13/9 = 1 4/9."],
    gate="if adding to a mixed number is not secure, do 4 1/3 + 2 and 2/5 + 3 1/5 with a part-whole model first (instructional assistant pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 1/5"), ("partition", "split a number into parts: 2 1/5 = 2 + 1/5"),
           ("improper fraction", "numerator greater than the denominator: 13/9")],
    words=["“Break apart both mixed numbers.”", "“Add the wholes. Then add the parts.”", "“Are the denominators the same?”",
           "“Are the parts more than 1 whole? Make a new whole.”"],
    routine="Line 1 the wholes, line 2 the parts, line 3 the total; check: are the parts more than 1? Choral, partner, alone.",
    route=["2 1/5 + 3 3/5 on bars: 5 wholes and 4/5.", "1 2/3 + 2 7/9: change thirds to ninths; 13/9 = 1 4/9; total 4 4/9.",
           "1 4/5 + 2 3/10: 11/10 = 1 1/10; total 4 1/10."],
    ido_watch=["<b>Leaving 3 13/9</b>: “13/9 is more than 1. Make a new whole.”", "<b>Adding the denominators</b>: “The denominator names the parts. It stays.”"],
    talk="Partner A adds the wholes, partner B adds the parts; then put them together. Stem: “I add the wholes: ___. I add the parts: ___.”",
    wedo_watch=["<b>Forgetting to change</b> the thirds: “Are the parts the same size?”", "<b>Agreeing with Rashid</b>: “Is 13/10 less than 1?”"],
    stuck="Forced choice: “Are the parts less than 1 or more than 1?” Then ask what to do next.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: the way to break apart method with the same denominator and parts under 1. Leave crossing a whole and the missing number for later.",
    exits=["2 2/5 + 2 3/10 = 4 7/10. Shows: break apart and change fifths to tenths.",
           "3 2/3 + 2 7/12 = 5 15/12 = 6 3/12. Shows: crosses a whole and makes a new whole."],
    show="True or false: “To add two mixed numbers you must change them to improper fractions first.” (False: break apart is often quicker.)",
    stems="“I add the wholes: ___. I add the parts: ___.” · “The parts are more than 1, so ___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "factors", "perimeter", "add 3-digit numbers"],
                             "Give a multiplication chart for boxes 1 and 2 and base 10 for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add two mixed numbers.",
    point="Each mixed number is wholes and a part. Add the wholes (2 + 3 = 5), add the parts (1/5 + 3/5 = 4/5), then put them together: 5 4/5.",
    ell="Pre-teach mixed number, break apart, improper fraction. Point to the full bars (wholes) and the part bars. Frame: “I add the wholes: ___.”",
    student="“2 + 3 = 5. 1/5 + 3/5 = 4/5. The total is 5 4/5.” Choral, partner, alone.",
    tier2="Real fraction strips: line up the full strips (5), then the fifths (4). Count each group.",
    watch="Students who add everything as one (2 1/5 + 3 3/5 = 5 4/10). Response: “The denominator names the parts. It stays 5.”")

finish(L, {
    "prereq": [
        n_mix(M(4, 1, 3), 2, you=False, intro="We add 2 to 4 1/3."),
        n_gen("We add sevenths.", "Same denominator: 2 + 3 = 5, so 5/7.", ["Both are sevenths.", "2 + 3 = 5.", "Write 5/7."],
              "Frame: “2 sevenths + 3 sevenths = ___ sevenths.”", "Shade 2, then 3 parts on a bar of 7.", "Writing 5/14. Response: “Sevenths + sevenths = sevenths.”",
              [tools_fb(7, 5)], you=False),
        n_gen("We write 13/9 as a mixed number.", "9 ninths make 1 whole. 13 − 9 = 4, so 13/9 = 1 4/9.",
              ["Take 9 ninths: 1 whole.", "13 − 9 = 4 ninths left.", "Write 1 4/9."], "Frame: “13/9 = ___ whole and ___ ninths.”",
              "Mixed numbers tool: 13 ninths, ring 9.", "Writing 4/9. Response: “Where is the whole?”", [tools_imp(13, 9)], you=False,
              stuck="Gate: if this is not secure, practice improper to mixed with strips first."),
    ],
    "ido": [
        n_mix(M(2, 1, 5), M(3, 3, 5), you=False, say="“2 wholes and 3 wholes: 5 wholes. 1 fifth and 3 fifths: 4 fifths.”", student="“The total is 5 4/5.”"),
        n_mix(M(1, 2, 3), M(2, 7, 9), you=False, say="“9 is a multiple of 3. × 3 top and bottom.”", student="“13/9 = 1 4/9. The total is 4 4/9.”"),
        n_mix(M(1, 4, 5), M(2, 3, 10), you=False, say="“The parts are 11/10. That is more than 1.”", student="“11/10 = 1 1/10. The total is 4 1/10.”"),
    ],
    "wedo": [
        n_mix(M(1, 1, 4), M(2, 2, 4), you=False),
        n_mix(M(3, 1, 6), M(1, 1, 3), you=False),
        n_mix(M(2, 3, 4), M(1, 3, 4), you=False),
        n_gen("We check Rashid's answer.", "13/10 is more than 1: 13/10 = 1 3/10. 3 + 1 3/10 = 4 3/10. Rashid is not finished.",
              ["Look at 13/10: is it more than 1?", "13/10 = 1 3/10.", "3 + 1 = 4: write 4 3/10.", "Circle No."], "Frame: “Rashid is not finished because ___.”",
              "Mixed numbers tool: 13 tenths, ring 10.", "Saying Yes because the sum is right. Response: “Is 13/10 less than 1 whole?”",
              [tools_imp(13, 10), tools_mx(4, 3, 10)], you=False),
    ],
    "youdo": [
        n_mix(M(1, 1, 3), M(2, 1, 3)),
        n_mix(M(2, 2, 5), M(1, 1, 5)),
        n_mix(M(3, 1, 8), M(1, 4, 8)),
        n_mix(M(2, 1, 4), M(1, 3, 8), tell="“Change the quarter to eighths first.”"),
        n_mix(M(4, 1, 2), M(2, 3, 10), tell="“Wholes first. Then change 1/2 to tenths.”"),
        n_mix(M(1, 3, 4), M(2, 1, 8), intro="We find the total length of the ribbons.", tell="“Add the two lengths. Write m.”",
              ell="Frame: “The total length is ___ m.” Point to “total”: add."),
        n_mix(M(2, 5, 6), M(1, 2, 3), tell="“Check: are the parts more than 1?”", reveals="Crosses a whole with different denominators."),
        n_gen("We find the missing mixed number.", "Wholes: 1 + ___ = 4, so 3. Parts: 2/5 + ___ = 4/5, so 2/5. The missing number is 3 2/5.",
              ["Wholes: 1 + ___ = 4.", "Write 3.", "Parts: 2/5 + ___/5 = 4/5.", "Write 2."], "Frame: “1 + ___ = 4. 2 + ___ = 4.”",
              "Bars: 1 2/5 shaded; count on to 4 4/5.", "Writing 5 6/5 (adding). Response: “What do we add to get 4 4/5?”",
              [tools_mx(4, 4, 5)], tell="“Work on the wholes, then the parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_mix(M(2, 2, 5), M(2, 3, 10), you=False, reveals="Breaks apart and changes fifths to tenths."),
        n_mix(M(3, 2, 3), M(2, 7, 12), you=False, reveals="Crosses a whole and makes a new whole."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0
from defs._yb17 import madd, mtxt

_NM = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths", 10: "tenths", 12: "twelfths"}


def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def _pl(n, w):
    return f"{n} {w}" + ("" if n == 1 else "s")


def _sm(a, b, say=None):
    """support card for a mixed number a + b (whole, fraction or mixed), with its own numbers."""
    r = madd(a, b)
    _, w1, n1, d1 = a
    A = mtxt(w1, n1, d1)
    con = [f"Build {A} with fraction strips: {_pl(w1, 'whole strip')} and {n1}/{d1}."]
    vis_ = [f"Draw {_pl(w1, 'full bar')} and 1 bar with {n1} of {d1} parts shaded."]
    if r["kind"] == "whole":
        con += [f"Add {_pl(b, 'more whole strip')}: {_pl(r['W'], 'whole strip')}.", f"The {n1}/{d1} does not change. Read {mtxt(r['W'], n1, d1)}."]
        vis_ += [f"Draw {_pl(b, 'more full bar')}.", f"Count the full bars: {r['W']}. Write {mtxt(r['W'], n1, d1)}."]
        sy = say or f"“{b} is wholes. Wholes go with wholes. The fraction stays {n1}/{d1}.”"
        tl = [tools_mx(w1, n1, d1)] + ([tools_mx(r["W"], n1, d1)] if r["W"] <= 6 else [])
        return _sup(con, vis_, sy, tl)
    D = r["D"]
    if b[0] == "m":
        _, w2, n2, d2 = b
        con[0] = f"Build {A} and {mtxt(w2, n2, d2)} with fraction strips."
        con.append(f"Put the whole strips together: {w1} + {w2} = {r['W0']}.")
        vis_[0] = f"Draw {A} and {mtxt(w2, n2, d2)} as full bars and part bars."
        vis_.append(f"Count the full bars: {r['W0']}.")
    else:
        n2, d2 = b
        con.append(f"Keep the {_pl(w1, 'whole strip')}.")
    if d1 != D: con.append(f"Lay {_NM[D]} under the {_NM[d1]}: {n1}/{d1} = {r['x']}/{D}.")
    if d2 != D: con.append(f"Lay {_NM[D]} under the {_NM[d2]}: {n2}/{d2} = {r['y']}/{D}.")
    con.append(f"Put the parts together: {r['x']} + {r['y']} = {r['s']} {_NM[D]}.")
    vis_.append(f"Cut the part bars into {_NM[D]}. Shade {r['x']}, then {r['y']} more: {r['s']}/{D}.")
    if r["cross"]:
        con.append(f"{D} {_NM[D]} fill 1 whole strip: swap them. Total {mtxt(r['W'], r['n'], D)}.")
        vis_.append(f"{D} parts make 1 more full bar. Total {mtxt(r['W'], r['n'], D)}.")
    else:
        con.append(f"Read the total: {mtxt(r['W0'], r['s'], D)}.")
    sy = say or (f"“Wholes with wholes, parts with parts. Same size parts first: {_NM[D]}.”")
    tl = [tools_mx(r["W"], r["n"], D) if r["W"] <= 6 else tools_mx(w1, n1, d1), tools_fb(D, r["s"], bars=2 if r["cross"] else None)]
    return _sup(con, vis_, sy, tl)


def _add_sup(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s)

_add_sup(L, {
    "prereq": [
        _sm(M(4, 1, 3), 2),
        _sup(["Take 2 seventh strips and 3 seventh strips.", "Put them together: 5 sevenths."],
             ["Draw a bar of 7. Shade 2, then 3 more.", "Count: 5/7."],
             "“Sevenths + sevenths = sevenths. The parts stay the same size.”", [tools_fb(7, 5)]),
        _sup(["Take 13 ninth strips.", "Lay 9 of them on a whole strip: they fill it. 1 whole.", "4 ninths are left: 1 4/9."],
             ["Draw 2 bars of 9. Shade 9 in the first, 4 in the second.", "1 full bar and 4/9."],
             "“9 ninths make 1 whole.”", [tools_imp(13, 9), tools_fb(9, 13, bars=2)]),
    ],
    "ido": [_sm(M(2, 1, 5), M(3, 3, 5)), _sm(M(1, 2, 3), M(2, 7, 9)), _sm(M(1, 4, 5), M(2, 3, 10))],
    "wedo": [_sm(M(1, 1, 4), M(2, 2, 4)), _sm(M(3, 1, 6), M(1, 1, 3)), _sm(M(2, 3, 4), M(1, 3, 4)),
             _sup(["Take 3 whole strips and 13 tenth strips.", "Lay 10 tenths on a whole strip: 1 more whole.", "Now 4 whole strips and 3 tenths: 4 3/10."],
                  ["Draw 3 full bars, then 2 bars of 10 with 13 tenths shaded.", "The first bar of 10 is full: 1 more whole.", "Total 4 3/10."],
                  "“13/10 is more than 1 whole, so Rashid must make a new whole.”", [tools_imp(13, 10), tools_mx(4, 3, 10)])],
    "youdo": [_sm(M(1, 1, 3), M(2, 1, 3)), _sm(M(2, 2, 5), M(1, 1, 5)), _sm(M(3, 1, 8), M(1, 4, 8)), _sm(M(2, 1, 4), M(1, 3, 8)),
              _sm(M(4, 1, 2), M(2, 3, 10)), _sm(M(1, 3, 4), M(2, 1, 8), "“Total length means add. 3/4 m is 6/8 m.”"), _sm(M(2, 5, 6), M(1, 2, 3)),
              _sup(["Build 1 2/5 with strips.", "Add whole strips until there are 4: 3 added.", "Add fifths until there are 4 fifths: 2 added. Missing: 3 2/5."],
                   ["Draw 1 full bar and 2/5.", "Draw on to 4 full bars and 4/5 in a new color.", "Count the new color: 3 wholes and 2/5."],
                   "“Wholes first: 1 + 3 = 4. Then parts: 2 + 2 = 4.”", [tools_mx(4, 4, 5), tools_mx(1, 2, 5)])],
    "exit": [_sm(M(2, 2, 5), M(2, 3, 10)), _sm(M(3, 2, 3), M(2, 7, 12))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 4.", steps=["Double 4: 8. Double again: 16.", "Double again: 32.", "Write 32."],
         point="8 × 4 is 8 groups of 4. 8 is 2 × 2 × 2, so we can double 4 three times: 8, 16, 32.", ell="Frame: “8 groups of 4 is 32.”",
         tier2="Read the chart down the 4 column to row 8.", watch="Writing 24 or 36. Response: “Count 8 groups of 4.”",
         tools=[MC(4, 8)],
         support=_sup(["Make 8 rows of 4 counters.", "Count in 4s: 4, 8, 12, ... 32."], ["Draw an 8 by 4 array. Split it in half: 16 + 16."],
                      "“8 fours is double 4 fours.”", [{"k": "array", "rows": 8, "cols": 4, "split": 2, "showTotal": True}])),
    _gd0(intro="In this box we find the factors of 20.", steps=["Find pairs that multiply to 20: 1 × 20, 2 × 10, 4 × 5.", "The missing factors are 4 and 10.", "Write 4 and 10."],
         point="Factors come in pairs that multiply to make the number. 20 = 4 × 5 and 20 = 2 × 10.", ell="Frame: “4 × 5 = 20, so 4 is a factor of 20.”",
         tier2="Make 20 counters into rectangles.", watch="Writing 3 or 15. Response: “Does 3 go into 20 with none left?”",
         tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, MC(5, 4)],
         support=_sup(["Take 20 counters.", "Make rectangles: 1 by 20, 2 by 10, 4 by 5.", "The side lengths are the factors."],
                      ["Draw the 3 rectangles on squared paper.", "List the sides: 1, 2, 4, 5, 10, 20."],
                      "“Each rectangle gives a factor pair.”", [{"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}])),
    _gd0(intro="In this box we find the perimeter of a 7 cm by 3 cm rectangle.", steps=["Write all 4 sides: 7, 3, 7, 3.", "Add: 7 + 7 = 14, 3 + 3 = 6.", "14 + 6 = 20 cm."],
         point="Perimeter is the distance all the way around. A rectangle has 2 long sides and 2 short sides.", ell="Frame: “The perimeter is 20 cm.”",
         tier2="Trace around the rectangle and say each side.", watch="Writing 10 (2 sides) or 21 (area). Response: “How many sides?”",
         tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 7, 3], "unit": "cm", "answer": 20}],
         support=_sup(["Make the rectangle with 4 sticks: 7 cm, 3 cm, 7 cm, 3 cm.", "Lay the sticks in a line. Measure: 20 cm."],
                      ["Label all 4 sides.", "Bar model: 7, 3, 7, 3. Total 20."],
                      "“Perimeter: all the way around, 4 sides.”", [{"k": "ruler", "unit": "cm", "length": 25, "start": 0, "end": 20}])),
    _gd0(intro="In this box we add 547 + 286.", steps=["Ones: 7 + 6 = 13. Write 3, exchange 1 ten.", "Tens: 4 + 8 + 1 = 13. Write 3, exchange 1 hundred.", "Hundreds: 5 + 2 + 1 = 8. Write 833."],
         point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange when a place has 10 or more.", ell="Frame: “547 + 286 = 833.”",
         tier2="Base 10 on a place value chart.", watch="Writing 7,133. Response: “Only 1 digit in each place. Exchange.”",
         tools=[{"k": "column", "op": "+", "a": 547, "b": 286}],
         support=_sup(["Build 547 and 286 with base 10.", "13 ones: swap 10 for 1 ten.", "13 tens: swap 10 for 1 hundred. Count: 833."],
                      ["Number line: 547, jump 200 to 747, jump 80 to 827, jump 6 to 833."],
                      "“10 ones make 1 ten. 10 tens make 1 hundred.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 547},
                                                                     {"k": "numberline", "from": 500, "to": 850, "step": 50, "open": True, "jumps": [[547, 747, "+200"], [747, 827, "+80"], [827, 833, "+6"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 4, "row": 8}, {"k": "array", "rows": 8, "cols": 4, "split": 2, "showTotal": True}, {"k": "countingstick", "step": 4}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 10, "split": "place"}, {"k": "multchart", "col": 5, "row": 4}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 7, 3], "unit": "cm", "answer": 20}, {"k": "barbuilder", "story": "Find the perimeter.  cm", "target": {"mode": "partwhole", "whole": "?", "parts": [7, 3, 7, 3], "unit": "cm", "answer": 20}}, {"k": "numberline", "from": 0, "to": 25, "step": 1, "labels": "all", "marks": [20]}],
        [{"k": "column", "op": "+", "a": 547, "b": 286}, {"k": "base10", "a": 547, "b": 286, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 547}],
    ],
    "prereq": [
        [{"k": "mixedfrac", "whole": 6, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 0, "to": 7, "den": 3, "labels": "ends", "marks": [{"at": "19/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 19}],
        [{"k": "fractionbar", "den": 7, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "2/7"}], "jumps": [["2/7", "5/7", "+3/7"]]}, {"k": "fractionstrips", "dens": [1, 7], "line": "5/7"}],
        [{"k": "mixedfrac", "num": 13, "den": 9, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 9, "labels": "ends", "marks": [{"at": "13/9"}]}, {"k": "fractionbar", "den": 9, "shaded": 13, "bars": 2}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 5, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 2, "to": 6, "den": 5, "labels": "ends", "marks": [{"at": "2 1/5"}], "jumps": [["2 1/5", "5 4/5", "+3 3/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 4}],
        [{"k": "mixedfrac", "whole": 4, "num": 4, "den": 9, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 9, "labels": "ends", "marks": [{"at": "1 6/9"}], "jumps": [["1 6/9", "4 4/9", "+2 7/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 13}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 10, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 10, "labels": "ends", "marks": [{"at": "1 8/10"}], "jumps": [["1 8/10", "4 1/10", "+2 3/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 11}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 3, "num": 3, "den": 4, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "1 1/4"}], "jumps": [["1 1/4", "3 3/4", "+2 2/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 4, "num": 3, "den": 6, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "3 1/6"}], "jumps": [["3 1/6", "4 3/6", "+1 1/3"]]}, {"k": "fractionbar", "den": 6, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 4, "num": 2, "den": 4, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 4, "labels": "ends", "marks": [{"at": "2 3/4"}], "jumps": [["2 3/4", "4 2/4", "+1 3/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 6}],
        [{"k": "mixedfrac", "num": 13, "den": 10, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 10, "labels": "ends", "marks": [{"at": "2 6/10"}], "jumps": [["2 6/10", "4 3/10", "+1 7/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 13, "bars": 2}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 3, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 3, "labels": "ends", "marks": [{"at": "1 1/3"}], "jumps": [["1 1/3", "3 2/3", "+2 1/3"]]}, {"k": "fractionbar", "den": 3, "shaded": 2}],
        [{"k": "mixedfrac", "whole": 3, "num": 3, "den": 5, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "2 2/5"}], "jumps": [["2 2/5", "3 3/5", "+1 1/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 8, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 8, "labels": "ends", "marks": [{"at": "3 1/8"}], "jumps": [["3 1/8", "4 5/8", "+1 4/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 8, "shape": "square"}, {"k": "numberline", "from": 1, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "2 2/8"}], "jumps": [["2 2/8", "3 5/8", "+1 3/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 6, "num": 8, "den": 10, "shape": "square"}, {"k": "numberline", "from": 2, "to": 7, "den": 10, "labels": "ends", "marks": [{"at": "4 5/10"}], "jumps": [["4 5/10", "6 8/10", "+2 3/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 8}],
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "31/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 7}],
        [{"k": "mixedfrac", "whole": 4, "num": 3, "den": 6, "shape": "square"}, {"k": "numberline", "from": 1, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "2 5/6"}], "jumps": [["2 5/6", "4 3/6", "+1 2/3"]]}, {"k": "fractionbar", "den": 6, "shaded": 9}],
        [{"k": "mixedfrac", "whole": 4, "num": 4, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 5, "den": 5, "labels": "ends", "marks": [{"at": "24/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 24, "bars": 5}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 4, "num": 7, "den": 10, "shape": "square"}, {"k": "numberline", "from": 2, "to": 5, "den": 10, "labels": "ends", "marks": [{"at": "2 4/10"}], "jumps": [["2 4/10", "4 7/10", "+2 3/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 7}],
        [{"k": "mixedfrac", "whole": 6, "num": 3, "den": 12, "shape": "square"}, {"k": "numberline", "from": 2, "to": 7, "den": 12, "labels": "ends", "marks": [{"at": "3 8/12"}], "jumps": [["3 8/12", "6 3/12", "+2 7/12"]]}, {"k": "fractionbar", "den": 12, "shaded": 15}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 4, "split": 2, "showTotal": True}, {"k": "array", "rows": 8, "cols": 4, "split": 2, "showTotal": True}),
        ({"k": "array", "rows": 2, "cols": 10, "showTotal": True}, {"k": "grid", "cols": 5, "rows": 4}),
        ({"k": "ruler", "unit": "cm", "length": 25, "start": 0, "end": 20}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 3, 7, 3], "unit": "cm", "answer": 20}),
        ([{"k": "base10", "a": 547, "b": 286, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 547}], {"k": "numberline", "from": 500, "to": 850, "step": 50, "open": True, "jumps": [[547, 747, "+200"], [747, 827, "+80"], [827, 833, "+6"]]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 19}], {"k": "fractionbar", "den": 3, "shaded": 19}),
        ([{"k": "fractionstrips", "dens": [1, 7], "line": "5/7"}, {"k": "fractionbar", "den": 7, "shaded": 5}], {"k": "fractionbar", "den": 7, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 9}}, {"k": "fractionbar", "den": 9, "shaded": 13, "bars": 2}], {"k": "fractionbar", "den": 9, "shaded": 13, "bars": 2}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 13}], {"k": "fractionbar", "den": 9, "shaded": 13, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 11}], {"k": "fractionbar", "den": 10, "shaded": 11, "bars": 2}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 3}], {"k": "fractionbar", "den": 6, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 6}], {"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 13, "bars": 2}], {"k": "fractionbar", "den": 10, "shaded": 13, "bars": 2}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 2}], {"k": "fractionbar", "den": 3, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 2, 10]}, {"k": "fractionbar", "den": 10, "shaded": 8}], {"k": "fractionbar", "den": 10, "shaded": 8}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 7}], {"k": "fractionbar", "den": 8, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 9}], {"k": "fractionbar", "den": 6, "shaded": 9, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 24, "bars": 5}], {"k": "fractionbar", "den": 5, "shaded": 24, "bars": 5}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "fractionbar", "den": 10, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 12, "shaded": 15}], {"k": "fractionbar", "den": 12, "shaded": 15, "bars": 2}),
    ],
})
# ---- end best tools ----
