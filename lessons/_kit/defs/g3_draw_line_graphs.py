"""G3 · Draw line graphs. Support block lesson (G3 W36).
Sources: WRM Y4 Summer Block 5 (Statistics) Step 4 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Draw a line graph: find the greatest value in the table, choose a scale that reaches it
and goes up in equal jumps, put time across and the amount up, plot each pair (across to the time, up to the value,
mark a cross), join the points with straight ruler lines, then read values back (a flat line means no change).
Pictures are our own (tables over blank graphs). Test formats: 3 and 4-option multiple choice, True / False, Explain why,
a multi-step problem with a work grid. Year build yb69."""
from defs._yb69 import (N, attach, finish_warm, guide, gd, fr, frs, big, calc, Wm, vis, sf, lines, yes_no, mc, tf_rows,
                        choices, big_boxes, finish, MS, pick, W)
from defs._yb13 import sized
from defs._yb54 import uniq
from defs._yb61_a import lgraph, htable, LINE1, LINE2
from defs._g5_coordinates import hstack, vstack

G = lambda s, k=4.2: uniq(sized(W(s), k))
P = lambda s: uniq(s)
GR = lambda c=10, r=10: {"k": "grid", "cols": c, "rows": r}
RU = {"k": "ruler", "unit": "cm", "length": 15}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

HR = ["0", "1", "2", "3", "4", "5", "6"]
DIST = [0, 10, 20, 30, 30, 50, 70]


