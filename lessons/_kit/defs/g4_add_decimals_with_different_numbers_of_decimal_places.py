"""Grade 4 · Add decimals with different numbers of decimal places.
Sources: WRM Y5 Summer Block 3 (Decimals) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Line up the decimal points, write a placeholder 0 in an empty place (2.5 = 2.50: the
same value), then add from the smallest place and exchange at 10, as with the same number of decimal places. Biggest
error: lining up the last digits on the right (Faisal). Pictures are our own: place value column charts with the points
lined up and placeholder zeros in orange; Rania's working lined up on the right. Test formats: column addition, multiple
choice, True / False with "Explain", missing digits, multi-step problems with their own working grid. Year build yb68."""
from defs._yb68_dec import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, choices, cq, col,
                            wrong_cols, PVC, PVC3, PVT)

WARM4 = [
    calc("7 × 8 =", "56", "Multiplication facts", "fluency"),
    calc("1.2 − 0.5 =", "0.7", "Subtract decimals across 1", "last week"),
    Wm(wq("Round 12.5 to the nearest whole number.") + fr("{B}"), "13", "Round 12.5 to the nearest whole number.", "Rounding decimals", "last month"),
    Wm(wq("A square has sides of 9 cm. Find the perimeter.") + fr("{B} cm"), "36 cm", "A square has sides of 9 cm. Find the perimeter.",
       "Perimeter", "last term"),
]

