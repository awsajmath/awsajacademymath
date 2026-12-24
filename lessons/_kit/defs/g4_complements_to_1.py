"""Grade 4 · Complements to 1.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). The hundred square is 1 whole: the shaded part and the part we still need make 100
hundredths = 1. A complement to 1 mirrors a bond to 100 (21 + 79 = 100, so 0.21 + 0.79 = 1) or to 1,000 for
thousandths. Reason with bonds, not column subtraction. Biggest error: bonding each column to 10 (0.22 + 0.88).
Pictures are our own: hundred squares in 2 colors, bar models. Test formats: multiple choice, "circle all that apply",
True / False with "Explain", a multi-step problem with its own working grid. Year build yb68."""
from defs._yb68_dec import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, sq, mbar,
                            DG, PVC, PVC3)

BAR = lambda a: mbar(1, [a, None], w=600, h=74, fs=34)

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(big("3 hours = {B} minutes"), "180", "3 hours = ___ minutes", "Time", "last term"),
    Wm(wq("Find the lines of symmetry.") + big("A square has {B} lines of symmetry."), "4", "A square has ___ lines of symmetry.", "Symmetry", "last month"),
    Wm(wq("Write the fraction as a decimal.") + big("3/4 = {B}"), "0.75", "Write 3 quarters as a decimal.", "Fractions and decimals", "last term"),
]

