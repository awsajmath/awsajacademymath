"""G4 · Multiply by 10, 100 and 1,000. Grade 4 lesson (W05 whole numbers, W32 decimals) and G5 support block.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 10 teaching slides, worksheet, TA pre-teach, answers, true or false and
its Guide D teaching guide (Curriculum Hub). The Get ready part (whole numbers × 10, 100, 1,000) is taught first so
the lesson also serves 4.NBT.A.1; decimals stay to hundredths (Grade 4). Pictures are redrawn (defs/_yb21.py): a
place value chart with arrows that move every digit 1, 2 or 3 places to the left. The digits move; the decimal point
stays. Never "add a zero" or "move the decimal point".
CCSS test formats: true or false, circle all that apply, explain why."""
from lessons import BOX, choices, coins_svg, yes_no  # noqa: F401
from defs._yb04 import finish, N, guide, warm_guide, gd, W, vis, fr, big
from defs._yb21 import pvd, digits, says, row, tf

C = ["Th", "H", "T", "O", "Tth", "Hth"]
PVC = {"Th": "Th", "H": "H", "T": "T", "O": "O", "Tth": "t", "Hth": "h"}
PV = lambda n: {"k": "pvchart", "cols": ["Th", "H", "T", "O", "t", "h"], "digits": n}
PL = {10: 1, 100: 2, 1000: 3}


