"""Grade 2 · Spot the pattern.
Sources: WRM Y3 Autumn Block 2 Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Add or subtract 1s, 10s or 100s (no exchange): only the matching digit
changes (ones, tens or hundreds). Function machines: find the output, and use the inverse to find the input.
Pictures are our own: place value counters in a Hundreds / Tens / Ones chart, function machines (IN, a rule box,
OUT), column (vertical) + and − in H T O squares. Test formats: column + and −, multiple choice, circle all that
apply, True / False with Explain, multi-step chains with a working grid. Year build yb74."""
from defs._yb74 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, svg, svgw, T, INK,
                        RED, BLU, coins_svg, _box)
from defs._yb15 import pvs, roomy
from defs._yb26 import colsum

PVC = lambda n: {"k": "pvchart", "digits": n, "show": "hidden"}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b, "mode": "steps"}
RULE = lambda r, ins: {"k": "ruletable", "rule": r, "inputs": ins}


def machine(inp, rules, out, fs=48, mid=False):
    """a function machine: IN (a number or an empty box) → one blue box per rule ("+ 50") → OUT (a number or a box).
    mid=True: an empty box after each rule but the last (students write the number after each step)."""
    bw, bh, aw = 112, 92, 46
    b, x, y = "", 4, 38
    write = inp is None or out is None or mid

    def end(v, x, lab=None):
        s = T(x + bw / 2, 28, lab, 26, fill="#555") if lab else ""
        if v is None:
            return s + _box(x + 4, y + 4, bw - 8, bh - 8)
        return s + f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="8" fill="#fffffe" stroke="{INK}" stroke-width="2.4"/>' + T(x + bw / 2, y + bh / 2 + fs * 0.36, v, fs)

    def arrow(x):
        cy = y + bh / 2
        return (f'<line x1="{x + 4}" y1="{cy}" x2="{x + aw - 14}" y2="{cy}" stroke="{RED}" stroke-width="5"/>'
                f'<polygon points="{x + aw - 3},{cy} {x + aw - 18},{cy - 11} {x + aw - 18},{cy + 11}" fill="{RED}"/>')
    fmt = lambda v: None if v is None else (f"{v:,}" if isinstance(v, int) else v)
    b += end(fmt(inp), x, "IN")
    x += bw
    for i, r in enumerate(rules):
        b += arrow(x)
        x += aw
        rw = max(bw, len(r) * fs * 0.58 + 16)
        b += f'<rect x="{x}" y="{y}" width="{rw}" height="{bh}" rx="10" fill="#cfe6fa" stroke="{INK}" stroke-width="2.6"/>' + T(x + rw / 2, y + bh / 2 + fs * 0.36, r, fs)
        x += rw
        if mid and i < len(rules) - 1:
            b += arrow(x)
            x += aw
            b += end(None, x)
            x += bw
    b += arrow(x)
    x += aw
    b += end(fmt(out), x, "OUT")
    return svgw(x + bw + 4, y + bh + 6, b, write=write)


WARM4 = [
    calc("40 + 30 =", "70", "Add 10s", "fluency"),
    calc("52 + 4 =", "56", "Add and subtract 1s", "last week"),
    Wm(wq("Complete the part-whole model.", svg.part_whole(90, [30, None], r=46)), "60", "The whole is 90. One part is 30. Find the other part.",
       "Number bonds", "last month"),
    Wm(wq("Count the money.", coins_svg([25, 25, 10], grade="Grade 2"), "{B} dirhams"), "60 dirhams",
       "Count the money: 25 dh, 25 dh, 10 dh. ___ dirhams", "Money", "last term"),
]

