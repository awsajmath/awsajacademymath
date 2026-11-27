"""G4 · Multiply by 10, 100 and 1,000. Grade 4 lesson (W05, whole numbers, 4.NBT.A.1).
WRM Y5 Autumn Block 3 (Multiplication and division A) Step 8: whole numbers only. The decimal version (WRM Y5 Summer,
5.NBT.A.2) is the Grade 5 lesson G5_Multiply_by_10_100_and_1000. Pictures are redrawn (defs/_yb21.py): a TTh to O
place value chart with arrows that move every digit 1, 2 or 3 places to the left, and 0s that hold the empty places.
The digits move. Never "add a zero".
CCSS test formats: true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg, yes_no  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvd, digits, says, row, tf

C = ["TTh", "Th", "H", "T", "O"]
PV = lambda n: {"k": "pvchart", "cols": ["TTh", "Th", "H", "T", "O"], "digits": n}
PL = {10: 1, 100: 2, 1000: 3}


def chart(n, by, show=False, cols=None, cw=86, rh=62, fs=38):
    """n (a whole number string) on a place value chart, the row under it n × by blank (dashed boxes) or filled, arrows left."""
    cols = cols or C
    top = digits(cols, n)
    ans = f"{int(n.replace(',', '')) * by:,}"
    d = digits(cols, ans)
    bot = d if show else {k: None for k in d}
    lab = {10: "× 10", 100: "× 100", 1000: "× 1,000"}[by]
    return pvd(cols, [top, bot], shift=(PL[by], "left"), labels={1: lab}, cw=cw, rh=rh, fs=fs)


L = dict(
    id="G4_Multiply_by_10_100_and_1000", warm_h=30, check_h=48,
    tools=["pvchart", "numberline", "convert"],
    grade="Grade 4",
    title="Multiply by 10, 100 and 1,000",
    ican="I can multiply by 10, 100 and 1,000: every digit moves 1, 2 or 3 places to the left.",
    ccss="4.NBT.A.1",
    wrm="WRM Year 5 · Autumn Block 3 · Step 8",
    student_intro="In this lesson we will multiply by 10, 100 and 1,000. The digits move to the left. A 0 holds each empty place.",
    warm4=[
        W(big("8 × 6 ="), "48", "8 × 6 = ___", "Multiply", "fluency", calc=True),
        W(f'Circle the greater number.{choices(["4,056", "4,506"])}', "4,506", "Circle the greater number: 4,056 or 4,506", "Compare numbers", "last week"),
        W(f'Round 4,562 to the nearest 1,000.{fr(BOX)}', "5,000", "Round 4,562 to the nearest 1,000.", "Rounding", "last month"),
        W(f'Find the total.{vis(coins_svg([1000, 500, 100, 100], grade="Grade 4"))}{fr("QR " + BOX)}', "QR 17",
          "Find the total: QR 10, QR 5, QR 1 and QR 1.", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{fr(f"6 × 10 = {BOX}")}', a="60", slide="6 × 10 = ___", calc=False),
        dict(q=f'Complete.{fr(f"1 ten = {BOX} ones")}', a="10", slide="1 ten = ___ ones"),
        dict(q=f'Write the value of the 4 in 3,470.{fr(BOX)}', a="400 (4 hundreds)", slide="Write the value of the 4 in 3,470."),
    ],
    intro=dict(
        vocab=[("multiply by 10", "make a number 10 times greater"), ("place value chart", "columns for TTh, Th, H, T, O"),
               ("placeholder", "a 0 that keeps an empty place: 300")],
        svg=chart("37", 10, show=True),
        rule="× 10: every digit moves 1 place to the left. × 100: 2 places. × 1,000: 3 places. Write 0 in each empty place.",
        stem="When I multiply by ___, the digits move ___ places to the left.",
    ),
    ido=[
        dict(prompt="Find 34 × 100.", svg=chart("34", 100), work=fr(f'34 × 100 = {BOX}'), a="3,400",
             notes="SAY: '× 100 is × 10, then × 10 again: 2 places to the left.' Move the 3 tens to the thousands, the 4 ones to the hundreds. 'The tens and ones are empty: write 0 in each.' 3,400."),
        dict(prompt="Find 37 × 10.", svg=chart("37", 10), work=fr(f'37 × 10 = {BOX}'), a="370",
             notes="SAY: '× 10 makes it 10 times greater. Every digit moves 1 place to the left.' 3 tens become 3 hundreds. 7 ones become 7 tens. 'The ones are empty: write 0.' 370."),
        dict(prompt="Find 415 × 10.", svg=chart("415", 10), work=fr(f'415 × 10 = {BOX}'), a="4,150",
             notes="SAY: '× 10: 1 place to the left.' 4 hundreds become 4 thousands, 1 ten becomes 1 hundred, 5 ones become 5 tens. 4,150."),
    ],
    wedo=[
        dict(prompt="Find 145 × 10.", svg=chart("145", 10), work=fr(f'145 × 10 = {BOX}'), a="1,450",
             notes="Partners: A moves the 1 and the 4, B moves the 5. Both write 0 in the ones and read: 'one thousand, four hundred fifty.'"),
        dict(prompt="Find 6 × 1,000.", svg=chart("6", 1000), work=fr(f'6 × 1,000 = {BOX}'), a="6,000",
             notes="ASK: 'How many places for × 1,000?' (3.) 6 ones move to the thousands. 'Hundreds, tens and ones are empty: write 0s.' 6,000."),
        dict(prompt="Tiny says 38 × 1,000 = 3,800. Is Tiny right?", svg=says("Tiny", "38 × 1,000 = 3,800", w=320),
             work=choices(["Yes", "No"]) + fr(f'38 × 1,000 = {BOX}'), a="No. Tiny moved the digits only 2 places (that is × 100). 38 × 1,000 = 38,000",
             notes="ASK: 'How many places did the 8 move?' (2: ones to hundreds.) SAY: '× 1,000 is 3 places.' 3 tens to ten thousands, 8 ones to thousands: 38,000."),
        dict(prompt="Find the missing number.", work=fr(f'26 × {BOX} = 2,600'), a="100: the digits moved 2 places",
             notes="ASK: 'Where is the 2 now?' (Thousands: it was in the tens.) '2 places to the left: × 100.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 25 × 10.", svg=chart("25", 10), work=fr(f'25 × 10 = {BOX}'), a="250"),
        dict(stars=1, prompt="Complete.", work=fr(f'7 × 10 = {BOX}') + fr(f'7 × 100 = {BOX}') + fr(f'7 × 1,000 = {BOX}'), a="70, 700 and 7,000", calc=False),
        dict(stars=1, prompt="Find 62 × 100.", svg=chart("62", 100), work=fr(f'62 × 100 = {BOX}'), a="6,200"),
        dict(stars=2, prompt="Complete.", work=fr(f'47 × 10 = {BOX}') + fr(f'47 × 100 = {BOX}') + fr(f'47 × 1,000 = {BOX}'), a="470, 4,700 and 47,000", calc=False),
        dict(stars=2, prompt="True or false?", work=big("58 × 100 = 5,800") + tf(), a="True: every digit moves 2 places to the left"),
        dict(stars=2, prompt="Circle all that equal 6,500.", work=choices(["65 × 100", "650 × 10", "65 × 10", "65 × 1,000"]), a="65 × 100 and 650 × 10"),
        dict(stars=3, multistep=False, prompt="1 m = 100 cm. A rope is 13 m long. How long is it in cm?", work=fr(f'13 × 100 = {BOX} cm'), a="1,300 cm"),
        dict(stars=3, multistep=False, prompt="A small plant is 15 cm tall. A tree is 100 times as tall as the plant. How tall is the tree?", work=fr(f'{BOX} cm'), a="1,500 cm (15 × 100)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 45 × 100.", svg=chart("45", 100), work=fr(f'45 × 100 = {BOX}'), a="4,500"),
        dict(wide=True, prompt="Complete. Then explain how the digit moves.", work=fr(f'8 × 1,000 = {BOX}') + '<div class="wline"></div>',
             a="8,000: the 8 moves 3 places left, from the ones to the thousands; 0s fill the hundreds, tens and ones"),
    ],
)

L["guide_src"] = "WRM Y5 · Autumn · Block 3 · Step 8 · Multiply by 10, 100 and 1,000"
L["guide"] = guide(
    one="Multiplying by 10, 100 or 1,000 makes a number 10, 100 or 1,000 times greater, so every digit moves 1, 2 or 3 places to the left and 0s hold the empty places: “When I multiply by ___, the digits move ___ places to the left.”",
    dnm="the digits move. Never “add a zero”: say “the digits move left and a 0 holds the empty place”. Placeholder 0s fill the empty places up to the ones.",
    model="A place value chart (TTh to O) with arrows from each digit 1, 2 or 3 places to the left; then numbers alone.",
    avoid="Dividing by 10, 100 and 1,000 (next lesson). Decimals (Grade 5).",
    strands=["multiply", "compare numbers", "rounding", "money"],
    checks=["6 × 10 = 60.", "1 ten = 10 ones.", "The 4 in 3,470 is worth 400."],
    gate="if 10 ones = 1 ten is not secure, × 10 will not make sense. Run the TA pre-teach: exchange 10 one counters for 1 ten.",
    vocab=[("multiply by 10", "make a number 10 times greater"), ("place value chart", "TTh, Th, H, T, O"), ("placeholder", "a 0 in an empty place")],
    words=["“How many times greater?”", "“× 10: 1 place. × 100: 2 places. × 1,000: 3 places.”", "“The digits move left.”",
           "“Empty place? Write 0.”"],
    routine="Write the number on the chart, count the zeros in 10, 100 or 1,000, move every digit that many places left, fill empty places with 0, read it.",
    route=["34 × 100 = 3,400: 2 places, two placeholder 0s.", "37 × 10 = 370: ones become tens."],
    ido_watch=["<b>“Add a zero”:</b> “What happened to each digit? Say where it moved.”", "<b>Moves right:</b> “× makes it greater: left.”"],
    talk="Partner A says how many places, partner B moves the digits; both read the answer.",
    wedo_watch=["<b>Tiny's 3,800:</b> “× 1,000 is 3 places. Count the jumps.”", "<b>6 × 1,000 = 600:</b> count the places: ones to thousands."],
    stuck="Use place value counters: slide each counter left, 1 column for each × 10.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts (TTh to O) on the tables.",
    skip="Protect: × 10 and × 100 on the chart. Leave the ★★★ measure problems until 3 charts are correct.",
    exits=["45 × 100 = 4,500. Shows: 2 places left with placeholder 0s.", "8 × 1,000 = 8,000, explained. Shows: 3 places and placeholder 0s."],
    show="“Sam says 25 × 100 = 2,050. Is Sam right?” (No: 2,500.)",
    stems="“When I multiply by ___, the digits move ___ places to the left.” “___ × ___ = ___.”",
    support="Place value counters (1 to 10,000), a place value chart, a meter stick (1 m = 100 cm).")
L["warm_guide"] = warm_guide(["multiply", "compare numbers", "rounding", "money"],
                             "Read the boxes aloud. Have a multiplication chart, a place value chart and play notes (QR 1, QR 5, QR 10).")
L["learn_guide"] = gd(intro="In this lesson we will multiply by 10, 100 and 1,000.",
                      point="Each place is 10 times the place on its right, so × 10 moves every digit 1 place left; × 100 is × 10 twice.",
                      ell="Pre-teach 3 words: multiply by 10, place value chart, placeholder. Gesture: sweep a hand to the left for ×.",
                      student="“When I multiply by ___, the digits move ___ places to the left.” Rehearse: choral, partner, alone.",
                      tier2="Place value counters on a chart: slide each counter left one column for each × 10.")

finish(L, {
    "prereq": [
        N("In this problem we multiply 6 by 10.", "6 ones × 10 = 6 tens: 60.", ["6 ones become 6 tens.", "Write 0 in the ones.", "60."],
          "Frame: “6 times 10 is ___.”", "6 ten rods.", "Writing 16. Response: “6 groups of 10.”", tools=[PV(60)]),
        N("In this problem we find how many ones make 1 ten.", "1 ten is 10 ones: 10 ones = 1 ten.",
          ["Show 1 ten rod.", "Line up 10 one cubes next to it.", "Count: 10."], "Chorus: “10 ones make 1 ten.”", "A ten rod and 10 cubes.",
          "Writing 1. Response: “Count the cubes.”", stuck="Gate: if this is not secure, run the TA pre-teach.", tools=[PV(10)]),
        N("In this problem we find the value of the 4 in 3,470.", "The 4 is in the hundreds place: 4 hundreds, 400.",
          ["Point to each place: Th, H, T, O.", "The 4 is in the hundreds.", "Write 400."], "Frame: “The 4 is worth ___.”",
          "Put 3,470 on a chart.", "Writing 4 or 40. Response: “Which column is it in?”", tools=[PV(3470)]),
    ],
    "ido": [
        N("In this problem we find 34 × 100.", "× 100 is × 10 twice: every digit moves 2 places left. The tens and ones are empty, so we write 0s.",
          ["Write 34 on the chart.", "× 100: move each digit 2 places left.", "Write 0 in the tens and ones.", "Read 3,400."],
          "Gesture: two sweeps left. Frame: “The digits move ___ places.”", "Slide counters 2 columns left.",
          "Writing 340 (1 place). Response: “Count the zeros in 100: 2 places.”", tools=[PV(34), PV(3400)],
          say="“× 100: 2 places to the left.”", student="“34 × 100 = 3,400.”"),
        N("In this problem we find 37 × 10.", "× 10 makes it 10 times greater: 3 tens become 3 hundreds, 7 ones become 7 tens. A 0 holds the ones.",
          ["Write 37 on the chart.", "Move each digit 1 place left.", "Write 0 in the ones.", "Read 370."], "Frame: “The 7 ones become 7 ___.”",
          "Exchange 10 ones for 1 ten with counters.", "Writing 37 or 307. Response: “Where did the 3 move? Where did the 7 move?”",
          tools=[PV(37), PV(370)], student="“37 × 10 = 370.”"),
        N("In this problem we find 415 × 10.", "1 place left: 4 hundreds to thousands, 1 ten to hundreds, 5 ones to tens: 4,150.",
          ["Write 415 on the chart.", "Move every digit 1 place left.", "Write 0 in the ones.", "Read 4,150."], "Frame: “When I multiply by 10, the digits move ___ place.”",
          "Slide counters 1 column.", "Writing 41,500 (2 places). Response: “10 has 1 zero: 1 place.”", tools=[PV(415), PV(4150)]),
    ],
    "wedo": [
        N("In this problem we find 145 × 10.", "1 place left: 1,450.", ["Move each digit 1 place left.", "Write 0 in the ones.", "Read 1,450."],
          "Partners read: “one thousand, four hundred fifty.”", "Counters on a chart.", "Writing 14,500 (2 places). Response: “× 10 is 1 place.”", tools=[PV(145), PV(1450)]),
        N("In this problem we find 6 × 1,000.", "3 places left: ones to thousands. 0s fill the hundreds, tens and ones: 6,000.",
          ["× 1,000: 3 places.", "Ones, tens, hundreds, thousands.", "Write 0 in the hundreds, tens and ones.", "6,000."], "Frame: “The 6 moves to the ___.”",
          "Count the 3 jumps on the chart with a finger.", "Writing 600 or 60,000. Response: “Count the jumps: 1, 2, 3.”", tools=[PV(6), PV(6000)]),
        N("In this problem we check Tiny: 38 × 1,000 = 3,800.", "3,800 is only 2 places: that is × 100. × 1,000 is 3 places: 38,000.",
          ["Where is the 8 in 3,800? Hundreds: 2 places.", "× 1,000 needs 3 places.", "38,000.", "Circle No."], "Frame: “Tiny is not right because ___.”",
          "Put 38 on the chart and move it 3 times.", "Agreeing with Tiny. Response: “How many places for × 1,000?”", tools=[PV(38), PV(38000)]),
        N("In this problem we find the missing number: 26 × ? = 2,600.", "The 2 moved from the tens to the thousands: 2 places, so × 100.",
          ["Find the 2 in each number.", "Tens to thousands: 2 places.", "2 places = × 100."], "Frame: “The digits moved ___ places, so × ___.”",
          "Put both numbers on the chart.", "Writing 10. Response: “Count the places the 2 moved.”", tools=[PV(26), PV(2600)]),
    ],
    "youdo": [
        N("In this problem we find 25 × 10.", "1 place left: 250.", ["Move each digit 1 place left.", "Write 0 in the ones.", "Read 250."], "Frame: “25 × 10 = ___.”",
          "Counters on a chart.", "Writing 205. Response: “Move every digit. Then fill the empty place.”", tell="“Follow the arrows.”", tools=[PV(25)]),
        N("In this problem we multiply 7 by 10, 100 and 1,000.", "1, 2, then 3 places left: 70, 700, 7,000.",
          ["× 10: 70.", "× 100: 700.", "× 1,000: 7,000."], "Frame: “7 × ___ = ___.”", "Chart for each.",
          "Writing 7,000 for × 100. Response: “Count the zeros: 2 places.”", tell="“Count the zeros in 10, 100, 1,000.”", tools=[PV(7)]),
        N("In this problem we find 62 × 100.", "2 places left: 6 tens to thousands, 2 ones to hundreds: 6,200.",
          ["Move each digit 2 places left.", "Write 0 in the tens and ones.", "Read 6,200."], "Frame: “The 6 moves to the ___.”", "Counters.",
          "Writing 620 (1 place). Response: “× 100: 2 places.”", tell="“2 places for × 100.”", tools=[PV(62)]),
        N("In this problem we multiply 47 by 10, 100 and 1,000.", "1, 2, then 3 places left: 470, 4,700, 47,000.",
          ["× 10: 470.", "× 100: 4,700.", "× 1,000: 47,000."], "Frame: “47 × ___ = ___.”", "Chart for each.",
          "Writing 4,700 for × 1,000. Response: “3 places for × 1,000.”", tell="“Each line moves 1 more place.”", tools=[PV(47)]),
        N("In this problem we decide true or false: 58 × 100 = 5,800.", "2 places left: 5,800. True.",
          ["Move each digit 2 places left.", "5,800.", "Circle True."], "Frame: “It is true because ___.”", "Chart.",
          "Circling False. Response: “Work it out on the chart.”", tell="“Work it out first.”", tools=[PV(58)]),
        N("In this problem we circle all that equal 6,500.", "65 × 100 = 6,500 and 650 × 10 = 6,500. 65 × 10 = 650; 65 × 1,000 = 65,000.",
          ["65 × 100 = 6,500: yes.", "650 × 10 = 6,500: yes.", "65 × 10 = 650: no.", "65 × 1,000 = 65,000: no."], "Frame: “___ equals 6,500.”",
          "Work each on the chart.", "Circling 65 × 1,000. Response: “Count the places: 3.”", tell="“More than one is right.”",
          tools=[PV(65), PV(650)], reveals="Flexible use of × 10 and × 100."),
        N("In this problem we change 13 m to cm.", "1 m = 100 cm, so × 100: 1,300 cm.",
          ["1 m = 100 cm.", "13 × 100.", "1,300 cm."], "Teach “1 m = 100 cm” with a meter stick.", "Count meter sticks and cm.",
          "Writing 130 cm. Response: “Is 130 cm longer than 13 m?”", tell="“Meters to cm: × 100.”",
          tools=[{"k": "convert", "from": "m", "to": "cm", "value": 13}], reveals="Uses × 100 to convert."),
        N("In this problem we find a tree 100 times as tall as a plant.", "100 times as tall: 15 × 100 = 1,500 cm.",
          ["100 times as tall: × 100.", "15 × 100 = 1,500.", "1,500 cm."], "Frame: “100 times as tall is × ___.”", "Draw a short bar for the plant and a long bar for the tree.",
          "Writing 115 (adding 100). Response: “100 TIMES: multiply.”", tell="“Times as tall means multiply.”", tools=[PV(15)],
          reveals="Multiplicative comparison (4.OA.A.1)."),
    ],
    "exit": [
        N("In this problem we find 45 × 100.", "2 places left: 4,500.", ["Move each digit 2 places left.", "Write 0 in the tens and ones.", "Write 4,500."], "Read the prompt aloud once.",
          "Chart allowed. No other help: this is the check.", "Writing 450 or 4,005. Note who moves 1 place.", tools=[PV(45)], reveals="× 100 with placeholder 0s."),
        N("In this problem we find 8 × 1,000 and explain.", "3 places left: ones to thousands; 0s fill the hundreds, tens and ones: 8,000.",
          ["Move the 8 three places left.", "Write 0 in the hundreds, tens and ones.", "Write the reason."], "Frame: “The 8 moves ___ places to the ___.”",
          "Accept the frame and one short reason.", "Writing 800 or 80,000. Note it: reteach counting places.", tools=[PV(8)],
          reveals="Explains the place value move and placeholders."),
    ],
})
# page cap 5: I Do 3 (415 × 10) goes; × 10 with 3 digits is practised in We Do 1 and You Do 4
del L["ido"][2]


# ---- 26 Nov: visual / concrete support card on every problem, warm-up wording + tools (def-only)
from lessons import _gd as _gd0


def SP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, d):
    for sec, lst in d.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            if "gsupport" not in g:
                p["guide"] = g + _gd0(support=s)


def MV(n, by, ans, words):
    """support card: n × by on a place value chart with counters."""
    k = {10: "1 place", 100: "2 places", 1000: "3 places"}[by]
    return SP([f"Put {n} on a place value chart with counters.", f"× {by:,}: slide every counter {k} to the left. {words}",
               "Fill empty places up to the ones with 0. The decimal point stays.", f"Read the new number: {ans}."],
              [f"Write {n} on a paper chart.", f"Draw an arrow from each digit {k} to the left.", f"Write {ans} on the row below."],
              f"“Each place is 10 times the place on its right. × {by:,} makes every digit {by:,} times greater.”", [PV(n), PV(ans.replace(",", ""))])


add_support(L, {
    "prereq": [
        SP(["Make 6 groups of 10 with ten rods.", "Count in tens: 60."], ["Draw 6 ten rods.", "6 tens = 60."], "“6 groups of 10 is 6 tens.”", [PV(60), {"k": "bundles", "tens": 6, "ones": 0}]),
        SP(["Take 1 whole bar of a 10-part fraction strip.", "Count the tenths: 10."], ["Draw a bar split into 10 equal parts.", "Each part is 1 tenth."], "“10 tenths make 1 one.”", [{"k": "decimalgrid", "grid": 10, "shaded": 10}]),
        SP(["Put 3.47 on a place value chart with counters.", "Find the 4: it is in the tenths column.", "4 tenths = 0.4."], ["Write 3.47 in a chart: O | Tth | Hth.", "Circle the 4: tenths."], "“The column tells the value.”", [PV(3.47)]),
    ],
    "ido": [MV("34", 100, "3,400", "3 tens become 3 thousands; 4 ones become 4 hundreds."), MV("3.7", 10, "37", "3 ones become 3 tens; 7 tenths become 7 ones.")],
    "wedo": [MV("1.45", 10, "14.5", "1 one becomes 1 ten; 4 tenths become 4 ones; 5 hundredths become 5 tenths."),
             MV("0.3", 1000, "300", "3 tenths become 3 hundreds."),
             SP(["Put 3.8 on a chart with counters.", "Writing 0s after it (3.8000) moves nothing: the counters stay.", "Slide every counter 3 places left: 3,800."], ["Draw 3.8 and 3.8000 on 2 charts: the same digits in the same places.", "Draw 3,800: the digits moved."],
                "“1,000 times greater means the digits move, not 0s at the end.”", [PV(3.8), PV(3800)]),
             SP(["Put 2.6 and 260 on 2 charts.", "Find where the 2 went: ones to hundreds.", "2 places left: × 100."], ["Draw an arrow from the 2 in 2.6 to the 2 in 260.", "Count the places: 2."], "“2 places to the left is × 100.”", [PV(2.6), PV(260)])],
    "youdo": [MV("2.5", 10, "25", "2 ones become 2 tens; 5 tenths become 5 ones."),
              SP(["Put 1 counter for 7 in the ones.", "Slide it 1 place: 70. 2 places: 700. 3 places: 7,000."], ["Draw 7 on a chart.", "Draw 3 arrows: 1, 2 and 3 places."], "“Each zero in 10, 100, 1,000 is 1 more place.”", [PV(7), PV(7000)]),
              MV("0.62", 100, "62", "6 tenths become 6 tens; 2 hundredths become 2 ones."),
              SP(["Put 4.7 on a chart with counters.", "Slide 1 place: 47. 2 places: 470. 3 places: 4,700."], ["Draw 4.7 on a chart.", "Write each answer on its own row."], "“× 10, × 100, × 1,000: 1, 2, 3 places.”", [PV(4.7), PV(4700)]),
              MV("5.84", 100, "584", "5 ones become 5 hundreds; 8 tenths become 8 tens; 4 hundredths become 4 ones."),
              SP(["Work each card on a place value chart with counters.", "Keep the cards that make 650."], ["Write each answer under its card: 650, 650, 65, 6,500.", "Circle the 650s."], "“Different numbers can reach the same answer.”", [PV(6.5), PV(65), PV(650)]),
              SP(["Hold a meter stick: 100 cm.", "1.35 m is 1 meter stick and 35 cm more.", "100 + 35 = 135 cm."], ["Draw 1.35 on a chart.", "× 100: 2 places left: 135."], "“1 m is 100 cm, so meters × 100 gives cm.”",
                 [PV(1.35), {"k": "convert", "from": "m", "to": "cm", "factor": 100, "rows": [1, 1.35, 2]}]),
              SP(["Cut a strip 1.4 units long for Noor.", "Lay 10 of the strips end to end for the tree: 14."], ["Draw 1 bar for Noor and 10 equal bars for the tree.", "1.4 × 10 = 14."], "“10 times as tall: 10 equal bars.”",
                 [PV(1.4), {"k": "barmodel", "mode": "equal", "groups": 10, "each": 1.4, "total": "?"}])],
    "exit": [MV("2.36", 100, "236", "2 ones become 2 hundreds; 3 tenths become 3 tens; 6 hundredths become 6 ones."),
             MV("0.8", 1000, "800", "8 tenths become 8 hundreds.")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 8 × 6.", steps=["Find the 8 column on the multiplication chart.", "Read down to 6: 48.", "Write 48."],
         point="8 × 6 is double 4 × 6: 24 and 24 make 48.", ell="Frame: “8 times 6 is ___.”", tier2="Use an array of 8 rows of 6.",
         watch="Writing 42 or 54. Response: “4 × 6 = 24. Double it.”", tools=[{"k": "multchart", "col": 8, "hit": [6, 8]}],
         support=SP(["Make 8 rows of 6 counters.", "Split them into 2 halves: 24 and 24."], ["Draw an 8 by 6 array split in half."], "“8 sixes is double 4 sixes.”", [{"k": "array", "rows": 8, "cols": 6, "split": 4, "showTotal": True}])),
    _gd0(intro="In this box we compare 0.45 and 0.5.", steps=["Write both with hundredths: 0.45 and 0.50.", "50 hundredths is more than 45.", "Circle 0.5."],
         point="Compare the tenths first: 5 tenths is more than 4 tenths, so 0.5 is greater even though 45 looks bigger.", ell="Frame: “___ is greater than ___.”", tier2="Shade both on hundred grids.",
         watch="Circling 0.45 (45 &gt; 5). Response: “Compare the tenths first.”", tools=[{"k": "decimalgrid", "shaded": 45, "shaded2": 5}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}],
         support=SP(["Shade 45 squares on one hundred grid and 50 on another.", "Lay them side by side: 50 is more."], ["Draw 0.45 and 0.50 on a number line 0 to 1.", "0.5 is further right."], "“Same unit first: 45 hundredths and 50 hundredths.”",
                    [{"k": "numberline", "from": 0, "to": 1, "step": 0.05, "decimals": 2, "labels": [0, 0.5, 1], "marks": [0.45, 0.5]}])),
    _gd0(intro="In this box we round 4,562 to the nearest 1,000.", steps=["The thousands either side: 4,000 and 5,000.", "Halfway is 4,500; 4,562 is past it.", "Write 5,000."],
         point="4,562 is 438 from 5,000 and 562 from 4,000, so 5,000 is nearer.", ell="Frame: “4,562 is nearer to ___.”", tier2="Mark it on a 4,000 to 5,000 number line.",
         watch="Writing 4,000. Response: “Is 562 past halfway (500)?”", tools=[{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4562]}],
         support=SP(["Lay a 4,000 to 5,000 number line on the floor.", "Stand on 4,562. Which end is nearer?"], ["Draw the line with halfway 4,500.", "Mark 4,562 just past halfway."], "“Past halfway rounds up.”",
                    [{"k": "numberline", "from": 4000, "to": 5000, "step": 100, "labels": [4000, 4500, 5000], "marks": [4562]}])),
    _gd0(intro="In this box we add the coins.", steps=["Start with the biggest: 0.50 + 0.25 = 0.75.", "Add 0.10 and 0.10: 0.95.", "Add 0.01: QR 0.96."],
         point="Counting from the biggest coin keeps the adding easy; 96 dirhams is QR 0.96.", ell="Frame: “The total is QR ___.”", tier2="Use play coins.",
         watch="Writing QR 5 (counting coins). Response: “Read the value on each coin.”", tools=[{"k": "coins", "coins": [0.5, 0.25, 0.1, 0.1, 0.01], "grade": "Grade 4"}],
         support=SP(["Lay out play coins: 0.50, 0.25, 0.10, 0.10, 0.01.", "Count on from 0.50: 0.75, 0.85, 0.95, 0.96."], ["Draw a number line 0 to 1 riyal.", "Jump 50, 25, 10, 10, 1 dirhams."], "“Biggest coin first, then count on.”",
                    [{"k": "coins", "coins": [0.5, 0.25, 0.1, 0.1, 0.01], "grade": "Grade 4"}])),
]
