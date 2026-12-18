"""G4 · Decimal sequences (support block). WRM Y5 Summer Block 3 (Decimals) Step 9.
Sources: the step's Guide D teaching guide, teaching slides (rules and 'term'; 2.7, 2.9 = add 0.2; 16.8 + 0.4 = 17.2 by
exchange; 0.7 = 70 hundredths so subtract 0.02; 10.2 to 10.92 in + 0.12 jumps) and worksheet (number lines, write the
rule, next terms, money). Rules stay in words (add 0.2, subtract 0.3). Money is Qatari: QR 1.50 (Tim, 24 Nov).
Pictures are our own: terms in boxes with a jump arrow between, a decimal number line, a place value chart."""
from defs._yb17 import (BOX, SBOX, choices, finish, warm_guide, guide, learn_guide, xeq, col, n_gen, stack, MC, markall, vis,
                        seq, dline, pvdec, n_seq, nl_dec, pv_dec, wcompare, frame, W)

FR = lambda *t: "".join(f'<p class="frame">{x.replace("{B}", BOX)}</p>' for x in t)

L = dict(
    id="G4_Decimal_sequences", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "coins", "grid"],
    grade="Grade 4",
    title="Decimal sequences",
    ican="I can find the rule of a decimal sequence and the next terms.",
    ccss="",
    wrm="WRM Year 5 · Summer Block 3 · Step 9",
    student_intro="In this lesson we will find the rule and the next terms of a decimal sequence.",
    warm4=[
        dict(q='<p class="big">9 × 7 =</p>', a="63", slide="9 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Circle the multiple of 6.{choices(["26", "32", "42", "50"])}', a="42", slide="Circle the multiple of 6: 26, 32, 42, 50",
             strand="Multiples", when="last month"),
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{wcompare((3, 8), (5, 8))}</div>', a="3/8 &lt; 5/8",
             slide="Write <, > or =: 3/8 ___ 5/8", strand="Fractions", when="last week"),
        dict(q='<p class="big">72 ÷ 8 =</p>', a="9", slide="72 ÷ 8 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find the next term.<div class="vis">{seq([3, 7, 11, None], "+ 4", fs=44, bw=74, bh=70, gap=30, step_fs=26)}</div>', a="15", slide="3, 7, 11, ___ (add 4)"),
        dict(q='<p class="big">8.9 + 0.4 =</p>', a="9.3", slide="8.9 + 0.4 = ___", calc=True),
        dict(q=f'Write 0.7 in hundredths.<div class="vis">{xeq(["0.7", "=", (None, 100)], fs=40)}</div>', a="70/100", slide="0.7 = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("sequence", "numbers in order that follow a rule"), ("term", "each number in a sequence"),
               ("rule", "what we do each time: add 0.2")],
        svg=seq([2.7, 2.9, 3.1, 3.3], "+ 0.2", fs=36, bw=100, gap=50),
        rule="Find the step between two terms: that is the rule. Check it works every time. Use the rule to find the next term.",
        stem="The sequence is increasing. The rule is add ___. The next term is ___.",
    ),
    ido=[
        dict(prompt="Find the rule. Find the next term.", svg=seq([2.7, 2.9, 3.1, None], "", fs=36, bw=100, gap=50),
             work=FR("Rule: add {B}"), a="add 0.2; 3.3"),
        dict(prompt="The rule is add 0.4. Find the next term.", svg=stack(seq([16.0, 16.4, 16.8, None], "+ 0.4", fs=34, bw=110, gap=48),
                                                                          pvdec([("1", "6", "8"), ("", "", "4"), (None, None, None)], cols=("T", "O", "t"), cw=96, rh=64, fs=38)),
             a="16.8 + 0.4 = 17.2 (12 tenths = 1 one and 2 tenths)"),
        dict(prompt="Find the rule. Find the next term.", svg=seq(["13.74", "13.72", "13.70", None], "", fs=34, bw=124, gap=46),
             work=FR("Rule: subtract {B}"), a="subtract 0.02; 13.68 (0.70 is 70 hundredths)"),
    ],
    wedo=[
        dict(prompt="Find the next 2 terms.", svg=dline(1.0, 2.2, 0.1, labels=[1.0, 1.2, 1.4, 1.6, 2.2], jumps=[(1.2, 1.4, "+ 0.2"), (1.4, 1.6, "+ 0.2")],
                                                          blank=[1.8, 2.0], Wd=600), a="1.8, 2.0"),
        dict(prompt="Find the rule. Find the next term.", svg=seq([2.4, 2.1, 1.8, None], "", fs=36, bw=100, gap=50), work=FR("Rule: subtract {B}"),
             a="subtract 0.3; 1.5"),
        dict(prompt="Find the rule. Find the next term.", svg=seq(["10.2", "10.32", "10.44", None], "", fs=34, bw=124, gap=46), work=FR("Rule: add {B}"),
             a="add 0.12; 10.56"),
        dict(prompt="Rashid says the next term is 4.10. Is Rashid right?", svg=seq([4.7, 4.8, 4.9, "4.10"], "+ 0.1", fs=36, bw=100, gap=50),
             work=choices(["Yes", "No"]), a="No. 4.9 + 0.1 = 5.0 (10 tenths = 1 one)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the next 2 terms.", svg=dline(0.1, 1.3, 0.1, labels=[0.1, 0.3, 0.5, 0.7, 1.3], jumps=[(0.3, 0.5, "+ 0.2"), (0.5, 0.7, "+ 0.2")],
                                                                   blank=[0.9, 1.1], Wd=600), a="0.9, 1.1"),
        dict(stars=1, prompt="Find the next term.", svg=seq([5.5, 5.4, 5.3, None], "− 0.1", fs=36, bw=100, gap=50), a="5.2"),
        dict(stars=1, prompt="Find the next term.", svg=seq([4.5, 4.7, 4.9, None], "+ 0.2", fs=36, bw=100, gap=50), a="5.1"),
        dict(stars=2, prompt="Find the rule.", svg=seq(["3.25", "3.30", "3.35", "3.40"], "", fs=34, bw=110, gap=46), work=FR("Rule: add {B}"), a="add 0.05"),
        dict(stars=2, prompt="Find the next 2 terms.", svg=seq([7.9, 7.6, 7.3, None, None], "", fs=34, bw=92, gap=40), work=FR("Rule: subtract {B}"),
             a="subtract 0.3; 7.0, 6.7"),
        dict(stars=2, prompt="Sara saves QR 1.50 each week. Write the amounts in QR for week 3 and week 4.",
             svg=seq(["1.50", "3.00", None, None], "+ 1.50", fs=34, bw=96, gap=40, step_fs=22), a="QR 4.50, QR 6.00"),
        dict(stars=3, prompt="Find the missing terms.", svg=seq([1.4, None, 2.0, None, 2.6], "", fs=34, bw=92, gap=40), work=FR("Rule: add {B}"),
             a="add 0.3; 1.7, 2.3"),
        dict(stars=3, prompt="The rule is add 0.9. Find the 5th term.", svg=seq([0.9, 1.8, 2.7, None, None], "+ 0.9", fs=34, bw=92, gap=40),
             a="3.6, then 4.5 (the 5th term)"),
    ],
    exit=[
        dict(prompt="Find the rule. Find the next term.", svg=seq(["2.36", "2.39", "2.42", None], "", fs=34, bw=110, gap=46), work=FR("Rule: add {B}"),
             a="add 0.03; 2.45"),
        dict(prompt="Find the rule. Find the next term.", svg=seq(["19", "18.4", "17.8", None], "", fs=34, bw=110, gap=46), work=FR("Rule: subtract {B}"),
             a="subtract 0.6; 17.2"),
    ],
)
markall(L)

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 9 · Decimal sequences"
L["guide_url"] = "https://drive.google.com/file/d/1p3wJ2cEuxrKP0tfvzR6RA_5MyyG3X-Ai/view"
L["guide"] = guide(
    one="A decimal sequence changes by the same amount each time: find that step (the rule), check it, then use it: “The sequence is increasing. The rule is add 0.2. The next term is 3.3.”",
    dnm="at a boundary, exchange: 12 tenths = 1 one and 2 tenths, so 16.8 + 0.4 = 17.2, never 16.12. Check the rule works for every term, not just one gap.",
    model="Terms in boxes with a jump arrow labeled with the step; a number line with the step above each jump; a place value chart only for the exchange.",
    avoid="Algebra rules (the nth term). Reading digits after the point like whole numbers past 9 (4.10 after 4.9).",
    strands=["multiply facts", "multiples", "compare fractions", "division facts"],
    checks=["Whole number sequence: 3, 7, 11, ___ (add 4).", "Add a decimal: 8.9 + 0.4 = 9.3.", "Tenths and hundredths: 0.7 = 70 hundredths."],
    gate="if 8.9 + 0.4 is not secure, count on in tenths on a number line from 1.2 (instructional assistant pre-teach), then a decreasing line from 2.4.",
    vocab=[("sequence", "numbers in order that follow a rule"), ("term", "each number in a sequence"), ("rule", "what we do each time: add 0.2")],
    words=["“Are the terms increasing or decreasing?”", "“What is the step between two terms? That is the rule.”",
           "“Does the rule work every time?”", "“We have 12 tenths. 10 tenths make 1 one.”"],
    routine="Read the terms, find the step, say the rule, check it, jump on. Choral, partner, alone.",
    route=["2.7, 2.9, 3.1: the step is 0.2; next 3.3.", "16.8 + 0.4: 12 tenths, exchange 10 tenths for 1 one: 17.2.",
           "13.74, 13.72, 13.70: subtract 0.02; 0.70 is 70 hundredths, so 13.68."],
    ido_watch=["<b>16.12 after 16.8</b>: “12 tenths = 1 one and 2 tenths.”", "<b>Rule from one gap</b>: “Check it works every time.”"],
    talk="Partner A finds the rule, partner B checks it on every gap and finds the next term; then swap. Stem: “The rule is ___. The next term is ___.”",
    wedo_watch=["<b>Adding when the sequence decreases</b>: “Are the terms getting bigger or smaller?”", "<b>Agreeing with Rashid</b> (4.10): “10 tenths make 1 one.”"],
    stuck="Mark the step above each jump on a number line, then count on (or back).",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and a place value chart (ones, tenths, hundredths) ready.",
    skip="Protect: find the rule and continue with tenths, including one boundary. Leave hundredths rules and the money problem for later.",
    exits=["2.36, 2.39, 2.42: add 0.03; next 2.45. Shows: a hundredths rule.", "19, 18.4, 17.8: subtract 0.6; next 17.2. Shows: a decreasing rule across a boundary."],
    show="Show 5.6, 5.8, ___. “What is the next term? Watch the boundary.” (6.0: 10 tenths = 1 one.)",
    stems="“The sequence is increasing / decreasing.” · “The rule is add / subtract ___.” · “The next term is ___.”",
    support="Number lines in tenths, a place value chart with counters, the Money tool for the QR problem.",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiples", "compare fractions", "division facts"],
                             "Give a multiplication chart for boxes 1, 2 and 4 and fraction strips for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find the rule and the next terms of a decimal sequence.",
    point="Each jump is the same: + 0.2. That step is the rule. 2.9 + 0.2 = 3.1 because 9 tenths and 2 tenths make 11 tenths = 1 one and 1 tenth.",
    ell="Pre-teach sequence, term, rule. Point to each box: “term”; to each arrow: “rule”. Frame: “The rule is add ___.”",
    student="“The sequence is increasing. The rule is add 0.2. The next term is 3.3.” Choral, partner, alone.",
    tier2="Number line in tenths: jump 0.2 each time with a finger and say each term.",
    watch="Students who write 2.11 after 2.9. Response: “11 tenths. 10 tenths make 1 one.”")

