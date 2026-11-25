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
        dict(prompt="Use 64 × 5 = 320. Work out 64 × 4.", svg=bar_more(5, 64, total="320", sub=True),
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
             work=frs("8 × QR&nbsp;1 = QR&nbsp;{B}", "QR&nbsp;8 − QR&nbsp;{B} = QR&nbsp;{B}"), a="QR 8; QR 0.08; QR 7.92", multistep=True),
        dict(stars=3, wide=True, prompt="Tiny says: “834 − 309 = 843 − 300.” Explain why Tiny is wrong.",
             work=frs("834 − 9 = {B}", "{B} − 300 = {B}") + lines(1),
             a="825; 825 − 300 = 525. For a difference, take 9 from BOTH numbers. Tiny added 9 to one.", multistep=True),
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
        N("In this problem we explain Tiny's mistake.", "To keep a difference the same, change both numbers the same way: 834 − 9 and 309 − 9: 825 − 300 = 525.",
          ["Take 9 from both.", "825 − 300.", "525."], "Frame: “Tiny is wrong because ___.”", "Number line: slide both ends left by 9.",
          "Agreeing with Tiny. Response: “Tiny moved the numbers different ways. Does the gap stay the same?”", tell="“Both numbers move the same way.”",
          reveals="Adjusts a difference. Skip if overloaded.", tools=[{"k": "numberline", "from": 200, "to": 900, "step": 100}]),
    ],
    "exit": [
        N("In this problem we use the inverse.", "72 tens ÷ 9 = 8 tens = 80; 72 tens ÷ 8 = 9 tens = 90.", ["Say it in tens."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 8 and 9. Note it.", reveals="Scales and uses the inverse."),
        N("In this problem we add 1 more group.", "425 + 85 = 510.", ["1 more group of 85."], "Read the question aloud.", "Read aloud.",
          "Writing 426 or 430. Note it.", reveals="Adjusts a product by 1 group."),
    ],
})
