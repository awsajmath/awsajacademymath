"""Grade 4 · Use known facts to add and subtract decimals within 1.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 1 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). A whole-number fact gives the matching decimal fact when the digits stay in the same place value
columns: 3 + 4 = 7, so 3 tenths + 4 tenths = 7 tenths (0.3 + 0.4 = 0.7); 34 + 15 = 49, so 0.34 + 0.15 = 0.49. Add or
subtract the same units only (tenths with tenths, hundredths with hundredths); 0.4 is 4 tenths = 40 hundredths, so
0.15 + 0.4 = 0.55, not 0.19. Exchange 10 hundredths for 1 tenth. No column algorithm yet; answers stay within 1.
Pictures are our own: hundred squares in 2 colors, place value tables, tenths number lines, part-whole models. Test
formats practiced: multiple choice, "circle all that apply", True / False with "Explain", a multi-step word problem
with its own working grid. Year build yb67."""
from defs._yb67 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, hsq, pvtab, hops, pwhole,
                        BLUE_L, YEL)

DG = lambda a, b=0: {"k": "decimalgrid", "grid": 100, "shaded": a, "shaded2": b}
PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}

WARM4 = [
    calc("8 × 7 =", "56", "Multiplication facts", "fluency"),
    Wm(wq("Round 346 to the nearest 10.") + fr("{B}"), "350", "Round 346 to the nearest 10.", "Rounding", "earlier grade"),
    Wm(wq("A rectangle is 8 cm long and 5 cm wide. Find the perimeter.") + fr("{B} cm"), "26 cm",
       "A rectangle is 8 cm by 5 cm. Find the perimeter.", "Perimeter", "last month"),
    dict(q='<p class="big">456 + 378</p>', a="834", slide="456 + 378 = ___ (column method)", strand="Add 3-digit numbers",
         when="last term", calc=True),
]