def chart(n, by, show=False, cols=None, cw=72, rh=62, fs=38):
    """n (a string) on a place value chart, the row under it n × by blank (dashed boxes) or filled, arrows left."""
    cols = cols or C
    top = digits(cols, n)
    v = float(n.replace(",", "")) * by
    ans = f"{v:,.2f}".rstrip("0").rstrip(".")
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
    ccss="4.NBT.A.1, 5.NBT.A.2",
    wrm="WRM Year 5 · Summer Block 3 · Step 10",
    student_intro="In this lesson we will multiply by 10, 100 and 1,000. The digits move to the left. The decimal point stays.",
    warm4=[
        W(big("8 × 6 ="), "48", "8 × 6 = ___", "Multiply", "fluency", calc=True),
        W(f'Circle the greater number.{choices(["0.45", "0.5"])}', "0.5", "Circle the greater number: 0.45 or 0.5", "Decimals", "last week"),
        W(f'Round 4,562 to the nearest 1,000.{fr(BOX)}', "5,000", "Round 4,562 to the nearest 1,000.", "Rounding", "last month"),
        W(f'Find the total.{vis(coins_svg([50, 25, 10, 10, 1], grade="Grade 4"))}{fr("QR " + BOX)}', "QR 0.96",
          "Find the total: 0.50, 0.25, 0.10, 0.10 and 0.01.", "Money", "last term"),
    ],
    prereq=[
        dict(q=f'Complete.{fr(f"6 × 10 = {BOX}")}', a="60", slide="6 × 10 = ___", calc=False),
        dict(q=f'Complete.{fr(f"1 = {BOX} tenths")}', a="10", slide="1 one = ___ tenths"),
        dict(q=f'Write the value of the 4 in 3.47.{fr(BOX)}', a="0.4 (4 tenths)", slide="Write the value of the 4 in 3.47."),
    ],
    intro=dict(
        vocab=[("multiply by 10", "make a number 10 times greater"), ("place value chart", "columns for Th, H, T, O, Tth, Hth"),
               ("placeholder", "a 0 that keeps an empty place: 300")],
        svg=chart("3.7", 10, show=True),
        rule="× 10: every digit moves 1 place to the left. × 100: 2 places. × 1,000: 3 places. The decimal point stays. Write 0 in empty places up to the ones.",
        stem="When I multiply by ___, the digits move ___ places to the left.",
    ),
    ido=[
        dict(prompt="Find 34 × 100.", svg=chart("34", 100), work=fr(f'34 × 100 = {BOX}'), a="3,400",
             notes="SAY: '× 100 is × 10, then × 10 again: 2 places to the left.' Move the 3 tens to the thousands, the 4 ones to the hundreds. 'The tens and ones are empty: write 0 in each.' 3,400."),
        dict(prompt="Find 3.7 × 10.", svg=chart("3.7", 10), work=fr(f'3.7 × 10 = {BOX}'), a="37",
             notes="SAY: '× 10 makes it 10 times greater. Every digit moves 1 place to the left.' 3 ones become 3 tens. 7 tenths become 7 ones. 'The decimal point stays.' 37."),
        dict(prompt="Find 4.15 × 100.", svg=chart("4.15", 100), work=fr(f'4.15 × 100 = {BOX}'), a="415",
             notes="SAY: '× 100: 2 places to the left.' 4 ones become 4 hundreds, 1 tenth becomes 1 ten, 5 hundredths become 5 ones. 415. ASK: 'Is 415 about 100 times 4?' Yes."),
    ],
    wedo=[
        dict(prompt="Find 1.45 × 10.", svg=chart("1.45", 10), work=fr(f'1.45 × 10 = {BOX}'), a="14.5",
             notes="Partners: A moves the 1 and the 4, B moves the 5. Both read: '14 and 5 tenths, 14.5.'"),
        dict(prompt="Find 0.3 × 1,000.", svg=chart("0.3", 1000), work=fr(f'0.3 × 1,000 = {BOX}'), a="300",
             notes="ASK: 'How many places for × 1,000?' (3.) 3 tenths move to the hundreds. 'Tens and ones are empty: write 0s.' 300."),
        dict(prompt="Tiny says 3.8 × 1,000 = 3.8000. Circle Yes or No: is Tiny right?", svg=says("Tiny", "3.8 × 1,000 = 3.8000", w=320),
             work=choices(["Yes", "No"]) + fr(f'3.8 × 1,000 = {BOX}'), a="No. Tiny wrote 0s and did not move the digits. 3.8 × 1,000 = 3,800",
             notes="ASK: 'Is 3.8000 bigger than 3.8?' (No, it is equal.) SAY: 'The digits must move 3 places left.' 3 ones to thousands, 8 tenths to hundreds: 3,800."),
        dict(prompt="Find the missing number.", work=fr(f'2.6 × {BOX} = 260'), a="100: the digits moved 2 places",
             notes="ASK: 'Where is the 2 now?' (Hundreds: it was in the ones.) '2 places to the left: × 100.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 2.5 × 10.", svg=chart("2.5", 10), work=fr(f'2.5 × 10 = {BOX}'), a="25"),
        dict(stars=1, prompt="Complete.", work=fr(f'7 × 10 = {BOX}') + fr(f'7 × 100 = {BOX}') + fr(f'7 × 1,000 = {BOX}'), a="70, 700 and 7,000", calc=False),
        dict(stars=1, prompt="Find 0.62 × 100.", svg=chart("0.62", 100), work=fr(f'0.62 × 100 = {BOX}'), a="62"),
        dict(stars=2, prompt="Complete.", work=fr(f'4.7 × 10 = {BOX}') + fr(f'4.7 × 100 = {BOX}') + fr(f'4.7 × 1,000 = {BOX}'), a="47, 470 and 4,700", calc=False),
        dict(stars=2, prompt="Circle True or False.", work=big("5.84 × 100 = 584") + tf(), a="True: every digit moves 2 places to the left"),
        dict(stars=2, prompt="Circle all that equal 650.", work=choices(["6.5 × 100", "65 × 10", "0.65 × 100", "6.5 × 1,000"]), a="6.5 × 100 and 65 × 10"),
        dict(stars=3, multistep=False, prompt="1 m = 100 cm. A rope is 1.35 m long. Find its length in cm.", work=fr(f'1.35 × 100 = {BOX} cm'), a="135 cm"),
        dict(stars=3, multistep=False, prompt="Noor is 1.4 m tall. A tree is 10 times as tall as Noor. Find the height of the tree.", work=fr(f'{BOX} m'), a="14 m (1.4 × 10)"),
    ],
    exit=[
        dict(wide=True, prompt="Find 2.36 × 100.", svg=chart("2.36", 100), work=fr(f'2.36 × 100 = {BOX}'), a="236"),
        dict(wide=True, prompt="Complete. Then explain how the digit moves.", work=fr(f'0.8 × 1,000 = {BOX}') + '<div class="wline"></div>',
             a="800: the 8 moves 3 places left, from the tenths to the hundreds; 0s fill the tens and ones"),
    ],
)

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 10 · Multiply by 10, 100 and 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1XZQCzDS9W1siwwqK1mPHpJAGUOyJwXwO/view"
L["guide"] = guide(
    one="Multiplying by 10, 100 or 1,000 makes a number 10, 100 or 1,000 times greater, so every digit moves 1, 2 or 3 places to the left while the decimal point stays: “When I multiply by ___, the digits move ___ places to the left.”",
    dnm="the digits move, the decimal point does not. Never “add a zero”: 3.8 × 1,000 is not 3.8000. Placeholder 0s fill empty places up to the ones.",
    model="A place value chart (Th to Hth) with arrows from each digit 1, 2 or 3 places to the left; then numbers alone.",
    avoid="Dividing by 10, 100 and 1,000 (next lesson). Thousandths (Grade 5).",
    strands=["multiply", "decimals", "rounding", "money"],
    checks=["6 × 10 = 60.", "10 tenths = 1 one.", "The 4 in 3.47 is worth 0.4."],
    gate="if 10 tenths = 1 one is not secure, decimals × 10 will not make sense. Run the TA pre-teach: exchange 10 tenth counters for 1 one.",
    vocab=[("multiply by 10", "make a number 10 times greater"), ("place value chart", "Th, H, T, O, Tth, Hth"), ("placeholder", "a 0 in an empty place")],
    words=["“How many times greater?”", "“× 10: 1 place. × 100: 2 places. × 1,000: 3 places.”", "“The point stays. The digits move.”",
           "“Empty place before the point? Write 0.”"],
    routine="Write the number on the chart, count the zeros in 10, 100 or 1,000, move every digit that many places left, fill empty places with 0, read it.",
    route=["34 × 100 = 3,400: whole numbers, 2 places, two placeholder 0s.", "3.7 × 10 = 37: tenths become ones."],
    ido_watch=["<b>“Add a zero” (3.70):</b> “Is 3.70 ten times greater? Move the digits.”", "<b>Moves right:</b> “× makes it greater: left.”"],
    talk="Partner A says how many places, partner B moves the digits; both read the answer.",
    wedo_watch=["<b>Tiny's 3.8000:</b> “Is it any greater? The digits must move.”", "<b>0.3 × 1,000 = 3,000:</b> count the places: tenths to hundreds."],
    stuck="Use place value counters: slide each counter left, 1 column for each × 10.",
    indep="Check every student's first ★ problem within 2 minutes. Place value charts (Th to Hth) on the tables.",
    skip="Protect: × 10 and × 100 on the chart. Leave the ★★★ measure problems until 3 charts are correct.",
    exits=["2.36 × 100 = 236. Shows: 2 places left with hundredths.", "0.8 × 1,000 = 800, explained. Shows: 3 places and placeholder 0s."],
    show="“Sam says 2.5 × 100 = 2.500. Is Sam right?” (No: 250.)",
    stems="“When I multiply by ___, the digits move ___ places to the left.” “___ × ___ = ___.”",
    support="Place value counters (1,000 to 0.01), a place value chart, a meter stick (1 m = 100 cm).")
