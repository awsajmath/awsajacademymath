"""Grade 3 · Interpret charts.
Sources: WRM Y4 Summer Block 5 (Statistics) Step 1 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Read the key of a picture graph (WRM: pictogram) or the scale of a bar graph (WRM:
bar chart) FIRST: 1 symbol is not 1; part symbols are fractions of the key (half of 4 is 2, 3 quarters of 4 is 3);
a bar can end between 2 gridlines (between 2 and 4 is 3). Then find totals and compare. Support-block lesson; the
CCSS domain test item for 3.MD.B.3 is added: draw a scaled bar graph (scale of 2) from a table, then find the total.
Test formats practised: circle 1 answer (a, b, c), True / False, draw a bar graph. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick
from defs._yb38 import mc
from defs._yb36 import finish, dtable, tally, bar_parts, SF
from defs._yb55 import bar_graph
from defs._yb57 import picgraph

BAR = lambda cats, vals, step: {"k": "bargraph", "cats": cats, "vals": vals, "step": step}
PIC = lambda key: {"k": "picturegraph", "key": key}
TSH = ["Mon", "Tue", "Wed", "Thu", "Fri"]

WARM4 = [
    calc("7 × 8 =", "56", "Times tables", "fluency"),
    Wm(big("3:00 p.m. = {B} (24-hour time)"), "15:00", "Write 3:00 p.m. in 24-hour time.", "Time", "last week"),
    Wm(big("A square has sides of 5 cm. Its perimeter is {B} cm."), "20", "Perimeter of a square with 5 cm sides?", "Perimeter", "last month"),
    dict(q='<p class="big">346 + 278 =</p>', a="624", slide="346 + 278 = ___ (column method)", strand="Add 3-digit numbers", when="last term", calc=True),
]
VOTES = dtable(["Color", "Votes"], [["Blue", 8], ["Yellow", 5], ["Green", 13], ["Red", 12]], widths=[170, 120], rh=50, fs=28)

L = dict(
    id="G3_Interpret_charts", warm_h=30, check_h=46,
    tools=["barchart", "tally", "datatable", "numberline", "fractionbar"],
    grade="Grade 3",
    title="Interpret charts",
    ican="I can read the key of a picture graph and the scale of a bar graph.",
    ccss="3.MD.B.3",
    wrm="WRM Year 4 · Summer Block 5 · Step 1",
    prereq=[
        dict(q=big(f"{SF(1, 2)} of 4 = {{B}}"), a="2", slide="1 half of 4 = ___"),
        dict(q=wq(f"{SF(3, 4)} of 4 = ?", bar_parts(4, 3, w=240, h=60)) + big("{B}"), a="3", slide="3 quarters of 4 = ___"),
        dict(q=wq("Count the tally marks.", tally(13)) + big("{B}"), a="13", slide="Count the tally marks."),
    ],
    intro=dict(
        vocab=[("key", "what 1 symbol stands for in a picture graph"), ("scale", "the numbers up the side of a bar graph"),
               ("interval", "the jump from one gridline to the next")],
        svg=picgraph(TSH[:3], [12, 10, 7], key=4, what="T-shirt", title="T-shirts sold"),
        rule="Read the key or the scale first. Then count in that number. A part symbol is a part of the key.",
        stem="In the picture graph, 1 circle stands for ___. The scale goes up in ___s.",
    ),
    ido=[
        dict(prompt="How many T-shirts were sold on Tuesday?", svg=picgraph(TSH[:3], [12, 10, 7], key=4, what="T-shirt", title="T-shirts sold"),
             work=fr("Tuesday: {B} T-shirts"), a="10",
             notes="Key first: 1 circle = 4. Tuesday has 2 whole circles: 4, 8. Half a circle is half of 4: 2. 8 + 2 = 10."),
        dict(prompt="How many children chose music?", svg=bar_graph(["Art", "Music", "PE", "Math"], [6, 3, 8, 5], 10, step=2, cw=80, gap=24, ylab="Children", fs=34),
             work=fr("{B} children"), a="3",
             notes="Scale first: it goes up in 2s. The music bar ends halfway between 2 and 4, so it is 3."),
    ],
    wedo=[
        dict(prompt="Tiny says: “1 circle stands for 1 child.” Circle True or False.", svg=picgraph(["Class A", "Class B"], [6, 8], key=2),
             work=TF, a="False. The key says 1 circle = 2 children."),
        dict(prompt="Draw the bars. Use the table.", wide=True,
             svg=bar_graph(["Blue", "Yellow", "Green", "Red"], [None] * 4, 16, step=2, cw=90, gap=30, ylab="Votes", fs=34),
             work="", a="Bars to 8, 5 (between 4 and 6), 13 (between 12 and 14) and 12.",
             notes="Read the table: Blue 8, Yellow 5, Green 13, Red 12. The scale goes up in 2s, so 5 and 13 end halfway between 2 gridlines."),
    ],
    youdo=[
        dict(stars=1, prompt="How many children chose apples?", svg=picgraph(["Apples", "Pears", "Dates"], [8, 4, 6], key=2, col="#8fd18a"),
             work=fr("{B} children"), a="8"),
        dict(stars=1, prompt="How many children walk to school?", svg=bar_graph(["Walk", "Car", "Bus"], [15, 25, 10], 30, step=5, cw=90, gap=30, ylab="Children", fs=34),
             work=fr("{B} children"), a="15"),
        dict(stars=1, prompt="What does 1 circle stand for? Circle.", svg=picgraph(["Red", "Blue"], [30, 20], key=10, what="car"),
             work=mc(["1 car", "5 cars", "10 cars"]), a="c) 10 cars"),
        dict(stars=2, prompt="How many books did Sara read?", svg=picgraph(["Sara", "Omar", "Huda"], [7, 4, 9], key=2, what="book", col="#c59be6"),
             work=fr("{B} books"), a="7"),
        dict(stars=2, prompt="How many goals did Team B score?", svg=bar_graph(["Team A", "Team B", "Team C"], [6, 9, 4], 12, step=2, cw=96, gap=30, ylab="Goals", fs=34),
             work=fr("{B} goals"), a="9"),
        dict(stars=2, prompt="How many more children chose dates than pears?", svg=picgraph(["Apples", "Pears", "Dates"], [8, 4, 6], key=2, col="#8fd18a"),
             work=fr("{B} more children"), a="2"),
        dict(stars=3, prompt="Draw the bars. Use the table.", wide=True,
             svg=bar_graph(["Blue", "Yellow", "Green", "Red"], [None] * 4, 16, step=2, cw=90, gap=30, ylab="Votes", fs=34),
             work="", a="Bars to 8, 5, 13 and 12."),
        dict(stars=3, prompt="Use the table. How many votes in all?", svg=VOTES, work=True, a="8 + 5 + 13 + 12 = 38 votes"),
    ],
    exit=[
        dict(wide=True, prompt="1 circle = 2 children. How many children?", svg=picgraph(["Swim"], [8], key=2), work=fr("{B} children"), a="8"),
        dict(wide=True, prompt="Tiny says: “1 circle stands for 4 children.” Circle True or False.", svg=picgraph(["Run", "Jump"], [6, 4], key=2),
             work=TF, a="False. 1 circle = 2 children."),
    ],
)
for p in (L["wedo"][1], L["youdo"][6]):
    p["prompt"] = "Draw the bars: Blue 8, Yellow 5, Green 13, Red 12."
L["student_intro"] = "In this lesson we will read picture graphs and bar graphs. We read the key or the scale first."
finish_warm(L, WARM4, "Times table grid for box 1; a 24-hour clock line for box 2; a square with 4 sides labeled for box 3; base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 1 · Interpret charts"
L["guide_url"] = "https://drive.google.com/file/d/1KFJUoPBr-xiBnbwO9YbSsED-PhZoZT46/view"
L["guide"] = guide(
    one="To read a graph we read the key (picture graph) or the scale (bar graph) first; then a symbol, a part symbol or an interval tells us how many: “In the picture graph, 1 ___ stands for ___.” “The scale goes up in ___s.”",
    dnm="1 symbol or 1 interval is NOT 1. Read the key or scale first. Half a symbol is half the key. A bar can end between 2 gridlines.",
    model="The graph itself with the key written big beside it (1 circle = 4); a ruler laid from the top of a bar across to the scale.",
    avoid="Counting symbols as 1 each. Answers like “2 and a half children”: read to a sensible value.",
    strands=["times tables (fluency)", "24-hour time (last week)", "perimeter (last month)", "add 3-digit numbers (last term)"],
    checks=["Half of 4 is 2.", "3 quarters of 4 is 3.", "Reads a tally of 13."],
    gate="if students read 1 symbol as 1, stop: run the TA pre-teach (tally chart and a key of 2) until they count in the key.",
    vocab=[("key", "what 1 symbol stands for in a picture graph"), ("scale", "the numbers up the side of a bar graph"),
           ("interval", "the jump from one gridline to the next")],
    words=["“What does the key tell you? 1 symbol stands for how many?”", "“What is the scale going up in?”",
           "“The bar is between 2 and 4. So how many?”", "“How many more? What is the total?”"],
    routine="Read the key or scale, point to a symbol or gridline, count in the key, say the stem.",
    route=["Recap a tally chart; why a key?", "Picture graph: key first, whole symbols, then part symbols.", "Bar graph: scale first; read between gridlines.",
           "Totals and how many more.", "Draw bars from a table on a scale of 2.", "Use the scale or key to check a claim."],
    ido_watch=["<b>Says Tuesday is 3 (counts symbols):</b> “Read the key: 1 circle is 4.”", "<b>Says music is 2:</b> “Is the top on 2 or between 2 and 4?”"],
    talk="Partner A reads the key or scale aloud; partner B counts in that number. Swap for the next row.",
    wedo_watch=["<b>Half a symbol = 1:</b> “Half of the key: half of 4 is 2.”", "<b>Bar for 13 drawn to 12:</b> “13 is halfway between 12 and 14.”"],
    stuck="Write the key value next to every symbol. Lay a ruler across from the top of the bar.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers out. Read each question aloud.",
    skip="Protect: read the key and the scale in 2s. Leave drawing the bars and the total until reading is secure.",
    exits=["Key 2, 4 symbols: 8.", "True or False: 1 circle = 4 when the key says 2: False."],
    show="Show Tiny's claim: “The shop sold 6 T-shirts” (6 symbols, key 2). “What mistake did Tiny make?”",
    stems="“In the picture graph, 1 ___ stands for ___.” “The scale goes up in ___s.” “Half a symbol is ___.” “There are ___ in all.”",
    support="Rulers, squared paper, counters for the key, a hundred square to count in 2s and 4s.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, scale, interval.",
                      point="A key or a scale tells what 1 symbol or 1 interval is worth, so we count in that number, not in 1s.",
                      ell="Point to the key: “key, 1 circle = 4”. Point up the side: “scale, 0, 2, 4”. Students echo and point.",
                      student="“In the picture graph, 1 circle stands for 4 T-shirts.” Rehearse: choral, partner, on your own.",
                      tier2="Write the key number inside each symbol before counting.",
                      watch="Students who count symbols. Response: “Read the key first.”")

TK = "“Read the key first.”"
TS = "“Read the scale first.”"
attach(L, {
    "prereq": [
        N("In this problem we find half of 4.", "Half of 4 is 2: 4 split into 2 equal parts.", ["Split 4 into 2 equal parts.", "1 part is 2."], "Frame: “Half of 4 is 2.”",
          "4 counters in 2 groups.", "Writing 8 (double). Response: “Half means split in 2.”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}]),
        N("In this problem we find 3 quarters of 4.", "4 in 4 equal parts is 1 each; 3 parts is 3.", ["4 equal parts: 1 each.", "3 parts: 3."], "Frame: “3 quarters of 4 is 3.”",
          "4 counters, 1 in each part.", "Writing 4. Response: “How many parts are shaded?”", tools=[{"k": "fractionbar", "den": 4, "shaded": 3}],
          stuck="Gate: if parts of 4 are not secure, use 4 counters first."),
        N("In this problem we count tally marks.", "Count each gate as 5: 5, 10, then 11, 12, 13.", ["Count the gates in 5s.", "Count on the ones."], "Frame: “There are 13.”",
          "Circle each gate of 5.", "Counting every line in 1s and slipping. Response: “Count gates in 5s.”", tools=[{"k": "tally", "n": 13, "hide": True}]),
    ],
    "ido": [
        N("In this problem we read a picture graph with a half symbol.", "Each circle stands for 4, so 2 circles are 8; half a circle is half of 4, 2; 10 in all.",
          ["Read the key: 1 circle = 4.", "Count the whole circles in 4s: 4, 8.", "Half a circle: 2.", "8 + 2 = 10."], "Point to the key, then each symbol.",
          "Write 4 inside each whole circle, 2 in the half.", "Saying 2 and a half. Response: " + TK, stuck="Wednesday shows 3 quarters of a circle: 3 quarters of 4 is 3, so 4 + 3 = 7.",
          say="“What does the key tell you?”", student="“In the picture graph, 1 circle stands for 4 T-shirts.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Mon", "Tue", "Wed"], "vals": [12, 10, 7], "key": 4, "title": "T-shirts sold"}]),
        N("In this problem we read a bar between gridlines.", "The scale goes up in 2s; the music bar stops halfway between 2 and 4, so it is 3.",
          ["Read the scale: 0, 2, 4, 6.", "Lay a ruler from the top of the bar.", "Halfway between 2 and 4: 3."], "Frame: “The scale goes up in 2s.”",
          "Write the odd numbers beside the scale in pencil.", "Saying 2. Response: “Is it on 2 or past it?”", tools=[{"k": "barchart", "cats": ["Art", "Music", "PE", "Math"], "vals": [6, 3, 8, 5], "step": 2, "max": 10, "axis": "Children"}]),
    ],
    "wedo": [
        N("In this problem we check Tiny's idea.", "The key says 1 circle = 2 children, so Tiny is wrong.", ["Read the key.", "It says 2.", "Circle False."],
          "Frame: “It is false. 1 circle stands for 2 children.”", "Cover the graph; show only the key.", "Circling True. Response: " + TK, tools=[{"k": "barchart", "mode": "picture", "cats": ["Class A", "Class B"], "vals": [6, 8], "key": 2}]),
        N("In this problem we draw bars on a scale of 2.", "The scale goes up in 2s, so 8 and 12 sit on gridlines, 5 and 13 sit halfway between.",
          ["Read Blue: 8. Draw to the 8 line.", "Yellow 5: halfway between 4 and 6.", "Green 13, Red 12."], "Partners: A reads the table, B draws.",
          "Put a dot at the height first, then draw the bar.", "Drawing 5 to the 6 line. Response: “5 is halfway between 4 and 6.”", tools=[{"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [0, 0, 0, 0], "step": 2, "max": 16, "axis": "Votes"}]),
    ],
    "youdo": [
        N("In this problem we read a key of 2.", "1 circle = 2: 4 circles are 2, 4, 6, 8.", ["1. Read the key: 2.", "2. Count the circles in 2s."], "Frame: “1 circle stands for 2 children.”",
          "Write 2 in each circle.", "Writing 4. Response: " + TK, tell=TK, tools=[{"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}]),
        N("In this problem we read a scale in 5s.", "The scale goes up in 5s; the walk bar ends on 15.", ["1. Read the scale: 0, 5, 10.", "2. Lay a ruler across.", "3. Read 15."],
          "Frame: “The scale goes up in 5s.”", "Ruler from the bar top.", "Writing 3 (gridlines). Response: " + TS, tell=TS, tools=[{"k": "barchart", "cats": ["Walk", "Car", "Bus"], "vals": [15, 25, 10], "step": 5, "max": 30, "axis": "Children"}]),
        N("In this problem we read the key.", "The key says 1 circle = 10 cars (a test format: circle 1 answer).", ["1. Find the key.", "2. Circle c."], "Read the choices aloud.",
          "Point to the key.", "Circling 1 car. Response: " + TK, tell=TK, tools=[{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [30, 20], "key": 10}]),
        N("In this problem we read a half symbol.", "★★ Key 2: 3 circles are 6 and half a circle is 1: 7.", ["1. Key: 2.", "2. 3 circles: 6.", "3. Half: 1. Total 7."],
          "Frame: “Half a symbol is 1.”", "Cut a circle in half.", "Writing 6 and a half. Response: “Half of 2?”", tell="“Half a circle is half the key.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Sara", "Omar", "Huda"], "vals": [7, 4, 9], "key": 2}]),
        N("In this problem we read between gridlines.", "★★ Scale in 2s; Team B stops between 8 and 10: 9.", ["1. Scale: 2s.", "2. Ruler across.", "3. Between 8 and 10: 9."],
          "Frame: “It is halfway between 8 and 10.”", "Pencil the odd numbers on the scale.", "Writing 8. Response: “Past 8?”", tell=TS, tools=[{"k": "barchart", "cats": ["Team A", "Team B", "Team C"], "vals": [6, 9, 4], "step": 2, "max": 12, "axis": "Goals"}]),
        N("In this problem we compare 2 rows.", "★★ Dates 6, pears 4 (key 2): 6 − 4 = 2 more.", ["1. Read dates: 6.", "2. Read pears: 4.", "3. 6 − 4 = 2."],
          "Frame: “There are 2 more children.”", "Line up the rows; count the extra symbols in 2s.", "Writing 1 (1 extra symbol). Response: " + TK, tell="“Read both rows first.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}]),
        N("In this problem we draw a bar graph.", "★★★ Scale of 2: 8 and 12 on lines; 5 and 13 halfway between (a CCSS test item).",
          ["1. Read each number in the table.", "2. Find the height on the scale.", "3. Draw each bar with a ruler."], "Frame: “13 is halfway between 12 and 14.”",
          "Dots first, then bars.", "Bars for odd numbers on the wrong line. Response: “Halfway between.”", tell="“The scale goes up in 2s.”",
          reveals="Draws a scaled bar graph. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [0, 0, 0, 0], "step": 2, "max": 16, "axis": "Votes"}]),
        N("In this problem we find the total from the table.", "★★★ Add all 4: 8 + 12 = 20, 5 + 13 = 18, 20 + 18 = 38.", ["1. Make 10s: 8 + 12.", "2. 5 + 13.", "3. Add the 2 totals."],
          "Frame: “There are 38 votes in all.”", "Column addition on the grid.", "Adding only 3 numbers. Response: “Tick each number as you add it.”",
          tell="“Tick each number you add.”", reveals="Adds a data set. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Votes"], "rows": ["Blue", "Yellow", "Green", "Red"], "data": [[8], [5], [13], [12]], "corner": "Color"}, {"k": "column", "op": "+", "a": 20, "b": 18}]),
    ],
    "exit": [
        N("In this problem we use a key of 2.", "4 circles, key 2: 8.", ["Read the key.", "Count in 2s."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Uses the key, not a symbol count.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Swim"], "vals": [8], "key": 2}]),
        N("In this problem we check a claim.", "The key says 2: False.", ["Read the key.", "Circle False."], "Read aloud.", "Read aloud.", "Circling True. Note it.",
          reveals="Reads the key before deciding.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Run", "Jump"], "vals": [6, 4], "key": 2}]),
    ],
})
finish(L)