L = dict(
    id="G4_Complements_to_1", warm_h=30, check_h=46,
    tools=["decimalgrid", "barmodel", "pvchart", "numberline"],
    grade="Grade 4",
    title="Complements to 1",
    ican="I can find the number that adds to a decimal to make 1 whole.",
    ccss="5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 2",
    prereq=[
        dict(q=wq("Complete.") + fr("7 + {B} = 10"), a="3", slide="7 + ___ = 10"),
        dict(q=wq("Complete.") + fr("21 + {B} = 100"), a="79", slide="21 + ___ = 100"),
        dict(q=wq("Complete.") + fr("0.2 = {B} hundredths"), a="20", slide="0.2 is how many hundredths?"),
    ],
    intro=dict(
        vocab=[("whole", "all of it: 1"), ("complement", "what we add to make 1 whole"),
               ("hundredths", "1 of 100 equal parts: 0.01")],
        svg=sq(20, 80),
        rule="The hundred square is 1 whole. 20 hundredths + 80 hundredths = 100 hundredths = 1 whole. So 0.2 + 0.8 = 1. The complement of 0.2 is 0.8.",
        stem="___ hundredths + ___ hundredths = 100 hundredths, so 0.___ + 0.___ = 1.",
    ),
    ido=[
        dict(prompt="The square is 1 whole. Find the complement to 1.", svg=sq(30), work=fr("0.3 + {B} = 1"), a="0.7",
             notes="30 hundredths are shaded. 70 hundredths are white. 30 + 70 = 100 hundredths = 1 whole, so 0.3 + 0.7 = 1."),
        dict(prompt="Use the bond to 100.", svg=sq(43), work=frs("43 + {B} = 100", "0.43 + {B} = 1"), a="57; 0.57",
             notes="43 + 57 = 100. 43 hundredths + 57 hundredths = 100 hundredths = 1 whole, so 0.43 + 0.57 = 1."),
        dict(prompt="Use the bond to 1,000.", work=frs("744 + {B} = 1,000", "0.744 + {B} = 1"), a="256; 0.256",
             notes="744 + 256 = 1,000. 744 thousandths + 256 thousandths = 1,000 thousandths = 1 whole, so 0.744 + 0.256 = 1."),
    ],
    wedo=[
        dict(prompt="The square is 1 whole. Find the complement to 1.", svg=sq(35), work=fr("0.35 + {B} = 1"), a="0.65"),
        dict(prompt="Complete the bar model.", svg=BAR(0.49), work=fr("0.49 + {B} = 1"), a="0.51"),
        dict(prompt="Fatima says: “0.22 + 0.88 = 1.” Circle True or False. Explain.", work=TF + fr("0.22 + {B} = 1"),
             a="False. 22 + 88 = 110 hundredths, more than 1. 0.22 + 0.78 = 1."),
        dict(prompt="What is the complement of 0.6 to 1? Circle it.", work=mc(["0.4", "0.04", "4", "0.5"]), a="a) 0.4"),
    ],
    youdo=[
        dict(stars=1, prompt="The square is 1 whole. Find the complement to 1.", svg=sq(70), work=fr("0.7 + {B} = 1"), a="0.3"),
        dict(stars=1, prompt="The square is 1 whole. Find the complement to 1.", svg=sq(25), work=fr("0.25 + {B} = 1"), a="0.75"),
        dict(stars=1, prompt="Use the bond to 100.", work=frs("64 + {B} = 100", "0.64 + {B} = 1"), a="36; 0.36"),
        dict(stars=2, prompt="Circle all the pairs that make 1.", work=choices(["0.12 + 0.88", "0.3 + 0.8", "0.21 + 0.79", "0.45 + 0.65"]),
             a="0.12 + 0.88 and 0.21 + 0.79"),
        dict(stars=2, prompt="Complete.", work=frs("1 = 0.01 + {B}", "1 = 0.999 + {B}"), a="0.99; 0.001"),
        dict(stars=2, prompt="Complete the bar model.", svg=BAR(0.236), work=fr("0.236 + {B} = 1"), a="0.764"),
        dict(stars=3, prompt="A ribbon is 1 m long. Piece A is 0.4 m. Piece B is 0.04 m. Piece C is 0.004 m. Find the length of piece D.",
             work=frs("A + B + C = {B} m", "D = {B} m"), a="0.444 m; D = 0.556 m", multistep=True),
        dict(stars=3, prompt="Sara has QR 1. She buys a pen for QR 0.65. How much money is left?", svg=BAR(0.65),
             work=fr("QR {B}"), a="QR 0.35"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("0.58 + {B} = 1", "58 + {B} = 100"), a="0.42; 42"),
        dict(wide=True, prompt="A ribbon is 1 m long. One piece is 0.385 m. How long is the rest?", work=fr("{B} m"), a="0.615 m"),
    ],
)
L["student_intro"] = "In this lesson we will find the number that adds to a decimal to make 1 whole."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a paper square to fold for box 3 and a fraction wall for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 2 · Complements to 1"
L["guide_url"] = "https://drive.google.com/file/d/1LsoL5D_PhHvjt_TRbkTszx3kH3oQQjfq/view"
L["guide"] = guide(
    one="A decimal and its complement add to make 1 whole, just like a bond to 100: “___ hundredths + ___ hundredths = 100 hundredths = 1 whole, so 0.__ + 0.__ = 1.”",
    dnm="The hundredths must make 100, not 10: 0.22 + 0.88 is 110 hundredths, too much. The whole is 1, so the answer is 0.79, not 79.",
    model="A hundred square = 1 whole (shaded part + white part), then a bar model with 1 on top; the bond to 100 or 1,000 beside it.",
    avoid="Formal column subtraction: reason with bonds and the hundred square.",
    strands=["multiplication facts (fluency)", "time (last term)", "symmetry (last month)", "fractions and decimals (last term)"],
    checks=["7 + 3 = 10.", "21 + 79 = 100.", "0.2 = 20 hundredths."],
    gate="if bonds to 100 are not fluent, practice “21 + ? = 100” on a hundred square first. Then name the same square in hundredths.",
    vocab=[("whole", "all of it: 1"), ("complement", "what we add to make 1 whole"), ("hundredths", "1 of 100 equal parts: 0.01")],
    words=["“The whole square is 1. How much is shaded?”", "“How many hundredths do we still need to make 1?”",
           "“What is the bond to 100? So what is the bond to 1?”", "“Do the hundredths make 100? How do you know?”"],
    routine="Read it. Shade or point to it. Say the bond to 100. Say the complement to 1. Check: do the parts fill the whole?",
    route=["The hundred square is 1 whole.", "Shade 30 hundredths; “how many to fill it?”", "Say it 2 ways: 30 + 70 = 100, so 0.3 + 0.7 = 1.",
           "Bond to 100, then the decimal: 43 + 57, 0.43 + 0.57.", "Bar model with 1 on top for a missing part.", "Only then thousandths: 0.744 + 0.256 = 1."],
    ido_watch=["<b>Writes 70 not 0.7:</b> “The square is 1. So 70 hundredths is 0.70 = 0.7.”",
               "<b>Bonds each column to 10:</b> “Do the hundredths make 100? 22 + 88 = 110.”"],
    talk="Partner A shades a hundred square and says the decimal. Partner B says the complement to 1. Swap.",
    wedo_watch=["<b>Agrees with Fatima:</b> “Count the hundredths: 22 + 88. Is it 100?”", "<b>Circles 0.04:</b> “0.6 is 6 tenths. How many tenths make 1?”"],
    stuck="Give a hundred square. Shade the number. Count the white squares in 10s, then 1s. Say the decimal.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The ribbon problem has a grid to work on.",
    skip="Protect: complements in tenths and hundredths with the hundred square. Leave thousandths (★★ 5, 6) and the ribbon (★★★ 7) until hundredths are secure.",
    exits=["0.42; 42 hundredths.", "0.615 m (385 + 615 = 1,000)."],
    show="Show Fatima's “0.13 + 0.97 = 1.” “Do you agree? Prove it.” No: 13 + 87 = 100, so 0.13 + 0.87 = 1.",
    stems="“___ hundredths + ___ hundredths = 100 hundredths.” “0.___ + 0.___ = 1.” “The complement of ___ is ___.”",
    support="Hundred squares, colored pencils, a bar model card, a place value chart, a number line from 0 to 1.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: whole, complement and hundredths.",
                      point="The hundred square is 1 whole. The shaded part and the white part fill it: 20 hundredths + 80 hundredths = 100 hundredths = 1. So 0.2 + 0.8 = 1.",
                      ell="Point to the whole square: “whole”. Point to the white part: “complement: it completes the whole”. Students echo.",
                      student="“20 hundredths + 80 hundredths = 100 hundredths. 0.2 + 0.8 = 1.” Choral, partner, alone.",
                      tier2="Shade 20 squares in one color and the rest in another. Count the white squares in 10s.",
                      watch="Students who say “complement” means a nice word. Response: “Complement completes. It makes the whole.”")

