"""G3 · Compare numbers to 10,000. Support block lesson (G4 W07, G5 W02).
Sources: WRM Y4 Autumn Block 1 (Place value) Step 11 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb21.py): place value counters in a
Th | H | T | O chart, the two numbers lined up digit under digit with the first different place ringed.
CCSS test formats: circle all that apply, true or false, explain why, missing digits."""
import svg
from lessons import BOX, SBOX, choices, coins_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvc_cmp, cmp_chart, says, row, tf
from defs._pic_size import paper   # picture fixes G3: counter charts big enough to count on paper

PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
NL = lambda a, b, *m: {"k": "numberline", "from": a, "to": b, "step": (b - a) // 10, "labels": "ends", "marks": list(m)}
LT, GT = "<", ">"       # answers and vocab are plain text (slides show an entity literally)

L = dict(
    id="G3_Compare_numbers_to_10000", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "counters"],
    grade="Grade 3",
    title="Compare numbers to 10,000",
    ican="I can compare numbers to 10,000 using &lt;, &gt; and =.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 11",
    student_intro="In this lesson we will compare numbers to 10,000. We start with the thousands.",
    warm4=[
        W(big("46 + 37 ="), "83", "46 + 37 = ___", "Add", "fluency", calc=True),
        W(f'Write the number.<p>3 thousands, 0 hundreds,<br>4 tens, 6 ones</p>{fr(BOX)}', "3,046",
          "Write the number: 3 thousands, 0 hundreds, 4 tens, 6 ones.", "Place value", "last week"),
        W(f'Round 47 to the nearest 10.{fr(BOX)}', "50", "Round 47 to the nearest 10.", "Rounding", "last month"),
        W(f'Find the total.{vis(coins_svg([25, 25, 10], grade="Grade 3"))}{fr(BOX + " dh")}', "60 dh",
          "Find the total: 25 dh, 25 dh and 10 dh.", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'How many hundreds are in 509?{fr(BOX + " hundreds")}', a="5", slide="How many hundreds are in 509?"),
        dict(q=f'Circle the greater number.{choices(["352", "523"])}', a="523", slide="Circle the greater number: 352 or 523"),
        dict(q=f'Circle the sign.{big("145 ◯ 129")}{choices(["&lt;", "&gt;", "="])}', a=GT, slide="Circle the sign: 145 ○ 129"),
    ],
    intro=dict(
        vocab=[("compare", "find which number is greater or less"), ("greater than (>)", "more: 5 > 3"),
               ("less than (<)", "fewer: 3 < 5")],
        svg=cmp_chart(4751, 4758, ring=3),
        rule="Line up the digits. Start with the thousands. Find the first place where the digits are different. The greater digit makes the greater number.",
        stem="___ is greater than ___ because ___ is greater than ___.",
    ),
    ido=[
        dict(prompt="Compare 2,500 and 3,400. Which is greater?", svg=paper(pvc_cmp([2500, 3400]), 46, 150),
             work=fr(f'{BOX} is greater.'), a="3,400: 3 thousands is greater than 2 thousands",
             notes="SAY: 'Start with the thousands.' Point: 2 thousands and 3 thousands. '3 thousands is greater, so 3,400 is greater. We can stop.' Write 3,400 &gt; 2,500."),
        dict(prompt="Compare 4,751 and 4,758.", svg=cmp_chart(4751, 4758, ring=3),
             work=big(f'4,751 {SBOX} 4,758'), a=f"{LT}: the thousands, hundreds and tens are the same; 1 one {LT} 8 ones",
             notes="SAY: 'Thousands: 4 and 4, the same. Hundreds: 7 and 7, the same. Tens: 5 and 5, the same.' Ring the ones: 1 and 8. '4,751 is less than 4,758.' Write &lt;: the small end points to the smaller number."),
        dict(prompt="Laith says 902 &gt; 1,650 because 9 is greater than 1. Do you agree?",
             svg=row(says("Laith", "902 > 1,650 because 9 > 1", w=300), cmp_chart(902, 1650, ring=0, cw=70, rh=56), gap=26),
             work=choices(["Agree", "Disagree"]) + big(f'902 {SBOX} 1,650'), a=f"Disagree. 902 has 0 thousands. 1,650 has 1 thousand. 902 {LT} 1,650",
             notes="ASK: 'Line the numbers up. How many thousands does 902 have?' (0.) 'And 1,650?' (1.) SAY: 'Laith compared the first digits, not the same places.' 902 &lt; 1,650."),
    ],
    wedo=[
        dict(prompt="Write &lt;, &gt; or =.", svg=paper(pvc_cmp([5718, 5518]), 46, 150), work=big(f'5,718 {SBOX} 5,518'), a=f"{GT}: 7 hundreds {GT} 5 hundreds",
             notes="Partners: A says the thousands (5 and 5, the same), B says the hundreds (7 and 5). Both say: '5,718 is greater than 5,518.'"),
        dict(prompt="Circle all the numbers that are greater than 4,500.", work=choices(["7,000", "3,960", "4,499", "985", "4,526"]),
             a="7,000 and 4,526",
             notes="ASK for each card: 'Thousands first. More than 4?' 7,000 yes. 3,960 and 985 no. 4,499 and 4,526: same thousands, look at the hundreds."),
        dict(prompt="Circle the words that make it true: 4,720 ___ 4,635", work=big("4,720 ___ 4,635") + choices(["is less than", "is greater than"]),
             a="is greater than (7 hundreds > 6 hundreds)",
             notes="Read both phrases aloud. ASK: 'Thousands?' (The same.) 'Hundreds?' (7 and 6.) Partners read the full sentence: '4,720 is greater than 4,635.'"),
        dict(prompt="Car A costs QR 4,789. Car B costs QR 4,795. Which car costs more?", svg=cmp_chart(4789, 4795, ring=2),
             work=choices(["Car A", "Car B"]), a="Car B: 9 tens is greater than 8 tens",
             notes="SAY: 'Line up the prices.' Thousands and hundreds are the same. 'Tens: 8 and 9.' Car B costs more. Partners explain: 'Car B costs more because 9 tens is greater than 8 tens.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=cmp_chart(3195, 3591, ring=1), work=big(f'3,195 {SBOX} 3,591'), a=LT),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", svg=paper(pvc_cmp([1490, 2075]), 46, 150), work=big(f'1,490 {SBOX} 2,075'), a=LT),
        dict(stars=1, prompt="Circle the greater number.", work=choices(["6,201", "6,235"]), a="6,235"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=big(f'5,100 {SBOX} 800'), a=f"{GT} (800 has 0 thousands)"),
        dict(stars=2, prompt="True or false?", work=big("4,512 &gt; 4,521") + tf(), a="False: 1 ten is less than 2 tens, so 4,512 < 4,521"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=big(f'2,500 m {SBOX} 2,060 m'), a=f"{GT} (5 hundreds {GT} 0 hundreds)"),
        dict(stars=3, prompt="Write all the digits that make it true.", work=big(f'4,632 &lt; 4,{SBOX}38') + fr(BOX + " " + BOX + " " + BOX + " " + BOX),
             a="6, 7, 8 or 9 (4,638, 4,738, 4,838, 4,938)"),
        dict(stars=3, prompt="Use each card once. Make the greatest number you can.", svg=svg.digit_cards([1, 4, 5, 7]),
             work=fr(BOX), a="7,541: the greatest digit goes in the thousands"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=big(f'3,867 {SBOX} 3,876'), a=f"{LT}: 6 tens {LT} 7 tens"),
        dict(wide=True, prompt="Which is greater: 7,050 or 7,005? Explain how you know.", work=fr(f'{BOX} is greater because') + '<div class="wline"></div>',
             a="7,050: the thousands and hundreds are the same; 5 tens is greater than 0 tens"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 11 · Compare numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1ZvoEUq3JAPtYGmHuoRtZ9pTUm87dtaCV/view"
L["guide"] = guide(
    one="To compare two numbers we line up the digits and start at the greatest place, moving right until the digits are different: “___ is greater than ___ because ___ is greater than ___.”",
    dnm="compare from the thousands, never from the ones or from the first digit you see. 902 &lt; 1,650 because 902 has 0 thousands.",
    model="Place value counters in a Th | H | T | O chart, then the two numbers lined up digit under digit, with the first different place ringed.",
    avoid="Ordering 3 or more numbers (next lesson). “The crocodile eats the bigger number” as a rule without the place value reason.",
    strands=["add", "place value", "rounding", "money"],
    checks=["509 has 5 hundreds.", "523 &gt; 352 (compare hundreds).", "145 &gt; 129 (same hundreds, compare tens)."],
    gate="if 3-digit numbers cannot be compared by place value, run the instructional assistant pre-teach: build both numbers with counters and compare column by column.",
    vocab=[("compare", "find which number is greater or less"), ("greater than (>)", "more"), ("less than (<)", "fewer")],
    words=["“Line up the digits.”", "“Start with the thousands. Are they the same?”", "“Move right to the next place.”",
           "“___ is greater than ___ because ___.”"],
    routine="Line up, start at the thousands, move right until the digits are different, say the stem, then write &lt;, &gt; or =.",
    route=["Counters: 2,500 and 3,400, the thousands decide.", "4,751 and 4,758: the same until the ones.",
           "Laith's 902 &gt; 1,650: line up the places first."],
    ido_watch=["<b>Compares the ones first:</b> “Start with the thousands.”",
               "<b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”"],
    talk="Partner A says the thousands, partner B the next place; swap until the digits are different. Both say the stem.",
    wedo_watch=["<b>4,499 circled as greater than 4,500:</b> “Same thousands. Look at the hundreds: 4 and 5.”",
                "<b>Reads the phrase backwards:</b> read the whole sentence aloud, left to right."],
    stuck="Build both numbers with place value counters, one row each, and compare column by column.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.",
    skip="Protect: line up, start at the thousands, write the sign. Leave the ★★★ missing digit and digit card problems until 3 compares are correct.",
    exits=["3,867 &lt; 3,876. Shows: compares to the tens when thousands and hundreds are the same.",
           "7,050 &gt; 7,005, with a reason. Shows: explains with place value (5 tens &gt; 0 tens)."],
    show="“Saad says 999 &gt; 1,000 because 9 is greater than 1. Is Saad right?” (No: 999 has 0 thousands.)",
    stems="“___ is greater than ___ because ___.” “If the ___ digits are the same, I look at the ___.”",
    support="Place value counters, a Th | H | T | O chart, a number line 0 to 10,000.")
L["warm_guide"] = warm_guide(["add", "place value", "rounding", "money"],
                             "Read the boxes aloud. Have base 10, a place value chart, a number line 0 to 100 and play coins (25 dh, 10 dh).")
L["learn_guide"] = gd(intro="In this lesson we will compare numbers to 10,000. We start with the thousands.",
                      point="The greatest place has the greatest value, so it decides first: 1 thousand is more than 9 hundreds.",
                      ell="Pre-teach 3 words: compare, greater than, less than. Gesture: hands wide for greater, close for less.",
                      student="“___ is greater than ___ because ___ is greater than ___.” Rehearse: choral, partner, alone.",
                      tier2="Build both numbers with counters, one row each. Compare column by column from the left.")

finish(L, {
    "prereq": [
        N("In this problem we find the hundreds in 509.", "In 509 the 5 is in the hundreds place: 5 hundreds.",
          ["Point to each digit: H, T, O.", "The 5 is in the hundreds.", "Write 5."], "Frame: “509 has ___ hundreds.”",
          "Build 509 with 5 hundred counters and 9 ones.", "Writing 9 or 50. Response: “Which digit is in the hundreds place?”", tools=[PV(509)]),
        N("In this problem we circle the greater number.", "Compare the hundreds first: 5 hundreds is more than 3 hundreds.",
          ["Look at the hundreds: 3 and 5.", "5 is greater.", "Circle 523."], "Frame: “523 is greater because ___.”",
          "Build both with counters.", "Circling 352 because of the 2 ones. Response: “Start with the hundreds.”", tools=[PV(352), PV(523)]),
        N("In this problem we circle the sign to compare 145 and 129.", "The hundreds are the same, so the tens decide: 4 tens &gt; 2 tens.",
          ["Hundreds: 1 and 1, the same.", "Tens: 4 and 2.", "Circle &gt;."], "Say: “145 is greater than 129.”",
          "Give a card: &gt; greater than, &lt; less than.", "Writing &lt; because 9 &gt; 5. Response: “Look at the tens first.”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[PV(145), PV(129)]),
    ],
    "ido": [
        N("In this problem we compare 2,500 and 3,400 with counters.", "The thousands have the greatest value, so they decide first: 3 thousands &gt; 2 thousands.",
          ["Look at the thousands: 2 and 3.", "3 thousands is greater.", "Stop: 3,400 is greater."], "Point to the thousands column as you say “thousands”.",
          "Real counters in a chart, one row each.", "Comparing the hundreds (5 &gt; 4). Response: “Start with the thousands.”",
          tools=[PV(2500), PV(3400)], say="“Start with the thousands.”", student="“3,400 is greater than 2,500 because 3 thousands is greater than 2 thousands.”"),
        N("In this problem we compare 4,751 and 4,758.", "When a place is the same we move right. The first different place decides: 1 one &lt; 8 ones.",
          ["Thousands: the same.", "Hundreds: the same.", "Tens: the same.", "Ones: 1 and 8. Write &lt;."],
          "Frame: “If the ___ digits are the same, I look at the ___.”", "Cover the places already checked with a card.",
          "Writing &gt;. Response: “Which is less, 1 or 8? The small end points to the smaller number.”",
          tools=[PV(4751), PV(4758)], student="“4,751 is less than 4,758.”"),
        N("In this problem we check Laith: 902 &gt; 1,650.", "Line up the places first. 902 has 0 thousands; 1,650 has 1 thousand, so 1,650 is greater.",
          ["Line up the ones under the ones.", "Thousands: 0 and 1.", "1,650 is greater. Circle Disagree.", "Write &lt;."],
          "Frame: “I disagree because ___.”", "Build both numbers with counters.", "Agreeing with Laith. Response: “How many thousands does 902 have?”",
          tools=[PV(902), PV(1650)], student="“I disagree. 902 has 0 thousands.”"),
    ],
    "wedo": [
        N("In this problem we compare 5,718 and 5,518 with counters.", "Same thousands, so the hundreds decide: 7 hundreds &gt; 5 hundreds.",
          ["Thousands: 5 and 5.", "Hundreds: 7 and 5.", "Write &gt;."], "Partners say the stem together.", "Count the hundred counters in each row.",
          "Writing &lt; because of the ones. Response: “The hundreds decide. Stop there.”", tools=[PV(5718), PV(5518)]),
        N("In this problem we circle all the numbers greater than 4,500.", "Compare each number with 4,500 from the thousands. More than one can be right.",
          ["7,000: 7 thousands. Yes.", "3,960 and 985: fewer thousands. No.", "4,499: 4 hundreds. No.", "4,526: 5 hundreds, 2 tens. Yes."],
          "Frame: “___ is greater than 4,500.”", "Number line 0 to 10,000: put 4,500 on it first.",
          "Circling 4,499. Response: “Same thousands. 4 hundreds or 5 hundreds?”", tools=[NL(0, 10000, 4500)]),
        N("In this problem we choose “is less than” or “is greater than”.", "Same thousands, so the hundreds decide: 7 hundreds &gt; 6 hundreds.",
          ["Thousands: 4 and 4.", "Hundreds: 7 and 6.", "Circle “is greater than”."], "Read the whole sentence aloud.",
          "Point to each word as it is read.", "Circling “is less than”. Response: “Read it: 4,720 is ___ 4,635. Is it true?”", tools=[PV(4720), PV(4635)]),
        N("In this problem we find which car costs more.", "Line up the prices. Thousands and hundreds are the same, so the tens decide: 9 tens &gt; 8 tens.",
          ["Thousands: the same.", "Hundreds: the same.", "Tens: 8 and 9.", "Circle Car B."], "Teach “costs more” = greater price. Frame: “Car B costs more because ___.”",
          "Cover the places that are the same.", "Circling Car A because 9 ones &gt; 5 ones. Response: “The tens come first.”", tools=[PV(4789), PV(4795)]),
    ],
    "youdo": [
        N("In this problem we compare 3,195 and 3,591.", "Same thousands; hundreds decide: 1 hundred &lt; 5 hundreds.",
          ["Thousands: the same.", "Hundreds: 1 and 5.", "Write &lt;."], "Frame: “3,195 is less than 3,591.”", "Use the ringed place.",
          "Writing &gt; because of the 9 tens. Response: “The hundreds come before the tens.”", tell="“Look at the ring: that place decides.”", tools=[PV(3195), PV(3591)]),
        N("In this problem we compare 1,490 and 2,075 with counters.", "The thousands decide: 1 thousand &lt; 2 thousands.",
          ["Count the thousands: 1 and 2.", "Write &lt;."], "Frame: “___ is less than ___.”", "Real counters.",
          "Writing &gt; because 4 hundreds &gt; 0 hundreds. Response: “Start with the thousands.”", tell="“Start with the thousands.”", tools=[PV(1490), PV(2075)]),
        N("In this problem we circle the greater number.", "Same thousands and hundreds; the tens decide: 3 tens &gt; 0 tens.",
          ["Thousands: 6 and 6.", "Hundreds: 2 and 2.", "Tens: 0 and 3.", "Circle 6,235."], "Frame: “6,235 is greater because ___.”",
          "Write one number under the other.", "Circling 6,201. Response: “Which has more tens?”", tell="“Move right until the digits are different.”", tools=[PV(6201), PV(6235)]),
        N("In this problem we compare 5,100 and 800.", "800 has no thousands, so 5,100 is greater.",
          ["Line up the ones.", "Thousands: 5 and 0.", "Write &gt;."], "Frame: “800 has ___ thousands.”", "Write 800 in a chart under 5,100.",
          "Writing &lt; because 8 &gt; 5. Response: “Line up the places. Does 800 have thousands?”", tell="“Look out: 800 has fewer digits.”", tools=[PV(5100), PV(800)]),
        N("In this problem we decide true or false: 4,512 &gt; 4,521.", "Same thousands and hundreds; 1 ten &lt; 2 tens, so it is false.",
          ["Thousands: the same.", "Hundreds: the same.", "Tens: 1 and 2.", "Circle False."], "Frame: “It is false because ___.”",
          "Write one number under the other.", "Circling True because 2 ones &gt; 1 one. Response: “The tens come first.”", tell="“Check the sign. Is it true?”", tools=[PV(4512), PV(4521)]),
        N("In this problem we compare 2,500 m and 2,060 m.", "Same units, so compare the numbers: 5 hundreds &gt; 0 hundreds.",
          ["Thousands: the same.", "Hundreds: 5 and 0.", "Write &gt;."], "Frame: “2,500 m is greater than 2,060 m.”", "Number line 2,000 to 3,000.",
          "Writing &lt; because 6 &gt; 5. Response: “Hundreds first.”", tell="“Both are meters. Compare the numbers.”", tools=[NL(2000, 3000, 2500, 2060)]),
        N("In this problem we write all the digits that make 4,632 &lt; 4,_38 true.", "Same thousands; the hundreds digit must be 6 or more. With 6: 4,638 &gt; 4,632 too.",
          ["Try 6: 4,638 &gt; 4,632. Yes.", "Try 5: 4,538 &lt; 4,632. No.", "So 6, 7, 8, 9.", "Write each digit in a box."],
          "Frame: “___ works because ___.”", "Try each digit card 0 to 9 in the box.", "Writing only 7, 8, 9. Response: “Try 6. Compare 4,638 and 4,632.”",
          tell="“Try the digits one by one.”", tools=[PV(4638)], reveals="Reasons about place value with a missing digit."),
        N("In this problem we make the greatest number with 1, 4, 5 and 7.", "The greatest digit goes in the greatest place: 7,541.",
          ["Put 7 in the thousands.", "Then 5 in the hundreds.", "Then 4, then 1.", "Write 7,541."], "Frame: “The greatest digit goes in the ___.”",
          "Move real digit cards on a chart.", "Writing 1,457 (smallest). Response: “Greatest: which digit goes first?”",
          tell="“Use each card once.”", tools=[PV(7541)], reveals="Knows the thousands has the greatest value."),
    ],
    "exit": [
        N("In this problem we compare 3,867 and 3,876.", "Same thousands and hundreds; the tens decide: 6 tens &lt; 7 tens.",
          ["Thousands and hundreds: the same.", "Tens: 6 and 7.", "Write &lt;."], "Read the prompt aloud once.",
          "Place value chart allowed. No other help: this is the check.", "Writing &gt; because 7 ones &gt; 6 ones. Note who compares the ones first.",
          tools=[PV(3867), PV(3876)], reveals="Compares from the greatest place."),
        N("In this problem we explain which is greater: 7,050 or 7,005.", "Same thousands and hundreds; 5 tens &gt; 0 tens, so 7,050 is greater.",
          ["Thousands: the same.", "Hundreds: the same.", "Tens: 5 and 0.", "Write the reason."], "Frame: “___ is greater because ___.”",
          "Accept the frame and one short reason.", "Saying they are equal (same digits). Note it: reteach with counters.",
          tools=[PV(7050), PV(7005)], reveals="Explains with place value."),
    ],
})

# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
_SUP = {
    "prereq": [
        S(["Build 509 with place value counters: 5 hundreds, 0 tens, 9 ones.", "Count the hundred counters: 5."], ["Draw an H T O chart.", "Write 5, 0, 9 in the columns.", "Ring the H column."],
          "“The 5 is in the hundreds place. It means 5 hundreds.”", "Say the number with its places: 5 hundreds, 0 tens, 9 ones.", [PV(509)]),
        S(["Build 352 and 523 with counters, one row each.", "Compare the hundreds first: 3 and 5.", "5 hundreds is more: 523."], ["Write 352 above 523 in an H T O chart.", "Ring the hundreds: 3 and 5."],
          "“Start with the hundreds. 5 hundreds is more than 3 hundreds.”", "Put both numbers on a 0 to 1,000 number line.", [CMP(352, 523)]),
        S(["Build 145 and 129 with counters.", "Hundreds: 1 and 1, the same.", "Tens: 4 and 2. 145 has more."], ["Write 145 above 129.", "Ring the first place that is different: the tens."],
          "“The hundreds are the same, so the tens decide.”", "The open side of the sign faces the greater number.", [CMP(145, 129)]),
    ],
    "ido": [
        S(["Build 2,500 and 3,400 with thousand and hundred counters.", "Count the thousands: 2 and 3.", "3 thousands is more. Stop."], ["Draw a Th H T O chart.", "Write both numbers, one under the other.", "Ring the thousands."],
          "“The thousands have the greatest value. They decide first.”", "Put 2,500 and 3,400 on a 0 to 10,000 number line.", [CMP(2500, 3400), PV(3400)]),
        S(["Build 4,751 and 4,758 with counters, one row each.", "Check each place from the left: the same, the same, the same.", "Ones: 1 and 8. 4,758 is greater."], ["Write the numbers digit under digit.", "Cover each place that is the same.", "Ring the ones: 1 and 8."],
          "“When a place is the same, move right to the next place.”", "Count on from 4,751 to 4,758 on a number line.", [CMP(4751, 4758)]),
        S(["Build 902 and 1,650 with counters.", "902 has no thousand counters. 1,650 has 1.", "1,650 is greater."], ["Write both numbers in a Th H T O chart, ones under ones.", "902 has an empty Th box: 0 thousands."],
          "“Line up the places first. 902 has 0 thousands.”", "Ask: which is more, 1 thousand or 9 hundreds?", [CMP(902, 1650), PV(902)]),
    ],
    "wedo": [
        S(["Build 5,718 and 5,518 with counters.", "Thousands: 5 and 5, the same.", "Hundreds: 7 and 5. 5,718 is greater."], ["Write the numbers digit under digit.", "Ring the hundreds."],
          "“The thousands are the same, so the hundreds decide.”", "Partners: one says the thousands, one says the hundreds.", [CMP(5718, 5518)]),
        S(["Put each number card on a 0 to 10,000 floor line.", "Stand at 4,500.", "Cards after 4,500 are greater: 7,000 and 4,526."], ["Draw a number line 0 to 10,000.", "Mark 4,500.", "Mark each number. Circle the ones to the right."],
          "“Compare each number with 4,500, starting with the thousands.”", "Sort the cards first: fewer than 4 thousands, 4 thousands, more.", [NL(0, 10000, 4500, 7000, 3960, 4499, 985, 4526)]),
        S(["Build 4,720 and 4,635 with counters.", "Thousands: the same.", "Hundreds: 7 and 6. 4,720 is greater."], ["Write the numbers digit under digit.", "Ring the hundreds."],
          "“Read the full sentence. Is it true?”", "Use a > card and a < card to try both.", [CMP(4720, 4635)]),
        S(["Write each price on a card.", "Line up the cards, digit under digit.", "Thousands and hundreds are the same. Tens: 8 and 9."], ["Draw a Th H T O chart with both prices.", "Cover the same places.", "Ring the tens."],
          "“Car B costs more because 9 tens is greater than 8 tens.”", "Count on from 4,789 to 4,795 on a number line.", [CMP(4789, 4795)]),
    ],
    "youdo": [
        S(["Build 3,195 and 3,591 with counters.", "Thousands: the same.", "Hundreds: 1 and 5. 3,591 is greater."], ["Look at the ringed place: the hundreds.", "1 hundred is less than 5 hundreds."],
          "“The ring shows the place that decides.”", "Say: 3,195 is less than 3,591.", [CMP(3195, 3591)]),
        S(["Build 1,490 and 2,075 with counters.", "Count the thousand counters: 1 and 2.", "2,075 is greater. Stop."], ["Draw a number line 1,000 to 3,000.", "Mark 1,490 and 2,075.", "The number on the left is less."],
          "“Start with the thousands: 1 thousand is less than 2 thousands.”", "Do not look at the hundreds: the thousands already decide.", [CMP(1490, 2075)]),
        S(["Write 6,201 and 6,235 on cards, one under the other.", "Thousands and hundreds are the same.", "Tens: 0 and 3. 6,235 is greater."], ["Draw a Th H T O chart.", "Ring the tens."],
          "“Move right until the digits are different.”", "Count on from 6,201 to 6,235 in tens.", [CMP(6201, 6235)]),
        S(["Build 5,100 and 800 with counters.", "800 has no thousand counters.", "5,100 is greater."], ["Write 800 under 5,100, ones under ones.", "The Th box for 800 is empty: 0."],
          "“800 has fewer digits. It has 0 thousands.”", "Put both on a 0 to 10,000 number line.", [CMP(5100, 800)]),
        S(["Build 4,512 and 4,521 with counters.", "Thousands and hundreds: the same.", "Tens: 1 and 2. 4,512 is less, so the sign is wrong."], ["Write the numbers digit under digit.", "Ring the tens.", "Is 4,512 greater? No: False."],
          "“Check the sign. Does it point the right way?”", "Read the sentence aloud: 4,512 is greater than 4,521. Is it true?", [CMP(4512, 4521)]),
        S(["Measure 2,500 m and 2,060 m on a long number line.", "Thousands: the same.", "Hundreds: 5 and 0. 2,500 m is longer."], ["Draw a number line 2,000 to 3,000.", "Mark 2,060 and 2,500."],
          "“Both are meters, so compare the numbers.”", "Ask: which is farther from 2,000?", [NL(2000, 3000, 2500, 2060)]),
        S(["Put a digit card 0 to 9 in the hundreds box.", "Read the number. Is it greater than 4,632?", "Keep the cards that make it true: 6, 7, 8, 9."], ["Write 4,632 and 4,_38 digit under digit.", "Try 6: 4,638. Try 5: 4,538.", "List the digits that work."],
          "“The thousands are the same, so the hundreds digit decides.”", "Try 5, 6 and 7 first. Then the rest.", [CMP(4632, 4638), PV(4638)]),
        S(["Put digit cards 1, 4, 5, 7 on a Th H T O chart.", "Put the greatest card, 7, in the thousands.", "Then 5, then 4, then 1: 7,541."], ["Draw 4 boxes: Th H T O.", "Write the digits from greatest to least."],
          "“The greatest digit goes in the greatest place.”", "Make 2 numbers and compare them: 7,541 and 1,457.", [PV(7541)]),
    ],
    "exit": [
        S(["Build 3,867 and 3,876 with counters.", "Thousands and hundreds: the same.", "Tens: 6 and 7."], ["Write the numbers digit under digit.", "Ring the tens."],
          "“Move right until the digits are different.”", "Exit ticket: support only after the student tries alone.", [CMP(3867, 3876)]),
        S(["Build 7,050 and 7,005 with counters.", "Thousands and hundreds: the same.", "Tens: 5 and 0. 7,050 is greater."], ["Write the numbers in a Th H T O chart.", "Ring the tens."],
          "“The digits are the same, but in different places.”", "Exit ticket: support only after the student tries alone.", [CMP(7050, 7005)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _gd0(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd0(intro="In this box we add 46 + 37.", steps=["Add the tens: 40 + 30 = 70.", "Add the ones: 6 + 7 = 13.", "70 + 13 = 83."],
         point="We add tens and ones. 13 ones is 1 ten and 3 ones, so the answer is 83.", ell="Frame: “46 + 37 = ___.”", tier2="Give base 10 blocks.",
         watch="Writing 713 (6 + 7 = 13 written whole). Response: “13 ones is 1 ten and 3 ones.”", tools=[{"k": "column", "op": "+", "a": 46, "b": 37}],
         support=dict(concrete=["Build 46 and 37 with tens and ones.", "Put the ones together: 13. Exchange 10 ones for 1 ten.", "Count: 8 tens and 3 ones."],
                      visual=["Draw a number line.", "Jump from 46 by 30 to 76.", "Jump 7 more to 83."], say="“10 ones make 1 ten.”", ideas="Make 46 + 4 = 50 first, then add 33.",
                      tools=[{"k": "numberline", "from": 40, "to": 90, "step": 10, "open": True, "jumps": [[46, 76, "+30"], [76, 83, "+7"]]}])),
    _gd0(intro="In this box we write a number from its places.", steps=["3 thousands: write 3.", "0 hundreds: write 0.", "4 tens: write 4. 6 ones: write 6.", "Write 3,046."],
         point="Each digit tells how many in its place. 0 hundreds still needs a 0, so the other digits stay in place.", ell="Frame: “The number is ___.”", tier2="Give a place value chart.",
         watch="Writing 346 (no 0 for the hundreds). Response: “0 hundreds: write a 0 so the 3 stays in the thousands.”", tools=[PV(3046)],
         support=dict(concrete=["Put 3 thousand counters, 0 hundred counters, 4 ten counters, 6 one counters on a chart.", "Write the count under each column."],
                      visual=["Draw a Th H T O chart.", "Write 3, 0, 4, 6."], say="“An empty place gets a 0.”", ideas="Read it aloud: three thousand forty-six.", tools=[PV(3046)])),
    _gd0(intro="In this box we round 47 to the nearest 10.", steps=["47 is between 40 and 50.", "The ones digit is 7: 5 or more.", "47 rounds to 50."],
         point="47 is closer to 50 than to 40, so it rounds to 50.", ell="Frame: “47 rounds to ___.”", tier2="Give a 40 to 50 number line.",
         watch="Writing 40 (reads the tens). Response: “Is 47 closer to 40 or 50?”", tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [47]}],
         support=dict(concrete=["Walk a floor line from 40 to 50.", "Stand on 47.", "Count the steps to 40 (7) and to 50 (3)."],
                      visual=["Draw a line 40 to 50 with 45 in the middle.", "Mark 47. It is after 45."], say="“Fewer steps means closer.”", ideas="Use the hundred square: find 47 in its row.",
                      tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [47]}])),
    _gd0(intro="In this box we find the total of the coins.", steps=["25 dh + 25 dh = 50 dh.", "50 dh + 10 dh = 60 dh.", "Write 60 dh."],
         point="Add the biggest coins first, then count on.", ell="Frame: “The total is ___ dh.”", tier2="Give play coins: 2 × 25 dh and 10 dh.",
         watch="Writing 3 (counting coins). Response: “Count the value on each coin.”", tools=[{"k": "coins", "coins": [25, 25, 10], "grade": "Grade 2", "total": False}],
         support=dict(concrete=["Put down 2 coins of 25 dh and 1 coin of 10 dh.", "Count on: 25, 50, 60."],
                      visual=["Draw the 3 coins.", "Write the running total under each coin: 25, 50, 60."], say="“2 coins of 25 dh make 50 dh.”", ideas="Count in 5s to check: 12 fives is 60.",
                      tools=[{"k": "coins", "coins": [25, 25, 10], "grade": "Grade 2", "total": False}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Comparing 4-digit numbers is Grade 4 (4.NBT.A.2)."
