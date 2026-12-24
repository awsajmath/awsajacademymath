"""Grade 3 · Write money using decimals (G3 W37).
Sources: WRM Year 4 Summer Block 2 (Money) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Money is Qatari, not UK or US (Tim, 24 Nov): plain QR notes and plain
coins labeled with the riyal decimal (0.50, 0.25, 0.10, 0.05, 0.01). QR 1 = 100 dirhams, so 1 dirham is one hundredth
of a riyal (4.NF.C.6: 45 dh = 45 hundredths of QR 1 = QR 0.45) and dirhams always fill the 2 places after the decimal
point. This W37 lesson revisits the step (the site also lists it in W22 as "Riyals, tens, ones and dirhams") with new
numbers, the hundredths-as-a-fraction link, a 0 to QR 1 number line and short money word problems (4.MD.A.2).
Pictures: money in rows, a money place value chart (QR 10 · QR 1 · 0.10 · 0.01), a hundred square (QR 1), a number
line. Test formats practised: 4-option multiple choice, circle all that apply, True / False with "Explain why",
draw money, a 2-step money word problem with its own working grid. Year build yb70."""
import svg
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices
from defs._yb37_dec import hsq
from defs._yb42_dec import nline
from defs._yb50_money import mon, mpv, COINS, PVC, DG

DRAW = '<div class="drawbox"></div>'
NLM = lambda v: {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [v]}

WARM4 = [
    calc("6 × 9 =", "54", "Multiplication", "fluency"),
    Wm(big("7 tenths = {B}"), "0.7", "Write 7 tenths as a decimal.", "Decimals", "last week"),
    Wm(big("1 hour = {B} minutes"), "60", "How many minutes are in 1 hour?", "Time", "last month"),
    Wm(big("Round 345 to the nearest 10. {B}"), "350", "Round 345 to the nearest 10.", "Place value", "last term"),
]

