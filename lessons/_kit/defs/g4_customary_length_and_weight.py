"""G4 · Customary length and weight - inches, feet, yards, ounces and pounds. Custom CCSS lesson (4.MD.A.1), batch 5.
No White Rose step. Sources: the CCSS standard (know relative sizes of measurement units within one system; express
measurements in a larger unit in terms of a smaller unit; record measurement equivalents in a two-column table, e.g.
1 ft = 12 in, so 4 ft = 48 in) and its EE M.EE.4.MD.1 (identify the smaller unit that makes up a larger unit: inches in
a foot) for the Tier 2 notes. We say "mass" in steps (Fixed math words); the title keeps the pacing's word "weight".
Pictures: two-column tables, a yard bar, a pound bar of 16 ounces and a plain kitchen scale, our own."""
import svg
from lessons import BOX, choices, _gd
from defs._cc_b4 import eqs, xeq
from defs._cc_b5 import (conv_table, yard_bar, yard_row, unit_bars, scale_pic, rect_sides, frame, vis, finish, warm_guide, N, guide, learn_guide)

def straight_split(a, r=170, fs=30):
    """a straight line (180°) split by a ray: a° on the left, ? on the right."""
    import math
    ox, oy = r + 14, r * 0.62 + 14
    rad = math.radians(180 - a)
    b = (f'<line x1="14" y1="{oy}" x2="{ox + r}" y2="{oy}" stroke="#222" stroke-width="3.4"/>'
         f'<line x1="{ox}" y1="{oy}" x2="{ox + r * 0.6 * math.cos(rad):.1f}" y2="{oy - r * 0.6 * math.sin(rad):.1f}" stroke="#1f4e8c" stroke-width="3.4"/>')
    m1, m2 = math.radians(180 - a / 2), math.radians((180 - a) / 2)
    rr = r * 0.5
    b += f'<text x="{ox + rr * math.cos(m1):.1f}" y="{oy - rr * math.sin(m1) + fs * .36:.1f}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" text-anchor="middle">{a}°</text>'
    b += f'<text x="{ox + rr * 1.15 * math.cos(m2):.1f}" y="{oy - rr * 1.15 * math.sin(m2) + fs * .36:.1f}" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="#c4560c" text-anchor="middle">?</text>'
    return svg._svg(2 * r + 28, oy + 10, b)


CV = lambda n, each, unit: {"k": "barmodel", "mode": "equal", "groups": n, "each": each, "total": "?", "unit": unit, "answer": n * each}
MC = lambda c: {"k": "multchart", "col": c}
LB = unit_bars("1 pound", "", 16, label_small="ounces")