def tg(la, xs, lb, ys, graph, k=6):
    """a data table beside the graph to draw on, as one picture (table on the left, one row per pair)."""
    n = len(xs)
    t = htable([(la, [lb])] + [(str(x), [str(y)]) for x, y in zip(xs, ys)], fs=28, rh=min(52, 400 // (n + 1)),
               lw=max(len(la) * 15 + 26, 70), cw=max(len(lb) * 14 + 24, 70))
    return G(hstack(t, graph, gap=30), k)


def blank(xs, ymax, step, xt="", yt="", ynums=True, w=600, h=380, minor=1):
    return lgraph(xs, ymax, step, [], xt, yt, w=w, h=h, fs=28, ynums=ynums, minor=minor, dashed=False)


WARM4 = [
    calc("7 × 3 =", "21", "Multiply facts", "fluency"),
    Wm(big("1 hour = {B} minutes"), "60", "1 hour = ___ minutes", "Time", "last week"),
    calc("50 dh + 30 dh =", "80 dh", "Money", "last month"),
    calc("618 − 245 =", "373", "Subtract", "last term"),
]

L = dict(
    id="G3_Draw_line_graphs", warm_h=40, check_h=46,
    tools=["grid", "ruler", "numberline"],
    grade="Grade 3",
    title="Draw line graphs",
    ican="I can draw a line graph from a table.",
    ccss="",
    wrm="WRM Year 4 · Summer Block 5 · Step 4",
    prereq=[
        dict(q=big("10, 20, {B}, 40"), a="30", slide="Count in 10s: 10, 20, ___, 40"),
        dict(q=big("0, 5, 10, {B}"), a="15", slide="Count in 5s: 0, 5, 10, ___"),
        dict(q='<p class="big">100 ÷ 2 =</p>', a="50", slide="100 ÷ 2 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("scale", "the numbers along the side of a graph"), ("axis", "the number line across or up the side of a graph"),
               ("plot", "mark a point: across, then up")],
        svg=P(lgraph(HR, 70, 10, [(DIST, LINE1, "")], "hour", "distance (km)", w=560, h=360, fs=26, dashed=False)),
        rule="Find the greatest number. Choose a scale that reaches it. Plot each pair: across, then up. Join with a ruler.",
        stem="The scale goes up in ___s. I plot ___ at ___. I join the points.",
    ),
    ido=[
        dict(prompt="The greatest distance is 70 km. Circle the best scale.", svg=None, work=mc(["1s", "10s", "100s"]),
             a="b) 10s: 0 to 70 in 7 jumps."),
        dict(wide=True, prompt="Plot the cyclist's distance for each hour. Join the points. 3 points are done.",
             svg=tg("Hour", HR, "km", DIST, lgraph(HR, 70, 10, [(DIST, LINE1, "")], "hour", "distance (km)", show=3, w=600, h=380, fs=28, dashed=False)),
             work="", a="Points (0, 0), (1, 10), (2, 20), (3, 30), (4, 30), (5, 50), (6, 70) joined with a ruler."),
    ],
    wedo=[
        dict(prompt="Rania's scale stops at 8. The data goes up to 70. Complete a scale in 10s.", svg=None,
             work=big("30, {B}, 50, {B}, 70"), a="40, 60"),
        dict(wide=True, prompt="Plot the temperature for each hour. Join the points.",
             svg=tg("Hour", ["1", "2", "3", "4", "5"], "°C", [20, 25, 30, 35, 30], blank(["0", "1", "2", "3", "4", "5"], 40, 10, "hour", "temperature (°C)", minor=2)),
             work="", a="Points (1, 20), (2, 25), (3, 30), (4, 35), (5, 30) joined."),
        dict(prompt="The data is 2, 6, 8 and 12. Circle the best scale.", svg=None, work=mc(["1s", "2s", "10s", "100s"]), a="b) 2s"),
        dict(prompt="The cyclist's line is flat from hour 3 to hour 4. What did the cyclist do? Circle it.", svg=None,
             work=mc(["stopped", "went faster", "went back"]), a="a) stopped (30 km both hours)."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the scale.", svg=None, work=big("0, 5, 10, {B}, {B}, 25"), a="15, 20"),
        dict(stars=1, wide=True, prompt="Plot the plant's height for each day. Join the points. The first point is done.",
             svg=tg("Day", ["0", "1", "2", "3", "4"], "cm", [2, 4, 6, 8, 10],
                    lgraph(["0", "1", "2", "3", "4"], 12, 2, [([2, 4, 6, 8, 10], LINE1, "")], "day", "height (cm)", show=1, w=600, h=380, fs=28, dashed=False)),
             work="", a="Points (0, 2), (1, 4), (2, 6), (3, 8), (4, 10) joined."),
        dict(stars=1, prompt="Time goes on which axis? Circle it.", svg=None, work=mc(["across", "up"]), a="a) across (the horizontal axis)"),
        dict(stars=2, prompt="The data is 100, 300, 400 and 500. Circle the best scale.", svg=None, work=mc(["1s", "10s", "100s"]), a="c) 100s"),
        dict(stars=2, prompt="Ali's scale is 0, 2, 4, 8, 10. Explain the mistake.", svg=None, work=fr("Ali missed {B}.") + lines(1),
             a="Ali missed 6. The jumps must all be the same: 2s."),
        dict(stars=2, prompt="Circle True or False for each one.", wide=True,
             work=tf_rows("Time goes on the horizontal axis.", "Join the points with a ruler.", "A scale can go 0, 5, 10, 20."), a="True. True. False."),
        dict(stars=3, wide=True, prompt="1. Write the scale in 5s. 2. Plot the water in the tank. 3. Join the points.",
             svg=tg("Hour", ["0", "1", "2", "3", "4"], "liters", [25, 20, 15, 10, 5], blank(["0", "1", "2", "3", "4"], 25, 5, "hour", "water (liters)", ynums=False)),
             work="", a="Scale 0, 5, 10, 15, 20, 25. Points (0, 25), (1, 20), (2, 15), (3, 10), (4, 5) joined, going down."),
        MS(stars=3, prompt="A shop sells 10 cakes each hour. 1. How many cakes after 3 hours? 2. How many after 5 hours?",
           work=fr("{B} cakes after 3 hours") + fr("{B} cakes after 5 hours"), a="10 + 10 + 10 = 30 cakes. 5 × 10 = 50 cakes."),
    ],
    exit=[
        dict(wide=True, prompt="The data is 10, 30, 50 and 60. Circle the best scale.", work=mc(["1s", "10s", "100s"]), a="b) 10s"),
        dict(wide=True, prompt="Plot the points. Join them with a ruler.",
             svg=tg("Hour", ["1", "2", "3", "4"], "cars", [3, 5, 4, 8], blank(["0", "1", "2", "3", "4"], 10, 1, "hour", "cars"), k=4.4),
             work="", a="Points (1, 3), (2, 5), (3, 4), (4, 8) joined."),
    ],
)
L["student_intro"] = "In this lesson we will draw line graphs from tables."
finish_warm(L, WARM4, "Multiplication chart for box 1; a clock for box 2; coins for box 3; a place value chart for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 4 · Draw line graphs"
L["guide_url"] = "https://drive.google.com/file/d/1UugogWiU2cZ2M50sN35b5_McHiMiDI5M/view"
L["guide"] = guide(
    one="Draw a line graph by choosing a scale that fits the data, plotting each pair from the table and joining the points with a ruler: “The scale goes up in ___s. I plot ___ at ___. I join the points.”",
    dnm="read the greatest value first, then choose a scale that reaches it with equal jumps. Plot across, then up. Join neighbor points with straight ruler lines, not a curve.",
    model="A table above a grid: point to one column, go across to the time, up to the value, mark a cross; then join with a ruler.",
    avoid="Joining freehand curves. Plotting before checking the scale. Scales with uneven jumps.",
    strands=["multiply facts (fluency)", "time (last week)", "money (last month)", "subtract (last term)"],
    checks=["Count in 10s.", "Count in 5s.", "100 ÷ 2 = 50."],
    gate="if reading a scale that goes up in 2s, 5s or 10s is not secure, read values off a 2s and a 10s scale first (instructional assistant pre-teach).",
    vocab=[("scale", "the numbers along the side"), ("axis", "the number line across or up the side"), ("plot", "mark a point: across, then up")],
    words=["“What is the greatest number? What scale reaches it?”", "“Same jump every line.”", "“Across to the time, then up to the value.”",
           "“Join the points with a ruler.”"],
    routine="Find the greatest value → choose the scale → label the axes → plot 1 pair at a time → join with a ruler → read it back.",
    route=["Find the greatest value in the table.", "Choose a scale that reaches it, with equal jumps.", "Time across, the amount up.",
           "Plot each pair: across, then up, mark a cross.", "Join neighbor points with a ruler.", "Read values back; a flat line means no change."],
    ido_watch=["<b>Plots between lines wrongly:</b> “What is each line worth?”", "<b>Joins with a curve:</b> “A ruler from one point to the next.”"],
    talk="A reads a column: “Hour 4, 30 km.” B goes across, then up, and marks it. Swap.",
    wedo_watch=["<b>Keeps Rania's scale:</b> “Can 70 fit on a scale that stops at 8?”", "<b>Picks 10s for 2, 6, 8, 12:</b> “Where would 6 go?”",
                "<b>Says the flat line means faster:</b> “Did the distance change? 30, then 30.”"],
    stuck="Cover the table except 1 column. Plot only that point. Then the next.",
    indep="Check every student's first ★ graph within 2 minutes. A ruler for every student. Read each question aloud.",
    skip="Protect: choose a scale; plot pairs and join with a ruler. Leave the tank and the cakes (★★★) until plotting is secure.",
    exits=["Data 10 to 60: chooses 10s.", "Plots 4 pairs and joins them with a ruler."],
    show="Show the flat part of the cyclist graph. “What happened here? How do you know?” (The distance stayed 30 km: the cyclist stopped.)",
    stems="“The scale goes up in ___s.” “I plot ___ at ___.” “I join the points with a ruler.” “The line is flat, so ___.”",
    support="Rulers, the grid tool, a number line to count the scale, a card to cover the table.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: scale, axis and plot.",
                      point="Each pair in the table is one point. Plot it across, then up. The scale must reach the greatest number with equal jumps.",
                      ell="Trace across: “axis.” Count the numbers up the side: “scale.” Mark a cross: “plot.” Students copy and echo.",
                      student="“The scale goes up in 10s. I plot 30 at hour 3. I join the points.” Choral, partner, alone.",
                      tier2="Cover the table except 1 column. Find the hour across, go up to the number, put a counter on it.",
                      watch="Choosing a scale that is too small. Response: “What is the greatest number? Does your scale reach it?”")

_NOTES = {
    "prereq": [
        N("In this problem we count in 10s.", "Each jump is 10: 20 + 10 = 30. A scale counts in equal jumps like this.", ["Find the jump: 10.", "20 + 10 = 30."],
          "Frame: “10, 20, 30, 40.”", "Jump on a number line.", "Writing 21. Response: “Each jump is 10.”", tools=[NL(0, 50, 10)]),
        N("In this problem we count in 5s.", "Each jump is 5: 10 + 5 = 15.", ["Find the jump: 5.", "10 + 5 = 15."], "Frame: “0, 5, 10, 15.”",
          "Jump on a number line.", "Writing 11. Response: “Each jump is 5.”", tools=[NL(0, 20, 5)]),
        N("In this problem we find half of 100.", "100 split into 2 equal parts is 50 in each: halfway on a scale from 0 to 100.", ["Think: 50 + 50 = 100.", "Write 50."],
          "Frame: “Half of 100 is 50.”", "Find halfway on a 0 to 100 number line.", "Writing 200. Response: “Divide means share: is it smaller?”",
          stuck="Gate: if reading a scale in 2s, 5s or 10s is not secure, read values off scales first.", tools=[NL(0, 100, 10)]),
    ],
    "ido": [
        N("In this problem we choose a scale.", "The greatest is 70. Jumps of 10 reach 70 in 7 jumps: it fits. 1s is too many jumps; 100s is too big.",
          ["Find the greatest: 70.", "Try 10s: 0, 10 ... 70.", "It fits: circle 10s."], "Frame: “The scale goes up in 10s because ___.”",
          "Count in 10s on a number line.", "Choosing 1s. Response: “How many jumps of 1 to 70?”", say="“What is the greatest number? What scale reaches it?”",
          tools=[NL(0, 70, 10)]),
        N("In this problem we plot a table.", "Each column of the table is one point: hour across, distance up. Hours 3 and 4 are both 30, so the line is flat there.",
          ["Read hour 3: 30 km.", "Go across to 3.", "Go up to 30. Mark it.", "Plot each hour.", "Join with a ruler."], "Frame: “I plot ___ at hour ___.”",
          "Cover the other columns.", "Going up first. Response: “Across first, then up.”", say="“Across to the time, then up to the value.”", tools=[GR(6, 7), RU]),
    ],
    "wedo": [
        N("In this problem we fix a scale.", "Rania's scale stops at 8, but the data goes to 70. A scale in 10s reaches 70 with equal jumps.",
          ["Find the jump: 10.", "Fill 40, then 60."], "Frame: “The scale goes up in 10s.”", "Count in 10s.", "Writing 45. Response: “Same jump every line.”",
          tools=[NL(0, 70, 10)]),
        N("In this problem we plot a table.", "Each hour is one point. 25 is halfway between 20 and 30, on the small line.", ["Plot hour 1: 20.", "Plot each hour.", "Join with a ruler."],
          "Frame: “I plot 25 at hour 2.”", "Plot 1 point at a time.", "Putting 25 on 20. Response: “What is the small line worth?”", tools=[GR(5, 8), RU]),
        N("In this problem we choose a scale.", "12 is the greatest and every number is even: 2s fit (0 to 12 in 6 jumps).", ["Find the greatest: 12.", "Try 2s.", "Circle it."],
          "Read each choice aloud.", "Count in 2s.", "Choosing 10s. Response: “Where would 6 go?”", tools=[NL(0, 12, 2)]),
        N("In this problem we read the graph back.", "Flat means the distance did not change: 30 km at hour 3 and hour 4. The cyclist stopped.", ["Find hours 3 and 4.", "Read both: 30, 30.", "Circle a."],
          "Read each choice aloud.", "Trace the flat part with a finger.", "Picking faster. Response: “Did the distance go up?”", tools=[RU]),
    ],
    "youdo": [
        N("In this problem we complete a scale.", "★ Equal jumps of 5: 10 + 5 = 15, 15 + 5 = 20.", ["Find the jump: 5.", "Add 5.", "Add 5 again."], "Frame: “The scale goes up in 5s.”",
          "Jump on a number line.", "Writing 11. Response: “What is the jump?”", tell="“Every jump is the same.”", tools=[NL(0, 25, 5)]),
        N("In this problem we plot a table.", "★ Day across, height up. The scale goes up in 2s.", ["Read 1 column.", "Across, then up. Mark it.", "Join with a ruler."],
          "Frame: “On day ___, it is ___ cm.”", "Cover the other columns.", "Going up first. Response: “Across first.”", tell="“Check the scale: it goes up in 2s.”",
          tools=[GR(4, 6), RU]),
        N("In this problem we choose the axis.", "★ Time goes across: horizontal.", ["Trace across.", "Circle it."], "Frame: “Time goes across.”", "Trace with a finger.",
          "Circling up. Response: “Which way is across?”", tell="“Across is horizontal.”", tools=[GR(6, 7)]),
        N("In this problem we choose a scale.", "★★ 500 is the greatest: 100s fit in 5 jumps.", ["Find the greatest.", "Try each scale.", "Circle it."],
          "Frame: “The scale goes up in 100s.”", "Count in 100s.", "Choosing 10s. Response: “How many jumps of 10 to 500?”", tell="“Look at the greatest number.”",
          tools=[NL(0, 500, 100)]),
        N("In this problem we explain a mistake.", "★★ The jumps must be equal: 4 to 8 skips 6.", ["Find the jump: 2.", "Check each jump.", "Write what is missing."],
          "Frame: “Ali missed ___.”", "Count in 2s.", "Saying it is right. Response: “Count in 2s: 0, 2, 4 ...”", tell="“Every jump is the same size.”", tools=[NL(0, 10, 2)]),
        N("In this problem we check 3 sentences.", "★★ Time goes across: true. Use a ruler: true. 0, 5, 10, 20 has a jump of 10: false.", ["Read 1 sentence.", "Think about a graph.", "Circle."],
          "Teach True = right, False = not right.", "Point to a graph for each.", "Calling line 3 true. Response: “Is every jump 5?”", tell="“Check the jumps in line 3.”", tools=[NL(0, 20, 5)]),
        N("In this problem we build a whole graph.", "★★★ Number the scale in 5s first, then plot each hour and join. The water goes down each hour.",
          ["Write 0, 5, 10 ... 25 up the side.", "Plot each hour.", "Join with a ruler."], "Frame: “The water goes down 5 liters each hour.”", "Do 1 step at a time.",
          "Uneven numbers. Response: “Each line is worth 5.”", tell="“Step 1: the scale. Step 2: the points. Step 3: join.”",
          reveals="Builds a graph from a table. Skip if overloaded.", tools=[GR(4, 5), RU]),
        N("In this problem we solve a 2-step problem.", "★★★ 10 cakes each hour: 10, 20, 30 after 3 hours; 5 × 10 = 50 after 5 hours. These pairs make a line graph.",
          ["1. Count in 10s for 3 hours.", "2. Count in 10s for 5 hours."], "Frame: “After ___ hours there are ___ cakes.”", "Make a table: hour and cakes.",
          "Writing 13 (10 + 3). Response: “10 each hour: count in 10s.”", tell="“Make a table first.”", reveals="Makes data for a graph. Skip if overloaded.",
          tools=[NL(0, 50, 10)]),
    ],
    "exit": [
        N("In this problem we choose a scale.", "10s.", ["Find the greatest: 60."], "Read it aloud.", "Read aloud.", "Choosing 1s or 100s. Note it; reteach.",
          reveals="Chooses a scale from the data.", tools=[NL(0, 60, 10)]),
        N("In this problem we plot and join.", "(1, 3), (2, 5), (3, 4), (4, 8).", ["Across, then up."], "Read it aloud.", "Read aloud.",
          "Plotting up first. Note it for tomorrow.", reveals="Plots pairs and joins them.", tools=[GR(4, 10), RU]),
    ],
}

# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
LG = lambda xs, ys, step, mx: GR(len(xs), mx // step)  # grid paper sized for this graph (no line graph tool yet)
COVER = "Cover the table with a card. Show 1 column at a time."
_SUP = {
    "prereq": [
        S(["Make 4 ten rods in a row.", "Count in 10s: 10, 20, 30, 40."], ["Draw a number line 0 to 40.", "Jump 10 each time."], "“Each jump is 10.”", "Count in 10s on fingers.", [NL(0, 40, 10)]),
        S(["Make cubes in towers of 5.", "Count in 5s: 5, 10, 15."], ["Draw a number line 0 to 20.", "Jump 5 each time."], "“Each jump is 5.”", "Count 5 fingers at a time.", [NL(0, 20, 5)]),
        S(["Take 10 ten rods (100).", "Share them into 2 equal groups: 5 rods each.", "5 tens is 50."], ["Draw a number line 0 to 100.", "Mark halfway: 50."],
          "“Half of 100 is 50. 50 + 50 = 100.”", "Halve 10 first: 5. So half of 100 is 50.", [NL(0, 100, 10), {"k": "barmodel", "mode": "share", "total": 100, "groups": 2, "each": "?", "answer": 50}]),
    ],
    "ido": [
        S(["Make a paper strip 0 to 70.", "Count in 1s: too many marks.", "Count in 10s: 7 jumps, it fits."], ["Draw 3 short scales: 1s, 10s, 100s.", "Which one reaches 70 with a few jumps?"],
          "“The scale must reach 70 with equal jumps. 10s fit.”", "Count the jumps for each scale.", [NL(0, 70, 10)]),
        S(["Put a counter on hour 3 on the bottom axis.", "Slide it up to 30.", "Mark a cross. Do each hour.", "Join with a ruler."],
          ["Draw an arrow across, then an arrow up, for each column.", "Mark the cross at the end."], "“Across to the time, then up to the value.”", COVER,
          [LG(HR, DIST, 10, 70), RU]),
    ],
    "wedo": [
        S(["Write 0 to 70 on cards in 10s.", "Lay them in order.", "Find the missing cards: 40, 60."], ["Draw a number line 0 to 70 in 10s.", "Write the missing numbers."],
          "“A scale goes up in equal jumps. 30, 40, 50, 60, 70.”", "Count in 10s aloud.", [NL(0, 70, 10)]),
        S(["Put a counter on hour 2.", "Slide it up to 25: halfway between 20 and 30.", "Mark it. Do each hour.", "Join with a ruler."],
          ["Draw the small line halfway between 20 and 30: 25.", "Plot each point."], "“25 is halfway between 20 and 30.”", COVER,
          [LG(["1", "2", "3", "4", "5"], [20, 25, 30, 35, 30], 5, 40), RU]),
        S(["Make a tower of 12 cubes.", "Count it in 2s: 6 jumps.", "Count it in 10s: 6 is lost between 0 and 10."], ["Draw a scale in 2s: 0, 2, 4 ... 12.", "Mark 2, 6, 8, 12 on it."],
          "“2s fit: every number is on a line.”", "Try each scale with the number 6.", [NL(0, 12, 2)]),
        S(["Walk 3 steps, stop, then walk again.", "The distance does not change while you stop."], ["Trace the flat part with a finger.", "Read 30 at hour 3 and 30 at hour 4."],
          "“Flat means no change. The cyclist stopped.”", "Act it out with a toy car on a ruler.", [LG(HR, DIST, 10, 70)]),
    ],
    "youdo": [
        S(["Make towers of 5 cubes.", "Count in 5s: 5, 10, 15, 20, 25."], ["Draw a number line 0 to 25.", "Jump 5 each time."], "“Every jump is 5.”", "Count in 5s on fingers.", [NL(0, 25, 5)]),
        S(["Put a counter on day 1.", "Slide it up to 4.", "Mark it. Do each day.", "Join with a ruler."], ["Draw an arrow across, then up, for each day."],
          "“The scale goes up in 2s. Across, then up.”", COVER, [LG(["0", "1", "2", "3", "4"], [2, 4, 6, 8, 10], 2, 12), RU]),
        S(["Hold a ruler flat: across.", "Hold it up: up.", "Time goes along the flat ruler."], ["Draw a graph frame.", "Write “time” along the bottom."],
          "“Time goes across, on the horizontal axis.”", "Point across the room: time goes this way.", [GR(6, 7)]),
        S(["Make a strip 0 to 500.", "Count in 100s: 5 jumps.", "Count in 10s: 50 jumps, too many."], ["Draw a scale in 100s: 0, 100 ... 500.", "Mark each number."],
          "“The greatest is 500. 100s reach it in 5 jumps.”", "Count the jumps for each scale.", [NL(0, 500, 100)]),
        S(["Write 0, 2, 4, 8, 10 on cards.", "Count in 2s and lay the cards.", "6 is missing."], ["Draw a number line in 2s.", "Circle the gap from 4 to 8."],
          "“Every jump must be the same. 4 to 8 is a jump of 4.”", "Count in 2s aloud.", [NL(0, 10, 2)]),
        S(["Hold a ruler across: time.", "Join 2 dots with a ruler.", "Lay cards 0, 5, 10, 20: the last jump is 10."], ["Draw each sentence as a small picture."],
          "“Check each sentence against a graph.”", "Do 1 sentence at a time.", [NL(0, 20, 5)]),
        S(["Write 0, 5, 10, 15, 20, 25 up the side.", "Put a counter on hour 0, slide up to 25.", "Plot each hour. Join with a ruler."],
          ["Draw the scale first.", "Then the points, then the line: it goes down."], "“Step 1: the scale. Step 2: the points. Step 3: join.”", COVER,
          [LG(["0", "1", "2", "3", "4"], [25, 20, 15, 10, 5], 5, 25), RU]),
        S(["Put 10 cubes in a cup for each hour.", "Count after 3 cups: 30.", "Count after 5 cups: 50."], ["Make a table: hour and cakes.", "Write 10, 20, 30, 40, 50."],
          "“10 cakes each hour: count in 10s.”", "Count in 10s on fingers.", [NL(0, 50, 10), {"k": "datatable", "cols": ["Hour", "Cakes"], "rows": ["", "", "", "", ""], "data": [[1, 10], [2, 20], [3, "?"], [4, 40], [5, "?"]], "answers": [30, 50]}]),
    ],
    "exit": [
        S(["Make a strip 0 to 60.", "Count in 10s: 6 jumps."], ["Draw a scale in 10s: 0 to 60."], "“Which scale reaches 60 with equal jumps?”", EX, [NL(0, 60, 10)]),
        S(["Put a counter on hour 1, slide up to 3.", "Plot each hour.", "Join with a ruler."], ["Draw an arrow across, then up, for each hour."], "“Across, then up.”", EX,
          [LG(["1", "2", "3", "4"], [3, 5, 4, 8], 1, 10), RU]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)
big_boxes(L)
finish(L)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply.", steps=["Read 7 × 3.", "Count in 3s 7 times.", "Write 21."], point="7 × 3 is 7 groups of 3.",
       ell="Frame: “7 × 3 = ___.”", tier2="Give a multiplication chart.", watch="Writing 10 (7 + 3). Response: “7 groups of 3.”",
       tools=[{"k": "multchart", "col": 3, "hit": [7, 3]}, {"k": "array", "rows": 7, "cols": 3, "showTotal": True}],
       support=S(["Make 7 groups of 3 cubes.", "Count in 3s: 3, 6 ... 21."], ["Draw 7 rows of 3 dots."], "“7 groups of 3 is 21.”", "Do 5 × 3 = 15, then 2 more 3s.",
                 [{"k": "equalgroups", "groups": 7, "each": 3, "total": 21}])),
    gd(intro="In this box we recall a time fact.", steps=["The minute hand goes all the way around.", "Count in 5s around the clock.", "Write 60."],
       point="1 hour is 60 minutes: the minute hand goes once around the clock.", ell="Frame: “1 hour = 60 minutes.”", tier2="Give a clock.",
       watch="Writing 100 or 12. Response: “Count the minutes around the clock in 5s.”", tools=[{"k": "clock", "time": "3:00", "to": "4:00"}],
       support=S(["Move the minute hand once around a clock.", "Count in 5s: 5, 10 ... 60."], ["Draw a clock.", "Write 5, 10, 15 ... 60 round it."],
                 "“Once around is 1 hour: 60 minutes.”", "Use a 1-minute sand timer: 60 seconds is 1 minute.", [{"k": "clock", "time": "3:00", "to": "4:00"}])),
    gd(intro="In this box we add money.", steps=["Add the tens: 50 + 30.", "Write 80 dh."], point="50 dh and 30 dh are 5 tens and 3 tens: 8 tens.",
       ell="Frame: “50 dh + 30 dh = ___ dh.”", tier2="Give play coins: 50 dh, 10 dh.", watch="Writing 8. Response: “5 tens and 3 tens is 8 tens: 80.”",
       tools=[{"k": "coins", "coins": [50, 10, 10, 10]}],
       support=S(["Put out a 50 dh coin and 3 10 dh coins.", "Count on: 50, 60, 70, 80."], ["Draw the coins.", "Count on in 10s."], "“5 tens + 3 tens = 8 tens.”", "Do 5 + 3 = 8 first.",
                 [{"k": "coins", "coins": [50, 10, 10, 10]}])),
    gd(intro="In this box we subtract.", steps=["Write 618 − 245 in columns.", "Ones: 8 − 5 = 3.", "Tens: 1 − 4? Exchange 1 hundred: 11 − 4 = 7.", "Hundreds: 5 − 2 = 3: 373."],
       point="We exchange 1 hundred for 10 tens when there are not enough tens.", ell="Frame: “618 − 245 = ___.”", tier2="Give base 10 blocks.",
       watch="Writing 433 (4 − 1 in the tens). Response: “Top number first: 1 − 4. Exchange.”", tools=[{"k": "column", "op": "-", "a": 618, "b": 245}],
       support=S(["Make 618 with base 10 blocks.", "Exchange 1 hundred for 10 tens.", "Take away 2 hundreds, 4 tens, 5 ones.", "Count: 373."],
                 ["Draw a number line.", "Jump back 200, 40, then 5."], "“Exchange when the top digit is too small.”", "Try 618 − 200 first.",
                 [{"k": "column", "op": "-", "a": 618, "b": 245}, NL(370, 620, 10)])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 1), ('youdo', 1)], 46, 170)
