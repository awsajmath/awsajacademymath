"""G4 · Calculate a fraction of a quantity.
Sources: WRM Y5 Spring Block 2 (Fractions B) Step 4 teaching slides, worksheet and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn (defs/_yb34.py): a bar for the whole amount split into equal parts (the
denominator), filled with counters, the parts we need shaded (the numerator). Divide by the denominator to find one
part, multiply by the numerator. Stays concrete and pictorial (bars, counters, place value counters for big numbers).
Money in Qatari riyals (QR). Every fraction is stacked.
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, ffr, choices, mc, tf_rows, share_bar,
                        note, attach, guide, gd, finish_warm, CNT, FBAR, GRID)

EG = lambda total, groups: {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": "?", "answer": total // groups}
PVC = lambda d: {"k": "pvchart", "digits": d, "cols": ["T", "O"]}

L = dict(
    id="G4_Calculate_a_fraction_of_a_quantity", warm_h=30, check_h=46,
    tools=["barmodel", "counters", "pvchart", "fractionbar"],
    grade="Grade 4",
    title="Calculate a fraction of a quantity",
    ican="I can find a fraction of an amount. I divide by the denominator and multiply by the numerator.",
    ccss="4.NF.B.4",
    wrm="WRM Year 5 · Spring Block 2 · Step 4",
    prereq=[
        dict(q=fr("20 shared into 5 equal groups: {B} each"), a="4", slide="Share 20 into 5 equal groups. How many in each?"),
        dict(q=f'In 3/5, which number is the denominator? Circle.{choices(["3", "5"])}', a="5", slide="In 3 fifths, which number is the denominator?"),
        dict(q=big("6 × 4 ="), a="24", slide="6 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("numerator", "the top number: the parts we take"), ("denominator", "the bottom number: how many equal parts"),
               ("unit fraction", "one equal part: 1 over a number")],
        svg=share_bar(20, 5, 2, each=4, counters=True),
        rule="Divide the amount by the denominator: that is one part. Multiply by the numerator: that is the parts we need.",
        stem="Divide by the denominator, multiply by the numerator. ___ of ___ is ___.",
    ),
    ido=[
        dict(prompt="Find 1/3 of 15.", svg=share_bar(15, 3, 1, each=5, counters=True), work=fr("1/3 of 15 = {B}"), a="5",
             notes="SAY: “The denominator is 3: cut the bar into 3 equal parts. Share 15 counters: 5 in each part. 1 part is 5.”"),
        dict(prompt="Find 2/5 of 20.", svg=share_bar(20, 5, 2, each=4, counters=True), work=frs("1/5 of 20 = {B}", "2/5 of 20 = {B}"), a="4. 8.",
             notes="THINK ALOUD: “20 ÷ 5 = 4: one fifth is 4. I need 2 fifths: 2 × 4 = 8.” “Divide by the denominator, multiply by the numerator.”"),
        dict(prompt="Find 1/4 of 84. Share the tens, then the ones.", svg=share_bar(84, 4, 1, each="?"), work=frs("84 ÷ 4 = {B}", "1/4 of 84 = {B}"), a="21. 21.",
             notes="DO: Place value counters: 8 tens into 4 groups is 2 tens each; 4 ones into 4 groups is 1 each. 21."),
    ],
    wedo=[
        dict(prompt="Find 2/3 of 12.", svg=share_bar(12, 3, 2, each=4, counters=True), work=fr("2/3 of 12 = {B}"), a="8",
             notes="Partners: A shares 12 into 3 parts (4 each). B takes 2 parts: 8."),
        dict(prompt="Find 3/4 of 28.", svg=share_bar(28, 4, 3), work=frs("1/4 of 28 = {B}", "3/4 of 28 = {B}"), a="7. 21.",
             notes="ASK: “What is the denominator? Divide by it.” 28 ÷ 4 = 7. “The numerator is 3.” 3 × 7 = 21."),
        dict(prompt="Rashid says 4/8 of 20 is 5. Is Rashid right? Explain.", work=yes_no() + fr("4/8 of 20 = {B}") + lines(1),
             a="No. 4/8 is the same as 1/2. Half of 20 is 10.",
             notes="ASK: “What is 4 eighths the same as?” 1 half. “Half of 20 is 10, not 5.” Rashid divided by the numerator."),
        dict(wide=True, prompt="Circle True or False for each one.", work=tf_rows("3/5 of 10 = 2", "1/6 of 30 = 5"), a="False (10 ÷ 5 = 2, × 3 = 6). True.",
             notes="Row 1: 2 is only 1 fifth. 3 fifths is 6. Row 2: 30 ÷ 6 = 5: true."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 1/3 of 18.", svg=share_bar(18, 3, 1), work=fr("1/3 of 18 = {B}"), a="6"),
        dict(stars=1, prompt="Find 3/4 of 24.", svg=share_bar(24, 4, 3), work=frs("1/4 of 24 = {B}", "3/4 of 24 = {B}"), a="6. 18."),
        dict(stars=1, prompt="Find 1/5 of 35.", work=fr("1/5 of 35 = {B}"), a="7"),
        dict(stars=2, prompt="A class has 32 students. 3/8 of them walk to school. How many students walk?", work=True,
             a="32 ÷ 8 = 4. 4 × 3 = 12 students."),
        dict(stars=2, prompt="What is 2/7 of 21? Circle it.", work=mc(["3", "6", "7", "14"]), a="b) 6 (21 ÷ 7 = 3, 3 × 2 = 6)"),
        dict(stars=2, prompt="Find 5/6 of 42.", work=frs("1/6 of 42 = {B}", "5/6 of 42 = {B}"), a="7. 35."),
        dict(stars=3, prompt="Noor has QR 60. Noor spends 2/3 of it. How much money does Noor have left?", work=True,
             a="60 ÷ 3 = 20. Spent 2 × 20 = QR 40. Left: QR 20."),
        dict(stars=3, prompt="Which is more: 3/4 of 20 or 2/3 of 24? Explain.", work=frs("3/4 of 20 = {B}", "2/3 of 24 = {B}") + lines(1),
             a="15 and 16. 2/3 of 24 is more."),
    ],
    exit=[
        dict(wide=True, prompt="1/5 of 15 = 3. Use this to find 2/5 of 15.", work=fr("2/5 of 15 = {B}"), a="6 (2 parts of 3)"),
        dict(wide=True, prompt="True or false? 3/5 of 15 = 5. Circle. Then find 3/5 of 15.", work=choices(["True", "False"]) + fr("3/5 of 15 = {B}"),
             a="False. 15 ÷ 5 = 3, 3 × 3 = 9. 3/5 is more than half, so it must be more than 7."),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 2 · Step 4 · Calculate a fraction of a quantity"
L["guide_url"] = "https://drive.google.com/file/d/1L_ehjXUI9YtUDGGfVO-CJDen2hVFJC7G/view"
L["guide"] = guide(
    one="To find a fraction of a quantity, divide the whole by the denominator to find one equal part, then multiply by the numerator: “Divide by the denominator, multiply by the numerator.”",
    dnm="divide by the DENOMINATOR (not the numerator); a non-unit fraction needs the second step (× the numerator).",
    model="A bar for the whole split into equal parts and filled with counters; place value counters for big numbers.",
    avoid="Jumping to the written method before the bar and counters are secure. Dividing by the numerator.",
    strands=[], checks=["20 into 5 groups: 4 each.", "In 3/5 the denominator is 5.", "6 × 4 = 24."],
    gate="if sharing into equal groups is not secure, run the instructional assistant pre-teach: 28 counters into 2, then 4 equal groups.",
    vocab=[("numerator", "the parts we take"), ("denominator", "how many equal parts"), ("unit fraction", "one equal part")],
    words=["“Cut the bar into ___ equal parts.”", "“One part is ___.”", "“I know 1 fifth, so 2 fifths is 2 groups.”"],
    routine="Read the fraction → cut the bar into denominator parts → share the amount → one part → × numerator → say the stem.",
    route=["1/3 of 15: 3 equal parts of 5.", "2/5 of 20: 1 fifth is 4, 2 fifths is 8.", "1/4 of 84 with place value counters: 21."],
    ido_watch=["<b>Divides by the numerator (2/5 of 20 = 10):</b> “The denominator tells how many equal parts.”", "<b>Stops at 1 part (4):</b> “We need 2 parts.”"],
    talk="A cuts the bar and shares. B takes the parts and multiplies. Swap.",
    wedo_watch=["<b>Rashid's 5 for 4/8 of 20:</b> “Divide by the denominator: 8. Or 4 eighths is a half.”", "<b>Calls 3/5 of 10 = 2 true:</b> “2 is 1 fifth. How many fifths?”"],
    stuck="Give real counters and a paper bar; share one counter at a time into the parts.",
    indep="Check every student's first ★ problem within 2 minutes. Counters and bar strips on every table. Grid areas: write each step.",
    skip="Protect: divide by the denominator, multiply by the numerator. Leave ★★★ 8 (which is more) for fast finishers.",
    exits=["2/5 of 15 = 6: extends a unit fraction to a non-unit fraction.", "3/5 of 15 = 5 is false (9): divides by the denominator and checks size."],
    show="Show Rashid's 4/8 of 20 = 5. “What did Rashid do? What is the answer?”",
    stems="“Divide by the denominator, multiply by the numerator.” “1 part is ___, so ___ parts is ___.” “___ of ___ is ___.”",
    support="Counters, bar strips, place value counters, a times table chart.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: numerator, denominator and unit fraction.",
                      point="The denominator cuts the amount into equal parts; the numerator says how many parts we take. Sharing (÷) finds one part.",
                      ell="Point to the denominator on a fraction card: “how many equal parts”; the numerator: “the parts we take”. Frame: “___ of ___ is ___.”",
                      student="“Divide by the denominator, multiply by the numerator.” Choral, partner, alone.",
                      tier2="Share 20 real counters into 5 cups. Lift 2 cups: 8.")
finish_warm(L, [
    wcalc("7 × 8 =", "56", "Multiply", "fluency"),
    Wm(big("Round 482 to the nearest 100. {B}"), "500", "Round 482 to the nearest 100.", "Rounding", "earlier grade"),
    Wm(fr("A rectangle is 5 cm by 3 cm.") + fr("Perimeter = {B} cm"), "16 cm", "A rectangle is 5 cm by 3 cm. Find the perimeter.", "Perimeter", "last term"),
    wcalc("426 + 357 =", "783", "Add", "last term"),
], "A times table chart for box 1; a number line 400 to 500 for box 2; squared paper for box 3; base 10 for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we share 20 into 5 groups.", "Sharing equally gives every group the same amount: 20 ÷ 5 = 4 in each group.", "Frame: “20 shared into 5 is 4 each.”", "20 counters into 5 cups.",
          "Writing 5. Response: “How many in EACH group?”", tools=[EG(20, 5)]),
        N("In this problem we find the denominator.", "The denominator tells how many equal parts the whole is cut into: 5.", "Point to the 5 under the line: “denominator”.",
          "Fraction strip in fifths.", "Circling 3. Response: “Numerator or denominator?”", tools=[FBAR(5, 3)]),
        N("In this problem we multiply.", "6 × 4 is 6 groups of 4: 24. Multiplying finds several equal parts at once.", "Frame: “6 times 4 is 24.”", "Times table chart.",
          "Writing 10 (added). Response: “The sign is times.”", stuck="Gate: if equal sharing is not secure, run the instructional assistant pre-teach with counters.", tools=[{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [6, 4]}]),
    ],
    "ido": [
        N("In this problem we find a unit fraction of 15.", "Cut the bar into 3 equal parts; share 15: 5 in each part.", "Frame: “15 shared into 3 is 5.”",
          "15 counters into 3 cups.", "Writing 45 (multiplied). Response: “A third is smaller than 15. Share.”",
          steps="1. Denominator 3: 3 equal parts. 2. Share 15: 5 each. 3. 1 part = 5.", student="“1 third of 15 is 5.”", tools=[EG(15, 3), CNT(15, 5)]),
        N("In this problem we find 2 fifths of 20.", "1 fifth is 20 ÷ 5 = 4; 2 fifths is 2 × 4 = 8.", "Frame: “I know 1 fifth, so 2 fifths is 2 groups.”",
          "Counters in 5 cups; lift 2 cups.", "Writing 10 (÷ 2). Response: “Divide by the denominator: 5.”",
          steps="1. Divide by 5: 4. 2. One fifth is 4. 3. × 2: 8. 4. Say the stem.", tools=[EG(20, 5), CNT(20, 5)]),
        N("In this problem we find 1 quarter of a big number.", "Share 8 tens into 4: 2 tens each; 4 ones into 4: 1 each. 21.", "Frame: “8 tens shared into 4 is 2 tens.”",
          "Place value counters on a chart.", "Writing 12. Response: “2 tens and 1 one.”",
          steps="1. Share the tens: 2 tens each. 2. Share the ones: 1 each. 3. 21.", tools=[PVC(84)]),
    ],
    "wedo": [
        N("In this problem we find 2 thirds of 12.", "Thirds cut 12 into 3 equal parts of 4. We take 2 of those parts: 2 × 4 = 8.", "Frame: “1 third is 4, so 2 thirds is 8.”", "Counters in 3 cups.",
          "Writing 6 (÷ 2). Response: “Divide by the denominator.”", tools=[EG(12, 3)]),
        N("In this problem we find 3 quarters of 28.", "Quarters cut 28 into 4 equal parts of 7. We take 3 parts: 3 × 7 = 21.", "Frame: “Divide by the denominator, multiply by the numerator.”", "Bar in 4 parts.",
          "Stopping at 7. Response: “We need 3 parts.”", tools=[EG(28, 4)]),
        N("In this problem we check Rashid's answer.", "4 eighths is 1 half: half of 20 is 10, not 5.", "Frame: “Rashid is not right because ___.”",
          "Fraction strips: 4 eighths next to 1 half.", "Agreeing with Rashid. Response: “Is 5 half of 20?”", tools=[FBAR(8, 4)]),
        N("In this problem we check 2 sentences.", "3 fifths of 10 is 6 (row 1 false); 30 ÷ 6 = 5 (row 2 true).", "Teach: True = right. False = not right.",
          "Bars for each row.", "Calling row 1 true. Response: “2 is only 1 part.”", tools=[EG(10, 5)]),
    ],
    "youdo": [
        N("In this problem we find 1 third of 18.", "1 third is 1 of 3 equal parts, so we share 18 into 3: 6.", "Frame: “1 third of 18 is 6.”", "18 counters into 3 groups.",
          "Writing 54. Response: “Share, do not multiply.”", steps="1. Denominator 3. 2. 18 ÷ 3 = 6. 3. 1 part = 6.", tell="“Divide by the denominator.”", tools=[EG(18, 3)]),
        N("In this problem we find 3 quarters of 24.", "Quarters cut 24 into 4 equal parts of 6. 3 of them: 3 × 6 = 18.", "Frame: “1 quarter is 6, so 3 quarters is 18.”", "Bar in 4 parts with counters.",
          "Writing 6. Response: “We need 3 parts.”", steps="1. 24 ÷ 4 = 6. 2. 3 × 6 = 18.", tell="“Divide by the denominator, multiply by the numerator.”", tools=[EG(24, 4)]),
        N("In this problem we find 1 fifth of 35.", "1 fifth is 1 of 5 equal parts: 35 shared into 5 is 7.", "Frame: “1 fifth of 35 is 7.”", "Times table chart: 5 × ? = 35.",
          "Writing 5. Response: “How many in each part?”", steps="1. Denominator 5. 2. 35 ÷ 5 = 7.", tell="“Use a times fact.”", tools=[EG(35, 5)]),
        N("In this problem we solve a word problem.", "32 ÷ 8 = 4; 3 × 4 = 12 students.", "Frame: “1 eighth is ___, so 3 eighths is ___.”",
          "Draw a bar in 8 parts on the grid.", "Writing 4. Response: “3 eighths walk: 3 parts.”",
          steps="1. Draw a bar of 32 in 8 parts. 2. 32 ÷ 8 = 4. 3. 3 × 4 = 12. 4. Write students.", tell="“Draw the bar. Divide, then multiply.”", tools=[EG(32, 8)]),
        N("In this problem we choose 2 sevenths of 21.", "21 ÷ 7 = 3; 2 × 3 = 6: b).", "Read the 4 choices aloud.", "Bar in 7 parts.",
          "Circling 3. Response: “That is 1 seventh.”", steps="1. 21 ÷ 7 = 3. 2. × 2 = 6. 3. Circle b.", tell="“Work it out first.”", tools=[EG(21, 7)]),
        N("In this problem we find 5 sixths of 42.", "Sixths cut 42 into 6 equal parts of 7. 5 of them: 5 × 7 = 35.", "Frame: “1 sixth is 7, so 5 sixths is 35.”", "Times table chart.",
          "Writing 7. Response: “5 parts.”", steps="1. 42 ÷ 6 = 7. 2. 5 × 7 = 35.", tell="“2 steps: divide, then multiply.”", tools=[EG(42, 6)]),
        N("In this problem we find how much money is left.", "Thirds cut QR 60 into 3 equal parts of QR 20. Noor spends 2 parts (QR 40), so 1 part is left: QR 20.", "Frame: “Noor spends ___. Noor has ___ left.”",
          "Draw a bar of QR 60 in 3 parts.", "Writing QR 40 (the amount spent). Response: “How much is LEFT?”",
          steps="1. 60 ÷ 3 = 20. 2. Spent: 2 × 20 = 40. 3. Left: 60 − 40 = 20. 4. QR 20.", tell="“Read the question: spent or left?”", tools=[EG(60, 3)]),
        N("In this problem we compare 2 fractions of amounts.", "3/4 of 20 = 15; 2/3 of 24 = 16; 2/3 of 24 is more.", "Frame: “___ is more because ___.”",
          "Bars for both.", "Comparing the fractions only. Response: “Work out both amounts.”",
          steps="1. 20 ÷ 4 × 3 = 15. 2. 24 ÷ 3 × 2 = 16. 3. Compare. 4. Explain.", tell="“Find both answers first.”", reveals="Calculates and compares.", tools=[EG(20, 4), EG(24, 3)]),
    ],
    "exit": [
        N("In this problem we use a unit fraction.", "2 fifths is 2 parts the same size as 1 fifth: 2 × 3 = 6.", "Read it aloud.", "Allow counters.",
          "Writing 3 or 30. Note it; reteach × the numerator.", reveals="Extends a unit fraction to a non-unit fraction."),
        N("In this problem we judge a statement.", "15 ÷ 5 = 3; 3 × 3 = 9, so false. 3 fifths is more than half.", "Read it aloud.", "Allow a bar.",
          "Circling True. Note it; reteach dividing by the denominator.", reveals="Divides by the denominator and checks the size."),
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


_W = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths"}
EQG = lambda total, groups: {"k": "equalgroups", "groups": groups, "each": total // groups, "total": total, "item": "counters"}
BMF = lambda total, d, n: {"k": "barmodel", "mode": "partwhole", "whole": total, "parts": [total // d] * d, "answer": n * total // d}


def _fq(n, d, total, unit="", say=None):
    """support for n/d of total (own numbers): share counters into d cups, take n cups; a bar in d parts."""
    e = total // d
    con = [f"Take {total} counters and {d} cups.", f"Share them 1 at a time: {e} in each cup. That is 1/{d}."]
    con.append(f"Lift {n} cups: {n} × {e} = {n * e}{unit}." if n > 1 else f"1 cup is 1/{d} of {total}: {e}{unit}.")
    vis_ = [f"Draw a bar for {total}. Cut it into {d} equal parts.", f"Write {e} in each part.",
            (f"Shade {n} parts: {n} × {e} = {n * e}{unit}." if n > 1 else f"Shade 1 part: {e}{unit}.")]
    return _sup(con, vis_, say or f"“The denominator {d} cuts {total} into {d} equal parts. The numerator {n} says how many parts we take.”",
                [EG(total, d), BMF(total, d, n)])


_add_support(L, {
    "prereq": [
        _sup(["Take 20 counters and 5 cups.", "Put 1 counter in each cup, again and again.", "Count 1 cup: 4."],
             ["Draw 5 circles. Draw dots in turn until 20 are drawn.", "Each circle has 4."],
             "“Share equally: every group gets the same.”", [EG(20, 5), EQG(20, 5)]),
        _sup(["Take a fraction strip in fifths. Shade 3 parts.", "Count all the parts: 5. That is the denominator."],
             ["Draw a bar in 5 equal parts. Shade 3.", "Label: 5 equal parts = denominator, 3 shaded = numerator."],
             "“The denominator counts all the equal parts.”", [FBAR(5, 3)]),
        _sup(["Make 6 rows of 4 counters.", "Count in 4s: 4, 8, 12, 16, 20, 24."],
             ["Draw a 6 by 4 array.", "Split it: 5 × 4 = 20 and 1 × 4 = 4. 24."],
             "“6 groups of 4 is 24.”", [{"k": "array", "rows": 6, "cols": 4, "split": 5, "showTotal": True}]),
    ],
    "ido": [_fq(1, 3, 15), _fq(2, 5, 20),
            _sup(["Make 84 with place value counters: 8 tens, 4 ones.", "Share the tens into 4 groups: 2 tens each.", "Share the ones: 1 each. Each group: 21."],
                 ["Draw a bar for 84 in 4 equal parts.", "Write 2 tens and 1 one in each part: 21."],
                 "“Share the tens, then the ones. 1 quarter is 21.”", [PVC(84), EG(84, 4)])],
    "wedo": [_fq(2, 3, 12), _fq(3, 4, 28),
             _sup(["Lay 4 eighth strips next to a 1 half strip: the same length. 4/8 = 1/2.",
                   "Take 20 counters and 2 cups. Share: 10 in each cup.", "So 4/8 of 20 is 10, not 5."],
                  ["Draw a bar of 20 in 2 equal parts: 10 each.", "4/8 covers the same as 1/2: 10, not 5."],
                  "“4/8 is the same as 1/2. Half of 20 is 10.”", [FBAR(8, 4), EG(20, 2)]),
             _sup(["Row 1: share 10 counters into 5 cups: 2 each. Lift 3 cups: 6, not 2.", "Row 2: share 30 counters into 6 cups: 5 each. True."],
                  ["Draw a bar of 10 in 5 parts: shade 3 parts of 2.", "Draw a bar of 30 in 6 parts of 5."],
                  "“2 is only 1 fifth. 3 fifths is 3 parts.”", [EG(10, 5), EG(30, 6)])],
    "youdo": [_fq(1, 3, 18), _fq(3, 4, 24), _fq(1, 5, 35), _fq(3, 8, 32, " students"), _fq(2, 7, 21), _fq(5, 6, 42),
              _sup(["Make QR 60 with 6 QR 10 notes.", "Share the notes into 3 piles: QR 20 each.", "Noor spends 2 piles: QR 40. 1 pile is left: QR 20."],
                   ["Draw a bar of QR 60 in 3 equal parts of QR 20.", "Cross out 2 parts (spent). 1 part is left: QR 20."],
                   "“Spent is 2 thirds. Left is the other third.”", [EG(60, 3), {"k": "coins", "bills": [10, 10, 10, 10, 10, 10], "total": True}]),
              _sup(["Share 20 counters into 4 cups: 5 each. Lift 3 cups: 15.", "Share 24 counters into 3 cups: 8 each. Lift 2 cups: 16.", "16 is more than 15."],
                   ["Draw a bar of 20 in 4 parts and a bar of 24 in 3 parts.", "Shade 3 parts and 2 parts. Compare 15 and 16."],
                   "“Find both amounts. Then compare.”", [BMF(20, 4, 3), BMF(24, 3, 2)])],
    "exit": [_fq(2, 5, 15, say="“1 fifth is 3. 2 fifths is 2 parts of 3.”"), _fq(3, 5, 15, say="“1 fifth is 3. 3 fifths is 9, not 5.”")],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 8.", steps=["Find 5 × 8 = 40.", "Add 2 more eights: 16.", "40 + 16 = 56."],
       point="7 × 8 is 7 groups of 8: 5 eights (40) and 2 eights (16) make 56.", ell="Frame: “7 groups of 8 is 56.”",
       tier2="Read the chart down the 8 column to row 7.", watch="Writing 54. Response: “Count 7 groups of 8.”",
       tools=[{"k": "multchart", "col": 8, "hit": [7, 8]}],
       support=_sup(["Make 7 rows of 8 counters.", "Count 5 rows: 40. Add 2 rows: 56."], ["Draw a 7 by 8 array split after 5 rows: 40 + 16."],
                    "“5 eights and 2 eights make 7 eights.”", [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}])),
    gd(intro="In this box we round 482 to the nearest 100.", steps=["Find the hundreds before and after: 400 and 500.", "The middle is 450. 482 is past it.", "Write 500."],
       point="482 is between 400 and 500. It is closer to 500, so it rounds to 500.", ell="Frame: “482 is closer to 500.”",
       tier2="Mark 482 on a number line from 400 to 500.", watch="Writing 400 or 480. Response: “Nearest hundred: 400 or 500?”",
       tools=[{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [482]}],
       support=_sup(["Build 482 with base 10: 4 hundreds, 8 tens, 2 ones.", "It needs 18 more to make 500, 82 to go back to 400."],
                    ["Number line 400 to 500. Mark 450 and 482."], "“Closer to 500, so 482 rounds to 500.”",
                    [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [450, 482]}])),
    gd(intro="In this box we find the perimeter of a 5 cm by 3 cm rectangle.", steps=["Write all 4 sides: 5, 3, 5, 3.", "5 + 5 = 10. 3 + 3 = 6.", "10 + 6 = 16 cm."],
       point="Perimeter is the distance all the way around, so we add all 4 sides.", ell="Frame: “The perimeter is 16 cm.”",
       tier2="Trace around the rectangle and say each side.", watch="Writing 8 (2 sides) or 15 (area). Response: “How many sides?”",
       tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3, 5, 3], "unit": "cm", "answer": 16}],
       support=_sup(["Make the rectangle with 4 sticks: 5, 3, 5, 3 cm.", "Lay them in a line and measure: 16 cm."], ["Draw it on squared paper. Label all 4 sides. Add."],
                    "“Perimeter: all the way around, 4 sides.”", [{"k": "grid", "cols": 5, "rows": 3}, {"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 16}])),
    gd(intro="In this box we add 426 + 357.", steps=["Ones: 6 + 7 = 13. Write 3, exchange 1 ten.", "Tens: 2 + 5 + 1 = 8.", "Hundreds: 4 + 3 = 7. Write 783."],
       point="13 ones is 1 ten and 3 ones, so 1 ten goes to the tens.", ell="Frame: “426 + 357 = 783.”",
       tier2="Base 10 on a place value chart.", watch="Writing 7,713 or 773. Response: “13 ones is 1 ten and 3 ones.”",
       tools=[{"k": "column", "op": "+", "a": 426, "b": 357}],
       support=_sup(["Build 426 and 357 with base 10.", "13 ones: swap 10 for 1 ten.", "Count: 7 hundreds, 8 tens, 3 ones."],
                    ["Number line: 426, jump 300 to 726, jump 50 to 776, jump 7 to 783."], "“10 ones make 1 ten.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 426},
                     {"k": "numberline", "from": 400, "to": 800, "step": 50, "open": True, "jumps": [[426, 726, "+300"], [726, 776, "+50"], [776, 783, "+7"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

L["student_intro"] = "In this lesson we will find a fraction of an amount. We divide by the denominator, then multiply by the numerator."


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 8}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [482]}, {"k": "pvchart", "digits": 482}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3, 5, 3], "unit": "cm", "answer": 16}, {"k": "barbuilder", "story": "A rectangle is 5 cm by 3 cm. Perimeter = cm", "target": {"mode": "partwhole", "whole": "?", "parts": [5, 3, 5, 3], "unit": "cm", "answer": 16}}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [16]}],
        [{"k": "column", "op": "+", "a": 426, "b": 357}, {"k": "base10", "a": 426, "b": 357, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 426}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20, "item": "counters"}, {"k": "sharemat", "total": 20, "groups": 5, "mode": "share", "answer": 4}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5"}]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}],
        [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 4, "split": "place"}, {"k": "multchart", "col": 4, "hit": [6, 4]}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}, {"k": "fractionofset", "total": 15, "num": 1, "den": 3}, {"k": "barbuilder", "story": "Find 1/3 of 15.", "target": {"mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}, {"k": "fractionofset", "total": 20, "num": 2, "den": 5}, {"k": "barbuilder", "story": "Find 2/5 of 20.", "target": {"mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}}],
        [{"k": "pvchart", "digits": 84, "cols": ["T", "O"]}, {"k": "fractionofset", "total": 84, "num": 1, "den": 4}, {"k": "barbuilder", "story": "Find 1/4 of 84. Share the tens, then the ones.", "target": {"mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}, {"k": "fractionofset", "total": 12, "num": 2, "den": 3}, {"k": "barbuilder", "story": "Find 2/3 of 12.", "target": {"mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}}],
        [{"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}, {"k": "fractionofset", "total": 28, "num": 3, "den": 4}, {"k": "barbuilder", "story": "Find 3/4 of 28.", "target": {"mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}}],
        [{"k": "fractionbar", "den": 8, "shaded": 4}, {"k": "fractionofset", "total": 20, "num": 4, "den": 8}, {"k": "barbuilder", "story": "Rashid says 4/8 of 20 is 5. Is Rashid right? Explain.", "target": {"mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}}],
        [{"k": "barmodel", "mode": "share", "total": 10, "groups": 5, "each": "?", "answer": 2}, {"k": "barbuilder", "story": "Circle True or False for each one.", "target": {"mode": "share", "total": 10, "groups": 5, "each": "?", "answer": 2}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}, {"k": "fractionofset", "total": 18, "num": 1, "den": 3}, {"k": "barbuilder", "story": "Find 1/3 of 18.", "target": {"mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}, {"k": "fractionofset", "total": 24, "num": 3, "den": 4}, {"k": "barbuilder", "story": "Find 3/4 of 24.", "target": {"mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}}],
        [{"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}, {"k": "fractionofset", "total": 35, "num": 1, "den": 5}, {"k": "barbuilder", "story": "Find 1/5 of 35.", "target": {"mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}}],
        [{"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}, {"k": "barbuilder", "story": "A class has 32 students. 3/8 of them walk to school. How many students walk?", "target": {"mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}}],
        [{"k": "barmodel", "mode": "share", "total": 21, "groups": 7, "each": "?", "answer": 3}, {"k": "fractionofset", "total": 21, "num": 2, "den": 7}, {"k": "barbuilder", "story": "What is 2/7 of 21? Circle it.", "target": {"mode": "share", "total": 21, "groups": 7, "each": "?", "answer": 3}}],
        [{"k": "barmodel", "mode": "share", "total": 42, "groups": 6, "each": "?", "answer": 7}, {"k": "fractionofset", "total": 42, "num": 5, "den": 6}, {"k": "barbuilder", "story": "Find 5/6 of 42.", "target": {"mode": "share", "total": 42, "groups": 6, "each": "?", "answer": 7}}],
        [{"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}, {"k": "barbuilder", "story": "Noor has QR 60. Noor spends 2/3 of it. How much money does Noor have left?", "target": {"mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}}, {"k": "coins", "bills": [10, 10, 10, 10, 10, 10], "total": True}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "fractionofset", "total": 20, "num": 3, "den": 4}, {"k": "barbuilder", "story": "Which is more: 3/4 of 20 or 2/3 of 24? Explain.", "target": {"mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}, {"k": "fractionofset", "total": 15, "num": 1, "den": 5}, {"k": "barbuilder", "story": "1/5 of 15 = 3. Use this to find 2/5 of 15.", "target": {"mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}}],
        [{"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}, {"k": "fractionofset", "total": 15, "num": 3, "den": 5}, {"k": "barbuilder", "story": "True or false? 3/5 of 15 = 5. Circle. Then find 3/5 of 15.", "target": {"mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": 482}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [450, 482]}),
        ({"k": "ruler", "unit": "cm", "length": 20, "start": 0, "end": 16}, {"k": "grid", "cols": 5, "rows": 3}),
        ([{"k": "base10", "a": 426, "b": 357, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 426}], {"k": "numberline", "from": 400, "to": 800, "step": 50, "open": True, "jumps": [[426, 726, "+300"], [726, 776, "+50"], [776, 783, "+7"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20, "item": "counters"}, {"k": "array", "rows": 5, "cols": 4, "showTotal": True}),
        ([{"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
        ({"k": "array", "rows": 6, "cols": 4, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 4, "split": 5, "showTotal": True}),
    ],
    "ido": [
        ([{"k": "fractionofset", "total": 15, "num": 1, "den": 3}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}], {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?", "answer": 5}),
        ([{"k": "fractionofset", "total": 20, "num": 2, "den": 5}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}], {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}),
        ([{"k": "fractionofset", "total": 84, "num": 1, "den": 4}, {"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}], {"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}),
    ],
    "wedo": [
        ([{"k": "fractionofset", "total": 12, "num": 2, "den": 3}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}], {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?", "answer": 4}),
        ([{"k": "fractionofset", "total": 28, "num": 3, "den": 4}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}], {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?", "answer": 7}),
        ([{"k": "fractionofset", "total": 20, "num": 4, "den": 8}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 2, "each": "?", "answer": 10}], {"k": "fractionbar", "den": 8, "shaded": 4}),
        ({"k": "barmodel", "mode": "share", "total": 10, "groups": 5, "each": "?", "answer": 2}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 5, "each": "?", "answer": 2}),
    ],
    "youdo": [
        ([{"k": "fractionofset", "total": 18, "num": 1, "den": 3}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}], {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?", "answer": 6}),
        ([{"k": "fractionofset", "total": 24, "num": 3, "den": 4}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}], {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?", "answer": 6}),
        ([{"k": "fractionofset", "total": 35, "num": 1, "den": 5}, {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}], {"k": "barmodel", "mode": "share", "total": 35, "groups": 5, "each": "?", "answer": 7}),
        ({"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}, {"k": "barmodel", "mode": "share", "total": 32, "groups": 8, "each": "?", "answer": 4}),
        ([{"k": "fractionofset", "total": 21, "num": 2, "den": 7}, {"k": "barmodel", "mode": "share", "total": 21, "groups": 7, "each": "?", "answer": 3}], {"k": "barmodel", "mode": "share", "total": 21, "groups": 7, "each": "?", "answer": 3}),
        ([{"k": "fractionofset", "total": 42, "num": 5, "den": 6}, {"k": "barmodel", "mode": "share", "total": 42, "groups": 6, "each": "?", "answer": 7}], {"k": "barmodel", "mode": "share", "total": 42, "groups": 6, "each": "?", "answer": 7}),
        ({"k": "coins", "bills": [10, 10, 10, 10, 10, 10], "total": True}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?", "answer": 20}),
        ([{"k": "fractionofset", "total": 20, "num": 3, "den": 4}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}], {"k": "barmodel", "mode": "partwhole", "whole": 20, "parts": [5, 5, 5, 5], "answer": 15}),
    ],
    "exit": [
        ([{"k": "fractionofset", "total": 15, "num": 1, "den": 5}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}], {"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}),
        ([{"k": "fractionofset", "total": 15, "num": 3, "den": 5}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}], {"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?", "answer": 3}),
    ],
})
# ---- end best tools ----
