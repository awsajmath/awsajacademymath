"""G4 · Add fractions within 1. WRM Y5 Autumn Block 4 (Fractions A) Step 10.
Sources: the step's Guide D teaching guide (lesson trip, teaching points, misconceptions, exit ticket), teaching slides
(fraction wall 1/4 + 3/8, worked examples 1/3 + 1/6, 3/4 + 1/12, abstract 7/20 + 2/5) and worksheet (bars, part-whole,
missing numerators). One denominator is a multiple of the other; totals stay within 1 (Step 11 crosses 1).
Pictures are our own: fraction bars of the same length that line up, and × arrows top and bottom."""
from defs._yb17 import (BOX, SBOX, choices, _gd, finish, warm_guide, guide, learn_guide, calc, xeq, fbars, R, col,
                        C1, C2, addbars, scale, wcompare, n_add, n_gen, tools_fb, tools_fl, stack, MC, eqa, markall, vis, padd)

P = padd

E = lambda *it, fs=40: xeq(list(it), fs=fs)



L = dict(
    id="G4_Add_fractions_within_1", warm_h=30, check_h=48,
    tools=["fractionbar", "fractionlines", "fractionstrips", "multchart"],
    grade="Grade 4",
    title="Add fractions within 1",
    ican="I can make the denominators the same and add fractions.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 10",
    student_intro="In this lesson we will make the denominators the same and add fractions.",
    warm4=[
        dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Circle the prime number.{choices(["9", "15", "17", "21"])}', a="17", slide="Circle the prime number: 9, 15, 17, 21",
             strand="Factors and primes", when="last month"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{wcompare((5, 8), (3, 8))}</div>', a="5/8 &gt; 3/8",
             svg=fbars([R(8, 5, fill=C1), R(8, 3, fill=C2)], unit=520, h=64, fs=40),   # picture fixes (G4): the slide shows the bars large
             slide="Write <, > or =: 5/8 ___ 3/8", strand="Fractions", when="last week"),
        dict(q='<p class="big">524 − 187 =</p>', a="337", slide="524 − 187 = ___", strand="Subtraction", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{scale(1, 3, 2, n2=None)}</div>', a="2/6", slide="1/3 = ___/6"),
        dict(q='<p class="big">2/6 + 1/6 =</p>', a="3/6", slide="2/6 + 1/6 = ___", calc=True),
        dict(q='<p class="big">20 ÷ 5 =</p>', a="4", slide="20 ÷ 5 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("numerator", "the top number: how many parts"),
               ("equivalent fractions", "fractions with the same value: 1/3 = 2/6")],
        svg=stack(addbars((1, 3), (1, 6), lab_total=(3, 6)), E((1, 3), "+", (1, 6), "=", (2, 6), "+", (1, 6), "=", (3, 6), fs=30)),
        rule="Make the denominators the same. Then add the numerators. The denominator stays the same.",
        stem="I change ___ to ___. Then ___ + ___ = ___.",
    ),
    ido=[
        P((1, 3), (1, 6), conv_line=True, a="2/6 + 1/6 = 3/6"),
        P((3, 4), (1, 12), conv_line=True, a="9/12 + 1/12 = 10/12"),
        P((7, 20), (2, 5), bars=scale(2, 5, 4, n2=None), a="2/5 = 8/20; 7/20 + 8/20 = 15/20"),
    ],
    wedo=[
        P((1, 4), (3, 8), a="2/8 + 3/8 = 5/8"),
        P((2, 5), (3, 10), total=False, a="4/10 + 3/10 = 7/10"),
        P((1, 3), (1, 9), bars=scale(1, 3, 3, n2=None), a="1/3 = 3/9; 3/9 + 1/9 = 4/9"),
        dict(prompt="Jassim says 1/2 + 1/4 = 2/6. Is Jassim right?", svg=addbars((1, 2), (1, 4), lab_total=None),
             work=choices(["Yes", "No"]),
             a="No. 2/4 + 1/4 = 3/4."),
    ],
    youdo=[
        P((1, 2), (1, 4), stars=1, split=True, total=False, a="2/4 + 1/4 = 3/4"),
        P((1, 5), (2, 10), stars=1, split=True, total=False, a="2/10 + 2/10 = 4/10"),
        P((2, 3), (1, 6), stars=1, total=False, a="4/6 + 1/6 = 5/6"),
        P((3, 8), (1, 4), stars=2, bars=False, a="3/8 + 2/8 = 5/8"),
        P((1, 6), (1, 2), stars=2, bars=False, a="1/6 + 3/6 = 4/6"),
        dict(stars=2, prompt="A pitcher has 1/4 liter. Ali adds 5/8 liter. Find the total.",
             work=vis(eqa((1, 4), (5, 8))), a="2/8 + 5/8 = 7/8 liter"),
        dict(stars=3, prompt="Find the missing numerator.", svg=E((1, 3), "+", (None, 12), "=", (11, 12), fs=48),
             a="7 (1/3 = 4/12; 4/12 + 7/12 = 11/12)"),
        dict(stars=3, prompt="Mo says 2/5 + 1/10 = 1/2. Is Mo right? Explain.", svg=addbars((2, 5), (1, 10), lab_total=None),
             work=choices(["Yes", "No"]), a="Yes. 4/10 + 1/10 = 5/10, and 5/10 = 1/2."),
    ],
    exit=[
        P((1, 4), (1, 8), bars=False, a="2/8 + 1/8 = 3/8"),
        P((2, 3), (2, 9), bars=False, a="6/9 + 2/9 = 8/9"),
    ],
)

