"""Grade 5 · Percentage of an amount – multi-step (G5 W36).
Sources: WRM Year 6 Spring Block 4 (Fractions, decimals and percentages) Step 8 teaching slides, worksheet, answers,
true or false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). Any percent is built from the one-step
percents (50%, 25%, 10%, 5%, 1%) by multiplying (30% = 3 lots of 10%), adding (15% = 10% + 5%) or subtracting
(99% = 100% − 1%). Pictures: a percent bar model and a "find 10%, then scale" ladder. Test formats practised: 4-option
multiple choice, circle all that apply, True / False, "Explain why", a 2-step money word problem with its own working
grid. Year build yb70."""
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, cq
from defs._yb70_pct import pb, ladder, SF, BAR_T, GRID_T, COL_T

WARM4 = [
    calc("6 × 45 =", "270", "Multiply", "fluency"),
    Wm(big(f"{SF(3, 10)} = {{B}}"), "0.3", "Write 3 tenths as a decimal.", "Fractions and decimals", "last year"),
    Wm(wq("For every 2 red cubes there are 3 blue cubes. There are 10 red cubes.", None, "{B} blue cubes"), "15",
       "For every 2 red cubes there are 3 blue cubes. 10 red cubes: how many blue?", "Ratio", "last month"),
    Wm(f'Circle the larger decimal.{mc(["3.6", "3.06"])}', "a) 3.6", "Which is larger: 3.6 or 3.06?", "Compare decimals", "last term"),
]

def _pb99():
    """99% shaded: a thin strip of 1% at the end of the bar is not shaded, with its label."""
    s = pb(10, top="8,000", shade=10)
    b = ('<rect x="881.2" y="90" width="8.8" height="110" fill="#ffffff" stroke="#c0392b" stroke-width="2.6" data-cell="0"/>'
         '<text x="840" y="156" font-family="Andika, sans-serif" font-size="32" font-weight="700" fill="#c0392b" text-anchor="middle">1%</text>')
    return s[:s.rindex("</svg>")] + b + s[s.rindex("</svg>"):]


PB99 = _pb99()

