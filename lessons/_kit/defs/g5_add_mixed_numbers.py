"""G5 · Add mixed numbers. WRM Y6 Autumn Block 3 (Fractions A) Step 7.
Sources: the step's Guide D teaching guide, teaching slides (add the wholes, then the parts in a common denominator;
19/15 = 1 4/15 carried as a whole; Amir breaks apart and Wafa changes to improper fractions for 1 3/4 + 3 2/5) and
worksheet. Denominators can be unrelated now (lowest common multiple). Pictures are our own: both mixed numbers as
bars cut into the common denominator; the working is wholes, parts, total. Year build yb33."""
from defs._yb33 import calc as _calc0, parts, W as WR
from defs._yb33 import (M, padd, n_add, n_gen, two_bars, work_add, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, mults)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

import re as _re
_padd0 = padd


def padd(a, b, bars_=False, **kw):
    """the last line of the working says "Total:", so it does not run on from the fraction line (5/6 = 3 5/6 is false)."""
    d = _padd0(a, b, bars_=bars_, **kw)
    r = _calc0(a, b, "+")
    s = xeq([("m", None, None, r["D"])] + (["=", ("m", None, None, r["D"])] if r["cross"] else []), fs=38)
    w, h = map(int, _re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups()); body = _re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    s = (f'<svg data-write="1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w + 92} {h}" width="{w + 92}" height="{h}">'
         '<text x="6" y="66.7" font-family="Andika, sans-serif" font-size="28" font-weight="700">Total:</text>'
         f'<g transform="translate(92,0)">{body}</g></svg>')
    A, B, D = parts(a), parts(b), r["D"]
    f = lambda p: (p[1], D) if p[2] == D else (None, D)
    work = WR(col(E(str(A[0]), "+", str(B[0]), "=", "box", fs=38), E(f(A), "+", f(B), "=", (None, D), fs=38), s, gap=4))
    d["svg"] = col(two_bars(a, b), work, gap=22) if bars_ else work
    return d


