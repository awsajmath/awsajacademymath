"""Grade 5 · Place value within 1 (G5 W05).
Sources: WRM Year 6 Spring Block 3 (Decimals) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
A decimal less than 1 is made of tenths, hundredths and thousandths; 10 of one place make 1 of the place to its left.
Read and write numbers from a place value chart (counters and digits), use 0 as a placeholder, break apart to
thousandths, give the value of a digit. Test formats practised: 4-option multiple choice, "circle all that apply",
True / False, "Explain". Simplified for Grade 5 (SPED / ELL). Year build yb73."""
from defs._yb73 import (N, attach, finish_warm, guide, gd, big, fr, frs, Wm, calc, mc, tf_rows, dchart, yes_no, lines,
                        PV_T)

C4 = ["O", "t", "h", "th"]
ch = lambda *v: dchart(C4, list(v), cw=118, r=23, short=True)
dg = lambda *v: dchart(C4, list(v), mode="digits", cw=130)
# Tim, 4 Dec: "Tens: [ ]" (never "1 tens"); short lines that never break in the middle of a phrase
READ = ('Ones: {B} &nbsp; Tenths: {B}', 'Hundredths: {B} &nbsp; Thousandths: {B}', "The number is {B}.")
DG = lambda d: {"k": "decimalgrid", "shaded": d}
PVD = lambda d: PV_T(d, ["O", "t", "h", "th"])

WARM4 = [
    calc("7 × 8 =", "56", "Multiply", "fluency"),
    calc("4,236 ÷ 6 =", "706", "Divide", "last week"),
    Wm(fr("Round 3,748,215 to the nearest million: {B}"), "4,000,000", "Round 3,748,215 to the nearest million.", "Rounding", "last month"),
    calc("0.3 + 0.4 =", "0.7", "Add decimals", "last term"),
]

