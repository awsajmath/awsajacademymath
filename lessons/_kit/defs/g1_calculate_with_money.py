"""Grade 1 · Calculate with money.
Sources: WRM Y2 Spring Block 1 (Money) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Money is Qatari: plain riyal (QR) notes and dirham coins (1, 5, 10, 25, 50 dh),
no real designs. As in WRM (pounds and pence stay separate), riyal prices and dirham prices are never mixed in one sum.
Pictures redrawn: items with price tags, notes and coins in rows. CCSS test formats added: column addition, a
3-option multiple choice, true or false. Year build yb19 (24 Nov)."""
from defs._yb19 import (gd, N, attach, finish_warm, guide, vis, big, fr, frs, pick, wq, Wm, calc, TF, choices,
                        shop, named_rows, money_svg, notes_svg, col_sum)
from defs._yb01 import nl100

COINS = lambda *v: money_svg(coins=list(v))
NOTES = lambda *v: notes_svg(list(v), w=76, h=46, gap=10)

WARM4 = [
    calc("8 + 5 =", "13", "Addition", "fluency"),
    Wm(wq("Count in 2s.", None, "2, 4, 6, 8, {B}"), "10", "Count in 2s: 2, 4, 6, 8, ___", "Counting", "last month"),
    Wm(big("4 tens and 3 ones = {B}"), "43", "4 tens and 3 ones = ___", "Place value", "last term"),
    Wm(wq("What number is the arrow on?", nl100(60), "{B}"), "60", "What number is the arrow on?", "Number line", "last week"),
]

