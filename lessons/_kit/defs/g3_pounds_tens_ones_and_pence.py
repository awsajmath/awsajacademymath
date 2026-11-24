"""Grade 3 · Pounds, tens, ones and pence (site title; the WRM step is "Write money using decimals").
Sources: WRM Y4 Summer Block 2 (Money) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Money is Qatari, not UK or US (Tim, 24 Nov): plain QR notes and plain
coins labeled with the riyal decimal (0.50, 0.25, 0.10, 0.05, 0.01); QR 1 = 100 dirhams, so 1 dirham is one hundredth
of a riyal and dirhams fill the 2 places after the decimal point (QR 4 and 54 dh = QR 4.54).
Pictures redrawn: hundred squares (1 square = QR 0.01), money in rows, a money place value chart (QR 10 · QR 1 ·
0.10 · 0.01). Test formats added: lettered multiple choice, circle all that apply, true or false with "Explain why",
a 2-step word problem with its own grid. Year build yb50 (24 Nov)."""
import svg
from lessons import lines
DRAW = '<div class="drawbox"></div>'
from defs._yb18 import N, attach, finish_warm, guide, gd, big, fr, wq, Wm, calc, vis, TF, choices
from defs._yb22 import mc
from defs._yb19 import keep_amounts
from defs._yb37_dec import hsq
from defs._yb37 import W
from defs._yb50_money import mon, mbox, mpv, COINS, PVC, DG

SS = svg.side_by_side

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication", "fluency"),
    Wm(wq("Write the decimal.", hsq(30, cell=13), "{B}"), "0.3", "30 hundredths are shaded. Write the decimal.", "Decimals", "last week"),
    Wm(wq("A square has sides of 6&nbsp;cm. Find the perimeter.", None, "{B} cm"), "24 cm", "A square has sides of 6&nbsp;cm. Find the perimeter.",
       "Perimeter", "last month"),
    Wm(big("Round 4,362 to the nearest 100. {B}"), "4,400", "Round 4,362 to the nearest 100.", "Place value", "last term"),
]

