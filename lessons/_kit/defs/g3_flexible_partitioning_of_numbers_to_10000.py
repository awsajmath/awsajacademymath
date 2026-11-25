"""G3 · Flexible partitioning of numbers to 10,000. Year build yb61 (G3 W30).
Sources: WRM Y4 Autumn Block 1 Step 7 teaching slides, worksheet, TA pre-teach, TA worksheet, answers, true or false
and its Guide D teaching guide (Curriculum Hub). The same number partitioned in more than one way by exchanging
(1 thousand for 10 hundreds, 1 hundred for 10 tens); the parts still total the number. Pictures are our own:
place value counters on a Th | H | T | O chart that holds more than 9 in a column (exchanged numbers) and part-whole
models with non-standard parts. CCSS test formats: circle all, true / false equations, compare with <, > or =, explain."""
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, yes_no, lines)
from defs._yb54 import angle
from defs._yb61_d import chart, pwm
import svg

YN = yes_no()
PV = lambda d: {"k": "pvchart", "digits": d}
PWT = lambda w, parts: {"k": "partwhole", "whole": w, "parts": parts}
BIG = lambda s: uniq(W(s.replace(' data-cell="0"', "")))
PIC = lambda s: uniq(s)

WARM4 = [
    calc("9 × 4 =", "36", "Multiply", "fluency"),
    Wm(f'Is this a right angle?{vis(angle(90, rot=30, L=130, arc=False, right_mark=False))}{YN}', "Yes",
       "Is this a right angle? Check with a right-angle checker.", "Angles", "last week"),
    Wm('Write 3:45 pm in 24-hour time.' + big("{B}"), "15:45", "Write 3:45 pm in 24-hour time.", "Time", "last month"),
    calc("602 − 245 =", "357", "Subtract", "last term"),
]