NL = lambda lo, hi, st, j: [nl_dec(lo, hi, st, j)]
NOTES = {
    "prereq": [
        n_gen("We find the next term.", "The step is + 4 every time: 3, 7, 11, so 11 + 4 = 15.", ["Find the step: 3 to 7 is + 4.", "Check: 7 to 11 is + 4.", "11 + 4 = 15."],
              "Frame: “The rule is add ___.”", "Count on 4 from 11 on a number line.", "Writing 12 (+ 1). Response: “What is the step every time?”",
              [{"k": "numberline", "from": 0, "to": 16, "step": 1, "jumps": [[3, 7, "+ 4"], [7, 11, "+ 4"], [11, 15, "+ 4"]]}], you=False),
        n_gen("We add 0.4 to 8.9.", "9 tenths + 4 tenths = 13 tenths = 1 one and 3 tenths, so 8.9 + 0.4 = 9.3.",
              ["Add the tenths: 9 + 4 = 13 tenths.", "13 tenths = 1 one and 3 tenths.", "8 + 1 = 9: write 9.3."], "Frame: “___ tenths = 1 one and ___ tenths.”",
              "Place value chart: 9 tenth counters and 4 more; exchange 10.", "Writing 8.13. Response: “13 tenths. 10 tenths make 1 one.”",
              [pv_dec("8.9"), nl_dec(8.5, 9.5, 0.1, [[8.9, 9.3, "+ 0.4"]])], you=False,
              stuck="Gate: if this is not secure, count on in tenths on a number line first."),
        n_gen("We write 0.7 in hundredths.", "1 tenth = 10 hundredths, so 7 tenths = 70 hundredths: 0.7 = 0.70.", ["0.7 is 7 tenths.", "1 tenth = 10 hundredths.", "Write 70."],
              "Frame: “7 tenths = ___ hundredths.”", "Decimal grid: shade 7 columns, count the squares.", "Writing 7. Response: “How many hundredths in 1 tenth?”",
              [{"k": "decimalgrid", "shaded": 70}], you=False),
    ],
    "ido": [
        n_seq([2.7, 2.9, 3.1], 0.2, "3.1 + 0.2 = 3.3", you=False, say="“2.7 to 2.9 is 2 tenths. 2.9 to 3.1 is 2 tenths. The rule is add 0.2.”",
              student="“The rule is add 0.2. The next term is 3.3.”"),
        n_seq([16.0, 16.4, 16.8], 0.4, "16.8 + 0.4 = 17.2", you=False, intro="We find the next term across a boundary.",
              point="8 tenths + 4 tenths = 12 tenths. 10 tenths make 1 one, so 16.8 + 0.4 = 17.2, not 16.12.",
              say="“12 tenths. Can we exchange? 10 tenths make 1 one.”", student="“16.8 + 0.4 = 17.2.”",
              watch="Writing 16.12. Response: “12 tenths = 1 one and 2 tenths.”"),
        n_seq([13.74, 13.72, 13.70], -0.02, "13.70 − 0.02 = 13.68", places=2, you=False,
              say="“0.70 is 70 hundredths. 70 − 2 = 68 hundredths.”", student="“The rule is subtract 0.02. The next term is 13.68.”",
              watch="Stuck at 13.70 − 0.02. Response: “0.70 is 70 hundredths. Take away 2.”"),
    ],
    "wedo": [
        n_seq([1.2, 1.4, 1.6], 0.2, "1.8, then 2.0", you=False, intro="We find the next 2 terms on the number line."),
        n_seq([2.4, 2.1, 1.8], -0.3, "1.8 − 0.3 = 1.5", you=False),
        n_seq([10.2, 10.32, 10.44], 0.12, "10.44 + 0.12 = 10.56", places=2, you=False,
              tier2="Write 10.2 as 10.20 first, so every term has hundredths.", watch="Reading 10.2 to 10.32 as + 30. Response: “10.2 = 10.20. Count hundredths.”"),
        n_gen("We check what Rashid says.", "4.9 + 0.1 = 10 tenths more than 4 = 5.0. 4.10 is not right: 10 tenths make 1 one.",
              ["The rule is add 0.1.", "4.9 + 0.1: 9 tenths + 1 tenth = 10 tenths.", "10 tenths = 1 one: 5.0.", "Circle No."],
              "Frame: “I do not agree because ___.”", "Number line from 4.5 to 5.2: jump 0.1 from 4.9.",
              "Agreeing because 9 + 1 = 10. Response: “10 tenths make 1 one.”", [nl_dec(4.5, 5.2, 0.1, [[4.7, 4.8, "+ 0.1"], [4.8, 4.9, "+ 0.1"], [4.9, 5.0, "+ 0.1"]]), pv_dec("4.9")], you=False),
    ],
    "youdo": [
        n_seq([0.3, 0.5, 0.7], 0.2, "0.9, then 1.1", intro="We find the next 2 terms on the number line.", tell="“Jump 0.2 each time. Watch 1 whole.”"),
        n_seq([5.5, 5.4, 5.3], -0.1, "5.3 − 0.1 = 5.2", tell="“The terms get smaller. Subtract.”"),
        n_seq([4.5, 4.7, 4.9], 0.2, "4.9 + 0.2 = 5.1", tell="“9 tenths + 2 tenths = 11 tenths = 1 one and 1 tenth.”"),
        n_seq([3.25, 3.30, 3.35, 3.40], 0.05, "the rule is add 0.05", places=2, intro="We find the rule.",
              tell="“Look at the hundredths. 3.25 to 3.30 is 5 hundredths.”"),
        n_seq([7.9, 7.6, 7.3], -0.3, "7.0, then 6.7", tell="“Subtract 0.3 twice. 7.3 − 0.3 = 7.0.”"),
        n_gen("We find Sara's savings in week 3 and week 4.", "Each week adds QR 1.50: QR 3.00 + QR 1.50 = QR 4.50; QR 4.50 + QR 1.50 = QR 6.00.",
              ["The rule is add QR 1.50.", "QR 3.00 + QR 1.50 = QR 4.50.", "QR 4.50 + QR 1.50 = QR 6.00."], "Frame: “In week 3 Sara has QR ___.”",
              "Money tool: add a QR 1 note and 0.50 each week.", "Writing QR 4.00. Response: “Add the 50 dirhams too.”",
              [{"k": "coins", "bills": [1, 1, 1], "coins": [0.5, 0.5, 0.5], "total": True}], tell="“Each week Sara adds QR 1.50.”"),
        n_seq([1.4, 2.0, 2.6], 0.3, "1.7 and 2.3", intro="We find the missing terms.",
              point="1.4 to 2.0 is 0.6 in 2 equal jumps, so each jump is 0.3. 1.4 + 0.3 = 1.7; 2.0 + 0.3 = 2.3.",
              steps=["1. 1.4 to 2.0 is 0.6.", "2. 2 jumps: 0.6 ÷ 2 = 0.3.", "3. 1.4 + 0.3 = 1.7.", "4. 2.0 + 0.3 = 2.3."],
              tell="“Two jumps make 0.6. Find one jump.”", reveals="Finds the rule from terms that are not next to each other."),
        n_seq([0.9, 1.8, 2.7], 0.9, "3.6, then 4.5", intro="We find the 5th term.", tell="“Count the terms: the 5th box is the answer.”",
              watch="Writing 3.6 as the answer. Response: “That is the 4th term. Jump once more.”", reveals="Continues a sequence to a given term."),
    ],
    "exit": [
        n_seq([2.36, 2.39, 2.42], 0.03, "2.42 + 0.03 = 2.45", places=2, you=False, reveals="Finds a hundredths rule and continues."),
        n_seq([19.0, 18.4, 17.8], -0.6, "17.8 − 0.6 = 17.2", you=False, reveals="Finds a decreasing rule across a boundary."),
    ],
}


