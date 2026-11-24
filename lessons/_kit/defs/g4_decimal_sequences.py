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
        dict(q=f'Write &lt;, &gt; or =.<div class="vis">{wcompare((3, 4), (5, 8))}</div>', a="3/4 &gt; 5/8 (6/8 &gt; 5/8)",
             slide="Write <, > or =: 3/4 ___ 5/8", strand="Fractions", when="last week"),
        dict(q='<p class="big">5,280 ÷ 6 =</p>', a="880", slide="5,280 ÷ 6 = ___", strand="Divide", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Find the next term.<div class="vis">{seq([3, 7, 11, None], "+ 4", fs=34, bw=86, gap=44)}</div>', a="15", slide="3, 7, 11, ___ (add 4)"),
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
        dict(prompt="Tiny says the next term is 4.10. Is Tiny right?", svg=seq([4.7, 4.8, 4.9, "4.10"], "+ 0.1", fs=36, bw=100, gap=50),
             work=choices(["Yes", "No"]), a="No. 4.9 + 0.1 = 5.0 (10 tenths = 1 one)."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the next 2 terms.", svg=dline(0.1, 1.3, 0.1, labels=[0.1, 0.3, 0.5, 0.7, 1.3], jumps=[(0.3, 0.5, "+ 0.2"), (0.5, 0.7, "+ 0.2")],
                                                                   blank=[0.9, 1.1], Wd=600), a="0.9, 1.1"),
        dict(stars=1, prompt="Find the next term.", svg=seq([5.5, 5.4, 5.3, None], "− 0.1", fs=36, bw=100, gap=50), a="5.2"),
        dict(stars=1, prompt="Find the next term.", svg=seq([2.6, 2.8, 3.0, None], "+ 0.2", fs=36, bw=100, gap=50), a="3.2"),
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
    strands=["multiply facts", "multiples", "compare fractions", "divide 4 digits by 1 digit"],
    checks=["Whole number sequence: 3, 7, 11, ___ (add 4).", "Add a decimal: 8.9 + 0.4 = 9.3.", "Tenths and hundredths: 0.7 = 70 hundredths."],
    gate="if 8.9 + 0.4 is not secure, count on in tenths on a number line from 1.2 (TA pre-teach), then a decreasing line from 2.4.",
    vocab=[("sequence", "numbers in order that follow a rule"), ("term", "each number in a sequence"), ("rule", "what we do each time: add 0.2")],
    words=["“Are the terms increasing or decreasing?”", "“What is the step between two terms? That is the rule.”",
           "“Does the rule work every time?”", "“We have 12 tenths. 10 tenths make 1 one.”"],
    routine="Read the terms, find the step, say the rule, check it, jump on. Choral, partner, alone.",
    route=["2.7, 2.9, 3.1: the step is 0.2; next 3.3.", "16.8 + 0.4: 12 tenths, exchange 10 tenths for 1 one: 17.2.",
           "13.74, 13.72, 13.70: subtract 0.02; 0.70 is 70 hundredths, so 13.68."],
    ido_watch=["<b>16.12 after 16.8</b>: “12 tenths = 1 one and 2 tenths.”", "<b>Rule from one gap</b>: “Check it works every time.”"],
    talk="Partner A finds the rule, partner B checks it on every gap and finds the next term; then swap. Stem: “The rule is ___. The next term is ___.”",
    wedo_watch=["<b>Adding when the sequence decreases</b>: “Are the terms getting bigger or smaller?”", "<b>Agreeing with Tiny</b> (4.10): “10 tenths make 1 one.”"],
    stuck="Mark the step above each jump on a number line, then count on (or back).",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and a place value chart (ones, tenths, hundredths) ready.",
    skip="Protect: find the rule and continue with tenths, including one boundary. Leave hundredths rules and the money problem for later.",
    exits=["2.36, 2.39, 2.42: add 0.03; next 2.45. Shows: a hundredths rule.", "19, 18.4, 17.8: subtract 0.6; next 17.2. Shows: a decreasing rule across a boundary."],
    show="Show 5.6, 5.8, ___. “What is the next term? Watch the boundary.” (6.0: 10 tenths = 1 one.)",
    stems="“The sequence is increasing / decreasing.” · “The rule is add / subtract ___.” · “The next term is ___.”",
    support="Number lines in tenths, a place value chart with counters, the Money tool for the QR problem.",
)
L["warm_guide"] = warm_guide(["multiply facts", "multiples", "compare fractions", "divide 4 digits by 1 digit"],
                             "Give a multiplication chart for boxes 1 and 2 and grid paper for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find the rule and the next terms of a decimal sequence.",
    point="Each jump is the same: + 0.2. That step is the rule. 2.9 + 0.2 = 3.1 because 9 tenths and 2 tenths make 11 tenths = 1 one and 1 tenth.",
    ell="Pre-teach sequence, term, rule. Point to each box: “term”; to each arrow: “rule”. Frame: “The rule is add ___.”",
    student="“The sequence is increasing. The rule is add 0.2. The next term is 3.3.” Choral, partner, alone.",
    tier2="Number line in tenths: jump 0.2 each time with a finger and say each term.",
    watch="Students who write 2.11 after 2.9. Response: “11 tenths. 10 tenths make 1 one.”")

NL = lambda lo, hi, st, j: [nl_dec(lo, hi, st, j)]
finish(L, {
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
        n_gen("We check what Tiny says.", "4.9 + 0.1 = 10 tenths more than 4 = 5.0. 4.10 is not right: 10 tenths make 1 one.",
              ["The rule is add 0.1.", "4.9 + 0.1: 9 tenths + 1 tenth = 10 tenths.", "10 tenths = 1 one: 5.0.", "Circle No."],
              "Frame: “I do not agree because ___.”", "Number line from 4.5 to 5.2: jump 0.1 from 4.9.",
              "Agreeing because 9 + 1 = 10. Response: “10 tenths make 1 one.”", [nl_dec(4.5, 5.2, 0.1, [[4.7, 4.8, "+ 0.1"], [4.8, 4.9, "+ 0.1"], [4.9, 5.0, "+ 0.1"]]), pv_dec("4.9")], you=False),
    ],
    "youdo": [
        n_seq([0.3, 0.5, 0.7], 0.2, "0.9, then 1.1", intro="We find the next 2 terms on the number line.", tell="“Jump 0.2 each time. Watch 1 whole.”"),
        n_seq([5.5, 5.4, 5.3], -0.1, "5.3 − 0.1 = 5.2", tell="“The terms get smaller. Subtract.”"),
        n_seq([2.6, 2.8, 3.0], 0.2, "3.0 + 0.2 = 3.2", tell="“2.8 + 0.2 = 3.0. Keep going.”"),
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
})