L["warm_guide"] = warm_guide(["multiply", "decimals", "rounding", "money"],
                             "Read the boxes aloud. Have a multiplication chart, a decimal place value chart and play coins (QR 0.50 to 0.01).")
L["learn_guide"] = gd(intro="In this lesson we will multiply by 10, 100 and 1,000.",
                      point="Each place is 10 times the place on its right, so × 10 moves every digit 1 place left; × 100 is × 10 twice.",
                      ell="Pre-teach 3 words: multiply by 10, place value chart, placeholder. Gesture: sweep a hand to the left for ×.",
                      student="“When I multiply by ___, the digits move ___ places to the left.” Rehearse: choral, partner, alone.",
                      tier2="Place value counters on a chart: slide each counter left one column for each × 10.")

finish(L, {
    "prereq": [
        N("In this problem we multiply 6 by 10.", "6 ones × 10 = 6 tens: 60.", ["6 ones become 6 tens.", "Write 0 in the ones.", "60."],
          "Frame: “6 times 10 is ___.”", "6 ten rods.", "Writing 16. Response: “6 groups of 10.”", tools=[PV(60)]),
        N("In this problem we find how many tenths make 1 one.", "1 one is 10 equal tenths: 10 tenths = 1.",
          ["Show 1 bar.", "Split it into 10 equal parts.", "Count: 10."], "Chorus: “10 tenths make 1 one.”", "Shade a 10-part bar.",
          "Writing 1. Response: “Count the parts.”", stuck="Gate: if this is not secure, run the TA pre-teach.",
          tools=[{"k": "decimalgrid", "grid": 10, "shaded": 10}]),
        N("In this problem we find the value of the 4 in 3.47.", "The 4 is in the tenths place: 4 tenths, 0.4.",
          ["Point to each place: O, Tth, Hth.", "The 4 is in the tenths.", "Write 0.4."], "Frame: “The 4 is worth ___.”",
          "Put 3.47 on a chart.", "Writing 4 or 40. Response: “Which column is it in?”", tools=[PV(3.47)]),
    ],
    "ido": [
        N("In this problem we find 34 × 100.", "× 100 is × 10 twice: every digit moves 2 places left. The tens and ones are empty, so we write 0s.",
          ["Write 34 on the chart.", "× 100: move each digit 2 places left.", "Write 0 in the tens and ones.", "Read 3,400."],
          "Gesture: two sweeps left. Frame: “The digits move ___ places.”", "Slide counters 2 columns left.",
          "Writing 340 (1 place). Response: “Count the zeros in 100: 2 places.”", tools=[PV(34), PV(3400)],
          say="“× 100: 2 places to the left.”", student="“34 × 100 = 3,400.”"),
        N("In this problem we find 3.7 × 10.", "× 10 makes it 10 times greater: 3 ones become 3 tens, 7 tenths become 7 ones. The point stays.",
          ["Write 3.7 on the chart.", "Move each digit 1 place left.", "Read 37."], "Frame: “The 7 tenths become 7 ___.”",
          "Exchange 10 tenths for 1 one with counters.", "Writing 3.70. Response: “Is 3.70 ten times greater? Move the digits.”",
          tools=[PV(3.7), PV(37)], student="“3.7 × 10 = 37.”"),
        N("In this problem we find 4.15 × 100.", "2 places left: 4 ones to hundreds, 1 tenth to tens, 5 hundredths to ones: 415.",
          ["Write 4.15 on the chart.", "Move every digit 2 places left.", "Read 415."], "Frame: “When I multiply by 100, the digits move ___ places.”",
          "Slide counters 2 columns.", "Writing 41.5 (1 place). Response: “100 has 2 zeros: 2 places.”", tools=[PV(4.15), PV(415)]),
    ],
    "wedo": [
        N("In this problem we find 1.45 × 10.", "1 place left: 14.5.", ["Move each digit 1 place left.", "Read 14.5."],
          "Partners read: “14 and 5 tenths.”", "Counters on a chart.", "Writing 145 (2 places). Response: “× 10 is 1 place.”", tools=[PV(1.45), PV(14.5)]),
        N("In this problem we find 0.3 × 1,000.", "3 places left: tenths to hundreds. 0s fill the tens and ones: 300.",
          ["× 1,000: 3 places.", "Tenths, ones, tens, hundreds.", "Write 0 in the tens and ones.", "300."], "Frame: “The 3 moves to the ___.”",
          "Count the 3 jumps on the chart with a finger.", "Writing 3,000 or 30. Response: “Count the jumps: 1, 2, 3.”", tools=[PV(0.3), PV(300)]),
        N("In this problem we check Tiny: 3.8 × 1,000 = 3.8000.", "Writing 0s after a decimal does not change it. The digits must move 3 places: 3,800.",
          ["Is 3.8000 greater than 3.8? No.", "Move each digit 3 places left.", "3,800.", "Circle No."], "Frame: “Tiny is not right because ___.”",
          "Put 3.8 and 3.8000 on the chart: the same.", "Agreeing with Tiny. Response: “Is it 1,000 times greater?”", tools=[PV(3.8), PV(3800)]),
        N("In this problem we find the missing number: 2.6 × ? = 260.", "The 2 moved from the ones to the hundreds: 2 places, so × 100.",
          ["Find the 2 in each number.", "Ones to hundreds: 2 places.", "2 places = × 100."], "Frame: “The digits moved ___ places, so × ___.”",
          "Put both numbers on the chart.", "Writing 10. Response: “Count the places the 2 moved.”", tools=[PV(2.6), PV(260)]),
    ],
    "youdo": [
        N("In this problem we find 2.5 × 10.", "1 place left: 25.", ["Move each digit 1 place left.", "Read 25."], "Frame: “2.5 × 10 = ___.”",
          "Counters on a chart.", "Writing 2.50. Response: “Move the digits.”", tell="“Follow the arrows.”", tools=[PV(2.5)]),
        N("In this problem we multiply 7 by 10, 100 and 1,000.", "1, 2, then 3 places left: 70, 700, 7,000.",
          ["× 10: 70.", "× 100: 700.", "× 1,000: 7,000."], "Frame: “7 × ___ = ___.”", "Chart for each.",
          "Writing 7,000 for × 100. Response: “Count the zeros: 2 places.”", tell="“Count the zeros in 10, 100, 1,000.”", tools=[PV(7)]),
        N("In this problem we find 0.62 × 100.", "2 places left: 6 tenths to tens, 2 hundredths to ones: 62.",
          ["Move each digit 2 places left.", "Read 62."], "Frame: “The 6 moves to the ___.”", "Counters.",
          "Writing 6.2 (1 place). Response: “× 100: 2 places.”", tell="“2 places for × 100.”", tools=[PV(0.62)]),
        N("In this problem we multiply 4.7 by 10, 100 and 1,000.", "1, 2, then 3 places left: 47, 470, 4,700.",
          ["× 10: 47.", "× 100: 470.", "× 1,000: 4,700."], "Frame: “4.7 × ___ = ___.”", "Chart for each.",
          "Writing 4.700. Response: “Move the digits.”", tell="“Each line moves 1 more place.”", tools=[PV(4.7)]),
        N("In this problem we decide true or false: 5.84 × 100 = 584.", "2 places left: 584. True.",
          ["Move each digit 2 places left.", "584.", "Circle True."], "Frame: “It is true because ___.”", "Chart.",
          "Circling False. Response: “Work it out on the chart.”", tell="“Work it out first.”", tools=[PV(5.84)]),
        N("In this problem we circle all that equal 650.", "6.5 × 100 = 650 and 65 × 10 = 650. 0.65 × 100 = 65; 6.5 × 1,000 = 6,500.",
          ["6.5 × 100 = 650: yes.", "65 × 10 = 650: yes.", "0.65 × 100 = 65: no.", "6.5 × 1,000 = 6,500: no."], "Frame: “___ equals 650.”",
          "Work each on the chart.", "Circling 6.5 × 1,000. Response: “Count the places: 3.”", tell="“More than one is right.”",
          tools=[PV(6.5), PV(65)], reveals="Flexible use of × 10 and × 100."),
        N("In this problem we change 1.35 m to cm.", "1 m = 100 cm, so × 100: 135 cm.",
          ["1 m = 100 cm.", "1.35 × 100.", "135 cm."], "Teach “1 m = 100 cm” with a meter stick.", "Count meter and cm on a stick.",
          "Writing 13.5 cm. Response: “Is 13.5 cm longer than 1 m?”", tell="“Meters to cm: × 100.”",
          tools=[{"k": "convert", "from": "m", "to": "cm", "factor": 100, "rows": [1, 1.35, 2]}], reveals="Uses × 100 to convert."),
        N("In this problem we find a tree 10 times as tall as Noor.", "10 times as tall: 1.4 × 10 = 14 m.",
          ["10 times as tall: × 10.", "1.4 × 10 = 14.", "14 m."], "Frame: “10 times as tall is × ___.”", "Draw a bar for Noor and 10 bars for the tree.",
          "Writing 11.4 (adding 10). Response: “10 TIMES: multiply.”", tell="“Times as tall means multiply.”", tools=[PV(1.4)],
          reveals="Multiplicative comparison with a decimal."),
    ],
    "exit": [
        N("In this problem we find 2.36 × 100.", "2 places left: 236.", ["Move each digit 2 places left.", "Write 236."], "Read the prompt aloud once.",
          "Chart allowed. No other help: this is the check.", "Writing 23.6 or 2.3600. Note who adds 0s.", tools=[PV(2.36)], reveals="× 100 with hundredths."),
        N("In this problem we find 0.8 × 1,000 and explain.", "3 places left: tenths to hundreds; 0s fill the tens and ones: 800.",
          ["Move the 8 three places left.", "Write 0 in the tens and ones.", "Write the reason."], "Frame: “The 8 moves ___ places to the ___.”",
          "Accept the frame and one short reason.", "Writing 8,000 or 80. Note it: reteach counting places.", tools=[PV(0.8)],
          reveals="Explains the place value move and placeholders."),
    ],
})
# page cap 5: I Do 3 (4.15 × 100) goes; × 100 with hundredths is practised in You Do 3 and 5 and the exit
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