L = dict(
    id="G4_Use_known_facts_to_add_and_subtract_decimals_within_1", warm_h=30, check_h=46,
    tools=["decimalgrid", "pvchart", "numberline", "column"],
    grade="Grade 4",
    title="Use known facts to add and subtract decimals within 1",
    ican="I can use a fact I know to add and subtract decimals. Tenths with tenths, hundredths with hundredths.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 1",
    prereq=[
        dict(q=wq("In 0.34, what is the 3 worth? Circle it.") + mc(["3 ones", "3 tenths", "3 hundredths"]), a="b) 3 tenths",
             slide="In 0.34, what is the 3 worth?"),
        dict(q=wq("How many hundredths make 1 tenth?") + big("{B}"), a="10", slide="How many hundredths make 1 tenth?"),
        calc("34 + 15 =", "49", "Add", "check"),
    ],
    intro=dict(
        vocab=[("tenths", "1 whole split into 10 equal parts: 0.1"), ("hundredths", "1 whole split into 100 equal parts: 0.01"),
               ("exchange", "swap 10 hundredths for 1 tenth")],
        svg=pvtab([["0", "3", "4"], ["0", "1", "5"], ["0", "4", "9"]], sign="+", line_after=1),
        rule="Use a fact you know. Keep each digit in its place: tenths with tenths, hundredths with hundredths.",
        stem="I know ___ + ___ = ___, so ___ hundredths + ___ hundredths = ___ hundredths.",
    ),
    ido=[
        dict(prompt="I know 3 + 4 = 7. Use it to add.", svg=hops(0, 1, 0.1, jumps=[(0, 0.3, "+ 0.3"), (0.3, 0.7, "+ 0.4")], label_list=[0, 0.3, 0.7, 1]),
             work=frs("3 tenths + 4 tenths = {B} tenths", "0.3 + 0.4 = {B}"), a="7; 0.7",
             notes="Same digits, new place: 3 tenths and 4 tenths make 7 tenths, like 3 and 4 make 7. 0.3 + 0.4 = 0.7."),
        dict(prompt="I know 34 + 15 = 49. Use it to add.", svg=hsq([(34, BLUE_L), (15, YEL)]), work=fr("0.34 + 0.15 = {B}"), a="0.49",
             notes="1 square is 1 hundredth. 34 blue and 15 yellow make 49 hundredths: 0.49, the same digits as 34 + 15 = 49."),
        dict(prompt="I know 56 − 12 = 44. Use it to subtract.", svg=pvtab([["0", "5", "6"], ["0", "1", "2"], [None, None, None]], sign="−", line_after=1),
             work=fr("0.56 − 0.12 = {B}"), a="0.44",
             notes="Line up the places. Hundredths: 6 − 2 = 4. Tenths: 5 − 1 = 4. Ones: 0. So 0.44."),
    ],
    wedo=[
        dict(prompt="I know 2 + 6 = 8. Use it to add.", svg=hsq([(2, BLUE_L), (6, YEL)]), work=fr("0.02 + 0.06 = {B}"), a="0.08"),
        dict(prompt="Complete the part-whole model.", svg=pwhole("0.8", ["0.3", None]), work=fr("0.8 − 0.3 = {B}"), a="0.5"),
        dict(prompt="Hamad says: “0.15 + 0.4 = 0.19.” Circle True or False. Explain.", work=TF + fr("0.15 + 0.4 = {B}"),
             a="0.55 · False: 0.4 is 4 tenths, 40 hundredths"),
        dict(prompt="Add. Exchange 10 hundredths for 1 tenth.", svg=hsq([(14, BLUE_L), (36, YEL)]), work=fr("0.14 + 0.36 = {B}"), a="0.5 (0.50)"),
    ],
    youdo=[
        dict(stars=1, prompt="I know 5 + 3 = 8. Use it to add.", work=frs("5 tenths + 3 tenths = {B} tenths", "0.5 + 0.3 = {B}"), a="8; 0.8"),
        dict(stars=1, prompt="I know 23 + 41 = 64. Use it to add.", svg=hsq([(23, BLUE_L), (41, YEL)]), work=fr("0.23 + 0.41 = {B}"), a="0.64"),
        dict(stars=1, prompt="I know 9 − 4 = 5. Use it to subtract.", work=frs("9 hundredths − 4 hundredths = {B} hundredths", "0.09 − 0.04 = {B}"), a="5; 0.05"),
        dict(stars=2, prompt="Subtract.", work='<p class="big">0.67 − 0.25 =</p>', calc=True, a="0.42"),
        dict(stars=2, prompt="0.45 + 0.3 = ? Circle it.", work=mc(["0.48", "0.75", "0.18", "7.5"]), a="b) 0.75"),
        dict(stars=2, prompt="Circle all the sums that equal 0.6.", work=choices(["0.2 + 0.4", "0.25 + 0.35", "0.51 + 0.1", "0.3 + 0.03"]),
             a="0.2 + 0.4 and 0.25 + 0.35"),
        dict(stars=3, prompt="A bottle has 0.75 L of juice. Sara drinks 0.2 L. Then Ali drinks 0.15 L. How much juice is left?",
             work=fr("{B} L"), a="0.4 L (0.75 take away 0.2 is 0.55; 0.55 take away 0.15 is 0.4)", multistep=True),
        dict(stars=3, prompt="Rashid says: “I know 63 − 1 = 62, so 0.63 − 0.1 = 0.62.” Circle True or False. Explain.",
             work=TF + fr("0.63 − 0.1 = {B}"), a="0.53 · False: 0.1 is 1 tenth, 10 hundredths"),
    ],
    exit=[
        dict(wide=True, prompt="I know 56 + 12 = 68. Use it to add.", work=fr("0.56 + 0.12 = {B}"), a="0.68"),
        dict(wide=True, prompt="Add. Think: tenths with tenths.", work=fr("0.5 + 0.12 = {B}"), a="0.62"),
    ],
)
L["student_intro"] = "In this lesson we will use facts we know to add and subtract decimals. We keep tenths with tenths and hundredths with hundredths."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from 340 to 350 for box 2, squared paper for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 1 · Use known facts to add and subtract decimals within 1"
L["guide_url"] = "https://drive.google.com/file/d/1OKzsjDN1MyikIObrnq72wlxhpOci1ued/view"
L["guide"] = guide(
    one="A whole-number fact gives the matching decimal fact when the digits stay in the same place value columns: “I know ___ + ___ = ___, so ___ hundredths + ___ hundredths = ___ hundredths.”",
    dnm="0.4 is 4 tenths (40 hundredths), not 4 hundredths: 0.5 + 0.12 = 0.62, not 0.17. Add or subtract the same units only.",
    model="A place value table (ones, tenths, hundredths) beside the known fact (3 + 4 = 7, so 0.3 + 0.4 = 0.7); a hundred square for hundredths.",
    avoid="The column algorithm with regrouping across 1 (next steps); lining digits up by eye; “carry”.",
    strands=["multiplication facts (fluency)", "rounding (earlier grade)", "perimeter (last month)", "add 3-digit numbers (last term)"],
    checks=["In 0.34 the 3 is 3 tenths.", "1 tenth = 10 hundredths.", "34 + 15 = 49."],
    gate="if students cannot say what each decimal digit is worth, put 0.56 in place value counters first, then take away 2 tenths, then 2 hundredths.",
    vocab=[("tenths", "1 whole split into 10 equal parts: 0.1"), ("hundredths", "1 whole split into 100 equal parts: 0.01"),
           ("exchange", "swap 10 hundredths for 1 tenth")],
    words=["“How many tenths? How many hundredths?”", "“What whole-number fact do you know? How does it help?”",
           "“Are you adding tenths to tenths and hundredths to hundredths?”", "“Do we need to exchange 10 hundredths for 1 tenth?”"],
    routine="Say each number in tenths and hundredths. Say the known fact. Line up the places. Add or subtract the same units. Exchange. Say the answer.",
    route=["Tenths on a number line: 0.3 + 0.4 = 0.7.", "Hundredths on a hundred square: 34 + 15 = 49, so 0.34 + 0.15 = 0.49.",
           "Subtract with the place value table: 0.56 − 0.12.", "Different places: 0.15 + 0.4 (4 tenths = 40 hundredths).",
           "Exchange 10 hundredths for 1 tenth: 0.14 + 0.36 = 0.5.", "Word problems with a known fact."],
    ido_watch=["<b>Writes 0.07 for 0.3 + 0.4:</b> “3 tenths and 4 tenths make 7 tenths.”", "<b>Writes 0.4 for 0.56 − 0.12:</b> “Subtract every place: tenths and hundredths.”"],
    talk="Partner A says the known fact. Partner B says the decimal fact with the place names (“tenths”, “hundredths”). Swap.",
    wedo_watch=["<b>Agrees with Hamad (0.19):</b> “Where does the 4 go? It is 4 tenths.”", "<b>Writes 0.410 for 0.14 + 0.36:</b> “10 hundredths make 1 tenth.”"],
    stuck="Build both numbers with place value counters in a chart; move same counters together; exchange 10 hundredths for 1 tenth.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. The juice problem has a grid to work on.",
    skip="Protect: same digits in the same places (★ 1 to 3). Leave the juice problem (★★★ 7) until same-unit adding is secure.",
    exits=["0.68 (from 56 + 12 = 68).", "0.62 (not 0.17: tenths with tenths)."],
    show="Show 0.45 + 0.3. “Is it 0.48 or 0.75? How do you know?” 0.3 is 3 tenths: 0.75.",
    stems="“I know ___ + ___ = ___.” “So ___ hundredths + ___ hundredths = ___ hundredths.” “The tenths line up under the tenths.” “10 hundredths exchange for 1 tenth.”",
    support="Place value chart and counters (ones, tenths, hundredths), hundred squares, a 0 to 1 number line in tenths.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tenths, hundredths and exchange.",
                      point="34 + 15 = 49 uses the same digits as 0.34 + 0.15 = 0.49: only the place value changes, because each digit is now tenths and hundredths, not tens and ones.",
                      ell="Point to each column: “tenths”, “hundredths”. Students echo and point. Read 0.34 as “3 tenths and 4 hundredths”.",
                      student="“I know 34 + 15 = 49, so 34 hundredths + 15 hundredths = 49 hundredths.” Choral, partner, alone.",
                      tier2="Build both numbers with counters in a place value chart; slide the counters together column by column.",
                      watch="Students who add 4 tenths to the hundredths. Response: “Which column does each digit live in?”")

