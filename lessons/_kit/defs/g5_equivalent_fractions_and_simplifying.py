"""G5 · Equivalent fractions and simplifying. WRM Y6 Autumn Block 3 (Fractions A) Step 1.
Sources: the step's Guide D teaching guide, teaching slides (two bars with the same shaded amount; list and ring the
common factors of 6 and 9; fraction wall 5/10 = 1/2; Jassim's error 35/40 = 7/10; one step with the greatest common factor)
and worksheet (simplify, explain which do not simplify, build fractions to a target). Pictures are our own: fraction bars
of the same length, factor lists with the common factors ringed, and ÷ arrows top and bottom."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        scale, n_gen, tools_fb, tools_fl, stack, MC, markall, vis, flist, coord, W)

E = lambda *it, fs=40: xeq(list(it), fs=fs)


def bars2(a, b, unit=300):
    """two fraction bars of the same length: the same amount shaded."""
    return fbars([R(a[1], a[0], fill=C1, lab=a), R(b[1], b[0], fill=C2, lab=b)], unit=unit, h=44, fs=30)


def simp_pic(n, d, g, top=None):
    """optional picture on top, then n/d = □/□ with ÷ g arrows (g shown)."""
    s = scale(n, d, g, n2=None, d2=None, op="÷")
    return stack(top, s, gap=10) if top else s


def FL(dens, marks=None):
    return tools_fl(dens, 1, marks)


L = dict(
    id="G5_Equivalent_fractions_and_simplifying", warm_h=30, check_h=48,
    tools=["fractionlines", "fractionbar", "multchart", "grid"],
    grade="Grade 5",
    title="Equivalent fractions and simplifying",
    ican="I can simplify a fraction by dividing by a common factor.",
    ccss="4.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 1",
    student_intro="In this lesson we will simplify fractions with common factors.",
    warm4=[
        dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the coordinates of A.<div class="vis">{coord(3, 2, "A")}</div>', a="(3, 2)", slide="Write the coordinates of point A.",
             strand="Coordinates", when="last week"),
        dict(q=f'Circle the prime number.{choices(["21", "27", "29", "33"])}', a="29", slide="Circle the prime number: 21, 27, 29, 33",
             strand="Primes", when="last month"),
        dict(q='<p class="big">4,527 + 1,386 =</p>', a="5,913", slide="4,527 + 1,386 = ___", strand="Add", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{scale(3, 4, 3, n2=None)}</div>', a="9/12", slide="3/4 = ___/12"),
        dict(q=f'Circle a factor of 12.{choices(["5", "6", "7", "8"])}', a="6", slide="Which is a factor of 12: 5, 6, 7 or 8?"),
        dict(q=f'Circle a common factor of 6 and 9.{choices(["2", "3", "4", "5"])}', a="3", slide="Which is a common factor of 6 and 9: 2, 3, 4 or 5?"),
    ],
    intro=dict(
        vocab=[("simplify", "divide the numerator and the denominator by the same number"),
               ("common factor", "a factor of both numbers: 3 is a factor of 6 and 9"),
               ("equivalent fractions", "fractions with the same value: 6 ninths = 2 thirds")],
        svg=stack(bars2((6, 9), (2, 3), unit=270), E((6, 9), "=", (2, 3), fs=36), gap=10),
        rule="Divide the numerator and the denominator by the same common factor. Stop when the only common factor is 1: that is the simplest form.",
        stem="Both ___ and ___ can be divided by ___. The simplest form is ___.",
    ),
    ido=[
        dict(prompt="Simplify 6/9.", svg=simp_pic(6, 9, 3, col(flist(6, [1, 2, 3, 6], fs=30, ring=(3,)), flist(9, [1, 3, 9], fs=30, ring=(3,)), gap=4)),
             a="÷ 3: 6/9 = 2/3"),
        dict(prompt="Simplify 12/16.", svg=col(E((12, 16), "=", (None, None), "=", (None, None), fs=40), gap=4),
             a="÷ 2: 6/8, ÷ 2 again: 3/4 (or ÷ 4 in one step)"),
        dict(prompt="Use the bars. Simplify 5/10.", svg=stack(bars2((5, 10), (1, 2)), E((5, 10), "=", (None, None), fs=40)), a="5/10 = 1/2"),
    ],
    wedo=[
        dict(prompt="Simplify 4/8.", svg=stack(bars2((4, 8), (1, 2)), E((4, 8), "=", (None, None), fs=40)), a="4/8 = 1/2 (÷ 4)"),
        dict(prompt="Simplify 6/10.", svg=simp_pic(6, 10, 2), a="÷ 2: 6/10 = 3/5"),
        dict(prompt="Simplify 30/42 in one step.", svg=simp_pic(30, 42, 6), a="÷ 6: 30/42 = 5/7"),
        dict(prompt="Jassim says 35/40 = 7/10. Circle Yes or No.", svg=E((35, 40), "=", (None, None), fs=44), work=choices(["Yes", "No"]),
             a="No. ÷ 5 top and bottom: 35/40 = 7/8. Jassim divided 40 by 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Simplify 2/4.", svg=stack(bars2((2, 4), (1, 2)), E((2, 4), "=", (None, None), fs=40)), a="2/4 = 1/2"),
        dict(stars=1, prompt="Simplify 3/9.", svg=simp_pic(3, 9, 3), a="÷ 3: 3/9 = 1/3"),
        dict(stars=1, prompt="Simplify 4/10.", svg=simp_pic(4, 10, 2), a="÷ 2: 4/10 = 2/5"),
        dict(stars=2, prompt="Simplify 10/15.", svg=col(flist(10, [1, 2, 5, 10], fs=30), flist(15, [1, 3, 5, 15], fs=30),
                                                          E((10, 15), "=", (None, None), fs=40), gap=6), a="÷ 5: 10/15 = 2/3"),
        dict(stars=2, prompt="Simplify 18/24.", svg=E((18, 24), "=", (None, None), fs=44), a="÷ 6: 18/24 = 3/4"),
        dict(stars=2, prompt="Simplify 4 12/16.", svg=E(("m", 4, 12, 16), "=", ("m", None, None, None), fs=44), a="4 3/4 (keep the 4; ÷ 4 top and bottom: 12/16 = 3/4)"),
        dict(stars=3, prompt="Circle the fraction in its simplest form.", work=choices(["6/8", "5/9", "4/6", "10/12"]), a="5/9 (5 and 9 have no common factor but 1)"),
        dict(stars=3, prompt="Write 2 fractions that simplify to 2/5.", svg=E((None, None), "and", (None, None), "=", (2, 5), fs=44), a="for example 4/10 and 6/15"),
    ],
    exit=[
        dict(prompt="Simplify 9/12.", svg=E((9, 12), "=", (None, None), fs=44), a="÷ 3: 9/12 = 3/4"),
        dict(prompt="Can 7/10 be simplified? Circle Yes or No.", svg=col(flist(7, [1, 7], fs=30), flist(10, [1, 2, 5, 10], fs=30), gap=4),
             work=choices(["Yes", "No"]), a="No. 7 and 10 have no common factor but 1."),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 1 · Equivalent fractions and simplifying"
L["guide_url"] = "https://drive.google.com/file/d/15dOf3Mu98FMfVgol_MFNOAV6Apc0l2sL/view"
L["guide"] = guide(
    one="Simplify a fraction by dividing the numerator and the denominator by the same common factor: “Both 6 and 9 can be divided by 3. The simplest form is 2/3.”",
    dnm="divide top and bottom by the SAME number. Keep going until the only common factor is 1. Some fractions are already in their simplest form (7/10).",
    model="Two fraction bars of the same length with the same amount shaded; factor lists with the common factors ringed; ÷ arrows top and bottom.",
    avoid="“Odd and even” rules or only halving. Dividing top and bottom by different numbers. Saying “cancel”.",
    strands=["multiply facts", "coordinates", "prime numbers", "addition"],
    checks=["Equivalent fractions: 3/4 = 9/12.", "Factors of 12.", "A common factor of 6 and 9."],
    gate="if students cannot find a common factor, list the factors of both numbers and ring the shared ones (instructional assistant pre-teach) before simplifying.",
    vocab=[("simplify", "divide the numerator and the denominator by the same number"), ("common factor", "a factor of both numbers"),
           ("equivalent fractions", "same value: 6 ninths = 2 thirds")],
    words=["“What is a common factor of the numerator and the denominator?”", "“Divide both numbers by the same factor.”",
           "“Is there still a common factor? Then simplify again.”", "“How do you know it is in its simplest form?”"],
    routine="List the factors, ring the common ones, divide top and bottom, check again. Choral, partner, alone.",
    route=["6/9: ring 3 in both lists; ÷ 3 = 2/3. Bars show the same amount.", "12/16: ÷ 2 twice, or ÷ 4 in one step.", "5/10 on the bars: 5/10 = 1/2."],
    ido_watch=["<b>Different numbers top and bottom</b>: “Same factor, top and bottom.”", "<b>Stopping too soon</b> (6/8): “Any common factor left?”"],
    talk="Partner A finds a common factor, partner B divides; then check together for another common factor. Stem: “Both ___ and ___ can be divided by ___.”",
    wedo_watch=["<b>Agreeing with Jassim</b> (35/40 = 7/10): “35 ÷ 5 = 7. 40 ÷ 5 = 8.”", "<b>Only halving</b>: “2 is not a factor of 35. Try 5.”"],
    stuck="Forced choice: “Divide by 2 or by 3?” Then ask them to check both numbers.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts on the tables for finding factors.",
    skip="Protect: divide by a common factor and check again. Leave the mixed number and the build-to-2/5 problem for later.",
    exits=["9/12 = 3/4 (÷ 3). Shows: divides by a common factor.", "7/10: no common factor but 1, so it is already in its simplest form. Shows: knows when to stop."],
    show="True or false: “15/25 = 3/4.” (False: 15 and 25 ÷ 5 = 3/5. “Which common factor did you use?”)",
    stems="“Both ___ and ___ can be divided by ___.” · “It is in its simplest form because the only common factor is 1.”",
    support="Fraction strips or a fraction wall, multiplication chart, factor lists.",
)
L["warm_guide"] = warm_guide(["multiply facts", "coordinates", "prime numbers", "addition"],
                             "Give a multiplication chart for boxes 1 and 3. For box 2: “Across first, then up.”")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will simplify fractions with common factors.",
    point="6/9 and 2/3 cover the same length of bar: they are equivalent. Dividing 6 and 9 by 3 makes bigger parts, fewer of them, the same amount.",
    ell="Pre-teach simplify, common factor, equivalent fractions. Point to the two bars: “same amount”. Frame: “Both ___ and ___ can be divided by ___.”",
    student="“Both 6 and 9 can be divided by 3. 6/9 = 2/3.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 6 ninths under 2 thirds and see they match.",
    watch="Students who divide only the numerator. Response: “Same number, top and bottom.”")


def sn(intro, n, d, g, extra_pt="", you=True, **kw):
    """a simplify note: n/d ÷ g."""
    st = [f"Find a common factor of {n} and {d}: {g}.", f"{n} ÷ {g} = {n // g}. {d} ÷ {g} = {d // g}.", f"Check: any common factor left? Write {n // g}/{d // g}."]
    return n_gen(intro, f"{g} is a common factor of {n} and {d}. ÷ {g} top and bottom: {n}/{d} = {n // g}/{d // g}. The bar shows the same amount. {extra_pt}".strip(),
                 st, kw.pop("ell", f"Frame: “Both {n} and {d} can be divided by {g}.”"),
                 kw.pop("tier2", f"Multiplication chart: find {n} and {d} in the {g} column."),
                 kw.pop("watch", f"Dividing top and bottom by different numbers. Response: “Same factor, top and bottom: ÷ {g}.”"),
                 kw.pop("tools", [FL([d // g, d], [f"{n}/{d}"]), MC(g)]), you=you,
                 **({"tell": kw.pop("tell", "“Find a common factor. Divide top and bottom.”")} if you else {}), **kw)


finish(L, {
    "prereq": [
        n_gen("We write 3/4 with denominator 12.", "4 × 3 = 12, so × 3 top and bottom: 3/4 = 9/12.", ["4 × 3 = 12.", "3 × 3 = 9.", "Write 9/12."],
              "Frame: “3/4 = ___/12.”", "Fraction lines in quarters and twelfths: find the same point.", "Writing 3/12. Response: “Same number, top and bottom.”",
              [FL([4, 12], ["3/4"])], you=False),
        n_gen("We find a factor of 12.", "6 is a factor of 12 because 2 × 6 = 12. 5, 7 and 8 do not divide 12 exactly.", ["Count in 5s, 6s, 7s, 8s.", "Which one lands on 12? 6.", "Circle 6."],
              "Frame: “___ × ___ = 12.”", "Build 12 counters as an array: 2 rows of 6.", "Circling 8. Response: “Is 12 in the 8 times table?”",
              [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}, MC(6, 2)], you=False, stuck="Gate: if factors are not secure, practice factor pairs first."),
        n_gen("We find a common factor of 6 and 9.", "Factors of 6: 1, 2, 3, 6. Factors of 9: 1, 3, 9. 3 is in both lists.", ["List the factors of 6.", "List the factors of 9.", "Circle 3."],
              "Frame: “___ is a factor of 6 and of 9.”", "Multiplication chart: is 6 in the 3 column? Is 9?", "Circling 2. Response: “Is 9 in the 2 times table?”",
              [MC(3)], you=False),
    ],
    "ido": [
        sn("We simplify 6/9.", 6, 9, 3, you=False, say="“Ring the factors that are in both lists. 3.”", student="“Both 6 and 9 can be divided by 3. 6/9 = 2/3.”"),
        n_gen("We simplify 12/16.", "÷ 2: 12/16 = 6/8. 6 and 8 still have a common factor 2: 6/8 = 3/4. ÷ 4 does it in one step.",
              ["÷ 2 top and bottom: 6/8.", "Any common factor left? 2.", "÷ 2 again: 3/4.", "Or ÷ 4 in one step."], "Frame: “Is there still a common factor?”",
              "Halve on the bar of 16 twice.", "Stopping at 6/8. Response: “6 and 8 are both even. Simplify again.”", [FL([4, 8, 16], ["12/16"])], you=False,
              say="“Is there still a common factor? Then simplify again.”"),
        n_gen("We use the bars to simplify 5/10.", "5/10 and 1/2 cover the same length: 5/10 = 1/2. 5 is a common factor of 5 and 10.",
              ["Look at the bars: the same length is shaded.", "5 ÷ 5 = 1, 10 ÷ 5 = 2.", "Write 1/2."], "Frame: “5/10 and ___ show the same amount.”",
              "Fraction wall: lay 5 tenths under 1 half.", "Writing 1/5. Response: “Divide the 10 by 5 too.”", [FL([2, 10], ["5/10"])], you=False),
    ],
    "wedo": [
        sn("We simplify 4/8.", 4, 8, 4, you=False, extra_pt="(÷ 2 gives 2/4; simplify again.)"),
        sn("We simplify 6/10.", 6, 10, 2, you=False),
        sn("We simplify 30/42 in one step.", 30, 42, 6, you=False, extra_pt="6 is the greatest common factor.",
           watch="Stopping at 15/21. Response: “15 and 21 are both in the 3 times table. Divide again, or use 6.”"),
        n_gen("We check what Jassim says.", "Jassim divided 35 by 5 but 40 by 4. ÷ 5 both: 35/40 = 7/8.", ["35 ÷ 5 = 7.", "40 ÷ 5 = 8.", "7/8, not 7/10.", "Circle No."],
              "Frame: “Jassim is not right because ___.”", "Multiplication chart: column 5, find 35 and 40.", "Agreeing because 7/10 looks simple. Response: “Same factor top and bottom?”",
              [MC(5), FL([8, 40], ["35/40"])], you=False),
    ],
    "youdo": [
        sn("We simplify 2/4.", 2, 4, 2, tell="“Look at the bars. They match.”"),
        sn("We simplify 3/9.", 3, 9, 3),
        sn("We simplify 4/10.", 4, 10, 2),
        sn("We simplify 10/15.", 10, 15, 5, tell="“Ring the factor that is in both lists.”"),
        sn("We simplify 18/24.", 18, 24, 6, tell="“Divide again until no common factor is left.”",
           watch="Stopping at 9/12. Response: “9 and 12 are both in the 3 times table.”"),
        n_gen("We simplify 4 12/16.", "Keep the whole number 4. Simplify 12/16: ÷ 4 = 3/4. So 4 12/16 = 4 3/4.",
              ["Keep the 4.", "12 ÷ 4 = 3, 16 ÷ 4 = 4.", "Write 4 3/4."], "Frame: “The whole stays ___. The fraction is ___.”",
              "Cover the 4 with a finger; simplify 12/16 alone.", "Dividing the 4 too (1 3/4). Response: “Keep the whole number. Simplify only the fraction.”",
              [{"k": "mixedfrac", "whole": 4, "num": 3, "den": 4}], tell="“The whole number stays the same.”"),
        n_gen("We find the fraction in its simplest form.", "5 and 9 have no common factor but 1, so 5/9 is in its simplest form. 6/8, 4/6 and 10/12 can all ÷ 2.",
              ["Check each fraction for a common factor.", "6/8, 4/6, 10/12: both even, ÷ 2.", "5/9: only 1.", "Circle 5/9."],
              "Frame: “___ is in its simplest form because ___.”", "Forced choice between 6/8 and 5/9 first.", "Saying every fraction simplifies. Response: “Find a common factor of 5 and 9.”",
              [MC(2)], tell="“Look for a common factor in each one.”", reveals="Knows simplest form means no common factor but 1."),
        n_gen("We write 2 fractions equal to 2/5.", "Multiply top and bottom of 2/5 by the same number: × 2 = 4/10, × 3 = 6/15. They simplify back to 2/5.",
              ["Pick a number: × 2.", "2 × 2 = 4, 5 × 2 = 10: 4/10.", "Pick × 3: 6/15."], "Frame: “2/5 × ___ = ___.”",
              "Fraction lines in fifths and tenths: 2/5 lines up with 4/10.", "Writing 4/7 (adding 2). Response: “Multiply top and bottom by the same number.”",
              [FL([5, 10, 15], ["2/5"])], tell="“Multiply top and bottom by the same number.”", reveals="Builds equivalent fractions back from the simplest form."),
    ],
    "exit": [
        sn("We simplify 9/12.", 9, 12, 3, you=False, reveals="Divides by a common factor to the simplest form."),
        n_gen("We decide if 7/10 can be simplified.", "Factors of 7: 1, 7. Factors of 10: 1, 2, 5, 10. Only 1 is common, so 7/10 is in its simplest form.",
              ["List the factors of 7 and 10.", "Find a common factor: only 1.", "Circle No."], "Frame: “No, because the only common factor is ___.”",
              "Read the two factor lists aloud.", "Saying Yes (7/10 → 3/5). Response: “Is 7 a factor of 10?”", [FL([10], ["7/10"])], you=False,
              reveals="Recognizes the simplest form and explains it."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def SS(n, d, g, say=None):
    """simplify n/d by g: fraction strips grouped in g's, then 2 bars of the same length."""
    return _S([f"Lay out {d} fraction strips of 1/{d}. Shade (or turn over) {n}.", f"Group the strips in {g}s: {d // g} groups in all, {n // g} groups shaded.",
               f"Under it, lay {d // g} strips of 1/{d // g}: {n // g} cover the same length."],
              [f"Draw a bar in {d} parts, shade {n}.", f"Ring the parts in groups of {g}: {n // g} of {d // g} groups.", f"Write {n}/{d} = {n // g}/{d // g}."],
              say or f"“Groups of {g}: bigger parts, fewer of them, the same amount.”",
              [{"k": "fractionbar", "den": d, "shaded": n}, {"k": "fractionbar", "den": d // g, "shaded": n // g}, FL([d // g, d], [f"{n}/{d}"])])


_add_support(L, {
    "prereq": [
        _S(["Lay 4 quarter strips, shade 3.", "Cut each quarter into 3 equal parts: 12 parts.", "Count the shaded: 9."], ["Draw a bar in 4 parts, shade 3. Split each part into 3: 9 of 12."],
           "“Each quarter is 3 twelfths, so 3 quarters is 9 twelfths.”", [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionbar", "den": 12, "shaded": 9}, FL([4, 12], ["3/4"])]),
        _S(["Take 12 counters.", "Try rows of 5, 6, 7, 8.", "Only rows of 6 work: 2 rows."], ["Draw 12 as 2 rows of 6."], "“6 is a factor: 12 shares into 6s with none left.”",
           [{"k": "array", "rows": 2, "cols": 6, "showTotal": True}, MC(6, 2)]),
        _S(["Take 6 counters and 9 counters.", "Try groups of 2, 3, 4, 5 on both.", "Groups of 3 work for both."], ["Draw 6 as 2 rows of 3 and 9 as 3 rows of 3."],
           "“3 shares both 6 and 9 equally.”", [{"k": "array", "rows": 2, "cols": 3}, {"k": "array", "rows": 3, "cols": 3}]),
    ],
    "ido": [SS(6, 9, 3), SS(12, 16, 4, "“Groups of 4 (or halve twice): 3 of 4 groups.”"), SS(5, 10, 5, "“5 tenths line up with 1 half.”")],
    "wedo": [SS(4, 8, 4), SS(6, 10, 2), SS(30, 42, 6, "“6 is the greatest common factor: one step.”"),
             _S(["Lay 40 strips of 1/40, shade 35 (or use a bar in 8 groups of 5).", "Group in 5s: 7 of 8 groups.", "Lay 10 tenth strips with 7 shaded: it is shorter."],
                ["Draw a bar of 8 parts, shade 7. Draw a bar of 10 parts, shade 7. They do not match."], "“35 ÷ 5 = 7 and 40 ÷ 5 = 8. Jassim divided by different numbers.”",
                [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionbar", "den": 10, "shaded": 7}, MC(5)])],
    "youdo": [SS(2, 4, 2), SS(3, 9, 3), SS(4, 10, 2), SS(10, 15, 5), SS(18, 24, 6),
              _S(["Put out 4 whole strips. Next to them, 16 sixteenth strips with 12 shaded.", "Group the sixteenths in 4s: 3 of 4 groups.", "The 4 wholes stay."],
                 ["Draw 4 whole bars and a bar of 16 with 12 shaded, ringed in 4s."], "“Keep the whole number. Simplify only the fraction.”",
                 [{"k": "mixedfrac", "whole": 4, "num": 12, "den": 16}, {"k": "fractionbar", "den": 4, "shaded": 3}]),
              _S(["Make each fraction with strips.", "Try to group the shaded and unshaded parts in 2s or 3s.", "5 ninths cannot be grouped: simplest form."],
                 ["Draw each bar. Ring groups of 2 where you can."], "“Simplest form: no common factor but 1.”", [{"k": "fractionbar", "den": 9, "shaded": 5}, {"k": "fractionbar", "den": 8, "shaded": 6}]),
              _S(["Lay 5 fifth strips, shade 2.", "Cut each fifth into 2: 4 of 10. Cut each into 3: 6 of 15."], ["Draw the fifths bar, then split it into tenths and fifteenths."],
                 "“Split every part the same way: the shaded amount stays the same.”", [FL([5, 10, 15], ["2/5"]), {"k": "fractionbar", "den": 10, "shaded": 4}])],
    "exit": [SS(9, 12, 3),
             _S(["Lay 10 tenth strips, shade 7.", "Try groups of 2 and 5: the 7 shaded do not split equally.", "So 7 tenths stays."], ["Draw a bar of 10, shade 7. Try ringing 2s and 5s."],
                "“7 and 10 have no common factor but 1.”", [{"k": "fractionbar", "den": 10, "shaded": 7}])],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 7.", steps=["Think 8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."],
        point="8 groups of 7 is 8 groups of 5 and 8 groups of 2.", ell="Frame: “8 times 7 is ___.”", tier2="Multiplication chart: column 7, down to row 8.",
        watch="Writing 54. Response: “8 fives is 40. 8 twos is 16.”", tools=[MC(7, 8), {"k": "array", "rows": 8, "cols": 7}],
        support=_S(["Make 8 rows of 7 counters.", "Split each row into 5 and 2."], ["Draw an 8 by 7 array split after 5 columns."], "“8 × 7 = 8 × 5 + 8 × 2.”", [{"k": "array", "rows": 8, "cols": 7}])),
    _gd(intro="In this box we write the coordinates of A.", steps=["Start at 0.", "Go across: 3.", "Go up: 2.", "Write (3, 2)."],
        point="Coordinates give across first, then up: (x, y).", ell="Frame: “A is at (3, 2).”", tier2="Trace across, then up, with a finger.",
        watch="Writing (2, 3). Response: “Across first, then up.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[3, 2, "A"]]}],
        support=_S(["Walk on a floor grid: 3 steps across, then 2 steps up.", "Say the numbers in order: 3, 2."], ["Draw arrows on the grid: across 3, up 2."],
                   "“Along the corridor, then up the stairs.”", [{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[3, 2, "A"]]}])),
    _gd(intro="In this box we find the prime number.", steps=["Test each number for factors.", "21 = 3 × 7, 27 = 3 × 9, 33 = 3 × 11.", "29 has only 1 and 29: circle it."],
        point="A prime number has exactly 2 factors: 1 and itself.", ell="Frame: “29 is prime. Its factors are 1 and 29.”", tier2="Multiplication chart: is the number in a column?",
        watch="Circling 21 or 33 because they are odd. Response: “Is it in the 3 times table?”", tools=[{"k": "array", "rows": 1, "cols": 29}, {"k": "array", "rows": 3, "cols": 7}],
        support=_S(["Take 29 counters. Try rows of 2, 3, 4, 5: none work.", "Take 21: 3 rows of 7 works."], ["Draw the arrays you can make. Only 1 row: prime."], "“Prime: only 1 row works.”",
                   [{"k": "array", "rows": 1, "cols": 29}, {"k": "array", "rows": 3, "cols": 11}])),
    _gd(intro="In this box we add 4,527 + 1,386.", steps=["Ones: 7 + 6 = 13. Exchange 10 ones for 1 ten.", "Tens: 2 + 8 + 1 = 11. Exchange.", "Hundreds: 5 + 3 + 1 = 9.", "Thousands: 4 + 1 = 5. Write 5,913."],
        point="10 in a place makes 1 of the next place.", ell="Frame: “4,527 plus 1,386 is ___.”", tier2="Place value counters on a chart.",
        watch="Writing 5,803 (lost exchange). Response: “13 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": "4,527", "b": "1,386"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4527}],
        support=_S(["Show both numbers with place value counters.", "Join each place, ones first.", "Exchange 10 ones for 1 ten, 10 tens for 1 hundred."], ["Column method on squared paper."],
                   "“We exchange when a place has 10 or more.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4527}, {"k": "column", "op": "+", "a": "4,527", "b": "1,386"}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# fractionstrips fractionbar fractionlines multchart array (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "row": 8}, {"k": "array", "rows": 8, "cols": 7}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[3, 2, "A"]]}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [3, 2], "mode": "arrows", "coords": True}],
        [{"k": "array", "rows": 1, "cols": 29}, {"k": "areamodel", "a": 1, "b": 29, "split": [[1], [10, 19]]}, {"k": "counters", "n": 29, "rows": 29}],
        [{"k": "column", "op": "+", "a": "4,527", "b": "1,386"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4527}, {"k": "base10", "a": 4527, "b": 1386, "op": "+"}],
    ],
    "prereq": [
        [{"k": "fractionstrips", "dens": [1, 4, 12], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionlines", "dens": [4, 12], "to": 1, "marks": ["3/4"]}],
        [{"k": "multchart", "col": 6, "row": 2}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}, {"k": "areamodel", "a": 2, "b": 6, "split": [[2], [5, 1]]}],
        [{"k": "multchart", "col": 3}, {"k": "array", "rows": 2, "cols": 3}, {"k": "counters", "n": 6, "rows": 3}],
    ],
    "ido": [
        [{"k": "fractionstrips", "dens": [1, 3, 9], "line": "6/9"}, {"k": "fractionbar", "den": 9, "shaded": 6}, {"k": "fractionlines", "dens": [3, 9], "to": 1, "marks": ["6/9"]}],
        [{"k": "fractionstrips", "dens": [1, 4, 8, 16], "line": "12/16"}, {"k": "fractionbar", "den": 16, "shaded": 12}, {"k": "fractionlines", "dens": [4, 8, 16], "to": 1, "marks": ["12/16"]}],
        [{"k": "fractionstrips", "dens": [1, 2, 10], "line": "5/10"}, {"k": "fractionbar", "den": 10, "shaded": 5}, {"k": "fractionlines", "dens": [2, 10], "to": 1, "marks": ["5/10"]}],
    ],
    "wedo": [
        [{"k": "fractionstrips", "dens": [1, 2, 8], "line": "4/8"}, {"k": "fractionbar", "den": 8, "shaded": 4}, {"k": "fractionlines", "dens": [2, 8], "to": 1, "marks": ["4/8"]}],
        [{"k": "fractionstrips", "dens": [1, 5, 10], "line": "6/10"}, {"k": "fractionbar", "den": 10, "shaded": 6}, {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["6/10"]}],
        [{"k": "fractionstrips", "dens": [1, 7, 42], "line": "30/42"}, {"k": "fractionbar", "den": 42, "shaded": 30}, {"k": "fractionlines", "dens": [7, 42], "to": 1, "marks": ["30/42"]}],
        [{"k": "fractionstrips", "dens": [1, 8, 40], "line": "35/40"}, {"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionlines", "dens": [8, 40], "to": 1, "marks": ["35/40"]}],
    ],
    "youdo": [
        [{"k": "fractionstrips", "dens": [1, 2, 4], "line": "2/4"}, {"k": "fractionbar", "den": 4, "shaded": 2}, {"k": "fractionlines", "dens": [2, 4], "to": 1, "marks": ["2/4"]}],
        [{"k": "fractionstrips", "dens": [1, 3, 9], "line": "3/9"}, {"k": "fractionbar", "den": 9, "shaded": 3}, {"k": "fractionlines", "dens": [3, 9], "to": 1, "marks": ["3/9"]}],
        [{"k": "fractionstrips", "dens": [1, 5, 10], "line": "4/10"}, {"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "fractionlines", "dens": [5, 10], "to": 1, "marks": ["4/10"]}],
        [{"k": "fractionstrips", "dens": [1, 3, 15], "line": "10/15"}, {"k": "fractionbar", "den": 15, "shaded": 10}, {"k": "fractionlines", "dens": [3, 15], "to": 1, "marks": ["10/15"]}],
        [{"k": "fractionstrips", "dens": [1, 4, 24], "line": "18/24"}, {"k": "fractionbar", "den": 24, "shaded": 18}, {"k": "fractionlines", "dens": [4, 24], "to": 1, "marks": ["18/24"]}],
        [{"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?", "answer": "3/4"}]}],
        [{"k": "fractionstrips", "dens": [1, 8, 9], "shade": {"9": 5, "8": 6}}, {"k": "fractionbar", "den": 9, "shaded": 5}, {"k": "fractionlines", "dens": [8, 9]}],
        [{"k": "fractionstrips", "dens": [1, 5, 10, 15], "line": "2/5"}, {"k": "fractionbar", "den": 10, "shaded": 4}, {"k": "fractionlines", "dens": [5, 10, 15], "to": 1, "marks": ["2/5"]}],
    ],
    "exit": [
        [{"k": "fractionstrips", "dens": [1, 4, 12], "line": "9/12"}, {"k": "fractionbar", "den": 12, "shaded": 9}, {"k": "fractionlines", "dens": [4, 12], "to": 1, "marks": ["9/12"]}],
        [{"k": "fractionstrips", "dens": [1, 10], "line": "7/10"}, {"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "fractionlines", "dens": [10], "to": 1, "marks": ["7/10"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 5, "points": [[3, 2, "A"]]}, {"k": "gridmap", "cols": 6, "rows": 5, "start": [0, 0], "goal": [3, 2], "mode": "arrows", "coords": True}),
        ({"k": "counters", "n": 29, "rows": 29}, {"k": "array", "rows": 1, "cols": 29}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 4527}, {"k": "column", "op": "+", "a": "4,527", "b": "1,386"}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 4, 12], "line": "3/4"}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "array", "rows": 2, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "array", "rows": 2, "cols": 3}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 3, 9], "line": "6/9"}, {"k": "fractionbar", "den": 9, "shaded": 6}),
        ({"k": "fractionstrips", "dens": [1, 4, 16], "line": "12/16"}, {"k": "fractionbar", "den": 16, "shaded": 12}),
        ({"k": "fractionstrips", "dens": [1, 2, 10], "line": "5/10"}, {"k": "fractionbar", "den": 10, "shaded": 5}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 2, 8], "line": "4/8"}, {"k": "fractionbar", "den": 8, "shaded": 4}),
        ({"k": "fractionstrips", "dens": [1, 5, 10], "line": "6/10"}, {"k": "fractionbar", "den": 10, "shaded": 6}),
        ({"k": "fractionstrips", "dens": [1, 7, 42], "line": "30/42"}, {"k": "fractionbar", "den": 42, "shaded": 30}),
        ({"k": "fractionstrips", "dens": [1, 8, 40], "line": "35/40"}, {"k": "fractionbar", "den": 8, "shaded": 7}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 2, 4], "line": "2/4"}, {"k": "fractionbar", "den": 4, "shaded": 2}),
        ({"k": "fractionstrips", "dens": [1, 3, 9], "line": "3/9"}, {"k": "fractionbar", "den": 9, "shaded": 3}),
        ({"k": "fractionstrips", "dens": [1, 5, 10], "line": "4/10"}, {"k": "fractionbar", "den": 10, "shaded": 4}),
        ({"k": "fractionstrips", "dens": [1, 3, 15], "line": "10/15"}, {"k": "fractionbar", "den": 15, "shaded": 10}),
        ({"k": "fractionstrips", "dens": [1, 4, 24], "line": "18/24"}, {"k": "fractionbar", "den": 24, "shaded": 18}),
        ({"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "fractionstrips", "dens": [1, 8, 9], "shade": {"9": 5, "8": 6}}, {"k": "fractionbar", "den": 9, "shaded": 5}),
        ({"k": "fractionstrips", "dens": [1, 5, 10, 15], "line": "2/5"}, {"k": "fractionbar", "den": 10, "shaded": 4}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 4, 12], "line": "9/12"}, {"k": "fractionbar", "den": 12, "shaded": 9}),
        ({"k": "fractionstrips", "dens": [1, 10], "line": "7/10"}, {"k": "fractionbar", "den": 10, "shaded": 7}),
    ],
})
