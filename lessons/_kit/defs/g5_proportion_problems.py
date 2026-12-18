"""Grade 5 · Proportion problems.
Sources: WRM Y6 Spring Block 1 (Ratio) Step 9 teaching slides, worksheet, answers, true or false, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Two amounts in proportion grow by the same multiplier: whatever we do to one
line of the double number line, we do to the other. If there is no easy jump, find 1 first (or a helpful number), then
multiply. Change units first when they are different (0.3 kg = 300 g). Prices are Qatari riyals (QR 2.68).
Test formats practised: multiple choice, "circle all that apply", True / False with "Explain", multi-step problems with
their own working grid (multistep=True). Year build yb65."""
from defs._yb65 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, dnl2, beads)

NL = lambda a, b: {"k": "numberline", "from": 0, "to": b, "step": a, "labels": "all"}
RT = lambda rule, ins: {"k": "ruletable", "rule": rule, "inputs": ins}
BAR = lambda groups, each, total="?": {"k": "barmodel", "mode": "equal", "groups": groups, "each": each, "total": total, "unit": "QR"}
MC = lambda col: {"k": "multchart", "col": col, "upTo": 12}


def D(top, bot, ut, ub, w=None):
    # picture fixes (G5): marks to scale. The step fits the longest label ("1.00" at size 42 needs about 115), so labels never run together (G5 read, slide 6)
    longest = max(len(str(x)) for x in list(top) + list(bot) if x is not None)
    return dnl2(top, bot, ut, ub, step=max(92 if len(top) > 3 else 112, int(longest * .6 * 42) + 14), fs=42, gap=66, scale=True)


WARM4 = [
    calc("9 × 6 =", "54", "Multiplication facts", "fluency"),
    Wm(big("3 km = {B} m"), "3,000", "3 km = ___ m", "Convert units", "last year"),
    calc("180 − 135 =", "45", "Angles on a line", "last month"),
    dict(calc("2/5 + 1/5 =", "3 fifths", "Add fractions", "last term"), slide="2 fifths + 1 fifth = ___"),
]