def sup(c, v, say, tools):
    return dict(concrete=c, visual=v, say=say, tools=tools)


PV = "Place value chart with ones and tenths counters."
NLD = lambda lo, hi, st, j=(), pl=1: nl_dec(lo, hi, st, j, pl)
SUP = {
    "prereq": [
        sup(["Make towers of 3, 7 and 11 cubes.", "Each tower is 4 more: add 4 cubes."], ["Number line: draw the jumps of 4."], "“The step is the same every time.”",
            [{"k": "numberline", "from": 0, "to": 16, "step": 1, "jumps": [[3, 7, "+ 4"], [7, 11, "+ 4"], [11, 15, "+ 4"]]}]),
        sup([PV, "Show 8.9; add 4 tenths: 13 tenths.", "Exchange 10 tenths for 1 one: 9.3."], ["Number line in tenths: jump 0.4 from 8.9 (1 to 9.0, 3 more)."], "“10 tenths make 1 one.”",
            [pv_dec("8.9"), NLD(8.5, 9.5, 0.1, [[8.9, 9.3, "+ 0.4"]])]),
        sup(["Decimal grid: shade 7 columns (7 tenths).", "Count the small squares: 70."], ["Draw a bar of 10 tenths, each split into 10."], "“1 tenth is 10 hundredths.”", [{"k": "decimalgrid", "shaded": 70}]),
    ],
    "ido": [
        sup([PV, "Show 2.7; add 2 tenths each time: 2.9, 3.1 (exchange), 3.3."], ["Number line in tenths with jumps of 0.2."], "“Each jump is 2 tenths.”", [pv_dec("2.7"), NLD(2.5, 3.5, 0.1, [[2.7, 2.9, "+ 0.2"], [2.9, 3.1, "+ 0.2"], [3.1, 3.3, "+ 0.2"]])]),
        sup([PV, "Show 16.8; add 4 tenths: 12 tenths.", "Exchange 10 tenths for 1 one: 17.2."], ["Number line 16.0 to 17.6 in tenths; jump 0.4 from 16.8."], "“12 tenths is 1 one and 2 tenths.”", [pv_dec("16.8", ("T", "O", "t")), NLD(16.0, 17.6, 0.1, [[16.8, 17.2, "+ 0.4"]])]),
        sup(["Place value chart with hundredths: show 13.70.", "Take 2 hundredths: exchange 1 tenth for 10 hundredths."], ["Number line 13.64 to 13.76 in hundredths; jump back 0.02."], "“0.70 is 70 hundredths; take 2.”", [pv_dec("13.70", ("T", "O", "t", "h")), NLD(13.64, 13.76, 0.01, [[13.70, 13.68, "− 0.02"]], 2)]),
    ],
    "wedo": [
        sup([PV, "Show 1.6; add 2 tenths twice: 1.8, 2.0."], ["Number line: continue the jumps of 0.2."], "“1.8 + 0.2 is 20 tenths: 2 ones.”", [NLD(1.0, 2.2, 0.1, [[1.6, 1.8, "+ 0.2"], [1.8, 2.0, "+ 0.2"]])]),
        sup([PV, "Show 2.4 and take 3 tenths each time: 2.1, 1.8, 1.5."], ["Number line: jumps back of 0.3."], "“The terms get smaller: subtract.”", [pv_dec("1.8"), NLD(1.2, 2.6, 0.1, [[2.4, 2.1, "− 0.3"], [2.1, 1.8, "− 0.3"], [1.8, 1.5, "− 0.3"]])]),
        sup(["Place value chart with hundredths: show 10.20.", "Add 1 tenth and 2 hundredths each time."], ["Write 10.20 under 10.32; count on 12 hundredths."], "“10.2 is 10.20.”", [pv_dec("10.44", ("T", "O", "t", "h")), NLD(10.2, 10.6, 0.02, [[10.44, 10.56, "+ 0.12"]], 2)]),
        sup([PV, "Show 4.9; add 1 tenth: 10 tenths.", "Exchange 10 tenths for 1 one: 5.0."], ["Number line 4.5 to 5.2: jump 0.1 from 4.9 lands on 5."], "“10 tenths make 1 one, so it is 5.0.”", [pv_dec("4.9"), NLD(4.5, 5.2, 0.1, [[4.9, 5.0, "+ 0.1"]])]),
    ],
    "youdo": [
        sup([PV, "Show 0.7; add 2 tenths: 0.9; add 2 more: 1.1 (exchange)."], ["Number line: 2 more jumps of 0.2."], "“10 tenths make 1 whole.”", [NLD(0.1, 1.3, 0.1, [[0.7, 0.9, "+ 0.2"], [0.9, 1.1, "+ 0.2"]])]),
        sup([PV, "Show 5.3; take 1 tenth."], ["Number line: jump back 0.1."], "“1 tenth less.”", [pv_dec("5.3"), NLD(5.0, 5.6, 0.1, [[5.3, 5.2, "− 0.1"]])]),
        sup([PV, "Show 4.9; add 2 tenths: 11 tenths.", "Exchange 10 tenths for 1 one: 5.1."], ["Number line 4.4 to 5.2: jump 0.2 from 4.9."], "“11 tenths is 1 one and 1 tenth.”", [pv_dec("4.9"), NLD(4.4, 5.2, 0.1, [[4.9, 5.1, "+ 0.2"]])]),
        sup(["Place value chart with hundredths: show 3.25.", "Add 5 hundredths: 3.30 (exchange 10 hundredths)."], ["Number line in hundredths 3.25 to 3.40, jumps of 0.05."], "“Look at the hundredths.”", [pv_dec("3.25", ("O", "t", "h")), NLD(3.2, 3.45, 0.05, [[3.25, 3.30, "+ 0.05"], [3.30, 3.35, "+ 0.05"], [3.35, 3.40, "+ 0.05"]], 2)]),
        sup([PV, "Show 7.3; take 3 tenths: 7.0; take 3 more: exchange 1 one, 6.7."], ["Number line: 2 jumps back of 0.3."], "“7.0 − 0.3: exchange 1 one for 10 tenths.”", [NLD(6.5, 8.0, 0.1, [[7.3, 7.0, "− 0.3"], [7.0, 6.7, "− 0.3"]])]),
        sup(["Money: QR 1 note and 50 dirham coin each week.", "Add week by week and count."], ["Table: week 1 QR 1.50, week 2 QR 3.00, week 3 ?, week 4 ?"], "“Each week adds QR 1.50.”", [{"k": "coins", "bills": [1, 1, 1, 1], "coins": [0.5, 0.5, 0.5, 0.5], "total": True}]),
        sup([PV, "Show 1.4. Add 3 tenths twice: 2.0. So 1 jump is 3 tenths."], ["Number line: 1.4 to 2.0 split into 2 equal jumps."], "“2 equal jumps make 0.6.”", [NLD(1.2, 2.8, 0.1, [[1.4, 1.7, "+ 0.3"], [1.7, 2.0, "+ 0.3"], [2.0, 2.3, "+ 0.3"], [2.3, 2.6, "+ 0.3"]])]),
        sup([PV, "Show 2.7; add 9 tenths: 3.6; add 9 more: 4.5."], ["Number the boxes 1st to 5th; jumps of 0.9."], "“The 5th box is the 5th term.”", [NLD(0, 5, 0.1, [[2.7, 3.6, "+ 0.9"], [3.6, 4.5, "+ 0.9"]])]),
    ],
    "exit": [
        sup(["Place value chart with hundredths: show 2.42; add 3 hundredths."], ["Number line in hundredths: jumps of 0.03."], "“The step is 3 hundredths.”", [pv_dec("2.42", ("O", "t", "h")), NLD(2.3, 2.5, 0.01, [[2.42, 2.45, "+ 0.03"]], 2)]),
        sup([PV, "Show 17.8; take 6 tenths: 17.2."], ["Number line 17.0 to 19.0: jumps back of 0.6."], "“Decreasing: subtract 0.6.”", [pv_dec("17.8", ("T", "O", "t")), NLD(17.0, 19.0, 0.1, [[19, 18.4, "− 0.6"], [18.4, 17.8, "− 0.6"], [17.8, 17.2, "− 0.6"]])]),
    ],
}
for sec, lst in SUP.items():
    assert len(lst) == len(NOTES[sec]), (sec, len(lst))
    for d, sp in zip(NOTES[sec], lst):
        d["support"] = sp