markall(L)
L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 10 · Add fractions within 1"
L["guide_url"] = "https://drive.google.com/file/d/1-yDFGm_3Fb9Lqlh9NuI2LtSd-Zgt5avk/view"
L["guide"] = guide(
    one="Make the denominators the same, then add the numerators and keep the denominator: “Fractions must have the same denominator before I add them.”",
    dnm="one denominator is a multiple of the other, so change only that fraction (× the same number top and bottom). Never add the denominators. Totals stay within 1 today.",
    model="Fraction bars of the same length, one under the other: cut the bigger parts so all parts match, then count the parts.",
    avoid="Totals greater than 1 and mixed numbers (next lesson). Finding a bigger denominator when one is already a multiple.",
    strands=["multiply facts", "prime numbers", "compare fractions", "subtract 3-digit numbers"],
    checks=["Equivalent fractions: 1/3 = 2/6.", "Add the same denominator: 2/6 + 1/6.", "Times table facts: 5 × 4 = 20."],
    gate="if 1/3 = 2/6 is not secure, fold a paper strip in thirds, then fold each third in half and count the sixths.",
    vocab=[("denominator", "the bottom number: the equal parts in 1 whole"), ("numerator", "the top number: how many parts"),
           ("equivalent fractions", "same value: 1/3 = 2/6")],
    words=["“Are the denominators the same?”", "“6 is a multiple of 3, so we make both sixths.”", "“Do the same to the top and the bottom.”",
           "“Now the parts match. Add the numerators. Keep the denominator.”"],
    routine="Look at the denominators, change one fraction, add the numerators, check on the bars. Choral, partner, alone.",
    route=["1/3 + 1/6 on bars: cut each third in 2.", "3/4 + 1/12 on bars: cut each quarter in 3.", "7/20 + 2/5 with × arrows only."],
    ido_watch=["<b>Adding the denominators</b> (1/3 + 1/6 = 2/9): “Do the parts change size when we add? No.”",
               "<b>Changing only the top</b> (1/3 = 2/3): “× 2 top and bottom.”"],
    talk="Partner A changes one fraction, partner B adds; then swap. Stem: “I change ___ to ___. Then ___ + ___ = ___.”",
    wedo_watch=["<b>Changing both fractions</b> when only one needs it: “Is one denominator already the one we want?”",
                "<b>Agreeing with Jassim</b> (2/6): count the parts on the bars."],
    stuck="Forced choice: “Do we make both thirds or both sixths?” Then ask why.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and a multiplication chart on the tables.",
    skip="Protect: change one fraction, add the numerators. Leave the missing numerator and Mo's problem for later.",
    exits=["1/4 + 1/8 = 2/8 + 1/8 = 3/8. Shows: changes the quarter to eighths.", "2/3 + 2/9 = 6/9 + 2/9 = 8/9. Shows: × 3 top and bottom."],
    show="Show 1/5 + 3/10 = 4/15. “What went wrong?” (1/5 = 2/10, so 2/10 + 3/10 = 5/10.)",
    stems="“I change ___ to ___.” · “___ + ___ = ___. The denominator stays ___.”",
    support="Fraction strips or a fraction wall, colored pencils (blue for the first fraction, orange for the second), multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "prime numbers", "compare fractions", "subtract 3-digit numbers"],
                             "Give a multiplication chart for box 1 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will make the denominators the same and add fractions.",
    point="We can only add parts of the same size. 1/3 is the same as 2/6 because each third cuts into 2 sixths. So 1/3 + 1/6 = 2/6 + 1/6 = 3/6.",
    ell="Pre-teach denominator, numerator, equivalent fractions with the bars. Point to the bottom number: “denominator”. Frame: “I change ___ to ___.”",
    student="“1/3 = 2/6. 2/6 + 1/6 = 3/6.” Choral, partner, alone.",
    tier2="Real fraction strips: lay the 1/3 strip on the sixths and count 2 sixths.",
    watch="Students who add the denominators (2/9). Response: “Look at the bars. Did the parts get smaller? Keep the denominator.”")

