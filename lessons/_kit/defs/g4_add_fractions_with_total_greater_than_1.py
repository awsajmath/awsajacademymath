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
        dict(q='<p class="big">936 ÷ 4 =</p>', a="234", slide="936 ÷ 4 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">3/4 + 1/12 =</p>', a="10/12", slide="3/4 + 1/12 = ___", calc=True),
        dict(q=f'Write 9/6 as a mixed number.<div class="vis">{fbars([R(6, 9, nb=2, lab=(9, 6))], unit=200, h=40, fs=28)}</div><div class="vis">{E(("m", None, None, 6), fs=40)}</div>',
             a="1 3/6", slide="Write 9/6 as a mixed number."),
        dict(q=f'Complete.<div class="vis">{scale(2, 3, 2, n2=None)}</div>', a="4/6", slide="2/3 = ___/6"),
    ],
    intro=dict(
        vocab=[("improper fraction", "the numerator is greater than the denominator: 9/6"),
               ("mixed number", "a whole number and a fraction: 1 3/6"), ("denominator", "the bottom number: the equal parts in 1 whole")],
        svg=stack(addbars((2, 3), (5, 6), lab_total=(9, 6), unit=220), E((2, 3), "+", (5, 6), "=", (4, 6), "+", (5, 6), "=", (9, 6), "=", ("m", 1, 3, 6), fs=28)),
        rule="Make the denominators the same. Add the numerators. If the total is greater than 1, write it as a mixed number.",
        stem="The total is greater than 1, so ___/___ = 1 ___/___.",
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
        dict(prompt="Tiny says 5/6 + 1/2 = 2 2/6. Is Tiny right?", svg=addbars((5, 6), (1, 2), lab_total=None),
             work=choices(["Yes", "No"]), a="No. 5/6 + 3/6 = 8/6 = 1 2/6."),
    ],
    youdo=[
        padd((1, 2), (5, 8), stars=1, split=True, total=False, a="4/8 + 5/8 = 9/8 = 1 1/8"),
        padd((5, 6), (1, 3), stars=1, split=True, total=False, a="5/6 + 2/6 = 7/6 = 1 1/6"),
        padd((3, 5), (7, 10), stars=1, total=False, a="6/10 + 7/10 = 13/10 = 1 3/10"),
        padd((5, 6), (5, 12), stars=2, bars=False, a="10/12 + 5/12 = 15/12 = 1 3/12"),
        dict(stars=2, prompt="Find 7/9 + 2/3.", work='<p class="big">7/9 + 2/3 =</p>', calc=True, a="7/9 + 6/9 = 13/9 = 1 4/9"),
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
    strands=["divide facts", "round to the nearest 100", "times as many", "divide 3 digits by 1 digit"],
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
    talk="Partner A makes the denominators the same and adds, partner B writes the mixed number; then swap. Stem: “The total is greater than 1, so ___ = ___.”",
    wedo_watch=["<b>Wrong number of wholes</b> (8/6 = 2 2/6): “How many sixths make 1 whole? Only 1 whole fits.”",
                "<b>Adding before changing</b>: “Are both in the same denominator yet?”"],
    stuck="Forced choice: “Is the total less than 1 or greater than 1?” Then ask how they know.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction strips and the Mixed numbers tool ready.",
    skip="Protect: change, add, write the mixed number. Leave the three fractions and the missing numerator for later.",
    exits=["3/4 + 5/12 = 9/12 + 5/12 = 14/12 = 1 2/12. Shows: changes, adds, writes the mixed number.",
           "4/5 + 7/20 = 16/20 + 7/20 = 23/20 = 1 3/20. Shows: × 4 top and bottom."],
    show="Show 2/5 + 9/10 = 13/10. “Is 13/10 greater than 1? Write it as a mixed number.” (4/10 + 9/10 = 13/10 = 1 3/10.)",
    stems="“The total is greater than 1, so ___/___ = 1 ___/___.” · “I change ___ to ___.”",
    support="Fraction strips (two wholes), colored pencils, the Mixed numbers tool, multiplication chart.",
)
L["warm_guide"] = warm_guide(["divide facts", "round to the nearest 100", "times as many", "divide 3 digits by 1 digit"],
                             "Give a multiplication chart for boxes 1 and 4. Read box 3 aloud and point to the bars.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will add fractions with a total greater than 1.",
    point="6 sixths make 1 whole. 9/6 is 6 sixths and 3 sixths more, so 9/6 = 1 3/6. The bar runs past 1 whole.",
    ell="Pre-teach improper fraction, mixed number, denominator with the bars. Point to the full bar: “1 whole”. Frame: “___ = 1 ___.”",
    student="“4/6 + 5/6 = 9/6. 9/6 = 1 3/6.” Choral, partner, alone.",
    tier2="Real fraction strips: lay 9 sixths in a row, ring 6 of them (1 whole), count the 3 left.",
    watch="Students who stop at 9/6. Response: “Is 9/6 more than 1 whole? How many wholes?”")

finish(L, {
    "prereq": [
        n_add((3, 4), (1, 12), you=False, intro="We add 3/4 and 1/12."),
        n_gen("We write 9/6 as a mixed number.", "6 sixths make 1 whole. 9 − 6 = 3, so 9/6 = 1 3/6.",
              ["Ring 6 sixths: 1 whole.", "Count the sixths left: 3.", "Write 1 3/6."], "Frame: “9/6 = ___ whole and ___ sixths.”",
              "Count the shaded parts on the two bars.", "Writing 9/6 = 3/6. Response: “Where is the full bar? That is 1 whole.”",
              [tools_imp(9, 6)], you=False, stuck="Gate: if this is not secure, practice with the Mixed numbers tool first."),
        n_gen("We write 2/3 with denominator 6.", "3 × 2 = 6, so × 2 top and bottom: 2/3 = 4/6.", ["3 × 2 = 6.", "2 × 2 = 4.", "Write 4/6."],
              "Frame: “2/3 = ___/6.”", "Fold a strip in thirds, then each third in half.", "Writing 2/6. Response: “Same number top and bottom.”",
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
        n_add((7, 9), (2, 3), tell="“Change 2/3 to ninths. Write your working on the grid.”"),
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
})
