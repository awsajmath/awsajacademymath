"""G5 · Convert customary units of weight and capacity. Custom CCSS lesson (5.MD.A.1), L8 build 3 (Tim, 12 Dec:
"Build all 4 as shown"; mockup /mnt/project-files/large/L8/build3/4-g5-customary-conversions.png).
Replaces the UK lesson g5-imperial-measures in the G5 MD week 19 slot (its folder stays). Sources: the CCSS standard
(convert among different-sized standard measurement units within one system), here for customary weight and capacity:
16 ounces = 1 pound, 2,000 pounds = 1 ton, 2 cups = 1 pint, 2 pints = 1 quart, 4 quarts = 1 gallon (1 gallon = 16 cups).
Tons are in Learn and the Harder (★★★) problems only (Tim's choice 2: Learn + Harder). One idea per slide: big unit to
small unit, multiply; small unit to big unit, divide. Pictures: our own facts card, gallon bar and conversion tables."""
import svg
from lessons import BOX, choices, _gd
from defs._cc_b5 import conv_table, frame, finish, warm_guide, N, guide, learn_guide, T, INK, FILL

CV = lambda n, each, unit: {"k": "barmodel", "mode": "equal", "groups": n, "each": each, "total": "?", "unit": unit, "answer": n * each}
GP = lambda total, each, unit: {"k": "barmodel", "mode": "group", "total": total, "each": each, "groups": "?", "unit": unit, "answer": total // each}
CT = lambda pair, *rows: {"k": "convert", "pair": pair, "rows": list(rows)}
MC = lambda c: {"k": "multchart", "col": c}
NLJ = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}


def gallon_bar(W=560, h=48, labels=True):
    """1 gallon on top, then 4 quarts, 8 pints, 16 cups: each row the same length (the mockup's gallon bar)."""
    rows = [("1 gallon", 1, "#cfe3f7"), ("1 quart", 4, FILL["orange"]), ("1 pint", 8, FILL["green"]), ("c", 16, FILL["yellow"])]
    b = ""
    for r, (lab, n, col) in enumerate(rows):
        y = 6 + r * h
        w = (W - 12) / n
        for i in range(n):
            x = 6 + i * w
            b += f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
            b += T(x + w / 2, y + h / 2 + 8, lab, 22 if n < 8 else (18 if n == 8 else 20), "700")
    H = 6 + 4 * h
    if labels:
        b += T(W / 2, H + 34, "1 gallon = 4 quarts = 8 pints = 16 cups", 24)
        H += 44
    return svg._svg(W, H + 6, b)


def facts_card(W=360):
    """the unit facts: weight (yellow) and capacity (blue)."""
    b = (f'<rect x="4" y="4" width="{W - 8}" height="104" rx="8" fill="#fff6d6" stroke="{INK}" stroke-width="2.4"/>'
         + T(18, 32, "WEIGHT", 18, "700", fill="#8a5a00", anchor="start")
         + T(18, 64, "1 pound (lb) = 16 ounces (oz)", 23, anchor="start")
         + T(18, 94, "1 ton (T) = 2,000 pounds", 23, anchor="start")
         + f'<rect x="4" y="120" width="{W - 8}" height="134" rx="8" fill="#e3f0fb" stroke="{INK}" stroke-width="2.4"/>'
         + T(18, 148, "CAPACITY", 18, "700", fill="#1f4e8c", anchor="start")
         + T(18, 180, "1 gallon (gal) = 4 quarts (qt)", 23, anchor="start")
         + T(18, 211, "1 quart = 2 pints (pt)", 23, anchor="start")
         + T(18, 242, "1 pint = 2 cups (c)", 23, anchor="start"))
    return svg._svg(W, 258, b)


def learn_pic():
    import re
    a, g = facts_card(), gallon_bar(W=520)
    wa, ha = 360, 258
    wg, hg = 520, int(re.search(r'height="(\d+)"', g).group(1))
    inner = lambda s: re.sub(r'^<svg[^>]*>|</svg>$', '', s)
    body = (f'<svg x="0" y="0" width="{wa}" height="{ha}" viewBox="0 0 {wa} {ha}">{inner(a)}</svg>'
            f'<svg x="{wa + 30}" y="{(ha - hg) / 2:.0f}" width="{wg}" height="{hg}" viewBox="0 0 {wg} {hg}">{inner(g)}</svg>')
    return svg._svg(wa + 30 + wg, ha, body)


