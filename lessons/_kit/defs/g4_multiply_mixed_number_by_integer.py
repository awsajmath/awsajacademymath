"""G4 · Multiply a mixed number by an integer.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 3 teaching slides, worksheet, TA pre-teach, TA worksheet, answers,
true or false and its Guide D teaching guide (Curriculum Hub). Simplified for SPED / ELL: one method only, partition
(multiply the whole number, multiply the fraction, add the parts), with a part-whole tree, as Guide D asks. A fraction
part over 1 is changed to a mixed number before adding (★★ up). The improper fraction method is named in the guide
only. Pictures are redrawn (defs/_b021.py)."""
from lessons import BOX, choices
from defs._b021 import (E, col, hrow, fw, tree, mxw, pwf, bubble, frame, vis, guide, P, finish5, warm_note, learn_note,
                        M, MIX, FB, NL, NLJ, PW, MC, nm, mixed, mx)

L = dict(
    id="G4_Multiply_a_mixed_number_by_an_integer", warm_h=30, check_h=48,
    tools=["partwhole", "fractionbar", "numberline", "multchart"],
    grade="Grade 4",
    title="Multiply a mixed number by an integer",
    ican="I can multiply a mixed number by an integer. I multiply the whole number and the fraction, then add.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 3",
    student_intro="In this lesson we will multiply a mixed number by an integer. We will partition it, multiply both parts, then add.",
    warm4=[
        dict(q='<p class="big">7 × 9 =</p>', a="63", slide="7 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Is 17 a prime number? Circle.{choices(["yes", "no"])}', a="yes",
             slide="Is 17 a prime number? yes or no", strand="Primes", when="last month", calc=False),
        dict(q=f'Write the number 10,000 more than 52,380.{frame(BOX)}', a="62,380",
             slide="Write the number 10,000 more than 52,380.", strand="Place value", when="last term", calc=False),
        dict(q='<p class="big">6,418 + 2,795 =</p>', a="9,213", slide="6,418 + 2,795 = ___", strand="Add", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{E("4", "×", (3, 13), "=", (None, 13), fs=48)}</div>', a="12/13", slide="4 × 3/13 = ___/13"),
        dict(q=f'Partition 3 2/5.<div class="vis">{pwf(M(3, 2, 5), [None, None], r=50, fs=26)}</div>', a="3 and 2/5", slide="Partition 3 2/5."),
        dict(q=f'Write a mixed number.<div class="vis">{E((6, 5), "=", MIX(5), fs=48)}</div>', a="1 1/5", slide="6/5 = ___ ___/5"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction: 2 1/4"), ("partition", "split a number into parts: 2 1/4 = 2 + 1/4"),
               ("integer", "a whole number: 0, 1, 2, 3")],
        svg=col(tree(2, 1, 4, 3, r=54, fs=28), E("6", "+", (3, 4), "=", M(6, 3, 4), fs=34), gap=6),
        rule="Partition the mixed number. Multiply the whole number. Multiply the fraction. Add the parts.",
        stem="I partition ___ into ___ and ___. ___ × ___ = ___. ___ × ___ = ___. The answer is ___.",
    ),
    ido=[
        dict(prompt="1 bottle holds 2 3/13 L of milk. Find the milk in 4 bottles.",
             svg=hrow(tree(2, 3, 13, 4), mxw(2, 3, 13, 4, unit="L")), a="8 + 12/13 = 8 12/13 L"),
        dict(prompt="Find 4 × 1 4/5.", svg=mxw(1, 4, 5, 4, fs=46), a="4 + 16/5 = 4 + 3 1/5 = 7 1/5"),
        dict(prompt="Find 2 1/3 × 5.", svg=mxw(2, 1, 3, 5, fs=46), a="10 + 5/3 = 10 + 1 2/3 = 11 2/3"),
    ],
    wedo=[
        dict(prompt="Find 3 × 5 2/7.", svg=mxw(5, 2, 7, 3, fs=46), a="15 + 6/7 = 15 6/7"),
        dict(prompt="Teddy says 5 × 2 3/5 = 10 15/5. Find the mistake.", svg=bubble("Teddy", ["5", "×", M(2, 3, 5), "=", M(10, 15, 5)], fs=36),
             work=vis(col(E((15, 5), "=", "box", fs=48), E("10", "+", "box", "=", "box", fs=48), gap=0)),
             a="15/5 is 3 wholes. 10 + 3 = 13"),
        dict(prompt="Find 8 × 1 1/6.", svg=mxw(1, 1, 6, 8, fs=46), a="8 + 8/6 = 8 + 1 2/6 = 9 2/6"),
        dict(prompt="1 bag of rice is 1 3/4 kg. Find the mass of 5 bags.", svg=mxw(1, 3, 4, 5, fs=46, unit="kg"),
             a="5 + 15/4 = 5 + 3 3/4 = 8 3/4 kg"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4 × 2 1/5.", svg=mxw(2, 1, 5, 4, fs=48), a="8 + 4/5 = 8 4/5"),
        dict(stars=1, prompt="Find 3 × 8 2/7.", svg=mxw(8, 2, 7, 3, fs=48), a="24 + 6/7 = 24 6/7"),
        dict(stars=1, prompt="Find 2 × 4 3/10.", svg=mxw(4, 3, 10, 2, fs=48), a="8 + 6/10 = 8 6/10"),
        dict(stars=2, prompt="Find 5 × 2 2/3.", svg=mxw(2, 2, 3, 5, fs=46), a="10 + 10/3 = 10 + 3 1/3 = 13 1/3"),
        dict(stars=2, prompt="Find 4 3/7 × 5.", svg=mxw(4, 3, 7, 5, fs=46), a="20 + 15/7 = 20 + 2 1/7 = 22 1/7"),
        dict(stars=2, prompt="Eva drinks 1 1/3 L of water each day. Find the total for 7 days.", svg=mxw(1, 1, 3, 7, fs=46, unit="L"),
             a="7 + 7/3 = 7 + 2 1/3 = 9 1/3 L"),
        dict(stars=3, prompt="Ron says 5 × 3 2/11 = 3 × 5 2/11. Is Ron correct? Circle.",
             svg=col(E("5", "×", M(3, 2, 11), "=", MIX(11), fs=46), E("3", "×", M(5, 2, 11), "=", MIX(11), fs=46), gap=8),
             work=choices(["correct", "not correct"]), a="15 10/11 and 15 6/11. Not correct."),
        dict(stars=3, prompt="1 cake needs 1 3/8 kg of flour. Find the flour for 3 cakes.", svg=mxw(1, 3, 8, 3, fs=46, unit="kg"),
             a="3 + 9/8 = 3 + 1 1/8 = 4 1/8 kg"),
    ],
    exit=[
        dict(prompt="Find 1 1/7 × 3.", svg=mxw(1, 1, 7, 3, fs=46), a="3 + 3/7 = 3 3/7"),
        dict(prompt="Find 3 × 2 2/5.", svg=mxw(2, 2, 5, 3, fs=46), a="6 + 6/5 = 6 + 1 1/5 = 7 1/5"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 3 · Multiply a mixed number by an integer"
L["guide_url"] = "https://drive.google.com/file/d/15ip-2ahlhlnN2fglUy7hmN2XHCx-fnOG/view"
L["guide"] = guide(
    one="To multiply a mixed number by an integer, partition it: “I multiply the whole number and the fraction by the integer, then add.” A fraction part over 1 becomes a mixed number first.",
    dnm="multiply BOTH parts (the whole number and the fraction), and never leave a whole number + an improper fraction (10 15/5 is 13).",
    model="A part-whole tree: the mixed number on top, the whole number and the fraction below, each × the integer. Then 3 lines of working.",
    avoid="Always changing to an improper fraction (big numbers). Show it only to fast finishers. Multiplying only one part.",
    strands=["multiply facts", "primes", "place value", "add"],
    checks=["4 × 3/13 = 12/13 (fraction × integer).", "3 2/5 = 3 and 2/5 (partition).", "6/5 = 1 1/5 (improper to mixed)."],
    gate="if fraction × integer (last lesson) is not secure, reteach it first: every problem today needs it.",
    vocab=[("mixed number", "a whole number and a fraction: 2 1/4"), ("partition", "split a number into parts: 2 1/4 = 2 + 1/4"),
           ("integer", "a whole number: 0, 1, 2, 3")],
    words=["“How can you partition this mixed number?”", "“Multiply the whole number. Multiply the fraction.”",
           "“Is the fraction part more than 1? Change it first.”", "“Now add the parts.”"],
    routine="Line 1: whole number × integer. Line 2: fraction × integer (change it if it is over 1). Line 3: add the parts.",
    route=["Milk: 2 3/13 × 4. Tree: 2 × 4 = 8, 3/13 × 4 = 12/13. 8 12/13 L.", "4 × 1 4/5: 4 × 1 = 4, 4 × 4/5 = 16/5 = 3 1/5. 4 + 3 1/5 = 7 1/5.",
           "2 1/3 × 5: 10 + 5/3 = 10 + 1 2/3 = 11 2/3."],
    ido_watch=["<b>Multiplying only the whole number (4 × 1 4/5 = 4 4/5):</b> “Point to both branches. Multiply each part.”",
               "<b>Leaving 4 16/5:</b> “Is 16/5 less than 1? Change it first.”"],
    talk="A multiplies the whole number. B multiplies the fraction. Both add the parts. Swap.",
    wedo_watch=["<b>Teddy's 10 15/5:</b> “15/5 is 3 wholes. 10 + 3 = 13.”", "<b>Rice bags:</b> “5 × 3/4 = 15/4. How many wholes in 15/4?”"],
    stuck="Draw the tree. Cover the fraction branch: do the whole number first. Then uncover it.",
    indep="Check every student's first ★ problem within 2 minutes. Part-whole trees and a multiplication chart on the tables.",
    skip="Protect: partition, multiply both parts, add (fraction part less than 1). Leave the fraction parts over 1 (★★, ★★★) for later.",
    exits=["1 1/7 × 3 = 3 + 3/7 = 3 3/7. Shows: partitions, multiplies both parts, adds.",
           "3 × 2 2/5 = 6 + 6/5 = 7 1/5. Shows: changes a fraction part over 1 before adding."],
    show="Kim's work: “6 × 1 2/9 = 6 2/9.” “What mistake did Kim make?” (Kim multiplied only the whole number. 6 + 12/9 = 7 3/9.)",
    stems="“I partition ___ into ___ and ___.” “I multiply the whole number and the fraction by the integer.” “The fraction part is more than 1, so I change it, then add.”",
    support="Part-whole trees, fraction bars, a number line, a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "primes", "place value", "add"], "Give a multiplication chart for boxes 1 and 2 and grid paper for box 4.")
L["learn_guide"] = learn_note(
    ["mixed number", "partition", "integer"], "Partition the mixed number. Multiply both parts by the integer. Add the parts.",
    say="“2 1/4 is 2 and 1/4. Multiply each part by 3.”", student="“2 × 3 = 6. 1/4 × 3 = 3/4. The answer is 6 3/4.”",
    tier2="Point to each branch of the tree. Cover one branch at a time.",
    watch="Multiplying only the 2. Response: “Multiply both parts: the whole number and the fraction.”",
    ar=["mixed number", "partition", "integer"])


def mn(w, n, d, k, first="int", star="", tell=None, intro=None, tools=None, watch=None, tier2=None, unit="", **kw):
    """teacher wording for k × w n/d (first='int') or w n/d × k (first='mixed') by partitioning."""
    expr = f"{k} × {mx(w, n, d)}" if first == "int" else f"{mx(w, n, d)} × {k}"
    W_, p = w * k, n * k
    over = p >= d
    tot = W_ + p // d
    ans = mx(tot, p % d, d)
    steps = [f"Partition: {mx(w, n, d)} = {w} + {n}/{d}.", f"Multiply the whole number: {w} × {k} = {W_}.",
             f"Multiply the fraction: {n}/{d} × {k} = {p}/{d}."]
    if over:
        steps.append(f"{p}/{d} is more than 1: {p}/{d} = {mixed(p, d)}.")
    steps.append(f"Add the parts: {W_} + {mixed(p, d) if over else f'{p}/{d}'} = {ans}{unit}.")
    return P(intro or f"In this problem we find {expr}.",
             (star + " " if star else "") + "Partition. Multiply both parts. Add." + (" Change the fraction part first: it is over 1." if over else ""),
             steps,
             f"“What is the whole number? What is the fraction? Multiply each by {k}.”",
             f"“I partition {mx(w, n, d)} into {w} and {n}/{d}. {w} × {k} = {W_}. {n}/{d} × {k} = {p}/{d}. The answer is {ans}.”",
             "Point to the whole number branch, then the fraction branch. Chorus “both parts”.",
             tier2 or f"Draw the part-whole tree. Write “× {k}” on each branch. Cover one branch at a time.",
             watch or (f"Leaving {W_} {p}/{d}. Response: “Is {p}/{d} less than 1? Change it first.”" if over else
                       f"Multiplying only the whole number ({W_} {n}/{d}). Response: “Multiply both parts.”"),
             tools or [PW(mx(w, n, d), [str(w), f"{n}/{d}"]), NLJ(k, n, d) if over else FB(d, p, 1)],
             ar=("mixed number", "partition", "integer"), tell=tell, **kw)


finish5(L, {
    "prereq": [
        P("In this problem we find 4 × 3/13.", "Multiply the numerator. The denominator stays 13.",
          ["3 × 4 = 12.", "Keep the thirteenths: 12/13."],
          "“4 groups of 3/13. How many thirteenths?”", "“4 × 3/13 = ___/13.”",
          "Point to the numerator and the denominator.", "Shade 3 parts, 4 times, on a thirteenths bar.",
          "Writing 12/52. Response: “The parts are still thirteenths.”", [FB(13, 12), NLJ(4, 3, 13)], ar=["numerator", "denominator"],
          stuck="Gate: go back to fraction × integer on a bar (last lesson)."),
        P("In this problem we partition 3 2/5.", "A mixed number is a whole number and a fraction.",
          ["The whole number is 3.", "The fraction is 2/5."],
          "“What is the whole number? What is the fraction?”", "“3 2/5 = ___ and ___.”",
          "Point to 3, then to 2/5.", "Build it: 3 whole bars and 2 fifths.",
          "Writing 3 and 2. Response: “The second part is a fraction: 2/5.”", [PW("3 2/5", ["3", "2/5"])], ar=["partition", "mixed number"]),
        P("In this problem we write 6/5 as a mixed number.", "5 fifths make 1 whole.",
          ["5/5 = 1 whole.", "6 − 5 = 1 fifth left.", "6/5 = 1 1/5."],
          "“How many fifths make 1 whole?”", "“6/5 = ___ whole and ___ fifth.”",
          "Point to 1 on the number line.", "Count fifths on a number line 0 to 2.",
          "Writing 6 1/5. Response: “Take 5 fifths out for the whole.”", [NL(5, 2, 0, marks=["6/5"])], ar=["mixed number", "improper fraction"]),
    ],
    "ido": [
        mn(2, 3, 13, 4, first="mixed", unit=" L", intro="In this problem we find the milk in 4 bottles: 2 3/13 L in each.",
           tier2="Draw 4 bottles. Write 2 3/13 on each. Add the 2s, then the 3/13s."),
        mn(1, 4, 5, 4),
        mn(2, 1, 3, 5, first="mixed"),
    ],
    "wedo": [
        mn(5, 2, 7, 3),
        P("In this problem we find Teddy's mistake: 5 × 2 3/5 = 10 15/5.", "15/5 is more than 1. Change it to wholes.",
          ["10 is correct: 2 × 5 = 10.", "15/5 = 3 wholes.", "Add: 10 + 3 = 13."],
          "“Is 15/5 less than 1?”", "“15/5 = ___. 10 + ___ = ___.”",
          "Pre-teach “mistake”. Point to 15/5.", "Count fifths in groups of 5: 3 wholes.",
          "Agreeing with Teddy. Response: “A mixed number has a fraction less than 1.”", [NLJ(3, 5, 5), PW("5 × 2 3/5", ["10", "15/5"])],
          ar=["mixed number", "improper fraction"]),
        mn(1, 1, 6, 8, tier2="Use the multiplication chart: 1 × 8 = 8. Count 6s to 8."),
        mn(1, 3, 4, 5, unit=" kg", intro="In this problem we find the mass of 5 bags of rice: 1 3/4 kg each."),
    ],
    "youdo": [
        mn(2, 1, 5, 4, star="★", tell="“Partition first: 2 and 1/5. Multiply each by 4.”"),
        mn(8, 2, 7, 3, star="★", tell="“8 × 3 first. Then 2/7 × 3.”"),
        mn(4, 3, 10, 2, star="★", tell="“Multiply both parts by 2. Then add.”"),
        mn(2, 2, 3, 5, star="★★", tell="“10/3 is more than 1. Change it, then add.”"),
        mn(4, 3, 7, 5, first="mixed", star="★★", tell="“15/7: how many wholes? Change it, then add.”"),
        mn(1, 1, 3, 7, first="mixed", star="★★", unit=" L", intro="In this problem we find the water Eva drinks in 7 days: 1 1/3 L each day.",
           tell="“7 days: multiply 1 1/3 by 7.”"),
        P("In this problem we check Ron: 5 × 3 2/11 and 3 × 5 2/11.", "★★★ Work out both. The mixed number is not the same.",
          ["5 × 3 = 15. 5 × 2/11 = 10/11. 15 10/11.", "3 × 5 = 15. 3 × 2/11 = 6/11. 15 6/11.",
           "15 10/11 is not 15 6/11. Ron is not correct."],
          "“Which number is the mixed number each time?”", "“5 × 3 2/11 = ___. 3 × 5 2/11 = ___. Ron is ___.”",
          "Pre-teach “correct”. Point to each mixed number.", "Draw 2 trees side by side. Do one at a time.",
          "Saying “yes, the same numbers”. Response: “Work out both. Are the fractions the same?”",
          [PW("3 2/11", ["3", "2/11"]), PW("5 2/11", ["5", "2/11"])], ar=["mixed number", "partition"],
          tell="“Work out both sides. Then compare.”"),
        mn(1, 3, 8, 3, first="mixed", star="★★★", unit=" kg", intro="In this problem we find the flour for 3 cakes: 1 3/8 kg each.",
           tell="“3 cakes: multiply 1 3/8 by 3. Check the eighths.”"),
    ],
    "exit": [
        mn(1, 1, 7, 3, first="mixed", reveals="Partitions, multiplies both parts and adds (3 3/7)."),
        mn(2, 2, 5, 3, reveals="Changes the fraction part 6/5 = 1 1/5 before adding (7 1/5)."),
    ],
})