L = dict(
    id="G3_Pounds_tens_ones_and_pence", warm_h=30, check_h=46,
    tools=["coins", "decimalgrid", "pvchart", "column"],
    grade="Grade 3",
    title="Pounds, tens, ones and pence (US: dollars & cents)",
    ican="I can write an amount of money in riyals with a decimal point.",
    ccss="2.MD.C.8",
    wrm="WRM Year 4 · Summer Block 2 · Step 1",
    prereq=[
        dict(q=big("QR 1 = {B} dh"), a="100", slide="How many dirhams make QR 1?"),
        dict(q=wq("Write the decimal.", hsq(34, cell=12), "{B}"), a="0.34", slide="34 hundredths are shaded. Write the decimal."),
        dict(q=big("What is the 7 worth in 3.76? {B}"), a="7 tenths (0.7)", slide="What is the 7 worth in 3.76?"),
    ],
    intro=dict(
        vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("decimal point", "the dot between riyals and dirhams"),
               ("hundredth", "1 of 100 equal parts: 1 dirham = QR 0.01")],
        svg=mpv("4.54"),
        rule="Riyals go before the decimal point. Dirhams go in the 2 places after it. QR 4 and 54 dh = QR 4.54.",
        stem="There is QR ___ and ___ dh. That is QR ___.",
    ),
    ido=[
        dict(prompt="Each hundred square is QR 1. Each small square is 1 dirham. Write the amount.",
             svg=svg.stack(SS(hsq(100, cell=12), hsq(100, cell=12), gap=16), hsq(34, cell=12), gap=16),
             work=fr("QR {B} and {B} dh") + fr("QR {B}"), a="QR 2 and 34 dh = QR 2.34",
             notes="2 whole squares = QR 2. 34 small squares = 34 dh. QR 2.34."),
        dict(prompt="Count the coins in dirhams. Then write the amount.", svg=mon((5,), (50, 25, 10, 1, 1), per=2),
             work=fr("{B} dh") + fr("QR {B}"), a="QR 5 and 87 dh = QR 5.87",
             notes="Notes: QR 5. Coins: 0.50 + 0.25 + 0.10 + 0.01 + 0.01 = 87 dh. QR 5.87."),
        dict(prompt="Write each amount as a decimal.", svg=mbox([((1,), (10,)), ((1,), (1,))], per=1),
             work=fr("A: QR {B}") + fr("B: QR {B}"), a="A: QR 1.10. B: QR 1.01",
             notes="10 dh is 1 tenth of a riyal: QR 1.10. 1 dh is 1 hundredth: QR 1.01."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the money in the chart. Then write the amount.", svg=W(svg.stack(mon((10, 1, 1, 1), (5,), per=5), mpv(mode="blank", cw=120), gap=24)),
             work=fr("QR {B}"), a="1 ten, 3 ones, 0 tenths, 5 hundredths: QR 13.05",
             notes="QR 10 = 1 ten. Three QR 1 = 3 ones. No tenths: write 0. 0.05 = 5 hundredths. QR 13.05."),
        dict(prompt="Complete.", work=fr("QR 7.41 = QR {B} and {B} dh"), a="QR 7 and 41 dh",
             notes="The digits before the point are riyals: 7. The 2 digits after it are dirhams: 41."),
    ],
    youdo=[
        dict(stars=1, prompt="Each small square is 1 dirham. Write the amount.", svg=hsq(59, cell=14), work=fr("QR {B}"), a="QR 0.59"),
        dict(stars=1, prompt="Write as a decimal.", work=fr("QR 6 and 30 dh = QR {B}"), a="QR 6.30"),
        dict(stars=1, prompt="Write the amount.", svg=mon((10, 1), (50, 10, 10), per=3), work=fr("QR {B}"), a="QR 11.70"),
        dict(stars=2, prompt="Which is QR 3 and 7 dh? Circle one.", work=mc(["QR 3.7", "QR 3.07", "QR 3.70", "QR 37"]), a="b) QR 3.07"),
        dict(stars=2, prompt="Circle all the amounts that equal QR 2.50.",
             work=choices(["QR 2 and 50 dh", "QR 2.05", "QR 1 + QR 1 + 0.50", "QR 25"]), a="QR 2 and 50 dh. QR 1 + QR 1 + 0.50."),
        dict(stars=2, prompt="True or false? QR 1 and 10 dh = QR 1.01. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 10 dh is 1 tenth: QR 1.10."),
        dict(stars=3, prompt="Huda has a QR 5 note and 3 coins of 0.25. Ali has a QR 1 note and 2 coins of 0.10. How much money do they have altogether?",
             work=fr("QR {B}"), a="Huda QR 5.75. Ali QR 1.20. Altogether QR 6.95.", multistep=True),
        dict(stars=3, prompt="Mariam has 4 coins. They make QR 1.10. Draw the 4 coins.", work=DRAW,
             a="For example: 0.50, 0.25, 0.25, 0.10 (or 0.50, 0.50, 0.05, 0.05)."),
    ],
    exit=[
        dict(wide=True, prompt="There is QR 3 and 20 dh. Write it as a decimal.", work=fr("QR {B}"), a="QR 3.20"),
        dict(wide=True, prompt="Write QR 4 and 5 dh as a decimal.", work=fr("QR {B}"), a="QR 4.05"),
    ],
)
L["student_intro"] = "In this lesson we will write money with a decimal point. Riyals go before the point. Dirhams go after it."
finish_warm(L, WARM4, "Use counters on a times table for 8 × 7; shade a hundred square; count 6 four times; use a number line for rounding.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 1 · Write money using decimals"
L["guide_url"] = "https://drive.google.com/file/d/1DziGQm44DLZcpMvcRtAZRypY3r80O7ch/view"
L["guide"] = guide(
    one="QR 1 = 100 dirhams, so 1 dirham is one hundredth of a riyal: riyals go before the decimal point and dirhams fill the 2 places after it: “There is QR ___ and ___ dh. That is QR ___.”",
    dnm="QR 1 = 100 dh, so dirhams always fill 2 places (tenths and hundredths). QR 4 and 5 dh is QR 4.05, not QR 4.5.",
    model="A hundred square is QR 1 (each small square = 1 dh), then real-looking plain notes and coins sorted into riyals and dirhams, then a money place value chart (QR 10 · QR 1 · 0.10 · 0.01).",
    avoid="Converting whole amounts to dirhams (375 dh = QR 3.75): that is the next step. Reading QR 1.05 as “one point five”: say “QR 1 and 5 dirhams”. Adding or subtracting money (later steps).",
    strands=["multiplication (fluency)", "decimals (last week)", "perimeter (last month)", "place value (last term)"],
    checks=["QR 1 = 100 dirhams.", "34 hundredths = 0.34.", "In 3.76 the 7 is 7 tenths."],
    gate="if QR 1 = 100 dh = 100 hundredths is not secure, the decimal point means nothing: run the TA pre-teach (make QR 3.54 with notes and coins and with 1, 0.1 and 0.01 counters: “What is the same?”).",
    vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("decimal point", "the dot between riyals and dirhams"),
           ("hundredth", "1 of 100 equal parts: 1 dirham = QR 0.01")],
    words=["“How many dirhams make QR 1?”", "“How many riyals? How many dirhams?”",
           "“Is 1 dirham a tenth or a hundredth of a riyal?”", "“How many digits go after the point?”"],
    routine="Sort it (notes, then coins), put it in the chart, say it (“QR ___ and ___ dh”), write it (QR ___.___ ___).",
    route=["Recap: QR 1 = 100 dh.", "A hundred square is QR 1; one small square is 1 dh = QR 0.01.",
           "Read 2 whole squares and 34 small squares: QR 2 and 34 dh = QR 2.34.", "Sort notes and coins: QR 5 and 87 dh = QR 5.87.",
           "Compare QR 1.10 and QR 1.01: 10 dh is a tenth, 1 dh is a hundredth."],
    ido_watch=["<b>Writes QR 1.1 for QR 1 and 1 dh:</b> “1 dh is a hundredth. Which place? QR 1.01.”",
               "<b>Writes QR 1.5 for QR 1.50:</b> “Money always has 2 digits after the point.”"],
    talk="Partner A sorts the notes and says the riyals. Partner B counts the coins and says the dirhams. Together say “That is QR ___.” Swap.",
    wedo_watch=["<b>Writes QR 13.5 for QR 13.05:</b> “Is 0.05 a tenth or a hundredth? Hold the tenths place with 0.”",
                "<b>Mixes riyals and dirhams:</b> “Notes first, then coins.”"],
    stuck="Use a round amount first (QR 3 and 20 dh = QR 3.20), then an awkward one (QR 4 and 5 dh = QR 4.05). Lay coins in the chart columns.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the money chart, hundred squares and coins on the tables. Read each question aloud.",
    skip="Protect: write QR ___ and ___ dh as QR ___. Leave the ★★★ problems until writing one amount is secure.",
    exits=["QR 3.20: splits riyals and dirhams, keeps 2 places.", "QR 4.05: puts 5 dh in the hundredths, not the tenths."],
    show="Show a QR 1 note and a 0.01 coin. “Is this QR 1.10 or QR 1.01? How do you know?” (QR 1.01: 1 dh is a hundredth.)",
    stems="“There is QR ___ and ___ dh.” “That is QR ___.” “Riyals go before the point. Dirhams go after it.”",
    support="Plain QR notes and coins, hundred squares and the money place value chart on the tables.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, decimal point, hundredth.",
                      point="QR 1 = 100 dh, so 1 dirham is one hundredth of a riyal. The chart shows riyals before the point and dirhams in the tenths and hundredths places: QR 4 and 54 dh = QR 4.54.",
                      ell="Hold up a note: “riyal”. Point to the dot: “decimal point”. Show 1 small square of 100: “hundredth”. Students echo.",
                      student="“There is QR 4 and 54 dh. That is QR 4.54.” Choral, partner, alone.",
                      tier2="Lay 4 QR 1 notes in the Ones column, 5 coins of 0.10 in the Tenths, 4 coins of 0.01 in the Hundredths. Read the chart.")