attach(L, {
    "prereq": [
        N("In this problem we find a bond to 10.", "7 and 3 make 10: a whole ten frame.", ["Start at 7.", "Count on to 10: 3."],
          "Frame: “7 + ___ = 10.”", "Fill a ten frame: 7 red, count the empty spaces.", "Writing 17. Response: “7 and what make 10?”",
          tools=[{"k": "tenframe", "count": 7}]),
        N("In this problem we find a bond to 100.", "21 + 79 = 100: 21 up to 30 is 9, 30 up to 100 is 70.", ["21 to 30: 9.", "30 to 100: 70.", "9 + 70 = 79."],
          "Frame: “21 + ___ = 100.”", "Hundred square: shade 21, count the white squares.", "Writing 89 (tens make 10, ones make 10). Response: “Check: 21 + 89 = 110.”",
          tools=[DG(21)]),
        N("In this problem we write tenths as hundredths.", "1 tenth is 10 hundredths, so 2 tenths are 20 hundredths: 0.2 = 0.20.", ["0.2 is 2 tenths.", "1 tenth = 10 hundredths.", "2 tenths = 20 hundredths."],
          "Frame: “0.2 = ___ hundredths.”", "Hundred square: shade 2 columns, count the small squares.", "Writing 2. Response: “Count the small squares.”",
          tools=[DG(20)]),
    ],
    "ido": [
        N("In this problem we use a hundred square.", "30 hundredths are shaded, 70 are white. Together they fill 1 whole: 0.3 + 0.7 = 1.",
          ["Count the shaded: 30 hundredths = 0.3.", "Count the white: 70 hundredths = 0.7.", "0.3 + 0.7 = 1."], "Frame: “30 hundredths + 70 hundredths = 100 hundredths.”",
          "Shade the square yourself; count the white columns.", "Writing 70. Response: “The square is 1 whole. 70 hundredths is 0.7.”",
          say="“The whole square is 1. How much is shaded? How much do we still need?”", tools=[DG(30)]),
        N("In this problem we use a bond to 100.", "43 + 57 = 100. 43 hundredths + 57 hundredths = 100 hundredths = 1 whole, so 0.43 + 0.57 = 1.",
          ["43 + 57 = 100.", "Say it in hundredths.", "0.43 + 0.57 = 1."], "Frame: “43 + 57 = 100, so 0.43 + 0.57 = 1.”",
          "Count on from 43: to 50 is 7, to 100 is 50.", "Writing 0.67 (bonds each column to 10). Response: “Check: 43 + 67 = 110.”", tools=[DG(43)]),
        N("In this problem we use a bond to 1,000.", "744 + 256 = 1,000. Thousandths work the same: 0.744 + 0.256 = 1.",
          ["744 to 750: 6.", "750 to 1,000: 250.", "6 + 250 = 256, so 0.256."], "Frame: “744 + 256 = 1,000, so 0.744 + 0.256 = 1.”",
          "Number line: 744, 750, 1,000.", "Writing 0.366 (each digit to 10). Response: “Check the sum: is it 1,000 thousandths?”",
          tools=[PVC3(0.744)]),
    ],
    "wedo": [
        N("In this problem we find a complement on a square.", "35 hundredths are shaded; 65 are white. 35 + 65 = 100, so 0.35 + 0.65 = 1.",
          ["Shaded: 0.35.", "White: count 10s then 1s: 65.", "0.35 + 0.65 = 1."], "Frame: “The complement of 0.35 is ___.”",
          "Count the white squares in 10s, then 1s.", "Writing 0.75 (5 + 5, 3 + 7). Response: “Is 35 + 75 = 100?”", tools=[DG(35)]),
        N("In this problem we complete a bar model.", "The whole bar is 1. One part is 0.49. The other part is what makes 1: 0.51.",
          ["The whole is 1.", "49 + 51 = 100.", "The part is 0.51."], "Frame: “0.49 + ___ = 1.”",
          "Shade 49 on a hundred square and count the rest.", "Writing 0.61. Response: “49 + 61 = 110. Too much.”",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.49, None]}]),
        N("In this problem we check Fatima's answer.", "22 + 88 = 110 hundredths: more than 1 whole. Fatima made each column 10. 22 + 78 = 100, so 0.22 + 0.78 = 1.",
          ["Add the hundredths: 22 + 88 = 110.", "110 is not 100: False.", "22 + 78 = 100, so 0.78."], "Frame: “False, because 22 + 88 = ___ hundredths.”",
          "Shade 22, then 88 more: it does not fit.", "Circling True. Response: “Do the hundredths make 100?”", tools=[DG(22)]),
        N("In this problem we choose the complement.", "0.6 is 6 tenths. 6 tenths + 4 tenths = 10 tenths = 1. So 0.4.",
          ["0.6 = 6 tenths.", "6 + 4 = 10 tenths.", "Circle 0.4."], "Frame: “0.6 + 0.4 = 1.”",
          "Hundred square: shade 6 columns.", "Circling 4. Response: “The whole is 1, not 10.”", tools=[DG(60)]),
    ],
    "youdo": [
        N("In this problem we find a complement on a square.", "70 hundredths shaded, 30 white: 0.7 + 0.3 = 1.", ["Count the white squares: 30.", "30 hundredths = 0.3."],
          "Frame: “0.7 + ___ = 1.”", "Count the white columns: 3 tenths.", "Writing 30. Response: “The square is 1. 30 hundredths is 0.3.”",
          tell="“The square is 1 whole. Count what is white.”", tools=[DG(70)]),
        N("In this problem we find a complement on a square.", "25 hundredths shaded, 75 white: 0.25 + 0.75 = 1.", ["Count the white: 75.", "Write 0.75."],
          "Frame: “The complement of 0.25 is ___.”", "Count the white squares in 10s, then 1s.", "Writing 0.85 (each digit to 10). Response: “Check: 25 + 85?”",
          tell="“The hundredths must make 100.”", tools=[DG(25)]),
        N("In this problem we use a bond to 100.", "64 + 36 = 100, so 0.64 + 0.36 = 1.", ["64 + 36 = 100.", "0.64 + 0.36 = 1."],
          "Frame: “64 + 36 = 100, so ___.”", "Count on from 64: 6 to 70, then 30 to 100.", "Writing 46. Response: “Check: 64 + 46 = 110.”",
          tell="“Find the bond to 100 first.”", tools=[DG(64)]),
        N("In this problem we circle all the pairs that make 1.", "12 + 88 = 100 and 21 + 79 = 100. 0.3 + 0.8 = 1.1 and 0.45 + 0.65 = 1.1.",
          ["Add each pair in hundredths.", "100 hundredths = 1: circle it.", "Check all 4."], "Frame: “___ + ___ = 100 hundredths.”",
          "Write each decimal as hundredths first.", "Circling only 1. Response: “There can be more than 1. Check every pair.”",
          tell="“Check every pair. There can be more than 1.”", tools=[DG(12), DG(21)]),
        N("In this problem we find complements with 0 tenths.", "0.01 + 0.99 = 1 (1 + 99 = 100). 0.999 + 0.001 = 1 (999 + 1 = 1,000).",
          ["1 + 99 = 100, so 0.99.", "999 + 1 = 1,000, so 0.001."], "Frame: “1 = 0.01 + ___.”",
          "Hundred square: 1 shaded, 99 white.", "Writing 0.9 for 0.01. Response: “0.01 + 0.9 = 0.91. Not 1.”",
          tell="“Count how many places after the point.”", tools=[DG(1)]),
        N("In this problem we complete a bar model with thousandths.", "236 + 764 = 1,000, so 0.236 + 0.764 = 1.",
          ["236 to 240: 4.", "240 to 1,000: 760.", "4 + 760 = 764, so 0.764."], "Frame: “236 + ___ = 1,000.”",
          "Number line: 236, 240, 1,000.", "Writing 0.874 (each digit to 10). Response: “Check: is it 1,000 thousandths?”",
          tell="“With 3 decimal places, make 1,000.”", tools=[PVC3(0.236)]),
        N("In this problem we solve a 2-step ribbon problem.", "A + B + C = 0.4 + 0.04 + 0.004 = 0.444 m. D is the complement: 0.444 + 0.556 = 1.",
          ["1. Add A, B and C: 0.444 m.", "2. 444 + 556 = 1,000.", "3. D = 0.556 m."], "Frame: “A, B and C are ___ m. D is ___ m.”",
          "Place value chart: put 4 in the tenths, hundredths and thousandths.", "Writing 0.012 (4 + 4 + 4). Response: “Each 4 is in a different place.”",
          tell="“Step 1: add 3 pieces. Step 2: find the complement to 1 m.”", tools=[PVC3(0.444)]),
        N("In this problem we find the money left.", "QR 1 is the whole. 0.65 + 0.35 = 1, so QR 0.35 is left.",
          ["The whole is QR 1.", "65 + 35 = 100.", "QR 0.35 is left."], "Frame: “QR 0.65 + QR ___ = QR 1.”",
          "Use 100 dirham coins: 65 used, count the rest.", "Writing QR 0.45. Response: “Check: 65 + 45 = 110.”",
          tell="“QR 1 is the whole. Find the part left.”", tools=[{"k": "coins", "coins": [50, 10, 5], "price": "QR 0.65", "total": True}]),
    ],
    "exit": [
        N("In this problem we find a complement in hundredths.", "1 whole is 100 hundredths, so the bond 58 + 42 = 100 gives 0.58 + 0.42 = 1.", ["58 + 42 = 100.", "Write 0.42 and 42."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 0.52 (each digit to 10). Note it.", reveals="Knows the bond to 100 makes 1.", tools=[DG(58)]),
        N("In this problem we find a complement in thousandths.", "1 m is 1,000 thousandths of a meter, so the bond 385 + 615 = 1,000 gives the rest: 0.615 m.", ["385 + 615 = 1,000.", "0.615 m."],
          "Read the question aloud.", "Read aloud.", "Writing 0.725 or 615. Note it.", reveals="Uses the bond to 1,000 in context.", tools=[PVC3(0.385)]),
    ],
})