L = dict(
    id="G5_Proportion_problems", warm_h=30, check_h=46,
    tools=["numberline", "ruletable", "barmodel", "multchart"],
    grade="Grade 5",
    title="Proportion problems",
    ican="I can solve proportion problems. I do the same to both lines.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 1 · Step 9",
    prereq=[
        dict(q=wq("Find the number that matches 3.", D([0, 1, 2, 3], [0, 10, 20, None], "packs", "pens", w=460), "{B} pens"), a="30",
             slide="1 pack has 10 pens. How many pens in 3 packs?"),
        dict(q=big("4 × {B} = 12"), a="3", slide="4 × ___ = 12"),
        calc("2.68 × 3 =", "8.04", "Multiply decimals", "check"),
    ],
    intro=dict(
        vocab=[("proportion", "2 amounts that grow by the same ×"), ("double number line", "2 lines: the pairs line up"),
               ("each", "for 1")],
        svg=D([0, 1, 2, 3, 4], [0, "0.50", "1.00", "1.50", "2.00"], "pens", "QR"),
        rule="1 pen costs QR 0.50. 4 pens cost 4 times as much: QR 2.00. Do the same × to both lines. No easy jump? Find 1 first.",
        stem="If ___ cost ___, then ___ cost ___. 1 costs ___, so ___ cost ___.",
    ),
    ido=[
        dict(prompt="4 pens cost QR 2.68. Find the cost of 12 pens.", svg=D([0, 4, 12], [0, "2.68", "?"], "pens", "QR", w=480),
             work=fr("QR {B}"), a="QR 8.04",
             notes="4 to 12 is × 3. Do × 3 to the price: 2.68 × 3 = 8.04. Ring the jump on both lines.", multistep=True),
        dict(prompt="3 bread rolls cost QR 0.75. Find the cost of 5 rolls.", svg=D([0, 1, 3, 5], [0, "?", "0.75", "?"], "rolls", "QR"),
             work=fr("QR {B}"), a="QR 1.25",
             notes="3 to 5 has no easy jump. Find 1 first: 0.75 ÷ 3 = 0.25. Then × 5: QR 1.25.", multistep=True),
        dict(prompt="6 cakes need 0.3 kg of flour. Find the flour for 2 cakes in grams.", svg=D([0, 2, 6], [0, "?", "300"], "cakes", "g", w=480),
             work=fr("{B} g"), a="100 g",
             notes="Change the units first: 0.3 kg = 300 g. 6 cakes to 2 cakes is ÷ 3. 300 ÷ 3 = 100 g.", multistep=True),
    ],
    wedo=[
        dict(prompt="2 books cost QR 18. Find the cost of 6 books.", svg=D([0, 2, 6], [0, "18", "?"], "books", "QR", w=480),
             work=fr("QR {B}"), a="QR 54"),
        dict(prompt="5 apples cost QR 1.50. Khadija says: “2 apples cost QR 0.75.” Circle True or False. Explain.",
             work=TF + fr("1 apple costs QR {B}"), a="False. 1 apple costs QR 0.30, so 2 apples cost QR 0.60. Khadija halved the price.", multistep=True),
        dict(prompt="3 boxes hold 36 pencils. Find the pencils in 7 boxes.", svg=D([0, 1, 3, 7], [0, "?", "36", "?"], "boxes", "pencils"),
             work=fr("{B} pencils"), a="84", multistep=True),
        dict(prompt="8 stickers cost QR 4. Find the cost of 2 stickers. Circle it.", work=mc(["QR 2", "QR 1", "QR 0.50", "QR 8"]),
             a="b) QR 1"),
    ],
    youdo=[
        dict(stars=1, prompt="1 notebook costs QR 3. Find the cost of 5 notebooks.", svg=D([0, 1, 5], [0, "3", "?"], "books", "QR", w=480),
             work=fr("QR {B}"), a="QR 15"),
        dict(stars=1, prompt="2 bottles hold 3 liters. Find the liters in 10 bottles.", svg=D([0, 2, 10], [0, "3", "?"], "bottles", "liters", w=500),
             work=fr("{B} liters"), a="15 liters"),
        dict(stars=1, prompt="4 tickets cost QR 20. Find the cost of 2 tickets.", svg=D([0, 2, 4], [0, "?", "20"], "tickets", "QR", w=480),
             work=fr("QR {B}"), a="QR 10"),
        dict(stars=2, prompt="3 pizzas cost QR 45. Find the cost of 5 pizzas.", svg=D([0, 1, 3, 5], [0, "?", "45", "?"], "pizzas", "QR"),
             work=fr("QR {B}"), a="QR 75", multistep=True),
        dict(stars=2, prompt="1 kg of rice costs QR 6. Circle all the true sentences.",
             work=choices(["2 kg cost QR 12", "3 kg cost QR 9", "10 kg cost QR 60", "5 kg cost QR 30"]),
             a="2 kg cost QR 12; 10 kg cost QR 60; 5 kg cost QR 30"),
        dict(stars=2, prompt="6 eggs cost QR 4.80. Find the cost of 9 eggs.", svg=D([0, 3, 6, 9], [0, "?", "4.80", "?"], "eggs", "QR"),
             work=fr("QR {B}"), a="QR 7.20", multistep=True),
        dict(stars=3, prompt="5 cakes need 0.5 kg of sugar. Find the sugar for 3 cakes in grams.", svg=D([0, 1, 3, 5], [0, "?", "?", "500"], "cakes", "g"),
             work=fr("{B} g"), a="300 g", multistep=True),
        dict(stars=3, prompt="Shop A: 4 pens for QR 6. Shop B: 6 pens for QR 8.40. Which shop is cheaper for 1 pen? Explain.",
             work=choices(["Shop A", "Shop B"]) + fr("At the cheaper shop, 1 pen costs QR {B}"), a="QR 1.40 at Shop B (QR 8.40 ÷ 6); Shop A: QR 1.50 (QR 6 ÷ 4).", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="3 juices cost QR 2.40. Find the cost of 5 juices.", work=fr("QR {B}"), a="QR 4.00 (1 juice: QR 0.80)", multistep=True),
        dict(wide=True, prompt="5 pencils cost QR 3.50. Find the cost of 15 pencils.", work=fr("QR {B}"), a="QR 10.50"),
    ],
)
L["student_intro"] = "In this lesson we will solve proportion problems on a double number line. We do the same to both lines."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a meter stick for box 2, a 180° bar for box 3 and fraction strips in fifths for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 1 · Step 9 · Proportion problems"
L["guide_url"] = "https://drive.google.com/file/d/1XR_hxUGjzVK_wdzYztIOHtRpmMF-oBl2/view"
L["guide"] = guide(
    one="In proportion, 2 amounts grow by the same multiplier, so we do the same to both lines: “If ___ cost ___, then ___ cost ___. 1 costs ___, so ___ cost ___.”",
    dnm="ring the jump on the top line, then do the SAME jump on the bottom line. No easy jump? Find 1 first. Units must match first.",
    model="A double number line, labeled on both lines (pens and QR); then a ratio table.",
    avoid="Adding or subtracting to scale; mixing g and kg; formal unitary-method notation.",
    strands=["multiplication facts (fluency)", "convert units (last year)", "angles (last month)", "add fractions (last term)"],
    checks=["3 packs of 10: 30.", "4 × 3 = 12.", "2.68 × 3 = 8.04."],
    gate="if students cannot label a double number line, stop. Build one together: 1 lollipop QR 0.50, 2 lollipops QR 1.00, and so on.",
    vocab=[("proportion", "2 amounts that grow by the same ×"), ("double number line", "2 lines: the pairs line up"), ("each", "for 1")],
    words=["“What matches with ___ on the other line?”", "“What did we multiply by? Do the same to the other line.”",
           "“Is there an easy jump? If not, find 1 first.”", "“Are the units the same?”"],
    routine="Label both lines, ring the jump, do the same jump on the other line; no easy jump: find 1 first; check the units.",
    route=["Label a double number line: items on top, cost below.", "Find the multiplier: 4 to 12 is × 3.", "Do × 3 to the cost.",
           "No easy jump (3 to 5): find 1 first, then multiply.", "Change the units first (0.3 kg = 300 g).", "Then multi-step and compare problems."],
    ido_watch=["<b>Adds 8 to the price (4 + 8 = 12):</b> “4 to 12 is × 3. Do × 3 to the price.”", "<b>Forgets to change kg to g:</b> “Make the units the same first.”"],
    talk="Partner A rings the jump on the top line and says it. Partner B does the same jump on the bottom line.",
    wedo_watch=["<b>Agrees with Khadija (halves the price):</b> “5 to 2 is not ÷ 2. Find 1 apple first.”", "<b>Circles QR 2:</b> “8 to 2 is ÷ 4. Do ÷ 4 to QR 4.”"],
    stuck="Give a ready-labeled double number line. Ask only: “What did we do on the top line?”",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: find the multiplier and use it on both lines. Leave unit changes and the shop compare (★★★) until that is secure.",
    exits=["QR 4.00 (1 juice: QR 0.80).", "QR 10.50 (× 3)."],
    show="Show Khadija's “2 apples cost QR 0.75.” “Is 5 to 2 a ÷ 2? How do we find 2 apples?”",
    stems="“If ___ cost ___, then ___ cost ___.” “1 costs ___.” “We multiply both lines by ___.”",
    support="Double number line strips, a multiplication chart, place value counters for the money.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: proportion, double number line and each.",
                      point="1 pen is QR 0.50. 4 pens are 4 times as many, so they cost 4 times as much: QR 2.00. The pairs line up on the 2 lines.",
                      ell="Point to the top line (“pens”), then the bottom line (“QR”). Say “1 pen, QR 0.50” for each pair. Students echo.",
                      student="“If 1 pen costs QR 0.50, then 4 pens cost QR 2.00.” Choral, partner, alone.",
                      tier2="Use real pens and play money: put QR 0.50 under each pen.",
                      watch="Students who read across one line only. Response: “Find the partner on the other line.”")

