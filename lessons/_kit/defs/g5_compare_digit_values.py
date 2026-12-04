"""G5 · Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left.
Custom CCSS lesson (5.NBT.A.1), batch 5. No White Rose step. Sources: the CCSS standard (a digit in one place represents
10 times as much as it represents in the place to its right and 1/10 of what it represents in the place to its left)
and its EE M.EE.5.NBT.1 (compare numbers up to 99 using place value models) for the Tier 2 access notes.
Pictures: place value charts (whole numbers and decimals) and a strip of places with × 10 arrows, all our own."""
import svg
from lessons import BOX, choices, _gd
from defs._cc_b2 import WR
from defs._cc_b5 import (pv, pv_two, place_strip, frame, vis, finish, warm_guide, N, guide, learn_guide, calc)

PV = lambda d, cols=None: {"k": "pvchart", "digits": d, **({"cols": cols} if cols else {})}
MC = {"k": "multchart", "col": 10}

L = dict(
    id="G5_Compare_digit_values", warm_h=30, check_h=46,
    tools=["pvchart", "multchart", "numberline", "grid"],
    grade="Grade 5",
    title="Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left",
    ican="I can explain that a digit is worth 10 times as much as it is in the place to its right.",
    ccss="5.NBT.A.1",
    wrm="Custom CCSS lesson · #49",
    student_intro="In this lesson we will compare the value of the same digit in two places.",
    warm4=[
        dict(q='<p class="big">6 × 9 =</p>', a="54", slide="6 × 9 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">84 ÷ 4 =</p>', a="21", slide="84 ÷ 4 = ___", strand="Divide", when="last week", calc=True),
        dict(q=f'Circle the fraction equal to 1/2.{choices(["2/4", "1/3", "3/4"])}', a="2/4",
             slide="Circle the fraction equal to 1/2: 2/4, 1/3, 3/4.", strand="Fractions", when="last term", calc=False),
        dict(q=f'Find the missing angle.<div class="vis">{svg.right_angle_split(35)}</div>{frame(f"{BOX}°")}', a="55° (35° + 55° = 90°)",
             slide="Find the missing angle. 35° + ___° = 90°", strand="Angles", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Write the value of the 4 in 3,456.{frame(BOX)}', a="400", slide="What is the value of the 4 in 3,456?"),
        dict(q='<p class="big">30 × 10 =</p>', a="300", slide="30 × 10 = ___", calc=True),
        dict(q='<p class="big">500 ÷ 10 =</p>', a="50", slide="500 ÷ 10 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("place", "where a digit is in a number"), ("value", "what a digit is worth"), ("10 times", "10 groups of the same amount")],
        svg=place_strip(["100", "10", "1", "0.1", "0.01"]),
        rule="Move 1 place to the left: the value is 10 times as much. Move 1 place to the right: the value is 1/10 as much.",
        stem="The ___ in the ___ place is worth ___. That is 10 times ___.",
    ),
    ido=[
        dict(prompt="Compare the two 3s in 33.", svg=pv(["T", "O"], ["3", "3"]),
             work=frame(f'tens: {BOX}') + frame(f'30 = {BOX} × 3'), a="30 · 10 (30 is 10 times 3)"),
        dict(prompt="Compare the two 4s in 0.44.", svg=pv(["O", "t", "h"], ["0", "4", "4"]),
             work=frame(f'0.4 is {BOX} times 0.04.') + frame(f'0.04 is 1/10 of {BOX}.'), a="10 · 0.4 (0.4 is 10 times 0.04; 0.04 is 1/10 of 0.4)"),
        dict(prompt="Compare the two 5s in 550.", svg=pv(["H", "T", "O"], ["5", "5", "0"]),
             work=frame(f'500 is {BOX} times 50.'), a="10"),
    ],
    wedo=[
        dict(prompt="Compare the 2 in the hundreds place and the 2 in the tens place.", svg=pv(["H", "T", "O"], ["2", "2", "2"]),
             work=frame(f'200 is {BOX} times 20.') + frame(f'200 = {BOX} × 20'), a="10 · 10"),
        dict(prompt="Compare the 6 in the ones place and the 6 in the tenths place.", svg=pv(["O", "t", "h"], ["6", "6", "6"]),
             work=choices(["0.6 is 10 times 6.", "0.6 is 1/10 of 6."]), a="1/10 of 6"),
        dict(prompt="Complete.", work=f'<p class="big">10 × 0.07 = {BOX}</p>', a="0.7", calc=False),
        dict(prompt="Find the value of the 7 in each number. Compare.", svg=pv_two(["Th", "H", "T", "O"], ["7", "3", "4", "2"], ["2", "7", "3", "4"]),
             work=frame(f'A: {BOX}') + frame(f'B: {BOX}') + frame(f'A is {BOX} times B.'), a="7,000 · 700 · 10 (7,000 is 10 times 700)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the value of each 5.", svg=WR(pv(["T", "O"], ["5", "5"], cw=150, rh=96, fs=56, hfs=22)),
             work=frame(f'tens: {BOX}') + frame(f'ones: {BOX}'), a="50 · 5"),
        dict(stars=1, prompt="Complete.", work=f'<p class="big">10 × 40 = {BOX}</p>', a="400"),
        dict(stars=1, prompt="Compare the two 8s in 880.", svg=pv(["H", "T", "O"], ["8", "8", "0"]),
             work=choices(["800 is 10 times 80.", "800 is 1/10 of 80."]), a="10 times 80"),
        dict(stars=2, wide=True, prompt="Write the value of each 3.", svg=WR(pv(["O", "t", "h"], ["0", "3", "3"], cw=150, rh=96, fs=56, hfs=20)),
             work=frame(f'tenths: {BOX}') + frame(f'hundredths: {BOX}') + frame(f'0.3 is {BOX} times 0.03.'), a="0.3 · 0.03 · 10"),
        dict(stars=2, prompt="Complete.", work=f'<p class="big">1/10 of 600 = {BOX}</p>', a="60"),
        dict(stars=2, prompt="Complete.", work=f'<p class="big">1/10 of 0.5 = {BOX}</p>', a="0.05"),
        dict(stars=3, prompt="Which number has a 3 worth 10 times the 3 in 527.31? Circle it.", svg=pv(["H", "T", "O", "t", "h"], ["5", "2", "7", "3", "1"]),
             work=choices(["4,613.82", "82.03"]), a="4,613.82 (its 3 is worth 3; 3 is 10 times 0.3)"),
        dict(stars=3, prompt="Sami says: “The 7 in the tenths place is 10 times the 7 in the ones place.” Circle right or wrong. Complete the sentence.",
             svg=pv(["O", "t"], ["7", "7"]), work=choices(["Sami is right.", "Sami is wrong."]) + frame(f'7 is {BOX} times 0.7.'),
             a="Sami is wrong. 7 is 10 times 0.7 (0.7 is 1/10 of 7)."),
    ],
    exit=[
        dict(prompt="Compare the 4 in the ones place and the 4 in the tenths place.", svg=pv(["O", "t"], ["4", "4"]),
             work=frame(f'4 = {BOX} × 0.4'), a="10 (4 is 10 times 0.4)"),
        dict(prompt="Which number has an 8 worth 1/10 of the 8 in 157.82? Circle it.", work=choices(["3.48", "8.34"]), a="3.48 (its 8 is worth 0.08, 1/10 of 0.8)"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.NBT.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="The same digit is worth 10 times as much one place to the left, and 1/10 as much one place to the right.",
    dnm="say the value, not the digit (“the 3 is worth 30”). Left = 10 times. Right = 1/10. Use the place value chart every time.",
    model="A place value chart with the same digit in two places, and a strip of places with × 10 arrows (0.01, 0.1, 1, 10, 100).",
    avoid="“Add a zero” or “move the decimal point”. Say: “The digits move, the point stays.”",
    strands=["multiply facts", "divide", "fractions (Grade 4)", "angles (Grade 4)"],
    checks=["Value of a digit in a whole number: the 4 in 3,456 is 400.", "30 × 10 = 300.", "500 ÷ 10 = 50."],
    gate="if a student says the digit (4) for its value (400), build the number with place value counters first.",
    vocab=[("place", "where a digit is in a number"), ("value", "what a digit is worth"), ("10 times", "10 groups of the same amount")],
    words=["“What is this digit worth?”", "“Move 1 place to the left. Is it worth more or less?”", "“How many times as much?”"],
    routine="Put the number in the chart. Say each value. Compare: “___ is 10 times ___.” Choral, partner, alone.",
    route=["Whole numbers: 33, then 550.", "Decimals: 0.44.", "Say the rule both ways: 10 times, 1/10 of."],
    ido_watch=["<b>Saying 3 is 10 times 3:</b> “Say the values: 30 and 3.”", "<b>Left and right mixed up:</b> point and say: “Left is bigger.”"],
    talk="A says the value of the left digit, B says the value of the right digit, both say “___ is 10 times ___.”",
    wedo_watch=["<b>0.6 is 10 times 6:</b> “Is 0.6 more or less than 6? Less, so 1/10.”"],
    stuck="Cover all but two columns of the chart. Give place value counters (1, 0.1, 0.01).",
    indep="Check every student's first ★ problem within 2 minutes. Charts and counters on the tables.",
    skip="Protect: the values in the chart and “10 times”. Leave the ★★★ explain problem for later.",
    exits=["4 and 0.4, 4 is 10 times 0.4. Shows: decimal place values.", "3.48 has an 8 worth 1/10 of the 8 in 157.82. Shows: the 1/10 direction in the assessment format."],
    show="“In 2.22, compare the 2 in the tenths place and the 2 in the hundredths place.” (0.2 is 10 times 0.02.)",
    stems="“The ___ in the ___ place is worth ___.” “___ is 10 times ___.” “___ is 1/10 of ___.”",
    support="A place value chart from thousands to hundredths, place value counters, and the × 10 strip.",
)
L["warm_guide"] = warm_guide(["multiply facts", "divide", "fractions", "angles"], "Give a multiplication chart for boxes 1 and 2 and fraction bars for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will compare the value of one digit in two places.",
    point="Each place is worth 10 times the place to its right.",
    ell="Pre-teach place, value, 10 times. Point to each place on the strip as you say it. Frame: “___ is 10 times ___.”",
    student="“Move 1 place to the left: 10 times as much.” Choral, partner, alone.",
    tier2="EE access (M.EE.5.NBT.1, compare with place value models): build 30 and 3 with rods and cubes, then compare.",
    watch="Saying the digit, not the value. Response: “What is it worth? Read the place.”")

finish(L, {
    "prereq": [
        N("We find the value of one digit.", "A digit's value comes from its place.",
          ["Find the 4.", "Read its place: hundreds.", "Write 400."],
          "Frame: “The 4 is in the hundreds place. It is worth ___.”", "Put 3,456 in a place value chart.",
          "Writing 4. Response: “What is the 4 worth? Read the place.”", tools=[PV("3456", ["Th", "H", "T", "O"])],
          stuck="Gate: if students say the digit, build the number with counters first."),
        N("We multiply 30 by 10.", "10 groups of 3 tens is 30 tens, which is 300: each digit is worth 10 times as much.",
          ["Put 30 in the chart.", "Move each digit 1 place left.", "Read 300."],
          "Frame: “30 times 10 is ___.”", "Use a place value chart and slide the digits.",
          "Writing 3,000. Response: “Move 1 place only.”", tools=[PV("30", ["H", "T", "O"]), MC]),
        N("We divide 500 by 10.", "Split 500 into 10 equal groups: each digit is worth 1/10 as much.",
          ["Put 500 in the chart.", "Move each digit 1 place right.", "Read 50."],
          "Frame: “500 divided by 10 is ___.”", "Count in 50s to check: 10 jumps of 50 make 500.",
          "Writing 5. Response: “Move 1 place only.”", tools=[PV("500", ["H", "T", "O"])]),
    ],
    "ido": [
        N("We compare the two 3s in 33.", "The tens place is 10 ones, so the 3 there is worth 10 times the 3 in the ones.",
          ["Point to the 3 in the tens place: 30.", "Point to the 3 in the ones place: 3.", "Say: “30 is 10 times 3.”"],
          "Gesture left = bigger. Frame: “The 3 in the tens place is worth ___.”", "Build 33 with 3 rods and 3 cubes.",
          "Saying both are 3. Response: “Same digit. Different place. Different value.”", tools=[PV("33", ["T", "O"])],
          say="“What is this 3 worth? And this 3?”", student="“30 is 10 times 3.”"),
        N("We compare the two 4s in 0.44.", "1 tenth is 10 hundredths, so 4 tenths is 10 times 4 hundredths.",
          ["Point to the tenths: 0.4.", "Point to the hundredths: 0.04.", "Say: “0.4 is 10 times 0.04.”", "Say: “0.04 is 1/10 of 0.4.”"],
          "Pre-teach tenths and hundredths. Frame: “___ is 1/10 of ___.”", "Use a 10 by 10 grid: 4 columns and 4 squares.",
          "Saying 0.04 is bigger (more digits). Response: “Which place is further left? That one is worth more.”",
          tools=[PV("0.44", ["O", "t", "h"])], say="“Which 4 is worth more?”"),
        N("We compare the two 5s in 550.", "1 hundred is 10 tens, so 5 hundreds is 10 times 5 tens.",
          ["Point to the 5 in the hundreds place: 500.", "Point to the 5 in the tens place: 50.", "Say: “500 is 10 times 50.”"],
          "Frame: “500 is 10 times ___.”", "Count 10 groups of 50 on the multiplication chart column.",
          "Writing 100 times. Response: “1 place apart is 10 times.”", tools=[PV("550", ["H", "T", "O"])]),
    ],
    "wedo": [
        N("We compare the 2 in the hundreds place and the 2 in the tens place.", "1 hundred is 10 tens, so 2 hundreds is 10 times 2 tens.",
          ["Read the values: 200 and 20.", "The hundreds place is 1 place to the left.", "Write 10."],
          "Partners say: “200 is 10 times 20.”", "Cover the ones column so only two places show.",
          "Writing 2. Response: “Compare the values, not the digits.”", tools=[PV("222", ["H", "T", "O"])]),
        N("We compare the 6 in the ones place and the 6 in the tenths place.", "1 whole is 10 tenths, so 1 tenth is 1/10 of 1: 0.6 is 1/10 of 6.",
          ["Read the values: 6 and 0.6.", "0.6 is to the right, so it is worth less.", "Circle 1/10 of 6."],
          "Pre-teach “1/10 of” = one of 10 equal parts. Frame: “0.6 is 1/10 of 6.”", "Forced choice: “Is 0.6 more or less than 6?”",
          "Circling 10 times. Response: “Is 0.6 bigger than 6? No. So it is 1/10.”", tools=[PV("6.66", ["O", "t", "h"])]),
        N("We multiply 0.07 by 10.", "10 hundredths make 1 tenth, so 10 × 7 hundredths = 7 tenths.",
          ["Put 0.07 in the chart.", "Move the 7 one place left.", "Read 0.7."],
          "Frame: “10 times 0.07 is ___.”", "Use place value counters: 10 counters of 0.01 make 0.1.",
          "Writing 0.007. Response: “× 10 makes it bigger. Move left.”", tools=[PV("0.07", ["O", "t", "h"])]),
        N("We compare the 7 in two numbers.", "1 thousand is 10 hundreds, so 7 thousands is 10 times 7 hundreds.",
          ["Find the 7 in A: 7,000.", "Find the 7 in B: 700.", "Write 10."],
          "Frame: “The 7 in A is worth ___. The 7 in B is worth ___.”", "Point to each 7 with two fingers, one row each.",
          "Comparing the whole numbers, not the 7s. Response: “Look only at the 7s.”", tools=[PV("7342", ["Th", "H", "T", "O"]), PV("2734", ["Th", "H", "T", "O"])]),
    ],
    "youdo": [
        N("We write the value of each 5 in 55.", "★ The place gives the value: 5 tens is 50, 5 ones is 5.",
          ["Read the tens place: 50.", "Read the ones place: 5."],
          "Frame: “The 5 in the tens place is worth ___.”", "Build 55 with rods and cubes.",
          "Writing 5 and 5. Response: “What is a ten worth?”", tell="“Look at the place. Write what the digit is worth.”",
          tools=[PV("55", ["T", "O"])]),
        N("We multiply 40 by 10.", "★ 10 groups of 4 tens is 40 tens = 400: each digit is worth 10 times as much.",
          ["Put 40 in the chart.", "Move the digits 1 place left.", "Write 400."],
          "Frame: “10 times 40 is ___.”", "Use the chart and slide the digits.",
          "Writing 4,000. Response: “1 place only.”", tell="“× 10 moves each digit 1 place to the left.”", tools=[PV("40", ["H", "T", "O"])]),
        N("We compare the two 8s in 880.", "★ 1 hundred is 10 tens, so 8 hundreds is 10 times 8 tens.",
          ["Read the values: 800 and 80.", "The left 8 is worth more.", "Circle 10 times 80."],
          "Frame: “800 is 10 times 80.”", "Forced choice: “Is 800 more or less than 80?”",
          "Circling 1/10. Response: “800 is more. More is 10 times.”", tell="“The digit on the left is worth more.”",
          tools=[PV("880", ["H", "T", "O"])]),
        N("We write the value of each 3 in 0.33.", "★★ 1 tenth is 10 hundredths, so 3 tenths is 10 times 3 hundredths.",
          ["Read the tenths: 0.3.", "Read the hundredths: 0.03.", "Write 10."],
          "Frame: “0.3 is 10 times ___.”", "Use a 10 by 10 grid: 3 columns and 3 squares.",
          "Writing 3 and 3. Response: “Tenths: 0.3. Write the decimal point.”", tell="“Write the decimal point. Tenths is 1 place after the point.”",
          tools=[PV("0.33", ["O", "t", "h"])]),
        N("We find 1/10 of 600.", "★★ 600 is 6 hundreds; 1/10 of each hundred is 1 ten, so 6 tens.",
          ["Put 600 in the chart.", "Move the digits 1 place right.", "Write 60."],
          "Frame: “1/10 of 600 is ___.”", "Share 600 into 10 equal parts: 10 groups of 60.",
          "Writing 6. Response: “1 place only.”", tell="“1/10 of means ÷ 10.”", tools=[PV("600", ["H", "T", "O"])]),
        N("We find 1/10 of 0.5.", "★★ 1/10 of 1 tenth is 1 hundredth, so 1/10 of 5 tenths is 5 hundredths.",
          ["Put 0.5 in the chart.", "Move the 5 one place right: hundredths.", "Write 0.05."],
          "Frame: “1/10 of 0.5 is ___.”", "Use counters: 1 counter of 0.1 is 10 counters of 0.01.",
          "Writing 5 or 0.50. Response: “Is it smaller than 0.5? It must be.”", tell="“1/10 of makes it smaller. Move right.”",
          tools=[PV("0.5", ["O", "t", "h"])]),
        N("We find the number with a 3 worth 10 times the 3 in 527.31.", "★★★ The 3 in 527.31 is in the tenths place: 0.3. 10 times 0.3 is 3, and a 3 worth 3 is in the ones place, 1 place to the left.",
          ["Find the 3 in 527.31: tenths, 0.3.", "10 times 0.3 = 3: the ones place.", "Find the 3 in each number.", "Circle 4,613.82."],
          "Frame: “The 3 in ___ is worth ___.”", "Put each number in a place value chart. Point to each 3.",
          "Circling 82.03. Response: “10 times is worth more. Move 1 place left.”", tell="“Find the value of the 3 first. Then find 10 times it.”",
          tools=[PV("527.31", ["H", "T", "O", "t", "h"]), PV("4613.82", ["Th", "H", "T", "O", "t", "h"])]),
        N("We check what Sami says.", "★★★ The tenths place is 1/10 of the ones place, so 0.7 is 1/10 of 7.",
          ["Read the values: 7 and 0.7.", "0.7 is less than 7.", "Circle “Sami is wrong.”", "7 is 10 times 0.7: write 10."],
          "Frame: “Sami is wrong because 0.7 is 1/10 of 7.”", "Forced choice first: “Which is worth more: 7 or 0.7?”",
          "Agreeing with Sami. Response: “Is 0.7 more than 7?”", tell="“Check which digit is on the left.”",
          tools=[PV("7.7", ["O", "t"])]),
    ],
    "exit": [
        N("We compare the 4 in the ones place and the tenths place.", "1 one is 10 tenths, so 4 ones is 10 times 4 tenths.",
          ["Say the values: 4 and 0.4.", "4 is 10 times 0.4: write 10."],
          "Remind once: read the place first.", "Let students point to the chart columns.",
          "Writing 0.4 as 4. Note who drops the decimal point.", reveals="Reads decimal place values and the × 10 relationship."),
        N("We find the number with an 8 worth 1/10 of the 8 in 157.82.", "The 8 in 157.82 is 8 tenths (0.8). 1 hundredth is 1/10 of 1 tenth, so 1/10 of 0.8 is 0.08: 1 place to the right.",
          ["Find the 8 in 157.82: tenths, 0.8.", "1/10 of 0.8 = 0.08: the hundredths place.", "Circle 3.48."],
          "Read the question and the two choices aloud once.", "Allow a place value chart.",
          "Circling 8.34. Note: these students move left for 1/10.", reveals="Uses the 1/10 direction with decimals (assessment format)."),
    ],
})

# ---------- CCSS test gap (G5 NBT test Q1): choose the NUMBER whose digit is 10 times / 1/10 of a digit in a decimal (branch tgaps) ----------
from defs._tgaps import exit_swap
L["youdo"].insert(3, dict(stars=2, prompt="Which number has a 5 worth 10 times the 5 in 345.29? Circle it.",
    work=choices(["a) 4,645.71", "b) 851.36", "c) 5,102.4", "d) 93.58"]), a="b) 851.36 (the 5 is worth 50; 50 is 10 times 5)",
    guide=_gd(intro="In this problem we find what the 5 in 345.29 is worth. Then we find a 5 worth 10 times as much.",
        point="★★ Each place is worth 10 times the place to its right. The 5 in 345.29 is in the ones: 5. "
              "10 times 5 is 50, so we need a 5 one place to the LEFT, in the tens.",
        steps=["Find the 5 in 345.29: the ones place. It is worth 5.", "10 times 5 = 50: the tens place.",
               "Look at the 5 in each choice. Say its place.", "851.36: the 5 is in the tens. Circle b)."],
        tools=[PV("345.29", ["H", "T", "O", "t", "h"]), PV("851.36", ["H", "T", "O", "t", "h"])],
        tell="“Find the place of each 5. 10 times is 1 place to the left.”",
        ell="Frame: “The 5 in ___ is worth ___. 50 is 10 times 5.”",
        tier2="Write 345.29 and each choice in a place value chart. Line up the decimal points. Color each 5.",
        watch="Circling a) 4,645.71 (the biggest number). Response: “Compare the 5s, not the numbers. What is that 5 worth?”")))
exit_swap(L, dict(wide=True, prompt="Which number has an 8 worth 1/10 of the 8 in 157.82? Circle it.",
    work=choices(["a) 82.4", "b) 3.08", "c) 618.5", "d) 0.8"]), a="b) 3.08 (0.08 is 1/10 of 0.8)",
    guide=_gd(intro="In this problem we find an 8 worth one tenth of the 8 in 157.82.",
        steps=["The 8 in 157.82 is in the tenths: 0.8.", "1/10 of 0.8 is 0.08: the hundredths.", "3.08 has an 8 in the hundredths. Circle b)."],
        tools=[PV("157.82", ["H", "T", "O", "t", "h"])],
        point="1/10 of a place is the place to its right.",
        reveals="b). Students who circle d) 0.8 picked the same place, not 1/10.",
        ell="Read “one tenth of” aloud.", tier2="Read aloud; give a place value chart with decimals.",
        watch="Circling d) 0.8. Note it for tomorrow.")), tell="“Find the place first. Then 10 times or 1/10.”")
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]

# ---- 27 Nov (QA qw7) ----
# You Do 8 (moved from the exit by exit_swap) asked the same question as the new exit (the 8 in 157.82): new numbers.
L["youdo"][7].update(prompt="Which number has a 6 worth 1/10 of the 6 in 236.45? Circle it.", work=choices(["41.67", "6.14"]),
                     a="41.67 (its 6 is worth 0.6, 1/10 of 6)")
L["youdo"][7]["guide"] = _gd(
    intro="We find the number with a 6 worth 1/10 of the 6 in 236.45.",
    point="★★ The 6 in 236.45 is in the ones place: 6. 1 tenth is 1/10 of 1 one, so 1/10 of 6 is 0.6: 1 place to the right.",
    steps=["1. Find the 6 in 236.45: ones, 6.", "2. 1/10 of 6 = 0.6: the tenths place.", "3. Find the 6 in each number.", "4. Circle 41.67."],
    tell="“Find the place first. Then 10 times or 1/10.”", ell="Frame: “The 6 in ___ is worth ___.”",
    tier2="Put each number in a place value chart. Point to each 6.", watch="Circling 6.14 (the 6 in the same place). Response: “1/10 of is 1 place to the right.”",
    tools=[PV("236.45", ["H", "T", "O", "t", "h"]), PV("41.67", ["T", "O", "t", "h"])])


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _cmp(big, small, cols, num, unit_big, unit_small):
    """support for 'big is 10 times small': place value counters, exchange 1 for 10; a place strip with × 10 arrows."""
    return _sup([f"Build {num} with place value counters on the chart.", f"Take 1 counter from the {unit_big} column. Exchange it for 10 counters of the {unit_small}.",
                 f"So {big} is 10 times {small}."],
                [f"Draw the place strip: {unit_big} | {unit_small}.", f"Draw a × 10 arrow from {small} to {big} and a ÷ 10 arrow back."],
                "“1 place to the left is worth 10 times as much.”", [PV(num, cols)])


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd(support=s_)


TH, HTO, OTH = ["Th", "H", "T", "O"], ["H", "T", "O"], ["O", "t", "h"]
_add_support(L, {
    "prereq": [
        _sup(["Build 3,456 with counters: 3 thousands, 4 hundreds, 5 tens, 6 ones.", "Point to the 4 hundreds counters: 400."], ["Write 3,456 in a chart. Shade the H column.", "4 hundreds = 400."],
             "“The place tells us what the digit is worth.”", [PV("3456", TH)]),
        _sup(["Build 30 with 3 tens counters.", "Make 10 groups of it: 30 tens counters.", "Exchange each 10 tens for 1 hundred: 3 hundreds = 300."], ["Chart: 3 in the T column moves to the H column.", "30 × 10 = 300."],
             "“× 10: each digit moves 1 place to the left.”", [PV("30", HTO), MC]),
        _sup(["Build 500 with 5 hundreds counters.", "Exchange each hundred for 10 tens: 50 tens.", "Share into 10 groups: 5 tens each = 50."], ["Chart: 5 in the H column moves to the T column.", "500 ÷ 10 = 50."],
             "“÷ 10: each digit moves 1 place to the right.”", [PV("500", HTO)]),
    ],
    "ido": [
        _cmp("30", "3", ["T", "O"], "33", "tens", "ones"), _cmp("0.4", "0.04", OTH, "0.44", "tenths", "hundredths"), _cmp("500", "50", HTO, "550", "hundreds", "tens"),
    ],
    "wedo": [
        _cmp("200", "20", HTO, "222", "hundreds", "tens"),
        _sup(["Build 6 with 6 ones counters and 0.6 with 6 tenths counters.", "Exchange 1 one for 10 tenths: 1 tenth is 1/10 of 1.", "So 0.6 is 1/10 of 6."], ["Draw a bar of 6 split into 10 equal parts: each part 0.6.", "Place strip: ones | tenths, ÷ 10 arrow."],
             "“1 place to the right is worth 1/10 as much.”", [PV("6.66", OTH), {"k": "decimalgrid", "grid": 10, "shaded": 6}]),
        _sup(["Make 10 groups of 7 hundredths counters: 70 hundredths.", "Exchange each 10 hundredths for 1 tenth: 7 tenths.", "10 × 0.07 = 0.7."], ["Decimal grid: shade 7 small squares, 10 times: 70 squares = 7 columns.", "7 columns = 0.7."],
             "“The digits move, the point stays.”", [PV("0.07", OTH), {"k": "decimalgrid", "shaded": 70}]),
        _cmp("7,000", "700", TH, "7342", "thousands", "hundreds"),
    ],
    "youdo": [
        _sup(["Build 55 with 5 rods (tens) and 5 cubes (ones).", "The rods are worth 50, the cubes 5."], ["Chart: T | O. Write 50 under the tens and 5 under the ones."],
             "“Same digit, different place, different value.”", [PV("55", ["T", "O"]), {"k": "bundles", "tens": 5, "ones": 5}]),
        _sup(["Build 40 with 4 tens counters.", "Make 10 groups: 40 tens. Exchange: 4 hundreds = 400."], ["Chart: 4 moves from T to H.", "10 × 40 = 400."],
             "“× 10 moves each digit 1 place left.”", [PV("40", HTO)]),
        _cmp("800", "80", HTO, "880", "hundreds", "tens"),
        _sup(["Build 345.29 and 851.36 on charts, points lined up.", "Color each 5. The 5 in 345.29 is ones: 5.", "A 5 worth 50 is in the tens: 851.36."], ["Place strip with × 10 arrow from ones to tens.", "Mark the place of the 5 in each choice."],
             "“10 times is 1 place to the left.”", [PV("345.29", ["H", "T", "O", "t", "h"]), PV("851.36", ["H", "T", "O", "t", "h"])]),
        _cmp("0.3", "0.03", OTH, "0.33", "tenths", "hundredths"),
        _sup(["Build 600 with 6 hundreds counters.", "Exchange each for 10 tens: 60 tens. Share into 10 groups: 6 tens = 60."], ["Bar of 600 split into 10 equal parts: 60 each.", "Chart: 6 moves from H to T."],
             "“1/10 of means ÷ 10: 1 place right.”", [PV("600", HTO), {"k": "barmodel", "mode": "share", "total": 600, "groups": 10, "each": "?", "answer": 60}]),
        _sup(["Build 0.5 with 5 tenths counters.", "Exchange each for 10 hundredths: 50. Share into 10 groups: 5 hundredths = 0.05."], ["Decimal grid: 0.5 is 50 squares. 1/10 of it is 5 squares.", "5 squares = 0.05."],
             "“1/10 of a tenth is a hundredth.”", [PV("0.5", OTH), {"k": "decimalgrid", "shaded": 50}]),
        _sup(["Build 236.45 and 41.67 on charts, points lined up.", "The 6 in 236.45 is ones: 6. 1/10 of it is 0.6, tenths.", "41.67 has a 6 in the tenths."], ["Place strip with ÷ 10 arrow from ones to tenths.", "Mark the 6 in each choice."],
             "“1/10 of is 1 place to the right.”", [PV("236.45", ["H", "T", "O", "t", "h"]), PV("41.67", ["T", "O", "t", "h"])]),
        _sup(["Build 527.31 and 4,613.82 on charts, points lined up.", "The 3 in 527.31 is tenths: 0.3. 10 times is 3, ones.", "4,613.82 has a 3 in the ones."], ["Place strip with × 10 arrow from tenths to ones.", "Mark the 3 in each choice."],
             "“10 times is 1 place to the left.”", [PV("527.31", ["H", "T", "O", "t", "h"]), PV("4613.82", ["Th", "H", "T", "O", "t", "h"])]),
        _sup(["Build 7.7: 7 ones and 7 tenths counters.", "Exchange 1 one for 10 tenths: a one is worth more.", "7 is 10 times 0.7, so Sami is wrong."], ["Place strip: ones | tenths. The × 10 arrow points left, to the ones."],
             "“The digit on the left is worth more.”", [PV("7.7", ["O", "t"])]),
    ],
    "exit": [
        _sup(["Build 157.82 on a chart. The 8 is tenths: 0.8.", "Exchange 1 tenth for 10 hundredths: 1/10 of 0.8 is 0.08.", "3.08 has an 8 in the hundredths."], ["Place strip with ÷ 10 arrow from tenths to hundredths.", "Mark the 8 in each choice."],
             "“1/10 of is 1 place to the right.”", [PV("157.82", ["H", "T", "O", "t", "h"]), PV("3.08", OTH)]),
        _cmp("4", "0.4", ["O", "t"], "4.4", "ones", "tenths"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 6 × 9.", steps=["Find 5 × 9 = 45.", "Add 1 more 9: 54.", "Write 54."],
        point="6 × 9 is 6 groups of 9: 5 groups is 45, 1 more is 54.", ell="Frame: “6 times 9 is 54.”",
        tier2="Multiplication chart: read down the 6s column to 9.", watch="Writing 56 or 63. Response: “5 nines and 1 more nine.”",
        tools=[{"k": "multchart", "col": 6, "row": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}],
        support=_sup(["Make 6 rows of 9 counters.", "5 rows: 45. 1 more row: 54."], ["Draw a 6 by 9 array split after 5 rows.", "45 + 9 = 54."],
                     "“6 nines: 5 nines and 1 more nine.”", [{"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we divide 84 by 4.", steps=["Share 8 tens into 4 groups: 2 tens each.", "Share 4 ones into 4 groups: 1 each.", "Write 21."],
        point="Division shares each place equally: 80 ÷ 4 = 20 and 4 ÷ 4 = 1.", ell="Frame: “84 shared into 4 is 21.”",
        tier2="Base 10: share 8 rods and 4 cubes into 4 groups.", watch="Writing 12. Response: “Tens first: 8 tens into 4 groups.”",
        tools=[{"k": "equalgroups", "groups": 4, "each": 21, "total": 84}],
        support=_sup(["Build 84 with 8 rods and 4 cubes.", "Share into 4 groups: 2 rods and 1 cube each.", "Each group: 21."], ["Bar of 84 in 4 equal parts.", "Each part 21."],
                     "“Share each place equally.”", [{"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}, {"k": "bundles", "tens": 8, "ones": 4}])),
    _gd(intro="In this box we find the fraction equal to 1/2.", steps=["1/2 is half of the whole.", "2/4: 2 of 4 parts is half.", "Circle 2/4."],
        point="2/4 covers the same amount as 1/2: the parts are smaller but there are 2 of them.", ell="Frame: “2/4 is equal to 1/2.”",
        tier2="Fraction strips: lay quarters under a half.", watch="Circling 1/3. Response: “Is 1 of 3 parts half?”",
        tools=[{"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4"]}],
        support=_sup(["Lay a 1/2 strip.", "Lay 2 quarter strips under it: they match."], ["Draw 2 bars the same length: one in 2, one in 4.", "Shade 1 half and 2 quarters: the same."],
                     "“Equal fractions cover the same amount.”", [{"k": "fractionlines", "dens": [2, 4], "marks": ["1/2", "2/4"]}])),
    _gd(intro="In this box we find the missing angle in a right angle.", steps=["A right angle is 90°.", "90 − 35 = 55.", "Write 55°."],
        point="The 2 parts fill the right angle, so they add to 90°.", ell="Frame: “35 + 55 = 90.”",
        tier2="Count on from 35 to 90.", watch="Writing 145 (used 180). Response: “The square means 90°.”",
        tools=[{"k": "angle", "deg": 90, "split": 35}],
        support=_sup(["Fold a paper square corner: 90°.", "Cover 35° with a paper wedge.", "The gap is 55°."], ["Bar of 90: 35 and ?", "90 − 35 = 55."],
                     "“The parts fill the right angle.”", [{"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "answer": 55}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart arrowcards decimalgrid thousandgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "row": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "equalgroups", "groups": 4, "each": 21, "total": 84}, {"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}, {"k": "array", "rows": 4, "cols": 21, "showTotal": True}],
        [{"k": "fractionlines", "dens": [2, 3, 4], "marks": ["1/2", "2/4"]}, {"k": "fractionstrips", "dens": [1, 2, 3, 4], "line": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}],
        [{"k": "angle", "deg": 90, "split": 35}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "answer": 55}, {"k": "protractor", "deg": 90}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "3456", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "3456"}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3456]}],
        [{"k": "pvchart", "digits": "30", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "30"}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [30]}],
        [{"k": "pvchart", "digits": "500", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "500"}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [500]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "33", "cols": ["T", "O"]}, {"k": "arrowcards", "n": "33"}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [33]}],
        [{"k": "pvchart", "digits": "0.44", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 44}, {"k": "thousandgrid", "shaded": 440}],
        [{"k": "pvchart", "digits": "550", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "550"}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [550]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "222", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "222"}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [222]}],
        [{"k": "pvchart", "digits": "6.66", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "numberline", "from": 6.6, "to": 6.7, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [6.66]}],
        [{"k": "pvchart", "digits": "0.07", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 70}, {"k": "thousandgrid", "shaded": 70}],
        [{"k": "pvchart", "digits": "7342", "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "7342"}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7342]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "55", "cols": ["T", "O"]}, {"k": "arrowcards", "n": "55"}, {"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "ends", "marks": [55]}],
        [{"k": "pvchart", "digits": "40", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "40"}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [40]}],
        [{"k": "pvchart", "digits": "880", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "880"}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [880]}],
        [{"k": "pvchart", "digits": "345.29", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 345.2, "to": 345.3, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [345.29]}],
        [{"k": "pvchart", "digits": "0.33", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 33}, {"k": "thousandgrid", "shaded": 330}],
        [{"k": "pvchart", "digits": "600", "cols": ["H", "T", "O"]}, {"k": "arrowcards", "n": "600"}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}],
        [{"k": "pvchart", "digits": "0.5", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 50}, {"k": "thousandgrid", "shaded": 500}],
        [{"k": "pvchart", "digits": "236.45", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 236.4, "to": 236.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [236.45]}],
        [{"k": "pvchart", "digits": "527.31", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 527.3, "to": 527.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [527.31]}],
        [{"k": "pvchart", "digits": "7.7", "cols": ["O", "t"]}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [7.7]}, {"k": "base10", "a": "7.7", "op": "show", "whole": "flat"}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "157.82", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 157.8, "to": 157.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [157.82]}],
        [{"k": "pvchart", "digits": "4.4", "cols": ["O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.4]}, {"k": "base10", "a": "4.4", "op": "show", "whole": "flat"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 9}, {"k": "array", "rows": 6, "cols": 9, "split": 5, "showTotal": True}),
        ({"k": "pvchart", "digits": "84", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "share", "total": 84, "groups": 4, "each": "?", "answer": 21}),
        ({"k": "fractionstrips", "dens": [1, 2, 4], "line": "1/2"}, {"k": "fractionbar", "den": 2, "shaded": 1, "bars": 1}),
        ({"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, "?"], "answer": 55}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "3456", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3456]}),
        ({"k": "pvchart", "digits": "30", "cols": ["H", "T", "O"]}, {"k": "multchart", "col": 10}),
        ({"k": "pvchart", "digits": "500", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [500]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "33", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [33]}),
        ({"k": "pvchart", "digits": "0.44", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 44}),
        ({"k": "pvchart", "digits": "550", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": "ends", "marks": [550]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "222", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [222]}),
        ({"k": "pvchart", "digits": "6.66", "cols": ["O", "t", "h"]}, {"k": "fractionbar", "den": 10, "shaded": 1, "bars": 1}),
        ({"k": "pvchart", "digits": "0.07", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 70}),
        ({"k": "pvchart", "digits": "7342", "cols": ["Th", "H", "T", "O"]}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7342]}),
    ],
    "youdo": [
        ({"k": "base10", "a": 55, "op": "show"}, {"k": "pvchart", "digits": "55", "cols": ["T", "O"]}),
        ({"k": "pvchart", "digits": "40", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [40]}),
        ({"k": "pvchart", "digits": "880", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": "ends", "marks": [880]}),
        ({"k": "pvchart", "digits": "345.29", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 345.2, "to": 345.3, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [345.29]}),
        ({"k": "pvchart", "digits": "0.33", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "grid": 100, "shaded": 33}),
        ({"k": "fractionofset", "total": 600, "num": 1, "den": 10, "answer": 60}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 10, "each": "?", "answer": 60}),
        ({"k": "pvchart", "digits": "0.5", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 50}),
        ({"k": "pvchart", "digits": "236.45", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 236.4, "to": 236.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [236.45]}),
        ({"k": "pvchart", "digits": "527.31", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 527.3, "to": 527.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [527.31]}),
        ({"k": "pvchart", "digits": "7.7", "cols": ["O", "t"]}, {"k": "numberline", "from": 7, "to": 8, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [7.7]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "157.82", "cols": ["H", "T", "O", "t", "h"]}, {"k": "numberline", "from": 157.8, "to": 157.9, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [157.82]}),
        ({"k": "pvchart", "digits": "4.4", "cols": ["O", "t"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.4]}),
    ],
})