L = dict(
    id="G5_Convert_customary_units_of_weight_and_capacity", warm_h=30, check_h=46,
    tools=["convert", "barmodel", "multchart", "numberline"],
    grade="Grade 5",
    title="Convert customary units of weight and capacity",
    ican="I can convert ounces, pounds and tons, and cups, pints, quarts and gallons.",
    ccss="5.MD.A.1",
    wrm="Custom CCSS lesson · L8 build 3",
    student_intro="In this lesson we will convert weight and capacity between customary units.",
    warm4=[
        dict(q='<p class="big">16 × 4 =</p>', a="64", slide="16 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'<p class="big">3/4 of 12 = {BOX}</p>', a="9", slide="3/4 of 12 = ___", strand="Fractions", when="last month", calc=False),
        dict(q='<p class="big">2,450 + 1,375 =</p>', a="3,825", slide="2,450 + 1,375 = ___", strand="Add", when="last term", calc=True),
        dict(q='<p class="big">48 ÷ 4 =</p>', a="12", slide="48 ÷ 4 = ___", strand="Divide", when="last week", calc=True),
    ],
    prereq=[
        dict(q=f'Circle the ounces in 1 pound.{choices([8, 12, 16])}', a="16", slide="1 pound = ___ ounces: 8, 12 or 16?"),
        dict(q=f'Circle the quarts in 1 gallon.{choices([2, 4, 8])}', a="4", slide="1 gallon = ___ quarts: 2, 4 or 8?"),
        dict(q='<p class="big">6 × 16 =</p>', a="96", slide="6 × 16 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("convert", "change to a different unit"), ("pound (lb)", "16 ounces"), ("gallon (gal)", "4 quarts")],
        svg=learn_pic(),
        rule="Big unit to small unit: multiply. Small unit to big unit: divide.",
        stem="1 ___ = ___ ___. So ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Convert 2 pounds to ounces. Use the table.", svg=conv_table(["pounds", "ounces"], [[1, 16], [2, None]]),
             work=frame(f'2 × 16 = {BOX}') + frame(f'2 pounds = {BOX} ounces'), a="32"),
        dict(prompt="Convert 3 gallons to quarts.", svg=conv_table(["gallons", "quarts"], [[1, 4], [2, 8], [3, None]]),
             work=frame(f'3 × 4 = {BOX}') + frame(f'3 gallons = {BOX} quarts'), a="12"),
        dict(prompt="Convert 8 cups to pints.", svg=conv_table(["pints", "cups"], [[1, 2], [2, 4], [None, 8]]),
             work=frame(f'8 ÷ 2 = {BOX}') + frame(f'8 cups = {BOX} pints'), a="4 (8 ÷ 2 = 4)"),
    ],
    wedo=[
        dict(prompt="Convert 3 pounds to ounces. Use the table.", svg=conv_table(["pounds", "ounces"], [[1, 16], [2, 32], [3, None]]),
             work=frame(f'3 × 16 = {BOX}') + frame(f'3 pounds = {BOX} ounces'), a="48"),
        dict(prompt="Convert 5 quarts to pints.", work=frame(f'5 × 2 = {BOX}') + frame(f'5 quarts = {BOX} pints'), a="10"),
        dict(prompt="Convert 32 ounces to pounds.", svg=conv_table(["pounds", "ounces"], [[1, 16], [None, 32]]),
             work=frame(f'32 ÷ 16 = {BOX}') + frame(f'32 ounces = {BOX} pounds'), a="2"),
        dict(prompt="Convert 1 gallon to cups. Use the gallon bar.", svg=gallon_bar(W=480, labels=False), work=frame(f'1 gallon = {BOX} cups'), a="16"),
    ],
    youdo=[
        dict(stars=1, prompt="Convert 4 pounds to ounces.", svg=conv_table(["pounds", "ounces"], [[1, 16], [4, None]]), work=frame(f'4 pounds = {BOX} ounces'), a="64"),
        dict(stars=1, prompt="Convert 6 pints to cups.", work=frame(f'6 pints = {BOX} cups'), a="12"),
        dict(stars=1, prompt="Convert 2 gallons to quarts.", svg=conv_table(["gallons", "quarts"], [[1, 4], [2, None]]), work=frame(f'2 gallons = {BOX} quarts'), a="8"),
        dict(stars=2, prompt="A water cooler holds 12 quarts. How many gallons is that?", svg=conv_table(["gallons", "quarts"], [[1, 4], [2, 8], [None, 12]]),
             work=frame(f'12 ÷ 4 = {BOX}') + frame(f'12 quarts = {BOX} gallons'), a="3 (12 ÷ 4 = 3)"),
        dict(stars=2, prompt="Convert 48 ounces to pounds.", work=frame(f'48 ounces = {BOX} pounds'), a="3 (48 ÷ 16 = 3)"),
        dict(stars=2, prompt="Compare. Circle >, < or =.", work='<p class="big">3 pints ○ 5 cups</p>' + choices([">", "<", "="]), a="> (3 pints = 6 cups)"),
        dict(stars=3, prompt="A truck carries 3 tons. 1 ton = 2,000 pounds. How many pounds is that?", work=frame(f'3 tons = {BOX} pounds'), a="6,000 (3 × 2,000)"),
        dict(stars=3, multistep=True, prompt="Mona has 2 gallons of juice. How many pints is that? 1. Gallons to quarts. 2. Quarts to pints.",
             work=frame(f'2 gallons = {BOX} quarts') + frame(f'{BOX} quarts = {BOX} pints'), a="16 pints (2 × 4 = 8 quarts, 8 × 2 = 16 pints)"),
        dict(stars=3, multistep=True, prompt="A bag of rice weighs 2 pounds 4 ounces. How many ounces is that?", work=frame(f'{BOX} ounces'),
             a="36 ounces (2 × 16 = 32, 32 + 4 = 36)"),
    ],
    exit=[
        dict(wide=True, prompt="1 pound = 16 ounces. Convert 5 pounds to ounces.", work=frame(f'5 × 16 = {BOX}') + frame(f'5 pounds = {BOX} ounces'), a="80"),
        dict(wide=True, prompt="2 pints = 1 quart. Convert 8 pints to quarts.", work=frame(f'8 ÷ 2 = {BOX}') + frame(f'8 pints = {BOX} quarts'), a="4"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 5.MD.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="To convert weight and capacity, use the unit facts: a big unit to a small unit, multiply; a small unit to a big unit, divide.",
    dnm="16 ounces = 1 pound, 2,000 pounds = 1 ton, 2 cups = 1 pint, 2 pints = 1 quart, 4 quarts = 1 gallon. Ask “Will the number get bigger or smaller?” before calculating.",
    model="A conversion table (pounds and ounces, gallons and quarts) and the gallon bar: 1 gallon over 4 quarts, 8 pints and 16 cups.",
    avoid="Multiplying both ways, and mixing up the facts (1 pound = 12 ounces). Check: “More small units, fewer big units.”",
    strands=["multiply facts", "fraction of an amount", "add", "divide"],
    checks=["1 pound = 16 ounces.", "1 gallon = 4 quarts.", "6 × 16 = 96."],
    gate="if the unit facts are not known, give the facts card (16, 2,000, 2, 2, 4) and fill a real pitcher with cups of water.",
    vocab=[("convert", "change to a different unit"), ("pound (lb)", "16 ounces"), ("gallon (gal)", "4 quarts")],
    words=["“Big unit to small unit: multiply.”", "“Small unit to big unit: divide.”", "“Will the number get bigger or smaller?”"],
    routine="Say the unit fact. Decide: multiply or divide. Calculate. Check that the answer makes sense.",
    route=["Table: pounds to ounces (× 16).", "Gallons to quarts (× 4).", "Cups to pints (÷ 2)."],
    ido_watch=["<b>8 cups = 16 pints:</b> “Pints are bigger. Do we need more or fewer?”"],
    talk="A says the unit fact, B says multiply or divide. Both check if the answer is bigger or smaller.",
    wedo_watch=["<b>3 pounds = 19 ounces (adding):</b> “3 pounds: 3 groups of 16.”"],
    stuck="Give the facts card and the table; students extend the table one row at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Facts cards and multiplication charts on the tables.",
    skip="Protect: pounds and ounces, gallons and quarts, both ways. Tons and the two-step problems (★★★) are the Harder level.",
    exits=["5 pounds = 80 ounces. Shows: big to small, multiply.", "8 pints = 4 quarts. Shows: small to big, divide."],
    show="“A pitcher holds 2 quarts. How many pints?” (4.) “Did the number get bigger or smaller? Why?”",
    stems="“1 ___ = ___ ___. So ___ ___ = ___ ___.” “Quarts are bigger, so I divide.”",
    support="A facts card (16 ounces = 1 pound, 2,000 pounds = 1 ton, 2 cups = 1 pint, 2 pints = 1 quart, 4 quarts = 1 gallon), a measuring cup and a pitcher.",
)
L["warm_guide"] = warm_guide(["multiply facts", "fraction of an amount", "add", "divide"], "Give a multiplication chart for boxes 1 and 4 and place value counters for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will convert weight and capacity between customary units.",
    point="Big unit to small unit: multiply. Small unit to big unit: divide. The gallon bar shows 1 gallon = 4 quarts = 8 pints = 16 cups.",
    ell="Pre-teach convert, pound, gallon. Hold up a 1 pound bag of rice and a gallon pitcher. Frame: “1 gallon = 4 quarts.”",
    student="“Big to small: multiply. Small to big: divide.” Choral, partner, alone.",
    tier2="Pour 2 cups of water into a pint jar, then 2 pints into a quart jar: the facts are true.",
    watch="Multiplying for every problem. Response: “Bigger unit: fewer of them. Divide.”")


def _sup(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def big(n, bigu, small, f, tools, make):
    return _sup([make, f"Each {bigu} is {f} {small}: count in {f}s.", f"{n} × {f} = {n * f} {small}."],
                [f"Bar model: {n} equal parts of {f} {small}.", f"Count on: {', '.join(str(f * i) for i in range(1, min(n, 4) + 1))}{' ...' if n > 4 else ''}"],
                "“Big unit to small unit: more of them, so multiply.”", tools)


def small(total, smallu, bigu, f, tools, make):
    return _sup([make, f"Ring groups of {f} {smallu}: each group is 1 {bigu}.", f"Count the groups: {total // f}."],
                [f"Number line 0 to {total}, jumps of {f}.", f"{total // f} jumps: {total} ÷ {f} = {total // f}."],
                "“Small unit to big unit: fewer of them, so divide.”", tools)


finish(L, {
    "prereq": [
        N("We find how many ounces are in 1 pound.", "16 ounces make 1 pound.", ["Look at the facts card.", "1 pound = 16 ounces.", "Circle 16."],
          "Frame: “1 pound is 16 ounces.”", "Give the facts card.", "Circling 12. Response: “12 is inches in a foot. Pounds have 16 ounces.”",
          tools=[CT("lb-oz", 1, 2)], best=[CT("lb-oz", 1, 2), CV(1, 16, "ounces")],
          support=_sup(["Hold a 1 pound bag of rice.", "16 one-ounce scoops fill it."], ["Draw 1 pound as a bar of 16 small parts."], "“1 pound is 16 ounces.”", [CT("lb-oz", 1)])),
        N("We find how many quarts are in 1 gallon.", "4 quarts fill 1 gallon.", ["Look at the gallon bar.", "Count the quarts: 4.", "Circle 4."],
          "Frame: “1 gallon is 4 quarts.”", "Pour 4 quart jars into a gallon pitcher.", "Circling 8. Response: “8 is pints. Count the quarts.”",
          tools=[CT("gal-qt", 1, 2)], best=[CT("gal-qt", 1, 2), CV(1, 4, "quarts")],
          support=_sup(["Pour 4 quart jars of water into a gallon pitcher.", "It is full: 4 quarts."], ["Draw the gallon bar: 4 quarts."], "“1 gallon is 4 quarts.”", [CT("gal-qt", 1)])),
        N("We multiply 6 by 16.", "6 groups of 16: 6 × 10 and 6 × 6.", ["6 × 10 = 60.", "6 × 6 = 36.", "60 + 36 = 96."],
          "Frame: “6 times 16 is ___.”", "Multiplication chart, column 6.", "Writing 22 (6 + 16). Response: “6 groups of 16.”",
          tools=[MC(6)], best=[{"k": "areamodel", "a": 6, "b": 16, "split": "place"}, MC(6)],
          support=_sup(["Make 6 rows of 16 counters.", "Split each row into 10 and 6.", "60 + 36 = 96."], ["Area model: 6 by 10 and 6 by 6."], "“Split 16 into 10 and 6.”",
                       [{"k": "areamodel", "a": 6, "b": 16, "split": "place"}])),
    ],
    "ido": [
        N("We convert 2 pounds to ounces with a table.", "Each pound is 16 ounces, so each row is 16 more.", ["Say: 1 pound = 16 ounces.", "Pounds are bigger: multiply.", "2 × 16 = 32."],
          "Point along each row. Frame: “2 pounds = ___ ounces.”", "Count on in 16s: 16, 32.", "Writing 18 (2 + 16). Response: “2 groups of 16.”",
          tools=[CV(2, 16, "ounces"), CT("lb-oz", 1, 2)], best=[CT("lb-oz", 1, 2), CV(2, 16, "ounces")], say="“Big unit to small unit. Multiply or divide?”",
          support=big(2, "pound", "ounces", 16, [CV(2, 16, "ounces")], "Put 2 bags of rice on the table, 1 pound each.")),
        N("We convert 3 gallons to quarts.", "Each gallon is 4 quarts, so 3 gallons is 3 groups of 4.", ["Say: 1 gallon = 4 quarts.", "3 × 4 = 12."],
          "Frame: “3 gallons = ___ quarts.”", "Count in 4s on fingers.", "Writing 1 (3 ÷ 4 not possible) or 7. Response: “Gallons are big. More quarts.”",
          tools=[CV(3, 4, "quarts"), CT("gal-qt", 1, 2, 3)], best=[CT("gal-qt", 1, 2, 3), CV(3, 4, "quarts")],
          support=big(3, "gallon", "quarts", 4, [CV(3, 4, "quarts")], "Draw 3 gallon pitchers.")),
        N("We convert 8 cups to pints.", "We ask how many groups of 2 cups are in 8 cups: that is ÷ 2.", ["Say: 2 cups = 1 pint.", "Pints are bigger: divide.", "8 ÷ 2 = 4.", "Check: 4 × 2 = 8."],
          "Frame: “Pints are bigger, so I divide.”", "Ring 8 cups in pairs: 4 pairs.", "Writing 16 (8 × 2). Response: “More or fewer pints than cups?”",
          tools=[GP(8, 2, "cups"), CT("pt-c", 1, 2, 3, 4)], best=[CT("pt-c", 1, 2, 3, 4), GP(8, 2, "cups")], student="“Pints are bigger, so I divide. 8 cups = 4 pints.”",
          support=small(8, "cups", "pint", 2, [GP(8, 2, "cups")], "Line up 8 paper cups.")),
    ],
    "wedo": [
        N("We convert 3 pounds to ounces.", "Each pound is 16 ounces, so 3 pounds is 3 groups of 16.", ["Pounds are bigger, so multiply by 16.", "3 × 16 = 48."],
          "Partners: “Big to small: multiply.”", "Count in 16s: 16, 32, 48.", "Writing 19. Response: “3 groups of 16.”",
          tools=[CV(3, 16, "ounces"), CT("lb-oz", 1, 2, 3)], best=[CT("lb-oz", 1, 2, 3), CV(3, 16, "ounces")],
          support=big(3, "pound", "ounces", 16, [CV(3, 16, "ounces")], "Put 3 bags of rice on the table, 1 pound each.")),
        N("We convert 5 quarts to pints.", "Each quart is 2 pints, so 5 quarts is 5 groups of 2.", ["Say: 1 quart = 2 pints.", "5 × 2 = 10."],
          "Frame: “5 quarts = ___ pints.”", "Count in 2s.", "Writing 20 (× 4). Response: “Quarts to pints: 2 pints in a quart.”",
          tools=[CV(5, 2, "pints"), CT("qt-pt", 1, 5)], best=[CT("qt-pt", 1, 5), CV(5, 2, "pints")],
          support=big(5, "quart", "pints", 2, [CV(5, 2, "pints")], "Draw 5 quart jars.")),
        N("We convert 32 ounces to pounds.", "How many groups of 16 ounces are in 32? That is ÷ 16.", ["Say: 16 ounces = 1 pound.", "32 ÷ 16 = 2.", "Check: 2 × 16 = 32."],
          "Frame: “Pounds are bigger, so I divide.”", "Count in 16s to 32: 2 jumps.", "Writing 512. Response: “More or fewer pounds?”",
          tools=[GP(32, 16, "ounces"), CT("lb-oz", 1, 2)], best=[CT("lb-oz", 1, 2), GP(32, 16, "ounces")],
          support=small(32, "ounces", "pound", 16, [GP(32, 16, "ounces")], "Make 32 cubes, one for each ounce.")),
        N("We convert 1 gallon to cups.", "The gallon bar shows 16 cups in 1 gallon.", ["Look at the bottom row of the bar.", "Count the cups: 16.", "1 gallon = 16 cups."],
          "Frame: “1 gallon = ___ cups.”", "Count the cups on the bar, touching each one.", "Writing 4 (the quarts). Response: “Which row shows cups?”",
          tools=[CT("gal-c", 1, 2)], best=[CT("gal-c", 1, 2), CV(4, 4, "cups")],
          support=_sup(["Fill a gallon pitcher with cups of water.", "Count the cups: 16."], ["Point to the cups row of the gallon bar.", "Count: 16."], "“1 gallon = 4 quarts = 8 pints = 16 cups.”", [CT("gal-c", 1)])),
    ],
    "youdo": [
        N("We convert 4 pounds to ounces.", "★ Each pound is 16 ounces, so 4 pounds is 4 groups of 16.", ["4 × 16 = 64."], "Frame: “4 pounds = ___ ounces.”", "Count in 16s.",
          "Writing 20 (4 + 16). Response: “4 groups of 16.”", tell="“Big to small: multiply.”", tools=[CV(4, 16, "ounces")], best=[CT("lb-oz", 1, 4), CV(4, 16, "ounces")],
          support=big(4, "pound", "ounces", 16, [CV(4, 16, "ounces")], "Put 4 bags of rice on the table, 1 pound each.")),
        N("We convert 6 pints to cups.", "★ Each pint is 2 cups, so 6 pints is 6 groups of 2.", ["6 × 2 = 12."], "Frame: “6 pints = ___ cups.”", "Count in 2s.",
          "Writing 3 (6 ÷ 2). Response: “Pints are bigger. More cups.”", tell="“Big to small: multiply.”", tools=[CV(6, 2, "cups")], best=[CT("pt-c", 1, 6), CV(6, 2, "cups")],
          support=big(6, "pint", "cups", 2, [CV(6, 2, "cups")], "Draw 6 pint jars.")),
        N("We convert 2 gallons to quarts.", "★ Each gallon is 4 quarts, so 2 gallons is 2 groups of 4.", ["2 × 4 = 8."], "Frame: “2 gallons = ___ quarts.”", "Use the gallon bar twice.",
          "Writing 6 (2 + 4). Response: “2 groups of 4.”", tell="“Use the table: add a row of 4.”", tools=[CV(2, 4, "quarts")], best=[CT("gal-qt", 1, 2), CV(2, 4, "quarts")],
          support=big(2, "gallon", "quarts", 4, [CV(2, 4, "quarts")], "Draw 2 gallon pitchers.")),
        N("We convert 12 quarts to gallons.", "★★ How many groups of 4 quarts are in 12? That is ÷ 4.", ["4 quarts = 1 gallon.", "12 ÷ 4 = 3.", "Check: 3 × 4 = 12."],
          "Frame: “Gallons are bigger, so I divide.”", "Count in 4s to 12.", "Writing 48 (× 4). Response: “Fewer gallons than quarts.”", tell="“Small to big: divide.”",
          tools=[GP(12, 4, "quarts")], best=[CT("gal-qt", 1, 2, 3), GP(12, 4, "quarts")],
          support=small(12, "quarts", "gallon", 4, [GP(12, 4, "quarts")], "Line up 12 quart cards.")),
        N("We convert 48 ounces to pounds.", "★★ How many groups of 16 ounces are in 48? That is ÷ 16.", ["16 ounces = 1 pound.", "Count in 16s: 16, 32, 48.", "48 ÷ 16 = 3."],
          "Frame: “48 ounces = ___ pounds.”", "Count in 16s on a number line.", "Writing 768 (× 16). Response: “Pounds are bigger. More or fewer?”", tell="“Will the number get bigger or smaller?”",
          tools=[GP(48, 16, "ounces"), NLJ(48, 16)], best=[CT("lb-oz", 1, 2, 3), GP(48, 16, "ounces")],
          support=small(48, "ounces", "pound", 16, [GP(48, 16, "ounces"), NLJ(48, 16)], "Make 48 cubes, one for each ounce.")),
        N("We compare 3 pints and 5 cups.", "★★ We can only compare the same unit: 3 pints is 6 cups.", ["3 × 2 = 6 cups.", "6 is more than 5.", "Circle >."],
          "Frame: “3 pints is ___ cups. ___ is more than 5.”", "Convert with the table.", "Circling < (5 looks bigger than 3). Response: “Use the same unit.”",
          tell="“Change to the same unit before you compare.”", tools=[CV(3, 2, "cups")], best=[CT("pt-c", 1, 3), CV(3, 2, "cups")],
          support=_sup(["Pour 3 pint jars into cups: 6 cups.", "Put 5 cups next to them: 6 is more."], ["Bar: 3 pints over 6 cups. Mark 5 cups."], "“Same unit first. Then compare.”", [CT("pt-c", 1, 3)])),
        N("We convert 3 tons to pounds.", "★★★ Each ton is 2,000 pounds, so 3 tons is 3 groups of 2,000.", ["1 ton = 2,000 pounds.", "3 × 2 thousands = 6 thousands.", "6,000 pounds."],
          "Pre-teach ton: as heavy as a small car. Frame: “3 tons = ___ pounds.”", "Count in 2,000s: 2,000, 4,000, 6,000.", "Writing 2,003 (adding). Response: “3 groups of 2,000.”",
          tell="“Big to small: multiply.”", tools=[CV(3, 2000, "pounds")], best=[CV(3, 2000, "pounds"), {"k": "numberline", "from": 0, "to": 6000, "step": 2000, "labels": "all"}],
          support=big(3, "ton", "pounds", 2000, [CV(3, 2000, "pounds")], "Draw 3 boxes, each labeled 2,000 pounds.")),
        N("We convert 2 gallons to pints.", "★★★ Two steps: gallons to quarts (× 4), then quarts to pints (× 2).", ["Step 1: 2 × 4 = 8 quarts.", "Step 2: 8 × 2 = 16 pints."],
          "Frame: “First I convert to quarts. Then to pints.”", "Use the gallon bar: count the pints in 2 bars.", "Writing 8 (stops at quarts). Response: “Read the question: in pints.”",
          tell="“Gallons to quarts, then quarts to pints.”", tools=[CV(2, 4, "quarts"), CV(8, 2, "pints")], best=[CT("gal-qt", 1, 2), CT("qt-pt", 1, 8)],
          support=big(2, "gallon", "pints", 8, [CV(2, 8, "pints")], "Draw 2 gallon bars, 8 pints each.")),
        N("We convert 2 pounds 4 ounces to ounces.", "★★★ Change the pounds to ounces, then add the 4 ounces.", ["Step 1: 2 × 16 = 32 ounces.", "Step 2: 32 + 4 = 36 ounces."],
          "Frame: “2 pounds is ___ ounces. Add 4.”", "Count in 16s, then count on 4.", "Writing 6 (2 + 4). Response: “Pounds and ounces: make the units the same.”",
          tell="“Convert the pounds. Then add the ounces.”", tools=[CV(2, 16, "ounces")], best=[CT("lb-oz", 1, 2), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [16, 16, 4], "unit": "ounces", "answer": 36}],
          support=_sup(["Put 2 bags of rice (1 pound each) and 4 ounce scoops on the table.", "16 + 16 + 4 = 36 ounces."], ["Bar: 16, 16 and 4 ounces."], "“Same unit first. Then add.”", [CV(2, 16, "ounces")])),
    ],
    "exit": [
        N("We convert 5 pounds to ounces.", "Each pound is 16 ounces, so 5 pounds is 5 groups of 16.", ["5 × 16 = 80."], "Remind once: “Big to small?”", "Allow the facts card.",
          "Writing 21 (5 + 16). Response: “5 groups of 16.” Note who adds.", reveals="Multiplies for big to small.", tools=[CV(5, 16, "ounces")], best=[CT("lb-oz", 1, 5), CV(5, 16, "ounces")],
          support=big(5, "pound", "ounces", 16, [CV(5, 16, "ounces")], "Put 5 bags of rice on the table, 1 pound each.")),
        N("We convert 8 pints to quarts.", "How many groups of 2 pints are in 8 pints? That is ÷ 2.", ["8 ÷ 2 = 4."], "Read the problem aloud once.", "Allow the facts card.",
          "Writing 16. Response: “Quarts are bigger. Fewer quarts: divide.” Note who multiplies both ways.", reveals="Divides for small to big.",
          tools=[GP(8, 2, "pints")], best=[CT("qt-pt", 1, 2, 3, 4), GP(8, 2, "pints")],
          support=small(8, "pints", "quart", 2, [GP(8, 2, "pints")], "Line up 8 pint cards.")),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 16 × 4.", steps=["10 × 4 = 40.", "6 × 4 = 24.", "40 + 24 = 64."],
        point="16 is 10 and 6, so 4 sixteens is 4 tens and 4 sixes: 40 + 24 = 64.", ell="Frame: “16 times 4 is 64.”",
        tier2="Multiplication chart: the 4s column.", watch="Writing 20 (16 + 4). Response: “4 groups of 16.”",
        tools=[{"k": "areamodel", "a": 16, "b": 4, "split": "place"}, MC(4)],
        support=_sup(["Make 4 rows of 16 counters.", "Split each row into 10 and 6.", "40 + 24 = 64."], ["Area model: 10 by 4 and 6 by 4."], "“Split 16 into 10 and 6.”",
                     [{"k": "areamodel", "a": 16, "b": 4, "split": "place"}])),
    _gd(intro="In this box we find 3/4 of 12.", steps=["Find 1 fourth: 12 ÷ 4 = 3.", "3 fourths: 3 × 3 = 9.", "Write 9."],
        point="Fourths are 4 equal parts. 1 part is 3, so 3 parts are 9.", ell="Frame: “1 fourth is 3. 3 fourths are 9.”",
        tier2="Bar of 12 in 4 equal parts.", watch="Writing 3 (stopped at 1 fourth). Response: “We need 3 fourths.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 12, "groups": 4, "each": "?", "answer": 3}],
        support=_sup(["Share 12 counters into 4 equal groups: 3 each.", "Take 3 groups: 9."], ["Bar of 12 in 4 parts. Shade 3."], "“Divide by the denominator. Multiply by the numerator.”",
                     [{"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we add 2,450 + 1,375.", steps=["Ones: 0 + 5 = 5.", "Tens: 5 + 7 = 12: write 2, exchange 1 hundred.", "Hundreds: 4 + 3 + 1 = 8.", "Thousands: 2 + 1 = 3. Write 3,825."],
        point="12 tens is 1 hundred and 2 tens: exchange.", ell="Frame: “5 + 7 is 12. I exchange 10 tens for 1 hundred.”",
        tier2="Place value counters on a Th H T O chart.", watch="Writing 3,725 (forgets the exchange). Response: “12 tens: 1 hundred and 2 tens.”",
        tools=[{"k": "column", "op": "+", "a": "2,450", "b": "1,375"}],
        support=_sup(["Build both numbers with place value counters.", "Exchange 10 tens for 1 hundred.", "Read 3,825."], ["Column method on grid paper."], "“10 tens make 1 hundred.”",
                     [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "2,450"}])),
    _gd(intro="In this box we divide 48 by 4.", steps=["48 is 40 and 8.", "40 ÷ 4 = 10.", "8 ÷ 4 = 2.", "10 + 2 = 12."],
        point="Split 48 into tens and ones, then share each part into 4.", ell="Frame: “48 divided by 4 is 12.”",
        tier2="Share 4 tens and 8 ones into 4 groups.", watch="Writing 44 (48 − 4). Response: “Divide: share into 4 equal groups.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}],
        support=_sup(["Share 4 tens and 8 ones into 4 groups.", "Each group: 1 ten and 2 ones = 12."], ["Bar of 48 in 4 equal parts."], "“Divide is sharing equally.”",
                     [{"k": "barmodel", "mode": "share", "total": 48, "groups": 4, "each": "?", "answer": 12}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