L = dict(
    id="G4_Add_decimals_with_different_numbers_of_decimal_places", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "grid", "decimalgrid"],
    grade="Grade 4",
    title="Add decimals with different numbers of decimal places",
    ican="I can add decimals with different numbers of decimal places. I line up the decimal points.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 6",
    prereq=[
        dict(q=wq("Is 2.5 the same as 2.50? Circle it.") + f'<p class="frame">{pick("Yes", "No")}</p>', a="Yes", slide="Is 2.5 the same as 2.50?"),
        calc("3.51 + 1.36 =", "4.87", "Add decimals", "check"),
        dict(q=wq("How many ones do 10 tenths make?") + fr("{B}"), a="1 one", slide="10 tenths make how many ones?"),
    ],
    intro=dict(
        vocab=[("decimal point", "the dot between the ones and the tenths"), ("placeholder", "a 0 that holds an empty place: 2.5 = 2.50"),
               ("exchange", "swap 10 for 1 of the next place")],
        svg=col("2.5", "3.16", "5.66", pad=True),
        rule="Line up the decimal points. 2.5 has no hundredths: write a placeholder 0, 2.5 = 2.50. Then add from the smallest place.",
        stem="___ is the same as ___. ___ hundredths add ___ hundredths is equal to ___ hundredths.",
    ),
    ido=[
        dict(prompt="Add. Line up the decimal points.", svg=col("1.4", "2.53", pad=True), work=fr("1.4 + 2.53 = {B}"), a="3.93",
             notes="1.4 = 1.40. Hundredths: 0 + 3 = 3. Tenths: 4 + 5 = 9. Ones: 1 + 2 = 3. 3.93."),
        dict(prompt="Add. Write a placeholder 0.", svg=col("1.6", "5.32", pad=True), work=fr("1.6 + 5.32 = {B}"), a="6.92",
             notes="1.6 = 1.60. 0 + 2 = 2 hundredths. 6 + 3 = 9 tenths. 1 + 5 = 6 ones. 6.92."),
        dict(prompt="Add. Exchange when a place has 10 or more.", svg=col("8.95", "4.1", span=(1, -2), pad=True), work=fr("8.95 + 4.1 = {B}"), a="13.05",
             notes="4.1 = 4.10. 5 + 0 = 5 hundredths. 9 + 1 = 10 tenths: write 0, exchange 1 one. 8 + 4 + 1 = 13. 13.05."),
    ],
    wedo=[
        dict(prompt="Add. Line up the decimal points.", svg=col("3.02", "1.6"), work=fr("3.02 + 1.6 = {B}"), a="4.62"),
        dict(prompt="Rania adds 13.8 + 1.95 like this. Circle True or False. Explain.", svg=wrong_cols(["13.8", "1.95"], "3.33"),
             work=TF + fr("13.8 + 1.95 = {B}"), a="False. Rania lined up the last digits. Points under points: 13.80 + 1.95 = 15.75."),
        dict(prompt="Add. Write a placeholder 0.", svg=col("14.82", "3.7", span=(1, -2)), work=fr("14.82 + 3.7 = {B}"), a="18.52"),
        dict(prompt="Find 2.5 + 3.16. Circle the answer.", work=mc(["5.66", "3.41", "5.21", "2.816"]), a="a) 5.66"),
    ],
    youdo=[
        dict(stars=1, prompt="Add. Line up the decimal points.", svg=col("2.4", "3.45", pad=True), work=fr("2.4 + 3.45 = {B}"), a="5.85"),
        dict(stars=1, prompt="Add. Write a placeholder 0.", svg=col("4.7", "2.15"), work=fr("4.7 + 2.15 = {B}"), a="6.85"),
        dict(stars=1, prompt="Add. Write a placeholder 0.", svg=col("6.15", "13.8", span=(1, -2)), work=fr("6.15 + 13.8 = {B}"), a="19.95"),
        cq("Use the column method.", "0.591 + 1.73 =", "2.321", stars=2),
        cq("Use the column method.", "3.2 + 1.84 + 0.931 =", "5.971", stars=2),
        dict(stars=2, prompt="A bus drives 72.5 km. Then it drives 103.64 km. Find the total distance.", work=fr("{B} km"), a="176.14 km", multistep=True),
        dict(stars=3, prompt="Here are 4 number cards: 3.8, 4.19, 0.72, 11.46. Add 2 cards to make the greatest total.",
             work=frs("{B} + {B}", "= {B}"), a="11.46 + 4.19 = 15.65", multistep=True),
        dict(stars=3, wide=True, prompt="Find the missing digits.", work=frs("{S}4.3 + 1{S}.37", "= 39.67"), a="24.3 + 15.37 = 39.67 (2 and 5)", multistep=True),
    ],
    exit=[
        dict(prompt="Add. Use the column method.", svg=col("2.36", "1.9"), work=fr("2.36 + 1.9 = {B}"), a="4.26"),
        dict(prompt="Add. Use the column method.", svg=col("0.59", "11.9", span=(1, -2)), work=fr("0.59 + 11.9 = {B}"), a="12.49"),
    ],
)
L["student_intro"] = "In this lesson we will add decimals with different numbers of decimal places. We line up the points and write a placeholder 0."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a number line from 0 to 2 for box 2, a number line from 12 to 13 for box 3 and squared paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 6 · Add decimals with different numbers of decimal places"
L["guide_url"] = "https://drive.google.com/file/d/18UXkIyHM6l24sgu3mOMwmMTTkU7zpRlX/view"
L["guide"] = guide(
    one="To add decimals with different numbers of decimal places we line up the decimal points, write a placeholder 0 in the empty place, then add from the smallest place: “___ hundredths add ___ hundredths is equal to ___ hundredths.”",
    dnm="Line up the points, never the last digits. 2.5 = 2.50: the placeholder 0 does not change the value; it keeps the places in line.",
    model="Place value chart (ones, tenths, hundredths) with counters beside the column method; the placeholder 0 in orange.",
    avoid="Lining up on the right like whole numbers; adding digits from different places.",
    strands=["multiplication facts (fluency)", "subtract decimals across 1 (last week)", "rounding decimals (last month)", "perimeter (last term)"],
    checks=["2.5 = 2.50.", "3.51 + 1.36 = 4.87.", "10 tenths = 1 one."],
    gate="if students line up on the right, stop. Model 1.54 + 2.1: say “2.1 = 2.10”, write the 0 in the chart, then add.",
    vocab=[("decimal point", "the dot between the ones and the tenths"), ("placeholder", "a 0 that holds an empty place: 2.5 = 2.50"),
           ("exchange", "swap 10 for 1 of the next place")],
    words=["“Line up the decimal points.”", "“Fill the empty place with a 0. Say 2.5 as 2.50.”", "“Which place has the smallest value? Start there.”",
           "“Is it 10 or more? Do we exchange?”"],
    routine="Line up the points. Write the placeholder 0. Add from the smallest place. 10 or more? Exchange. Drop the point down. Check.",
    route=["Line up the decimal points.", "Fill the empty place with 0: 1.4 = 1.40.", "Build both numbers with counters.",
           "Add from the smallest place; exchange at 10.", "Bring the point straight down.", "Only then: Rania's mistake, cards, missing digits."],
    ido_watch=["<b>Lines up the last digits:</b> “Points under points. Where is the tenths place?”",
               "<b>Thinks 2.50 is bigger than 2.5:</b> “0 hundredths add nothing. Show both on the chart.”"],
    talk="Partner A lines up the points and writes the placeholder 0. Partner B adds and says each place. Swap.",
    wedo_watch=["<b>Agrees with Rania:</b> “Where is the point in each row? Are they in 1 column?”", "<b>Circles 3.41:</b> “That lines up 25 and 316. Line up the points.”"],
    stuck="Give a place value chart and counters. Build both numbers, write the 0 in the empty place, put the counters together and exchange.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Column problems are on grid paper: 1 digit in each square.",
    skip="Protect: line up the points, placeholder 0, add, exchange. Leave 3 numbers (★★ 5), the cards and the missing digits (★★★) until 2 numbers are secure.",
    exits=["4.26 (placeholder, no exchange).", "12.49 (placeholder, exchange across tenths)."],
    show="Show Rania's 13.8 + 1.95 lined up on the right. “What has Rania done wrong? Line it up and add.” 15.75.",
    stems="“I write a 0 as a placeholder.” “2.5 is the same as 2.50.” “10 tenths make 1 one, so I exchange.”",
    support="Place value chart and counters, squared paper, highlighters for the point column, a cover-up card.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: decimal point, placeholder and exchange.",
                      point="2.5 and 3.16 have different numbers of decimal places. 2.5 has 0 hundredths, so we write a placeholder 0: 2.50. Now each place lines up and we add as before.",
                      ell="Point to the empty hundredths place and say “placeholder 0”. Students echo: “2.5 is the same as 2.50.”",
                      student="“2.5 is the same as 2.50. 0 hundredths add 6 hundredths is equal to 6 hundredths.” Choral, partner, alone.",
                      tier2="Build 2.5 with counters: there are no hundredth counters. Write 0 in that place, then add 3.16.",
                      watch="Students who line up the 5 and the 6. Response: “Points under points. The 5 is tenths.”")

