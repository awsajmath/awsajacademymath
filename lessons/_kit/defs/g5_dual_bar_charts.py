"""Grade 5 · Dual bar charts (title as on the site; lesson text says "double bar graph", the README fixed word).
Sources: WRM Y6 Spring Block 6 (Statistics) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub).
A double bar graph shows 2 sets of data side by side: read the key (which color is which group), read the scale
interval (each line is worth 2, 100 ...), read across from the top of each bar, then compare the 2 bars for one label
by subtracting ("how many more", "the difference"); totals add. CCSS 3.MD.B.3 (site code). CCSS test type added (MD
test Q3, 3.MD.B.3): draw bars on a graph with a scale of 2 from a table, then total and how many more.
Test formats: 4-option multiple choice, True / False, "Explain why", multi-step on grid paper. Simplified for Grade 5
(SPED / ELL). Data are our own; contexts fit a school in Qatar (Sunday to Thursday school week). Year build yb56."""
from defs._yb56 import (big_pic, N, attach, finish_warm, guide, gd, big, fr, choices, TF, wq, Wm, calc, mc, dbar, table)

DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu"]
SCH, HOME = [12, 9, 13, 10, 15], [8, 11, 7, 10, 5]
LUNCH = lambda ph=250, fs=24: big_pic(dbar(DAYS, SCH, HOME, 2, 16, key=("School lunch", "Home lunch"), minor=1, ph=ph, fs=fs, ylab="Children"))
MON = ["Jan", "Feb", "Mar", "Apr"]
AD, CH = [600, 800, 700, 900], [400, 1000, 500, 600]
MUSEUM = lambda ph=250: big_pic(dbar(MON, AD, CH, 200, 1000, key=("Adults", "Children"), minor=100, ph=ph, ylab="Visitors"))
SP = ["Football", "Basketball", "Swimming", "Running"]
G4, G5 = [14, 8, 10, 6], [10, 12, 6, 9]
SPORT = lambda ph=210: big_pic(dbar(SP, G4, G5, 2, 16, key=("Grade 4", "Grade 5"), ph=ph, fs=22, cw=120, ylab="Students"))
TOOLS = [{"k": "grid", "cols": 12, "rows": 10}, {"k": "ruler"}]
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

WARM4 = [
    calc("48 ÷ 6 =", "8", "Divide", "fluency"),
    Wm(wq("Find the volume of a rectangular prism 4 cm long, 3 cm wide and 2 cm tall.", None, "{B} cm³"), "24", "Volume of 4 cm × 3 cm × 2 cm?",
       "Volume", "last week"),
    Wm(wq("Find the area of a triangle. The base is 6 cm. The height is 4 cm.", None, "{B} cm²"), "12", "Triangle: base 6 cm, height 4 cm. Area?",
       "Area", "last month"),
    dict(q='<p class="big">3.4 + 2.75 =</p>', a="6.15", slide="3.4 + 2.75 = ___", strand="Decimals", when="last term", calc=True),
]

