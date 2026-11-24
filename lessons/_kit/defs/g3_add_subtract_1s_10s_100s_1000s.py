"""G3 · Add and subtract 1s, 10s, 100s and 1,000s.
Sources: WRM Y4 Autumn Block 2 Step 1 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Mental, not column addition (that starts next step).
Model first: a Th | H | T | O chart with labelled place value counters (pvbig, defs/_wk14g3.py): change ONE column;
then an open number line that splits the jump to cross a hundred or a thousand (open_line, defs/_cc_b5.py).
Money is Qatari riyals (QR)."""
import svg
from lessons import BOX, yes_no, choices, notes_svg, coins_svg
from defs._g3_place_value import pv4, fmt, write
from defs._g3_rounding import machine
from defs._cc_b5 import guide, finish5, warm_note, open_line
from defs._wk14g3 import Q, learn_note2, frame, PVT, pvbig


def OL(a, b, step, mid, sign="+", blank=False):
    """an open number line from a to b with one stop at mid (the jump split to cross a multiple)."""
    pts = sorted([(fmt(a), a), (fmt(mid), mid), (fmt(b), b)], key=lambda t: t[1])
    if blank:
        return open_line(pts, [None, None], W=600, fs=26)
    lab = [f"{sign} {fmt(abs(pts[1][1] - pts[0][1]))}", f"{sign} {fmt(abs(pts[2][1] - pts[1][1]))}"]
    return open_line(pts, lab, W=600, fs=26)


def OLT(a, b, mid):
    lo, hi = min(a, b), max(a, b)
    sg = "+" if b > a else "−"
    pts = sorted([a, mid, b])
    return {"k": "numberline", "from": lo, "to": hi, "open": True,
            "jumps": [[pts[0], pts[1], f"{sg} {abs(pts[1] - pts[0])}"], [pts[1], pts[2], f"{sg} {abs(pts[2] - pts[1])}"]]}


COLS = ["ones", "tens", "hundreds", "thousands"]