# ---------------------------------------------------------------- 26 Nov: support cards + warm-up guides (QA qw5)
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = (p.get("guide") or "") + _gd0(support=s)


def _h(n):
    """complement of n hundredths."""
    d, c = f"0.{n:02d}".rstrip("0") if n % 10 == 0 else f"0.{n:02d}", 100 - n
    cd = f"0.{c:02d}".rstrip("0") if c % 10 == 0 else f"0.{c:02d}"
    return _S([f"Use a hundred square (or a base-10 flat) as 1 whole.", f"Cover {n} small squares with counters: {d}.", f"Count the empty squares in 10s, then 1s: {c}."],
              [f"Draw a bar of 1 whole. Split it into {d} and the missing part.", f"Write the bond {n} + {c} = 100 under it."],
              f"“{n} hundredths and {c} hundredths fill the whole: {d} + {cd} = 1.”", [DG(n), {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [n / 100, "?"], "answer": c / 100}])


def _t(n):
    """complement of n thousandths."""
    c = 1000 - n
    return _S([f"Build 0.{n:03d} with place value counters (tenths, hundredths, thousandths).", f"Count on to 1: to the next hundredth, the next tenth, then 1.", f"Add the jumps: {c} thousandths."],
              [f"Draw a number line from 0.{n:03d} to 1.", "Jump to the next hundredth, then the next tenth, then 1."],
              f"“{n} + {c} = 1,000, so 0.{n:03d} + 0.{c:03d} = 1.”", [PVC3(n / 1000), {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [n / 1000, "?"], "answer": c / 1000}])