attach(L, {
    "prereq": [
        N("In this problem we read a double number line.", "Each pack has 10 pens. 3 packs line up with 30 pens.", ["Find 3 on the top line.", "Look straight down.", "30 pens."],
          "Frame: “3 packs match 30 pens.”", "Point down from 3 with a ruler.", "Writing 3. Response: “Look at the bottom line.”", tools=[NL(10, 30)]),
        N("In this problem we find the multiplier.", "4 times what is 12? 3.", ["Count in 4s to 12.", "3 jumps."], "Frame: “4 × 3 = 12.”",
          "Multiplication chart: the 4 column.", "Writing 8 (12 − 4). Response: “Multiply, not subtract.”", tools=[MC(4)]),
        N("In this problem we multiply money.", "2.68 × 3: 2 × 3 = 6, 0.68 × 3 = 2.04, so 8.04.", ["Multiply the whole riyals.", "Multiply the dirhams.", "Add: 8.04."],
          "Frame: “2.68 × 3 = 8.04.”", "Column method on the grid.", "Writing 6.204. Response: “Line up the decimal points.”",
          tools=[{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.68"}]),
    ],
    "ido": [
        N("In this problem we find the multiplier.", "4 pens to 12 pens is × 3, so the price is × 3 too: QR 8.04.", ["Ring 4 to 12: × 3.", "Do × 3 to QR 2.68.", "QR 8.04."],
          "Frame: “If 4 pens cost QR 2.68, then 12 pens cost QR 8.04.”", "Draw 3 groups of 4 pens.", "Writing QR 10.68 (added 8). Response: “4 to 12 is × 3.”",
          say="“What did we do on the top line? Do the same below.”", tools=[RT("× 3", [4, 2.68])]),
        N("In this problem we find 1 first.", "3 to 5 has no easy jump. 1 roll: 0.75 ÷ 3 = 0.25. 5 rolls: 5 × 0.25 = 1.25.",
          ["Find 1 roll: 0.75 ÷ 3.", "QR 0.25.", "5 × 0.25 = QR 1.25."], "Frame: “1 roll costs QR 0.25, so 5 rolls cost QR 1.25.”",
          "Use 75 dirhams as 3 groups of 25 dh coins.", "Writing QR 0.77 (added 2). Response: “Find 1 roll first.”", tools=[BAR(5, 0.25)]),
        N("In this problem we change the units first.", "0.3 kg = 300 g. 6 cakes to 2 cakes is ÷ 3, so 300 g ÷ 3 = 100 g.",
          ["0.3 kg = 300 g.", "6 to 2 is ÷ 3.", "300 ÷ 3 = 100 g."], "Frame: “Same units first: 0.3 kg = 300 g.”", "A kg to g strip: 1 kg = 1,000 g.",
          "Writing 0.1. Response: “The answer is in grams.”", tools=[{"k": "convert", "pair": "kg-g", "rows": [0.3, 1]}]),
    ],
    "wedo": [
        N("In this problem we use a double number line.", "2 to 6 is × 3, so QR 18 × 3 = QR 54.", ["Ring 2 to 6: × 3.", "18 × 3 = 54."],
          "Frame: “If 2 books cost QR 18, then 6 books cost QR ___.”", "Draw 3 groups of 2 books.", "Writing QR 22 (18 + 4). Response: “× 3, not + 4.”",
          tools=[RT("× 3", [2, 18])]),
        N("In this problem we test Khadija's idea.", "5 to 2 is not ÷ 2. Find 1 apple: 1.50 ÷ 5 = 0.30. 2 apples: QR 0.60.",
          ["1 apple: 1.50 ÷ 5 = 0.30.", "2 apples: 2 × 0.30 = 0.60.", "Circle False."], "Frame: “Khadija halved the price, but 5 ÷ 2 is not 2.”",
          "Use 150 dh in coins: share them into 5 piles.", "Circling True. Response: “Is 5 halved 2?”", tools=[BAR(5, 0.30, 1.50)]),
        N("In this problem we find 1 box first.", "1 box: 36 ÷ 3 = 12 pencils. 7 boxes: 7 × 12 = 84.", ["36 ÷ 3 = 12.", "7 × 12 = 84."],
          "Frame: “1 box holds 12, so 7 boxes hold 84.”", "Draw 3 boxes with 12 in each.", "Writing 40 (36 + 4). Response: “Find 1 box first.”",
          tools=[{"k": "equalgroups", "groups": 7, "each": 12, "item": "pencils"}]),
        N("In this problem we choose the cost.", "8 stickers to 2 is ÷ 4, so QR 4 ÷ 4 = QR 1.", ["8 to 2 is ÷ 4.", "QR 4 ÷ 4 = QR 1.", "Circle b)."],
          "Frame: “8 ÷ 4 = 2, so 4 ÷ 4 = 1.”", "Share 4 coins into 4 piles of 2 stickers.", "Circling a) QR 2. Response: “8 to 2 is not ÷ 2.”"),
    ],
    "youdo": [
        N("In this problem we multiply.", "1 to 5 is × 5: QR 3 × 5 = QR 15.", ["Ring 1 to 5: × 5.", "3 × 5 = 15."], "Frame: “1 costs QR 3, so 5 cost QR ___.”",
          "Count in 3s 5 times.", "Writing QR 7 (3 + 4). Response: “× 5.”", tell="“Ring the jump. Do it on both lines.”", tools=[RT("× 5", [1, 3])]),
        N("In this problem we use liters.", "2 to 10 is × 5: 3 × 5 = 15 liters.", ["2 to 10 is × 5.", "3 × 5 = 15."], "Frame: “× 5 on both lines.”",
          "Draw 5 pairs of bottles.", "Writing 11 (3 + 8). Response: “2 to 10 is × 5.”", tell="“Same jump on both lines.”", tools=[RT("× 5", [2, 3])]),
        N("In this problem we go down.", "4 to 2 is ÷ 2: QR 20 ÷ 2 = QR 10.", ["4 to 2 is ÷ 2.", "20 ÷ 2 = 10."], "Frame: “Fewer tickets cost less.”",
          "Split 20 counters into 2 equal piles.", "Writing QR 40 (× 2). Response: “Fewer tickets: is it more or less?”", tell="“Fewer means divide.”"),
        N("In this problem we find 1 first.", "3 to 5 has no easy jump. 1 pizza: 45 ÷ 3 = 15. 5 pizzas: 75.", ["45 ÷ 3 = 15.", "5 × 15 = 75."],
          "Frame: “1 pizza costs QR 15.”", "Draw a bar of 3 parts for QR 45.", "Writing QR 47 (45 + 2). Response: “Find 1 first.”",
          tell="“No easy jump? Find 1 first.”", tools=[BAR(5, 15)]),
        N("In this problem we circle all the true sentences.", "Each kg costs QR 6: 2 kg QR 12, 10 kg QR 60, 5 kg QR 30. 3 kg is QR 18, not QR 9.",
          ["Multiply each by 6.", "Check each sentence.", "Circle all the true ones."], "Frame: “___ kg × 6 = QR ___.”", "Multiplication chart: the 6 column.",
          "Circling only 1. Response: “There may be more than 1.”", tell="“Check every sentence.”", tools=[MC(6)]),
        N("In this problem we use a helpful number.", "3 eggs is half of 6: QR 2.40. 9 eggs is 3 × 3 eggs: 3 × 2.40 = QR 7.20.",
          ["6 ÷ 2 = 3 eggs: QR 2.40.", "9 = 3 × 3 eggs.", "3 × 2.40 = 7.20."], "Frame: “3 eggs cost QR 2.40.”", "Halve with place value counters.",
          "Writing QR 7.80 (4.80 + 3). Response: “Find 3 eggs first.”", tell="“Find a helpful number, like 3.”"),
        N("In this problem we change the units.", "0.5 kg = 500 g. 1 cake: 500 ÷ 5 = 100 g. 3 cakes: 300 g.", ["0.5 kg = 500 g.", "500 ÷ 5 = 100.", "3 × 100 = 300 g."],
          "Frame: “Same units first: 0.5 kg = 500 g.”", "A kg to g strip.", "Writing 0.3. Response: “Write grams.”", tell="“Grams, not kilograms.”",
          reveals="Changes units, then scales. Skip if overloaded.", tools=[{"k": "convert", "pair": "kg-g", "rows": [0.5, 1]}]),
        N("In this problem we compare 2 shops.", "Find 1 pen in each shop: A 6 ÷ 4 = 1.50, B 8.40 ÷ 6 = 1.40. B is cheaper.",
          ["Shop A: 6 ÷ 4 = 1.50.", "Shop B: 8.40 ÷ 6 = 1.40.", "1.40 is less: Shop B."], "Frame: “1 pen costs QR ___ in Shop ___.”",
          "Do one shop at a time.", "Choosing A (fewer riyals). Response: “Compare 1 pen in each shop.”", tell="“Find 1 pen in each shop.”",
          reveals="Compares using 1 item. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we find 1 first.", "1 juice: 2.40 ÷ 3 = 0.80. 5 juices: QR 4.00.", ["2.40 ÷ 3 = 0.80.", "5 × 0.80 = 4.00."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing QR 4.40 (added 2). Note it.", reveals="Finds 1, then scales."),
        N("In this problem we scale by a multiplier.", "5 to 15 is × 3: 3.50 × 3 = QR 10.50.", ["5 to 15 is × 3.", "3.50 × 3 = 10.50."],
          "Read the question aloud.", "Read aloud.", "Writing QR 13.50 (added 10). Note it.", reveals="Uses the same multiplier on both lines."),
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

def _pr(a, pa, b, pb, unit, thing, one=None):
    """a things cost pa; find b things (pb). one: the price of 1 if we go through 1."""
    if one is None:
        k = b / a; op = f"× {k:g}" if k >= 1 else f"÷ {a / b:g}"
        steps = [f"{a} to {b} is {op}.", f"Do {op} to the other line too: {pa} {op} = {pb}."]
        tools = [RT(op, [a, b]), {"k": "numberline", "from": 0, "to": max(a, b), "step": 1, "labels": "all", "marks": [a, b]}]
    else:
        steps = [f"No easy jump from {a} to {b}: find 1 first. {pa} ÷ {a} = {one}.", f"Then × {b}: {one} × {b} = {pb}."]
        tools = [RT(f"× {one}", [1, a, b]), {"k": "barmodel", "mode": "share", "total": float(str(pa).replace(",", "")), "groups": a, "each": "?", "unit": unit}]
    return SC([f"Make {a} {thing} with cubes (or cards), each with its share of {unit} {pa} in play money / counters.", f"Add or take away {thing} until there are {b}. Move the money with them.", f"Count: {unit} {pb}." if unit == "QR" else f"Count: {pb} {unit}."],
              [f"Double number line: {thing} on top, {unit} below; 0 lines up with 0.", *steps], "“Whatever we do to one line, we do to the other. The pairs stay together.”", tools)
_support(L, {
    "prereq": [_pr(1, 10, 3, 30, "pens", "packs"),
               SC(["Take 12 counters. Make groups of 4.", "Count the groups: 3."], ["Array 4 by 3: 12."], "“4 times what makes 12?”", [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
               SC(["Play money: 3 lots of QR 2.68 (QR 2, 50 dh, 10 dh, 5 dh, 1 dh, 1 dh, 1 dh).", "Join and swap: QR 6 + QR 2.04 = QR 8.04."], ["Area model: 3 × 2 = 6, 3 × 0.6 = 1.8, 3 × 0.08 = 0.24.", "6 + 1.8 + 0.24 = 8.04."],
                  "“Multiply each place, then add.”", [{"k": "column", "op": "x", "a": "2.68", "b": "3"}])],
    "ido": [_pr(4, "2.68", 12, "8.04", "QR", "pens"), _pr(3, "0.75", 5, "1.25", "QR", "rolls", one="0.25"), _pr(6, 300, 2, 100, "g", "cakes")],
    "wedo": [_pr(2, 18, 6, 54, "QR", "books"), _pr(5, "1.50", 2, "0.60", "QR", "apples", one="0.30"), _pr(3, 36, 7, 84, "pencils", "boxes", one=12), _pr(8, 4, 2, 1, "QR", "stickers")],
    "youdo": [_pr(1, 3, 5, 15, "QR", "notebooks"), _pr(2, 3, 10, 15, "liters", "bottles"), _pr(4, 20, 2, 10, "QR", "tickets"), _pr(3, 45, 5, 75, "QR", "pizzas", one=15),
              SC(["1 kg bag = QR 6. Make 2, 3, 5 and 10 bags with QR 6 each.", "Count the money for each."], ["Table: kg 1, 2, 3, 5, 10; QR 6, 12, 18, 30, 60.", "3 kg is QR 18, not QR 9."], "“Each kg adds QR 6.”",
                 [RT("× 6", [1, 2, 3, 5, 10])]),
              _pr(6, "4.80", 9, "7.20", "QR", "eggs", one="0.80"), _pr(5, 500, 3, 300, "g", "cakes", one=100),
              SC(["Play money: share QR 6 into 4 piles (QR 1.50) and QR 8.40 into 6 piles (QR 1.40).", "Compare 1 pile from each shop."], ["Two double number lines, each down to 1 pen.", "1.40 < 1.50: Shop B."],
                 "“Find the price of 1 in each shop, then compare.”", [RT("÷ 4", [6]), RT("÷ 6", [8.4])])],
    "exit": [_pr(3, "2.40", 5, "4.00", "QR", "juices", one="0.80"), _pr(5, "3.50", 15, "10.50", "QR", "pencils")],
}, [
    dict(intro="In this box we multiply 9 by 6.", point="9 × 6 is 10 sixes take away 1 six: 60 − 6 = 54.", steps=["10 × 6 = 60.", "60 − 6 = 54."],
         ell="Frame: “9 times 6 is ___.”", tier2="Multiplication chart: the 6 column.", watch="Saying 56 or 48. Response: “10 sixes, then take one 6 away.”",
         tools=[{"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
         support=SC(["Make 10 rows of 6 cubes. Take 1 row away: 54."], ["Array 10 by 6, cross out 1 row."], "“9 sixes is 1 six less than 10 sixes.”", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    dict(intro="In this box we change km to m.", point="1 km is 1,000 m, so 3 km is 3 lots of 1,000: 3,000 m.", steps=["1 km = 1,000 m.", "3 × 1,000 = 3,000."],
         ell="Frame: “3 km is ___ m.”", tier2="Count in thousands: 1,000, 2,000, 3,000.", watch="Writing 300 or 30. Response: “1 km is 1,000 m.”",
         tools=[{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}],
         support=SC(["1 km is about 2 laps of the school track (1,000 m).", "3 km: 3 lots of 1,000 m."], ["Bar of 3 equal parts, 1,000 m each."], "“Kilo means 1,000.”", [{"k": "convert", "pair": "km-m", "rows": [1, 2, 3]}])),
    dict(intro="In this box we find the angle on a line.", point="A straight line is 180°: 180 − 135 = 45.", steps=["Count on from 135 to 140: 5.", "140 to 180: 40.", "5 + 40 = 45."],
         ell="Frame: “180 minus 135 is ___.”", tier2="Number line 135 to 180.", watch="Writing 55. Response: “Count on to 140 first.”",
         tools=[{"k": "angle", "deg": 180, "split": 135}],
         support=SC(["Lay a ruler: a straight line. Open the angle maker to 135°: the rest is 45°."], ["Number line from 135: + 5 to 140, + 40 to 180."], "“Count on to find the difference.”",
                    [{"k": "numberline", "from": 130, "to": 180, "step": 5, "labels": "all", "open": True, "jumps": [[135, 140, "+5"], [140, 180, "+40"]]}])),
    dict(intro="In this box we add fifths.", point="Same size parts: 2 fifths and 1 fifth make 3 fifths.", steps=["Both are fifths.", "2 + 1 = 3: 3 fifths."],
         ell="Frame: “2 fifths and 1 fifth is ___ fifths.”", tier2="Fraction strips in fifths.", watch="Writing 3/10. Response: “The parts stay fifths.”",
         tools=[{"k": "fractionbar", "den": 5, "shaded": 3}],
         support=SC(["Take 2 fifth strips and 1 fifth strip. Put them together: 3 fifths."], ["Bar in 5 parts: shade 2, then 1 more."], "“We count the parts. They stay fifths.”", [{"k": "fractionbar", "den": 5, "shaded": 3}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Proportion problems are Grade 6-7 (6.RP.A.3, 7.RP.A.2)."