L = dict(
    id="G1_Calculate_with_money", warm_h=30, check_h=46,
    tools=["coins", "barmodel", "numberline", "counters"],
    grade="Grade 1",
    title="Calculate with money",
    ican="I can add prices and find how much more.",
    ccss="2.MD.C.8",
    wrm="WRM Year 2 · Spring Block 1 · Step 7",
    prereq=[
        dict(q=wq("How much money?", COINS(10, 5, 1), "{B} dirhams"), a="16 dirhams", slide="How much money? 10 dh, 5 dh, 1 dh"),
        dict(q=wq("How much money?", NOTES(5, 2), "QR {B}"), a="QR 7", slide="How much money? QR 5 and QR 2"),
        dict(q=wq("Circle the coin that is worth more.", COINS(10, 25)), a="25 dh", slide="Which coin is worth more: 10 dh or 25 dh?"),
    ],
    intro=dict(
        vocab=[("price", "what it costs"), ("total", "all added together"), ("difference", "how much more")],
        svg=shop([("ball", "QR 5"), ("car", "QR 2")]),
        rule="Add the prices to find the total: QR 5 + QR 2 = QR 7.",
        stem="The ball costs ___. The car costs ___. The total is ___.",
    ),
    ido=[
        dict(prompt="Ali buys a ball and a car. How much does Ali spend?", svg=shop([("ball", "QR 5"), ("car", "QR 2")]),
             work=fr("QR 5 + QR 2 = QR {B}"), a="QR 7",
             notes="Read the 2 price tags. Spend means add. Count on from the bigger price: 5, then 6, 7. QR 7."),
        dict(prompt="Who has more money? How much more?", svg=named_rows([("Sara", COINS(10, 10, 10)), ("Omar", COINS(10, 5, 5, 1, 1))]),
             work=frs("{B} has more.", "30 − 22 = {B} dh"), a="Sara 30 dh, Omar 22 dh. Sara has 8 dh more.",
             notes="Count each set. Sara: 10, 20, 30. Omar: 10, 15, 20, 21, 22. More coins does not mean more money. Count up from 22 to 30: 8."),
    ],
    wedo=[
        dict(prompt="Find the total cost.", svg=shop([("kite", "QR 10"), ("book", "QR 5")]),
             work=fr("QR 10 + QR 5 = QR {B}"), a="QR 15", notes="Start at 10, count on 5: QR 15."),
        dict(prompt="Find the total cost.", svg=shop([("juice", "20 dh"), ("apple", "15 dh")]),
             work=fr("20 dh + 15 dh = {B} dh"), a="35 dh", notes="20 + 10 = 30, then 5 more: 35 dh."),
        dict(prompt="Huda has 50 dh. She buys a juice. How much money is left?", svg=vis(COINS(50)) + vis(shop([("juice", "20 dh")])),
             work=fr("50 dh − 20 dh = {B} dh"), a="30 dh", notes="Left means subtract. 50 take away 20 is 30 dh. Count back in 10s: 40, 30."),
        dict(prompt="Noor has QR 9. Circle 2 things she can buy.", svg=shop([("cap", "QR 5"), ("bag", "QR 6"), ("pencil", "QR 2"), ("book", "QR 4")]),
             a="Any 2 that make QR 9 or less: cap and pencil (QR 7), cap and book (QR 9), bag and pencil (QR 8), pencil and book (QR 6).",
             notes="Try 2 prices. Add them. Is the total QR 9 or less? Cap and bag is QR 11: too much."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the total cost.", svg=shop([("ball", "QR 3"), ("car", "QR 4")]), work=fr("QR 3 + QR 4 = QR {B}"), a="QR 7"),
        dict(stars=1, prompt="How much money?", svg=COINS(25, 10, 5), work=fr("{B} dirhams"), a="40 dirhams"),
        dict(stars=1, prompt="A pencil costs 25 dh. A ruler costs 13 dh. Add in columns. Find the total.", svg=col_sum(25, 13), a="38 dh"),
        dict(stars=2, prompt="Who has more money? How much more?", svg=named_rows([("Ali", NOTES(10, 5)), ("Lina", NOTES(5, 2, 2, 2, 2))]),
             work=frs("{B} has more.", "QR {B} − QR {B} = QR {B}"), a="Ali QR 15, Lina QR 13. Ali has QR 2 more."),
        dict(stars=2, prompt="A book costs QR 6. A cap costs QR 3. Circle the total.", work=choices(["QR 3", "QR 9", "QR 63"]), a="QR 9"),
        dict(stars=2, prompt="True or false? 25 dh + 25 dh = 50 dh", svg=COINS(25, 25), work=TF, a="True. 25 + 25 = 50."),
        dict(stars=3, prompt="Huda has 50 dh. A juice costs 20 dh. An apple costs 15 dh. She buys both. How much money is left?",
             work=frs("20 dh + 15 dh = {B} dh", "50 dh − {B} dh = {B} dh"),
             a="20 + 15 = 35 dh. 50 − 35 = 15 dh left.", multistep=True),
        dict(stars=3, prompt="Noor has QR 10. Circle 3 things she could buy.",
             svg=shop([("cap", "QR 5"), ("pencil", "QR 1"), ("book", "QR 4"), ("bag", "QR 6"), ("ball", "QR 3")], s=60, gap=18),
             a="Any 3 that make QR 10 or less, e.g. pencil, book and ball (QR 8); cap, pencil and book (QR 10); cap, pencil and ball (QR 9)."),
    ],
    exit=[
        dict(wide=True, prompt="Find the total cost.", svg=shop([("ball", "QR 4"), ("kite", "QR 5")]), work=fr("QR 4 + QR 5 = QR {B}"), a="QR 9"),
        dict(wide=True, prompt="Omar has 30 dh. Sara has 22 dh. How much more does Omar have?", work=fr("30 dh − 22 dh = {B} dh"), a="8 dh"),
    ],
)
L["student_intro"] = "In this lesson we will add prices to find the total. We will find how much more money one person has."
finish_warm(L, WARM4, "Use cubes for 8 + 5; count in 2s on a number track; build 4 rods and 3 cubes; count in 10s along the line.")

L["guide_src"] = "Guide D · WRM Y2 · Spring · Block 1 · Step 7 · Calculate with money"
L["guide_url"] = "https://drive.google.com/file/d/1f0dCjxjESCVs-PXQ_GmmADOwWWFI1Yv7/view"
L["guide"] = guide(
    one="Money is a number with a unit: we add prices to find the total and count up to find how much more. “The total is ___.”",
    dnm="riyals add to riyals and dirhams add to dirhams: never mix them in one sum. Count the value of the coins, not how many coins.",
    model="Price tags, plain riyal notes and dirham coins, a number line to count on and count up.",
    avoid="Mixing QR and dh in one sum. Counting coins one by one as 1 each. Converting riyals to dirhams (not in this lesson).",
    strands=["addition (fluency)", "counting (last month)", "place value (last term)", "number line (last week)"],
    checks=["10 dh + 5 dh + 1 dh = 16 dirhams.", "QR 5 and QR 2 = QR 7.", "25 dh is worth more than 10 dh."],
    gate="if a student counts each coin as 1, stop: run the TA pre-teach (sort coins by value, then count from the biggest).",
    vocab=[("price", "how much something costs"), ("total", "all the money added together"), ("difference", "how much more one has")],
    words=["“What is the price? Read the tag.”", "“Spend and total mean add.”", "“Who has more? How much more?”", "“Riyals or dirhams? Keep them apart.”"],
    routine="Read the tags, say the unit, add (or count up), say the total with the unit.",
    route=["Read the 2 tags: QR 5 and QR 2.", "Spend means add: count on from 5.", "Say “The total is QR 7.”",
           "Dirhams the same way: 25 dh + 10 dh.", "Who has more? Count each set, then count up from the smaller."],
    ido_watch=["<b>Says Omar has more (more coins):</b> “Count the value, not the coins.”",
               "<b>Writes 35 with no unit:</b> “35 what? Say dirhams.”"],
    talk="Partner A reads the tags and says the sum. Partner B counts on with coins or a number line. Swap.",
    wedo_watch=["<b>Adds when it says left:</b> “Left means take away.”", "<b>Picks 2 items over QR 9:</b> “Add them. Is it 9 or less?”"],
    stuck="Give real (plain) coins and notes. Put the money on the price tag, then count it.",
    indep="Check every student's first ★ problem within 2 minutes. Keep plain coins, notes and a number line on the tables. Read each question aloud.",
    skip="Protect: add 2 prices with the unit. Leave the ★★★ two-step and the 3-item choice until adding is secure.",
    exits=["QR 4 + QR 5 = QR 9: adds 2 prices.", "30 − 22 = 8 dh: finds how much more."],
    show="Show Omar's 5 coins (22 dh) and Sara's 3 coins (30 dh). “Who has more? How do you know?” (Sara: 30 is more than 22.)",
    stems="“The total is ___.” “___ has more. ___ has ___ more.” “I count on from ___.”",
    support="Plain coins and notes, price tags, number lines 0 to 50 and cubes on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: price, total, difference.",
                      point="A price is a number with a unit (QR or dh). The total is the prices added together; the difference is how much more.",
                      ell="Point to a tag: “price”. Push 2 tags together: “total”. Hold 2 piles apart: “difference”. Students echo each word.",
                      student="“The ball costs QR 5. The car costs QR 2. The total is QR 7.” Choral, partner, alone.",
                      tier2="Put the notes on each tag, then slide them together and count. The money shows the total.")

M = lambda **k: {"k": "coins", **k}
NL = lambda a, b, j: {"k": "numberline", "from": a, "to": b, "step": 1 if b <= 20 else 5, "labels": "all" if b <= 20 else [a, b], "jumps": j}
attach(L, {
    "prereq": [
        N("In this problem we count coins.", "Count the coins by their value: start with the biggest.", ["Start at 10.", "Add 5: 15.", "Add 1: 16.", "Write 16."],
          "Frame: “There are 16 dirhams.”", "Touch each coin and say its value.", "Writing 3 (counting coins). Response: “What is each coin worth?”",
          tools=[M(coins=[10, 5, 1])]),
        N("In this problem we count notes.", "Notes are riyals: QR 5 and QR 2 make QR 7.", ["Start at 5.", "Count on 2: 6, 7.", "Write 7."],
          "Frame: “There is QR 7.”", "Count on with fingers from 5.", "Writing 2 (2 notes). Response: “Read each note.”", tools=[M(bills=[5, 2])]),
        N("In this problem we compare 2 coins.", "The number on the coin is its value, not its size.", ["Read each coin.", "25 is more than 10.", "Circle 25 dh."],
          "Frame: “25 dh is worth more.”", "Show 25 counters and 10 counters.", "Choosing by size. Response: “Read the number.”",
          stuck="Gate: if coin values are not secure, run the TA pre-teach first.", tools=[M(coins=[10, 25])]),
    ],
    "ido": [
        N("In this problem Ali buys 2 toys.", "Spend means add the prices. Riyals add to riyals.", ["Read the tags: QR 5 and QR 2.", "Start at 5.", "Count on 2: 6, 7.", "QR 7."],
          "Pre-teach “spend” = pay money. Frame: “The total is QR 7.”", "Put a QR 5 note and a QR 2 note on the tags; count.",
          "Writing 52 (joining digits). Response: “Add: 5 and 2 more.”", say="“The ball costs QR 5. The car costs QR 2. The total is QR 7.”",
          student="“The total is QR 7.”", tools=[M(bills=[5, 2], price="QR 7"), NL(0, 10, [[5, 7, "+2"]])]),
        N("In this problem we compare Sara's and Omar's money.", "More coins does not mean more money. Count the value, then count up.",
          ["Count Sara: 10, 20, 30.", "Count Omar: 10, 15, 20, 21, 22.", "30 is more: Sara.", "Count up 22 to 30: 8."],
          "Frame: “Sara has 8 dh more.”", "Line up the coins in 2 rows. Count each row.", "Saying Omar (5 coins). Response: “Count the value.”",
          student="“Sara has more. She has 8 dh more.”", tools=[M(coins=[10, 10, 10]), {"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 30}, {"label": "Omar", "value": 22}], "diff": "?", "unit": "dh"}]),
    ],
    "wedo": [
        N("In this problem we add 2 riyal prices.", "10 and 5 more is 15.", ["Read the tags.", "Start at 10.", "Count on 5: 15.", "QR 15."],
          "Partner A reads the tags, B counts on.", "Use a QR 10 note and a QR 5 note.", "Writing 105. Response: “Add the numbers.”", tools=[M(bills=[10, 5])]),
        N("In this problem we add 2 dirham prices.", "20 + 15: add the tens, then the ones.", ["Start at 20.", "Add 10: 30.", "Add 5: 35.", "35 dh."],
          "Frame: “The total is 35 dirhams.”", "Use a 10 dh coin and a 5 dh coin for 15.", "Writing 25. Response: “15 is 10 and 5.”", tools=[M(coins=[10, 10, 10, 5])]),
        N("In this problem Huda spends some money.", "Left means take away: 50 − 20 = 30.", ["Huda has 50 dh.", "She spends 20 dh.", "Count back 2 tens: 40, 30.", "30 dh left."],
          "Pre-teach “left” = what she still has. Frame: “Huda has 30 dh left.”", "Show 5 tens; take away 2 tens.", "Adding (70). Response: “Did she get or spend?”",
          tools=[NL(0, 50, [[50, 30, "−20"]])]),
        N("In this problem Noor chooses 2 things.", "Add 2 prices. The total must be QR 9 or less.", ["Pick 2 tags.", "Add them.", "9 or less? Circle them.", "Too much? Try again."],
          "Frame: “___ and ___ cost QR ___. That is less than QR 9.”", "Put 9 counters out; check each pair.", "Picking cap and bag (QR 11). Response: “Is 11 less than 9?”",
          tools=[M(bills=[5, 2, 2])]),
    ],
    "youdo": [
        N("In this problem we add 2 riyal prices.", "QR 3 + QR 4 = QR 7.", ["Read the tags.", "Start at 4.", "Count on 3.", "Write QR 7."], "Frame: “The total is QR 7.”",
          "Count on with fingers.", "Writing 34. Response: “Add them.”", tell="“Read both tags. Add.”", tools=[M(bills=[3, 4])]),
        N("In this problem we count 3 coins.", "Count from the biggest coin: 25, 35, 40.", ["Start at 25.", "Add 10: 35.", "Add 5: 40.", "Write 40."],
          "Frame: “There are 40 dirhams.”", "Touch and say each value.", "Writing 3. Response: “What is each coin worth?”", tell="“Start with the biggest coin.”",
          tools=[M(coins=[25, 10, 5])]),
        N("In this problem we add in columns.", "Tens add to tens, ones add to ones: 2 tens + 1 ten, 5 ones + 3 ones.",
          ["Ones: 5 + 3 = 8.", "Tens: 2 + 1 = 3.", "38 dh."], "Say “ones, tens”.", "Build 25 and 13 with rods and cubes.",
          "Adding across (2 + 5). Response: “Ones with ones.”", tell="“Start with the ones.”", tools=[{"k": "column", "op": "+", "a": 25, "b": 13}]),
        N("In this problem we compare Ali's and Lina's notes.", "More notes is not more money. QR 15 is QR 2 more than QR 13.",
          ["Count Ali: 10, 15.", "Count Lina: 5, 7, 9, 11, 13.", "Ali has more.", "Count up 13 to 15: 2."], "Frame: “Ali has QR 2 more.”",
          "Use a number line 0 to 20.", "Saying Lina (more notes). Response: “Count the value.”", tell="“Count the money, not the notes.”",
          tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 15}, {"label": "Lina", "value": 13}], "diff": "?", "unit": "QR"}]),
        N("In this problem we choose the total.", "6 + 3 = 9. QR 63 joins the digits; QR 3 is a difference.", ["Add 6 and 3.", "9.", "Circle QR 9."],
          "Read each choice aloud.", "Count on 3 from 6 with fingers.", "Circling QR 63. Response: “Do we add or join the digits?”", tell="“Add the 2 prices first. Then look.”",
          tools=[M(bills=[5, 1, 2, 1])]),
        N("In this problem we check a sum.", "25 and 25 more make 50, so the sum is true.", ["Add 25 + 25.", "20 + 20 = 40, 5 + 5 = 10.", "50. True."],
          "Frame: “It is true because 25 + 25 = 50.”", "Use 2 coins and count: 25, 50.", "Circling false. Response: “Count on 25 from 25.”", tell="“Work it out. Then decide.”",
          tools=[M(coins=[25, 25])]),
        N("In this problem Huda buys 2 things.", "Two steps: add the prices, then take the total from 50.", ["20 + 15 = 35.", "50 − 35.", "Count up 35 to 50: 15.", "15 dh left."],
          "Frame: “She spends 35 dh. She has 15 dh left.”", "Draw a bar: 50, with 35 spent.", "Stopping at 35. Response: “How much is left?”",
          tell="“Step 1: add. Step 2: take away.”", reveals="Plans 2 steps. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [35, "?"], "unit": "dh"}]),
        N("In this problem Noor chooses 3 things.", "Add 3 prices; the total must be QR 10 or less.", ["Pick 3 tags.", "Add them.", "10 or less? Circle them."],
          "Frame: “___, ___ and ___ cost QR ___.”", "Use 10 counters to test.", "Picking the bag and cap (QR 11 already). Response: “Add as you go.”",
          tell="“Start with small prices.”", reveals="Adds 3 prices and checks a limit. Skip if overloaded.", tools=[M(bills=[5, 1, 4])]),
    ],
    "exit": [
        N("In this problem we add 2 prices.", "QR 4 + QR 5 = QR 9.", ["Read the tags.", "Add.", "Write QR 9."], "Read the question aloud.", "Read aloud.",
          "Writing 45. Note it; do not correct now.", reveals="Adds 2 prices with the unit."),
        N("In this problem we find how much more.", "Count up from 22 to 30: 8 dh.", ["Count up 22 to 30.", "Write 8."], "Read the question aloud.", "Read aloud.",
          "Writing 52 (adding). Note it for tomorrow.", reveals="Finds a difference in money."),
    ],
})
