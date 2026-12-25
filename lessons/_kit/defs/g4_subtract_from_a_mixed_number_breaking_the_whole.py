"""G4 · Subtract from a mixed number - breaking the whole. WRM Y5 Autumn Block 4 (Fractions A) Step 16.
Sources: the step's Guide D teaching guide, teaching slides (Esraa: 2 1/4 − 5/12 is "impossible"; break one whole into
twelfths on the bar; 2 1/5 − 7/10 and 2 1/6 − 2/3 by the improper-fraction method; which one breaks the whole?) and
worksheet (bars, calculations, Aisha's sugar, the different ways to break apart 5 1/10 = 4 + 11/10). Denominators the same or
one a multiple of the other. Pictures are our own: bars cut into the common denominator, the parts taken crossed out
from the right, so the broken whole shows. Year build yb33."""
from defs._g4_pics import timeline  # picture fixes (G4)
from defs._yb33 import (M, psub, n_sub, n_gen, take_bars, work_sub, xeq, col, tools_mx, tools_fb, tools_fl, gurl, WORK, explain)
from defs._cc_b5 import guide, learn_guide, calc
from defs._cc_b2 import finish, warm_guide
from defs._yb17 import markall, choices

E = lambda *it, fs=40: xeq(list(it), fs=fs)

