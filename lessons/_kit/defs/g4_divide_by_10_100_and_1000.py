"""G4 · Divide by 10, 100 and 1,000. Grade 4 lesson (W06, whole numbers, 4.NBT.A.1).
WRM Y5 Autumn Block 3 (Multiplication and division A) Step 9: whole numbers only, every answer a whole number (÷ is the
inverse of ×). The decimal version (WRM Y5 Summer, 5.NBT.A.2) is the Grade 5 lesson G5_Divide_by_10_100_and_1000.
Pictures are redrawn (defs/_yb21.py): a TTh to O place value chart with arrows that move every digit 1, 2 or 3 places
to the right; 0s that move past the ones are not needed. Never "take off a zero".
CCSS test formats: true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg, yes_no  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvd, digits, says, row, tf

C = ["TTh", "Th", "H", "T", "O"]
PV = lambda n: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": n}
PL = {10: 1, 100: 2, 1000: 3}


def chart(n, by, show=False, cols=None, cw=86, rh=62, fs=38):
    """n (a whole number string) on a place value chart, the row under it n ÷ by blank (dashed boxes) or filled, arrows right."""
    cols = cols or C
    top = digits(cols, n)
    v = int(n.replace(",", ""))
    assert v % by == 0, (n, by)
    ans = f"{v // by:,}"
    d = digits(cols, ans)
    bot = d if show else {k: None for k in d}
    lab = {10: "÷ 10", 100: "÷ 100", 1000: "÷ 1,000"}[by]
    return pvd(cols, [top, bot], shift=(PL[by], "right"), labels={1: lab}, cw=cw, rh=rh, fs=fs)


L = dict(
    id="G4_Divide_by_10_100_and_1000", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "convert"],
    grade="Grade 4",
    title="Divide by 10, 100 and 1,000",
    ican="I can divide by 10, 100 and 1,000: every digit moves 1, 2 or 3 places to the right.",
    ccss="4.NBT.A.1",
    wrm="WRM Year 5 · Autumn Block 3 · Step 9",
    student_intro="In this lesson we will divide by 10, 100 and 1,000. The digits move to the right. The number gets smaller.",
    warm4=[
        W(big("9 × 7 ="), "63", "9 × 7 = ___", "Multiply", "fluency", calc=True),
        W(f'Round 46 to the nearest 10.{fr(BOX)}', "50", "Round 46 to the nearest 10.", "Rounding", "earlier grade"),
        W(f'Circle the smaller number.{choices(["7,050", "7,005"])}', "7,005", "Circle the smaller number: 7,050 or 7,005", "Compare numbers", "last month"),
        W(f'Find the total.{vis(coins_svg([500, 500, 100, 100], grade="Grade 4"))}{fr("QR " + BOX)}', "QR 12",
          "Find the total: QR 5, QR 5, QR 1 and QR 1.", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{fr(f"60 ÷ 10 = {BOX}")}', a="6", slide="60 ÷ 10 = ___", calc=False),
        dict(q=f'Complete.{fr(f"1 hundred = {BOX} tens")}', a="10", slide="1 hundred = ___ tens"),
        dict(q=f'Write the value of the 5 in 2,050.{fr(BOX)}', a="50 (5 tens)", slide="Write the value of the 5 in 2,050."),
    ],
    intro=dict(
        vocab=[("divide by 10", "make a number 10 times smaller"), ("place value chart", "columns for TTh, Th, H, T, O"),
               ("placeholder", "a 0 that keeps an empty place: 405")],
        svg=chart("2,100", 100, show=True),
        rule="÷ 10: every digit moves 1 place to the right. ÷ 100: 2 places. ÷ 1,000: 3 places. A 0 that moves past the ones is not needed.",
        stem="When I divide by ___, the digits move ___ places to the right.",
    ),
    ido=[
        dict(prompt="Find 2,400 ÷ 100.", svg=chart("2,400", 100), work=fr(f'2,400 ÷ 100 = {BOX}'), a="24",
             notes="SAY: '÷ 100 is ÷ 10, then ÷ 10 again: 2 places to the right.' 2 thousands become 2 tens, 4 hundreds become 4 ones. 'The 0s were placeholders; they move past the ones and are not needed.' 24."),
        dict(prompt="Find 380 ÷ 10.", svg=chart("380", 10), work=fr(f'380 ÷ 10 = {BOX}'), a="38",
             notes="SAY: '÷ 10 makes it 10 times smaller. Every digit moves 1 place to the right.' 3 hundreds become 3 tens, 8 tens become 8 ones. 38."),
    ],
    wedo=[
        dict(prompt="Find 150 ÷ 10.", svg=chart("150", 10), work=fr(f'150 ÷ 10 = {BOX}'), a="15",
             notes="Partners: A moves the 1, B moves the 5. Both read: 'fifteen.'"),
        dict(prompt="Find 7,000 ÷ 100.", svg=chart("7,000", 100), work=fr(f'7,000 ÷ 100 = {BOX}'), a="70",
             notes="ASK: 'How many places for ÷ 100?' (2.) 7 thousands move to the tens. 'The ones are empty: write 0.' 70."),
        dict(prompt="Rashid says 5,000 ÷ 100 = 500. Is Rashid right?", svg=says("Rashid", "5,000 ÷ 100 = 500", w=300),
             work=choices(["Yes", "No"]) + fr(f'5,000 ÷ 100 = {BOX}'), a="No. Rashid moved the 5 only 1 place (that is ÷ 10). 5,000 ÷ 100 = 50",
             notes="ASK: 'How many places did the 5 move?' (1: thousands to hundreds.) SAY: '÷ 100 is 2 places.' The 5 moves to the tens: 50."),
        dict(prompt="Find the missing number.", work=fr(f'{BOX} ÷ 10 = 23'), a="230: 23 × 10 = 230",
             notes="ASK: 'Which number is 10 times greater than 23?' Use the inverse: × 10 moves the digits back left. 230."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 260 ÷ 10.", svg=chart("260", 10), work=fr(f'260 ÷ 10 = {BOX}'), a="26"),
        dict(stars=1, prompt="Complete.", work=fr(f'5,000 ÷ 10 = {BOX}') + fr(f'5,000 ÷ 100 = {BOX}') + fr(f'5,000 ÷ 1,000 = {BOX}'), a="500, 50 and 5", calc=False),
        dict(stars=1, prompt="Find 3,600 ÷ 100.", svg=chart("3,600", 100), work=fr(f'3,600 ÷ 100 = {BOX}'), a="36"),
        dict(stars=2, prompt="Complete.", work=fr(f'320 ÷ 10 = {BOX}') + fr(f'3,200 ÷ 100 = {BOX}') + fr(f'32,000 ÷ 1,000 = {BOX}'), a="32, 32 and 32", calc=False),
        dict(stars=2, prompt="True or false?", work=big("4,000 ÷ 100 = 400") + tf(), a="False: 4,000 ÷ 100 = 40 (2 places)"),
        dict(stars=2, prompt="Circle all that equal 60.", work=choices(["600 ÷ 10", "6,000 ÷ 100", "6,000 ÷ 10", "60,000 ÷ 1,000"]), a="600 ÷ 10, 6,000 ÷ 100 and 60,000 ÷ 1,000"),
        dict(stars=3, multistep=False, prompt="A bag of rice has a mass of 8,000 g. 1,000 g = 1 kg. What is its mass in kg?", work=fr(f'8,000 ÷ 1,000 = {BOX} kg'), a="8 kg"),
        dict(stars=3, multistep=False, prompt="A rope is 900 cm long. 100 cm = 1 m. How long is it in m?", work=fr(f'{BOX} m'), a="9 m (900 ÷ 100)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 4,700 ÷ 100.", svg=chart("4,700", 100), work=fr(f'4,700 ÷ 100 = {BOX}'), a="47"),
        dict(wide=True, prompt="Complete. Then explain why there is a 0 in the ones.", work=fr(f'4,500 ÷ 10 = {BOX}') + '<div class="wline"></div>',
             a="450: every digit moves 1 place right; the 0 in the tens moves to the ones and holds the empty place"),
    ],
)

L["guide_src"] = "WRM Y5 · Autumn · Block 3 · Step 9 · Divide by 10, 100 and 1,000"
L["guide"] = guide(
    one="Dividing by 10, 100 or 1,000 makes a number 10, 100 or 1,000 times smaller, so every digit moves 1, 2 or 3 places to the right: “When I divide by ___, the digits move ___ places to the right.”",
    dnm="the digits move. Never “take off a zero”: say “the digits move right”. A 0 that moves past the ones is not needed; a 0 that lands in the ones holds it: 4,500 ÷ 10 = 450.",
    model="A place value chart (TTh to O) with arrows from each digit 1, 2 or 3 places to the right; then measures (g to kg, cm to m).",
    avoid="Short or long division here: this is place value. Answers that are not whole numbers (decimals are Grade 5).",
    strands=["multiply", "rounding", "compare numbers", "money"],
    checks=["60 ÷ 10 = 6.", "1 hundred = 10 tens.", "The 5 in 2,050 is worth 50."],
    gate="if 1 hundred = 10 tens is not secure, ÷ 10 answers will be guesses. Run the instructional assistant pre-teach: exchange 1 hundred for 10 ten rods.",
    vocab=[("divide by 10", "make a number 10 times smaller"), ("place value chart", "TTh, Th, H, T, O"), ("placeholder", "a 0 in an empty place")],
    words=["“How many times smaller?”", "“÷ 10: 1 place. ÷ 100: 2 places. ÷ 1,000: 3 places.”", "“The digits move right.”",
           "“Empty ones? Write 0.”"],
    routine="Write the number on the chart, count the zeros in 10, 100 or 1,000, move every digit that many places right, fill an empty ones with 0, read it.",
    route=["2,400 ÷ 100 = 24: 2 places.", "380 ÷ 10 = 38: tens become ones."],
    ido_watch=["<b>Moves left:</b> “Divide makes it smaller: right.”", "<b>“Take off a zero”:</b> “Where did each digit move? Say it.”"],
    talk="Partner A says how many places, partner B moves the digits; both read the answer.",
    wedo_watch=["<b>Rashid's 500:</b> “÷ 100 is 2 places.”", "<b>7,000 ÷ 100 = 7:</b> “Count the jumps: 2 places, thousands to tens.”"],
    stuck="Use place value counters: slide each counter right, 1 column for each ÷ 10.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts (TTh to O) on the tables.",
    skip="Protect: ÷ 10 and ÷ 100 on the chart. Leave the ★★★ measure problems until 3 charts are correct.",
    exits=["4,700 ÷ 100 = 47. Shows: 2 places right.", "4,500 ÷ 10 = 450, explained. Shows: 1 place and a placeholder 0."],
    show="“Saad says 6,000 ÷ 100 = 600. Is Saad right?” (No: 60.)",
    stems="“When I divide by ___, the digits move ___ places to the right.” “___ ÷ ___ = ___.”",
    support="Place value counters (1 to 10,000), a place value chart, a meter stick and kg scales.")
L["warm_guide"] = warm_guide(["multiply", "rounding", "compare numbers", "money"],
                             "Read the boxes aloud. Have a multiplication chart, a place value chart and play notes (QR 1, QR 5).")
L["learn_guide"] = gd(intro="In this lesson we will divide by 10, 100 and 1,000.",
                      point="Each place is 10 times smaller than the place on its left, so ÷ 10 moves every digit 1 place right; ÷ 100 is ÷ 10 twice.",
                      ell="Pre-teach 3 words: divide by 10, place value chart, placeholder. Gesture: sweep a hand to the right for ÷.",
                      student="“When I divide by ___, the digits move ___ places to the right.” Rehearse: choral, partner, alone.",
                      tier2="Place value counters on a chart: slide each counter right one column for each ÷ 10.")

finish(L, {
    "prereq": [
        N("In this problem we divide 60 by 10.", "6 tens ÷ 10 = 6 ones: 6.", ["6 tens become 6 ones.", "Write 6."],
          "Frame: “60 divided by 10 is ___.”", "6 ten rods: 6 groups of 10.", "Writing 600. Response: “Divide makes it smaller.”", tools=[PV(60)]),
        N("In this problem we find how many tens make 1 hundred.", "1 hundred is 10 tens: 10 tens = 1 hundred.",
          ["Show 1 hundred flat.", "Line up 10 ten rods on it.", "Write 10."], "Chorus: “10 tens make 1 hundred.”",
          "A hundred flat and 10 ten rods.", "Writing 100. Response: “Count the rods.”",
          stuck="Gate: if this is not secure, run the instructional assistant pre-teach.", tools=[PV(100)]),
        N("In this problem we find the value of the 5 in 2,050.", "The 5 is in the tens place: 5 tens, 50.",
          ["Point to each place: Th, H, T, O.", "The 5 is in the tens.", "Write 50."], "Frame: “The 5 is worth ___.”",
          "Put 2,050 on a chart.", "Writing 5 or 500. Response: “Which column is the 5 in?”", tools=[PV(2050)]),
    ],
    "ido": [
        N("In this problem we find 2,400 ÷ 100.", "÷ 100 is ÷ 10 twice: every digit moves 2 places right. 24.",
          ["Write 2,400 on the chart.", "÷ 100: move each digit 2 places right.", "Read 24."],
          "Gesture: two sweeps right. Frame: “The digits move ___ places.”", "Slide counters 2 columns right.",
          "Writing 240 (1 place). Response: “Count the zeros in 100: 2 places.”", tools=[PV(2400), PV(24)],
          say="“÷ 100: 2 places to the right.”", student="“2,400 ÷ 100 = 24.”"),
        N("In this problem we find 380 ÷ 10.", "÷ 10 makes it 10 times smaller: 3 hundreds become 3 tens, 8 tens become 8 ones.",
          ["Write 380 on the chart.", "Move each digit 1 place right.", "Read 38."], "Frame: “The 8 tens become 8 ___.”",
          "Exchange 1 ten for 10 ones with counters.", "Writing 3,800. Response: “Divide: bigger or smaller?”", tools=[PV(380), PV(38)],
          student="“380 ÷ 10 = 38.”"),
    ],
    "wedo": [
        N("In this problem we find 150 ÷ 10.", "1 place right: 15.", ["Move each digit 1 place right.", "Read 15."],
          "Partners read: “fifteen.”", "Counters on a chart.", "Writing 1,500. Response: “÷ 10 is 1 place to the right.”", tools=[PV(150), PV(15)]),
        N("In this problem we find 7,000 ÷ 100.", "2 places right: thousands to tens. A 0 fills the ones: 70.",
          ["÷ 100: 2 places.", "Thousands, hundreds, tens.", "Write 0 in the ones.", "70."], "Frame: “The 7 moves to the ___.”",
          "Count the 2 jumps on the chart with a finger.", "Writing 7 or 700. Response: “Count the jumps: 1, 2.”", tools=[PV(7000), PV(70)]),
        N("In this problem we check Rashid: 5,000 ÷ 100 = 500.", "500 is 1 place: that is ÷ 10. ÷ 100 is 2 places: 50.",
          ["Where is the 5 in 500? Hundreds: 1 place.", "÷ 100 needs 2 places.", "50.", "Circle No."], "Frame: “Rashid is not right because ___.”",
          "Put 5,000 on the chart and move it twice.", "Agreeing with Rashid. Response: “How many places for ÷ 100?”", tools=[PV(5000), PV(50)]),
        N("In this problem we find the missing number: ? ÷ 10 = 23.", "Use the inverse: × 10 moves the digits back left: 230.",
          ["Start with 23.", "× 10: 1 place left.", "230."], "Frame: “___ ÷ 10 = 23.”", "Put 23 on the chart; move left.",
          "Writing 2 or 3. Response: “Which number is 10 times greater than 23?”", tools=[PV(23), PV(230)]),
    ],
    "youdo": [
        N("In this problem we find 260 ÷ 10.", "1 place right: 26.", ["Move each digit 1 place right.", "Read 26."], "Frame: “260 ÷ 10 = ___.”",
          "Counters on a chart.", "Writing 2,600. Response: “Divide makes it smaller.”", tell="“Follow the arrows.”", tools=[PV(260)]),
        N("In this problem we divide 5,000 by 10, 100 and 1,000.", "1, 2, then 3 places right: 500, 50, 5.",
          ["÷ 10: 500.", "÷ 100: 50.", "÷ 1,000: 5."], "Frame: “5,000 ÷ ___ = ___.”", "Chart for each.",
          "Writing 5 for ÷ 100. Response: “Count the zeros: 2 places.”", tell="“Count the zeros in 10, 100, 1,000.”", tools=[PV(5000)]),
        N("In this problem we find 3,600 ÷ 100.", "2 places right: 3 thousands to tens, 6 hundreds to ones: 36.",
          ["Move each digit 2 places right.", "Read 36."], "Frame: “The 6 moves to the ___.”", "Counters.",
          "Writing 360 (1 place). Response: “÷ 100: 2 places.”", tell="“2 places for ÷ 100.”", tools=[PV(3600)]),
        N("In this problem we divide 320, 3,200 and 32,000.", "320 ÷ 10 = 32; 3,200 ÷ 100 = 32; 32,000 ÷ 1,000 = 32.",
          ["320 ÷ 10: 1 place: 32.", "3,200 ÷ 100: 2 places: 32.", "32,000 ÷ 1,000: 3 places: 32."], "Frame: “___ ÷ ___ = ___.”", "Chart for each.",
          "Writing 320 for 3,200 ÷ 100. Response: “Count the places again.”", tell="“Look at each divisor.”", tools=[PV(3200), PV(32000)]),
        N("In this problem we decide true or false: 4,000 ÷ 100 = 400.", "400 is only 1 place. ÷ 100 is 2 places: 40. False.",
          ["Move the 4 two places right.", "40.", "Circle False."], "Frame: “It is false because ___.”", "Chart.",
          "Circling True. Response: “How many places did the 4 move?”", tell="“Work it out first.”", tools=[PV(4000)]),
        N("In this problem we circle all that equal 60.", "600 ÷ 10, 6,000 ÷ 100 and 60,000 ÷ 1,000 all give 60. 6,000 ÷ 10 = 600.",
          ["600 ÷ 10 = 60: yes.", "6,000 ÷ 100 = 60: yes.", "6,000 ÷ 10 = 600: no.", "60,000 ÷ 1,000 = 60: yes."], "Frame: “___ equals 60.”",
          "Work each on the chart.", "Circling 6,000 ÷ 10. Response: “Count the places: 1.”", tell="“More than one is right.”",
          tools=[PV(600), PV(6000)], reveals="Flexible use of ÷ 10, 100, 1,000."),
        N("In this problem we change 8,000 g to kg.", "1,000 g = 1 kg, so ÷ 1,000: 8 kg.",
          ["1,000 g = 1 kg.", "8,000 ÷ 1,000.", "8 kg."], "Teach “1 kg = 1,000 g” with a 1 kg bag.", "Count on the chart: 3 jumps.",
          "Writing 80 kg. Response: “Is a bag of rice 80 kg?”", tell="“g to kg: ÷ 1,000.”",
          tools=[{"k": "convert", "pair": "kg-g", "rows": [1, 8]}, PV(8000)], reveals="Uses ÷ 1,000 to convert."),
        N("In this problem we change 900 cm to m.", "100 cm = 1 m, so ÷ 100: 9 m.",
          ["100 cm = 1 m.", "900 ÷ 100.", "9 m."], "Teach “1 m = 100 cm” with a meter stick.", "Lay 9 meter sticks end to end.",
          "Writing 90 m. Response: “Is a rope 90 m long?”", tell="“cm to m: ÷ 100.”",
          tools=[{"k": "convert", "pair": "m-cm", "rows": [1, 9]}, PV(900)], reveals="Uses ÷ 100 to convert."),
    ],
    "exit": [
        N("In this problem we find 4,700 ÷ 100.", "2 places right: 47.", ["Move each digit 2 places right.", "47."],
          "Read the prompt aloud once.", "Chart allowed. No other help: this is the check.", "Writing 470 or 407. Note who moves 1 place.",
          tools=[PV(4700)], reveals="÷ 100 with whole numbers."),
        N("In this problem we find 4,500 ÷ 10 and explain.", "1 place right: 4 thousands to hundreds, 5 hundreds to tens, the 0 ten to the ones: 450.",
          ["Move each digit 1 place right.", "The 0 now holds the ones.", "Write the reason."], "Frame: “There is a 0 in the ones because ___.”",
          "Accept the frame and one short reason.", "Writing 45 or 4,050. Note it: reteach counting places.", tools=[PV(4500)],
          reveals="Explains placeholders."),
    ],
})


# ---- 26 Nov additions (qw7): visual / concrete support card on every problem, warm-up guides, tools pre-loaded
def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = dict(getattr(p.get("guide"), "kw", {}) or {})
            assert kw, (sec, p.get("prompt"))
            kw["support"] = s
            p["guide"] = gd(**kw)


def _dv(n, by, word):
    """support card for n ÷ by on the chart: slide every counter right, 1 column for each ÷ 10."""
    v = int(n.replace(",", "")); a = f"{v // by:,}"; k = PL[by]
    return _sup([f"Put {n} on a place value chart with place value counters.", f"÷ {by:,}: slide every counter {k} column{'s' if k > 1 else ''} to the right.", f"Read the new number: {a}."],
                [f"Draw the chart. Write {n} in the top row.", f"Draw an arrow from each digit {k} place{'s' if k > 1 else ''} right.", f"Write {a} in the bottom row."],
                word, [PV(n.replace(",", "")), PV(a.replace(",", ""))])


_add_support(L, {
    "prereq": [
        _sup(["Make 60 with 6 ten rods.", "Each ten rod is 10 ones. 60 ÷ 10: how many groups of 10? 6."], ["Draw 6 tens. Ring each ten: 6 groups."],
             "“60 is 6 tens. 6 groups of 10.”", [PV(60), {"k": "bundles", "tens": 6, "ones": 0}]),
        _sup(["Lay 10 ten rods on a hundred flat.", "They cover it exactly."], ["Draw a hundred square. Split it into 10 columns of 10."],
             "“10 tens make 1 hundred.”", [PV(100), {"k": "bundles", "tens": 10, "ones": 0}]),
        _sup(["Put 2,050 on a chart with counters: 2 thousands, 0 hundreds, 5 tens, 0 ones.", "The 5 counters are in the tens: 5 tens."], ["Draw the chart Th H T O. Write 2, 0, 5, 0. Shade the tens."],
             "“The 5 is in the tens place, so it is worth 50.”", [PV(2050)]),
    ],
    "ido": [
        _dv("2,400", 100, "“÷ 100 is ÷ 10 two times: 2 places right.”"),
        _dv("380", 10, "“÷ 10: each digit is worth 10 times less, 1 place right.”"),
    ],
    "wedo": [
        _dv("150", 10, "“1 place right: 1 hundred becomes 1 ten, 5 tens become 5 ones.”"),
        _dv("7,000", 100, "“2 places right: the 7 lands in the tens. The empty ones get a 0.”"),
        _dv("5,000", 100, "“÷ 100 is 2 places. Rashid moved only 1 place: that is ÷ 10.”"),
        _sup(["Put 23 on the chart with counters.", "× 10 undoes ÷ 10: slide every counter 1 column left: 230.", "Check: slide 230 right 1 column: 23."],
             ["Chart: 23 in the bottom row, arrows 1 place left.", "Write 230 in the top row."], "“÷ 10 and × 10 undo each other.”", [PV(23), PV(230)]),
    ],
    "youdo": [
        _dv("260", 10, "“1 place right for ÷ 10.”"),
        _sup(["Put 5,000 on the chart.", "Slide 1 column right: 500. 2 columns: 50. 3 columns: 5."], ["One chart, three rows: 500, 50, 5.", "1, 2, 3 arrows."],
             "“Count the zeros in 10, 100, 1,000: that many places.”", [PV(5000), PV(500), PV(50)]),
        _dv("3,600", 100, "“2 places right for ÷ 100.”"),
        _sup(["Put 320 on the chart: slide 1 column right: 32.", "Put 3,200: slide 2 columns: 32. Put 32,000: slide 3 columns: 32."], ["Three charts, each ending in 32.", "The bigger the number, the more places it moves."],
             "“Different numbers, different divisors: all make 32.”", [PV(320), PV(3200), PV(32000)]),
        _dv("4,000", 100, "“÷ 100 is 2 places: 40, not 400.”"),
        _sup(["Put each number on the chart and slide its counters.", "600 ÷ 10: 60. 6,000 ÷ 100: 60. 6,000 ÷ 10: 600. 60,000 ÷ 1,000: 60."],
             ["Write each answer under its card.", "Circle the cards that say 60."], "“Check every card. More than one can be right.”", [PV(600), PV(6000), PV(60000)]),
        _sup(["Hold a 1 kg bag: it is 1,000 g.", "8,000 g is 8 bags of 1,000 g: 8 kg.", "On the chart, slide 8,000 three columns right: 8."], ["Bar: 8,000 g in groups of 1,000 g: 8 groups."],
             "“1,000 g = 1 kg. Divide by 1,000.”", [{"k": "convert", "pair": "kg-g", "rows": [1, 8]}, {"k": "barmodel", "mode": "group", "total": 8000, "each": 1000, "groups": "?", "unit": "g", "answer": 8}]),
        _sup(["Lay meter sticks along 900 cm of string: 9 sticks.", "On the chart, slide 900 two columns right: 9."], ["Bar: 900 cm in groups of 100 cm: 9 groups."],
             "“100 cm = 1 m. Divide by 100.”", [{"k": "convert", "pair": "m-cm", "rows": [1, 9]}, {"k": "barmodel", "mode": "group", "total": 900, "each": 100, "groups": "?", "unit": "cm", "answer": 9}]),
    ],
    "exit": [
        _dv("4,700", 100, "“2 places right: 47.”"),
        _dv("4,500", 10, "“1 place right. The 0 lands in the ones and holds the place: 450.”"),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 × 7.", steps=["Find 10 × 7 = 70.", "Take away 1 group of 7.", "70 − 7 = 63."],
       point="9 × 7 is 9 groups of 7: 10 groups of 7 is 70, so 9 groups is 7 less, 63.", ell="Frame: “9 groups of 7 is 63.”",
       tier2="Multiplication chart: column 7, down to row 9.", watch="Writing 56 or 72. Response: “9 groups of 7.”",
       tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}],
       support=_sup(["Make 9 rows of 7 counters.", "Count 5 rows: 35. Add 4 rows: 28. 63."], ["Draw a 9 by 7 array. Split after 5 rows: 35 + 28."],
                    "“9 sevens: 5 sevens and 4 sevens.”", [{"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we round 46 to the nearest 10.", steps=["The tens before and after: 40 and 50.", "46 is past the middle, 45.", "Write 50."],
       point="46 is between 40 and 50 and closer to 50, so it rounds to 50.", ell="Frame: “46 is closer to 50.”",
       tier2="Count the steps on the number line: 6 back to 40, 4 on to 50.", watch="Writing 40. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [46]}],
       support=_sup(["Make 46 with 4 tens and 6 ones.", "How many more to make 50? 4. How many back to 40? 6."], ["Number line 40 to 50. Mark 46 and the middle, 45."],
                    "“Closer to 50, so 46 rounds to 50.”", [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}])),
    gd(intro="In this box we find the smaller number: 7,050 or 7,005.", steps=["Thousands: both 7.", "Hundreds: both 0.", "Tens: 5 and 0. 0 is smaller.", "Circle 7,005."],
       point="Compare from the greatest place. The first place that is different is the tens: 0 tens is less than 5 tens.", ell="Frame: “7,005 is less than 7,050.”",
       tier2="Write both numbers in a place value chart, one under the other.", watch="Circling 7,050 (looks at the 5 at the end). Response: “Compare the tens first.”",
       tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7050"}, {"k": "compare", "a": "7,050", "b": "7,005"}],
       support=_sup(["Build both numbers with counters on two charts.", "Compare column by column from the left: the tens differ."], ["Number line 7,000 to 7,060. Mark 7,005 and 7,050."],
                    "“5 tens is more than 5 ones.”", [{"k": "numberline", "from": 7000, "to": 7060, "step": 5, "labels": [7000, 7005, 7050, 7060], "marks": [7005, 7050]}])),
    gd(intro="In this box we find the total of QR 5, QR 5, QR 1 and QR 1.", steps=["Add the QR 5 notes: 10.", "Add the QR 1 notes: 2.", "QR 10 + QR 2 = QR 12."],
       point="Count the biggest notes first, then count on: 5, 10, 11, 12.", ell="Frame: “The total is QR 12.”",
       tier2="Use play notes and count on.", watch="Writing QR 4 (counting the notes). Response: “Count the value on each note.”",
       tools=[{"k": "coins", "bills": [5, 5, 1, 1], "total": False}],
       support=_sup(["Put 2 play QR 5 notes and 2 QR 1 notes on the table.", "Count on: 5, 10, 11, 12."], ["Number line 0 to 12: jumps of 5, 5, 1, 1."],
                    "“Count the value, not the number of notes.”", [{"k": "coins", "bills": [5, 5, 1, 1]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 11, "+1"], [11, 12, "+1"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [46]}, {"k": "pvchart", "digits": "46"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7050"}, {"k": "arrowcards", "n": 7050, "split": True}, {"k": "numberline", "from": 7000, "to": 7060, "step": 5, "labels": [7000, 7005, 7050, 7060], "marks": [7005, 7050]}],
        [{"k": "coins", "bills": [5, 5, 1, 1], "total": False}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 5, 1, 1], "answer": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 11, "+1"], [11, 12, "+1"]]}],
    ],
    "prereq": [
        [{"k": "pvslide", "n": 60, "op": "÷", "by": 10}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 60}, {"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [60]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 100}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [100]}, {"k": "arrowcards", "n": 100, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 2050}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2050]}, {"k": "arrowcards", "n": 2050, "split": True}],
    ],
    "ido": [
        [{"k": "pvslide", "n": 2400, "op": "÷", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 2400}, {"k": "numberline", "from": 2000, "to": 3000, "step": 100, "labels": "ends", "marks": [2400]}],
        [{"k": "pvslide", "n": 380, "op": "÷", "by": 10}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 380}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [380]}],
    ],
    "wedo": [
        [{"k": "pvslide", "n": 150, "op": "÷", "by": 10}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 150}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": "ends", "marks": [150]}],
        [{"k": "pvslide", "n": 7000, "op": "÷", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 7000}, {"k": "numberline", "from": 7000, "to": 8000, "step": 100, "labels": "ends", "marks": [7000]}],
        [{"k": "pvslide", "n": 5000, "op": "÷", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5000}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5000]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 23}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "marks": [23]}, {"k": "arrowcards", "n": 23, "split": True}],
    ],
    "youdo": [
        [{"k": "pvslide", "n": 260, "op": "÷", "by": 10}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 260}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": "ends", "marks": [260]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5000}, {"k": "numberline", "from": 5000, "to": 6000, "step": 100, "labels": "ends", "marks": [5000]}, {"k": "arrowcards", "n": 5000, "split": True}],
        [{"k": "pvslide", "n": 3600, "op": "÷", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 3600}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3600]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 3200}, {"k": "numberline", "from": 3000, "to": 4000, "step": 100, "labels": "ends", "marks": [3200]}, {"k": "arrowcards", "n": 3200, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4000}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4000]}, {"k": "arrowcards", "n": 4000, "split": True}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 600}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [600]}, {"k": "arrowcards", "n": 600, "split": True}],
        [{"k": "convert", "pair": "kg-g", "rows": [1, 8]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 8000}, {"k": "numberline", "from": 8000, "to": 9000, "step": 100, "labels": "ends", "marks": [8000]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1, 9]}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 900}, {"k": "numberline", "from": 900, "to": 1000, "step": 10, "labels": "ends", "marks": [900]}],
    ],
    "exit": [
        [{"k": "pvslide", "n": 4700, "op": "÷", "by": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4700}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4700]}],
        [{"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 4500}, {"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": "ends", "marks": [4500]}, {"k": "arrowcards", "n": 4500, "split": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45, 46]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7050"}, {"k": "numberline", "from": 7000, "to": 7060, "step": 5, "labels": [7000, 7005, 7050, 7060], "marks": [7005, 7050]}),
        ({"k": "coins", "bills": [5, 5, 1, 1]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 11, "+1"], [11, 12, "+1"]]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 60}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 10, "each": "?", "answer": 6}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 100}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 100}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 2050}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 2050}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "2400"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "2400"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "380"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "380"}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "150"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "150"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "7000"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "7000"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "5000"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "5000"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 23}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 23}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "260"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "260"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5000}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 5000}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "3600"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "3600"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 320}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 320}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4000"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4000"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 600}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 6000}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 8000}, {"k": "barmodel", "mode": "group", "total": 8000, "each": 1000, "groups": "?", "unit": "g", "answer": 8}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": 900}, {"k": "barmodel", "mode": "group", "total": 900, "each": 100, "groups": "?", "unit": "cm", "answer": 9}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4700"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4700"}),
        ({"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4500"}, {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": "4500"}),
    ],
})
# ---- end best tools ----