finish(L, NOTES)

from lessons import _gd
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 7.", steps=["10 × 7 = 70.", "Take away 1 seven: 63."], point="9 sevens is 1 seven less than 10 sevens.",
        ell="Frame: “9 × 7 = 63.”", tier2="Multiplication chart: row 9, column 7.", watch="Writing 56 or 64. Response: “10 sevens take away 1 seven.”", tools=[{"k": "multchart", "hit": [9, 7]}],
        support=sup(["Make 9 rows of 7 counters.", "Add a 10th row (70), then take it away."], ["Draw a 9 by 7 array."], "“70 − 7 = 63.”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    _gd(intro="In this box we find a multiple of 6.", steps=["Count in 6s: 6, 12, 18, 24, 30, 36, 42.", "42 is in the count.", "Circle 42."], point="A multiple of 6 is in the 6 times table: 7 × 6 = 42.",
        ell="Frame: “42 is a multiple of 6 because 7 × 6 = 42.”", tier2="Multiplication chart: the 6 column.", watch="Circling 26 (ends in 6). Response: “Is it in the 6 times table?”",
        tools=[{"k": "multchart", "col": 6}, {"k": "hundred", "multiples": 6}],
        support=sup(["Make groups of 6 cubes until you reach 42: 7 groups."], ["Shade the multiples of 6 on a hundred square."], "“Multiples of 6 are in the 6 times table.”", [{"k": "hundred", "multiples": 6}, {"k": "equalgroups", "groups": 7, "each": 6, "total": 42}])),
    _gd(intro="In this box we compare 3 eighths and 5 eighths.", steps=["Both are eighths.", "3 parts is fewer than 5 parts.", "Write <."], point="Same size parts: the fraction with more parts is greater.",
        ell="Frame: “3 eighths is less than 5 eighths.”", tier2="Fraction bars in eighths.", watch="Writing >. Response: “Count the shaded parts.”", tools=[{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}],
        support=sup(["Fraction strips: lay 3 eighth pieces and 5 eighth pieces.", "Compare the lengths."], ["Draw 2 bars in 8 parts; shade 3 and 5."], "“The parts are the same size, so count them.”", [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "fractionbar", "den": 8, "shaded": 5}])),
    _gd(intro="In this box we divide 72 by 8.", steps=["Think 8 × ? = 72.", "8 × 9 = 72.", "72 ÷ 8 = 9."], point="Division undoes multiplication: 72 shared into 8 groups is 9 in each.",
        ell="Frame: “72 ÷ 8 = 9.”", tier2="Multiplication chart: find 72 in the 8 column.", watch="Writing 8 or 7. Response: “Which 8s fact makes 72?”", tools=[{"k": "multchart", "col": 8, "hit": [9, 8]}],
        support=sup(["Share 72 counters into 8 groups (or make groups of 8)."], ["Bar model: 72 split into 8 equal parts."], "“8 groups of 9 make 72.”", [{"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "column", "op": "x", "a": "9", "b": "7"}],
        [{"k": "multchart", "col": 6}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 7, "each": 6, "total": 42}],
        [{"k": "fractionbar", "den": 8, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 8, "labels": "ends", "marks": [{"at": "3/8"}]}, {"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}],
        [{"k": "multchart", "col": 8, "hit": [9, 8]}, {"k": "array", "rows": 9, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 16, "step": 1, "jumps": [[3, 7, "+ 4"], [7, 11, "+ 4"], [11, 15, "+ 4"]]}, {"k": "hundred", "end": 100, "shade": [3, 7, 11, 15], "window": [1, 20]}, {"k": "ruletable", "rule": "+ 4", "inputs": [3, 7, 11], "outputs": [7, 11, 15]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": "8.9"}, {"k": "numberline", "from": 8.5, "to": 9.5, "step": 0.1, "decimals": 1, "jumps": [[8.9, 9.3, "+ 0.4"]]}, {"k": "zoomline", "n": "8.5", "from": "8.5", "to": "9.5", "levels": 1}],
        [{"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 2.3, "to": 3.5, "step": 0.2, "decimals": 1, "labels": "ends", "jumps": [[2.7, 2.9, "+ 0.2"], [2.9, 3.1, "+ 0.2"]]}, {"k": "zoomline", "n": "2.3", "from": "2.3", "to": "3.5", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "3.1"}],
        [{"k": "numberline", "from": 15.2, "to": 17.6, "step": 0.4, "decimals": 1, "labels": "ends", "jumps": [[16.0, 16.4, "+ 0.4"], [16.4, 16.8, "+ 0.4"]]}, {"k": "zoomline", "n": "15.2", "from": "15.2", "to": "17.6", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "16.8"}],
        [{"k": "numberline", "from": 13.66, "to": 13.78, "step": 0.02, "decimals": 2, "labels": "ends", "jumps": [[13.74, 13.72, "− 0.02"], [13.72, 13.7, "− 0.02"]]}, {"k": "zoomline", "n": "13.66", "from": "13.66", "to": "13.78", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "13.70"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0.8, "to": 2.0, "step": 0.2, "decimals": 1, "labels": "ends", "jumps": [[1.2, 1.4, "+ 0.2"], [1.4, 1.6, "+ 0.2"]]}, {"k": "zoomline", "n": "0.8", "from": "0.8", "to": 2, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.6"}],
        [{"k": "numberline", "from": 1.2, "to": 3.0, "step": 0.3, "decimals": 1, "labels": "ends", "jumps": [[2.4, 2.1, "− 0.3"], [2.1, 1.8, "− 0.3"]]}, {"k": "zoomline", "n": "1.2", "from": "1.2", "to": 3, "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "1.8"}],
        [{"k": "numberline", "from": 9.96, "to": 10.68, "step": 0.12, "decimals": 2, "labels": "ends", "jumps": [[10.2, 10.32, "+ 0.12"], [10.32, 10.44, "+ 0.12"]]}, {"k": "zoomline", "n": "9.96", "from": "9.96", "to": "10.68", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "10.44"}],
        [{"k": "numberline", "from": 4.5, "to": 5.2, "step": 0.1, "decimals": 1, "jumps": [[4.7, 4.8, "+ 0.1"], [4.8, 4.9, "+ 0.1"], [4.9, 5.0, "+ 0.1"]]}, {"k": "zoomline", "n": "4.5", "from": "4.5", "to": "5.2", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "4.9"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1.1, "step": 0.2, "decimals": 1, "labels": "ends", "jumps": [[0.3, 0.5, "+ 0.2"], [0.5, 0.7, "+ 0.2"]]}, {"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "zoomline", "n": 0, "from": 0, "to": "1.1", "levels": 1}],
        [{"k": "numberline", "from": 5.1, "to": 5.7, "step": 0.1, "decimals": 1, "labels": "ends", "jumps": [[5.5, 5.4, "− 0.1"], [5.4, 5.3, "− 0.1"]]}, {"k": "zoomline", "n": "5.1", "from": "5.1", "to": "5.7", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "5.3"}],
        [{"k": "numberline", "from": 4.1, "to": 5.3, "step": 0.2, "decimals": 1, "labels": "ends", "jumps": [[4.5, 4.7, "+ 0.2"], [4.7, 4.9, "+ 0.2"]]}, {"k": "zoomline", "n": "4.1", "from": "4.1", "to": "5.3", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "4.9"}],
        [{"k": "numberline", "from": 3.15, "to": 3.5, "step": 0.05, "decimals": 2, "labels": "ends", "jumps": [[3.25, 3.3, "+ 0.05"], [3.3, 3.35, "+ 0.05"], [3.35, 3.4, "+ 0.05"]]}, {"k": "zoomline", "n": "3.15", "from": "3.15", "to": "3.5", "levels": 2}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.40"}],
        [{"k": "numberline", "from": 6.7, "to": 8.5, "step": 0.3, "decimals": 1, "labels": "ends", "jumps": [[7.9, 7.6, "− 0.3"], [7.6, 7.3, "− 0.3"]]}, {"k": "zoomline", "n": "6.7", "from": "6.7", "to": "8.5", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "7.3"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [0.5, 0.5, 0.5], "total": True}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [1, 1, 1], "answer": 3}],
        [{"k": "numberline", "from": 0.8, "to": 3.2, "step": 0.3, "decimals": 1, "labels": "ends", "jumps": [[1.4, 1.7, "+ 0.3"], [2.0, 2.3, "+ 0.3"]]}, {"k": "zoomline", "n": "0.8", "from": "0.8", "to": "3.2", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.6"}],
        [{"k": "numberline", "from": 0, "to": 4.5, "step": 0.9, "decimals": 1, "labels": "ends", "jumps": [[0.9, 1.8, "+ 0.9"], [1.8, 2.7, "+ 0.9"]]}, {"k": "zoomline", "n": 0, "from": 0, "to": "4.5", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "2.7"}],
    ],
    "exit": [
        [{"k": "numberline", "from": 2.3, "to": 2.48, "step": 0.03, "decimals": 2, "labels": "ends", "jumps": [[2.36, 2.39, "+ 0.03"], [2.39, 2.42, "+ 0.03"]]}, {"k": "zoomline", "n": "2.3", "from": "2.3", "to": "2.48", "levels": 1}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.42"}],
        [{"k": "numberline", "from": 16.6, "to": 20.2, "step": 0.6, "decimals": 1, "labels": "ends", "jumps": [[19.0, 18.4, "− 0.6"], [18.4, 17.8, "− 0.6"]]}, {"k": "zoomline", "n": "16.6", "from": "16.6", "to": "20.2", "levels": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": "17.8"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "equalgroups", "groups": 7, "each": 6, "total": 42}, {"k": "hundred", "multiples": 6}),
        ([{"k": "fractionstrips", "dens": [1, 8], "shade": {"8": 3}}, {"k": "fractionbar", "den": 8, "shaded": 3}], {"k": "fractionbar", "den": 8, "shaded": 3}),
        ({"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}, {"k": "barmodel", "mode": "share", "total": 72, "groups": 8, "each": "?", "answer": 9}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 16, "step": 1, "jumps": [[3, 7, "+ 4"], [7, 11, "+ 4"], [11, 15, "+ 4"]]}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "jumps": [[3, 7, "+ 4"], [7, 11, "+ 4"], [11, 15, "+ 4"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "8.9"}, {"k": "numberline", "from": 8.5, "to": 9.5, "step": 0.1, "decimals": 1, "jumps": [[8.9, 9.3, "+ 0.4"]]}),
        ({"k": "decimalgrid", "shaded": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.7"}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "2.7"}, {"k": "numberline", "from": 2.5, "to": 3.5, "step": 0.1, "decimals": 1, "jumps": [[2.7, 2.9, "+ 0.2"], [2.9, 3.1, "+ 0.2"], [3.1, 3.3, "+ 0.2"]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": "16.8"}, {"k": "numberline", "from": 16.0, "to": 17.6, "step": 0.1, "decimals": 1, "jumps": [[16.8, 17.2, "+ 0.4"]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "13.70"}, {"k": "numberline", "from": 13.64, "to": 13.76, "step": 0.01, "decimals": 2, "jumps": [[13.7, 13.68, "− 0.02"]]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "1.6"}, {"k": "numberline", "from": 1.0, "to": 2.2, "step": 0.1, "decimals": 1, "jumps": [[1.6, 1.8, "+ 0.2"], [1.8, 2.0, "+ 0.2"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "1.8"}, {"k": "numberline", "from": 1.2, "to": 2.6, "step": 0.1, "decimals": 1, "jumps": [[2.4, 2.1, "− 0.3"], [2.1, 1.8, "− 0.3"], [1.8, 1.5, "− 0.3"]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "10.44"}, {"k": "numberline", "from": 10.2, "to": 10.6, "step": 0.02, "decimals": 2, "jumps": [[10.44, 10.56, "+ 0.12"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "4.9"}, {"k": "numberline", "from": 4.5, "to": 5.2, "step": 0.1, "decimals": 1, "jumps": [[4.9, 5.0, "+ 0.1"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "0.7"}, {"k": "numberline", "from": 0.1, "to": 1.3, "step": 0.1, "decimals": 1, "jumps": [[0.7, 0.9, "+ 0.2"], [0.9, 1.1, "+ 0.2"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "5.3"}, {"k": "numberline", "from": 5.0, "to": 5.6, "step": 0.1, "decimals": 1, "jumps": [[5.3, 5.2, "− 0.1"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "4.9"}, {"k": "numberline", "from": 4.4, "to": 5.2, "step": 0.1, "decimals": 1, "jumps": [[4.9, 5.1, "+ 0.2"]]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.25"}, {"k": "numberline", "from": 3.2, "to": 3.45, "step": 0.05, "decimals": 2, "jumps": [[3.25, 3.3, "+ 0.05"], [3.3, 3.35, "+ 0.05"], [3.35, 3.4, "+ 0.05"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "7.3"}, {"k": "numberline", "from": 6.5, "to": 8.0, "step": 0.1, "decimals": 1, "jumps": [[7.3, 7.0, "− 0.3"], [7.0, 6.7, "− 0.3"]]}),
        ({"k": "coins", "bills": [1, 1, 1, 1], "coins": [0.5, 0.5, 0.5, 0.5], "total": True}, {"k": "coins", "bills": [1, 1, 1], "coins": [0.5, 0.5, 0.5], "total": True}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "2.6"}, {"k": "numberline", "from": 1.2, "to": 2.8, "step": 0.1, "decimals": 1, "jumps": [[1.4, 1.7, "+ 0.3"], [1.7, 2.0, "+ 0.3"], [2.0, 2.3, "+ 0.3"], [2.3, 2.6, "+ 0.3"]]}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "2.7"}, {"k": "numberline", "from": 0, "to": 5, "step": 0.1, "decimals": 1, "jumps": [[2.7, 3.6, "+ 0.9"], [3.6, 4.5, "+ 0.9"]]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.42"}, {"k": "numberline", "from": 2.3, "to": 2.5, "step": 0.01, "decimals": 2, "jumps": [[2.42, 2.45, "+ 0.03"]]}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": "17.8"}, {"k": "numberline", "from": 17.0, "to": 19.0, "step": 0.1, "decimals": 1, "jumps": [[19, 18.4, "− 0.6"], [18.4, 17.8, "− 0.6"], [17.8, 17.2, "− 0.6"]]}),
    ],
})
# ---- end best tools ----