L = dict(
    id="G2_Spot_the_pattern", warm_h=30, check_h=46,
    tools=["pvchart", "ruletable", "column", "numberline", "pv100"],
    grade="Grade 2",
    title="Spot the pattern",
    ican="I can spot the pattern when I add or subtract 1s, 10s or 100s.",
    ccss="2.NBT.B.5, 2.NBT.B.8",
    wrm="WRM Year 3 · Autumn Block 2 · Step 5",
    prereq=[
        calc("20 + 40 =", "60", "Add 10s", "check"),
        calc("800 − 300 =", "500", "Subtract 100s", "check"),
        dict(q=wq("What is 20 more than 50?") + big("{B}"), a="70", slide="What is 20 more than 50?"),
    ],
    intro=dict(
        vocab=[("pattern", "something that happens the same way each time"), ("digit", "one of the numbers 0 to 9 in a number: 444 has 3 digits"),
               ("rule", "what the machine does to the number: + 50")],
        svg=pvs(4, 4, 4, add=(0, 2, 0), r=18),
        rule="Add or subtract 1s: the ones digit changes. 10s: the tens digit changes. 100s: the hundreds digit changes.",
        stem="When I add ___, only the ___ digit changes.",
    ),
    ido=[
        dict(wide=True, prompt="Work out each sum. Which digit changes?", svg=roomy(pvs(4, 4, 4, r=18)),
             work=frs("444 + 2 = {B}", "444 + 20 = {B}", "444 + 200 = {B}"), a="446 (ones digit changes) · 464 (tens digit) · 644 (hundreds digit)",
             notes="+ 2: the ones digit changes. + 20: the tens digit changes. + 200: the hundreds digit changes."),
        dict(wide=True, prompt="Work out each difference. Which digit changes?", svg=roomy(pvs(6, 6, 6, r=18)),
             work=frs("666 − 2 = {B}", "666 − 20 = {B}", "666 − 200 = {B}"), a="664 (ones digit changes) · 646 (tens digit) · 466 (hundreds digit)",
             notes="Take 2 ones, 2 tens, then 2 hundreds. Each time only one digit changes."),
        dict(prompt="231 goes into the machine. What comes out?", svg=machine(231, ["+ 50"], None), a="281",
             notes="+ 50 is + 5 tens. The tens digit changes: 3 tens + 5 tens = 8 tens. 281."),
    ],
    wedo=[
        dict(prompt="315 + 20 = 335. Which digit changed? Circle it.", work=choices(["hundreds", "tens", "ones"]), a="tens"),
        dict(prompt="317 goes into the machine. What comes out?", svg=machine(317, ["+ 50"], None), a="367"),
        dict(prompt="895 comes out of the machine. What number went in?", svg=machine(None, ["+ 50"], 895), a="845 (895 − 50)"),
        dict(prompt="Subtract. Use the column method.", svg=colsum(748, 20, "−", heads="HTO"), a="728"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete. What do you notice?", svg=roomy(pvs(2, 2, 2, r=18)),
             work=frs("222 + 6 = {B}", "222 + 60 = {B}", "222 + 600 = {B}"), a="228 · 282 · 822. Only one digit changes each time: ones, tens, hundreds."),
        dict(stars=1, wide=True, prompt="Complete. What do you notice?",
             work=frs("777 − 4 = {B}", "777 − 40 = {B}", "777 − 400 = {B}"), a="773 · 737 · 377. Only one digit changes each time: ones, tens, hundreds."),
        dict(stars=1, prompt="Add. Use the column method.", svg=colsum(405, 30, "+", heads="HTO"), a="435"),
        dict(stars=2, wide=True, prompt="Complete.", work=frs("500 more than 238 is {B}", "727 is {B} less than 729", "429 is 20 more than {B}"),
             a="738 · 2 · 409"),
        dict(stars=2, wide=True, prompt="Circle all the sums where only the tens digit changes.",
             work=mc(["352 + 30", "352 + 3", "352 + 300", "614 + 50"]), a="a) 382 and d) 664"),
        dict(stars=2, prompt="Dawood says 548 + 30 = 848. Circle True or False. Explain.",
             work=TF + fr("548 + 30 = {B}"), a="False · 578 (30 is 3 tens, so the tens digit changes)"),
        dict(stars=3, prompt="Start at 482. Add 300. Subtract 20. Add 7. Where do you end?",
             work=frs("1. 482 + 300 = {B}", "2. {B} − 20 = {B}", "3. {B} + 7 = {B}"), a="782 · 762 · 769", multistep=True),
        dict(stars=3, wide=True, prompt="476 goes into the machine. Write the number after each step. What comes out?",
             svg=machine(476, ["+ 200", "+ 20", "+ 2"], None, mid=True), a="676 · 696 · 698"),
    ],
    exit=[
        dict(wide=True, prompt="452 + 30 = 482. Which digit changed? Circle it.", work=choices(["hundreds", "tens", "ones"]), a="tens"),
        dict(wide=True, prompt="495 comes out of the machine. What number went in?", svg=machine(None, ["+ 50"], 495), a="445 (495 − 50)"),
    ],
)
L["student_intro"] = "In this lesson we will spot the pattern. We add or subtract 1s, 10s or 100s and see which digit changes."
finish_warm(L, WARM4, "Give 10 counters (rods) for box 1, cubes for box 2, cubes for the part-whole model in box 3 and real or picture coins for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 5 · Spot the pattern"
L["guide_url"] = "https://drive.google.com/file/d/1fcWfRrrmi6uRQu15pYnSMXOdo_xGmIcd/view"
L["guide"] = guide(
    one="Adding or subtracting 1s, 10s or 100s (no exchange) changes only the matching digit: “When I add 20, only the tens digit changes.”",
    dnm="match the amount to the column: 1s to ones, 10s to tens, 100s to hundreds. The other digits do not change because nothing reaches 10.",
    model="A Hundreds / Tens / Ones chart with place value counters; a function machine (IN, rule, OUT).",
    avoid="Exchange or crossing a 10 or 100: every example here is no exchange.",
    strands=["add 10s (fluency)", "add and subtract 1s (last week)", "number bonds (last month)", "money (last term)"],
    checks=["20 + 40 = 60.", "800 − 300 = 500.", "20 more than 50 is 70."],
    gate="if students cannot add and subtract 1s, 10s and 100s (steps 2 to 4), stay there first. This step is noticing the pattern.",
    vocab=[("pattern", "something that happens the same way each time"), ("digit", "one of the numbers 0 to 9 in a number"),
           ("rule", "what the machine does to the number: + 50")],
    words=["“Which column does this amount go in?”", "“Which digit changes? Which digits stay the same?”",
           "“Why do the other digits not change?”", "“The machine adds 50. How do we go back?”"],
    routine="Say the amount as 1s, 10s or 100s, point to the column, change only that digit, check the others.",
    route=["Build 444 on the chart.", "+ 2: put 2 ones in. Only the ones digit changes: 446.", "+ 20: 2 tens. Only the tens digit changes: 464.",
           "+ 200: 2 hundreds. Only the hundreds digit changes: 644.", "Say the pattern with the stem.", "Function machine: IN, + 50, OUT."],
    ido_watch=["<b>Changes every digit:</b> “How many ones did we add? None. So the ones stay.”",
               "<b>Wrong column (444 + 20 = 446):</b> “Is 20 ones or tens? Put 2 tens in.”"],
    talk="Partner A says the amount (“30 is 3 tens”). Partner B points to the column and says the answer. Swap.",
    wedo_watch=["<b>Adds 50 to find the input:</b> “The machine already added 50. Go back: subtract 50.”",
                "<b>Column: subtracts 2 from the ones:</b> “20 is 2 tens. Line the 2 up under the tens.”"],
    stuck="Use “I know 4 + 2, so I know 40 + 20 and 400 + 200.” Start with smaller numbers (234).",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The ★★★ problems have a grid to work on.",
    skip="Protect: which digit changes and why. Leave the 3-rule machine (★★★) until the 1-rule machine is secure.",
    exits=["452 + 30: the tens digit changed.", "+ 50 machine, out 495: in 445."],
    show="Show 452 + 30. “Which digit changes? Which stay the same? How do you know?” (tens; 482)",
    stems="“When I add ___, only the ___ digit changes.” “The ___ and ___ digits stay the same.” “To go back I ___.”",
    support="Place value chart, place value counters, the rule table tool, the column method tool.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pattern, digit and rule.",
                      point="444 + 20: 20 is 2 tens, so the counters go in the tens column. Only the tens digit changes because we added no ones and no hundreds.",
                      ell="Point to each column and say the amount that goes there: “ones: 1s, tens: 10s, hundreds: 100s”. Students echo.",
                      student="“When I add 20, only the tens digit changes.” Choral, partner, alone.",
                      tier2="Build 444. Add 2 ten counters in the blue ring. Read 464. Ask “Which digit is new?”",
                      watch="Students who put 20 in the ones. Response: “Is 20 ones or tens?”")

attach(L, {
    "prereq": [
        N("In this problem we add tens.", "2 tens + 4 tens = 6 tens. 6 tens is 60.", ["2 + 4 = 6.", "6 tens is 60."],
          "Frame: “2 tens plus 4 tens is 6 tens.”", "Ten rods or 10 counters.", "Writing 6. Response: “6 what? 6 tens is 60.”", tools=[PVC(60)]),
        N("In this problem we subtract hundreds.", "8 hundreds − 3 hundreds = 5 hundreds: 500.", ["8 − 3 = 5.", "5 hundreds is 500."],
          "Frame: “8 hundreds minus 3 hundreds is 5 hundreds.”", "Hundred counters.", "Writing 5. Response: “5 hundreds is 500.”", tools=[PVC(800)]),
        N("In this problem we find 20 more.", "20 more is 2 more tens. 50 is 5 tens. 5 + 2 = 7 tens: 70.", ["50 is 5 tens.", "Add 2 tens.", "70."],
          "Point to “more”. Frame: “20 more than 50 is ___.”", "Count on in 10s: 50, 60, 70.", "Writing 52. Response: “20 is 2 tens, not 2 ones.”"),
    ],
    "ido": [
        N("In this problem we add 2, then 20, then 200.", "The 2 goes in the ones, the 20 in the tens, the 200 in the hundreds. Each time only that digit changes: 446, 464, 644.",
          ["+ 2: ones change.", "+ 20: tens change.", "+ 200: hundreds change."], "Frame: “When I add 20, only the tens digit changes.”",
          "Add counters to the chart, one column at a time.", "Writing 446 for every line. Response: “Is 20 ones or tens?”",
          say="“What is the same? What is different?”", tools=[PVC(444)]),
        N("In this problem we subtract 2, then 20, then 200.", "6 − 2 = 4 in a different column each time: 664, 646, 466.",
          ["− 2: ones.", "− 20: tens.", "− 200: hundreds."], "Frame: “When I subtract 200, only the hundreds digit changes.”",
          "Take counters off the chart.", "Changing 2 digits. Response: “We only took from one column.”", tools=[PVC(666)]),
        N("In this problem we use a function machine.", "The rule is + 50: 5 tens. 231 has 3 tens. 3 + 5 = 8 tens: 281.",
          ["Read the rule: + 50.", "50 is 5 tens.", "3 tens + 5 tens = 8 tens.", "Out: 281."], "Frame: “___ goes in. The rule is ___. ___ comes out.”",
          "Build 231 and add 5 ten counters.", "Writing 236. Response: “50 is 5 tens.”", tools=[RULE("+ 50", [231, 317, 209])]),
    ],
    "wedo": [
        N("In this problem we name the digit that changed.", "315 to 335: the 1 became 3. That is the tens digit. 20 is 2 tens.",
          ["Compare the 2 numbers.", "Find the digit that is new.", "Circle tens."], "Frame: “The ___ digit changed.”",
          "Write the numbers one under the other.", "Circling ones. Response: “Which digit is different?”", tools=[PVC(315), PVC(335)]),
        N("In this problem we use the machine.", "+ 50 is + 5 tens: 1 ten + 5 tens = 6 tens. 367.", ["50 is 5 tens.", "1 + 5 = 6.", "367."],
          "Frame: “317 goes in. 367 comes out.”", "Place value chart.", "Writing 322. Response: “5 tens, not 5 ones.”", tools=[RULE("+ 50", [317])]),
        N("In this problem we find the input.", "The machine added 50. To go back we subtract 50: 895 − 50 = 845. Check: 845 + 50 = 895.",
          ["The machine adds 50.", "Go back: subtract 50.", "845.", "Check: 845 + 50."], "Frame: “To go back I subtract ___.”",
          "Walk backward along the arrows with a finger.", "Writing 945. Response: “Did the number get bigger or smaller in the machine?”",
          tools=[RULE("+ 50", [845])]),
        N("In this problem we subtract in columns.", "20 is 2 tens and 0 ones: line the 2 under the tens. 4 tens − 2 tens = 2 tens: 728.",
          ["Ones: 8 − 0 = 8.", "Tens: 4 − 2 = 2.", "Hundreds: 7."], "Frame: “4 tens minus 2 tens is 2 tens.”", "Color the tens column.",
          "Writing 746. Response: “20 is 2 tens. Where does the 2 go?”", tools=[COL("-", 748, 20)]),
    ],
    "youdo": [
        N("In this problem we add 6, 60 and 600.", "Same fact 2 + 6 = 8 in a different column: 228, 282, 822.", ["+ 6: ones.", "+ 60: tens.", "+ 600: hundreds."],
          "Frame: “When I add 60, only the tens digit changes.”", "Place value chart.", "Writing 228 three times. Response: “Which column is 60?”",
          tell="“Look at the zeros: they tell you the column.”", tools=[PVC(222)]),
        N("In this problem we subtract 4, 40 and 400.", "7 − 4 = 3 in a different column: 773, 737, 377.", ["− 4: ones.", "− 40: tens.", "− 400: hundreds."],
          "Frame: “When I subtract 400, only the hundreds digit changes.”", "Build 777 on a place value chart.", "Changing the ones each time. Response: “400 is hundreds.”",
          tell="“Find the column first.”", tools=[PVC(777)]),
        N("In this problem we add in columns.", "30 is 3 tens: 0 tens + 3 tens = 3 tens. 435.", ["Ones: 5 + 0 = 5.", "Tens: 0 + 3 = 3.", "Hundreds: 4."],
          "Frame: “0 tens plus 3 tens is 3 tens.”", "Color the tens column.", "Writing 408. Response: “30 is 3 tens.”",
          tell="“Line up ones under ones.”", tools=[COL("+", 405, 30)]),
        N("In this problem we use more than and less than.", "500 more: hundreds 2 + 5 = 7, 738. 729 to 727: 2 less. 20 more than 409 is 429.",
          ["Find the column.", "Change only that digit.", "Check the others are the same."], "Point to “more than” and “less than”.",
          "Place value chart.", "For “429 is 20 more than”, writing 449. Response: “Go back: subtract 20.”", tell="“Read the whole sentence before you write.”", tools=[PVC(238), PVC(729), PVC(429)]),
        N("In this problem we circle all the right sums.", "352 + 30 = 382 and 614 + 50 = 664: only the tens change. + 3 changes the ones, + 300 the hundreds.",
          ["Look at each amount.", "Is it tens?", "Circle every tens one."], "Frame: “___ is tens, so the tens digit changes.”",
          "Write the amount in a place value chart.", "Circling only 1. Response: “Check every one.”", tell="“There can be more than 1 answer.”", tools=[PVC(352), PVC(614)]),
        N("In this problem we check Dawood.", "30 is 3 tens, so the tens digit changes: 4 + 3 = 7 tens. 578. Dawood added 3 hundreds.",
          ["30 is 3 tens.", "548 + 30 = 578.", "Circle False."], "Frame: “Dawood is wrong because 30 is ___ tens.”", "Build 548 and add 3 ten counters.",
          "Circling True. Response: “Is 30 tens or hundreds?”", tell="“Which column is 30?”", tools=[PVC(548)]),
        N("In this problem we do 3 steps.", "+ 300: 782. − 20: 762. + 7: 769. Each step changes one digit.",
          ["482 + 300 = 782.", "782 − 20 = 762.", "762 + 7 = 769."], "Frame: “First ___, then ___, then ___.”",
          "Do one step at a time on the grid.", "Using 482 for every step. Response: “Start the next step from your answer.”",
          tell="“Use each answer for the next step.”", reveals="Carries a result into the next step."),
        N("In this problem we use 3 rules.", "476 + 200 = 676. 676 + 20 = 696. 696 + 2 = 698.", ["+ 200: 676.", "+ 20: 696.", "+ 2: 698."],
          "Frame: “___ goes in. ___ comes out.”", "Write the number after each box.", "Adding 200 + 20 + 2 to the ones. Response: “Each rule has its column.”",
          tell="“Write a number after each box.”", tools=[RULE("+ 200 + 20 + 2", [476])], reveals="Uses each rule in order."),
    ],
    "exit": [
        N("In this problem we name the digit that changed.", "30 is 3 tens. 452 to 482: the tens digit changed.", ["Compare the numbers.", "Circle tens."],
          "Read the question aloud.", "Read aloud; no prompting.", "Circling ones. Note it.", reveals="Matches the amount to the column.", tools=[PVC(452), PVC(482)]),
        N("In this problem we find the input.", "The machine adds 50. Go back: 495 − 50 = 445.", ["Subtract 50.", "445."], "Read the question aloud.",
          "Read aloud.", "Writing 545. Note it.", reveals="Uses the inverse.", tools=[RULE("+ 50", [445])]),
    ],
})

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _three(n, d, op):
    """n +/- d, 10d, 100d on a place value chart."""
    v = [eval(f"{n} {op} {d * k}") for k in (1, 10, 100)]
    act = "Add" if op == "+" else "Take away"
    return _S([f"Build {n} on a place value chart with counters.", f"{act} {d} ones: read {v[0]}. Put it back.", f"{act} {d} tens: read {v[1]}. Put it back.", f"{act} {d} hundreds: read {v[2]}."],
              [f"Write {n} three times in an H, T, O chart.", f"Change the ones, then the tens, then the hundreds digit by {d}."],
              f"“{d * 10} is {d} tens, so only the tens digit changes.”", [PVC(n), PVC(v[1])])


def _mach(i, r, o, back=False):
    if back:
        return _S([f"Build {o} on a place value chart.", f"The machine added {r}: take {r // 10} tens away.", f"Read: {i}."],
                  [f"Draw the machine. Draw an arrow going back from OUT to IN with − {r}.", f"{o} − {r} = {i}."], f"“To go back, I subtract {r}.”", [PVC(o), RULE(f"+ {r}", [i])])
    return _S([f"Build {i} on a place value chart.", f"+ {r} is {r // 10} tens: put {r // 10} ten counters in.", f"Read: {o}."], [f"Draw IN {i} → + {r} → OUT.", f"Change only the tens digit: {o}."],
              f"“{r} is {r // 10} tens.”", [PVC(i), RULE(f"+ {r}", [i])])


def _col(a, b, op):
    r = a + b if op == "+" else a - b
    return _S([f"Build {a} with base 10.", f"{'Add' if op == '+' else 'Take away'} {b // 10} rods.", f"Read: {r}."], [f"Write {a} and {b} in H, T, O columns, ones under ones.", "Work the ones, then tens, then hundreds."],
              f"“{b} is {b // 10} tens: the 2 goes under the tens.”" if b == 20 else f"“{b} is {b // 10} tens.”", [COL("-" if op == "-" else "+", a, b), PVC(a)])


_add_support(L, {
    "prereq": [
        _S(["Lay out 2 ten rods, then 4 more.", "Count in 10s: 60."], ["Number line 0 to 100 in 10s: start at 20, jump 40."], "“2 tens and 4 tens are 6 tens.”", [PVC(60)]),
        _S(["Lay out 8 hundreds flats.", "Take away 3: 5 flats, 500."], ["Number line 0 to 1,000 in 100s: start at 800, jump back 300."], "“8 hundreds take away 3 hundreds is 5 hundreds.”", [PVC(800)]),
        _S(["Make 50 with 5 rods.", "Add 2 rods: 70."], ["Number line in 10s: 50, 60, 70."], "“20 more is 2 more tens.”",
           [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}]),
    ],
    "ido": [_three(444, 2, "+"), _three(666, 2, "-"), _mach(231, 50, 281)],
    "wedo": [
        _S(["Build 315 on a chart.", "Add 2 ten counters: 335.", "Point to the column that changed: tens."], ["Write 315 above 335. Circle the digit that is different."], "“Which digit is new?”", [PVC(315), PVC(335)]),
        _mach(317, 50, 367), _mach(845, 50, 895, back=True), _col(748, 20, "-"),
    ],
    "youdo": [
        _three(222, 6, "+"), _three(777, 4, "-"), _col(405, 30, "+"),
        _S(["Build 238; add 5 hundreds: 738.", "Build 729 and 727: the ones differ by 2.", "Build 429; take 2 tens away: 409."], ["Write each pair in an H, T, O chart.", "Circle the digit that changes."],
           "“Find the column. Change only that digit.”", [PVC(238), PVC(729), PVC(429)]),
        _S(["Build 352 on a chart.", "Try + 30, + 3, + 300: which puts counters in the tens?", "Build 614 and add 5 tens."], ["Write each amount in H, T, O. Circle the ones with a digit only in the tens."],
           "“30 and 50 are tens.”", [PVC(352), PVC(614)]),
        _S(["Build 548.", "Add 3 ten counters: 578, not 848."], ["Write 548 + 30 in columns: the 3 goes under the tens."], "“30 is 3 tens, not 3 hundreds.”", [PVC(548), COL("+", 548, 30)]),
        _S(["Build 482.", "Add 3 hundreds: 782. Take 2 tens: 762. Add 7 ones: 769."], ["Draw a chain: 482 → 782 → 762 → 769."], "“Start each step from your last answer.”",
           [PVC(482), RULE("+ 300 - 20 + 7", [482])]),
        _S(["Build 476.", "Add 2 hundreds: 676.", "Add 2 tens: 696.", "Add 2 ones: 698."], ["Write the number after each box of the machine."], "“Each rule has its own column.”",
           [PVC(476), RULE("+ 200 + 20 + 2", [476])]),
    ],
    "exit": [
        _S(["Build 452. Add 3 ten counters: 482.", "The tens column changed."], ["Write 452 above 482. Circle the new digit."], "“30 is 3 tens.”", [PVC(452), PVC(482)]),
        _mach(445, 50, 495, back=True),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we add tens.", steps=["4 tens and 3 tens.", "7 tens = 70."], point="Tens add like ones: 4 tens + 3 tens = 7 tens.", ell="Frame: “40 + 30 = ___.”",
         tier2="Use ten rods.", watch="Writing 7. Response: “7 tens is?”", tools=[{"k": "bundles", "tens": 7, "ones": 0}],
         support=_S(["Lay out 4 rods, then 3 more.", "Count in 10s: 70."], ["Number line in 10s: 40, 50, 60, 70."], "“4 tens and 3 tens make 7 tens.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
    _gd0(intro="Box 2: we add 4 ones.", steps=["52 and 4 more ones.", "2 + 4 = 6.", "56."], point="We add only ones, so only the ones digit changes.", ell="Frame: “52 + 4 = ___.”",
         tier2="Count on with fingers.", watch="Writing 92. Response: “4 is ones, not tens.”", tools=[{"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "jumps": [[52, 56, "+4"]]}],
         support=_S(["Make 52 with 5 rods and 2 cubes.", "Add 4 cubes: 5 rods, 6 cubes. 56."], ["Number line 50 to 60: jump 4 from 52."], "“Add the ones.”", [{"k": "bundles", "tens": 5, "ones": 6}])),
    _gd0(intro="Box 3: we find a missing part.", steps=["The whole is 90.", "One part is 30.", "90 − 30 = 60."], point="The 2 parts make the whole, so the missing part is the whole take away the part.", ell="Frame: “30 and ___ make 90.”",
         tier2="Use ten rods.", watch="Writing 120 (adds). Response: “The whole is 90. Is the part bigger?”", tools=[{"k": "partwhole", "whole": 90, "parts": [30, "?"]}],
         support=_S(["Lay out 9 rods: 90.", "Move 3 rods to one side.", "Count the rest: 6 rods, 60."], ["Draw a bar of 90 split into 30 and ?."], "“Whole take away part.”", [{"k": "partwhole", "whole": 90, "parts": [30, "?"]}])),
    _gd0(intro="Box 4: we count dirhams.", steps=["25, 50.", "60."], point="Two 25s make 50, then 10 more is 60.", ell="Frame: “There are ___ dirhams.”",
         tier2="Use play coins.", watch="Writing 3. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
         support=_S(["Lay out play coins 25, 25, 10.", "Count on: 25, 50, 60."], ["Write the count under each coin."], "“Count on from the biggest coin.”", [{"k": "coins", "coins": [25, 25, 10]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The place value chart first, then the rule table, then base-ten blocks.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 40, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 70}],
        [{"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "jumps": [[52, 56, "+4"]]}, {"k": "bundles", "tens": 5, "ones": 6}, {"k": "base10", "a": 52, "b": 4, "op": "+"}],
        [{"k": "partwhole", "whole": 90, "parts": [30, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [30, "?"]}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 60, "show": "hidden"}, {"k": "base10", "a": 20, "b": 40, "op": "+"}, {"k": "numberline", "from": 20, "to": 60, "step": 10, "labels": [20, 60], "jumps": [[20, 60, "+40"]]}],
        [{"k": "pvchart", "digits": 800, "show": "hidden"}, {"k": "base10", "a": 800, "b": 300, "op": "-"}, {"k": "numberline", "from": 500, "to": 800, "step": 10, "labels": [500, 800], "jumps": [[800, 500, "−300"]]}],
        [{"k": "pvchart", "digits": 50}, {"k": "base10", "a": 50, "b": 20, "op": "+"}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 444, "show": "hidden"}, {"k": "base10", "a": 444, "op": "show"}],
        [{"k": "pvchart", "digits": 666, "show": "hidden"}, {"k": "base10", "a": 666, "op": "show"}],
        [{"k": "pvchart", "digits": 231, "show": "hidden"}, {"k": "ruletable", "rule": "+ 50", "inputs": [231, 317, 209]}, {"k": "base10", "a": 231, "op": "show"}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 315, "show": "hidden"}, {"k": "base10", "a": 315, "b": 20, "op": "+"}, {"k": "numberline", "from": 315, "to": 335, "step": 1, "labels": [315, 335], "jumps": [[315, 335, "+20"]]}],
        [{"k": "pvchart", "digits": 317, "show": "hidden"}, {"k": "ruletable", "rule": "+ 50", "inputs": [317]}, {"k": "base10", "a": 317, "op": "show"}],
        [{"k": "pvchart", "digits": 895, "show": "hidden"}, {"k": "ruletable", "rule": "+ 50", "inputs": [845]}, {"k": "base10", "a": 895, "op": "show"}],
        [{"k": "column", "op": "-", "a": 748, "b": 20, "mode": "steps"}, {"k": "pvchart", "digits": 748, "show": "hidden"}, {"k": "base10", "a": 748, "b": 20, "op": "-"}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 222, "show": "hidden"}, {"k": "base10", "a": 222, "op": "show"}],
        [{"k": "pvchart", "digits": 777, "show": "hidden"}, {"k": "base10", "a": 777, "op": "show"}],
        [{"k": "column", "op": "+", "a": 405, "b": 30, "mode": "steps"}, {"k": "pvchart", "digits": 405, "show": "hidden"}, {"k": "base10", "a": 405, "b": 30, "op": "+"}],
        [{"k": "pvchart", "digits": 238, "show": "hidden"}, {"k": "base10", "a": 238, "op": "show"}],
        [{"k": "pvchart", "digits": 352, "show": "hidden"}, {"k": "base10", "a": 352, "op": "show"}],
        [{"k": "pvchart", "digits": 548, "show": "hidden"}, {"k": "base10", "a": 548, "b": 30, "op": "+"}, {"k": "column", "op": "+", "a": 548, "b": 30, "mode": "steps"}],
        [{"k": "pvchart", "digits": 482, "show": "hidden"}, {"k": "ruletable", "rule": "+ 300 - 20 + 7", "inputs": [482]}, {"k": "base10", "a": 482, "op": "show"}],
        [{"k": "pvchart", "digits": 476, "show": "hidden"}, {"k": "ruletable", "rule": "+ 200 + 20 + 2", "inputs": [476]}, {"k": "base10", "a": 476, "op": "show"}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 452, "show": "hidden"}, {"k": "base10", "a": 452, "b": 30, "op": "+"}, {"k": "numberline", "from": 452, "to": 482, "step": 1, "labels": [452, 482], "jumps": [[452, 482, "+30"]]}],
        [{"k": "pvchart", "digits": 495, "show": "hidden"}, {"k": "ruletable", "rule": "+ 50", "inputs": [445]}, {"k": "base10", "a": 495, "op": "show"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 40, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 40}], {"k": "bundles", "tens": 7, "ones": 0}),
        ([{"k": "base10", "a": 52, "b": 4, "op": "+"}, {"k": "bundles", "tens": 5, "ones": 2}], {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "all", "jumps": [[52, 56, "+4"]]}),
        ({"k": "partwhole", "whole": 90, "parts": [30, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [30, "?"]}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}),
    ],
    "prereq": [
        ([{"k": "base10", "a": 20, "b": 40, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 0}], {"k": "numberline", "from": 20, "to": 60, "step": 10, "labels": [20, 60], "jumps": [[20, 60, "+40"]]}),
        ([{"k": "base10", "a": 800, "b": 300, "op": "-"}, {"k": "pvchart", "digits": 800}], {"k": "numberline", "from": 500, "to": 800, "step": 10, "labels": [500, 800], "jumps": [[800, 500, "−300"]]}),
        ([{"k": "base10", "a": 50, "b": 20, "op": "+"}, {"k": "bundles", "tens": 5, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[50, 60, "+10"], [60, 70, "+10"]]}),
    ],
    "ido": [
        ([{"k": "base10", "a": 444, "op": "show"}, {"k": "pvchart", "digits": 444}], {"k": "pvchart", "digits": 444, "show": "hidden"}),
        ([{"k": "base10", "a": 666, "op": "show"}, {"k": "pvchart", "digits": 666}], {"k": "pvchart", "digits": 666, "show": "hidden"}),
        ([{"k": "base10", "a": 231, "op": "show"}, {"k": "pvchart", "digits": 231}], {"k": "pvchart", "digits": 231, "show": "hidden"}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 315, "b": 20, "op": "+"}, {"k": "pvchart", "digits": 315}], {"k": "pvchart", "digits": 315, "show": "hidden"}),
        ([{"k": "base10", "a": 317, "op": "show"}, {"k": "pvchart", "digits": 317}], {"k": "pvchart", "digits": 317, "show": "hidden"}),
        ([{"k": "base10", "a": 895, "op": "show"}, {"k": "pvchart", "digits": 895}], {"k": "pvchart", "digits": 895, "show": "hidden"}),
        ([{"k": "base10", "a": 748, "b": 20, "op": "-"}, {"k": "pvchart", "digits": 748}], {"k": "pvchart", "digits": 748, "show": "hidden"}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 222, "op": "show"}, {"k": "pvchart", "digits": 222}], {"k": "pvchart", "digits": 222, "show": "hidden"}),
        ([{"k": "base10", "a": 777, "op": "show"}, {"k": "pvchart", "digits": 777}], {"k": "pvchart", "digits": 777, "show": "hidden"}),
        ([{"k": "base10", "a": 405, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 405}], {"k": "pvchart", "digits": 405, "show": "hidden"}),
        ([{"k": "base10", "a": 238, "op": "show"}, {"k": "pvchart", "digits": 238}], {"k": "pvchart", "digits": 238, "show": "hidden"}),
        ([{"k": "base10", "a": 352, "op": "show"}, {"k": "pvchart", "digits": 352}], {"k": "pvchart", "digits": 352, "show": "hidden"}),
        ([{"k": "base10", "a": 548, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 548}], {"k": "pvchart", "digits": 548, "show": "hidden"}),
        ([{"k": "base10", "a": 482, "op": "show"}, {"k": "pvchart", "digits": 482}], {"k": "pvchart", "digits": 482, "show": "hidden"}),
        ([{"k": "base10", "a": 476, "op": "show"}, {"k": "pvchart", "digits": 476}], {"k": "pvchart", "digits": 476, "show": "hidden"}),
    ],
    "exit": [
        ([{"k": "base10", "a": 452, "b": 30, "op": "+"}, {"k": "pvchart", "digits": 452}], {"k": "pvchart", "digits": 452, "show": "hidden"}),
        ([{"k": "base10", "a": 495, "op": "show"}, {"k": "pvchart", "digits": 495}], {"k": "pvchart", "digits": 495, "show": "hidden"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 52 + 4 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'numberline', 'from': 50, 'to': 60, 'step': 1, 'labels': 'all', 'jumps': [[52, 56, '+4']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'partwhole', 'whole': 90, 'parts': [30, '?']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['50 dirhams', '60 dirhams', '70 dirhams'], answer='60 dirhams', correct_when='Points to or taps 60 dirhams: 60 dirhams', tool={'k': 'coins', 'coins': [25, 25, 10]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 40 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'pvchart', 'digits': 60, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 800 − 300 with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'pvchart', 'digits': 800, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'pvchart', 'digits': 50}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 444 + 2 with your number cards.', choices=[445, 446, 447], answer=446, correct_when='Shows 446 (number cards, arrow cards or base ten): 446 (ones digit changes) · 464 (tens digit) · 644 (hundreds digit)', tool={'k': 'pvchart', 'digits': 444, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 666 − 2 with your number cards.', choices=[663, 664, 665], answer=664, correct_when='Shows 664 (number cards, arrow cards or base ten): 664 (ones digit changes) · 646 (tens digit) · 466 (hundreds digit)', tool={'k': 'pvchart', 'digits': 666, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[280, 281, 282], answer=281, correct_when='Shows 281 (number cards, arrow cards or base ten): 281', tool={'k': 'pvchart', 'digits': 231, 'show': 'hidden'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='315 + 20 = 335: point to the digit that changed.', choices=['hundreds', 'tens', 'ones'], answer='tens', correct_when='Points to tens', tool={'k': 'pvchart', 'digits': 315, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[366, 367, 368], answer=367, correct_when='Shows 367 (number cards, arrow cards or base ten): 367', tool={'k': 'pvchart', 'digits': 317, 'show': 'hidden'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[844, 845, 846], answer=845, correct_when='Points to or taps 845: 845 (895 − 50)', tool={'k': 'pvchart', 'digits': 895, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[727, 728, 729], answer=728, correct_when='Shows 728 (number cards, arrow cards or base ten): 728', tool={'k': 'pvchart', 'digits': 748, 'show': 'hidden'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 222 + 6 with your number cards.', choices=[227, 228, 229], answer=228, correct_when='Shows 228 (number cards, arrow cards or base ten): 228 · 282 · 822. Only one digit changes each time: ones, tens, hundreds.', tool={'k': 'pvchart', 'digits': 222, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 777 − 4 with your number cards.', choices=[772, 773, 774], answer=773, correct_when='Shows 773 (number cards, arrow cards or base ten): 773 · 737 · 377. Only one digit changes each time: ones, tens, hundreds.', tool={'k': 'pvchart', 'digits': 777, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[434, 435, 436], answer=435, correct_when='Shows 435 (number cards, arrow cards or base ten): 435', tool={'k': 'pvchart', 'digits': 405, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show each answer, one at a time.', steps=[{'prompt': '500 more than 238 is ___.', 'choices': [737, 738, 739], 'answer': 738, 'card': 'number'}, {'prompt': '727 is ___ less than 729.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '429 is 20 more than ___.', 'choices': [408, 409, 410], 'answer': 409, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 738 · 2 · 409', tool={'k': 'pvchart', 'digits': 238, 'show': 'hidden'}),
        dict(mode='tap', card='word', prompt='Point to all the sums where only the tens digit changes.', choices=['352 + 30', '352 + 3', '352 + 300', '614 + 50'], answers=['352 + 30', '614 + 50'], correct_when='Points to a) 382 and d) 664', tool={'k': 'pvchart', 'digits': 352, 'show': 'hidden'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False · 578 (30 is 3 tens, so the tens digit changes)', tool={'k': 'pvchart', 'digits': 548, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Start at 482: show each answer, one at a time.', steps=[{'prompt': '482 + 300 = ___', 'choices': [781, 782, 783], 'answer': 782, 'card': 'number'}, {'prompt': '782 − 20 = ___', 'choices': [761, 762, 763], 'answer': 762, 'card': 'number'}, {'prompt': '762 + 7 = ___', 'choices': [768, 769, 770], 'answer': 769, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 782 · 762 · 769', tool={'k': 'pvchart', 'digits': 482, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='476 goes into the machine: show the number after each step.', steps=[{'prompt': '476 + 200 = ___', 'choices': [675, 676, 677], 'answer': 676, 'card': 'number'}, {'prompt': '676 + 20 = ___', 'choices': [695, 696, 697], 'answer': 696, 'card': 'number'}, {'prompt': '696 + 2 = ___', 'choices': [697, 698, 699], 'answer': 698, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 676 · 696 · 698', tool={'k': 'pvchart', 'digits': 476, 'show': 'hidden'}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='452 + 30 = 482: point to the digit that changed.', choices=['hundreds', 'tens', 'ones'], answer='tens', correct_when='Points to tens', tool={'k': 'pvchart', 'digits': 452, 'show': 'hidden'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[444, 445, 446], answer=445, correct_when='Points to or taps 445: 445 (495 − 50)', tool={'k': 'pvchart', 'digits': 495, 'show': 'hidden'}),
    ],
})