attach(L, {
    "prereq": [
        N("In this problem we find a digit's value.", "In 0.34 the 3 is in the tenths place: 3 tenths.", ["Find the 3.", "It is right after the point: tenths.", "Circle b)."],
          "Frame: “The 3 is worth 3 tenths.”", "Place value chart: put 0.34 in.", "Circling 3 hundredths. Response: “Which place is right after the point?”",
          tools=[PV("0.34")]),
        N("In this problem we recall an exchange.", "10 hundredths make 1 tenth.", ["Count 10 hundredths.", "10."], "Frame: “1 tenth = 10 hundredths.”",
          "Hundred square: 1 column is 10 small squares.", "Writing 100. Response: “1 tenth is 1 column.”", tools=[DG(10)]),
        N("In this problem we add whole numbers.", "34 + 15: 3 tens and 1 ten are 4 tens; 4 and 5 are 9: 49.", ["Ones: 4 + 5 = 9.", "Tens: 30 + 10 = 40.", "40 + 9 = 49."],
          "Frame: “34 + 15 = ___.”", "Base ten.", "Writing 409. Response: “Tens with tens, ones with ones.”", tools=[COL("+", 34, 15)]),
    ],
    "ido": [
        N("In this problem we add tenths.", "3 + 4 = 7, so 3 tenths + 4 tenths = 7 tenths. The jumps on the line show 0.3 then 0.4 more: 0.7.",
          ["Say the fact: 3 + 4 = 7.", "Say it in tenths.", "Write 0.7."], "Frame: “3 tenths + 4 tenths = 7 tenths.”",
          "Count tenth counters: 3, then 4 more.", "Writing 0.07. Response: “Tenths stay tenths.”", say="“What fact do you know?”",
          tools=[{"k": "numberline", "from": 0, "to": 1, "step": 0.1}]),
        N("In this problem we add hundredths.", "1 square is 1 hundredth. 34 + 15 = 49 squares: 0.49. Same digits as 34 + 15.",
          ["Count the blue: 34 hundredths.", "The yellow: 15 hundredths.", "49 hundredths = 0.49."], "Frame: “I know 34 + 15 = 49, so 0.34 + 0.15 = 0.49.”",
          "Shade a hundred square in 2 colors.", "Writing 4.9 or 0.409. Response: “49 hundredths.”", tools=[DG(34, 15)]),
        N("In this problem we subtract.", "Line up the places: hundredths 6 − 2 = 4, tenths 5 − 1 = 4. 0.44, like 56 − 12 = 44.",
          ["Hundredths: 6 − 2.", "Tenths: 5 − 1.", "0.44."], "Frame: “I know 56 − 12 = 44, so 0.56 − 0.12 = 0.44.”",
          "Take away counters column by column.", "Writing 0.4 (forgot the hundredths). Response: “Subtract every place.”", tools=[PV("0.56")]),
    ],
    "wedo": [
        N("In this problem we add hundredths.", "2 + 6 = 8: 2 hundredths + 6 hundredths = 8 hundredths: 0.08.", ["2 + 6 = 8.", "Hundredths: 0.08."],
          "Frame: “2 hundredths + 6 hundredths = 8 hundredths.”", "Count the squares.", "Writing 0.8. Response: “Hundredths stay hundredths.”", tools=[DG(2, 6)]),
        N("In this problem we use a part-whole model.", "The whole is 0.8 and 1 part is 0.3. The other part is 0.8 − 0.3: 8 − 3 = 5, so 0.5.",
          ["Whole: 0.8.", "8 − 3 = 5.", "0.5."], "Frame: “0.8 − 0.3 = ___.”", "Tenth counters: 8, take away 3.", "Writing 1.1 (added). Response: “Whole minus part.”",
          tools=[{"k": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}]),
        N("In this problem we check Hamad's sum.", "0.4 is 4 tenths = 40 hundredths. 15 + 40 = 55 hundredths: 0.55, not 0.19.",
          ["0.4 = 40 hundredths.", "15 + 40 = 55.", "Circle False."], "Frame: “0.4 is 4 tenths, so 0.15 + 0.4 = 0.55.”",
          "Place value table: put 4 in the tenths.", "Circling True. Response: “Where does the 4 go?”", tools=[PV("0.15")]),
        N("In this problem we exchange.", "14 + 36 = 50 hundredths. 10 hundredths make 1 tenth, so 50 hundredths = 5 tenths: 0.5.",
          ["Hundredths: 4 + 6 = 10: exchange.", "Tenths: 1 + 3 + 1 = 5.", "0.5."], "Frame: “10 hundredths exchange for 1 tenth.”",
          "Counters: swap 10 hundredth counters for 1 tenth counter.", "Writing 0.410. Response: “10 hundredths make 1 tenth.”", tools=[DG(14, 36)]),
    ],
    "youdo": [
        N("In this problem we add tenths.", "5 + 3 = 8: 0.8.", ["1. Say the fact: 5 + 3 = 8.", "2. Say it in tenths.", "3. Write 0.8."],
          "Frame: “5 tenths + 3 tenths = ___ tenths.”", "Tenth counters.", "Writing 0.08. Response: “Tenths stay tenths.”",
          tell="“Same digits, same place.”", tools=[{"k": "numberline", "from": 0, "to": 1, "step": 0.1}]),
        N("In this problem we add hundredths.", "23 + 41 = 64: 0.64.", ["1. Say the fact.", "2. Say it in hundredths.", "3. Write 0.64."],
          "Frame: “23 hundredths + 41 hundredths = ___ hundredths.”", "Hundred square.", "Writing 6.4. Response: “64 hundredths.”",
          tell="“Use the fact.”", tools=[DG(23, 41)]),
        N("In this problem we subtract hundredths.", "9 − 4 = 5: 0.05.", ["1. 9 − 4 = 5.", "2. Hundredths.", "3. 0.05."],
          "Frame: “9 hundredths − 4 hundredths = ___ hundredths.”", "Hundred square: cross out 4.", "Writing 0.5. Response: “5 hundredths, not 5 tenths.”",
          tell="“Check the place.”", tools=[DG(9)]),
        N("In this problem we subtract on the grid.", "Hundredths: 7 − 5 = 2. Tenths: 6 − 2 = 4. 0.42 (67 − 25 = 42).", ["1. Write 0.67 over 0.25.", "2. Hundredths, then tenths.", "3. 0.42."],
          "Frame: “I know 67 − 25 = 42.”", "Place value table on the grid.", "Writing 0.48 (subtracted the wrong way). Response: “Top number minus bottom number.”",
          tell="“Points line up under points.”", tools=[COL("-", "0.67", "0.25")]),
        N("In this problem we choose the sum.", "0.3 is 3 tenths: 4 + 3 = 7 tenths and 5 hundredths: 0.75.", ["1. 0.3 is 3 tenths.", "2. Tenths: 4 + 3 = 7.", "3. Circle 0.75."],
          "Frame: “0.3 is 3 tenths.”", "Place value table.", "Circling 0.48. Response: “Which column does the 3 go in?”", tell="“Tenths with tenths.”",
          tools=[PV("0.45")]),
        N("In this problem we circle all that make 0.6.", "0.2 + 0.4 = 0.6. 0.25 + 0.35 = 0.60 = 0.6. 0.51 + 0.1 = 0.61. 0.3 + 0.03 = 0.33.",
          ["1. Work out each sum.", "2. Exchange where needed.", "3. Circle the ones equal to 0.6."], "Frame: “___ + ___ = 0.6.”",
          "Hundred square for each.", "Circling 0.3 + 0.03. Response: “0.03 is 3 hundredths.”", tell="“Check every sum.”"),
        N("In this problem we do 2 steps.", "0.75 − 0.2 = 0.55. 0.55 − 0.15 = 0.4.", ["1. 0.75 − 0.2 = 0.55.", "2. 0.55 − 0.15 = 0.40.", "3. 0.4 L."],
          "Frame: “First ___ is left. Then ___ is left.”", "Bar model on the grid.", "Writing 0.73 (took 0.02). Response: “0.2 is 2 tenths.”",
          tell="“Write each step on the grid.”", tools=[COL("-", "0.75", "0.2")], reveals="Solves a 2-step decimal problem."),
        N("In this problem we fix Rashid's mistake.", "0.1 is 1 tenth = 10 hundredths. Take it from the tenths: 0.63 − 0.1 = 0.53.",
          ["1. 0.1 = 1 tenth.", "2. Tenths: 6 − 1 = 5.", "3. 0.53: circle False."], "Frame: “0.1 is 1 tenth, so 0.63 − 0.1 = 0.53.”",
          "Place value counters: take away 1 tenth.", "Circling True. Response: “Is 0.1 a tenth or a hundredth?”", tell="“Check the place of each digit.”",
          reveals="Knows the value of each digit."),
    ],
    "exit": [
        N("In this problem we use a known fact.", "56 + 12 = 68: 0.68.", ["Same digits, same places."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6.8 or 0.068. Note it.", reveals="Uses a known fact to scale down."),
        N("In this problem the places differ.", "0.5 is 5 tenths: 0.62.", ["Tenths: 5 + 1 = 6.", "Hundredths: 2."], "Read the question aloud.", "Read aloud.",
          "Writing 0.17. Note it.", reveals="Lines up place value."),
    ],
})


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = dict(getattr(g, "kw", {}) or {})
            if kw:
                kw.setdefault("tools", s["tools"]); kw["support"] = s
                p["guide"] = gd(**kw)
            else:
                p["guide"] = g + _gd0(support=s)


NLT = lambda marks: {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "marks": marks}
_add_support(L, {
    "prereq": [
        _sup(["Build 0.34 with counters: 3 tenths, 4 hundredths.", "Point to the 3: it is in the tenths column."], ["O | t | h chart: 0, 3, 4. Circle the tenths column."],
             "“The column tells us what the 3 is worth.”", [PV("0.34")]),
        _sup(["Lay 10 hundredths counters.", "Swap them for 1 tenth counter."], ["Hundred grid: 1 column is 10 small squares."], "“10 hundredths make 1 tenth.”", [DG(10)]),
        _sup(["Build 34 and 15 with base 10.", "Join the tens: 4. Join the ones: 9. 49."], ["Number line: 34, jump 10 to 44, jump 5 to 49."],
             "“Tens with tens, ones with ones.”", [{"k": "numberline", "from": 30, "to": 50, "step": 1, "open": True, "jumps": [[34, 44, "+10"], [44, 49, "+5"]]}]),
    ],
    "ido": [
        _sup(["Lay 3 tenth strips, then 4 more.", "Count the tenth strips: 7. 0.7."], ["Tenths number line 0 to 1: jump 0.3, then 0.4."],
             "“3 tenths and 4 tenths make 7 tenths, like 3 and 4 make 7.”", [NLT([0.3, 0.7]), {"k": "fractionbar", "den": 10, "shaded": 7}]),
        _sup(["Cover 34 squares of a hundred grid with blue counters, 15 with yellow.", "Count all: 49 hundredths."], ["Shade 34 and 15 in 2 colors. Count: 49."],
             "“34 hundredths and 15 hundredths make 49 hundredths.”", [DG(34, 15)]),
        _sup(["Build 0.56: 5 tenths, 6 hundredths.", "Take away 1 tenth and 2 hundredths.", "4 tenths and 4 hundredths are left: 0.44."],
             ["O | t | h table: 0.56 above 0.12. Subtract each column."], "“Hundredths from hundredths, tenths from tenths.”", [PV("0.56"), DG(56)]),
    ],
    "wedo": [
        _sup(["Cover 2 squares blue and 6 squares yellow on a hundred grid.", "Count: 8 hundredths."], ["Shade 2 and 6 small squares. 0.08."],
             "“Hundredths stay hundredths.”", [DG(2, 6)]),
        _sup(["Lay 8 tenth strips.", "Take away 3. Count: 5 tenths."], ["Part-whole model: whole 0.8, parts 0.3 and 0.5."],
             "“8 tenths take away 3 tenths is 5 tenths.”", [{"k": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}, NLT([0.3, 0.8])]),
        _sup(["Build 0.15 and 0.4 with counters.", "0.4 is 4 tenths: put them in the tenths column.", "Count: 5 tenths, 5 hundredths: 0.55."],
             ["Hundred grid: shade 15, then 4 more columns (40)."], "“0.4 is 4 tenths, 40 hundredths, not 4 hundredths.”", [DG(15, 40), PV("0.55")]),
        _sup(["Cover 14 and 36 squares: 50 hundredths.", "Swap each 10 hundredths for 1 tenth: 5 tenths."], ["Hundred grid: shade 14 and 36. Count the full columns: 5."],
             "“10 hundredths make 1 tenth. 50 hundredths is 5 tenths.”", [DG(14, 36)]),
    ],
    "youdo": [
        _sup(["Lay 5 tenth strips, then 3 more. Count: 8 tenths."], ["Tenths number line: jump 0.5, then 0.3."], "“5 and 3 make 8, so 5 tenths and 3 tenths make 8 tenths.”", [NLT([0.5, 0.8])]),
        _sup(["Cover 23 and 41 squares in 2 colors.", "Count: 64 hundredths."], ["Shade 23 and 41. Count the columns, then the squares."], "“23 + 41 = 64, so 0.23 + 0.41 = 0.64.”", [DG(23, 41)]),
        _sup(["Cover 9 squares. Take 4 away.", "5 hundredths are left."], ["Shade 9 small squares. Cross out 4."], "“9 − 4 = 5, so 9 hundredths − 4 hundredths = 5 hundredths.”", [DG(9)]),
        _sup(["Build 0.67 with counters.", "Take away 2 tenths and 5 hundredths: 0.42."], ["O | t | h table: 0.67 above 0.25. Subtract each column."],
             "“67 − 25 = 42, so 0.67 − 0.25 = 0.42.”", [PV("0.67"), DG(67)]),
        _sup(["Build 0.45. Add 3 tenth counters to the tenths column.", "7 tenths, 5 hundredths: 0.75."], ["Hundred grid: shade 45, then 3 more columns."],
             "“0.3 is 3 tenths. Tenths with tenths.”", [DG(45, 30), PV("0.45")]),
        _sup(["Make each sum with counters.", "Which ones make 6 tenths and 0 hundredths?"], ["Hundred grid for each: shade both parts. Which make 60 squares?"],
             "“0.6 is 60 hundredths. Check all 4.”", [DG(20, 40), DG(25, 35)]),
        _sup(["Cover 75 squares: the juice.", "Take away 2 columns (0.2): 55.", "Take away 15 squares: 40, that is 0.4."],
             ["Bar model: whole 0.75, parts 0.2, 0.15 and ?."], "“Take away one drink, then the other.”",
             [DG(75), {"k": "barmodel", "mode": "partwhole", "whole": 0.75, "parts": [0.2, 0.15, "?"], "unit": "L", "answer": 0.4}]),
        _sup(["Build 0.63.", "Take away 1 tenth counter: 5 tenths, 3 hundredths: 0.53."], ["Hundred grid: shade 63, cross out 1 column (10)."],
             "“0.1 is 1 tenth, 10 hundredths. Rashid took 1 hundredth.”", [PV("0.63"), DG(63)]),
    ],
    "exit": [
        _sup(["Cover 56 and 12 squares in 2 colors.", "Count: 68 hundredths."], ["Shade 56 and 12. Count: 68."], "“56 + 12 = 68, so 0.56 + 0.12 = 0.68.”", [DG(56, 12)]),
        _sup(["Build 0.12. Add 5 tenth counters to the tenths column.", "6 tenths, 2 hundredths: 0.62."], ["Hundred grid: shade 12, then 5 more columns."],
             "“0.5 is 5 tenths. Tenths with tenths.”", [DG(12, 50), PV("0.62")]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 8 × 7.", steps=["Think 8 groups of 7.", "5 sevens are 35. 3 sevens are 21.", "35 + 21 = 56."],
       point="8 × 7 is 8 groups of 7: 35 + 21 = 56.", ell="Frame: “8 groups of 7 is 56.”",
       tier2="Read down the 7 column of the multiplication chart to row 8.", watch="Writing 54 or 63. Response: “5 sevens and 3 sevens.”",
       tools=[{"k": "multchart", "col": 7, "hit": [8, 7]}],
       support=_sup(["Make 8 rows of 7 counters.", "Count 5 rows: 35. Then 3 rows: 21. 56."], ["Draw an 8 by 7 array. Split it after 5 rows."],
                    "“5 sevens and 3 sevens.”", [{"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}])),
    gd(intro="In this box we round 346 to the nearest 10.", steps=["Name the tens: 340 and 350.", "Halfway is 345.", "346 is after halfway: 350."],
       point="346 is between 340 and 350 and past halfway, so it is closer to 350.", ell="Frame: “346 is closer to 350.”",
       tier2="Count the jumps: 6 back to 340, 4 on to 350.", watch="Writing 340. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [345, 346]}],
       support=_sup(["Build 346: 3 hundreds, 4 tens, 6 ones.", "4 more ones make 350. 6 ones back make 340.", "4 is fewer: 350."], ["Number line 340 to 350. Mark 345 and 346."],
                    "“After halfway, so it rounds to the next ten.”", [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [345, 346]}])),
    gd(intro="In this box we find the perimeter of a rectangle.", steps=["The sides are 8, 5, 8 and 5 cm.", "8 + 5 + 8 + 5 = 26.", "Write 26 cm."],
       point="Perimeter is the distance all the way around: 2 long sides and 2 short sides, 26 cm.", ell="Frame: “The perimeter is 26 cm.”",
       tier2="Draw it on squared paper and count around the edge.", watch="Writing 13 (2 sides) or 40 (the area). Response: “Go all the way around: 4 sides.”",
       tools=[{"k": "grid", "cols": 10, "rows": 7}],
       support=_sup(["Make the rectangle with straws: 2 of 8 cm, 2 of 5 cm.", "Lay them end to end on a ruler: 26 cm."], ["Draw it on cm squared paper. Label all 4 sides. Add them."],
                    "“Perimeter is all the way around.”", [{"k": "grid", "cols": 10, "rows": 7}, {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 26}])),
    gd(intro="In this box we add 456 + 378.", steps=["Ones: 6 + 8 = 14. Write 4, regroup 1 ten.", "Tens: 5 + 7 + 1 = 13. Write 3, regroup 1 hundred.", "Hundreds: 4 + 3 + 1 = 8. Write 834."],
       point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange twice.", ell="Frame: “10 ones make 1 ten.”",
       tier2="Base 10 on a place value chart.", watch="Writing 7,214. Response: “Can a column hold 14?”",
       tools=[{"k": "column", "op": "+", "a": 456, "b": 378}],
       support=_sup(["Build 456 and 378 with base 10.", "Join the ones: 14, swap 10 for a ten. Join the tens: 13, swap 10 for a hundred.", "Count: 834."],
                    ["Column method on grid paper with the regrouped 1s written small."], "“A column of 10 or more: regroup.”",
                    [{"k": "column", "op": "+", "a": 456, "b": 378}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [8, 7]}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 7}],
        [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [345, 346]}, {"k": "pvchart", "digits": 345}],
        [{"k": "grid", "cols": 10, "rows": 7}, {"k": "array", "rows": 7, "cols": 10, "showTotal": True}, {"k": "areatiles", "cols": 10, "rows": 7}],
        [{"k": "column", "op": "+", "a": 456, "b": 378}, {"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "digits": "456"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "decimalgrid", "shaded": 34}, {"k": "zoomline", "n": "0.34", "from": 0, "to": 1, "levels": 2}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 10, "shaded2": 0}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.1", "+0.1"], ["0.1", "0.1", "+0"]]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}],
        [{"k": "column", "op": "+", "a": 34, "b": 15}, {"k": "numberline", "from": 30, "to": 50, "step": 1, "open": True, "jumps": [[34, 44, "+10"], [44, 49, "+5"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 15], "answer": 49}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}, {"k": "partwhole", "whole": "?", "parts": [3, 4], "answer": 7}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 34, "shaded2": 15}, {"k": "numberline", "from": 34, "to": 49, "open": True, "jumps": [[34, 49, "+15"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [34, 15], "answer": 49}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "decimalgrid", "grid": 100, "shaded": 56, "shaded2": 0}, {"k": "numberline", "from": 44, "to": 56, "open": True, "jumps": [[56, 44, "−12"]]}],
    ],
    "wedo": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 2, "shaded2": 6}, {"k": "numberline", "from": 2, "to": 8, "open": True, "jumps": [[2, 8, "+6"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2, 6], "answer": 8}],
        [{"k": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "marks": [0.3, 0.8]}, {"k": "barmodel", "mode": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.15"}, {"k": "decimalgrid", "grid": 100, "shaded": 15, "shaded2": 40}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.15", "+0.15"], ["0.15", "0.55", "+0.4"]]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 14, "shaded2": 36}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.14", "+0.14"], ["0.14", "0.5", "+0.36"]]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.5"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}, {"k": "partwhole", "whole": "?", "parts": [5, 3], "answer": 8}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 23, "shaded2": 41}, {"k": "numberline", "from": 23, "to": 64, "open": True, "jumps": [[23, 64, "+41"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [23, 41], "answer": 64}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 9, "shaded2": 0}, {"k": "numberline", "from": 5, "to": 9, "open": True, "jumps": [[9, 5, "−4"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 9, "parts": [4, "?"], "answer": 5}],
        [{"k": "column", "op": "-", "a": "0.67", "b": "0.25"}, {"k": "decimalgrid", "grid": 100, "shaded": 67, "shaded2": 0}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.67", "+0.67"], ["0.67", "0.67", "+0"]]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45, "shaded2": 30}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.45", "+0.45"], ["0.45", "0.75", "+0.3"]]}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 20, "shaded2": 40}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.2", "+0.2"], ["0.2", "0.6", "+0.4"]]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}],
        [{"k": "column", "op": "-", "a": "0.75", "b": "0.2"}, {"k": "decimalgrid", "grid": 100, "shaded": 75, "shaded2": 0}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.75", "+0.75"], ["0.75", "0.75", "+0"]]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}, {"k": "decimalgrid", "grid": 100, "shaded": 63, "shaded2": 0}, {"k": "numberline", "from": 62, "to": 63, "open": True, "jumps": [[63, 62, "−1"]]}],
    ],
    "exit": [
        [{"k": "decimalgrid", "grid": 100, "shaded": 56, "shaded2": 12}, {"k": "numberline", "from": 56, "to": 68, "open": True, "jumps": [[56, 68, "+12"]]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [56, 12], "answer": 68}],
        [{"k": "decimalgrid", "grid": 100, "shaded": 12, "shaded2": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "all", "jumps": [[0, "0.12", "+0.12"], ["0.12", "0.62", "+0.5"]]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}, {"k": "array", "rows": 8, "cols": 7, "split": 5, "showTotal": True}),
        ({"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [345, 346]}, {"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "all", "marks": [345, 346]}),
        ({"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 26}, {"k": "grid", "cols": 10, "rows": 7}),
        ([{"k": "base10", "a": 456, "b": 378, "op": "+"}, {"k": "pvchart", "digits": "456"}], {"k": "column", "op": "+", "a": 456, "b": 378}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.34"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.1"}, {"k": "decimalgrid", "grid": 100, "shaded": 10, "shaded2": 0}),
        ([{"k": "base10", "a": 34, "b": 15, "op": "+"}, {"k": "pvchart", "digits": "34"}], {"k": "numberline", "from": 30, "to": 50, "step": 1, "open": True, "jumps": [[34, 44, "+10"], [44, 49, "+5"]]}),
    ],
    "ido": [
        ([{"k": "fractionstrips", "dens": [1, 10], "shade": {"10": 7}}, {"k": "fractionbar", "den": 10, "shaded": 7}], {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "marks": [0.3, 0.7]}),
        ({"k": "pvchart", "digits": "34"}, {"k": "decimalgrid", "grid": 100, "shaded": 34, "shaded2": 15}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.56"}, {"k": "column", "op": "-", "a": "56", "b": "12"}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 2, "shaded2": 6}, {"k": "decimalgrid", "grid": 100, "shaded": 2, "shaded2": 6}),
        ({"k": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}, {"k": "partwhole", "whole": 0.8, "parts": [0.3, "?"]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.55"}, {"k": "decimalgrid", "grid": 100, "shaded": 15, "shaded2": 40}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 14, "shaded2": 36}, {"k": "decimalgrid", "grid": 100, "shaded": 14, "shaded2": 36}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "marks": [0.5, 0.8]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "all", "marks": [0.5, 0.8]}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 23, "shaded2": 41}, {"k": "decimalgrid", "grid": 100, "shaded": 23, "shaded2": 41}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 9, "shaded2": 0}, {"k": "decimalgrid", "grid": 100, "shaded": 9, "shaded2": 0}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.67"}, {"k": "column", "op": "-", "a": "0.67", "b": "0.25"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.45"}, {"k": "decimalgrid", "grid": 100, "shaded": 45, "shaded2": 30}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.6"}, {"k": "decimalgrid", "grid": 100, "shaded": 20, "shaded2": 40}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 75, "shaded2": 0}, {"k": "barmodel", "mode": "partwhole", "whole": 0.75, "parts": [0.2, 0.15, "?"], "unit": "L", "answer": 0.4}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.63"}, {"k": "decimalgrid", "grid": 100, "shaded": 63, "shaded2": 0}),
    ],
    "exit": [
        ({"k": "decimalgrid", "grid": 100, "shaded": 56, "shaded2": 12}, {"k": "column", "op": "+", "a": "56", "b": "12"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}, {"k": "decimalgrid", "grid": 100, "shaded": 12, "shaded2": 50}),
    ],
})
# ---- end best tools ----