L = dict(
    id="G5_Percentage_of_an_amount_multi_step", warm_h=30, check_h=46,
    tools=["barmodel", "decimalgrid", "column", "multchart"],
    grade="Grade 5",
    title="Percentage of an amount – multi-step",
    ican="I can find any percent of an amount from percents I know.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 8",
    prereq=[
        dict(q=big("50% of 620 = {B}"), a="310", slide="Find 50% of 620."),
        dict(q=big("10% of 620 = {B}"), a="62", slide="Find 10% of 620."),
        dict(q=big("10% of 500 = 50<br>20% of 500 = {B}"), a="100", slide="10% of 500 is 50. Find 20% of 500."),
    ],
    intro=dict(
        vocab=[("made up of", "built from parts: 30% is 10% + 10% + 10%"), ("combine", "put together: add"),
               ("efficient", "the fewest steps")],
        svg=pb(10, top="500", cells=["50", "50", "50"] + [None] * 7, shade=3, brace=(0, 2, "30% = 150")),
        rule="Find a percent you know: 50%, 25%, 10% or 1%. Then multiply, add or subtract to make the percent you need.",
        stem="___% is made up of ___% and ___%.",
    ),
    ido=[
        dict(wide=True, prompt="Find 30% of 500.", svg=pb(10, top="500", shade=3, brace=(0, 2, "30% = ?")),
             work=frs("10% of 500 = {B}", "30% of 500 = {B}"), a="50; 150",
             notes="10% is 500 ÷ 10 = 50. 30% is made up of 3 lots of 10%: 50 × 3 = 150."),
        dict(prompt="Find 15% of 80.", svg=ladder([("100%", "80"), ("10%", "?"), ("5%", "?")], ["÷ 10", "÷ 2"]),
             work=fr("15% = 10% + 5% = {B}"), a="10% = 8, 5% = 4, 15% = 12",
             notes="10% is 8. 5% is half of 10%: 4. 15% is made up of 10% and 5%: 8 + 4 = 12."),
        dict(wide=True, prompt="Find 99% of 8,000.", svg=PB99, work=frs("1% of 8,000 = {B}", "99% = 8,000 − {B} = {B}"),
             a="80; 8,000 − 80 = 7,920", notes="99% is 1% less than the whole. 1% is 80, so 8,000 − 80 = 7,920."),
    ],
    wedo=[
        dict(prompt="Find 75% of 340.", svg=pb(4, top="340", shade=3, brace=(0, 2, "75% = ?")), work=frs("25% of 340 = {B}", "75% of 340 = {B}"),
             a="85; 255", notes="25% is 340 ÷ 4 = 85. 75% is 3 lots of 25%: 85 × 3 = 255."),
        dict(prompt="A school bag costs QR 500. Find 45% of QR 500.", work=frs("50% = QR {B}", "5% = QR {B}", "45% = QR {B}"),
             a="QR 250; QR 25; QR 225", notes="45% is 50% − 5%. 50% is QR 250, 5% is QR 25: QR 250 − QR 25 = QR 225."),
        dict(prompt="True or False? 60% of 80 = 80% of 60. Circle.", work=TF + fr("60% of 80 = {B}&nbsp;&nbsp; 80% of 60 = {B}"),
             a="True: both are 48.", notes="60% of 80: 10% = 8, × 6 = 48. 80% of 60: 10% = 6, × 8 = 48. Both are 48."),
        dict(prompt="Circle all the ways to find 90% of 400.", work=choices(["100% − 10%", "9 × 10%", "50% + 40%", "90 × 400"]),
             a="100% − 10%, 9 × 10%, 50% + 40% (all give 360)",
             notes="400 − 40 = 360. 9 × 40 = 360. 200 + 160 = 360. 90 × 400 is far too big."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Use 10% of 500 to complete.", svg=pb(10, top="500", cells=["50"] + [None] * 9, shade=1),
             work=frs("20% of 500 = {B}", "70% of 500 = {B}"), a="100; 350"),
        dict(stars=1, **cq("Find 5% of 400.", "5% of 400 =", "20")),
        dict(stars=1, prompt="Find 30% of 90.", work=frs("10% of 90 = {B}", "30% of 90 = {B}"), a="9; 27"),
        dict(stars=2, prompt="Find 15% of 300.", work=frs("10% of 300 = {B}", "5% of 300 = {B}", "15% of 300 = {B}"), a="30; 15; 45"),
        dict(stars=2, prompt="What is 55% of 1,000? Circle one.", work=mc(["55", "550", "5,500", "505"]), a="b) 550"),
        dict(stars=2, prompt="Dana says: “To find 5%, I find 10% and halve it.” Explain why Dana is right.",
             work=fr("5% is {B} of 10%, so") + lines(1), a="5% is half of 10%: 2 groups of 5% make 10%."),
        dict(stars=3, prompt="A school buys a tablet for QR 1,200. It pays 60% in March. It pays 15% in April. How much is left to pay?",
             work=frs("60% = QR {B}", "15% = QR {B}", "Left: QR {B}"), a="QR 720; QR 180; QR 300", multistep=True),
        dict(stars=3, prompt="Rashid says: “20% of 10 = 10% of 20.” Circle True or False. Explain why.",
             work=TF + fr("20% of 10 = {B}&nbsp;&nbsp; 10% of 20 = {B}") + fr("because") + lines(1),
             a="True. Both are 2. 20% of 10 is 2 groups of 1; 10% of 20 is 2.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Find 30% of 600 and 75% of 320.", work=fr("30% of 600 = {B}&nbsp;&nbsp;&nbsp; 75% of 320 = {B}"), a="180; 240"),
        dict(wide=True, prompt="Find 99% of 6,000. Show how.", work=fr("1% = {B}&nbsp;&nbsp;&nbsp; 99% = {B}"), a="60; 5,940"),
    ],
)
L["student_intro"] = "In this lesson we will find any percent of an amount. We build it from percents we know."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, tenths strips for box 2, red and blue cubes for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 8 · Percentage of an amount – multi-step"
L["guide_url"] = "https://drive.google.com/file/d/1fkIAUQBp4s50tVDnUhPxEwt_AGurvKdc/view"
L["guide"] = guide(
    one="Any percent is built from percents we know (50%, 25%, 10%, 5%, 1%) by multiplying, adding or subtracting: “___% is made up of ___% and ___%.”",
    dnm="break the percent into known parts, find each amount, then combine. Subtraction is often quickest: 99% = 100% − 1%, 45% = 50% − 5%.",
    model="A bar in 10% parts with the parts for the target percent shaded, and a “find 10%, then scale” ladder (× n, halve for 5%).",
    avoid="Always using 1% × the percent (75% = 25% × 3 is quicker); dividing by the percent number (÷ 60 for 60%); percent increase and decrease (later).",
    strands=["multiply (fluency)", "fractions and decimals (last year)", "ratio (last month)", "compare decimals (last term)"],
    checks=["50% of 620 = 310.", "10% of 620 = 62.", "10% is 50, so 20% is 100."],
    gate="if any one-step percent is shaky (50%, 25%, 10%, 1%), go back to the bar from the last lesson first.",
    vocab=[("made up of", "built from parts"), ("combine", "put together: add"), ("efficient", "the fewest steps")],
    words=["“How can you use 10% to find 30%?”", "“How is 15% made up?”", "“Is there a quicker way? Can you subtract?”",
           "“99%: how far is that from the whole?”"],
    routine="Read the percent, say what it is made up of, find each part, combine, check on the bar.",
    route=["30% = 3 lots of 10%: 150.", "15% = 10% + 5% (halve 10%): 12.", "99% = 100% − 1%: 7,920.",
           "75% = 3 lots of 25%: 255.", "45% = 50% − 5%.", "60% of 80 = 80% of 60."],
    ido_watch=["<b>15% = 10% + 10%:</b> “Shade 10% and half of the next part.”", "<b>Adds 1% 99 times:</b> “How far is 99% from 100%?”"],
    talk="Partner A says how the percent is made up, partner B finds the amounts. Compare 2 ways for the same percent.",
    wedo_watch=["<b>Says 90 × 400:</b> “Would 90% of 400 be bigger than 400?”", "<b>60% → ÷ 60:</b> “60% is 6 lots of 10%.”"],
    stuck="Draw the bar in 10 parts. Write 10% in each part. Shade the parts you need and add them.",
    indep="Check every student's first ★ problem within 2 minutes. Bar strips and grid paper on the tables.",
    skip="Protect: multiples of 10% and 15% (★, ★★). Leave the tablet story and Rashid until combining is secure.",
    exits=["180 and 240. Shows: 10% × 3 and 25% × 3.", "60, then 5,940. Shows: 100% − 1%."],
    show="Show 90% of 400 found 3 ways (100% − 10%, 9 × 10%, 50% + 40%). “Which is the most efficient? Why?”",
    stems="“___% is made up of ___% and ___%.” “___% is ___ lots of ___%.” “To find 5%, I halve 10%.” “99% = 100% − 1%.”",
    support="Bar model strips in 10 parts, a hundred square, a multiplication chart, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: made up of, combine and efficient.",
                      point="The bar is 500 in 10 parts of 50. 30% is made up of 3 parts: 50 + 50 + 50 = 150.",
                      ell="Point to each shaded part: “10%, 10%, 10%.” Say: “30% is made up of 10%, 10% and 10%.” Students echo.",
                      student="“30% is made up of 3 lots of 10%.” Choral, partner, alone.",
                      tier2="Give a bar strip in 10 parts. Write 50 in each part. Shade 3 and add.",
                      watch="Students who divide 500 by 30. Response: “How many 10% parts make 30%?”")

