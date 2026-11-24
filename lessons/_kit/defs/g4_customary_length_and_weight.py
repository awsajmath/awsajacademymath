"""G4 · Customary length and weight - inches, feet, yards, ounces and pounds. Custom CCSS lesson (4.MD.A.1), batch 5.
No White Rose step. Sources: the CCSS standard (know relative sizes of measurement units within one system; express
measurements in a larger unit in terms of a smaller unit; record measurement equivalents in a two-column table, e.g.
1 ft = 12 in, so 4 ft = 48 in) and its EE M.EE.4.MD.1 (identify the smaller unit that makes up a larger unit: inches in
a foot) for the Tier 2 notes. We say "mass" in steps (Fixed math words); the title keeps the pacing's word "weight".
Pictures: two-column tables, a yard bar, a pound bar of 16 ounces and a plain kitchen scale, our own."""
import svg
from lessons import BOX, choices, _gd
from defs._cc_b5 import (conv_table, yard_bar, yard_row, unit_bars, scale_pic, rect_sides, frame, vis, guide, P, finish5, warm_note, learn_note)
from defs._cc_b2 import measure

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
    wrm="Custom CCSS lesson · batch 5 · #7",
    student_intro="In this lesson we will convert big units to small units. We will use inches, feet, yards, ounces and pounds.",
    warm4=[
        dict(q='<p class="big">9 × 4 =</p>', a="36", slide="9 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Find the missing angle.<div class="vis">{straight_split(130)}</div>{frame(f"130° + {BOX}° = 180°")}', a="50°",
             slide="130° + ___° = 180°", strand="Angles", when="last month", calc=False),
        dict(q=f'Find the perimeter.<div class="vis">{rect_sides("6 cm", "3 cm", W=150, H=76)}</div>{frame(f"{BOX} cm")}', a="18 cm",
             slide="Find the perimeter of a rectangle 6 cm by 3 cm.", strand="Perimeter", when="last month", calc=False),
        dict(q=f'<p class="big">3/5 + 4/5 = {BOX}</p>', a="7/5 (or 1 2/5)", slide="3/5 + 4/5 = ___", strand="Fractions", when="last term", calc=False),
    ],
    prereq=[
        dict(q='<p class="big">3 × 12 =</p>', a="36", slide="3 × 12 = ___", calc=True),
        dict(q='<p class="big">2 × 16 =</p>', a="32", slide="2 × 16 = ___", calc=True),
        dict(q=f'Find the length.<div class="vis">{measure("pencil", 5, "in", n=6, word=False)}</div>{frame(f"{BOX} inches")}', a="5 inches",
             slide="How long is the pencil?"),
    ],
    intro=dict(
        vocab=[("foot (feet)", "12 inches; 3 feet = 1 yard"), ("pound", "16 ounces"), ("table", "rows and columns that show equal amounts")],
        svg=yard_bar(1),
        rule="Big unit to small unit: multiply. 1 foot = 12 inches, 1 yard = 3 feet, 1 pound = 16 ounces.",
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
        dict(prompt="Convert feet to inches.", work=frame(f'4 feet = {BOX} inches'), a="48"),
        dict(prompt="Convert pounds to ounces.", svg=scale_pic(3, "pounds"), work=frame(f'3 pounds = {BOX} ounces'), a="48"),
        dict(prompt="Complete the table.", svg=conv_table(["yards", "feet"], [[2, None], [4, None], [6, None]]), work="", a="6, 12, 18"),
        dict(prompt="Compare. Circle >, < or =.", work='<p class="big">2 feet ○ 20 inches</p>' + choices(["<", ">", "="]), a="> (2 feet = 24 inches)"),
    ],
    youdo=[
        dict(stars=1, prompt="Convert feet to inches.", svg=conv_table(["feet", "inches"], [[1, 12], [2, None]]), work=frame(f'2 feet = {BOX} inches'), a="24"),
        dict(stars=1, prompt="Convert yards to feet.", svg=yard_row(2), work=frame(f'2 yards = {BOX} feet'), a="6"),
        dict(stars=1, prompt="Convert pounds to ounces.", svg=conv_table(["pounds", "ounces"], [[1, 16], [2, None]]), work=frame(f'2 pounds = {BOX} ounces'), a="32"),
        dict(stars=2, prompt="Complete the table.", svg=conv_table(["feet", "inches"], [[5, None], [6, None], [7, None]]), work="", a="60, 72, 84"),
        dict(stars=2, prompt="Complete the table.", svg=conv_table(["pounds", "ounces"], [[4, None], [5, None]]), work="", a="64, 80"),
        dict(stars=2, prompt="Compare. Circle >, < or =.", work='<p class="big">3 pounds ○ 50 ounces</p>' + choices(["<", ">", "="]), a="< (3 pounds = 48 ounces)"),
        dict(stars=3, prompt="A bag of rice has a mass of 5 pounds. Find the mass in ounces.", svg=scale_pic(5, "pounds"), work=frame(f'{BOX} ounces'), a="80 ounces"),
        dict(stars=3, prompt="Hamad is 4 feet 6 inches tall. 1. Convert 4 feet to inches. 2. Write the height in inches.", work=frame(f'{BOX} inches'), a="54 inches (4 × 12 = 48, 48 + 6 = 54)"),
    ],
    exit=[
        dict(wide=True, prompt="Convert feet to inches.", work=frame(f'6 feet = {BOX} inches'), a="72"),
        dict(wide=True, prompt="Complete the table.", svg=conv_table(["pounds", "ounces"], [[1, 16], [3, None], [6, None]]), work="", a="48, 96"),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.MD.A.1"
L["guide_url"] = ""
L["guide"] = guide(
    one="A big customary unit is made of small units: 1 foot = 12 inches, 1 yard = 3 feet, 1 pound = 16 ounces; to convert big to small, multiply.",
    dnm="record each fact in a two-column table and add the same amount each row (12, 16 or 3). The number of small units is always bigger.",
    model="A two-column table (feet and inches, pounds and ounces), the yard bar (3 feet) and the pound bar (16 ounces).",
    avoid="Adding the unit fact (4 feet = 16 inches). Say: “4 groups of 12.” Say “mass”, not “weight”, in the steps.",
    strands=["multiply facts", "angles", "perimeter", "fractions"],
    checks=["3 × 12 = 36.", "2 × 16 = 32.", "Read a ruler in inches: 5 inches."],
    gate="if × 12 and × 16 are slow, give a multiplication chart or let students add 12 or 16 down the table.",
    vocab=[("foot (feet)", "12 inches; 3 feet = 1 yard"), ("pound", "16 ounces"), ("table", "rows and columns that show equal amounts")],
    words=["“How many inches in 1 foot? In 4 feet?”", "“Big unit to small unit: multiply.”", "“Each row adds 12.”"],
    routine="Say the unit fact. Write it in the first row. Add a row each time. Check: 4 rows of 12 is 4 × 12.",
    route=["Feet and inches table: 12, 24, 36, 48.", "Pounds and ounces: 16, 32.", "Yards and feet: 3, 6, 15."],
    ido_watch=["<b>Adding 1 each row (12, 13, 14):</b> “Each foot is 12 more inches.”"],
    talk="A says the unit fact, B fills one row of the table. Swap each row.",
    wedo_watch=["<b>2 feet &lt; 20 inches because 2 is small:</b> “Convert to inches first: 24 inches.”"],
    stuck="Give real objects: a ruler (1 foot), a yardstick, a 1-pound bag. Count the inches on the ruler.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers, a yardstick and multiplication charts on the tables.",
    skip="Protect: feet to inches and pounds to ounces in a table. Leave the ★★★ Hamad problem for later.",
    exits=["6 feet = 72 inches. Shows: × 12.", "3 pounds = 48 ounces, 6 pounds = 96 ounces. Shows: a table with × 16."],
    show="“1 yard = 3 feet. Complete: 3 yards = ___ feet.” (9.)",
    stems="“1 ___ = ___ ___. So ___ ___ = ___ ___.” “Big unit to small unit: multiply.”",
    support="A ruler, a yardstick, a 1-pound bag, a fact card (12 inches = 1 foot, 3 feet = 1 yard, 16 ounces = 1 pound) and a multiplication chart.",
)
L["warm_guide"] = warm_note(["multiply facts", "angles", "perimeter", "fractions"], "Give a multiplication chart for box 1 and fraction bars for box 4.")
L["learn_guide"] = learn_note(
    ["foot (feet)", "pound", "table"], "Big unit to small unit: multiply by the unit fact.",
    say="“How many small units make 1 big unit?”", student="“1 foot = 12 inches. 1 pound = 16 ounces.”",
    tier2="EE M.EE.4.MD.1 (identify the smaller unit in a larger unit): count the 12 inches on a real ruler before using a table.",
    watch="Adding the fact instead of multiplying. Response: “4 feet: 4 groups of 12.”", ar=["foot", "pound", "table"])

finish5(L, {
    "prereq": [
        P("In this problem we multiply 3 by 12.", "× 12 fact.", ["3 × 10 = 30.", "3 × 2 = 6.", "30 + 6 = 36."],
          "“3 groups of 12. Partition 12 into 10 and 2.”", "“3 times 12 is ___.”",
          "Show 3 groups of 12 on the chart.", "Multiplication chart, column 3.",
          "Writing 15 (3 + 12). Response: “3 groups of 12.”", [MC(3)], ar=["multiply"],
          stuck="Gate: give the multiplication chart."),
        P("In this problem we multiply 2 by 16.", "Double 16.", ["2 × 16 is 16 + 16.", "Write 32."],
          "“2 groups of 16. Double it.”", "“2 times 16 is ___.”",
          "Gesture: two hands, one 16 in each.", "Count on 16 from 16 with base ten.",
          "Writing 18 (2 + 16). Response: “2 groups of 16.”", [CV(2, 16, "")], ar=["multiply"]),
        P("In this problem we find the length of the pencil in inches.", "Start at 0, read the end.", ["Find 0 under the pencil.", "Read the end: 5."],
          "“Start at 0. Where does the pencil end?”", "“It is ___ inches.”",
          "Point to 0, then to the end.", "Use a real ruler and pencil.",
          "Writing 6 (the last number). Response: “Look at the end of the pencil.”", [{"k": "ruler"}], ar=["length", "inch"]),
    ],
    "ido": [
        P("In this problem we complete a feet and inches table.", "Each foot adds 12 inches.",
          ["Row 1: 1 foot = 12 inches.", "Add 12: 24, 36, 48.", "4 feet = 48 inches."],
          "“How many inches in 1 foot? In 2 feet?”", "“3 feet = ___ inches.”",
          "Point along each row.", "Count in 12s on a ruler.",
          "Adding 1 each row. Response: “Each foot is 12 inches.”", [CV(4, 12, "inches")], ar=["table", "foot", "inch"]),
        P("In this problem we find 2 pounds in ounces.", "1 pound = 16 ounces, so 2 pounds = 32 ounces.",
          ["Count the ounces in 1 pound: 16.", "2 pounds: 16 + 16 = 32."],
          "“The pound bar has 16 parts. Each part is 1 ounce.”", "“2 pounds is ___ ounces.”",
          "Pre-teach pound and ounce with a real bag.", "Count the 16 parts of the pound bar.",
          "Writing 18 (16 + 2). Response: “2 groups of 16.”", [CV(2, 16, "ounces"), {"k": "scale"}], ar=["pound", "ounce", "mass"]),
        P("In this problem we complete a yards and feet table.", "Each yard adds 3 feet.",
          ["1 yard = 3 feet.", "2 yards = 6 feet.", "5 yards = 5 × 3 = 15 feet."],
          "“How many feet in each yard?”", "“5 yards = ___ feet.”",
          "Hold up a yardstick, then a ruler.", "Lay 3 rulers on a yardstick.",
          "Writing 8 (5 + 3). Response: “5 groups of 3.”", [CV(5, 3, "feet")], ar=["yard", "foot"]),
    ],
    "wedo": [
        P("In this problem we convert 4 feet to inches.", "× 12.", ["1 foot = 12 inches.", "4 × 12 = 48."],
          "“Big unit to small unit: multiply.”", "“4 feet = ___ inches.”",
          "Partners say the frame together.", "Count in 12s.",
          "Writing 16. Response: “4 groups of 12.”", [CV(4, 12, "inches")], ar=["foot", "inch"]),
        P("In this problem we convert 3 pounds to ounces.", "× 16.", ["1 pound = 16 ounces.", "3 × 16 = 48."],
          "“How many ounces in each pound?”", "“3 pounds = ___ ounces.”",
          "Point to the scale readout.", "Count on in 16s: 16, 32, 48.",
          "Writing 19. Response: “3 groups of 16.”", [CV(3, 16, "ounces"), {"k": "scale"}], ar=["pound", "ounce"]),
        P("In this problem we complete a yards and feet table.", "× 3 each column.", ["2 × 3 = 6.", "4 × 3 = 12.", "6 × 3 = 18."],
          "“Multiply each number of yards by 3.”", "“___ yards = ___ feet.”",
          "Point to each column of the table.", "Count in 3s.",
          "Writing 5, 7, 9 (adding 3). Response: “Yards times 3.”", [CV(6, 3, "feet")], ar=["table", "yard"]),
        P("In this problem we compare 2 feet and 20 inches.", "Convert to the same unit: 2 feet = 24 inches.",
          ["2 × 12 = 24 inches.", "24 is greater than 20.", "Circle >."],
          "“Same unit first.”", "“2 feet is ___ inches. ___ is greater than 20.”",
          "Point to “feet” and “inches”: two units.", "Hold 2 rulers next to a 20-inch strip.",
          "Circling < because 2 is small. Response: “Same unit first.”", [CV(2, 12, "inches")], ar=["compare", "greater than"]),
    ],
    "youdo": [
        P("In this problem we convert 2 feet to inches.", "★ × 12.", ["1 foot = 12 inches.", "2 × 12 = 24."],
          "“Use the table. Add 12.”", "“2 feet = ___ inches.”",
          "Point to the table rows.", "Count on 12 from 12.",
          "Writing 14. Response: “2 groups of 12.”", [CV(2, 12, "inches")], ar=["table"],
          tell="“Use the table. Add 12 for the next row.”"),
        P("In this problem we convert 2 yards to feet.", "★ × 3.", ["Count the feet in each yard: 3.", "Count the feet in both: 6."],
          "“Count the feet in both yards.”", "“2 yards = ___ feet.”",
          "Point to each foot on the bars.", "Count the foot parts.",
          "Writing 5 (2 + 3). Response: “2 groups of 3.”", [CV(2, 3, "feet")], ar=["yard", "foot"],
          tell="“Count the feet in both yards.”"),
        P("In this problem we convert 2 pounds to ounces.", "★ × 16.", ["1 pound = 16 ounces.", "16 + 16 = 32."],
          "“1 pound is 16 ounces. Add one more 16.”", "“2 pounds = ___ ounces.”",
          "Point to the table rows.", "Count on 16.",
          "Writing 18. Response: “2 groups of 16.”", [CV(2, 16, "ounces")], ar=["pound", "ounce"],
          tell="“1 pound is 16 ounces. Add one more 16.”"),
        P("In this problem we complete a feet and inches table.", "★★ × 12.", ["5 × 12 = 60.", "Add 12: 72.", "Add 12: 84."],
          "“Find the first one. Then add 12.”", "“___ feet = ___ inches.”",
          "Point to each column.", "Multiplication chart for 5 × 12.",
          "Writing 61, 62. Response: “Each foot adds 12.”", [CV(7, 12, "inches"), MC(5)], ar=["table"],
          tell="“Find the first one. Then add 12 each time.”"),
        P("In this problem we complete a pounds and ounces table.", "★★ × 16.", ["4 × 16 = 64.", "Add 16: 80."],
          "“Start with 4 × 16.”", "“___ pounds = ___ ounces.”",
          "Point to each column.", "Double 32 for 4 pounds.",
          "Writing 20. Response: “4 groups of 16.”", [CV(5, 16, "ounces")], ar=["pound", "ounce"],
          tell="“Start with 4 × 16. Then add 16.”"),
        P("In this problem we compare 3 pounds and 50 ounces.", "★★ 3 pounds = 48 ounces.", ["3 × 16 = 48.", "48 is less than 50.", "Circle <."],
          "“Convert to ounces first.”", "“3 pounds is ___ ounces.”",
          "Point to “pounds” and “ounces”: two units.", "Use the table from We Do.",
          "Circling >. Response: “Convert to ounces first.”", [CV(3, 16, "ounces")], ar=["compare", "less than"],
          tell="“Convert to the same unit before you compare.”"),
        P("In this problem we find the mass of a 5-pound bag in ounces.", "★★★ 5 × 16 = 80.", ["1 pound = 16 ounces.", "5 × 16 = 80."],
          "“Pounds to ounces: multiply by 16.”", "“The mass is ___ ounces.”",
          "Pre-teach “bag of rice” and “mass”.", "Count on in 16s: 16, 32, 48, 64, 80.",
          "Writing 21. Response: “5 groups of 16.”", [CV(5, 16, "ounces"), {"k": "scale"}], ar=["mass", "pound"],
          tell="“Pounds to ounces: multiply by 16.”"),
        P("In this problem we write 4 feet 6 inches in inches.", "★★★ Convert the feet, then add the inches.",
          ["4 feet = 4 × 12 = 48 inches.", "48 + 6 = 54 inches."],
          "“Two steps: convert the feet, then add the inches.”", "“4 feet is ___ inches. Plus 6 is ___.”",
          "Pre-teach “tall” with a gesture.", "Mark 4 rulers and 6 more inches on a strip.",
          "Writing 46. Response: “Convert 4 feet to inches first.”", [CV(4, 12, "inches"), {"k": "ruler"}], ar=["foot", "inch"],
          tell="“Two steps: convert the feet, then add the inches.”"),
    ],
    "exit": [
        P("In this problem we convert 6 feet to inches.", "× 12.", ["1 foot = 12 inches.", "6 × 12 = 72."],
          "“Big to small: multiply.”", "“6 feet = ___ inches.”",
          "Read the problem aloud once.", "Allow the fact card.",
          "Writing 18 (6 + 12). Response: “6 groups of 12.”", [CV(6, 12, "inches")], ar=["foot", "inch"],
          reveals="Multiplies by the unit fact."),
        P("In this problem we complete a pounds and ounces table.", "× 16.", ["3 × 16 = 48.", "6 × 16 = 96."],
          "“Multiply the pounds by 16.”", "“___ pounds = ___ ounces.”",
          "Read the headings aloud once.", "Allow the fact card.",
          "Writing 19 and 22. Response: “Pounds times 16, not plus.”", [CV(6, 16, "ounces")], ar=["pound", "ounce"],
          reveals="Records equivalents in a two-column table."),
    ],
})