L = dict(
    id="G4_Customary_length_and_weight", warm_h=30, check_h=46,
    tools=["ruler", "scale", "barmodel", "multchart"],
    grade="Grade 4",
    title="Customary length and weight - inches, feet, yards, ounces and pounds",
    ican="I can convert feet to inches, yards to feet and pounds to ounces. I can record them in a table.",
    ccss="4.MD.A.1",
    wrm="Custom CCSS lesson · #47",
    student_intro="In this lesson we will convert big units to small units. We will use inches, feet, yards, ounces and pounds.",
    warm4=[
        dict(q='<p class="big">9 × 4 =</p>', a="36", slide="9 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the missing angle.<div class="vis">{straight_split(130)}</div>{eqs("130° + {B} ° = 180°", fs=34)}', a="50°",
             slide="130° + ___° = 180°", strand="Angles", when="last month", calc=False),
        dict(q=f'Round 7,451 to the nearest hundred.{frame(BOX)}', a="7,500",
             slide="Round 7,451 to the nearest hundred.", strand="Place value", when="last term", calc=False),
        dict(q=f'Find the sum.<div class="vis">{xeq([(3, 5), "+", (4, 5), "=", (None, 5)], fs=40)}</div>', a="7/5 (or 1 2/5)", slide="Find the sum.", strand="Fractions", when="last month", calc=False),
    ],
    prereq=[
        dict(q='<p class="big">3 × 12 =</p>', a="36", slide="3 × 12 = ___", calc=True),
        dict(q='<p class="big">2 × 16 =</p>', a="32", slide="2 × 16 = ___", calc=True),
        dict(q=f'Circle the inches in 1 foot.{choices([10, 12, 100])}', a="12", slide="1 foot = ___ inches: 10, 12 or 100?"),
    ],
    intro=dict(
        vocab=[("foot (feet)", "12 inches; 3 feet = 1 yard"), ("pound", "16 ounces"), ("table", "rows and columns that show equal amounts")],
        svg=yard_bar(1),
        rule="1 big unit is many small units, so multiply. 1 foot = 12 inches, 1 yard = 3 feet, 1 pound = 16 ounces.",
        stem="1 ___ = ___ ___. So ___ ___ = ___ ___.",
    ),
    ido=[
        dict(prompt="Complete the table.", svg=conv_table(["feet", "inches"], [[1, 12], [2, 24], [3, None], [4, None]]),
             work=frame(f'4 feet = {BOX} inches'), a="36 · 48 (4 feet = 48 inches)"),
        dict(prompt="Convert pounds to ounces.", svg=LB, work=frame(f'2 pounds = {BOX} ounces'),
             a="32 ounces"),
        dict(prompt="Complete the table.", svg=conv_table(["yards", "feet"], [[1, 3], [2, None], [5, None]]),
             work=frame(f'5 yards = {BOX} feet'), a="6 · 15 (5 yards = 15 feet)"),
    ],
    wedo=[
        dict(prompt="Circle the best estimate for the mass of an apple.", work=choices(["5 ounces", "5 pounds", "5 kilograms", "5 tons"]), a="5 ounces"),
        dict(prompt="Convert pounds to ounces.", svg=scale_pic(3, "pounds"), work=frame(f'{BOX} ounces'), a="48"),
        dict(prompt="Complete the table.", svg=conv_table(["yards", "feet"], [[2, None], [4, None], [6, None]]), work="", a="6, 12, 18"),
        dict(prompt="Compare. Circle >, < or =.", work='<p class="big">2 feet ○ 20 inches</p>' + choices(["<", ">", "="]), a="> (2 feet = 24 inches)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the table.", svg=conv_table(["feet", "inches"], [[1, 12], [2, None]]), work="", a="24"),
        dict(stars=1, prompt="Convert yards to feet.", svg=yard_row(2), work=eqs("2 yards = {B} feet"), a="6"),
        dict(stars=1, prompt="Complete the table.", svg=conv_table(["pounds", "ounces"], [[1, 16], [4, None]]), work="", a="64"),
        dict(stars=2, prompt="Complete the table.", svg=conv_table(["feet", "inches"], [[5, None], [6, None], [7, None]]), work="", a="60, 72, 84"),
        dict(stars=2, prompt="Complete the table.", svg=conv_table(["pounds", "ounces"], [[6, None], [7, None]]), work="", a="96, 112"),
        dict(stars=2, prompt="Compare. Circle >, < or =.", work='<p class="big">3 pounds ○ 50 ounces</p>' + choices(["<", ">", "="]), a="< (3 pounds = 48 ounces)"),
        dict(stars=3, prompt="A bag of rice has a mass of 5 pounds. Find the mass in ounces.", svg=scale_pic(5, "pounds"), work=frame(f'{BOX} ounces'), a="80 ounces"),
        dict(stars=3, prompt="Hamad is 4 feet 6 inches tall. 1. Convert 4 feet to inches. 2. Write the height in inches.", work=frame(f'1. 4 feet = {BOX} inches') + frame(f'2. {BOX} + 6 = {BOX} inches'), a="54 inches (4 × 12 = 48, 48 + 6 = 54)", multistep=True),
    ],
    exit=[
        dict(prompt="Circle the best estimate for the mass of a laptop.", work=choices(["a) 4 pounds", "b) 4 grams", "c) 40 kilograms", "d) 4 tons"]), a="a) 4 pounds"),
        dict(prompt="Complete the table.", svg=conv_table(["feet", "inches"], [[1, 12], [8, None], [10, None]]), work="", a="96, 120"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.MD.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="A big customary unit is made of small units: 1 foot = 12 inches, 1 yard = 3 feet, 1 pound = 16 ounces; to change big to small, multiply.",
    dnm="record each fact in a two-column table and add the same amount each row (12, 16 or 3). The number of small units is always bigger.",
    model="A two-column table (feet and inches, pounds and ounces), the yard bar (3 feet) and the pound bar (16 ounces).",
    avoid="Adding the unit fact (4 feet = 16 inches). Say: “4 groups of 12.” Say “mass”, not “weight”, in the steps.",
    strands=["multiply facts", "angles", "place value", "fractions"],
    checks=["3 × 12 = 36.", "2 × 16 = 32.", "1 foot = 12 inches."],
    gate="if × 12 and × 16 are slow, give a multiplication chart or let students add 12 or 16 down the table.",
    vocab=[("foot (feet)", "12 inches; 3 feet = 1 yard"), ("pound", "16 ounces"), ("table", "rows and columns that show equal amounts")],
    words=["“How many inches in 1 foot? In 4 feet?”", "“Big unit to small unit: multiply.”", "“Each row adds 12.”"],
    routine="Say the unit fact. Write it in the first row. Add a row each time. Check: 4 rows of 12 is 4 × 12.",
    route=["Feet and inches table: 12, 24, 36, 48.", "Pounds and ounces: 16, 32.", "Yards and feet: 3, 6, 15."],
    ido_watch=["<b>Adding 1 each row (12, 13, 14):</b> “Each foot is 12 more inches.”"],
    talk="A says the unit fact, B fills one row of the table. Swap each row.",
    wedo_watch=["<b>2 feet &lt; 20 inches because 2 is small:</b> “Change to inches first: 24 inches.”"],
    stuck="Give real objects: a ruler (1 foot), a yardstick, a 1-pound bag. Count the inches on the ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers, a yardstick and multiplication charts on the tables.",
    skip="Protect: feet to inches and pounds to ounces in a table. Leave the ★★★ Hamad problem for later.",
    exits=["Best estimate for a laptop: 4 pounds. Shows: a sense of how heavy 1 pound is.", "8 feet = 96 inches, 10 feet = 120 inches. Shows: a table with × 12."],
    show="“1 yard = 3 feet. Complete: 3 yards = ___ feet.” (9.)",
    stems="“1 ___ = ___ ___. So ___ ___ = ___ ___.” “Big unit to small unit: multiply.”",
    support="A ruler, a yardstick, a 1-pound bag, a fact card (12 inches = 1 foot, 3 feet = 1 yard, 16 ounces = 1 pound) and a multiplication chart.",
)
L["warm_guide"] = warm_guide(["multiply facts", "angles", "place value", "fractions"], "Give a multiplication chart for box 1, a number line from 7,400 to 7,500 for box 3 and fraction bars for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will convert big units to small units.",
    point="Each big unit is a group of small units (1 foot is 12 inches), so we multiply.",
    ell="Pre-teach foot, pound, table. Hold up a ruler and a 1-pound bag. Frame: “1 pound is 16 ounces.”",
    student="“1 foot = 12 inches. 1 pound = 16 ounces.” Choral, partner, alone.",
    tier2="EE M.EE.4.MD.1 (identify the smaller unit in a larger unit): count the 12 inches on a real ruler before using a table.",
    watch="Adding the fact instead of multiplying. Response: “4 feet: 4 groups of 12.”")

NOTES = {
    "prereq": [
        N("We multiply 3 by 12.", "3 groups of 12: split 12 into 10 and 2 to multiply.", ["3 × 10 = 30.", "3 × 2 = 6.", "30 + 6 = 36."], "Frame: “3 times 12 is ___.”",
          "Multiplication chart, column 3.", "Writing 15 (3 + 12). Response: “3 groups of 12.”", tools=[MC(3)], stuck="Gate: give the multiplication chart."),
        N("We multiply 2 by 16.", "2 groups of 16 is 16 and 16 more.", ["16 + 16 = 32."], "Frame: “2 times 16 is ___.”", "Count on 16 from 16 with base ten.",
          "Writing 18 (2 + 16). Response: “2 groups of 16.”", tools=[CV(2, 16, "")]),
        N("We find how many inches are in 1 foot.", "A foot ruler shows 12 inches: 1 foot = 12 inches.", ["Show a foot ruler.", "Count the inches from 0 to 12.", "Circle 12."],
          "Frame: “1 foot is 12 inches.”", "Use a real foot ruler: count the inches together.", "Circling 10 or 100. Response: “Count the inches on the ruler.”",
          tools=[{"k": "ruler"}]),
    ],
    "ido": [
        N("We complete a feet and inches table.", "Each foot is 12 inches, so each row is 12 more: 4 feet is 4 groups of 12.", ["Row 1: 1 foot = 12 inches.", "Add 12: 24, 36, 48.", "4 feet = 48 inches."],
          "Point to each row. Frame: “3 feet = ___ inches.”", "Count in 12s on a ruler.", "Adding 1 each row. Response: “Each foot is 12 inches.”",
          tools=[CV(4, 12, "inches")], say="“How many inches in 1 foot? In 2 feet?”"),
        N("We convert 2 pounds to ounces.", "The bar shows 1 pound is 16 ounces. 2 pounds is 2 groups of 16.", ["Count the ounces in 1 pound: 16.", "2 pounds: 16 + 16 = 32."],
          "Pre-teach pound and ounce with a real bag. Frame: “1 pound is 16 ounces.”", "Count the 16 parts of the pound bar.",
          "Writing 18 (16 + 2). Response: “2 groups of 16.”", tools=[CV(2, 16, "ounces")], student="“2 pounds is 32 ounces.”"),
        N("We complete a yards and feet table.", "The yard bar shows 3 feet in each yard, so 5 yards is 5 groups of 3.", ["1 yard = 3 feet.", "2 yards = 6 feet.", "5 yards = 5 × 3 = 15 feet."],
          "Frame: “5 yards = ___ feet.”", "Lay 3 rulers on a yardstick.", "Writing 8 (5 + 3). Response: “5 groups of 3.”", tools=[CV(5, 3, "feet")]),
    ],
    "wedo": [
        N("We find the best estimate for the mass of an apple.", "An apple is light: about as heavy as 5 small erasers. 1 pound is 16 ounces, so 5 pounds is much too heavy; a ton is as heavy as a car.",
          ["Hold an apple. Is it light or heavy?", "Compare: a 1-pound bag is heavier.", "Cross out the units that are too heavy.", "Circle 5 ounces."],
          "Pre-teach “best estimate”: the closest amount. Frame: “An apple is about ___.”", "Real apple and a 1-pound bag in each hand.",
          "Circling 5 pounds (same number). Response: “Hold a 1-pound bag. Is 5 of them like 1 apple?”", tools=[{"k": "scale"}]),
        N("We convert 3 pounds to ounces.", "Each pound is 16 ounces, so pounds × 16 gives ounces.", ["1 pound = 16 ounces.", "3 × 16 = 48."], "Frame: “3 pounds = ___ ounces.”",
          "Count on in 16s: 16, 32, 48.", "Writing 19. Response: “3 groups of 16.”", tools=[CV(3, 16, "ounces"), {"k": "scale"}]),
        N("We complete a yards and feet table.", "Each yard is 3 feet, so each row is 3 more.", ["2 × 3 = 6.", "4 × 3 = 12.", "6 × 3 = 18."], "Frame: “___ yards = ___ feet.”",
          "Count in 3s.", "Writing 5, 7, 9 (adding 3). Response: “Yards times 3.”", tools=[CV(6, 3, "feet")]),
        N("We compare 2 feet and 20 inches.", "We can only compare the same unit: 2 feet is 24 inches.", ["2 × 12 = 24 inches.", "24 is greater than 20.", "Circle >."],
          "Frame: “2 feet is ___ inches.”", "Hold 2 rulers next to a 20-inch strip.", "Circling < because 2 is small. Response: “Same unit first.”",
          tools=[CV(2, 12, "inches")]),
    ],
    "youdo": [
        N("We convert 2 feet to inches.", "Each foot is 12 inches, so 2 feet is 2 groups of 12.", ["2 × 12 = 24."], "Frame: “2 feet = ___ inches.”", "Count on 12 from 12.",
          "Writing 14. Response: “2 groups of 12, not 2 + 12.”", tell="“Use the table. Add 12 for the next row.”", tools=[CV(2, 12, "inches")]),
        N("We convert 2 yards to feet.", "The bars show 3 feet in each yard.", ["Count the feet in the bars: 6."], "Frame: “2 yards = ___ feet.”", "Count the foot parts.",
          "Writing 5 (2 + 3). Response: “Count the foot parts in both yards.”", tell="“Count the feet in both yards.”", tools=[CV(2, 3, "feet")]),
        N("We convert 4 pounds to ounces.", "Each pound is 16 ounces, so 4 pounds is 4 groups of 16.", ["4 × 16: double 16 is 32.", "Double 32 is 64."], "Frame: “4 pounds = ___ ounces.”", "Count on in 16s: 16, 32, 48, 64.",
          "Writing 20 (4 + 16). Response: “4 groups of 16, not 4 + 16.”", tell="“1 pound is 16 ounces. Multiply by 16.”", tools=[CV(4, 16, "ounces")]),
        N("We complete a feet and inches table.", "Each foot is 12 inches, so each row is 12 more.", ["5 × 12 = 60.", "Add 12: 72.", "Add 12: 84."], "Frame: “___ feet = ___ inches.”",
          "Multiplication chart for 5 × 12.", "Writing 61, 62. Response: “Each foot adds 12.”", tell="“Find the first row. Then add 12 each time.”",
          tools=[CV(7, 12, "inches")]),
        N("We complete a pounds and ounces table.", "Each pound is 16 ounces, so each row is 16 more.", ["6 × 16 = 96.", "Add 16: 112."], "Frame: “___ pounds = ___ ounces.”",
          "Count on in 16s on a list: 16, 32, 48, 64, 80, 96, 112.", "Writing 22 (6 + 16). Response: “6 groups of 16.”", tell="“Start with 6 × 16. Then add 16.”", tools=[CV(7, 16, "ounces")]),
        N("We compare 3 pounds and 50 ounces.", "Same unit first: 3 pounds is 48 ounces, and 48 is less than 50.", ["3 × 16 = 48.", "48 is less than 50.", "Circle <."],
          "Frame: “3 pounds is ___ ounces.”", "Use the table from We Do.", "Circling >. Response: “Change to ounces first.”",
          tell="“Change to the same unit before you compare.”", tools=[CV(3, 16, "ounces")]),
        N("We find the mass of a 5-pound bag in ounces.", "5 pounds is 5 groups of 16 ounces.", ["1 pound = 16 ounces.", "5 × 16 = 80."],
          "Pre-teach “bag of rice” and “mass”. Frame: “The mass is ___ ounces.”", "Count on in 16s: 16, 32, 48, 64, 80.",
          "Writing 21. Response: “5 groups of 16.”", tell="“Pounds to ounces: multiply by 16.”", tools=[CV(5, 16, "ounces")]),
        N("We write 4 feet 6 inches in inches.", "4 feet is 48 inches; the 6 inches are extra, so add them.", ["4 feet = 4 × 12 = 48 inches.", "48 + 6 = 54 inches."],
          "Frame: “4 feet is ___ inches. Plus 6 is ___.”", "Mark 4 rulers and 6 more inches on a strip.",
          "Writing 46 (4 and 6 together). Response: “Change 4 feet to inches first.”", tell="“Two steps: change the feet, then add the inches.”",
          tools=[CV(4, 12, "inches")]),
    ],
    "exit": [
        N("We find the best estimate for the mass of a laptop.", "A laptop is about as heavy as 4 bags of 1 pound. 4 grams is lighter than a pencil, 40 kilograms is as heavy as a child, and 4 tons is as heavy as a car.",
          ["Think: light, middle or very heavy?", "Cross out the units that are too light or too heavy.", "Circle 4 pounds."], "Read each choice aloud once. Frame: “A laptop is about ___.”", "Allow a 1-pound bag to hold.",
          "Circling 4 grams (same number). Response: “Is a laptop as light as a paper clip?”", reveals="Has a sense of 1 pound."),
        N("We complete a feet and inches table.", "Each foot is 12 inches, so feet × 12 gives inches.", ["8 × 12 = 96.", "10 × 12 = 120."], "Read the headings aloud once.", "Allow the fact card.",
          "Writing 20 and 22 (adding). Response: “Each foot is 12 inches: multiply by 12.”", reveals="Records equivalents in a two-column table."),
    ],
}

# ---- 26 Nov additions (qw7): tools pre-loaded, support card on every problem (before finish), warm-up guides below
FI = lambda rows: {"k": "convert", "pair": "ft-in", "rows": rows}
YF = lambda rows: {"k": "convert", "pair": "yd-ft", "rows": rows}
LO = lambda rows: {"k": "convert", "pair": "lb-oz", "rows": rows}
RUL = {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "ribbon"}


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


NOTES["prereq"][0]["tools"] = [MC(3), CV(3, 12, "")]
NOTES["prereq"][2]["tools"] = [RUL, FI([1])]
NOTES["ido"][0]["tools"] = [FI([1, 2, 3, 4]), CV(4, 12, "inches")]
NOTES["ido"][1]["tools"] = [LO([1, 2]), CV(2, 16, "ounces")]
NOTES["ido"][2]["tools"] = [YF([1, 2, 5]), CV(5, 3, "feet")]
NOTES["wedo"][0]["tools"] = [{"k": "scale", "mode": "dial", "value": 5, "max": 16, "step": 2, "minor": 2, "unit": "oz"}]
NOTES["wedo"][1]["tools"] = [LO([1, 2, 3]), CV(3, 16, "ounces"), {"k": "scale", "mode": "dial", "value": 3, "max": 10, "unit": "lb"}]
NOTES["wedo"][2]["tools"] = [YF([2, 4, 6]), CV(6, 3, "feet")]
NOTES["wedo"][3]["tools"] = [FI([1, 2]), {"k": "barmodel", "mode": "compare", "bars": [{"label": "2 feet", "value": 24}, {"label": "20 inches", "value": 20}], "diff": "?", "unit": "inches"}]
for _i, _t in enumerate([FI([1, 2]), YF([1, 2]), LO([1, 4]), FI([5, 6, 7]), LO([6, 7]), LO([1, 3]), LO([1, 5]), FI([1, 4])]):
    NOTES["youdo"][_i]["tools"] = [_t] + NOTES["youdo"][_i]["tools"]
NOTES["exit"][1]["tools"] = [FI([1, 8, 10]), CV(10, 12, "inches")]
SUP = {
    "prereq": [
        _sup(["Make 3 groups of 12 cubes (a ten stick and 2 cubes each).", "Count the tens: 30. Count the ones: 6. 36."], ["Draw 3 bars of 12. Split each into 10 and 2.", "3 × 10 = 30, 3 × 2 = 6."],
             "“3 groups of 12: 3 tens and 3 twos.”", [CV(3, 12, ""), {"k": "array", "rows": 3, "cols": 12, "split": 10, "showTotal": True}]),
        _sup(["Make 2 groups of 16 with base 10 (1 ten, 6 ones each).", "Join them: 2 tens, 12 ones. Exchange 10 ones: 32."], ["Bar: 2 parts of 16. 16 + 16 = 32."],
             "“2 groups of 16 is double 16.”", [CV(2, 16, "")]),
        _sup(["Hold a 1-foot ruler. Count the inches with a finger: 1 to 12."], ["Draw a ruler from 0 to 12 inches. Label the end 1 foot."],
             "“1 foot is 12 inches.”", [RUL]),
    ],
    "ido": [
        _sup(["Lay 1 ruler (12 inches) for 1 foot, then 2, 3, 4 rulers end to end.", "Count the inches in 12s: 12, 24, 36, 48."], ["Table: each row adds 12.", "Bar: 4 parts of 12 inches."],
             "“Each foot is 12 inches. 4 feet is 4 groups of 12.”", [FI([1, 2, 3, 4]), CV(4, 12, "inches")]),
        _sup(["Put 16 ounce cubes in a bag for 1 pound. Make 2 bags.", "Count: 16, 32."], ["Draw 2 pound bars, each 16 ounces.", "16 + 16 = 32."],
             "“1 pound is 16 ounces. 2 pounds is 2 groups of 16.”", [LO([1, 2]), CV(2, 16, "ounces")]),
        _sup(["Lay 3 foot rulers on a yardstick: 1 yard = 3 feet.", "Count feet for 2 yards (6) and 5 yards (15)."], ["Draw 5 yard bars, each cut into 3 feet.", "5 × 3 = 15."],
             "“Each yard is 3 feet.”", [YF([1, 2, 5]), CV(5, 3, "feet")]),
    ],
    "wedo": [
        _sup(["Hold an apple and a 1-pound bag.", "The apple is lighter than 1 pound, so it is ounces."], ["Draw the dial scale: 1 pound = 16 ounces. Mark 5 ounces.", "5 pounds is 80 ounces: far too heavy."],
             "“An apple is lighter than 1 pound. We use ounces.”", NOTES["wedo"][0]["tools"]),
        _sup(["Make 3 bags of 16 ounce cubes.", "Count in 16s: 16, 32, 48."], ["Bar: 3 parts of 16 ounces. 3 × 16 = 48."], "“3 pounds is 3 groups of 16 ounces.”", [LO([1, 2, 3]), CV(3, 16, "ounces")]),
        _sup(["Lay foot rulers on yardsticks: 3 feet each.", "2 yards: 6 feet. 4 yards: 12 feet. 6 yards: 18 feet."], ["Table: yards × 3. Count in 3s."], "“Each yard is 3 feet.”", [YF([2, 4, 6]), CV(6, 3, "feet")]),
        _sup(["Lay 2 foot rulers end to end: 24 inches.", "Lay a 20-inch strip beside them. 2 feet is longer."], ["Two bars in inches: 24 and 20.", "24 > 20."],
             "“Same unit first: 2 feet is 24 inches.”", NOTES["wedo"][3]["tools"]),
    ],
    "youdo": [
        _sup(["Lay 2 foot rulers end to end.", "Count the inches: 12, 24."], ["Bar: 2 parts of 12. 12 + 12 = 24."], "“2 feet is 2 groups of 12 inches.”", [FI([1, 2]), CV(2, 12, "inches")]),
        _sup(["Lay 3 foot rulers on each of 2 yardsticks.", "Count the rulers: 6."], ["Draw 2 yard bars, each 3 feet. 2 × 3 = 6."], "“Each yard is 3 feet.”", [YF([1, 2]), CV(2, 3, "feet")]),
        _sup(["Make 4 bags of 16 ounce cubes.", "Count in 16s: 16, 32, 48, 64."], ["Bar: 4 parts of 16. Double 16 = 32, double 32 = 64."], "“4 pounds is 4 groups of 16 ounces.”", [LO([1, 4]), CV(4, 16, "ounces")]),
        _sup(["Lay 5 foot rulers: 60 inches.", "Add 1 ruler: 72. Add 1 more: 84."], ["Table: feet × 12. Each row adds 12."], "“Each foot adds 12 inches.”", [FI([5, 6, 7]), CV(7, 12, "inches")]),
        _sup(["Make 6 bags of 16 ounce cubes: 96.", "1 more bag: 112."], ["Bar: 6 parts of 16 = 96. Add 16: 112."], "“Each pound adds 16 ounces.”", [LO([6, 7]), CV(7, 16, "ounces")]),
        _sup(["Make 3 bags of 16 ounce cubes: 48.", "Put 50 cubes beside them. 48 is fewer."], ["Two bars in ounces: 48 and 50.", "48 < 50."], "“Same unit first: 3 pounds is 48 ounces.”",
             [LO([1, 3]), {"k": "barmodel", "mode": "compare", "bars": [{"label": "3 pounds", "value": 48}, {"label": "50 ounces", "value": 50}], "diff": "?", "unit": "ounces"}]),
        _sup(["Make 5 bags of 16 ounce cubes.", "Count in 16s: 16, 32, 48, 64, 80."], ["Bar: 5 parts of 16. 5 × 16 = 80."], "“5 pounds is 5 groups of 16 ounces.”", [LO([1, 5]), CV(5, 16, "ounces")]),
        _sup(["Lay 4 foot rulers end to end (48 inches) and 6 more inches.", "Count: 48 + 6 = 54."], ["Bar: 12, 12, 12, 12 and 6.", "48 + 6 = 54."],
             "“Change the feet to inches. Then add the 6 inches.”", [FI([1, 4]), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [48, 6], "unit": "inches", "answer": 54}]),
    ],
    "exit": [
        _sup(["Hold a 1-pound bag. Hold a laptop (or a big book).", "They feel about the same, times 4."], ["Draw a dial scale to 10 pounds. Mark 4."], "“A laptop is a few pounds.”",
             [{"k": "scale", "mode": "dial", "value": 4, "max": 10, "unit": "lb"}]),
        _sup(["Lay 8 foot rulers: count in 12s to 96.", "Add 2 more rulers: 108, 120."], ["Table: feet × 12. 8 × 12 = 96, 10 × 12 = 120."], "“Each foot is 12 inches.”", [FI([1, 8, 10]), CV(10, 12, "inches")]),
    ],
}
for _sec, _lst in NOTES.items():
    for _i, _n in enumerate(_lst):
        _n["support"] = SUP[_sec][_i]
L["warm4"][3] = dict(q=f'Write &lt;, &gt; or =.<div class="vis">{xeq([(3, 5), "o", (4, 5)], fs=40)}</div>', a="3/5 &lt; 4/5", slide="Write <, > or =.",
                     strand="Fractions", when="earlier grade", calc=False)
finish(L, NOTES)

# ---------- CCSS test gap (G4 MD test Q2): best estimate, 4 choices across units (branch tgaps) ----------
from defs._tgaps import exit_swap
exit_swap(L, dict(wide=True, prompt="Find the best estimate for the mass of a laptop. Circle 1.",
    work=choices(["a) 4 ounces", "b) 4 pounds", "c) 4 grams", "d) 4 tons"]), a="b) 4 pounds",
    guide=_gd(intro="In this problem all 4 choices say 4. Only the unit changes. We picture each unit.",
        steps=["Picture 4 ounces: 4 slices of bread. Too light.", "Picture 4 pounds: 4 bags of sugar. About a laptop.",
               "4 grams is a few paper clips. 4 tons is 2 cars. Circle b) 4 pounds."],
        tools=[{"k": "scale", "value": 4}],
        point="Same number, different units: the unit decides the size. Know a benchmark for each unit (1 ounce: a slice of bread; 1 pound: a bag of sugar).",
        reveals="b). Students who circle a) or c) do not yet have benchmarks for small units.",
        ell="Read the choices aloud. Show a 1-pound bag.", tier2="Read aloud; hold a 1-pound bag and a real laptop.",
        watch="Circling a) 4 ounces. Note it for tomorrow.")))

# ---- qw7: exit 1 repeated exit 2 (both "best estimate for the mass of a laptop") -> a length benchmark item, same format
L["exit"][0].update(prompt="Circle the best estimate for the height of a classroom door.", work=choices(["a) 7 inches", "b) 7 feet", "c) 7 yards", "d) 7 miles"]), a="b) 7 feet",
                    guide=_gd(intro="In this problem all 4 choices say 7. Only the unit changes. We picture each unit.",
                              point="Same number, different units: the unit decides the size. 1 foot is about a ruler; a door is about 7 rulers tall.",
                              steps=["Picture 7 inches: shorter than a ruler. Too short.", "Picture 7 feet: 7 rulers stacked. About a door.", "7 yards and 7 miles are far too long. Circle b)."],
                              ell="Read each choice aloud once. Hold up a 1-foot ruler. Frame: “A door is about ___.”", tier2="Allow a ruler to hold up against a door.",
                              watch="Circling a) 7 inches or c) 7 yards. Note it: benchmarks for each unit.", reveals="Has a sense of 1 foot.",
                              tools=[RUL, YF([1, 2])],
                              support=_sup(["Hold a 1-foot ruler against the door. Move it up: about 7 times.", "A yardstick fits about 2 times: 7 yards is too tall."],
                                           ["Draw a door with 7 ruler marks up its side.", "Label 1 foot, 2 feet ... 7 feet."], "“A door is about 7 rulers tall: 7 feet.”", [RUL, YF([1, 2])])))
L["exit"][1]["guide"] += _gd(support=_sup(["Hold a 1-pound bag; picture 4 of them: about a laptop.", "4 ounces is a slice or two of bread: too light. 4 tons is 2 cars."],
                                          ["Draw a dial scale to 10 pounds. Mark 4 pounds."], "“The number is the same. The unit decides the size.”",
                                          [{"k": "scale", "mode": "dial", "value": 4, "max": 10, "unit": "lb"}]))
L["guide"]["Exit"] = L["guide"]["Exit"].replace("Best estimate for a laptop: 4 pounds. Shows: a sense of how heavy 1 pound is.", "Best estimate for a door: 7 feet. Shows: a sense of how long 1 foot is.")

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 9 × 4.", steps=["Find 10 × 4 = 40.", "Take away 1 group of 4.", "40 − 4 = 36."],
        point="9 × 4 is 9 groups of 4: 10 groups of 4 is 40, and 1 group less is 36.", ell="Frame: “9 groups of 4 is 36.”",
        tier2="Multiplication chart: column 4, down to row 9.", watch="Writing 32 or 13. Response: “9 groups of 4.”", tools=[{"k": "multchart", "col": 4, "hit": [9, 4]}],
        support=_sup(["Make 9 rows of 4 counters.", "Count in 4s: 4, 8, ... 36."], ["Draw a 9 by 4 array. Split after 5 rows: 20 + 16."], "“9 fours: 5 fours and 4 fours.”",
                     [{"k": "array", "rows": 9, "cols": 4, "split": 5, "showTotal": True}])),
    _gd(intro="In this box we find the missing angle on a straight line.", steps=["A straight line is 180°.", "180 − 130 = 50.", "Write 50°."],
        point="The two angles fill a straight line, so they add to 180°: 130° + 50° = 180°.", ell="Frame: “The missing angle is 50°.”",
        tier2="Count on from 130 to 180 in 10s.", watch="Writing 230 or 60. Response: “The two angles make 180°.”",
        tools=[{"k": "angle", "deg": 180, "split": 130, "hideDeg": True}],
        support=_sup(["Fold a paper strip into a straight line. Open it to 130° with a protractor.", "Measure the other angle: 50°."], ["Number line 130 to 180 in 10s: 5 jumps of 10 = 50."],
                     "“A straight line is 180°. The parts add to 180°.”", [{"k": "protractor", "deg": 180, "split": 130, "protractor": True}, {"k": "numberline", "from": 130, "to": 180, "step": 10, "labels": "all", "jumps": [[130, 180, "+50"]]}])),
    _gd(intro="In this box we round 7,451 to the nearest hundred.", steps=["The hundreds before and after: 7,400 and 7,500.", "The middle is 7,450. 7,451 is past it.", "Write 7,500."],
        point="7,451 is closer to 7,500 than to 7,400, so it rounds to 7,500.", ell="Frame: “7,451 is closer to 7,500.”",
        tier2="Number line 7,400 to 7,500.", watch="Writing 7,400 or 7,450. Response: “Which hundred is closer?”",
        tools=[{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7451]}],
        support=_sup(["Build 7,451 with place value counters.", "Is it nearer 74 hundreds or 75 hundreds? Look at the tens: 5 tens, 1 one, past halfway."],
                     ["Number line 7,400 to 7,500. Mark 7,450 (middle) and 7,451."], "“Past the middle, so round up to 7,500.”",
                     [{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7450, 7451]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7451"}])),
    _gd(intro="In this box we compare 3/5 and 4/5.", steps=["Both are fifths.", "3 fifths is less than 4 fifths.", "Write <."],
        point="The parts are the same size (fifths), so the fraction with more parts is greater: 3/5 < 4/5.", ell="Frame: “3/5 is less than 4/5.”",
        tier2="Two fraction bars in fifths.", watch="Writing >. Response: “Count the shaded fifths.”",
        tools=[{"k": "fractionlines", "dens": [5], "marks": ["3/5", "4/5"]}, {"k": "compare", "a": "3/5", "b": "4/5"}],
        support=_sup(["Take 3 fifth strips and 4 fifth strips.", "Line them up: 4 fifths is longer."], ["Draw 2 bars in fifths. Shade 3 and 4."], "“Same size parts. More parts is greater.”",
                     [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionbar", "den": 5, "shaded": 4}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 4, "hit": [9, 4]}, {"k": "array", "rows": 9, "cols": 4, "split": 5, "showTotal": True}, {"k": "countingstick", "step": 4}],
        [{"k": "angle", "deg": 180, "split": 130, "hideDeg": True}, {"k": "protractor", "deg": 180, "split": 130, "protractor": True}, {"k": "turns", "start": "up", "turn": "half", "dir": "clockwise"}],
        [{"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7451]}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7451"}],
        [{"k": "fractionlines", "dens": [5], "marks": ["3/5", "4/5"]}, {"k": "fractionstrips", "dens": [1, 5], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 3}],
    ],
    "prereq": [
        [{"k": "multchart", "col": 3}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "", "answer": 36}, {"k": "array", "rows": 3, "cols": 12, "split": 10, "showTotal": True}],
        [{"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "unit": "", "answer": 32}, {"k": "barbuilder", "story": "2 × 16 =", "target": {"mode": "equal", "groups": 2, "each": 16, "total": "?", "unit": "", "answer": 32}}, {"k": "column", "op": "x", "a": "2", "b": "16"}],
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 12, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12]]}],
    ],
    "ido": [
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 48, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [2, 24], [3, 36], [4, 48]]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 32, "step": 16, "label": "oz"}}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [2, 32]]}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 15, "step": 3, "label": "ft"}}, {"k": "ratiotable", "rows": ["yd", "ft"], "pairs": [[1, 3], [2, 6], [5, 15]]}],
    ],
    "wedo": [
        [{"k": "scale", "mode": "dial", "value": 5, "max": 16, "step": 2, "minor": 2, "unit": "oz"}, {"k": "numberline", "from": 0, "to": 16, "step": 2, "labels": "all", "marks": [5]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 2, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 48, "step": 16, "label": "oz"}}, {"k": "scale", "mode": "dial", "value": 3, "max": 10, "unit": "lb"}],
        [{"k": "convert", "pair": "yd-ft", "rows": [2, 4, 6]}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 18, "step": 3, "label": "ft"}}, {"k": "ratiotable", "rows": ["yd", "ft"], "pairs": [[2, 6], [4, 12], [6, 18]]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [2, 24]]}],
    ],
    "youdo": [
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 24, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [2, 24]]}],
        [{"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}}, {"k": "ratiotable", "rows": ["yd", "ft"], "pairs": [[1, 3], [2, 6]]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 64, "step": 16, "label": "oz"}}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [4, 64]]}],
        [{"k": "convert", "pair": "ft-in", "rows": [5, 6, 7]}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 84, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[5, 60], [6, 72], [7, 84]]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [6, 7]}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 112, "step": 16, "label": "oz"}}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[6, 96], [7, 112]]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 48, "step": 16, "label": "oz"}}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [3, 48]]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 8, 10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 120, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [8, 96], [10, 120]]}],
        [{"k": "convert", "pair": "lb-oz", "rows": [1, 5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "lb"}, "bottom": {"from": 0, "to": 80, "step": 16, "label": "oz"}}, {"k": "ratiotable", "rows": ["lb", "oz"], "pairs": [[1, 16], [5, 80]]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "ft"}, "bottom": {"from": 0, "to": 48, "step": 12, "label": "in"}}, {"k": "ratiotable", "rows": ["ft", "in"], "pairs": [[1, 12], [4, 48]]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "yd"}, "bottom": {"from": 0, "to": 6, "step": 3, "label": "ft"}}, {"k": "ratiotable", "rows": ["yd", "ft"], "pairs": [[1, 3], [2, 6]]}],
        [{"k": "scale", "value": 4}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "marks": [4]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 4, "split": 5, "showTotal": True}, {"k": "array", "rows": 9, "cols": 4, "split": 5, "showTotal": True}),
        ({"k": "protractor", "deg": 180, "split": 130, "protractor": True}, {"k": "numberline", "from": 130, "to": 180, "step": 10, "labels": "all", "jumps": [[130, 180, "+50"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "7451"}, {"k": "numberline", "from": 7400, "to": 7500, "step": 10, "labels": [7400, 7450, 7500], "marks": [7450, 7451]}),
        ([{"k": "fractionstrips", "dens": [1, 5], "line": "3/5"}, {"k": "fractionbar", "den": 5, "shaded": 3}], {"k": "fractionbar", "den": 5, "shaded": 3}),
    ],
    "prereq": [
        ({"k": "array", "rows": 3, "cols": 12, "split": 10, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 12, "total": "?", "unit": "", "answer": 36}),
        ({"k": "array", "rows": 16, "cols": 2, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "unit": "", "answer": 32}),
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "ribbon"}, {"k": "convert", "pair": "ft-in", "rows": [1]}),
    ],
    "ido": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2, 3, 4]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 12, "total": "?", "unit": "inches", "answer": 48}),
        ({"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "unit": "ounces", "answer": 32}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 16, "total": "?", "unit": "ounces", "answer": 32}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1, 2, 5]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?", "unit": "feet", "answer": 15}),
    ],
    "wedo": [
        ({"k": "scale", "mode": "dial", "value": 5, "max": 16, "step": 2, "minor": 2, "unit": "oz"}, {"k": "numberline", "from": 0, "to": 16, "step": 2, "labels": "all", "marks": [5]}),
        ({"k": "barmodel", "mode": "equal", "groups": 3, "each": 16, "total": "?", "unit": "ounces", "answer": 48}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 16, "total": "?", "unit": "ounces", "answer": 48}),
        ({"k": "convert", "pair": "yd-ft", "rows": [2, 4, 6]}, {"k": "convert", "pair": "yd-ft", "rows": [2, 4, 6]}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "2 feet", "value": 24}, {"label": "20 inches", "value": 20}], "diff": "?", "unit": "inches"}),
    ],
    "youdo": [
        ({"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 12, "total": "?", "unit": "inches", "answer": 24}),
        ({"k": "convert", "pair": "yd-ft", "rows": [1, 2]}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 3, "total": "?", "unit": "feet", "answer": 6}),
        ({"k": "barmodel", "mode": "equal", "groups": 4, "each": 16, "total": "?", "unit": "ounces", "answer": 64}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 16, "total": "?", "unit": "ounces", "answer": 64}),
        ({"k": "convert", "pair": "ft-in", "rows": [5, 6, 7]}, {"k": "convert", "pair": "ft-in", "rows": [5, 6, 7]}),
        ({"k": "barmodel", "mode": "equal", "groups": 7, "each": 16, "total": "?", "unit": "ounces", "answer": 112}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 16, "total": "?", "unit": "ounces", "answer": 112}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "3 pounds", "value": 48}, {"label": "50 ounces", "value": 50}], "diff": "?", "unit": "ounces"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "3 pounds", "value": 48}, {"label": "50 ounces", "value": 50}], "diff": "?", "unit": "ounces"}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 8, 10]}, {"k": "convert", "pair": "ft-in", "rows": [1, 8, 10]}),
        ({"k": "barmodel", "mode": "equal", "groups": 5, "each": 16, "total": "?", "unit": "ounces", "answer": 80}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 16, "total": "?", "unit": "ounces", "answer": 80}),
        ({"k": "convert", "pair": "ft-in", "rows": [1, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [48, 6], "unit": "inches", "answer": 54}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "ribbon"}, {"k": "convert", "pair": "yd-ft", "rows": [1, 2]}),
        ({"k": "scale", "mode": "dial", "value": 4, "max": 10, "unit": "lb"}, {"k": "scale", "value": 4}),
    ],
})
# ---- end best tools ----

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="Complete. Use 1 foot = 12 inches and 1 pound = 16 ounces.", work='<p class="frame">5 feet = <span class="box"></span> inches</p><p class="frame">3 pounds = <span class="box"></span> ounces</p>',
                    a="60 · 48", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;ft-in&quot;, &quot;rows&quot;: [1, 5]}, {&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;lb-oz&quot;, &quot;rows&quot;: [1, 3]}]"></div><h4>Introduce</h4><p>In this problem we change feet to inches and pounds to ounces.</p><h4>Teaching point</h4><p>Big unit to small unit: multiply. 5 × 12 = 60 and 3 × 16 = 48.</p><h4>How to do it</h4><ol><li>1 foot = 12 inches. 5 feet is 5 × 12 = 60.</li><li>1 pound = 16 ounces. 3 pounds is 3 × 16 = 48.</li></ol><h4>ELL access</h4><p>Read each choice aloud once. Hold up a 1-foot ruler. Frame: “A door is about ___.”</p><h4>Tier 2-3 access</h4><p>Allow a ruler to hold up against a door.</p><h4>Watch for</h4><p>Writing 17 (5 + 12) or 19 (3 + 16). Note it: 5 groups of 12.</p><h4>This shows</h4><p>Changes a bigger unit to a smaller unit by multiplying.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;ft-in&quot;, &quot;rows&quot;: [1, 5]}, {&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;lb-oz&quot;, &quot;rows&quot;: [1, 3]}]"></div><h5>Concrete (hands-on)</h5><ol><li>Lay a 12-inch ruler down 5 times. Count in 12s: 12, 24, 36, 48, 60.</li><li>Make 3 bags of 16 cubes. Each cube is 1 ounce.</li><li>Count in 16s: 16, 32, 48.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;ft-in&quot;, &quot;rows&quot;: [1, 5]}]"></div><h5>Visual</h5><ol><li>Draw a bar with 5 equal parts of 12: 60.</li><li>Draw a bar with 3 equal parts of 16: 48.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;barmodel&quot;, &quot;mode&quot;: &quot;equal&quot;, &quot;groups&quot;: 5, &quot;each&quot;: 12, &quot;total&quot;: &quot;?&quot;, &quot;unit&quot;: &quot;inches&quot;, &quot;answer&quot;: 60}]"></div><h5>Teacher words</h5><p>“1 foot is 12 inches, so 5 feet is 5 groups of 12.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;convert&quot;, &quot;pair&quot;: &quot;ft-in&quot;, &quot;rows&quot;: [1, 5]}, {&quot;k&quot;: &quot;doublenumberline&quot;, &quot;top&quot;: {&quot;from&quot;: 0, &quot;to&quot;: 3, &quot;step&quot;: 1, &quot;label&quot;: &quot;lb&quot;}, &quot;bottom&quot;: {&quot;from&quot;: 0, &quot;to&quot;: 48, &quot;step&quot;: 16, &quot;label&quot;: &quot;oz&quot;}}, {&quot;k&quot;: &quot;barmodel&quot;, &quot;mode&quot;: &quot;equal&quot;, &quot;groups&quot;: 5, &quot;each&quot;: 12, &quot;total&quot;: &quot;?&quot;, &quot;unit&quot;: &quot;inches&quot;, &quot;answer&quot;: 60}]"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("Best estimate for a door: 7 feet. Shows: a sense of how long 1 foot is.", "5 feet = 60 inches and 3 pounds = 48 ounces. Shows: multiplies to change a bigger unit to a smaller unit.")
