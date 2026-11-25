"""Grade 2 · Divide a 2-digit number by a 1-digit number - with remainders.
Sources: WRM Y3 Spring Block 1 (Multiplication and division B) Step 9 teaching slides, worksheet, answers, true or
false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Make as many equal groups as we can; what is left
over and cannot make another group is the remainder ("9 ÷ 4 = 2 remainder 1", written 2 r 1). The remainder is always
less than the divisor. Models: equal groups in loops with the remainder outside, jumps on a number line, a Tens | Ones
chart with the left-over ones beside it. No short division. Test formats: multiple choice, "circle all that apply",
True / False with "Explain", a missing number. Year build yb66."""
from defs._yb66 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, cq, groups, nline, share, pick, W)

EG = lambda g, e, r: {"k": "equalgroups", "groups": g, "each": e, "total": g * e + r, "remainder": r}
NL = lambda to, step, n: {"k": "numberline", "from": 0, "to": to, "step": 1, "labels": "all",
                          "jumps": [[i * step, (i + 1) * step, f"+{step}"] for i in range(n)]}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 10}
PVC = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}

WARM4 = [
    calc("5 × 4 =", "20", "Multiplication facts", "fluency"),
    calc("48 ÷ 3 =", "16", "Divide 2-digit by 1-digit", "last week"),
    calc("32 × 3 =", "96", "Multiply 2-digit by 1-digit", "last month"),
    Wm(wq("Write <, > or =.") + fr("345 {B} 354"), "<", "345 ___ 354. Write <, > or =.", "Compare numbers", "last term"),
]

