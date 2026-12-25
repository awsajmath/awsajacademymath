"""Grade 3 · Interpret charts.
Sources: WRM Y4 Summer Block 5 (Statistics) Step 1 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Read the key of a picture graph (WRM: picture graph) or the scale of a bar graph (WRM:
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
    Wm(wq("Write 3:00 p.m. in 24-hour time.") + big("{B}"), "15:00", "Write 3:00 p.m. in 24-hour time.", "Time", "last week"),
    Wm(big("A square has sides of 5 cm. Its perimeter is {B} cm."), "20", "Perimeter of a square with 5 cm sides?", "Perimeter", "last month"),
    dict(q='<p class="big">346 + 278 =</p>', a="624", slide="346 + 278 = ___ (column method)", strand="Add 3-digit numbers", when="last term", calc=True),
]
PETS = dtable(["Pet", "Children"], [["Cats", 6], ["Dogs", 11], ["Fish", 3], ["Birds", 9]], widths=[170, 140], rh=50, fs=28)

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
        dict(prompt="Hamad says: “1 circle stands for 1 child.” Circle True or False.", svg=picgraph(["Class A", "Class B"], [6, 8], key=2),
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
        dict(stars=1, prompt="Red has 30 cars. What does 1 circle stand for? Circle.", svg=picgraph(["Red", "Blue"], [30, 20], key=10, what="car").replace("= 10 cars</text>", "= ? cars</text>"),
             work=mc(["1 car", "5 cars", "10 cars"]), a="c) 10 cars"),
        dict(stars=2, prompt="How many books did Sara read?", svg=picgraph(["Sara", "Omar", "Huda"], [7, 4, 9], key=2, what="book", col="#c59be6"),
             work=fr("{B} books"), a="7"),
        dict(stars=2, prompt="How many goals did Team B score?", svg=bar_graph(["Team A", "Team B", "Team C"], [6, 9, 4], 12, step=2, cw=96, gap=30, ylab="Goals", fs=34),
             work=fr("{B} goals"), a="9"),
        dict(stars=2, prompt="How many more children chose dates than pears?", svg=picgraph(["Apples", "Pears", "Dates"], [8, 4, 6], key=2, col="#8fd18a"),
             work=fr("{B} more children"), a="2"),
        dict(stars=3, prompt="Draw the bars. Use the table.", wide=True,
             svg=bar_graph(["Cats", "Dogs", "Fish", "Birds"], [None] * 4, 12, step=2, cw=90, gap=30, ylab="Children", fs=34),
             work="", a="Bars to 6, 11 (between 10 and 12), 3 (between 2 and 4) and 9 (between 8 and 10)."),
        dict(stars=3, prompt="Use the table. How many children in all?", svg=PETS, work=True, a="6 + 11 + 3 + 9 = 29 children"),
    ],
    exit=[
        dict(prompt="1 circle = 2 children. How many children?", svg=picgraph(["Swim"], [8], key=2), work=fr("{B} children"), a="8"),
        dict(prompt="Eman says: “1 circle stands for 4 children.” Circle True or False.", svg=picgraph(["Run", "Jump"], [6, 4], key=2),
             work=TF, a="False. 1 circle = 2 children."),
    ],
)
# Extra Practice (Tim, 16 Dec): new problems that always go on the Extra Practice sheet
L["youdo"] += [
    dict(stars=1, extra=True, prompt="How many children chose music?", svg=picgraph(["Art", "Music", "PE"], [6, 10, 4], key=2, col="#8fd18a"),
         work=fr("{B} children"), a="10", notes="Key first: 1 circle = 2. Count in 2s: 2, 4, 6, 8, 10."),
    dict(stars=1, extra=True, prompt="How many children chose water?", svg=bar_graph(["Milk", "Juice", "Water"], [20, 15, 35], 40, step=5, cw=90, gap=30, ylab="Children", fs=34),
         work=fr("{B} children"), a="35", notes="Scale first: it goes up in 5s. The water bar ends at 35."),
    dict(stars=2, extra=True, prompt="How many more children chose water than juice?", svg=bar_graph(["Milk", "Juice", "Water"], [20, 15, 35], 40, step=5, cw=90, gap=30, ylab="Children", fs=34),
         work=fr("{B} more children"), a="20", notes="Water 35, juice 15. 35 − 15 = 20."),
    dict(stars=2, extra=True, prompt="How many cars on Tuesday?", svg=picgraph(["Monday", "Tuesday"], [12, 6], key=4, what="car", col="#c59be6"),
         work=fr("{B} cars"), a="6", notes="1 circle = 4. Half a circle = 2. 4 + 2 = 6."),
    dict(stars=3, extra=True, prompt="How many children in all?", svg=picgraph(["Red", "Blue", "Green"], [8, 6, 10], key=2),
         work=True, a="8 + 6 + 10 = 24 children", notes="Find each row first: 8, 6, 10. Then add."),
]
L["wedo"][1]["prompt"] = "Draw the bars: Blue 8, Yellow 5, Green 13, Red 12."
L["youdo"][6]["prompt"] = "Draw the bars: Cats 6, Dogs 11, Fish 3, Birds 9."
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
    gate="if students read 1 symbol as 1, stop: run the instructional assistant pre-teach (tally chart and a key of 2) until they count in the key.",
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
    show="Show Eman's claim: “The shop sold 6 T-shirts” (6 symbols, key 2). “What mistake did Eman make?”",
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
        N("In this problem we check Hamad's idea.", "The key says 1 circle = 2 children, so Hamad is wrong.", ["Read the key.", "It says 2.", "Circle False."],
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
        N("In this problem we read the key.", "The key says 1 circle = 10 cars (an assessment format: circle 1 answer).", ["1. Find the key.", "2. Circle c."], "Read the choices aloud.",
          "Point to the key.", "Circling 1 car. Response: " + TK, tell=TK, tools=[{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [30, 20], "key": 10}]),
        N("In this problem we read a half symbol.", "★★ Key 2: 3 circles are 6 and half a circle is 1: 7.", ["1. Key: 2.", "2. 3 circles: 6.", "3. Half: 1. Total 7."],
          "Frame: “Half a symbol is 1.”", "Cut a circle in half.", "Writing 6 and a half. Response: “Half of 2?”", tell="“Half a circle is half the key.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Sara", "Omar", "Huda"], "vals": [7, 4, 9], "key": 2}]),
        N("In this problem we read between gridlines.", "★★ Scale in 2s; Team B stops between 8 and 10: 9.", ["1. Scale: 2s.", "2. Ruler across.", "3. Between 8 and 10: 9."],
          "Frame: “It is halfway between 8 and 10.”", "Pencil the odd numbers on the scale.", "Writing 8. Response: “Past 8?”", tell=TS, tools=[{"k": "barchart", "cats": ["Team A", "Team B", "Team C"], "vals": [6, 9, 4], "step": 2, "max": 12, "axis": "Goals"}]),
        N("In this problem we compare 2 rows.", "★★ Dates 6, pears 4 (key 2): 6 − 4 = 2 more.", ["1. Read dates: 6.", "2. Read pears: 4.", "3. 6 − 4 = 2."],
          "Frame: “There are 2 more children.”", "Line up the rows; count the extra symbols in 2s.", "Writing 1 (1 extra symbol). Response: " + TK, tell="“Read both rows first.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}]),
        N("In this problem we draw a bar graph.", "★★★ Scale of 2: 6 on a line; 11, 3 and 9 halfway between 2 lines (a CCSS assessment item).",
          ["1. Read each number.", "2. Find the height on the scale.", "3. Draw each bar with a ruler."], "Frame: “11 is halfway between 10 and 12.”",
          "Dots first, then bars.", "Bars for odd numbers on the wrong line. Response: “Halfway between.”", tell="“The scale goes up in 2s.”",
          reveals="Draws a scaled bar graph. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["Cats", "Dogs", "Fish", "Birds"], "vals": [0, 0, 0, 0], "step": 2, "max": 12, "axis": "Children"}]),
        N("In this problem we find the total from the table.", "★★★ Add all 4: 11 + 9 = 20, 6 + 3 = 9, 20 + 9 = 29.", ["1. Make 10s: 11 + 9.", "2. 6 + 3.", "3. Add the 2 totals."],
          "Frame: “There are 29 children in all.”", "Column addition on the grid.", "Adding only 3 numbers. Response: “Check off each number as you add it.”",
          tell="“Check off each number you add.”", reveals="Adds a data set. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["Cats", "Dogs", "Fish", "Birds"], "data": [[6], [11], [3], [9]], "corner": "Pet"}, {"k": "column", "op": "+", "a": 20, "b": 9}]),
        N("In this problem we read a key of 2.", "1 circle = 2: 5 circles are 2, 4, 6, 8, 10.", ["1. Read the key: 2.", "2. Count the circles in 2s."], "Frame: “1 circle stands for 2 children.”",
          "Write 2 in each circle.", "Writing 5. Response: " + TK, tell=TK, tools=[{"k": "barchart", "mode": "picture", "cats": ["Art", "Music", "PE"], "vals": [6, 10, 4], "key": 2}]),
        N("In this problem we read a scale in 5s.", "The scale goes up in 5s; the water bar ends on 35.", ["1. Read the scale: 0, 5, 10.", "2. Lay a ruler across.", "3. Read 35."],
          "Frame: “The scale goes up in 5s.”", "Ruler from the bar top.", "Writing 7 (gridlines). Response: " + TS, tell=TS, tools=[{"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40, "axis": "Children"}]),
        N("In this problem we compare 2 bars.", "★★ Water 35, juice 15: 35 − 15 = 20 more.", ["1. Read water: 35.", "2. Read juice: 15.", "3. 35 − 15 = 20."],
          "Frame: “20 more children chose water.”", "Ruler across from both bar tops.", "Writing 4 (gridlines between). Response: " + TS, tell="“Read both bars first.”", tools=[{"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40, "axis": "Children"}]),
        N("In this problem we read a half symbol.", "★★ Key 4: 1 circle is 4, half a circle is 2: 6.", ["1. Key: 4.", "2. 1 circle: 4.", "3. Half: 2. Total 6."],
          "Frame: “Half a symbol is 2.”", "Cut a circle in half.", "Writing 1 and a half. Response: “Half of 4?”", tell="“Half a circle is half the key.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Monday", "Tuesday"], "vals": [12, 6], "key": 4}]),
        N("In this problem we find the total.", "★★★ Key 2: red 8, blue 6, green 10; 8 + 6 + 10 = 24.", ["1. Read each row.", "2. Make 10: 8 + 6 + 10.", "3. Total 24."],
          "Frame: “There are 24 children in all.”", "Write each row's number beside it.", "Counting circles: 12. Response: " + TK, tell="“Read every row, then add.”",
          reveals="Reads 3 rows and adds. Skip if overloaded.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [8, 6, 10], "key": 2}]),
    ],
    "exit": [
        N("In this problem we use a key of 2.", "4 circles, key 2: 8.", ["Read the key.", "Count in 2s."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 4. Note it.", reveals="Uses the key, not a symbol count.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Swim"], "vals": [8], "key": 2}]),
        N("In this problem we check a claim.", "The key says 2: False.", ["Read the key.", "Circle False."], "Read aloud.", "Read aloud.", "Circling True. Note it.",
          reveals="Reads the key before deciding.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Run", "Jump"], "vals": [6, 4], "key": 2}]),
    ],
})
# Visual / concrete support card for every problem (26 Nov), added to each problem's guide.
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: _gd0(support=dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools))
PG = lambda cats, vals, key: {"k": "barchart", "mode": "picture", "cats": cats, "vals": vals, "key": key}
BG = lambda cats, vals, step, mx: {"k": "barchart", "cats": cats, "vals": vals, "step": step, "max": mx}
KEYC = lambda k: f"Put {k} counters on each paper circle. Count all the counters."
_SUP = {
    "prereq": [
        S(["Take 4 counters.", "Share them into 2 equal groups.", "Count 1 group: 2."], ["Draw a bar of 4 squares.", "Split it in half. Shade 1 half."], "“Half means 2 equal parts.”", "Fold a paper strip of 4 squares in half.", [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "counters", "n": 4, "rows": 2}]),
        S(["Take 4 counters.", "Put 1 in each of 4 parts.", "Count 3 parts: 3."], ["Draw a bar of 4 parts.", "Shade 3 parts. Count them."], "“4 in 4 equal parts is 1 each. 3 parts is 3.”", "Find 1 quarter of 4 first.", [{"k": "fractionbar", "den": 4, "shaded": 3}]),
        S(["Make tally marks with lolly sticks: 2 gates of 5 and 3 more.", "Count the gates in 5s, then the ones."], ["Circle each gate of 5.", "Count 5, 10, 11, 12, 13."], "“A gate is 5. Count in 5s first.”", "Make a gate with 5 sticks: 4 and 1 across.", [{"k": "tally", "n": 13, "hide": True}]),
    ],
    "ido": [
        S([KEYC(4), "Cut a paper circle in half: put 2 counters on it.", "Tuesday: 4 + 4 + 2 = 10."], ["Write 4 in each whole circle.", "Write 2 in the half circle.", "Add."],
          "“1 circle is 4. Half a circle is half of 4.”", "Count Monday first: 4, 8, 12.", [PG(["Mon", "Tue", "Wed"], [12, 10, 7], 4)]),
        S(["Build towers of cubes: 6, 3, 8, 5.", "Stand a ruler next to the scale.", "Music tower: between 2 and 4: 3."], ["Lay a ruler across from the top of the bar.", "Write 1, 3, 5 ... in pencil on the scale."],
          "“The scale goes up in 2s. Halfway between 2 and 4 is 3.”", "Count up the scale in 2s first.", [BG(["Art", "Music", "PE", "Math"], [6, 3, 8, 5], 2, 10)]),
    ],
    "wedo": [
        S([KEYC(2), "Class A: 2, 4, 6. Hamad said 3: is it right?"], ["Point to the key.", "Write 2 in each circle."], "“The key tells what 1 circle is worth.”", "Cover the graph. Read only the key.", [PG(["Class A", "Class B"], [6, 8], 2)]),
        S(["Build cube towers: 8, 5, 13, 12.", "Stand each tower by the scale to see the height.", "Draw each bar to the top of its tower."], ["Put a dot at each height first.", "5: halfway between 4 and 6.", "Draw the bars with a ruler."],
          "“The scale goes up in 2s. Odd numbers are halfway between lines.”", "Draw Blue 8 and Red 12 first: they are on lines.", [BG(["Blue", "Yellow", "Green", "Red"], [8, 5, 13, 12], 2, 16)]),
    ],
    "youdo": [
        S([KEYC(2), "Apples: 4 circles: 2, 4, 6, 8."], ["Write 2 in each apple circle.", "Count in 2s."], "“1 circle is 2 children.”", "Count the pears row first: 2, 4.", [PG(["Apples", "Pears", "Dates"], [8, 4, 6], 2)]),
        S(["Build cube towers: 15, 25, 10.", "Stand them by the scale."], ["Lay a ruler across from the top of the walk bar.", "Read the scale: 15."], "“The scale goes up in 5s.”", "Count up in 5s with a finger.", [BG(["Walk", "Car", "Bus"], [15, 25, 10], 5, 30)]),
        S(["Put 10 counters on each paper circle.", "Red: 10, 20, 30."], ["Find the key.", "Read the number next to the circle."], "“The key says what 1 circle is.”", "Cover the choices. Read the key first.", [PG(["Red", "Blue"], [30, 20], 10)]),
        S([KEYC(2), "Half a circle: 1 counter.", "Sara: 2, 4, 6, 7."], ["Write 2 in each whole circle, 1 in the half.", "Add."], "“Half of 2 is 1.”", "Cut a paper circle in half.", [PG(["Sara", "Omar", "Huda"], [7, 4, 9], 2)]),
        S(["Build cube towers: 6, 9, 4.", "Stand them by the scale.", "Team B: between 8 and 10: 9."], ["Lay a ruler across.", "Write 9 between 8 and 10."], "“Halfway between 8 and 10 is 9.”", "Count up the scale in 2s first.", [BG(["Team A", "Team B", "Team C"], [6, 9, 4], 2, 12)]),
        S([KEYC(2), "Dates: 6. Pears: 4.", "Line them up: 2 more."], ["Line up the 2 rows.", "Count the extra circle: 1 circle is 2."], "“1 extra circle is 2 more children.”", "Read both rows first, then subtract.", [PG(["Apples", "Pears", "Dates"], [8, 4, 6], 2)]),
        S(["Build cube towers: 6, 11, 3, 9.", "Stand each tower by the scale.", "Draw each bar to the top of its tower."], ["Put a dot at each height first.", "11: halfway between 10 and 12.", "Draw the bars with a ruler."],
          "“Odd numbers are halfway between 2 lines.”", "Draw Cats 6 first: it is on a line.", [BG(["Cats", "Dogs", "Fish", "Birds"], [6, 11, 3, 9], 2, 12)]),
        S(["Take cubes: 6, 11, 3 and 9.", "Make 10s: 11 + 9 = 20. 6 + 3 = 9.", "Count all: 29."], ["Check off each number as you add it.", "Add in columns: 20 + 9."], "“Add all 4 numbers. Check off each one.”", "Add 2 at a time.",
          [{"k": "datatable", "cols": ["Children"], "rows": ["Cats", "Dogs", "Fish", "Birds"], "data": [[6], [11], [3], [9]], "corner": "Pet", "totals": "cols", "hideTotals": True}]),
        S([KEYC(2), "Music: 2, 4, 6, 8, 10."], ["Write 2 in each music circle.", "Count in 2s."], "“1 circle is 2 children.”", "Count the PE row first: 2, 4.", [PG(["Art", "Music", "PE"], [6, 10, 4], 2)]),
        S(["Build cube towers: 20, 15, 35.", "Stand them by the scale."], ["Lay a ruler across from the top of the water bar.", "Read the scale: 35."], "“The scale goes up in 5s.”", "Count up in 5s with a finger.", [BG(["Milk", "Juice", "Water"], [20, 15, 35], 5, 40)]),
        S(["Build cube towers: 35 and 15.", "Stand them side by side.", "The extra part is 20."], ["Lay a ruler across from both bar tops.", "35 − 15 = 20."], "“How many more? Find the difference.”", "Read both bars first, then subtract.", [BG(["Milk", "Juice", "Water"], [20, 15, 35], 5, 40)]),
        S([KEYC(4), "Half a circle: 2 counters.", "Tuesday: 4, 6."], ["Write 4 in the whole circle, 2 in the half.", "Add."], "“Half of 4 is 2.”", "Cut a paper circle in half.", [PG(["Monday", "Tuesday"], [12, 6], 4)]),
        S([KEYC(2), "Red 8, blue 6, green 10.", "Count all: 24."], ["Write each row's number beside it.", "Add: 8 + 6 + 10."], "“Read every row, then add.”", "Add 2 rows at a time.", [PG(["Red", "Blue", "Green"], [8, 6, 10], 2)]),
    ],
    "exit": [
        S([KEYC(2), "Swim: 2, 4, 6, 8."], ["Write 2 in each circle."], "“1 circle is 2 children.”", "Exit ticket: support only after the student tries alone.", [PG(["Swim"], [8], 2)]),
        S(["Put 2 counters on the key circle.", "Is it 4? No: False."], ["Point to the key.", "Read the number."], "“The key tells what 1 circle is.”", "Exit ticket: support only after the student tries alone.", [PG(["Run", "Jump"], [6, 4], 2)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _s

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 7 by 8.", steps=["Read 7 × 8.", "Use 7 × 4 = 28.", "Double it: 56."], point="8 is double 4, so 7 × 8 is double 7 × 4.",
       ell="Frame: “7 × 8 = ___.”", tier2="Multiplication chart.", watch="Writing 15 (adds). Response: “7 groups of 8.”", tools=[{"k": "multchart", "hit": [7, 8]}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}],
       support=dict(concrete=["Make 7 rows of 8 counters.", "Count in 8s: 8, 16 ... 56."], visual=["Draw a 7 by 8 array.", "Split each row into 4 and 4."], say="“Double 28 is 56.”",
                    ideas="Use 5 × 8 = 40, then 2 more 8s.", tools=[{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}])),
    gd(intro="In this box we write a p.m. time in 24-hour time.", steps=["p.m. is after 12 noon.", "Add 12 to the hour: 3 + 12 = 15.", "Write 15:00."], point="The 24-hour clock keeps counting after 12, so 3 hours after noon is 15:00.",
       ell="Frame: “3:00 p.m. is ___.”", tier2="A 24-hour time line 0 to 24.", watch="Writing 3:00 or 13:00. Response: “Count on 3 hours from 12.”", tools=[{"k": "clock", "time": "15:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12, 15], "jumps": [[12, 15, "+3"]]}],
       support=dict(concrete=["Use a clock.", "Go around once to 12 noon: say 12.", "Go on 3 more hours: 13, 14, 15."], visual=["Draw a number line 0 to 24.", "Jump 3 from 12 to 15."], say="“After 12 we keep counting: 13, 14, 15.”",
                    ideas="Do 1:00 p.m. = 13:00 first.", tools=[{"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12, 15], "jumps": [[12, 15, "+3"]]}])),
    gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "Each side is 5 cm.", "5 + 5 + 5 + 5 = 20 cm."], point="Perimeter is the distance all the way around, so we add the 4 sides.",
       ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the square and label every side 5 cm.", watch="Writing 25 (area). Response: “Perimeter goes around the edge: add the sides.”", tools=[{"k": "grid", "cols": 7, "rows": 7}],
       support=dict(concrete=["Make a square with 4 straws, each 5 cm.", "Lay the straws in a line and measure: 20 cm."], visual=["Draw the square.", "Write 5 on every side.", "Count on in 5s around the square."], say="“Walk around the edge: 5, 10, 15, 20.”",
                    ideas="Use 4 × 5 = 20.", tools=[{"k": "grid", "cols": 7, "rows": 7}])),
    gd(intro="In this box we add 346 and 278.", steps=["Ones: 6 + 8 = 14. Exchange 10 ones.", "Tens: 4 + 7 + 1 = 12. Exchange 10 tens.", "Hundreds: 3 + 2 + 1 = 6. Write 624."], point="10 ones make 1 ten and 10 tens make 1 hundred, so we exchange twice.",
       ell="Frame: “346 + 278 = ___.”", tier2="Base 10 blocks on a place value mat.", watch="Writing 5114 (no exchange). Response: “14 ones: exchange 10 ones.”", tools=[{"k": "column", "op": "+", "a": 346, "b": 278}],
       support=dict(concrete=["Make 346 and 278 with base 10 blocks.", "Exchange 10 ones for 1 ten, and 10 tens for 1 hundred.", "Count: 624."], visual=["Draw a place value chart.", "Draw the dots and ring each 10."], say="“We exchange when a place has 10 or more.”",
                    ideas="Round to check: 350 + 280 = 630.", tools=[{"k": "pvchart", "digits": 346}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
finish(L)

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "countingstick", "step": 8, "ask": [7]}, {"k": "multchart", "hit": [7, 8]}],
        [{"k": "clock", "time": "15:00"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}, {"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": [12, "?"], "answer": 3}],
        [{"k": "grid", "cols": 7, "rows": 7}, {"k": "areatiles", "cols": 7, "rows": 7}, {"k": "geoboard", "size": 6}],
        [{"k": "base10", "a": 346, "b": 278, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 346, "b": 278}, {"k": "pvchart", "digits": 346}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "counters", "n": 4, "rows": 2}, {"k": "fractionstrips", "dens": [1, 2], "shade": {"2": 1}}],
        [{"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]}],
        [{"k": "tally", "n": 13, "hide": True}, {"k": "countingstick", "step": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "marks": [{"at": 13, "show": "?", "answer": 13}]}],
    ],
    "ido": [
        [{"k": "barchart", "mode": "picture", "cats": ["Mon", "Tue", "Wed"], "vals": [12, 10, 7], "key": 4, "title": "T-shirts sold"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon", "value": 12}, {"label": "Tue", "value": 10}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Mon", "Tue", "Wed"], "data": [[12], [10], [7]], "title": "T-shirts sold"}],
        [{"k": "barchart", "cats": ["Art", "Music", "PE", "Math"], "vals": [6, 3, 8, 5], "step": 2, "max": 10, "axis": "Children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "PE", "value": 8}, {"label": "Art", "value": 6}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Art", "Music", "PE", "Math"], "data": [[6], [3], [8], [5]]}],
    ],
    "wedo": [
        [{"k": "barchart", "mode": "picture", "cats": ["Class A", "Class B"], "vals": [6, 8], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Class B", "value": 8}, {"label": "Class A", "value": 6}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Class A", "Class B"], "data": [[6], [8]]}],
        [{"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [0, 0, 0, 0], "step": 2, "max": 16, "axis": "Votes"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Blue", "value": 8}, {"label": "Yellow", "value": 5}], "diff": "?", "answer": 3}, {"k": "datatable", "cols": ["Total"], "rows": ["Blue", "Yellow", "Green", "Red"], "data": [[8], [5], [13], [12]]}],
    ],
    "youdo": [
        [{"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Apples", "value": 8}, {"label": "Dates", "value": 6}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Apples", "Pears", "Dates"], "data": [[8], [4], [6]]}],
        [{"k": "barchart", "cats": ["Walk", "Car", "Bus"], "vals": [15, 25, 10], "step": 5, "max": 30, "axis": "Children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Car", "value": 25}, {"label": "Walk", "value": 15}], "diff": "?", "answer": 10}, {"k": "datatable", "cols": ["Total"], "rows": ["Walk", "Car", "Bus"], "data": [[15], [25], [10]]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [30, 20], "key": 10}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Red", "value": 30}, {"label": "Blue", "value": 20}], "diff": "?", "answer": 10}, {"k": "datatable", "cols": ["Total"], "rows": ["Red", "Blue"], "data": [[30], [20]]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Sara", "Omar", "Huda"], "vals": [7, 4, 9], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 9}, {"label": "Sara", "value": 7}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Sara", "Omar", "Huda"], "data": [[7], [4], [9]]}],
        [{"k": "barchart", "cats": ["Team A", "Team B", "Team C"], "vals": [6, 9, 4], "step": 2, "max": 12, "axis": "Goals"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Team B", "value": 9}, {"label": "Team A", "value": 6}], "diff": "?", "answer": 3}, {"k": "datatable", "cols": ["Total"], "rows": ["Team A", "Team B", "Team C"], "data": [[6], [9], [4]]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Pears", "value": 4}, {"label": "Dates", "value": 6}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Apples", "Pears", "Dates"], "data": [[8], [4], [6]]}],
        [{"k": "barchart", "cats": ["Cats", "Dogs", "Fish", "Birds"], "vals": [0, 0, 0, 0], "step": 2, "max": 12, "axis": "Children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Cats", "value": 6}, {"label": "Dogs", "value": 11}], "diff": "?", "answer": 5}, {"k": "datatable", "cols": ["Total"], "rows": ["Cats", "Dogs", "Fish", "Birds"], "data": [[6], [11], [3], [9]]}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["Cats", "Dogs", "Fish", "Birds"], "data": [[6], [11], [3], [9]], "corner": "Pet"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 9], "answer": 29}, {"k": "base10", "a": 20, "b": 9, "op": "+", "cols": ["T", "O"]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Art", "Music", "PE"], "vals": [6, 10, 4], "key": 2}, {"k": "hundred"}],
        [{"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40, "axis": "Children"}, {"k": "numberline", "from": 0, "to": 40, "step": 5}],
        [{"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40, "axis": "Children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Water", "value": 35}, {"label": "Juice", "value": 15}]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Monday", "Tuesday"], "vals": [12, 6], "key": 4}, {"k": "fractionbar", "den": 2, "shaded": 1}],
        [{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [8, 6, 10], "key": 2}, {"k": "column", "op": "+", "a": 14, "b": 10}],
    ],
    "exit": [
        [{"k": "barchart", "mode": "picture", "cats": ["Swim"], "vals": [8], "key": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Swim"], "data": [[8]]}],
        [{"k": "barchart", "mode": "picture", "cats": ["Run", "Jump"], "vals": [6, 4], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Run", "value": 6}, {"label": "Jump", "value": 4}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Run", "Jump"], "data": [[6], [4]]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "split": 4, "showTotal": True}),
        ({"k": "clock", "time": "15:00"}, {"k": "numberline", "from": 0, "to": 24, "step": 1, "marks": [12, 15], "jumps": [[12, 15, "+3"]]}),
        ({"k": "geoboard", "size": 6}, {"k": "grid", "cols": 7, "rows": 7}),
        ({"k": "base10", "a": 346, "b": 278, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 346}),
    ],
    "prereq": [
        ({"k": "counters", "n": 4, "rows": 2}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "fractionbar", "den": 4, "shaded": 3}),
        ({"k": "tally", "n": 13, "hide": True}, {"k": "countingstick", "step": 5}),
    ],
    "ido": [
        ({"k": "barchart", "mode": "picture", "cats": ["Mon", "Tue", "Wed"], "vals": [12, 10, 7], "key": 4}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon", "value": 12}, {"label": "Tue", "value": 10}], "diff": "?", "answer": 2}),
        ({"k": "barchart", "cats": ["Art", "Music", "PE", "Math"], "vals": [6, 3, 8, 5], "step": 2, "max": 10}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "PE", "value": 8}, {"label": "Art", "value": 6}], "diff": "?", "answer": 2}),
    ],
    "wedo": [
        ({"k": "barchart", "mode": "picture", "cats": ["Class A", "Class B"], "vals": [6, 8], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Class B", "value": 8}, {"label": "Class A", "value": 6}], "diff": "?", "answer": 2}),
        ({"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [8, 5, 13, 12], "step": 2, "max": 16}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Blue", "value": 8}, {"label": "Yellow", "value": 5}], "diff": "?", "answer": 3}),
    ],
    "youdo": [
        ({"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Apples", "value": 8}, {"label": "Dates", "value": 6}], "diff": "?", "answer": 2}),
        ({"k": "barchart", "cats": ["Walk", "Car", "Bus"], "vals": [15, 25, 10], "step": 5, "max": 30}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Car", "value": 25}, {"label": "Walk", "value": 15}], "diff": "?", "answer": 10}),
        ({"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [30, 20], "key": 10}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Red", "value": 30}, {"label": "Blue", "value": 20}], "diff": "?", "answer": 10}),
        ({"k": "barchart", "mode": "picture", "cats": ["Sara", "Omar", "Huda"], "vals": [7, 4, 9], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Huda", "value": 9}, {"label": "Sara", "value": 7}], "diff": "?", "answer": 2}),
        ({"k": "barchart", "cats": ["Team A", "Team B", "Team C"], "vals": [6, 9, 4], "step": 2, "max": 12}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Team B", "value": 9}, {"label": "Team A", "value": 6}], "diff": "?", "answer": 3}),
        ({"k": "barchart", "mode": "picture", "cats": ["Apples", "Pears", "Dates"], "vals": [8, 4, 6], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Pears", "value": 4}, {"label": "Dates", "value": 6}], "diff": "?", "answer": 2}),
        ({"k": "barchart", "cats": ["Cats", "Dogs", "Fish", "Birds"], "vals": [6, 11, 3, 9], "step": 2, "max": 12}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Cats", "value": 6}, {"label": "Dogs", "value": 11}], "diff": "?", "answer": 5}),
        ({"k": "datatable", "cols": ["Children"], "rows": ["Cats", "Dogs", "Fish", "Birds"], "data": [[6], [11], [3], [9]], "corner": "Pet", "totals": "cols", "hideTotals": True}, {"k": "column", "op": "+", "a": 20, "b": 9}),
        ({"k": "barchart", "mode": "picture", "cats": ["Art", "Music", "PE"], "vals": [6, 10, 4], "key": 2}, {"k": "counters", "n": 10, "rows": 5}),
        ({"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40}, {"k": "numberline", "from": 0, "to": 40, "step": 5}),
        ({"k": "barchart", "cats": ["Milk", "Juice", "Water"], "vals": [20, 15, 35], "step": 5, "max": 40}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Water", "value": 35}, {"label": "Juice", "value": 15}], "diff": "?"}),
        ({"k": "barchart", "mode": "picture", "cats": ["Monday", "Tuesday"], "vals": [12, 6], "key": 4}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [8, 6, 10], "key": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 6, 10]}),
    ],
    "exit": [
        ({"k": "barchart", "mode": "picture", "cats": ["Swim"], "vals": [8], "key": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Swim"], "data": [[8]]}),
        ({"k": "barchart", "mode": "picture", "cats": ["Run", "Jump"], "vals": [6, 4], "key": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Run", "value": 6}, {"label": "Jump", "value": 4}], "diff": "?", "answer": 2}),
    ],
})