L = dict(
    id="G3_Write_money_using_decimals", warm_h=30, check_h=46,
    tools=["coins", "decimalgrid", "pvchart", "numberline"],
    grade="Grade 3",
    title="Write money using decimals",
    ican="I can write an amount of money in riyals with a decimal point.",
    ccss="4.MD.A.2, 4.NF.C.6",
    wrm="WRM Year 4 · Summer Block 2 · Step 1",
    prereq=[
        dict(q=fr("QR 1 = {B} dh"), a="100", slide="How many dirhams make QR 1?"),
        dict(q=fr("45 hundredths = {B}"), a="0.45", slide="Write 45 hundredths as a decimal."),
        dict(q=fr("3 tenths 2 hundredths = {B}"), a="0.32", slide="Write 3 tenths and 2 hundredths as a decimal."),
    ],
    intro=dict(
        vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("dirham", "1 dirham = QR 0.01, one hundredth of a riyal"),
               ("decimal point", "the dot between the riyals and the dirhams")],
        svg=svg.stack(mon((1, 1, 1), (25, 10, 10), per=6), mpv("3.45", cols=("O", "t", "h"), cw=120), gap=20),
        rule="QR 1 = 100 dirhams. Riyals go before the decimal point. Dirhams fill the 2 places after it. QR 3 and 45 dh = QR 3.45.",
        stem="There is QR ___ and ___ dh. That is QR ___.",
    ),
    ido=[
        dict(prompt="Count the money. Write the amount.", svg=mon((1, 1, 1), (25, 10, 10), per=3),
             work=fr("QR {B} and {B} dh") + fr("QR {B}"), a="QR 3 and 45 dh = QR 3.45",
             notes="Notes: QR 3. Coins: 25 + 10 + 10 = 45 dh. Riyals before the point, dirhams after: QR 3.45."),
        dict(prompt="The square is QR 1. Each small square is 1 dirham. Write the shaded amount.", svg=hsq(45, cell=17),
             work=fr("{B} dh = {B} hundredths of QR 1") + fr("= QR {B}"), a="45 dh = 45 hundredths of QR 1 = QR 0.45",
             notes="100 small squares make QR 1, so 1 square is 1 hundredth. 45 squares: 45 hundredths: QR 0.45."),
        dict(prompt="Write QR 2 and 5 dh as a decimal.", svg=mon((1, 1), (5,), per=3), work=fr("QR {B}"),
             a="QR 2.05", notes="5 dh is 5 hundredths. The tenths place is empty: write 0. QR 2.05, not QR 2.5."),
    ],
    wedo=[
        dict(prompt="Count the money. Write the amount.", svg=mon((10, 5), (50, 25, 10, 5), per=2), work=fr("QR {B}"),
             a="QR 15.90", notes="Notes: 10 + 5 = QR 15. Coins: 50 + 25 + 10 + 5 = 90 dh. QR 15.90."),
        dict(prompt="Write each amount as a decimal.", work=frs("QR 8 and 60 dh = QR {B}", "QR 8 and 6 dh = QR {B}"),
             a="QR 8.60. QR 8.06", notes="60 dh = 6 tenths: QR 8.60. 6 dh = 6 hundredths: QR 8.06."),
        dict(wide=True, prompt="The line goes from QR 0 to QR 1. Write the amount at the arrow.",
             svg=nline(0, 1, n=10, dp=0, labels="ends", arrows={0.7: "A"}, w=520, fs=36, top=80), work=fr("A = QR {B}"),
             a="QR 0.70 (70 dh)", notes="10 jumps make QR 1, so 1 jump is 10 dh. 7 jumps: 70 dh = QR 0.70."),
        dict(prompt="Mo says: “QR 1 and 1 dh = QR 1.1.” Circle True or False. Explain why.", work=TF + fr("QR 1 and 1 dh = QR {B}"),
             a="False. 1 dh is 1 hundredth: QR 1.01."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the money. Write the amount.", svg=mon((5, 1), (50, 10, 1, 1), per=3), work=fr("QR {B}"), a="QR 6.62"),
        dict(stars=1, prompt="Write each amount as a decimal.", work=frs("QR 4 and 38 dh = QR {B}", "QR 12 and 9 dh = QR {B}"), a="QR 4.38. QR 12.09"),
        dict(stars=1, prompt="The square is QR 1. Each small square is 1 dh. Write the shaded amount.", svg=hsq(76, cell=15), work=fr("QR {B}"),
             a="QR 0.76"),
        dict(stars=2, prompt="Which shows QR 7 and 40 dh? Circle one.", work=mc(["QR 7.04", "QR 7.40", "QR 74", "QR 0.74"]), a="b) QR 7.40"),
        dict(stars=2, prompt="Circle all that show 25 dirhams.", work=mc(["QR 0.25", "25 hundredths of QR 1", "QR 25", "QR 0.52"]),
             a="a) and b)"),
        dict(stars=2, prompt="Draw notes and coins to show QR 6.46.", work=DRAW,
             a="For example: QR 5 + QR 1 + 0.25 + 0.10 + 0.10 + 0.01 (= 46 dh)."),
        dict(stars=3, prompt="Ahmed has a QR 5 note and 3 coins of 0.25. Then he gets a 0.50 coin. How much money does he have now?",
             work=frs("He has QR {B}.", "Now he has QR {B}."), a="QR 5.75; QR 5.75 + QR 0.50 = QR 6.25", multistep=True),
        dict(stars=3, prompt="Talal says: “I can make exactly QR 1.50 with 3 coins.” Circle True or False. Explain why.",
             work=TF + fr("because") + lines(1), a="True: 0.50 + 0.50 + 0.50 = QR 1.50."),
    ],
    exit=[
        dict(wide=True, prompt="There is QR 6 and 30 dh. Write it as a decimal.", work=fr("QR {B}"), a="QR 6.30"),
        dict(wide=True, prompt="Write QR 9 and 4 dh as a decimal.", work=fr("QR {B}"), a="QR 9.04"),
    ],
)
L["student_intro"] = "In this lesson we will write money with a decimal point. Riyals go before the point. Dirhams fill the 2 places after it."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a tenths strip for box 2, a clock for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 2 · Step 1 · Write money using decimals"
L["guide_url"] = "https://drive.google.com/file/d/1DziGQm44DLZcpMvcRtAZRypY3r80O7ch/view"
L["guide"] = guide(
    one="QR 1 = 100 dirhams, so 1 dirham is one hundredth of a riyal: riyals go before the decimal point and dirhams fill the 2 places after it: “There is QR ___ and ___ dh. That is QR ___.”",
    dnm="dirhams always fill 2 places (tenths and hundredths): QR 2 and 5 dh is QR 2.05, not QR 2.5; QR 1 and 1 dh is QR 1.01, not QR 1.1.",
    model="Plain notes and coins sorted into riyals and dirhams, then a money place value chart (QR 1 · 0.10 · 0.01); a hundred square is QR 1 (each small square = 1 dh).",
    avoid="Changing whole amounts into dirhams (375 dh = QR 3.75): that is the next step. Reading QR 1.05 as “one point five”: say “QR 1 and 5 dirhams”.",
    strands=["multiplication (fluency)", "decimals (last week)", "time (last month)", "place value (last term)"],
    checks=["QR 1 = 100 dirhams.", "45 hundredths = 0.45.", "3 tenths 2 hundredths = 0.32."],
    gate="if QR 1 = 100 dh = 100 hundredths is not secure, the decimal point means nothing: make QR 3.45 with notes and coins and with 1, 0.1 and 0.01 counters: “What is the same?”",
    vocab=[("riyal", "Qatar money: QR 1 = 100 dirhams"), ("dirham", "one hundredth of a riyal"), ("decimal point", "the dot between riyals and dirhams")],
    words=["“How many dirhams make QR 1?”", "“How many riyals? How many dirhams?”", "“Where does 5 dh go: tenths or hundredths?”",
           "“How many digits after the point?”"],
    routine="Sort the money (notes, then coins), count the riyals, count the dirhams, put them in the chart, say it, write it.",
    route=["Count QR 3 and 45 dh: QR 3.45.", "45 small squares of QR 1: 45 hundredths = QR 0.45.", "QR 2 and 5 dh: QR 2.05 (a 0 in the tenths).",
           "QR 15.90 from notes and coins.", "QR 8.60 and QR 8.06 side by side.", "Mo's mistake: QR 1.01, not QR 1.1."],
    ido_watch=["<b>Writes QR 2.5 for QR 2 and 5 dh:</b> “5 dh is 5 hundredths. Which place is empty?”", "<b>Writes QR 345:</b> “Riyals before the point. Where are the dirhams?”"],
    talk="Partner A sorts the money into notes and coins. Partner B says “There is QR ___ and ___ dh.” Both write the decimal.",
    wedo_watch=["<b>Agrees with Mo:</b> “Is 1 dh a tenth or a hundredth?”", "<b>Reads the arrow as QR 7:</b> “The whole line is QR 1. Each jump is 10 dh.”"],
    stuck="Put the coins on a money chart: QR 1 notes in Ones, 0.10 coins in Tenths, 0.01 coins in Hundredths. Then read the digits.",
    indep="Check every student's first ★ problem within 2 minutes. Coin sets and money charts on the tables.",
    skip="Protect: count money and write the decimal (★), multiple choice. Leave the draw, 2-step and Explain problems until writing one amount is secure.",
    exits=["QR 6.30. Shows: riyals and dirhams split, 2 places.", "QR 9.04. Shows: 4 dh in the hundredths, 0 in the tenths."],
    show="Show a QR 1 note and a 0.01 coin. “Is it QR 1.10 or QR 1.01? How do you know?” (QR 1.01: 1 dh is a hundredth.)",
    stems="“There is QR ___ and ___ dh.” “That is QR ___.” “1 dirham is 1 hundredth of a riyal.” “Riyals go before the point.”",
    support="Plain coin and note sets, a money place value chart, hundred squares (QR 1), a 0 to QR 1 number line.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: riyal, dirham, decimal point.",
                      point="100 dirhams make QR 1, so 1 dirham is 1 hundredth of a riyal. That is why dirhams take 2 places after the point.",
                      ell="Point to the notes: “riyals”. Point to the coins: “dirhams”. Point to the dot: “decimal point”. Students echo.",
                      student="“There is QR 3 and 45 dh. That is QR 3.45.” Rehearse: choral, partner, on your own.",
                      tier2="Lay the money on the chart: notes in Ones, coins in Tenths and Hundredths. Read the digits.",
                      watch="Students who write 1 digit of dirhams. Response: “Dirhams always fill 2 places.”")

