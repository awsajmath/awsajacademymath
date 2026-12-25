"""G4 · Add to a mixed number. WRM Y5 Autumn Block 4 (Fractions A) Step 12.
Sources: the step's Guide D teaching guide, teaching slides (break apart 1 1/3 = 1 + 1/3; 2 3/5 + 5; 4 1/7 + 4/7;
2 1/3 + 5/9; 5 3/10 + 1/5; 1 1/3 + 5/6 crossing a whole) and worksheet (part-whole, bars, Ahmed's error, missing numbers).
Adding two mixed numbers is the next step. Pictures are our own: whole bars and a part bar for each mixed number."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        scale, n_gen, tools_fb, tools_fl, tools_mx, stack, MC, markall, vis, M, mixbars, mwork, pmix,
                        ans_mix, n_mix, rect_grid, seq, W, part_mixed)

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Add_to_a_mixed_number", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add to a mixed number",
    ican="I can add a whole number or a fraction to a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 12",
    student_intro="In this lesson we will add a whole number or a fraction to a mixed number.",
    warm4=[
        dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the next term.<div class="vis">{seq([5, 9, 13, 17, None], "+ 4", fs=34, bw=86, gap=40)}</div>', a="21",
             slide="5, 9, 13, 17, ___ (add 4)", strand="Patterns", when="last month"),
        dict(q=f'Find the area. Count the squares.<div class="vis">{rect_grid(6, 4, cell=30)}</div><p class="frame">{BOX} square units</p>',
             a="24 square units", slide="Find the area of a 6 by 4 rectangle.", strand="Measurement", when="last term"),
        dict(q='<p class="big">605 − 238 =</p>', a="367", slide="605 − 238 = ___", strand="Subtract", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E(M(2, 1, 3), "=", "box", "+", (1, 3), fs=40)}</div>', a="2", slide="2 1/3 = ___ + 1/3"),
        dict(q='<p class="big">1/5 + 3/5 =</p>', a="4/5", slide="1/5 + 3/5 = ___", calc=True),
        dict(q=f'Complete.<div class="vis">{scale(1, 5, 2, n2=None)}</div>', a="2/10", slide="1/5 = ___/10"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 3/5"), ("whole", "1 full shape, bar or amount"),
               ("denominator", "the bottom number: the equal parts in 1 whole")],
        svg=stack(mixbars(M(2, 3, 5), unit=150), E(M(2, 3, 5), "=", "2", "+", (3, 5), fs=34)),
        rule="Break apart the mixed number: the whole and the fraction. Add the wholes. Add the fractions.",
        stem="I add the wholes: ___. I add the fractions: ___. The total is ___.",
    ),
    ido=[
        pmix(M(2, 3, 5), 5, a="2 + 5 = 7; 7 3/5"),
        pmix(M(4, 1, 7), (4, 7), a="4 1/7 + 4/7 = 4 5/7"),
        pmix(M(2, 1, 3), (5, 9), bars=scale(1, 3, 3, n2=None), a="1/3 = 3/9; 2 3/9 + 5/9 = 2 8/9"),
    ],
    wedo=[
        pmix(M(3, 2, 5), 4, a="3 + 4 = 7; 7 2/5"),
        pmix(M(1, 3, 8), (4, 8), a="1 3/8 + 4/8 = 1 7/8"),
        pmix(M(5, 3, 10), (1, 5), bars=scale(1, 5, 2, n2=None), a="1/5 = 2/10; 5 3/10 + 2/10 = 5 5/10"),
        dict(prompt="Ahmed says 4 2/9 + 5/9 = 7/9. Is Ahmed right?", svg=mixbars(M(4, 2, 9), (5, 9)), work=choices(["Yes", "No"]),
             a="No. 4 2/9 + 5/9 = 4 7/9. Ahmed dropped the 4 wholes."),
    ],
    youdo=[
        pmix(M(1, 1, 4), 2, stars=1, a="1 + 2 = 3; 3 1/4"),
        pmix(M(2, 2, 6), (3, 6), stars=1, a="2 2/6 + 3/6 = 2 5/6"),
        pmix(M(3, 1, 5), (2, 5), stars=1, a="3 1/5 + 2/5 = 3 3/5"),
        pmix(M(1, 1, 4), (3, 8), stars=2, bars=False, a="1/4 = 2/8; 1 2/8 + 3/8 = 1 5/8"),
        pmix(M(6, 1, 3), (1, 6), stars=2, bars=False, a="6 2/6 + 1/6 = 6 3/6"),
        pmix(M(2, 1, 2), (1, 4), stars=2, bars=False, prompt="Sara runs 2 1/2 km. Then Sara runs 1/4 km more. Find how far Sara runs.",
             a="1/2 = 2/4; 2 2/4 + 1/4 = 2 3/4 km"),
        pmix(M(1, 2, 3), (5, 6), stars=3, bars=False, a="1 4/6 + 5/6 = 1 9/6 = 2 3/6"),
        dict(stars=3, prompt="Find the missing fraction.", svg=E(M(3, 1, 4), "+", (None, 8), "=", M(3, 7, 8), fs=46),
             a="5/8 (3 1/4 = 3 2/8; 3 2/8 + 5/8 = 3 7/8)"),
    ],
    exit=[
        pmix(M(3, 4, 7), (2, 7), bars=False, a="3 4/7 + 2/7 = 3 6/7"),
        pmix(M(2, 1, 3), (4, 9), bars=False, a="1/3 = 3/9; 2 3/9 + 4/9 = 2 7/9"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 12 · Add to a mixed number"
L["guide_url"] = "https://drive.google.com/file/d/1ckNYCS4AP20SiQLmzv6LYwvR56Y6BdHz/view"
L["guide"] = guide(
    one="Break apart the mixed number into its whole and its fraction, add the wholes, then add the fractions: “I add the whole numbers first, then add the fraction back on.”",
    dnm="keep the parts apart: wholes with wholes, fractions with fractions. Keep the whole number (4 2/9 + 5/9 = 4 7/9, not 7/9). Make the denominators the same before adding fractions.",
    model="Fraction bars: one full bar for each whole, then a part bar for the fraction. Adding a whole adds full bars; adding a fraction adds parts.",
    avoid="Adding two mixed numbers (next lesson). Adding the denominators. Adding a whole number to the numerator.",
    strands=["multiply facts", "number patterns", "area by counting squares", "subtract 3-digit numbers"],
    checks=["Break apart: 2 1/3 = 2 + 1/3.", "Add the same denominator: 1/5 + 3/5.", "Equivalent fractions: 1/5 = 2/10."],
    gate="if adding fractions with the same denominator is not secure, add 2 + 1/4, then 2 1/4 + 2/4 on bars first (instructional assistant pre-teach).",
    vocab=[("mixed number", "a whole number and a fraction: 2 3/5"), ("whole", "1 full shape, bar or amount"),
           ("denominator", "the bottom number: the equal parts in 1 whole")],
    words=["“Break apart the mixed number. What is the whole? What is the fraction?”", "“Add the whole numbers first. Then add the fraction.”",
           "“Are the denominators the same?”", "“Is the fraction part greater than 1?”"],
    routine="Break apart, add the wholes, add the fractions, recombine. Choral, partner, alone.",
    route=["2 3/5 + 5: add the wholes, keep 3/5.", "4 1/7 + 4/7: keep 4, add the sevenths.", "2 1/3 + 5/9: change 1/3 to 3/9, then add."],
    ido_watch=["<b>Adding 5 to the numerator</b> (2 8/5): “5 is wholes. Add it to the 2.”",
               "<b>Dropping the whole</b>: “Where did the 4 go?”"],
    talk="Partner A adds the wholes, partner B adds the fractions; then swap. Stem: “I add the wholes: ___. I add the fractions: ___.”",
    wedo_watch=["<b>Adding the denominators</b>: “The denominator names the parts. It stays the same.”",
                "<b>Agreeing with Ahmed</b> (7/9): point to the 4 full bars."],
    stuck="Forced choice: “Is 4 a whole or a part?” Then ask where it goes.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: add a whole, add a fraction with the same denominator. Leave crossing a whole and the missing fraction for later.",
    exits=["3 4/7 + 2/7 = 3 6/7. Shows: keeps the whole, adds the fraction.", "2 1/3 + 4/9 = 2 3/9 + 4/9 = 2 7/9. Shows: changes the third to ninths."],
    show="Show 3 3/8 + 2 = 3 5/8. “What went wrong?” (2 is wholes: 5 3/8.)",
    stems="“The whole is ___. The fraction is ___.” · “I add the wholes: ___. I add the fractions: ___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, colored pencils, multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "number patterns", "area by counting squares", "subtract 3-digit numbers"],
                             "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add a whole number or a fraction to a mixed number.",
    point="A mixed number is wholes and a part: 2 3/5 = 2 + 3/5. We can add the wholes and the parts on their own, then put them back together.",
    ell="Pre-teach mixed number, whole, denominator. Point to the 2 full bars: “2 wholes”; to the part bar: “3/5”. Frame: “The whole is ___. The fraction is ___.”",
    student="“2 3/5 is 2 and 3/5.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 2 full strips and 3 fifths. Say “2 wholes and 3 fifths.”",
    watch="Students who read 2 3/5 as 23/5. Response: “The big number is wholes. Count the full bars.”")

finish(L, {
    "prereq": [
        n_gen("We break apart 2 1/3.", "2 1/3 is 2 wholes and 1/3: 2 1/3 = 2 + 1/3.", ["Find the whole number: 2.", "Find the fraction: 1/3.", "Write 2."],
              "Frame: “The whole is ___. The fraction is ___.”", "Bars: 2 full bars and 1 third.", "Writing 21. Response: “The big number is the wholes.”",
              [tools_mx(2, 1, 3)], you=False, stuck="Gate: if this is not secure, build mixed numbers with strips first."),
        n_gen("We add fifths.", "Same denominator: 1 + 3 = 4, so 4/5.", ["Both are fifths.", "1 + 3 = 4.", "Write 4/5."],
              "Frame: “1 fifth + 3 fifths = ___ fifths.”", "Shade 1, then 3 parts on a bar of 5.", "Writing 4/10. Response: “Fifths + fifths = fifths.”",
              [tools_fb(5, 4)], you=False),
        n_gen("We write 1/5 with denominator 10.", "5 × 2 = 10, so × 2 top and bottom: 1/5 = 2/10.", ["5 × 2 = 10.", "1 × 2 = 2.", "Write 2/10."],
              "Frame: “1/5 = ___/10.”", "Fraction lines in fifths and tenths: find the same point.", "Writing 1/10. Response: “Same number top and bottom.”",
              [tools_fl([5, 10])], you=False),
    ],
    "ido": [
        n_mix(M(2, 3, 5), 5, you=False, say="“5 is 5 wholes. Add it to the 2 wholes.”", student="“2 + 5 = 7. 7 3/5.”"),
        n_mix(M(4, 1, 7), (4, 7), you=False, say="“The 4 wholes stay. Add the sevenths.”", student="“1/7 + 4/7 = 5/7. 4 5/7.”"),
        n_mix(M(2, 1, 3), (5, 9), you=False, say="“9 is a multiple of 3. × 3 top and bottom.”", student="“1/3 = 3/9. 2 3/9 + 5/9 = 2 8/9.”"),
    ],
    "wedo": [
        n_mix(M(3, 2, 5), 4, you=False),
        n_mix(M(1, 3, 8), (4, 8), you=False),
        n_mix(M(5, 3, 10), (1, 5), you=False, tier2="Use the arrows: 5 × 2 = 10, so 1 × 2 = 2."),
        n_gen("We check what Ahmed says.", "Ahmed added the fractions but dropped the 4 wholes. 4 2/9 + 5/9 = 4 7/9.",
              ["Look at the bars: 4 full bars.", "2/9 + 5/9 = 7/9.", "Keep the 4: 4 7/9.", "Circle No."], "Frame: “Ahmed forgot the ___.”",
              "Count the full bars on the picture: 4.", "Agreeing because 2 + 5 = 7. Response: “Where are the 4 full bars in Ahmed's answer?”",
              [tools_mx(4, 7, 9)], you=False),
    ],
    "youdo": [
        n_mix(M(1, 1, 4), 2),
        n_mix(M(2, 2, 6), (3, 6)),
        n_mix(M(3, 1, 5), (2, 5)),
        n_mix(M(1, 1, 4), (3, 8), tell="“Change the quarters to eighths first.”"),
        n_mix(M(6, 1, 3), (1, 6), tell="“Keep the 6. Change 1/3 to sixths.”"),
        n_mix(M(2, 1, 2), (1, 4), intro="We find how far Sara runs.", tell="“Add the two distances. Write km.”",
              ell="Frame: “Sara runs ___ km.” Point to “more”: we add."),
        n_mix(M(1, 2, 3), (5, 6), tell="“Check: is the fraction part greater than 1?”", reveals="Crosses a whole and makes a new whole."),
        n_gen("We find the missing fraction.", "3 1/4 = 3 2/8. 3 2/8 + ___/8 = 3 7/8. 2 + 5 = 7, so the missing fraction is 5/8.",
              ["Change 1/4 to 2/8.", "The wholes are the same: 3.", "2 + ___ = 7.", "Write 5."], "Frame: “2 + ___ = 7.”",
              "Bars of 8: shade 2, then count on to 7.", "Writing 6/8 (7 − 1). Response: “Change 1/4 to eighths first.”",
              [tools_mx(3, 7, 8), tools_fl([4, 8])], tell="“The wholes match. Look at the parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_mix(M(3, 4, 7), (2, 7), you=False, reveals="Keeps the whole and adds the fraction."),
        n_mix(M(2, 1, 3), (4, 9), you=False, reveals="Changes thirds to ninths, then adds."),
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
        _sup(["Lay 2 whole strips and 1 third strip.", "Point to the whole strips: 2.", "Point to the part: 1/3."],
             ["Draw 2 full bars and 1 bar with 1 of 3 parts shaded.", "Write 2 under the full bars, 1/3 under the part."],
             "“2 1/3 is 2 wholes and 1 third.”", [tools_mx(2, 1, 3)]),
        _sup(["Take 1 fifth strip and 3 fifth strips.", "Put them together: 4 fifths."],
             ["Draw a bar of 5. Shade 1, then 3 more.", "Count: 4/5."],
             "“Fifths + fifths = fifths. The parts stay the same size.”", [tools_fb(5, 4)]),
        _sup(["Lay tenth strips under a fifth strip.", "2 tenths cover 1 fifth."],
             ["Draw a bar in fifths and a bar in tenths, the same length.", "Shade 1 fifth. Shade the tenths under it: 2."],
             "“Each fifth is 2 tenths, so 1/5 = 2/10.”", [tools_fl([5, 10], marks=["1/5"]), tools_fb(10, 2)]),
    ],
    "ido": [_sm(M(2, 3, 5), 5), _sm(M(4, 1, 7), (4, 7)), _sm(M(2, 1, 3), (5, 9))],
    "wedo": [_sm(M(3, 2, 5), 4), _sm(M(1, 3, 8), (4, 8)), _sm(M(5, 3, 10), (1, 5)),
             _sup(["Build 4 2/9: 4 whole strips and 2 ninths.", "Add 5 ninths: 7 ninths.", "The 4 whole strips are still there: 4 7/9."],
                  ["Count the full bars in the picture: 4.", "Count the shaded ninths: 2 + 5 = 7.", "Ahmed's 7/9 has no full bars."],
                  "“Adding a fraction cannot make the wholes go away.”", [tools_mx(4, 7, 9), tools_fb(9, 7)])],
    "youdo": [_sm(M(1, 1, 4), 2), _sm(M(2, 2, 6), (3, 6)), _sm(M(3, 1, 5), (2, 5)), _sm(M(1, 1, 4), (3, 8)), _sm(M(6, 1, 3), (1, 6)),
              _sm(M(2, 1, 2), (1, 4), "“Sara runs more, so we add. 1/2 km is 2/4 km.”"), _sm(M(1, 2, 3), (5, 6)),
              _sup(["Build 3 1/4: 3 whole strips and 1 quarter.", "Lay eighths under the quarter: 2 eighths.", "Add eighths one at a time until 7 eighths: 5 added."],
                   ["Draw 3 full bars and a bar of 8 with 2 shaded.", "Shade on to 7. Count the new parts: 5/8."],
                   "“The wholes match: 3 and 3. So only the parts change: 2 + 5 = 7.”", [tools_mx(3, 7, 8), tools_fl([4, 8], marks=["2/8", "7/8"])])],
    "exit": [_sm(M(3, 4, 7), (2, 7)), _sm(M(2, 1, 3), (4, 9))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 9.", steps=["Find 6 × 10 = 60.", "Take away 1 six: 60 − 6.", "Write 54."],
         point="6 × 9 is 6 groups of 9, the same as 9 groups of 6. 10 sixes are 60, so 9 sixes are 54.", ell="Frame: “6 times 9 is 54.”",
         tier2="Read the chart down the 9 column to row 6.", watch="Writing 56 or 45. Response: “10 sixes, then take 1 six.”",
         tools=[MC(9, 6)],
         support=_sup(["Make 6 rows of 9 counters.", "Add 1 counter to each row: 6 rows of 10 = 60.", "Take the 6 back: 54."], ["Draw a 6 by 9 array. Count by rows: 9, 18, 27, 36, 45, 54."],
                      "“9 is 1 less than 10, so 6 × 9 is 6 less than 60.”", [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}])),
    _gd0(intro="In this box we find the next term.", steps=["Find the rule: add 4.", "17 + 4 = 21.", "Write 21."],
         point="Each term is 4 more than the one before, so the next term is 17 + 4.", ell="Frame: “The rule is add 4. The next term is 21.”",
         tier2="Count on 4 from 17 on fingers.", watch="Writing 18. Response: “What do we add each time?”",
         tools=[{"k": "numberline", "from": 5, "to": 21, "step": 1, "labels": [5, 9, 13, 17, 21], "jumps": [[5, 9, "+4"], [9, 13, "+4"], [13, 17, "+4"], [17, 21, "+4"]]}],
         support=_sup(["Make towers of 5, 9, 13 and 17 cubes.", "Each tower has 4 more.", "Build the next: 21."], ["Number line: jumps of 4 from 5 to 17. Jump once more."],
                      "“Same jump every time: + 4.”", [{"k": "ruletable", "rule": "+ 4", "inputs": [5, 9, 13, 17], "outputs": [9, 13, 17, "?"]}])),
    _gd0(intro="In this box we find the area of a 6 by 4 rectangle.", steps=["Count 1 row: 6 squares.", "Count the rows: 4.", "4 × 6 = 24 square units."],
         point="Area is the number of squares that cover the shape. 4 rows of 6 squares is 24.", ell="Frame: “The area is 24 square units.”",
         tier2="Count the squares in 1 row, then count on in 6s.", watch="Writing 20 (the perimeter). Response: “Count the squares inside.”",
         tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}],
         support=_sup(["Cover a 6 by 4 rectangle with square tiles.", "Count the tiles: 24."], ["Shade each row of the grid in a new color. Count in 6s."],
                      "“Area: how many squares cover it.”", [{"k": "grid", "cols": 6, "rows": 4}])),
    _gd0(intro="In this box we subtract 605 − 238.", steps=["Ones: 5 − 8. No tens to exchange, so exchange 1 hundred for 10 tens.", "Exchange 1 ten for 10 ones: 15 − 8 = 7.", "Tens: 9 − 3 = 6. Hundreds: 5 − 2 = 3. Write 367."],
         point="605 has 0 tens, so we exchange 1 hundred for 10 tens first, then 1 ten for 10 ones.", ell="Frame: “605 − 238 = 367.”",
         tier2="Base 10: build 605 and take away 238.", watch="Writing 433 (smaller from bigger). Response: “5 − 8: can we? Exchange.”",
         tools=[{"k": "column", "op": "-", "a": 605, "b": 238}],
         support=_sup(["Build 605 with base 10: 6 flats, 5 cubes.", "Swap 1 flat for 10 rods. Swap 1 rod for 10 cubes.", "Take away 238. Count: 367."],
                      ["Number line: count on from 238 to 240 (2), to 600 (360), to 605 (5). 2 + 360 + 5 = 367."],
                      "“0 tens: exchange 1 hundred first.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605},
                                                            {"k": "numberline", "from": 200, "to": 650, "step": 50, "open": True, "jumps": [[238, 240, "+2"], [240, 600, "+360"], [600, 605, "+5"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 6}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9}],
        [{"k": "numberline", "from": 5, "to": 21, "step": 1, "labels": [5, 9, 13, 17, 21], "jumps": [[5, 9, "+4"], [9, 13, "+4"], [13, 17, "+4"], [17, 21, "+4"]]}, {"k": "hundred", "end": 100, "shade": [5, 9, 13, 17, 21], "window": [1, 30]}, {"k": "ruletable", "rule": "+ 4", "inputs": [5, 9, 13, 17], "outputs": [9, 13, 17, "?"]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}, {"k": "grid", "cols": 6, "rows": 4}],
        [{"k": "column", "op": "-", "a": 605, "b": 238}, {"k": "base10", "a": 605, "b": 238, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605}],
    ],
    "prereq": [
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "7/3"}]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}],
        [{"k": "fractionbar", "den": 5, "shaded": 4}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "1/5"}], "jumps": [["1/5", "4/5", "+3/5"]]}, {"k": "fractionstrips", "dens": [1, 5], "line": "4/5"}],
        [{"k": "fractionlines", "dens": [5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "2/10"}]}, {"k": "fractionbar", "den": 10, "shaded": 2}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 7, "num": 3, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 8, "den": 5, "labels": "ends", "marks": [{"at": "38/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 38}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 7, "shape": "square"}, {"k": "numberline", "from": 0, "to": 5, "den": 7, "labels": "ends", "marks": [{"at": "4 1/7"}], "jumps": [["4 1/7", "4 5/7", "+4/7"]]}, {"k": "fractionbar", "den": 7, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 2, "num": 8, "den": 9, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 9, "labels": "ends", "marks": [{"at": "2 3/9"}], "jumps": [["2 3/9", "2 8/9", "+5/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 8}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 7, "num": 2, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 8, "den": 5, "labels": "ends", "marks": [{"at": "37/5"}]}, {"k": "fractionbar", "den": 5, "shaded": 37}],
        [{"k": "mixedfrac", "whole": 1, "num": 7, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "1 3/8"}], "jumps": [["1 3/8", "1 7/8", "+4/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 7}],
        [{"k": "mixedfrac", "whole": 5, "num": 5, "den": 10, "shape": "square"}, {"k": "numberline", "from": 0, "to": 6, "den": 10, "labels": "ends", "marks": [{"at": "5 3/10"}], "jumps": [["5 3/10", "5 5/10", "+1/5"]]}, {"k": "fractionbar", "den": 10, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 4, "num": 7, "den": 9, "shape": "square"}, {"k": "numberline", "from": 0, "to": 5, "den": 9, "labels": "ends", "marks": [{"at": "4 2/9"}], "jumps": [["4 2/9", "4 7/9", "+5/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 7}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "13/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 13}],
        [{"k": "mixedfrac", "whole": 2, "num": 5, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "2 2/6"}], "jumps": [["2 2/6", "2 5/6", "+3/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 3, "num": 3, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "3 1/5"}], "jumps": [["3 1/5", "3 3/5", "+2/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 1, "num": 5, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "1 2/8"}], "jumps": [["1 2/8", "1 5/8", "+3/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        [{"k": "mixedfrac", "whole": 6, "num": 3, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 7, "den": 6, "labels": "ends", "marks": [{"at": "6 2/6"}], "jumps": [["6 2/6", "6 3/6", "+1/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 4, "labels": "ends", "marks": [{"at": "11/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 3}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "1 4/6"}], "jumps": [["1 4/6", "2 3/6", "+5/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 9}],
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 8, "labels": "ends", "marks": [{"at": "31/8"}]}, {"k": "fractionbar", "den": 8, "shaded": 31, "bars": 4}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 3, "num": 6, "den": 7, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 7, "labels": "ends", "marks": [{"at": "3 4/7"}], "jumps": [["3 4/7", "3 6/7", "+2/7"]]}, {"k": "fractionbar", "den": 7, "shaded": 6}],
        [{"k": "mixedfrac", "whole": 2, "num": 7, "den": 9, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 9, "labels": "ends", "marks": [{"at": "2 3/9"}], "jumps": [["2 3/9", "2 7/9", "+4/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 7}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
        ({"k": "ruletable", "rule": "+ 4", "inputs": [5, 9, 13, 17], "outputs": [9, 13, 17, "?"]}, {"k": "numberline", "from": 5, "to": 21, "step": 1, "labels": [5, 9, 13, 17, 21], "jumps": [[5, 9, "+4"], [9, 13, "+4"], [13, 17, "+4"], [17, 21, "+4"]]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
        ([{"k": "base10", "a": 605, "b": 238, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 605}], {"k": "numberline", "from": 200, "to": 650, "step": 50, "open": True, "jumps": [[238, 240, "+2"], [240, 600, "+360"], [600, 605, "+5"]]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}], {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}),
        ([{"k": "fractionstrips", "dens": [1, 5], "line": "4/5"}, {"k": "fractionbar", "den": 5, "shaded": 4}], {"k": "fractionbar", "den": 5, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 2}], {"k": "fractionbar", "den": 10, "shaded": 2}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 38}], {"k": "fractionbar", "den": 5, "shaded": 38}),
        ([{"k": "fractionstrips", "dens": [1, 7]}, {"k": "fractionbar", "den": 7, "shaded": 5}], {"k": "fractionbar", "den": 7, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 8}], {"k": "fractionbar", "den": 9, "shaded": 8}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 37}], {"k": "fractionbar", "den": 5, "shaded": 37}),
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "fractionbar", "den": 8, "shaded": 7}], {"k": "fractionbar", "den": 8, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 5}], {"k": "fractionbar", "den": 10, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 9]}, {"k": "fractionbar", "den": 9, "shaded": 7}], {"k": "fractionbar", "den": 9, "shaded": 7}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 13}], {"k": "fractionbar", "den": 4, "shaded": 13}),
        ([{"k": "fractionstrips", "dens": [1, 6]}, {"k": "fractionbar", "den": 6, "shaded": 5}], {"k": "fractionbar", "den": 6, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8]}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 3}], {"k": "fractionbar", "den": 6, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 9}], {"k": "fractionbar", "den": 6, "shaded": 9, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 31, "bars": 4}], {"k": "fractionbar", "den": 8, "shaded": 31, "bars": 4}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 7]}, {"k": "fractionbar", "den": 7, "shaded": 6}], {"k": "fractionbar", "den": 7, "shaded": 6}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 7}], {"k": "fractionbar", "den": 9, "shaded": 7}),
    ],
})
# ---- end best tools ----
