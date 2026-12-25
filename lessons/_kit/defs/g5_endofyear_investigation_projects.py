"""Grade 5 · End-of-year investigation projects. End-of-year review (G5 W38), custom lesson (no WRM step), CCSS 5.NBT.B.7, 5.MD.B.2, 5.MD.C.5.
3 small investigations that use the year's math in a real plan: a class party on a budget (money in QR, ×, ÷, −),
a class survey (a table, fractions of a total), and a school garden (a line plot of seedling heights in quarter inches, 5.MD.B.2; area,
perimeter, cost, a growing pattern, and choosing the best rectangle). One routine: ask a question, collect the data,
organize it, find the answer, explain. Pictures are our own: a survey table and labeled rectangles. Test formats
practised: multiple choice, True / False with "Explain", multi-step problems with their own working grid.
Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, pct_table, cuboid
from defs._yb54 import rect_lab
from lessons import lines

GRID = {"k": "grid"}
DT = {"k": "datatable"}
SURVEY = pct_table([("Football", "12"), ("Basketball", "6"), ("Swimming", "4"), ("Tennis", "2")], head=("Sport", "Students"), cw=(240, 180))
BED = rect_lab(6, 4, "m")


def seed_plot():
    """garden line plot (5.MD.B.2): 8 seedling heights in quarter inches, X marks, stacked fraction labels."""
    import svg as _svg
    F_ = 'font-family="Andika, sans-serif"'
    data = {1: 1, 2: 3, 3: 2, 4: 2}            # quarters: 1/4 x1, 1/2 x3, 3/4 x2, 1 x2
    x0, sp, base, W = 50, 110, 150, 540
    b = f'<text x="{W / 2:.0f}" y="24" {F_} font-size="22" font-weight="700" text-anchor="middle">Seedling heights (inches)</text>'
    b += f'<line x1="{x0 - 20}" y1="{base}" x2="{x0 + 4 * sp + 20}" y2="{base}" stroke="#222" stroke-width="3"/>'
    lab = {0: None, 1: (1, 4), 2: (1, 2), 3: (3, 4), 4: None}
    for i in range(5):
        x = x0 + i * sp
        b += f'<line x1="{x}" y1="{base - 9}" x2="{x}" y2="{base + 9}" stroke="#222" stroke-width="2.6"/>'
        if lab[i] is None:
            b += f'<text x="{x}" y="{base + 42}" {F_} font-size="24" text-anchor="middle">{0 if i == 0 else 1}</text>'
        else:
            n, d = lab[i]
            b += (f'<text x="{x}" y="{base + 32}" {F_} font-size="20" text-anchor="middle">{n}</text>'
                  f'<line x1="{x - 9}" y1="{base + 38}" x2="{x + 9}" y2="{base + 38}" stroke="#222" stroke-width="2"/>'
                  f'<text x="{x}" y="{base + 58}" {F_} font-size="20" text-anchor="middle">{d}</text>')
        for k in range(data.get(i, 0)):
            b += f'<text x="{x}" y="{base - 16 - k * 30}" {F_} font-size="28" font-weight="700" fill="#2a5db0" text-anchor="middle">X</text>'
    return _svg._svg(W, base + 70, b)


SEEDS = seed_plot()
LP = {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": [0.25, 0.5, 0.5, 0.5, 0.75, 0.75, 1, 1], "title": "Seedling heights (inches)"}

WARM4 = [
    calc("25 × 4 =", "100", "Multiplication facts", "fluency"),
    calc("1/4 of 60 =", "15", "Fractions of an amount", "last year"),
    Wm(wq("Find the volume. Each cube is 1 cm³.", cuboid(3, 2, 2, s=30)) + fr("{B} cm³"), "12 cm³", "Find the volume of a 3 by 2 by 2 cuboid.", "Volume", "last month"),
    calc("5,000 − 2,346 =", "2,654", "Subtract", "last term"),
]
WARM4[1]["slide"] = "1 quarter of 60 = ___"   # slide text in words (the sheet stacks 1/4 of 60)

L = dict(
    id="G5_Endofyear_investigation_projects", warm_h=30, check_h=46,
    tools=["datatable", "grid", "coins", "barchart"],
    grade="Grade 5",
    title="End-of-year investigation projects",
    ican="I can use math to plan and investigate a real project.",
    ccss="5.NBT.B.7, 5.MD.B.2, 5.MD.C.5",
    wrm="Custom end-of-year lesson · no WRM step",
    prereq=[
        calc("QR 2.50 × 4 =", "QR 10", "Multiply money", "check"),
        dict(q=wq("Find the area.", rect_lab(5, 3, "m")) + fr("{B} m²"), a="15", slide="Find the area of a 5 m by 3 m rectangle."),
        dict(q=wq("6 out of 24 students chose red. Circle the fraction.") + choices(["1/4", "1/6", "1/2"]), a="1/4", slide="6 out of 24: what fraction?"),
    ],
    intro=dict(
        vocab=[("investigate", "ask a question and find out the answer"), ("data", "the facts and numbers we collect"), ("budget", "the money we can spend")],
        svg=SURVEY,
        rule="Ask a question. Collect the data. Organize it in a table or graph. Find the answer. Explain what you found.",
        stem="I found that ___ because ___.",
    ),
    ido=[
        dict(prompt="Plan a class party. The budget is QR 200. 24 students each get 1 juice. A juice costs QR 2.50. Find the cost of the juice.",
             work=fr("QR {B}"), a="QR 60 (24 × 2.50)", notes="24 × QR 2.50: 24 × 2 = 48 and 24 × 0.50 = 12, so QR 60."),
        dict(prompt="QR 140 of the budget is left. A pizza costs QR 35. How many pizzas can we buy?", work=fr("{B} pizzas"),
             a="4 (200 − 60 = 140; 140 ÷ 35 = 4)", multistep=True, notes="The budget left: 200 − 60 = 140. 140 ÷ 35 = 4 pizzas. Check: 4 × 35 = 140."),
        dict(wide=True, prompt="Design a gift box with a volume of 24 cm³. Write 2 different boxes.", work=frs("{B} × {B} × {B} = 24", "{B} × {B} × {B} = 24"),
             a="for example 2 × 3 × 4 and 1 × 4 × 6", notes="Volume = length × width × height. Many boxes work: 2 × 3 × 4, 1 × 4 × 6, 2 × 2 × 6."),
    ],
    wedo=[
        dict(wide=True, prompt="24 students chose a sport. What fraction chose football?", svg=SURVEY, work=fr("{B}"), a="1/2 (12 out of 24 is a half)"),
        dict(wide=True, prompt="What fraction chose basketball?", svg=SURVEY, work=fr("{B}"), a="1/4 (6 out of 24 is a quarter)"),
        dict(prompt="Dalal says: “Most students chose swimming.” Circle True or False. Explain.", work=TF + lines(1), a="False. Football has the most: 12 students."),
        dict(wide=True, prompt="The class measured 8 seedlings for the garden. Find the difference between the tallest and the shortest seedling. Circle.",
             svg=SEEDS, work=mc(["1/4 inch", "3/4 inch", "1 1/4 inches"]), a="b) 3/4 inch (1 − 1/4 = 3/4)"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="A garden bed is 6 m long and 4 m wide. Find the area.", svg=BED, work=fr("{B} m²"), a="24 m²"),
        dict(stars=1, wide=True, prompt="Find the perimeter of the garden bed.", svg=BED, work=fr("{B} m"), a="20 m"),
        dict(stars=1, prompt="A fence goes around the bed (20 m). The fence costs QR 15 for each meter. Find the cost.", work=fr("QR {B}"), a="QR 300"),
        dict(stars=2, prompt="1 packet of seeds covers 3 m². How many packets do we need for 24 m²?", work=fr("{B} packets"), a="8"),
        dict(stars=2, prompt="A packet costs QR 4.50. Find the cost of 8 packets.", work=fr("QR {B}"), a="QR 36"),
        dict(stars=2, prompt="The class has QR 350. The fence is QR 300. The seeds are QR 36. Is there enough money? How much is left?",
             work=choices(["Yes", "No"]) + fr("Left: QR {B}"), a="Yes. QR 14 is left (300 + 36 = 336; 350 − 336 = 14)", multistep=True),
        dict(stars=3, prompt="A plant is 2 cm in week 1, 5 cm in week 2 and 9 cm in week 3. Find the pattern. How tall in week 5?",
             work=fr("Week 5: {B} cm"), a="20 cm (+3, +4, +5, +6: week 4 is 14, week 5 is 20)", multistep=True),
        dict(stars=3, prompt="Draw a new bed with an area of 24 m² and the shortest fence. Use whole meters. Explain.", work=fr("{B} m × {B} m"),
             a="4 m × 6 m (perimeter 20 m; 3 × 8 is 22 m, 2 × 12 is 28 m, 1 × 24 is 50 m)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="A box is 3 cm long, 2 cm wide and 5 cm tall. Find the volume.", work=fr("{B} cm³"), a="30 cm³"),
        dict(wide=True, prompt="20 students chose a color. 5 chose red. What fraction chose red?", work=fr("{B}"), a="1/4"),
    ],
)
L["student_intro"] = "In this lesson we will investigate real projects. We plan a party, a survey and a garden."

L["guide_src"] = "Our custom guide (Guide D format) · 5.NBT.B.7, 5.MD.B.2, 5.MD.C.5"
L["guide_url"] = ""
L["guide"] = guide(
    one="An investigation uses math to answer a real question: ask, collect, organize, answer, explain: “I found that ___ because ___.”",
    dnm="Every answer goes back to the question (enough money? how many packets?). Write the units: QR, m, m², cm³. Explain the choice.",
    model="A project card for each investigation: the question, a table of data, the steps on squared paper, and a sentence answer.",
    avoid="Calculating without a plan. Leaving out the units. One right answer where many work (box designs).",
    strands=["multiplication facts (fluency)", "fractions of an amount (last year)", "volume (last month)", "subtract (last term)"],
    checks=["4 × QR 2.50 = QR 10.", "Area of 5 m by 3 m = 15 m².", "6 out of 24 = 1/4."],
    gate="if students cannot multiply money (4 × QR 2.50), stop: use play money notes and coins, then write it as 4 × 2 and 4 × 0.50.",
    vocab=[("investigate", "ask a question and find out the answer"), ("data", "the facts and numbers we collect"), ("budget", "the money we can spend")],
    words=["“What is our question?”", "“What data do we need?”", "“Is there enough money? How do you know?”", "“Is there another answer that works?”"],
    routine="Read the project card. Say the question. Write the data in a table. Plan the steps on the grid. Answer in a sentence with units.",
    route=["Party: cost of juice (×).", "Party: budget left, then pizzas (−, ÷).", "Gift box: many boxes with volume 24.",
           "Survey: a table, then fractions of a total.", "Garden: read a line plot of seedling heights.", "Garden: area, perimeter, cost, then best shape."],
    ido_watch=["<b>Writes 26.50 (24 + 2.50):</b> “Each student gets 1. How many lots of 2.50?”", "<b>Divides 200 by 35:</b> “Did we spend some money already?”"],
    talk="Partner A reads the project card and says the question. Partner B plans the steps. Both solve and agree on the sentence answer.",
    wedo_watch=["<b>Writes 1/12:</b> “12 is the part. 24 is the whole. What fraction is that?”", "<b>Agrees with Dalal:</b> “Which number in the table is the greatest?”"],
    stuck="Give play money, squared paper and the data table. Do the first step together, then let the student do the next.",
    indep="Check every student's first ★ problem within 2 minutes. Read each project card aloud. Multi-step problems have a grid to plan on.",
    skip="Protect: area, perimeter, cost and the budget check. Leave the plant pattern (★★★ 7) and the best bed (★★★ 8) for students who finish.",
    exits=["3 × 2 × 5 = 30 cm³.", "5 out of 20 = 1/4."],
    show="Show 2 garden plans: 3 m × 8 m and 4 m × 6 m. “Both are 24 m². Which needs less fence? Explain.” 4 × 6: 20 m, not 22 m.",
    stems="“Our question is ___.” “I found that ___ because ___.” “There is enough money because ___.”",
    support="Play QR notes and coins, squared paper, cubes, a data table, a multiplication chart.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a bar of 4 parts for box 2, cubes for box 3 and place value counters for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: investigate, data and budget.",
                      point="The table is our data: 24 students in all, 12 chose football. 12 is half of 24, so 1/2 chose football. Data helps us answer the question.",
                      ell="Point to the table: “data”. Hold up QR 200 in play money: “budget”. Echo: “I found that ___.”",
                      student="“I found that half the class chose football.” Choral, partner, alone.",
                      tier2="Give the table with each row in a different color. Ask 1 question per row.",
                      watch="Students who read a number without the question. Response: “What did the question ask?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply money.", "4 × QR 2.50: 4 × 2 = 8 and 4 × 0.50 = 2. QR 10.", ["4 × 2 = 8.", "4 × 0.50 = 2.", "8 + 2 = 10."],
          "Frame: “4 × QR 2.50 = QR 10.”", "Play money: 4 lots of QR 2.50.", "Writing 8.20. Response: “4 lots of 50 dirhams is QR 2.”",
          tools=[{"k": "coins", "bills": [1, 1], "coins": [50]}]),
        N("In this problem we find an area.", "Area = length × width: 5 × 3 = 15 m².", ["5 × 3 = 15.", "Write m²."], "Frame: “The area is 15 m².”",
          "Squared paper: count the squares.", "Writing 16 (the perimeter). Response: “Area is inside: multiply.”", tools=[GRID]),
        N("In this problem we write a fraction.", "6 out of 24: 24 ÷ 6 = 4, so 6 is 1/4 of 24.", ["6 is the part, 24 is the whole.", "6 × 4 = 24.", "Circle 1/4."],
          "Frame: “6 out of 24 is 1/4.”", "24 counters in 4 rows of 6.", "Circling 1/6. Response: “How many 6s make 24?”"),
    ],
    "ido": [
        N("In this problem we find a cost.", "Each of 24 students gets 1 juice: 24 × QR 2.50. 24 × 2 = 48, 24 × 0.50 = 12. QR 60.",
          ["24 × 2 = 48.", "24 × 0.50 = 12.", "48 + 12 = 60."], "Frame: “The juice costs QR 60.”", "Play money: 2 lots of QR 2.50 is QR 5.",
          "Writing 26.50 (24 + 2.50). Response: “Each student gets 1. How many groups?”", say="“What is our question?”",
          tools=[{"k": "column", "op": "x", "a": "24", "b": "2.50"}]),
        N("In this problem we use the budget.", "Budget left: 200 − 60 = 140. 140 ÷ 35 = 4 pizzas. Check: 4 × 35 = 140.", ["200 − 60 = 140.", "140 ÷ 35 = 4.", "Check: 4 × 35 = 140."],
          "Frame: “We can buy 4 pizzas.”", "Count up in 35s: 35, 70, 105, 140.", "Dividing 200 by 35. Response: “Did we spend some money already?”",
          tools=[{"k": "barmodel", "mode": "group", "total": 140, "each": 35, "groups": "?"}]),
        N("In this problem we design a box.", "Volume = length × width × height = 24. Many boxes work: 2 × 3 × 4 and 1 × 4 × 6.",
          ["Think of 3 numbers that multiply to 24.", "Try 2 × 3 = 6, × 4 = 24.", "Find another."], "Frame: “2 × 3 × 4 = 24.”",
          "Build 24 cubes into different cuboids.", "3 numbers that add to 24. Response: “Volume: multiply the lengths.”", tools=[{"k": "volume", "l": 2, "w": 3, "h": 4}]),
    ],
    "wedo": [
        N("In this problem we find a fraction of a total.", "12 out of 24 is a half: 1/2.", ["Total: 24.", "12 is half of 24.", "Write 1/2."], "Frame: “12 out of 24 is 1/2.”",
          "Bar of 24 split in 2.", "Writing 12. Response: “12 students. What fraction of 24 is that?”", tools=[DT]),
        N("In this problem we find a fraction of a total.", "6 out of 24 is a quarter: 1/4.", ["24 ÷ 6 = 4.", "6 is a quarter.", "Write 1/4."], "Frame: “6 out of 24 is 1/4.”",
          "Bar of 24 split in 4.", "Writing 1/6. Response: “How many 6s make 24?”", tools=[DT]),
        N("In this problem we check Dalal.", "Football has 12, swimming has 4. The most is football.", ["Find the greatest number: 12.", "That is football.", "Circle False."],
          "Frame: “Most students chose football.”", "Bar chart of the table.", "Circling True. Response: “Which number is the greatest?”",
          tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Tennis"], "vals": [12, 6, 4, 2]}]),
        N("In this problem we read a line plot.", "Each X is 1 seedling. The tallest is at 1 inch (4 quarters), the shortest at 1 quarter inch. 4 quarters take away 1 quarter is 3 quarters.",
          ["Find the X furthest right: 1 inch.", "Find the X furthest left: 1 quarter inch.", "1 − 1 quarter = 3 quarters.", "Circle b)."],
          "Frame: “The tallest is ___. The shortest is ___. The difference is ___.” Pre-teach tallest, shortest, difference.",
          "Count the quarter jumps on the line from the shortest X to the tallest X: 3 jumps.",
          "Circling 1 1/4 (added). Response: “Difference: how far from the shortest to the tallest?”",
          tools=[LP, {"k": "fractionbar", "den": 4, "shaded": 3}]),
    ],
    "youdo": [
        N("In this problem we find an area.", "6 × 4 = 24 m².", ["Length × width.", "6 × 4 = 24."], "Frame: “The area is 24 m².”", "Squared paper sketch.",
          "Writing 20. Response: “Area is inside: multiply.”", tell="“Write m² for area.”", tools=[GRID]),
        N("In this problem we find a perimeter.", "6 + 4 + 6 + 4 = 20 m.", ["Add all 4 sides.", "20 m."], "Frame: “The perimeter is 20 m.”", "Trace around the bed.",
          "Writing 24. Response: “Perimeter is around: add the sides.”", tell="“Add all 4 sides.”", tools=[GRID]),
        N("In this problem we find a cost.", "20 m × QR 15 = QR 300.", ["20 × 15 = 300.", "Write QR."], "Frame: “The fence costs QR 300.”", "20 × 10 = 200, 20 × 5 = 100.",
          "Writing 35 (20 + 15). Response: “QR 15 for each meter. How many meters?”", tell="“Each meter costs QR 15.”"),
        N("In this problem we divide.", "24 ÷ 3 = 8 packets.", ["Each packet covers 3 m².", "24 ÷ 3 = 8."], "Frame: “We need 8 packets.”", "Count in 3s to 24.",
          "Writing 72 (24 × 3). Response: “1 packet covers 3. How many 3s in 24?”", tell="“How many 3s make 24?”"),
        N("In this problem we multiply money.", "8 × QR 4.50 = QR 36.", ["8 × 4 = 32.", "8 × 0.50 = 4.", "32 + 4 = 36."], "Frame: “8 packets cost QR 36.”",
          "Play money: 8 lots of QR 4.50.", "Writing 32.40. Response: “8 lots of 50 dirhams is QR 4.”", tell="“Multiply the riyals, then the dirhams.”"),
        N("In this problem we check the budget.", "Spend: 300 + 36 = 336. QR 350 − 336 = 14 left. Yes, there is enough.", ["300 + 36 = 336.", "350 − 336 = 14.", "Circle Yes."],
          "Frame: “There is enough. QR 14 is left.”", "Bar model: 350 whole, 300 and 36 parts.", "Circling No. Response: “Is 336 more or less than 350?”",
          tell="“Add the costs first.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 350, "parts": [300, 36, "?"]}]),
        N("In this problem we find a pattern.", "The plant grows 3, then 4, then 5 cm: +1 more each week. Week 4: 9 + 5 = 14. Week 5: 14 + 6 = 20.",
          ["Find the jumps: +3, +4.", "Next jumps: +5, +6.", "Week 5: 20 cm."], "Frame: “The jump grows by 1 each week.”", "Table: week and height.",
          "Writing 13 (+4 each week). Response: “Are the jumps the same?”", tell="“Look at the jumps, not the heights.”", reveals="Finds and extends a growing pattern."),
        N("In this problem we find the best shape.", "Beds with area 24: 1 × 24 (50 m), 2 × 12 (28 m), 3 × 8 (22 m), 4 × 6 (20 m). 4 × 6 needs the least fence.",
          ["List pairs that multiply to 24.", "Find each perimeter.", "Choose the shortest."], "Frame: “4 m × 6 m needs the least fence.”",
          "Draw each bed on squared paper.", "Choosing 1 × 24. Response: “Find the perimeter of each.”", tell="“Try every pair. Compare the fences.”",
          reveals="Same area, different perimeters."),
    ],
    "exit": [
        N("In this problem we find a volume.", "3 × 2 × 5 = 30 cm³.", ["Multiply the 3 lengths."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 10 (3 + 2 + 5). Note it.", reveals="Volume of a cuboid."),
        N("In this problem we find a fraction of a total.", "5 out of 20 is a quarter: 1/4.", ["20 ÷ 5 = 4: a quarter."], "Read the question aloud.", "Read aloud.",
          "Writing 1/5. Note it.", reveals="Fraction of a total."),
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

SPORT = {"k": "datatable", "cols": ["Sport", "Students"], "data": [["Football", 12], ["Basketball", 6], ["Swimming", 4], ["Tennis", 2]]}
def _frac(part, whole, word):
    """fraction of a total, fractions only (percent is Grade 6, 6.RP.A.3; review 6, Tim 27 Nov): stacked n/d on the card."""
    n = whole // part
    return SC([f"Take {whole} counters. Put {part} in a red group.", f"Share the {whole} into equal groups of {part}: {n} groups, so {part} is 1 of {n} equal parts.",
               f"{part} is {word} of {whole}: 1/{n}."],
              [f"Bar of {whole} split into {n} equal parts; shade 1 part ({part}).", f"Under it a fraction bar split the same way: 1 part is 1/{n}."],
              f"“{part} out of {whole} is 1 out of {n} equal parts: {word}, 1/{n}.”",
              [{"k": "barmodel", "mode": "share", "total": whole, "groups": n, "each": part}, {"k": "fractionbar", "den": n, "shaded": 1}])
def _area(l, w):
    return SC([f"Lay {l} by {w} square tiles (each 1 m² on paper) to make the bed.", f"Count the rows: {w} rows of {l} = {l * w}."], [f"Draw a {l} by {w} array on squared paper.", f"{w} × {l} = {l * w} m²."],
              "“Area counts the squares inside.”", [{"k": "array", "rows": w, "cols": l, "showTotal": True}, {"k": "grid", "cols": l + 2, "rows": w + 2}])
_support(L, {
    "prereq": [SC(["Play money: 4 lots of QR 2 notes and 50 dirham coins.", "Notes: 4 × 2 = QR 8. Coins: 4 × 50 dirhams = QR 2. Total QR 10."], ["Bar model: 4 equal parts of QR 2.50.", "Whole: QR 10."],
                  "“Multiply the riyals, then the dirhams. 100 dirhams make QR 1.”", [{"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "coins": [50, 50, 50, 50], "total": True}]),
               _area(5, 3),
               SC(["Take 24 counters. Make groups of 6: 4 groups.", "6 is 1 of the 4 equal groups: 1 quarter."], ["Bar of 24 in 4 equal parts of 6. Shade 1 part."], "“6 is one of 4 equal parts of 24.”",
                  [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "fractionbar", "den": 4, "shaded": 1}])],
    "ido": [SC(["Play money: 1 juice is QR 2.50. 24 juices: 24 notes of QR 2 and 24 coins of 50 dirhams.", "24 × QR 2 = 48. 24 × 50 dirhams = QR 12. Total QR 60."],
               ["Area model: 24 by 2 and 24 by 0.50.", "48 + 12 = 60."], "“Each student gets 1 juice, so it is 24 lots of QR 2.50.”",
               [{"k": "column", "op": "x", "a": "24", "b": "2.50"}, {"k": "barmodel", "mode": "equal", "groups": 24, "each": 2.5, "total": "?", "unit": "QR"}]),
            SC(["Play money: QR 200. Take QR 60 for the juice: QR 140 left.", "Make piles of QR 35 from QR 140: 4 piles."], ["Bar: 200 = 60 + 140.", "Bar of 140 cut into parts of 35: 4 parts."],
               "“First the money left, then how many pizzas fit.”", [{"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [60, "?"], "unit": "QR"}, {"k": "barmodel", "mode": "group", "total": 140, "each": 35, "groups": "?"}]),
            SC(["Take 24 cubes.", "Build a rectangular prism 2 long, 3 wide, 4 tall. Then try 1 by 4 by 6."], ["Draw each box with its layers: 2 × 3 = 6 in a layer, 4 layers = 24."],
               "“Volume is length × width × height. Many boxes hold 24 cubes.”", [{"k": "volume", "l": 2, "w": 3, "h": 4, "layers": True}, {"k": "volume", "l": 1, "w": 4, "h": 6}])],
    "wedo": [_frac(12, 24, "1 half"), _frac(6, 24, "1 quarter"),
             SC(["Make cube towers: 12, 6, 4 and 2 for the 4 sports.", "The tallest tower is football."], ["Draw a bar graph of the table.", "The tallest bar shows the most."],
                "“Most means the greatest number.”", [{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Tennis"], "vals": [12, 6, 4, 2]}, SPORT]),
             SC(["Lay a ruler marked in quarter inches. Put a cube above each height: 1 at 1 quarter, 3 at 1 half, 2 at 3 quarters, 2 at 1 inch.",
                 "Put a finger on the shortest cube and walk to the tallest: 3 quarter-inch jumps."],
                ["Draw the line 0 to 1 in quarters. Mark the shortest and the tallest X.", "Draw 3 jumps of 1 quarter between them: 3 quarters."],
                "“The difference is the distance from the shortest to the tallest: 4 quarters − 1 quarter = 3 quarters.”", [LP, {"k": "fractionbar", "den": 4, "shaded": 3}])],
    "youdo": [_area(6, 4),
              SC(["Walk around a 6 by 4 rectangle of tiles, counting each edge.", "6 + 4 + 6 + 4 = 20."], ["Draw the bed. Write each side length.", "Add the 4 sides: 20 m."],
                 "“Perimeter is the distance around the edge.”", [{"k": "grid", "cols": 8, "rows": 6}]),
              SC(["20 meters of fence: 20 lots of QR 15.", "Play money: 20 × QR 10 = 200 and 20 × QR 5 = 100."], ["Area model: 20 by 10 and 20 by 5.", "200 + 100 = 300."],
                 "“Each meter costs QR 15, so 20 meters cost 20 times as much.”", [{"k": "column", "op": "x", "a": 20, "b": 15}, {"k": "barmodel", "mode": "equal", "groups": 20, "each": 15, "total": "?", "unit": "QR"}]),
              SC(["Take 24 squares (24 m²).", "Cover them with packets: each packet covers 3 squares. Count the packets: 8."], ["Bar of 24 cut into parts of 3.", "8 parts."],
                 "“How many 3s fit in 24?”", [{"k": "barmodel", "mode": "group", "total": 24, "each": 3, "groups": "?"}]),
              SC(["Play money: 8 lots of QR 4.50.", "8 × QR 4 = 32. 8 × 50 dirhams = QR 4. Total QR 36."], ["Bar of 8 equal parts of QR 4.50.", "32 + 4 = 36."],
                 "“Multiply the riyals, then the dirhams.”", [{"k": "column", "op": "x", "a": "4.50", "b": 8}]),
              SC(["Play money: QR 350.", "Pay QR 300 and QR 36. Count what is left: QR 14."], ["Bar: 350 = 300 + 36 + ?.", "? = 14."], "“Add the costs, then compare with the money we have.”",
                 [{"k": "barmodel", "mode": "partwhole", "whole": 350, "parts": [300, 36, "?"], "unit": "QR"}]),
              SC(["Build cube towers: 2, 5, 9 cubes.", "Each new tower adds 1 more cube than last time: +3, +4, +5, +6."], ["Table: week 1 to 5, heights 2, 5, 9, 14, 20.", "Write the jumps under the table."],
                 "“The jump grows by 1 each week.”", [{"k": "datatable", "cols": ["Week", "Height (cm)"], "data": [[1, 2], [2, 5], [3, 9], [4, "?"], [5, "?"]], "answers": [14, 20]}]),
              SC(["Take 24 square tiles.", "Make every rectangle: 1 × 24, 2 × 12, 3 × 8, 4 × 6.", "Count around each one: 50, 28, 22, 20."],
                 ["Draw the 4 rectangles on squared paper.", "Table of side lengths and perimeters."], "“Same area, different fences. The squarest shape needs the least fence.”",
                 [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "grid", "cols": 26, "rows": 14}])],
    "exit": [SC(["Build a cuboid with cubes: 3 long, 2 wide = 6 in a layer.", "Stack 5 layers: 30."], ["Draw the layers: 6, 12, 18, 24, 30."], "“Volume counts the cubes.”",
                [{"k": "volume", "l": 3, "w": 2, "h": 5, "layers": True}]), _frac(5, 20, "1 quarter")],
}, [
    dict(intro="In this box we multiply 25 by 4.", point="4 quarters of 100: 25 + 25 + 25 + 25 = 100.", steps=["25 + 25 = 50.", "50 + 50 = 100."],
         ell="Frame: “25 times 4 is ___.”", tier2="4 coins of 25 dirhams.", watch="Writing 90 or 80. Response: “Double 25, then double 50.”",
         tools=[{"k": "coins", "coins": [25, 25, 25, 25], "total": True}],
         support=SC(["Take 4 coins of 25 dirhams.", "Together they make 100 dirhams = QR 1."], ["Bar of 100 in 4 equal parts of 25."], "“4 twenty-fives make 100.”",
                    [{"k": "coins", "coins": [25, 25, 25, 25], "total": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?"}])),
    dict(intro="In this box we find a quarter of 60.", point="A quarter is 1 of 4 equal parts: 60 ÷ 4 = 15.", steps=["Split 60 into 4 equal parts.", "1 part is 15."],
         ell="Frame: “A quarter of 60 is ___.”", tier2="60 counters in 4 cups.", watch="Writing 240 or 56. Response: “4 equal parts: share.”",
         tools=[{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?"}],
         support=SC(["Share 60 counters (6 tens) into 4 cups.", "Each cup: 15."], ["Bar of 60 in 4 equal parts.", "1 part: 15."], "“A quarter means 4 equal parts. We take 1.”",
                    [{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?"}])),
    dict(intro="In this box we find the volume.", point="One layer has 3 × 2 = 6 cubes; 2 layers: 12 cm³.", steps=["Count one layer: 6.", "2 layers: 12."],
         ell="Frame: “The volume is ___ cm³.”", tier2="Build it with cubes.", watch="Counting only the faces you see. Response: “Count the hidden cubes too.”",
         tools=[{"k": "volume", "l": 3, "w": 2, "h": 2, "layers": True}],
         support=SC(["Build a 3 by 2 layer of cubes: 6.", "Add a second layer: 12."], ["Draw the 2 layers apart: 6 + 6 = 12."], "“Volume counts every cube, the hidden ones too.”",
                    [{"k": "volume", "l": 3, "w": 2, "h": 2, "layers": True}])),
    dict(intro="In this box we subtract from 5,000.", point="5,000 has no ones, tens or hundreds: regroup 1 thousand into 10 hundreds, 1 hundred into 10 tens, 1 ten into 10 ones.",
         steps=["Regroup: 5,000 = 4 thousands, 9 hundreds, 9 tens, 10 ones.", "Ones: 10 − 6 = 4. Tens: 9 − 4 = 5.", "Hundreds: 9 − 3 = 6. Thousands: 4 − 2 = 2."],
         ell="Frame: “5,000 minus 2,346 is ___.”", tier2="Place value counters; or count on from 2,346.", watch="Writing 3,346 (took the smaller digit away). Response: “Can we take 6 from 0? Regroup.”",
         tools=[{"k": "column", "op": "-", "a": "5,000", "b": "2,346"}],
         support=SC(["Show 5,000 with 5 thousand counters.", "Swap 1 thousand for 10 hundreds, 1 hundred for 10 tens, 1 ten for 10 ones.", "Take away 2,346: 2,654 left."],
                    ["Number line: count on from 2,346 to 2,400 (+54), to 3,000 (+600), to 5,000 (+2,000).", "54 + 600 + 2,000 = 2,654."], "“Regrouping changes how 5,000 looks, not how much it is.”",
                    [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5,000"}, {"k": "numberline", "from": 2300, "to": 5000, "step": 100, "labels": "ends", "open": True,
                     "jumps": [[2346, 2400, "+54"], [2400, 3000, "+600"], [3000, 5000, "+2,000"]]}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel column grid fractionbar volume datatable (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "coins", "coins": [25, 25, 25, 25], "total": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?"}],
        [{"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?"}, {"k": "barbuilder", "target": {"mode": "share", "total": 60, "groups": 4, "each": "?", "k": "barmodel"}}, {"k": "fractionofset", "total": 60, "num": 1, "den": 4, "answer": 15}],
        [{"k": "volume", "l": 3, "w": 2, "h": 2, "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "column", "op": "-", "a": "5,000", "b": "2,346"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5,000"}, {"k": "base10", "a": 5000, "b": 2346, "op": "-"}],
    ],
    "prereq": [
        [{"k": "coins", "bills": [1, 1], "coins": [50]}, {"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "coins": [50, 50, 50, 50], "total": True}],
        [{"k": "grid"}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "multchart", "col": 5, "hit": [3, 5]}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "barbuilder", "target": {"mode": "share", "total": 24, "groups": 4, "each": 6, "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "barbuilder", "story": "Plan a class party. The budget is QR 200. 24 students each get 1 juice. A juice costs QR 2.50. Find the cost of the juice.", "target": {"mode": "equal", "groups": 24, "each": 2.5, "total": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 24, "each": 2.5, "total": "?", "unit": "QR"}, {"k": "column", "op": "x", "a": "24", "b": "2.50"}],
        [{"k": "barbuilder", "story": "QR 140 of the budget is left. A pizza costs QR 35. How many pizzas can we buy?", "target": {"mode": "group", "total": 140, "each": 35, "groups": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 140, "each": 35, "groups": "?"}],
        [{"k": "volume", "l": 2, "w": 3, "h": 4}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}, {"k": "multchart", "col": 2, "hit": [3, 2]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 2, "each": 12}, {"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "datatable"}],
        [{"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}, {"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "datatable"}],
        [{"k": "datatable", "cols": ["Sport", "Students"], "data": [["Football", 12], ["Basketball", 6], ["Swimming", 4], ["Tennis", 2]]}, {"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Tennis"], "vals": [12, 6, 4, 2]}, {"k": "cubes", "towers": [12, 6, 4, 2]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": [0.25, 0.5, 0.5, 0.5, 0.75, 0.75, 1, 1], "title": "Seedling heights (inches)"}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}],
    ],
    "youdo": [
        [{"k": "grid"}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "multchart", "col": 6, "hit": [4, 6]}],
        [{"k": "grid"}, {"k": "grid", "cols": 8, "rows": 6}],
        [{"k": "barbuilder", "story": "A fence goes around the bed (20 m). The fence costs QR 15 for each meter. Find the cost.", "target": {"mode": "equal", "groups": 20, "each": 15, "total": "?", "unit": "QR", "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 20, "each": 15, "total": "?", "unit": "QR"}, {"k": "column", "op": "x", "a": 20, "b": 15}],
        [{"k": "barbuilder", "story": "1 packet of seeds covers 3 m². How many packets do we need for 24 m²?", "target": {"mode": "group", "total": 24, "each": 3, "groups": "?", "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 24, "each": 3, "groups": "?"}],
        [{"k": "column", "op": "x", "a": "4.50", "b": 8}, {"k": "pvchart", "digits": "4.50", "cols": ["O", "t", "h"]}, {"k": "multchart", "col": 8, "hit": [4.5, 8]}],
        [{"k": "barbuilder", "story": "The class has QR 350. The fence is QR 300. The seeds are QR 36. Is there enough money? How much is left?", "target": {"mode": "partwhole", "whole": 350, "parts": [300, 36, "?"], "k": "barmodel"}}, {"k": "barmodel", "mode": "partwhole", "whole": 350, "parts": [300, 36, "?"]}],
        [{"k": "datatable", "cols": ["Week", "Height (cm)"], "data": [[1, 2], [2, 5], [3, 9], [4, "?"], [5, "?"]], "answers": [14, 20]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[2, 5, "+3"], [5, 9, "+4"], [9, 14, "+5"], [14, 20, "+6"]]}, {"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[1, 2, ""], [2, 5, ""], [3, 9, ""]]}],
        [{"k": "grid", "cols": 26, "rows": 14}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "perimeter", "sides": [6, 4, 6, 4], "show": "both", "units": True}],
    ],
    "exit": [
        [{"k": "volume", "l": 3, "w": 2, "h": 5, "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}, {"k": "multchart", "col": 3, "hit": [2, 3]}],
        [{"k": "barbuilder", "story": "20 students chose a color. 5 chose red. What fraction chose red?", "target": {"mode": "share", "total": 20, "groups": 4, "each": 5, "k": "barmodel"}}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "fractionbar", "den": 4, "shaded": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "coins", "coins": [25, 25, 25, 25], "total": True}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 25, "total": "?"}),
        ({"k": "sharemat", "total": 60, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 4, "each": "?"}),
        ({"k": "volume", "l": 3, "w": 2, "h": 2, "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "5,000"}, {"k": "numberline", "from": 2300, "to": 5000, "step": 100, "labels": "ends", "open": True, "jumps": [[2346, 2400, "+54"], [2400, 3000, "+600"], [3000, 5000, "+2,000"]]}),
    ],
    "prereq": [
        ({"k": "coins", "bills": [1, 1, 1, 1, 1, 1, 1, 1], "coins": [50, 50, 50, 50], "total": True}, {"k": "coins", "bills": [1, 1], "coins": [50]}),
        ({"k": "areatiles", "cols": 5, "rows": 3}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": "24", "cols": ["T", "O"]}, {"k": "areamodel", "a": 24, "b": 2.5, "split": "place"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 200, "parts": [60, "?"], "unit": "QR"}, {"k": "barmodel", "mode": "group", "total": 140, "each": 35, "groups": "?"}),
        ({"k": "volume", "l": 2, "w": 3, "h": 4, "layers": True}, {"k": "array", "rows": 3, "cols": 2, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": 24, "groups": 2, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 2, "each": 12}),
        ({"k": "sharemat", "total": 24, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": 6}),
        ({"k": "cubes", "towers": [12, 6, 4, 2]}, {"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Tennis"], "vals": [12, 6, 4, 2]}),
        ({"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "lineplot", "from": 0, "to": 1, "den": 4, "data": [0.25, 0.5, 0.5, 0.5, 0.75, 0.75, 1, 1], "title": "Seedling heights (inches)"}),
    ],
    "youdo": [
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
        ({"k": "areatiles", "cols": 8, "rows": 6}, {"k": "grid", "cols": 8, "rows": 6}),
        ({"k": "pvchart", "digits": "20", "cols": ["T", "O"]}, {"k": "areamodel", "a": 20, "b": 15, "split": "place"}),
        ({"k": "barmodel", "mode": "group", "total": 24, "each": 3, "groups": "?"}, {"k": "barbuilder", "story": "1 packet of seeds covers 3 m². How many packets do we need for 24 m²?", "target": {"mode": "group", "total": 24, "each": 3, "groups": "?", "k": "barmodel"}}),
        ({"k": "pvchart", "digits": "4.50", "cols": ["O", "t", "h"]}, {"k": "column", "op": "x", "a": "4.50", "b": 8}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 350, "parts": [300, 36, "?"], "unit": "QR"}, {"k": "barmodel", "mode": "partwhole", "whole": 350, "parts": [300, 36, "?"]}),
        ({"k": "datatable", "cols": ["Week", "Height (cm)"], "data": [[1, 2], [2, 5], [3, 9], [4, "?"], [5, "?"]], "answers": [14, 20]}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[2, 5, "+3"], [5, 9, "+4"], [9, 14, "+5"], [14, 20, "+6"]]}),
        ({"k": "areatiles", "cols": 6, "rows": 4}, {"k": "array", "rows": 4, "cols": 6, "showTotal": True}),
    ],
    "exit": [
        ({"k": "volume", "l": 3, "w": 2, "h": 5, "layers": True}, {"k": "array", "rows": 2, "cols": 3, "showTotal": True}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}),
    ],
})