L = dict(
    id="G3_Flexible_partitioning_of_numbers_to_10000", warm_h=30, check_h=46,
    tools=["pvchart", "pv100", "pv10", "partwhole", "flat"],
    grade="Grade 3",
    title="Flexible partitioning of numbers to 10,000",
    ican="I can partition a 4-digit number in more than one way.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 7",
    prereq=[
        dict(q=big("30 ones = {B} tens"), a="3", slide="30 ones = ___ tens"),
        dict(q=big("10 hundreds = {B}"), a="1,000", slide="10 hundreds = ___"),
        dict(q=f'Circle the value of the 6 in 3,628.{choices([6, 60, 600])}', a="600", slide="What is the 6 in 3,628 worth? 6, 60 or 600?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("exchange", "swap for the same value: 1 hundred for 10 tens"),
               ("total", "all the parts added together")],
        svg=svg.side_by_side(pwm(2239, [2000, 200, 30, 9], r=44, fs=24), pwm(2239, [2000, 100, 130, 9], r=44, fs=24), gap=50),
        rule="Exchange 1 hundred for 10 tens. The parts change. The total stays the same: 2,239 = 2,000 + 100 + 130 + 9.",
        stem="I exchange 1 ___ for 10 ___, so ___ = ___ + ___ + ___ + ___. It is still the same number.",
    ),
    ido=[
        dict(wide=True, prompt="Exchange 1 hundred for 10 tens. Complete.", svg=PIC(chart(2, 1, 13, 9)),
             work=fr("2,239 = 2,000 + 100 + {B} + 9"), a="130"),
        dict(wide=True, prompt="Exchange 1 thousand for 10 hundreds. Complete.", svg=PIC(chart(1, 12, 3, 9)),
             work=fr("2,239 = 1,000 + {B} + 30 + 9"), a="1,200"),
        dict(wide=True, prompt="Circle the value of 20 hundreds.", work=big("20 hundreds") + choices([20, 200, "2,000"]), a="2,000"),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=BIG(pwm(9572, [9000, 300, None, 2])), work="", a="270"),
        dict(prompt="Complete the part-whole model.", svg=BIG(pwm(6405, [4000, None, 5])), work="", a="2,400"),
        dict(wide=True, prompt="Dani exchanges 1 hundred for 10 tens. Complete.", svg=PIC(chart(2, 2, 11, 5)),
             work=frs("2,315 = 2,000 + {B}", "+ {B} + 5"), a="200 and 110"),
        dict(wide=True, prompt="Write <, > or =.", work=frs("32 hundreds {B} 3,200", "30 tens + 2 ones {B} 32"), a="= (both are 3,200). > (302 > 32)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the part-whole model.", svg=BIG(pwm(3472, [3000, 400, None, 12])), work="", a="60"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=BIG(pwm(5263, [5000, 100, None, 13])), work="", a="150"),
        dict(stars=1, wide=True, prompt="What number is shown?", svg=PIC(chart(1, 13, 4, 2)),
             work=fr("1,000 + 1,300 + 40 + 2 = {B}"), a="2,342"),
        dict(stars=2, wide=True, prompt="Exchange 1 thousand for 10 hundreds. Complete.", work=fr("4,136 = 3,000 + {B} + 30 + 6"), a="1,100"),
        dict(stars=2, wide=True, prompt="Circle all that are equal to 4,600.",
             work=choices(["46 hundreds", "4,000 + 600", "3 thousands and 16 hundreds", "460 ones"]),
             a="46 hundreds, 4,000 + 600, 3 thousands and 16 hundreds (460 ones is only 460)"),
        dict(stars=2, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("20 hundreds = 2,000", "32 tens = 32", "7,500 = 6,000 + 1,500"), a="True. False (32 tens = 320). True."),
        dict(stars=3, wide=True, prompt="Partition 3,472 in 2 new ways.", work=frs("3,472 = {B} + {B} + {B}", "3,472 = {B} + {B} + {B}"),
             a="For example 3,000 + 400 + 72 and 2,000 + 1,400 + 72"),
        dict(stars=3, wide=True, work=True, multistep=True,
             prompt="Tiny says 5,000 + 1,400 + 20 + 9 = 51,429. 1. Find the total. 2. Is Tiny right? Explain.",
             a="5,000 + 1,400 = 6,400. 6,400 + 29 = 6,429. Tiny is not right: 1,400 is 1 thousand and 4 hundreds, so the total is 6,429."),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr("2,339 = 2,000 + 300 + {B} + 19"), a="20"),
        dict(wide=True, prompt="True or false? Explain.", work=tf_rows("20 hundreds = 2,000") + lines(1),
             a="True. 10 hundreds = 1,000, so 20 hundreds = 2,000."),
    ],
)
L["student_intro"] = "In this lesson we will partition a 4-digit number in more than one way."

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 7 · Flexible partitioning of numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1uDetzOsWSkI2sVfBO6WB8DOFzkUa6dW1/view"
L["guide"] = guide(
    one="The same number can be partitioned in many ways by exchanging: “2,239 = 2,000 + 200 + 30 + 9, and also 2,000 + 100 + 130 + 9. It is still the same number.”",
    dnm="1 thousand = 10 hundreds and 1 hundred = 10 tens. A part can be more than 9 of its unit (130, 1,200, 13). Every partition must still total the number: add the parts back.",
    model="Place value counters on a Thousands | Hundreds | Tens | Ones chart: exchange 1 counter for 10 in the next column, then a part-whole model with the new parts.",
    avoid="Saying there is only one way. Reading 5,000 + 1,400 + 20 + 9 as 51,429 (join the values, not the digits).",
    strands=["multiply (fluency)", "angles (last week)", "time (last month)", "subtract (last term)"],
    checks=["30 ones = 3 tens.", "10 hundreds = 1,000.", "3,628 = 3,000 + 600 + 20 + 8."],
    gate="if exchanging is not secure, stay here: swap 10 tens for 1 hundred and back with real counters, naming it, before any flexible partition.",
    vocab=[("partition", "split a number into parts"), ("exchange", "swap for the same value: 1 hundred for 10 tens"),
           ("total", "all the parts added together")],
    words=["“Is this still the same number? Prove it.”", "“Exchange 1 thousand. How many hundreds now?”",
           "“Can you partition it a different way?”", "“Do the parts still add up to the total?”"],
    routine="Read it, exchange on the chart, say the swap (“1 hundred for 10 tens”), write the new parts, add back to check.",
    route=["Recap the standard partition of 2,239.", "Exchange 1 hundred for 10 tens: 2,000 + 100 + 130 + 9.", "Exchange 1 thousand for 10 hundreds: 1,000 + 1,200 + 30 + 9.",
           "Add the parts back: still 2,239.", "20 hundreds is 2,000.", "Non-standard parts in part-whole models; compare and true or false."],
    ido_watch=["<b>Parts no longer total the number:</b> “Add the parts. Do they make 2,239? Count the counters again.”",
               "<b>Exchanges the wrong amount (1 hundred = 100 tens):</b> “Show 1 hundred as 10 tens on the chart.”"],
    talk="Partner A partitions the number one way. Partner B exchanges 1 counter and writes a new way. Both add the parts back: “It is still ___ because the parts total ___.”",
    wedo_watch=["<b>Thinks there is only one way:</b> “Do you agree that there is only one way? Exchange 1 hundred and see.”",
                "<b>30 tens + 2 ones read as 32:</b> “30 tens is 300. Build it.”"],
    stuck="Exchange one column only and keep the others the same. Use a 3-digit number first (342 = 200 + 140 + 2).",
    indep="Check every student's first ★ problem within 2 minutes. Keep counters and a chart mat on every table. Read each question aloud. The ★★★ 2-step problem has grid paper.",
    skip="Protect: same number, exchange one column, rewrite, add back to check. Leave the ★★★ problems until one clean flexible partition is secure.",
    exits=["2,339 = 2,000 + 300 + 20 + 19: exchanges to make a non-standard part.", "20 hundreds = 2,000 (true): renames across units."],
    show="Show “7,500 = 6 thousands + 15 hundreds.” “True or false? How do you know?” (True: 6,000 + 1,500 = 7,500.)",
    stems="“I exchange 1 ___ for 10 ___.” “It is still ___ because the parts total ___.” “There is more than one way to partition it.”",
    support="Place value counters, a Th | H | T | O chart mat, base-10, mini whiteboards.",
)
finish_warm(L, WARM4, "Counters in 9 groups of 4 for box 1; a paper right-angle checker for box 2; a clock and a 24-hour number line for box 3; a number line or counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: partition, exchange and total.",
                      point="1 hundred is worth the same as 10 tens, so exchanging changes the parts but not the total: the number stays the same.",
                      ell="Gesture the swap: one counter out, 10 in. Chorus: “1 hundred = 10 tens.” Frame: “I exchange 1 ___ for 10 ___.”",
                      student="“It is still 2,239 because the parts total 2,239.” Choral, partner, alone.",
                      tier2="Do the swap with real counters on a chart mat before any writing. Keep both partitions side by side.",
                      watch="Saying the number got bigger (13 tens). Response: “Add the parts back. Is it still 2,239?”")