_add_support(L, {
    "prereq": [
        _S(["Put 7 counters in a ten frame.", "Count the empty spaces: 3."], ["Draw a ten frame with 7 dots."], "“7 and 3 make 10.”", [{"k": "tenframe", "count": 7}]),
        _S(["Cover 21 squares of a hundred square.", "Count the empty squares: 9 to 30, then 70."], ["Draw a number line: 21, 30, 100. Jump 9, then 70."], "“9 + 70 = 79.”",
           [DG(21), {"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": "all", "jumps": [[21, 30, "+9"], [30, 100, "+70"]]}]),
        _S(["Shade 2 columns of a hundred square: 2 tenths.", "Count the small squares: 20."], ["Draw a 10 by 10 grid. Shade 2 columns."], "“1 tenth is 10 hundredths.”", [DG(20)]),
    ],
    "ido": [_h(30), _h(43), _t(744)],
    "wedo": [_h(35), _h(49),
             _S(["Cover 22 squares, then try to cover 88 more.", "They do not fit: 22 + 88 = 110."], ["Draw a bar of 100. Mark 22. The rest is 78."], "“The hundredths must make 100, not 110.”", [DG(22)]),
             _h(60)],
    "youdo": [_h(70), _h(25), _h(64),
              _S(["Write each pair in hundredths: 12 + 88, 30 + 80, 21 + 79, 45 + 65.", "Cover the squares on a hundred square for each.", "Keep the pairs that fill it exactly."],
                 ["Draw a bar of 100 for each pair."], "“Only pairs that make 100 hundredths make 1.”", [DG(12), DG(21)]),
              _S(["Cover 1 square of a hundred square: 99 are empty.", "Then think in thousandths: 999 + 1 = 1,000."], ["Draw a number line 0.99 to 1. Then 0.999 to 1."], "“0.01 + 0.99 = 1 and 0.999 + 0.001 = 1.”", [DG(1), PVC3(0.999)]),
              _t(236),
              _S(["Build 0.4, 0.04 and 0.004 with place value counters: 0.444.", "Count on to 1: 0.556."], ["Draw a 1 m bar. Mark A, B, C, then D is the rest."],
                 "“Add the 3 pieces, then find the complement to 1 m.”", [PVC3(0.444), {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.4, 0.04, 0.004, "?"], "answer": 0.556, "unit": "m"}]),
              _S(["Take QR 1 as 100 dirham coins (or 4 coins of 0.25).", "Pay 0.65: take away 0.50, 0.10, 0.05.", "Count what is left: QR 0.35."],
                 ["Draw a bar of QR 1. Mark 0.65; the rest is 0.35."], "“65 + 35 = 100, so QR 0.35 is left.”", [{"k": "coins", "coins": [25, 25, 25, 25], "price": "QR 0.65"}])],
    "exit": [_h(58), _t(385)],
})

