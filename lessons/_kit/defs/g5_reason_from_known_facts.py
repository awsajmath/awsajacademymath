"""Grade 5 · Reason from known facts (G5 W05).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 17 teaching slides and its
Guide D teaching guide (Curriculum Hub). Use a fact you know to find new facts: scale by place value (3 × 4 = 12, so
3 × 40 = 120 and 0.3 × 4 = 1.2), use the inverse (12 ÷ 4 = 3, 120 ÷ 3 = 40), add or take 1 group (85 × 5 = 425, so
85 × 6 = 425 + 85), and adjust both numbers of a difference the same way. Bar models show the extra group.
Test formats practised: 4-option multiple choice, "circle all that apply", True / False, "Explain". Qatari money.
Simplified for Grade 5 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, Wm, calc, mc, tf_rows, bar_more, lines,
                        MC_T, BAR_T)

KN = lambda t: f'<p class="frame"><b>I know: {t}</b></p>'
EQ_T = lambda n, v: {"k": "barmodel", "mode": "equal", "groups": n, "each": v, "total": n * v}

WARM4 = [
    calc("6 × 7 =", "42", "Multiply", "fluency"),
    calc("2,436 ÷ 6 =", "406", "Divide", "last week"),
    calc("4,213 × 3 =", "12,639", "Multiply", "last month"),
    Wm(fr("QR&nbsp;5.00 − QR&nbsp;1.75 = QR&nbsp;{B}"), "QR 3.25", "QR 5.00 − QR 1.75 = ___", "Money", "last term"),
]

def _less(n, v, total):
    """n parts, the last one crossed out; the red ? bracket is under the parts that are left."""
    s = bar_more(n, v, total=total, sub=True)
    a, b = 6 + 86 * n, 6 + 86 * (n - 1) - 4                          # the bracket's old and new right end
    assert s.count(f"L{a},140 L{a},130") == 1
    s = s.replace(f"L{a},140 L{a},130", f"L{b},140 L{b},130")
    return s.replace(f'x="{(6 + a) / 2:.1f}" y="173.0"', f'x="{(6 + b) / 2:.1f}" y="173.0"')


L = dict(
    id="G5_Reason_from_known_facts", warm_h=30, check_h=46,
    tools=["multchart", "barmodel", "pvchart", "numberline"],
    grade="Grade 5",
    title="Reason from known facts",
    ican="I can use a fact I know to work out new facts.",
    ccss="5.NBT.B.5, 3.OA.B.5",
    wrm="WRM Year 6 · Autumn Block 2 · Step 17",
    prereq=[
        calc("3 × 4 =", "12", "Multiply", "check"),
        dict(q=big("30 × 4 = {B}"), a="120", slide="30 × 4 = ___"),
        dict(q=big("12 ÷ 4 = {B}"), a="3", slide="12 ÷ 4 = ___"),
    ],
    intro=dict(
        vocab=[("product", "the answer when we multiply"), ("inverse", "the opposite: ÷ undoes ×"),
               ("adjust", "change a little: add or take away 1 group")],
        svg=bar_more(5, 85, total="85 × 5 = 425"),
        rule="Use a fact you know. Make a number 10 times bigger or smaller, use the inverse, or add 1 more group.",
        stem="I know ___, so I can work out ___.",
    ),
    ido=[
        dict(prompt="Use 3 × 4 = 12.", work=KN("3 × 4 = 12") + frs("3 × 40 = {B}", "3 × 400 = {B}", "0.3 × 4 = {B}"), a="120; 1,200; 1.2",
             notes="Same digits, the value changes: 3 × 4 ones, 3 × 4 tens, 3 × 4 hundreds, 3 tenths × 4."),
        dict(prompt="The bar shows 45 × 5 = 225. Work out 45 × 6.", svg=bar_more(5, 45, total="225"),
             work=frs("45 × 6 = 225 + {B}", "45 × 6 = {B}"), a="45; 270", notes="6 groups of 45 is 5 groups and 1 more group: 225 + 45 = 270."),
    ],
    wedo=[
        dict(prompt="Use 6 × 8 = 48.", work=KN("6 × 8 = 48") + frs("480 ÷ 8 = {B}", "480 ÷ 6 = {B}", "60 × 8 = {B}"), a="60; 80; 480"),
        dict(prompt="Use 64 × 5 = 320. Work out 64 × 4.", svg=_less(5, 64, "320"),
             work=frs("64 × 4 = 320 − {B}", "64 × 4 = {B}"), a="64; 256"),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("5,999 − 1,999 = 6,000 − 2,000", "6,000 − 1,999 = 4,000"),
             a="True: both numbers are 1 less. False: 6,000 − 1,999 = 4,001."),
    ],
    youdo=[
        dict(stars=1, prompt="Use 7 × 6 = 42.", work=KN("7 × 6 = 42") + frs("70 × 6 = {B}", "7 × 600 = {B}", "0.7 × 6 = {B}"), a="420; 4,200; 4.2"),
        dict(stars=1, prompt="Use 9 × 4 = 36.", work=KN("9 × 4 = 36") + frs("360 ÷ 4 = {B}", "360 ÷ 9 = {B}"), a="90; 40"),
        dict(stars=1, prompt="The bar shows 25 × 4 = 100. Work out 25 × 5.", svg=bar_more(4, 25, total="100"), work=fr("25 × 5 = {B}"), a="125"),
        dict(stars=2, wide=True, prompt="Use 48 × 10 = 480.", work=KN("48 × 10 = 480") + frs("48 × 9 = 480 − {B} = {B}", "48 × 11 = 480 + {B} = {B}"),
             a="48; 432. 48; 528."),
        dict(stars=2, prompt="12 × 15 = 180. What is 12 × 16? Circle the answer.", work=mc(["181", "192", "196", "1,800"]), a="b) 192"),
        dict(stars=2, prompt="Circle all that are equal to 4,000.", work=mc(["6,000 − 2,000", "5,999 − 1,999", "6,001 − 2,001", "6,000 − 1,999"]),
             a="a), b) and c). 6,000 − 1,999 = 4,001."),
        dict(stars=3, wide=True, prompt="A pen costs QR 0.99. Omar buys 8 pens. How much does he pay?",
             work=frs("8 × QR&nbsp;1 = QR&nbsp;{B}", "8 × QR&nbsp;0.01 = QR&nbsp;{B}", "Omar pays QR&nbsp;{B}"), a="QR 8; QR 0.08; QR 7.92", multistep=True),
        dict(stars=3, wide=True, prompt="Esraa says: “834 − 309 = 843 − 300.” Explain why Esraa is wrong.",
             work=frs("834 − 9 = {B}", "{B} − 300 = {B}") + lines(1),
             a="825; 825 − 300 = 525. For a difference, take 9 from BOTH numbers. Esraa added 9 to one.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Use 8 × 9 = 72.", work=frs("720 ÷ 9 = {B}", "720 ÷ 8 = {B}"), a="80; 90"),
        dict(wide=True, prompt="The bar shows 85 × 5 = 425. Work out 85 × 6.", svg=bar_more(5, 85, total="425"), work=fr("85 × 6 = {B}"), a="510"),
    ],
)
L["student_intro"] = "In this lesson we will use facts we know to work out new facts fast."
L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 17 · Reason from known facts"
L["guide_url"] = "https://drive.google.com/file/d/1w9UkyatP3_DAMiaCgVcj712lHWTPf6BU/view"
L["guide"] = guide(
    one="A fact we know can be changed to give a new answer: scale by place value (× 10, ÷ 10), use the inverse, or add or take 1 group: “I know ___, so I can work out ___.”",
    dnm="Only change what the numbers tell you: 3 × 40 is 10 times 3 × 4, not 100 times. For a difference, change BOTH numbers the same way.",
    model="Place value counters (3 × 4 ones, tens, tenths) and a bar model with 1 more (or 1 less) group.",
    avoid="“Add a zero” (say “10 times bigger”); working each fact out from scratch; changing only one number in a subtraction.",
    strands=["multiply (fluency)", "divide (last week)", "multiply 4-digit numbers (last month)", "money (last term)"],
    checks=["3 × 4 = 12.", "30 × 4 = 120.", "12 ÷ 4 = 3."],
    gate="if a student cannot multiply a multiple of 10 (30 × 4), stop: use place value counters (3 tens × 4) first.",
    vocab=[("product", "the answer when we multiply"), ("inverse", "the opposite: ÷ undoes ×"), ("adjust", "change a little: add or take 1 group")],
    words=["“What fact do you know?”", "“What changed? By how much?”", "“Is that 1 more group or 1 less?”"],
    routine="Say the known fact → spot what changed → change the answer the same way → check it makes sense.",
    route=["3 × 4 = 12, so 3 × 40, 3 × 400, 0.3 × 4.", "6 × 8 = 48, so 480 ÷ 8 and 480 ÷ 6 (inverse).",
           "Bar model: 45 × 5 = 225, so 45 × 6 = 225 + 45.", "Differences: 5,999 − 1,999 = 6,000 − 2,000."],
    ido_watch=["<b>Writes 3 × 400 = 120:</b> “400 is 100 times 4. So the product is 100 times 12.”", "<b>Adds 6 to 225:</b> “1 more group of what? Of 45.”"],
    talk="Partner A says a fact: “6 × 8 = 48.” Partner B makes a new fact: “So 60 × 8 = 480.” Swap.",
    wedo_watch=["<b>Takes away 4 for 64 × 4:</b> “We take 1 group away. How big is 1 group?”", "<b>Circles True for 6,000 − 1,999 = 4,000:</b> “Only 1 number changed. What happens to the difference?”"],
    stuck="Go back to place value counters or draw the bar model with 1 more box.",
    indep="Check every student's first ★ problem within 2 minutes. Multiplication charts and counters on the tables.",
    skip="Protect: scaling and the inverse (★). Leave the ★★★ problems if needed.",
    exits=["80 and 90. Shows: scales and uses the inverse.", "510. Shows: adds 1 more group to a product."],
    show="8 pens at QR 0.99 each. “What is the fastest way to work out the cost?” (8 × QR 1 − QR 0.08.)",
    stems="“I know ___, so I can work out ___.” “It is 1 more group of ___.” “___ is 10 times bigger, so the answer is 10 times bigger.”",
    support="Place value counters and chart, multiplication chart, bar model strips.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for boxes 2 and 3; coins and notes for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: product, inverse, adjust.",
                      point="A new fact is linked to a fact we know: if one number is 10 times bigger, the product is 10 times bigger; 1 more group adds that group. So we never start again.",
                      ell="Point to the bar: “5 groups of 85.” Add a box: “1 more group: adjust.” Choral, partner, alone.",
                      student="“I know 85 × 5 = 425, so 85 × 6 = 425 + 85.”",
                      tier2="Place value counters for scaling; a bar model with a box to add or cross out.",
                      watch="Students who work every fact out again. Response: “What fact do you know? What changed?”")

attach(L, {
    "prereq": [
        N("In this problem we recall a fact.", "3 groups of 4 is 12.", ["Count in 4s: 4, 8, 12."], "Frame: “3 × 4 = ___.”", "Multiplication chart.",
          "Writing 7. Response: “× means groups of.”", tools=[MC_T(4)]),
        N("In this problem we multiply tens.", "30 × 4 is 3 tens × 4 = 12 tens = 120.", ["3 × 4 = 12.", "12 tens = 120."], "Frame: “3 tens × 4 = ___ tens.”",
          "Place value counters: 3 tens, 4 times.", "Writing 12. Response: “12 what? 12 tens.”", tools=[MC_T(4)]),
        N("In this problem we divide.", "12 ÷ 4 = 3 because 3 × 4 = 12.", ["Think: ? × 4 = 12.", "3."], "Frame: “12 ÷ 4 = ___.”",
          "Share 12 counters into 4 groups.", "Writing 8. Response: “Share, do not subtract.”",
          stuck="Gate: if 30 × 4 is not secure, use place value counters first.", tools=[MC_T(4)]),
    ],
    "ido": [
        N("In this problem we scale a fact.", "The digits stay 3 and 4; the place changes. 4 tens × 3 = 12 tens; 4 hundreds × 3 = 12 hundreds; 3 tenths × 4 = 12 tenths.",
          ["3 × 4 = 12.", "40 is 10 times 4: 120.", "400 is 100 times 4: 1,200.", "0.3 is 3 tenths: 12 tenths = 1.2."],
          "Frame: “I know 3 × 4 = 12, so 3 × 40 = ___.”", "Place value counters: swap ones for tens, then tenths.",
          "Writing 1,200 for 3 × 40. Response: “40 is 10 times 4. How many times bigger?”", say="“What changed? By how much?”",
          tools=[{"k": "pvchart", "digits": 120}]),
        N("In this problem we add 1 more group.", "45 × 6 is 6 groups of 45: the 5 groups we know (225) and 1 more group of 45.",
          ["Read the bar: 5 groups of 45 = 225.", "Add 1 more box of 45.", "225 + 45 = 270."], "Frame: “45 × 6 is 1 more group of 45.”",
          "Draw the extra box on the bar.", "Adding 6 or 1. Response: “1 more group of what?”", say="“Is that 1 more group or 1 less?”", tools=[EQ_T(6, 45)]),
    ],
    "wedo": [
        N("In this problem we use the inverse.", "6 × 8 = 48 gives 48 ÷ 8 = 6 and 48 ÷ 6 = 8. With tens: 480 ÷ 8 = 60, 480 ÷ 6 = 80.",
          ["48 tens ÷ 8 = 6 tens.", "48 tens ÷ 6 = 8 tens.", "6 tens × 8 = 48 tens."], "Partners say the facts.", "Place value counters in tens.",
          "Writing 6 for 480 ÷ 8. Response: “6 what? 6 tens.”", tools=[MC_T(8)]),
        N("In this problem we take 1 group away.", "64 × 4 is 1 group less than 64 × 5: 320 − 64 = 256.", ["Read the bar: 320.", "Cross out 1 group of 64.", "320 − 64 = 256."],
          "Frame: “64 × 4 is 1 group less.”", "Bar strip: fold back 1 box.", "Taking away 4 or 1. Response: “How big is 1 group?”", tools=[EQ_T(4, 64)]),
        N("In this problem we check differences.", "5,999 − 1,999: both numbers are 1 less, so the difference stays 4,000. 6,000 − 1,999: only 1 number changed: 4,001.",
          ["Compare each with 6,000 − 2,000.", "What changed?", "Circle True, then False."], "Frame: “Both numbers are 1 less, so ___.”",
          "A number line: the gap slides along.", "Circling True for the second. Response: “Only 1 number changed. Is the gap the same?”",
          tools=[{"k": "numberline", "from": 1990, "to": 6010, "step": 1000}]),
    ],
    "youdo": [
        N("In this problem we scale a fact.", "70 × 6 = 42 tens = 420; 7 × 600 = 42 hundreds = 4,200; 0.7 × 6 = 42 tenths = 4.2.", ["Say the fact.", "What is 10 or 100 times bigger or smaller?"],
          "Frame: “I know 7 × 6 = 42, so ___.”", "Place value counters.", "Writing 42 for 0.7 × 6. Response: “7 tenths × 6 = 42 tenths.”",
          tell="“Check which number changed.”", tools=[MC_T(6)]),
        N("In this problem we use the inverse.", "9 × 4 = 36 gives 36 ÷ 4 = 9 and 36 ÷ 9 = 4; in tens: 90 and 40.", ["36 tens ÷ 4 = 9 tens.", "36 tens ÷ 9 = 4 tens."],
          "Frame: “36 tens ÷ 4 = ___ tens.”", "Tens counters.", "Writing 9. Response: “9 tens.”", tell="“Say it in tens.”", tools=[MC_T(9)]),
        N("In this problem we add 1 more group.", "25 × 5 is 1 more group of 25: 100 + 25 = 125.", ["Read the bar: 100.", "Add 25.", "125."],
          "Frame: “25 × 5 = 100 + ___.”", "Bar strip.", "Writing 105. Response: “1 more group of 25.”", tell="“How big is 1 group?”", tools=[EQ_T(5, 25)]),
        N("In this problem we adjust by 1 group.", "48 × 9 is 1 group less than 48 × 10: 432. 48 × 11 is 1 group more: 528.", ["480 − 48 = 432.", "480 + 48 = 528."],
          "Frame: “48 × 9 is 1 group of 48 less.”", "Bar model with 10 boxes.", "Taking away 1 or 9. Response: “1 group is 48.”",
          tell="“1 more group or 1 less?”", tools=[EQ_T(10, 48)]),
        N("In this problem we choose the answer.", "12 × 16 is 1 more group of 12: 180 + 12 = 192.", ["180 + 12.", "192.", "Circle b)."],
          "Frame: “12 × 16 = 180 + ___.”", "Bar model.", "Circling 181 (adds 1). Response: “1 more group of what?”", tell="“Find the size of 1 group.”", tools=[EQ_T(16, 12)]),
        N("In this problem we circle all equal to 4,000.", "When both numbers change the same way, the difference stays the same: a), b), c). d) changes 1 number: 4,001.",
          ["Compare with 6,000 − 2,000.", "Did both numbers change the same way?", "Circle a), b) and c)."], "Frame: “Both numbers changed by ___.”",
          "Number line: slide the gap.", "Circling d). Response: “Only 1 number changed.”", tell="“Check both numbers.”",
          tools=[{"k": "numberline", "from": 1990, "to": 6010, "step": 1000}]),
        N("In this problem we pay for 8 pens.", "QR 0.99 is 1 dirham less than QR 1, so 8 pens cost 8 dirhams less than QR 8: QR 7.92.",
          ["8 × QR 1 = QR 8.", "8 × QR 0.01 = QR 0.08.", "QR 8 − QR 0.08 = QR 7.92."], "Pre-teach “costs” and “pay”. Frame: “He pays QR ___.”",
          "Coins: 8 riyal coins, take 1 dirham from each.", "Writing QR 7.99. Response: “8 pens: 1 dirham less each time.”", tell="“Round QR 0.99 to QR 1 first.”",
          reveals="Uses a near fact with money. Skip if overloaded.", tools=[{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1]}]),
        N("In this problem we explain Esraa's mistake.", "To keep a difference the same, change both numbers the same way: 834 − 9 and 309 − 9: 825 − 300 = 525.",
          ["Take 9 from both.", "825 − 300.", "525."], "Frame: “Esraa is wrong because ___.”", "Number line: slide both ends left by 9.",
          "Agreeing with Esraa. Response: “Esraa moved the numbers different ways. Does the gap stay the same?”", tell="“Both numbers move the same way.”",
          reveals="Adjusts a difference. Skip if overloaded.", tools=[{"k": "numberline", "from": 200, "to": 900, "step": 100}]),
    ],
    "exit": [
        N("In this problem we use the inverse.", "72 tens ÷ 9 = 8 tens = 80; 72 tens ÷ 8 = 9 tens = 90.", ["Say it in tens."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8 and 9. Note it.", reveals="Scales and uses the inverse."),
        N("In this problem we add 1 more group.", "425 + 85 = 510.", ["1 more group of 85."], "Read the question aloud.", "Read aloud.",
          "Writing 426 or 430. Note it.", reveals="Adjusts a product by 1 group."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _ten(fact, a, b, outs):
    """fact a × b; outs: list of (text, value) scaled facts"""
    return SC([f"Build {a} × {b} with counters: {a} groups of {b} = {a * b}.", "Swap every counter for a ten (or a hundred, or a tenth): the groups look the same, each is worth more or less.",
               "; ".join(f"{t} = {v}" for t, v in outs) + "."],
              [f"Place value chart: write {a * b}, then the same digits moved one or two places.", f"Array {a} by {b} with each square worth 10 or 100 or 0.1."],
              "“Same digits, different place value: the fact still works.”", [{"k": "array", "rows": a, "cols": b, "showTotal": True}, {"k": "pvchart", "cols": ["Th", "H", "T", "O", "t"], "digits": outs[0][1]}])
def _adj(n, k, known, more=True):
    new = n * (k + 1) if more else n * (k - 1)
    return SC([f"Make {k} groups of {n} with base-10 pieces: {known}.", f"{'Add' if more else 'Take away'} 1 more group of {n}: {new}."],
              [f"Bar of {k} parts of {n} = {known}.", f"{'Add' if more else 'Cross out'} 1 part: {known} {'+' if more else '−'} {n} = {new}."],
              f"“{k + 1 if more else k - 1} groups is {k} groups {'and 1 more' if more else 'take away 1'}.”",
              [EQ_T(k + 1 if more else k - 1, n), {"k": "barmodel", "mode": "equal", "groups": k, "each": n, "total": known}])
def _inv(a, b, big):
    return SC([f"Take {big} counters (as {big // 10} tens). Share into {b} groups: {big // b} each.", f"Share into {a} groups: {big // a} each."],
              [f"Array {a} by {b} = {a * b}; each square worth 10: {big}.", f"{big} ÷ {b} = {big // b}; {big} ÷ {a} = {big // a}."],
              "“Division undoes multiplication. 10 times the product: 10 times the answer.”",
              [{"k": "array", "rows": a, "cols": b, "showTotal": True}, {"k": "column", "op": "÷", "a": big, "b": b}])
_support(L, {
    "prereq": [SC(["Make 3 groups of 4 counters: 12."], ["Array 3 by 4."], "“3 fours make 12.”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
               _ten("3 × 4", 4, 3, [("30 × 4", 120)]), SC(["Take 12 counters. Share into 4 groups: 3 each."], ["Array 4 by 3."], "“12 ÷ 4 undoes 3 × 4.”", [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}])],
    "ido": [_ten("3 × 4", 3, 4, [("3 × 40", 120), ("3 × 400", "1,200"), ("0.3 × 4", 1.2)]), _adj(45, 5, 225)],
    "wedo": [_inv(6, 8, 480), _adj(64, 5, 320, more=False),
             SC(["Number line: put 1,999 and 5,999. Slide both 1 to the right: 2,000 and 6,000. The gap stays 4,000.", "6,000 − 1,999: the gap from 1,999 to 6,000 is 1 more than 4,000."],
                ["Two number lines with the same jump length.", "Count on from 1,999: + 1 to 2,000, + 4,000 to 6,000: 4,001."], "“Move both numbers the same way: the difference stays the same.”",
                [{"k": "numberline", "from": 1000, "to": 7000, "step": 1000, "labels": "all", "open": True, "jumps": [[1999, 2000, "+1"], [2000, 6000, "+4,000"]]}])],
    "youdo": [_ten("7 × 6", 7, 6, [("70 × 6", 420), ("7 × 600", "4,200"), ("0.7 × 6", 4.2)]), _inv(9, 4, 360), _adj(25, 4, 100),
              SC(["48 × 10 = 480: 10 groups of 48.", "Take 1 group away: 9 groups = 432. Add 1 group: 11 groups = 528."], ["Bar of 10 parts of 48; cross 1 out or add 1."], "“9 is 1 less than 10, 11 is 1 more.”",
                 [EQ_T(9, 48), EQ_T(11, 48)]),
              _adj(12, 15, 180), SC(["Number line: slide 6,000 − 2,000 one left: 5,999 − 1,999; one right: 6,001 − 2,001. Same gap.", "6,000 − 1,999: only one number moved: 4,001."],
                                    ["Draw each pair on a number line and the gap between."], "“Same change to both: same difference.”",
                                    [{"k": "numberline", "from": 1000, "to": 7000, "step": 1000, "labels": "all", "marks": [1999, 2000, 2001, 5999, 6000, 6001]}]),
              SC(["Play money: 8 pens at QR 1 = QR 8 (8 notes).", "Each pen is 1 dirham less: give back 8 dirhams: QR 7.92."], ["Bar: 8 parts of QR 0.99 is 8 parts of QR 1 minus 8 × 0.01.", "8 − 0.08 = 7.92."],
                 "“QR 0.99 is 1 dirham less than QR 1.”", [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 7.92"}, {"k": "column", "op": "-", "a": "8.00", "b": "0.08"}]),
              SC(["Number line: 309 to 834. Slide both 9 left: 300 to 825. The gap stays 525.", "Esraa moved 834 up and 309 down: the gap changed."], ["Two number lines: 309 to 834 and 300 to 825: same length."],
                 "“For a difference, move both numbers the same way.”", [{"k": "numberline", "from": 300, "to": 850, "step": 50, "labels": "all", "marks": [300, 309, 825, 834]}])],
    "exit": [_inv(8, 9, 720), _adj(85, 5, 425)],
}, [
    dict(intro="In this box we multiply 6 by 7.", point="6 × 7 is 5 sevens (35) and 1 more seven: 42.", steps=["5 × 7 = 35.", "35 + 7 = 42."],
         ell="Frame: “6 times 7 is ___.”", tier2="Multiplication chart: the 7 column.", watch="Saying 48. Response: “5 sevens and 1 more.”",
         tools=[{"k": "array", "rows": 6, "cols": 7, "showTotal": True}],
         support=SC(["Make 6 rows of 7 cubes. Split into 5 rows and 1 row: 35 + 7."], ["Array 6 by 7 split after 5 rows."], "“Split it into facts you know.”", [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}])),
    dict(intro="In this box we divide by 6.", point="24 hundreds ÷ 6 = 4 hundreds; 3 tens will not share: 0, exchange; 36 ones ÷ 6 = 6: 406.", steps=["24 ÷ 6 = 4.", "3 ÷ 6 = 0: write 0.", "36 ÷ 6 = 6."],
         ell="Frame: “2,436 divided by 6 is ___.”", tier2="Place value counters in 6 groups.", watch="Writing 46 (no 0). Response: “What goes in the tens?”",
         tools=[{"k": "column", "op": "÷", "a": "2,436", "b": 6}],
         support=SC(["Show 2,436 with counters. Exchange 2 thousands for 20 hundreds: 24 hundreds. Share into 6: 4 each.", "3 tens will not share: exchange for 30 ones. 36 ones: 6 each."],
                    ["Bar of 2,436 in 6 equal parts: 406."], "“A place that will not share gets a 0.”", [{"k": "column", "op": "÷", "a": "2,436", "b": 6}])),
    dict(intro="In this box we multiply a 4-digit number by 3.", point="3 × 4,213: 3 × 4,000 = 12,000; 3 × 200 = 600; 3 × 10 = 30; 3 × 3 = 9: 12,639.", steps=["Multiply each place.", "Add: 12,000 + 600 + 30 + 9."],
         ell="Frame: “4,213 times 3 is ___.”", tier2="Place value counters: 3 groups.", watch="Writing 2,639 (lost the ten thousand). Response: “12 thousands is 1 ten thousand and 2 thousands.”",
         tools=[{"k": "column", "op": "x", "a": "4,213", "b": "3"}],
         support=SC(["Make 4,213 with counters 3 times. Join each column.", "12 thousands: swap 10 for 1 ten thousand."], ["Area model: 3 by 4,000 + 200 + 10 + 3."], "“Multiply each place, then regroup.”",
                    [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4,213"}, {"k": "column", "op": "x", "a": "4,213", "b": "3"}])),
    dict(intro="In this box we subtract money.", point="Count on from QR 1.75: + 25 dirhams to QR 2, + QR 3 to QR 5: QR 3.25.", steps=["1.75 to 2.00: 0.25.", "2.00 to 5.00: 3.00.", "0.25 + 3 = 3.25."],
         ell="Frame: “The change is QR ___.”", tier2="Play coins and notes.", watch="Writing QR 4.35. Response: “Count on from 1.75.”",
         tools=[{"k": "coins", "bills": [5], "price": "QR 1.75"}],
         support=SC(["Play money: QR 5 note; pay QR 1.75.", "Count on with coins: 25 dirhams to QR 2, then QR 3: change QR 3.25."], ["Number line 1.75 to 5: jumps + 0.25 and + 3."],
                    "“Counting on finds the difference.”", [{"k": "coins", "bills": [5], "price": "QR 1.75"}, {"k": "numberline", "from": 1.5, "to": 5, "step": 0.25, "labels": "ends", "open": True, "jumps": [[1.75, 2, "+0.25"], [2, 5, "+3"]]}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel array multchart areamodel numberline column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "column", "op": "÷", "a": "2,436", "b": 6}, {"k": "pvchart", "digits": "2,436", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": 2436, "answer": 406}],
        [{"k": "column", "op": "x", "a": "4,213", "b": "3"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4,213"}, {"k": "base10", "a": 4213, "op": "show"}],
        [{"k": "coins", "bills": [5], "price": "QR 1.75"}, {"k": "numberline", "from": 1.5, "to": 5, "step": 0.25, "labels": "ends", "open": True, "jumps": [[1.75, 2, "+0.25"], [2, 5, "+3"]]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4}, {"k": "column", "op": "x", "a": "3", "b": "4", "mode": "steps"}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 4}, {"k": "areamodel", "a": 30, "b": 4, "split": "place"}],
        [{"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 4}, {"k": "column", "op": "÷", "a": "12", "b": "4", "mode": "steps"}],
    ],
    "ido": [
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [3, 4]}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [120]}],
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 45, "total": 270}, {"k": "areamodel", "a": 45, "b": 5, "split": "place"}, {"k": "column", "op": "x", "a": "45", "b": "5", "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "array", "rows": 6, "cols": 8, "showTotal": True}, {"k": "multchart", "col": 8}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 8, "area": 480, "answer": 60}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 64, "total": 256}, {"k": "areamodel", "a": 64, "b": 5, "split": "place"}, {"k": "column", "op": "x", "a": "64", "b": "5", "mode": "steps"}],
        [{"k": "numberline", "from": 1990, "to": 6010, "step": 1000}, {"k": "column", "op": "-", "a": "5,999", "b": "1,999", "mode": "steps"}, {"k": "pvchart", "digits": "5,999", "cols": ["Th", "H", "T", "O"]}],
    ],
    "youdo": [
        [{"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6}, {"k": "areamodel", "a": 6, "b": 7, "split": [[6], [5, 2]]}],
        [{"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "multchart", "col": 9}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 360, "answer": 90}],
        [{"k": "barmodel", "mode": "equal", "groups": 5, "each": 25, "total": 125}, {"k": "areamodel", "a": 25, "b": 4, "split": "place"}, {"k": "column", "op": "x", "a": "25", "b": "4", "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 10, "each": 48, "total": 480}, {"k": "areamodel", "a": 48, "b": 10, "split": "place"}, {"k": "column", "op": "x", "a": "48", "b": "10", "mode": "steps"}],
        [{"k": "barmodel", "mode": "equal", "groups": 16, "each": 12, "total": 192}, {"k": "areamodel", "a": 12, "b": 15, "split": "place"}, {"k": "column", "op": "x", "a": "12", "b": "15", "mode": "steps"}],
        [{"k": "numberline", "from": 1990, "to": 6010, "step": 1000}, {"k": "column", "op": "-", "a": "6,000", "b": "2,000", "mode": "steps"}, {"k": "pvchart", "digits": "6,000", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "numberline", "open": True, "from": 7.92, "to": 8.0, "jumps": [[8.0, 7.92, "−0.08"]]}, {"k": "column", "op": "-", "a": "8.00", "b": "0.08"}, {"k": "pvchart", "digits": "8.00", "cols": ["O", "t", "h"]}],
        [{"k": "numberline", "from": 200, "to": 900, "step": 100}, {"k": "column", "op": "-", "a": "834", "b": "309", "mode": "steps"}, {"k": "pvchart", "digits": "834", "cols": ["H", "T", "O"]}],
    ],
    "exit": [
        [{"k": "array", "rows": 8, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 9, "hit": [8, 9]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 9, "area": 720, "answer": 80}],
        [{"k": "barmodel", "mode": "equal", "groups": 6, "each": 85, "total": 510}, {"k": "areamodel", "a": 85, "b": 5, "split": "place"}, {"k": "column", "op": "x", "a": "85", "b": "5", "mode": "steps"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 42, "rows": 7}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "pvchart", "digits": "2,436", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "2,436", "b": 6}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4,213"}, {"k": "areamodel", "a": 4213, "b": 3, "split": "place"}),
        ({"k": "coins", "bills": [5], "price": "QR 1.75"}, {"k": "numberline", "from": 1.5, "to": 5, "step": 0.25, "labels": "ends", "open": True, "jumps": [[1.75, 2, "+0.25"], [2, 5, "+3"]]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "counters", "n": 12, "rows": 3}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
    ],
    "ido": [
        ({"k": "counters", "n": 12, "rows": 4}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "digits": "45", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 45, "total": 270}),
    ],
    "wedo": [
        ({"k": "counters", "n": 48, "rows": 8}, {"k": "array", "rows": 6, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "digits": "64", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 64, "total": 256}),
        ({"k": "pvchart", "digits": "5,999", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 7000, "step": 1000, "labels": "all", "open": True, "jumps": [[1999, 2000, "+1"], [2000, 6000, "+4,000"]]}),
    ],
    "youdo": [
        ({"k": "counters", "n": 42, "rows": 6}, {"k": "array", "rows": 7, "cols": 6, "showTotal": True}),
        ({"k": "counters", "n": 36, "rows": 4}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "digits": "25", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 25, "total": 125}),
        ({"k": "barmodel", "mode": "equal", "groups": 9, "each": 48, "total": 432}, {"k": "column", "op": "x", "a": "48", "b": "10", "mode": "steps"}),
        ({"k": "pvchart", "digits": "12", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 16, "each": 12, "total": 192}),
        ({"k": "pvchart", "digits": "6,000", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 1000, "to": 7000, "step": 1000, "labels": "all", "marks": [1999, 2000, 2001, 5999, 6000, 6001]}),
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "price": "QR 7.92"}, {"k": "column", "op": "-", "a": "8.00", "b": "0.08"}),
        ({"k": "pvchart", "digits": "834", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 300, "to": 850, "step": 50, "labels": "all", "marks": [300, 309, 825, 834]}),
    ],
    "exit": [
        ({"k": "counters", "n": 72, "rows": 9}, {"k": "array", "rows": 8, "cols": 9, "showTotal": True}),
        ({"k": "pvchart", "digits": "85", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 85, "total": 510}),
    ],
})