attach(L, {
    "prereq": [
        N("In this problem we remember QR 1.", "100 dirhams make QR 1.", ["Think: 100 dh = QR 1.", "Write 100."], "Frame: “QR 1 = 100 dh.”",
          "Count 4 coins of 0.25 (25 dh each).", "Writing 10. Response: “Count 25, 50, 75, 100.”",
          stuck="Gate: if this is not secure, count coins to QR 1 first.", tools=[COINS((), (25, 25, 25, 25))]),
        N("In this problem we write hundredths.", "45 hundredths = 4 tenths and 5 hundredths: 0.45.", ["0 ones.", "4 tenths, 5 hundredths.", "0.45."],
          "Frame: “45 hundredths = 0.45.”", "Shade 45 squares of a hundred square.", "Writing 45.0. Response: “Hundredths go after the point.”", tools=[DG(45)]),
        N("In this problem we write tenths and hundredths.", "3 tenths go in the first place after the point, 2 hundredths in the second: 0.32.",
          ["0 ones.", "Tenths: 3.", "Hundredths: 2."], "Frame: “3 tenths 2 hundredths = 0.32.”", "Place value chart.", "Writing 0.23. Response: “Tenths come first.”",
          tools=[PVC("0.32")]),
    ],
    "ido": [
        N("In this problem we count notes and coins.", "QR 3 in notes and 45 dh in coins: riyals before the point, 45 dh after it: QR 3.45.",
          ["Count the notes: QR 3.", "Count the coins: 25, 35, 45 dh.", "Write QR 3 and 45 dh.", "Write QR 3.45."], "Point to the notes, then the coins. Frame: “There is QR ___ and ___ dh.”",
          "Sort real money into 2 piles.", "Writing QR 345. Response: “Where does the point go?”", say="“How many riyals? How many dirhams?”",
          tools=[COINS((1, 1, 1), (25, 10, 10))]),
        N("In this problem we see dirhams as hundredths.", "QR 1 is cut into 100 equal squares, so 1 dh is 1 hundredth. 45 squares = 45 hundredths = QR 0.45.",
          ["Count the shaded columns: 4 tens.", "Count the rest: 5.", "45 hundredths.", "QR 0.45."], "Frame: “45 dh is 45 hundredths of QR 1.”",
          "Shade a hundred square together.", "Writing QR 45. Response: “Is it more than QR 1? The whole square is QR 1.”", tools=[DG(45)]),
        N("In this problem we hold the tenths place.", "5 dh is 5 hundredths, so it goes in the second place; the tenths place gets a 0: QR 2.05.",
          ["QR 2 before the point.", "No 0.10 coins: 0 tenths.", "5 hundredths.", "QR 2.05."], "Frame: “0 tenths and 5 hundredths.”",
          "Money chart: put the coin in Hundredths.", "Writing QR 2.5. Response: “QR 2.5 is QR 2 and 50 dh.”", tools=[PVC("2.05")]),
    ],
    "wedo": [
        N("In this problem we count bigger amounts.", "Notes: QR 10 + QR 5 = QR 15. Coins: 50 + 25 + 10 + 5 = 90 dh. QR 15.90.",
          ["Count the notes.", "Count the coins, biggest first.", "Write QR 15.90."], "Partners say: “There is QR 15 and 90 dh.”", "Count coins on a hundred chart.",
          "Writing QR 15.9 or QR 15.09. Response: “90 dh is 9 tenths.”", tools=[COINS((10, 5), (50, 25, 10, 5))]),
        N("In this problem we compare 60 dh and 6 dh.", "60 dh is 6 tenths of QR 1; 6 dh is 6 hundredths. So QR 8.60 and QR 8.06.",
          ["60 dh: 6 tenths, 0 hundredths.", "6 dh: 0 tenths, 6 hundredths.", "Write both."], "Frame: “60 dh is 6 tenths. 6 dh is 6 hundredths.”",
          "Money chart for each.", "Writing QR 8.6 for both. Response: “Are 60 dh and 6 dh the same?”", tools=[PVC("8.60"), PVC("8.06")]),
        N("In this problem we read a money number line.", "QR 1 is split into 10 equal jumps, so each jump is 10 dh. A is 7 jumps: 70 dh = QR 0.70.",
          ["The line is QR 0 to QR 1.", "10 jumps: 10 dh each.", "Count 7 jumps: 70 dh.", "QR 0.70."], "Frame: “Each jump is ___ dh.”",
          "Count jumps with a finger.", "Writing QR 7. Response: “The whole line is QR 1.”", tools=[NLM(0.7)]),
        N("In this problem we check Mo.", "1 dh is 1 hundredth, so it goes in the second place: QR 1.01. QR 1.1 is QR 1 and 10 dh.",
          ["1 dh: hundredths.", "0 tenths.", "QR 1.01.", "Circle False."], "Frame: “It is false because 1 dh is ___.”", "Money chart: 0.01 coin in Hundredths.",
          "Circling True. Response: “Is 1 dh a tenth or a hundredth?”", tools=[PVC("1.01")]),
    ],
    "youdo": [
        N("In this problem we count money.", "QR 5 + QR 1 = QR 6. 50 + 10 + 1 + 1 = 62 dh. QR 6.62.", ["Count the notes.", "Count the coins.", "Write QR 6.62."],
          "Frame: “There is QR ___ and ___ dh.”", "Real coins.", "Writing QR 6.26. Response: “Count the coins again.”", tell="“Notes first, then coins.”",
          tools=[COINS((5, 1), (50, 10, 1, 1))]),
        N("In this problem we write from words.", "38 dh fills 2 places: QR 4.38. 9 dh is 9 hundredths: QR 12.09.", ["Riyals before the point.", "Dirhams in 2 places."],
          "Frame: “QR ___ and ___ dh = QR ___.”", "Money chart.", "Writing QR 12.9. Response: “9 dh is 9 hundredths.”", tell="“Always 2 digits after the point.”",
          tools=[PVC("12.09")]),
        N("In this problem we read a hundred square.", "76 of 100 squares: 76 hundredths of QR 1 = QR 0.76.", ["Count the full columns: 7 tens.", "Count the rest: 6.", "QR 0.76."],
          "Frame: “___ squares = QR ___.”", "Count columns of 10.", "Writing QR 76. Response: “The whole square is QR 1.”", tell="“Count the columns in 10s.”", tools=[DG(76)]),
        N("In this problem we choose the amount.", "40 dh is 4 tenths: QR 7.40.", ["QR 7 before the point.", "40 dh: 4 tenths, 0 hundredths.", "Circle b)."],
          "Frame: “40 dh is ___ tenths.”", "Money chart.", "Circling QR 7.04. Response: “Is it 4 dh or 40 dh?”", tell="“Read each one aloud.”", tools=[PVC("7.40")]),
        N("In this problem we circle all that are 25 dh.", "25 dh = 25 hundredths of QR 1 = QR 0.25. QR 25 is much more. QR 0.52 is 52 dh.",
          ["Say each one in dirhams.", "Circle every 25 dh."], "Frame: “QR 0.25 is 25 dh.”", "A hundred square with 25 shaded.",
          "Circling only 1. Response: “Check all 4.”", tell="“There can be more than 1 answer.”", tools=[DG(25)]),
        N("In this problem we draw money.", "QR 6.46 is QR 6 and 46 dh: for example QR 5 + QR 1, then 25 + 10 + 10 + 1 dh.",
          ["QR 6: draw notes.", "46 dh: draw coins.", "Check the total."], "Frame: “QR 6 and 46 dh.”", "Real money to build it first.",
          "Drawing 6 coins and 46 notes. Response: “Notes are riyals. Coins are dirhams.”", tell="“Draw the riyals first.”", tools=[COINS((5, 1), (25, 10, 10, 1))]),
        N("In this problem we add more money.", "QR 5 + 75 dh = QR 5.75. 75 dh + 50 dh = 125 dh = QR 1.25, so QR 5 + QR 1.25 = QR 6.25.",
          ["Step 1: QR 5 and 75 dh = QR 5.75.", "Step 2: add 50 dh.", "75 + 50 = 125 dh = QR 1 and 25 dh.", "QR 6.25."],
          "Pre-teach “gets”. Frame: “Now he has QR ___.”", "Real coins: swap 4 coins of 0.25 for QR 1.", "Writing QR 5.125. Response: “100 dh make QR 1.”",
          tell="“2 steps: count, then add.”", reveals="Money as a decimal in a 2-step story. Skip if overloaded.", tools=[COINS((5,), (25, 25, 25, 50))]),
        N("In this problem we check Talal.", "0.50 + 0.50 + 0.50 = 150 dh = QR 1.50. True.", ["Try 3 coins of 0.50.", "50 + 50 + 50 = 150 dh.", "150 dh = QR 1.50."],
          "Frame: “It is true because ___.”", "Real 0.50 coins.", "Saying False (“no QR 1 coin”). Response: “Try three 0.50 coins.”", tell="“Try the biggest coins first.”",
          reveals="Reasons about coin values. Skip if overloaded.", tools=[COINS((), (50, 50, 50))]),
    ],
    "exit": [
        N("In this problem we write an amount.", "QR 6 and 30 dh = QR 6.30.", ["Riyals, point, 2 places of dirhams."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing QR 6.3 or QR 6.03. Note it.", reveals="Splits riyals and dirhams, 2 places."),
        N("In this problem we hold the tenths place.", "QR 9 and 4 dh = QR 9.04.", ["0 tenths, 4 hundredths."], "Read the question aloud.", "Read aloud.",
          "Writing QR 9.4. Note it.", reveals="Puts 4 dh in the hundredths."),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card and tools on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PV, DG, NL, CLK, MON  # noqa: E402

C4 = ["T", "O", "t", "h"]
PVM = lambda x: PV(str(x), C4)


def wm(r, d, extra=None):
    """support card: write QR r and d dh as a decimal."""
    x = f"{r}.{d:02d}"
    return S([f"Make QR {r} and {d} dh with play money.", "Put the riyals in the ones (and tens). Put the dirhams after the point: 100 dh make QR 1, so 1 dh is 1 hundredth.", f"QR {x}."],
             [f"Draw a T O t h chart. Write {r} before the point and {d:02d} after it.", "Dirhams always take 2 places after the point."], "“Riyals, point, then 2 places of dirhams.”", [PVM(x), DG(d)], extra)


def cnt(bills, coins):
    r, d = sum(bills), sum(coins)
    return S(["Lay the notes in one row and the coins in another.", f"Count the notes: QR {r}. Count the coins: {d} dh.", f"Write QR {r}.{d:02d}."],
             [f"Draw a T O t h chart. Write {r} before the point and {d:02d} after it.", "2 places after the point for the dirhams."], "“Riyals, point, dirhams.”", [MON(bills, coins), PVM(f"{r}.{d:02d}")])


done(L, warm=[
    wmul(6, 9),
    W("In this box we write 7 tenths as a decimal.", ["Tenths are the first place after the point.", "0 ones, 7 tenths.", "0.7."],
      "7 tenths is 0.7.", "Frame: “7 tenths is 0.___.”", "Shade 7 of 10 parts on a tenths strip.",
      "Writing 7.0 or 0.07. Response: “1 place after the point is tenths.”", [DG(7, grid=10)],
      S(["Fold a strip into 10 parts. Shade 7.", "7 tenths."], ["Draw an O t chart: 0, 7.", "Read: 0.7."], "“7 tenths is 0.7.”", [DG(7, grid=10)])),
    W("In this box we find the minutes in 1 hour.", ["The minute hand goes all the way around once.", "Count in 5s: 5, 10 … 60.", "60 minutes."],
      "1 hour is 60 minutes.", "Frame: “1 hour is ___ minutes.”", "Count in 5s around a real clock.",
      "Writing 100 or 12. Response: “Count the minutes around the clock in 5s.”", [CLK("3:00", "4:00")],
      S(["Turn the minute hand of a real clock once around.", "Count in 5s: 60."], ["Draw a clock face. Write 5, 10 … by each number.", "The last one is 60."], "“1 hour is 60 minutes.”", [CLK("3:00", "4:00")])),
    W("In this box we round 345 to the nearest 10.", ["345 is between 340 and 350.", "The ones digit is 5: halfway rounds up.", "350."],
      "Find the 2 tens on each side. 5 or more rounds up.", "Frame: “345 rounds to ___.”", "Use a number line from 340 to 350.",
      "Writing 340. Response: “345 is exactly halfway. Halfway rounds up.”", [NL(340, 350, 1, labels="ends", marks=[345])],
      S(["Make a floor line from 340 to 350. Stand on 345: the middle.", "Halfway rounds up: 350."], ["Draw the line. Mark the halfway 345.", "Halfway goes to the next ten."], "“Halfway rounds up.”", [NL(340, 350, 1, labels="ends", marks=[345])])),
], sup={
    "prereq": [
        S(["Put 4 coins of 25 dh next to a QR 1 note.", "They are worth the same: 100 dh."], ["Draw the note. Write = 100 dh.", "25 + 25 + 25 + 25 = 100."], "“100 dirhams make 1 riyal.”", [MON([1], []), MON([], [25, 25, 25, 25])]),
        S(["Shade 45 small squares on a hundred square.", "45 hundredths: 0.45."], ["Write 0, 4, 5 in an O t h chart.", "Read: 0.45."], "“45 hundredths is 0.45.”", [DG(45)]),
        S(["Put 3 tenth counters and 2 hundredth counters in a chart.", "Read: 0.32."], ["Draw the O t h chart: 0, 3, 2.", "Read: 0.32."], "“3 tenths and 2 hundredths is 0.32.”", [PVM("0.32")]),
    ],
    "ido": [
        cnt([1, 1, 1], [25, 10, 10]),
        S(["The hundred square is QR 1. Shade 45 small squares: 45 dh.", "45 of 100: 45 hundredths of QR 1."], ["Write 0, 4, 5 in the chart.", "QR 0.45."], "“1 dirham is 1 hundredth of a riyal.”", [DG(45)]),
        wm(2, 5, "5 dh is 0 tenths and 5 hundredths: QR 2.05, not QR 2.5."),
    ],
    "wedo": [
        cnt([10, 5], [50, 25, 10, 5]),
        S(["Make QR 8 and 60 dh: QR 8.60. Make QR 8 and 6 dh: QR 8.06.", "60 dh and 6 dh are different."], ["Write both in the T O t h chart.", "6 dh is 0 tenths and 6 hundredths."], "“Dirhams take 2 places.”", [PVM("8.60"), PVM("8.06")]),
        S(["Make a floor line from QR 0 to QR 1 in steps of 10 dh.", "Count the steps to the arrow: 7 steps of 10 dh = 70 dh."], ["Draw the line. Write 10 dh, 20 dh … under each mark.", "70 dh = QR 0.70."], "“Each step is 10 dh.”", [NL(0, 1, 0.1, labels="all", decimals=2, marks=[0.7])]),
        wm(1, 1, "1 dh is 1 hundredth: QR 1.01, not QR 1.1 (that is 10 dh)."),
    ],
    "youdo": [
        cnt([5, 1], [50, 10, 1, 1]),
        S(["Make QR 4 and 38 dh, then QR 12 and 9 dh.", "Write each with 2 places after the point: 4.38 and 12.09."], ["Write both in the T O t h chart.", "9 dh is 0 tenths and 9 hundredths."], "“Dirhams take 2 places.”", [PVM("4.38"), PVM("12.09")]),
        S(["The hundred square is QR 1. Count the shaded small squares: 76.", "76 dh = QR 0.76."], ["Write 0, 7, 6 in the chart.", "Read: QR 0.76."], "“1 dirham is 1 hundredth.”", [DG(76)]),
        wm(7, 40),
        S(["Make 25 dh with coins.", "Write it 2 ways: 25 dh and QR 0.25. Check each card."], ["Shade 25 squares on a hundred square.", "Circle the cards that match."], "“25 dh is 25 hundredths of QR 1.”", [DG(25), MON([], [25])]),
        S(["Make QR 6 with notes: QR 5 and QR 1.", "Make 46 dh with coins: 25, 10, 10, 1."], ["Draw the notes and coins.", "Write QR 6.46 under them."], "“Notes for riyals, coins for dirhams.”", [MON([5, 1], [25, 10, 10, 1])]),
        S(["Lay a QR 5 note and 3 coins of 25 dh: QR 5.75.", "Add a 50 dh coin: 75 + 50 = 125 dh = QR 1 and 25 dh. QR 6.25."], ["Draw the money. Count on: 5.25, 5.50, 5.75, 6.25.", "Write QR 6.25."], "“100 dh make 1 more riyal.”", [MON([5], [25, 25, 25, 50]), PVM("6.25")]),
        S(["Take 3 coins of 50 dh.", "Count: 50, 100, 150 dh = QR 1.50."], ["Draw 3 circles of 50 dh.", "Write the total: QR 1.50."], "“3 coins of 50 dh make 150 dh.”", [MON([], [50, 50, 50])]),
    ],
    "exit": [wm(6, 30), wm(9, 4, "4 dh is 0 tenths and 4 hundredths: QR 9.04.")],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "countingstick", "step": 9, "ask": [6]}, {"k": "multchart", "col": 9, "hit": [6, 9]}],
        [{"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "timeline", "start": "3:00", "end": "4:00", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
        [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [345]}, {"k": "zoomline", "n": 345, "from": 340, "to": 350, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 345}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [], "coins": [25, 25, 25, 25]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 100, "+25"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "dh"}, "pairs": [[1, "?"]], "answers": [100]}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "0.32"}, {"k": "decimalgrid", "grid": 100, "shaded": 32}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.32, "show": "?", "answer": "0.32"}]}],
    ],
    "ido": [
        [{"k": "coins", "bills": [1, 1, 1], "coins": [25, 10, 10]}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.45, "show": "?", "answer": "3.45"}]}, {"k": "pvchart", "digits": "3.45", "cols": ["T", "O", "t", "h"]}],
        [{"k": "decimalgrid", "shaded": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.45, "show": "?", "answer": "0.45"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "2.05"}, {"k": "decimalgrid", "shaded": 5}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.05, "show": "?", "answer": "2.05"}]}],
    ],
    "wedo": [
        [{"k": "coins", "bills": [10, 5], "coins": [50, 25, 10, 5]}, {"k": "numberline", "from": 15, "to": 16, "decimals": 1, "labels": "ends", "marks": [{"at": 15.9, "show": "?", "answer": "15.90"}]}, {"k": "pvchart", "digits": "15.90", "cols": ["T", "O", "t", "h"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "8.60"}, {"k": "numberline", "from": 8, "to": 9, "decimals": 1, "labels": "ends", "marks": [{"at": 8.6, "show": "?", "answer": "8.60"}]}, {"k": "zoomline", "n": 8.6, "from": 8, "to": 9, "levels": 2}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.7]}, {"k": "zoomline", "n": 0.7, "from": 0, "to": 1, "levels": 2}, {"k": "decimalgrid", "grid": 100, "shaded": 70}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "1.01"}, {"k": "decimalgrid", "shaded": 1}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.01, "show": "?", "answer": "1.01"}]}],
    ],
    "youdo": [
        [{"k": "coins", "bills": [5, 1], "coins": [50, 10, 1, 1]}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.62, "show": "?", "answer": "6.62"}]}, {"k": "pvchart", "digits": "6.62", "cols": ["T", "O", "t", "h"]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "12.09"}, {"k": "numberline", "from": 12, "to": 13, "decimals": 1, "labels": "ends", "marks": [{"at": 12.09, "show": "?", "answer": "12.09"}]}, {"k": "zoomline", "n": 12.09, "from": 12, "to": 13, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 76}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.76, "show": "?", "answer": "0.76"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.76"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "7.40"}, {"k": "decimalgrid", "shaded": 40}, {"k": "numberline", "from": 7, "to": 8, "decimals": 1, "labels": "ends", "marks": [{"at": 7.4, "show": "?", "answer": "7.40"}]}],
        [{"k": "decimalgrid", "shaded": 25}, {"k": "numberline", "from": 0.2, "to": 0.3, "decimals": 2, "labels": "ends", "marks": [{"at": 0.25, "show": "?", "answer": "0.25"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.25"}],
        [{"k": "coins", "bills": [5, 1], "coins": [25, 10, 10, 1]}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 625, "+25"], [625, 635, "+10"], [635, 645, "+10"], [645, 646, "+1"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 46 dh", "?"]], "answers": [646]}],
        [{"k": "coins", "bills": [5], "coins": [25, 25, 25, 50]}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.25, "show": "?", "answer": "6.25"}]}, {"k": "pvchart", "digits": "6.25", "cols": ["T", "O", "t", "h"]}],
        [{"k": "coins", "bills": [], "coins": [50, 50, 50]}, {"k": "numberline", "from": 0, "to": 150, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 150, "+50"]], "label": "dh"}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "6.30", "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "shaded": 30}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.3, "show": "?", "answer": "6.30"}]}],
        [{"k": "pvchart", "digits": "9.04", "cols": ["T", "O", "t", "h"]}, {"k": "decimalgrid", "shaded": 4}, {"k": "numberline", "from": 9, "to": 10, "decimals": 1, "labels": "ends", "marks": [{"at": 9.04, "show": "?", "answer": "9.04"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 9, "showTotal": True}, {"k": "array", "rows": 6, "cols": 9, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "decimalgrid", "shaded": 7, "grid": 10}),
        ({"k": "clock", "time": "3:00", "to": "4:00"}, {"k": "clock", "time": "3:00", "to": "4:00"}),
        ({"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [345]}, {"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [345]}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [], "coins": [25, 25, 25, 25]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "jumps": [[0, 25, "+25"], [25, 50, "+25"], [50, 75, "+25"], [75, 100, "+25"]], "label": "dh"}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "0.32"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "0.32"}),
    ],
    "ido": [
        ({"k": "coins", "bills": [1, 1, 1], "coins": [25, 10, 10]}, {"k": "pvchart", "digits": "3.45", "cols": ["T", "O", "t", "h"]}),
        ({"k": "decimalgrid", "shaded": 45}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}),
        ({"k": "pvchart", "digits": "2.05", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "2.05"}),
    ],
    "wedo": [
        ({"k": "coins", "bills": [10, 5], "coins": [50, 25, 10, 5]}, {"k": "pvchart", "digits": "15.90", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "8.60", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "8.60"}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.7]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "labels": "all", "marks": [0.7]}),
        ({"k": "pvchart", "digits": "1.01", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "1.01"}),
    ],
    "youdo": [
        ({"k": "coins", "bills": [5, 1], "coins": [50, 10, 1, 1]}, {"k": "pvchart", "digits": "6.62", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "4.38", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "12.09"}),
        ({"k": "decimalgrid", "shaded": 76}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.76"}),
        ({"k": "pvchart", "digits": "7.40", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "7.40"}),
        ({"k": "coins", "bills": [], "coins": [25], "grade": 3}, {"k": "decimalgrid", "shaded": 25}),
        ({"k": "coins", "bills": [5, 1], "coins": [25, 10, 10, 1]}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 625, "+25"], [625, 635, "+10"], [635, 645, "+10"], [645, 646, "+1"]], "label": "dh"}),
        ({"k": "coins", "bills": [5], "coins": [25, 25, 25, 50]}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.25, "show": "?", "answer": "6.25"}]}),
        ({"k": "coins", "bills": [], "coins": [50, 50, 50]}, {"k": "numberline", "from": 0, "to": 150, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 100, "+50"], [100, 150, "+50"]], "label": "dh"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "6.30", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "digits": "6.30", "cols": ["T", "O", "t", "h"]}),
        ({"k": "pvchart", "digits": "9.04", "cols": ["T", "O", "t", "h"]}, {"k": "pvchart", "digits": "9.04", "cols": ["T", "O", "t", "h"]}),
    ],
})
