"""G4 · Add fractions with total greater than 1. WRM Y5 Autumn Block 4 (Fractions A) Step 11.
Sources: the step's Guide D teaching guide, teaching slides (2/3 + 5/6 on bars that pass 1 whole, 3/4 + 5/12,
3/5 + 1/2 + 6/10, Annie's 11/20 + 4/5 km) and worksheet (bars, additions, tins, missing numerators).
One denominator is a multiple of the other; the total passes 1, so the improper answer is also written as a mixed number.
Pictures are our own: fraction bars of the same length; the total runs into a second whole bar."""
from defs._yb17 import (WORK, BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, fbars, R, col, C1, C2,
                        addbars, scale, n_add, n_gen, tools_fb, tools_fl, tools_imp, tools_mx, stack, MC, eqa, markall, vis, padd, times_bars)
import svg as _s

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Add_fractions_with_total_greater_than_1", warm_h=30, check_h=48,
    tools=["fractionbar", "mixedfrac", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Add fractions with total greater than 1",
    ican="I can add fractions and write a total greater than 1 as a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 11",
    student_intro="In this lesson we will add fractions with a total greater than 1.",
    warm4=[
        dict(q='<p class="big">54 ÷ 6 =</p>', a="9", slide="54 ÷ 6 = ___", strand="Divide", when="fluency", calc=True),
        dict(q=f'Round 4,682 to the nearest 100.<div class="vis">{_s.round_line(4600, 4700, 4682, w=380)}</div><p class="frame">{BOX}</p>',
             a="4,700", slide="Round 4,682 to the nearest 100.", strand="Place value", when="last term"),
        dict(q=f'Sara has 3 times as many pens as Ali. Find how many pens Sara has.<div class="vis">{times_bars("Ali", 4, "Sara", 3)}</div><p class="frame">{BOX}</p>',
             a="12", slide="Ali has 4 pens. Sara has 3 times as many. How many pens does Sara have?", strand="Multiply", when="last month"),
        dict(q='<p class="big">23 × 4 =</p>', a="92", slide="23 × 4 = ___", strand="Multiply", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find 3/4 + 1/12.<div class="vis">{E((3, 4), "+", (1, 12), "=", (None, 12), fs=40)}</div>', a="10/12", slide="3/4 + 1/12 = ___"),
        dict(q=f'Write 9/6 as a mixed number.<div class="vis">{fbars([R(6, 9, nb=2, lab=(9, 6))], unit=200, h=40, fs=28)}</div><div class="vis">{E(("m", None, None, 6), fs=40)}</div>',
             a="1 3/6", slide="Write 9/6 as a mixed number."),
        dict(q=f'Complete.<div class="vis">{scale(2, 3, 2, n2=None)}</div>', a="4/6", slide="Write 2/3 in sixths."),
    ],
    intro=dict(
        vocab=[("improper fraction", "the numerator is greater than the denominator: 9/6"),
               ("mixed number", "a whole number and a fraction: 1 3/6"), ("denominator", "the bottom number: the equal parts in 1 whole")],
        svg=stack(addbars((2, 3), (5, 6), lab_total=(9, 6), unit=220), E((2, 3), "+", (5, 6), "=", (4, 6), "+", (5, 6), "=", (9, 6), "=", ("m", 1, 3, 6), fs=28)),
        rule="Make the denominators the same. Add the numerators. If the total is greater than 1, write it as a mixed number.",
        stem="The total is greater than 1, so I write it as a mixed number: 1 and ___ more.",
    ),
    ido=[
        padd((2, 3), (5, 6), conv_line=True, a="4/6 + 5/6 = 9/6 = 1 3/6"),
        padd((3, 4), (7, 12), total=False, conv_line=True, a="9/12 + 7/12 = 16/12 = 1 4/12"),
        padd((11, 20), (4, 5), bars=scale(4, 5, 4, n2=None), a="4/5 = 16/20; 11/20 + 16/20 = 27/20 = 1 7/20"),
    ],
    wedo=[
        padd((1, 2), (3, 4), a="2/4 + 3/4 = 5/4 = 1 1/4"),
        padd((4, 5), (7, 10), total=False, a="8/10 + 7/10 = 15/10 = 1 5/10"),
        padd((7, 8), (1, 2), bars=scale(1, 2, 4, n2=None), a="1/2 = 4/8; 7/8 + 4/8 = 11/8 = 1 3/8"),
        dict(prompt="Tiny says 5/6 + 1/2 = 2 2/6. Circle Yes or No.", svg=addbars((5, 6), (1, 2), lab_total=None),
             work=choices(["Yes", "No"]), a="No. 5/6 + 3/6 = 8/6 = 1 2/6."),
    ],
    youdo=[
        padd((1, 2), (5, 8), stars=1, split=True, total=False, a="4/8 + 5/8 = 9/8 = 1 1/8"),
        padd((5, 6), (1, 3), stars=1, split=True, total=False, a="5/6 + 2/6 = 7/6 = 1 1/6"),
        padd((3, 5), (7, 10), stars=1, total=False, a="6/10 + 7/10 = 13/10 = 1 3/10"),
        padd((5, 6), (5, 12), stars=2, bars=False, a="10/12 + 5/12 = 15/12 = 1 3/12"),
        padd((7, 9), (2, 3), stars=2, bars=False, a="7/9 + 6/9 = 13/9 = 1 4/9"),
        padd((3, 4), (5, 8), stars=2, bars=False, prompt="Ali walks 3/4 km. Then Ali walks 5/8 km. Find how far Ali walks.",
             a="6/8 + 5/8 = 11/8 = 1 3/8 km"),
        dict(stars=3, prompt="Find 3/5 + 1/2 + 6/10.", **WORK, svg=col(E((3, 5), "+", (1, 2), "+", (6, 10), fs=40),
                                                                E("=", (None, 10), "+", (None, 10), "+", (None, 10), fs=40),
                                                                E("=", (None, 10), "=", ("m", None, None, 10), fs=40), gap=4),
             a="6/10 + 5/10 + 6/10 = 17/10 = 1 7/10"),
        dict(stars=3, prompt="Find the missing numerator.", svg=E((2, 3), "+", (None, 9), "=", ("m", 1, 2, 9), fs=48),
             a="5 (2/3 = 6/9; 6/9 + 5/9 = 11/9 = 1 2/9)"),
    ],
    exit=[
        padd((3, 4), (5, 12), bars=False, a="9/12 + 5/12 = 14/12 = 1 2/12"),
        padd((4, 5), (7, 20), bars=False, a="16/20 + 7/20 = 23/20 = 1 3/20"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 11 · Add fractions with total greater than 1"
L["guide_url"] = "https://drive.google.com/file/d/1Irw0m6Y6fzGtub1Ry4bCC8nigoFxw2xY/view"
L["guide"] = guide(
    one="Make the denominators the same, add the numerators, and when the total is greater than 1 write it as a mixed number: “The total is greater than 1, so 9/6 = 1 3/6.”",
    dnm="an answer with the numerator greater than the denominator is more than 1 whole. Count how many wholes, then the parts left: 9/6 = 1 3/6. Never add the denominators.",
    model="Fraction bars of the same length; the total runs into a second whole bar. Ring the full whole, then count the extra parts.",
    avoid="Leaving 9/6 without the mixed number; capping the total at 1 (6/6); finding a bigger denominator when one is already a multiple.",
    strands=["divide facts", "round to the nearest 100", "times as many", "multiply 2 digits by 1 digit"],
    checks=["Add within 1: 3/4 + 1/12 = 10/12.", "Improper to mixed: 9/6 = 1 3/6.", "Equivalent fractions: 2/3 = 4/6."],
    gate="if 9/6 = 1 3/6 is not secure, shade 9 sixths on two bars: ring 1 full bar, then count the sixths left.",
    vocab=[("improper fraction", "numerator greater than the denominator: 9/6"), ("mixed number", "a whole number and a fraction: 1 3/6"),
           ("denominator", "the bottom number: the equal parts in 1 whole")],
    words=["“Make the denominators the same first. Same as last lesson.”", "“Add the numerators. Is the total greater than 1?”",
           "“How many wholes are in 9/6? How many sixths are left?”", "“Write it as a mixed number.”"],
    routine="Same denominators, add the numerators, check: more than 1? Ring the whole, write the mixed number. Choral, partner, alone.",
    route=["2/3 + 5/6 on bars: the total fills 1 bar and 3 parts more.", "3/4 + 7/12: × 3 top and bottom, then 16/12 = 1 4/12.",
           "11/20 + 4/5 with × arrows only: 27/20 = 1 7/20."],
    ido_watch=["<b>Leaving 9/6</b>: “Numerator greater than denominator. How many wholes?”",
               "<b>Writing 6/6</b>: “The bar goes into a second whole. Count the extra parts.”"],
    talk="Partner A makes the denominators the same and adds, partner B writes the mixed number; then swap. Stem: “The total is greater than 1, so I write it as a mixed number.”",
    wedo_watch=["<b>Wrong number of wholes</b> (8/6 = 2 2/6): “How many sixths make 1 whole? Only 1 whole fits.”",
                "<b>Adding before changing</b>: “Are both in the same denominator yet?”"],
    stuck="Forced choice: “Is the total less than 1 or greater than 1?” Then ask how they know.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: change, add, write the mixed number. Leave the three fractions and the missing numerator for later.",
    exits=["3/4 + 5/12 = 9/12 + 5/12 = 14/12 = 1 2/12. Shows: changes, adds, writes the mixed number.",
           "4/5 + 7/20 = 16/20 + 7/20 = 23/20 = 1 3/20. Shows: × 4 top and bottom."],
    show="Show 2/5 + 9/10 = 13/10. “Is 13/10 greater than 1? Write it as a mixed number.” (4/10 + 9/10 = 13/10 = 1 3/10.)",
    stems="“The total is greater than 1, so I write it as a mixed number: 1 and ___ more.” · “I change ___ to ___.”",
    support="Fraction strips (two wholes), colored pencils, the Mixed numbers tool, multiplication chart.",
)
L["warm_guide"] = warm_guide(["divide facts", "round to the nearest 100", "times as many", "multiply 2 digits by 1 digit"],
                             "Give a multiplication chart for boxes 1 and 4. Read box 3 aloud and point to the bars.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add fractions with a total greater than 1.",
    point="6 sixths make 1 whole. 9/6 is 6 sixths and 3 sixths more, so 9/6 = 1 3/6. The bar runs past 1 whole.",
    ell="Pre-teach improper fraction, mixed number, denominator with the bars. Point to the full bar: “1 whole”. Frame: “___ = 1 ___.”",
    student="“4/6 + 5/6 = 9/6. 9/6 = 1 3/6.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 9 sixths in a row, ring 6 of them (1 whole), count the 3 left.",
    watch="Students who stop at 9/6. Response: “Is 9/6 more than 1 whole? How many wholes?”")

_NOTES = {
    "prereq": [
        n_add((3, 4), (1, 12), you=False, intro="We add 3/4 and 1/12."),
        n_gen("We write 9/6 as a mixed number.", "6 sixths make 1 whole. 9 − 6 = 3, so 9/6 = 1 3/6.",
              ["Ring 6 sixths: 1 whole.", "Count the sixths left: 3.", "Write 1 3/6."], "Frame: “9/6 = ___ whole and ___ sixths.”",
              "Count the shaded parts on the two bars.", "Writing 9/6 = 3/6. Response: “Where is the full bar? That is 1 whole.”",
              [tools_imp(9, 6)], you=False, stuck="Gate: if this is not secure, practice with the Mixed numbers tool first."),
        n_gen("We write 2/3 with denominator 6.", "3 × 2 = 6, so × 2 top and bottom: 2/3 = 4/6.", ["3 × 2 = 6.", "2 × 2 = 4.", "Write 4/6."],
              "Frame: “2/3 is ___ sixths.”", "Fold a strip in thirds, then each third in half.", "Writing 2/6. Response: “Same number top and bottom.”",
              [tools_fl([3, 6])], you=False),
    ],
    "ido": [
        n_add((2, 3), (5, 6), you=False, say="“The total fills 1 bar. 3 sixths go into the next bar.”", student="“9/6 = 1 3/6.”"),
        n_add((3, 4), (7, 12), you=False, say="“12 is a multiple of 4. × 3 top and bottom.”", student="“16/12 = 1 4/12.”"),
        n_add((11, 20), (4, 5), you=False, say="“5 × 4 = 20, so × 4 top and bottom.”", student="“27/20 = 1 7/20.”",
              tier2="Multiplication chart: column 5, down to 20. That is × 4.", tools=[MC(5, 4), tools_imp(27, 20)]),
    ],
    "wedo": [
        n_add((1, 2), (3, 4), you=False),
        n_add((4, 5), (7, 10), you=False),
        n_add((7, 8), (1, 2), you=False, tier2="Use the arrows: 2 × 4 = 8, so 1 × 4 = 4."),
        n_gen("We check what Tiny says.", "5/6 + 3/6 = 8/6. 6 sixths make 1 whole, 2 sixths are left: 1 2/6, not 2 2/6.",
              ["Change 1/2 to 3/6.", "5/6 + 3/6 = 8/6.", "8/6 = 1 2/6.", "Circle No."], "Frame: “I do not agree because ___.”",
              "Shade 8 sixths on two bars: only 1 bar is full.", "Agreeing with 2 wholes. Response: “How many full bars can you see?”",
              [tools_imp(8, 6), tools_fb(6, 8, 2)], you=False),
    ],
    "youdo": [
        n_add((1, 2), (5, 8)),
        n_add((5, 6), (1, 3)),
        n_add((3, 5), (7, 10)),
        n_add((5, 6), (5, 12), tell="“Only the sixths change. Check: more than 1?”"),
        n_add((7, 9), (2, 3), tell="“Change 2/3 to ninths first.”"),
        n_add((3, 4), (5, 8), intro="We find how far Ali walks.", tell="“Add the two distances. Write km.”",
              ell="Frame: “Ali walks ___ km.” Point to “then”: add."),
        n_gen("We add three fractions.", "Make all the denominators 10: 6/10 + 5/10 + 6/10 = 17/10 = 1 7/10.",
              ["Change 3/5 to 6/10.", "Change 1/2 to 5/10.", "Add: 6 + 5 + 6 = 17.", "Write 17/10 = 1 7/10."],
              "Frame: “All the denominators are ___.”", "Bars of 10: shade 6, 5 and 6 parts in turn.",
              "Changing only one fraction. Response: “Are all three in tenths now?”", [tools_fb(10, 17, 2), tools_imp(17, 10)],
              tell="“Change every fraction to tenths first.”", reveals="Adds three fractions with a total greater than 1."),
        n_gen("We find the missing numerator.", "1 2/9 = 11/9 and 2/3 = 6/9. 6 + ___ = 11, so the missing numerator is 5.",
              ["Change 2/3 to 6/9.", "Change 1 2/9 to 11/9.", "6 + ___ = 11.", "Write 5."], "Frame: “6 + ___ = 11.”",
              "Bars of 9: shade 6, then count on to 11 (1 full bar and 2 parts).", "Writing 2 (from 2/9). Response: “Change 1 2/9 to ninths first.”",
              [tools_mx(1, 2, 9), tools_fl([3, 9], to=2)], tell="“Change both to ninths first.”", reveals="Works back from a mixed number total."),
    ],
    "exit": [
        n_add((3, 4), (5, 12), you=False, reveals="Changes, adds, writes the mixed number."),
        n_add((4, 5), (7, 20), you=False, reveals="× 4 top and bottom, then writes the mixed number."),
    ],
}


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
import re as _re
from lessons import _gd
from defs._yb17 import conv, fs_, mixed


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _fa(a, b):
    """support card for a + b (related denominators): fraction strips, then bars."""
    D, x, y, f, which = conv(a, b)
    s = x + y
    ch = [a, b][which] if which is not None else None
    over = s > D
    c = [f"Take fraction strips: {fs_(a)} and {fs_(b)}."]
    if ch:
        c.append(f"Lay {f} pieces of 1/{D} on each 1/{ch[-1]} piece: {fs_(ch)} = {ch[-2] * f}/{D}.")
    c.append(f"Put all the 1/{D} pieces in a row: {s} pieces.")
    if over:
        c.append(f"{D} pieces fill 1 whole strip. {s - D} more: {mixed(s, D)}.")
    v = [f"Draw 2 bars split into {D} equal parts.", f"Shade {x}, then {y} more in another color.",
         "Ring the full bar: 1 whole. Count the parts left." if over else "Count the shaded parts."]
    say = f"“{D} parts of size 1/{D} make 1 whole. We add parts of the same size.”"
    t = [tools_fb(D, s, 2 if over else None), tools_imp(s, D) if over else tools_fl(sorted({a[-1], b[-1]}))]
    return _sup(c, v, say, t)


SUP = {
    "prereq": [
        _fa((3, 4), (1, 12)),
        _sup(["Lay 9 pieces of 1/6 in a row.", "Put 6 of them on a whole strip: 1 whole.", "3 sixths are left: 1 3/6."],
             ["Draw 2 bars in sixths. Shade 9 parts.", "Ring the full bar."], "“6 sixths make 1 whole.”", [tools_imp(9, 6), tools_fb(6, 9, 2)]),
        _sup(["Take 2 thirds strips.", "Lay sixths on top: 2 sixths fit on each third.", "2 thirds = 4 sixths."],
             ["Draw a bar in thirds. Split each third in half. Count the shaded sixths."], "“Each third is 2 sixths.”", [tools_fl([3, 6]), tools_fb(6, 4)]),
    ],
    "ido": [_fa((2, 3), (5, 6)), _fa((3, 4), (7, 12)), _fa((11, 20), (4, 5))],
    "wedo": [_fa((1, 2), (3, 4)), _fa((4, 5), (7, 10)), _fa((7, 8), (1, 2)),
             _sup(["Lay 5 sixths, then 1 half as 3 sixths.", "Fill 1 whole strip with 6 sixths. 2 sixths left.", "Only 1 strip is full: 1 2/6."],
                  ["Draw 2 bars in sixths. Shade 8 parts.", "Count the full bars: 1, not 2."], "“How many whole bars are full?”", [tools_fb(6, 8, 2), tools_imp(8, 6)])],
    "youdo": [_fa((1, 2), (5, 8)), _fa((5, 6), (1, 3)), _fa((3, 5), (7, 10)), _fa((5, 6), (5, 12)), _fa((7, 9), (2, 3)), _fa((3, 4), (5, 8)),
              _sup(["Change each to tenths with strips: 3/5 = 6/10, 1/2 = 5/10.", "Lay 6, 5 and 6 tenths in a row: 17 tenths.", "10 tenths fill 1 strip. 7 left: 1 7/10."],
                   ["Draw 2 bars in tenths. Shade 6, 5, then 6 parts in 3 colors.", "Ring the full bar."], "“All 3 fractions in tenths, then add the parts.”",
                   [tools_fb(10, 17, 2), tools_imp(17, 10)]),
              _sup(["Make 1 2/9 with ninths strips: 11 ninths.", "Lay 2/3 as 6 ninths.", "Count the ninths still needed: 5."],
                   ["Draw 2 bars in ninths. Shade 11.", "Color 6 of them for 2/3. The rest is the missing part: 5."], "“Total take away the part we know.”",
                   [tools_mx(1, 2, 9), tools_fb(9, 11, 2)])],
    "exit": [_fa((3, 4), (5, 12)), _fa((4, 5), (7, 20))],
}
for _sec, _lst in SUP.items():
    assert len(_lst) == len(_NOTES[_sec]), _sec
    for _d, _s in zip(_NOTES[_sec], _lst):
        _d["support"] = _s
        _d.setdefault("tools", _s["tools"])
        if isinstance(_d.get("steps"), list): _d["steps"] = [_re.sub(r"^\d+\. ", "", t) for t in _d["steps"]]
finish(L, _NOTES)

L["warm4_guides"] = [
    _gd(intro="In this box we divide 54 ÷ 6.", steps=["Think: 6 × ? = 54.", "6 × 9 = 54.", "Write 9."],
        point="Division undoes multiplication: 54 in groups of 6 makes 9 groups because 6 × 9 = 54.", ell="Frame: “54 ÷ 6 = 9 because 6 × 9 = 54.”",
        tier2="Multiplication chart: column 6, find 54.", watch="Writing 8 or 7. Response: “Check: 6 × your answer.”",
        tools=[MC(6, 9), {"k": "equalgroups", "groups": 9, "each": 6, "total": 54}],
        support=_sup(["Take 54 counters. Make groups of 6.", "Count the groups: 9."], ["Draw an array of 9 rows of 6. Count in 6s to 54."],
                     "“How many 6s make 54?”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we round 4,682 to the nearest 100.", steps=["4,682 is between 4,600 and 4,700.", "The middle is 4,650.", "4,682 is past it: 4,700."],
        point="We look at the hundreds before and after. 4,682 is closer to 4,700 than to 4,600.", ell="Frame: “4,682 is closer to 4,700.”",
        tier2="Use the number line on the sheet: point to 4,650.", watch="Writing 4,600 or 5,000. Response: “Which hundred is closer?”",
        tools=[{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4682]}],
        support=_sup(["Build 4,682 on a place value chart.", "Count on to 4,700: 18. Count back to 4,600: 82.", "18 is less: 4,700."],
                     ["Number line 4,600 to 4,700. Mark 4,650 and 4,682."], "“Closer to 4,700, so it rounds to 4,700.”",
                     [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4682]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4682"}])),
    _gd(intro="In this box we find 3 times as many as 4.", steps=["Ali has 4 pens.", "Sara has 3 bars of 4.", "4 × 3 = 12."],
        point="3 times as many means 3 groups the size of Ali's: 4 + 4 + 4 = 12.", ell="Frame: “Sara has 3 times as many: 12.”",
        tier2="Point to each of Sara's 3 bars and count in 4s.", watch="Writing 7 (4 + 3). Response: “3 times, not 3 more.”",
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}],
        support=_sup(["Make Ali's 4 pens with counters.", "Make 3 groups of 4 for Sara.", "Count: 12."], ["Bar model: Ali 1 bar of 4, Sara 3 bars of 4."],
                     "“Times as many: copy Ali's bar 3 times.”", [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "pens"}])),
    _gd(intro="In this box we multiply 23 × 4.", steps=["20 × 4 = 80.", "3 × 4 = 12.", "80 + 12 = 92."],
        point="23 is 20 and 3. We multiply each part by 4, then add: 80 + 12 = 92.", ell="Frame: “20 × 4 = 80 and 3 × 4 = 12.”",
        tier2="Base 10: make 4 groups of 23.", watch="Writing 812 (no exchange). Response: “12 ones: exchange 10 ones for 1 ten.”",
        tools=[{"k": "column", "op": "x", "a": 23, "b": 4}, {"k": "array", "rows": 4, "cols": 23, "split": 20}],
        support=_sup(["Make 4 groups of 23 with base 10: 2 tens and 3 ones each.", "Tens: 8 tens = 80. Ones: 12 = 1 ten 2 ones.", "92."],
                     ["Area model: 4 by 20 and 4 by 3. 80 + 12."], "“Multiply the tens, multiply the ones, add.”",
                     [{"k": "array", "rows": 4, "cols": 23, "split": 20, "showTotal": True}, {"k": "pvchart", "cols": ["T", "O"], "digits": "23"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "row": 9}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 9, "each": 6, "total": 54}],
        [{"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4682]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4682"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}, {"k": "barbuilder", "story": "Sara has 3 times as many pens as Ali. Find how many pens Sara has.", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "pens"}],
        [{"k": "column", "op": "x", "a": 23, "b": 4}, {"k": "areamodel", "a": 23, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 23, "split": 20}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 12, "shaded": 10}, {"k": "fractionlines", "dens": [4, 12], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 12, "labels": "ends", "marks": [{"at": "9/12"}], "jumps": [["9/12", "10/12", "+1/12"]]}],
        [{"k": "mixedfrac", "num": 9, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 6, "labels": "ends", "marks": [{"at": "9/6"}]}, {"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}],
        [{"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6"}]}, {"k": "fractionstrips", "dens": [1, 3, 6]}],
    ],
    "ido": [
        [{"k": "fractionbar", "den": 6, "shaded": 9}, {"k": "fractionlines", "dens": [3, 6], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 6, "labels": "ends", "marks": [{"at": "4/6"}], "jumps": [["4/6", "1 3/6", "+5/6"]]}],
        [{"k": "fractionbar", "den": 12, "shaded": 16}, {"k": "fractionlines", "dens": [4, 12], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 12, "labels": "ends", "marks": [{"at": "9/12"}], "jumps": [["9/12", "1 4/12", "+7/12"]]}],
        [{"k": "numberline", "from": 0, "to": 2, "den": 20, "labels": "ends", "marks": [{"at": "11/20"}], "jumps": [["11/20", "1 7/20", "+4/5"]]}, {"k": "fractionstrips", "dens": [1, 5, 20]}, {"k": "multchart", "col": 5, "row": 4}],
    ],
    "wedo": [
        [{"k": "fractionbar", "den": 4, "shaded": 5}, {"k": "fractionlines", "dens": [2, 4], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 4, "labels": "ends", "marks": [{"at": "2/4"}], "jumps": [["2/4", "1 1/4", "+3/4"]]}],
        [{"k": "fractionbar", "den": 10, "shaded": 15}, {"k": "fractionlines", "dens": [5, 10], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 10, "labels": "ends", "marks": [{"at": "8/10"}], "jumps": [["8/10", "1 5/10", "+7/10"]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 11}, {"k": "fractionlines", "dens": [2, 8], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "7/8"}], "jumps": [["7/8", "1 3/8", "+1/2"]]}],
        [{"k": "mixedfrac", "num": 8, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 2, "den": 6, "labels": "ends", "marks": [{"at": "5/6"}], "jumps": [["5/6", "1 2/6", "+1/2"]]}, {"k": "fractionstrips", "dens": [1, 2, 6]}],
    ],
    "youdo": [
        [{"k": "fractionbar", "den": 8, "shaded": 9}, {"k": "fractionlines", "dens": [2, 8], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "4/8"}], "jumps": [["4/8", "1 1/8", "+5/8"]]}],
        [{"k": "fractionbar", "den": 6, "shaded": 7}, {"k": "fractionlines", "dens": [3, 6], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 6, "labels": "ends", "marks": [{"at": "5/6"}], "jumps": [["5/6", "1 1/6", "+1/3"]]}],
        [{"k": "fractionbar", "den": 10, "shaded": 13}, {"k": "fractionlines", "dens": [5, 10], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 10, "labels": "ends", "marks": [{"at": "6/10"}], "jumps": [["6/10", "1 3/10", "+7/10"]]}],
        [{"k": "fractionbar", "den": 12, "shaded": 15}, {"k": "fractionlines", "dens": [6, 12], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 12, "labels": "ends", "marks": [{"at": "10/12"}], "jumps": [["10/12", "1 3/12", "+5/12"]]}],
        [{"k": "fractionbar", "den": 9, "shaded": 13}, {"k": "fractionlines", "dens": [3, 9], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 9, "labels": "ends", "marks": [{"at": "7/9"}], "jumps": [["7/9", "1 4/9", "+2/3"]]}],
        [{"k": "fractionbar", "den": 8, "shaded": 11}, {"k": "fractionlines", "dens": [4, 8], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 8, "labels": "ends", "marks": [{"at": "11/8"}]}],
        [{"k": "fractionbar", "den": 10, "shaded": 17, "bars": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 10, "labels": "ends", "marks": [{"at": "6/10"}], "jumps": [["6/10", "1 1/10", "+1/2"]]}, {"k": "fractionstrips", "dens": [1, 2, 5, 10]}],
        [{"k": "mixedfrac", "whole": 1, "num": 2, "den": 9, "shape": "square"}, {"k": "fractionlines", "dens": [3, 9], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 9, "labels": "ends", "marks": [{"at": "11/9"}]}],
    ],
    "exit": [
        [{"k": "fractionbar", "den": 12, "shaded": 14}, {"k": "fractionlines", "dens": [4, 12], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 12, "labels": "ends", "marks": [{"at": "9/12"}], "jumps": [["9/12", "1 2/12", "+5/12"]]}],
        [{"k": "fractionbar", "den": 20, "shaded": 23}, {"k": "fractionlines", "dens": [5, 20], "to": 2}, {"k": "numberline", "from": 0, "to": 2, "den": 20, "labels": "ends", "marks": [{"at": "16/20"}], "jumps": [["16/20", "1 3/20", "+7/20"]]}],
    ],
})
_sst(L, {
    "warm": [
        ([{"k": "sharemat", "total": 54, "groups": 6, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": 9, "each": 6, "total": 54}], {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4682"}, {"k": "numberline", "from": 4600, "to": 4700, "step": 10, "labels": "ends", "marks": [4650, 4682]}),
        ([{"k": "sharemat", "total": 12, "groups": 3, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12, "item": "pens"}], {"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 4}, {"label": "Sara", "value": 12}], "diff": "?"}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": "23"}, [{"k": "areamodel", "a": 23, "b": 4, "split": "place"}, {"k": "array", "rows": 4, "cols": 23, "split": 20}]),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 4, 12], "line": "10/12"}, {"k": "fractionbar", "den": 12, "shaded": 10}], {"k": "fractionbar", "den": 12, "shaded": 10}),
        ({"k": "mixedfrac", "num": 9, "den": 6, "shape": "square"}, {"k": "fractionbar", "den": 6, "shaded": 9, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 4}], {"k": "fractionbar", "den": 6, "shaded": 4}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 9}], {"k": "fractionbar", "den": 6, "shaded": 9, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 16}], {"k": "fractionbar", "den": 12, "shaded": 16, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 20]}, {"k": "fractionbar", "den": 20, "shaded": 27, "bars": 2}], {"k": "fractionbar", "den": 20, "shaded": 27, "bars": 2}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 2, 4]}, {"k": "fractionbar", "den": 4, "shaded": 5}], {"k": "fractionbar", "den": 4, "shaded": 5, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 15}], {"k": "fractionbar", "den": 10, "shaded": 15, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 2, 8]}, {"k": "fractionbar", "den": 8, "shaded": 11}], {"k": "fractionbar", "den": 8, "shaded": 11, "bars": 2}),
        ({"k": "fractionbar", "den": 6, "shaded": 8, "bars": 2}, {"k": "fractionbar", "den": 6, "shaded": 8, "bars": 2}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 2, 8]}, {"k": "fractionbar", "den": 8, "shaded": 9}], {"k": "fractionbar", "den": 8, "shaded": 9, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 7}], {"k": "fractionbar", "den": 6, "shaded": 7, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 13}], {"k": "fractionbar", "den": 10, "shaded": 13, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 6, 12]}, {"k": "fractionbar", "den": 12, "shaded": 15}], {"k": "fractionbar", "den": 12, "shaded": 15, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 13}], {"k": "fractionbar", "den": 9, "shaded": 13, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 11}], {"k": "fractionbar", "den": 8, "shaded": 11, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 2, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 17, "bars": 2}], {"k": "fractionbar", "den": 10, "shaded": 17, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 9], "shade": {"9": 9}}, {"k": "fractionbar", "den": 9, "shaded": 11, "bars": 2}], {"k": "fractionbar", "den": 9, "shaded": 11, "bars": 2}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 14}], {"k": "fractionbar", "den": 12, "shaded": 14, "bars": 2}),
        ([{"k": "fractionstrips", "dens": [1, 5, 20]}, {"k": "fractionbar", "den": 20, "shaded": 23}], {"k": "fractionbar", "den": 20, "shaded": 23, "bars": 2}),
    ],
})
# ---- end best tools ----
