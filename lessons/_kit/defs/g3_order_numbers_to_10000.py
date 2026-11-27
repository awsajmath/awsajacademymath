"""G3 · Order numbers to 10,000. Support block lesson (G4 W07).
Sources: WRM Y4 Autumn Block 1 (Place value) Step 12 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn (defs/_yb21.py): place value counters in a
Th | H | T | O chart, number cards to order, the numbers lined up digit under digit, a plain table of distances.
CCSS test formats: multiple choice, true or false, explain why."""
import svg
from lessons import BOX, choices, coins_svg
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvc_cmp, pvd, digits, cards, says, row, col, tf, T, INK

PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": n}
NL = lambda a, b, *m: {"k": "numberline", "from": a, "to": b, "step": (b - a) // 10, "labels": "ends", "marks": list(m)}
LT, GT = "&lt;", "&gt;"
C4 = ["Th", "H", "T", "O"]
UP = lambda n: fr(f" {LT} ".join([BOX] * n))           # smallest to greatest
DOWN = lambda n: fr(f" {GT} ".join([BOX] * n))         # greatest to smallest


def lined(*nums, cw=70, rh=54, fs=34):
    """the numbers lined up digit under digit in a Th | H | T | O chart."""
    return pvd(C4, [digits(C4, n) for n in nums], cw=cw, rh=rh, fs=fs)


def table(rows, head=("Name", "Distance"), w1=170, w2=190, rh=50, fs=26):
    b = ""
    for i, (a, v) in enumerate([head] + list(rows)):
        y = 4 + i * rh
        fill = "#fdeebd" if i == 0 else "white"
        b += (f'<rect x="4" y="{y}" width="{w1}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              f'<rect x="{4 + w1}" y="{y}" width="{w2}" height="{rh}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
              + T(4 + w1 / 2, y + rh / 2 + 9, a, fs) + T(4 + w1 + w2 / 2, y + rh / 2 + 9, v, fs))
    return svg._svg(8 + w1 + w2, 8 + (len(rows) + 1) * rh, b)


RUN = [("Noor", "5,570 m"), ("Ali", "1,138 m"), ("Sara", "3,511 m"), ("Omar", "1,150 m")]

L = dict(
    id="G3_Order_numbers_to_10000", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "counters"],
    grade="Grade 3",
    title="Order numbers to 10,000",
    ican="I can order numbers to 10,000 from smallest to greatest and from greatest to smallest.",
    ccss="4.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 1 · Step 12",
    student_intro="In this lesson we will order numbers to 10,000. We compare them by place value, starting with the thousands.",
    warm4=[
        W(big("72 − 38 ="), "34", "72 − 38 = ___", "Subtract", "fluency", calc=True),
        W(f'Circle the greater number.{choices(["4,099", "4,109"])}', "4,109", "Circle the greater number: 4,099 or 4,109",
          "Compare", "last week"),
        W(f'Find 100 more than 2,950.{fr(BOX)}', "3,050", "Find 100 more than 2,950.", "Place value", "last month"),
        W(f'Find the total.{vis(coins_svg([50, 10, 10, 5], grade="Grade 3"))}{fr(BOX + " dh")}', "75 dh",
          "Find the total: 50 dh, 10 dh, 10 dh and 5 dh. ___ dh", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Circle the greater number.{choices(["2,540", "2,600"])}', a="2,600", slide="Circle the greater number: 2,540 or 2,600"),
        dict(q=f'Circle the sign.{big("178 ◯ 175")}{choices([LT, GT, "="])}', a=GT, slide="Circle the sign: 178 ○ 175"),
        dict(q=f'Circle the smallest number.{choices(["625", "1,400", "4,000"])}', a="625", slide="Circle the smallest number: 625, 1,400, 4,000"),
    ],
    intro=dict(
        vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest first, then greater"),
               ("descending", "greatest first, then smaller")],
        svg=row(lined("2,600", "2,540", "2,595"), cards(["2,540", "2,595", "2,600"], w=110, fs=28), gap=30),
        rule="Line up the digits. Compare from the thousands. Find the smallest and the greatest first. Ascending: smallest first. Descending: greatest first.",
        stem="___ is the smallest because ___. ___ is the greatest because ___.",
    ),
    ido=[
        dict(prompt="Order the numbers from smallest to greatest.", svg=pvc_cmp([3150, 2400, 3105], names=["A", "B", "C"]),
             work=UP(3), a="2,400 &lt; 3,105 &lt; 3,150",
             notes="SAY: 'Thousands first.' B has 2 thousands: the smallest. A and C both have 3 thousands. 'Hundreds: 1 and 1. Tens: 5 and 0.' C is smaller than A. Write 2,400, 3,105, 3,150."),
        dict(prompt="Order the numbers from greatest to smallest.", svg=lined("2,600", "2,540", "2,595", cw=96, rh=64, fs=40),
             work=DOWN(3), a="2,600 &gt; 2,595 &gt; 2,540",
             notes="SAY: 'Descending: greatest first.' Line up. Thousands are all 2. Hundreds: 6, 5, 5. 2,600 is the greatest. 2,540 and 2,595: tens 4 and 9. Write 2,600, 2,595, 2,540."),
        dict(prompt="Jack says 982 is greater than 2,340 because 9 is greater than 2. Do you agree?",
             svg=row(says("Jack", "982 > 2,340 because 9 > 2", w=290), lined("982", "2,340"), gap=26),
             work=choices(["Agree", "Disagree"]), a="Disagree. 982 has 0 thousands. 2,340 has 2 thousands, so 2,340 is greater.",
             notes="ASK: 'Line them up. How many thousands in 982?' (0.) SAY: 'Jack compared the first digits, not the same places. Thousands first.'"),
    ],
    wedo=[
        dict(prompt="Circle the greatest number.", work=choices(["1,700", "3,803", "7,500", "5,270"]), a="7,500",
             notes="Partners say the thousands of each card: 1, 3, 7, 5. 'The most thousands: 7. 7,500 is the greatest.'"),
        dict(prompt="Circle the smallest number.", work=choices(["2,372", "2,400", "2,089", "2,103"]), a="2,089",
             notes="ASK: 'Thousands?' (All 2.) 'Hundreds?' (3, 4, 0, 1.) 'The fewest hundreds: 0. 2,089 is the smallest.'"),
        dict(prompt="The table shows how far 4 children ran. Who ran the shortest distance?", svg=table(RUN),
             work=choices(["Noor", "Ali", "Sara", "Omar"]), a="Ali (1,138 m)",
             notes="ASK: 'Shortest means the smallest number.' Ali and Omar have 1 thousand. 'Hundreds: 1 and 1. Tens: 3 and 5.' Ali ran the shortest distance."),
        dict(prompt="Order the numbers from smallest to greatest.", svg=cards(["2,600", "1,750", "1,780", "2,304"]),
             work=UP(4), a="1,750 &lt; 1,780 &lt; 2,304 &lt; 2,600",
             notes="Partners: A finds the smallest, B the next, then swap. 1 thousand: 1,750 and 1,780 (tens 5 and 8). 2 thousands: 2,304 and 2,600."),
    ],
    youdo=[
        dict(stars=1, prompt="Order the numbers from smallest to greatest.", svg=pvc_cmp([1230, 3020, 2130], names=["A", "B", "C"]),
             work=UP(3), a="1,230 &lt; 2,130 &lt; 3,020"),
        dict(stars=1, prompt="Circle the greatest number.", work=choices(["4,326", "4,632", "4,263"]), a="4,632"),
        dict(stars=1, prompt="Circle the smallest number.", work=choices(["6,180", "6,175", "6,190", "6,241"]), a="6,175"),
        dict(stars=2, prompt="Order the numbers from greatest to smallest.", svg=cards(["728", "8,200", "1,322", "8,079"]),
             work=DOWN(4), a="8,200 &gt; 8,079 &gt; 1,322 &gt; 728"),
        dict(stars=2, prompt="True or false? The numbers are in order from smallest to greatest.", svg=cards(["3,099", "3,190", "3,109"]),
             work=tf(), a="False: 3,190 is greater than 3,109. The order is 3,099, 3,109, 3,190."),
        dict(stars=2, prompt="Order the masses from lightest to heaviest.", svg=cards(["1,250 g", "1,025 g", "1,520 g"], w=130),
             work=UP(3), a="1,025 g &lt; 1,250 g &lt; 1,520 g"),
        dict(stars=3, wide=True, prompt="The numbers are in order from smallest to greatest. Write a digit in each box.",
             work=big(f'3,{BOX}25 {LT} 3,76{BOX} {LT} 3,{BOX}58'), a="Many answers, for example 3,525 &lt; 3,760 &lt; 3,858"),
        dict(stars=3, prompt="Use each card once. Make the smallest 4-digit number.", svg=svg.digit_cards([2, 0, 6, 9]),
             work=fr(BOX), a="2,069: 0 cannot go in the thousands, so 2 goes first, then 0"),
    ],
    exit=[
        dict(wide=True, prompt="Order the numbers from smallest to greatest.", svg=cards(["5,407", "4,750", "5,074"]),
             work=UP(3), a="4,750 &lt; 5,074 &lt; 5,407"),
        dict(wide=True, prompt="Circle the greatest number. Explain how you know.", work=choices(["9,099", "9,909", "9,990"]) + '<div class="wline"></div>',
             a="9,990: the thousands are the same; 9 hundreds, then 9 tens is the most"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 12 · Order numbers to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1qI-XHkLJt8tPLiQoZ-tSgFFWUtSjgObD/view"
L["guide"] = guide(
    one="To order numbers we compare them by place value from the thousands, find the smallest and the greatest, and write them ascending (smallest first) or descending (greatest first): “___ is the smallest because ___.”",
    dnm="say the direction before ordering (ascending or descending), and compare the same places: 982 &lt; 2,340 because 982 has 0 thousands.",
    model="Place value counters in a Th | H | T | O chart, then number cards and the numbers lined up digit under digit.",
    avoid="Judging by the first digit alone. Leaving “ascending” and “descending” undefined.",
    strands=["subtract", "compare", "place value", "money"],
    checks=["2,600 &gt; 2,540.", "178 &gt; 175.", "625 is the smallest of 625, 1,400, 4,000."],
    gate="if comparing two numbers is not secure, run the TA pre-teach: compare two numbers with counters, column by column.",
    vocab=[("order", "put numbers in a line by size"), ("ascending", "smallest first"), ("descending", "greatest first")],
    words=["“Smallest first or greatest first?”", "“Line up the digits. Thousands first.”", "“Same thousands? Look at the hundreds.”",
           "“___ is the smallest because ___.”"],
    routine="Say the direction, line up the digits, find the smallest and greatest, order the rest, check it reads up or down.",
    route=["Counters: 2,400, 3,105, 3,150 (thousands, then tens).", "Cards: greatest first, 2,600, 2,595, 2,540.",
           "Jack's 982 &gt; 2,340: line up the places first."],
    ido_watch=["<b>Orders by the first digit:</b> “Line up the ones. How many thousands?”",
               "<b>Wrong direction:</b> “Ascending: smallest first. Say it before you start.”"],
    talk="Partner A finds the smallest, partner B the next; swap. Both read the order aloud.",
    wedo_watch=["<b>Shortest = greatest:</b> “Shortest distance is the smallest number.”",
                "<b>1,750 and 1,780 swapped:</b> “Same thousands and hundreds. Look at the tens.”"],
    stuck="Write the numbers on cards, one under the other in a place value chart, and move the cards.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts, counters and number cards on the tables.",
    skip="Protect: line up, thousands first, write the order. Leave the ★★★ missing digits and digit cards until 3 orders are correct.",
    exits=["4,750, 5,074, 5,407. Shows: orders 3 numbers by place value.", "9,990, with a reason. Shows: explains with the hundreds and tens."],
    show="“Ali orders 4,060, 4,600, 4,006 from smallest: 4,060, 4,006, 4,600. Is Ali right?” (No: 4,006 is the smallest.)",
    stems="“___ is the smallest because ___.” “___ is greater than ___, so it goes ___.”",
    support="Place value counters, a Th | H | T | O chart, number cards, a number line 0 to 10,000.")
L["warm_guide"] = warm_guide(["subtract", "compare", "place value", "money"],
                             "Read the boxes aloud. Have base 10, a place value chart and play coins (50 dh, 10 dh, 5 dh).")
L["learn_guide"] = gd(intro="In this lesson we will order numbers to 10,000.",
                      point="Ordering is comparing again and again. The thousands have the greatest value, so they decide first.",
                      ell="Pre-teach 3 words: order, ascending, descending. Gesture: hand going up stairs for ascending, down for descending.",
                      student="“___ is the smallest because ___.” Rehearse: choral, partner, alone.",
                      tier2="Write each number on a card. Line the cards up in a place value chart and move them into order.")

finish(L, {
    "prereq": [
        N("In this problem we circle the greater number.", "Same thousands; 6 hundreds &gt; 5 hundreds.",
          ["Thousands: 2 and 2.", "Hundreds: 5 and 6.", "Circle 2,600."], "Frame: “2,600 is greater because ___.”",
          "Build both with counters.", "Circling 2,540 (more digits that are not 0). Response: “Hundreds: 5 or 6?”", tools=[PV(2540), PV(2600)]),
        N("In this problem we circle the sign to compare 178 and 175.", "Same hundreds and tens; 8 ones &gt; 5 ones.",
          ["Hundreds and tens: the same.", "Ones: 8 and 5.", "Circle &gt;."], "Say: “178 is greater than 175.”",
          "Give a card: &gt; greater than, &lt; less than.", "Circling &lt;. Response: “The open side faces the greater number.”", tools=[PV(178), PV(175)]),
        N("In this problem we circle the smallest number.", "625 has 0 thousands, so it is the smallest.",
          ["Line up the ones.", "625 has no thousands.", "Circle 625."], "Frame: “625 is the smallest because ___.”",
          "Number line 0 to 5,000.", "Circling 4,000 (it has zeros). Response: “Zeros are not small: count the thousands.”",
          stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[NL(0, 5000, 625, 1400, 4000)]),
    ],
    "ido": [
        N("In this problem we order 3 numbers from smallest to greatest with counters.", "Thousands decide first: 2 thousands is the smallest. Then 3,105 and 3,150: the tens decide.",
          ["Thousands: 3, 2, 3. B is the smallest.", "A and C: hundreds the same.", "Tens: 5 and 0. C is smaller.", "Write 2,400, 3,105, 3,150."],
          "Point up the stairs: smallest first.", "Real counters, one row each.", "Ordering 3,150 before 3,105. Response: “Look at the tens: 5 or 0?”",
          tools=[PV(3150), PV(2400), PV(3105)], say="“Smallest first. Thousands first.”", student="“2,400 is the smallest because it has 2 thousands.”"),
        N("In this problem we order 3 numbers from greatest to smallest.", "Descending: greatest first. Same thousands, so the hundreds and then the tens decide.",
          ["Thousands: all 2.", "Hundreds: 6, 5, 5. 2,600 is the greatest.", "Tens: 4 and 9. 2,595 next.", "Write 2,600, 2,595, 2,540."],
          "Gesture: down the stairs. Frame: “___ is the greatest because ___.”", "Move the number cards.",
          "Writing smallest first. Response: “Descending: greatest first.”", tools=[PV(2600), PV(2595), PV(2540)]),
        N("In this problem we check Jack: 982 &gt; 2,340.", "Line up the places. 982 has 0 thousands, so it is less than 2,340.",
          ["Line up the ones.", "Thousands: 0 and 2.", "2,340 is greater.", "Circle Disagree."], "Frame: “I disagree because ___.”",
          "Build both with counters.", "Agreeing with Jack. Response: “How many thousands does 982 have?”", tools=[PV(982), PV(2340)],
          student="“I disagree. 982 has 0 thousands.”"),
    ],
    "wedo": [
        N("In this problem we circle the greatest number.", "The most thousands is the greatest: 7 thousands.",
          ["Say the thousands: 1, 3, 7, 5.", "7 is the most.", "Circle 7,500."], "Partners say the thousands of each card.",
          "Number line 0 to 10,000.", "Circling 5,270 (longest-looking). Response: “Thousands: which is the most?”", tools=[NL(0, 10000, 1700, 3803, 7500, 5270)]),
        N("In this problem we circle the smallest number.", "Same thousands, so the hundreds decide: 0 hundreds is the fewest.",
          ["Thousands: all 2.", "Hundreds: 3, 4, 0, 1.", "Circle 2,089."], "Frame: “2,089 is the smallest because ___.”",
          "Write the 4 numbers lined up.", "Circling 2,400 or 2,103. Response: “Which has the fewest hundreds?”", tools=[PV(2089)]),
        N("In this problem we find who ran the shortest distance.", "Shortest means the smallest number. Ali and Omar have 1 thousand; the tens decide: 3 &lt; 5.",
          ["Shortest = smallest.", "Thousands: 5, 1, 3, 1.", "Ali and Omar: tens 3 and 5.", "Circle Ali."], "Teach “shortest” with 2 strips of paper.",
          "Line up the 2 numbers with 1 thousand.", "Circling Noor (longest). Response: “Shortest: smallest or greatest?”", tools=[PV(1138), PV(1150)]),
        N("In this problem we order 4 numbers from smallest to greatest.", "Group by thousands first, then order inside each group.",
          ["1 thousand: 1,750 and 1,780.", "Tens: 5 then 8.", "2 thousands: 2,304 then 2,600.", "Write all 4."],
          "Frame: “___ is the smallest because ___.”", "Cross out each card once it is written.",
          "Missing a number. Response: “Count: 4 cards, 4 boxes.”", tools=[NL(1000, 3000, 2600, 1750, 1780, 2304)]),
    ],
    "youdo": [
        N("In this problem we order 3 numbers with counters.", "The thousands are all different, so they decide: 1, 2, 3.",
          ["Count the thousands: 1, 3, 2.", "Write 1,230, then 2,130, then 3,020."], "Frame: “___ is the smallest.”", "Real counters.",
          "Ordering by the ones. Response: “Thousands first.”", tell="“Count the thousand counters first.”", tools=[PV(1230), PV(2130), PV(3020)]),
        N("In this problem we circle the greatest number.", "Same thousands; the hundreds decide: 6 is the most.",
          ["Thousands: all 4.", "Hundreds: 3, 6, 2.", "Circle 4,632."], "Frame: “4,632 is the greatest because ___.”", "Line up the 3 numbers.",
          "Circling 4,326. Response: “Hundreds: which is the most?”", tell="“Same thousands? Look at the hundreds.”", tools=[PV(4632)]),
        N("In this problem we circle the smallest number.", "Same thousands and hundreds for 3 cards; the tens decide: 7 is the fewest.",
          ["Thousands: all 6.", "Hundreds: 1, 1, 1, 2.", "Tens: 8, 7, 9.", "Circle 6,175."], "Frame: “6,175 is the smallest because ___.”",
          "Cover the 6,241 card first.", "Circling 6,180 (0 ones). Response: “Tens first, before the ones.”", tell="“Move right until the digits are different.”", tools=[PV(6175)]),
        N("In this problem we order 4 numbers from greatest to smallest.", "Greatest first. 728 has 0 thousands, so it is last. 8,200 and 8,079: hundreds decide.",
          ["8 thousands: 8,200 then 8,079.", "Then 1,322.", "Then 728.", "Write all 4."], "Frame: “___ is the greatest because ___.”",
          "Move number cards.", "Putting 728 first (7 is big). Response: “How many thousands does 728 have?”", tell="“Greatest first. Look out for 728.”", tools=[PV(8200), PV(8079)]),
        N("In this problem we decide true or false: are the numbers in order?", "3,190 has 9 tens; 3,109 has 0 tens. So 3,190 is greater than 3,109: false.",
          ["Compare each pair.", "3,099 &lt; 3,190. Yes.", "3,190 &lt; 3,109? No.", "Circle False."], "Frame: “It is false because ___.”",
          "Line up the 3 numbers.", "Circling True. Response: “Compare 3,190 and 3,109: tens.”", tell="“Check every pair.”", tools=[PV(3190), PV(3109)]),
        N("In this problem we order masses from lightest to heaviest.", "Lightest = smallest number. Same thousands; hundreds decide: 0, 2, 5.",
          ["Lightest first.", "Hundreds: 2, 0, 5.", "Write 1,025 g, 1,250 g, 1,520 g."], "Teach “lightest” and “heaviest” with 2 bags.",
          "Line up the 3 numbers.", "Putting heaviest first. Response: “Lightest: smallest first.”", tell="“Lightest first.”", tools=[PV(1025), PV(1250), PV(1520)]),
        N("In this problem we write missing digits so the numbers are in order.", "Same thousands. The hundreds of the first must be 7 or less; the last must be 7 or more.",
          ["First: hundreds 7 or less, for example 5.", "Middle: any ones digit, for example 0.", "Last: hundreds 7 or more, for example 8.", "Check each pair."],
          "Frame: “___ works because ___.”", "Give digit cards to try.", "Writing digits that break the order. Response: “Check each pair with &lt;.”",
          tell="“There are many answers. Check each pair.”", tools=[PV(3525)], reveals="Reasons about place value with missing digits."),
        N("In this problem we make the smallest 4-digit number with 2, 0, 6, 9.", "Smallest digit first, but 0 cannot be in the thousands, so 2 goes first, then 0: 2,069.",
          ["0 cannot go first.", "2 in the thousands.", "Then 0, 6, 9.", "Write 2,069."], "Frame: “The smallest digit that is not 0 goes ___.”",
          "Move real digit cards on a chart.", "Writing 0,269. Response: “Is that a 4-digit number?”", tell="“Use each card once. 0 cannot go first.”",
          tools=[PV(2069)], reveals="Understands place value and the role of 0."),
    ],
    "exit": [
        N("In this problem we order 3 numbers from smallest to greatest.", "4 thousands is the smallest; then 5,074 and 5,407: hundreds decide.",
          ["Thousands: 5, 4, 5.", "4,750 is the smallest.", "Hundreds: 0 and 4.", "Write the order."], "Read the prompt aloud once.",
          "Place value chart allowed. No other help: this is the check.", "Writing 5,407 before 5,074. Note who reads digits, not places.",
          tools=[PV(4750), PV(5074), PV(5407)], reveals="Orders by place value."),
        N("In this problem we circle the greatest number and explain.", "Same thousands; 9 hundreds in 2 of them; then 9 tens: 9,990.",
          ["Thousands: all 9.", "Hundreds: 0, 9, 9.", "Tens: 0 and 9.", "Write the reason."], "Frame: “___ is the greatest because ___.”",
          "Accept the frame and one short reason.", "Circling 9,909. Note it: reteach moving right one place at a time.",
          tools=[PV(9990)], reveals="Explains with place value."),
    ],
})
