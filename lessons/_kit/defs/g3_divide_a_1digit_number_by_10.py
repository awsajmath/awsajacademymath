"""G3 · Divide a 1-digit number by 10. Support block lesson (yb25).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 5 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb25.py, _yb21.py, _yb08.py): 1 one
exchanged for 10 tenth counters, rows of 10 tenths with one column ringed (n ÷ 10), and an Ones | Tenths chart with
an arrow that moves the digit one place to the right. Never "move the decimal point": the digits move, the point stays.
CCSS test formats: multiple choice, true or false, compare, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import says, col
from defs._yb25 import split1, tenths_rows, chart, mc, tf_rows

PV = lambda n: {"k": "pvchart", "cols": ["O", "t"], "digits": n}
NL = lambda *m: {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "ends", "decimals": 1, "marks": list(m)}
DG = lambda n: {"k": "decimalgrid", "grid": 10, "shaded": n}

L = dict(
    id="G3_Divide_a_1digit_number_by_10", warm_h=30, check_h=48,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 3",
    title="Divide a 1-digit number by 10",
    ican="I can divide a 1-digit number by 10: the ones become tenths.",
    ccss="4.NF.C.6, 5.NBT.A.2",
    wrm="WRM Year 4 · Spring Block 4 · Step 5",
    student_intro="In this lesson we will divide a 1-digit number by 10. The ones become tenths.",
    warm4=[
        W(big("7 × 4 ="), "28", "7 × 4 = ___", "Multiply", "fluency", calc=True),
        W(f'Write 3 tenths as a decimal.{fr(BOX)}', "0.3", "Write 3 tenths as a decimal.", "Decimals", "last week"),
        W(big("2,436 + 1,258 ="), "3,694", "2,436 + 1,258 = ___", "Add", "last month", calc=True),
        W(f'Find the total.{vis(coins_svg([25, 25, 10, 5], grade="Grade 3"))}{fr("QR " + BOX)}', "QR 0.65",
          "Find the total: 0.25, 0.25, 0.10 and 0.05.", "Money", "last term"),
    ],
    prereq=[
        dict(q=fr(f"30 ÷ 10 = {BOX}"), a="3", slide="30 ÷ 10 = ___", calc=False),
        dict(q=f'How many tenths make 1 one?{fr(BOX + " tenths")}', a="10", slide="1 one = ___ tenths"),
        dict(q=fr(f"300 ÷ 10 = {BOX}"), a="30", slide="300 ÷ 10 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("divide by 10", "share into 10 equal groups: 10 times smaller"), ("tenth", "1 of 10 equal parts of 1: 0.1"),
               ("placeholder", "a 0 that holds a place: 0.3")],
        svg=chart(3, show=True),
        rule="To divide by 10, the digit moves one place to the right. The ones become tenths. Write 0 in the ones.",
        stem="___ ones divided by 10 is equal to ___ tenths. ___ ÷ 10 = 0.___",
    ),
    ido=[
        dict(prompt="1 one is 10 tenths. Find 1 ÷ 10.", svg=split1(),
             work=fr(f'1 ÷ 10 = {BOX}'), a="0.1", calc=False,
             notes="SAY: '1 one is the same as 10 tenths.' Exchange the 1 counter for 10 tenth counters. 'Share them into 10 equal groups: 1 tenth in each group.' 1 ÷ 10 = 0.1."),
        dict(prompt="Each row is 1 one. Find 5 ÷ 10.", svg=tenths_rows(5),
             work=fr(f'5 ÷ 10 = {BOX}'), a="0.5",
             notes="SAY: '5 rows: 5 ones. Each row is 10 tenths.' Share into 10 groups: one column is 1 group. 'There are 5 tenths in 1 group.' 5 ÷ 10 = 0.5."),
        dict(prompt="Find 3 ÷ 10 on the place value chart.", svg=chart(3),
             work=fr(f'3 ones divided by 10 is equal to {BOX} tenths.'), a="3 tenths: 3 ÷ 10 = 0.3",
             notes="SAY: 'Dividing by 10 makes it 10 times smaller. The 3 moves one place to the right.' 'There are no ones now: write 0.' 3 ÷ 10 = 0.3."),
    ],
    wedo=[
        dict(prompt="Each row is 1 one. Find 4 ÷ 10.", svg=tenths_rows(4), work=fr(f'4 ÷ 10 = {BOX}'), a="0.4",
             notes="Partners: A counts the rows (4 ones). B counts the tenths in the ringed column (4). Both say: '4 ones divided by 10 is equal to 4 tenths.'"),
        dict(prompt="Find 7 ÷ 10 on the place value chart.", svg=chart(7), work=fr(f'7 ÷ 10 = {BOX}'), a="0.7",
             notes="ASK: 'Which way does the 7 move?' (Right, to the tenths.) 'What goes in the ones?' (0.) 7 ÷ 10 = 0.7."),
        dict(prompt="Who is correct? Circle.",
             svg=col(says("Dora", "To divide by 10, split into 10 equal parts.", w=520, fs=26),
                     says("Alex", "To divide by 10, move the digit 1 place right.", w=520, fs=26), gap=10),
             work=mc(["Dora", "Alex", "both", "neither"]), a="c) both",
             notes="ASK: 'Does 10 equal parts work for 4 ÷ 10?' (Yes: 4 tenths in each.) 'Does 1 place right work?' (Yes: 0.4.) SAY: 'Both are correct. They are 2 ways to see the same thing.'"),
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=big(f"2 ÷ 10 {BOX} 10 ÷ 2"), a="&lt; (0.2 is less than 5)",
             notes="ASK: '2 ÷ 10?' (0.2.) '10 ÷ 2?' (5.) SAY: 'The numbers are the same, but the order matters. 0.2 is less than 5.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 6 ÷ 10 on the chart.", svg=chart(6), work=fr(f'6 ÷ 10 = {BOX}'), a="0.6"),
        dict(stars=1, prompt="Each row is 1 one. Find 2 ÷ 10.", svg=tenths_rows(2), work=fr(f'2 ÷ 10 = {BOX}'), a="0.2"),
        dict(stars=1, prompt="Complete.", work=fr(f'9 ones divided by 10 is equal to {BOX} tenths.') + fr(f'9 ÷ 10 = {BOX}'),
             a="9 tenths. 9 ÷ 10 = 0.9"),
        dict(stars=2, prompt="Find the missing numbers.", work=fr(f'7 ÷ 10 = {BOX}') + fr(f'{BOX} ÷ 10 = 0.8'), a="0.7 and 8"),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("4 ÷ 10 = 0.4", "6 ÷ 10 = 60", "1 ÷ 10 = 0.1"),
             a="True, False (6 ÷ 10 = 0.6), True"),
        dict(stars=2, wide=True, prompt="Write &lt;, &gt; or =.", work=big(f"7 ÷ 10 {BOX} 3 ÷ 10") + big(f"4 ÷ 10 {BOX} 0.4"),
             a="&gt; (0.7 &gt; 0.3) and = (0.4 = 0.4)"),
        dict(stars=3, prompt="Circle all that equal 0.5.", work=choices(["5 ÷ 10", "50 ÷ 10", "5 tenths", "0.05"]),
             a="5 ÷ 10 and 5 tenths"),
        dict(stars=3, work=True, prompt="1. Add 4 kg and 3 kg of rice. 2. Share it into 10 equal bags. How much rice is in each bag?",
             a="4 + 3 = 7 kg. 7 ÷ 10 = 0.7 kg in each bag"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=fr(f'7 ÷ 10 = {BOX}') + fr(f'{BOX} ÷ 10 = 0.8'), a="0.7 and 8"),
        dict(wide=True, prompt="Complete.", work=fr(f'6 ones divided by 10 is equal to {BOX} tenths.') + fr(f'6 ÷ 10 = {BOX}'),
             a="6 tenths. 6 ÷ 10 = 0.6"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 5 · Divide a 1-digit number by 10"
L["guide_url"] = "https://drive.google.com/file/d/1AUeUDhZK7sZP72Rzb0arkdimTKSa4Y3v/view"
L["guide"] = guide(
    one="Dividing a 1-digit number by 10 makes it 10 times smaller, so the digit moves one place to the right (ones to tenths): “___ ones divided by 10 is equal to ___ tenths.”",
    dnm="1 one is 10 tenths, so 1 ÷ 10 = 0.1. Write 0 in the ones as a placeholder (0.3, not .3). The digit moves; the decimal point stays.",
    model="10 tenth counters for 1 one, rows of tenths shared into 10 groups, then an Ones | Tenths chart with an arrow one place right.",
    avoid="“Just add a decimal point” or “move the point left”. Dividing by 100 (later).",
    strands=["multiply", "decimals", "add", "money"],
    checks=["30 ÷ 10 = 3.", "10 tenths = 1 one.", "300 ÷ 10 = 30."],
    gate="if 10 tenths = 1 one is not secure, students cannot see why 1 ÷ 10 = 0.1. Rebuild it with ten 0.1 counters before the chart.",
    vocab=[("divide by 10", "share into 10 equal groups"), ("tenth", "1 of 10 equal parts: 0.1"), ("placeholder", "a 0 that holds a place")],
    words=["“How many tenths are in 1 one?”", "“We divide by 10, so the digit moves one place to the right.”",
           "“What goes in the ones now?” (0)", "“0.3 is 10 times smaller than 3.”"],
    routine="See it (counters), touch it (slide right), say the stem, write it: ___ ÷ 10 = 0.___",
    route=["1 ÷ 10 = 0.1: 1 one = 10 tenths, 1 tenth in each group.", "5 ÷ 10 = 0.5: 5 rows of tenths, 1 column.", "3 ÷ 10 = 0.3 on the chart: one place right, 0 in the ones."],
    ido_watch=["<b>3 ÷ 10 = 30:</b> “Dividing makes it smaller. Which way does the digit move?”", "<b>Writes .3:</b> “How many ones? 0. Write 0 to hold the place.”"],
    talk="Partner A says the ones, partner B says the tenths: “4 ones divided by 10 is equal to 4 tenths.”",
    wedo_watch=["<b>Picks only Dora or only Alex:</b> “Try 4 ÷ 10 both ways. Do you get the same?”",
                "<b>2 ÷ 10 = 10 ÷ 2:</b> “Work out each side first.”"],
    stuck="Use 0.1 counters: exchange each 1 for 10 tenths and share them into 10 groups.",
    indep="Check every student's first ★ problem within 2 minutes. Ones | Tenths charts and 0.1 counters on the tables.",
    skip="Protect: the digit moves one place right with a 0 in the ones. Leave the ★★★ problems until 3 charts are correct.",
    exits=["7 ÷ 10 = 0.7 and 8 ÷ 10 = 0.8. Shows: divides by 10 both ways.", "6 ones ÷ 10 = 6 tenths = 0.6. Shows: stem, place value and the 0 placeholder."],
    show="Show 4 ones on the chart. “Divide by 10. Where do the counters go?” (Tenths: 0.4.)",
    stems="“___ ones divided by 10 is equal to ___ tenths.” “___ ÷ 10 = 0.___” “The digit moves one place to the right.”",
    support="0.1 and 1 counters, an Ones | Tenths chart, a 0 to 1 number line in tenths.")
L["warm_guide"] = warm_guide(["multiply", "decimals", "add", "money"],
                             "Read the boxes aloud. Have a multiplication chart, tenths counters, grid paper and play coins (0.25, 0.10, 0.05).")
L["learn_guide"] = gd(intro="In this lesson we will divide a 1-digit number by 10.",
                      point="1 one is 10 tenths, so sharing 1 into 10 equal groups gives 1 tenth: every 1 becomes 0.1, and the digit moves one place right.",
                      ell="Pre-teach 3 words: divide by 10, tenth, placeholder. Gesture: sweep a hand to the right for ÷ 10.",
                      student="“___ ones divided by 10 is equal to ___ tenths.” Rehearse: choral, partner, alone.",
                      tier2="0.1 counters on an Ones | Tenths chart: exchange, share, slide one column right.")

finish(L, {
    "prereq": [
        N("In this problem we divide 30 by 10.", "30 is 3 tens. Dividing by 10 moves the 3 to the ones: 3.",
          ["Say 30 as 3 tens.", "3 tens ÷ 10 = 3 ones.", "Write 3."], "Frame: “30 divided by 10 is ___.”", "3 ten rods: 3 groups of 10.",
          "Writing 300. Response: “Dividing makes it smaller.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 30}]),
        N("In this problem we find how many tenths make 1 one.", "1 one split into 10 equal parts: each part is 1 tenth, so 10 tenths = 1.",
          ["Show 1 whole.", "Split it into 10 equal parts.", "Count: 10 tenths."], "Chorus: “10 tenths make 1 one.”",
          "Shade a 10-part bar.", "Writing 1. Response: “Count the parts.”",
          stuck="Gate: if this is not secure, run the TA pre-teach with 0.1 counters.", tools=[DG(10)]),
        N("In this problem we divide 300 by 10.", "3 hundreds become 3 tens: 30. The digits move one place right.",
          ["3 is in the hundreds.", "It moves to the tens.", "Write 0 in the ones: 30."], "Frame: “300 divided by 10 is ___.”",
          "Counters on an H | T | O chart: slide right.", "Writing 3. Response: “3 hundreds move ONE place: tens.”",
          tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}]),
    ],
    "ido": [
        N("In this problem we find 1 ÷ 10.", "1 one is 10 tenths. Shared into 10 equal groups, each group gets 1 tenth: 0.1.",
          ["Exchange 1 one for 10 tenths.", "Share into 10 groups.", "1 tenth in each.", "1 ÷ 10 = 0.1."],
          "Frame: “1 one is ___ tenths.”", "Real 0.1 counters to share.", "Writing 10. Response: “Is each group bigger or smaller than 1?”",
          tools=[DG(1), NL(0.1)], say="“1 one is the same as 10 tenths.”", student="“1 ÷ 10 = 0.1.”"),
        N("In this problem we find 5 ÷ 10 with rows of tenths.", "5 ones are 50 tenths. 10 equal groups: 5 tenths each, 0.5.",
          ["5 rows: 5 ones.", "Ring 1 column: 1 group.", "Count: 5 tenths.", "5 ÷ 10 = 0.5."],
          "Point to the rows, then the ringed column.", "Cover all but the ringed column.", "Writing 50. Response: “Count the tenths in 1 group.”",
          tools=[DG(5), NL(0.5)], student="“5 ones divided by 10 is equal to 5 tenths.”"),
        N("In this problem we find 3 ÷ 10 on the chart.", "The 3 moves one place right to the tenths; 0 holds the ones: 0.3.",
          ["Write 3 in the ones.", "Move it one place right.", "Write 0 in the ones.", "Read 0.3."],
          "Gesture: sweep right. Frame: “3 ones become 3 ___.”", "Slide counters on a real chart.",
          "Writing .3 or 30. Response: “No ones: write 0. Dividing makes it smaller.”", tools=[PV(3), NL(0.3)],
          say="“The digit moves one place to the right.”"),
    ],
    "wedo": [
        N("In this problem we find 4 ÷ 10 with rows of tenths.", "4 ones = 40 tenths; 10 groups of 4 tenths: 0.4.",
          ["4 rows.", "1 column = 1 group.", "4 tenths.", "0.4."], "Partners say the stem together.", "Point to each counter in the column.",
          "Writing 40. Response: “How many in 1 group?”", tools=[DG(4)]),
        N("In this problem we find 7 ÷ 10 on the chart.", "The 7 moves to the tenths; 0 in the ones: 0.7.",
          ["Move the 7 right.", "0 in the ones.", "0.7."], "Frame: “7 ones become 7 tenths.”", "Counters on a chart.",
          "Writing 70. Response: “Dividing makes it smaller.”", tools=[PV(7)]),
        N("In this problem we decide who is correct: Dora or Alex.", "Both: sharing into 10 equal parts and moving the digit one place right give the same answer.",
          ["Try 4 ÷ 10 Dora's way: 4 tenths.", "Try it Alex's way: 0.4.", "Same answer.", "Circle c) both."],
          "Frame: “Dora is correct because ___. Alex is correct because ___.”", "Act out each way with counters.",
          "Circling one name. Response: “Test it with 4 ÷ 10.”", tools=[PV(4)]),
        N("In this problem we compare 2 ÷ 10 and 10 ÷ 2.", "Work out each side: 0.2 and 5. 0.2 &lt; 5.",
          ["2 ÷ 10 = 0.2.", "10 ÷ 2 = 5.", "0.2 is less than 5.", "Write &lt;."], "Frame: “___ is less than ___.”",
          "Write each answer under its side first.", "Writing =. Response: “Same numbers, different order. Work them out.”"),
    ],
    "youdo": [
        N("In this problem we find 6 ÷ 10 on the chart.", "The 6 moves one place right: 0.6.",
          ["Move the 6 to the tenths.", "Write 0 in the ones.", "0.6."], "Frame: “6 ones become ___ tenths.”", "Slide counters.",
          "Writing 60. Response: “Which way do the digits move?”", tell="“Follow the arrow. Write the 0.”", tools=[PV(6)]),
        N("In this problem we find 2 ÷ 10 with rows of tenths.", "2 ones = 20 tenths; 10 groups of 2 tenths: 0.2.",
          ["Count the rows: 2.", "Count the ringed column: 2 tenths.", "0.2."], "Frame: “2 ones divided by 10 is ___ tenths.”",
          "Cover all but the ringed column.", "Writing 20. Response: “Count 1 group.”", tell="“1 column is 1 group.”", tools=[DG(2)]),
        N("In this problem we complete the stem for 9 ÷ 10.", "9 ones ÷ 10 = 9 tenths = 0.9.",
          ["9 ones become 9 tenths.", "Write 0.9."], "Choral: “9 ones divided by 10 is equal to 9 tenths.”", "Chart and counters.",
          "Writing 0.09. Response: “Tenths is 1 place after the point.”", tell="“Say it first. Then write it.”", tools=[PV(9)]),
        N("In this problem we find the missing numbers.", "7 ÷ 10 = 0.7. For ? ÷ 10 = 0.8, think: 8 tenths came from 8 ones.",
          ["7 ÷ 10 = 0.7.", "0.8 is 8 tenths.", "8 ones ÷ 10 = 8 tenths.", "The box is 8."], "Frame: “___ ones divided by 10 is 8 tenths.”",
          "Put 0.8 on the chart, slide the 8 back left.", "Writing 0.08. Response: “Which number is 10 times greater than 0.8?”",
          tell="“Look out: one box is at the start.”", tools=[PV(0.8)]),
        N("In this problem we decide true or false.", "4 ÷ 10 = 0.4 true; 6 ÷ 10 = 60 false (0.6); 1 ÷ 10 = 0.1 true.",
          ["Work out each one.", "Does it match?", "Circle True or False."], "Frame: “It is false because ___.”", "Chart for each.",
          "Circling True for 60. Response: “Is 60 smaller than 6?”", tell="“Dividing makes it smaller.”", tools=[PV(6)]),
        N("In this problem we compare with &lt;, &gt; or =.", "7 ÷ 10 = 0.7 &gt; 0.3. 4 ÷ 10 = 0.4 = 0.4.",
          ["Work out each side.", "Compare the tenths.", "Write the sign."], "Frame: “0.7 is greater than 0.3.”",
          "Number line 0 to 1 in tenths.", "Writing &lt;. Response: “Which is more tenths?”", tell="“Work out both sides first.”", tools=[NL(0.7, 0.3)]),
        N("In this problem we circle all that equal 0.5.", "5 ÷ 10 = 0.5 and 5 tenths = 0.5. 50 ÷ 10 = 5 and 0.05 is 5 hundredths.",
          ["5 ÷ 10: yes.", "50 ÷ 10 = 5: no.", "5 tenths: yes.", "0.05: no."], "Frame: “___ equals 0.5.”", "Check each card on the chart.",
          "Circling 0.05. Response: “Is the 5 in the tenths?”", tell="“More than one is right.”", tools=[PV(0.5)],
          reveals="Links ÷ 10, tenths and decimals."),
        N("In this problem we add the rice, then share it into 10 bags.", "Step 1: 4 + 3 = 7 kg. Step 2: 7 ÷ 10 = 0.7 kg in each bag.",
          ["Add: 4 + 3 = 7 kg.", "Share into 10: 7 ÷ 10.", "0.7 kg each."], "Teach “equal bags” with 10 cups.",
          "Draw 10 bags. Write the total first.", "Dividing 4 or 3 only. Response: “Find all the rice first.”",
          tell="“2 steps: add, then divide.”", tools=[PV(7)], reveals="Uses ÷ 10 in a 2-step problem."),
    ],
    "exit": [
        N("In this problem we divide by 10 both ways.", "7 ÷ 10 = 0.7 and 8 ÷ 10 = 0.8.",
          ["7 ÷ 10 = 0.7.", "0.8 is 8 tenths: 8 ÷ 10."], "Read the prompt aloud once.", "Chart allowed. No other help: this is the check.",
          "Writing 70 or 0.08. Note who moves left.", tools=[PV(7)], reveals="Divides by 10 and uses the inverse."),
        N("In this problem we complete the stem for 6 ÷ 10.", "6 ones ÷ 10 = 6 tenths = 0.6.",
          ["6 tenths.", "0.6."], "Read the stem aloud once.", "Accept the stem with counters.",
          "Writing .6 (no 0). Note it: reteach the placeholder.", tools=[PV(6)], reveals="Stem, place value and the 0 placeholder."),
    ],
})

for _p in L["youdo"]:
    if _p.get("work") is True:
        _p["multistep"] = True      # multi-step: grid paper beside it (render_sheet2 reads multistep)