L = dict(
    id="G5_Add_mixed_numbers", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 5",
    title="Add mixed numbers",
    ican="I can add mixed numbers with different denominators.",
    ccss="5.NF.A.1",
    wrm="WRM Year 6 · Autumn Block 3 · Step 7",
    student_intro="In this lesson we will add mixed numbers: the wholes, then the parts.",
    warm4=[
        calc("9 × 4 =", "36", strand="Multiply", when="fluency"),
        calc("3/8 + 4/8 =", "7/8", strand="Add fractions", when="last week"),
        dict(q=f'Circle the greatest.{choices(["0.6", "0.06", "0.66"])}', a="0.66", slide="Circle the greatest: 0.6, 0.06, 0.66.",
             strand="Decimals", when="last month"),
        calc("36 × 24 =", "864", strand="Multiply", when="last term"),
    ],
    prereq=[
        dict(q=f'Write as a mixed number.<div class="vis">{E((19, 15), "=", ("m", None, None, 15), fs=46)}</div>', a="1 4/15",
             slide="Write 19/15 as a mixed number."),
        dict(q=f'Complete.<div class="vis">{E((2, 3), "=", (None, 12), fs=46)}</div>', a="8/12", slide="2/3 = ___/12"),
        calc("2/3 + 1/4 =", "11/12"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/3"), ("common multiple", "a number in both times tables: 6 is in the 2s and the 3s"),
               ("improper fraction", "the numerator is greater than the denominator: 19/15")],
        svg=col(two_bars(M(2, 1, 3), M(1, 1, 2)), E("2", "+", "1", "=", "3", fs=30), E((2, 6), "+", (3, 6), "=", (5, 6), fs=30),
                E(M(2, 1, 3), "+", M(1, 1, 2), "=", M(3, 5, 6), fs=30), gap=6),
        rule="Add the wholes. Change the parts to a common denominator and add them. If the parts make more than 1, carry 1 whole.",
        stem="I add the wholes: ___. I add the parts: ___. The total is ___.",
    ),
    ido=[
        padd(M(2, 1, 3), M(1, 1, 2), bars_=True),
        padd(M(1, 3, 4), M(3, 2, 5)),
        padd(M(3, 5, 6), M(2, 1, 4)),
    ],
    wedo=[
        padd(M(1, 1, 2), M(2, 1, 5), bars_=True),
        padd(M(2, 1, 4), M(1, 1, 3)),
        dict(prompt="Majid says 2 2/3 + 1 3/4 = 3 17/12. Is Majid finished?", svg=E(M(3, 17, 12), "=", ("m", None, None, 12), fs=44),
             work=choices(["Yes", "No"]), a="No. 17/12 = 1 5/12, so 3 17/12 = 4 5/12."),
        padd(M(4, 3, 5), M(1, 1, 2)),
    ],
    youdo=[
        padd(M(1, 1, 4), M(2, 1, 3), stars=1),
        padd(M(3, 1, 2), M(1, 1, 3), stars=1),
        dict(stars=1, prompt="Find 1 1/2 + 2 1/4. Circle the answer.", svg=E(M(1, 1, 2), "+", M(2, 1, 4), "=", "?", fs=44),
             work=choices(["3 3/4", "3 2/6", "3 2/4"]), a="3 3/4"),
        padd(M(2, 3, 4), M(1, 2, 3), stars=2),
        padd(M(5, 4, 5), M(2, 1, 3), stars=2),
        padd(M(1, 3, 4), M(2, 1, 3), stars=2, prompt="Ali walks 1 3/4 km to school. Then he walks 2 1/3 km to the park. Find the total distance."),
        dict(stars=3, prompt="A triangle has sides 2 1/2 cm, 1 2/3 cm and 3 1/4 cm. Find the perimeter.", **WORK,
             svg=E(("m", None, None, 12), "cm", fs=34), a="2 6/12 + 1 8/12 + 3 3/12 = 6 17/12 = 7 5/12 cm"),
        dict(stars=3, prompt="Find the missing mixed number.", svg=E(M(1, 2, 5), "+", ("m", None, None, 10), "=", M(4, 1, 2), fs=44),
             a="3 1/10 (2/5 = 4/10, 1/2 = 5/10; 1 + 3 = 4; 4/10 + 1/10 = 5/10)"),
    ],
    exit=[
        padd(M(2, 2, 3), M(1, 1, 6)),
        padd(M(7, 5, 8), M(1, 2, 3)),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 3 · Step 7 · Add mixed numbers"
L["guide_url"] = gurl("G5", 3, 7)
L["guide"] = guide(
    one="Add the wholes, then the parts in a common denominator, and carry a whole when the parts make more than 1: “Wholes with wholes, parts with parts, and if the parts make a whole, carry it.”",
    dnm="a fraction part over 1 (19/15) is not a finished answer: 5 19/15 = 6 4/15. Change BOTH fraction parts when the denominators are not related.",
    model="Bars of both mixed numbers cut into the common denominator; the working has 3 lines: wholes, parts, total.",
    avoid="Leaving an improper fraction part. Adding the denominators. Always changing to improper fractions (big numbers).",
    strands=["multiply facts (fluency)", "add fractions (last week)", "decimals (last month)", "multiply 2 digits (last term)"],
    checks=["19/15 = 1 4/15.", "2/3 = 8/12.", "2/3 + 1/4 = 11/12."],
    gate="if improper to mixed is not secure, run the instructional assistant pre-teach (mixed and improper on strips) before adding.",
    vocab=[("mixed number", "a whole number and a fraction"), ("common multiple", "a number in both times tables"), ("improper fraction", "numerator greater than the denominator")],
    words=["“Add the wholes. Then the parts.”", "“What number do both denominators go into?”", "“Do the parts make more than 1 whole?”",
           "“Which method is easier here?”"],
    routine="Line 1 wholes, line 2 parts, line 3 total, then check: more than 1? Choral, partner, alone.",
    route=["2 1/3 + 1 1/2 on bars: 3 wholes; 2/6 + 3/6 = 5/6; 3 5/6.", "1 3/4 + 3 2/5: 4 wholes; 15/20 + 8/20 = 23/20 = 1 3/20; 5 3/20.",
           "3 5/6 + 2 1/4: 5 wholes; 10/12 + 3/12 = 13/12 = 1 1/12; 6 1/12."],
    ido_watch=["<b>Leaving 4 23/20</b>: “Is 23/20 more than 1? Carry it.”", "<b>Changing only one part</b>: “Both parts must be twentieths.”"],
    talk="Partner A adds the wholes, partner B the parts; then together check “more than 1?”. Stem: “I add the wholes: ___.”",
    wedo_watch=["<b>Agreeing with Majid</b>: “Is 17/12 less than 1?”", "<b>Adding the denominators</b>: “Are the parts the same size?”"],
    stuck="Forced choice: “Do the parts make more than 1 whole: yes or no?” Then ring a whole on the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts, fraction strips and the Mixed numbers tool ready.",
    skip="Protect: add with no carry. Leave the perimeter and missing number (★★★) for later.",
    exits=["2 2/3 + 1 1/6 = 3 + 4/6 + 1/6 = 3 5/6. Shows: common denominator on the parts, then adds.",
           "7 5/8 + 1 2/3 = 8 + 15/24 + 16/24 = 8 31/24 = 9 7/24. Shows: carries a fraction over 1 whole."],
    show="Show Amir (break apart) and Wafa (improper: 7/4 + 17/5) for 1 3/4 + 3 2/5: “What is the same? Which do you prefer?” (Both 5 3/20.)",
    stems="“I add the wholes: ___. I add the parts: ___.” · “The parts make more than 1, so I carry ___.”",
    support="Multiplication chart, fraction strips (several wholes), the Mixed numbers tool, mini whiteboards.",
)
L["warm_guide"] = warm_guide(["multiply facts", "add fractions", "decimals", "multiply 2 digits"],
                             "Give a multiplication chart for box 1, fraction strips for box 2, a place value chart for box 3 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add mixed numbers: the wholes, then the parts.",
    point="2 1/3 + 1 1/2: the wholes make 3. Thirds and halves are different sizes, so cut both into sixths: 2/6 + 3/6 = 5/6. Total 3 5/6.",
    ell="Pre-teach mixed number, common multiple, improper fraction. Point to the full bars (“wholes”) and the part bars (“parts”). Frame: “I add the wholes: ___.”",
    student="“2 + 1 = 3. 2/6 + 3/6 = 5/6. The total is 3 5/6.” Choral, partner, alone.",
    tier2="Fraction strips: build both mixed numbers, line up the wholes, then lay the parts on a sixths strip.",
    watch="Students who write 3 2/5 (added the parts' tops and bottoms). Response: “Are thirds and halves the same size?”")

finish(L, {
    "prereq": [
        n_gen("We write 19/15 as a mixed number.", "15 fifteenths make 1 whole. 19 − 15 = 4, so 19/15 = 1 4/15.",
              ["15/15 = 1 whole.", "19 − 15 = 4.", "Write 1 4/15."], "Frame: “19/15 = ___ whole and ___ fifteenths.”",
              "Strips: 19 fifteenths, ring 15 of them.", "Writing 4/15. Response: “Where is the whole?”", [tools_fb(15, 19, 2)], you=False,
              stuck="Gate: if this is not secure, run the instructional assistant pre-teach first."),
        n_gen("We change 2/3 to twelfths.", "3 × 4 = 12, so × 4 top and bottom: 8/12.", ["3 × 4 = 12.", "2 × 4 = 8.", "Write 8/12."],
              "Frame: “× 4 top and bottom.”", "Strips: twelfths under 2/3.", "Writing 2/12. Response: “Top and bottom both × 4.”", [tools_fl([3, 12])], you=False),
        n_gen("We find 2/3 + 1/4.", "3 and 4 both go into 12: 8/12 + 3/12 = 11/12.", ["3 and 4 both go into 12.", "8/12 + 3/12.", "Write 11/12."],
              "Frame: “3 and 4 both go into ___.”", "Strips in twelfths.", "Writing 3/7. Response: “Same-size parts first.”", [tools_fl([3, 4, 12])], you=False),
    ],
    "ido": [
        n_add(M(2, 1, 3), M(1, 1, 2), you=False, say="“2 and 1 make 3 wholes. Thirds and halves: change both to sixths.”", student="“2/6 + 3/6 = 5/6. 3 5/6.”"),
        n_add(M(1, 3, 4), M(3, 2, 5), you=False, say="“4s and 5s meet at 20.”", student="“15/20 + 8/20 = 23/20 = 1 3/20. 5 3/20.”"),
        n_add(M(3, 5, 6), M(2, 1, 4), you=False, say="“6s and 4s meet at 12.”", student="“10/12 + 3/12 = 13/12 = 1 1/12. 6 1/12.”"),
    ],
    "wedo": [
        n_add(M(1, 1, 2), M(2, 1, 5), you=False),
        n_add(M(2, 1, 4), M(1, 1, 3), you=False),
        n_gen("We check if Majid is finished.", "17/12 is more than 1: 17/12 = 1 5/12. 3 + 1 5/12 = 4 5/12. Majid is not finished.",
              ["Is 17/12 more than 1? Yes.", "17/12 = 1 5/12.", "3 + 1 = 4: write 4 5/12.", "Circle No."], "Frame: “Majid is not finished because ___.”",
              "Mixed numbers tool: 17 twelfths, ring 12.", "Circling Yes. Response: “Is 17/12 less than 1 whole?”", [tools_mx(4, 5, 12)], you=False),
        n_add(M(4, 3, 5), M(1, 1, 2), you=False),
    ],
    "youdo": [
        n_add(M(1, 1, 4), M(2, 1, 3)),
        n_add(M(3, 1, 2), M(1, 1, 3)),
        n_gen("We find 1 1/2 + 2 1/4 and circle the answer.", "Wholes 1 + 2 = 3. 1/2 = 2/4, so 2/4 + 1/4 = 3/4. Total 3 3/4.",
              ["Wholes: 1 + 2 = 3.", "1/2 = 2/4.", "2/4 + 1/4 = 3/4.", "Circle 3 3/4."], "Frame: “I add the wholes. Then the parts.”",
              "Strips in quarters.", "Circling 3 2/6 (added tops and bottoms). Response: “Are halves and quarters the same size?”",
              [tools_mx(3, 3, 4)], tell="“Same-size parts first.”"),
        n_add(M(2, 3, 4), M(1, 2, 3)),
        n_add(M(5, 4, 5), M(2, 1, 3)),
        n_add(M(1, 3, 4), M(2, 1, 3), intro="We find the total distance Ali walks.", ell="Frame: “Ali walks ___ km in all.” Point to “total”: add."),
        n_gen("We find the perimeter of the triangle.", "Add 3 mixed numbers: wholes 2 + 1 + 3 = 6; parts in twelfths 6/12 + 8/12 + 3/12 = 17/12 = 1 5/12. Perimeter 7 5/12 cm. The grid holds the steps.",
              ["Wholes: 2 + 1 + 3 = 6.", "Change: 1/2 = 6/12, 2/3 = 8/12, 1/4 = 3/12.", "Parts: 6 + 8 + 3 = 17: 17/12 = 1 5/12.", "Write 7 5/12 cm."],
              "Frame: “The perimeter is ___ cm.” Point to the 3 sides.", "Strips in twelfths for the 3 parts.",
              "Adding only 2 sides. Response: “How many sides? Add all 3.”", [tools_fl([2, 3, 4, 12])],
              tell="“Perimeter: add all the sides. Use twelfths.”", reveals="Multi-step: 3 addends with a carry."),
        n_gen("We find the missing mixed number.", "Wholes: 1 + ___ = 4, so 3. Parts in tenths: 4/10 + ___ = 5/10, so 1/10. Missing 3 1/10.",
              ["2/5 = 4/10. 1/2 = 5/10.", "Wholes: 1 + 3 = 4.", "Parts: 4/10 + 1/10 = 5/10.", "Write 3 1/10."], "Frame: “1 + ___ = 4. 4 + ___ = 5.”",
              "Strips in tenths: count on from 4/10 to 5/10.", "Adding (5 9/10). Response: “What do we add to get 4 1/2?”", [tools_mx(4, 5, 10)],
              tell="“Work back: wholes, then parts.”", reveals="Works back from the total."),
    ],
    "exit": [
        n_add(M(2, 2, 3), M(1, 1, 6), you=False, reveals="Common denominator on the parts, then adds: 3 5/6."),
        n_add(M(7, 5, 8), M(1, 2, 3), you=False, reveals="Carries a fraction over 1 whole: 9 7/24."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0
from math import lcm as _lcm


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _ms(a, b):
    """support for mixed a + b: whole strips and part strips, bars cut into the common denominator, carry a whole."""
    _, w1, n1, d1 = a; _, w2, n2, d2 = b
    D = _lcm(d1, d2); x, y = n1 * D // d1, n2 * D // d2; s = x + y; W = w1 + w2 + s // D; r = s % D
    tot = f"{W} {r}/{D}" if r else f"{W}"
    carry = f" {s}/{D} is more than 1: ring {D} parts as 1 whole." if s > D else ""
    return _sup([f"Build {w1} {n1}/{d1} and {w2} {n2}/{d2} with whole strips and fraction strips.", f"Put the whole strips together: {w1 + w2}.",
                 f"Lay {D}-part strips under the parts: {x} + {y} = {s} parts.{carry}", f"Read the total: {tot}."],
                [f"Draw {w1 + w2} whole bars, then the 2 part bars cut into {D}.", f"Shade {x} and {y} parts.", "Wholes, parts, total: 3 lines."],
                "“Wholes with wholes, parts with parts. The parts must be the same size.”",
                [tools_mx(w1 + w2 + (1 if s > D else 0), r if s > D else s, D) if D <= 12 else tools_fb(D, s, 2),
                 tools_fl([d1, d2, D] if D <= 12 else [d1, d2], to=2 if s > D else 1)])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd0(support=s_)


_add_support(L, {
    "prereq": [
        _sup(["Lay 19 fifteenth strips.", "Ring 15 of them: 1 whole.", "4 are left: 1 4/15."], ["Draw 2 bars cut in 15. Shade 15, then 4.", "1 full bar and 4 parts."],
             "“15 fifteenths make 1 whole.”", [tools_fb(15, 19, 2)]),
        _sup(["Lay 2/3 with strips.", "Lay twelfths under it until they match: 8."], ["Draw a bar in 3, shade 2.", "Cut each third into 4: 8 of 12."],
             "“Each third is 4 twelfths.”", [tools_fl([3, 12], marks=["2/3", "8/12"])]),
        _sup(["Lay 2/3 and 1/4 strips.", "Lay twelfths under each: 8 and 3.", "Count: 11 twelfths."], ["Draw bars in 3 and in 4. Cut both into 12.", "Shade 8 + 3 = 11."],
             "“Make the parts the same size: twelfths.”", [tools_fl([3, 4, 12]), tools_fb(12, 11)]),
    ],
    "ido": [_ms(M(2, 1, 3), M(1, 1, 2)), _ms(M(1, 3, 4), M(3, 2, 5)), _ms(M(3, 5, 6), M(2, 1, 4))],
    "wedo": [
        _ms(M(1, 1, 2), M(2, 1, 5)), _ms(M(2, 1, 4), M(1, 1, 3)),
        _sup(["Lay 3 whole strips and 17 twelfth strips.", "Ring 12 twelfths: 1 more whole.", "Count: 4 wholes and 5 twelfths."],
             ["Draw 3 whole bars and 2 bars in 12 with 17 shaded.", "The first 12 make a whole bar: 4 5/12."],
             "“A part over 1 is not finished. Make the whole.”", [tools_mx(4, 5, 12)]),
        _ms(M(4, 3, 5), M(1, 1, 2)),
    ],
    "youdo": [
        _ms(M(1, 1, 4), M(2, 1, 3)), _ms(M(3, 1, 2), M(1, 1, 3)), _ms(M(1, 1, 2), M(2, 1, 4)),
        _ms(M(2, 3, 4), M(1, 2, 3)), _ms(M(5, 4, 5), M(2, 1, 3)), _ms(M(1, 3, 4), M(2, 1, 3)),
        _sup(["Cut 3 paper strips 2 1/2, 1 2/3 and 3 1/4 units long (1 unit = 12 squares).", "Lay them end to end: 6 wholes.", "Count the twelfths: 6 + 8 + 3 = 17 = 1 5/12."],
             ["Draw the triangle and label each side.", "Line 1: wholes 6. Line 2: parts 17/12 = 1 5/12. Line 3: 7 5/12 cm."],
             "“Perimeter is all the way around: add the 3 sides.”", [tools_fl([2, 3, 4, 12], to=2), tools_fb(12, 17, 2)]),
        _sup(["Build 1 2/5 with strips. Count on to 4 1/2.", "Wholes: 1 to 4 is 3.", "Parts in tenths: 4/10 to 5/10 is 1/10."],
             ["Number line 1 to 5 in tenths. Mark 1 4/10 and 4 5/10.", "Jump 3 wholes, then 1 tenth."],
             "“Work back: what do we add to 1 2/5 to make 4 1/2?”", [{"k": "numberline", "from": 1, "to": 5, "den": 10, "marks": ["1 4/10", "4 5/10"], "jumps": [["1 4/10", "4 4/10", "+3"], ["4 4/10", "4 5/10", "+1/10"]]}, tools_mx(4, 5, 10)]),
    ],
    "exit": [_ms(M(2, 2, 3), M(1, 1, 6)), _ms(M(7, 5, 8), M(1, 2, 3))],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 9 × 4.", steps=["Find 10 × 4 = 40.", "Take away 1 four: 36.", "Write 36."],
         point="9 × 4 is 9 groups of 4: 1 group less than 10 groups.", ell="Frame: “9 times 4 is 36.”",
         tier2="Multiplication chart: read down the 9s column to 4.", watch="Writing 32 or 40. Response: “10 fours take away 1 four.”",
         tools=[{"k": "multchart", "col": 9, "row": 4}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}],
         support=_sup(["Make 4 rows of 9 counters.", "Count in 9s: 9, 18, 27, 36."], ["Draw a 4 by 9 array.", "Each row is 9: 36 in all."],
                      "“4 nines are the same as 9 fours.”", [{"k": "array", "rows": 4, "cols": 9, "showTotal": True}])),
    _gd0(intro="In this box we add 3/8 + 4/8.", steps=["Both are eighths.", "3 + 4 = 7.", "Write 7/8."],
         point="The parts are the same size, so we count them: 3 eighths and 4 eighths make 7 eighths.", ell="Frame: “3 eighths and 4 eighths make 7 eighths.”",
         tier2="Fraction strips in eighths.", watch="Writing 7/16. Response: “Are the parts still eighths?”",
         tools=[{"k": "fractionbar", "den": 8, "shaded": 7}],
         support=_sup(["Lay 3 eighth strips and 4 more.", "Count: 7 eighths."], ["Draw a bar in 8. Shade 3 in one color, 4 in another.", "7 of 8 parts are shaded."],
                      "“The denominator names the part. It stays 8.”", [{"k": "fractionbar", "den": 8, "shaded": 7}])),
    _gd0(intro="In this box we find the greatest of 0.6, 0.06 and 0.66.", steps=["Line up the decimal points.", "Compare the tenths: 6, 0, 6.", "Compare the hundredths of 0.6 and 0.66: 0 and 6. Circle 0.66."],
         point="Compare the biggest place first. 0.66 is 6 tenths and 6 hundredths, more than 0.60.", ell="Frame: “0.66 is the greatest.”",
         tier2="Decimal grid: shade each number.", watch="Circling 0.06 or 0.6. Response: “Write 0.6 as 0.60. Compare.”",
         tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.66"}, {"k": "decimalgrid", "shaded": 66}],
         support=_sup(["Build 0.60, 0.06 and 0.66 with counters, point under point.", "Count the tenths, then the hundredths."],
                      ["Decimal grids: shade 60, 6 and 66 squares.", "66 squares is the most."], "“Compare the tenths first.”",
                      [{"k": "decimalgrid", "shaded": 60, "shaded2": 6}])),
    _gd0(intro="In this box we multiply 36 × 24.", steps=["36 × 4 = 144.", "36 × 20 = 720.", "144 + 720 = 864."],
         point="Split 24 into 20 and 4. Multiply 36 by each part, then add.", ell="Frame: “36 × 20 = 720. 36 × 4 = 144.”",
         tier2="Area model: 30 + 6 by 20 + 4.", watch="Writing 216 (forgot the 20). Response: “24 is 20 and 4. Multiply by both.”",
         tools=[{"k": "column", "op": "x", "a": 36, "b": 24}],
         support=_sup(["Draw a 36 by 24 rectangle on grid paper.", "Split it into 30 and 6 by 20 and 4: 600, 120, 80, 24.", "Add: 864."],
                      ["Area model with 4 boxes: 600, 120, 80, 24.", "600 + 120 + 80 + 24 = 864."], "“Split the numbers. Multiply each part. Add.”",
                      [{"k": "grid", "cols": 36, "rows": 24}, {"k": "column", "op": "x", "a": 36, "b": 24}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# mixedfrac fractionlines fractionstrips fractionbar numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 9, "row": 4}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 9, "split": [[4], [5, 4]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 7}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "7/8", "show": "?", "answer": "7/8"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.66"}, {"k": "decimalgrid", "shaded": 66}, {"k": "numberline", "from": 0.6, "to": 0.7, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [0.66]}],
        [{"k": "column", "op": "x", "a": 36, "b": 24}, {"k": "grid", "cols": 36, "rows": 24}, {"k": "pvchart", "digits": "36", "cols": ["T", "O"]}],
    ],
    "prereq": [
        [{"k": "mixedfrac", "num": 19, "den": 15}, {"k": "fractionstrips", "dens": [1, 15]}, {"k": "fractionbar", "den": 15, "shaded": 19, "bars": 2}],
        [{"k": "fractionlines", "dens": [3, 12], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 12]}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}],
        [{"k": "fractionlines", "dens": [3, 4, 12], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 11}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [2, 3], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 3]}],
        [{"k": "mixedfrac", "num": 103, "den": 20}, {"k": "fractionlines", "dens": [4, 5], "to": 1}, {"k": "fractionstrips", "dens": [1, 4, 5]}],
        [{"k": "mixedfrac", "whole": 6, "num": 1, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [4, 6], "to": 1}, {"k": "fractionstrips", "dens": [1, 4, 6]}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 10, "shape": "square"}, {"k": "fractionlines", "dens": [2, 5], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 5]}],
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4]}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 12, "shape": "square"}, {"k": "fractionstrips", "dens": [1, 12]}, {"k": "fractionbar", "den": 12, "shaded": 53, "bars": 5}],
        [{"k": "mixedfrac", "whole": 6, "num": 1, "den": 10, "shape": "square"}, {"k": "fractionlines", "dens": [2, 5], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 5]}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 3, "num": 7, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4]}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [2, 3], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 3]}],
        [{"k": "mixedfrac", "whole": 3, "num": 3, "den": 4, "shape": "square"}, {"k": "fractionlines", "dens": [2, 4], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 4]}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4]}],
        [{"k": "mixedfrac", "num": 122, "den": 15}, {"k": "fractionlines", "dens": [3, 5], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 5]}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 12, "shape": "square"}, {"k": "fractionlines", "dens": [3, 4], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 4]}],
        [{"k": "mixedfrac", "num": 17, "den": 12}, {"k": "fractionlines", "dens": [2, 3, 4, 12], "to": 1}, {"k": "fractionstrips", "dens": [1, 2, 3, 4]}],
        [{"k": "mixedfrac", "whole": 4, "num": 5, "den": 10, "shape": "square"}, {"k": "fractionstrips", "dens": [1, 10]}, {"k": "fractionbar", "den": 10, "shaded": 45, "bars": 5}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 3, "num": 5, "den": 6, "shape": "square"}, {"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 6]}],
        [{"k": "mixedfrac", "num": 223, "den": 24}, {"k": "fractionlines", "dens": [3, 8], "to": 1}, {"k": "fractionstrips", "dens": [1, 3, 8]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 36, "rows": 9}, {"k": "array", "rows": 4, "cols": 9, "showTotal": True}),
        ({"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 7}}, {"k": "fractionbar", "den": 8, "shaded": 7}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.66"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 6}),
        ({"k": "grid", "cols": 36, "rows": 24}, {"k": "areamodel", "a": 36, "b": 24, "split": "place"}),
    ],
    "prereq": [
        ({"k": "fractionstrips", "dens": [1, 15]}, {"k": "fractionbar", "den": 15, "shaded": 19, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 3, 12], "line": "2/3"}, {"k": "fractionbar", "den": 3, "shaded": 2, "bars": 1}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 11}),
    ],
    "ido": [
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 4, 5]}, {"k": "fractionbar", "den": 20, "shaded": 23, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 4, 6, 12]}, {"k": "fractionbar", "den": 12, "shaded": 73, "bars": 7}),
    ],
    "wedo": [
        ({"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 37, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 43, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 12]}, {"k": "fractionbar", "den": 12, "shaded": 53, "bars": 5}),
        ({"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 61, "bars": 7}),
    ],
    "youdo": [
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 43, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 2, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 29, "bars": 5}),
        ({"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "fractionbar", "den": 4, "shaded": 15, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 53, "bars": 5}),
        ({"k": "fractionstrips", "dens": [1, 3, 5]}, {"k": "fractionbar", "den": 15, "shaded": 17, "bars": 2}),
        ({"k": "fractionstrips", "dens": [1, 3, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 49, "bars": 5}),
        ({"k": "paperfold", "shape": "strip", "parts": 12}, {"k": "fractionlines", "dens": [2, 3, 4, 12], "to": 2}),
        ({"k": "fractionstrips", "dens": [1, 10]}, {"k": "numberline", "from": 1, "to": 5, "den": 10, "marks": ["1 4/10", "4 5/10"], "jumps": [["1 4/10", "4 4/10", "+3"], ["4 4/10", "4 5/10", "+1/10"]]}),
    ],
    "exit": [
        ({"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 23, "bars": 4}),
        ({"k": "fractionstrips", "dens": [1, 3, 8]}, {"k": "fractionbar", "den": 24, "shaded": 31, "bars": 2}),
    ],
})
