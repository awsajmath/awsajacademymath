"""Grade 5 · Line graphs.
Sources: WRM Y6 Spring Block 6 (Statistics) Step 1 teaching slides and its Guide D teaching guide (Curriculum Hub).
A line graph shows how one value changes against another (often time). Read the title and both axis titles, find
what one square is worth on each axis, then read a point with a ruler: across, up to the line, then across to the y
axis. A flat line means no change. Estimate between marks. Two lines with a key compare 2 sets of data. Draw a line
graph from a table: label both axes, plot each point, join in order. CCSS 5.G.A.2: graph real-world data on a grid and
give the graph axis titles (G test Q2, practiced in We Do and You Do). Test formats: 3-option multiple choice, True /
False, "Explain why". Pictures are our own. Year build yb60."""
from defs._yb60 import (N, attach, finish_warm, guide, gd, big, fr, frs, choices, TF, wq, Wm, calc, mc, lgraph, ttable, row, qgrid1, RED, BLU)

H6 = ["0", "1", "2", "3", "4", "5"]
BIKE = lambda hl=None: lgraph(H6, [([0, 4, 8, 8, 12, 16], RED)], 20, 4, "Time (hours)", "Distance (km)", title="A bike ride", hl=hl, ph=170, fs=30, cw=80)
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
# picture fixes (G5): every value read in a problem sits on a labeled line (TEMP: data on the 5s, labels every 5;
# PLANT: a label on every line). The old answers (27°C, 11°C, 22 − 8, 9 cm) sat between labeled lines.
from defs._yb56 import big_pic  # noqa: E402  picture fixes (G5): the graphs print large on paper
TEMP = big_pic(lgraph(MON, [([20, 20, 25, 30, 35, 35], RED), ([5, 5, 10, 15, 20, 20], BLU)], 40, 5, "Month", "Temperature (°C)", minor=5, key=["Doha", "London"], ph=270, fs=28, cw=80), 5.5)
PLANT = lambda hl=None: big_pic(lgraph(H6, [([2, 4, 7, 9, 12, 14], "#3f9b3a")], 16, 1, "Time (weeks)", "Height (cm)", title="A bean plant", minor=1, hl=hl, ph=380, fs=22, cw=80), 6)
TANK = lgraph(H6, [([50, 40, 30, 30, 20, 10], BLU)], 50, 10, "Time (minutes)", "Water (liters)", title="A water tank", minor=5, ph=170, fs=30, cw=80)
RUN_T = ttable(["Day", "Distance (km)"], [["1", 8], ["2", 6], ["3", 7], ["4", 9], ["5", 5]], cw=[90, 220], rh=56, fs=36)
RUN_G = lgraph(["1", "2", "3", "4", "5"], [([8, 6, 7, 9, 5], RED)], 10, 2, minor=1, blank=True, title_boxes=True, cw=90, ph=260)
HOT_T = ttable(["Time", "Temp (°C)"], [["8:00", 20], ["10:00", 24], ["12:00", 30], ["14:00", 32], ["16:00", 28]], cw=[120, 170], rh=56, fs=34)
HOT_G = lgraph(["8:00", "10:00", "12:00", "14:00", "16:00"], [([20, 24, 30, 32, 28], RED)], 35, 5, minor=1, blank=True, title_boxes=True, cw=100, ph=260, fs=24)

def finish(xs, ys, top, minor, lab, h1, h2, xl, yl, q, c0, c1):
    """Read a line graph and finish it (Tim, 25 Dec): the table has 1 empty box (row q), the graph shows the first 3 points;
    the last 2 points are red in <g class="ansdraw">, which the slide shows with Show answer."""
    A, RD, BL = 'font-family="Andika, sans-serif"', "#C62828", "#1565C0"
    t = lambda x, y, s, fs, w=700, an="middle": f'<text x="{x:g}" y="{y:g}" {A} font-size="{fs}" font-weight="{w}" fill="#222" text-anchor="{an}">{s}</text>'
    x0, y0, w, h = c0 + c1 + 110, 14, 430, 250
    X, Y, yb, x1 = (lambda i: x0 + w * (i + .5) / 5), (lambda v: y0 + h * (1 - v / top)), y0 + h, x0 + w
    s = ""
    for r in range(6):
        for x, cw, v, f, wt in ((4, c0, h1 if r == 0 else xs[r - 1], "#dcebfa" if r == 0 else "#eef5ec", 700), (4 + c0, c1, h2 if r == 0 else ys[r - 1], "#dcebfa" if r == 0 else "white", 400 if r else 700)):
            gap = r - 1 == q and x > 4
            s += f'<rect x="{x}" y="{22 + r * 46}" width="{cw}" height="46" fill="{f}" stroke="#222" stroke-width="2.2" data-cell="{int(gap)}"/>'
            if not gap: s += t(x + cw / 2, 22 + r * 46 + 23 + (8 if r else 9), v, 27 if r else 24, wt)
    s += f'<rect x="{4 + c0}" y="{22 + (q + 1) * 46}" width="{c1}" height="46" fill="none" stroke="#111" stroke-width="4.5" pointer-events="none" data-cell="0"/>'
    for v in range(0, top + 1, minor):
        s += f'<line x1="{x0}" y1="{Y(v):g}" x2="{x1}" y2="{Y(v):g}" stroke="#bfc6cc" stroke-width="1.6"/>' + (t(x0 - 9, Y(v) + 7, v, 21, 400, "end") if v % lab == 0 else "")
    for i, v in enumerate(xs): s += f'<line x1="{X(i):g}" y1="{y0}" x2="{X(i):g}" y2="{yb}" stroke="#bfc6cc" stroke-width="1.6"/>' + t(X(i), yb + 26, v, 21, 400)
    s += f'<path d="M{x0} {y0}V{yb}H{x1}" fill="none" stroke="#222" stroke-width="3.4"/>' + t((x0 + x1) / 2, yb + 56, xl, 23)
    s += f'<text transform="translate({x0 - 52} {(y0 + yb) / 2}) rotate(-90)" {A} font-size="23" font-weight="700" fill="#222" text-anchor="middle">{yl}</text>'
    pts = lambda a, b, c: f'<polyline points="{" ".join(f"{X(i):g},{Y(ys[i]):g}" for i in range(a, b))}" fill="none" stroke="{c}" stroke-width="4.5"/>'
    dots = lambda R, c: "".join(f'<circle cx="{X(i):g}" cy="{Y(ys[i]):g}" r="7.5" fill="{c}" data-cell="0"/>' for i in R)
    s += pts(0, 3, BL) + dots(range(3), BL) + '<g class="ansdraw" visibility="hidden">' + pts(2, 5, RD) + dots((3, 4), RD) + "</g>"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {x1 + 6} 328" width="{x1 + 6}" height="328">{s}</svg>'


