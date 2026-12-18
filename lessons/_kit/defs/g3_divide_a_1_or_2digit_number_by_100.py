"""G3 · Divide a 1- or 2-digit number by 100. Support block lesson (yb25).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 10 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb25.py, _yb21.py): an Ones | Tenths |
Hundredths chart that divides by 10 and then by 10 again, charts with arrows that move every digit two places to the
right. Never "take off zeros" or "move the decimal point".
CCSS test formats: multiple choice, true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import says
from defs._yb25 import chart, chain, mc, tf_rows, C4

PV = lambda n, c=("O", "t", "h"): {"k": "pvchart", "cols": list(c), "digits": n}
PV4 = lambda n: PV(n, ("T", "O", "t", "h"))
DG = lambda n: {"k": "decimalgrid", "grid": 100, "shaded": n}

L = dict(
    id="G3_Divide_a_1_or_2digit_number_by_100", warm_h=30, check_h=48,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 3",
    title="Divide a 1- or 2-digit number by 100",
    ican="I can divide a 1- or 2-digit number by 100: every digit moves two places to the right.",
    ccss="4.NF.C.6, 5.NBT.A.2",
    wrm="WRM Year 4 · Spring Block 4 · Step 10",
    student_intro="In this lesson we will divide by 100. Every digit moves two places to the right.",
    warm4=[
        W(big("8 × 3 ="), "24", "8 × 3 = ___", "Multiply", "fluency", calc=True),
        W(f'Complete.{fr("6 ÷ 10 = " + BOX)}', "0.6", "6 ÷ 10 = ___", "Decimals", "last week"),
        W(big("4,215 − 1,342 ="), "2,873", "4,215 − 1,342 = ___", "Subtract", "last month", calc=True),
        W(f'Complete.{fr("1 m = " + BOX + " cm")}', "100 cm", "1 m = ___ cm", "Measurement", "last term"),
    ],
    prereq=[
        dict(q=fr(f"40 ÷ 10 = {BOX}"), a="4", slide="40 ÷ 10 = ___", calc=False),
        dict(q=fr(f"4 ÷ 10 = {BOX}"), a="0.4", slide="4 ÷ 10 = ___", calc=False),
        dict(q=f'Write 7 hundredths as a decimal.{fr(BOX)}', a="0.07", slide="Write 7 hundredths as a decimal."),
    ],
    intro=dict(
        vocab=[("divide by 100", "100 times smaller: ÷ 10, then ÷ 10 again"), ("hundredth", "1 of 100 equal parts of 1: 0.01"),
               ("placeholder", "a 0 that holds a place: 0.05")],
        svg=chart(32, by=100, cols=C4, show=True),
        rule="To divide by 100, every digit moves two places to the right. It is the same as dividing by 10 twice. Write 0 in empty places.",
        stem="When we divide by 100, the digits move 2 places to the right. ___ ÷ 100 = ___",
    ),
    ido=[
        dict(prompt="Divide 8 by 10. Then divide by 10 again.", svg=chain(8),
             work=fr(f'8 ÷ 100 = {BOX}'), a="8 ÷ 10 = 0.8. 0.8 ÷ 10 = 0.08. So 8 ÷ 100 = 0.08", calc=False,
             notes="SAY: '8 ÷ 10: the 8 moves one place right: 0.8.' 'Divide by 10 again: one more place right: 0.08.' 'Dividing by 100 is dividing by 10 twice. The 8 moved 2 places.'"),
        dict(prompt="Find 32 ÷ 100 on the chart.", svg=chart(32, by=100, cols=C4),
             work=fr(f'32 ÷ 100 = {BOX}'), a="0.32",
             notes="SAY: 'Every digit moves 2 places to the right.' 3 tens become 3 tenths. 2 ones become 2 hundredths. 'No ones: write 0.' 32 ÷ 100 = 0.32."),
        dict(prompt="Find 3 ÷ 100 on the chart.", svg=chart(3, by=100),
             work=fr(f'3 ÷ 100 = {BOX}'), a="0.03",
             notes="SAY: 'The 3 moves 2 places right: hundredths.' ASK: 'What goes in the ones? The tenths?' (0 and 0.) 'The 0s hold the places.' 3 ÷ 100 = 0.03, not 0.3."),
    ],
    wedo=[
        dict(prompt="Ahmed says 48 ÷ 100 = 40.08. Is Ahmed correct?", svg=says("Ahmed", "48 ÷ 100 = 40.08", w=360, fs=28),
             work=choices(["Yes", "No"]) + fr(f'48 ÷ 100 = {BOX}'), a="No. Ahmed moved only the 8. Every digit moves 2 places: 0.48",
             notes="ASK: 'Did the 4 move?' (No.) SAY: 'Every digit moves 2 places. 4 tens become 4 tenths. 8 ones become 8 hundredths.' 0.48."),
        dict(prompt="Find 90 ÷ 100 on the chart.", svg=chart(90, by=100, cols=C4), work=fr(f'90 ÷ 100 = {BOX}'), a="0.9 (0.90)",
             notes="Partners: A moves the 9 (tens to tenths). B moves the 0 (ones to hundredths). ASK: 'Is 0.90 the same as 0.9?' (Yes: 9 tenths, 0 hundredths.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 5 ÷ 100 on the chart.", svg=chart(5, by=100), work=fr(f'5 ÷ 100 = {BOX}'), a="0.05"),
        dict(stars=1, prompt="Find 64 ÷ 100 on the chart.", svg=chart(64, by=100, cols=C4), work=fr(f'64 ÷ 100 = {BOX}'), a="0.64"),
        dict(stars=1, prompt="Divide by 10 twice. Complete.",
             work=fr(f'7 ÷ 10 = {BOX}') + fr(f'0.7 ÷ 10 = {BOX}') + fr(f'7 ÷ 100 = {BOX}'), a="0.7, 0.07 and 0.07"),
        dict(stars=2, prompt="Find the missing numbers.", work=fr(f'{BOX} ÷ 100 = 0.5') + fr(f'0.29 = {BOX} ÷ 100'), a="50 and 29"),
        dict(stars=2, prompt="Find 86 ÷ 100. Circle the answer.", work=mc(["8.6", "0.86", "8,600", "0.086"]), a="b) 0.86"),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("7 ÷ 100 = 0.07", "45 ÷ 100 = 4.5", "60 ÷ 100 = 0.6"),
             a="True, False (45 ÷ 100 = 0.45), True"),
        dict(stars=3, prompt="Circle all that equal 0.4.", work=choices(["40 ÷ 100", "4 ÷ 100", "4 ÷ 10", "0.40"]),
             a="40 ÷ 100, 4 ÷ 10 and 0.40"),
        dict(stars=3, wide=True, prompt="Noor has 23 dh. Ali has 35 dh. 1. Find the total in dirhams. 2. Divide by 100 to write it in riyals (100 dh = QR 1).",
             work=fr(f'23 + 35 = {BOX} dh') + fr(f'{BOX} ÷ 100 = QR {BOX}'),
             a="58 dh; 58 ÷ 100 = QR 0.58"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f'45 ÷ 100 = {BOX}'), a="0.45"),
        dict(wide=True, prompt="Complete.", work=fr(f'{BOX} ÷ 100 = 0.5'), a="50"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 10 · Divide a 1- or 2-digit number by 100"
L["guide_url"] = "https://drive.google.com/file/d/1TrLfv-EhO4QbT66vwHQWm2Np5o7PLsmT/view"
L["guide"] = guide(
    one="Dividing by 100 makes a number 100 times smaller, so every digit moves two places to the right: “When we divide by 100, the digits move two places to the right.”",
    dnm="÷ 100 is ÷ 10 done twice (8 → 0.8 → 0.08). Every digit moves, not only the last one (48 ÷ 100 = 0.48, not 40.08). Zeros hold empty places: 3 ÷ 100 = 0.03.",
    model="An Ones | Tenths | Hundredths chart: ÷ 10, then ÷ 10 again; arrows two places right.",
    avoid="“Take off two zeros” or “move the decimal point”: say the digits move, the point stays.",
    strands=["multiply", "decimals", "subtract", "measurement"],
    checks=["40 ÷ 10 = 4.", "4 ÷ 10 = 0.4.", "7 hundredths = 0.07."],
    gate="if ÷ 10 (one place right) is not secure, teach that first. This lesson is ÷ 10 done twice; without it the two-place move is a trick.",
    vocab=[("divide by 100", "100 times smaller"), ("hundredth", "1 of 100 equal parts: 0.01"), ("placeholder", "a 0 that holds a place")],
    words=["“Dividing by 100 is dividing by 10 twice.”", "“Every digit moves two places to the right.”",
           "“What goes in the empty places?” (0)", "“0.32 is 100 times smaller than 32.”"],
    routine="Write the number on the chart, move every digit two places right (or ÷ 10 twice), write 0 in empty places, read the decimal.",
    route=["8 ÷ 10 = 0.8, ÷ 10 again = 0.08.", "32 ÷ 100 = 0.32: every digit moves 2 places.", "3 ÷ 100 = 0.03: two placeholders."],
    ido_watch=["<b>Moves 1 place (45 → 4.5):</b> “÷ 100 is ÷ 10 twice: 2 places.”", "<b>3 ÷ 100 = 0.3:</b> “How many places did it move? Write 0 to hold the tenths.”"],
    talk="Partner A moves the tens digit, partner B the ones digit; both read the answer: “0 point 4 8”.",
    wedo_watch=["<b>Ahmed's 40.08 (only one digit moved):</b> “Did every digit move?”",
                "<b>0.90 or 0.9?</b> “Both: 9 tenths and 0 hundredths.”"],
    stuck="Do it in 2 steps on the chart: ÷ 10, then ÷ 10 again.",
    indep="Check every student's first ★ problem within 2 minutes. Ones | Tenths | Hundredths charts and counters on the tables.",
    skip="Protect: ÷ 100 = ÷ 10 twice, two places right. Leave the ★★★ problems until 3 charts are correct.",
    exits=["45 ÷ 100 = 0.45. Shows: two-place move with a 0 in the ones.", "50 ÷ 100 = 0.5. Shows: the inverse, not a trick."],
    show="“Ali says 6 ÷ 100 = 0.6. Is Ali right?” (No: 0.6 is 6 ÷ 10. 6 ÷ 100 = 0.06.)",
    stems="“When we divide by 100, the digits move 2 places to the right.” “___ ÷ 100 = ___.” “÷ 100 is ÷ 10 twice.”",
    support="Place value counters (1, 0.1, 0.01), an O | Tth | Hth chart, a hundred square for hundredths, play dirham coins.")
L["warm_guide"] = warm_guide(["multiply", "decimals", "subtract", "measurement"],
                             "Read the boxes aloud. Have a multiplication chart, an O | Tth chart, grid paper and a meter stick.")
L["learn_guide"] = gd(intro="In this lesson we will divide a 1- or 2-digit number by 100.",
                      point="10 × 10 = 100, so dividing by 100 is dividing by 10 twice: every digit moves one place, then one more place to the right.",
                      ell="Pre-teach 3 words: divide by 100, hundredth, placeholder. Gesture: 2 sweeps to the right for ÷ 100.",
                      student="“When we divide by 100, the digits move 2 places to the right.” Rehearse: choral, partner, alone.",
                      tier2="Counters on an O | Tth | Hth chart: slide right once, then again.")

finish(L, {
    "prereq": [
        N("In this problem we divide 40 by 10.", "4 tens become 4 ones: 4. The digit moves one place right.",
          ["40 is 4 tens.", "Move the 4 one place right.", "Write 4."], "Frame: “40 divided by 10 is ___.”", "4 ten rods: 4 groups of 10.",
          "Writing 400. Response: “Dividing makes it smaller.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 40}]),
        N("In this problem we divide 4 by 10.", "4 ones become 4 tenths: 0.4.",
          ["Move the 4 to the tenths.", "Write 0 in the ones.", "0.4."], "Frame: “4 ones divided by 10 is ___ tenths.”", "0.1 counters.",
          "Writing 40. Response: “Smaller, not bigger.”", stuck="Gate: if ÷ 10 is not secure, reteach Divide a 1-digit number by 10 first.",
          tools=[PV(4, ("O", "t"))]),
        N("In this problem we write 7 hundredths as a decimal.", "Hundredths are 2 places after the point: 0.07.",
          ["0 ones.", "0 tenths.", "7 hundredths: 0.07."], "Point to each column as you say it.", "Hundred square: shade 7 small squares.",
          "Writing 0.7. Response: “0.7 is 7 tenths. Where do hundredths go?”", tools=[DG(7)]),
    ],
    "ido": [
        N("In this problem we divide 8 by 10, then by 10 again.", "8 → 0.8 → 0.08: dividing by 10 twice is dividing by 100.",
          ["8 ÷ 10 = 0.8.", "0.8 ÷ 10 = 0.08.", "So 8 ÷ 100 = 0.08."], "Gesture: one sweep, then another.", "Slide real counters twice.",
          "Stopping at 0.8. Response: “That is ÷ 10. Do it once more.”", tools=[PV(8)],
          say="“Dividing by 100 is dividing by 10 twice.”", student="“8 ÷ 100 = 0.08.”"),
        N("In this problem we find 32 ÷ 100 on the chart.", "3 tens become 3 tenths; 2 ones become 2 hundredths: 0.32.",
          ["Move the 3 two places right.", "Move the 2 two places right.", "Write 0 in the ones.", "Read 0.32."],
          "Frame: “The ___ moves to the ___.”", "Counters: move each 2 columns.", "Writing 3.2. Response: “Count: 2 places.”",
          tools=[PV4(32)], student="“32 ÷ 100 = 0.32.”"),
        N("In this problem we find 3 ÷ 100.", "The 3 moves 2 places to the hundredths; 0s hold the ones and tenths: 0.03.",
          ["Move the 3 two places right.", "0 in the ones.", "0 in the tenths.", "0.03."],
          "Frame: “3 ones become 3 hundredths.”", "Hundred square: 3 small squares.", "Writing 0.3. Response: “Is that 1 place or 2?”",
          tools=[PV(3), DG(3)]),
    ],
    "wedo": [
        N("In this problem we check Ahmed: 48 ÷ 100 = 40.08.", "Ahmed moved only the 8. Every digit moves 2 places: 0.48.",
          ["Did the 4 move? No.", "Move both digits 2 places.", "0.48.", "Circle No."], "Frame: “Ahmed is not correct because ___.”",
          "Move both counters on a chart.", "Agreeing with Ahmed. Response: “Is 40.08 smaller than 48 by 100 times?”", tools=[PV4(48)]),
        N("In this problem we find 90 ÷ 100.", "9 tens become 9 tenths: 0.90 = 0.9.",
          ["Move the 9 two places.", "Move the 0 two places.", "0.90 = 0.9."], "Frame: “9 tens become 9 tenths.”", "Counters on a chart.",
          "Writing 9. Response: “That is ÷ 10. Move 2 places.”", tools=[PV4(90)]),
    ],
    "youdo": [
        N("In this problem we find 5 ÷ 100 on the chart.", "The 5 moves 2 places: 0.05.",
          ["Move the 5 two places right.", "Write 0 in the ones and tenths.", "0.05."], "Frame: “5 ones become 5 hundredths.”",
          "Slide counters twice.", "Writing 0.5. Response: “Count 2 places.”", tell="“Follow the arrow. Fill the 0s.”", tools=[PV(5)]),
        N("In this problem we find 64 ÷ 100 on the chart.", "6 tens become 6 tenths; 4 ones become 4 hundredths: 0.64.",
          ["Move the 6.", "Move the 4.", "0 in the ones.", "0.64."], "Frame: “The 4 moves to the ___.”", "Counters on a chart.",
          "Writing 6.4. Response: “Did every digit move 2 places?”", tell="“Every digit moves.”", tools=[PV4(64)]),
        N("In this problem we divide 7 by 10 twice.", "7 → 0.7 → 0.07. So 7 ÷ 100 = 0.07.",
          ["7 ÷ 10 = 0.7.", "0.7 ÷ 10 = 0.07.", "7 ÷ 100 = 0.07."], "Frame: “÷ 100 is ÷ 10 twice.”", "Chart: slide once, then again.",
          "Writing 0.7 for the last box. Response: “Look at your 2nd answer.”", tell="“The last answer matches the 2nd.”", tools=[PV(7)]),
        N("In this problem we find the missing numbers.", "Use the inverse: × 100 moves the digits 2 places left. 0.5 × 100 = 50; 0.29 × 100 = 29.",
          ["0.5: move the 5 two places left: 50.", "0.29: 29."], "Frame: “___ ÷ 100 = 0.5.”", "Put 0.5 on the chart; move the digits left.",
          "Writing 5. Response: “5 ÷ 100 is 0.05. Try 50.”", tell="“Look out: the box is at the start.”", tools=[PV4(0.5)]),
        N("In this problem we choose the answer to 86 ÷ 100.", "Every digit moves 2 places right: 0.86.",
          ["8 tens become 8 tenths.", "6 ones become 6 hundredths.", "Circle b) 0.86."], "Read the choices aloud.",
          "Chart, then match the choice.", "Circling 8.6 (1 place). Response: “÷ 100: 2 places.”", tell="“Work it out first. Then circle.”",
          tools=[PV4(86)]),
        N("In this problem we decide true or false.", "7 ÷ 100 = 0.07 true; 45 ÷ 100 = 4.5 false (0.45); 60 ÷ 100 = 0.6 true.",
          ["Work out each one.", "Does it match?", "Circle True or False."], "Frame: “It is false because ___.”", "Chart for each.",
          "Circling True for 4.5. Response: “How many places did it move?”", tell="“Count 2 places each time.”", tools=[PV4(45)]),
        N("In this problem we circle all that equal 0.4.", "40 ÷ 100 = 0.4, 4 ÷ 10 = 0.4 and 0.40 = 0.4. 4 ÷ 100 = 0.04.",
          ["40 ÷ 100: yes.", "4 ÷ 100 = 0.04: no.", "4 ÷ 10: yes.", "0.40: yes."], "Frame: “___ equals 0.4.”", "Check each card on the chart.",
          "Circling 4 ÷ 100. Response: “Where is the 4: tenths or hundredths?”", tell="“More than one is right.”", tools=[PV4(40)],
          reveals="Links ÷ 10, ÷ 100 and equal decimals."),
        N("In this problem we add dirhams, then write the total in riyals.", "Step 1: 23 + 35 = 58 dh. Step 2: 100 dh = QR 1, so ÷ 100: QR 0.58.",
          ["Add: 23 + 35 = 58 dh.", "÷ 100: 0.58.", "Write QR 0.58."], "Teach: “100 dirhams make 1 riyal.”",
          "Play dirham coins. Write the total first.", "Writing QR 58. Response: “Is 58 dh more than QR 1?”",
          tell="“2 steps: add, then divide by 100.”", tools=[PV(58, ("T", "O", "t", "h"))], reveals="Uses ÷ 100 with money."),
    ],
    "exit": [
        N("In this problem we find 45 ÷ 100.", "Every digit moves 2 places: 0.45.",
          ["Move the 4 and the 5 two places.", "0.45."], "Read the prompt aloud once.", "Chart allowed. No other help: this is the check.",
          "Writing 4.5. Note who moves only 1 place.", tools=[PV4(45)], reveals="Two-place move with a 0 placeholder."),
        N("In this problem we find the missing number.", "0.5 is 5 tenths; 5 tens ÷ 100 = 5 tenths: 50.",
          ["0.5 × 100 = 50.", "Write 50."], "Read the prompt aloud once.", "Chart allowed.",
          "Writing 5 or 500. Note it: reteach with the chart.", tools=[PV4(0.5)], reveals="Understands ÷ 100, not a trick."),
    ],
})

# page cap (G3: 5): the "divide by 10 twice" chain is taught in I Do 1; its You Do copy moves out.
L["youdo"].pop(2)
L["ido"].pop(2)   # 3 ÷ 100 (two placeholders) is now the first You Do problem (5 ÷ 100); keeps the sheet at 5 pages
L["guide"]["I Do"] = L["guide"]["I Do"].replace("<li>3 ÷ 100 = 0.03: two placeholders.</li>", "")

for _p in L["youdo"]:
    if _p.get("work") is True:
        _p["multistep"] = True      # multi-step: grid paper beside it (render_sheet2 reads multistep)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wsub, PV, DG  # noqa: E402

C4 = ["T", "O", "t", "h"]
C3 = ["O", "t", "h"]


def d100(n, extra=None):
    """support card: a 1- or 2-digit number divided by 100."""
    q = f"{n / 100:.2f}"
    return S([f"Build {n} on a place value chart with counters.", f"Divide by 10: every counter moves 1 place right. Divide by 10 again: 1 more place right.", f"{n} ÷ 100 = {q}."],
             [f"Draw a hundred square for each one. {n} ones shared into 100 parts is {n} hundredths: shade {n} small squares.", f"Write {q}."],
             "“Divide by 100: each digit moves 2 places right.”", [PV(n, C4 if n >= 10 else C3), DG(n)], extra)


done(L, warm=[
    wmul(8, 3),
    W("In this box we find 6 ÷ 10.", ["Put 6 ones in the chart.", "Divide by 10: the 6 moves 1 place right.", "6 tenths: 0.6."],
      "Divide by 10: each digit moves 1 place right.", "Frame: “6 ÷ 10 is ___ tenths.”", "Share 6 ones, each swapped for 10 tenths, into 10 groups.",
      "Writing 60. Response: “Divide makes it smaller. Which way does the 6 move?”", [PV(6, ["O", "t"])],
      S(["Swap 6 one counters for 60 tenth counters.", "Share them into 10 groups: 6 tenths each."], ["Draw an O t chart. Move the 6 one place right.", "Read: 0.6."], "“6 ÷ 10 is 6 tenths.”", [PV(6, ["O", "t"]), DG(6, grid=10)])),
    wsub(4215, 1342),
    W("In this box we change 1 m to centimeters.", ["A meter stick has 100 cm.", "Count in tens: 10, 20 … 100.", "1 m = 100 cm."],
      "1 meter is 100 centimeters.", "Frame: “1 m is ___ cm.”", "Hold up a meter stick. Count the cm in tens.",
      "Writing 10. Response: “Count the tens on the meter stick.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}],
      S(["Lay a meter stick on the floor.", "Count the cm in tens: 100."], ["Draw a bar in 10 parts of 10 cm.", "10 × 10 = 100."], "“1 meter is 100 centimeters.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}])),
], sup={
    "prereq": [
        S(["Build 40 with 4 ten rods.", "Swap each rod for 10 ones and share into 10 groups: 4 each."], ["Draw a T O chart. Move the 4 one place right.", "40 ÷ 10 = 4."], "“Divide by 10: 1 place right.”", [PV(40, ["T", "O"])]),
        S(["Swap 4 one counters for 40 tenth counters.", "Share into 10 groups: 4 tenths each."], ["Draw an O t chart. Move the 4 one place right.", "Read: 0.4."], "“4 ÷ 10 is 4 tenths.”", [PV(4, ["O", "t"])]),
        S(["Shade 7 small squares on a hundred square.", "Each small square is 1 hundredth: 7 hundredths."], ["Draw an O t h chart: 0, 0, 7.", "Read: 0.07."], "“7 hundredths is 0.07.”", [DG(7)]),
    ],
    "ido": [d100(8, "8 ÷ 10 = 0.8, then 0.8 ÷ 10 = 0.08."), d100(32)],
    "wedo": [
        S(["Build 48 with counters: 4 tens, 8 ones.", "Divide by 100: move BOTH counters 2 places right.", "4 tenths and 8 hundredths: 0.48."], ["Draw the T O t h chart.", "Draw an arrow 2 places right from every digit."],
          "“Every digit moves, not just one.”", [PV(48, C4), DG(48)]),
        d100(90, "0.90 and 0.9 are the same: 0 hundredths."),
    ],
    "youdo": [
        d100(5), d100(64),
        S(["0.5 is 5 tenths. Move it 2 places left: 50.", "0.29: 2 tenths, 9 hundredths. Move 2 places left: 29."], ["Draw the T O t h chart.", "Multiply by 100 to undo ÷ 100."],
          "“Undo ÷ 100 with × 100.”", [PV(0.5, C4), PV(0.29, C4)]),
        d100(86),
        S(["Build 7, 45 and 60 with counters.", "Move each 2 places right: 0.07, 0.45, 0.6."], ["Draw the chart for each.", "45 ÷ 100 is 0.45, not 4.5 (that is 1 place)."],
          "“÷ 100 is 2 places right.”", [PV(7, C3), PV(45, C4), PV(60, C4)]),
        S(["Build each card on the chart.", "40 ÷ 100 = 0.4. 4 ÷ 10 = 0.4. 0.40 = 0.4. 4 ÷ 100 = 0.04."], ["Shade each on a hundred square.", "Circle the ones that shade 40 small squares."],
          "“Same amount, different ways to write it.”", [PV(40, C4), DG(40)]),
        S(["Put 23 dh and 35 dh in coins together: 58 dh.", "100 dh make QR 1. 58 dh is 58 hundredths of QR 1."], ["Draw a hundred square as QR 1. Shade 58 squares.", "58 ÷ 100 = 0.58."],
          "“Add first. Then ÷ 100 to write it in riyals.”", [PV(58, C4), DG(58)]),
    ],
    "exit": [
        d100(45),
        S(["0.5 is 5 tenths.", "Move the 5 two places left: 50.", "50 ÷ 100 = 0.5."], ["Draw the T O t h chart.", "Multiply by 100 to undo ÷ 100."], "“Undo ÷ 100 with × 100.”", [PV(0.5, C4), DG(50)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "countingstick", "step": 3, "ask": [8]}, {"k": "multchart", "col": 3, "hit": [8, 3]}],
        [{"k": "pvchart", "digits": 6, "cols": ["O", "t"]}, {"k": "pvslide", "n": 6, "op": "÷", "by": 10}, {"k": "decimalgrid", "shaded": 6, "grid": 10}],
        [{"k": "base10", "a": 4215, "b": 1342, "op": "-", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "-", "a": 4215, "b": 1342, "mode": "steps"}, {"k": "pvchart", "digits": 4215}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 40}, {"k": "pvslide", "n": 40, "op": "÷", "by": 10}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 4}, {"k": "pvslide", "n": 4, "op": "÷", "by": 10}, {"k": "base10", "a": 4, "op": "show", "cols": ["T", "O"]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 7}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.07, "show": "?", "answer": "0.07"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 8}, {"k": "decimalgrid", "shaded": 8}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.08, "show": "?", "answer": "0.08"}]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 32}, {"k": "pvslide", "n": 32, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 32}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 48}, {"k": "pvslide", "n": 48, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 48}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 90}, {"k": "pvslide", "n": 90, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 90}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5}, {"k": "pvslide", "n": 5, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 5}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 64}, {"k": "pvslide", "n": 64, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 64}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 0.5}, {"k": "decimalgrid", "grid": 10, "shaded": 5}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.5"}]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 86}, {"k": "pvslide", "n": 86, "op": "÷", "by": 100}, {"k": "decimalgrid", "shaded": 86}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 45}, {"k": "arrowcards", "n": 45, "split": True}, {"k": "base10", "a": 45, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 40}, {"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 58}, {"k": "decimalgrid", "shaded": 58}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.58, "show": "?", "answer": "0.58"}]}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 45}, {"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 0.5}, {"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.5"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 3, "showTotal": True}, {"k": "array", "rows": 8, "cols": 3, "showTotal": True}),
        ({"k": "pvchart", "digits": 6, "cols": ["O", "t"]}, {"k": "pvchart", "digits": 6, "cols": ["O", "t"]}),
        ({"k": "base10", "a": 4215, "b": 1342, "op": "-", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 4215}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}}),
    ],
    "prereq": [
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}),
        ({"k": "pvchart", "digits": 4, "cols": ["O", "t"]}, {"k": "pvchart", "cols": ["O", "t"], "digits": 4}),
        ({"k": "decimalgrid", "shaded": 7}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.07"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 8, "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 8}),
        ({"k": "pvchart", "digits": 32, "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": 32, "op": "÷", "by": 100}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 48, "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 48}),
        ({"k": "pvchart", "digits": 90, "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": 90, "op": "÷", "by": 100}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 5, "cols": ["O", "t", "h"]}, {"k": "pvslide", "n": 5, "op": "÷", "by": 100}),
        ({"k": "pvchart", "digits": 64, "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": 64, "op": "÷", "by": 100}),
        ({"k": "pvchart", "digits": 0.5, "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 0.5}),
        ({"k": "pvchart", "digits": 86, "cols": ["T", "O", "t", "h"]}, {"k": "pvslide", "n": 86, "op": "÷", "by": 100}),
        ({"k": "pvchart", "digits": 7, "cols": ["O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 45}),
        ({"k": "pvchart", "digits": 40, "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "shaded": 40}),
        ({"k": "pvchart", "digits": 58, "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "shaded": 58}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 45, "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "shaded": 45}),
        ({"k": "pvchart", "digits": 0.5, "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 0.5}),
    ],
})