L = dict(
    id="G3_Add_and_subtract_1s_10s_100s_and_1000s", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "partwhole", "flat"],
    grade="Grade 3",
    title="Add and subtract 1s, 10s, 100s and 1,000s",
    ican="I can add and subtract 1s, 10s, 100s and 1,000s in my head.",
    ccss="3.NBT.A.2",
    wrm="WRM Year 4 · Autumn Block 2 · Step 1",
    student_intro="In this lesson we will add and subtract 1s, 10s, 100s and 1,000s. We will find the column that changes.",
    warm4=[
        dict(q='<p class="big">42 ÷ 6 =</p>', a="7", slide="42 ÷ 6 = ___", strand="Divide", when="fluency", calc=True),
        dict(q='Circle the improper fraction.' + choices(["3/4", "5/4", "1/4"]), a="5/4",
             slide="Circle the improper fraction: 3/4, 5/4, 1/4", strand="Fractions", when="last month", calc=False),
        dict(q=f'Find the total.<div class="vis">{notes_svg([5, 1], w=104, h=56)}</div>' + frame(f'QR {BOX}'), a="QR 6",
             slide="Find the total: QR 5 and QR 1. QR ___", strand="Money", when="last term", calc=False),
        dict(q=f'Write the time.<div class="vis">{svg.clock(9, 15, r=70)}</div>' + frame(f'{BOX} : {BOX}'), a="9:15",
             slide="Write the time: ___ : ___", strand="Time", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Write the number.<div class="vis">{pvbig(1, 3, 4, 0, cw=96, r=19)}</div>' + frame(BOX), a="1,340",
             slide="What number is shown? 1 thousand, 3 hundreds, 4 tens."),
        dict(q='<p class="big">627 + 30 =</p>', a="657", slide="627 + 30 = ___", calc=False),
        dict(q='How many thousands are in 4,832?' + frame(f'{BOX} thousands'), a="4", slide="How many thousands are in 4,832?"),
    ],
    intro=dict(
        vocab=[("place value", "the value of a digit from its column"), ("column", "ones, tens, hundreds or thousands"),
               ("exchange", "swap 10 of one for 1 of the next")],
        svg=pvbig(6, 3, 4, 7),
        rule="Add or subtract in ONE column. Only that column changes. If it goes past 9 or below 0, exchange: the next column changes too.",
        stem="I am adding ___. The ___ column will increase by ___.",
    ),
    ido=[
        dict(prompt="Add 2 thousands to 6,347.", svg=pvbig(6, 3, 4, 7), work=frame(f'6,347 + 2,000 = {BOX}'),
             a="6,347 + 2,000 = 8,347. Only the thousands column changes."),
        dict(prompt="Subtract 2 ones from 1,245.", svg=pvbig(1, 2, 4, 5), work=frame(f'1,245 − 2 = {BOX}'),
             a="1,245 − 2 = 1,243. Only the ones column changes."),
        dict(wide=True, prompt="Add 500 to 4,745. Split the jump at 5,045.", svg=OL(4745, 5245, 500, 5045),
             work=frame(f'4,745 + 500 = {BOX}'), a="4,745 + 300 = 5,045, + 200 = 5,245. So 4,745 + 500 = 5,245."),
    ],
    wedo=[
        dict(calc=False, prompt="Complete. Use a place value chart.", work=frame(f'1,261 + 30 = {BOX}') + frame(f'1,261 + 70 = {BOX}') + frame(f'1,261 − 100 = {BOX}'),
             a="1,291 · 1,331 · 1,161"),
        dict(wide=True, prompt="Subtract 70 from 4,745. Write the jumps.", svg=OL(4745, 4675, 70, 4705, "−", blank=True),
             work=frame(f'4,745 − 70 = {BOX}'), a="− 40 to 4,705, − 30 to 4,675. 4,745 − 70 = 4,675."),
        dict(prompt="A rope is 2,915 mm long. Omar cuts off 90 mm. Find the length now.", work=frame(f'{BOX} mm'),
             a="2,915 − 90 = 2,825 mm"),
        dict(prompt="Find the missing number.", work=f'<p class="big">7,534 − ? = 5,534</p>' + frame(f'? = {BOX}'), a="2,000 (7 thousands − 2 thousands = 5 thousands)"),
    ],
    youdo=[
        dict(stars=1, prompt="1. Write the number. 2. Add 3 ones.", svg=pvbig(3, 4, 2, 5),
             work=frame(f'The number is {BOX}') + frame(f'+ 3 ones: {BOX}'), a="3,425 · 3,428"),
        dict(stars=1, prompt="Complete. Use the place value chart.", svg=pv4(5, 3, 7, 8, mode="digits", cw=96),
             work=frame(f'5,378 + 200 = {BOX}') + frame(f'5,378 − 60 = {BOX}'), a="5,578 · 5,318"),
        dict(calc=False, stars=1, prompt="Complete.", work=frame(f'6,058 + 1 = {BOX}') + frame(f'6,058 + 20 = {BOX}') + frame(f'6,058 + 30 = {BOX}'), a="6,059 · 6,078 · 6,088"),
        dict(calc=False, stars=2, prompt="Complete. Look at the tens.", work=frame(f'6,058 + 40 = {BOX}') + frame(f'6,058 + 50 = {BOX}') + frame(f'6,058 + 60 = {BOX}'),
             a="6,098 · 6,108 · 6,118 (+ 50 and + 60: an exchange, the hundreds change too)"),
        dict(stars=2, prompt="Mo adds 100 to each number. Circle the numbers where the thousands change.",
             work=choices(["2,450", "3,928", "4,180", "5,905", "972"]), a="3,928 (4,028), 5,905 (6,005), 972 (1,072)"),
        dict(stars=2, prompt="Ali has QR 1,342. Ali gets QR 500 more. Find the total now.", work=frame(f'QR {BOX}'),
             a="QR 1,842"),
        dict(stars=3, prompt="Eva says, “I take 10 away from 2,562 again and again. Only the tens change.” Is Eva correct?",
             svg=pvbig(2, 5, 6, 2), work=yes_no() + frame(f'2,562 − 70 = {BOX}'), a="No. 2,562 − 70 = 2,492: the hundreds change too."),
        dict(stars=3, prompt="Find the missing numbers.", work=frame(f'6,951 − {BOX} = 6,921') + frame(f'3,500 − {BOX} = 2,700'),
             a="30 · 800"),
    ],
    exit=[
        dict(wide=True, prompt="Complete each machine.", svg=write(svg.stack(machine("3,825", "+ 400"), machine("3,825", "− 50"), gap=18)),
             a="4,225 · 3,775"),
        dict(wide=True, prompt="4,958 + 50 = 5,008. Circle the columns that change.", work=choices(["ones", "tens", "hundreds", "thousands"]),
             a="Tens, hundreds and thousands (it crosses 5,000). The ones stay 8."),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 2 · Step 1 · Add and subtract 1s, 10s, 100s and 1,000s"
L["guide_url"] = "https://drive.google.com/file/d/1GISJILOcZT0RJc81-SGjRgdWFIbYqSgm/view"
STRANDS = ["divide facts", "fractions", "money", "time"]
L["guide"] = guide(
    one="Adding or subtracting 1s, 10s, 100s or 1,000s changes only that one column, unless it crosses the next multiple: “I am adding ___. The ___ column will increase by ___.”",
    dnm="say the value: “3 tens = 30”, not “3”. A column can change the next column when it crosses a multiple (4,958 + 50 = 5,008). This is mental: no column method yet.",
    model="A Th | H | T | O chart with labelled counters: add or take away counters in ONE column. Then an open number line that splits the jump.",
    avoid="Column (written) addition: that is the next step. “Adding 10s never changes the thousands”: it can.",
    strands=STRANDS,
    checks=["Read 1,340 on the chart.", "627 + 30 = 657 (3-digit, from last year).", "4,832 has 4 thousands."],
    gate="if adding 10s and 100s to a 3-digit number is not secure, run the WR TA pre-teach first (627 + 30; 410 − 50 with an exchange).",
    vocab=[("place value", "the value of a digit from its column"), ("column", "ones, tens, hundreds or thousands"),
           ("exchange", "swap 10 of one for 1 of the next")],
    words=["“What number is on the chart? Which column am I changing?”", "“Will the tens column increase or decrease? By how much?”",
           "“Which columns changed? Which stayed the same?”", "“Did we cross the next hundred or thousand? What happens then?”"],
    routine="Read the number, name the column, move counters in that column only, read the new number, say which column changed.",
    route=["6,347 + 2,000: only the thousands change.", "1,245 − 2: only the ones change.",
           "4,745 + 500 crosses 5,000: split the jump, + 300 then + 200."],
    ido_watch=["<b>Changes the wrong column (6,347 + 2,000 = 6,547):</b> “2 thousands. Point to the thousands column.”",
               "<b>Says “add 3” for 3 tens:</b> chorus “3 tens = 30.”"],
    talk="Partner A says which column changes; partner B moves the counters and reads the new number; swap.",
    wedo_watch=["<b>4,745 − 70 = 4,775:</b> “We subtract. Do we jump on or back?”",
                "<b>7,534 − ___ = 5,534, writing 2:</b> “Say the value: 2 thousands = 2,000.”"],
    stuck="Use a 3-digit number first (627 + 30), then 4 digits. Forced choice: “tens or hundreds?” before “why?”",
    indep="Check every student's first ★ problem within 2 minutes. Th | H | T | O charts and counters on the tables.",
    skip="Protect: change one column on the chart and say which column changed. Leave the money problem and the ★★★ problems until the chart method is secure.",
    exits=["4,225 and 3,775. Shows: adds and subtracts a multiple in one column.",
           "4,958 + 50 = 5,008: tens, hundreds and thousands change. Shows: reasons about crossing a multiple."],
    show="True or false: “Adding 100 to 1,950 changes only the hundreds.” (False: 2,050, the thousands change too.)",
    stems="“I am adding ___. The ___ column will increase by ___.” “The ___ stayed the same because I added ___.”",
    support="Th | H | T | O charts with labelled place value counters; blank open number lines.",
)
L["warm_guide"] = warm_note(STRANDS, "Give a multiplication chart for box 1, fraction strips for box 2, play QR notes for box 3 and a clock for box 4.")
L["learn_guide"] = learn_note2(
    ["place value", "column", "exchange"], "Change one column. If it goes past 9 or below 0, exchange: the next column changes too.",
    "“Which column am I changing? By how much?”", "“I am adding ___. The ___ column will increase by ___.”",
    "Use labelled counters on a Th | H | T | O chart. Move counters in one column only.",
    "Saying the digit, not the value. Response: “3 tens is 30. Say the value.”",
    ["place value", "column", "exchange", "add", "subtract"])

finish5(L, {
    "prereq": [
        Q("In this problem we read a number on a place value chart.", "Count the counters in each column.",
          ["Count the thousands: 1.", "Count the hundreds: 3, the tens: 4.", "No ones: write 0.", "Write 1,340."],
          "“How many in each column?”", "“The number is ___.”", "Point and name each column.", "Build it with counters.",
          "Writing 134. Response: “No ones: write a 0 in the ones.”", [PVT(1340)], words=["place value", "column"]),
        Q("In this problem we add 30 to 627.", "Add 3 tens: only the tens change.", ["Find the tens: 2.", "Add 3 tens: 5 tens.", "Write 657."],
          "“3 tens is 30. Which column changes?”", "“627 + 30 = ___.”", "Chorus: “3 tens is 30.”", "Add 3 ten counters to the chart.",
          "Writing 630 or 927. Response: “30 is 3 tens. Change the tens only.”", [PVT(627)], words=["add", "tens"],
          stuck="Gate: run the TA pre-teach (627 + 30) before the lesson."),
        Q("In this problem we find the thousands in 4,832.", "The thousands digit tells the thousands.", ["Point to the thousands digit: 4.", "Write 4."],
          "“Which digit is in the thousands column?”", "“There are ___ thousands.”", "Point and say “thousands”.", "Write 4,832 in a chart.",
          "Writing 4,000 or 48. Response: “How many thousands? The digit is 4.”", [PVT(4832)], words=["thousand", "digit"]),
    ],
    "ido": [
        Q("In this problem we add 2 thousands to 6,347.", "Adding thousands changes only the thousands column.",
          ["Read the number: 6,347.", "Add 2 thousand counters.", "The thousands change: 6 to 8.", "Read 8,347."],
          "“I am adding 2 thousands. Which column changes?”", "“The thousands column will increase by 2.”",
          "Point to the thousands, then say “thousands”.", "Move 2 real counters into the thousands.",
          "Writing 6,547 (wrong column). Response: “2 thousands: put them in the thousands.”", [PVT(6347)], words=["add", "thousand", "column"]),
        Q("In this problem we subtract 2 ones from 1,245.", "Subtracting ones changes only the ones column.",
          ["Read the number: 1,245.", "Take away 2 one counters.", "The ones change: 5 to 3.", "Read 1,243."],
          "“I am subtracting 2 ones. Which column changes?”", "“The ones column will decrease by 2.”",
          "Gesture: take away 2 with your hand.", "Remove 2 real counters.",
          "Writing 1,045 (takes from the hundreds). Response: “2 ones. Take them from the ones.”", [PVT(1245)], words=["subtract", "ones", "column"]),
        Q("In this problem we add 500 to 4,745 on a number line.", "Split the jump to cross the next thousand.",
          ["Jump 300 to the next thousand: 5,045.", "500 is 300 + 200. Jump 200 more.", "Land on 5,245."],
          "“How far to the next thousand? 300.”", "“4,745 + 500 = ___.”",
          "Trace each jump with a finger.", "Show 500 as 300 and 200 in a part-whole model.",
          "Writing 4,245 (hundreds only, no exchange). Response: “7 + 5 hundreds is 12 hundreds. Exchange.”",
          [OLT(4745, 5245, 5045), {"k": "partwhole", "whole": 500, "parts": [300, 200]}, PVT(4745)], words=["jump", "number line", "exchange"]),
    ],
    "wedo": [
        Q("In this problem we add 30, add 70 and subtract 100.", "One column changes, unless we exchange.",
          ["1,261 + 30: tens 6 to 9. Write 1,291.", "1,261 + 70: 13 tens. Exchange: 1,331.", "1,261 − 100: hundreds 2 to 1. Write 1,161."],
          "“Which column changes each time?”", "“The ___ column will increase by 3.”",
          "Partner A names the column, partner B says the answer.", "Build 1,261 with counters.",
          "Writing 1,561 for + 30. Response: “30 is 3 tens. Change the tens.”", [PVT(1261)], words=["add", "subtract", "column"]),
        Q("In this problem we subtract 70 from 4,745 on a number line.", "Jump back to 4,705 first, then 30 more.",
          ["Jump back 40 to 4,705.", "70 is 40 + 30. Jump back 30.", "Land on 4,675."],
          "“Do we jump on or back?”", "“4,745 − 70 = ___.”", "Gesture: jump back with your hand.", "Use a part-whole model: 70 = 40 + 30.",
          "Writing 4,775 (jumped on). Response: “Subtract: jump back.”",
          [OLT(4745, 4675, 4705), {"k": "partwhole", "whole": 70, "parts": [40, 30]}], words=["subtract", "jump"]),
        Q("In this problem we find a rope length after Omar cuts 90 mm.", "Cut off means subtract.",
          ["Read: 2,915 mm, cut off 90 mm.", "Subtract 9 tens: the tens go below 0.", "Exchange 1 hundred: 2,825.", "Write 2,825 mm."],
          "“Cut off: add or subtract?”", "“The rope is ___ mm now.”", "Act out cutting a string.", "Build 2,915 and take 9 tens.",
          "Writing 2,925 or 3,005 (adds). Response: “Cut off makes it shorter: subtract.”",
          [PVT(2915), {"k": "barmodel", "mode": "partwhole", "whole": 2915, "parts": [90, "?"], "unit": "mm", "answer": 2825}],
          words=["subtract", "exchange"]),
        Q("In this problem we find the missing number in 7,534 − ___ = 5,534.", "Only the thousands changed: 2 thousands.",
          ["Compare the numbers column by column.", "Only the thousands changed: 7 to 5.", "2 thousands is 2,000."],
          "“What is the same? What is different?”", "“7 thousands − 2 thousands = 5 thousands.”",
          "Point to each column: same or different.", "Build 7,534 and remove thousands.",
          "Writing 2. Response: “Say the value: 2 thousands is 2,000.”", [PVT(7534)], words=["thousand", "missing number"]),
    ],
    "youdo": [
        Q("In this problem we write the number and add 3 ones.", "★ Only the ones change.", ["Write 3,425.", "Add 3 to the ones: 5 to 8.", "Write 3,428."],
          "“Which column changes?”", "“The ones column will increase by 3.”", "Name each column aloud.", "Add 3 real one counters.",
          "Writing 3,725. Response: “3 ones go in the ones.”", [PVT(3425)], words=["ones", "add"],
          tell="“Write the number first. Then add.”"),
        Q("In this problem we add 200 and subtract 60.", "★ One column changes each time.",
          ["5,378 + 200: hundreds 3 to 5.", "Write 5,578.", "5,378 − 60: tens 7 to 1.", "Write 5,318."],
          "“200 is 2 hundreds. 60 is 6 tens.”", "“The ___ column changes.”", "Chorus: “60 is 6 tens.”", "Use the digit chart.",
          "Writing 5,372 for − 60. Response: “60 is 6 tens.”", [PVT(5378)], words=["column", "hundreds"],
          tell="“Find the column first.”"),
        Q("In this problem we add 1, 20 and 30 to 6,058.", "★ One column changes each time.", ["6,058 + 1: ones 8 to 9.", "6,058 + 20: tens 5 to 7.", "6,058 + 30: tens 5 to 8."],
          "“Add tens. Which column changes?”", "“The tens column will increase by ___.”", "Count on in tens aloud.", "Add ten counters.",
          "Writing 6,258. Response: “20 is 2 tens, not 2 hundreds.”", [PVT(6058)], words=["tens", "add"],
          tell="“Count on in tens: 6,068, 6,078.”"),
        Q("In this problem we add 40, 50 and 60 to 6,058.", "★★ 5 tens + 5 tens = 10 tens: exchange.",
          ["6,058 + 40 = 6,098.", "6,058 + 50: 10 tens. Exchange for 1 hundred.", "Write 6,108. Then 6,118."],
          "“10 tens make 1 hundred.”", "“I can exchange 10 tens for 1 hundred.”", "Show the exchange with counters.", "Swap 10 ten counters for 1 hundred.",
          "Writing 6,0108. Response: “10 tens: exchange for 1 hundred.”", [PVT(6058), {"k": "numberline", "from": 6050, "to": 6110, "step": 10, "labels": "all", "marks": [6058]}],
          words=["exchange", "tens"], tell="“Watch the tens. Do they go past 9?”"),
        Q("In this problem we find which numbers change thousands when we add 100.", "★★ Hundreds digit 9: it crosses a thousand.",
          ["Add 100 to each number.", "Is the hundreds digit 9?", "Circle 3,928, 5,905 and 972."],
          "“Which numbers have 9 hundreds?”", "“___ + 100 = ___. The thousands changed.”", "Read each number aloud.", "Add 100 to each with counters.",
          "Missing 972. Response: “972 + 100 = 1,072. It now has thousands.”", [PVT(3928), PVT(5905), PVT(972)], words=["hundreds", "thousand"],
          tell="“Look for 9 in the hundreds.”"),
        Q("In this problem we add QR 500 to QR 1,342.", "★★ Gets more: add 5 hundreds.", ["Read: QR 1,342 and QR 500 more.", "Add 5 hundreds: 3 to 8.", "Write QR 1,842."],
          "“More money: add or subtract?”", "“Ali has QR ___ now.”", "Point to “more” and say “add”.", "Use play QR 100 notes.",
          "Writing QR 1,347. Response: “500 is 5 hundreds.”", [PVT(1342), {"k": "coins", "bills": [500, 500, 100, 100, 100, 10, 10, 10, 10, 1, 1]}],
          words=["add", "total"], tell="“More money: add.”"),
        Q("In this problem we check Eva. Eva says only the tens change.", "★★★ Taking 10s can cross a hundred.",
          ["Count back in 10s from 2,562.", "2,562 − 70 = 2,492.", "The hundreds changed: 5 to 4.", "Circle No."],
          "“Keep taking 10. What happens after 2,502?”", "“Eva is not correct because ___.”", "Frame: “The ___ changed too.”", "Count back on a line in 10s.",
          "Agreeing with Eva. Response: “2,502 − 10 = 2,492. Did the hundreds change?”",
          [{"k": "numberline", "from": 2480, "to": 2570, "step": 10, "labels": "all", "marks": [2562]}, PVT(2562)], words=["subtract", "tens"],
          tell="“Count back past 2,500. Watch the hundreds.”", reveals="Reasons about crossing a multiple."),
        Q("In this problem we find the missing numbers.", "★★★ Compare the columns to find what changed.",
          ["6,951 to 6,921: tens 5 to 2: 30.", "3,500 to 2,700: 800 (crosses a thousand).", "Check: 3,500 − 800 = 2,700."],
          "“What is the same? What changed?”", "“I subtracted ___.”", "Point to each column: same or different.", "Build each number with counters.",
          "Writing 3 for the first. Response: “Say the value: 3 tens is 30.”", [PVT(6951), OLT(3500, 2700, 3000)], words=["missing number", "subtract"],
          tell="“Look at each column. Which one changed?”", reveals="Uses place value to find the inverse."),
    ],
    "exit": [
        Q("In this problem we add 400 and subtract 50.", "Name the column each time.", ["3,825 + 400 = 4,225.", "3,825 − 50: exchange 1 hundred. 3,775."],
          "“Which column changes?”", "“The ___ column will increase by ___.”", "Read both aloud first.", "Allow a chart and counters.",
          "Writing 3,875 for − 50. Response: “Subtract 5 tens. 2 tens take 5 tens? Exchange.”", [PVT(3825)], words=["add", "subtract"],
          reveals="Adds and subtracts a multiple: 4,225 and 3,775."),
        Q("In this problem we find the columns that change in 4,958 + 50.", "Crossing a thousand changes 3 columns.", ["Compare 4,958 and 5,008 column by column.", "Ones stay 8. Tens, hundreds, thousands change.", "Circle tens, hundreds and thousands."],
          "“Did it cross the next thousand?”", "“The tens, hundreds and thousands changed.”", "Frame: “The ___ changed.”", "Allow counters to exchange.",
          "Circling only tens. Response: “Compare every column: 9 hundreds became 0.”", [PVT(4958), OLT(4958, 5008, 5000)], words=["exchange", "thousand"],
          reveals="Reasons about crossing a multiple."),
    ],
})