L = dict(
    id="G5_Dual_bar_charts", warm_h=30, check_h=46,
    tools=["grid", "ruler", "numberline", "column"],
    grade="Grade 5",
    title="Dual bar charts",
    ican="I can read and compare the bars on a double bar graph.",
    ccss="3.MD.B.3",
    wrm="WRM Year 6 · Spring Block 6 · Step 2",
    prereq=[
        dict(q=wq("Read the bar for apples.", big_pic(dbar(["Apples", "Dates", "Grapes"], [8, 6, 10], None, 2, 12, ph=170, fs=22, cw=110), 3.5), "{B} children"), a="8",
             slide="How many children chose apples?"),
        dict(q=wq("The scale counts in 2s. Write the next number.", None, "4, 6, {B}"), a="8", slide="4, 6, ___ (count in 2s)"),
        dict(q='<p class="big">13 − 8 =</p>', a="5", slide="How many more is 13 than 8?", calc=True),
    ],
    intro=dict(
        vocab=[("double bar graph", "2 bars for each label, to compare 2 groups"), ("key", "tells what each color shows"),
               ("interval", "how much each line on the scale is worth")],
        svg=LUNCH(),
        rule="Read the key. Read the scale: what is each line worth? Read across from the top of the bar. How many more: subtract.",
        stem="The ___ bar shows ___. The difference between ___ and ___ is ___.",
    ),
    ido=[
        dict(prompt="How many children had school lunch on Tuesday?", svg=LUNCH(), work=fr("{B} children"), a="13",
             notes="Key: blue is school lunch. Each labeled line is 2, the light lines are 1. The blue bar for Tuesday is halfway between 12 and 14: 13."),
        dict(prompt="On which day did the most children have home lunch?", svg=LUNCH(), work=choices(DAYS), a="Mon (11)",
             notes="Look only at the orange bars. The tallest orange bar is Monday: 11."),
        dict(prompt="How many more children had school lunch than home lunch on Tuesday?", svg=LUNCH(), work=fr("{B} more children"), a="6",
             notes="Read the pair for Tuesday: 13 and 7. How many more means subtract: 13 − 7 = 6."),
    ],
    wedo=[
        dict(prompt="How many children visited the museum in February?", svg=MUSEUM(), work=fr("{B} children"), a="1,000"),
        dict(prompt="Find the difference between adults and children in March.", svg=MUSEUM(), work=fr("{B} visitors"), a="200 (700 − 500)"),
        dict(prompt="Tiny says: “Each line on the museum scale is worth 1.” Circle True or False.", svg=None, work=TF,
             a="False. The labeled lines go up in 200s; the light lines are worth 100."),
        dict(wide=True, prompt="Draw the Class B bars. Class B: Blue 6, Yellow 9, Green 10, Red 7.",
             svg=dbar(["Blue", "Yellow", "Green", "Red"], [8, 5, 13, 12], [None] * 4, 2, 14, key=("Class A", "Class B"), ph=230, fs=22, cw=120, ylab="Votes"),
             work="", a="Bars to 6, 9 (halfway between 8 and 10), 10 and 7 (halfway between 6 and 8)."),
    ],
    youdo=[
        dict(stars=1, prompt="How many Grade 4 students chose football?", svg=SPORT(), work=fr("{B} students"), a="14"),
        dict(stars=1, prompt="How many Grade 5 students chose basketball?", svg=SPORT(), work=fr("{B} students"), a="12"),
        dict(stars=1, prompt="Which sport did the most Grade 5 students choose? Circle one.", svg=SPORT(), work=choices(SP), a="Basketball"),
        dict(stars=2, prompt="How many more Grade 4 than Grade 5 students chose swimming?", svg=SPORT(), work=fr("{B} more students"), a="4 (10 − 6)"),
        dict(stars=2, prompt="Which sport has a difference of 3 between the grades? Circle one.", svg=SPORT(), work=mc(SP), a="d) Running (9 − 6)"),
        dict(stars=2, prompt="How many students chose running in all?", svg=SPORT(), work=fr("{B} students"), a="15 (6 + 9)"),
        dict(stars=3, prompt="How many more students chose football than swimming? Use both grades.", svg=SPORT(), work=True, multistep=True,
             a="Football 14 + 10 = 24. Swimming 10 + 6 = 16. 24 − 16 = 8 more."),
        dict(stars=3, prompt="Mo says: “More Grade 5 students chose swimming than Grade 4.” Explain why Mo is wrong.", svg=SPORT(),
             work=fr("Grade 4: {B}") + fr("Grade 5: {B}") + fr("Grade {B} has more."), a="10; 6; 4"),
    ],
    exit=[
        dict(wide=True, prompt="How many children had school lunch on Thursday?", svg=LUNCH(ph=190, fs=22), work=fr("{B} children"), a="15"),
        dict(wide=True, prompt="Find the difference between adults and children in April.", svg=MUSEUM(ph=190), work=fr("{B} visitors"), a="300 (900 − 600)"),
    ],
)
L["student_intro"] = "In this lesson we will read double bar graphs. We will compare 2 bars by subtracting."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, cubes for box 2, grid paper for box 3 and a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 2 · Dual bar charts"
L["guide_url"] = "https://drive.google.com/file/d/1Fat0gx0wTWfUNlIfcg8aQbnmIIgAz86z/view"
L["guide"] = guide(
    one="A double bar graph shows 2 sets of data side by side; read the key to know which bar is which, read the scale, then compare the 2 bars for one label by subtracting: “The ___ bar shows ___. The difference between ___ and ___ is ___.”",
    dnm="Read the scale interval before any bar (2, 100, 200, not always 1). Compare the right pair (same label). How many more and the difference mean subtract.",
    model="A ruler laid from the top of a bar straight across to the scale; the key read first, pointing to each color.",
    avoid="Reading every line as 1. Adding for “how many more”. “Bar chart” in our wording (say bar graph). Pie charts and the mean (later).",
    strands=["divide (fluency)", "volume (last week)", "area (last month)", "decimals (last term)"],
    checks=["Reads a single bar on a scale of 2.", "Counts in 2s on a scale.", "13 − 8 = 5."],
    gate="if students cannot say what each line on the scale is worth, stop and count the scale aloud together first.",
    vocab=[("double bar graph", "2 bars for each label, to compare 2 groups"), ("key", "tells what each color shows"), ("interval", "how much each line on the scale is worth")],
    words=["“What does the key tell you? Which color is ___?”", "“What is each line on the scale worth?”", "“Put your ruler on the top of the bar. Read across.”",
           "“How many more? Take the smaller from the larger.”"],
    routine="Key, scale, ruler across, read the bar, read its pair, subtract or add, answer with the unit.",
    route=["Read the key: which color is which group?", "Read the scale: what is each line worth?", "Ruler from the bar top to the scale: read 1 bar.",
           "Read its pair (same label).", "How many more / difference: subtract.", "Totals: add; then draw bars from a table."],
    ido_watch=["<b>Reads 13 as 12 or 14:</b> “The light line halfway between 12 and 14 is 13.”",
               "<b>Uses the wrong color:</b> “Point to the key first. Blue is school lunch.”"],
    talk="Partner A points to the key and says “Blue is ___”; partner B reads the bar with a ruler and says the value. Swap for the pair.",
    wedo_watch=["<b>Reads the museum scale in 1s:</b> “The lines go 0, 200, 400. Each light line is 100.”",
                "<b>Draws a Class B bar next to the wrong label:</b> “Each label has its own pair of bars.”"],
    stuck="Give a ruler and cover all bars except the pair; say the scale aloud: 0, 2, 4, 6 ...",
    indep="Check every student's first ★ problem within 2 minutes. Rulers out. Read each question aloud.",
    skip="Protect: key, scale, read a bar, compare a pair by subtracting. Leave the ★★★ totals and the drawing until reading is secure.",
    exits=["15: reads a bar on a scale of 2.", "900 − 600 = 300: reads a pair on a scale of 200 and subtracts."],
    show="“How many more adults than children in March?” Show a student who added (1,200) and one who subtracted (200): which is right?",
    stems="“The ___ bar shows ___.” “The difference between ___ and ___ is ___.” “Each line on the scale is worth ___.”",
    support="Rulers, the graph printed large, colored pencils matching the key, a number line for the scale.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: double bar graph, key, interval.",
                      point="Putting the 2 bars for one label side by side lets us see the difference at once; the scale turns each bar's height into a number.",
                      ell="Point to blue in the key, then a blue bar: “School lunch”. Point to the scale lines: “interval: 2”. Students echo.",
                      student="“The blue bar shows school lunch. Each line is worth 2.” Rehearse: choral, partner, on your own.",
                      tier2="Cover all but 1 pair of bars; lay a ruler across; count up the scale in 2s to the bar.",
                      watch="Students who read the scale in 1s. Response: “Read the numbers on the scale. What do they go up in?”")