finish(L, {
    "prereq": [
        n_gen("We write 1/3 with denominator 6.", "3 × 2 = 6, so × 2 top and bottom: 1/3 = 2/6. Each third is 2 sixths.",
              ["3 × 2 = 6.", "× 2 on top too: 1 × 2 = 2.", "Write 2/6."], "Frame: “1/3 = ___/6.”",
              "Fold a strip in thirds, then each third in half.", "Writing 1/6 (top not changed). Response: “Same number top and bottom.”",
              [tools_fl([3, 6])], you=False),
        n_gen("We add sixths.", "Same denominator: add the numerators. 2 + 1 = 3, so 3/6.", ["Both are sixths.", "2 + 1 = 3.", "Write 3/6."],
              "Frame: “2 sixths + 1 sixth = ___ sixths.”", "Shade 2, then 1 part on a bar of 6.",
              "Writing 3/12. Response: “Sixths + sixths = sixths.”", [tools_fb(6, 3)], you=False,
              stuck="Gate: if students add the denominators here, practice with bars first."),
        n_gen("We divide 20 by 5.", "20 ÷ 5 = 4 because 5 × 4 = 20. This fact helps us change fifths to twentieths.", ["Count in 5s to 20.", "Count the jumps: 4.", "Write 4."],
              "Frame: “5 times ___ is 20.”", "Use the multiplication chart: column 5, down to 20.", "Writing 15 (20 − 5). Response: “Divide, not subtract.”",
              [MC(5)], you=False),
    ],
    "ido": [
        n_add((1, 3), (1, 6), you=False, say="“Cut each third into 2. Now all the parts are sixths.”", student="“1/3 = 2/6. 2/6 + 1/6 = 3/6.”"),
        n_add((3, 4), (1, 12), you=False, say="“12 is a multiple of 4. Cut each quarter into 3.”", student="“3/4 = 9/12. 9/12 + 1/12 = 10/12.”"),
        n_add((7, 20), (2, 5), you=False, say="“5 × 4 = 20, so × 4 top and bottom.”", student="“2/5 = 8/20. 7/20 + 8/20 = 15/20.”",
              tier2="Use the multiplication chart: column 5, down to 20. That is × 4.", tools=[MC(5, 4), tools_fb(20, 15)]),
    ],
    "wedo": [
        n_add((1, 4), (3, 8), you=False),
        n_add((2, 5), (3, 10), you=False),
        n_add((1, 3), (1, 9), you=False, tier2="Use the arrows: 3 × 3 = 9, so 1 × 3 = 3."),
        n_gen("We check what Jassim says.", "Jassim added the denominators. Make both quarters: 1/2 = 2/4, so 2/4 + 1/4 = 3/4, not 2/6.",
              ["Look at the bars.", "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", "Circle No."], "Frame: “I do not agree because ___.”",
              "Count the shaded parts on a bar of 4: 3.", "Agreeing because 1 + 1 = 2 and 2 + 4 = 6. Response: “Is 2/6 more or less than 1/2? The total must be more.”",
              [tools_fb(4, 3), tools_fl([2, 4])], you=False, say="“2/6 is less than 1/2. Can the total be less than one part?”"),
    ],
    "youdo": [
        n_add((1, 2), (1, 4)),
        n_add((1, 5), (2, 10)),
        n_add((2, 3), (1, 6)),
        n_add((3, 8), (1, 4), tell="“Which fraction changes? Only the quarters.”"),
        n_add((1, 6), (1, 2), tell="“The second fraction changes. Change it first.”"),
        n_add((1, 4), (5, 8), intro="We find the total in the pitcher.", tell="“Add the two amounts. Write liter.”",
              ell="Frame: “The pitcher has ___ liter.” Point to “adds”: we add."),
        n_gen("We find the missing numerator.", "1/3 = 4/12. 4/12 + ___/12 = 11/12, so the missing numerator is 7 (4 + 7 = 11).",
              ["Change 1/3 to twelfths: 4/12.", "4 + ___ = 11.", "Write 7."], "Frame: “4 + ___ = 11.”",
              "Bar of 12: shade 4, then count on to 11.", "Writing 10 (11 − 1). Response: “Change 1/3 first.”",
              [tools_fb(12, 11), tools_fl([3, 12])], tell="“Change 1/3 to twelfths first.”", reveals="Uses equivalence to find a missing part."),
        n_gen("We check what Mo says.", "2/5 = 4/10, so 4/10 + 1/10 = 5/10. 5/10 = 1/2, so Mo is right.",
              ["Change 2/5 to 4/10.", "4/10 + 1/10 = 5/10.", "5/10 is half of the bar.", "Circle Yes."], "Frame: “Mo is right because ___.”",
              "Fold the bar of 10 in half: 5 parts.", "Saying No because 1/2 is not tenths. Response: “Is 5/10 half of the bar?”",
              [tools_fb(10, 5), tools_fl([2, 5, 10])], tell="“Find the total. Then compare it with 1/2.”", reveals="Links the total to an equivalent fraction."),
    ],
    "exit": [
        n_add((1, 4), (1, 8), you=False, reveals="Changes the quarter to eighths."),
        n_add((2, 3), (2, 9), you=False, reveals="× 3 top and bottom, then adds."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


from defs._yb17 import conv
gd = _gd0
_NM = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 8: "eighths", 9: "ninths", 10: "tenths", 12: "twelfths", 20: "twentieths"}


def _sa(a, b, say=None):
    """support card for a + b with related denominators (own numbers)."""
    D, x, y, f, which = conv(a, b)
    ch = [a, b][which] if which is not None else None
    s = x + y
    fa, fb_ = f"{a[0]}/{a[1]}", f"{b[0]}/{b[1]}"
    con = [f"Take fraction strips: {fa} and {fb_}."]
    if ch:
        con.append(f"Lay {_NM[D]} under the {_NM[ch[1]]}: each 1/{ch[1]} is {f} {_NM[D]}.")
        con.append(f"Swap {ch[0]}/{ch[1]} for {ch[0] * f}/{D}.")
    con.append(f"Count the {_NM[D]}: {x} + {y} = {s}. Total {s}/{D}.")
    vis_ = ["Draw 2 bars the same length, one under the other.",
            (f"Cut each 1/{ch[1]} part into {f}: now both bars show {_NM[D]}." if ch else f"Both bars show {_NM[D]}."),
            f"Shade {x} parts, then {y} more: {s}/{D}."]
    marks = [f"{x}/{D}", f"{s}/{D}"]
    return _sup(con, vis_, say or f"“We can only add parts of the same size. {_NM[D].capitalize()} + {_NM[D]} = {_NM[D]}.”",
                [tools_fl(sorted({a[1], b[1]}), marks=marks), tools_fb(D, s)])


_add_support(L, {
    "prereq": [
        _sup(["Fold a paper strip into 3 equal parts. Shade 1 third.", "Fold each third in half: 6 parts.", "Count the shaded sixths: 2."],
             ["Draw a bar in thirds and a bar in sixths, the same length.", "Line them up: 1 third covers 2 sixths."],
             "“Each third is 2 sixths, so 1/3 = 2/6.”", [tools_fl([3, 6], marks=["1/3", "2/6"]), tools_fb(6, 2)]),
        _sup(["Take 2 sixth strips and 1 more sixth strip.", "Count them: 3 sixths.", "The parts are the same size, so the denominator stays 6."],
             ["Draw a bar of 6. Shade 2, then 1 more.", "Count the shaded parts: 3/6."],
             "“2 sixths + 1 sixth = 3 sixths.”", [tools_fb(6, 3)]),
        _sup(["Take 20 counters.", "Share them into 5 equal groups.", "Count 1 group: 4."],
             ["Draw 20 dots in rows of 5.", "Count the rows: 4."],
             "“5 groups of 4 make 20, so 20 ÷ 5 = 4.”", [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, MC(5, 4)]),
    ],
    "ido": [_sa((1, 3), (1, 6)), _sa((3, 4), (1, 12)), _sa((7, 20), (2, 5), "“5 × 4 = 20, so 2 fifths is 8 twentieths. Now add twentieths.”")],
    "wedo": [_sa((1, 4), (3, 8)), _sa((2, 5), (3, 10)), _sa((1, 3), (1, 9)),
             _sup(["Take strips: 1/2 and 1/4.", "Lay quarters under the half: 1/2 = 2/4.", "Count: 2/4 + 1/4 = 3/4.", "Lay the 2/6 strip: it is less than 1/2, so Jassim is wrong."],
                  ["Draw 2 bars: shade 1/2 and 1/4.", "Cut the half into quarters: 3 quarters shaded.", "Shade 2/6 on a third bar: smaller than 3/4."],
                  "“Adding makes more. 2/6 is less than 1/2, so it cannot be the total.”", [tools_fl([2, 4, 6], marks=["3/4", "2/6"]), tools_fb(4, 3)])],
    "youdo": [_sa((1, 2), (1, 4)), _sa((1, 5), (2, 10)), _sa((2, 3), (1, 6)), _sa((3, 8), (1, 4)), _sa((1, 6), (1, 2)),
              _sup(["Fill a 1 liter pitcher to 1/4 liter (2 eighths) with water.", "Pour in 5/8 liter more.", "Read the pitcher: 7/8 liter."],
                   ["Draw a pitcher marked in eighths.", "Shade 2 eighths, then 5 eighths: 7/8."],
                   "“1/4 liter is 2/8 liter. 2 eighths + 5 eighths = 7 eighths.”", [tools_fl([4, 8], marks=["2/8", "7/8"]), tools_fb(8, 7)]),
              _sup(["Take a strip of 12 twelfths. Lay 1/3 over it: 4 twelfths.", "Count on from 4 to 11: 7 twelfths.", "The missing numerator is 7."],
                   ["Draw a bar of 12. Shade 4 (1/3).", "Shade on to 11. Count the new ones: 7."],
                   "“1/3 is 4 twelfths. 4 + 7 = 11.”", [tools_fl([3, 12], marks=["4/12", "11/12"]), tools_fb(12, 11)]),
              _sup(["Lay tenths under 2/5: 2 fifths = 4 tenths.", "Add 1 tenth: 5 tenths.", "Fold the strip in half: 5 tenths is 1/2."],
                   ["Draw a bar of 10. Shade 4, then 1: 5/10.", "Draw a half bar the same length: they match."],
                   "“5/10 and 1/2 are equivalent, so Mo is right.”", [tools_fl([2, 5, 10], marks=["5/10"]), tools_fb(10, 5)])],
    "exit": [_sa((1, 4), (1, 8)), _sa((2, 3), (2, 9))],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 × 8.", steps=["Find 5 × 8 = 40.", "Add 2 more eights: 16.", "40 + 16 = 56."],
        point="7 × 8 is 7 groups of 8: 5 eights (40) and 2 eights (16) make 56.", ell="Frame: “7 groups of 8 is 56.”",
        tier2="Read the chart down the 8 column to row 7.", watch="Writing 54. Response: “Count 7 groups of 8.”",
        tools=[MC(8, 7), {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        support=_sup(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Add 2 rows: 56."], ["Draw a 7 by 8 array split after 5 rows: 40 + 16."],
                     "“5 eights and 2 eights make 7 eights.”", [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the prime number.", steps=["Check each number for factors.", "9 = 3 × 3, 15 = 3 × 5, 21 = 3 × 7.", "17 has only 1 and 17. Circle 17."],
        point="A prime number has exactly 2 factors: 1 and itself. 17 cannot be made into an array with more than 1 row.", ell="Frame: “17 is prime. Its factors are 1 and 17.”",
        tier2="Try to make each number as a rectangle of counters.", watch="Circling 9 or 21 (odd numbers). Response: “Odd is not prime. Does 3 go into it?”",
        tools=[{"k": "hundred", "shade": [9, 15, 17, 21]}],
        support=_sup(["Take 17 counters.", "Try rows of 2, 3, 4: always some left over.", "Only 1 row of 17 works: prime."],
                     ["Draw 9 as 3 rows of 3 and 15 as 3 rows of 5.", "17 makes only 1 row."],
                     "“A prime number makes only 1 rectangle.”", [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "counters", "n": 17}])),
    _gd(intro="In this box we compare 5/8 and 3/8.", steps=["Both are eighths: the parts are the same size.", "5 parts is more than 3 parts.", "Write &gt;."],
        point="The denominators are the same, so the parts are the same size. More parts is more: 5/8 &gt; 3/8.", ell="Frame: “5/8 is greater than 3/8.”",
        tier2="Shade both on 2 bars of 8.", watch="Writing &lt;. Response: “Which bar has more shaded?”",
        tools=[tools_fl([8], marks=["3/8", "5/8"]), tools_fb(8, 5)],
        support=_sup(["Take 5 eighth strips and 3 eighth strips.", "Line them up: 5 eighths is longer."], ["Draw 2 bars of 8. Shade 5 and 3."],
                     "“Same size parts. 5 is more than 3.”", [tools_fl([8], marks=["3/8", "5/8"]), tools_fb(8, 5)])),
    _gd(intro="In this box we subtract 524 − 187.", steps=["Ones: 4 − 7, exchange 1 ten: 14 − 7 = 7.", "Tens: 1 − 8, exchange 1 hundred: 11 − 8 = 3.", "Hundreds: 4 − 1 = 3. Write 337."],
        point="When the top digit is smaller, exchange 1 from the next place: 1 ten = 10 ones, 1 hundred = 10 tens.", ell="Frame: “524 − 187 = 337.”",
        tier2="Base 10: build 524 and take away 187.", watch="Writing 463 (smaller from bigger). Response: “4 − 7: can we? Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 524, "b": 187}],
        support=_sup(["Build 524 with base 10.", "Swap 1 ten for 10 ones. Take 7 ones.", "Swap 1 hundred for 10 tens. Take 8 tens, then 1 hundred: 337."],
                     ["Number line: count on from 187 to 200 (13), to 500 (300), to 524 (24). 13 + 300 + 24 = 337."],
                     "“We exchange when there are not enough.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 524},
                                                                 {"k": "numberline", "from": 150, "to": 550, "step": 50, "open": True, "jumps": [[187, 200, "+13"], [200, 500, "+300"], [500, 524, "+24"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 7}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "hundred", "shade": [9, 15, 17, 21]}, {"k": "numberline", "from": 0, "to": 22, "step": 1, "marks": [9, 15, 17, 21]}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "fractionlines", "dens": [8], "to": 1, "marks": ["3/8", "5/8"]}, {"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        [{"k": "column", "op": "-", "a": 524, "b": 187}, {"k": "base10", "a": 524, "b": 187, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 524}],
    ],
    "prereq": [
        [{"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "2/6"}]}, {"k": "fractionstrips", "dens": [1, 3, 6]}],
        [{"k": "fractionbar", "den": 6, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "2/6"}], "jumps": [["2/6", "3/6", "+1/6"]]}, {"k": "fractionstrips", "dens": [1, 6], "line": "3/6"}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}, {"k": "multchart", "col": 5}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 6, "shaded": 3}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "2/6"}], "jumps": [["2/6", "3/6", "+1/6"]]}],
        [{"k": "fractionbar", "den": 12, "shaded": 10}, {"k": "fractionlines", "dens": [4, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "9/12"}], "jumps": [["9/12", "10/12", "+1/12"]]}],
        [{"k": "fractionlines", "dens": [5, 20], "to": 1, "marks": ["7/20", "15/20"]}, {"k": "numberline", "from": 0, "to": 1, "den": 20, "labels": "ends", "marks": [{"at": "7/20"}], "jumps": [["7/20", "15/20", "+2/5"]]}, {"k": "multchart", "col": 5, "row": 4}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "2/8"}], "jumps": [["2/8", "5/8", "+3/8"]]}],
        [{"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "fractionlines", "dens": [5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10"}], "jumps": [["4/10", "7/10", "+3/10"]]}],
        [{"k": "fractionbar", "den": 9, "shaded": 4}, {"k": "fractionlines", "dens": [3, 9], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "3/9"}], "jumps": [["3/9", "4/9", "+1/9"]]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionlines", "dens": [2, 4], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "2/4"}], "jumps": [["2/4", "3/4", "+1/4"]]}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionlines", "dens": [2, 4], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "2/4"}], "jumps": [["2/4", "3/4", "+1/4"]]}],
        [{"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "fractionlines", "dens": [5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "2/10"}], "jumps": [["2/10", "4/10", "+2/10"]]}],
        [{"k": "fractionbar", "den": 6, "shaded": 5}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6"}], "jumps": [["4/6", "5/6", "+1/6"]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}], "jumps": [["3/8", "5/8", "+1/4"]]}],
        [{"k": "fractionbar", "den": 6, "shaded": 4}, {"k": "fractionlines", "dens": [2, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "1/6"}], "jumps": [["1/6", "4/6", "+1/2"]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8"}]}],
        [{"k": "fractionbar", "den": 12, "shaded": 11}, {"k": "fractionlines", "dens": [3, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "11/12"}]}],
        [{"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "fractionlines", "dens": [2, 5, 10], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "4/10"}], "jumps": [["4/10", "5/10", "+1/10"]]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionlines", "dens": [4, 8], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "2/8"}], "jumps": [["2/8", "3/8", "+1/8"]]}],
        [{"k": "fractionbar", "den": 9, "shaded": 8}, {"k": "fractionlines", "dens": [3, 9], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 9, "labels": "ends", "marks": [{"at": "6/9"}], "jumps": [["6/9", "8/9", "+2/9"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "base10", "a": 524, "b": 187, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 524}], {"k": "numberline", "from": 150, "to": 550, "step": 50, "open": True, "jumps": [[187, 200, "+13"], [200, 500, "+300"], [500, 524, "+24"]]}),
    ],
    "prereq": [
        ([{"k": "paperfold", "shape": "strip", "parts": 6, "shade": 2}, {"k": "fractionbar", "den": 6, "shaded": 2}], {"k": "fractionbar", "den": 6, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 6], "line": "3/6"}, {"k": "fractionbar", "den": 6, "shaded": 3}], {"k": "fractionbar", "den": 6, "shaded": 3}),
        ([{"k": "sharemat", "total": 20, "groups": 5, "mode": "share", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}], {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "3/6"}, {"k": "fractionbar", "den": 6, "shaded": 3}], {"k": "fractionbar", "den": 6, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 4, 12], "line": "10/12"}, {"k": "fractionbar", "den": 12, "shaded": 10}], {"k": "fractionbar", "den": 12, "shaded": 10}),
        ([{"k": "fractionstrips", "dens": [1, 5, 20], "line": "15/20"}, {"k": "fractionbar", "den": 20, "shaded": 15}], {"k": "fractionbar", "den": 20, "shaded": 15}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "5/8"}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10], "line": "7/10"}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "fractionbar", "den": 10, "shaded": 7}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9], "line": "4/9"}, {"k": "fractionbar", "den": 9, "shaded": 4}], {"k": "fractionbar", "den": 9, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 2, 4], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 2, 4], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}], {"k": "fractionbar", "den": 4, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10], "line": "4/10"}, {"k": "fractionbar", "den": 10, "shaded": 4}], {"k": "fractionbar", "den": 10, "shaded": 4}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "5/6"}, {"k": "fractionbar", "den": 6, "shaded": 5}], {"k": "fractionbar", "den": 6, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "5/8"}, {"k": "fractionbar", "den": 8, "shaded": 5}], {"k": "fractionbar", "den": 8, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 2, 6], "line": "4/6"}, {"k": "fractionbar", "den": 6, "shaded": 4}], {"k": "fractionbar", "den": 6, "shaded": 4}),
        ({"k": "fractionlines", "dens": [4, 8], "to": 1, "marks": ["2/8", "7/8"]}, {"k": "fractionbar", "den": 8, "shaded": 7}),
        ({"k": "fractionlines", "dens": [3, 12], "to": 1, "marks": ["4/12", "11/12"]}, {"k": "fractionbar", "den": 12, "shaded": 11}),
        ([{"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "fractionbar", "den": 10, "shaded": 5}], {"k": "fractionbar", "den": 10, "shaded": 5}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 4, 8], "line": "3/8"}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9], "line": "8/9"}, {"k": "fractionbar", "den": 9, "shaded": 8}], {"k": "fractionbar", "den": 9, "shaded": 8}),
    ],
})
# ---- end best tools ----