attach(L, {
    "prereq": [
        N("In this problem we exchange ones for tens.", "10 ones make 1 ten, so 30 ones make 3 tens.", ["Count 30 in tens: 10, 20, 30.", "That is 3 tens."],
          "Frame: “30 ones = 3 tens.”", "Swap 10 cubes for 1 rod, 3 times.", "Writing 30. Response: “How many groups of 10?”", tools=[{"k": "bundles", "tens": 3, "ones": 0}]),
        N("In this problem we exchange hundreds for a thousand.", "10 hundreds make 1 thousand: 1,000.", ["Count in hundreds to 1,000.", "Count the hundreds: 10."],
          "Frame: “10 hundreds = 1,000.”", "Stack 10 flats: 1 thousand cube.", "Writing 100. Response: “Count in hundreds: 100, 200 … 1,000.”", tools=[PV(1000)]),
        N("In this problem we find the value of a digit.", "The 6 in 3,628 is in the hundreds column, so it is worth 600: 3,628 = 3,000 + 600 + 20 + 8.",
          ["Find the 6.", "Name its column: hundreds.", "Circle 600."], "Frame: “The 6 is worth 600.”", "Build 3,628 with counters.",
          "Writing 6. Response: “The 6 is in the hundreds. What is it worth?”", stuck="Gate: if exchanging is not secure, swap counters on a chart first.", tools=[PV(3628)]),
    ],
    "ido": [
        N("In this problem we exchange 1 hundred for 10 tens.", "1 hundred is 10 tens, so the hundreds go down to 100 and the tens go up to 13 tens: 130. The total stays 2,239.",
          ["Start: 2,000 + 200 + 30 + 9.", "Take 1 hundred. Put 10 tens in.", "Now 1 hundred and 13 tens: 130.", "Add back: 2,239."],
          "Frame: “I exchange 1 hundred for 10 tens, so the tens are 130.”", "Do the swap with real counters.",
          "Writing 30. Response: “Count the tens counters: 13 tens is 130.”", say="“Is this still 2,239? Prove it.”", tools=[PV(2239)]),
        N("In this problem we exchange 1 thousand for 10 hundreds.", "1 thousand is 10 hundreds, so 2 hundreds become 12 hundreds: 1,200.",
          ["Start: 2,000 + 200 + 30 + 9.", "Take 1 thousand. Put 10 hundreds in.", "12 hundreds is 1,200.", "Add back: 2,239."],
          "Frame: “I exchange 1 thousand for 10 hundreds.”", "Swap counters on the chart.", "Writing 12. Response: “12 hundreds is worth 1,200.”",
          say="“Exchange 1 thousand. How many hundreds now?”", tools=[PV(2239)]),
        N("In this problem we find the value of 20 hundreds.", "10 hundreds is 1,000, so 20 hundreds is 2,000.", ["10 hundreds is 1,000.", "10 more hundreds is 1,000 more.", "Circle 2,000."],
          "Forced choice: “20, 200 or 2,000?”", "Count 20 hundreds counters in tens.", "Circling 200. Response: “10 hundreds is 1,000. 20 hundreds?”",
          say="“How many hundreds make 1,000?”", tools=[PV(2000)]),
    ],
    "wedo": [
        N("In this problem we find a non-standard part.", "9,000 + 300 + ? + 2 = 9,572: the part is 270 (1 hundred went into the tens).",
          ["Add the parts you have: 9,302.", "What is left to 9,572? 270.", "Check: add all 4 parts."], "Frame: “9,572 = 9,000 + 300 + 270 + 2.”",
          "Build 9,572; exchange 1 hundred.", "Writing 70. Response: “Add back: 9,000 + 300 + 70 + 2 is 9,372.”", tools=[PWT(9572, [9000, 300, "?", 2])]),
        N("In this problem the missing part is 2,400.", "6,405 = 4,000 + ? + 5: 2,000 moved from the thousands, so the part is 2,400.",
          ["Add the parts you have: 4,005.", "What is left to 6,405? 2,400.", "Check: add the parts."], "Frame: “6,405 = 4,000 + 2,400 + 5.”",
          "Build 6,405; exchange 2 thousands for 20 hundreds.", "Writing 400. Response: “Add back: 4,000 + 400 + 5 is 4,405.”", tools=[PWT(6405, [4000, "?", 5])]),
        N("In this problem we write Dani's new parts.", "After the exchange: 2 hundreds and 11 tens: 2,000 + 200 + 110 + 5 = 2,315.",
          ["Count each column.", "2 hundreds: 200.", "11 tens: 110.", "Add back: 2,315."], "Frame: “Dani exchanged 1 hundred for 10 tens.”",
          "Do Dani's swap with counters.", "Writing 300 and 10. Response: “Dani moved 1 hundred. Count the counters now.”", tools=[PV(2315)]),
        N("In this problem we compare with <, > or =.", "32 hundreds is 3,200, so =. 30 tens + 2 ones is 302, so it is greater than 32.",
          ["Find the value of each side.", "Compare.", "Write the sign."], "Say the signs: “is equal to”, “is greater than”.",
          "Build 30 tens with base-10.", "Writing = for 30 tens + 2 ones and 32. Response: “30 tens is 300.”", tools=[{"k": "compare", "a": 302, "b": 32}]),
    ],
    "youdo": [
        N("In this problem we find a non-standard part.", "★ 3,000 + 400 + ? + 12 = 3,472: 1 ten became 10 ones, so the tens part is 60.",
          ["Add the parts you have: 3,412.", "What is left? 60.", "Check: add the parts."], "Frame: “3,472 = 3,000 + 400 + 60 + 12.”",
          "Use counters.", "Writing 70. Response: “Add back. Do you get 3,472?”", tell="“Add the parts back to check.”", tools=[PWT(3472, [3000, 400, "?", 12])]),
        N("In this problem we find a non-standard part.", "★ 5,000 + 100 + ? + 13 = 5,263: the tens part is 150.",
          ["Add the parts you have: 5,113.", "What is left? 150.", "Check: add the parts."], "Frame: “5,263 = 5,000 + 100 + 150 + 13.”",
          "Use counters.", "Writing 60. Response: “Add back. Is it 5,263?”", tell="“A part can be more than 9 tens.”", tools=[PWT(5263, [5000, 100, "?", 13])]),
        N("In this problem we read exchanged counters.", "★ 1 thousand, 13 hundreds, 4 tens, 2 ones: 1,000 + 1,300 + 40 + 2 = 2,342.",
          ["Count each column.", "13 hundreds is 1,300.", "Add: 2,342."], "Frame: “The number is 2,342.”", "Exchange 10 hundreds for 1 thousand.",
          "Writing 11,342. Response: “Add the values: 1,000 + 1,300.”", tell="“Add the values, do not join the digits.”", tools=[PV(2342)]),
        N("In this problem we exchange 1 thousand.", "★★ 4,136: 1 thousand becomes 10 hundreds, so 11 hundreds: 1,100.",
          ["Start: 4,000 + 100 + 30 + 6.", "Move 1 thousand to the hundreds.", "Write 1,100."], "Frame: “4,136 = 3,000 + 1,100 + 30 + 6.”",
          "Swap counters on a chart.", "Writing 100. Response: “Add back: is it 4,136?”", tell="“Where did the 1,000 go?”", tools=[PV(4136)]),
        N("In this problem we circle all that equal 4,600.", "★★ 46 hundreds, 4,000 + 600 and 3 thousands and 16 hundreds are all 4,600; 460 ones is 460.",
          ["Find the value of each card.", "Circle every one that is 4,600."], "Frame: “46 hundreds is 4,600.”", "Build each one with counters.",
          "Circling 460 ones. Response: “460 ones is only 460.”", tell="“There can be more than 1 answer.”", tools=[PV(4600)]),
        N("In this problem we check 3 equations.", "★★ 20 hundreds = 2,000 is true; 32 tens is 320, so false; 6,000 + 1,500 = 7,500 is true.",
          ["Find the value of each side.", "Same value: True.", "Not the same: False."], "Teach True = the same, False = not the same.", "Build with counters.",
          "Calling 32 tens = 32 true. Response: “1 ten is 10. 32 tens?”", tell="“Find the value of both sides.”", tools=[PV(320)]),
        N("In this problem we partition in 2 new ways.", "★★★ Exchange a different column each time: 3,000 + 400 + 72 or 2,000 + 1,400 + 72.",
          ["Exchange 1 thousand or 1 hundred.", "Write the new parts.", "Add back to check."], "Frame: “3,472 = ___ + ___ + ___.”",
          "Use counters to exchange.", "Parts that do not total 3,472. Response: “Add them back.”", tell="“Check each way: add the parts.”",
          reveals="Many partitions. Skip if overloaded.", tools=[PV(3472)]),
        N("In this problem we solve a 2-step problem.", "★★★ 5,000 + 1,400 = 6,400, then + 20 + 9 = 6,429. Tiny joined the digits.",
          ["Step 1: 5,000 + 1,400 = 6,400.", "Step 2: 6,400 + 29 = 6,429.", "Tiny is not right."], "Frame: “Tiny is not right because the total is ___.”",
          "Build 1,400 on a chart: 1 thousand and 4 hundreds.", "Agreeing with Tiny. Response: “Can 1,400 fit in the hundreds column?”",
          tell="“Step 1: add the big parts. Step 2: add the rest.”", reveals="Values, not digit strings. Skip if overloaded.", tools=[PV(6429)]),
    ],
    "exit": [
        N("In this problem we find a non-standard part.", "20 (19 ones is 1 ten and 9 ones).", ["Add the parts. Find what is left."], "Read the question aloud.",
          "Read aloud.", "Writing 30. Note it; reteach with counters.", reveals="Exchanges to make a non-standard part."),
        N("In this problem we explain an equation.", "True: 10 hundreds = 1,000, so 20 hundreds = 2,000.", ["Find the value of 20 hundreds."], "Read the question aloud.",
          "Read aloud.", "Circling False. Note it for tomorrow.", reveals="Renames across units."),
    ],
})
big_boxes(L)
finish(L)
