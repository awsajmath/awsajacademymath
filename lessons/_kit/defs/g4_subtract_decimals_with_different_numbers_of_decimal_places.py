"""Grade 4 · Subtract decimals with different numbers of decimal places (G4 W36).
Sources: WRM Year 5 Summer Block 3 (Decimals) Step 7 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). Give both numbers the same number of decimal places with a placeholder
0 (6.5 is the same as 6.50), line up the decimal points, then subtract from the right: hundredths, tenths, ones,
exchanging where needed (1 tenth = 10 hundredths, 1 one = 10 tenths). Pictures: a place value column grid with the
placeholder 0 in blue, a counters chart with counters crossed out, a plank (a measure story). Money is Qatari (QR).
Test formats practised: column subtraction, 4-option multiple choice, circle all that apply, True / False with
"Explain why", a 2-step measure word problem with its own working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import pick, N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, lettered_row, cq
from defs._yb70_dec import dcol, pvx, plank
from defs._yb39 import COL_T, PV_T

SUB = lambda a, b: COL_T("-", a, b)


WARM4 = [
    calc("63 ÷ 7 =", "9", "Division facts", "fluency"),
    Wm(wq("How many minutes are in 2 hours?", None, "{B} minutes"), "120", "How many minutes are in 2 hours? ___ minutes", "Time", "earlier grade"),
    Wm(big("Round 367 to the nearest 10. {B}"), "370", "Round 367 to the nearest 10.", "Rounding", "last month"),
    Wm(wq("A rectangle is 6&nbsp;cm long and 4&nbsp;cm wide. Find the area.", None, "{B} square cm"), "24 square cm",
       "A rectangle is 6 cm long and 4 cm wide. Find the area.", "Area", "last term"),
]

L = dict(
    id="G4_Subtract_decimals_with_different_numbers_of_decimal_places", warm_h=30, check_h=54,
    tools=["column", "pvchart", "numberline", "coins"],
    grade="Grade 4",
    title="Subtract decimals with different numbers of decimal places",
    ican="I can subtract decimals with different numbers of decimal places. I write a placeholder 0 and line up the decimal points.",
    ccss="4.NBT.B.4, 5.NBT.B.7",
    wrm="WRM Year 5 · Summer Block 3 · Step 7",
    prereq=[
        dict(q='<p class="big">8.6 − 4.3 =</p>', a="4.3", slide="8.6 − 4.3 = ___", calc=True),
        dict(q="Circle the one equal to 4.7." + choices(["4.07", "4.70", "47"]), a="4.70", slide="Which is equal to 4.7? 4.07, 4.70 or 47?"),
        dict(q=fr("0.1 = {B} hundredths"), a="10", slide="0.1 = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("placeholder", "a 0 that fills an empty place: 1.3 = 1.30"), ("decimal point", "the dot between the ones and the tenths"),
               ("exchange", "swap 1 of a place for 10 of the next smaller place")],
        svg=dcol(["6.73", "1.3z", "5.43"]),
        rule="Write a placeholder 0 so both numbers have the same decimal places. Line up the decimal points. Subtract the hundredths, then the tenths, then the ones.",
        stem="___ is the same as ___. I line up the decimal points. ___ − ___ = ___.",
    ),
    ido=[
        dict(prompt="Find 6.73 − 1.3. Write the placeholder 0 first.", svg=dcol(["6.73", "1.3_", "?.??"]), work="",
             a="6.73 − 1.30 = 5.43", notes="1.3 has no hundredths, so write 1.30 (blue 0). Line up the points. 3 − 0 = 3, 7 − 3 = 4, 6 − 1 = 5: 5.43."),
        dict(prompt="Find 3.18 − 1.6. Exchange 1 one for 10 tenths.", svg=dcol(["3.18", "1.6_", "?.??"]), work="",
             a="3.18 − 1.60 = 1.58", notes="Write 1.60. Hundredths: 8 − 0 = 8. Tenths: 1 − 6: exchange 1 one for 10 tenths: 11 − 6 = 5. Ones: 2 − 1 = 1. 1.58."),
        dict(prompt="Jassim says: “I cannot find 7.2 − 2.27. There are no hundredths counters.” Is Jassim right?", svg=pvx([7, 2, 0]),
             work=TF + fr("7.2 − 2.27 = {B}"), a="False. Exchange 1 tenth for 10 hundredths: 7.20 − 2.27 = 4.93.",
             notes="7.2 = 7.20. Exchange 1 tenth for 10 hundredths: 10 − 7 = 3. Then 1 tenth − 2 tenths: exchange 1 one: 11 − 2 = 9. 6 − 2 = 4. 4.93."),
    ],
    wedo=[
        dict(prompt="Find 5.36 − 1.2. Complete the column method.", svg=dcol(["5.36", "1.2_", "?.??"]), work="", a="5.36 − 1.20 = 4.16"),
        dict(prompt="Sami says: “7.6 − 2.38 = 5.38.” Circle True or False. Explain why.", work=TF + fr("7.60 − 2.38 = {B}"),
             a="False. 7.6 = 7.60; exchange 1 tenth: 7.60 − 2.38 = 5.22. Sami did not subtract the 8 hundredths."),
        dict(wide=True, prompt="Which is set out correctly for 7.289 − 5.72? Circle the letter A or B.",
             svg=lettered_row([dcol([list("7289"), list(" 572")], ni=1, nd=3, line_after=None, dots={1: 2}, cell=80, fs=50),
                               dcol(["7.289", "5.72z"], ni=1, nd=3, line_after=None, cell=80, fs=50)], gap=90, h=230),
             work="", a="B: the decimal points are lined up and 5.72 = 5.720.",
             notes="In A the last digits line up, so the 5 ones sit under the tenths. In B the points line up."),
        dict(prompt="Ali has a QR 10 note. Ali buys a book. The change is QR 5.55. How much does the book cost?",
             svg=dcol(["10.00", "5.55", "?.??"], ni=2), work=fr("The book costs QR {B}."), a="QR 10.00 − QR 5.55 = QR 4.45"),
    ],
    youdo=[
        dict(stars=1, prompt="Find 5.36 − 3.5. Complete the column method.", svg=dcol(["5.36", "3.5_", "?.??"]), work="", a="5.36 − 3.50 = 1.86"),
        dict(stars=1, prompt="Find 4.7 − 1.35. Complete the column method.", svg=dcol(["4.7_", "1.35", "?.??"]), work="", a="4.70 − 1.35 = 3.35"),
        dict(stars=1, prompt="Find 9.59 − 1.8. Complete the column method.", svg=dcol(["9.59", "1.8_", "?.??"]), work="", a="9.59 − 1.80 = 7.79"),
        dict(stars=2, prompt="Find 8 − 3.65. Circle the answer.", work=mc(["5.35", "4.35", "5.65", "4.45"]), a="b) 4.35 (8.00 − 3.65)"),
        dict(stars=2, prompt="Circle all the calculations with the answer 2.5.", work=mc(["5 − 2.5", "4.75 − 2.2", "3.9 − 1.4", "7.5 − 5"]),
             a="a), c) and d). (4.75 − 2.20 = 2.55)"),
        dict(stars=2, prompt="A plank is 2.6 m long. A worker cuts off 0.52 m. How long is the plank now?", svg=plank(2.6, 0.52),
             work=fr("{B} m"), a="2.60 − 0.52 = 2.08 m"),
        dict(stars=3, prompt="A bag of marbles has a mass of 54.3 g. 2 marbles come out. They are 7.2 g and 14.54 g. What is the mass of the bag now?",
             work=fr("54.3 − 7.2 = {B} g") + fr("{B} − 14.54 = {B} g"), a="47.1 g; 47.10 − 14.54 = 32.56 g", multistep=True),
        dict(stars=3, prompt="Reem says: “4.9 − 3.84 = 1.14.” Circle True or False. Explain why.", work=TF + fr("because") + lines(1),
             a="False. 4.9 = 4.90. 0 − 4: exchange 1 tenth: 10 − 4 = 6, 8 − 8 = 0, 4 − 3 = 1: 1.06. Reem took 0 from 4."),
    ],
    exit=[
        dict(wide=True, prompt="Find 8.4 − 2.15. Complete the column method.", svg=dcol(["8.4_", "2.15", "?.??"]), work="", a="8.40 − 2.15 = 6.25"),
        dict(wide=True, prompt="Find the answer.", work='<p class="big">9.5 − 3.82 =</p>', calc=True, a="5.68"),
    ],
)
L["student_intro"] = "In this lesson we will subtract decimals with different numbers of decimal places. We write a placeholder 0 and line up the decimal points."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a clock for box 2, a number line from 360 to 370 for box 3 and squared paper for box 4.")

L["guide_src"] = "Guide D · WRM Y5 · Summer · Block 3 · Step 7 · Subtract decimals with different numbers of decimal places"
L["guide_url"] = "https://drive.google.com/file/d/1CpGzyihmAZrEXANKHbprScpXZWf5t9zj/view"
L["guide"] = guide(
    one="To subtract decimals with different numbers of decimal places, write a placeholder 0 so both have the same places, line up the decimal points, then subtract from the right with exchanges: “6.5 is the same as 6.50. I line up the points, then subtract.”",
    dnm="line up the decimal points, not the last digits. A placeholder 0 does not change the value (1.3 = 1.30), it shows the empty place.",
    model="A place value chart (ones, tenths, hundredths) with counters beside the column method; the placeholder 0 in a different color.",
    avoid="Lining up from the right edge; subtracting only where both digits exist (7.6 − 2.38 = 5.38); taking the smaller digit from the bigger (4.9 − 3.84 = 1.14); “add a zero” as a trick (say “a placeholder shows 0 hundredths”).",
    strands=["division facts (fluency)", "time (earlier grade)", "rounding (last month)", "area (last term)"],
    checks=["8.6 − 4.3 = 4.3.", "4.7 = 4.70.", "0.1 = 10 hundredths."],
    gate="if 6.5 = 6.50 is not secure, stop: show 6.5 with counters and an empty hundredths column. “There are 0 hundredths.”",
    vocab=[("placeholder", "a 0 that fills an empty place"), ("decimal point", "the dot between the ones and the tenths"),
           ("exchange", "swap 1 of a place for 10 of the next smaller place")],
    words=["“How many decimal places in each number?”", "“What can you write so they match?”", "“Line up the decimal points.”",
           "“Do you need to exchange? How do you know?”"],
    routine="Say the decimal places, write the placeholder 0, line up the points, subtract hundredths, tenths, ones, exchange when the top digit is too small.",
    route=["6.73 − 1.3: write 1.30, no exchange: 5.43.", "3.18 − 1.6: exchange 1 one for 10 tenths: 1.58.",
           "7.2 − 2.27: exchange 1 tenth for 10 hundredths: 4.93.", "Spot the error: 7.6 − 2.38 is not 5.38.", "Set out 7.289 − 5.72 with the points lined up.",
           "Money: QR 10 − QR 5.55 = QR 4.45."],
    ido_watch=["<b>Lines up the last digits:</b> “Find the decimal points first. Put them in one line.”",
               "<b>Writes 6 − 3 = 3 for 1 − 6 tenths:</b> “Is the top digit big enough? Exchange 1 one.”"],
    talk="Partner A says the decimal places and writes the placeholder 0. Partner B lines up and subtracts. Swap for the next one.",
    wedo_watch=["<b>Agrees with Sami:</b> “Write 7.60. What is 0 − 8 hundredths?”", "<b>Writes 10 − 5.55 = 5.55:</b> “Write QR 10.00. Exchange step by step.”"],
    stuck="Build the top number with place value counters, write the placeholder 0, then take the bottom number away counter by counter.",
    indep="Check every student's first ★ grid within 2 minutes. Place value charts and counters on the tables.",
    skip="Protect: the column grids (★) and the multiple choice. Leave the marbles 2-step problem and Explain until the method is secure.",
    exits=["6.25. Shows: placeholder, line up the points, exchange.", "5.68. Shows: the method on grid paper with 2 exchanges."],
    show="Show 7.289 − 5.72 set out 2 ways: “Which one is set out correctly? How do you know?” (Points lined up.)",
    stems="“___ is the same as ___.” “I line up the decimal points.” “I exchange 1 ___ for 10 ___.” “___ − ___ = ___.”",
    support="Grid paper (8 mm) with O, t, h headings, place value counters, a place value chart, a coin set for the money problem.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: placeholder, decimal point, exchange.",
                      point="1.3 has 0 hundredths. We write 1.30 so every column has a digit. The value stays the same: 1 one and 3 tenths.",
                      ell="Point to the empty hundredths column. Say “placeholder 0”. Students echo and write the blue 0.",
                      student="“1.3 is the same as 1.30. I line up the decimal points.” Rehearse: choral, partner, on your own.",
                      tier2="Build 1.3 with counters on a chart. Show there are no hundredths counters: write 0.",
                      watch="Students who think 1.30 is bigger than 1.3. Response: “Count the counters. Is anything new?”")

attach(L, {
    "prereq": [
        N("In this problem we subtract with the same decimal places.", "Line up the points. 6 − 3 = 3 tenths, 8 − 4 = 4 ones: 4.3.",
          ["Line up the points.", "Tenths, then ones."], "Frame: “___ − ___ = ___.”", "Grid paper with O, t, h headings.",
          "Starting from the left. Response: “Start with the smallest place.”", tools=[SUB("8.6", "4.3")]),
        N("In this problem we write a placeholder 0.", "4.7 has no hundredths, so 4.7 = 4.70. The value does not change.", ["4.7 has 0 hundredths.", "4.70 has 0 hundredths too.", "Circle 4.70."],
          "Frame: “4.7 is the same as ___.”", "Place value chart: no counters in hundredths.", "Circling 4.07. Response: “Where is the 7? In the tenths.”",
          stuck="Gate: if this is not secure, show it with counters first.", tools=[PV_T("4.70", ["O", "t", "h"])]),
        N("In this problem we exchange.", "1 tenth is 10 hundredths, as 1 ten is 10 ones.", ["Think: 0.1 = 0.10.", "Write 10."], "Frame: “1 tenth = 10 hundredths.”",
          "A tenths counter swapped for 10 hundredths counters.", "Writing 100. Response: “1 tenth is 10 hundredths.”", tools=[PV_T("0.1", ["O", "t", "h"])]),
    ],
    "ido": [
        N("In this problem we write a placeholder, then subtract.", "1.3 = 1.30: the blue 0 shows 0 hundredths. With the points lined up, each digit is under the same place.",
          ["Count the decimal places: 2 and 1.", "Write 1.30.", "Line up the points.", "3 − 0, 7 − 3, 6 − 1: 5.43."],
          "Point to the empty column. Frame: “1.3 is the same as 1.30.”", "Counters for 6.73; take away 1.30.", "Writing 6.73 − 1.3 = 6.60 (1 under the hundredths). Response: “Line up the points.”",
          say="“How do you show there is nothing in a column?”", tools=[SUB("6.73", "1.3")]),
        N("In this problem we exchange 1 one for 10 tenths.", "1 tenth is too small to take 6 tenths, so 1 one becomes 10 tenths: 11 − 6 = 5.",
          ["Write 1.60.", "8 − 0 = 8.", "1 − 6: exchange 1 one. 11 − 6 = 5.", "2 − 1 = 1: 1.58."], "Frame: “I exchange 1 one for 10 tenths.”",
          "Swap a ones counter for 10 tenths counters.", "Writing 6 − 1 = 5 in the tenths (2.58). Response: “The bottom digit is taken from the top.”",
          tools=[SUB("3.18", "1.6"), PV_T("3.18", ["O", "t", "h"])]),
        N("In this problem we check Jassim.", "There are no hundredths counters, but we can exchange 1 tenth for 10 hundredths. 7.2 = 7.20.",
          ["Write 7.20.", "Exchange 1 tenth: 10 − 7 = 3.", "Exchange 1 one: 11 − 2 = 9.", "6 − 2 = 4: 4.93."], "Frame: “Jassim can exchange 1 tenth for 10 hundredths.”",
          "Counters: break 1 tenth into 10 hundredths.", "Agreeing with Jassim. Response: “Can we break 1 tenth into hundredths?”", tools=[PV_T("7.2", ["O", "t", "h"]), SUB("7.2", "2.27")]),
    ],
    "wedo": [
        N("In this problem we complete the column method.", "1.2 = 1.20, so 6 − 0 = 6, 3 − 2 = 1, 5 − 1 = 4: 4.16.", ["Write 1.20.", "Subtract from the right."],
          "Partners say: “1.2 is the same as 1.20.”", "Counters on a chart.", "Writing 5.34 (2 under the hundredths). Response: “Line up the points.”", tools=[SUB("5.36", "1.2")]),
        N("In this problem we find Sami's mistake.", "7.6 = 7.60. Sami wrote down the 8 and did not subtract it: 0 − 8 needs an exchange. 7.60 − 2.38 = 5.22.",
          ["Write 7.60.", "0 − 8: exchange 1 tenth: 10 − 8 = 2.", "5 − 3 = 2, 7 − 2 = 5: 5.22.", "Circle False."], "Frame: “It is false because ___.”",
          "Grid paper with the placeholder in blue.", "Circling True. Response: “What is in the hundredths of 7.6?”", tools=[SUB("7.6", "2.38")]),
        N("In this problem we choose the correct setting out.", "In B the decimal points are in one line, so ones are under ones. In A the 5 ones sit under the tenths.",
          ["Find the decimal points.", "Are they in one line?", "Circle B."], "Frame: “B is correct because the points ___.”",
          "Trace the points with a finger.", "Choosing A (the right edges match). Response: “Is 5 under the ones?”", tools=[SUB("7.289", "5.72")]),
        N("In this problem we find a price from the change.", "Cost = note − change. QR 10 = QR 10.00, so 10.00 − 5.55 = 4.45. Check: 4.45 + 5.55 = 10.",
          ["Write QR 10.00.", "Exchange step by step.", "10.00 − 5.55 = 4.45."], "Pre-teach “change”. Frame: “The book costs QR ___.”",
          "Money tool: QR 10 note, take away QR 5.55.", "Adding 10 + 5.55. Response: “The change is what is left. Take it away.”",
          tools=[SUB("10.00", "5.55"), {"k": "coins", "bills": [10], "price": "QR 5.55"}]),
    ],
    "youdo": [
        N("In this problem we subtract with an exchange.", "3.5 = 3.50. 6 − 0 = 6, 3 − 5: exchange 1 one: 13 − 5 = 8, 4 − 3 = 1: 1.86.",
          ["Write 3.50.", "Subtract the hundredths.", "Exchange for the tenths.", "Subtract the ones."], "Frame: “3.5 is the same as ___.”", "Counters on a chart.",
          "Writing 2.26 (5 − 3). Response: “Top minus bottom.”", tell="“Write the placeholder first.”", tools=[SUB("5.36", "3.5")]),
        N("In this problem the top number needs the placeholder.", "4.7 = 4.70. 0 − 5: exchange 1 tenth: 10 − 5 = 5, 6 − 3 = 3, 4 − 1 = 3: 3.35.",
          ["Write 4.70.", "Exchange 1 tenth.", "Subtract."], "Frame: “4.7 is the same as ___.”", "Counters: 4 ones, 7 tenths.", "Writing 3.45 (5 − 0). Response: “0 − 5: exchange.”",
          tell="“Look at the top number too.”", tools=[SUB("4.7", "1.35")]),
        N("In this problem we write the placeholder ourselves.", "1.8 = 1.80. 9.59 − 1.80 = 7.79.", ["Write 1.80.", "Line up the points.", "Subtract."], "Frame: “___ − ___ = ___.”",
          "Counters on a chart.", "Writing 9.41 (8 under the hundredths). Response: “Line up the points.”", tell="“Write the blue 0 first.”",
          tools=[SUB("9.59", "1.8")]),
        N("In this problem we choose the answer.", "8 = 8.00. 8.00 − 3.65 = 4.35. Check: 4.35 + 3.65 = 8.", ["Write 8.00.", "Subtract.", "Circle b)."],
          "Frame: “8 is the same as ___.”", "Grid paper.", "Circling 5.35 (the 3 was not exchanged). Response: “Check: add back.”", tell="“Write 8.00 first.”",
          tools=[SUB("8.00", "3.65")]),
        N("In this problem we circle all that are true.", "5.0 − 2.5 = 2.5; 3.9 − 1.4 = 2.5; 7.5 − 5.0 = 2.5; but 4.75 − 2.20 = 2.55.",
          ["Write the placeholders.", "Work out each one.", "Circle every 2.5."], "Frame: “___ − ___ = 2.5.”", "Grid paper for each.",
          "Circling only 1. Response: “Check all 4.”", tell="“There can be more than 1 answer.”", tools=[SUB("4.75", "2.2")]),
        N("In this problem we find the length left.", "Left = plank − cut: 2.60 − 0.52 = 2.08 m.", ["Write 2.60.", "Exchange 1 tenth.", "2.60 − 0.52 = 2.08."],
          "Pre-teach “cuts off”. Frame: “The plank is ___ m now.”", "The bar picture: whole and part.", "Writing 2.14 (0.52 under 2.6 wrongly). Response: “Line up the points.”",
          tell="“Take away the part cut off.”", tools=[SUB("2.6", "0.52"), {"k": "barmodel", "mode": "partwhole", "whole": 2.6, "parts": [0.52, "?"]}]),
        N("In this problem we take away 2 masses.", "54.3 − 7.2 = 47.1, then 47.10 − 14.54 = 32.56 g.", ["Step 1: 54.3 − 7.2 = 47.1.", "Step 2: write 47.10.", "47.10 − 14.54 = 32.56."],
          "Pre-teach “mass”, “come out”. Frame: “The bag is ___ g now.”", "A bar model: 54.3 split into 7.2, 14.54 and ?.", "Stopping at step 1. Response: “2 marbles come out.”",
          tell="“2 steps: take away 1 marble, then the other.”", reveals="2-step subtraction with a placeholder. Skip if overloaded.", tools=[SUB("54.3", "7.2"), SUB("47.1", "14.54")]),
        N("In this problem we explain Reem's mistake.", "4.9 = 4.90. 0 − 4 needs an exchange: 10 − 4 = 6, 8 − 8 = 0, 4 − 3 = 1: 1.06. Reem took 0 from 4.",
          ["Write 4.90.", "Exchange 1 tenth.", "Find 1.06.", "Write why."], "Frame: “Reem took ___ from ___. The answer is ___.”", "Counters: 4.90; take away 3.84.",
          "Saying True. Response: “Top minus bottom. Is 0 big enough?”", tell="“Top number minus bottom number.”", reveals="Spots the smaller-from-larger error. Skip if overloaded.",
          tools=[SUB("4.9", "3.84")]),
    ],
    "exit": [
        N("In this problem we use the column method.", "8.40 − 2.15 = 6.25.", ["Placeholder, line up, exchange, subtract."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 6.35 (no exchange). Note it.", reveals="Placeholder, line up the points, exchange."),
        N("In this problem we subtract on grid paper.", "9.50 − 3.82 = 5.68.", ["Placeholder, line up, 2 exchanges."], "Read the question aloud.", "Read aloud.",
          "Writing 6.32. Note it.", reveals="The method on grid paper."),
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


OTH = ["O", "t", "h"]
PVD = lambda d, cols=OTH: PV_T(d, cols)
DG = lambda a, b=None: dict({"k": "decimalgrid", "shaded": a}, **({"shaded2": b} if b is not None else {}))

_add_support(L, {
    "prereq": [
        _sup(["Build 8.6 with counters: 8 ones, 6 tenths.", "Take away 3 tenths, then 4 ones.", "4 ones and 3 tenths are left: 4.3."],
             ["Draw an O | t chart with 8.6.", "Cross out 4 ones and 3 tenths."],
             "“Tenths from tenths, ones from ones.”", [PVD("8.6", ["O", "t"])]),
        _sup(["Build 4.7: 4 ones, 7 tenths. The hundredths column is empty.", "Write 0 in the empty column: 4.70. Nothing was added."],
             ["Shade 7 columns of a hundred grid: 7 tenths = 70 hundredths.", "4.7 and 4.70 shade the same."],
             "“The 0 shows 0 hundredths. The value is the same.”", [PVD("4.7"), DG(70)]),
        _sup(["Put 1 tenths counter on the chart.", "Swap it for 10 hundredths counters."],
             ["Shade 1 column of a hundred grid.", "Count the small squares: 10."],
             "“1 tenth is 10 hundredths.”", [PVD("0.1"), DG(10)]),
    ],
    "ido": [
        _sup(["Build 6.73 with counters.", "1.3 has no hundredths: write 1.30.", "Take away 0 hundredths, 3 tenths, 1 one: 5.43."],
             ["Column grid with O t h headings.", "Write 1.30 under 6.73, points in one line."],
             "“Line up the points, so ones are under ones.”", [PVD("6.73"), SUB("6.73", "1.30")]),
        _sup(["Build 3.18: 3 ones, 1 tenth, 8 hundredths.", "Take 6 tenths: only 1. Swap 1 one for 10 tenths: 11 tenths.", "Take 6 tenths and 1 one: 1.58."],
             ["Column grid: write 1.60.", "Cross out 1 one, write 11 in the tenths."],
             "“Not enough tenths, so exchange 1 one for 10 tenths.”", [PVD("3.18"), SUB("3.18", "1.60")]),
        _sup(["Build 7.2: 7 ones, 2 tenths, 0 hundredths.", "Swap 1 tenth for 10 hundredths. Take 7 hundredths.", "Swap 1 one for 10 tenths. Take 2 tenths, then 2 ones: 4.93."],
             ["Column grid: write 7.20.", "Show each exchange with small numbers."],
             "“No hundredths? Exchange 1 tenth for 10 hundredths.”", [PVD("7.2"), SUB("7.20", "2.27")]),
    ],
    "wedo": [
        _sup(["Build 5.36. Write 1.2 as 1.20.", "Take 0 hundredths, 2 tenths, 1 one: 4.16."],
             ["Column grid with 5.36 and 1.20 lined up at the point."],
             "“1.2 is the same as 1.20.”", [PVD("5.36"), SUB("5.36", "1.20")]),
        _sup(["Build 7.60.", "Take 8 hundredths: swap 1 tenth for 10 hundredths first.", "Then take 3 tenths and 2 ones: 5.22."],
             ["Column grid: 7.60 above 2.38.", "Circle the 0 − 8 column: it needs an exchange."],
             "“Sami did not take away the 8 hundredths.”", [PVD("7.6"), SUB("7.60", "2.38")]),
        _sup(["Write each digit of 7.289 and 5.72 on a card.", "Lay the cards on an O t h th mat. Put the points on one line."],
             ["Draw a line down through both decimal points.", "In B the 5 is under the 7 ones."],
             "“Line up the points, not the last digits.”", [PV_T("7.289", ["O", "t", "h", "th"]), SUB("7.289", "5.720")]),
        _sup(["Give a play QR 10 note.", "Change it for QR 1 notes and coins. Take away QR 5.55.", "Count what is left: QR 4.45."],
             ["Number line from 5.55 to 10: jump 0.45 to 6, then 4 to 10.", "0.45 + 4 = 4.45."],
             "“Cost = the note take away the change.”", [{"k": "coins", "bills": [10], "price": "QR 5.55"},
                                                          {"k": "numberline", "from": 5, "to": 10, "step": 1, "open": True, "jumps": [[5.55, 6, "0.45"], [6, 10, "4"]]}]),
    ],
    "youdo": [
        _sup(["Build 5.36. Write 3.5 as 3.50.", "Take 5 tenths: swap 1 one for 10 tenths.", "Take 3 ones: 1.86."],
             ["Column grid with 5.36 and 3.50."],
             "“Not enough tenths: exchange 1 one.”", [PVD("5.36"), SUB("5.36", "3.50")]),
        _sup(["Build 4.70 (the 0 is a placeholder).", "Take 5 hundredths: swap 1 tenth for 10 hundredths.", "Take 3 tenths, 1 one: 3.35."],
             ["Column grid: 4.70 above 1.35."],
             "“The top number needs the 0, so we can exchange.”", [PVD("4.7"), SUB("4.70", "1.35")]),
        _sup(["Build 9.59. Write 1.8 as 1.80.", "Take 0 hundredths, 8 tenths, 1 one: 7.79."],
             ["Column grid with 9.59 and 1.80."],
             "“Write the placeholder, then subtract.”", [PVD("9.59"), SUB("9.59", "1.80")]),
        _sup(["Build 8 as 8 ones. Write 8.00.", "Swap 1 one for 10 tenths, then 1 tenth for 10 hundredths.", "Take 3.65: 4.35 is left."],
             ["Number line 3.65 to 8: jump 0.35 to 4, then 4 to 8.", "0.35 + 4 = 4.35."],
             "“8 is the same as 8.00.”", [PVD("8"), SUB("8.00", "3.65")]),
        _sup(["Work each one with counters: 5.0 − 2.5, 4.75 − 2.20, 3.9 − 1.4, 7.5 − 5.0.", "Which leave 2 ones and 5 tenths?"],
             ["Column grid for each, points lined up.", "4.75 − 2.20 = 2.55: 5 hundredths are left too."],
             "“Check all 4. There can be more than 1.”", [SUB("4.75", "2.20"), SUB("3.9", "1.4")]),
        _sup(["Cut a 2.6 m paper strip (or 26 cm as a model).", "Mark 0.52 at one end and cut it off."],
             ["Bar model: whole 2.60, part 0.52, part ?.", "Column grid: 2.60 − 0.52 = 2.08."],
             "“Take away the part that is cut off.”", [{"k": "barmodel", "mode": "partwhole", "whole": 2.6, "parts": [0.52, "?"], "unit": "m", "answer": 2.08}, SUB("2.60", "0.52")]),
        _sup(["Step 1: build 54.3 g with counters, take away 7.2 g: 47.1 g.", "Step 2: write 47.10, take away 14.54 g: 32.56 g."],
             ["Bar model: 54.3 split into 7.2, 14.54 and ?.", "Column grid for each step."],
             "“2 marbles come out: take away one, then the other.”", [{"k": "barmodel", "mode": "partwhole", "whole": 54.3, "parts": [7.2, 14.54, "?"], "unit": "g", "answer": 32.56}, SUB("47.10", "14.54")]),
        _sup(["Build 4.90.", "Take 4 hundredths: swap 1 tenth for 10 hundredths.", "Take 8 tenths, 3 ones: 1.06."],
             ["Column grid: 4.90 above 3.84.", "Circle 0 − 4: top minus bottom needs an exchange."],
             "“Reem took 0 from 4. We take the bottom from the top.”", [PVD("4.9"), SUB("4.90", "3.84")]),
    ],
    "exit": [
        _sup(["Build 8.40.", "Take 5 hundredths: exchange 1 tenth.", "Take 1 tenth, 2 ones: 6.25."],
             ["Column grid: 8.40 above 2.15."],
             "“Placeholder, line up, exchange.”", [PVD("8.4"), SUB("8.40", "2.15")]),
        _sup(["Build 9.50.", "Exchange 1 tenth for 10 hundredths, then 1 one for 10 tenths.", "Take 3.82: 5.68."],
             ["Number line 3.82 to 9.5: jump 0.18 to 4, then 5.5 to 9.5.", "0.18 + 5.5 = 5.68."],
             "“Write 9.50, then subtract from the right.”", [PVD("9.5"), SUB("9.50", "3.82")]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we divide 63 by 7.", steps=["Think: how many 7s make 63?", "Count in 7s: 7, 14, 21 ... 63.", "9 sevens: write 9."],
       point="Division is the inverse of multiplication. 9 × 7 = 63, so 63 ÷ 7 = 9.", ell="Frame: “63 ÷ 7 = 9 because 9 × 7 = 63.”",
       tier2="Use the multiplication chart: go down the 7 column to 63.", watch="Writing 8 or 7. Response: “Count the 7s to 63.”",
       tools=[{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "equalgroups", "groups": 9, "each": 7, "total": 63}],
       support=_sup(["Take 63 counters.", "Make groups of 7.", "Count the groups: 9."], ["Draw an array of 63 with 7 in each row.", "Count the rows: 9."],
                    "“How many groups of 7 make 63?”", [{"k": "array", "rows": 9, "cols": 7, "showTotal": True}])),
    gd(intro="In this box we change 2 hours into minutes.", steps=["1 hour is 60 minutes.", "2 hours: 60 + 60.", "Write 120."],
       point="1 hour is 60 minutes, so 2 hours is 2 groups of 60: 120 minutes.", ell="Frame: “2 hours is 120 minutes.”",
       tier2="Turn the minute hand around the clock twice and count in 60s.", watch="Writing 20 or 200. Response: “How many minutes in 1 hour?”",
       tools=[{"k": "clock", "time": "8:00", "to": "10:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}],
       support=_sup(["Use a clock. Start at 8:00.", "Turn the minute hand all the way around: 60 minutes, 9:00.", "Turn it around again: 120 minutes, 10:00."],
                    ["Draw a bar of 2 hours: 2 parts of 60 minutes.", "60 + 60 = 120."],
                    "“1 hour is 60 minutes. 2 hours is 2 sixties.”", [{"k": "clock", "time": "8:00", "to": "10:00"}])),
    gd(intro="In this box we round 367 to the nearest 10.", steps=["Name the tens: 360 and 370.", "Halfway is 365.", "367 is after halfway: 370."],
       point="367 is between 360 and 370. It is past halfway, so it is closer to 370.", ell="Frame: “367 is closer to 370.”",
       tier2="Count the jumps: 7 back to 360, 3 on to 370.", watch="Writing 360. Response: “Which ten is closer?”",
       tools=[{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}],
       support=_sup(["Build 367: 3 hundreds, 6 tens, 7 ones.", "3 more ones make 370. 7 ones back make 360.", "3 is fewer: 370."], ["Number line 360 to 370. Mark 365 and 367."],
                    "“After halfway, so it rounds to the next ten.”", [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}])),
    gd(intro="In this box we find the area of a rectangle.", steps=["The rectangle is 6 cm by 4 cm.", "4 rows of 6 squares.", "6 × 4 = 24 square cm."],
       point="Area is the number of unit squares that cover the shape. 4 rows of 6 squares is 24 squares.", ell="Frame: “The area is 24 square cm.”",
       tier2="Draw it on squared paper and count the squares.", watch="Writing 20 (adding the sides). Response: “Count the squares inside.”",
       tools=[{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 6, "rows": 4}],
       support=_sup(["Cover a 6 by 4 rectangle with square tiles.", "Count the rows: 4 rows of 6."], ["Draw it on squared paper. Count the squares: 24."],
                    "“Area counts the squares inside.”", [{"k": "grid", "cols": 6, "rows": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [9, 7]}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 9, "each": 7, "total": 63}],
        [{"k": "clock", "time": "8:00", "to": "10:00"}, {"k": "timeline", "start": "8:00", "end": "10:00", "ticks": 5}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}],
        [{"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}, {"k": "pvchart", "digits": 365}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}, {"k": "grid", "cols": 6, "rows": 4}],
    ],
    "prereq": [
        [{"k": "column", "op": "-", "a": "8.6", "b": "4.3", "mode": "steps"}, {"k": "pvchart", "digits": "8.6", "cols": ["O", "t"]}, {"k": "base10", "a": "8.6", "b": "4.3", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "pvchart", "digits": "4.70", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 70}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.7"]}],
        [{"k": "pvchart", "digits": "0.1", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 2, "labels": "ends", "marks": ["0.1"]}],
    ],
    "ido": [
        [{"k": "column", "op": "-", "a": "6.73", "b": "1.3", "mode": "steps"}, {"k": "pvchart", "digits": "6.73", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "6.73", "b": "1.3", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "3.18", "b": "1.6", "mode": "steps"}, {"k": "pvchart", "digits": "3.18", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "3.18", "b": "1.6", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "pvchart", "digits": "7.2", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "7.2", "b": "2.27", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "7.2", "b": "2.27", "mode": "steps"}],
    ],
    "wedo": [
        [{"k": "column", "op": "-", "a": "5.36", "b": "1.2", "mode": "steps"}, {"k": "pvchart", "digits": "5.36", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "5.36", "b": "1.2", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "7.6", "b": "2.38", "mode": "steps"}, {"k": "pvchart", "digits": "7.6", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "7.6", "b": "2.38", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "7.289", "b": "5.72", "mode": "steps"}, {"k": "pvchart", "digits": "7.289", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": "7.28", "to": "7.29", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["7.289"]}],
        [{"k": "column", "op": "-", "a": "10.00", "b": "5.55", "mode": "steps"}, {"k": "pvchart", "digits": "10.00"}, {"k": "numberline", "from": 5, "to": 10, "step": 1, "open": True, "jumps": [[5.55, 6, "0.45"], [6, 10, "4"]]}],
    ],
    "youdo": [
        [{"k": "column", "op": "-", "a": "5.36", "b": "3.5", "mode": "steps"}, {"k": "pvchart", "digits": "5.36", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "5.36", "b": "3.5", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "4.7", "b": "1.35", "mode": "steps"}, {"k": "pvchart", "digits": "4.7", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "4.7", "b": "1.35", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "9.59", "b": "1.8", "mode": "steps"}, {"k": "pvchart", "digits": "9.59", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "9.59", "b": "1.8", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "8.00", "b": "3.65", "mode": "steps"}, {"k": "pvchart", "digits": "8", "cols": ["O", "t", "h"]}, {"k": "base10", "a": 8, "b": "3.65", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "4.75", "b": "2.2", "mode": "steps"}, {"k": "pvchart", "digits": "4.75"}, {"k": "base10", "a": "4.75", "b": "2.2", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "2.6", "b": "0.52", "mode": "steps"}, {"k": "pvchart", "digits": "2.6"}, {"k": "base10", "a": "2.6", "b": "0.52", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
        [{"k": "column", "op": "-", "a": "54.3", "b": "7.2", "mode": "steps"}, {"k": "pvchart", "digits": "54.3"}, {"k": "barmodel", "mode": "partwhole", "whole": 54.3, "parts": [7.2, 14.54, "?"], "unit": "g", "answer": 32.56}],
        [{"k": "column", "op": "-", "a": "4.9", "b": "3.84", "mode": "steps"}, {"k": "pvchart", "digits": "4.9", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "4.9", "b": "3.84", "op": "-", "whole": "flat", "cols": ["O", "t", "h"]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": "8.4", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "8.4", "b": "2.15", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "-", "a": "8.40", "b": "2.15", "mode": "steps"}],
        [{"k": "pvchart", "digits": "9.5", "cols": ["O", "t", "h"]}, {"k": "base10", "a": "9.5", "b": "3.82", "op": "-", "whole": "flat", "cols": ["T", "O", "t", "h"]}, {"k": "column", "op": "-", "a": "9.50", "b": "3.82", "mode": "steps"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 9, "each": 7, "total": 63}, {"k": "array", "rows": 9, "cols": 7, "showTotal": True}),
        ({"k": "clock", "time": "8:00", "to": "10:00"}, {"k": "convert", "pair": "h-min", "rows": [1, 2]}),
        ({"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}, {"k": "numberline", "from": 360, "to": 370, "step": 1, "labels": "all", "marks": [365, 367]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "grid", "cols": 6, "rows": 4}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "8.6", "cols": ["O", "t"]}, {"k": "pvchart", "digits": "8.6", "cols": ["O", "t"]}),
        ({"k": "pvchart", "digits": "4.7", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 70}),
        ({"k": "pvchart", "digits": "0.1", "cols": ["O", "t", "h"]}, {"k": "decimalgrid", "shaded": 10}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "6.73", "cols": ["O", "t", "h"]}, [{"k": "zoomline", "n": "6.73", "from": 6, "to": 7, "levels": 2}, {"k": "pvchart", "digits": "6.73", "cols": ["O", "t", "h"]}]),
        ({"k": "pvchart", "digits": "3.18", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "3.18", "b": "1.60", "mode": "steps"}),
        ({"k": "pvchart", "digits": "7.2", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "7.20", "b": "2.27", "mode": "steps"}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": "5.36", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "5.36", "b": "1.20", "mode": "steps"}),
        ({"k": "pvchart", "digits": "7.6", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "7.60", "b": "2.38", "mode": "steps"}),
        ({"k": "pvchart", "digits": "7.289", "cols": ["O", "t", "h", "th"]}, {"k": "numberline", "from": "7.28", "to": "7.29", "step": 0.001, "decimals": 3, "labels": "ends", "marks": ["7.289"]}),
        ({"k": "coins", "bills": [10], "price": "QR 5.55"}, {"k": "numberline", "from": 5, "to": 10, "step": 1, "open": True, "jumps": [[5.55, 6, "0.45"], [6, 10, "4"]]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": "5.36", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "5.36", "b": "3.50", "mode": "steps"}),
        ({"k": "pvchart", "digits": "4.7", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "4.70", "b": "1.35", "mode": "steps"}),
        ({"k": "pvchart", "digits": "9.59", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "9.59", "b": "1.80", "mode": "steps"}),
        ({"k": "pvchart", "digits": "8", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "8.00", "b": "3.65", "mode": "steps"}),
        ({"k": "pvchart", "digits": "4.75"}, {"k": "column", "op": "-", "a": "4.75", "b": "2.20", "mode": "steps"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 2.6, "parts": [0.52, "?"], "unit": "m", "answer": 2.08}, {"k": "barmodel", "mode": "partwhole", "whole": 2.6, "parts": [0.52, "?"], "unit": "m", "answer": 2.08}),
        ({"k": "pvchart", "digits": "54.3"}, {"k": "barmodel", "mode": "partwhole", "whole": 54.3, "parts": [7.2, 14.54, "?"], "unit": "g", "answer": 32.56}),
        ({"k": "pvchart", "digits": "4.9", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "4.90", "b": "3.84", "mode": "steps"}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": "8.4", "cols": ["O", "t", "h"]}, {"k": "column", "op": "-", "a": "8.40", "b": "2.15", "mode": "steps"}),
        ({"k": "pvchart", "digits": "9.5", "cols": ["O", "t", "h"]}, [{"k": "zoomline", "n": "9.5", "from": 9, "to": 10, "levels": 1}, {"k": "pvchart", "digits": "9.5", "cols": ["O", "t", "h"]}]),
    ],
})
# ---- end best tools ----