RUN_F = finish(["1", "2", "3", "4", "5"], [8, 6, 7, 9, 5], 10, 1, 2, "Day", "Distance (km)", "Day", "Distance (km)", 2, 74, 180)
HOT_F = finish(["8:00", "10:00", "12:00", "14:00", "16:00"], [20, 24, 30, 32, 28], 36, 2, 4, "Time", "Temp (°C)", "Time", "Temperature (°C)", 1, 100, 150)

WARM4 = [
    calc("11 × 7 =", "77", "Multiply", "fluency"),
    Wm(wq("2 angles make a straight line. One is 40°. Find the other.", None, "{B}°"), "140", "2 angles make a straight line. One is 40°. Find the other. ___°", "Angles", "last week"),   # off-grade audit 27 Nov: was isosceles base angles (triangle sum 180° is 8.G.A.5)
    Wm(wq("Find the mean of 10, 20 and 30.", None, "{B}"), "20", "Mean of 10, 20, 30?", "Statistics", "last month"),
    calc("2,476 + 3,859 =", "6,335", "Addition", "last term"),
]

L = dict(
    id="G5_Line_graphs", warm_h=30, check_h=46,
    tools=["coordgrid", "grid", "ruler"],
    grade="Grade 5",
    title="Line graphs",
    ican="I can read line graphs. I can draw a line graph from a table.",
    ccss="5.G.A.2",
    wrm="WRM Year 6 · Spring Block 6 · Step 1",
    prereq=[
        dict(q=wq("Write the coordinates of P.", qgrid1(6, cell=40, pts={"P": (2, 5)}, fs=26), "({B}, {B})"), a="(2, 5)", slide="P = (___, ___)"),
        dict(q='<p class="big">20 ÷ 5 =</p>', a="4", slide="20 ÷ 5 = ___", calc=True),
        dict(q='<p class="big">32 − 18 =</p>', a="14", slide="32 − 18 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("line graph", "points joined by lines to show change"), ("axis", "the number line on the side or the bottom of a graph"), ("interval", "what one square is worth")],
        svg=BIKE(),
        rule="Read the title and both axis titles. Find what one square is worth. Use a ruler: go across, up to the line, then across to the y axis.",
        stem="After ___ hours, the distance is ___ km. One square is worth ___.",
    ),
    ido=[
        dict(prompt="Find how far the bike has gone after 2 hours.", svg=BIKE(hl=(2,)), work=fr("{B} km"), a="8",
             notes="The y axis goes up in 4s: one square is 4 km. Find 2 hours on the bottom. Go up to the line. Go across: 8 km."),
        dict(prompt="Circle what happens between 2 hours and 3 hours.", svg=BIKE(), work=mc(["The bike goes fast.", "The bike stops.", "The bike goes back."]),
             a="b) The bike stops.", notes="The line is flat: the distance stays at 8 km. No change means the bike is not moving."),
    ],
    wedo=[
        dict(prompt="Find the height of the plant after 3 weeks.", svg=PLANT(hl=(3,)), work=fr("{B} cm"), a="9"),
        dict(prompt="Find how much water is in the tank after 1 minute.", svg=TANK, work=fr("{B} liters"), a="40",
             notes="One square on the y axis is worth 5 liters. After 1 minute the line is at 40."),
        dict(prompt="Saad says: “The tank has 30 liters after 3 minutes.” Circle True or False.", svg=TANK, work=TF, a="True. The line is flat at 30 from 2 to 3 minutes."),
        dict(prompt="1. Read the graph. Fill in the table.<br>2. Draw the last 2 points. Join them in order.", svg=RUN_F, work=True, multistep=True,
             a="Day 3 is 7 km. Points at (4, 9) and (5, 5), joined in order."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how far the bike has gone after 1 hour.", svg=BIKE(), work=fr("{B} km"), a="4"),
        dict(stars=1, prompt="Find the height of the plant after 5 weeks.", svg=PLANT(), work=fr("{B} cm"), a="14"),
        dict(stars=1, prompt="Find the temperature in Doha in April.", svg=TEMP, work=fr("{B}°C"), a="30"),
        dict(stars=2, prompt="Find how much the plant grew from week 1 to week 4.", svg=PLANT(), work=fr("{B} − {B} = {B} cm"), a="12 − 4 = 8"),
        dict(stars=2, prompt="Circle when the tank stops losing water.", svg=TANK, work=mc(["from 0 to 1 minute", "from 2 to 3 minutes", "from 4 to 5 minutes"]),
             a="b) from 2 to 3 minutes"),
        dict(stars=2, prompt="Circle the month when London is 15°C.", svg=TEMP, work=mc(["February", "April", "June"]), a="b) April"),
        dict(stars=3, prompt="1. Read the graph. Fill in the table.<br>2. Draw the last 2 points. Join them in order.", svg=HOT_F, work=True, multistep=True,
             a="10:00 is 24°C. Points at 14:00, 32°C and 16:00, 28°C, joined in order."),
        dict(stars=3, prompt="Mo says: “After 4 hours the bike has gone 3 km.” Explain why Mo is wrong.", svg=BIKE(),
             work=frs("One square is worth {B} km.", "After 4 hours it is {B} km."), a="4; 12"),
    ],
    exit=[
        dict(wide=True, prompt="Find how far the bike has gone after 5 hours.", svg=BIKE(), work=fr("{B} km"), a="16"),
        dict(wide=True, prompt="Find how much colder London is than Doha in March.", svg=TEMP, work=fr("{B} − {B} = {B}°C"), a="25 − 10 = 15"),
    ],
)
L["student_intro"] = "In this lesson we will read line graphs. We will draw a line graph from a table."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a bar of 180 for box 2, cubes for box 3 and place value counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 1 · Line graphs"
L["guide_url"] = "https://drive.google.com/file/d/1TGNHd_G6TSsvmyrWcwvZCtbkUjRz5OFj/view"
L["guide"] = guide(
    one="A line graph shows how one value changes against another; read a point with a ruler (across, up, across), after checking what one square is worth, and draw a graph from a table with both axis titles.",
    dnm="Find the interval first: one square is not always 1. Use a ruler to both axes. Always write the axis titles when you draw a graph.",
    model="A distance-time graph (a bike ride) with a dashed guide from the x axis up to the line and across to the y axis; then a 2-line graph with a key.",
    avoid="Reading by eye without a ruler. Assuming each square is 1. Reading the wrong line on a 2-line graph.",
    strands=["multiply (fluency)", "angles (last week)", "statistics (last month)", "addition (last term)"],
    checks=["P = (2, 5): across, then up.", "20 ÷ 5 = 4: the interval.", "32 − 18 = 14: a difference."],
    gate="if students cannot read a coordinate (across, then up), practice plotting in the first quadrant first.",
    vocab=[("line graph", "points joined by lines to show change"), ("axis", "the number line on the side or the bottom of a graph"), ("interval", "what one square is worth")],
    words=["“What does the graph show? Read the title and the axes.”", "“What is one square worth here?”", "“Go across, up to the line, then across.”",
           "“A flat line: no change.”"],
    routine="Read the title and axis titles, find the interval, place the ruler, read across and up, say the stem with units.",
    route=["Read the title and both axis titles.", "Find what one square is worth on each axis.", "Read an exact point with a ruler.",
           "Read a flat section: no change.", "Estimate between marks; read a 2-line graph with a key.", "Match the table and the graph: each row is 1 point."],
    ido_watch=["<b>Says 2 km (counts squares):</b> “What is one square worth? It goes up in 4s.”",
               "<b>Reads London for Doha:</b> “Check the key: which color is Doha?”"],
    talk="Partner A says the x value; partner B reads the y value with a ruler and says the stem with units.",
    wedo_watch=["<b>Reads the wrong point:</b> “Finger on the day. Go up to the line, then across.”",
                "<b>Joins the points out of order:</b> “Join day 1 to day 2, then day 3.”"],
    stuck="Give a ruler or a strip of paper; use the coordinate grid tool to plot the table points first.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers out. Read each question aloud.",
    skip="Protect: reading single points and the flat line. Leave the second graph to draw and the explaining ★★★ until reading is secure.",
    exits=["16 km: reads a point at the end.", "25 − 10 = 15: reads 2 lines and finds the difference."],
    show="“A student wrote 18 for Doha in March. What did they do?” (Read January, or each square as 1.)",
    stems="“After ___ hours, the distance is ___ km.” “One square is worth ___.” “The line is flat, so ___ does not change.”",
    support="Rulers, the coordinate grid tool, squared paper, a key card in 2 colors.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: line graph, axis, interval.",
                      point="Each point on a line graph is a pair of values (like coordinates); the line between points shows how the value changes.",
                      ell="Trace the bottom axis (“x axis: time”) and the side axis (“y axis: distance”). Tap one square: “interval”. Students copy and say it.",
                      student="“One square is worth 4 km.” Rehearse: choral, partner, on your own.",
                      tier2="Count up the y axis in 4s together before any reading; write the value next to each line in pencil.",
                      watch="Students who think each square is 1. Response: “Read the numbers on the axis: they go up in 4s.”")

CG = lambda pts: {"k": "coordgrid", "xmax": 6, "ymax": 20, "points": pts}
attach(L, {
    "prereq": [
        N("In this problem we read coordinates.", "Across first (x = 2), then up (y = 5): (2, 5).", ["Go across: 2.", "Go up: 5.", "Write (2, 5)."], "Frame: “P is at (2, 5).”",
          "“Along the hallway, then up the stairs.”", "Writing (5, 2). Response: “Across first.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[2, 5, "P"]]}]),
        N("In this problem we find an interval.", "20 shared into 5 squares: each is 4.", ["20 ÷ 5 = 4."], "Frame: “20 ÷ 5 = 4.”", "Count in 4s to 20.", "Writing 5. Response: “Count in 4s.”",
          tools=[{"k": "numberline", "from": 0, "to": 20, "step": 4}]),
        N("In this problem we find a difference.", "18 + 2 = 20, 20 + 12 = 32: 14.", ["18 to 20: 2.", "20 to 32: 12.", "2 + 12 = 14."], "Frame: “32 − 18 = 14.”",
          "Count on with a number line.", "Writing 24. Response: “Count on to 20 first.”", tools=[{"k": "numberline", "from": 15, "to": 35}]),
    ],
    "ido": [
        N("In this problem we read a point.", "One square is 4 km; from 2 hours go up to the line and across: 8 km.", ["One square = 4 km.", "Find 2 hours.", "Up to the line, across: 8."],
          "Frame: “After 2 hours, the distance is 8 km.”", "Ruler along the dashed guide.", "Writing 2. Response: “What is one square worth?”",
          say="“What does the graph show? What is one square worth?”", tools=[CG([[2, 8, ""]])]),
        N("In this problem we read a flat line.", "The distance stays 8 km from 2 to 3 hours, so the bike is not moving.", ["Find 2 to 3 hours.", "The line is flat.", "No change: it stops."],
          "Frame: “The line is flat, so the distance does not change.”", "Move a finger along the line: up, flat, up.", "Circling “goes back”. Response: “Does the line go down?”", tools=[CG([[2, 8, ""], [3, 8, ""]])]),
    ],
    "wedo": [
        N("In this problem we read a point.", "The y axis labels go up in 4s with a line for every 1 cm; at 3 weeks the line is at 9.", ["One square = 1 cm.", "Up from week 3.", "Read 9."], "Frame: “After 3 weeks, the plant is 9 cm.”",
          "Ruler across.", "Writing 8. Response: “Is it on 8 or above it?”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[3, 9, ""]]}]),
        N("In this problem we use a scale in 10s.", "Labels go up in 10s, lines in 5s: after 1 minute the line is at 40.", ["Lines every 5.", "Up from 1 minute.", "Read 40."], "Frame: “After 1 minute, there are 40 liters.”",
          "Count the lines: 5, 10, 15.", "Writing 45. Response: “Use the ruler.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[1, 40, ""]]}]),
        N("In this problem we check Saad.", "At 3 minutes the line is at 30: Saad is right.", ["Find 3 minutes.", "Read 30.", "Circle True."], "Frame: “True. The line is at 30.”",
          "Ruler from 3.", "Circling False. Response: “Read with a ruler.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[3, 30, ""]]}]),
        N("In this problem we read a line graph and finish it.", "The graph and the table say the same thing: each row of the table is 1 point on the graph.",
          ["Find the empty box in the table: day 3.", "Go up from Day 3 to the point. Go across: 7 km. Write 7.", "Draw day 4 at 9 and day 5 at 5.", "Join in order with a ruler."],
          "Frame: “Day 4, 9 km: I draw (4, 9).”", "Plot with the coordinate grid tool first.", "Reading the wrong point. Response: “Put your finger on Day 3. Go up to the line, then across.”",
          tools=[{"k": "coordgrid", "xmax": 6, "ymax": 10, "points": [[1, 8, ""], [2, 6, ""], [3, 7, ""], [4, 9, ""], [5, 5, ""]], "plot": True}]),
    ],
    "youdo": [
        N("In this problem we read a point.", "At 1 hour the line is at 4 km.", ["Find 1 hour.", "Up, across.", "Read 4."], "Frame: “After 1 hour, 4 km.”", "Ruler.",
          "Writing 1. Response: “What is one square worth?”", tell="“Find the interval first.”", tools=[CG([[1, 4, ""]])]),
        N("In this problem we read a point.", "At 5 weeks: 14 cm.", ["Find 5 weeks.", "Read 14."], "Frame: “The plant is 14 cm.”", "Ruler.",
          "Writing 12. Response: “Check with the ruler.”", tell="“Use a ruler.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[5, 14, ""]]}]),
        N("In this problem we read a 2-line graph.", "Red is Doha; April: 30°C.", ["Check the key.", "Find April.", "Read 30."], "Frame: “Doha is 30°C in April.”", "Cover London's line.",
          "Reading 15. Response: “Which line is Doha?”", tell="“Check the key.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 30, ""]]}]),
        N("In this problem we find growth.", "Week 4: 12 cm, week 1: 4 cm; 12 − 4 = 8 cm.", ["Read week 1: 4.", "Read week 4: 12.", "12 − 4 = 8."], "Frame: “It grew 8 cm.”",
          "Write both values on the graph.", "Writing 12. Response: “How much did it grow?”", tell="“Read 2 points, then subtract.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[1, 4, ""], [4, 12, ""]]}]),
        N("In this problem we find a flat part.", "The line is flat from 2 to 3 minutes: no water is lost.", ["Find the flat part.", "2 to 3.", "Circle b."], "Frame: “The line is flat from 2 to 3 minutes.”",
          "Trace the line with a finger.", "Circling a. Response: “Does the line go down there?”", tell="“Flat means no change.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[2, 30, ""], [3, 30, ""]]}]),
        N("In this problem we read backward.", "Find 15 on the y axis, across to the blue line, down: April.", ["Find 15.", "Across to blue.", "Down: April."], "Frame: “London is 15°C in April.”",
          "Ruler across from 15.", "Circling June. Response: “Which line is London?”", tell="“Start on the y axis.”", tools=[{"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 15, ""]]}]),
        N("In this problem we read a line graph and finish it.", "Each time and temperature is 1 point on the graph.", ["Find the empty box: 10:00.", "Go up from 10:00 to the point. Go across: 24°C.", "Draw 14:00 at 32 and 16:00 at 28.", "Join in order with a ruler."],
          "Frame: “At 14:00 it is 32°C: I draw the point.”", "Plot with the tool first.", "Reading the wrong point. Response: “Put your finger on 10:00. Go up to the line, then across.”",
          tell="“Each row of the table is 1 point on the graph.”", reveals="Reads and graphs table data (CCSS 5.G.A.2). Skip if overloaded.",
          tools=[{"k": "coordgrid", "xmax": 5, "ymax": 35, "points": [[1, 20, ""], [2, 24, ""], [3, 30, ""], [4, 32, ""], [5, 28, ""]], "plot": True}]),
        N("In this problem Mo is wrong.", "Mo counted 3 squares as 3 km; one square is 4 km, so after 4 hours it is 12 km.", ["Interval: 4.", "Read 4 hours: 12.", "Write 4 and 12."],
          "Frame: “One square is 4 km, not 1 km.”", "Count up in 4s.", "Writing 1 and 3. Response: “Read the axis numbers.”",
          tell="“Look at the axis numbers.”", reveals="Explains the interval. Skip if overloaded.", tools=[CG([[4, 12, ""]])]),
    ],
    "exit": [
        N("In this problem we read a point.", "At 5 hours: 16 km.", ["Across, up."], "Read the question aloud.", "Read aloud; no prompting.", "Writing 5. Note it.",
          reveals="Reads with the interval."),
        N("In this problem we compare 2 lines.", "March: Doha 25, London 10; 15.", ["Key, read, subtract."], "Read the question aloud.", "Read aloud.", "Wrong line. Note it.",
          reveals="Reads a 2-line graph."),
    ],
})


# ---------- 26 Nov: visual / concrete support card on every problem + warm-up guides (def-only) ----------
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, S):
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            ng = type(g)(g + _gd(support=s))
            if hasattr(g, "kw"): ng.kw = dict(g.kw, support=s)
            p["guide"] = ng


def RD(x, xname, y, yunit, step, cg, say=None):
    """read one point: ruler and finger on the printed graph, then a number line of the y axis."""
    return _S([f"Put a ruler upright on {xname} on the bottom axis.", "Slide a finger up the ruler to the line.", f"Turn the ruler flat and read across: {y} {yunit}."],
              [f"Count up the side axis in {step}s with a pencil mark on each line.", f"Draw the dashed guide: up from {xname}, across to {y}."],
              say or f"“One square is {step}. Up from {xname}, across: {y} {yunit}.”",
              [cg, {"k": "numberline", "from": 0, "to": max(y + step, step * 4), "step": step, "marks": [y]}])


BIKE_G = lambda pts: CG(pts)
PLANT_G = lambda pts: {"k": "coordgrid", "xmax": 6, "ymax": 16, "points": pts}
TANK_G = lambda pts: {"k": "coordgrid", "xmax": 6, "ymax": 50, "points": pts}
TEMP_G = lambda pts: {"k": "coordgrid", "xmax": 6, "ymax": 40, "points": pts}
_add_support(L, {
    "prereq": [
        _S(["Walk on a floor grid: 2 steps across, then 5 steps up.", "Put a counter on the spot."], ["Draw an arrow across 2, then up 5. Write (2, 5)."],
           "“Across first, then up.”", [{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[2, 5, "P"]]}]),
        _S(["Take 20 counters.", "Share them into 5 equal rows.", "Count one row: 4."], ["Bar of 20 in 5 equal parts: 4 each."], "“20 shared into 5 squares: each square is 4.”",
           [{"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}, {"k": "array", "rows": 5, "cols": 4}]),
        _S(["Make 18 and 32 with ten rods and cubes.", "Add cubes to 18 until it matches 32: 2 to 20, then 12 more.", "14 cubes added."], ["Number line from 18 to 32: jumps of 2 and 12."],
           "“The difference is how far from 18 to 32.”", [{"k": "numberline", "from": 15, "to": 35, "jumps": [[18, 20, "+ 2"], [20, 32, "+ 12"]]}]),
    ],
    "ido": [
        RD(2, "2 hours", 8, "km", 4, BIKE_G([[2, 8, ""]])),
        _S(["Hold a pencil along the line from 2 to 3 hours: it lies flat.", "A toy car on a track: push, stop, push."], ["Trace the line: up, flat, up. Color the flat part."],
           "“Flat line: the distance does not change. The bike stops.”", [BIKE_G([[2, 8, ""], [3, 8, ""]])]),
    ],
    "wedo": [
        RD(3, "3 weeks", 9, "cm", 1, PLANT_G([[3, 9, ""]]), "“Every line is 1 cm. Up from 3 weeks: 9 cm.”"),
        RD(1, "1 minute", 40, "liters", 5, TANK_G([[1, 40, ""]]), "“Each line is 5 liters. After 1 minute: 40.”"),
        RD(3, "3 minutes", 30, "liters", 5, TANK_G([[3, 30, ""]]), "“At 3 minutes the line is at 30. Saad is right.”"),
        _S(["Copy the table onto 5 cards: (1, 8), (2, 6), (3, 7), (4, 9), (5, 5).", "Put a counter on each point of a grid board.", "Join the counters in order with string."],
           ["Go up from Day 3 to the point. Go across: 7 km.", "Draw each last point, then join them with a ruler."], "“Each row of the table is one point.”",
           [{"k": "coordgrid", "xmax": 6, "ymax": 10, "points": [[1, 8, ""], [2, 6, ""], [3, 7, ""], [4, 9, ""], [5, 5, ""]], "plot": True}, {"k": "datatable", "cols": ["Day", "Distance (km)"], "data": [[1, 8], [2, 6], [3, 7], [4, 9], [5, 5]]}]),
    ],
    "youdo": [
        RD(1, "1 hour", 4, "km", 4, BIKE_G([[1, 4, ""]])),
        RD(5, "5 weeks", 14, "cm", 1, PLANT_G([[5, 14, ""]])),
        RD(4, "April", 30, "°C", 5, TEMP_G([[4, 30, ""]]), "“Check the key: red is Doha. Up from April: 30°C.”"),
        _S(["Ruler up from week 1: 4 cm. Ruler up from week 4: 12 cm.", "Make towers of 4 and 12 cubes. Compare: 8 more."], ["Number line 4 to 12: one jump of 8."],
           "“Read 2 points, then find the difference.”", [PLANT_G([[1, 4, ""], [4, 12, ""]]), {"k": "numberline", "from": 0, "to": 14, "jumps": [[4, 12, "+ 8"]]}]),
        _S(["Lay a pencil on each part of the line.", "Find where the pencil lies flat: 2 to 3 minutes."], ["Color the flat part of the line."], "“Flat line: the water stays the same.”",
           [TANK_G([[2, 30, ""], [3, 30, ""]])]),
        _S(["Put the ruler flat across from 11 on the side axis.", "Slide along to the blue line, then down to the month."], ["Draw a dashed line across from 11 to the blue line and down: April."],
           "“Start on the y axis. Blue is London.”", [TEMP_G([[4, 15, ""]])]),
        _S(["Make 5 cards: (1, 20), (2, 24), (3, 30), (4, 32), (5, 28).", "Put a counter on each point on a grid board.", "Join them in order with string."],
           ["Go up from 10:00 to the point. Go across: 24°C.", "Draw each last point, then join them with a ruler."], "“Each time and temperature is one point.”",
           [{"k": "coordgrid", "xmax": 5, "ymax": 35, "points": [[1, 20, ""], [2, 24, ""], [3, 30, ""], [4, 32, ""], [5, 28, ""]], "plot": True},
            {"k": "datatable", "cols": ["Time", "Temp (°C)"], "data": [["8:00", 20], ["10:00", 24], ["12:00", 30], ["14:00", 32], ["16:00", 28]]}]),
        _S(["Count up the side axis with a finger: 0, 4, 8, 12.", "Ruler up from 4 hours: the line is at 12, 3 squares up.", "3 squares × 4 km = 12 km."], ["Write 4 beside each square line on the axis."],
           "“Mo counted 3 squares. Each square is 4 km, not 1 km.”", [BIKE_G([[4, 12, ""]]), {"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [12]}]),
    ],
    "exit": [
        RD(5, "5 hours", 16, "km", 4, BIKE_G([[5, 16, ""]])),
        _S(["Ruler up from March to the red line: 25. To the blue line: 10.", "Towers of 25 and 10 cubes: compare."], ["Number line 10 to 25: a jump of 10, then 5."],
           "“Read both lines at March, then subtract.”", [TEMP_G([[3, 25, ""], [3, 10, ""]]), {"k": "numberline", "from": 5, "to": 30, "jumps": [[10, 20, "+ 10"], [20, 25, "+ 5"]]}]),
    ],
})

L["warm4_guides"] = [
    gd(intro="In this box we multiply 11 × 7.", steps=["10 × 7 = 70.", "1 × 7 = 7.", "70 + 7 = 77."],
       point="11 groups of 7 is 10 groups of 7 and 1 more group.", ell="Frame: “11 times 7 is ___.”", tier2="Multiplication chart: column 7, down to row 11.",
       watch="Writing 71 or 78. Response: “10 sevens and 1 more seven.”", tools=[{"k": "multchart", "col": 7, "hit": [11, 7]}, {"k": "array", "rows": 11, "cols": 7}],
       support=_S(["Make 11 rows of 7 counters.", "10 rows: 70. 1 more row: 77."], ["Draw an 11 by 7 array split into 10 rows and 1 row."], "“11 × 7 = 10 × 7 + 7.”", [{"k": "array", "rows": 11, "cols": 7}])),
    gd(intro="In this box we find a missing angle on a straight line.", steps=["Angles on a straight line make 180°.", "180 − 40 = 140.", "Write 140°."],
       point="The 2 angles together make a straight angle, 180°.", ell="Frame: “The missing angle is ___°.”", tier2="A bar of 180: 40 and ?.",
       watch="Writing 50 (used 90). Response: “A straight line is 180°, not 90°.”", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [40, "?"], "answer": 140}, {"k": "angle", "deg": 140}],
       support=_S(["Lay 2 paper strips on a straight line, meeting at a point.", "Measure: 40° and 140° make 180°."], ["Bar of 180: 40 and 140."], "“Take 40 from 180.”",
                  [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [40, "?"], "answer": 140}])),
    gd(intro="In this box we find the mean of 10, 20 and 30.", steps=["Add: 10 + 20 + 30 = 60.", "There are 3 numbers.", "60 ÷ 3 = 20."],
       point="The mean shares the total equally between the numbers.", ell="Frame: “The mean is ___.”", tier2="Cube towers of 10, 20, 30 (in tens): level them.",
       watch="Writing 60. Response: “Now share it into 3.”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [10, 20, 30]}],
       support=_S(["Make towers of 1, 2 and 3 ten rods.", "Move 1 rod from the tallest to the shortest.", "All towers: 2 rods = 20."], ["Draw bars 10, 20, 30. Level them: 20, 20, 20."],
                  "“The mean makes the towers level.”", [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [10, 20, 30], "showValues": True}])),
    gd(intro="In this box we add 2,476 + 3,859.", steps=["Ones: 6 + 9 = 15. Exchange 10 ones.", "Tens: 7 + 5 + 1 = 13. Exchange.", "Hundreds: 4 + 8 + 1 = 13. Exchange.", "Thousands: 2 + 3 + 1 = 6. Write 6,335."],
       point="10 in a place makes 1 of the next place.", ell="Frame: “2,476 plus 3,859 is ___.”", tier2="Place value counters on a chart.",
       watch="Writing 5,225 (no exchanges). Response: “15 ones: exchange 10 for 1 ten.”", tools=[{"k": "column", "op": "+", "a": "2,476", "b": "3,859"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2476}],
       support=_S(["Show both numbers with place value counters.", "Join each place, ones first.", "Exchange 10 for 1 in the next place."], ["Column method on squared paper."],
                  "“We exchange when a place has 10 or more.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2476}, {"k": "column", "op": "+", "a": "2,476", "b": "3,859"}])),
]

# the renderer reads each warm-up box guide from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# linegraph coordgrid numberline datatable (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7, "hit": [11, 7]}, {"k": "array", "rows": 11, "cols": 7}, {"k": "areamodel", "a": 11, "b": 7, "split": "place"}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [40, "?"], "answer": 140}, {"k": "angle", "deg": 140}, {"k": "barbuilder", "story": "2 angles make a straight line. One is 40°. Find the other. °", "target": {"mode": "partwhole", "whole": 180, "parts": [40, "?"], "answer": 140, "k": "barmodel"}}],
        [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [10, 20, 30]}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["Number"], "data": [[10, 20, 30]]}],
        [{"k": "column", "op": "+", "a": "2,476", "b": "3,859"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2476}, {"k": "base10", "a": 2476, "b": 3859, "op": "+"}],
    ],
    "prereq": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[2, 5, "P"]]}, {"k": "gridmap", "cols": 6, "rows": 6, "start": [0, 0], "goal": [2, 5], "mode": "arrows", "coords": True}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 4}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}, {"k": "pvchart", "digits": "20", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 15, "to": 35}, {"k": "pvchart", "digits": "32", "cols": ["T", "O"]}],
    ],
    "ido": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[2, 8, ""]]}, {"k": "numberline", "from": 0, "to": 16, "step": 4, "marks": [8]}],
        [{"k": "linegraph", "xs": [2, 3], "ys": [8, 8]}, {"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[2, 8, ""], [3, 8, ""]]}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[2, 3], [8, 8]]}],
    ],
    "wedo": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[3, 9, ""]]}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [9]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[1, 40, ""]]}, {"k": "numberline", "from": 0, "to": 45, "step": 5, "marks": [40]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[3, 30, ""]]}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "marks": [30]}],
        [{"k": "linegraph", "xs": [1, 2, 3, 4, 5], "ys": [8, 6, 7, 9, 5]}, {"k": "coordgrid", "xmax": 6, "ymax": 10, "points": [[1, 8, ""], [2, 6, ""], [3, 7, ""], [4, 9, ""], [5, 5, ""]], "plot": True}, {"k": "datatable", "cols": ["Day", "Distance (km)"], "data": [[1, 8], [2, 6], [3, 7], [4, 9], [5, 5]]}],
    ],
    "youdo": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[1, 4, ""]]}, {"k": "numberline", "from": 0, "to": 16, "step": 4, "marks": [4]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[5, 14, ""]]}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [14]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 30, ""]]}, {"k": "numberline", "from": 0, "to": 32, "step": 5, "marks": [30]}],
        [{"k": "linegraph", "xs": [1, 4], "ys": [4, 12]}, {"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[1, 4, ""], [4, 12, ""]]}, {"k": "numberline", "from": 0, "to": 14, "jumps": [[4, 12, "+ 8"]]}],
        [{"k": "linegraph", "xs": [2, 3], "ys": [30, 30]}, {"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[2, 30, ""], [3, 30, ""]]}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[2, 3], [30, 30]]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 11, ""]]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "marks": [11]}],
        [{"k": "linegraph", "xs": [1, 2, 3, 4, 5], "ys": [20, 24, 30, 32, 28]}, {"k": "coordgrid", "xmax": 5, "ymax": 35, "points": [[1, 20, ""], [2, 24, ""], [3, 30, ""], [4, 32, ""], [5, 28, ""]], "plot": True}, {"k": "datatable", "cols": ["Time", "Temp (°C)"], "data": [["8:00", 20], ["10:00", 24], ["12:00", 30], ["14:00", 32], ["16:00", 28]]}],
        [{"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[4, 12, ""]]}, {"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [12]}],
    ],
    "exit": [
        [{"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[5, 16, ""]]}, {"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [16]}],
        [{"k": "linegraph", "xs": [3, 3], "ys": [10, 25]}, {"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[3, 25, ""], [3, 10, ""]]}, {"k": "numberline", "from": 5, "to": 30, "jumps": [[10, 20, "+ 10"], [20, 25, "+ 5"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 77, "rows": 7}, {"k": "array", "rows": 11, "cols": 7}),
        ({"k": "pvchart", "digits": "180", "cols": ["H", "T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 180, "parts": [40, "?"], "answer": 140}),
        ({"k": "barchart", "cats": ["A", "B", "C"], "vals": [10, 20, 30], "showValues": True}, {"k": "datatable", "cols": ["A", "B", "C"], "rows": ["Number"], "data": [[10, 20, 30]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2476}, {"k": "column", "op": "+", "a": "2,476", "b": "3,859"}),
    ],
    "prereq": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[2, 5, "P"]]}, {"k": "gridmap", "cols": 6, "rows": 6, "start": [0, 0], "goal": [2, 5], "mode": "arrows", "coords": True}),
        ({"k": "sharemat", "total": 20, "groups": 5, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 5, "each": "?", "answer": 4}),
        ({"k": "base10", "a": 32, "b": 18, "op": "-"}, {"k": "numberline", "from": 15, "to": 35, "jumps": [[18, 20, "+ 2"], [20, 32, "+ 12"]]}),
    ],
    "ido": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[2, 8, ""]]}, {"k": "numberline", "from": 0, "to": 16, "step": 4, "marks": [8]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[2, 8, ""], [3, 8, ""]]}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[2, 3], [8, 8]]}),
    ],
    "wedo": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[3, 9, ""]]}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "marks": [9]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[1, 40, ""]]}, {"k": "numberline", "from": 0, "to": 45, "step": 5, "marks": [40]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[3, 30, ""]]}, {"k": "numberline", "from": 0, "to": 35, "step": 5, "marks": [30]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 10, "points": [[1, 8, ""], [2, 6, ""], [3, 7, ""], [4, 9, ""], [5, 5, ""]], "plot": True}, {"k": "datatable", "cols": ["Day", "Distance (km)"], "data": [[1, 8], [2, 6], [3, 7], [4, 9], [5, 5]]}),
    ],
    "youdo": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[1, 4, ""]]}, {"k": "numberline", "from": 0, "to": 16, "step": 4, "marks": [4]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 16, "points": [[5, 14, ""]]}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "marks": [14]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 30, ""]]}, {"k": "numberline", "from": 0, "to": 32, "step": 5, "marks": [30]}),
        ({"k": "convert", "pair": "m-cm", "rows": [1, 2, 3, 4]}, {"k": "numberline", "from": 0, "to": 14, "jumps": [[4, 12, "+ 8"]]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 50, "points": [[2, 30, ""], [3, 30, ""]]}, {"k": "datatable", "cols": ["1", "2"], "rows": ["x", "y"], "data": [[2, 3], [30, 30]]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[4, 11, ""]]}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "marks": [11]}),
        ({"k": "coordgrid", "xmax": 5, "ymax": 35, "points": [[1, 20, ""], [2, 24, ""], [3, 30, ""], [4, 32, ""], [5, 28, ""]], "plot": True}, {"k": "datatable", "cols": ["Time", "Temp (°C)"], "data": [["8:00", 20], ["10:00", 24], ["12:00", 30], ["14:00", 32], ["16:00", 28]]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[4, 12, ""]]}, {"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [12]}),
    ],
    "exit": [
        ({"k": "coordgrid", "xmax": 6, "ymax": 20, "points": [[5, 16, ""]]}, {"k": "numberline", "from": 0, "to": 20, "step": 4, "marks": [16]}),
        ({"k": "coordgrid", "xmax": 6, "ymax": 40, "points": [[3, 25, ""], [3, 10, ""]]}, {"k": "numberline", "from": 5, "to": 30, "jumps": [[10, 20, "+ 10"], [20, 25, "+ 5"]]}),
    ],
})