attach(L, {
    "prereq": [
        N(tools=[{"k": "barchart", "cats": ["Apples", "Dates", "Grapes"], "vals": [8, 6, 10], "step": 2, "max": 12}], "In this problem we read 1 bar.", "The scale goes up in 2s; the apples bar reaches 8.", ["Read the scale: 2s.", "Ruler across from the bar.", "Write 8."], "Frame: “The apples bar shows 8.”",
          "Lay a ruler from the bar top to the scale.", "Writing 4 (counting lines). Response: “Read the number, not the lines.”", tools=TOOLS),
        N("In this problem we count a scale.", "The scale counts in 2s: 4, 6, 8.", ["Count in 2s.", "Write 8."], "Frame: “The scale goes up in 2s.”", "Count on fingers in 2s.",
          "Writing 7. Response: “The numbers go up by 2.”", tools=[NL(0, 10, 2)]),
        N("In this problem we find how many more.", "How many more means the difference: 13 − 8 = 5.", ["Larger minus smaller.", "13 − 8 = 5."], "Frame: “13 is 5 more than 8.”",
          "Count on from 8 to 13.", "Writing 21. Response: “How many more: subtract.”", tools=[NL(0, 15, 1)]),
    ],
    "ido": [
        N(tools=[{"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [12, 9, 13, 10, 15], "step": 2, "max": 16, "vals2": [8, 11, 7, 10, 5], "series": ["School lunch", "Home lunch"], "axis": "Children"}], "In this problem we read a bar between 2 lines.", "Blue is school lunch; the Tuesday blue bar stops halfway between 12 and 14, on the light line: 13.", ["Key: blue = school lunch.", "Scale: 2s, light lines 1.", "Ruler across: 13."],
          "Frame: “The blue bar shows 13.”", "Point to the key, then the bar, then the scale.", "Writing 12 or 14. Response: “Is it on a labeled line or between?”",
          say="“What is each line on the scale worth?”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [12, 9, 13, 10, 15], "step": 2, "max": 16, "vals2": [8, 11, 7, 10, 5], "series": ["School lunch", "Home lunch"], "axis": "Children"}], "In this problem we find the most.", "Only the orange bars show home lunch; the tallest one is Monday (11).", ["Key: orange = home lunch.", "Find the tallest orange bar.", "Circle Mon."],
          "Frame: “The tallest orange bar is Monday.”", "Cover the blue bars with paper strips.", "Circling Thu (tallest bar of all). Response: “Only orange bars.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [12, 9, 13, 10, 15], "step": 2, "max": 16, "vals2": [8, 11, 7, 10, 5], "series": ["School lunch", "Home lunch"], "axis": "Children"}], "In this problem we compare a pair.", "Read both Tuesday bars (13 and 7) and subtract: 6 more.", ["Read the pair: 13 and 7.", "How many more: subtract.", "13 − 7 = 6."],
          "Frame: “The difference between 13 and 7 is 6.”", "Cover all but the Tuesday pair.", "Adding: 20. Response: “How many more means subtract.”", student="“6 more children had school lunch.”",
          tools=TOOLS),
    ],
    "wedo": [
        N(tools=[{"k": "barchart", "cats": ["Jan", "Feb", "Mar", "Apr"], "vals": [600, 800, 700, 900], "step": 200, "max": 1000, "vals2": [400, 1000, 500, 600], "series": ["Adults", "Children"], "axis": "Visitors"}], "In this problem the scale is in 200s.", "The labeled lines go up in 200s and the light lines are 100; the February children bar reaches 1,000.", ["Key: orange = children.", "Scale: 200s.", "Read across: 1,000."],
          "Frame: “Each line is worth 200.”", "Count the scale aloud: 0, 200, 400 ...", "Writing 10. Response: “Read the scale numbers.”", tools=TOOLS + [NL(0, 1000, 100)]),
        N(tools=[{"k": "barchart", "cats": ["Jan", "Feb", "Mar", "Apr"], "vals": [600, 800, 700, 900], "step": 200, "max": 1000, "vals2": [400, 1000, 500, 600], "series": ["Adults", "Children"], "axis": "Visitors"}], "In this problem we find a difference.", "March: adults 700, children 500; difference 700 − 500 = 200.", ["Read both March bars.", "Subtract: 700 − 500.", "Write 200."],
          "Frame: “The difference between 700 and 500 is 200.”", "Ruler across each bar.", "Writing 1,200. Response: “Difference: subtract.”", tools=TOOLS),
        N("In this problem we check Tiny.", "The lines are worth 100 (light) and 200 (labeled), not 1.", ["Read the scale numbers.", "They go up in 200s.", "Circle False."], "Frame: “Each labeled line is worth 200.”",
          "Count the scale aloud.", "Circling True. Response: “Look at the numbers on the scale.”", tools=[NL(0, 1000, 100)]),
        N(tools=[{"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [8, 5, 13, 12], "step": 2, "max": 14, "vals2": [0, 0, 0, 0], "series": ["Class A", "Class B"], "axis": "Votes"}], "In this problem we draw bars.", "Each bar goes up to its number; 9 and 7 are on the light halfway marks because the scale is in 2s.", ["Find 6 on the scale.", "Draw the bar beside the Class A bar.", "Do 9, 10 and 7."],
          "Frame: “The Class B bar for ___ goes up to ___.”", "Use a ruler; mark the top first, then shade.", "Drawing 9 at the line labeled 8. Response: “9 is halfway between 8 and 10.”", tools=TOOLS),
    ],
    "youdo": [
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we read 1 bar.", "Blue is Grade 4; the football blue bar is at 14.", ["Key: blue = Grade 4.", "Ruler across.", "Write 14."], "Frame: “The blue bar shows 14.”",
          "Point to the key first.", "Writing 10 (Grade 5). Response: “Which color is Grade 4?”", tell="“Read the key first.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we read the other color.", "Orange is Grade 5; the basketball orange bar is at 12.", ["Key: orange = Grade 5.", "Ruler across.", "Write 12."], "Frame: “The orange bar shows 12.”",
          "Cover the blue bars.", "Writing 8. Response: “Orange is Grade 5.”", tell="“Check the color.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we find the most.", "The tallest orange bar is basketball (12).", ["Orange bars only.", "Find the tallest.", "Circle Basketball."], "Frame: “Most Grade 5 students chose basketball.”",
          "Cover the blue bars.", "Circling Football (tallest of all). Response: “Only Grade 5.”", tell="“Look at 1 color only.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we compare a pair.", "Swimming: 10 and 6; 10 − 6 = 4.", ["Read the pair.", "Subtract.", "Write 4."], "Frame: “The difference between 10 and 6 is 4.”", "Cover the other pairs.",
          "Writing 16. Response: “How many more: subtract.”", tell="“Same label, 2 bars.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we find a difference of 3.", "Football 4, basketball 4, swimming 4, running 3.", ["Find each difference.", "Which one is 3?", "Circle d."], "Frame: “Running: 9 − 6 = 3.”",
          "Write each pair in a table first.", "Circling football. Response: “14 − 10 is 4.”", tell="“Check all 4 sports.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we find a total.", "In all means add both bars: 6 + 9 = 15.", ["Read the pair: 6 and 9.", "In all: add.", "Write 15."], "Frame: “6 + 9 = 15 students.”",
          "Cover the other pairs.", "Writing 3 (subtracting). Response: “In all means add.”", tell="“In all: add.”", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem we use 4 bars.", "Football 14 + 10 = 24; swimming 10 + 6 = 16; 24 − 16 = 8.", ["Add the football bars: 24.", "Add the swimming bars: 16.", "Subtract: 8."],
          "Frame: “24 − 16 = 8 more students.”", "Make a table on the grid: sport, Grade 4, Grade 5, total.", "Comparing only 1 grade. Response: “Use both grades.”",
          tell="“Find 2 totals first.”", reveals="Totals and compares. Skip if overloaded.", tools=TOOLS),
        N(tools=[{"k": "barchart", "cats": ["Football", "Basketball", "Swimming", "Running"], "vals": [14, 8, 10, 6], "step": 2, "max": 16, "vals2": [10, 12, 6, 9], "series": ["Grade 4", "Grade 5"], "axis": "Students"}], "In this problem Mo is wrong.", "Swimming: Grade 4 is 10, Grade 5 is 6, so Grade 4 has more.", ["Read the blue swimming bar: 10.", "Read the orange: 6.", "Grade 4 has more."],
          "Frame: “Grade 4: 10. Grade 5: 6. Grade 4 has more.”", "Point to the key, then each bar.", "Swapping the colors. Response: “Check the key.”",
          tell="“Use numbers in your answer.”", reveals="Explains with data. Skip if overloaded.", tools=TOOLS),
    ],
    "exit": [
        N(tools=[{"k": "barchart", "cats": ["Sun", "Mon", "Tue", "Wed", "Thu"], "vals": [12, 9, 13, 10, 15], "step": 2, "max": 16, "vals2": [8, 11, 7, 10, 5], "series": ["School lunch", "Home lunch"], "axis": "Children"}], "In this problem we read a bar.", "Thursday school lunch (blue): 15.", ["Key, scale, read."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 14 or 16. Note it.",
          reveals="Reads a bar using the interval."),
        N(tools=[{"k": "barchart", "cats": ["Jan", "Feb", "Mar", "Apr"], "vals": [600, 800, 700, 900], "step": 200, "max": 1000, "vals2": [400, 1000, 500, 600], "series": ["Adults", "Children"], "axis": "Visitors"}], "In this problem we find a difference.", "April: 900 − 600 = 300.", ["Read the pair. Subtract."], "Read the question aloud.", "Read aloud.", "Adding (1,500). Note it.",
          reveals="Reads a pair and subtracts."),
    ],
})