attach(L, {
    "prereq": [
        N("In this problem we remember riyals and dirhams.", "100 dirhams make 1 riyal.", ["Look at QR 1.", "Say “QR 1 = 100 dh.”", "Write 100."],
          "Hold up a note and coins: “QR 1 = 100 dirhams.”", "Swap a QR 1 note for two 0.50 coins.", "Writing 10. Response: “Count the 0.01 coins: 100 make QR 1.”",
          tools=[COINS((1,), (50, 50))]),
        N("In this problem we read a hundred square.", "34 of 100 squares are shaded: 34 hundredths = 0.34.", ["Count full columns: 3 tenths.", "Count the extra squares: 4.", "Write 0.34."],
          "Frame: “___ hundredths = 0.___.”", "Count the columns of 10, then the single squares.", "Writing 3.4. Response: “Is it more or less than 1 whole?”",
          tools=[DG(34)]),
        N("In this problem we find the value of a digit.", "The 7 is in the tenths place, so it is worth 7 tenths.", ["Find the decimal point.", "The first place after it is tenths.", "7 tenths = 0.7."],
          "Point: ones, point, tenths, hundredths.", "Put 3.76 in a place value chart.", "Writing 7 or 70. Response: “Which column is the 7 in?”",
          stuck="Gate: if this is not secure, run the TA pre-teach first.", tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.76"}]),
    ],
    "ido": [
        N("In this problem a hundred square is QR 1.", "100 small squares make QR 1, so 1 small square is 1 dh = QR 0.01. 2 full squares and 34 small squares = QR 2.34.",
          ["2 full squares: QR 2.", "34 small squares: 34 dh.", "Say “QR 2 and 34 dh.”", "Write QR 2.34."],
          "Point to 1 small square: “1 dirham”. Frame: “There is QR ___ and ___ dh.”", "Count the shaded columns in 10s, then the single squares.",
          "Writing QR 234. Response: “Riyals before the point. Dirhams after it.”", say="“How many full squares? How many small squares?”",
          student="“There is QR 2 and 34 dh. That is QR 2.34.”", tools=[DG(34)]),
        N("In this problem we sort notes and coins.", "Notes make the riyals; coins make the dirhams. 50 + 25 + 10 + 1 + 1 = 87 dh.",
          ["Notes: QR 5.", "Coins: 50, 75, 85, 86, 87 dh.", "QR 5 and 87 dh.", "Write QR 5.87."],
          "Frame: “The notes make QR ___. The coins make ___ dh.”", "Move notes to one side, coins to the other. Count coins from the biggest.",
          "Counting the coins as riyals (QR 10). Response: “Coins under QR 1 are dirhams.”", student="“That is QR 5.87.”", tools=[COINS((5,), (50, 25, 10, 1, 1))]),
        N("In this problem we compare QR 1.10 and QR 1.01.", "10 dh is 1 tenth of a riyal, so it goes in the tenths place. 1 dh is 1 hundredth, so it goes in the hundredths place.",
          ["A: QR 1 and 10 dh.", "10 dh = 1 tenth: QR 1.10.", "B: QR 1 and 1 dh.", "1 dh = 1 hundredth: QR 1.01."],
          "Frame: “10 dh is a tenth. 1 dh is a hundredth.”", "Put each amount in the money chart.", "Writing QR 1.1 for B. Response: “Which place is 1 dirham? Hold the tenths with 0.”",
          tools=[PVC("1.10"), PVC("1.01")]),
    ],
    "wedo": [
        N("In this problem we use the money chart.", "Each note or coin goes in its column: QR 10 in Tens, QR 1 in Ones, 0.05 in Hundredths. An empty column gets 0.",
          ["Tens: 1.", "Ones: 3.", "Tenths: none, write 0.", "Hundredths: 5.", "QR 13.05."],
          "Frame: “There are ___ tens, ___ ones ...”", "Lay the notes and coin in the chart columns.", "Writing QR 13.5. Response: “Are there any tenths? Write 0.”",
          tools=[PVC("13.05"), COINS((10, 1, 1, 1), (5,))]),
        N("In this problem we read a decimal amount.", "Before the point are the riyals (7). The 2 places after it are the dirhams: 4 tenths and 1 hundredth = 41 dh.",
          ["Find the decimal point.", "Before it: QR 7.", "After it: 41 dh.", "QR 7 and 41 dh."],
          "Frame: “QR 7.41 is QR 7 and 41 dh.”", "Put QR 7.41 in the money chart; build it with notes and coins.", "Writing 4 dh (only the tenths digit). Response: “Dirhams use both places.”",
          reveals="Reads a decimal amount both ways.", tools=[PVC("7.41"), COINS((5, 1, 1), (25, 10, 5, 1))]),
    ],
    "youdo": [
        N("In this problem 1 small square is 1 dirham.", "59 of 100 squares: 59 dh, less than QR 1, so QR 0.59.", ["Count columns: 5 tens.", "Count squares: 9.", "59 dh = QR 0.59."],
          "Frame: “59 dh is QR 0.59.”", "Count in 10s down the columns.", "Writing QR 59. Response: “Is it more than a whole square?”",
          tell="“Less than QR 1? Write 0 before the point.”", tools=[DG(59)]),
        N("In this problem we write a decimal.", "30 dh is 3 tenths of a riyal: QR 6.30.", ["Riyals: 6.", "Dirhams: 30.", "Write QR 6.30."],
          "Say “QR 6 and 30 dh.”", "Put it in the money chart.", "Writing QR 6.03. Response: “Is 30 dh 3 tenths or 3 hundredths?”",
          tell="“Dirhams fill 2 places.”", tools=[PVC("6.30")]),
        N("In this problem we write money.", "QR 10 + QR 1 = QR 11. 50 + 10 + 10 = 70 dh. QR 11.70.", ["Count the notes: QR 11.", "Count the coins: 70 dh.", "Write QR 11.70."],
          "Frame: “There is QR ___ and ___ dh.”", "Sort notes and coins first.", "Writing QR 11.7. Response: “2 digits after the point.”",
          tell="“Notes first. Then coins. 2 digits after the point.”", tools=[COINS((10, 1), (50, 10, 10))]),
        N("In this problem we choose the decimal.", "7 dh is 7 hundredths, so the tenths place is 0: QR 3.07.", ["Riyals: 3.", "7 dh: hundredths.", "Tenths: 0.", "Circle QR 3.07."],
          "Read each choice aloud.", "Put each choice in the chart.", "Circling QR 3.7. Response: “QR 3.7 is QR 3 and 70 dh.”",
          tell="“Find the hundredths place for 7 dh.”", tools=[PVC("3.07")]),
        N("In this problem we circle all that are equal.", "QR 2.50 is QR 2 and 50 dh. QR 1 + QR 1 + 0.50 is also QR 2.50. QR 2.05 and QR 25 are different.",
          ["Say QR 2.50 as “QR 2 and 50 dh”.", "Check each choice.", "Circle QR 2 and 50 dh.", "Circle QR 1 + QR 1 + 0.50."],
          "Frame: “___ is equal to QR 2.50.”", "Build QR 2.50 with notes and coins.", "Circling QR 2.05. Response: “Is 0.05 the same as 0.50?”",
          tell="“There can be more than 1 answer.”", tools=[COINS((1, 1), (50,))]),
        N("In this problem we check a statement.", "10 dh is 1 tenth of a riyal, so it is QR 1.10, not QR 1.01.", ["10 dh is 1 tenth.", "Tenths place: 1.", "QR 1.10.", "False."],
          "Frame: “It is false because ___.”", "Put QR 1 and 10 dh in the chart.", "Circling true. Response: “Which place does 10 dh go in?”",
          tell="“Work it out. Then decide. Write why.”", tools=[PVC("1.10")]),
        N("In this problem Huda and Ali count money.", "Two steps: write each amount, then add them. QR 5.75 + QR 1.20 = QR 6.95.",
          ["Huda: QR 5 and 75 dh = QR 5.75.", "Ali: QR 1 and 20 dh = QR 1.20.", "Add riyals: 6. Add dirhams: 95.", "QR 6.95."],
          "Frame: “Huda has ___. Ali has ___. Altogether ___.”", "Use play money; add in columns on the grid.",
          "Counting the number of coins (7). Response: “What is each coin worth?”", tell="“Step 1: each amount. Step 2: add. Use the grid.”",
          reveals="Plans 2 steps. Skip if overloaded.", tools=[COINS((5, 1), (25, 25, 25, 10, 10)), {"k": "column", "op": "+", "a": "5.75", "b": "1.20"}]),
        N("In this problem we find 4 coins.", "QR 1.10 = 110 dh. 50 + 25 + 25 + 10 = 110. Other ways work too.",
          ["Start with the biggest coin: 0.50.", "60 dh left with 3 coins.", "0.25 + 0.25 + 0.10 = 60 dh.", "Check: 4 coins, QR 1.10."],
          "Frame: “My coins are ___. They make QR 1.10.”", "Try with play coins.", "Using 5 coins. Response: “Count the coins: only 4.”",
          tell="“Count your coins. Then check the total.”", reveals="Reasons with coin values. Skip if overloaded.", tools=[COINS((), (50, 25, 25, 10))]),
    ],
    "exit": [
        N("In this problem we write money.", "QR 3.20.", ["Riyals: 3.", "Dirhams: 20."], "Read the question aloud.", "Read aloud.",
          "Writing QR 3.2. Note it; do not correct now.", reveals="Splits riyals and dirhams; keeps 2 places."),
        N("In this problem we write money.", "QR 4.05.", ["Riyals: 4.", "5 dh = 5 hundredths."], "Read the question aloud.", "Read aloud.",
          "Writing QR 4.5. Note it for tomorrow.", reveals="Places 5 dh in the hundredths."),
    ],
})
keep_amounts(L)
