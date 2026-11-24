"""G4 · Measurement word problems: distance, time, mass, money and capacity. Custom CCSS lesson (4.MD.A.2), batch 5.
No White Rose step. Sources: the CCSS standard (use the four operations to solve word problems involving distances,
intervals of time, liquid volumes, masses of objects and money, including simple fractions or decimals; represent
measurement quantities with diagrams such as number lines with a measurement scale) and its EE M.EE.4.MD.2 (tell time,
solve problems with elapsed time to the hour) for the Tier 2 notes. Money is Qatari (Tim, 24 Nov): from Grade 3 riyals
with dirhams written "QR 4.50". Pictures: bar models, open time number lines, a measuring jug and price tags, our own."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import (open_line, tag, jug, rect_sides, frame, vis, finish, warm_guide, N, guide, learn_guide, hstack)
from defs._g2_w09 import bm as _bm
from defs._cc_b5 import vstack
from svg import clock as svg_clock
import svg
from defs._g2_w09 import _cell, WHOLE, PART, PART2, INK
from defs._cc_b5 import fr_txt, T


def bm(whole, parts, widths=None, W=330, h=66):
    return _bm(whole, parts, widths=widths, W=W, h=h)


def fbm(n, d, unit, k, W=330, h=66):
    """a bar model whose k equal parts are each the stacked fraction n/d with a unit (no slash text); the whole is '?'."""
    body = _cell(4, 4, W, h, "?", WHOLE)
    w = W / k
    for i in range(k):
        x = 4 + i * w
        body += f'<rect x="{x:.1f}" y="{4+h}" width="{w:.1f}" height="{h}" fill="{PART if i % 2 == 0 else PART2}" stroke="{INK}" stroke-width="2.4"/>'
        cx = x + w / 2 - 16
        body += fr_txt(cx, 4 + h + h / 2, n, d, fs=24, w="400") + T(cx + 22, 4 + h + h / 2 + 8, unit, 24, "400", INK, "start")
    return svg._svg(W + 8, 2 * h + 8, body)

PW = lambda whole, parts, unit, ans: {"k": "barmodel", "mode": "partwhole", "whole": whole, "parts": parts, "unit": unit, "answer": ans}
EQ = lambda g, e, unit: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": "?", "unit": unit, "answer": g * e}
GP = lambda t, e, unit: {"k": "barmodel", "mode": "group", "total": t, "each": e, "groups": "?", "unit": unit, "answer": t // e}
CL = lambda a, b: {"k": "clock", "time": a, "to": b}
MON = lambda price: {"k": "coins", "bills": [1, 5, 10], "coins": [50, 25], "price": price}

L = dict(
    id="G4_Measurement_word_problems", warm_h=30, check_h=46,
    tools=["barmodel", "numberline", "clock", "coins", "convert"],
    grade="Grade 4",
    title="Measurement word problems: distance, time, mass, money and capacity",
    ican="I can solve word problems about distance, time, mass, money and capacity.",
    ccss="4.MD.A.2",
    wrm="Custom CCSS lesson · #48",
    student_intro="In this lesson we will solve word problems about measures. We will draw a bar model or a number line.",
    warm4=[
        dict(q='<p class="big">6 × 7 =</p>', a="42", slide="6 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'<p class="big">2/8 + 5/8 = {BOX}</p>', a="7/8", slide="2/8 + 5/8 = ___", strand="Fractions", when="last term", calc=False),
        dict(q='<p class="big">1,000 − 365 =</p>', a="635", slide="1,000 − 365 = ___", strand="Subtract", when="last term", calc=True),
        dict(q=f'Find the area.<div class="vis">{rect_sides("7 m", "4 m", W=210, H=110)}</div>{frame(f"{BOX} m²")}', a="28 m²",
             slide="Find the area.", strand="Area", when="last month", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the grams in 1 kg.{choices([10, 100, "1,000"])}', a="1,000", slide="1 kg = ___ g: 10, 100 or 1,000?"),
        dict(q=f'Circle the minutes in 1 hour.{choices([10, 60, 100])}', a="60", slide="1 hour = ___ minutes: 10, 60 or 100?"),
        dict(q='<p class="big">350 + 475 =</p>', a="825", slide="350 + 475 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("distance", "how far"), ("mass", "how heavy"), ("capacity", "how much a container can hold")],
        svg=bm("?", [650, 650]),
        rule="Read it twice. Draw a bar model or a number line. Choose +, −, × or ÷. Write the unit with the answer.",
        stem="I know ___. I need to find ___. I will ___.",
    ),
    ido=[
        dict(multistep=False, prompt="Omar walks 650 m to school. Then Omar walks 650 m home. Find the total distance.", svg=bm("?", [650, 650]),
             work=frame(f'650 + 650 = {BOX} m'), a="1,300 m"),
        dict(multistep=False, prompt="A film starts at 4:15 p.m. It is 1 hour 30 minutes long. Find the end time.",
             svg=open_line([("4:15", 0), ("5:15", 60), ("5:45", 90)], ["1 hour", "30 min"]), work=frame(f'{BOX} p.m.'), a="5:45 p.m."),
        dict(multistep=False, prompt="A notebook costs QR&nbsp;4.50. A pen costs QR&nbsp;2.25. Find the total cost.", svg=vstack(tag("QR 4.50"), tag("QR 2.25")),
             work=frame(f'QR {BOX}'), a="QR 6.75"),
    ],
    wedo=[
        dict(multistep=True, prompt="A bag of flour has a mass of 2&nbsp;kg. Sara uses 750 g. Find the mass left.", svg=bm("2,000 g", [750, "?"], widths=[750, 1250]),
             work=frame(f'2,000 − 750 = {BOX} g'), a="1,250 g (2 kg = 2,000 g)"),
        dict(multistep=True, prompt="A jug holds 2 L of water. Each cup holds 250 mL. Find the number of cups you can fill.",
             svg=bm("2 L = 2,000 mL", [250, 250, 250, "…"], widths=[1, 1, 1, 1.6]),
             work=frame(f'{BOX} cups'), a="8 cups (2,000 ÷ 250 = 8)"),
        dict(multistep=False, prompt="Ali has QR&nbsp;10. Ali buys juice for QR&nbsp;3.75. Find the change.", svg=bm("QR 10", ["QR 3.75", "?"], widths=[3.75, 6.25]),
             work=frame(f'QR {BOX}'), a="QR 6.25"),
        dict(multistep=False, prompt="Football practice is 45 minutes each day. Find the total minutes in 4 days.", svg=bm("?", [45, 45, 45, 45]),
             work=frame(f'{BOX} minutes'), a="180 minutes (3 hours)"),
    ],
    youdo=[
        dict(stars=1, multistep=False, prompt="A bus goes 25 km to the museum. Then it goes 25 km back. Find the total distance.", svg=bm("?", [25, 25]),
             work=frame(f'{BOX} km'), a="50 km"),
        dict(stars=1, multistep=False, prompt="1 apple has a mass of 150 g. Find the mass of 4 apples.", svg=bm("?", [150, 150, 150, 150]),
             work=frame(f'{BOX} g'), a="600 g"),
        dict(stars=1, multistep=True, prompt="A bottle holds 1 L of water. Hana drinks 400 mL. Find the water left.", svg=bm("1,000 mL", [400, "?"], widths=[400, 600]),
             work=frame(f'{BOX} mL'), a="600 mL (1 L = 1,000 mL)"),
        dict(stars=2, multistep=False, prompt="Lunch starts at 11:40 a.m. It ends at 12:15 p.m. Find how long lunch is.",
             svg=open_line([("11:40", 0), ("12:00", 20), ("12:15", 35)], [None, None]), work=frame(f'{BOX} minutes'), a="35 minutes (20 + 15)"),
        dict(stars=2, multistep=False, prompt="1 notebook costs QR&nbsp;2.50. Find the cost of 3 notebooks.", svg=tag("QR 2.50"), work=frame(f'QR {BOX}'), a="QR 7.50"),
        dict(stars=2, multistep=False, prompt="A path is 3/4 km long. Kareem runs the path 2 times. Find the total distance.", svg=fbm(3, 4, "km", 2),
             work=frame(f'{BOX} km'), a="6/4"),
        dict(stars=3, multistep=True, prompt="6 books weigh 12 pounds in all. Each book weighs the same.<br>1. Find the pounds for 1 book.<br>2. Find the ounces for 1 book.",
             svg=vstack(bm("12 pounds", ["?"] * 6), tag("1 pound = 16 ounces", w=300)),
             work=frame(f'{BOX} pounds') + frame(f'{BOX} ounces'), a="2 pounds · 32 ounces (12 ÷ 6 = 2, 2 × 16 = 32)"),
        dict(stars=3, multistep=True, prompt="Omar has QR&nbsp;20. Omar buys 2 books. Each book costs QR&nbsp;6.50.<br>1. Find the total cost.<br>2. Find the change.",
             work=frame(f'cost: QR&nbsp;{BOX}') + frame(f'change: QR&nbsp;{BOX}'), a="cost QR 13 · change QR 7 (6.50 × 2 = 13, 20 − 13 = 7)"),
    ],
    exit=[
        dict(wide=True, multistep=True, prompt="A jug has 1 L of juice. Sara pours 3 cups. Each cup is 200 mL. Find the juice left.",
             work=frame(f'{BOX} mL'), a="400 mL (3 × 200 = 600, 1,000 − 600 = 400)"),
        dict(multistep=False, prompt="School starts at 7:15 a.m. Fatima comes 20 minutes early. Find the time Fatima comes.",
             work=frame(f'{BOX} a.m.'), a="6:55 a.m."),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.MD.A.2"
L["guide_url"] = ""
L["guide"] = guide(
    one="Measurement word problems use the same plan every time: read, draw a bar model or a number line, choose the operation, answer with the unit.",
    dnm="make the units match first (2 kg = 2,000 g; 1 L = 1,000 mL; 1 hour = 60 minutes). Time crosses the hour on a time number line.",
    model="Bar models for distance, mass, capacity and money; an open time number line with jumps to the next hour.",
    avoid="Subtracting times like whole numbers (12:15 − 11:40 = 75). Use the number line and jump to 12:00.",
    strands=["multiply facts", "subtract", "area", "fractions"],
    checks=["1 kg = 1,000 g.", "1 hour = 60 minutes.", "350 + 475 = 825."],
    gate="if the unit facts are not known, give the fact card (1 kg = 1,000 g, 1 L = 1,000 mL, 1 hour = 60 minutes) on the table.",
    vocab=[("distance", "how far"), ("mass", "how heavy"), ("capacity", "how much a container can hold")],
    words=["“What do we know? What do we need to find?”", "“Draw it. Which operation?”", "“What is the unit in the answer?”"],
    routine="Read it twice. Underline the numbers and the question. Draw. Choose the operation. Write the answer with the unit.",
    route=["Distance: 650 m + 650 m.", "Time: jump 1 hour, then 30 minutes.", "Money: QR 4.50 + QR 2.25."],
    ido_watch=["<b>Answer with no unit:</b> “1,300 what? Meters.”", "<b>Adding only the 30 minutes (4:45):</b> “Jump 1 hour AND 30 minutes. Use the number line.”"],
    talk="A says what we know, B says what we need to find. Together choose the operation and draw.",
    wedo_watch=["<b>2 − 750:</b> “Change 2 kg to grams first.”", "<b>Change as QR 13.75 (adding):</b> “Change is money back: subtract.”"],
    stuck="Give the bar model already drawn; students write the numbers in and choose the operation.",
    indep="Check every student's first ★ problem within 2 minutes. Fact cards, play money (QR notes, dh coins) and clocks on the tables.",
    skip="Protect: the plan (read, draw, choose, unit) on one-step problems. Leave the ★★★ two-step problems for later.",
    exits=["1,000 − 3 × 200 = 400 mL. Shows: two steps with capacity.", "7:15 back 20 minutes = 6:55 a.m. Shows: time across the hour."],
    show="“A box has a mass of 3 kg. Another box is 1,500 g. Find the total mass in grams.” (4,500 g.)",
    stems="“I know ___. I need to find ___. I will ___.” “The answer is ___ (unit).”",
    support="Fact card, bar model frames, a time number line, play money (QR notes, dh coins), a measuring jug.",
)
L["warm_guide"] = warm_guide(["multiply facts", "subtract", "area", "fractions"], "Give a multiplication chart for box 1 and grid paper for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will solve word problems about measures.",
    point="Read, draw, choose the operation, answer with the unit.",
    ell="Pre-teach distance, mass, capacity with objects: a ruler, a bag, a jug. Frame: “I know ___. I need to find ___.”",
    student="“I know ___. I need to find ___. I will ___.” Choral, partner, alone.",
    tier2="EE M.EE.4.MD.2 (tell time, elapsed time to the hour): start time problems with whole hours on a real clock.",
    watch="Choosing the operation from one key word only. Response: “Draw it first. Then choose.”")

finish(L, {
    "prereq": [
        N("We find 1 kg in grams.", "Kilo means 1,000, so 1 kilogram is 1,000 grams.", ["Hold a 1 kg bag. Say: kilo means 1,000.", "Circle 1,000."], "Frame: “1 kilogram is 1,000 grams.”",
          "Hold a 1 kg bag.", "Writing 100. Response: “Kilo means 1,000.”", stuck="Gate: give the fact card."),
        N("We find 1 hour in minutes.", "The minute hand goes once around the clock in 1 hour: 60 minutes.", ["Count the minutes around a clock: 60.", "Circle 60."],
          "Frame: “1 hour is 60 minutes.”", "Use a clock: count in 5s around it.", "Writing 100. Response: “Count around the clock.”", tools=[CL("3:00", "4:00")]),
        N("We add 350 and 475.", "Add ones, tens, hundreds; 10 of one place make 1 of the next.", ["Ones: 0 + 5 = 5.", "Tens: 5 + 7 = 12, exchange.", "Hundreds: 3 + 4 + 1 = 8."],
          "Frame: “350 plus 475 is ___.”", "Place value counters.", "Writing 725 (no exchange). Response: “12 tens: exchange 10 tens for 1 hundred.”",
          tools=[{"k": "column", "op": "+", "a": 350, "b": 475}]),
    ],
    "ido": [
        N("We find how far Omar walks.", "The bar shows 2 parts and an unknown whole, so we add.", ["Draw the bar: 650 and 650.", "650 + 650 = 1,300.", "Write 1,300 m."],
          "Pre-teach “to school” and “home” with gestures. Frame: “Omar walks ___ m.”", "Double 650: 600 + 600 and 50 + 50.",
          "Writing 1,300 with no unit. Response: “1,300 what?”", tools=[PW("?", [650, 650], "m", 1300)], say="“What do we know? What do we need?”"),
        N("We find when the film ends.", "The time line shows the time passing: jump 1 hour, then 30 minutes.", ["Start at 4:15.", "Jump 1 hour: 5:15.", "Jump 30 minutes: 5:45 p.m."],
          "Pre-teach “lasts”. Frame: “The film ends at ___.”", "Use a real clock and move the hands.", "Writing 4:45 (only 30 minutes). Response: “1 hour AND 30 minutes.”",
          tools=[CL("4:15", "5:45"), {"k": "numberline", "from": 0, "to": 90, "open": True, "jumps": [[0, 60, "1 hour"], [60, 90, "30 min"]]}]),
        N("We find the total cost.", "Total cost means both prices together, so we add.", ["Add the riyals: 4 + 2 = 6.", "Add the dirhams: 50 + 25 = 75 dirhams.", "Total: QR 6.75."],
          "Pre-teach “costs” and “total”. Frame: “The total is QR ___.”", "Play money: QR notes and dh coins.", "Writing QR 6.57. Response: “Line up the decimal points.”",
          tools=[MON("QR 6.75"), {"k": "column", "op": "+", "a": "4.50", "b": "2.25"}], student="“The total is QR 6.75.”"),
    ],
    "wedo": [
        N("We find how much flour is left.", "The whole is 2 kg and the part is in grams, so make them the same unit: 2,000 g.", ["2 kg = 2,000 g.", "2,000 − 750 = 1,250.", "Write 1,250 g."],
          "Partners: “First I change kg to g.”", "Use the fact card.", "2 − 750 or 750 − 2. Response: “Change 2 kg to grams first.”",
          tools=[PW(2000, [750, "?"], "g", 1250)]),
        N("We find how many cups of 250 mL in 2 L.", "We ask how many 250s fit in 2,000: that is division.", ["2 L = 2,000 mL.", "How many 250s in 2,000?", "4 in 1 L, so 8 in 2 L."],
          "Pre-teach “holds” and “fill”. Frame: “I can fill ___ cups.”", "Count in 250s: 250, 500, 750, 1,000.", "Writing 4 (only 1 L). Response: “The jug holds 2 L.”",
          tools=[GP(2000, 250, "mL")]),
        N("We find Ali's change.", "The bar shows a part (QR 3.75) taken from the whole (QR 10), so we subtract.", ["Change is money back.", "QR 10.00 − QR 3.75 = QR 6.25.", "Write QR 6.25."],
          "Pre-teach “change” = money back. Frame: “Ali gets QR ___ change.”", "Count up with play money: 3.75 to 4, then to 10.",
          "Adding: QR 13.75. Response: “Does Ali get more money than QR 10?”", tools=[MON("QR 3.75"), PW(10, [3.75, "?"], "QR", 6.25)]),
        N("We find the minutes in 4 days of practice.", "The bar shows 4 equal parts of 45, so we multiply.", ["45 × 4 = 180.", "180 minutes = 3 hours."],
          "Frame: “4 days of 45 minutes is ___ minutes.”", "Double 45 twice: 90, 180.", "Writing 49 (45 + 4). Response: “4 groups of 45.”",
          tools=[EQ(4, 45, "minutes")]),
    ],
    "youdo": [
        N("We find how far the bus goes.", "★ The bar shows 2 parts and an unknown whole, so we add.", ["25 + 25 = 50.", "Write 50 km."], "Frame: “The bus goes ___ km.”", "Use the bar.",
          "Writing 25 (one way).", tell="“There and back: two parts. Write km.”", tools=[PW("?", [25, 25], "km", 50)]),
        N("We find the mass of 4 apples.", "★ The bar shows 4 equal parts of 150, so we multiply.", ["150 × 4 = 600.", "Write 600 g."], "Frame: “4 apples are ___ g.”",
          "Double 150 twice: 300, 600.", "Writing 154.", tell="“4 apples, all the same: multiply.”", tools=[EQ(4, 150, "g")]),
        N("We find how much water is left.", "★ Same unit first (1 L = 1,000 mL); the bar shows a part taken away.", ["1 L = 1,000 mL.", "1,000 − 400 = 600 mL."],
          "Pre-teach “drinks” and “left”. Frame: “___ mL is left.”", "Use the jug picture from We Do.", "1 − 400. Response: “Change 1 L to mL.”",
          tell="“Look out: L and mL. Make them match.”", tools=[PW(1000, [400, "?"], "mL", 600)]),
        N("We find how long lunch is.", "★★ 12:00 is a friendly time: jump to it, then on to 12:15.", ["11:40 to 12:00: 20 minutes.", "12:00 to 12:15: 15 minutes.", "20 + 15 = 35 minutes."],
          "Frame: “Lunch is ___ minutes long.”", "Use a real clock.", "1,215 − 1,140 = 75. Response: “Jump to 12:00 first.”",
          tell="“Jump to the next hour first.”", tools=[CL("11:40", "12:15")]),
        N("We find the cost of 3 notebooks.", "★★ 3 notebooks at the same price are 3 equal groups.", ["QR 2.50 × 3 = QR 7.50.", "Write QR 7.50."], "Frame: “3 notebooks cost QR ___.”",
          "Play money: 3 groups of QR 2 and 50 dh.", "Writing QR 6.150. Response: “150 dirhams is QR 1.50.”", tell="“Add 3 groups, or multiply by 3.”",
          tools=[MON("QR 7.50"), EQ(3, 2.5, "QR")]),
        N("We find how far Kareem runs.", "★★ The bar shows 2 equal parts of 3/4: 3/4 + 3/4 = 6/4.", ["3/4 + 3/4 = 6/4.", "6/4 = 1 2/4 km."], "Frame: “Kareem runs ___ km.”",
          "Fraction bars: two 3/4 bars.", "Writing 6/8. Response: “The denominator stays 4.”", tell="“2 times: add 3/4 two times.”",
          tools=[{"k": "fractionbar", "den": 4, "shaded": 6, "bars": 2}]),
        N("We find the mass of 1 book in ounces.", "★★★ 12 pounds shared by 6 equal books is 2 pounds each. 1 pound is 16 ounces, so 2 pounds is 2 groups of 16 ounces.",
          ["Step 1: 12 ÷ 6 = 2 pounds.", "Step 2: 1 pound = 16 ounces.", "Step 3: 2 × 16 = 32 ounces."],
          "Pre-teach “weigh” = find the mass. Frame: “1 book weighs ___ ounces.”", "Shade the 6 equal parts of the bar. Then use the fact card: 1 pound = 16 ounces.",
          "Writing 2 (no convert) or 72 (12 × 6). Response: “Share first. Then convert pounds to ounces.”",
          tell="“Two steps: share the pounds, then convert to ounces.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 6, "each": "?", "total": 12, "unit": "pounds", "answer": 2}, {"k": "convert", "pair": "lb-oz", "rows": [1, 2, 3]}]),
        N("We find Omar's change.", "★★★ First the total cost (equal groups), then the change (part of QR 20).", ["Step 1: QR 6.50 × 2 = QR 13.", "Step 2: QR 20 − QR 13 = QR 7.", "Write QR 13 and QR 7."],
          "Frame: “First I find the cost. Then I find the change.”", "Play money: 2 groups of QR 6.50.", "20 − 6.50 = 13.50 (one book). Response: “Omar buys 2 books.”",
          tell="“Two steps: cost first, then change.”", tools=[EQ(2, 6.5, "QR"), PW(20, [13, "?"], "QR", 7)]),
    ],
    "exit": [
        N("We find how much juice is left.", "The bar shows 3 equal cups taken from 1,000 mL: find the cups, then the part left.", ["3 × 200 = 600 mL.", "1,000 − 600 = 400 mL."],
          "Remind once: make the units match. Draw the bar model in the grid.", "Draw the bar with them: 1,000 mL on top, 3 cups of 200 below.", "1,000 − 200 = 800 (one cup). Note who misses a step.",
          reveals="Plans two steps with capacity."),
        N("We find when Fatima comes.", "Early means an earlier time, so we jump back 20 minutes. 7:00 is a friendly time: jump back to it first.", ["7:15 back 15 minutes: 7:00.", "Back 5 more: 6:55."],
          "Read the problem aloud once.", "Allow a real clock.", "Writing 7:35 (adding) or 6:95. Note who adds.", reveals="Counts back across the hour."),
    ],
})

# ---------- CCSS test gap (G4 MD test Q3): divide, then convert pounds to ounces (branch tgaps) ----------
L["youdo"].insert(7, dict(stars=3, multistep=True, prompt="6 books have a mass of 12 pounds in all. Each book has the same mass. Find the mass of 1 book in ounces.",
    svg=bm("12 lb", ["?"] * 6), work=frame(f'1. 1 book = {BOX} pounds') + frame(f'2. 1 book = {BOX} ounces'),
    a="1. 12 ÷ 6 = 2 pounds 2. 2 × 16 = 32 ounces",
    guide=_gd(intro="In this problem 6 books share 12 pounds. We find 1 book in pounds, then change it to ounces.",
        point="★★★ Two steps. Equal parts: 12 pounds in 6 equal parts is 2 pounds each. Then convert: 1 pound is 16 ounces, "
              "so 2 pounds is 2 groups of 16 = 32 ounces. A small unit gives a bigger number.",
        steps=["Step 1: the bar is 12 pounds in 6 equal parts.", "12 ÷ 6 = 2. 1 book is 2 pounds.",
               "Step 2: 1 pound = 16 ounces.", "2 pounds = 2 × 16 = 32 ounces.", "Write 32 ounces."],
        tools=[GP(12, 2, "pounds"), EQ(2, 16, "ounces")],
        tell="“Find 1 book first. Then change pounds to ounces.”",
        ell="Frame: “1 book is ___ pounds. ___ pounds is ___ ounces.”",
        tier2="Share 12 cubes into 6 cups: 2 each. Then show the pound bar of 16 ounces, 2 times.",
        watch="Stopping at 2 (pounds) or writing 12 × 16. Response: “What unit does the question ask for? Is it 1 book or all 6?”")))
