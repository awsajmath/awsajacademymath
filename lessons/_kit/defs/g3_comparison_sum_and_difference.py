"""Grade 3 · Comparison, sum and difference.
Sources: WRM Y4 Summer Block 5 (Statistics) Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Read the scale or the key first, then choose the operation: compare (greater than,
less than), difference (how many more or fewer: subtract), total (in all: add). A bar model over the values shows
which. Line graphs are the next step. Support-block lesson; the CCSS domain test item for 3.MD.B.3 is practised:
total and "how many more" from a bar graph with a scale of 2. Multi-step problems get grid paper (work=True).
Test formats practised: circle 1 answer (a, b, c), True / False with Explain why. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick
from defs._yb38 import mc
from defs._yb36 import finish
from defs._yb55 import bar_graph
from defs._yb57 import picgraph

BAR = lambda cats, vals, step: {"k": "bargraph", "cats": cats, "vals": vals, "step": step}
CMPT = lambda a, la, b, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?"}
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
SUN = lambda: bar_graph(DAYS, [7, 4, 5, 0, 3], 8, step=2, cw=70, gap=22, ylab="Hours of sun", fs=34)
FRUIT_C = ["Apple", "Banana", "Grape", "Orange"]
FRUIT_V = [12, 20, 6, 8]
FRUIT = lambda: bar_graph(FRUIT_C, FRUIT_V, 20, step=2, every=4, cw=96, gap=24, ylab="Children", fs=34, H=380)
PTS = lambda: picgraph(["Team A", "Team B", "Team C", "Team D"], [6, 6, 13, 7], key=4, what="point", col="#5fb5ee", per=4, lab_w=150)
CMPW = lambda: f'<p class="frame">{pick("&gt;", "&lt;", "=")}</p>'

WARM4 = [
    calc("9 × 6 =", "54", "Times tables", "fluency"),
    Wm(big("18:00 = {B} p.m."), "6:00", "18:00 is ___ p.m.", "Time", "last week"),
    Wm(big("A square has sides of 4 cm. Its perimeter is {B} cm."), "16", "Perimeter of a square with 4 cm sides?", "Perimeter", "last month"),
    dict(q='<p class="big">503 − 276 =</p>', a="227", slide="503 − 276 = ___ (column method)", strand="Subtract 3-digit numbers", when="last term", calc=True),
]

L = dict(
    id="G3_Comparison_sum_and_difference", warm_h=30, check_h=46,
    tools=["bargraph", "picturegraph", "barmodel", "column"],
    grade="Grade 3",
    title="Comparison, sum and difference",
    ican="I can find the total and the difference from a graph.",
    ccss="3.MD.B.3",
    wrm="WRM Year 4 · Summer Block 5 · Step 2",
    prereq=[
        dict(q=big("How many more is 9 than 4? {B}"), a="5", slide="How many more is 9 than 4?"),
        dict(q=wq("Read the bar.", bar_graph(["A"], [6], 8, step=2, cw=70, gap=30, fs=34)) + big("{B}"), a="6", slide="The scale goes up in 2s. Read the bar."),
        dict(q=big("13 ○ 6") + CMPW(), a="&gt;", slide="13 ___ 6: greater than, less than or equal to?"),
    ],
    intro=dict(
        vocab=[("difference", "how many more or fewer: subtract"), ("total", "all of them added: add"), ("scale", "the numbers up the side of a bar graph")],
        svg=SUN(),
        rule="Read the scale first. Read the values. Then choose: how many more or fewer, subtract; in all, add.",
        stem="The difference between ___ and ___ is ___. Altogether there are ___.",
    ),
    ido=[
        dict(prompt="How many more hours of sun on Monday than on Friday?", svg=SUN(), work=fr("{B} more hours"), a="4",
             notes="Scale in 2s. Monday 7 (between 6 and 8), Friday 3 (between 2 and 4). How many more: subtract. 7 − 3 = 4."),
        dict(prompt="How many hours of sun in all?", svg=SUN(), work=True, a="7 + 4 + 5 + 0 + 3 = 19 hours",
             notes="In all: add every value. Make 10s first: 7 + 3 = 10, 4 + 5 = 9, 10 + 9 + 0 = 19."),
    ],
    wedo=[
        dict(prompt="How many points did Team C score?", svg=PTS(), work=fr("{B} points"), a="13"),
        dict(prompt="Compare Team A and Team C. Circle.", svg=PTS(), work=big("6 ○ 13") + CMPW(), a="&lt; (6 is less than 13)"),
        dict(prompt="How many points did the 4 teams score in all?", svg=PTS(), work=True, a="6 + 6 + 13 + 7 = 32 points"),
        dict(prompt="How many more votes for Green than for Blue?", svg=bar_graph(["Blue", "Yellow", "Green", "Red"], [8, 5, 13, 12], 16, step=2, cw=80, gap=26, ylab="Votes", fs=34),
             work=fr("{B} more votes"), a="5"),
    ],
    youdo=[
        dict(stars=1, prompt="How many children chose banana?", svg=FRUIT(), work=fr("{B} children"), a="20"),
        dict(stars=1, prompt="How many more children chose banana than apple?", svg=FRUIT(), work=fr("{B} more children"), a="8"),
        dict(stars=1, prompt="How many fewer children chose grape than orange?", svg=FRUIT(), work=fr("{B} fewer children"), a="2"),
        dict(stars=2, prompt="How many children in all?", svg=FRUIT(), work=True, a="12 + 20 + 6 + 8 = 46 children"),
        dict(stars=2, prompt="Compare apple and orange. Circle.", svg=FRUIT(), work=big("12 ○ 8") + CMPW(), a="&gt; (12 is greater than 8)"),
        dict(stars=2, prompt="Which 2 fruits make 20 together? Circle.", svg=FRUIT(), work=mc(["apple and orange", "grape and orange", "apple and grape"]),
             a="a) apple and orange (12 + 8 = 20)"),
        dict(stars=3, prompt="Tiny says: “More than half of the children chose banana.” Circle True or False. Explain why.", svg=FRUIT(),
             work=True, a="False. 46 children in all; half of 46 is 23; 20 is less than 23."),
        dict(stars=3, prompt="How many more children chose apple and grape than orange?", svg=FRUIT(), work=True, a="12 + 6 = 18. 18 − 8 = 10 more"),
    ],
    exit=[
        dict(wide=True, prompt="How many more hours of sun on Wednesday than on Friday?", svg=SUN(), work=fr("{B} more hours"), a="2"),
        dict(wide=True, prompt="How many hours of sun on Monday and Tuesday in all?", svg=SUN(), work=fr("{B} hours"), a="11"),
    ],
)
L["student_intro"] = "In this lesson we will find totals and differences from graphs. Difference: subtract. In all: add."
finish_warm(L, WARM4, "Times table grid for box 1; a 24-hour clock line for box 2; a labeled square for box 3; base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 2 · Comparison, sum and difference"
L["guide_url"] = "https://drive.google.com/file/d/1F8bPOzP724bz7Gnk4Jc6l-BPFZ5D9Xz-/view"
L["guide"] = guide(
    one="Read the scale or key first, then choose the operation: compare, difference (subtract) or total (add): “The difference between ___ and ___ is ___.” “Altogether there are ___.”",
    dnm="read the scale or key BEFORE any calculation (a symbol or interval is not 1); underline the question word: how many more or fewer means subtract, in all or altogether means add.",
    model="Values read off the graph, then a bar model: 2 bars side by side for a difference, one long bar of parts for a total.",
    avoid="Reading symbols or intervals as 1. Mixing difference with total. Line graphs (next step).",
    strands=["times tables (fluency)", "24-hour time (last week)", "perimeter (last month)", "subtract 3-digit numbers (last term)"],
    checks=["9 is 5 more than 4.", "Reads a bar on a scale of 2.", "13 is greater than 6."],
    gate="if students read each interval or symbol as 1, stop: run the TA pre-teach (key = 4 cars) until they read values through the key or scale.",
    vocab=[("difference", "how many more or fewer: subtract"), ("total", "all of them added: add"), ("scale", "the numbers up the side of a bar graph")],
    words=["“What does one step on the scale stand for?”", "“How many more ___ than ___? Find the difference.”", "“What is the total? Add all the values.”"],
    routine="Read the scale, read the values, underline the question word, choose add or subtract, draw a quick bar model, calculate, check on the graph.",
    route=["Read the scale or key.", "Read each value, also between gridlines.", "Underline the question word.", "Choose: compare, subtract or add.",
           "Draw a quick bar model, then calculate.", "Check the answer on the graph."],
    ido_watch=["<b>Reads Monday as 6:</b> “Is it on 6 or between 6 and 8?”", "<b>Adds for “how many more”:</b> “More than means difference: subtract.”"],
    talk="Partner A reads the values aloud; partner B says “add” or “subtract” and why. Swap.",
    wedo_watch=["<b>Team C = 3 symbols = 3:</b> “Read the key: 1 circle is 4.”", "<b>Leaves out Team B in the total:</b> “Tick each value as you add it.”"],
    stuck="Write each value on its bar first. Then draw 2 bars (difference) or 1 long bar (total).",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper for the ★★ and ★★★ totals. Read each question aloud.",
    skip="Protect: read the scale, then one difference and one total. Leave the ★★★ problems until reading values is secure.",
    exits=["Wednesday 5, Friday 3: 2 more hours.", "Monday 7 and Tuesday 4: 11 hours in all."],
    show="Fruit graph: “More than half chose banana: True or False? Prove it.” (Half of 46 is 23; 20 is less, so False.)",
    stems="“The difference between ___ and ___ is ___.” “There are ___ more ___ than ___.” “Altogether there are ___.”",
    support="Rulers, grid paper, a bar model template, counters for the key.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: difference, total, scale.",
                      point="The question word tells the operation: difference compares 2 bars (subtract), total joins all bars (add).",
                      ell="Act it: 2 cube towers side by side, point to the gap: “difference”. Join them: “total”. Students echo.",
                      student="“The difference between 7 and 3 is 4.” “Altogether there are 19.” Rehearse: choral, partner, on your own.",
                      tier2="Cube towers for each bar: compare the towers, or join them.",
                      watch="Students who add for every question. Response: “Is it how many more, or in all?”")

TQ = "“Underline the question word first.”"
TS = "“Read the scale first.”"
FR = BAR(FRUIT_C, FRUIT_V, 2)
attach(L, {
    "prereq": [
        N("In this problem we find how many more.", "How many more is the difference: 9 − 4 = 5.", ["Count on from 4 to 9.", "5 more."], "Frame: “9 is 5 more than 4.”",
          "2 cube towers; count the extra cubes.", "Writing 13. Response: “How many MORE: compare.”", tools=[CMPT(9, "9", 4, "4")],
          stuck="Gate: if difference is not secure, compare cube towers first."),
        N("In this problem we read a bar.", "The scale goes up in 2s; the bar ends on the 6 line.", ["Read the scale: 0, 2, 4, 6.", "Read 6."], "Frame: “The bar shows 6.”",
          "Ruler across from the top.", "Writing 3 (gridlines). Response: " + TS, tools=[BAR(["A"], [6], 2)]),
        N("In this problem we compare.", "13 is greater than 6.", ["Compare the tens.", "Circle greater than."], "Frame: “13 is greater than 6.”", "Hundred square.",
          "Circling less than. Response: “Which is bigger?”", tools=[{"k": "numberline", "from": 0, "to": 20}]),
    ],
    "ido": [
        N("In this problem we find a difference.", "How many more is a difference: 7 − 3 = 4, the gap between the 2 bars.",
          ["Read the scale: 2s.", "Monday 7, Friday 3.", "Question word: how many more: subtract.", "7 − 3 = 4."], "Point to the 2 bars, then to the gap.",
          "Draw 2 bars of 7 and 3; shade the gap.", "Adding: 10. Response: " + TQ, say="“How many more? Find the difference.”",
          student="“The difference between 7 and 3 is 4.”", tools=[CMPT(7, "Mon", 3, "Fri"), BAR(DAYS, [7, 4, 5, 0, 3], 2)]),
        N("In this problem we find a total.", "In all means add every value: 7 + 4 + 5 + 0 + 3 = 19.",
          ["Read every bar.", "Make 10: 7 + 3.", "4 + 5 = 9.", "10 + 9 = 19."], "Frame: “Altogether there are 19 hours.”",
          "Write each value on its bar; tick as you add.", "Forgetting Thursday is 0. Response: “Every day, even 0.”", tools=[BAR(DAYS, [7, 4, 5, 0, 3], 2)]),
    ],
    "wedo": [
        N("In this problem we read a picture graph.", "1 circle = 4: 3 circles are 12 and a quarter circle is 1: 13.", ["Key: 4.", "3 circles: 12.", "A quarter: 1. 13."],
          "Frame: “1 circle stands for 4 points.”", "Write 4 in each circle.", "Writing 3. Response: “Read the key.”", tools=[{"k": "picturegraph", "key": 4}]),
        N("In this problem we compare.", "6 is less than 13.", ["Read A: 6.", "Read C: 13.", "Circle less than."], "Frame: “6 is less than 13.”",
          "Point to the shorter row.", "Circling greater than. Response: “Which row is longer?”", tools=[CMPT(6, "A", 13, "C")]),
        N("In this problem we find a total.", "6 + 6 + 13 + 7 = 32.", ["Read each team.", "6 + 6 = 12.", "13 + 7 = 20.", "12 + 20 = 32."],
          "Partners: A reads, B adds.", "Write each value beside its row.", "Adding the symbols: 8. Response: “Read the key first.”", tools=[{"k": "column", "op": "+", "a": 12, "b": 20}]),
        N("In this problem we find how many more (a CCSS test item).", "Scale in 2s: Green 13, Blue 8; 13 − 8 = 5.", ["Read Green: 13.", "Read Blue: 8.", "Subtract: 5."],
          "Frame: “There are 5 more votes for Green.”", "Draw 2 bars and the gap.", "Reading Green as 12. Response: “Between 12 and 14.”", tools=[CMPT(13, "Green", 8, "Blue")]),
    ],
    "youdo": [
        N("In this problem we read a bar.", "Banana ends on 20.", ["1. Read the scale.", "2. Read banana."], "Frame: “20 children chose banana.”", "Ruler across.",
          "Writing 10 (gridlines). Response: " + TS, tell=TS, tools=[FR]),
        N("In this problem we find how many more.", "20 − 12 = 8.", ["1. Read banana: 20.", "2. Read apple: 12.", "3. Subtract: 8."], "Frame: “8 more children.”",
          "Draw 2 bars and the gap.", "Adding: 32. Response: " + TQ, tell=TQ, tools=[CMPT(20, "Banana", 12, "Apple")]),
        N("In this problem we find how many fewer.", "Fewer is also a difference: 8 − 6 = 2.", ["1. Read grape: 6.", "2. Read orange: 8.", "3. Subtract: 2."],
          "Frame: “2 fewer children.”", "2 cube towers.", "Adding: 14. Response: “Fewer is also subtract.”", tell=TQ, tools=[CMPT(8, "Orange", 6, "Grape")]),
        N("In this problem we find the total.", "★★ 12 + 20 + 6 + 8 = 46.", ["1. Read all 4 bars.", "2. 12 + 8 = 20.", "3. 20 + 20 + 6 = 46."], "Frame: “There are 46 children in all.”",
          "Column addition on the grid.", "Leaving out a bar. Response: “Tick each bar.”", tell="“Tick each bar as you add.”", tools=[FR]),
        N("In this problem we compare.", "★★ 12 is greater than 8.", ["1. Read apple and orange.", "2. Circle greater than."], "Frame: “12 is greater than 8.”",
          "Point to the taller bar.", "Circling less than. Response: “Which bar is taller?”", tell="“The open side faces the bigger number.”", tools=[FR]),
        N("In this problem we find 2 fruits that make 20.", "★★ 12 + 8 = 20 (a test format: circle 1 answer).", ["1. Read the values.", "2. Try each choice.", "3. Circle a."],
          "Read the choices aloud.", "Write the values under the bars.", "Circling c (18). Response: “Add each pair.”", tell="“Check every choice.”", tools=[FR]),
        N("In this problem we test Tiny's claim.", "★★★ Total 46, half is 23; banana is 20, less than 23, so False.",
          ["1. Find the total: 46.", "2. Half of 46: 23.", "3. Compare 20 and 23: False."], "Frame: “It is false because 20 is less than 23.”",
          "Bar model: 46 split in 2.", "Saying True because banana is the tallest. Response: “Tallest is not more than half.”",
          tell="“Find the total first.”", reveals="Reasons with a calculation. Skip if overloaded.", tools=[FR]),
        N("In this problem we solve 2 steps.", "★★★ Apple and grape: 12 + 6 = 18; 18 − 8 = 10 more than orange.",
          ["1. Add apple and grape: 18.", "2. Read orange: 8.", "3. Subtract: 10."], "Frame: “First I add. Then I subtract.”",
          "Bar model: 2 parts on top, orange below.", "Stopping at 18. Response: “How many MORE than orange?”", tell="“2 steps: add, then subtract.”",
          reveals="Chains add and subtract. Skip if overloaded.", tools=[CMPT(18, "Apple and grape", 8, "Orange")]),
    ],
    "exit": [
        N("In this problem we find a difference.", "5 − 3 = 2.", ["Read the 2 bars.", "Subtract."], "Read aloud.", "Read aloud; no prompting.", "Adding: 8. Note it.",
          reveals="Reads the scale and finds a difference."),
        N("In this problem we find a total.", "7 + 4 = 11.", ["Read the 2 bars.", "Add."], "Read aloud.", "Read aloud.", "Subtracting: 3. Note it.", reveals="Adds 2 values."),
    ],
})
finish(L)
