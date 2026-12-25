"""Grade 5 · Place value - integers and decimals (G5 W05).
Sources: WRM Year 6 Spring Block 3 (Decimals) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub).
Each digit's value is set by its column: tens, ones, tenths, hundredths, thousandths. Read counters and digits in a
Tens . Ones . Tenths . Hundredths . Thousandths chart, give the value of a digit, break apart, exchange (13 hundredths =
1 tenth and 3 hundredths), and see that a 0 at the end adds no value (2.5 = 2.50). Test formats practised: 4-option
multiple choice, "circle all that apply", True / False, "Explain". Simplified for Grade 5 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, Wm, calc, mc, tf_rows, dchart, num_digits,
                        lines, PV_T)

C5 = ["T", "O", "t", "h", "th"]
ch = lambda *v: dchart(C5, list(v), cw=124, r=21, short=True)
dg = lambda n, cols=C5: dchart(cols, num_digits(cols, n), mode="digits", cw=112, short=True)
# Tim, 4 Dec: "Tens: [ ]" (never "1 tens"); short lines that never break in the middle of a phrase
READ = ('Tens: {B} &nbsp; Ones: {B}', 'Tenths: {B} &nbsp; Hundredths: {B}', 'Thousandths: {B}', "The number is {B}.")
PVD = lambda d: PV_T(d, ["T", "O", "t", "h", "th"])

WARM4 = [
    calc("9 × 6 =", "54", "Multiply", "fluency"),
    calc("3,120 ÷ 4 =", "780", "Divide", "last week"),
    Wm(fr("Round 6,451,309 to the nearest 10,000: {B}"), "6,450,000", "Round 6,451,309 to the nearest 10,000.", "Rounding", "last month"),
    Wm(fr("QR&nbsp;2.50 + QR&nbsp;1.25 = QR&nbsp;{B}"), "QR 3.75", "QR 2.50 + QR 1.25 = ___", "Money", "last term"),
]

L = dict(
    id="G5_Place_value_integers_and_decimals", warm_h=30, check_h=46,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 5",
    title="Place value - integers and decimals",
    ican="I can say the value of each digit in a number with decimals.",
    ccss="5.NBT.A.1, 5.NBT.A.3",
    wrm="WRM Year 6 · Spring Block 3 · Step 2",
    prereq=[
        dict(q=fr("0.307: the 7 is worth {B}"), a="0.007", slide="0.307: the 7 is worth ___"),
        dict(q=fr("0.6 = {B} hundredths"), a="60", slide="0.6 = ___ hundredths"),
        dict(q=fr("4 tens = {B}"), a="40", slide="4 tens = ___"),
    ],
    intro=dict(
        vocab=[("decimal point", "the dot between the ones and the tenths"), ("place value", "the value a digit has because of its column"),
               ("digit", "one of the symbols 0 to 9")],
        svg=dg("23.507"),
        rule="The column gives the digit its value. Right of the decimal point: tenths, hundredths, thousandths.",
        stem="There are ___ tens, ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the sentences.", svg=ch(2, 3, 5, 0, 7), work=frs(*READ), a="2 tens, 3 ones, 5 tenths, 0 hundredths, 7 thousandths; 23.507",
             notes="2 tens, 3 ones, then the decimal point. 5 tenths, 0 hundredths, 7 thousandths: 23.507."),
        dict(wide=True, prompt="Write the value of each digit in 43.027.", svg=dg("43.027"),
             work=frs("The 4 is worth {B}.", "The 3 is worth {B}.", "The 2 is worth {B}.", "The 7 is worth {B}."), a="40; 3; 0.02; 0.007",
             notes="Read each column: 4 tens = 40, 3 ones = 3, 2 hundredths = 0.02, 7 thousandths = 0.007. The 0 holds the tenths."),
    ],
    wedo=[
        dict(prompt="Write 7.08 in the chart.", svg=dchart(["O", "t", "h"], [None, None, None], mode="digits", cw=120, short=True), a="7, 0, 8"),
        dict(prompt="Write the value of the 5 in each number.", work=frs("5.24: {B}", "0.512: {B}", "50.6: {B}"), a="5; 0.5; 50"),
        dict(wide=True, prompt="Circle True or False.", work=tf_rows("2.5 = 2.50", "0.12 = 1 tenth and 2 hundredths"),
             a="True. True."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Complete the sentences.", svg=ch(1, 4, 0, 6, 2), work=frs(*READ), a="1 ten, 4 ones, 0 tenths, 6 hundredths, 2 thousandths; 14.062"),
        dict(stars=1, prompt="Write the number: 5 tens, 0 ones, 3 tenths, 8 hundredths.", work=big("{B}"), a="50.38"),
        dict(stars=1, prompt="Write the value of the 8.", work=big("2.381") + fr("The 8 is worth {B}."), a="0.08"),
        dict(stars=2, prompt="Complete.", work=frs("36.205 = 30 + 6 + {B} + 0.005", "8.47 = 8 + {B} + {B}"), a="0.2; 0.4 + 0.07"),
        dict(stars=2, prompt="Which number has 6 thousandths? Circle the answer.", work=mc(["6.215", "2.165", "1.256", "5.162"]), a="c) 1.256"),
        dict(stars=2, prompt="Circle all that are equal to 4.3.", work=mc(["4.30", "4.03", "4.300", "43"]), a="a) and c)."),
        dict(stars=3, wide=True, prompt="Rashid says: “4.50 is greater than 4.5 because it has more digits.” Explain why Rashid is wrong.",
             work=frs("4.5 = 4 ones and {B} tenths", "4.50 = 4 ones, {B} tenths and {B} hundredths") + lines(1),
             a="5; 5 and 0. Both have 5 tenths. The 0 hundredths adds nothing: 4.5 = 4.50.", multistep=True),
        dict(stars=3, prompt="Write the number: 2 tens, 0 ones, 6 tenths and 13 hundredths.",
             work=frs("13 hundredths = {B} tenth and {B} hundredths", "The number is {B}."), a="1; 3. 20.73.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Write the value of the 3 in each number.", work=frs("3.041: {B}", "70.36: {B}", "0.003: {B}"), a="3; 0.3; 0.003"),
        dict(wide=True, prompt="Write the number: 6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths.", work=big("{B}"), a="61.059"),
    ],
)
L["student_intro"] = "In this lesson we will find the value of every digit in a number with decimals."
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 2 · Place value - integers and decimals"
L["guide_url"] = "https://drive.google.com/file/d/1ai-G9QtfYGuppgI4YOR_2acUaeE76htQ/view"
L["guide"] = guide(
    one="Each digit has a value set by its column (tens, ones, tenths, hundredths, thousandths): “There are ___ tens, ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.”",
    dnm="The value comes from the column, not the digit (the 3 in 70.36 is 0.3). A 0 at the end adds no value: 2.5 = 2.50.",
    model="A Tens . Ones . Tenths . Hundredths . Thousandths chart with counters, then digits.",
    avoid="“More digits means bigger” (4.50 > 4.5); counting counters without exchanging (13 hundredths).",
    strands=["multiply (fluency)", "divide (last week)", "rounding (last month)", "money (last term)"],
    checks=["0.307: the 7 is worth 0.007.", "0.6 = 60 hundredths.", "4 tens = 40."],
    gate="if a student cannot read numbers within 1 (yesterday), use the place value counters and chart again first.",
    vocab=[("decimal point", "the dot between the ones and the tenths"), ("place value", "the value a digit has because of its column"),
           ("digit", "one of the symbols 0 to 9")],
    words=["“Which column is the digit in?”", "“What is it worth?”", "“Does the 0 change the value?”"],
    routine="Find the decimal point → name the columns → say each digit's value → write or break apart.",
    route=["Counters in a T O . Tth Hth Thth chart: 23.507.", "Value of each digit in 43.027.", "Break apart: 36.205 = 30 + 6 + 0.2 + 0.005.",
           "Exchange: 13 hundredths = 1 tenth and 3 hundredths.", "2.5 and 2.50: same value."],
    ido_watch=["<b>Says the 2 in 43.027 is 2 tenths:</b> “Which column? Count from the decimal point.”", "<b>Writes 23507:</b> “Where is the decimal point? After the ones.”"],
    talk="Partner A points to a digit. Partner B says: “The ___ is in the ___ column. It is worth ___.” Swap.",
    wedo_watch=["<b>Writes 7.8 for 7.08:</b> “How many tenths? Write 0 tenths.”", "<b>Says 2.50 is bigger:</b> “How many tenths in each? What does 0 hundredths add?”"],
    stuck="Put digit cards on a chart mat. Say each column name aloud before the value.",
    indep="Check every student's first ★ problem within 2 minutes. Chart mats and counters on the tables.",
    skip="Protect: the value of a digit and reading a chart (★). Leave the exchange problem if needed.",
    exits=["3, 0.3, 0.003. Shows: values a digit by its column.", "61.059. Shows: writes a number from its parts with a 0 placeholder."],
    show="Display 43.027. “What is the value of the 4? Of the 7? Which column holds a 0?”",
    stems="“The ___ is in the ___ column.” “It is worth ___.” “2.5 = 2.50 because ___.”",
    support="Place value chart mats (T O . Tth Hth Thth), place value counters, digit cards.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for box 2; a place value chart for box 3; coins and notes for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: decimal point, place value, digit.",
                      point="Each column is worth 10 times the column on its right. So the same digit is worth more on the left: 3 tens is 30, but 3 tenths is 0.3.",
                      ell="Point to the decimal point: “The decimal point is between the ones and the tenths.” Choral, partner, alone.",
                      student="“The 5 is in the tenths column. It is worth 0.5.”",
                      tier2="Chart mat and digit cards. Slide one card along the columns and say its value each time.",
                      watch="Students who read the digit, not the value. Response: “Which column? What is it worth?”")

attach(L, {
    "prereq": [
        N("In this problem we find a digit's value.", "The 7 is in the thousandths column, so it is worth 0.007.", ["Find the 7.", "Name its column.", "0.007."],
          "Frame: “The 7 is worth ___.”", "Chart mat.", "Writing 7. Response: “Which column?”", tools=[PV_T("0.307", ["O", "t", "h", "th"])]),
        N("In this problem we exchange tenths.", "1 tenth is 10 hundredths, so 6 tenths is 60 hundredths.", ["1 tenth = 10 hundredths.", "6 tenths = 60 hundredths."],
          "Frame: “0.6 = ___ hundredths.”", "Hundred square: 6 columns.", "Writing 6. Response: “How many small squares?”", tools=[{"k": "decimalgrid", "shaded": 60}]),
        N("In this problem we read tens.", "4 tens is 40.", ["Count in tens: 10, 20, 30, 40."], "Frame: “4 tens = ___.”", "Tens counters.",
          "Writing 4. Response: “4 tens. Count in tens.”", stuck="Gate: if decimals within 1 are not secure, review yesterday's chart first.", tools=[PV_T(40, ["T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a chart with tens and decimals.", "Each counter is worth its column. The decimal point sits between the ones and the tenths, so 23.507.",
          ["Tens: 2. Ones: 3.", "Decimal point.", "Tenths: 5. Hundredths: 0.", "Thousandths: 7. Write 23.507."],
          "Point to each column. Frame: “There are ___ tens.”", "Chart mat and counters.", "Writing 23.57. Response: “How many hundredths? Write the 0.”",
          say="“Which column is the digit in?”", tools=[PVD("23.507")]),
        N("In this problem we find the value of each digit.", "The same chart: 4 tens = 40, 3 ones = 3, 2 hundredths = 0.02, 7 thousandths = 0.007.",
          ["4: tens, 40.", "3: ones, 3.", "2: hundredths, 0.02.", "7: thousandths, 0.007."],
          "Frame: “The ___ is worth ___.”", "Digit cards on a chart mat.", "Saying 0.2 for the 2. Response: “Count the columns after the decimal point.”",
          say="“What is it worth?”", tools=[PVD("43.027")]),
    ],
    "wedo": [
        N("In this problem we write digits in a chart.", "7.08: 7 ones, 0 tenths, 8 hundredths.", ["Say the number in parts.", "Write 1 digit per box."],
          "Frame: “There are 0 tenths.”", "Read the number aloud digit by digit.", "Writing 8 in the tenths. Response: “7.08: the 0 is in the tenths.”", tools=[PV_T("7.08", ["O", "t", "h"])]),
        N("In this problem we find the value of the 5.", "5.24: ones, 5. 0.512: tenths, 0.5. 50.6: tens, 50.", ["Find the 5.", "Name the column.", "Write the value."],
          "Frame: “The 5 is worth ___.”", "Chart mat.", "Writing 5 every time. Response: “Same digit. Same column?”", tools=[PVD("50.6")]),
        N("In this problem we check 2 facts.", "2.5 and 2.50 both have 5 tenths; 0 hundredths adds nothing. 12 hundredths = 10 hundredths + 2 = 1 tenth and 2 hundredths.",
          ["Write 2.5 and 2.50 in the chart.", "Exchange 10 hundredths for 1 tenth.", "Circle True, True."], "Frame: “It is true because ___.”",
          "Counters: exchange 10 hundredths.", "Circling False for 2.5 = 2.50. Response: “What does 0 hundredths add?”", tools=[PVD("2.50")]),
    ],
    "youdo": [
        N("In this problem we read a chart.", "1 ten, 4 ones, 0 tenths, 6 hundredths, 2 thousandths: 14.062.", ["Count each column.", "Decimal point after the ones.", "14.062."],
          "Frame: “There are ___ tens.”", "Counters on a mat.", "Writing 14.62. Response: “How many tenths?”", tell="“An empty column needs a 0.”", tools=[PVD("14.062")]),
        N("In this problem we write a number from its parts.", "5 tens, 0 ones, then 3 tenths and 8 hundredths: 50.38.", ["5 tens, 0 ones: 50.", "Decimal point.", "3 tenths, 8 hundredths."],
          "Frame: “The number is ___.”", "Write each digit in a chart first.", "Writing 5.38. Response: “5 tens, not 5 ones.”", tell="“Use the chart.”", tools=[PVD("50.38")]),
        N("In this problem we find the value of the 8.", "The 8 is in the hundredths column: 0.08.", ["Find the 8.", "Hundredths.", "0.08."], "Frame: “The 8 is worth ___.”",
          "Chart mat.", "Writing 0.8. Response: “Count the columns after the decimal point.”", tell="“Count from the decimal point.”", tools=[PVD("2.381")]),
        N("In this problem we break apart.", "36.205: the 2 is 2 tenths, 0.2. 8.47: 4 tenths and 7 hundredths: 0.4 + 0.07.", ["Find the missing digits.", "Write their values."],
          "Frame: “The 2 is worth ___.”", "Chart and digit cards.", "Writing 2. Response: “2 what?”", tell="“Write the value, not the digit.”", tools=[PVD("36.205")]),
        N("In this problem we choose the answer.", "In 1.256 the 6 is the 3rd digit after the decimal point: thousandths.", ["Check each number.", "Count 3 places after the point.", "Circle c)."],
          "Frame: “The 6 is in the ___ column.”", "Chart for each number.", "Circling 2.165 (6 hundredths). Response: “Count the places after the point.”",
          tell="“Thousandths is the 3rd place.”", tools=[PVD("1.256")]),
        N("In this problem we circle all equal to 4.3.", "4.30 and 4.300 are 4 ones and 3 tenths: the end 0s add nothing. 4.03 is 3 hundredths.",
          ["Write each in a chart.", "Same digits in the same columns?", "Circle a) and c)."], "Frame: “The 0s at the end add nothing.”", "Chart mat.",
          "Circling 4.03. Response: “Is the 3 in the tenths?”", tell="“Check every one.”", tools=[PVD("4.3")]),
        N("In this problem we explain Rashid's mistake.", "Both have 4 ones and 5 tenths. 0 hundredths adds no value, so 4.5 = 4.50.",
          ["4.5: 4 ones, 5 tenths.", "4.50: 4 ones, 5 tenths, 0 hundredths.", "Same value."], "Frame: “Rashid is wrong because ___.”",
          "Shade both on hundred squares.", "Agreeing with Rashid. Response: “What does 0 hundredths add?”", tell="“Compare column by column.”",
          reveals="Knows end zeros add no value. Skip if overloaded.", tools=[PVD("4.50")]),
        N("In this problem we exchange.", "13 hundredths is 10 hundredths and 3: 1 tenth and 3 hundredths. With 6 tenths that makes 7 tenths: 20.73.",
          ["13 hundredths = 1 tenth and 3 hundredths.", "6 tenths + 1 tenth = 7 tenths.", "20.73."], "Frame: “13 hundredths = ___ tenth and ___ hundredths.”",
          "Counters: swap 10 hundredths for 1 tenth.", "Writing 20.613. Response: “Only 1 digit in a column. Exchange.”", tell="“1 digit in each column.”",
          reveals="Exchanges between places. Skip if overloaded.", tools=[PVD("20.73")]),
    ],
    "exit": [
        N("In this problem we value the 3.", "3.041: 3 ones. 70.36: 3 tenths. 0.003: 3 thousandths.", ["Name each column."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 3 each time. Note it.", reveals="Values a digit by its column."),
        N("In this problem we write a number.", "6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths: 61.059.", ["Write each digit in order."], "Read the question aloud.",
          "Read aloud.", "Writing 61.59. Note it.", reveals="Uses 0 as a placeholder.", tools=[PVD("61.059")]),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
def _PV(n, task, ans, say="“The column gives the digit its value.”", cols=None):
    return _S([f"Make {n} with place value counters on a chart mat.", "Say each column name: tens, ones, tenths, hundredths, thousandths.", f"{task}: {ans}."],
              [f"Draw the chart. Write {n} with one digit in each column.", "Put the decimal point between the ones and the tenths.", f"{task}: {ans}."],
              say, [PV_T(n, cols or C5)])
_SUP = {
    "prereq": [
        _PV("0.307", "Find the 7: thousandths", "0.007", cols=["O", "t", "h", "th"]),
        _S(["Shade 6 tenths (6 columns) of a hundred square.", "Count the small squares: 60 hundredths."], ["Draw a hundred square. Shade 6 columns. 6 × 10 = 60."],
           "“1 tenth is 10 hundredths.”", [{"k": "decimalgrid", "shaded": 60}]),
        _S(["Take 4 ten rods.", "Count in tens: 10, 20, 30, 40."], ["Draw 4 tens on a chart. Write 40."], "“4 tens is 40.”", [PV_T(40, ["T", "O"])]),
    ],
    "ido": [
        _PV("23.507", "Count each column", "23.507"),
        _PV("43.027", "Say each digit's value", "40, 3, 0.02, 0.007"),
    ],
    "wedo": [
        _PV("7.08", "Put 0 tenths and 8 hundredths", "7, 0, 8", cols=["O", "t", "h"]),
        _S(["Make 5.24, 0.512 and 50.6 with counters on 3 mats.", "Find the 5 in each: ones, tenths, tens."], ["Write each number in a chart.", "Circle the 5. Name its column."],
           "“Same digit, different column, different value.”", [PVD("5.24"), PVD("0.512"), PVD("50.6")]),
        _S(["Make 2.5 and 2.50 with counters: the same counters.", "Make 12 hundredths. Exchange 10 hundredths for 1 tenth: 1 tenth and 2 hundredths."],
           ["Shade 2.5 and 2.50 on hundred squares: the same.", "Shade 12 hundredths: 1 column and 2 squares."], "“A 0 at the end adds nothing.”", [PVD("2.50"), {"k": "decimalgrid", "shaded": 12}]),
    ],
    "youdo": [
        _PV("14.062", "Count each column", "14.062"),
        _PV("50.38", "Put 5 tens, 0 ones, 3 tenths, 8 hundredths", "50.38"),
        _PV("2.381", "Find the 8: hundredths", "0.08"),
        _PV("36.205", "Break apart by columns", "30 + 6 + 0.2 + 0.005; 8.47 = 8 + 0.4 + 0.07"),
        _S(["Make each number on a mat.", "Look in the thousandths column for a 6.", "1.256."], ["Write the 4 numbers in one chart, one under another.", "Look down the thousandths column."],
           "“Thousandths is the 3rd place after the point.”", [PVD("1.256"), PVD("2.165")]),
        _S(["Make 4.3 with counters.", "Make 4.30 and 4.300: the same counters.", "4.03 has the 3 in the hundredths: different."], ["Write each number in one chart. Compare column by column."],
           "“End zeros add no value.”", [PVD("4.3"), PVD("4.03")]),
        _S(["Make 4.5 and 4.50 with counters: 4 ones and 5 tenths each.", "0 hundredths: no counters."], ["Shade 4.5 and 4.50 on hundred squares: the same."], "“Compare column by column.”",
           [PVD("4.50"), {"k": "decimalgrid", "shaded": 50}]),
        _S(["Put 2 tens, 6 tenths and 13 hundredths counters on a mat.", "Exchange 10 hundredths for 1 tenth: 7 tenths, 3 hundredths.", "20.73."], ["Draw the chart. Ring 10 hundredths and move 1 tenth."],
           "“Only 1 digit in a column: exchange.”", [PVD("20.73")]),
    ],
    "exit": [
        _S(["Make 3.041, 70.36 and 0.003 on mats.", "Find the 3 in each: ones, tenths, thousandths."], ["Write each in a chart. Circle the 3."], "“The column gives the value.”",
           [PVD("3.041"), PVD("70.36"), PVD("0.003")]),
        _PV("61.059", "Put a 0 in the empty tenths", "61.059"),
    ],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 9 by 6.", steps=["10 × 6 = 60.", "Take away one 6: 54."], point="9 sixes is 10 sixes take away 1 six.",
          ell="Frame: “9 times 6 is ___.”", tier2="Multiplication chart, column 6.", watch="Writing 56 or 45. Response: “10 sixes take away 1 six.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}],
          support=_S(["Make 10 rows of 6 counters: 60.", "Take away 1 row: 54."], ["Draw a 9 by 6 array."], "“1 six less than 60.”", [{"k": "array", "rows": 9, "cols": 6}])),
    _gd26(intro="In this box we divide 3,120 by 4.", steps=["31 hundreds ÷ 4 = 7, 3 left.", "Exchange: 32 tens ÷ 4 = 8.", "0 ones: 780."], point="We share each place and exchange what is left into the next place.",
          ell="Frame: “3,120 divided by 4 is ___.”", tier2="Place value counters in 4 groups.", watch="Writing 78 (lost the 0). Response: “Check: 780 × 4.”", tools=[{"k": "column", "op": "÷", "a": 3120, "b": 4}],
          support=_S(["Make 3,120 with counters.", "Share into 4 groups, exchanging what is left.", "Each group: 780."], ["Bar of 3,120 in 4 equal parts: 780 each."], "“Share each place equally.”",
                     [{"k": "barmodel", "mode": "share", "total": 3120, "groups": 4, "each": 780}])),
    _gd26(intro="In this box we round 6,451,309 to the nearest 10,000.", steps=["It is between 6,450,000 and 6,460,000.", "Look at the thousands digit: 1.", "1 rounds down: 6,450,000."],
          point="6,451,309 is before the halfway point 6,455,000, so it is closer to 6,450,000.", ell="Frame: “It rounds to ___.”", tier2="Number line 6,450,000 to 6,460,000.",
          watch="Writing 6,460,000 or 6,500,000. Response: “Nearest 10,000: look at the thousands.”",
          tools=[{"k": "numberline", "from": 6450000, "to": 6460000, "step": 1000, "labels": "ends", "marks": [6451309, 6455000]}],
          support=_S(["Put 6,451,309 on a place value chart.", "Cover the digits after the ten thousands. The thousands digit is 1: round down."], ["Number line 6,450,000 to 6,460,000. Mark halfway and the number."],
                     "“Which ten thousand is it closer to?”", [{"k": "pvchart", "digits": "6,451,309"}])),
    _gd26(intro="In this box we add QR 2.50 and QR 1.25.", steps=["Riyals: 2 + 1 = 3.", "Dirhams: 50 + 25 = 75.", "QR 3.75."], point="We add riyals to riyals and dirhams to dirhams: 50 dirhams + 25 dirhams = 75 dirhams.",
          ell="Frame: “The total is QR ___.”", tier2="Notes and coins.", watch="Writing QR 3.30 (5 + 2 tenths, lost the hundredths). Response: “50 dirhams + 25 dirhams?”",
          tools=[{"k": "coins", "bills": [1, 1, 1], "coins": [50, 25], "total": False}],
          support=_S(["Lay out QR 2 and 50 dirhams, then QR 1 and 25 dirhams.", "Count the notes: QR 3. Count the coins: 75 dirhams."], ["Draw the notes and coins in 2 rows. Add each row."],
                     "“Riyals with riyals, dirhams with dirhams.”", [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 25]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g
L["prereq"] = [L["prereq"][i] for i in (1, 0, 2)]   # the wide check box prints first: make it Check A

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart arrowcards thousandgrid decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6}, {"k": "areamodel", "a": 6, "b": 9, "split": [[6], [5, 4]]}],
        [{"k": "column", "op": "÷", "a": 3120, "b": 4}, {"k": "barmodel", "mode": "share", "total": 3120, "groups": 4, "each": 780}, {"k": "pvchart", "digits": "3120", "cols": ["Th", "H", "T", "O"]}],
        [{"k": "numberline", "from": 6450000, "to": 6460000, "step": 1000, "labels": "ends", "marks": [6451309, 6455000]}, {"k": "pvchart", "digits": "6,451,309"}, {"k": "zoomline", "n": "6,451,309", "round": "10000"}],
        [{"k": "coins", "bills": [1, 1, 1], "coins": [50, 25], "total": False}, {"k": "coins", "bills": [1, 1, 1], "coins": [50, 25]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "0.60", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 600}, {"k": "decimalgrid", "shaded": 60}],
        [{"k": "pvchart", "digits": "0.307", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 307}, {"k": "numberline", "from": 0.3, "to": 0.31, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.307]}],
        [{"k": "pvchart", "digits": 40, "cols": ["T", "O"]}, {"k": "arrowcards", "n": "40"}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [40]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "23.507", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 23.5, "to": 23.51, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [23.507]}],
        [{"k": "pvchart", "digits": "43.027", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 43.02, "to": 43.03, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [43.027]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "7.08", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 7.0, "to": 7.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [7.08]}, {"k": "base10", "a": "7.08", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "50.6", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 50, "to": 51, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [50.6]}],
        [{"k": "pvchart", "digits": "2.50", "cols": ["T", "O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 120}, {"k": "decimalgrid", "shaded": 12}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "14.062", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 14.06, "to": 14.07, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [14.062]}],
        [{"k": "pvchart", "digits": "50.38", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 50.3, "to": 50.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [50.38]}],
        [{"k": "pvchart", "digits": "2.381", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 2.38, "to": 2.39, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [2.381]}, {"k": "base10", "a": "2.381", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "36.205", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "open": True, "from": 30, "to": 36, "jumps": [[30, 36, "+6"]]}, {"k": "base10", "a": 30, "b": 6, "op": "+"}],
        [{"k": "pvchart", "digits": "1.256", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 1.25, "to": 1.26, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [1.256]}, {"k": "base10", "a": "1.256", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "4.3", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.3]}, {"k": "base10", "a": "4.3", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "4.50", "cols": ["T", "O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 500}, {"k": "decimalgrid", "shaded": 50}],
        [{"k": "pvchart", "digits": "20.73", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 20.7, "to": 20.8, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [20.73]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "3.041", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 3.04, "to": 3.05, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3.041]}, {"k": "base10", "a": "3.041", "op": "show", "whole": "cube"}],
        [{"k": "pvchart", "digits": "61.059", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 61.05, "to": 61.06, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [61.059]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 54, "rows": 6}, {"k": "array", "rows": 9, "cols": 6}),
        ({"k": "barmodel", "mode": "share", "total": 3120, "groups": 4, "each": 780}, {"k": "column", "op": "÷", "a": 3120, "b": 4}),
        ({"k": "pvchart", "digits": "6,451,309"}, {"k": "numberline", "from": 6450000, "to": 6460000, "step": 1000, "labels": "ends", "marks": [6451309, 6455000]}),
        ({"k": "coins", "bills": [1, 1, 1], "coins": [50, 25]}, {"k": "coins", "bills": [1, 1, 1], "coins": [50, 25], "total": False}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 60}, {"k": "pvchart", "digits": "0.60", "cols": ["O", "t", "h"]}),
        ({"k": "pvchart", "digits": "0.307", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 307}),
        ({"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "digits": 40, "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "23.507", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 23.5, "to": 23.51, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [23.507]}),
        ({"k": "pvchart", "digits": "43.027", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 43.02, "to": 43.03, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [43.027]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "7.08", "cols": ["O", "t", "h"]}, {"k": "numberline", "from": 7.0, "to": 7.1, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [7.08]}),
        ({"k": "pvchart", "digits": "5.24", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 50, "to": 51, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [50.6]}),
        ({"k": "pvchart", "digits": "2.50", "cols": ["T", "O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 12}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "14.062", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 14.06, "to": 14.07, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [14.062]}),
        ({"k": "pvchart", "digits": "50.38", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 50.3, "to": 50.4, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [50.38]}),
        ({"k": "pvchart", "digits": "2.381", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 2.38, "to": 2.39, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [2.381]}),
        ({"k": "pvchart", "digits": "36.205", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "open": True, "from": 30, "to": 36, "jumps": [[30, 36, "+6"]]}),
        ({"k": "pvchart", "digits": "1.256", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 1.25, "to": 1.26, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [1.256]}),
        ({"k": "pvchart", "digits": "4.3", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 4, "to": 5, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [4.3]}),
        ({"k": "pvchart", "digits": "4.50", "cols": ["T", "O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 50}),
        ({"k": "pvchart", "digits": "20.73", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 20.7, "to": 20.8, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [20.73]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "3.041", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 3.04, "to": 3.05, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [3.041]}),
        ({"k": "pvchart", "digits": "61.059", "cols": ["T", "O", "t", "h", "th"]}, {"k": "numberline", "from": 61.05, "to": 61.06, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [61.059]}),
    ],
})
