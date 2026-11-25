"""G4 · Draw line graphs. Support block lesson (G4 W30).
Sources: WRM Y5 Spring Block 5 (Statistics) Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). A line graph shows how an amount changes, most often over time: time
goes across, the amount goes up; choose a scale from the smallest and biggest values; plot each pair (across, then
up); join the points with a ruler. CCSS test type added (5.G.A.2, Geometry test): graph real-world table data on a
grid and give the graph axis titles. Test formats: multiple choice, True / False, explain why, multi-step on grid
paper. Interpreting graphs is the next step. Pictures are our own. Year build yb61."""
from lessons import lines
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, mc, pick)
from defs._yb13 import sized
from defs._g5_coordinates import vstack, hstack
from defs._yb61_a import lgraph, htable, qgrid, LINE1, LINE2

G = lambda s, k=7: uniq(sized(W(s), k))
P = lambda s: uniq(s)
GR = lambda c=10, r=10: {"k": "grid", "cols": c, "rows": r}
RU = {"k": "ruler", "unit": "cm", "length": 15}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

WK = [str(i) for i in range(1, 9)]
HORSE = [45, 55, 70, 80, 95, 100, 100, 120]
BT = ["8 am", "10 am", "12 pm", "2 pm", "4 pm", "6 pm"]
BIS = [57, 51, 34, 20, 11, 8]