L = dict(
    id="G4_Subtract_from_a_mixed_number_breaking_the_whole", warm_h=30, check_h=48,
    tools=["mixedfrac", "fractionbar", "fractionlines", "multchart"],
    grade="Grade 4",
    title="Subtract from a mixed number - breaking the whole",
    ican="I can break a whole to subtract a fraction from a mixed number.",
    ccss="4.NF.B.3",
    wrm="WRM Year 5 · Autumn Block 4 · Step 16",
    student_intro="In this lesson we will break 1 whole into parts when there are not enough parts to subtract.",
    warm4=[
        calc("7 × 8 =", "56", strand="Multiply", when="fluency"),
        dict(q=f'Circle the multiples of 6.{choices(["12", "16", "24", "33"])}', a="12 and 24", slide="Circle the multiples of 6: 12, 16, 24, 33.",
             strand="Multiples", when="last month"),
        dict(q=f'How many minutes from 3:40 to 4:15?<div class="vis">{timeline("3:40", "4:15")}</div><p class="big"><span class="box"></span></p>', a="35",
             slide="How many minutes from 3:40 to 4:15? ___", strand="Time", when="earlier grade"),
        dict(q='Round 6,482 to the nearest 1,000.<p class="big">6,482 ≈ <span class="box"></span></p>', a="6,000",
             slide="Round 6,482 to the nearest 1,000.", strand="Rounding", when="last term"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E("1", "=", (None, 5), fs=46)}</div>', a="5/5", slide="1 = ___/5"),
        dict(q=f'Complete.<div class="vis">{E("4", "=", (None, 3), fs=46)}</div>', a="12/3", slide="4 = ___/3"),
        calc("2/3 − 1/6 =", "3/6 (2/3 = 4/6)"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts: 2 1/4 = 1 + 5/4"), ("denominator", "the bottom number: the equal parts in 1 whole"),
               ("mixed number", "a whole number and a fraction: 2 1/4")],
        svg=col(take_bars(M(2, 1, 4), (3, 4)), E(M(2, 1, 4), "=", M(1, 5, 4), fs=32), E(M(1, 5, 4), "−", (3, 4), "=", M(1, 2, 4), fs=32), gap=10),
        rule="Not enough parts to subtract? Break 1 whole into equal parts. Then subtract the parts.",
        stem="There are not enough ___ to subtract, so I break 1 whole into ___ parts.",
    ),
    ido=[
        psub(M(2, 1, 4), (5, 12), prompt="Esraa says 2 1/4 − 5/12 is impossible. Find 2 1/4 − 5/12."),
        psub(M(2, 1, 5), (7, 10)),
        psub(M(3, 1, 6), (5, 6)),
    ],
    wedo=[
        psub(M(2, 1, 6), (2, 3)),
        dict(prompt="Which one breaks the whole? Circle A or B.", svg=col(E("A", " ", M(2, 1, 7), "−", (6, 14), fs=40), E("B", " ", M(2, 6, 7), "−", (1, 14), fs=40), gap=14),
             work=choices(["A", "B"]), a="A: 1/7 = 2/14, and 2/14 is less than 6/14."),
        psub(M(4, 1, 3), (5, 6), bars_=False),
        dict(prompt="Dana says 3 1/5 − 4/5 = 3 3/5. Is Dana right?", svg=work_sub(M(3, 1, 5), (4, 5)), work=choices(["Yes", "No"]),
             a="No. Dana took 1/5 from 4/5. Break a whole: 2 6/5 − 4/5 = 2 2/5."),
    ],
    youdo=[
        psub(M(2, 1, 3), (2, 3), stars=1),
        psub(M(3, 1, 4), (3, 4), stars=1),
        dict(stars=1, prompt="Find 4 2/5 − 3/5. Circle the answer.", svg=E(M(4, 2, 5), "−", (3, 5), "=", "?", fs=44),
             work=choices(["4 1/5", "3 4/5", "3 1/5"]), a="3 4/5"),
        psub(M(5, 1, 10), (8, 10), stars=2, bars_=False),
        psub(M(2, 3, 10), (4, 5), stars=2, bars_=False, prompt="A pitcher has 2 3/10 l of juice. Omar pours out 4/5 l. Find how much is left."),
        psub(M(6, 1, 3), (5, 9), stars=2, bars_=False),
        psub(M(4, 1, 6), (5, 6), stars=3, bars_=False, **WORK,
             prompt="Noor has 4 1/6 kg of flour. Noor uses 5/6 kg. Then Noor uses 1/3 kg. Find how much is left.",
             svg=E("box", "kg", fs=34), a="4 1/6 − 5/6 = 3 2/6; 1/3 = 2/6; 3 2/6 − 2/6 = 3 kg"),
        dict(stars=3, prompt="True or false? 5 1/8 − 3/8 is more than 5. Explain why.", svg=E(M(5, 1, 8), "−", (3, 8), fs=44),
             work=choices(["True", "False"]) + explain("It is not, because"), a="False. 3/8 is more than 1/8, so we break a whole: 4 6/8, less than 5."),
    ],
    exit=[
        psub(M(3, 1, 5), (4, 5), bars_=False),
        psub(M(3, 1, 4), (7, 8), bars_=False, prompt="Aisha has 3 1/4 bags of sugar. Aisha uses 7/8 of a bag. Find how much is left."),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 4 · Step 16 · Subtract from a mixed number - breaking the whole"
L["guide_url"] = gurl("G4", 4, 16)
L["guide"] = guide(
    one="When the fraction we take is bigger than the fraction part, break 1 whole into equal parts so there are enough: “There are not enough twelfths to subtract, so I break 1 whole into 12 twelfths.”",
    dnm="compare the parts first (after the same denominator). Never take the small fraction from the big one the wrong way around (3 1/5 − 4/5 is not 3 3/5).",
    model="Bars cut into the common denominator: cross out the parts in the fraction bar, then keep crossing into the next whole. Improper fractions as a second method.",
    avoid="Subtracting the numerators and the denominators. Skipping the same denominator. Teaching two methods at once if one is not secure.",
    strands=["multiply facts (fluency)", "multiples (last month)", "time (earlier grade)", "rounding (last term)"],
    checks=["1 = 5/5.", "4 = 12/3.", "Same denominator first: 2/3 − 1/6 = 3/6."],
    gate="if students cannot change 1 whole into fifths or twelfths, they cannot break the whole. Run the instructional assistant pre-teach (2 1/3 − 2/9 on bars) first.",
    vocab=[("partition", "split a number into parts"), ("denominator", "the equal parts in 1 whole"), ("mixed number", "a whole number and a fraction")],
    words=["“Are the denominators the same?”", "“Is there enough to subtract?”", "“Break 1 whole. How many parts is 1 whole?”",
           "“What is left?”"],
    routine="Read it, model it on the bar, say “break” or “no break”, solve it, check it. Choral, partner, alone.",
    route=["Esraa: 2 1/4 − 5/12. 1/4 = 3/12: not enough. 2 3/12 = 1 15/12. 15/12 − 5/12 = 10/12, so 1 10/12.",
           "2 1/5 − 7/10: 2 2/10 = 1 12/10; 12/10 − 7/10 = 5/10: 1 5/10. (Improper: 22/10 − 7/10 = 15/10.)",
           "3 1/6 − 5/6 = 2 7/6 − 5/6 = 2 2/6."],
    ido_watch=["<b>Taking 1/4 from 5/12 the wrong way</b>: “Is 3/12 enough to take 5/12?”", "<b>Forgetting the broken whole</b> (2 10/12): “We used 1 whole. How many are left?”"],
    talk="Partner A says “break” or “no break” and why; partner B checks on the bar. Stem: “There are not enough ___, so I break 1 whole.”",
    wedo_watch=["<b>Agreeing with Dana</b>: “Can you take 4 fifths from 1 fifth?”", "<b>Choosing B</b>: “Change to fourteenths first. Compare the parts.”"],
    stuck="Forced choice: “Is there enough to take away: yes or no?” Then shade the bar and cross out one part at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: same denominator, break the whole on the bar. Leave the flour and true or false problems (★★★) for later.",
    exits=["3 1/5 − 4/5 = 2 2/5. Shows: breaks the whole with the same denominator.",
           "Aisha: 3 1/4 − 7/8 = 3 2/8 − 7/8 = 2 10/8 − 7/8 = 2 3/8. Shows: same denominator first, then breaks the whole in a problem."],
    show="Show A) 2 1/7 − 6/14 and B) 2 6/7 − 1/14: “Which one breaks the whole? How do you know?” (A: 2/14 is less than 6/14.)",
    stems="“There are not enough ___ to subtract, so I break 1 whole into ___ parts.” · “1 whole = ___/___.”",
    support="Fraction strips (several wholes), the Mixed numbers tool, mini whiteboards, a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiples", "time", "rounding"],
                             "Give a multiplication chart for boxes 1 and 2, a clock for box 3 and a number line in thousands for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will break 1 whole into parts when there are not enough parts to subtract.",
    point="2 1/4 has only 1 quarter in its fraction part. To take 3/4, break 1 whole into 4 quarters: 2 1/4 = 1 5/4. Now 5/4 − 3/4 = 2/4, so 1 2/4. The value did not change: we only renamed it.",
    ell="Pre-teach break apart, denominator, mixed number. Act out “break”: snap a strip of 4 cubes into 4 ones. Frame: “Not enough quarters, so I break 1 whole.”",
    student="“2 1/4 = 1 5/4. 5/4 − 3/4 = 2/4. The answer is 1 2/4.” Choral, partner, alone.",
    tier2="Real fraction strips: 2 whole strips and 1 quarter. Swap 1 whole strip for 4 quarter pieces. Take away 3 quarters.",
    watch="Students who write 2 2/4 (took 1/4 from 3/4). Response: “Is there enough to take 3/4 from 1/4? Break a whole.”")

finish(L, {
    "prereq": [
        n_gen("We write 1 whole as fifths.", "1 whole cut into 5 equal parts is 5 fifths: 1 = 5/5.", ["Cut 1 whole into 5 parts.", "Count the parts: 5.", "Write 5/5."],
              "Frame: “1 whole = ___ fifths.”", "Fraction strip: count the fifths along 1 whole.", "Writing 1/5. Response: “How many fifths fill 1 whole?”",
              [tools_fb(5, 5)], you=False),
        n_gen("We write 4 wholes as thirds.", "Each whole is 3 thirds, so 4 wholes are 4 × 3 = 12 thirds: 4 = 12/3.",
              ["Each whole is 3/3.", "4 × 3 = 12.", "Write 12/3."], "Frame: “4 wholes = ___ thirds.”", "4 bars cut in 3: count all the thirds.",
              "Writing 4/3. Response: “How many thirds in 1 whole? In 4 wholes?”", [tools_fb(3, 12, 4)], you=False,
              stuck="Gate: if changing wholes to parts is not secure, practice it on strips first."),
        n_gen("We find 2/3 − 1/6.", "Thirds and sixths are different sizes: 2/3 = 4/6. 4/6 − 1/6 = 3/6.",
              ["2/3 = 4/6.", "4/6 − 1/6 = 3/6.", "Write 3/6."], "Frame: “2/3 = ___/6.”",
              "Strips: lay sixths under 2/3.", "Writing 1/3 (subtracted across). Response: “Same-size parts first.”",
              [tools_fl([3, 6])], you=False),
    ],
    "ido": [
        n_sub(M(2, 1, 4), (5, 12), you=False, say="“1/4 = 3/12. Can I take 5/12 from 3/12? No. Break 1 whole into 12 twelfths.”",
              student="“2 1/4 = 1 15/12. 15/12 − 5/12 = 10/12. The answer is 1 10/12.”"),
        n_sub(M(2, 1, 5), (7, 10), you=False, say="“1/5 = 2/10. Not enough tenths. Break 1 whole: 1 12/10.”",
              student="“12/10 − 7/10 = 5/10. 1 5/10.” Also show: 22/10 − 7/10 = 15/10 = 1 5/10."),
        n_sub(M(3, 1, 6), (5, 6), you=False, say="“Same denominator. 1/6 is not enough to take 5/6.”", student="“3 1/6 = 2 7/6. 7/6 − 5/6 = 2/6. 2 2/6.”"),
    ],
    "wedo": [
        n_sub(M(2, 1, 6), (2, 3), you=False),
        n_gen("We find which one breaks the whole.", "Change to fourteenths and compare the parts: A has 2/14 and takes 6/14 (not enough: break). B has 12/14 and takes 1/14 (enough).",
              ["A: 1/7 = 2/14. Is 2/14 enough for 6/14? No.", "B: 6/7 = 12/14. Is 12/14 enough for 1/14? Yes.", "Circle A."],
              "Frame: “A breaks the whole because ___ is less than ___.”", "Strips in fourteenths for each fraction part.",
              "Comparing 1/7 and 6/14 without changing (thinks 6 is bigger, so B). Response: “Same-size parts first.”", [tools_fl([7, 14])], you=False),
        n_sub(M(4, 1, 3), (5, 6), you=False),
        n_gen("We check Dana's answer.", "Dana took 1/5 from 4/5 (the wrong way). 1/5 is not enough to take 4/5: 3 1/5 = 2 6/5, and 6/5 − 4/5 = 2/5, so 2 2/5.",
              ["Is 1/5 enough to take 4/5? No.", "Break 1 whole: 2 6/5.", "6/5 − 4/5 = 2/5.", "Write 2 2/5. Circle No."],
              "Frame: “Dana is not right because ___.”", "Bars: 3 1/5 shaded; cross out 4 fifths one at a time.",
              "Agreeing with Dana. Response: “Which fraction is first? Can you take 4 from 1?”", [tools_mx(3, 1, 5), tools_fb(5, 16, 4)], you=False),
    ],
    "youdo": [
        n_sub(M(2, 1, 3), (2, 3)),
        n_sub(M(3, 1, 4), (3, 4)),
        n_gen("We find 4 2/5 − 3/5 and circle the answer.", "2/5 is not enough to take 3/5: break 1 whole, 4 2/5 = 3 7/5. 7/5 − 3/5 = 4/5, so 3 4/5.",
              ["Is 2/5 enough to take 3/5? No.", "Break 1 whole: 3 7/5.", "7/5 − 3/5 = 4/5.", "Circle 3 4/5."], "Frame: “I break 1 whole into 5 fifths.”",
              "Bars: cross out 3 fifths one at a time.", "Circling 4 1/5 (3 − 2 the wrong way). Response: “Can you take 3 fifths from 2 fifths?”",
              [tools_mx(4, 2, 5)], tell="“Is there enough to take away?”"),
        n_sub(M(5, 1, 10), (8, 10), tell="“Is 1/10 enough to take 8/10?”"),
        n_sub(M(2, 3, 10), (4, 5), intro="We find how much juice is left.", ell="Frame: “___ l is left.” Point to “left”: subtract."),
        n_sub(M(6, 1, 3), (5, 9)),
        n_gen("We find how much flour is left after 2 steps.", "Step 1: 4 1/6 − 5/6: break a whole, 3 7/6 − 5/6 = 3 2/6. Step 2: 1/3 = 2/6, so 3 2/6 − 2/6 = 3. The grid holds both steps.",
              ["4 1/6 = 3 7/6.", "3 7/6 − 5/6 = 3 2/6.", "1/3 = 2/6.", "3 2/6 − 2/6 = 3. Write 3 kg."], "Frame: “First ___. Then ___. ___ kg is left.”",
              "Bars cut in 6: cross out 5 parts, then 2 more.", "Adding 5/6 and 1/3 wrong (6/9). Response: “One step at a time.”",
              [tools_mx(4, 1, 6), tools_fb(6, 25, 5)], tell="“Two steps. Write each step on the grid.”", reveals="Multi-step with a broken whole."),
        n_gen("We decide if 5 1/8 − 3/8 is more than 5 and explain.", "1/8 is not enough to take 3/8, so a whole breaks: 4 9/8 − 3/8 = 4 6/8. That is less than 5. False.",
              ["Is 1/8 enough to take 3/8? No.", "Break a whole: 4 9/8.", "4 9/8 − 3/8 = 4 6/8.", "Circle False. Explain: we break a whole."],
              "Frame: “It is not, because we break a whole, so ___.”", "Bars: 5 1/8; cross out 3 eighths.",
              "Circling True (5 stays). Response: “Do the 5 wholes stay? Is there enough?”", [tools_mx(5, 1, 8)], tell="“Explain with the word ‘break’.”",
              reveals="Reasons about breaking the whole."),
    ],
    "exit": [
        n_sub(M(3, 1, 5), (4, 5), you=False, reveals="Breaks the whole with the same denominator."),
        n_sub(M(3, 1, 4), (7, 8), you=False, intro="We find how much sugar Aisha has left.", reveals="Same denominator first, then breaks the whole in a problem."),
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
        _sup(["Take 1 whole strip.", "Lay fifth strips under it until they match.", "Count the fifths: 5."],
             ["Draw 1 bar. Cut it into 5 equal parts.", "Count the parts: 5/5."],
             "“1 whole cut into 5 equal parts is 5 fifths.”", [FB(5, 5), {"k": "numberline", "from": 0, "to": 1, "den": 5, "marks": ["5/5"]}]),
        _sup(["Lay 4 whole strips.", "Lay 3 third strips under each one.", "Count all the thirds: 3, 6, 9, 12."],
             ["Draw 4 bars, each cut into 3 equal parts.", "Count in 3s: 12 thirds."],
             "“Each whole is 3 thirds. 4 wholes are 12 thirds.”", [FB(3, 12, 4), {"k": "numberline", "from": 0, "to": 4, "den": 3, "marks": ["12/3"]}]),
        _sup(["Lay 2 third strips.", "Lay sixth strips under them: 4 sixths.", "Take 1 sixth away: 3 sixths."],
             ["Draw a bar in thirds and a bar in sixths, the same length.", "Shade 2/3 and the 4 sixths under it. Cross out 1 sixth."],
             "“Same-size parts first. 2/3 = 4/6.”", [tools_fl([3, 6], marks=["2/3", "4/6", "3/6"])]),
    ],
    "ido": [sup_sub(M(2, 1, 4), (5, 12)), sup_sub(M(2, 1, 5), (7, 10)), sup_sub(M(3, 1, 6), (5, 6))],
    "wedo": [sup_sub(M(2, 1, 6), (2, 3)),
             _sup(["Lay fourteenth strips under 1/7: 2 fourteenths. A takes 6 fourteenths: not enough, break a whole.",
                   "Lay fourteenth strips under 6/7: 12 fourteenths. B takes 1 fourteenth: enough."],
                  ["Draw 2 bars in fourteenths, one for each fraction part.", "Shade 2/14 and 12/14. Compare with what we take."],
                  "“Same-size parts first. Then ask: is there enough to take away?”", [tools_fl([7, 14], marks=["1/7", "6/14"]), FB(14, 2)]),
             sup_sub(M(4, 1, 3), (5, 6)),
             sup_sub(M(3, 1, 5), (4, 5), ctx="Dana took 1 fifth from 4 fifths. Build it to see why that is wrong.")],
    "youdo": [sup_sub(M(2, 1, 3), (2, 3)), sup_sub(M(3, 1, 4), (3, 4)), sup_sub(M(4, 2, 5), (3, 5)), sup_sub(M(5, 1, 10), (8, 10)),
              sup_sub(M(2, 3, 10), (4, 5), ctx="Use a 1 liter pitcher drawing: the juice is 2 3/10 pitchers."), sup_sub(M(6, 1, 3), (5, 9)),
              _sup(["Lay 4 whole strips and 1 sixth for 4 1/6 kg.", "Step 1: not enough sixths to take 5. Swap 1 whole for 6 sixths: 3 7/6. Take 5 sixths: 3 2/6.",
                    "Step 2: 1/3 = 2/6. Take 2 sixths: 3."],
                   ["Draw 5 bars in sixths. Shade 4 1/6.", "Cross out 5 sixths, then 2 more sixths.", "Number line 3 to 5 in sixths: jump back 5/6, then 2/6."],
                   "“One step at a time. 3 kg is left.”", [tools_mx(4, 1, 6), {"k": "numberline", "from": 3, "to": 5, "den": 6, "marks": ["4 1/6", "3 2/6", "3"]}]),
              sup_sub(M(5, 1, 8), (3, 8), ctx="We take more eighths than there are, so a whole breaks: is the answer still more than 5?")],
    "exit": [sup_sub(M(3, 1, 5), (4, 5)), sup_sub(M(3, 1, 4), (7, 8), ctx="Use bag drawings: 3 1/4 bags of sugar.")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 7 × 8.", steps=["Think 7 groups of 8.", "5 eights are 40. 2 eights are 16.", "40 + 16 = 56."],
         point="7 × 8 is 7 groups of 8. Split it: 5 groups of 8 and 2 groups of 8 make 40 + 16 = 56.", ell="Frame: “7 groups of 8 is 56.”",
         tier2="Use the multiplication chart: read down the 8 column to row 7.", watch="Writing 54 or 63. Response: “5 eights and 2 eights.”",
         tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}],
         support=_sup(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Then 2 rows: 16. 40 + 16 = 56."], ["Draw a 7 by 8 array. Split it after 5 rows."],
                      "“5 eights and 2 eights make 7 eights.”", [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we find the multiples of 6.", steps=["Count in 6s: 6, 12, 18, 24, 30, 36.", "12 and 24 are in the count.", "Circle 12 and 24."],
         point="A multiple of 6 is in the 6 times table. 16 and 33 are not: they leave some over.", ell="Frame: “12 is a multiple of 6 because 2 × 6 = 12.”",
         tier2="Shade the multiples of 6 on a hundred square.", watch="Circling 16 or 33. Response: “Count in 6s. Do you land on it?”",
         tools=[{"k": "hundred", "multiples": 6, "window": [1, 40]}, {"k": "multchart", "col": 6}],
         support=_sup(["Make towers of 6 cubes.", "Join towers: 12, 18, 24 ... Can you make 16? 33?"], ["Number line 0 to 36 in 6s. Mark 12, 16, 24, 33."],
                      "“Multiples of 6 come from counting in 6s.”", [{"k": "numberline", "from": 0, "to": 36, "step": 6, "labels": "all", "marks": [12, 16, 24, 33]}])),
    _gd0(intro="In this box we find the time from 3:40 to 4:15.", steps=["3:40 to 4:00 is 20 minutes.", "4:00 to 4:15 is 15 minutes.", "20 + 15 = 35 minutes."],
         point="Count on to the next hour first, then on to the time: 20 + 15 = 35 minutes.", ell="Frame: “From 3:40 to 4:15 is 35 minutes.”",
         tier2="Move the minute hand on a clock in 5s and count.", watch="Writing 75 or 25 (subtracting the numbers). Response: “An hour has 60 minutes. Count on to 4:00.”",
         tools=[{"k": "clock", "time": "3:40", "to": "4:15"}],
         support=_sup(["Set a clock to 3:40.", "Turn the minute hand to 4:00: 20 minutes.", "Turn on to 4:15: 15 more. 35 minutes."],
                      ["Draw a time line: 3:40, 4:00, 4:15.", "Write 20 and 15 on the jumps."],
                      "“Jump to the hour, then to the time.”", [{"k": "clock", "time": "3:40", "to": "4:15"}])),
    _gd0(intro="In this box we round 6,482 to the nearest 1,000.", steps=["Name the thousands: 6,000 and 7,000.", "Halfway: 6,500.", "6,482 is before halfway: 6,000."],
         point="6,482 is between 6,000 and 7,000. It is just before halfway, so it is closer to 6,000.", ell="Frame: “6,482 is closer to 6,000.”",
         tier2="Look at the hundreds digit: 4, less than 5.", watch="Writing 7,000 or 6,500. Response: “Is it before or after halfway?”",
         tools=[{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "marks": [6482, 6500]}],
         support=_sup(["Tape floor line 6,000 to 7,000. Stand on 6,482.", "Halfway, 6,500, is still ahead: step back to 6,000."], ["Number line 6,000 to 7,000. Mark 6,500 and 6,482."],
                      "“Before halfway, so it rounds to 6,000.”", [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "marks": [6482, 6500]},
                                                                 {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6482}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "hundred", "multiples": 6, "window": [1, 40]}, {"k": "numberline", "from": 0, "to": 36, "step": 6, "labels": "all", "marks": [12, 16, 24, 33]}, {"k": "multchart", "col": 6}],
        [{"k": "clock", "time": "3:40", "to": "4:15"}, {"k": "timeline", "start": "3:40", "end": "4:15", "ticks": 5}],
        [{"k": "numberline", "from": 6000, "to": 7000, "step": 100, "marks": [6482, 6500]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 6482}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 5, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "marks": ["5/5"]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}],
        [{"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}, {"k": "numberline", "from": 0, "to": 4, "den": 3, "marks": ["12/3"]}, {"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}],
        [{"k": "fractionlines", "dens": [3, 6], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 6, "labels": "ends", "marks": [{"at": "4/6"}], "jumps": [["4/6", "3/6", "−1/6"]]}, {"k": "fractionstrips", "dens": [1, 3, 6], "line": "3/6"}],
    ],
    "ido": [
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 12, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 12, "labels": "ends", "marks": [{"at": "2 3/12"}], "jumps": [["2 3/12", "1 10/12", "−5/12"]]}, {"k": "fractionbar", "den": 12, "shaded": 27, "bars": 3}],
        [{"k": "mixedfrac", "whole": 2, "num": 2, "den": 10, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 10, "labels": "ends", "marks": [{"at": "2 2/10"}], "jumps": [["2 2/10", "1 5/10", "−7/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 22, "bars": 3}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 6, "labels": "ends", "marks": [{"at": "3 1/6"}], "jumps": [["3 1/6", "2 2/6", "−5/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 19, "bars": 4}],
    ],
    "wedo": [
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 6, "labels": "ends", "marks": [{"at": "2 1/6"}], "jumps": [["2 1/6", "1 3/6", "−2/3"]]}, {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}],
        [{"k": "fractionlines", "dens": [7], "to": 1}, {"k": "numberline", "from": 0, "to": 1, "den": 14, "labels": "ends", "marks": [{"at": "2/14"}]}, {"k": "fractionbar", "den": 14, "shaded": 2}],
        [{"k": "mixedfrac", "whole": 4, "num": 2, "den": 6, "shape": "square"}, {"k": "numberline", "from": 0, "to": 5, "den": 6, "labels": "ends", "marks": [{"at": "4 2/6"}], "jumps": [["4 2/6", "3 3/6", "−5/6"]]}, {"k": "fractionbar", "den": 6, "shaded": 26, "bars": 5}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "3 1/5"}], "jumps": [["3 1/5", "2 2/5", "−4/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 16, "bars": 4}],
    ],
    "youdo": [
        [{"k": "mixedfrac", "whole": 2, "num": 1, "den": 3, "shape": "square"}, {"k": "numberline", "from": 0, "to": 3, "den": 3, "labels": "ends", "marks": [{"at": "2 1/3"}], "jumps": [["2 1/3", "1 2/3", "−2/3"]]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}],
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 4, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 4, "labels": "ends", "marks": [{"at": "3 1/4"}], "jumps": [["3 1/4", "2 2/4", "−3/4"]]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}],
        [{"k": "mixedfrac", "whole": 4, "num": 2, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 5, "den": 5, "labels": "ends", "marks": [{"at": "4 2/5"}], "jumps": [["4 2/5", "3 4/5", "−3/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 22, "bars": 5}],
        [{"k": "mixedfrac", "whole": 5, "num": 1, "den": 10, "shape": "square"}, {"k": "numberline", "from": 0, "to": 6, "den": 10, "labels": "ends", "marks": [{"at": "5 1/10"}], "jumps": [["5 1/10", "4 3/10", "−8/10"]]}, {"k": "fractionbar", "den": 10, "shaded": 51, "bars": 6}],
        [{"k": "mixedfrac", "whole": 2, "num": 3, "den": 10, "shape": "square"}, {"k": "numberline", "from": 1, "to": 3, "den": 10, "marks": ["2 3/10", "1 5/10"]}, {"k": "fractionbar", "den": 10, "shaded": 23, "bars": 3}],
        [{"k": "mixedfrac", "whole": 6, "num": 3, "den": 9, "shape": "square"}, {"k": "numberline", "from": 0, "to": 7, "den": 9, "labels": "ends", "marks": [{"at": "6 3/9"}], "jumps": [["6 3/9", "5 7/9", "−5/9"]]}, {"k": "fractionbar", "den": 9, "shaded": 57, "bars": 7}],
        [{"k": "mixedfrac", "whole": 4, "num": 1, "den": 6, "shape": "square"}, {"k": "numberline", "from": 3, "to": 5, "den": 6, "marks": ["4 1/6", "3 2/6", "3"]}, {"k": "fractionbar", "den": 6, "shaded": 25, "bars": 5}],
        [{"k": "mixedfrac", "whole": 5, "num": 1, "den": 8, "shape": "square"}, {"k": "numberline", "from": 0, "to": 6, "den": 8, "labels": "ends", "marks": [{"at": "5 1/8"}], "jumps": [["5 1/8", "4 6/8", "−3/8"]]}, {"k": "fractionbar", "den": 8, "shaded": 41, "bars": 6}],
    ],
    "exit": [
        [{"k": "mixedfrac", "whole": 3, "num": 1, "den": 5, "shape": "square"}, {"k": "numberline", "from": 0, "to": 4, "den": 5, "labels": "ends", "marks": [{"at": "3 1/5"}], "jumps": [["3 1/5", "2 2/5", "−4/5"]]}, {"k": "fractionbar", "den": 5, "shaded": 16, "bars": 4}],
        [{"k": "mixedfrac", "whole": 3, "num": 2, "den": 8, "shape": "square"}, {"k": "numberline", "from": 2, "to": 4, "den": 8, "marks": ["3 1/4", "2 3/8"]}, {"k": "fractionbar", "den": 8, "shaded": 26, "bars": 4}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "numberline", "from": 0, "to": 36, "step": 6, "labels": "all", "marks": [12, 16, 24, 33]}, {"k": "numberline", "from": 0, "to": 36, "step": 6, "labels": "all", "marks": [12, 16, 24, 33]}),
        ({"k": "clock", "time": "3:40", "to": "4:15"}, [{"k": "timeline", "start": "3:40", "end": "4:15", "ticks": 5}, {"k": "clock", "time": "3:40", "to": "4:15"}]),
        ({"k": "numberline", "from": 6000, "to": 7000, "step": 100, "marks": [6482, 6500]}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "marks": [6482, 6500]}),
    ],
    "prereq": [
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 5}}, {"k": "fractionbar", "den": 5, "shaded": 5}], {"k": "fractionbar", "den": 5, "shaded": 5}),
        ([{"k": "fractionstrips", "dens": [1, 3], "shade": {"3": 3}}, {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}], {"k": "fractionbar", "den": 3, "shaded": 12, "bars": 4}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6], "line": "3/6"}, {"k": "fractionlines", "dens": [3, 6], "to": 1}], {"k": "fractionlines", "dens": [3, 6], "to": 1, "marks": ["2/3", "4/6", "3/6"]}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 4, 12]}, {"k": "fractionbar", "den": 12, "shaded": 27, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 12, "marks": ["2 1/4", "1 10/12"]}),
        ([{"k": "fractionstrips", "dens": [1, 5, 10]}, {"k": "fractionbar", "den": 10, "shaded": 22, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 10, "marks": ["2 1/5", "1 5/10"]}),
        ([{"k": "fractionstrips", "dens": [1, 6]}, {"k": "fractionbar", "den": 6, "shaded": 19, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 6, "marks": ["3 1/6", "2 2/6"]}),
    ],
    "wedo": [
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 13, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 6, "marks": ["2 1/6", "1 3/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 7]}, {"k": "fractionbar", "den": 14, "shaded": 2}], {"k": "fractionbar", "den": 14, "shaded": 2}),
        ([{"k": "fractionstrips", "dens": [1, 3, 6]}, {"k": "fractionbar", "den": 6, "shaded": 26, "bars": 5}], {"k": "numberline", "from": 3, "to": 5, "den": 6, "marks": ["4 1/3", "3 3/6"]}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 16, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 5, "marks": ["3 1/5", "2 2/5"]}),
    ],
    "youdo": [
        ([{"k": "fractionstrips", "dens": [1, 3]}, {"k": "fractionbar", "den": 3, "shaded": 7, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 3, "marks": ["2 1/3", "1 2/3"]}),
        ([{"k": "fractionstrips", "dens": [1, 4]}, {"k": "fractionbar", "den": 4, "shaded": 13, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 4, "marks": ["3 1/4", "2 2/4"]}),
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 22, "bars": 5}], {"k": "numberline", "from": 3, "to": 5, "den": 5, "marks": ["4 2/5", "3 4/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 10]}, {"k": "fractionbar", "den": 10, "shaded": 51, "bars": 6}], {"k": "numberline", "from": 4, "to": 6, "den": 10, "marks": ["5 1/10", "4 3/10"]}),
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 10}}, {"k": "fractionbar", "den": 10, "shaded": 23, "bars": 3}], {"k": "numberline", "from": 1, "to": 3, "den": 10, "marks": ["2 3/10", "1 5/10"]}),
        ([{"k": "fractionstrips", "dens": [1, 3, 9]}, {"k": "fractionbar", "den": 9, "shaded": 57, "bars": 7}], {"k": "numberline", "from": 5, "to": 7, "den": 9, "marks": ["6 1/3", "5 7/9"]}),
        ([{"k": "fractionstrips", "dens": [1, 6], "shade": {"6": 6}}, {"k": "fractionbar", "den": 6, "shaded": 25, "bars": 5}], {"k": "fractionbar", "den": 6, "shaded": 25, "bars": 5}),
        ([{"k": "fractionstrips", "dens": [1, 8]}, {"k": "fractionbar", "den": 8, "shaded": 41, "bars": 6}], {"k": "numberline", "from": 4, "to": 6, "den": 8, "marks": ["5 1/8", "4 6/8"]}),
    ],
    "exit": [
        ([{"k": "fractionstrips", "dens": [1, 5]}, {"k": "fractionbar", "den": 5, "shaded": 16, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 5, "marks": ["3 1/5", "2 2/5"]}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 8}}, {"k": "fractionbar", "den": 8, "shaded": 26, "bars": 4}], {"k": "numberline", "from": 2, "to": 4, "den": 8, "marks": ["3 1/4", "2 3/8"]}),
    ],
})
# ---- end best tools ----
