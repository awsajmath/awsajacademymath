"""G5 · Convert customary units of length (inches, feet, yards, miles). Custom CCSS lesson (5.MD.A.1), batch 5.
No White Rose step. Sources: the CCSS standard (convert among different-sized standard measurement units within a
given measurement system, e.g. 5 cm to 0.05 m, and use these conversions in multi-step, real-world problems), here for
customary length: 12 inches = 1 foot, 3 feet = 1 yard, 36 inches = 1 yard, 5,280 feet = 1 mile, 1,760 yards = 1 mile.
EE M.EE.5.MD.1.a (tell time to the half or quarter hour) has no length access point, so Tier 2 notes use the tables,
the yard bar and real rulers. Pictures: conversion tables and a yard bar (3 feet, 36 inches), our own."""
import svg
from lessons import BOX, choices, _gd
from defs._cc_b5 import (conv_table, yard_bar, yard_row, frame, vis, finish, warm_guide, N, guide, learn_guide)

CV = lambda n, each, unit: {"k": "barmodel", "mode": "equal", "groups": n, "each": each, "total": "?", "unit": unit, "answer": n * each}
GP = lambda total, each, unit: {"k": "barmodel", "mode": "group", "total": total, "each": each, "groups": "?", "unit": unit, "answer": total // each}
MC = lambda c: {"k": "multchart", "col": c}
CT = lambda pair, *rows: {"k": "convert", "pair": pair, "rows": list(rows)}

L = dict(
    id="G5_Convert_customary_units_of_length", warm_h=30, check_h=46,
    tools=["ruler", "barmodel", "multchart", "numberline"],
    grade="Grade 5",
    title="Convert customary units of length (inches, feet, yards, miles)",
    ican="I can convert between inches, feet, yards and miles.",
    ccss="5.MD.A.1",
    wrm="Custom CCSS lesson · #61",
    student_intro="In this lesson we will convert lengths between inches, feet, yards and miles.",
    warm4=[
        dict(q='<p class="big">8 × 12 =</p>', a="96", slide="8 × 12 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'<p class="big">3/4 of 20 = {BOX}</p>', a="15", slide="3/4 of 20 = ___", strand="Fractions", when="last month", calc=False),
        dict(q='<p class="big">3,508 − 1,276 =</p>', a="2,232", slide="3,508 − 1,276 = ___", strand="Subtract", when="last term", calc=True),
        dict(q=f'Find the missing angle.<div class="vis">{svg.right_angle_split(60)}</div>{frame(f"60° + {BOX}° = 90°")}', a="30°",
             slide="60° + ___° = 90°", strand="Angles", when="last term", calc=False),
    ],
    prereq=[
        dict(q=f'Circle the inches in 1 foot.{choices([10, 12, 100])}', a="12", slide="1 foot = ___ inches: 10, 12 or 100?"),
        dict(q=f'Circle the feet in 1 yard.{choices([3, 12, 36])}', a="3", slide="1 yard = ___ feet: 3, 12 or 36?"),
        dict(q='<p class="big">4 × 12 =</p>', a="48", slide="4 × 12 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("convert", "change to a different unit"), ("foot (feet)", "12 inches"), ("yard", "3 feet, or 36 inches")],
        svg=yard_bar(1, inches=True),
        rule="1 big unit is many small units: big to small, multiply. Small to big: find how many groups, divide. 1 mile = 1,760 yards = 5,280 feet.",
        stem="1 ___ = ___ ___. So ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Complete the table. Then complete the sentence.", svg=conv_table(["feet", "inches"], [[1, 12], [2, 24], [3, None]]),
             work=frame(f'3 feet = {BOX} inches'), a="36"),
        dict(prompt="Convert yards to feet.", svg=conv_table(["yards", "feet"], [[1, 3], [2, 6], [6, None]]), work=frame(f'6 yards = {BOX} feet'), a="18"),
        dict(prompt="Convert inches to feet.", work=frame(f'48 inches = {BOX} feet'), a="4 (48 ÷ 12 = 4)"),
    ],
    wedo=[
        dict(prompt="Convert feet to inches.", svg=conv_table(["feet", "inches"], [[1, 12], [5, None]]), work=frame(f'5 feet = {BOX} inches'), a="60"),
        dict(prompt="Convert yards to feet.", work=frame(f'4 yards = {BOX} feet'), a="12"),
        dict(wide=True, prompt="1 mile = 5,280 feet. Convert miles to feet.", work=frame(f'2 miles = {BOX} feet'), a="10,560"),
        dict(prompt="Convert feet to yards.", svg=yard_row(3), work=frame(f'9 feet = {BOX} yards'), a="3"),
    ],
    youdo=[
        dict(stars=1, prompt="Convert feet to inches.", svg=conv_table(["feet", "inches"], [[1, 12], [2, None]]), work=frame(f'2 feet = {BOX} inches'), a="24"),
        dict(stars=1, prompt="Convert yards to feet.", svg=conv_table(["yards", "feet"], [[1, 3], [3, None]]), work=frame(f'3 yards = {BOX} feet'), a="9"),
        dict(stars=1, prompt="Convert yards to inches.", svg=yard_bar(1, inches=True), work=frame(f'1 yard = {BOX} inches'), a="36"),
        dict(stars=2, prompt="Convert inches to feet.", work=frame(f'72 inches = {BOX} feet'), a="6"),
        dict(stars=2, prompt="Convert feet to yards.", work=frame(f'15 feet = {BOX} yards'), a="5"),
        dict(stars=2, prompt="Compare. Circle >, < or =.", work='<p class="big">4 feet ○ 50 inches</p>' + choices(["<", ">", "="]), a="< (4 feet = 48 inches)"),
        dict(stars=3, multistep=True, prompt="A rope is 7 yards long. Ali cuts off 5 feet. 1. Convert 7 yards to feet. 2. Find the feet left.", work=frame(f'{BOX} feet'),
             a="16 feet (7 × 3 = 21, 21 − 5 = 16)"),
        dict(stars=3, multistep=True, prompt="Ali jumps 6 feet. Omar jumps 5 feet. Find the total length in inches.", work=frame(f'{BOX} inches'),
             a="132 inches (6 + 5 = 11 feet, 11 × 12 = 132)"),
        dict(stars=3, prompt="A track is 440 yards long. 1 mile = 1,760 yards. Find the laps in 1 mile.", multistep=True, work=frame(f'{BOX} laps'), a="4 laps (1,760 ÷ 440 = 4)"),
    ],
    exit=[
        dict(wide=True, prompt="Convert feet to inches.", work=frame(f'8 feet = {BOX} inches'), a="96"),
        dict(wide=True, prompt="Convert feet to yards.", work=frame(f'24 feet = {BOX} yards'), a="8"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 5.MD.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="To convert length, use the unit facts: a big unit to a small unit, multiply; a small unit to a big unit, divide.",
    dnm="12 inches = 1 foot, 3 feet = 1 yard, 36 inches = 1 yard, 5,280 feet = 1 mile. Ask “Will the number get bigger or smaller?” before calculating.",
    model="A conversion table (feet and inches) and the yard bar: 1 yard over 3 feet, with 12 inch marks in each foot.",
    avoid="Multiplying both ways. Check: “More small units, fewer big units.”",
    strands=["multiply facts", "fraction of an amount", "subtract", "angles"],
    checks=["1 foot = 12 inches.", "1 yard = 3 feet.", "4 × 12 = 48."],
    gate="if the unit facts are not known, give the fact card (12, 3, 36, 5,280) and practice with a real ruler and yardstick.",
    vocab=[("convert", "change to a different unit"), ("foot (feet)", "12 inches"), ("yard", "3 feet, or 36 inches")],
    words=["“Big unit to small unit: multiply.”", "“Small unit to big unit: divide.”", "“Will the number get bigger or smaller?”"],
    routine="Say the unit fact. Decide: multiply or divide. Calculate. Check that the answer makes sense.",
    route=["Table: feet to inches (× 12).", "Yards to feet (× 3).", "Inches to feet (÷ 12)."],
    ido_watch=["<b>48 inches = 576 feet:</b> “Feet are bigger. Do we need more or fewer?”"],
    talk="A says the unit fact, B says multiply or divide. Both check if the answer is bigger or smaller.",
    wedo_watch=["<b>2 miles = 5,282 feet (adding):</b> “2 miles: 2 groups of 5,280.”"],
    stuck="Give the fact card and the conversion table; students extend the table one row at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Fact cards and multiplication charts on the tables.",
    skip="Protect: feet and inches, yards and feet both ways. Leave the miles laps problem (★★★) for later.",
    exits=["8 feet = 96 inches. Shows: big to small, multiply.", "24 feet = 8 yards. Shows: small to big, divide."],
    show="“A door is 7 feet tall. How many inches?” (84.) “Did the number get bigger or smaller? Why?”",
    stems="“1 ___ = ___ ___. So ___ ___ = ___ ___.” “Feet are bigger, so I divide.”",
    support="A fact card (12 inches = 1 foot, 3 feet = 1 yard, 36 inches = 1 yard, 5,280 feet = 1 mile), a ruler and a yardstick.",
)
L["warm_guide"] = warm_guide(["multiply facts", "fraction of an amount", "subtract", "angles"], "Give a multiplication chart for box 1 and place value counters for box 3.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will convert lengths between customary units.",
    point="Big unit to small unit: multiply. Small unit to big unit: divide.",
    ell="Pre-teach convert, foot, yard. Hold up a ruler (1 foot) and a yardstick. Frame: “1 yard = 3 feet.”",
    student="“Big to small: multiply. Small to big: divide.” Choral, partner, alone.",
    tier2="EE M.EE.5.MD.1.a has no length access point; use real objects: lay 3 rulers along a yardstick.",
    watch="Multiplying for every problem. Response: “Bigger unit: fewer of them. Divide.”")

finish(L, {
    "prereq": [
        N("We find how many inches are in 1 foot.", "A foot ruler shows 12 inches: 1 foot = 12 inches.", ["Show a foot ruler.", "Count the inches: 12.", "Circle 12."],
          "Frame: “1 foot is 12 inches.”", "Use a real ruler.", "Writing 10. Response: “Count the inches on the ruler.”",
          tools=[{"k": "ruler"}], stuck="Gate: give the fact card."),
        N("We find how many feet are in 1 yard.", "3 foot rulers fit on a yardstick: 1 yard = 3 feet.", ["Lay 3 rulers on a yardstick.", "Circle 3."],
          "Frame: “1 yard is 3 feet.”", "Put 3 rulers along a yardstick.", "Writing 12. Response: “That is inches in a foot.”"),
        N("We multiply 4 by 12.", "4 groups of 12: 4 × 10 and 4 × 2.", ["4 × 10 = 40.", "4 × 2 = 8.", "40 + 8 = 48."],
          "Frame: “4 times 12 is ___.”", "Multiplication chart, column 4.", "Writing 16 (4 × 4). Response: “4 groups of 12.”", tools=[MC(4)]),
    ],
    "ido": [
        N("We convert 3 feet to inches with a table.", "Each foot is 12 inches, so each row is 12 more.", ["Read the table: 1 foot, 12 inches.", "3 feet: 3 × 12 = 36."],
          "Point along each row. Frame: “3 feet = ___ inches.”", "Count on in 12s: 12, 24, 36.",
          "Writing 15 (3 + 12). Response: “3 groups of 12.”", tools=[CV(3, 12, "inches"), CT("ft-in", 1, 2, 3)], say="“Big unit to small unit. Multiply or divide?”"),
        N("We convert 6 yards to feet.", "Each yard is 3 feet, so 6 yards is 6 groups of 3.", ["Say: 1 yard = 3 feet.", "6 × 3 = 18."],
          "Frame: “6 yards = ___ feet.”", "Count in 3s on fingers.", "Writing 2 (6 ÷ 3). Response: “Yards are big. More feet.”", tools=[CV(6, 3, "feet")]),
        N("We convert 48 inches to feet.", "We ask how many groups of 12 inches are in 48: that is ÷ 12.", ["Say: 12 inches = 1 foot.", "48 ÷ 12 = 4.", "Check: 4 × 12 = 48."],
          "Frame: “Feet are bigger, so I divide.”", "Count in 12s to 48: 4 jumps.", "Writing 576 (48 × 12). Response: “More or fewer feet than inches?”",
          tools=[GP(48, 12, "inches"), CT("ft-in", 1, 2, 3, 4)], student="“Feet are bigger, so I divide. 48 inches = 4 feet.”"),
    ],
    "wedo": [
        N("We convert 5 feet to inches.", "Each foot is 12 inches, so 5 feet is 5 groups of 12.", ["5 × 12 = 60."], "Partners: “Big to small: multiply.”", "Count in 12s.",
          "Writing 17. Response: “5 groups of 12.”", tools=[CV(5, 12, "inches")]),
        N("We convert 4 yards to feet.", "Each yard is 3 feet, so 4 yards is 4 groups of 3.", ["4 × 3 = 12."], "Frame: “4 yards = ___ feet.”", "Draw 4 yard bars, 3 feet each.",
          "Writing 48 (× 12). Response: “Yards to feet: 3 feet in a yard.”", tools=[CV(4, 3, "feet")]),
        N("We convert 2 miles to feet.", "Each mile is 5,280 feet, so 2 miles is 2 groups of 5,280.", ["Say: 1 mile = 5,280 feet.", "5,280 × 2 = 10,560."],
          "Pre-teach mile: a long walk, about 20 minutes. Frame: “2 miles = ___ feet.”", "Double 5,280: 5,000 + 5,000, 280 + 280.",
          "Writing 5,282. Response: “2 groups of 5,280.”", tools=[CV(2, 5280, "feet"), CT("mi-ft", 1, 2), {"k": "column", "op": "x", "a": 5280, "b": 2}]),
        N("We convert 9 feet to yards.", "How many groups of 3 feet are in 9 feet? That is ÷ 3. Yards are bigger, so there are fewer of them.", ["Say: 3 feet = 1 yard.", "9 ÷ 3 = 3."],
          "Frame: “Yards are bigger, so I divide.”", "Use the yard bar: 3 feet in each yard.", "Writing 27. Response: “More or fewer yards?”",
          tools=[GP(9, 3, "feet"), CT("yd-ft", 1, 2, 3)]),
    ],
    "youdo": [
        N("We convert 2 feet to inches.", "★ Each foot is 12 inches, so 2 feet is 2 groups of 12.", ["2 × 12 = 24."], "Frame: “2 feet = ___ inches.”", "Count in 12s.",
          "Writing 14 (2 + 12). Response: “2 groups of 12. Count in 12s: 12, 24.”", tell="“Use the table: add a row of 12.”", tools=[CV(2, 12, "inches")]),
        N("We convert 3 yards to feet.", "★ Each yard is 3 feet, so 3 yards is 3 groups of 3.", ["3 × 3 = 9."], "Frame: “3 yards = ___ feet.”", "Count in 3s.",
          "Writing 1 (3 ÷ 3). Response: “Yards are bigger. Will there be more feet or fewer?”", tell="“Big to small: multiply.”", tools=[CV(3, 3, "feet")]),
        N("We convert 1 yard to inches.", "★ The yard bar shows 3 feet, and each foot has 12 inch marks.", ["1 yard = 3 feet.", "3 × 12 = 36."],
          "Frame: “1 yard = ___ inches.”", "Count the inch marks in 3 feet in 12s.", "Writing 3 or 12. Response: “3 feet, and 12 inches in each foot. 3 groups of 12.”",
          tell="“Look at the bar: 3 feet, 12 inches in each.”", tools=[CV(3, 12, "inches")]),
        N("We convert 72 inches to feet.", "★★ How many groups of 12 inches are in 72? That is ÷ 12.", ["12 inches = 1 foot.", "72 ÷ 12 = 6."], "Frame: “Feet are bigger, so I divide.”",
          "Count in 12s to 72.", "Writing 864 (× 12). Response: “Fewer feet than inches.”", tell="“Small to big: divide.”", tools=[GP(72, 12, "inches")]),
        N("We convert 15 feet to yards.", "★★ How many groups of 3 feet are in 15? That is ÷ 3.", ["3 feet = 1 yard.", "15 ÷ 3 = 5."], "Frame: “15 feet = ___ yards.”",
          "Draw 15 feet in groups of 3.", "Writing 45 (15 × 3). Response: “Yards are bigger. More yards or fewer?”", tell="“Will the number get bigger or smaller?”", tools=[GP(15, 3, "feet")]),
        N("We compare 4 feet and 50 inches.", "★★ We can only compare the same unit: 4 feet is 48 inches.", ["4 × 12 = 48 inches.", "48 is less than 50.", "Circle <."],
          "Frame: “4 feet is ___ inches. ___ is less than 50.”", "Convert with the table.", "Circling > (4 feet sounds big). Response: “Use the same unit.”",
          tell="“Change to the same unit before you compare.”", tools=[CV(4, 12, "inches")]),
        N("We find how many feet of rope are left.", "★★★ The cut is in feet, so change the rope to feet first: 21 feet.", ["Step 1: 7 yards = 7 × 3 = 21 feet.", "Step 2: 21 − 5 = 16 feet."],
          "Pre-teach “cuts off”. Frame: “First I convert. Then I subtract.”", "Draw 7 yard bars, cross out 5 feet.",
          "7 − 5 = 2. Response: “Yards and feet: make the units the same.”", tell="“Look out: two units. Convert first.”", tools=[CV(7, 3, "feet")]),
        N("We find the total jump in inches.", "★★★ Both jumps are in feet, so we add the feet first: 11 feet. The answer must be in inches, so 11 feet is 11 groups of 12 inches.",
          ["Step 1: 6 + 5 = 11 feet.", "Step 2: 11 × 12 = 132 inches."],
          "Pre-teach “jumps”. Frame: “First I add the feet. Then I convert to inches.”", "Draw 2 bars: 6 feet and 5 feet. Use the multiplication chart for 11 × 12.",
          "Writing 11 (stops after adding). Response: “Read the question: in inches.”", tell="“Add the feet. Then convert to inches.”",
          tools=[CV(11, 12, "inches"), CT("ft-in", 1, 5, 6, 11), MC(11)]),
        N("We find how many laps make 1 mile.", "★★★ How many 440-yard laps fit in 1,760 yards? That is ÷ 440.", ["1 mile = 1,760 yards.", "Count in 440s: 440, 880, 1,320, 1,760.", "4 laps."],
          "Pre-teach “lap” = once around the track. Frame: “___ laps make 1 mile.”", "Count on in 440s on a number line.",
          "Multiplying 1,760 × 440. Response: “How many 440s fit in 1,760?”", tell="“Count how many 440s make 1,760.”",
          tools=[GP(1760, 440, "yards"), {"k": "numberline", "from": 0, "to": 1760, "step": 440, "labels": "all"}]),
    ],
    "exit": [
        N("We convert 8 feet to inches.", "Each foot is 12 inches, so 8 feet is 8 groups of 12.", ["8 × 12 = 96."], "Remind once: “Big to small?”", "Allow the fact card.",
          "Writing 20 (8 + 12). Response: “8 groups of 12.” Note who adds.", reveals="Multiplies for big to small."),
        N("We convert 24 feet to yards.", "How many groups of 3 feet are in 24 feet? That is ÷ 3.", ["24 ÷ 3 = 8."], "Read the problem aloud once.", "Allow the fact card.",
          "Writing 72. Response: “Yards are bigger. Fewer yards: divide.” Note who multiplies both ways.", reveals="Divides for small to big."),
    ],
})

# ---------- CCSS test gap (G5 MD test Q2): add 2 lengths in feet, give the total in inches (branch tgaps) ----------
L["youdo"].insert(6, dict(stars=3, multistep=True, prompt="Ali jumps 6 feet. Omar jumps 5 feet. Find how many inches they jump in all.",
    work=frame(f'1. 6 feet + 5 feet = {BOX} feet') + frame(f'2. {BOX} feet = {BOX} inches'),
    a="1. 11 feet 2. 11 × 12 = 132 inches",
    guide=_gd(intro="In this problem we add 2 jumps in feet. Then we change the total to inches.",
        point="★★★ Two steps. Add first in the same unit: 6 feet + 5 feet = 11 feet. Then convert big to small: each foot is 12 inches, "
              "so 11 feet is 11 groups of 12 = 132 inches. (Converting each jump first also works: 72 + 60 = 132.)",
        steps=["Add the feet: 6 + 5 = 11 feet.", "1 foot = 12 inches.", "11 × 12: 10 × 12 = 120, 1 × 12 = 12.", "120 + 12 = 132. Write 132 inches."],
        tools=[CV(11, 12, "inches"), MC(12)],
        tell="“Add the feet first. Then multiply by 12.”",
        ell="Frame: “They jump ___ feet. ___ feet is ___ inches.”",
        tier2="Lay 11 foot rulers in a row. Count the inches in 12s.",
        watch="Writing 11 inches, or 6 × 5. Response: “What unit does the question ask for? Is it feet or inches?”")))


# ---- 27 Nov (QA qw7) ----
# The test-gap problem (You Do 7) repeats the old You Do "Ali jumps 6 feet. Omar jumps 5 feet ... in inches": the old one goes.
assert "total length in inches" in L["youdo"][8]["prompt"]
L["youdo"].pop(8)


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _big(n, big, small, f, total, tools):
    """big unit to small unit: n groups of f."""
    return _sup([f"Lay {n} {big} {'rulers' if big in ('feet', 'foot') else 'strips'} in a row.", f"Each {big[:-1] if big.endswith('s') else big} is {f} {small}: count in {f}s.", f"{n} × {f} = {total} {small}."],
                [f"Bar model: {n} equal parts of {f} {small}.", f"Count on: {', '.join(str(f * i) for i in range(1, min(n, 4) + 1))}{' ...' if n > 4 else ''} {total}."],
                f"“{big.capitalize()} are bigger, so there are more {small}: multiply.”", tools)


def _small(total, small, big, f, n, tools):
    """small unit to big unit: how many groups of f in total."""
    return _sup([f"Make {total} {small} with cubes or marks on a strip.", f"Ring groups of {f} {small}: each group is 1 {big[:-1] if big.endswith('s') else big}.", f"Count the groups: {n}."],
                [f"Number line 0 to {total}, jumps of {f}.", f"{n} jumps: {total} ÷ {f} = {n}."],
                f"“{big.capitalize()} are bigger, so there are fewer of them: divide.”", tools)


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s_ in zip(L[sec], lst):
            p["guide"] = p.get("guide", "") + _gd(support=s_)


NLJ = lambda to, step: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
_add_support(L, {
    "prereq": [
        _sup(["Hold a foot ruler.", "Count the inch marks: 12."], ["Draw a bar of 1 foot with 12 inch marks."], "“1 foot is 12 inches.”",
             [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}]),
        _sup(["Lay 3 foot rulers along a yardstick.", "They fit exactly: 3 feet."], ["Draw the yard bar: 3 feet."], "“1 yard is 3 feet.”", [CT("yd-ft", 1, 2)]),
        _sup(["Make 4 groups of 12 cubes (1 ten and 2 ones each).", "4 tens = 40, 4 twos = 8: 48."], ["Area model: 4 by 10 and 4 by 2.", "40 + 8 = 48."],
             "“4 twelves: 4 tens and 4 twos.”", [CV(4, 12, ""), MC(4)]),
    ],
    "ido": [
        _big(3, "feet", "inches", 12, 36, [CV(3, 12, "inches"), CT("ft-in", 1, 2, 3)]),
        _big(6, "yards", "feet", 3, 18, [CV(6, 3, "feet"), CT("yd-ft", 1, 2, 6)]),
        _small(48, "inches", "feet", 12, 4, [GP(48, 12, "inches"), NLJ(48, 12)]),
    ],
    "wedo": [
        _big(5, "feet", "inches", 12, 60, [CV(5, 12, "inches"), CT("ft-in", 1, 5)]),
        _big(4, "yards", "feet", 3, 12, [CV(4, 3, "feet"), CT("yd-ft", 1, 4)]),
        _sup(["Show 1 mile as a card “5,280 feet”.", "Take 2 cards: 5,280 + 5,280.", "5,000 + 5,000 = 10,000; 280 + 280 = 560: 10,560."], ["Bar model: 2 equal parts of 5,280 feet.", "Double 5,280."],
             "“Miles are bigger, so there are more feet: multiply.”", [CV(2, 5280, "feet"), CT("mi-ft", 1, 2)]),
        _small(9, "feet", "yards", 3, 3, [GP(9, 3, "feet"), CT("yd-ft", 1, 2, 3)]),
    ],
    "youdo": [
        _big(2, "feet", "inches", 12, 24, [CV(2, 12, "inches"), CT("ft-in", 1, 2)]),
        _big(3, "yards", "feet", 3, 9, [CV(3, 3, "feet"), CT("yd-ft", 1, 2, 3)]),
        _big(3, "feet", "inches", 12, 36, [CV(3, 12, "inches"), CT("yd-in", 1)]),
        _small(72, "inches", "feet", 12, 6, [GP(72, 12, "inches"), NLJ(72, 12)]),
        _small(15, "feet", "yards", 3, 5, [GP(15, 3, "feet"), NLJ(15, 3)]),
        _sup(["Lay 4 foot rulers in a row: 48 inches.", "Lay a 50-inch tape next to them: the tape is longer.", "4 feet < 50 inches."], ["Number line 0 to 50 in inches. Mark 48 and 50."],
             "“Same unit first. Then compare.”", [CT("ft-in", 1, 4), {"k": "numberline", "from": 40, "to": 52, "step": 1, "labels": [40, 48, 50, 52], "marks": [48, 50]}]),
        _sup(["Lay 6 foot rulers, then 5 more: 11 feet.", "Count the inches in 12s: 11 × 12 = 132."], ["Bar: 6 feet and 5 feet make 11 feet.", "Bar model: 11 equal parts of 12 inches: 120 + 12."],
             "“Add the feet. Then change to inches.”", [CV(11, 12, "inches"), CT("ft-in", 1, 5, 6, 11)]),
        _sup(["Make 7 yards with 21 foot strips (3 for each yard).", "Take away 5 foot strips.", "Count: 16 feet left."], ["Draw 7 yard bars split into 3 feet.", "Cross out 5 feet. Count the rest: 16."],
             "“Make the units the same, then subtract.”", [CV(7, 3, "feet"), {"k": "barmodel", "mode": "partwhole", "whole": 21, "parts": [5, "?"], "unit": "feet", "answer": 16}]),
        _small(1760, "yards", "laps", 440, 4, [GP(1760, 440, "yards"), NLJ(1760, 440)]),
    ],
    "exit": [
        _big(8, "feet", "inches", 12, 96, [CV(8, 12, "inches"), CT("ft-in", 1, 8)]),
        _small(24, "feet", "yards", 3, 8, [GP(24, 3, "feet"), NLJ(24, 3)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 8 × 12.", steps=["8 × 10 = 80.", "8 × 2 = 16.", "80 + 16 = 96."],
        point="12 is 10 and 2, so 8 twelves is 8 tens and 8 twos: 80 + 16 = 96.", ell="Frame: “8 times 12 is 96.”",
        tier2="Multiplication chart: read down the 8s column to 12.", watch="Writing 86 or 108. Response: “8 tens and 8 twos.”",
        tools=[{"k": "multchart", "col": 8, "row": 12}, {"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}],
        support=_sup(["Make 8 rows of 12 counters.", "Split each row into 10 and 2.", "80 + 16 = 96."], ["Area model: 8 by 10 and 8 by 2.", "80 + 16 = 96."],
                     "“Split 12 into 10 and 2.”", [{"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}])),
    _gd(intro="In this box we find 3/4 of 20.", steps=["Find 1/4: 20 ÷ 4 = 5.", "3 quarters: 3 × 5 = 15.", "Write 15."],
        point="Quarters are 4 equal parts. 1 part is 5, so 3 parts are 15.", ell="Frame: “1 quarter is 5. 3 quarters are 15.”",
        tier2="Bar of 20 in 4 equal parts.", watch="Writing 5 (stopped at 1 quarter). Response: “We need 3 quarters.”",
        tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}],
        support=_sup(["Share 20 counters into 4 equal groups: 5 each.", "Take 3 groups: 15."], ["Bar of 20 in 4 parts. Shade 3.", "3 × 5 = 15."],
                     "“Divide by the denominator. Multiply by the numerator.”", [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
    _gd(intro="In this box we subtract 3,508 − 1,276.", steps=["Ones: 8 − 6 = 2.", "Tens: 0 − 7: exchange 1 hundred. 10 − 7 = 3.", "Hundreds: 4 − 2 = 2.", "Thousands: 3 − 1 = 2. Write 2,232."],
        point="When the top digit is too small, exchange 1 from the next place for 10.", ell="Frame: “0 − 7? Not enough. I exchange.”",
        tier2="Place value counters on a Th H T O chart.", watch="Writing 2,372 (bottom minus top). Response: “Top minus bottom. Exchange first.”",
        tools=[{"k": "column", "op": "-", "a": "3,508", "b": "1,276"}],
        support=_sup(["Build 3,508 with place value counters.", "Exchange 1 hundred for 10 tens.", "Take away 1,276. Read 2,232."],
                     ["Open number line: 1,276 to 1,300 (+24), to 3,500 (+2,200), to 3,508 (+8).", "24 + 2,200 + 8 = 2,232."], "“Exchange 1 for 10 when a column is not enough.”",
                     [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,508"},
                      {"k": "numberline", "open": True, "from": 1276, "to": 3508, "jumps": [[1276, 1300, "+24"], [1300, 3500, "+2,200"], [3500, 3508, "+8"]]}])),
    _gd(intro="In this box we find the missing angle in a right angle.", steps=["A right angle is 90°.", "90 − 60 = 30.", "Write 30°."],
        point="The 2 parts fill the right angle, so they add to 90°.", ell="Frame: “60 + 30 = 90.”",
        tier2="Count on from 60 to 90 in 10s.", watch="Writing 120 (used 180). Response: “The square means 90°.”",
        tools=[{"k": "angle", "deg": 90, "split": 60}],
        support=_sup(["Fold a paper square corner: 90°.", "Cover 60° with a paper wedge.", "The gap is 30°."], ["Bar of 90: 60 and ?", "90 − 60 = 30."],
                     "“The parts fill the right angle.”", [{"k": "angle", "deg": 90, "split": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, "?"], "answer": 30}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# doublenumberline convert barmodel ratiotable ruler numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 8, "row": 12}, {"k": "array", "rows": 8, "cols": 12, "split": 10, "showTotal": True}, {"k": "areamodel", "a": 8, "b": 12, "split": "place"}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barbuilder", "target": {"mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5, "k": "barmodel"}}],
        [{"k": "column", "op": "-", "a": "3,508", "b": "1,276"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,508"}, {"k": "base10", "a": 3508, "b": 1276, "op": "-"}],
        [{"k": "angle", "deg": 90, "split": 60}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, "?"], "answer": 30}, {"k": "protractor", "deg": 90}],
    ],
    "prereq": [
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "ruler"}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, {"k": "ratiotable", "rows": ["yd", "ft"], "pairs": [[1, 3], [2, 6]], "moves": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "", "answer": 48}, {"k": "multchart", "col": 4}, {"k": "barbuilder", "story": "4 × 12 =", "target": {"mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "", "answer": 48, "k": "barmodel"}}],
    ],
    "ido": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 36, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24], [3, 36]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 18, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6], [6, 18]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 6]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 3, "total": "?", "unit": "feet", "answer": 18}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 48, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24], [3, 36], [4, 48]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "group", "total": 48, "each": 12, "groups": "?", "unit": "inches", "answer": 4}],
    ],
    "wedo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 60, "step": 12, "label": "in"}, "pairs": [[1, 12], [5, 60]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 12, "total": "?", "unit": "inches", "answer": 60}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 12, "step": 3, "label": "ft"}, "pairs": [[1, 3], [4, 12]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 3, "total": "?", "unit": "feet", "answer": 12}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "mi"}, "bottom": {"from": 0, "to": "10,560", "step": 5280, "label": "ft"}, "pairs": [[1, 5280], [2, "10,560"]]}, {"k": "convert", "pair": "mi-ft", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 5280, "total": "?", "unit": "feet", "answer": 10560}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 9, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6], [3, 9]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "group", "total": 9, "each": 3, "groups": "?", "unit": "feet", "answer": 3}],
    ],
    "youdo": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}, "pairs": [[1, 12], [2, 24]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "unit": "inches", "answer": 24}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 9, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6], [3, 9]]}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "unit": "feet", "answer": 9}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 36, "step": 36, "label": "in"}, "pairs": [[1, 36]]}, {"k": "convert", "pair": "yd-in", "rows": [1]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "group", "total": 72, "each": 12, "groups": "?", "unit": "inches", "answer": 6}, {"k": "numberline", "from": 0, "to": 72, "step": 12, "labels": "all"}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "group", "total": 15, "each": 3, "groups": "?", "unit": "feet", "answer": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all"}],
        [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 48, "step": 12, "label": "in"}, "pairs": [[1, 12], [4, 48]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "inches", "answer": 48}],
        [{"k": "barbuilder", "story": "Ali jumps 6 feet. Omar jumps 5 feet. Find how many inches they jump in all.", "target": {"mode": "equal", "groups": 11, "each": 12, "total": "?", "unit": "inches", "answer": 132, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 11, "each": 12, "total": "?", "unit": "inches", "answer": 132}, {"k": "doublenumberline", "top": {"from": 0, "to": 11, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 132, "step": 12, "label": "in"}, "pairs": [[1, 12], [5, 60], [6, 72], [11, 132]]}],
        [{"k": "barbuilder", "story": "A rope is 7 yards long. Ali cuts off 5 feet. 1. Convert 7 yards to feet. 2. Find the feet left.", "target": {"mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "feet", "answer": 21, "k": "barmodel"}}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "feet", "answer": 21}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3, 4]}],
        [{"k": "barbuilder", "story": "A track is 440 yards long. 1 mile = 1,760 yards. Find the laps in 1 mile.", "target": {"mode": "group", "total": 1760, "each": 440, "groups": "?", "unit": "yards", "answer": 4, "k": "barmodel"}}, {"k": "barmodel", "mode": "group", "total": 1760, "each": 440, "groups": "?", "unit": "yards", "answer": 4}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3, 4]}],
    ],
    "exit": [
        [{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 96, "step": 12, "label": "in"}, "pairs": [[1, 12], [8, 96]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 8]}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 12, "total": "?", "unit": "inches", "answer": 96}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "group", "total": 24, "each": 3, "groups": "?", "unit": "feet", "answer": 8}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all"}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 96, "rows": 12}, {"k": "areamodel", "a": 8, "b": 12, "split": "place"}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": "?", "answer": 5}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "3,508"}, {"k": "numberline", "open": True, "from": 1276, "to": 3508, "jumps": [[1276, 1300, "+24"], [1300, 3500, "+2,200"], [3500, 3508, "+8"]]}),
        ({"k": "protractor", "deg": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [60, "?"], "answer": 30}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}, "pairs": [[1, 3], [2, 6]]}),
        ({"k": "equalgroups", "groups": 4, "each": 12, "total": "?"}, {"k": "areamodel", "a": 4, "b": 12, "split": "place"}),
    ],
    "ido": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}),
        ({"k": "paperfold", "shape": "strip", "parts": 6, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 3, "total": "?", "unit": "feet", "answer": 18}),
        ({"k": "barmodel", "mode": "group", "total": 48, "each": 12, "groups": "?", "unit": "inches", "answer": 4}, {"k": "numberline", "from": 0, "to": 48, "step": 12, "labels": "all"}),
    ],
    "wedo": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 12, "total": "?", "unit": "inches", "answer": 60}),
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 3, "total": "?", "unit": "feet", "answer": 12}),
        ({"k": "pvchart", "digits": "5280", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 5280, "total": "?", "unit": "feet", "answer": 10560}),
        ({"k": "barmodel", "mode": "group", "total": 9, "each": 3, "groups": "?", "unit": "feet", "answer": 3}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2, 3]}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "unit": "inches", "answer": 24}),
        ({"k": "paperfold", "shape": "strip", "parts": 3, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 3, "total": "?", "unit": "feet", "answer": 9}),
        ({"k": "convert", "pair": "yd-in", "rows": [1]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "inches", "answer": 36}),
        ({"k": "barmodel", "mode": "group", "total": 72, "each": 12, "groups": "?", "unit": "inches", "answer": 6}, {"k": "numberline", "from": 0, "to": 72, "step": 12, "labels": "all"}),
        ({"k": "barmodel", "mode": "group", "total": 15, "each": 3, "groups": "?", "unit": "feet", "answer": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all"}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 4]}, {"k": "numberline", "from": 40, "to": 52, "step": 1, "labels": [40, 48, 50, 52], "marks": [48, 50]}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 5, 6, 11]}, {"k": "barmodel", "mode": "equal", "groups": 11, "each": 12, "total": "?", "unit": "inches", "answer": 132}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 1}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "unit": "feet", "answer": 21}),
        ({"k": "barmodel", "mode": "group", "total": 1760, "each": 440, "groups": "?", "unit": "yards", "answer": 4}, {"k": "numberline", "from": 0, "to": 1760, "step": 440, "labels": "all"}),
    ],
    "exit": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 8]}, {"k": "barmodel", "mode": "equal", "groups": 8, "each": 12, "total": "?", "unit": "inches", "answer": 96}),
        ({"k": "barmodel", "mode": "group", "total": 24, "each": 3, "groups": "?", "unit": "feet", "answer": 8}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all"}),
    ],
})