def tg(rows, graph, k=10):
    """a data table over the graph to draw on, as one picture."""
    (la, va), (lb, vb) = rows
    n = len(va)
    t = htable([(la, [lb])] + [(str(a), [str(b)]) for a, b in zip(va, vb)], fs=26, rh=min(50, 400 // (n + 1)),
               lw=max(len(la) * 15 + 26, 70), cw=max(len(lb) * 14 + 24, 70))
    return G(hstack(t, graph, gap=30), k)


WARM4 = [
    calc("31 + 79 =", "110", "Add", "fluency"),
    Wm(big("3 km = {B} m"), "3,000", "3 km = ___ m", "Measure", "last week"),
    calc("180° − 125° =", "55°", "Angles", "last month"),
    Wm(f'Round 73,499 to the nearest 10,000.{big("{B}")}', "70,000", "Round 73,499 to the nearest 10,000.", "Number", "last term"),
]

L = dict(
    id="G4_Draw_line_graphs", warm_h=30, check_h=46,
    tools=["grid", "ruler", "numberline", "coordgrid"],
    grade="Grade 4",
    title="Draw line graphs",
    ican="I can draw a line graph from a table.",
    ccss="5.G.A.2",
    wrm="WRM Year 5 · Spring Block 5 · Step 1",
    prereq=[
        dict(q="Count in 5s." + fr("0, 5, 10, 15, {B}, {B}"), a="20, 25", slide="Count in 5s: 0, 5, 10, 15, ___, ___"),
        dict(q=f'Plot the point (3, 4).{vis(G(qgrid(0, 6, 0, 6, cell=34), 6))}', a="3 across, 4 up.", slide="Plot (3, 4): 3 across, 4 up."),
        dict(q=f'Find the biscuits at 10 am.{vis(P(htable([("Time", BT[:4]), ("Biscuits", BIS[:4])], fs=24, rh=46)))}{big("{B}")}', a="51",
             slide="How many biscuits at 10 am?"),
    ],
    intro=dict(
        vocab=[("axis", "the number line across or up the side of a graph"), ("scale", "the jump between the numbers on an axis"),
               ("line graph", "points joined by lines to show how something changes")],
        svg=P(lgraph(BT, 60, 10, [(BIS, LINE1, "")], "time", "biscuits", w=560, h=320, minor=2)),
        rule="Time goes across. The amount goes up. Plot each pair: across, then up. Join the points with a ruler.",
        stem="The horizontal axis shows ___. The vertical axis shows ___. The scale goes up in ___s.",
    ),
    ido=[
        dict(wide=True, prompt="Plot the horse's mass for each week. Join the points. 2 points are done.",
             svg=tg([("Week", WK), ("Mass (kg)", HORSE)], lgraph(["0"] + WK, 120, 10, [([None] + HORSE, LINE1, "")], "week", "mass (kg)",
                                                                 show=3, w=640, h=380, ylab_every=2)),
             work="", a="Points (1, 45), (2, 55), (3, 70), (4, 80), (5, 95), (6, 100), (7, 100), (8, 120), joined with a ruler."),
        dict(prompt="The data is 20, 45, 60 and 90. Circle the best scale for the vertical axis.", svg=None,
             work=mc(["1s", "10s", "100s"]), a="b) 10s: 0 to 90 fits in 10 jumps."),
    ],
    wedo=[
        dict(wide=True, prompt="1. Graph the data. 2. Write a title on each axis.",
             svg=tg([("Day", ["1", "2", "3", "4", "5"]), ("Distance (km)", ["8", "6", "7", "9", "5"])],
                    lgraph(["0", "1", "2", "3", "4", "5"], 10, 1, [], "", "", w=600, h=360)),
             work="", a="Points (1, 8), (2, 6), (3, 7), (4, 9), (5, 5) joined. Titles: day (across), distance in km (up)."),
        dict(prompt="The data is 15, 35, 50 and 75. Circle the best scale.", svg=None,
             work=mc(["1s", "10s", "100s", "1,000s"]), a="b) 10s"),
        dict(prompt="Tiny plots 51 on the 50 line. Is Tiny right? Explain.",
             svg=P(lgraph(["0", "1", "2", "3"], 60, 10, [([None, 51], LINE2, "")], "", "", w=420, h=330, fs=28, dashed=False)),
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + lines(1), a="No. 51 is a little above the 50 line."),
        dict(prompt="Circle True or False for each one.", svg=None,
             work=tf_rows("Time goes on the vertical axis.", "A scale always goes up in 1s.", "Join the points with a ruler."),
             a="False. False. True."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Plot the plant's height for each week. Join the points. The first point is done.",
             svg=tg([("Week", ["0", "1", "2", "3", "4", "5"]), ("Height (cm)", ["2", "4", "7", "9", "12", "14"])],
                    lgraph(["0", "1", "2", "3", "4", "5"], 16, 2, [([2, 4, 7, 9, 12, 14], LINE1, "")], "week", "height (cm)", show=1, w=600, h=360)),
             work="", a="Points (0, 2), (1, 4), (2, 7), (3, 9), (4, 12), (5, 14) joined."),
        dict(stars=1, prompt="Time goes on which axis? Circle one.", svg=None, work=mc(["horizontal (across)", "vertical (up)"]),
             a="a) horizontal"),
        dict(stars=1, prompt="Complete the scale.", svg=None, work=big("0, 20, 40, {B}, {B}, 100"), a="60, 80"),
        dict(stars=2, wide=True, prompt="Draw a line graph of the temperature.",
             svg=tg([("Time", BT), ("Temperature (°C)", ["24", "27", "30", "33", "35", "34"])],
                    lgraph(BT, 36, 2, [], "time", "temperature (°C)", ymin=20, w=600, h=360)),
             work="", a="Points 24, 27, 30, 33, 35, 34 plotted above each time and joined."),
        dict(stars=2, prompt="The data is 200, 450, 700 and 900. Circle the best scale.", svg=None, work=mc(["1s", "10s", "100s"]),
             a="c) 100s"),
        dict(stars=2, prompt="Ali's scale is 0, 10, 20, 40, 50. Explain the mistake.", svg=None,
             work=fr("Ali missed {B}.") + lines(1), a="Ali missed 30. The jumps must all be the same: 10s."),
        dict(stars=3, wide=True, prompt="1. Number the vertical axis in 5s. 2. Write the axis titles. 3. Graph the water in the tank.",
             svg=tg([("Hour", ["0", "1", "2", "3", "4", "5"]), ("Water (liters)", ["50", "45", "35", "30", "20", "10"])],
                    lgraph(["0", "1", "2", "3", "4", "5"], 50, 5, [], "", "", w=600, h=360, ynums=False)),
             work="", a="Vertical axis 0, 5, 10 ... 50. Titles: hour, water (liters). Points joined, going down."),
        dict(stars=3, work=True, multistep=True,
             prompt="A tank has 50 liters. 10 liters leak out each hour. 1. Find the water at hours 1, 2 and 3. 2. When is the tank empty?",
             a="Hour 1: 40, hour 2: 30, hour 3: 20 liters. 50 ÷ 10 = 5, so it is empty at hour 5."),
    ],
    exit=[
        dict(wide=True, prompt="The data is 30, 55, 70 and 100. Circle the best scale.", work=mc(["1s", "10s", "100s"]), a="b) 10s"),
        dict(wide=True, prompt="Plot the points. Join them with a ruler.",
             svg=G(hstack(htable([("Hour", ["Cars"]), ("1", ["3"]), ("2", ["5"]), ("3", ["4"]), ("4", ["8"])], fs=28, rh=50, lw=90, cw=80),
                          lgraph(["0", "1", "2", "3", "4"], 10, 1, [], "hour", "cars", w=520, h=300), gap=30), 6),
             work="", a="Points (1, 3), (2, 5), (3, 4), (4, 8) joined."),
    ],
)
L["student_intro"] = "In this lesson we will draw line graphs from tables."

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 5 · Step 1 · Draw line graphs"
L["guide_url"] = "https://drive.google.com/file/d/1m2CUmJfnaBwpkscB0dkWYGRPPQcmW3E-/view"
L["guide"] = guide(
    one="A line graph plots each pair from a table as a point, then joins the points: “The horizontal axis shows ___, the vertical axis shows ___, and the scale goes up in ___s.”",
    dnm="Time goes across, the amount goes up. Choose the scale from the biggest value. Plot one pair at a time: across, then up. Join with a ruler.",
    model="A table above a grid: point to one column, trace across to the time, up to the amount, mark the point.",
    avoid="Answering questions about the graph (next step). Unequal jumps on a scale. Joining points freehand.",
    strands=["add (fluency)", "measure (last week)", "angles (last month)", "rounding (last term)"],
    checks=["Count in 5s.", "Plot a point: across, then up.", "Read a value from a table."],
    gate="if plotting (across, then up) is not secure, plot single points on a grid first (the TA pre-teach).",
    vocab=[("axis", "the number line across or up the side of a graph"), ("scale", "the jump between the numbers on an axis"),
           ("line graph", "points joined by lines to show how something changes")],
    words=["“What goes across? What goes up?”", "“What is the biggest value? What scale fits?”", "“Go across to the time, then up to the amount.”",
           "“What is each line worth?”", "“Join the points with a ruler.”"],
    routine="Read 1 column of the table. Find the time on the horizontal axis. Go up to the amount. Mark the point. Next column. Join with a ruler.",
    route=["Read the table: what goes across, what goes up.", "Look at the biggest value; choose the scale.", "Plot 1 pair: across, then up.",
           "Plot every pair, one at a time.", "Join the points with a ruler.", "Write the axis titles."],
    ido_watch=["<b>Plots between lines wrongly:</b> “What is each line worth? 45 is halfway between 40 and 50.”",
               "<b>Puts the amount across:</b> “Time goes across. The amount goes up.”"],
    talk="Partner A reads a column: “Week 3, 70 kilograms.” Partner B traces across, then up, and marks it. Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “Is 51 on the 50 line or just above it?”", "<b>No axis titles:</b> “What does this axis show? Write it.”",
                "<b>Picks 1s:</b> “How many jumps of 1 to get to 75? Too many.”"],
    stuck="Cover the table except 1 column. Plot that point only. Then the next.",
    indep="Check every student's first ★ graph within 2 minutes. A ruler for every student. Read each question aloud.",
    skip="Protect: plot pairs and join with a ruler; choose a scale. Leave the ★★★ problems until plotting is secure.",
    exits=["Data 30 to 100: chooses a 10s scale.", "Plots 4 pairs and joins them with a ruler."],
    show="Show Tiny's 51 point. “Where does 51 go? How do you know?” (Just above the 50 line: 1 more than 50.)",
    stems="“The horizontal axis shows ___.” “The vertical axis shows ___.” “The scale goes up in ___s.” “Week ___, ___ kilograms.”",
    support="Rulers, the grid tool, a number line for counting the scale, a card to cover the table.",
)
finish_warm(L, WARM4, "A number line for boxes 1 and 3; a km ruler picture for box 2; a place value chart for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: axis, scale and line graph.",
                      point="Each point on a line graph is one pair from the table: a time and an amount. Joining the points shows how the amount changes.",
                      ell="Trace across with a finger: “horizontal axis.” Trace up: “vertical axis.” Count the jumps: “scale.” Students copy and echo.",
                      student="“The horizontal axis shows time. The vertical axis shows biscuits. The scale goes up in 10s.” Choral, partner, alone.",
                      tier2="Use the table: cover all but 1 column. Find that time across, go up to the amount, put a counter on it.",
                      watch="Mixing up the axes. Response: “Time goes across. The amount goes up.”")

attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "Equal jumps of 5: 15 + 5 = 20, 20 + 5 = 25. A scale on a graph counts like this.", ["Say the count.", "Add 5 each time."],
          "Frame: “0, 5, 10, 15, 20, 25.”", "Jump on a number line.", "Writing 16. Response: “Each jump is 5.”", tools=[NL(0, 30, 5)]),
        N("In this problem we plot a point.", "(3, 4) means 3 across, then 4 up: every point on a line graph is plotted this way.", ["Start at 0.", "Go 3 across.", "Go 4 up. Mark it."],
          "Frame: “3 across, 4 up.”", "Use a finger on the grid.", "Going up first. Response: “Across first, then up.”",
          tools=[{"k": "coordgrid", "xmax": 6, "ymax": 6, "points": [[3, 4, "A"]], "plot": True}]),
        N("In this problem we read a table.", "Find 10 am in the top row, then read down: 51.", ["Find 10 am.", "Read the number under it."],
          "Frame: “At 10 am there are 51 biscuits.”", "Point and slide down.", "Reading 57. Response: “Slide down from 10 am.”",
          stuck="Gate: if plotting a point is not secure, plot single points first."),
    ],
    "ido": [
        N("In this problem we plot a table.", "Each column of the table is one point: week across, mass up. 45 is halfway between 40 and 50.",
          ["Read week 3: 70 kg.", "Find 3 across.", "Go up to 70. Mark it.", "Repeat for each week.", "Join with a ruler."],
          "Frame: “Week ___, ___ kilograms.”", "Cover the other columns.", "Putting 45 on 40. Response: “What is each line worth?”",
          say="“Go across to the week, then up to the mass.”", tools=[GR(8, 12), RU]),
        N("In this problem we choose a scale.", "90 is the biggest. Jumps of 10 reach 90 in 9 jumps: it fits. 1s is too many; 100s is too big.",
          ["Find the biggest value: 90.", "Try 10s: 0, 10 ... 90.", "It fits."], "Frame: “The scale goes up in 10s because ___.”",
          "Count in 10s on a number line.", "Choosing 1s. Response: “How many jumps of 1 to 90?”", say="“What is the biggest value? What scale fits?”",
          tools=[NL(0, 100, 10)]),
    ],
    "wedo": [
        N("In this problem we graph data and add titles.", "Each day is one point. The titles tell what each axis shows: day across, distance up.",
          ["Plot day 1: 8.", "Plot each day.", "Join with a ruler.", "Write “day” and “distance (km)”."],
          "Frame: “The horizontal axis shows day.”", "Plot 1 point at a time.", "No titles. Response: “What does this axis show?”", tools=[GR(5, 10), RU]),
        N("In this problem we choose a scale.", "75 is the biggest: 10s fit (0 to 80). 1s is too many jumps; 100s and 1,000s are too big.",
          ["Find the biggest: 75.", "Try 10s.", "Circle it."], "Frame: “The scale goes up in 10s.”", "Count in 10s.",
          "Choosing 100s. Response: “Where would 15 go?”", tools=[NL(0, 80, 10)]),
        N("In this problem we check Tiny's point.", "Each line is worth 10, so 51 is just above the 50 line, not on it.", ["Find the 50 line.", "51 is 1 more.", "Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Point to 50 and 60.", "Agreeing with Tiny. Response: “Is 51 the same as 50?”", tools=[NL(50, 60, 1)]),
        N("In this problem we check 3 sentences.", "Time goes across; scales can go up in 2s, 5s, 10s; we join with a ruler.", ["Read 1 sentence.", "Look at a graph.", "Circle True or False."],
          "Teach True = right, False = not right.", "Point to a graph for each.", "Calling sentence 2 true. Response: “Look at the biscuits graph: 10s.”"),
    ],
    "youdo": [
        N("In this problem we plot a table.", "★ Week across, height up. The scale goes up in 2s, so 7 is halfway between 6 and 8.", ["Read 1 column.", "Across, then up. Mark it.", "Join with a ruler."],
          "Frame: “Week ___, ___ centimeters.”", "Cover the other columns.", "Putting 7 on 6. Response: “The scale is 2s: 7 is between 6 and 8.”",
          tell="“Check the scale: it goes up in 2s.”", tools=[GR(5, 8), RU]),
        N("In this problem we choose the axis.", "★ Time goes across: horizontal.", ["Trace across.", "Circle it."], "Frame: “Time goes across.”",
          "Trace with a finger.", "Circling vertical. Response: “Which way is across?”", tell="“Across is horizontal.”"),
        N("In this problem we complete a scale.", "★ Equal jumps of 20: 40 + 20 = 60, 60 + 20 = 80.", ["Find the jump: 20.", "Add 20.", "Add 20 again."],
          "Frame: “The scale goes up in 20s.”", "Jump on a number line.", "Writing 50. Response: “What is the jump?”", tell="“Every jump is the same.”", tools=[NL(0, 100, 20)]),
        N("In this problem we draw a line graph.", "★★ The scale starts at 20, not 0, because every value is above 20. Each line is 2 degrees.", ["Read 1 column.", "Plot each point.", "Join with a ruler."],
          "Frame: “At ___, it is ___ degrees.”", "Plot 1 point at a time.", "Starting at 0. Response: “Look at the first number on the axis.”",
          tell="“The axis starts at 20.”", tools=[GR(6, 8), RU]),
        N("In this problem we choose a scale.", "★★ 900 is the biggest: 100s fit.", ["Find the biggest.", "Try each scale.", "Circle it."],
          "Frame: “The scale goes up in 100s.”", "Count in 100s.", "Choosing 10s. Response: “How many jumps of 10 to 900?”", tell="“Look at the biggest number.”",
          tools=[NL(0, 1000, 100)]),
        N("In this problem we explain a mistake.", "★★ The jumps must be equal: 20 to 40 skips 30.", ["Find the jump: 10.", "Check each jump.", "Write what is missing."],
          "Frame: “Ali missed ___.”", "Count in 10s.", "Saying it is right. Response: “Count in 10s: 0, 10, 20 ...”", tell="“Every jump is the same size.”",
          tools=[NL(0, 50, 10)]),
        N("In this problem we build a whole graph.", "★★★ Number the axis in 5s first, then titles, then plot and join.", ["Write 0, 5, 10 ... 50 up the side.", "Write the axis titles.", "Plot each hour.", "Join with a ruler."],
          "Frame: “The vertical axis shows water.”", "Do 1 step at a time.", "Uneven numbers. Response: “Each line is worth 5.”",
          tell="“Step 1: numbers. Step 2: titles. Step 3: points.”", reveals="Builds a graph from nothing. Skip if overloaded.", tools=[GR(5, 10), RU]),
        N("In this problem we solve a 2-step problem.", "★★★ Take 10 each hour: 40, 30, 20. 50 ÷ 10 = 5 hours to empty.", ["Take 10 for each hour.", "Keep going to 0.", "Count the hours."],
          "Frame: “The tank is empty at hour ___.”", "Count back in 10s.", "Saying hour 4. Response: “Keep taking 10 until 0.”",
          tell="“Step 1: the table. Step 2: when it is 0.”", reveals="Makes the data for a graph. Skip if overloaded.", tools=[NL(0, 50, 10)]),
    ],
    "exit": [
        N("In this problem we choose a scale.", "10s.", ["Find the biggest."], "Read the question aloud.", "Read aloud.",
          "Choosing 1s or 100s. Note it; reteach.", reveals="Chooses a scale from the data."),
        N("In this problem we plot and join.", "(1, 3), (2, 5), (3, 4), (4, 8).", ["Across, then up."], "Read the question aloud.", "Read aloud.",
          "Plotting up first. Note it for tomorrow.", reveals="Plots pairs and joins them."),
    ],
})
big_boxes(L)
finish(L)
