"""G4 · Divide by 10, 100 and 1,000. Grade 4 lesson (W06 whole numbers, W36 decimals) and G5 support block.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 11 teaching slides, worksheet, TA pre-teach, answers, true or false and
its Guide D teaching guide (Curriculum Hub). The Get ready part (whole numbers ÷ 10, 100, 1,000) is taught first so
the lesson also serves 4.NBT.A.1 (inverse of × 10); decimals stay to hundredths (Grade 4). Pictures are redrawn (defs/_yb21.py): a
place value chart with arrows that move every digit 1, 2 or 3 places to the right. The digits move; the decimal point
stays. Never "add a zero" or "move the decimal point".
CCSS test formats: true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg, yes_no  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvd, digits, says, row, tf

C = ["Th", "H", "T", "O", "Tth", "Hth"]
PVC = {"Th": "Th", "H": "H", "T": "T", "O": "O", "Tth": "t", "Hth": "h"}
PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": n}
PL = {10: 1, 100: 2, 1000: 3}


def chart(n, by, show=False, cols=None, cw=72, rh=62, fs=38):
    """n (a string) on a place value chart, the row under it n ÷ by blank (dashed boxes) or filled, arrows right."""
    cols = cols or C
    top = digits(cols, n)
    v = float(n.replace(",", "")) / by
    ans = f"{v:,.2f}".rstrip("0").rstrip(".")
    d = digits(cols, ans)
    bot = d if show else {k: None for k in d}
    lab = {10: "÷ 10", 100: "÷ 100", 1000: "÷ 1,000"}[by]
    return pvd(cols, [top, bot], shift=(PL[by], "right"), labels={1: lab}, cw=cw, rh=rh, fs=fs)


L = dict(
    id="G4_Divide_by_10_100_and_1000", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "convert"],
    grade="Grade 4",
    title="Divide by 10, 100 and 1,000",
    ican="I can divide by 10, 100 and 1,000: every digit moves 1, 2 or 3 places to the right.",
    ccss="4.NBT.A.1, 5.NBT.A.2",
    wrm="WRM Year 5 · Summer Block 3 · Step 11",
    student_intro="In this lesson we will divide by 10, 100 and 1,000. The digits move to the right. The decimal point stays.",
    warm4=[
        W(big("9 × 7 ="), "63", "9 × 7 = ___", "Multiply", "fluency", calc=True),
        W(f'Complete.{fr(f"2.4 × 100 = {BOX}")}', "240", "2.4 × 100 = ___", "Multiply by 100", "last week"),
        W(f'Circle the smaller number.{choices(["0.7", "0.65"])}', "0.65", "Circle the smaller number: 0.7 or 0.65", "Decimals", "last month"),
        W(f'Find the total.{vis(coins_svg([25, 25, 25, 10], grade="Grade 4"))}{fr("QR " + BOX)}', "QR 0.85",
          "Find the total: 0.25, 0.25, 0.25 and 0.10.", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{fr(f"60 ÷ 10 = {BOX}")}', a="6", slide="60 ÷ 10 = ___", calc=False),
        dict(q=f'Complete.{fr(f"0.1 = {BOX} hundredths")}', a="10", slide="1 tenth = ___ hundredths"),
        dict(q=f'Write the value of the 5 in 2.05.{fr(BOX)}', a="0.05 (5 hundredths)", slide="Write the value of the 5 in 2.05."),
    ],
    intro=dict(
        vocab=[("divide by 10", "make a number 10 times smaller"), ("place value chart", "columns for Th, H, T, O, Tth, Hth"),
               ("placeholder", "a 0 that keeps an empty place: 0.07")],
        svg=chart("210", 100, show=True),
        rule="÷ 10: every digit moves 1 place to the right. ÷ 100: 2 places. ÷ 1,000: 3 places. The decimal point stays. Write 0 in empty places from the ones.",
        stem="When I divide by ___, the digits move ___ places to the right.",
    ),
    ido=[
        dict(prompt="Find 2,400 ÷ 100.", svg=chart("2,400", 100), work=fr(f'2,400 ÷ 100 = {BOX}'), a="24",
             notes="SAY: '÷ 100 is ÷ 10, then ÷ 10 again: 2 places to the right.' 2 thousands become 2 tens, 4 hundreds become 4 ones. 'The 0s were placeholders; they move past the ones and are not needed.' 24."),
        dict(prompt="Find 38 ÷ 10.", svg=chart("38", 10), work=fr(f'38 ÷ 10 = {BOX}'), a="3.8",
             notes="SAY: '÷ 10 makes it 10 times smaller. Every digit moves 1 place to the right.' 3 tens become 3 ones, 8 ones become 8 tenths. 'The decimal point stays.' 3.8."),
    ],
    wedo=[
        dict(prompt="Find 15 ÷ 10.", svg=chart("15", 10), work=fr(f'15 ÷ 10 = {BOX}'), a="1.5",
             notes="Partners: A moves the 1, B moves the 5. Both read: '1 and 5 tenths, 1.5.'"),
        dict(prompt="Find 7 ÷ 100.", svg=chart("7", 100), work=fr(f'7 ÷ 100 = {BOX}'), a="0.07",
             notes="ASK: 'How many places for ÷ 100?' (2.) 7 ones move to the hundredths. 'The ones and tenths are empty: write 0s.' 0.07."),
        dict(prompt="Tiny says 5 ÷ 100 = 0.5. Is Tiny right?", svg=says("Tiny", "5 ÷ 100 = 0.5", w=300),
             work=choices(["Yes", "No"]) + fr(f'5 ÷ 100 = {BOX}'), a="No. Tiny moved the 5 only 1 place (that is ÷ 10). 5 ÷ 100 = 0.05",
             notes="ASK: 'How many places did the 5 move?' (1: ones to tenths.) SAY: '÷ 100 is 2 places.' 5 moves to the hundredths: 0.05."),
        dict(prompt="Find the missing number.", work=fr(f'{BOX} ÷ 10 = 2.3'), a="23: 2.3 × 10 = 23",
             notes="ASK: 'Which number is 10 times greater than 2.3?' Use the inverse: × 10 moves the digits back left. 23."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 26 ÷ 10.", svg=chart("26", 10), work=fr(f'26 ÷ 10 = {BOX}'), a="2.6"),
        dict(stars=1, prompt="Complete.", work=fr(f'5,000 ÷ 10 = {BOX}') + fr(f'5,000 ÷ 100 = {BOX}') + fr(f'5,000 ÷ 1,000 = {BOX}'), a="500, 50 and 5", calc=False),
        dict(stars=1, prompt="Find 136 ÷ 100.", svg=chart("136", 100), work=fr(f'136 ÷ 100 = {BOX}'), a="1.36"),
        dict(stars=2, prompt="Complete.", work=fr(f'320 ÷ 10 = {BOX}') + fr(f'320 ÷ 100 = {BOX}') + fr(f'3,200 ÷ 1,000 = {BOX}'), a="32, 3.2 and 3.2", calc=False),
        dict(stars=2, prompt="True or false?", work=big("4 ÷ 100 = 0.4") + tf(), a="False: 4 ÷ 100 = 0.04 (2 places)"),
        dict(stars=2, prompt="Circle all that equal 0.6.", work=choices(["6 ÷ 10", "60 ÷ 100", "6 ÷ 100", "600 ÷ 1,000"]), a="6 ÷ 10, 60 ÷ 100 and 600 ÷ 1,000"),
        dict(stars=3, multistep=False, prompt="A box has a mass of 2,340 g. 1,000 g = 1 kg. What is its mass in kg?", work=fr(f'2,340 ÷ 1,000 = {BOX} kg'), a="2.34 kg"),
        dict(stars=3, multistep=False, prompt="A sunflower is 235 cm tall. 100 cm = 1 m. How tall is it in m?", work=fr(f'{BOX} m'), a="2.35 m (235 ÷ 100)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 47 ÷ 100.", svg=chart("47", 100), work=fr(f'47 ÷ 100 = {BOX}'), a="0.47"),
        dict(wide=True, prompt="Complete. Then explain why there is a 0 in the ones.", work=fr(f'90 ÷ 1,000 = {BOX}') + '<div class="wline"></div>',
             a="0.09: the 9 tens move 3 places right to the hundredths; the ones and tenths are empty, so they hold 0s"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 11 · Divide by 10, 100 and 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1RMEjivgFj21ecnt8kwfAH_WGWTJap1GK/view"
L["guide"] = guide(
    one="Dividing by 10, 100 or 1,000 makes a number 10, 100 or 1,000 times smaller, so every digit moves 1, 2 or 3 places to the right while the decimal point stays: “When I divide by ___, the digits move ___ places to the right.”",
    dnm="the digits move, the decimal point does not. Placeholder 0s hold the empty ones and tenths: 7 ÷ 100 = 0.07, not 0.7. Never “take off a zero”.",
    model="A place value chart (Th to Hth) with arrows from each digit 1, 2 or 3 places to the right; then measures (g to kg, cm to m).",
    avoid="Short or long division here: this is place value. Thousandths (Grade 5).",
    strands=["multiply", "multiply by 100", "decimals", "money"],
    checks=["60 ÷ 10 = 6.", "1 tenth = 10 hundredths.", "The 5 in 2.05 is worth 0.05."],
    gate="if 1 tenth = 10 hundredths is not secure, ÷ 100 answers will be guesses. Run the TA pre-teach: exchange 1 tenth for 10 hundredth counters.",
    vocab=[("divide by 10", "make a number 10 times smaller"), ("place value chart", "Th, H, T, O, Tth, Hth"), ("placeholder", "a 0 in an empty place")],
    words=["“How many times smaller?”", "“÷ 10: 1 place. ÷ 100: 2 places. ÷ 1,000: 3 places.”", "“The point stays. The digits move.”",
           "“Empty ones or tenths? Write 0.”"],
    routine="Write the number on the chart, count the zeros in 10, 100 or 1,000, move every digit that many places right, fill empty places with 0, read it.",
    route=["2,400 ÷ 100 = 24: whole numbers, 2 places.", "38 ÷ 10 = 3.8: ones become tenths."],
    ido_watch=["<b>Moves left:</b> “Divide makes it smaller: right.”", "<b>Takes off zeros only:</b> “What about 38 ÷ 10? Move the digits.”"],
    talk="Partner A says how many places, partner B moves the digits; both read the answer.",
    wedo_watch=["<b>Tiny's 0.5:</b> “÷ 100 is 2 places.”", "<b>7 ÷ 100 = .07:</b> “Write the 0 in the ones.”"],
    stuck="Use place value counters: slide each counter right, 1 column for each ÷ 10, exchanging as needed.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts (Th to Hth) on the tables.",
    skip="Protect: ÷ 10 and ÷ 100 on the chart. Leave the ★★★ measure problems until 3 charts are correct.",
    exits=["47 ÷ 100 = 0.47. Shows: 2 places right with a 0 in the ones.", "90 ÷ 1,000 = 0.09, explained. Shows: 3 places and placeholder 0s."],
    show="“Sam says 60 ÷ 100 = 0.06. Is Sam right?” (No: 0.6.)",
    stems="“When I divide by ___, the digits move ___ places to the right.” “___ ÷ ___ = ___.”",
    support="Place value counters (1,000 to 0.01), a place value chart, a meter stick and kg scales.")
L["warm_guide"] = warm_guide(["multiply", "multiply by 100", "decimals", "money"],
                             "Read the boxes aloud. Have a multiplication chart, a decimal place value chart and play coins (QR 0.25, 0.10).")
L["learn_guide"] = gd(intro="In this lesson we will divide by 10, 100 and 1,000.",
                      point="Each place is 10 times smaller than the place on its left, so ÷ 10 moves every digit 1 place right; ÷ 100 is ÷ 10 twice.",
                      ell="Pre-teach 3 words: divide by 10, place value chart, placeholder. Gesture: sweep a hand to the right for ÷.",
                      student="“When I divide by ___, the digits move ___ places to the right.” Rehearse: choral, partner, alone.",
                      tier2="Place value counters on a chart: slide each counter right one column for each ÷ 10.")

finish(L, {
    "prereq": [
        N("In this problem we divide 60 by 10.", "6 tens ÷ 10 = 6 ones: 6.", ["6 tens become 6 ones.", "Write 6."],
          "Frame: “60 divided by 10 is ___.”", "6 ten rods: 6 groups of 10.", "Writing 600. Response: “Divide makes it smaller.”", tools=[PV(60)]),
        N("In this problem we find how many hundredths make 1 tenth.", "1 tenth split into 10 equal parts: 10 hundredths.",
          ["Show 1 tenth: 1 column of a 100 grid.", "It has 10 small squares.", "Write 10."], "Chorus: “10 hundredths make 1 tenth.”",
          "Shade 1 column of a 100 grid.", "Writing 100. Response: “Count the squares in 1 column.”",
          stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[{"k": "decimalgrid", "grid": 100, "shaded": 10}]),
        N("In this problem we find the value of the 5 in 2.05.", "The 5 is in the hundredths place: 0.05.",
          ["Point to each place: O, Tth, Hth.", "The 5 is in the hundredths.", "Write 0.05."], "Frame: “The 5 is worth ___.”",
          "Put 2.05 on a chart.", "Writing 0.5. Response: “Which column is the 5 in?”", tools=[PV(2.05)]),
    ],
    "ido": [
        N("In this problem we find 2,400 ÷ 100.", "÷ 100 is ÷ 10 twice: every digit moves 2 places right. 24.",
          ["Write 2,400 on the chart.", "÷ 100: move each digit 2 places right.", "Read 24."],
          "Gesture: two sweeps right. Frame: “The digits move ___ places.”", "Slide counters 2 columns right.",
          "Writing 240 (1 place). Response: “Count the zeros in 100: 2 places.”", tools=[PV(2400), PV(24)],
          say="“÷ 100: 2 places to the right.”", student="“2,400 ÷ 100 = 24.”"),
        N("In this problem we find 38 ÷ 10.", "÷ 10 makes it 10 times smaller: 3 tens become 3 ones, 8 ones become 8 tenths.",
          ["Write 38 on the chart.", "Move each digit 1 place right.", "Read 3.8."], "Frame: “The 8 ones become 8 ___.”",
          "Exchange 1 one for 10 tenths with counters.", "Writing 380. Response: “Divide: bigger or smaller?”", tools=[PV(38), PV(3.8)],
          student="“38 ÷ 10 = 3.8.”"),
    ],
    "wedo": [
        N("In this problem we find 15 ÷ 10.", "1 place right: 1.5.", ["Move each digit 1 place right.", "Read 1.5."],
          "Partners read: “1 and 5 tenths.”", "Counters on a chart.", "Writing 0.15 (2 places). Response: “÷ 10 is 1 place.”", tools=[PV(15)]),
        N("In this problem we find 7 ÷ 100.", "2 places right: ones to hundredths. 0s fill the ones and tenths: 0.07.",
          ["÷ 100: 2 places.", "Ones, tenths, hundredths.", "Write 0 in the ones and tenths.", "0.07."], "Frame: “The 7 moves to the ___.”",
          "Count the 2 jumps on the chart with a finger.", "Writing 0.7. Response: “Count the jumps: 1, 2.”", tools=[PV(7), PV(0.07)]),
        N("In this problem we check Tiny: 5 ÷ 100 = 0.5.", "0.5 is 1 place: that is ÷ 10. ÷ 100 is 2 places: 0.05.",
          ["Where is the 5 in 0.5? Tenths: 1 place.", "÷ 100 needs 2 places.", "0.05.", "Circle No."], "Frame: “Tiny is not right because ___.”",
          "Put 5 on the chart and move it twice.", "Agreeing with Tiny. Response: “How many places for ÷ 100?”", tools=[PV(5), PV(0.05)]),
        N("In this problem we find the missing number: ? ÷ 10 = 2.3.", "Use the inverse: × 10 moves the digits back left: 23.",
          ["Start with 2.3.", "× 10: 1 place left.", "23."], "Frame: “___ ÷ 10 = 2.3.”", "Put 2.3 on the chart; move left.",
          "Writing 0.23. Response: “Which number is 10 times greater than 2.3?”", tools=[PV(2.3), PV(23)]),
    ],
    "youdo": [
        N("In this problem we find 26 ÷ 10.", "1 place right: 2.6.", ["Move each digit 1 place right.", "Read 2.6."], "Frame: “26 ÷ 10 = ___.”",
          "Counters on a chart.", "Writing 260. Response: “Divide makes it smaller.”", tell="“Follow the arrows.”", tools=[PV(26)]),
        N("In this problem we divide 5,000 by 10, 100 and 1,000.", "1, 2, then 3 places right: 500, 50, 5.",
          ["÷ 10: 500.", "÷ 100: 50.", "÷ 1,000: 5."], "Frame: “5,000 ÷ ___ = ___.”", "Chart for each.",
          "Writing 5 for ÷ 100. Response: “Count the zeros: 2 places.”", tell="“Count the zeros in 10, 100, 1,000.”", tools=[PV(5000)]),
        N("In this problem we find 136 ÷ 100.", "2 places right: 1 hundred to ones, 3 tens to tenths, 6 ones to hundredths: 1.36.",
          ["Move each digit 2 places right.", "Read 1.36."], "Frame: “The 6 moves to the ___.”", "Counters.",
          "Writing 13.6 (1 place). Response: “÷ 100: 2 places.”", tell="“2 places for ÷ 100.”", tools=[PV(136)]),
        N("In this problem we divide 320 and 3,200.", "320 ÷ 10 = 32; 320 ÷ 100 = 3.2; 3,200 ÷ 1,000 = 3.2.",
          ["320 ÷ 10: 1 place: 32.", "320 ÷ 100: 2 places: 3.2.", "3,200 ÷ 1,000: 3 places: 3.2."], "Frame: “___ ÷ ___ = ___.”", "Chart for each.",
          "Writing 0.32 for 320 ÷ 100. Response: “Count the places again.”", tell="“Look at each divisor.”", tools=[PV(320), PV(3200)]),
        N("In this problem we decide true or false: 4 ÷ 100 = 0.4.", "0.4 is only 1 place. ÷ 100 is 2 places: 0.04. False.",
          ["Move the 4 two places right.", "0.04.", "Circle False."], "Frame: “It is false because ___.”", "Chart.",
          "Circling True. Response: “How many places did the 4 move?”", tell="“Work it out first.”", tools=[PV(4)]),
        N("In this problem we circle all that equal 0.6.", "6 ÷ 10, 60 ÷ 100 and 600 ÷ 1,000 all give 0.6. 6 ÷ 100 = 0.06.",
          ["6 ÷ 10 = 0.6: yes.", "60 ÷ 100 = 0.6: yes.", "6 ÷ 100 = 0.06: no.", "600 ÷ 1,000 = 0.6: yes."], "Frame: “___ equals 0.6.”",
          "Work each on the chart.", "Circling 6 ÷ 100. Response: “Count the places: 2.”", tell="“More than one is right.”",
          tools=[PV(60), PV(600)], reveals="Flexible use of ÷ 10, 100, 1,000."),
        N("In this problem we change 2,340 g to kg.", "1,000 g = 1 kg, so ÷ 1,000: 2.34 kg.",
          ["1,000 g = 1 kg.", "2,340 ÷ 1,000.", "2.34 kg."], "Teach “1 kg = 1,000 g” with a 1 kg bag.", "Count on the chart: 3 jumps.",
          "Writing 23.4 kg. Response: “Is 23.4 kg about 2,340 g?”", tell="“g to kg: ÷ 1,000.”",
          tools=[{"k": "convert", "from": "g", "to": "kg", "value": 2340}], reveals="Uses ÷ 1,000 to convert."),
        N("In this problem we change 235 cm to m.", "100 cm = 1 m, so ÷ 100: 2.35 m.",
          ["100 cm = 1 m.", "235 ÷ 100.", "2.35 m."], "Teach “1 m = 100 cm” with a meter stick.", "Measure 235 cm with meter sticks.",
          "Writing 23.5 m. Response: “Is a sunflower 23 m tall?”", tell="“cm to m: ÷ 100.”",
          tools=[{"k": "convert", "from": "cm", "to": "m", "value": 235}], reveals="Uses ÷ 100 to convert."),
    ],
    "exit": [
        N("In this problem we find 47 ÷ 100.", "2 places right: 0.47.", ["Move each digit 2 places right.", "Write 0 in the ones.", "0.47."],
          "Read the prompt aloud once.", "Chart allowed. No other help: this is the check.", "Writing 4.7 or .47. Note who moves 1 place.",
          tools=[PV(47)], reveals="÷ 100 with a placeholder 0."),
        N("In this problem we find 90 ÷ 1,000 and explain.", "3 places right: 9 tens to hundredths; 0s hold the ones and tenths: 0.09.",
          ["Move the 9 three places right.", "Write 0 in the ones and tenths.", "Write the reason."], "Frame: “There is a 0 in the ones because ___.”",
          "Accept the frame and one short reason.", "Writing 0.9 or 0.009. Note it: reteach counting places.", tools=[PV(90)],
          reveals="Explains placeholders."),
    ],
})
