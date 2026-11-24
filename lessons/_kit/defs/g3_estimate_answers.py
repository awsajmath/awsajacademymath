"""G3 · Estimate answers.
Sources: WRM Y4 Autumn Block 2 (Addition and subtraction) Step 9 teaching slides, worksheet and its Guide D teaching
guide (Curriculum Hub), plus the CCSS test formats (choose the best estimate from 4 options, circle all, explain).
Pictures are redrawn: rounding number lines (svg.round_line). Round each number first, then add or subtract the
rounded numbers; use the estimate to predict and to check the exact answer. Money in Qatari riyals (QR).
Built by year batch yb34 in the new design (warm4, intros, tools, calc cells, test formats, work areas)."""
import svg
from defs._yb34 import (lines, yes_no, Wm, wcalc, big, fr, frs, choices, mc, tf_rows, vstack,
                        note, attach, guide, gd, finish_warm, COL, NL)

RL = svg.round_line

L = dict(
    id="G3_Estimate_answers", warm_h=30, check_h=46,
    tools=["numberline", "column", "pvchart"],
    grade="Grade 3",
    title="Estimate answers",
    ican="I can estimate an answer by rounding. I use my estimate to check.",
    ccss="3.NBT.A.1, 3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 9",
    prereq=[
        dict(q=fr("437 to the nearest 100: {B}"), a="400", slide="Round 437 to the nearest 100."),
        dict(q=fr("795 to the nearest 100: {B}"), a="800", slide="Round 795 to the nearest 100."),
        dict(q=big("37 + 26 ="), a="63", slide="37 + 26 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("estimate", "an answer that is close, not exact"), ("round", "change to the nearest 10, 100 or 1,000"),
               ("exact", "the true answer")],
        svg=RL(400, 500, 437),
        rule="Round each number. Add or subtract the rounded numbers. The answer is about ___. Then check the exact answer.",
        stem="___ rounds to ___, so the answer is about ___.",
    ),
    ido=[
        dict(prompt="Ron has QR 900. A bike costs QR 437. A helmet costs QR 266. Estimate: can Ron buy both?",
             svg=vstack(RL(400, 500, 437, w=300), RL(200, 300, 266, w=300)),
             work=frs("400 + 300 = {B}", "Can Ron buy both? {B}"), a="QR 700. Yes: about QR 700 is less than QR 900.",
             notes="SAY: “We do not need the exact answer. 437 rounds to 400. 266 rounds to 300. About QR 700. QR 700 is less than QR 900, so yes.”"),
        dict(prompt="Estimate 5,867 − 2,134. Round to the nearest 1,000.", svg=RL(5000, 6000, 5867, w=300),
             work=fr("{B} − {B} = {B}"), a="6,000 − 2,000 = 4,000",
             notes="Round both numbers first: 5,867 is nearer 6,000; 2,134 is nearer 2,000. “The answer is about 4,000.”"),
        dict(prompt="Estimate 385 + 567. Then find the exact answer. Is it close?", work=frs("Estimate: 400 + 600 = {B}", "Exact: 385 + 567 = {B}"),
             a="1,000. 952. Yes, 952 is close to 1,000.",
             notes="Estimate first: about 1,000. Column method: 952. ASK: “Is 952 close to 1,000?” Yes: our answer makes sense."),
    ],
    wedo=[
        dict(wide=True, prompt="Estimate 2,345 + 3,612. Round to the nearest 1,000.", work=fr("{B} + {B} = {B}"), a="2,000 + 4,000 = 6,000",
             notes="Partners: A rounds 2,345 (2,000), B rounds 3,612 (4,000). Together: about 6,000."),
        dict(prompt="Which is the best estimate of 498 + 307? Circle it.", work=mc(["700", "800", "900", "1,000"]), a="b) 800 (500 + 300)",
             notes="ASK: “What does 498 round to? 307?” 500 and 300: about 800."),
        dict(prompt="Find 3,456 + 2,389. Kim rounds to the nearest 100. Mo rounds to the nearest 1,000. The exact answer is 5,845. Whose estimate is closer?",
             work=True, a="Kim: 3,500 + 2,400 = 5,900. Mo: 3,000 + 2,000 = 5,000. Kim's is closer.",
             notes="Work both on the grid. 5,900 is 55 away from 5,845; 5,000 is 845 away. “Rounding to the nearest 100 is closer.”"),
        dict(prompt="Ali says 4,527 + 1,386 = 5,813. Estimate to check. Is Ali right?", work=fr("4,500 + 1,400 = {B}") + yes_no(),
             a="5,900. No: 5,813 is far from 5,900. Ali forgot an exchange: 5,913.",
             notes="Estimate to the nearest 100: 5,900. “Is 5,813 close? It is 87 away: check again.” Exact: 5,913."),
    ],
    youdo=[
        dict(stars=1, prompt="Estimate 682 + 219. Round to the nearest 100. Then find the exact answer.", work=True,
             a="700 + 200 = 900. Exact: 901. Close."),
        dict(stars=1, prompt="Round 682 to the nearest 100. Circle it.", work=choices(["600", "700"]), a="700"),
        dict(stars=1, prompt="Estimate 791 − 312. Round to the nearest 100.", work=fr("{B} − {B} = {B}"), a="800 − 300 = 500"),
        dict(stars=2, prompt="A school has 1,476 books. It buys 2,318 more books. Estimate to the nearest 100. Then find the exact number of books.",
             work=True, a="1,500 + 2,300 = 3,800. Exact: 3,794 books."),
        dict(stars=2, wide=True, prompt="Estimate 4,762 + 3,195. Round to the nearest 1,000.", work=fr("{B} + {B} = {B}"), a="5,000 + 3,000 = 8,000"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.", work=tf_rows("615 + 287 is about 900", "3,812 − 1,490 is about 1,000"),
             a="True (600 + 300). False (4,000 − 1,000 = 3,000, or 3,800 − 1,500 = 2,300)."),
        dict(stars=3, wide=True, prompt="Which have an answer of about 600? Circle all of them.", work=mc(["289 + 312", "806 − 198", "452 + 251", "950 − 412"]),
             a="a) 300 + 300 = 600, b) 800 − 200 = 600, d) 1,000 − 400 = 600 (c is about 800)"),
        dict(stars=3, prompt="Sam says 2,568 + 1,745 = 3,213. Use an estimate. Explain why Sam is wrong.",
             work=fr("2,568 + 1,745 is about {B}.") + lines(2), a="About 4,300 (2,600 + 1,700). 3,213 is far from 4,300. The exact answer is 4,313."),
    ],
    exit=[
        dict(wide=True, prompt="Estimate 607 + 395. Round to the nearest 100.", work=fr("{B} + {B} = {B}"), a="600 + 400 = 1,000"),
        dict(wide=True, prompt="The exact answer is 1,002. Is your estimate sensible? Explain.", work=yes_no() + fr("1,002 is close to {B}."),
             a="Yes. 1,002 is close to 1,000."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 9 · Estimate answers"
L["guide_url"] = "https://drive.google.com/file/d/19fFBxeEFJPHjh2kZrH0mY7QqvZDHdBIX/view"
L["guide"] = guide(
    one="Estimate a sum or difference by rounding each number first, then use the estimate to predict and check: “___ rounds to ___, so the answer is about ___.”",
    dnm="round BOTH numbers before adding; an estimate is not the exact answer; rounding to a smaller place is closer.",
    model="Rounding on a number line (the two multiples and the halfway point) and estimate and exact side by side.",
    avoid="Skipping the exact column method when it is asked for. Treating the estimate as the answer.",
    strands=[], checks=["437 → 400.", "795 → 800.", "37 + 26 = 63 (an exchange)."],
    gate="if rounding to the nearest 100 and 1,000 is not secure, stay on the number line first (795 → 800, not 700).",
    vocab=[("estimate", "a close answer"), ("round", "change to the nearest 10, 100 or 1,000"), ("exact", "the true answer")],
    words=["“Round each number first.”", "“The answer is about ___.”", "“Is my exact answer close to my estimate?”"],
    routine="Round each number → add or subtract the rounded numbers → say “about ___” → find the exact answer → compare.",
    route=["Ron: can he afford it? About QR 700 &lt; QR 900.", "5,867 − 2,134 ≈ 6,000 − 2,000 = 4,000.", "385 + 567: estimate 1,000, exact 952: close."],
    ido_watch=["<b>Rounds 795 to 700:</b> “Which hundred is nearer? Use the number line.”", "<b>Rounds only one number:</b> “Round BOTH numbers.”"],
    talk="A rounds the first number, B the second. Together say “about ___”. Swap.",
    wedo_watch=["<b>Thinks a bigger place is more accurate:</b> “Compare both estimates with the exact answer.”", "<b>Accepts an answer far from the estimate:</b> “Not close? Check the column method.”"],
    stuck="Draw the number line between the two hundreds; mark halfway; place the number.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines and place value charts on the tables. Grid areas: write each step.",
    skip="Protect: round both, operate, say “about”. Leave ★★★ 8 (Sam) for fast finishers.",
    exits=["607 + 395 ≈ 600 + 400 = 1,000: rounds each, then adds.", "1,002 is close to 1,000: compares estimate and exact."],
    show="Show Sam's 2,568 + 1,745 = 3,213. “Estimate first. Is it sensible?”",
    stems="“___ rounds to ___, so the answer is about ___.” “My exact answer is close to my estimate, so it makes sense.”",
    support="Number lines in 100s and 1,000s, place value charts, base 10.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: estimate, round and exact.",
                      point="An estimate is a quick, close answer. We round each number so the calculation is easy, then compare with the exact answer.",
                      ell="Gesture: wobble a flat hand for “about”. Frame: “___ rounds to ___, so the answer is about ___.”",
                      student="“437 rounds to 400.” Choral, partner, alone.",
                      tier2="Number line 400 to 500: mark 450 halfway, then place 437.")
finish_warm(L, [
    wcalc("6 × 7 =", "42", "Multiply", "fluency"),
    Wm(fr("1,000 more than 3,450: {B}"), "4,450", "1,000 more than 3,450 is ___", "Place value", "last month"),
    wcalc("5,231 − 1,415 =", "3,816", "Subtract", "last week"),
    Wm(f'Circle the bigger fraction.{choices(["3/4", "2/4"])}', "3/4", "Which is bigger: 3 quarters or 2 quarters?", "Fractions", "last term"),
], "A times table chart for box 1; a place value chart for box 2; base 10 for box 3; fraction strips for box 4.")

N = note
attach(L, {
    "prereq": [
        N("In this problem we round 437 to the nearest 100.", "437 is between 400 and 500; 450 is halfway; 437 is nearer 400.", "Frame: “437 rounds to 400.”",
          "Number line 400 to 500 with 450 marked.", "Writing 500. Response: “Is 437 before or after 450?”", tools=[NL(400, 500, 10, marks=[437], labels=[400, 450, 500])]),
        N("In this problem we round 795 to the nearest 100.", "795 is past 750, so it rounds up to 800.", "Frame: “795 rounds to 800.”",
          "Number line 700 to 800.", "Writing 700. Response: “Which hundred is nearer?”", tools=[NL(700, 800, 10, marks=[795], labels=[700, 750, 800])]),
        N("In this problem we add with an exchange.", "7 + 6 = 13: exchange 10 ones for 1 ten. 3 + 2 + 1 = 6. 63.", "Frame: “I exchange 10 ones for 1 ten.”",
          "Base 10 beside the columns.", "Writing 513 (no exchange). Response: “13 ones: write 3, exchange 1 ten.”",
          stuck="Gate: if rounding is not secure, reteach it on a number line first.", tools=[COL("+", 37, 26)]),
    ],
    "ido": [
        N("In this problem we estimate to decide.", "Round each price: 400 + 300 = 700. About QR 700 is less than QR 900, so yes.", "Frame: “437 rounds to 400.”",
          "Number lines for each price.", "Working out the exact answer first. Response: “We only need about. Round.”",
          steps="1. Round 437: 400. 2. Round 266: 300. 3. 400 + 300 = 700. 4. 700 is less than 900: yes.",
          student="“The answer is about QR 700.”", tools=[NL(400, 500, 10, marks=[437]), NL(200, 300, 10, marks=[266])]),
        N("In this problem we estimate a difference.", "6,000 − 2,000 = 4,000.", "Frame: “5,867 rounds to 6,000.”",
          "Number line 5,000 to 6,000 with 5,500 marked.", "Rounding 5,867 to 5,000. Response: “Is it past halfway?”",
          steps="1. Round 5,867: 6,000. 2. Round 2,134: 2,000. 3. Subtract: 4,000.", tools=[NL(5000, 6000, 100, marks=[5867], labels=[5000, 5500, 6000])]),
        N("In this problem we estimate, then check the exact answer.", "Estimate 1,000; exact 952; they are close, so the answer makes sense.", "Frame: “My exact answer is close to my estimate.”",
          "Write estimate and exact side by side.", "Saying 952 is wrong because it is not 1,000. Response: “Close, not the same.”",
          steps="1. Round: 400 + 600 = 1,000. 2. Column method: 952. 3. Compare: close.", tools=[COL("+", 385, 567)]),
    ],
    "wedo": [
        N("In this problem we estimate a sum to the nearest 1,000.", "2,000 + 4,000 = 6,000.", "Frame: “3,612 rounds to 4,000.”", "Number lines in 1,000s.",
          "Rounding 3,612 to 3,000. Response: “Look at the hundreds digit: 6.”", tools=[NL(3000, 4000, 100, marks=[3612], labels=[3000, 3500, 4000])]),
        N("In this problem we choose the best estimate.", "498 → 500, 307 → 300: about 800.", "Read the 4 choices aloud.", "Round each number on a number line.",
          "Circling 700 (rounding down). Response: “498 is nearer 500.”", tools=[NL(400, 500, 10, marks=[498])]),
        N("In this problem we compare 2 estimates.", "Kim 5,900, Mo 5,000; the exact answer is 5,845, so Kim is closer.", "Frame: “___'s estimate is closer because ___.”",
          "Draw a number line 5,000 to 6,000 on the grid; mark all 3.", "Thinking 1,000s are better. Response: “Which is nearer 5,845?”",
          steps="1. Kim: 3,500 + 2,400 = 5,900. 2. Mo: 3,000 + 2,000 = 5,000. 3. Compare with 5,845. 4. Kim is closer.",
          tools=[NL(5000, 6000, 100, marks=[5000, 5845, 5900], labels=[5000, 5500, 6000])]),
        N("In this problem we check Ali's answer with an estimate.", "About 5,900; 5,813 is not close, so check: exact 5,913.", "Frame: “Ali is not right because ___.”",
          "Column method on the grid after the estimate.", "Agreeing with Ali. Response: “Is 5,813 close to 5,900?”", tools=[COL("+", 4527, 1386)]),
    ],
    "youdo": [
        N("In this problem we estimate, then find the exact answer.", "700 + 200 = 900; exact 901: close, so it makes sense.", "Frame: “About ___. Exactly ___.”",
          "Number line 600 to 700 first; base 10 for the column method.", "Doing only one step. Response: “Estimate, then exact.”",
          steps="1. Round 682: 700. 2. Round 219: 200. 3. Estimate: 900. 4. Column method: 901. 5. Compare.",
          tell="“Round both numbers first. Then check with the column method.”", tools=[NL(600, 700, 10, marks=[682]), COL("+", 682, 219)]),
        N("In this problem we round 682.", "682 is past 650, so it rounds to 700.", "Frame: “682 rounds to 700.”", "Number line 600 to 700, 650 marked.",
          "Circling 600. Response: “Is 682 before or after 650?”", steps="1. Find the 2 hundreds: 600 and 700. 2. Halfway is 650. 3. 682 is after 650. 4. Circle 700.",
          tell="“Look at the tens digit.”", tools=[NL(600, 700, 10, marks=[682], labels=[600, 650, 700])]),
        N("In this problem we estimate a difference.", "800 − 300 = 500.", "Frame: “791 rounds to 800.”", "Number lines in 100s.",
          "Rounding 312 to 400. Response: “Is 312 nearer 300 or 400?”", steps="1. Round 791: 800. 2. Round 312: 300. 3. Subtract: 500.",
          tell="“Round, then subtract.”", tools=[NL(300, 400, 10, marks=[312])]),
        N("In this problem we estimate, then find the exact number.", "1,500 + 2,300 = 3,800; exact 3,794: close.", "Frame: “About ___. Exactly ___.”",
          "Write the estimate on the left of the grid, the column method on the right.", "Doing only the estimate. Response: “2 steps: estimate, then exact.”",
          steps="1. Round: 1,500 and 2,300. 2. Estimate: 3,800. 3. Column method: 3,794. 4. Compare.", tell="“Estimate first. Then check with the exact answer.”",
          tools=[COL("+", 1476, 2318)]),
        N("In this problem we round to the nearest 1,000.", "5,000 + 3,000 = 8,000.", "Frame: “4,762 rounds to 5,000.”", "Number line 4,000 to 5,000.",
          "Rounding 3,195 to 4,000. Response: “Look at the hundreds digit: 1.”", steps="1. Round 4,762: 5,000. 2. Round 3,195: 3,000. 3. Add: 8,000.",
          tell="“The hundreds digit decides.”", tools=[NL(4000, 5000, 100, marks=[4762])]),
        N("In this problem we check estimates.", "615 + 287 ≈ 600 + 300 = 900: True. 3,812 − 1,490 is about 2,000 to 3,000, not 1,000: False.", "Teach: True = right. False = not right.",
          "Round each number on a number line first.", "Calling row 2 true. Response: “Round both: 4,000 − 1,000.”",
          steps="1. Round both numbers. 2. Work out the estimate. 3. Same as the sentence? True. Not close? False.", tell="“Round, then compare.”", tools=[NL(3000, 4000, 100, marks=[3812])]),
        N("In this problem we circle all answers of about 600.", "Estimate each: a 600, b 600, c 800, d 600: circle a, b and d.", "Read “circle all”: more than one.",
          "Estimate each in the margin.", "Circling only one. Response: “Check every one.”", steps="1. Round both numbers in each. 2. Estimate. 3. Circle each about 600.",
          tell="“There can be more than one answer.”", tools=[NL(200, 400, 10, marks=[289, 312])]),
        N("In this problem we use an estimate to explain a mistake.", "About 4,300 (2,600 + 1,700); 3,213 is far away, so Sam is wrong.", "Frame: “Sam is wrong because ___.”",
          "Estimate on the number line first.", "Trying the exact sum only. Response: “Estimate first: is 3,213 close?”",
          steps="1. Round: 2,600 + 1,700. 2. Estimate: 4,300. 3. Compare with 3,213. 4. Explain.", tell="“An estimate tells you if an answer is silly.”",
          reveals="Uses an estimate to check.", tools=[COL("+", 2568, 1745)]),
    ],
    "exit": [
        N("In this problem we estimate a sum.", "600 + 400 = 1,000.", "Read it aloud.", "Allow a number line.",
          "Rounding only one number. Note it; reteach “round both”.", reveals="Rounds each number, then adds."),
        N("In this problem we judge if an estimate is sensible.", "1,002 is close to 1,000: yes.", "Read the frame aloud.", "Allow a number line.",
          "Saying no because they are not equal. Note it; reteach “close”.", reveals="Compares an estimate with the exact answer."),
    ],
})
