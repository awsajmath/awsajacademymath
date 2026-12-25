"""Grade 5 · Short division (G5 W03).
Sources: WRM Year 6 Autumn Block 2 (Addition, subtraction, multiplication and division) Step 9 teaching slides,
worksheet, answers and its Guide D teaching guide (Curriculum Hub). Short division divides one place at a time from the
greatest place; what is left in a place is exchanged into the next place (a small digit); a place with no full group gets
a 0; the remainder is always less than the divisor and is read in context (349 guests, 8 at a table: 44 tables).
Pictures: place value counters ringed in groups of the divisor, the DMSB card and short division on squared paper with
place value headings. Simplified for Grade 5 (SPED / ELL). Test formats practised: 4-digit and 5-digit ÷ 1-digit in the
bus stop, 4-option multiple choice, True / False, word problems with a remainder (own working grid), "Explain why".
Year build yb76."""
from defs._yb76_g5 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, vis, bus, dmsb, pvc,
                           SD_T, MC_T, PV_T, GRID_T)


def sd(dividend, divisor):
    """short division worked out: (answer digits lined up with the dividend, carries {index: digit}, remainder)."""
    d = str(dividend)
    ans, carries, r = "", {}, 0
    for i, ch in enumerate(d):
        v = r * 10 + int(ch)
        if r and i:
            carries[i] = r
        ans += str(v // divisor)
        r = v % divisor
    return ans, carries, r


def B(dividend, divisor, show=False, rbox=False, cell=64, fs=36):
    """the bus stop picture: blank to write in, or worked (show=True)."""
    a, c, r = sd(dividend, divisor)
    if show:
        return bus(str(dividend), divisor, a, c, rem=(r if (rbox or r) else None), cell=cell, fs=fs)
    return bus(str(dividend), divisor, None, rbox=rbox, cell=cell, fs=fs)


WARM4 = [
    calc("9 × 8 =", "72", "Multiply", "fluency"),
    Wm(wq("Round 4,562,318 to the nearest million.", None, "{B}"), "5,000,000", "Round 4,562,318 to the nearest million.",
       "Place value", "last week"),
    calc("45,210 − 18,635 =", "26,575", "Subtract", "last month"),
    Wm(wq("A rectangle is 12 cm by 7 cm. Find the perimeter.", None, "{B} cm"), "38 cm",
       "A rectangle is 12 cm by 7 cm. Perimeter = ___ cm", "Perimeter", "last term"),
]

L = dict(
    id="G5_Short_division", warm_h=30, check_h=46,
    tools=["column", "pvchart", "multchart", "grid"],
    grade="Grade 5",
    title="Short division",
    ican="I can divide a 4-digit number by a 1-digit number with short division and explain the remainder.",
    ccss="5.NBT.B.6",
    wrm="WRM Year 6 · Autumn Block 2 · Step 9",
    prereq=[
        calc("42 ÷ 6 =", "7", "Division facts", "check"),
        calc("900 ÷ 3 =", "300", "Divide hundreds", "check"),
        dict(q=big("1 thousand = {B} hundreds"), a="10", slide="1 thousand = ___ hundreds"),
    ],
    intro=dict(
        vocab=[("divisor", "the number we divide by: 4 in 5,291 ÷ 4"), ("remainder", "what is left over: r 3"),
               ("exchange", "1 left in a place makes 10 in the next place")],
        svg=B(5291, 4, show=True, rbox=True),
        rule="Start with the greatest place. Divide, Multiply, Subtract, Bring down. What is left goes to the next place as a small digit.",
        stem="___ thousands ÷ ___ = ___ thousands, remainder ___. I exchange it for ___ hundreds.",
    ),
    ido=[
        dict(prompt="Find 4,884 ÷ 4. Look at the groups of 4.", svg=pvc([4, 8, 8, 4], divisor=4, r=20, gap=48), work=fr("4,884 ÷ 4 = {B}"),
             a="1,221", notes="1 group of 4 thousands, 2 groups of 4 hundreds, 2 groups of 4 tens, 1 group of 4 ones: 1,221."),
        dict(prompt="Find 5,291 ÷ 4. Use short division.", svg=B(5291, 4, rbox=True), work=fr("5,291 ÷ 4 = {B} r {B}"),
             a="1,322 r 3", notes="5 ÷ 4 = 1 r 1: exchange, 12 hundreds. 12 ÷ 4 = 3. 9 ÷ 4 = 2 r 1: exchange, 11 ones. 11 ÷ 4 = 2 r 3."),
        dict(prompt="Find 24,642 ÷ 6. Use short division.", svg=B(24642, 6), work="",
             a="4,107", notes="2 ÷ 6 = 0: exchange, 24 thousands ÷ 6 = 4. 6 ÷ 6 = 1. 4 ÷ 6 = 0: write 0, exchange, 42 ÷ 6 = 7."),
    ],
    wedo=[
        dict(prompt="Find 9,369 ÷ 3. Use short division.", svg=B(9369, 3), work="", a="3,123"),
        dict(prompt="Find 262 ÷ 3. Write the remainder.", svg=B(262, 3, rbox=True), work="", a="87 r 1"),
        dict(prompt="Jaber says: “8,036 ÷ 4 = 209.” Circle True or False. Find the answer.", svg=B(8036, 4),
             work=TF + fr("8,036 ÷ 4 = {B}"), a="False. 8,036 ÷ 4 = 2,009: Jaber lost the 0s."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 8,564 ÷ 4. Use short division.", svg=B(8564, 4), work="", a="2,141"),
        dict(stars=1, prompt="Find 7,085 ÷ 5. Use short division.", svg=B(7085, 5), work="", a="1,417"),
        dict(stars=1, prompt="Find the answer.", work=big("637 ÷ 5 ="), calc=True, a="127 r 2"),
        dict(stars=2, prompt="Find 70,827 ÷ 3. Use short division.", svg=B(70827, 3), work="", a="23,609"),
        dict(stars=2, prompt="Which division has a remainder of 2? Circle.", work=mc(["756 ÷ 4", "757 ÷ 4", "758 ÷ 4", "759 ÷ 4"]),
             a="c) 758 ÷ 4 = 189 r 2"),
        dict(stars=2, prompt="A farm has 18,451 strawberries. A box holds 8. How many full boxes?",
             work=fr("{B} full boxes"), a="2,306 full boxes (18,451 ÷ 8 = 2,306 r 3)", multistep=True),
        dict(stars=3, prompt="1,136 visitors go on a ride. 7 people fit on the ride at a time. How many rides so all go once?",
             work=fr("{B} rides"), a="163 rides (1,136 ÷ 7 = 162 r 2, so 1 more ride)", multistep=True),
        dict(stars=3, prompt="Saad says: “263 ÷ 3 = 86 r 5.” Explain why Saad is wrong.",
             work=frs("263 ÷ 3 = {B} r {B}", "The remainder must be less than {B}."),
             a="87 r 2. 5 is more than 3, so 1 more group of 3 fits. The remainder must be less than 3.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 6,252 ÷ 4. Use short division.", svg=B(6252, 4), work="", a="1,563"),
        dict(wide=True, prompt="349 guests come to a party. 8 guests sit at each table. How many tables do we need?",
             work=fr("{B} tables"), a="44 tables (349 ÷ 8 = 43 r 5, so 1 more table)", multistep=True),
    ],
)
L["student_intro"] = "In this lesson we will divide with short division. We divide one place at a time and explain the remainder."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a place value chart for box 2, grid paper for box 3 and a rectangle drawing for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 2 · Step 9 · Short division"
L["guide_url"] = "https://drive.google.com/file/d/1K7wynvtB1gRJAoJYgg-3qv8snewFefRb/view"
L["guide"] = guide(
    one="Short division divides one place at a time from the greatest place; what is left is exchanged into the next place: “___ hundreds ÷ ___ = ___ hundreds, remainder ___. I exchange it for ___ tens.”",
    dnm="a place with no full group gets a 0 (24,642 ÷ 6 = 4,107). The remainder is always less than the divisor.",
    model="Place value counters ringed in groups of the divisor, beside the division symbol on squared paper. The DMSB card stays on the board.",
    avoid="Digit tricks with no place value; starting from the ones; long division by 2-digit numbers (next step).",
    strands=["multiply (fluency)", "place value (last week)", "subtract (last month)", "perimeter (last term)"],
    checks=["42 ÷ 6 = 7.", "900 ÷ 3 = 300.", "1 thousand = 10 hundreds."],
    gate="if division facts are not secure, list the multiples of the divisor beside the problem (or a multiplication chart, read down the column).",
    vocab=[("divisor", "the number we divide by"), ("remainder", "what is left over"), ("exchange", "1 left makes 10 in the next place")],
    words=["“How many groups of 4 in this place?”", "“What is left? Exchange it into the next place.”", "“Write each answer digit above its own place.”",
           "“What does the remainder mean here?”"],
    routine="Divide, Multiply, Subtract, Bring down (exchange). Next place. Read the remainder. Check: answer × divisor + remainder.",
    route=["4,884 ÷ 4 with counters: 1,221.", "5,291 ÷ 4: exchange twice, 1,322 r 3.", "24,642 ÷ 6: 0 groups, write 0: 4,107.",
           "We Do: 9,369 ÷ 3; 262 ÷ 3 = 87 r 1; Jaber's lost zeros."],
    ido_watch=["<b>Forgets to exchange:</b> “What is left? Write it small in front of the next digit.”",
               "<b>Drops the 0 (4,17):</b> “No 6s in 4 tens. Write 0 so every digit stays in its place.”"],
    talk="Partner A says D and M, partner B says S and B. Swap each place. Check with multiplication.",
    wedo_watch=["<b>Remainder bigger than the divisor:</b> “Can another group of 3 fit? Then divide again.”",
                "<b>Agrees with Jaber:</b> “Check: 209 × 4 = 836. Is that 8,036?”"],
    stuck="Back to counters: ring groups of the divisor in each place; exchange 1 counter for 10 in the next place.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper, place value charts and multiplication charts on the tables.",
    skip="Protect: the short division problems (★). Leave the ride problem and Explain until the method is secure.",
    exits=["6,252 ÷ 4 = 1,563. Shows: exchanges in 3 places.", "349 ÷ 8 = 43 r 5, so 44 tables. Shows: reads the remainder in context."],
    show="“Is 263 ÷ 3 = 86 r 5?” (No: 5 is more than 3, so 1 more group fits: 87 r 2.)",
    stems="“___ ÷ ___ = ___, remainder ___.” “I exchange ___ for ___.” “No groups, so I write 0.” “The remainder means ___.”",
    support="Grid paper (8 mm), the DMSB card, place value counters, a multiplication chart (read down the column).",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: divisor, remainder, exchange.",
                      point="5,291 ÷ 4: 5 thousands ÷ 4 = 1 thousand, 1 thousand left. 1 thousand = 10 hundreds, so we now have 12 hundreds. That is why the small 1 goes in front of the 2.",
                      ell="Point to each word in the picture: divisor (4), remainder (r 3), exchange (the small red digit). Students echo.",
                      student="“5 thousands ÷ 4 = 1 thousand, remainder 1. I exchange it for 10 hundreds.” Rehearse: choral, partner, on your own.",
                      tier2="Place value counters on a chart: ring groups of 4, swap 1 left-over counter for 10 in the next place.",
                      watch="Students who write the remainder in the answer (11). Response: “One digit above each place. The left-over goes small in front of the next digit.”")

attach(L, {
    "prereq": [
        N("In this problem we use a division fact.", "6 × 7 = 42, so 42 ÷ 6 = 7: division undoes multiplication.", ["Think: 6 × ? = 42.", "7."],
          "Frame: “6 × ___ = 42.”", "Multiplication chart: read down the 6 column.", "Writing 8. Response: “Check: 6 × 8 = 48.”",
          stuck="Gate: if facts are not secure, list the multiples of the divisor first.", tools=[MC_T(6)]),
        N("In this problem we divide hundreds.", "9 hundreds ÷ 3 = 3 hundreds = 300.", ["9 ÷ 3 = 3.", "3 hundreds = 300."],
          "Frame: “9 hundreds ÷ 3 = ___ hundreds.”", "Place value chart with 9 hundreds counters.", "Writing 3. Response: “3 what? 3 hundreds.”",
          tools=[PV_T(900, ["H", "T", "O"])]),
        N("In this problem we exchange.", "1 thousand = 10 hundreds: this exchange is what the small digit shows.", ["1 thousand.", "Swap for 10 hundreds."],
          "Frame: “1 thousand = ___ hundreds.”", "Exchange 1 thousands counter for 10 hundreds counters.", "Writing 100. Response: “How many hundreds counters?”",
          tools=[PV_T(1000, ["Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we divide with counters.", "Each place splits into groups of 4: 1 group of thousands, 2 of hundreds, 2 of tens, 1 of ones: 1,221.",
          ["Count the rings in each place.", "Write the digit above its place.", "Read: 1,221."], "Say: “1 group of 4 thousands.” Students echo.",
          "Real place value counters.", "Counting all counters (24). Response: “Count the rings, not the counters.”",
          say="“How many groups of 4 in the thousands?”", tools=[PV_T(4884, ["Th", "H", "T", "O"]), SD_T(4884, 4)]),
        N("In this problem we exchange and find a remainder.", "1 thousand left = 10 hundreds, so 12 hundreds. 1 ten left = 10 ones, so 11 ones. 11 ÷ 4 = 2 r 3.",
          ["5 ÷ 4 = 1 r 1. Write small 1.", "12 ÷ 4 = 3.", "9 ÷ 4 = 2 r 1. Write small 1.", "11 ÷ 4 = 2 r 3."],
          "Point to each small digit: “exchange”.", "DMSB card on the desk.", "Writing 12 above the hundreds. Response: “One digit above each place.”",
          say="“What is left? Where does it go?”", tools=[SD_T(5291, 4)]),
        N("In this problem we write a 0.", "No 6s in 4 tens, so 0 tens; the 0 keeps the 7 in the ones place: 4,107, not 417.",
          ["2 ÷ 6 = 0: exchange, 24.", "24 ÷ 6 = 4.", "6 ÷ 6 = 1.", "4 ÷ 6 = 0: write 0, exchange, 42.", "42 ÷ 6 = 7."],
          "Frame: “No groups, so I write 0.”", "Highlight each place with a finger.", "Writing 417. Response: “Read the places: is it 4 thousands?”",
          tools=[SD_T(24642, 6)]),
    ],
    "wedo": [
        N("In this problem we divide with no exchange.", "Each digit divides by 3 exactly: 3, 1, 2, 3.", ["9 ÷ 3.", "3 ÷ 3.", "6 ÷ 3.", "9 ÷ 3."],
          "Partners say: “9 thousands ÷ 3 = 3 thousands.”", "Counters for each place.", "Starting from the ones. Response: “Start at the greatest place.”",
          tools=[SD_T(9369, 3)]),
        N("In this problem we find a remainder.", "26 ÷ 3 = 8 r 2, exchange: 22 ÷ 3 = 7 r 1. The remainder 1 is less than 3.",
          ["2 ÷ 3 = 0: exchange.", "26 ÷ 3 = 8 r 2: exchange.", "22 ÷ 3 = 7 r 1.", "Write r 1."], "Frame: “The remainder is ___.”",
          "List multiples of 3 beside it.", "A remainder of 4. Response: “Can another 3 fit in 4?”", tools=[SD_T(262, 3)]),
        N("In this problem we check Jaber.", "Check by multiplying: 209 × 4 = 836, not 8,036. No 4s in 0 hundreds or 3 tens: 2 zeros, 2,009.",
          ["8 ÷ 4 = 2.", "0 ÷ 4 = 0.", "3 ÷ 4 = 0: exchange.", "36 ÷ 4 = 9."], "Frame: “Jaber is wrong because ___.”",
          "Place value headings above each digit.", "Circling True. Response: “Check: 209 × 4.”", tools=[SD_T(8036, 4)]),
    ],
    "youdo": [
        N("In this problem we divide by 4.", "8,564 ÷ 4 = 2,141: one exchange in the hundreds.", ["8 ÷ 4 = 2.", "5 ÷ 4 = 1 r 1: exchange.", "16 ÷ 4 = 4.", "4 ÷ 4 = 1."],
          "Frame: “___ ÷ 4 = ___.”", "DMSB card.", "Writing 2,1,4,1 with no exchange. Response: “What is left after 5 ÷ 4?”",
          tell="“Start at the thousands.”", tools=[SD_T(8564, 4)]),
        N("In this problem we divide by 5.", "7,085 ÷ 5 = 1,417.", ["7 ÷ 5 = 1 r 2: exchange.", "20 ÷ 5 = 4.", "8 ÷ 5 = 1 r 3: exchange.", "35 ÷ 5 = 7."],
          "Frame: “___ left, so I exchange.”", "Count in 5s on a list.", "Writing 0 for 20 ÷ 5. Response: “The small 2 makes 20 hundreds.”",
          tell="“Look at the 0: is there a small digit in front?”", tools=[SD_T(7085, 5)]),
        N("In this problem we divide on grid paper.", "637 ÷ 5 = 127 r 2. Check: 127 × 5 + 2 = 637.", ["6 ÷ 5 = 1 r 1.", "13 ÷ 5 = 2 r 3.", "37 ÷ 5 = 7 r 2."],
          "Frame: “637 ÷ 5 = ___ r ___.”", "Grid paper with headings.", "Remainder 7. Response: “Can 5 fit in 7?”", tell="“Draw the division symbol first.”",
          tools=[SD_T(637, 5)]),
        N("In this problem we divide a 5-digit number.", "70,827 ÷ 3 = 23,609: no 3s in 2 tens, so 0.",
          ["7 ÷ 3 = 2 r 1.", "10 ÷ 3 = 3 r 1.", "18 ÷ 3 = 6.", "2 ÷ 3 = 0: exchange.", "27 ÷ 3 = 9."],
          "Frame: “No groups, so I write 0.”", "Place value headings TTh Th H T O.", "Writing 2,369. Response: “Read the places.”",
          tell="“5 digits: 5 answer places.”", tools=[SD_T(70827, 3)]),
        N("In this problem we compare remainders.", "756 is a multiple of 4 (r 0). 757 is 1 more (r 1), 758 is 2 more (r 2).",
          ["Find 756 ÷ 4 = 189 r 0.", "Each 1 more adds 1 to the remainder.", "Circle c)."], "Frame: “758 is ___ more than 756.”",
          "Do each division on grid paper.", "Circling a). Response: “What is left after 756 ÷ 4?”", tell="“Find one, then think.”",
          tools=[SD_T(758, 4)]),
        N("In this problem the remainder does not make a full box.", "18,451 ÷ 8 = 2,306 r 3. The 3 strawberries do not fill a box, so 2,306 full boxes.",
          ["18 ÷ 8 = 2 r 2.", "24 ÷ 8 = 3.", "5 ÷ 8 = 0: exchange.", "51 ÷ 8 = 6 r 3.", "Full boxes: 2,306."],
          "Pre-teach “full”. Frame: “___ full boxes. ___ left over.”", "Draw 1 box of 8.", "Answering 2,307. Response: “Is the last box full?”",
          tell="“Full boxes only: ignore the remainder.”", tools=[SD_T(18451, 8)]),
        N("In this problem the remainder needs 1 more ride.", "1,136 ÷ 7 = 162 r 2. The 2 people still need a ride, so 163 rides.",
          ["Divide: 162 r 2.", "2 people are left.", "1 more ride: 163."], "Frame: “___ people are left, so ___ rides.”",
          "Act it out with 15 counters and groups of 7.", "Answering 162. Response: “Do the last 2 people ride?”",
          tell="“Everyone must ride.”", reveals="Reads the remainder in context. Skip if overloaded.", tools=[SD_T(1136, 7)]),
        N("In this problem we explain the remainder.", "A remainder of 5 holds another group of 3, so 263 ÷ 3 = 87 r 2. The remainder is always less than the divisor.",
          ["Is 5 less than 3? No.", "1 more group: 87.", "5 − 3 = 2: r 2."], "Frame: “The remainder must be less than ___.”",
          "Counters: 5 left, ring 1 more group of 3.", "Saying “86 × 3 + 5 = 263, so Saad is right.” Response: “Can another group of 3 fit in 5?”",
          tell="“Look at the remainder and the divisor.”", reveals="Knows the remainder is less than the divisor. Skip if overloaded.", tools=[SD_T(263, 3)]),
    ],
    "exit": [
        N("In this problem we use short division.", "6,252 ÷ 4 = 1,563.", ["6 ÷ 4 = 1 r 2.", "22 ÷ 4 = 5 r 2.", "25 ÷ 4 = 6 r 1.", "12 ÷ 4 = 3."],
          "Read the question aloud.", "Read aloud; no prompting.", "Lost exchanges (1,513). Note it.", reveals="Exchanges in 3 places."),
        N("In this problem we read the remainder.", "349 ÷ 8 = 43 r 5. The 5 guests need a table: 44.", ["Divide: 43 r 5.", "5 guests left.", "44 tables."],
          "Read the question aloud.", "Read aloud.", "Answering 43. Note it.", reveals="Reads the remainder in context."),
    ],
})


# ---------- 26 Nov: Visual / concrete support card on every problem + warm-up guides (QA qw6 part 4)
from lessons import _gd as _gd26
def _S(c, v, s, t, i=None):
    return dict(concrete=c, visual=v, say=s, tools=t, **({"ideas": i} if i else {}))
_PC = {4: ["Th", "H", "T", "O"], 5: ["TTh", "Th", "H", "T", "O"], 3: ["H", "T", "O"]}
def _SD(n, d, extra=""):
    q, r = divmod(n, d)
    ans = f"{q:,}" + (f" r {r}" if r else "")
    return _S([f"Make {n:,} with place value counters on a chart.", f"Start at the greatest place. Share the counters into {d} groups (or ring groups of {d}).",
               "Exchange what is left for 10 counters in the next place. Write 0 if a place has no full group.", f"Each group: {ans}." + extra],
              [f"Draw {d} circles. Share each place in turn, writing the digit above its place.", f"Check: {q:,} × {d}" + (f" + {r}" if r else "") + f" = {n:,}."],
              "“Share one place at a time. Exchange what is left.”", [{"k": "pvchart", "digits": f"{n:,}", "cols": _PC.get(len(str(n)), ["Th", "H", "T", "O"])}, SD_T(n, d)])
_SUP = {
    "prereq": [
        _S(["Take 42 counters. Share them into 6 groups: 7 each."], ["Multiplication chart: read down column 6 to 42."], "“6 groups of 7 make 42.”", [{"k": "equalgroups", "groups": 6, "each": 7, "total": 42}]),
        _S(["Take 9 hundred counters. Share into 3 groups: 3 hundreds each = 300."], ["Draw 3 circles with 3 hundreds in each."], "“9 hundreds ÷ 3 = 3 hundreds.”", [{"k": "pvchart", "digits": 900, "cols": ["H", "T", "O"]}]),
        _S(["Take 1 thousand cube. Exchange it for 10 hundred flats."], ["Draw 1 thousand = 10 hundreds on a chart."], "“1 in a place is 10 in the next place down.”", [{"k": "pvchart", "digits": 1000, "cols": ["Th", "H", "T", "O"]}]),
    ],
    "ido": [_SD(4884, 4), _SD(5291, 4), _SD(24642, 6)],
    "wedo": [_SD(9369, 3), _SD(262, 3), _SD(8036, 4, " Jaber lost the 0s: 2,009, not 209.")],
    "youdo": [_SD(8564, 4), _SD(7085, 5), _SD(637, 5), _SD(70827, 3),
              _S(["Take 756, 757, 758 and 759 counters (or use a multiplication chart).", "Share each into 4: which leaves 2?"], ["756 is 189 × 4. Count on: 757 r 1, 758 r 2."], "“The remainder is what is left over.”",
                 [SD_T(758, 4), {"k": "equalgroups", "groups": 4, "each": 189, "total": 758, "remainder": 2}]),
              _SD(18451, 8, " Full boxes only: 2,306."), _SD(1136, 7, " 2 people are left, so 1 more ride: 163."), _SD(263, 3, " The remainder 2 is less than 3.")],
    "exit": [_SD(6252, 4), _SD(349, 8, " 5 guests are left, so 1 more table: 44.")],
}
for _k, _rows in _SUP.items():
    assert len(_rows) == len(L[_k]), (_k, len(_rows), len(L[_k]))
    for _p, _s in zip(L[_k], _rows):
        _p["guide"] = _p["guide"] + _gd26(support=_s)
L["warm4_guides"] = [
    _gd26(intro="In this box we multiply 9 by 8.", steps=["10 × 8 = 80.", "Take away one 8: 72."], point="9 eights is 10 eights take away 1 eight.",
          ell="Frame: “9 times 8 is ___.”", tier2="Multiplication chart, column 8.", watch="Writing 63 or 81. Response: “10 eights take away 1 eight.”", tools=[MC_T(8)],
          support=_S(["Make 10 rows of 8 counters: 80.", "Take away 1 row: 72."], ["Draw a 9 by 8 array."], "“1 eight less than 80.”", [{"k": "array", "rows": 9, "cols": 8}])),
    _gd26(intro="In this box we round 4,562,318 to the nearest million.", steps=["It is between 4 million and 5 million.", "Look at the hundred thousands: 5.", "5 rounds up: 5,000,000."],
          point="4,562,318 is past halfway (4,500,000), so it is closer to 5 million.", ell="Frame: “It rounds to ___.”", tier2="Number line 4 million to 5 million.",
          watch="Writing 4,000,000. Response: “Is it past halfway?”", tools=[{"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4500000, 4562318]}],
          support=_S(["Put 4,562,318 on a place value chart.", "Cover the digits after the millions; the next digit is 5: round up."], ["Number line 4 to 5 million. Mark halfway and the number."],
                     "“Which million is it closer to?”", [{"k": "pvchart", "digits": "4,562,318"}])),
    _gd26(intro="In this box we subtract 18,635 from 45,210.", steps=["Line up the places.", "Exchange where the top digit is smaller.", "26,575."],
          point="When a place has too few, we exchange 1 from the next place for 10.", ell="Frame: “45,210 take away 18,635 is ___.”", tier2="Place value counters.",
          watch="Writing 33,425 (took the smaller digit from the bigger). Response: “Top minus bottom. Exchange.”", tools=[{"k": "column", "op": "-", "a": "45,210", "b": "18,635"}],
          support=_S(["Make 45,210 with place value counters.", "Exchange where needed. Take away 18,635.", "Count: 26,575."], ["Number line: count on from 18,635 to 19,000 (365), to 45,000 (26,000), to 45,210 (210)."],
                     "“Count on to find the difference.”", [{"k": "numberline", "from": 18000, "to": 46000, "step": 1000, "labels": "ends", "marks": [18635, 19000, 45000, 45210]}])),
    _gd26(intro="In this box we find the perimeter of a 12 cm by 7 cm rectangle.", steps=["Add all 4 sides.", "12 + 7 + 12 + 7 = 38 cm."], point="Perimeter is the distance around, so every side counts once.",
          ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the rectangle and check off each side.", watch="Writing 84 (12 × 7, the area) or 19. Response: “Around: add all 4 sides.”",
          tools=[{"k": "grid", "cols": 14, "rows": 9}],
          support=_S(["Lay string around a 12 by 7 tile rectangle.", "Measure the string: 38 cm."], ["Draw the rectangle. Write each side. Check off as you add."], "“Every side counts once.”", [{"k": "grid", "cols": 14, "rows": 9}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]):
    _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# column pvchart areamodel equalgroups (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8}, {"k": "array", "rows": 9, "cols": 8}, {"k": "areamodel", "a": 8, "b": 9, "split": [[8], [5, 4]]}],
        [{"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4500000, 4562318]}, {"k": "pvchart", "digits": "4,562,318"}, {"k": "zoomline", "n": "4500000", "round": "1000000"}],
        [{"k": "column", "op": "-", "a": "45,210", "b": "18,635"}, {"k": "numberline", "from": 18000, "to": 46000, "step": 1000, "labels": "ends", "marks": [18635, 19000, 45000, 45210]}, {"k": "pvchart", "digits": "45,210", "cols": ["TTh", "Th", "H", "T", "O"]}],
        [{"k": "grid", "cols": 14, "rows": 9}, {"k": "array", "rows": 9, "cols": 14, "showTotal": True}, {"k": "perimeter", "sides": [14, 9, 14, 9], "show": "both", "units": True}],
    ],
    "prereq": [
        [{"k": "column", "op": "÷", "a": "42", "b": "6", "mode": "steps"}, {"k": "pvchart", "digits": "42", "cols": ["T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": 42, "answer": 7}],
        [{"k": "column", "op": "÷", "a": "900", "b": "3", "mode": "steps"}, {"k": "pvchart", "digits": 900, "cols": ["H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 3, "area": 900, "answer": 300}],
        [{"k": "pvchart", "digits": 1000, "cols": ["Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "1000"}, {"k": "numberline", "from": 1000, "to": 2000, "step": 100, "labels": "ends", "marks": [1000]}],
    ],
    "ido": [
        [{"k": "column", "op": "÷", "a": "4884", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": 4884, "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 4884, "answer": 1221}],
        [{"k": "column", "op": "÷", "a": "5291", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": "5,291", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 5291, "op": "show"}],
        [{"k": "column", "op": "÷", "a": "24642", "b": "6", "layout": "short"}, {"k": "pvchart", "digits": "24,642", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 6, "area": "24,642", "answer": 4107}],
    ],
    "wedo": [
        [{"k": "column", "op": "÷", "a": "9369", "b": "3", "layout": "short"}, {"k": "pvchart", "digits": "9,369", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 3, "area": 9369, "answer": 3123}],
        [{"k": "column", "op": "÷", "a": "262", "b": "3", "layout": "short"}, {"k": "pvchart", "digits": "262", "cols": ["H", "T", "O"]}, {"k": "base10", "a": 262, "op": "show"}],
        [{"k": "column", "op": "÷", "a": "8036", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": "8,036", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 8036, "answer": 2009}],
    ],
    "youdo": [
        [{"k": "column", "op": "÷", "a": "8564", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": "8,564", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 8564, "answer": 2141}],
        [{"k": "column", "op": "÷", "a": "7085", "b": "5", "layout": "short"}, {"k": "pvchart", "digits": "7,085", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 5, "area": 7085, "answer": 1417}],
        [{"k": "column", "op": "÷", "a": "637", "b": "5", "layout": "short"}, {"k": "pvchart", "digits": "637", "cols": ["H", "T", "O"]}, {"k": "base10", "a": 637, "op": "show"}],
        [{"k": "column", "op": "÷", "a": "70827", "b": "3", "layout": "short"}, {"k": "pvchart", "digits": "70,827", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 3, "area": "70,827", "answer": "23,609"}],
        [{"k": "column", "op": "÷", "a": "758", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": "758", "cols": ["H", "T", "O"]}, {"k": "equalgroups", "groups": 4, "each": 189, "total": 758, "remainder": 2}],
        [{"k": "column", "op": "÷", "a": "18451", "b": "8", "layout": "short"}, {"k": "pvchart", "digits": "18,451", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 10000, "to": 20000, "step": 1000, "labels": "ends", "marks": [18451]}],
        [{"k": "column", "op": "÷", "a": "1136", "b": "7", "layout": "short"}, {"k": "pvchart", "digits": "1,136", "cols": ["Th", "H", "T", "O"]}, {"k": "base10", "a": 1136, "op": "show"}],
        [{"k": "column", "op": "÷", "a": "263", "b": "3", "layout": "short"}, {"k": "pvchart", "digits": "263", "cols": ["H", "T", "O"]}, {"k": "base10", "a": 263, "op": "show"}],
    ],
    "exit": [
        [{"k": "column", "op": "÷", "a": "6252", "b": "4", "layout": "short"}, {"k": "pvchart", "digits": "6,252", "cols": ["Th", "H", "T", "O"]}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 4, "area": 6252, "answer": 1563}],
        [{"k": "column", "op": "÷", "a": "349", "b": "8", "layout": "short"}, {"k": "pvchart", "digits": "349", "cols": ["H", "T", "O"]}, {"k": "base10", "a": 349, "op": "show"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 72, "rows": 8}, {"k": "array", "rows": 9, "cols": 8}),
        ({"k": "pvchart", "digits": "4,562,318"}, {"k": "numberline", "from": 4000000, "to": 5000000, "step": 100000, "labels": "ends", "marks": [4500000, 4562318]}),
        ({"k": "pvchart", "digits": "45,210", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 18000, "to": 46000, "step": 1000, "labels": "ends", "marks": [18635, 19000, 45000, 45210]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "grid", "cols": 14, "rows": 9}),
    ],
    "prereq": [
        ({"k": "sharemat", "total": 42, "groups": 6, "mode": "share"}, {"k": "pvchart", "digits": "42", "cols": ["T", "O"]}),
        ({"k": "pvchart", "digits": 900, "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "900", "b": "3", "mode": "steps"}),
        ({"k": "base10", "a": 1000, "op": "show"}, {"k": "pvchart", "digits": 1000, "cols": ["Th", "H", "T", "O"]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "4,884", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "4884", "b": "4", "layout": "short"}),
        ({"k": "pvchart", "digits": "5,291", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "5291", "b": "4", "layout": "short"}),
        ({"k": "pvchart", "digits": "24,642", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "24642", "b": "6", "layout": "short"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "9,369", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "9369", "b": "3", "layout": "short"}),
        ({"k": "pvchart", "digits": "262", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "262", "b": "3", "layout": "short"}),
        ({"k": "pvchart", "digits": "8,036", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "8036", "b": "4", "layout": "short"}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "8,564", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "8564", "b": "4", "layout": "short"}),
        ({"k": "pvchart", "digits": "7,085", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "7085", "b": "5", "layout": "short"}),
        ({"k": "pvchart", "digits": "637", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "637", "b": "5", "layout": "short"}),
        ({"k": "pvchart", "digits": "70,827", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "70827", "b": "3", "layout": "short"}),
        ({"k": "pvchart", "digits": "758", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "758", "b": "4", "layout": "short"}),
        ({"k": "pvchart", "digits": "18,451", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "18451", "b": "8", "layout": "short"}),
        ({"k": "pvchart", "digits": "1,136", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "1136", "b": "7", "layout": "short"}),
        ({"k": "pvchart", "digits": "263", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "263", "b": "3", "layout": "short"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "6,252", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "÷", "a": "6252", "b": "4", "layout": "short"}),
        ({"k": "pvchart", "digits": "349", "cols": ["H", "T", "O"]}, {"k": "column", "op": "÷", "a": "349", "b": "8", "layout": "short"}),
    ],
})