L = dict(
    id="G5_Place_value_within_1", warm_h=30, check_h=46,
    tools=["pvchart", "decimalgrid", "numberline", "counters"],
    grade="Grade 5",
    title="Place value within 1",
    ican="I can read and write numbers less than 1 with tenths, hundredths and thousandths.",
    ccss="5.NBT.A.1, 5.NBT.A.3",
    wrm="WRM Year 6 · Spring Block 3 · Step 1",
    prereq=[
        dict(q=big("10 tenths = {B} one"), a="1", slide="10 tenths = ___ one"),
        dict(q=big("0.5 = {B} tenths"), a="5", slide="0.5 = ___ tenths"),
        dict(q=big("0.34 = 3 tenths and {B} hundredths"), a="4", slide="0.34 = 3 tenths and ___ hundredths"),
    ],
    intro=dict(
        vocab=[("tenth", "1 whole split into 10 equal parts: 0.1"), ("hundredth", "1 whole split into 100 equal parts: 0.01"),
               ("thousandth", "1 whole split into 1,000 equal parts: 0.001")],
        svg=ch(0, 2, 4, 1),
        rule="10 of a place make 1 of the place to its left. Read the chart from left to right.",
        stem="There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the sentences.", svg=ch(0, 3, 5, 2), work=frs(*READ), a="0 ones, 3 tenths, 5 hundredths, 2 thousandths; 0.352",
             notes="No ones: 0. Then 3 tenths, 5 hundredths, 2 thousandths: 0.352."),
        dict(wide=True, prompt="Complete. 10 counters make 1 counter to the left.",
             work=frs("10 thousandths = {B} hundredth", "10 hundredths = {B} tenth", "10 tenths = {B} one"), a="1; 1; 1",
             notes="0.001 × 10 = 0.01. 0.01 × 10 = 0.1. 0.1 × 10 = 1."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the number. Why do we write a 0?", svg=ch(0, 0, 6, 3), work=fr("The number is {B}.") + lines(1),
             a="0.063. There are no tenths, so we write 0 in the tenths."),
        dict(prompt="Break apart 0.381.", work=big("0.381 = {B} + {B} + {B}"), a="0.3 + 0.08 + 0.001"),
        dict(prompt="Write 0.208 in the chart.", svg=dg(None, None, None, None), a="0, 2, 0, 8"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the number.", svg=ch(0, 2, 5, 7), work=fr("The number is {B}."), a="0.257"),
        dict(stars=1, wide=True, prompt="Write the number.", svg=ch(0, 7, 0, 4), work=fr("The number is {B}."), a="0.704"),
        dict(stars=1, prompt="Write the value of the 9.", work=big("0.392") + fr("The 9 is worth {B}."), a="0.09 (9 hundredths)"),
        dict(stars=2, prompt="Complete.", work=frs("0.648 = 0.6 + {B} + 0.008", "0.405 = {B} + 0.005"), a="0.04; 0.4"),
        dict(stars=2, prompt="Circle all that have 3 hundredths.", work=mc(["0.135", "0.03", "0.3", "0.703"]),
             a="a) and b). 0.3 has 3 tenths. 0.703 has 3 thousandths."),
        dict(stars=2, wide=True, prompt="Circle True or False.", work=tf_rows("0.07 = 7 tenths", "10 thousandths = 1 hundredth", "0.4 = 0.400"),
             a="False (7 hundredths). True. True."),
        dict(stars=3, prompt="Use each digit once: 0, 3, 5, 8. Make the smallest number less than 1 with 3 decimal places.",
             work=fr("The number is {B}.") + lines(1), a="0.358 (0 ones, then 3, 5, 8 from the smallest).", multistep=True),
        dict(stars=3, wide=True, prompt="Jassim says: “0.07 is greater than 0.1 because 7 is greater than 1.” Explain why Jassim is wrong.",
             work=big("0.1 = {B} hundredths") + big("0.07 = {B} hundredths") + lines(1), a="10; 7. 0.1 is 10 hundredths, so 0.1 is greater."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number.", svg=ch(0, 4, 6, 3), work=fr("The number is {B}."), a="0.463"),
        dict(wide=True, prompt="Break apart 0.573.", work=big("0.573 = {B} + {B} + {B}"), a="0.5 + 0.07 + 0.003"),
    ],
)
L["student_intro"] = "In this lesson we will read and write numbers less than 1. We use tenths, hundredths and thousandths."
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 1 · Place value within 1"
L["guide_url"] = "https://drive.google.com/file/d/1F5JVbkNN5d1-W_YZnGOFwTSW_MFWKWCB/view"
L["guide"] = guide(
    one="A decimal less than 1 is built from tenths, hundredths and thousandths, and 10 of one place make 1 of the place to its left: “There are ___ ones, ___ tenths, ___ hundredths and ___ thousandths. The number is ___.”",
    dnm="An empty column still needs a 0 (0.063). The column gives the value: the 7 in 0.07 is 7 hundredths, not 7 tenths.",
    model="A place value chart (Ones . Tenths Hundredths Thousandths) with place value counters, then digits.",
    avoid="“More digits means bigger” (0.07 > 0.1); dropping the 0 placeholder (0.63 for 0.063).",
    strands=["multiply (fluency)", "divide (last week)", "rounding (last month)", "add decimals (last term)"],
    checks=["10 tenths = 1 one.", "0.5 = 5 tenths.", "0.34 = 3 tenths and 4 hundredths."],
    gate="if a student cannot read tenths and hundredths, stop: build 0.34 with counters and a hundred square first.",
    vocab=[("tenth", "1 whole in 10 equal parts: 0.1"), ("hundredth", "1 whole in 100 equal parts: 0.01"), ("thousandth", "1 whole in 1,000 equal parts: 0.001")],
    words=["“Which column is it in?”", "“What is it worth?”", "“Why do we need the 0?”"],
    routine="Point to each column → say its name → count the counters → write 1 digit per column → read the number.",
    route=["Exchange: 10 thousandths = 1 hundredth, 10 hundredths = 1 tenth.", "Read counters into the stem: 0.352.",
           "An empty column: write 0 (0.063).", "Break apart: 0.381 = 0.3 + 0.08 + 0.001.", "Value of a digit: the 9 in 0.392 is 0.09."],
    ido_watch=["<b>Writes 0.35 2 or 352:</b> “1 digit in each column, then the decimal point after the ones.”",
               "<b>Says 10 thousandths = 10 hundredths:</b> “10 small counters make 1 counter to the left.”"],
    talk="Partner A points to a column and says its name. Partner B says the digit and its value: “6 hundredths: 0.06.” Swap.",
    wedo_watch=["<b>Writes 0.63 for 0.063:</b> “How many tenths? Write that 0.”", "<b>Breaks apart 0.381 as 0.3 + 0.8 + 0.1:</b> “Which column is the 8 in?”"],
    stuck="Go back to real counters on a chart mat. Say each column name before writing.",
    indep="Check every student's first ★ problem within 2 minutes. Chart mats and counters on the tables.",
    skip="Protect: read a chart and the value of a digit (★). Leave the ★★★ problems if needed.",
    exits=["0.463. Shows: reads a chart to thousandths.", "0.5 + 0.07 + 0.003. Shows: breaks apart to thousandths."],
    show="A chart with 0 tenths, 6 hundredths, 3 thousandths. “What is the number, and why do we need the 0?”",
    stems="“There are ___ tenths, ___ hundredths and ___ thousandths.” “The ___ is worth ___.” “We write 0 because ___.”",
    support="Place value chart mats, place value counters (1, 0.1, 0.01, 0.001), a hundred square, digit cards.",
)
finish_warm(L, WARM4, "A times-table chart for box 1; grid paper for box 2; a place value chart for box 3; a hundred square for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: tenth, hundredth, thousandth.",
                      point="Each place is 10 times smaller than the place to its left: 1 one = 10 tenths, 1 tenth = 10 hundredths, 1 hundredth = 10 thousandths. That is why 10 counters exchange for 1 counter to the left.",
                      ell="Point along the chart: tenths, hundredths, thousandths. Stress the “-th” ending. Choral, partner, alone.",
                      student="“There are 0 ones, 2 tenths, 4 hundredths and 1 thousandth. The number is 0.241.”",
                      tier2="Chart mat and real counters. Cover all columns but one; say its name and count it.",
                      watch="Students who think more digits means bigger. Response: “Which column? 10 thousandths only make 1 hundredth.”")

attach(L, {
    "prereq": [
        N("In this problem we exchange tenths.", "10 tenths fill 1 whole, so 10 tenths = 1 one.", ["Count tenths: 0.1, 0.2 ... 1.", "Write 1."],
          "Frame: “10 tenths = 1 one.”", "A 10 grid: shade 10 columns.", "Writing 10. Response: “10 tenths make 1 one.”", tools=[DG(100)]),
        N("In this problem we read tenths.", "0.5 has 5 in the tenths column: 5 tenths.", ["Find the tenths column.", "Read the digit: 5."],
          "Frame: “0.5 = ___ tenths.”", "Hundred square: shade 5 columns.", "Writing 50. Response: “Which column is the 5 in?”", tools=[DG(50)]),
        N("In this problem we read hundredths.", "0.34 is 3 tenths and 4 hundredths.", ["3 in tenths.", "4 in hundredths."], "Frame: “3 tenths and ___ hundredths.”",
          "Hundred square: 3 columns and 4 squares.", "Writing 34. Response: “How many hundredths are left after the tenths?”",
          stuck="Gate: if hundredths are not secure, build 0.34 with counters first.", tools=[DG(34)]),
    ],
    "ido": [
        N("In this problem we read a chart.", "Each counter is worth its column: 3 counters of 0.1, 5 of 0.01, 2 of 0.001. Together 0.352.",
          ["Count the ones: 0.", "Count the tenths: 3.", "Hundredths: 5. Thousandths: 2.", "Write 0.352."],
          "Point to each column and say its name. Frame: “There are ___ tenths.”", "Chart mat and counters.",
          "Writing 352. Response: “Is there a whole one? Then where does the decimal point go?”", say="“Which column is it in?”", tools=[PVD("0.352")]),
        N("In this problem we exchange.", "Each place is 10 times the place to its right, so 10 counters make 1 counter to the left.",
          ["10 × 0.001 = 0.01.", "10 × 0.01 = 0.1.", "10 × 0.1 = 1."], "Frame: “10 ___ make 1 ___.”",
          "Real counters: swap 10 thousandths for 1 hundredth.", "Writing 10. Response: “10 small counters swap for 1 counter.”",
          say="“What is it worth?”", tools=[PVD("0.01")]),
    ],
    "wedo": [
        N("In this problem we use a 0.", "There are no tenths, so the tenths column needs a 0 to keep 6 in the hundredths: 0.063.",
          ["Ones: 0. Tenths: 0.", "Hundredths: 6. Thousandths: 3.", "Write 0.063.", "Say why the 0 is needed."],
          "Frame: “We write 0 because there are no tenths.”", "Point to the empty column.", "Writing 0.63. Response: “Then the 6 is in the tenths. Is that right?”",
          tools=[PVD("0.063")]),
        N("In this problem we break apart.", "0.381 is 3 tenths, 8 hundredths, 1 thousandth: 0.3 + 0.08 + 0.001.", ["3 tenths = 0.3.", "8 hundredths = 0.08.", "1 thousandth = 0.001."],
          "Frame: “0.381 = ___ + ___ + ___.”", "Digit cards in a chart.", "Writing 0.3 + 0.8 + 0.1. Response: “Which column is the 8 in?”", tools=[PVD("0.381")]),
        N("In this problem we write digits in a chart.", "0.208: 0 ones, 2 tenths, 0 hundredths, 8 thousandths.", ["Say each digit and its column.", "Write 1 digit per box."],
          "Frame: “The 2 is in the tenths.”", "Read the number aloud digit by digit.", "Leaving hundredths empty. Response: “Write the 0.”", tools=[PVD("0.208")]),
    ],
    "youdo": [
        N("In this problem we read a chart.", "2 tenths, 5 hundredths, 7 thousandths: 0.257.", ["Count each column.", "Write 1 digit per place.", "0.257."],
          "Frame: “The number is ___.”", "Counters on a mat.", "Writing 257. Response: “Ones first: 0.”", tell="“Start with the ones.”", tools=[PVD("0.257")]),
        N("In this problem we read a chart with an empty column.", "No hundredths, so write 0 there: 0.704.", ["Tenths: 7.", "Hundredths: 0.", "Thousandths: 4."],
          "Frame: “There are 0 hundredths.”", "Point to the empty column.", "Writing 0.74. Response: “Where did the 0 hundredths go?”",
          tell="“An empty column needs a 0.”", tools=[PVD("0.704")]),
        N("In this problem we find a digit's value.", "The 9 is in the hundredths column, so it is worth 9 hundredths: 0.09.", ["Find the 9.", "Say the column: hundredths.", "0.09."],
          "Frame: “The 9 is worth ___.”", "Write 0.392 in a chart.", "Writing 9 or 0.9. Response: “Which column is it in?”",
          tell="“Look at the column, not just the digit.”", tools=[PVD("0.392")]),
        N("In this problem we complete ways to break apart.", "0.648 = 0.6 + 0.04 + 0.008. 0.405 = 0.4 + 0.005 (0 hundredths).", ["Find the missing column.", "Write its value."],
          "Frame: “The 4 is worth ___.”", "Chart and digit cards.", "Writing 0.4 for the first. Response: “The 4 is in the hundredths.”",
          tell="“Check which column is missing.”", tools=[PVD("0.648")]),
        N("In this problem we circle all with 3 hundredths.", "0.135 and 0.03 have 3 in the hundredths column. 0.3 is tenths; 0.703 is thousandths.",
          ["Write each in a chart.", "Look at the hundredths column.", "Circle a) and b)."], "Frame: “The 3 is in the ___ column.”",
          "A chart for each number.", "Circling 0.3. Response: “0.3: which column is the 3 in?”", tell="“Check every one.”", tools=[PVD("0.135")]),
        N("In this problem we check 3 sentences.", "0.07 is 7 hundredths (false). 10 thousandths = 1 hundredth (true). 0.4 = 0.400: 0 hundredths and 0 thousandths add nothing (true).",
          ["Check each in a chart.", "Circle False, True, True."], "Frame: “It is false because ___.”", "Chart mat.",
          "Circling False for 0.4 = 0.400. Response: “What do the 0s add?”", tell="“Use the chart to check.”", tools=[PVD("0.4")]),
        N("In this problem we make the smallest number.", "Less than 1 means 0 ones. The smallest digit goes in the biggest place: 0.358.",
          ["Put 0 in the ones.", "Smallest digit in tenths: 3.", "Then 5, then 8.", "0.358."], "Frame: “The smallest digit goes in the tenths.”",
          "Digit cards on a chart.", "Writing 0.853. Response: “Which place is worth most?”", tell="“The tenths are worth the most.”",
          reveals="Uses place value to order. Skip if overloaded.", tools=[PVD("0.358")]),
        N("In this problem we explain Jassim's mistake.", "0.1 = 10 hundredths and 0.07 = 7 hundredths, so 0.1 is greater. Compare the same place.",
          ["0.1 = 10 hundredths.", "0.07 = 7 hundredths.", "10 > 7."], "Frame: “Jassim is wrong because ___.”", "Hundred square: shade both.",
          "Agreeing with Jassim. Response: “Which is bigger: 1 tenth or 7 hundredths? Shade them.”", tell="“Compare the same column.”",
          reveals="Compares by place value. Skip if overloaded.", tools=[DG(10)]),
    ],
    "exit": [
        N("In this problem we read a chart.", "4 tenths, 6 hundredths, 3 thousandths: 0.463.", ["Count each column."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 463. Note it.", reveals="Reads a chart to thousandths."),
        N("In this problem we break apart.", "0.573 = 0.5 + 0.07 + 0.003.", ["Say each column."], "Read the question aloud.",
          "Read aloud.", "Writing 0.5 + 0.7 + 0.3. Note it.", reveals="Knows the value of each digit."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _pv(num):
    t, h, th = num[2], num[3], num[4]
    return SC([f"Put {t} tenth, {h} hundredth and {th} thousandth counters on a place value chart.", "Read each column from left to right." + (" An empty column gets a 0." if "0" in (t, h, th) else ""),
               f"Write the digits after the point: {num}."],
              [f"Decimal grid: {t} columns (tenths) and {h} small squares (hundredths) shaded = {int(t) * 10 + int(h)} hundredths.", f"Then {th} thousandths more: {num}."],
              "“Each counter's column gives its value. 10 of a place make 1 of the place to its left.”", [PVD(num), DG(int(t) * 10 + int(h))])
_support(L, {
    "prereq": [SC(["Put 10 tenth counters in the tenths column.", "Swap them for 1 one counter."], ["Bar of 1 whole cut into 10 tenths."], "“10 tenths make 1 whole.”", [{"k": "fractionbar", "den": 10, "shaded": 10}, PVD("1")]),
               SC(["Shade 5 parts of a 10-part strip.", "5 tenths is half the strip: 0.5."], ["Number line 0 to 1 in tenths: 0.5 is the 5th tick mark."], "“0.5 is 5 tenths.”", [{"k": "fractionbar", "den": 10, "shaded": 5}, PVD("0.5")]),
               SC(["Shade 34 squares on a hundred grid: 3 full columns and 4 more.", "3 columns = 3 tenths; 4 squares = 4 hundredths."], ["Place value chart: 3 tenths, 4 hundredths."], "“A column of the grid is 1 tenth = 10 hundredths.”", [DG(34), PVD("0.34")])],
    "ido": [_pv("0.352"),
            SC(["Put 10 thousandth counters together; swap for 1 hundredth.", "10 hundredths: swap for 1 tenth. 10 tenths: swap for 1 one."], ["Draw the chart with arrows: × 10 to the left each time."],
               "“10 of a place make 1 of the next place to the left.”", [PVD("0.001"), DG(10)])],
    "wedo": [_pv("0.063"),
             SC(["Build 0.381 with counters: 3 tenths, 8 hundredths, 1 thousandth.", "Pull each column apart: 0.3, 0.08, 0.001."], ["Bar: 0.381 split into 3 parts: 0.3 + 0.08 + 0.001."], "“Each column is one part.”", [PVD("0.381")]),
             _pv("0.208")],
    "youdo": [_pv("0.257"), _pv("0.704"),
              SC(["Build 0.392 with counters.", "The 9 sits in the hundredths column: 9 hundredths = 0.09."], ["Hundred grid: 9 small squares (hundredths) shaded."], "“The column gives the value of the digit.”", [PVD("0.392"), DG(9)]),
              SC(["Build 0.648 and 0.405 with counters.", "Take each column out on its own."], ["Bar: 0.648 = 0.6 + 0.04 + 0.008; 0.405 = 0.4 + 0 + 0.005."], "“An empty column adds nothing.”", [PVD("0.648"), PVD("0.405")]),
              SC(["Build each number with counters.", "Look only at the hundredths column: which have 3 counters?"], ["Write each number in a place value chart; circle the hundredths digit."], "“3 hundredths means a 3 in the hundredths column.”",
                 [PVD("0.135"), PVD("0.03")]),
              SC(["0.07: 7 hundredth counters, not tenths.", "10 thousandths swap for 1 hundredth.", "0.4 and 0.400: the same 4 tenths, the 0s add nothing."], ["Hundred grid: 7 small squares for 0.07; 4 columns for 0.4."],
                 "“Zeros at the end do not change the value.”", [DG(7), DG(40)]),
              SC(["Digit cards 0, 3, 5, 8.", "0 in the ones (less than 1). Put the smallest digit in the tenths, then the next."], ["Chart: 0 . 3 5 8."], "“The biggest place gets the smallest digit for the smallest number.”", [PVD("0.358")]),
              SC(["Shade 0.1 (1 column = 10 squares) and 0.07 (7 squares) on two hundred grids.", "10 squares is more than 7."], ["Number line 0 to 0.1 in hundredths: 0.07 is before 0.1."], "“Compare in the same unit: 10 hundredths and 7 hundredths.”",
                 [DG(10), DG(7), {"k": "numberline", "from": 0, "to": 0.1, "step": 0.01, "labels": "ends", "marks": [0.07]}])],
    "exit": [_pv("0.463"), SC(["Build 0.573 with counters.", "Pull each column apart: 0.5, 0.07, 0.003."], ["Bar: 0.573 = 0.5 + 0.07 + 0.003."], "“Each column is one part.”", [PVD("0.573")])],
}, [
    dict(intro="In this box we multiply 7 by 8.", point="7 × 8 is 7 groups of 8: 5 eights (40) and 2 eights (16): 56.", steps=["5 × 8 = 40.", "2 × 8 = 16.", "40 + 16 = 56."],
         ell="Frame: “7 times 8 is ___.”", tier2="Multiplication chart: the 8 column.", watch="Saying 54 or 63. Response: “5 eights and 2 eights.”",
         tools=[{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}],
         support=SC(["Make 7 rows of 8 cubes.", "Split: 5 rows (40) and 2 rows (16): 56."], ["Array 7 by 8 split after 5 rows."], "“Split a hard fact into 2 easy facts.”",
                    [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}])),
    dict(intro="In this box we divide by 6.", point="Share each place: 42 hundreds ÷ 6 = 7 hundreds; 3 tens ÷ 6 = 0 r 3; 36 ones ÷ 6 = 6: 706.", steps=["42 ÷ 6 = 7.", "3 ÷ 6 = 0: write 0.", "36 ÷ 6 = 6."],
         ell="Frame: “4,236 divided by 6 is ___.”", tier2="Place value counters in 6 groups.", watch="Writing 76 (no 0). Response: “What goes in the tens?”",
         tools=[{"k": "column", "op": "÷", "a": "4,236", "b": 6}],
         support=SC(["Show 4,236 with counters. Share into 6 groups.", "4 thousands: exchange for 40 hundreds (42 hundreds): 7 each.", "3 tens will not share: exchange for 30 ones, 36 ones: 6 each."],
                    ["Bar of 4,236 in 6 equal parts: 706 each."], "“When a place will not share, we write 0 and exchange.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,236"}, {"k": "column", "op": "÷", "a": "4,236", "b": 6}])),
    dict(intro="In this box we round to the nearest million.", point="3,748,215 is between 3 million and 4 million; 748 thousand is past halfway (500 thousand): 4,000,000.",
         steps=["Find the millions on each side.", "Halfway is 3,500,000.", "3,748,215 is past halfway: 4,000,000."], ell="Frame: “It rounds to ___.”", tier2="Number line 3,000,000 to 4,000,000.",
         watch="Writing 3,000,000. Response: “Is it past halfway?”", tools=[{"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": [3000000, 3500000, 4000000], "marks": [3748215]}],
         support=SC(["Show 3,748,215 on a place value chart.", "Look at the hundred thousands: 7 is 5 or more: round up."], ["Number line 3,000,000 to 4,000,000; mark 3,748,215 nearer 4,000,000."], "“Round to the closer million.”",
                    [{"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": [3000000, 3500000, 4000000], "marks": [3748215]}])),
    dict(intro="In this box we add tenths.", point="3 tenths and 4 tenths make 7 tenths: 0.7.", steps=["3 + 4 = 7.", "7 tenths = 0.7."],
         ell="Frame: “3 tenths and 4 tenths is ___ tenths.”", tier2="Tenths strip.", watch="Writing 0.07. Response: “Tenths stay in the tenths place.”",
         tools=[{"k": "decimalgrid", "shaded": 30, "shaded2": 40}],
         support=SC(["Put 3 and then 4 tenth counters on a chart.", "Count: 7 tenths = 0.7."], ["Tenths strip: shade 3, then 4 more."], "“We count tenths: 7 tenths.”",
                    [{"k": "decimalgrid", "shaded": 30, "shaded2": 40}, {"k": "fractionbar", "den": 10, "shaded": 7}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart thousandgrid decimalgrid fractionbar numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "split": 5, "showTotal": True}, {"k": "multchart", "col": 8, "hit": [7, 8]}, {"k": "areamodel", "a": 7, "b": 8, "split": [[7], [5, 3]]}],
        [{"k": "column", "op": "÷", "a": "4,236", "b": 6}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,236"}, {"k": "base10", "a": 4236, "op": "show"}],
        [{"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": [3000000, 3500000, 4000000], "marks": [3748215]}, {"k": "zoomline", "n": "3748215", "round": "1000000"}, {"k": "pvchart", "digits": "3,748,215", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}],
        [{"k": "decimalgrid", "shaded": 30, "shaded2": 40}, {"k": "fractionbar", "den": 10, "shaded": 7}, {"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "1", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 1000}, {"k": "decimalgrid", "shaded": 100}],
        [{"k": "pvchart", "digits": "0.5", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 500}, {"k": "decimalgrid", "shaded": 50}],
        [{"k": "pvchart", "digits": "0.34", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 340}, {"k": "decimalgrid", "shaded": 34}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": "0.352", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 352}, {"k": "decimalgrid", "shaded": 35}],
        [{"k": "pvchart", "digits": "0.01", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 10}, {"k": "decimalgrid", "shaded": 10}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": "0.063", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 63}, {"k": "decimalgrid", "shaded": 6}],
        [{"k": "pvchart", "digits": "0.381", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 381}, {"k": "numberline", "from": 0.38, "to": 0.39, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.381]}],
        [{"k": "pvchart", "digits": "0.208", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 208}, {"k": "decimalgrid", "shaded": 20}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": "0.257", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 257}, {"k": "decimalgrid", "shaded": 25}],
        [{"k": "pvchart", "digits": "0.704", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 704}, {"k": "decimalgrid", "shaded": 70}],
        [{"k": "pvchart", "digits": "0.392", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 392}, {"k": "decimalgrid", "shaded": 9}],
        [{"k": "pvchart", "digits": "0.648", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 648}, {"k": "numberline", "from": 0.64, "to": 0.65, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.648]}],
        [{"k": "pvchart", "digits": "0.135", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 135}, {"k": "numberline", "from": 0.13, "to": 0.14, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.135]}],
        [{"k": "pvchart", "digits": "0.4", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 400}, {"k": "decimalgrid", "shaded": 7}],
        [{"k": "pvchart", "digits": "0.358", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 358}, {"k": "numberline", "from": 0.35, "to": 0.36, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.358]}],
        [{"k": "pvchart", "digits": "0.10", "cols": ["O", "t", "h"]}, {"k": "thousandgrid", "shaded": 100}, {"k": "decimalgrid", "shaded": 10}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "0.463", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 463}, {"k": "decimalgrid", "shaded": 46}],
        [{"k": "pvchart", "digits": "0.573", "cols": ["O", "t", "h", "th"]}, {"k": "thousandgrid", "shaded": 573}, {"k": "numberline", "from": 0.57, "to": 0.58, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.573]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,236"}, {"k": "column", "op": "÷", "a": "4,236", "b": 6}),
        ({"k": "pvchart", "digits": "3,748,215", "cols": ["M", "HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 3000000, "to": 4000000, "step": 100000, "labels": [3000000, 3500000, 4000000], "marks": [3748215]}),
        ({"k": "pvchart", "digits": "0.3", "cols": ["O", "t"]}, {"k": "decimalgrid", "shaded": 30, "shaded2": 40}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "1", "cols": ["O", "t", "h", "th"]}, {"k": "fractionbar", "den": 10, "shaded": 10}),
        ({"k": "pvchart", "digits": "0.5", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "5/10", "show": "?", "answer": "5/10"}]}),
        ({"k": "decimalgrid", "shaded": 34}, {"k": "pvchart", "digits": "0.34", "cols": ["O", "t", "h", "th"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "0.352", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 35}),
        ({"k": "pvchart", "digits": "0.001", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 10}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "0.063", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 6}),
        ({"k": "pvchart", "digits": "0.381", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0.38, "to": 0.39, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.381]}),
        ({"k": "pvchart", "digits": "0.208", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 20}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "0.257", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 25}),
        ({"k": "pvchart", "digits": "0.704", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 70}),
        ({"k": "pvchart", "digits": "0.392", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 9}),
        ({"k": "pvchart", "digits": "0.648", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0.64, "to": 0.65, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.648]}),
        ({"k": "pvchart", "digits": "0.135", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0.13, "to": 0.14, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.135]}),
        ({"k": "pvchart", "digits": "0.4", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 7}),
        ({"k": "pvchart", "digits": "0.358", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0.35, "to": 0.36, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.358]}),
        ({"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0, "to": 0.1, "step": 0.01, "labels": "ends", "marks": [0.07]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "0.463", "cols": ["O", "t", "h", "th"]}, {"k": "decimalgrid", "shaded": 46}),
        ({"k": "pvchart", "digits": "0.573", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": 0.57, "to": 0.58, "step": 0.001, "decimals": 3, "labels": "ends", "marks": [0.573]}),
    ],
})