L = dict(
    id="G2_Divide_2digit_by_1digit_with_remainders", warm_h=30, check_h=46,
    tools=["equalgroups", "counters", "numberline", "multchart", "pvchart"],
    grade="Grade 2",
    title="Divide a 2-digit number by a 1-digit number - with remainders",
    ican="I can divide and find the remainder.",
    ccss="3.OA.A.2, 4.NBT.B.6",
    wrm="WRM Year 3 · Spring Block 1 · Step 9",
    prereq=[
        dict(q=wq("Count the groups of 4.", groups(20, 4)) + fr("{B} groups"), a="5", slide="Count the groups of 4. How many groups?"),
        calc("18 ÷ 3 =", "6", "Divide", "check"),
        dict(q=wq("Count in 3s. Which multiple of 3 is just below 25?") + fr("{B}"), a="24",
             slide="Count in 3s. Which multiple of 3 is just below 25?"),
    ],
    intro=dict(
        vocab=[("divide", "make equal groups"), ("remainder", "what is left over: it cannot make another group"),
               ("divisor", "the number we divide by: in 9 ÷ 4 it is 4")],
        svg=groups(9, 4),
        rule="9 ÷ 4: 2 groups of 4, 1 left over. 9 ÷ 4 = 2 r 1. The remainder is always less than the divisor.",
        stem="___ ÷ ___ = ___ remainder ___.",
    ),
    ido=[
        dict(prompt="Make groups of 4. Find 9 ÷ 4.", svg=groups(9, 4), work=fr("9 ÷ 4 = {B} r {B}"), a="2 r 1",
             notes="2 full groups of 4 is 8. 1 is left over. 1 cannot make a group of 4, so it is the remainder."),
        dict(prompt="Count on in 3s. Find 25 ÷ 3.", svg=nline(0, 25, 1, 5, jumps=(0, 3, 8)), work=fr("25 ÷ 3 = {B} r {B}"), a="8 r 1",
             notes="8 jumps of 3 land on 24. 1 more to 25. Another jump of 3 is too far, so the remainder is 1."),
        dict(prompt="Share 47 into 4 rows. Some ones are left.", svg=W(share(4, 1, 1, pile=(0, 3), r=26, cw=210)), work=fr("47 ÷ 4 = {B} r {B}"), a="11 r 3",
             notes="4 tens: 1 ten in each row. 7 ones: 1 in each row, 3 left. 3 is less than 4, so the remainder is 3. Each row is 11."),
    ],
    wedo=[
        dict(prompt="Make groups of 5. Find 17 ÷ 5.", svg=groups(17, 5), work=fr("17 ÷ 5 = {B} r {B}"), a="3 r 2"),
        dict(prompt="Draw jumps of 4 from 0. Find 22 ÷ 4.", svg=nline(0, 22, 1, 2), work=fr("22 ÷ 4 = {B} r {B}"), a="5 r 2"),
        dict(prompt="Tiny says: “23 ÷ 5 = 3 r 8.” Circle True or False. Explain.", work=TF + fr("23 ÷ 5 = {B} r {B}"),
             a="False. 8 is more than 5: make 1 more group. 23 ÷ 5 = 4 r 3."),
        dict(prompt="We divide by 4. Which remainder is not possible? Circle it.", work=mc(["1", "3", "5"]),
             a="c) 5 (5 is more than 4: it makes another group)"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the groups of 3. Complete.", svg=groups(14, 3), work=fr("14 ÷ 3 = {B} r {B}"), a="4 r 2"),
        dict(stars=1, prompt="Count the groups of 4. Complete.", svg=groups(19, 4), work=fr("19 ÷ 4 = {B} r {B}"), a="4 r 3"),
        dict(stars=1, prompt="Count the jumps of 3. Complete.", svg=nline(0, 20, 1, 2, jumps=(0, 3, 6)), work=fr("20 ÷ 3 = {B} r {B}"), a="6 r 2"),
        dict(stars=2, prompt="Find 26 ÷ 5.", work=fr("26 ÷ 5 = {B} r {B}"), a="5 r 1"),
        dict(stars=2, prompt="We divide by 4. Circle all the remainders that are possible.", work=mc(["1", "3", "4", "5"]),
             a="a) 1 and b) 3 (a remainder is less than 4)"),
        dict(stars=2, prompt="Sara has 29 dates. She puts 3 dates in each bag. How many bags can she fill? How many dates are left?",
             work=frs("{B} bags", "{B} dates left"), a="9 bags, 2 dates left (29 ÷ 3 = 9 r 2)", multistep=True),
        dict(stars=3, prompt="Eva says: “34 ÷ 4 = 7 r 6.” Circle True or False. Explain.", work=TF + fr("34 ÷ 4 = {B} r {B}"),
             a="False. 6 is more than 4: 1 more group. 34 ÷ 4 = 8 r 2."),
        dict(stars=3, prompt="Find the missing number.", work=big("{B} ÷ 5 = 6 r 2"), a="32 (6 × 5 = 30, 30 + 2 = 32)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 26 ÷ 4.", work=fr("26 ÷ 4 = {B} r {B}"), a="6 r 2"),
        dict(wide=True, prompt="Can 23 ÷ 5 have a remainder of 5? Circle it.", work=f'<p class="frame">{pick("Yes", "No")}</p>' + fr("23 ÷ 5 = {B} r {B}"),
             a="No. 5 makes 1 more group. 23 ÷ 5 = 4 r 3."),
    ],
)
L["student_intro"] = "In this lesson we will divide and find the remainder. The remainder is what is left over."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a part-whole mat for box 2, base 10 for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 1 · Step 9 · Divide a 2-digit number by a 1-digit number - with remainders"
L["guide_url"] = "https://drive.google.com/file/d/1ZhW1clajsO2efmAs8H1eUDcn3Cdb8gve/view"
L["guide"] = guide(
    one="When a number does not divide equally, what is left over and cannot make another group is the remainder: “___ ÷ ___ = ___ remainder ___.”",
    dnm="the remainder is always less than the divisor. If 5 are left when we divide by 4, make 1 more group.",
    model="Equal groups in loops with the remainder outside, then jumps on a number line, then a Tens | Ones chart with the left-over ones beside it.",
    avoid="Short division; writing the remainder as a fraction or a decimal.",
    strands=["multiplication facts (fluency)", "divide 2-digit by 1-digit (last week)", "multiply 2-digit by 1-digit (last month)",
             "compare numbers (last term)"],
    checks=["5 groups of 4 in 20.", "18 ÷ 3 = 6.", "24 is the multiple of 3 just below 25."],
    gate="if students cannot make equal groups and say what is left, stop. Group 22 cubes into 3s with them first.",
    vocab=[("divide", "make equal groups"), ("remainder", "what is left over: it cannot make another group"),
           ("divisor", "the number we divide by: in 9 ÷ 4 it is 4")],
    words=["“Make as many equal groups as you can. What is left over?”", "“That left-over amount is the remainder. We write r.”",
           "“Can the remainder be as big as the number we divide by? Why not?”", "“How do you know you cannot make another group?”"],
    routine="Make groups (or jumps), count the groups, count what is left, check: is it less than the divisor? Write ___ r ___.",
    route=["Group 9 sticks into 4s: 2 groups, 1 left.", "Write it: 9 ÷ 4 = 2 r 1.", "Same total, new divisor: 17 ÷ 3, 17 ÷ 4, 17 ÷ 5.",
           "Number line: jumps of 3 to 24, then 1 more to 25.", "Prove the remainder is less than the divisor.", "Share on a Tens | Ones chart: 47 ÷ 4 = 11 r 3."],
    ido_watch=["<b>Forgets the r:</b> “What is left over? Write r and the number.”", "<b>Remainder too big:</b> “Can you make 1 more group?”"],
    talk="Partner A makes the groups. Partner B says “___ groups of ___ and ___ left over.”",
    wedo_watch=["<b>Agrees with Tiny (r 8):</b> “8 is more than 5. Make 1 more group of 5.”", "<b>Circles 1:</b> “Can 1 make a group of 4? No, so 1 is possible.”"],
    stuck="Give counters and cups. Fill each cup with the divisor. Count the full cups, then the counters outside.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The word problem has a grid to work on.",
    skip="Protect: groups, remainder, check it is less than the divisor. Leave the missing number problem (★★★) until the rest is secure.",
    exits=["26 ÷ 4 = 6 r 2.", "No: 23 ÷ 5 = 4 r 3."],
    show="Show Eva's “34 ÷ 4 = 7 r 6.” “Is this right? How do you know?”",
    stems="“There are ___ groups of ___ and ___ left over.” “___ ÷ ___ = ___ r ___.” “The remainder is less than ___.”",
    support="Counters and cups, a number line, a multiplication chart, place value counters.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divide, remainder and divisor.",
                      point="9 counters in groups of 4: 2 full groups use 8. 1 is left, and 1 cannot make a group of 4. That 1 is the remainder.",
                      ell="Point to the blue counter: “left over”, “remainder”. Students echo. Gesture a circle for 1 group.",
                      student="“9 ÷ 4 = 2 remainder 1.” Choral, partner, alone.",
                      tier2="Give 9 counters and 2 cups. Fill each cup with 4. Hold up the counter that is left.",
                      watch="Students who call the remainder the answer. Response: “How many groups? How many left?”")

attach(L, {
    "prereq": [
        N("In this problem we count equal groups.", "Each loop has 4. There are 5 loops, so 5 groups of 4 in 20.", ["Touch each loop.", "Count: 5 groups."],
          "Frame: “There are ___ groups of 4.”", "Point to each loop as you count.", "Writing 20 (all the counters). Response: “Count the loops.”",
          tools=[EG(5, 4, 0)]),
        N("In this problem we divide.", "18 in groups of 3: 6 groups.", ["Count in 3s to 18.", "6 jumps."], "Frame: “18 ÷ 3 = 6.”",
          "Multiplication chart: the 3 column.", "Writing 15. Response: “Count in 3s again.”", tools=[MC(3)]),
        N("In this problem we find a multiple of 3.", "3, 6, 9 ... 21, 24, 27. 24 is just below 25.", ["Count in 3s.", "Stop before 25.", "24."],
          "Frame: “24 is a multiple of 3.”", "Count in 3s on fingers.", "Writing 25. Response: “Is 25 in the 3 times table?”", tools=[MC(3)]),
    ],
    "ido": [
        N("In this problem we make groups of 4.", "8 makes 2 groups of 4. 1 is left. 1 cannot make a group of 4, so it is the remainder.",
          ["Ring groups of 4.", "Count the groups: 2.", "Count the left over: 1.", "9 ÷ 4 = 2 r 1."], "Frame: “There are 2 groups of 4 and 1 left over.”",
          "Real counters in cups of 4.", "Writing 2 r 0 or 3. Response: “Is there a full group of 4 for the last one?”",
          say="“Make as many groups of 4 as you can. What is left over?”", tools=[EG(2, 4, 1)]),
        N("In this problem we jump on a number line.", "8 jumps of 3 land on 24. 25 is 1 more. 1 more jump of 3 goes past 25, so the remainder is 1.",
          ["Jump 3 at a time from 0.", "Count the jumps: 8.", "From 24 to 25 is 1.", "8 r 1."], "Frame: “25 ÷ 3 = 8 remainder 1.”",
          "Point to each jump and count aloud.", "Writing 8 r 2 (counted marks). Response: “Count the gap from 24 to 25.”", tools=[NL(25, 3, 8)]),
        N("In this problem we share on a chart.", "4 tens: 1 ten in each row. 7 ones: 1 in each row, 3 left. 3 is less than 4, so it is the remainder.",
          ["Share the tens: 1 each.", "Share the ones: 1 each.", "3 ones are left.", "47 ÷ 4 = 11 r 3."], "Frame: “Each row is 11. 3 are left over.”",
          "Place value counters on a mat.", "Writing r 7 (all the ones). Response: “Share the ones first. Then count what is left.”", tools=[PVC(47)]),
    ],
    "wedo": [
        N("In this problem we make groups of 5.", "3 groups of 5 is 15. 2 are left. 2 is less than 5.", ["Count the loops: 3.", "Count the left over: 2.", "3 r 2."],
          "Frame: “There are 3 groups of 5 and 2 left over.”", "Cups of 5 counters.", "Writing 2 r 3. Response: “Groups first, then left over.”",
          tools=[EG(3, 5, 2)]),
        N("In this problem we draw jumps of 4.", "Jumps of 4: 4, 8, 12, 16, 20. 5 jumps. 20 to 22 is 2 left.", ["Draw jumps of 4 from 0.", "5 jumps to 20.", "2 more to 22.", "5 r 2."],
          "Frame: “22 ÷ 4 = 5 remainder 2.”", "Count in 4s on fingers.", "Jumping past 22. Response: “Stop before you pass 22.”", tools=[NL(22, 4, 5)]),
        N("In this problem we test Tiny's answer.", "8 is more than 5, so 5 of them make another group. 4 groups of 5 is 20. 3 left. 4 r 3.",
          ["Is 8 less than 5? No.", "Make 1 more group: 4 groups.", "23 − 20 = 3.", "Circle False."], "Frame: “Tiny is wrong because 8 is more than 5.”",
          "Build 23 with counters in 5s.", "Circling True. Response: “Can you make a group of 5 from 8?”", tools=[EG(4, 5, 3)]),
        N("In this problem we find the remainder that is not possible.", "When we divide by 4, a remainder of 5 makes another group of 4. Remainders are 0, 1, 2 or 3.",
          ["Test each: can it make a group of 4?", "5 can.", "Circle c)."], "Frame: “5 is not possible because ___.”",
          "Give 5 counters: can you make a group of 4?", "Circling 3. Response: “Can 3 make a group of 4?”"),
    ],
    "youdo": [
        N("In this problem we count groups of 3.", "4 groups of 3 is 12. 2 left.", ["Count the loops: 4.", "Count the left over: 2.", "4 r 2."],
          "Frame: “There are ___ groups of 3 and ___ left over.”", "Touch each loop.", "Writing 14. Response: “Count the loops.”",
          tell="“Count the loops, then the blue ones.”", tools=[EG(4, 3, 2)]),
        N("In this problem we count groups of 4.", "4 groups of 4 is 16. 3 left. 3 is less than 4.", ["Count the loops.", "Count the left over.", "4 r 3."],
          "Frame: “19 ÷ 4 = ___ r ___.”", "Touch each loop.", "Writing 3 r 4. Response: “Groups first.”", tell="“Groups first, then left over.”",
          tools=[EG(4, 4, 3)]),
        N("In this problem we count jumps of 3.", "6 jumps of 3 land on 18. 18 to 20 is 2. 6 r 2.", ["Count the jumps: 6.", "18 to 20 is 2.", "6 r 2."],
          "Frame: “20 ÷ 3 = ___ remainder ___.”", "Point to each jump.", "Writing 6 r 0. Response: “Is 18 the end of the line?”",
          tell="“Count the gap at the end.”", tools=[NL(20, 3, 6)]),
        N("In this problem we divide with a remainder.", "5 groups of 5 is 25. 1 left. 5 r 1.", ["Count in 5s: 25.", "26 − 25 = 1.", "5 r 1."],
          "Frame: “26 ÷ 5 = ___ r ___.”", "Draw 5 loops of 5 counters.", "Writing 5. Response: “Is there any left over?”",
          tell="“Count in 5s. Then find what is left.”", tools=[EG(5, 5, 1)]),
        N("In this problem we circle all the possible remainders.", "Dividing by 4, a remainder is less than 4: 1 and 3 are possible. 4 and 5 make another group.",
          ["Test each number.", "Is it less than 4?", "Circle 1 and 3."], "Frame: “___ is possible because it is less than 4.”",
          "Give counters: can it make a group of 4?", "Circling 5. Response: “Can 5 make a group of 4?”", tell="“The remainder is less than 4.”"),
        N("In this problem we put dates in bags.", "Bags of 3 from 29: 9 bags use 27. 2 dates are left.", ["Count in 3s to 27: 9 bags.", "29 − 27 = 2.", "9 bags, 2 left."],
          "Point to “each bag”. Frame: “___ bags and ___ dates left.”", "Draw bags of 3 on the grid.", "Writing 10 bags. Response: “Is the 10th bag full?”",
          tell="“Only count full bags.”", tools=[EG(9, 3, 2)]),
        N("In this problem we check Eva's answer.", "6 is more than 4: make 1 more group. 8 groups of 4 is 32. 2 left. 8 r 2.",
          ["Is 6 less than 4? No.", "1 more group: 8.", "34 − 32 = 2.", "Circle False."], "Frame: “Eva is wrong because ___.”",
          "Build 34 in 4s with counters.", "Circling True. Response: “Can 6 make a group of 4?”", tell="“Check: is the remainder less than 4?”",
          tools=[EG(8, 4, 2)], reveals="Knows the remainder is less than the divisor."),
        N("In this problem we find the missing number.", "6 groups of 5 is 30. 2 more left over: 32.", ["6 × 5 = 30.", "30 + 2 = 32."],
          "Frame: “6 groups of 5 is ___. Add ___.”", "Draw 6 loops of 5 and 2 more.", "Writing 30. Response: “Add the remainder.”",
          tell="“Groups first, then add the left over.”", reveals="Links division and multiplication."),
    ],
    "exit": [
        N("In this problem we divide with a remainder.", "6 groups of 4 is 24. 2 left. 6 r 2.", ["Count in 4s to 24.", "26 − 24 = 2."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 6. Note it.", reveals="Divides and records the remainder."),
        N("In this problem we check a remainder.", "A remainder of 5 makes another group of 5, so No. 23 ÷ 5 = 4 r 3.", ["Circle No.", "4 groups of 5, 3 left."],
          "Read the question aloud.", "Read aloud.", "Circling Yes. Note it.", reveals="Knows the remainder is less than the divisor."),
    ],
})