L["warm4_guides"] = [
    _gd0(intro="We find 8 × 7.", steps=["8 × 5 = 40.", "8 × 2 = 16.", "40 + 16 = 56."], point="8 sevens is 8 fives and 8 twos.", ell="Frame: “8 groups of 7 is ___.”",
         tier2="Multiplication chart: read down the 7 column.", watch="Writing 54. Response: “Split 7 into 5 and 2.”", tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
         support=_S(["Make 8 rows of 7 counters.", "Cover 2 columns: 40. Uncover: 16 more."], ["Draw an 8 by 7 array split after 5 columns."], "“40 + 16 = 56.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    _gd0(intro="We change 3 hours to minutes.", steps=["1 hour = 60 minutes.", "3 hours = 60 + 60 + 60.", "180 minutes."], point="Each hour is 60 minutes, so 3 hours is 3 groups of 60.",
         ell="Frame: “3 hours is ___ minutes.”", tier2="Clock: turn the minute hand around 3 times.", watch="Writing 300. Response: “How many minutes in 1 hour?”", tools=[{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}],
         support=_S(["Turn the minute hand around 3 full times.", "Count 60, 120, 180."], ["Draw 3 bars of 60."], "“3 groups of 60 is 180.”", [{"k": "clock", "time": "9:00", "to": "12:00"}])),
    _gd0(intro="We count the lines of symmetry of a square.", steps=["Fold a square in half up and down.", "Fold it across, then on each diagonal.", "4 folds match: 4 lines."],
         point="A line of symmetry folds a shape into 2 matching halves; a square folds 4 ways.", ell="Frame: “A square has ___ lines of symmetry.”", tier2="Paper square to fold.",
         watch="Writing 2 (forgets the diagonals). Response: “Try folding corner to corner.”", tools=[{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}],
         support=_S(["Fold a paper square 4 ways.", "Draw a line on each fold."], ["Draw a square. Draw the 4 lines of symmetry."], "“Each fold makes matching halves.”", [{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}])),
    _gd0(intro="We write 3 quarters as a decimal.", steps=["1 quarter of 100 is 25.", "3 quarters is 75 hundredths.", "Write 0.75."], point="A quarter of 1 whole is 25 hundredths, so 3 quarters is 75 hundredths.",
         ell="Frame: “3 quarters is ___ hundredths.”", tier2="Hundred square split into 4.", watch="Writing 0.34. Response: “How many hundredths in 1 quarter?”", tools=[DG(75)],
         support=_S(["Split a hundred square into 4 equal parts (25 each).", "Shade 3 parts: 75 squares."], ["Draw a bar in 4 parts. Write 0.25 in each. Add 3 of them."], "“3 quarters is 0.75.”", [DG(75), {"k": "fractionbar", "den": 4, "shaded": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "h"}, "bottom": {"from": 0, "to": 180, "step": 60, "label": "min"}}, {"k": "ratiotable", "rows": ["h", "min"], "pairs": [[1, 60], [2, 120], [3, 180]]}],
        [{"k": "shapes2d", "shape": "square", "show": ["symmetry"]}, {"k": "geoboard", "size": 5}],
        [{"k": "decimalgrid", "shaded": 75}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.75"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.75"]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}],
        [{"k": "decimalgrid", "shaded": 21}, {"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": "all", "jumps": [[21, 30, "+9"], [30, 100, "+70"]]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.21"}],
        [{"k": "decimalgrid", "shaded": 20}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.2"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.2"}],
    ],
    "ido": [
        [{"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.3"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.3, "?"], "answer": 0.7}],
        [{"k": "decimalgrid", "shaded": 43}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.43"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.43, "?"], "answer": 0.57}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.744}, {"k": "numberline", "from": "0.74", "to": "0.75", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.744"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.744, "?"], "answer": 0.256}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "shaded": 35}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.35"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.35, "?"], "answer": 0.65}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.49, None]}, {"k": "decimalgrid", "shaded": 49}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.49"]}],
        [{"k": "decimalgrid", "shaded": 22}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.22"]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.22", "0.88"], "answer": "1.1"}],
        [{"k": "decimalgrid", "shaded": 60}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.6"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.6, "?"], "answer": 0.4}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.7, "?"], "answer": 0.3}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.25"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.25, "?"], "answer": 0.75}],
        [{"k": "decimalgrid", "shaded": 64}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.64"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.64, "?"], "answer": 0.36}],
        [{"k": "decimalgrid", "shaded": 12}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.12"]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.12"}],
        [{"k": "decimalgrid", "shaded": 1}, {"k": "numberline", "from": "0.99", "to": 1, "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.999"]}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.999}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.236}, {"k": "numberline", "from": "0.23", "to": "0.24", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.236"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.236, "?"], "answer": 0.764}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.444}, {"k": "numberline", "from": "0.44", "to": "0.45", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.444"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.4, 0.04, 0.004, "?"], "answer": 0.556, "unit": "m"}],
        [{"k": "coins", "coins": [50, 10, 5], "price": "QR 0.65", "total": True}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 10, 5], "unit": "dh", "answer": 65}],
    ],
    "exit": [
        [{"k": "decimalgrid", "shaded": 58}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.58"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.58, "?"], "answer": 0.42}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.385}, {"k": "numberline", "from": "0.38", "to": "0.39", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.385"]}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.385, "?"], "answer": 0.615}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "9:00", "to": "12:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2, 3]}),
        ([{"k": "symmetry", "shape": "square", "line": "vertical"}, {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}], {"k": "shapes2d", "shape": "square", "show": ["symmetry"]}),
        ({"k": "decimalgrid", "shaded": 75}, {"k": "fractionbar", "den": 4, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}),
        ({"k": "decimalgrid", "shaded": 21}, {"k": "numberline", "from": 20, "to": 100, "step": 10, "labels": "all", "jumps": [[21, 30, "+9"], [30, 100, "+70"]]}),
        ({"k": "decimalgrid", "shaded": 20}, {"k": "decimalgrid", "shaded": 20}),
    ],
    "ido": [
        ({"k": "decimalgrid", "shaded": 30}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.3, "?"], "answer": 0.7}),
        ({"k": "decimalgrid", "shaded": 43}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.43, "?"], "answer": 0.57}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.744}, {"k": "numberline", "from": "0.74", "to": "0.75", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.744"]}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 35}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.35, "?"], "answer": 0.65}),
        ({"k": "decimalgrid", "shaded": 49}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.49, "?"], "answer": 0.51}),
        ({"k": "decimalgrid", "shaded": 22}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": ["0.22", "0.88"], "answer": "1.1"}),
        ({"k": "decimalgrid", "shaded": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.6, "?"], "answer": 0.4}),
    ],
    "youdo": [
        ({"k": "decimalgrid", "shaded": 70}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.7, "?"], "answer": 0.3}),
        ({"k": "decimalgrid", "shaded": 25}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.25, "?"], "answer": 0.75}),
        ({"k": "decimalgrid", "shaded": 64}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.64, "?"], "answer": 0.36}),
        ({"k": "decimalgrid", "shaded": 12}, {"k": "decimalgrid", "shaded": 21}),
        ({"k": "decimalgrid", "shaded": 1}, {"k": "numberline", "from": "0.99", "to": 1, "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.999"]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.236}, {"k": "numberline", "from": "0.23", "to": "0.24", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.236"]}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.444}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.4, 0.04, 0.004, "?"], "answer": 0.556, "unit": "m"}),
        ({"k": "coins", "coins": [25, 25, 25, 25], "price": "QR 0.65"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [50, 10, 5], "unit": "dh", "answer": 65}),
    ],
    "exit": [
        ({"k": "decimalgrid", "shaded": 58}, {"k": "barmodel", "mode": "partwhole", "whole": 1, "parts": [0.58, "?"], "answer": 0.42}),
        ({"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.385}, {"k": "numberline", "from": "0.38", "to": "0.39", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.385"]}),
    ],
})
# ---- end best tools ----