attach(L, {
    "prereq": [
        N("In this problem we find 50%.", "50% is half: 2 equal parts, 620 ÷ 2 = 310.", ["Halve 600: 300.", "Halve 20: 10."],
          "Frame: “50% of 620 is ___.”", "Bar in 2 parts.", "Writing 31. Response: “Half, not ÷ 20.”", tools=[BAR_T(620, 2)]),
        N("In this problem we find 10%.", "10 equal parts: 620 ÷ 10 = 62.", ["÷ 10.", "Each digit moves 1 place right."],
          "Frame: “10% of 620 is ___.”", "Place value chart.", "Writing 6.2. Response: “÷ 10 once.”",
          stuck="Gate: if one-step percents are shaky, go back to the last lesson's bar.", tools=[BAR_T(620, 10)]),
        N("In this problem we double 10%.", "20% is 2 lots of 10%: 50 × 2 = 100.", ["10% is 50.", "Double: 100."], "Frame: “20% is 2 lots of 10%.”",
          "Shade 2 parts of a bar.", "Writing 25. Response: “20% is more than 10%.”", tools=[BAR_T(500, 10)]),
    ],
    "ido": [
        N("In this problem we find 30%.", "30% is made up of 3 lots of 10%. 10% = 50, so 30% = 150.",
          ["Find 10%: 500 ÷ 10 = 50.", "30% is 3 lots: 50 × 3.", "Write 150."], "Frame: “30% is made up of 10%, 10% and 10%.”",
          "Point to the 3 shaded parts.", "Dividing by 30. Response: “How many 10% parts?”", say="“How can you use 10% to find 30%?”",
          tools=[BAR_T(500, 10)]),
        N("In this problem we find 15%.", "5% is half of 10%. 15% = 10% + 5% = 8 + 4 = 12.",
          ["10% of 80 = 8.", "5% = half of 8 = 4.", "Add: 12."], "Frame: “15% is made up of 10% and 5%.”", "Bar: 1 part and half a part.",
          "Doubling 10% (16). Response: “15% is 10% and half of 10%.”", tools=[BAR_T(80, 10)]),
        N("In this problem we subtract from 100%.", "99% is 1% less than the whole: 8,000 − 80 = 7,920.",
          ["1% = 8,000 ÷ 100 = 80.", "Take it from the whole.", "7,920."], "Frame: “99% = 100% − 1%.”", "Hundred square: shade all but 1.",
          "Finding 1% and multiplying by 99. Response: “Quicker: take 1% away.”", tools=[GRID_T(99)]),
    ],
    "wedo": [
        N("In this problem we find 75%.", "75% is 3 lots of 25%. 340 ÷ 4 = 85, 85 × 3 = 255.", ["Find 25%: ÷ 4.", "× 3."],
          "Frame: “75% is 3 lots of 25%.”", "Bar in 4 parts.", "Finding 1% then × 75. Response: “Fewer steps: 25% × 3.”", tools=[BAR_T(340, 4)]),
        N("In this problem we find 45% of money.", "45% = 50% − 5%: QR 250 − QR 25 = QR 225.", ["50% = QR 250.", "5% = half of 10% = QR 25.", "Subtract."],
          "Frame: “45% is 50% take away 5%.”", "Bar in 10 parts: shade 4 and a half.", "Adding 50% + 5%. Response: “45 is less than 50.”",
          tools=[BAR_T(500, 10, unit="QR")]),
        N("In this problem we check a statement.", "60% of 80 = 6 × 8 = 48; 80% of 60 = 8 × 6 = 48. True.",
          ["Find 60% of 80.", "Find 80% of 60.", "Compare."], "Frame: “Both are ___, so it is true.”", "2 bars in 10 parts.",
          "Guessing False. Response: “Work out both.”", tools=[BAR_T(80, 10)]),
        N("In this problem we find all the ways.", "Every way that makes 90% gives 360. 90 × 400 is not a percent.",
          ["Work out each way.", "Circle the ones that make 360."], "Frame: “90% is made up of ___.”", "Bar in 10 parts.",
          "Circling 90 × 400. Response: “Is 90% bigger or smaller than 400?”", tools=[BAR_T(400, 10)]),
    ],
    "youdo": [
        N("In this problem we use 10%.", "10% = 50. 20% = 2 × 50 = 100. 70% = 7 × 50 = 350.", ["10% is 50.", "× 2.", "× 7."],
          "Frame: “70% is 7 lots of 10%.”", "Bar in 10 parts.", "Writing 5,000 for 70%. Response: “7 × 50.”", tell="“Count the 10% parts.”",
          tools=[BAR_T(500, 10)]),
        N("In this problem we find 5% on grid paper.", "10% = 40, half of 40 = 20.", ["10% = 40.", "Halve: 20."], "Frame: “5% of 400 is ___.”",
          "Bar: half a part.", "Dividing by 5. Response: “Find 10% first.”", tell="“5% is half of 10%.”", tools=[BAR_T(400, 10)]),
        N("In this problem we find 30%.", "10% = 9; 30% = 9 × 3 = 27.", ["÷ 10.", "× 3."], "Frame: “30% of 90 is ___.”", "Bar in 10 parts.",
          "Dividing by 30. Response: “3 lots of 10%.”", tell="“Find 10% first.”", tools=[BAR_T(90, 10)]),
        N("In this problem we find 15%.", "10% = 30, 5% = 15, so 15% = 45.", ["10%.", "Halve for 5%.", "Add."], "Frame: “15% is made up of ___.”",
          "Bar: 1 part and half a part.", "Writing 60. Response: “5% is half, not double.”", tell="“10% + 5%.”", tools=[BAR_T(300, 10)]),
        N("In this problem we choose an answer.", "55% = 50% + 5% = 500 + 50 = 550.", ["50% = 500.", "5% = 50.", "Add: circle b)."],
          "Frame: “55% is made up of ___.”", "Forced choice between 550 and 5,500.", "Circling 5,500. Response: “55% is about half of 1,000.”",
          tell="“Is it about half?”", tools=[BAR_T(1000, 10)]),
        N("In this problem we explain Dana's idea.", "2 groups of 5% make 10%, so 5% is half of 10%.", ["10% is 2 lots of 5%.", "Write half."],
          "Frame: “5% is half of 10%, so ___.”", "Bar: split 1 part in 2.", "Writing double. Response: “Is 5% bigger or smaller than 10%?”",
          tell="“Use the word half.”", tools=[BAR_T(100, 10)]),
        N("In this problem we solve a money story.", "60% = QR 720, 15% = QR 180. Paid QR 900. Left: QR 1,200 − QR 900 = QR 300.",
          ["10% = QR 120.", "60% = QR 720.", "15% = QR 180.", "Subtract the total from QR 1,200."],
          "Pre-teach “pays”, “left to pay”. Frame: “QR ___ is left to pay.”", "Bar in 10 parts: shade 6, then 1 and a half.",
          "Stopping at QR 900. Response: “How much is left?”", tell="“Find each part. Then subtract.”",
          reveals="Combines percents in a 2-step story. Note: 25% is left, QR 300. Skip if overloaded.", tools=[BAR_T(1200, 10, unit="QR")]),
        N("In this problem we check Rashid.", "20% of 10 = 2 and 10% of 20 = 2. True: the percent and the number can swap.",
          ["Find 20% of 10.", "Find 10% of 20.", "Compare."], "Frame: “Both are ___, so it is true.”", "2 bars in 10 parts.",
          "Circling False. Response: “Work out both.”", tell="“Work out both first.”", reveals="Sees that a% of b = b% of a."),
    ],
    "exit": [
        N("In this problem we find 30% and 75%.", "10% of 600 = 60, × 3 = 180. 25% of 320 = 80, × 3 = 240.", ["10% × 3.", "25% × 3."],
          "Read the question aloud.", "Read aloud; no prompting.", "Dividing by 30 or 75. Note it.", reveals="Multiples of 10% and 25%."),
        N("In this problem we find 99%.", "1% = 60, 6,000 − 60 = 5,940.", ["Find 1%.", "Subtract."], "Read the question aloud.", "Read aloud.",
          "Writing 60 as the answer. Note it.", reveals="Subtraction from 100%."),
    ],
})


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _pc(whole, steps, ans, say, parts=10, shade=None):
    """steps: list of short strings (the known percents and how they combine)"""
    return SC([f"Show {whole:,} as a strip (paper or cubes) for 100%.", f"Fold or cut it into {parts} equal parts: each part is {100 // parts}% = {whole // parts:,}." if whole % parts == 0 else f"Fold it into {parts} equal parts.", *steps[:2]],
              [f"Bar model: {whole:,} on top, {parts} equal parts of {100 // parts}% below.", *steps, f"Answer: {ans}."], say,
              [{"k": "barmodel", "mode": "share", "total": whole, "groups": parts, "each": "?"}, {"k": "decimalgrid", "shaded": shade if shade is not None else 0, "show": "hidden"}])