attach(L, {
    "prereq": [
        N("In this problem we find equal decimals.", "2.50 is 2 ones, 5 tenths and 0 hundredths: the same as 2.5.", ["Build 2.5.", "Build 2.50.", "Same counters: Yes."],
          "Frame: “2.5 is the same as 2.50.”", "Hundred squares: shade 2.5 and 2.50; they match.", "Saying 2.50 is bigger. Response: “0 hundredths add nothing.”",
          tools=[PVC(2.5)]),
        N("In this problem we add decimals with the same places.", "1 + 6 = 7 hundredths, 5 + 3 = 8 tenths, 3 + 1 = 4 ones: 4.87.", ["Line up the points.", "Add each place."],
          "Frame: “___ hundredths + ___ hundredths = ___.”", "Counters in the chart.", "Mixing places. Response: “Hundredths with hundredths.”", tools=[PVC(3.51)]),
        N("In this problem we exchange tenths.", "10 tenths fill 1 whole: 10 tenths = 1 one.", ["Count 10 tenths.", "They make 1 one."],
          "Frame: “10 tenths = 1 one.”", "Hundred square: 10 columns fill it.", "Writing 10. Response: “How many wholes?”", tools=[{"k": "decimalgrid", "shaded": 100}]),
    ],
    "ido": [
        N("In this problem we add with a placeholder.", "1.4 has no hundredths: 1.4 = 1.40. Then 0 + 3 = 3, 4 + 5 = 9, 1 + 2 = 3: 3.93.",
          ["Line up the points.", "Write 0: 1.40.", "Add from the hundredths."], "Frame: “1.4 is the same as 1.40.”",
          "Counters: 1.4 has no hundredth counters.", "Lining up 4 under 3 (3 digits on the right). Response: “Points under points.”",
          say="“Fill the empty place with a 0.”", tools=[PVC(1.4)]),
        N("In this problem we write the placeholder ourselves.", "1.6 = 1.60. 0 + 2 = 2 hundredths, 6 + 3 = 9 tenths, 1 + 5 = 6 ones: 6.92.",
          ["Points under points.", "Write the 0.", "Add each place."], "Frame: “0 hundredths add 2 hundredths is equal to 2 hundredths.”",
          "Color the point column.", "Writing 5.48 (1.6 under 5.32 on the right). Response: “Where is the point?”", tools=[PVC(5.32)]),
        N("In this problem we exchange tenths.", "4.1 = 4.10. 5 hundredths. 9 + 1 = 10 tenths = 1 one and 0 tenths. 8 + 4 + 1 = 13. 13.05.",
          ["Write 4.10.", "Tenths: 10, write 0, exchange.", "Ones: 13."], "Frame: “10 tenths make 1 one, so I exchange.”",
          "Counters: swap 10 tenths for 1 one.", "Writing 12.105 or 12.5. Response: “1 digit in each place. Exchange.”", tools=[PVT(8.95)]),
    ],
    "wedo": [
        N("In this problem we add with a placeholder.", "1.6 = 1.60. 2 + 0 = 2, 0 + 6 = 6, 3 + 1 = 4: 4.62.", ["Line up the points.", "Write 0.", "Add."],
          "Frame: “1.6 is the same as 1.60.”", "Counters in the chart.", "Writing 3.18 (1.6 lined up on the right). Response: “Points under points.”", tools=[PVC(3.02)]),
        N("In this problem we spot Rania's mistake.", "Rania lined up the last digits, so tenths went under hundredths. Points under points: 13.80 + 1.95 = 15.75.",
          ["Look at the points: not in 1 column.", "Circle False.", "Line up and add: 15.75."], "Frame: “Rania lined up the ___, not the points.”",
          "Highlight each point. Are they in 1 column?", "Circling True. Response: “Is the 8 in the same place as the 9?”", tools=[PVT(13.8)]),
        N("In this problem we add with a placeholder.", "14.82 + 3.70: 2 hundredths, 8 + 7 = 15 tenths, exchange; 4 + 3 + 1 = 8, 1 ten. 18.52.",
          ["Points in 1 column.", "Write 3.70.", "Add and exchange."], "Frame: “3.7 is the same as 3.70.”",
          "Counters in the chart; write the 0 first.", "Writing 15.19 (3.7 under 82). Response: “Line up the points.”", tools=[PVT(14.82)]),
        N("In this problem we choose the right answer.", "2.50 + 3.16 = 5.66. 3.41 comes from lining up on the right.", ["Write 2.50.", "Add: 5.66.", "Circle a)."],
          "Frame: “2.5 + 3.16 = ___.”", "Counters in the chart.", "Circling 3.41. Response: “That puts 5 tenths under 6 hundredths.”", tools=[PVC(2.5)]),
    ],
    "youdo": [
        N("In this problem we add with a placeholder.", "2.4 = 2.40. 0 + 5 = 5, 4 + 4 = 8, 2 + 3 = 5: 5.85.", ["Points under points.", "Add from the hundredths."],
          "Frame: “2.4 is the same as 2.40.”", "Counters in the chart.", "Writing 3.69. Response: “Points under points.”",
          tell="“Look for the orange 0. It holds the place.”", tools=[PVC(2.4)]),
        N("In this problem we write the placeholder.", "4.7 = 4.70. 0 + 5 = 5, 7 + 1 = 8, 4 + 2 = 6: 6.85.", ["Write 0 after 4.7.", "Add each place."],
          "Frame: “4.7 is the same as 4.70.”", "Point to the empty place first.", "Writing 2.62. Response: “Line up the points.”",
          tell="“Fill the empty place with 0.”", tools=[PVC(4.7)]),
        N("In this problem we add into the tens.", "13.8 = 13.80. 5 + 0 = 5, 1 + 8 = 9, 6 + 3 = 9, 1 ten: 19.95.", ["Write 13.80.", "Add each place.", "Do not forget the ten."],
          "Frame: “13.8 is the same as 13.80.”", "Counters in the chart.", "Writing 7.53. Response: “Points under points.”",
          tell="“Write a 0 in the empty place.”", tools=[PVT(13.8)]),
        N("In this problem we add thousandths.", "1.73 = 1.730. 1 + 0 = 1, 9 + 3 = 12, exchange; 5 + 7 + 1 = 13, exchange; 0 + 1 + 1 = 2. 2.321.",
          ["Write 1.730.", "Thousandths first.", "Exchange twice."], "Frame: “1.73 is the same as 1.730.”",
          "Place value chart with thousandths.", "Writing 7.64 or 2.3211. Response: “Points in 1 column.”",
          tell="“The bigger number is not the one with more digits.”", tools=[PVC3(0.591)]),
        N("In this problem we add 3 numbers.", "3.200 + 1.840 + 0.931: 1 thousandth, 7 hundredths, 19 tenths: write 9, exchange; 3 + 1 + 0 + 1 = 5 ones. 5.971.",
          ["Write 0s: 3.200 and 1.840.", "Add each place.", "Exchange at 10."], "Frame: “I write placeholders so all 3 line up.”",
          "Add 2 numbers first, then the third.", "Lining up on the right. Response: “Points under points.”",
          tell="“All 3 points in 1 column.”", tools=[PVC3(3.2)]),
        N("In this problem we add 2 distances.", "72.5 + 103.64: 72.50 + 103.64 = 176.14 km.", ["Write 72.50.", "Points in 1 column.", "Add: 176.14 km."],
          "Frame: “The bus drives ___ km.”", "1 digit in each grid square; tens and hundreds too.", "Writing 110.89 (lined up on the right). Response: “Line up the points.”",
          tell="“Write the unit: km.”", tools=[{"k": "column", "op": "+", "a": "103.64", "b": "72.5"}]),
        N("In this problem we make the greatest total.", "The 2 greatest numbers give the greatest total: 11.46 and 4.19. 11.46 + 4.19 = 15.65.",
          ["Order the cards: 11.46 is greatest, then 4.19.", "Add them in columns.", "15.65."], "Frame: “The 2 greatest numbers are ___ and ___.”",
          "Put the 4 cards on a number line from 0 to 12.", "Choosing 0.72 because it has more digits. Response: “Look at the ones first.”",
          tell="“Step 1: find the 2 greatest. Step 2: add.”"),
        N("In this problem we find missing digits.", "Hundredths: 7. Tenths: 3 + 3 = 6. Ones: 4 + ? = 9, so 5. Tens: ? + 1 = 3, so 2. 24.3 + 15.37 = 39.67.",
          ["Line up the points.", "Work one place at a time.", "Check: 24.30 + 15.37 = 39.67."], "Frame: “___ + ___ = 9, so the digit is ___.”",
          "Write both numbers in a place value chart with empty boxes.", "Writing 3 for the ones (adds, does not find the missing part). Response: “4 + what = 9?”",
          tell="“Work 1 place at a time. Check by adding.”"),
    ],
    "exit": [
        N("In this problem we add with a placeholder.", "1.9 = 1.90. 6, 3 + 9 = 12 exchange, 2 + 1 + 1 = 4: 4.26.", ["Write 1.90.", "Add."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 2.55 (lined up on the right). Note it.", reveals="Placeholder and lining up."),
        N("In this problem we add with an exchange.", "11.90 + 0.59: 9, 5 + 9 = 14 exchange, 0 + 1 + 1 = 2, 1 ten: 12.49.", ["Write 11.90.", "Add and exchange."],
          "Read the question aloud.", "Read aloud.", "Writing 1.78 or 11.149. Note it.", reveals="Placeholder and exchange across tenths."),
    ],
})


# ---- 26 Nov (QA qw5): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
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


CA = lambda a, b: {"k": "column", "op": "+", "a": a, "b": b}


def _s(a, b, ans, pvt=False):
    """support card for a column addition a + b with a placeholder 0 (counters on a chart, then a chart drawing)."""
    pv = PVT if pvt else PVC
    return _sup([f"Build {a} and {b} with counters on a place value chart, one under the other.",
                 "Points in 1 column. An empty place has 0 counters: write a 0 there.",
                 "Put the counters together, smallest place first. 10 in a place? Swap for 1 in the next place.", f"Read {ans}."],
                [f"Draw a chart with columns and the point line. Write {a} and {b} in it.", "Write the placeholder 0 in the empty place.",
                 "Add each column. Bring the point down."],
                "“Tenths with tenths, hundredths with hundredths. The 0 holds the empty place.”", [CA(a, b), pv(a), pv(b)])


_add_support(L, {
    "prereq": [
        _sup(["Shade 2.5 on a hundred square pair: 2 whole squares and 5 columns.", "Shade 2.50: 2 wholes and 50 small squares.", "The same amount is shaded."],
             ["Draw 2.5 and 2.50 in a chart. The 0 hundredths adds nothing."], "“0 hundredths is nothing more. Same value.”",
             [PVC("2.5"), PVC("2.50"), {"k": "decimalgrid", "shaded": 50}]),
        _s("3.51", "1.36", "4.87"),
        _sup(["Put 10 tenth strips on a 1 whole square.", "They cover it: 10 tenths = 1 one."], ["Shade a hundred square column by column: 10 columns fill it."],
             "“10 tenths make 1 whole one.”", [{"k": "decimalgrid", "grid": 10, "shaded": 10}]),
    ],
    "ido": [_s("1.4", "2.53", "3.93"), _s("1.6", "5.32", "6.92"), _s("8.95", "4.1", "13.05", True)],
    "wedo": [
        _s("3.02", "1.6", "4.62"),
        _sup(["Build 13.8 and 1.95 on a T O t h chart, points in 1 column.", "Put the counters together and exchange: 15.75.",
              "Rania's way puts 8 tenths with 5 hundredths: different places."],
             ["Draw Rania's columns. Circle the 2 points: not in 1 column.", "Draw it again with points under points."],
             "“We add tenths to tenths. Line up the points, not the last digits.”", [CA("13.8", "1.95"), PVT("13.8"), PVT("1.95")]),
        _s("14.82", "3.7", "18.52", True),
        _s("2.5", "3.16", "5.66"),
    ],
    "youdo": [
        _s("2.4", "3.45", "5.85"), _s("4.7", "2.15", "6.85"), _s("13.8", "6.15", "19.95", True),
        _sup(["Build 0.591 and 1.73 on a chart to thousandths.", "1.73 has no thousandths: write 0. 1.730.", "Add, exchange 12 hundredths and 13 tenths.", "Read 2.321."],
             ["Chart O . t h th. Write 0.591 over 1.730.", "Add from the thousandths."], "“1.73 is the same as 1.730.”", [CA("1.73", "0.591"), PVC3("0.591"), PVC3("1.73")]),
        _sup(["Build 3.2 + 1.84 first: 5.04.", "Then add 0.931: 5.971.", "Write the 0s: 3.200 and 1.840."],
             ["Chart O . t h th with all 3 numbers, points in 1 column.", "Add each column; 19 tenths: exchange."], "“All 3 points in 1 column.”",
             [CA("3.2", "1.84"), CA("5.04", "0.931"), PVC3("3.2")]),
        _sup(["Build 72.5 and 103.64 on a H T O t h chart.", "Write 72.50. Add each place. Exchange 10 ones.", "Read 176.14 km."],
             ["Bar model: 72.5 km and 103.64 km make the total.", "Column addition on squared paper."], "“Total distance: we add the 2 parts.”",
             [CA("103.64", "72.5"), {"k": "barmodel", "mode": "partwhole", "parts": [72.5, 103.64], "whole": "?", "unit": "km", "answer": 176.14}]),
        _sup(["Put the 4 cards on a number line 0 to 12.", "The 2 cards furthest right are the greatest: 11.46 and 4.19.", "Add them: 15.65."],
             ["Number line 0 to 12: mark 0.72, 3.8, 4.19, 11.46.", "Column add 11.46 + 4.19."], "“Compare the ones first. More digits is not bigger.”",
             [{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [0.72, 3.8, 4.19, 11.46]}, CA("11.46", "4.19")]),
        _sup(["Build 39.67 with counters on a T O t h chart.", "Build 15.37 below it (try 5 in the ones).", "Find what is left: 24.3."],
             ["Chart with the 2 numbers and empty boxes.", "One place at a time: 4 + ? = 9; ? + 1 = 3."], "“Find the missing part in each place.”",
             [{"k": "column", "op": "-", "a": "39.67", "b": "15.37"}, PVT("39.67")]),
    ],
    "exit": [_s("2.36", "1.9", "4.26"), _s("11.9", "0.59", "12.49", True)],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 × 8.", steps=["Find 7 × 4 = 28.", "Double it: 56.", "Write 56."],
       point="8 is 2 fours, so 7 × 8 is double 7 × 4: 28 + 28 = 56.", ell="Frame: “7 groups of 8 is 56.”",
       tier2="Multiplication chart: row 7, column 8.", watch="Writing 54 or 63. Response: “Double 28.”",
       tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}],
       support=_sup(["Make 7 rows of 8 counters.", "Split each row into 4 and 4: 28 and 28.", "28 + 28 = 56."], ["Draw a 7 by 8 array split down the middle."],
                    "“7 eights is double 7 fours.”", [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    gd(intro="In this box we subtract 1.2 − 0.5.", steps=["Take 0.2 to get to 1.", "Take 0.3 more: 0.7.", "Write 0.7."],
       point="We subtract down to 1, then the rest: 0.5 is 0.2 and 0.3.", ell="Frame: “1.2 − 0.2 = 1, 1 − 0.3 = 0.7.”",
       tier2="Ten frames of tenth counters.", watch="Writing 0.3 or 1.7. Response: “Take away 0.5 in all.”",
       tools=[{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "jumps": [[1.2, 1], [1, 0.7]]}],
       support=_sup(["Make 1.2: a full frame and 2 tenths.", "Take 2 tenths, then 3 from the frame.", "7 tenths left: 0.7."], ["Number line: 1.2 back to 1, back to 0.7."],
                    "“Down to 1, then the rest.”", [{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}])),
    gd(intro="In this box we round 12.5 to the nearest whole number.", steps=["12.5 is between 12 and 13.", "It is exactly halfway.", "Halfway rounds up: 13."],
       point="12.5 is exactly halfway between 12 and 13. Our rule: halfway rounds up, so 13.", ell="Frame: “12.5 rounds to 13.”",
       tier2="Number line 12 to 13 in tenths.", watch="Writing 12. Response: “At halfway we round up.”",
       tools=[{"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": "all", "marks": [12.5]}],
       support=_sup(["Make 12.5: 12 ones and 5 tenths.", "5 more tenths make 13. 5 back make 12. Halfway: round up."], ["Number line 12 to 13. Mark 12.5 in the middle."],
                    "“Halfway rounds up.”", [{"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": "all", "marks": [12.5]}])),
    gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "9 + 9 + 9 + 9 = 36.", "Write 36 cm."],
       point="Perimeter is the distance around. A square has 4 sides of 9 cm: 4 × 9 = 36 cm.", ell="Frame: “The perimeter is 36 cm.”",
       tier2="Draw the square on squared paper and label each side 9 cm.", watch="Writing 81 (area). Response: “Around the edge, not inside.”",
       tools=[{"k": "grid", "cols": 12, "rows": 12}, {"k": "shapes2d", "shape": "square", "show": ["sides"]}],
       support=_sup(["Make a square with 4 strips of 9 cubes.", "Count all the cubes around: 36."], ["Draw the square. Write 9 cm on each side. Add 9 + 9 + 9 + 9."],
                    "“Perimeter: walk all the way around.”", [{"k": "grid", "cols": 12, "rows": 12}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "column", "op": "x", "a": "7", "b": "8"}],
        [{"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "jumps": [[1.2, 1], [1, 0.7]]}, {"k": "pvchart", "digits": "1.2"}, {"k": "barmodel", "mode": "partwhole", "whole": "1.2", "parts": ["0.5", "?"], "answer": "0.7"}],
        [{"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": "all", "marks": [12.5]}, {"k": "zoomline", "n": "12.5", "from": 12, "to": 13, "levels": 1, "round": "1"}, {"k": "pvchart", "digits": "12.5"}],
        [{"k": "grid", "cols": 12, "rows": 12}, {"k": "array", "rows": 12, "cols": 12, "showTotal": True}, {"k": "areatiles", "cols": 12, "rows": 12}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.5}, {"k": "decimalgrid", "shaded": 50}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.5"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.51}, {"k": "base10", "a": "3.51", "b": "1.36", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "3.51", "b": "1.36"}],
        [{"k": "decimalgrid", "shaded": 100}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1"}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": [1]}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 1.4}, {"k": "base10", "a": "1.4", "b": "2.53", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "1.4", "b": "2.53"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.32}, {"k": "base10", "a": "1.6", "b": "5.32", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "1.6", "b": "5.32"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 8.95}, {"k": "base10", "a": "8.95", "b": "4.1", "op": "+", "whole": "flat", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "+", "a": "8.95", "b": "4.1"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.02}, {"k": "base10", "a": "3.02", "b": "1.6", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "3.02", "b": "1.6"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 13.8}, {"k": "column", "op": "+", "a": "13.8", "b": "1.95"}, {"k": "zoomline", "n": "13.8", "from": 13, "to": 14, "levels": 1}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 14.82}, {"k": "column", "op": "+", "a": "14.82", "b": "3.7"}, {"k": "zoomline", "n": "14.82", "from": 14, "to": 15, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.5}, {"k": "base10", "a": "2.5", "b": "3.16", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "2.5", "b": "3.16"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 2.4}, {"k": "base10", "a": "2.4", "b": "3.45", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "2.4", "b": "3.45"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.7}, {"k": "base10", "a": "4.7", "b": "2.15", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "4.7", "b": "2.15"}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 13.8}, {"k": "column", "op": "+", "a": "13.8", "b": "6.15"}, {"k": "zoomline", "n": "13.8", "from": 13, "to": 14, "levels": 1}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 0.591}, {"k": "numberline", "from": "0.59", "to": "0.6", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["0.591"]}, {"k": "column", "op": "+", "a": "1.73", "b": "0.591"}],
        [{"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": 3.2}, {"k": "base10", "a": "3.2", "b": "1.84", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "+", "a": "3.2", "b": "1.84"}],
        [{"k": "column", "op": "+", "a": "103.64", "b": "72.5"}, {"k": "pvchart", "digits": "103.64"}, {"k": "barmodel", "mode": "partwhole", "parts": [72.5, 103.64], "whole": "?", "unit": "km", "answer": 176.14}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [0.72, 3.8, 4.19, 11.46]}, {"k": "pvchart", "digits": "11.46"}, {"k": "column", "op": "+", "a": "11.46", "b": "4.19"}],
        [{"k": "column", "op": "-", "a": "39.67", "b": "15.37"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "39.67"}, {"k": "barmodel", "mode": "partwhole", "whole": "39.67", "parts": ["15.37", "?"], "answer": "24.3"}],
    ],
    "exit": [
        [{"k": "column", "op": "+", "a": "2.36", "b": "1.9"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.36"}, {"k": "base10", "a": "2.36", "b": "1.9", "op": "+", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "+", "a": "11.9", "b": "0.59"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "11.9"}, {"k": "decimalgrid", "shaded": 59}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 0.1, "decimals": 1, "labels": [0, 0.5, 1, 1.5, 2], "jumps": [[1.2, 1], [1, 0.7]]}),
        ({"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": "all", "marks": [12.5]}, {"k": "numberline", "from": 12, "to": 13, "step": 0.1, "decimals": 1, "labels": "all", "marks": [12.5]}),
        ({"k": "grid", "cols": 12, "rows": 12}, {"k": "grid", "cols": 12, "rows": 12}),
    ],
    "prereq": [
        ({"k": "decimalgrid", "shaded": 50}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.5"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.51"}, [{"k": "zoomline", "n": "3.51", "from": 3, "to": 4, "levels": 2}, {"k": "column", "op": "+", "a": "3.51", "b": "1.36"}]),
        ({"k": "fractionbar", "den": 10, "shaded": 10}, {"k": "decimalgrid", "grid": 10, "shaded": 10}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.4"}, [{"k": "zoomline", "n": "1.4", "from": 1, "to": 2, "levels": 1}, {"k": "column", "op": "+", "a": "1.4", "b": "2.53"}]),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.6"}, [{"k": "zoomline", "n": "5.32", "from": 5, "to": 6, "levels": 2}, {"k": "column", "op": "+", "a": "1.6", "b": "5.32"}]),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "8.95"}, [{"k": "zoomline", "n": "8.95", "from": 8, "to": 9, "levels": 2}, {"k": "column", "op": "+", "a": "8.95", "b": "4.1"}]),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.02"}, [{"k": "zoomline", "n": "3.02", "from": 3, "to": 4, "levels": 2}, {"k": "column", "op": "+", "a": "3.02", "b": "1.6"}]),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "13.8"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "13.8"}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "14.82"}, [{"k": "zoomline", "n": "14.82", "from": 14, "to": 15, "levels": 2}, {"k": "column", "op": "+", "a": "14.82", "b": "3.7"}]),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.5"}, [{"k": "zoomline", "n": "2.5", "from": 2, "to": 3, "levels": 1}, {"k": "column", "op": "+", "a": "2.5", "b": "3.16"}]),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.4"}, [{"k": "zoomline", "n": "2.4", "from": 2, "to": 3, "levels": 1}, {"k": "column", "op": "+", "a": "2.4", "b": "3.45"}]),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.7"}, [{"k": "zoomline", "n": "4.7", "from": 4, "to": 5, "levels": 1}, {"k": "column", "op": "+", "a": "4.7", "b": "2.15"}]),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "13.8"}, [{"k": "zoomline", "n": "13.8", "from": 13, "to": 14, "levels": 1}, {"k": "column", "op": "+", "a": "13.8", "b": "6.15"}]),
        ({"k": "column", "op": "+", "a": "1.73", "b": "0.591"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "0.591"}),
        ({"k": "column", "op": "+", "a": "3.2", "b": "1.84"}, {"k": "pvchart", "cols": ["O", "t", "h", "th"], "digits": "3.2"}),
        ({"k": "column", "op": "+", "a": "103.64", "b": "72.5"}, {"k": "barmodel", "mode": "partwhole", "parts": [72.5, 103.64], "whole": "?", "unit": "km", "answer": 176.14}),
        ({"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [0.72, 3.8, 4.19, 11.46]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [0.72, 3.8, 4.19, 11.46]}),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "39.67"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "39.67"}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.36"}, [{"k": "zoomline", "n": "2.36", "from": 2, "to": 3, "levels": 2}, {"k": "column", "op": "+", "a": "2.36", "b": "1.9"}]),
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "11.9"}, [{"k": "zoomline", "n": "11.9", "from": 11, "to": 12, "levels": 1}, {"k": "decimalgrid", "shaded": 59}]),
    ],
})
# ---- end best tools ----