_support(L, {
    "prereq": [_pc(620, ["50% is half: 620 ÷ 2 = 310."], "310", "“50% is half of the whole.”", parts=2, shade=50),
               _pc(620, ["10% is 1 of 10 equal parts: 620 ÷ 10 = 62."], "62", "“10% is one tenth of the whole.”", shade=10),
               _pc(500, ["10% = 50.", "20% is 2 lots of 10%: 100."], "100", "“20% is made up of 10% and 10%.”", shade=20)],
    "ido": [_pc(500, ["10% = 50.", "30% = 3 × 50 = 150."], "150", "“30% is made up of 3 lots of 10%.”", shade=30),
            _pc(80, ["10% = 8.", "5% is half of 10%: 4.", "15% = 8 + 4 = 12."], "12", "“15% is made up of 10% and 5%.”", shade=15),
            _pc(8000, ["1% = 8,000 ÷ 100 = 80.", "99% = 100% − 1% = 8,000 − 80 = 7,920."], "7,920", "“99% is the whole take away 1%.”", parts=100, shade=99)],
    "wedo": [_pc(340, ["25% = 340 ÷ 4 = 85.", "75% = 3 × 85 = 255."], "255", "“75% is made up of 3 lots of 25%.”", parts=4, shade=75),
             _pc(500, ["50% = QR 250. 5% = QR 25.", "45% = 50% − 5% = QR 225."], "QR 225", "“45% is 50% take away 5%.”", shade=45),
             _pc(80, ["60% of 80: 10% = 8, × 6 = 48.", "80% of 60: 10% = 6, × 8 = 48."], "both 48", "“Both are 6 lots of 8, or 8 lots of 6: 48.”", shade=60),
             _pc(400, ["100% − 10% = 400 − 40 = 360.", "9 × 10% = 9 × 40 = 360.", "50% + 40% = 200 + 160 = 360."], "360", "“Many ways make 90%. 90 × 400 is far too big.”", shade=90)],
    "youdo": [_pc(500, ["10% = 50.", "20% = 100; 70% = 7 × 50 = 350."], "100 and 350", "“Count the 10% parts.”", shade=70),
              _pc(400, ["10% = 40.", "5% is half: 20."], "20", "“5% is half of 10%.”", shade=5),
              _pc(90, ["10% = 9.", "30% = 3 × 9 = 27."], "27", "“30% is 3 lots of 10%.”", shade=30),
              _pc(300, ["10% = 30. 5% = 15.", "15% = 30 + 15 = 45."], "45", "“15% is 10% and 5%.”", shade=15),
              _pc(1000, ["50% = 500. 5% = 50.", "55% = 500 + 50 = 550."], "550", "“55% is 50% and 5%.”", shade=55),
              _pc(200, ["10% of 200 = 20.", "Fold the 10% part in half: 10. That is 5%."], "5% = half of 10%", "“2 groups of 5% make 10%, so 5% is half.”", shade=5),
              _pc(1200, ["10% = 120. 60% = 720. 5% = 60, so 15% = 180.", "Paid 720 + 180 = 900. Left: 1,200 − 900 = 300."], "QR 300", "“Find each part, then what is left.”", shade=75),
              _pc(10, ["20% of 10: 10% = 1, so 2.", "10% of 20: 2."], "both 2", "“Both are 2: the numbers just swap.”", shade=20)],
    "exit": [_pc(600, ["10% = 60; 30% = 180.", "75% of 320: 25% = 80; × 3 = 240."], "180 and 240", "“Build each percent from one you know.”", shade=30),
             _pc(6000, ["1% = 60.", "99% = 6,000 − 60 = 5,940."], "5,940", "“99% is the whole take away 1%.”", parts=100, shade=99)],
}, [
    dict(intro="In this box we multiply 6 by 45.", point="6 × 45 = 6 × 40 + 6 × 5 = 240 + 30 = 270.", steps=["6 × 40 = 240.", "6 × 5 = 30.", "240 + 30 = 270."],
         ell="Frame: “6 times 45 is ___.”", tier2="Area model 6 by 40 and 6 by 5.", watch="Writing 245 (6 × 40 + 5). Response: “Multiply the 5 too.”",
         tools=[{"k": "column", "op": "x", "a": 45, "b": 6}],
         support=SC(["Make 6 groups of 45 with base-10 (4 tens, 5 ones).", "Tens: 24 tens = 240. Ones: 30. Total 270."], ["Area model 6 by (40 + 5): 240 and 30."], "“Multiply the tens and the ones, then add.”",
                    [{"k": "column", "op": "x", "a": 45, "b": 6}, {"k": "array", "rows": 6, "cols": 45, "split": 40}])),
    dict(intro="In this box we write 3 tenths as a decimal.", point="3 tenths is 3 parts of 10: in the tenths place, 0.3.", steps=["Tenths go after the point.", "3 tenths = 0.3."],
         ell="Frame: “3 tenths is ___.”", tier2="Tenths strip: shade 3.", watch="Writing 3.10 or 0.03. Response: “Tenths: 1 place after the point.”",
         tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}],
         support=SC(["Shade 3 parts of a 10-part strip.", "Put 3 tenth counters on a place value chart: 0.3."], ["Number line 0 to 1 in tenths: mark 0.3."], "“3 tenths: 3 in the tenths place.”",
                    [{"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}])),
    dict(intro="In this box we use a ratio.", point="For every 2 red there are 3 blue. 10 red is 5 groups of 2, so 5 groups of 3 blue: 15.", steps=["10 ÷ 2 = 5 groups.", "5 × 3 = 15 blue."],
         ell="Frame: “For every 2 red there are 3 blue.”", tier2="Red and blue cubes in groups.", watch="Writing 11 (10 + 1). Response: “How many groups of 2 red?”",
         tools=[{"k": "datatable", "cols": ["red", "blue"], "data": [[2, 3], [4, 6], [6, 9], [8, 12], [10, "?"]], "answers": [15]}],
         support=SC(["Make groups: 2 red and 3 blue cubes in each.", "Make groups until there are 10 red: 5 groups. Count blue: 15."], ["Table: red 2, 4, 6, 8, 10; blue 3, 6, 9, 12, 15."],
                    "“Each group keeps the same ratio: 2 red to 3 blue.”", [{"k": "datatable", "cols": ["red", "blue"], "data": [[2, 3], [4, 6], [6, 9], [8, 12], [10, "?"]], "answers": [15]}])),
    dict(intro="In this box we compare 2 decimals.", point="3.6 is 3 ones and 6 tenths; 3.06 is 3 ones and 0 tenths. 6 tenths is more.", steps=["Ones are the same: 3.", "Tenths: 6 and 0.", "3.6 is larger."],
         ell="Frame: “___ is larger than ___.”", tier2="Place value chart for both.", watch="Choosing 3.06 (more digits). Response: “Compare the tenths.”",
         tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.6"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.06"}],
         support=SC(["Put 3.6 and 3.06 with counters on two place value charts.", "Same ones; 6 tenths beats 0 tenths."], ["Number line 3 to 4: 3.06 is just past 3, 3.6 is past the middle."],
                    "“More digits does not mean bigger. Compare place by place.”", [{"k": "numberline", "from": 3, "to": 4, "step": 0.1, "labels": "all", "marks": [3.06, 3.6]}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel doublenumberline percentgrid decimalgrid column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "column", "op": "x", "a": 45, "b": 6}, {"k": "array", "rows": 6, "cols": 45, "split": 40}, {"k": "pvchart", "digits": "45", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}, {"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "3/10", "show": "?", "answer": "3/10"}]}],
        [{"k": "datatable", "cols": ["red", "blue"], "data": [[2, 3], [4, 6], [6, 9], [8, 12], [10, "?"]], "answers": [15]}, {"k": "ratiotable", "rows": ["red", "blue"], "pairs": [[2, 3], [10, "?"]], "answers": [15], "moves": True}, {"k": "barchart", "cats": ["A", "B"], "vals": [2, 3], "showValues": True}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.6"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "labels": "all", "marks": [3.06, 3.6]}, {"k": "base10", "a": "3.6", "op": "show", "whole": "flat"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 620, "groups": 2, "each": 310.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 620, "step": 62, "label": "amount"}, "pairs": [[100, 620], [50, "?"]], "answers": [310]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": 620, "groups": 10, "each": 62.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 620, "step": 62, "label": "amount"}, "pairs": [[100, 620], [10, "?"]], "answers": [62]}, {"k": "percentgrid", "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": 50.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 500, "step": 50, "label": "amount"}, "pairs": [[100, 500], [10, "?"]], "answers": [50]}, {"k": "percentgrid", "shaded": 20}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": 50.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 500, "step": 50, "label": "amount"}, "pairs": [[100, 500], [30, "?"]], "answers": [150]}, {"k": "percentgrid", "shaded": 30}],
        [{"k": "barmodel", "mode": "share", "total": 80, "groups": 10, "each": 8.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 80, "step": 8, "label": "amount"}, "pairs": [[100, 80], [15, "?"]], "answers": [12]}, {"k": "percentgrid", "shaded": 15}],
        [{"k": "barmodel", "mode": "share", "total": 8000, "groups": 100, "each": "?"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 8000, "step": 800, "label": "amount"}, "pairs": [[100, 8000], [99, "?"]], "answers": [7920]}, {"k": "percentgrid", "shaded": 99}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 340, "groups": 4, "each": 85.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 340, "step": 34, "label": "amount"}, "pairs": [[100, 340], [75, "?"]], "answers": [255]}, {"k": "percentgrid", "shaded": 75}],
        [{"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": 50.0, "unit": "QR"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 500, "step": 50, "label": "amount"}, "pairs": [[100, 500], [45, "?"]], "answers": [225]}, {"k": "percentgrid", "shaded": 45}],
        [{"k": "barmodel", "mode": "share", "total": 80, "groups": 10, "each": 8.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 80, "step": 8, "label": "amount"}, "pairs": [[100, 80], [60, "?"]], "answers": [48]}, {"k": "percentgrid", "shaded": 60}],
        [{"k": "barmodel", "mode": "share", "total": 400, "groups": 10, "each": 40.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 400, "step": 40, "label": "amount"}, "pairs": [[100, 400], [90, "?"]], "answers": [360]}, {"k": "percentgrid", "shaded": 90}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": 50.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 500, "step": 50, "label": "amount"}, "pairs": [[100, 500], [10, "?"]], "answers": [50]}, {"k": "percentgrid", "shaded": 70}],
        [{"k": "barmodel", "mode": "share", "total": 400, "groups": 10, "each": 40.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 400, "step": 40, "label": "amount"}, "pairs": [[100, 400], [5, "?"]], "answers": [20]}, {"k": "percentgrid", "shaded": 5}],
        [{"k": "barmodel", "mode": "share", "total": 90, "groups": 10, "each": 9.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 90, "step": 9, "label": "amount"}, "pairs": [[100, 90], [30, "?"]], "answers": [27]}, {"k": "percentgrid", "shaded": 30}],
        [{"k": "barmodel", "mode": "share", "total": 300, "groups": 10, "each": 30.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 300, "step": 30, "label": "amount"}, "pairs": [[100, 300], [15, "?"]], "answers": [45]}, {"k": "percentgrid", "shaded": 15}],
        [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": 100.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 1000, "step": 100, "label": "amount"}, "pairs": [[100, 1000], [55, "?"]], "answers": [550]}, {"k": "percentgrid", "shaded": 55}],
        [{"k": "barmodel", "mode": "share", "total": 100, "groups": 10, "each": 10.0}, {"k": "percentgrid", "shaded": 5}, {"k": "decimalgrid", "shaded": 5, "show": "hidden"}],
        [{"k": "barmodel", "mode": "share", "total": 1200, "groups": 10, "each": 120.0, "unit": "QR"}, {"k": "percentgrid", "shaded": 75}, {"k": "decimalgrid", "shaded": 75, "show": "hidden"}],
        [{"k": "barmodel", "mode": "share", "total": 10, "groups": 10, "each": "?"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 10, "step": 1, "label": "amount"}, "pairs": [[100, 10], [20, "?"]], "answers": [2]}, {"k": "percentgrid", "shaded": 20}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": 600, "groups": 10, "each": "?"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 600, "step": 60, "label": "amount"}, "pairs": [[100, 600], [30, "?"]], "answers": [180]}, {"k": "percentgrid", "shaded": 30}],
        [{"k": "barmodel", "mode": "share", "total": 6000, "groups": 100, "each": "?"}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 6000, "step": 600, "label": "amount"}, "pairs": [[100, 6000], [99, "?"]], "answers": [5940]}, {"k": "percentgrid", "shaded": 99}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "digits": "45", "cols": ["T", "O"]}, {"k": "areamodel", "a": 45, "b": 6, "split": "place"}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": "0.3"}, {"k": "numberline", "from": 0, "to": 1, "den": 10, "labels": "ends", "marks": [{"at": "3/10", "show": "?", "answer": "3/10"}]}),
        ({"k": "cubes", "towers": [2, 3]}, {"k": "datatable", "cols": ["red", "blue"], "data": [[2, 3], [4, 6], [6, 9], [8, 12], [10, "?"]], "answers": [15]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.6"}, {"k": "numberline", "from": 3, "to": 4, "step": 0.1, "labels": "all", "marks": [3.06, 3.6]}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 620, "groups": 2, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 620, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": "?"}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 80, "groups": 10, "each": "?"}),
        ({"k": "barmodel", "mode": "share", "total": 8000, "groups": 100, "each": "?"}, {"k": "decimalgrid", "shaded": 99, "show": "hidden"}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 340, "groups": 4, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}, {"k": "barmodel", "mode": "share", "total": 80, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 9}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 10, "each": "?"}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 500, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 400, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "barmodel", "mode": "share", "total": 90, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 300, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "barmodel", "mode": "share", "total": 200, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}, {"k": "barmodel", "mode": "share", "total": 1200, "groups": 10, "each": "?"}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 2}, {"k": "barmodel", "mode": "share", "total": 10, "groups": 10, "each": "?"}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "barmodel", "mode": "share", "total": 600, "groups": 10, "each": "?"}),
        ({"k": "barmodel", "mode": "share", "total": 6000, "groups": 100, "each": "?"}, {"k": "decimalgrid", "shaded": 99, "show": "hidden"}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
