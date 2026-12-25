"""Grade 3 · Comparison, sum and difference.
Sources: WRM Y4 Summer Block 5 (Statistics) Step 2 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). Read the scale or the key first, then choose the operation: compare (greater than,
less than), difference (how many more or fewer: subtract), total (put together: add). A bar model over the values shows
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
        dict(q=big("13 ○ 6") + CMPW(), a="> (13 is greater than 6)", slide="13 ___ 6: greater than, less than or equal to?"),
    ],
    intro=dict(
        vocab=[("difference", "how many more or fewer: subtract"), ("total", "all the parts together"), ("scale", "the numbers up the side of a bar graph")],
        svg=SUN(),
        rule="Read the scale first. Read the values. Then choose: how many more or fewer, subtract; in all, add.",
        stem="The difference between ___ and ___ is ___. Altogether there are ___.",
    ),
    ido=[
        dict(prompt="How many more hours of sun on Monday than on Friday?", svg=SUN(), work=fr("{B} more hours"), a="4",
             notes="Scale in 2s. Monday 7 (between 6 and 8), Friday 3 (between 2 and 4). Compare: find the gap, subtract. 7 − 3 = 4."),
        dict(prompt="How many hours of sun in all?", svg=SUN(), work=True, a="7 + 4 + 5 + 0 + 3 = 19 hours",
             notes="Put together: add every value. Make 10s first: 7 + 3 = 10, 4 + 5 = 9, 10 + 9 + 0 = 19."),
    ],
    wedo=[
        dict(prompt="How many points did Team C score?", svg=PTS(), work=fr("{B} points"), a="13"),
        dict(prompt="Compare Team A and Team C. Circle.", svg=PTS(), work=big("6 ○ 13") + CMPW(), a="< (6 is less than 13)"),
        dict(prompt="How many points did the 4 teams score in all?", svg=PTS(), work=True, a="6 + 6 + 13 + 7 = 32 points"),
        dict(prompt="How many more votes for Green than for Blue?", svg=bar_graph(["Blue", "Yellow", "Green", "Red"], [8, 5, 13, 12], 16, step=2, every=4, cw=110, gap=30, ylab="Votes", fs=34, H=330),
             work=fr("{B} more votes"), a="5"),
    ],
    youdo=[
        dict(stars=1, prompt="How many children chose banana?", svg=FRUIT(), work=fr("{B} children"), a="20"),
        dict(stars=1, prompt="How many more children chose banana than apple?", svg=FRUIT(), work=fr("{B} more children"), a="8"),
        dict(stars=1, prompt="How many fewer children chose grape than orange?", svg=FRUIT(), work=fr("{B} fewer children"), a="2"),
        dict(stars=2, prompt="How many children in all?", svg=FRUIT(), work=True, a="12 + 20 + 6 + 8 = 46 children"),
        dict(stars=2, prompt="Compare apple and orange. Circle.", svg=FRUIT(), work=big("12 ○ 8") + CMPW(), a="> (12 is greater than 8)"),
        dict(stars=2, prompt="Which 2 fruits make 20 together? Circle.", svg=FRUIT(), work=mc(["apple and orange", "grape and orange", "apple and grape"]),
             a="a) apple and orange (12 + 8 = 20)"),
        dict(stars=3, prompt="Dalal says: “More than half of the children chose banana.” Circle True or False. Explain why.", svg=FRUIT(),
             work=True, a="False. 46 children in all; half of 46 is 23; 20 is less than 23."),
        dict(stars=3, prompt="How many more children chose apple and grape than orange?", svg=FRUIT(), work=True, a="12 + 6 = 18. 18 − 8 = 10 more"),
    ],
    exit=[
        dict(prompt="How many more hours of sun on Wednesday than on Friday?", svg=SUN(), work=fr("{B} more hours"), a="2"),
        dict(prompt="How many hours of sun on Monday and Tuesday in all?", svg=SUN(), work=fr("{B} hours"), a="11"),
    ],
)
L["student_intro"] = "In this lesson we will find totals and differences from graphs. Difference: subtract. Put together: add."
finish_warm(L, WARM4, "Times table grid for box 1; a 24-hour clock line for box 2; a labeled square for box 3; base ten for box 4.")

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 5 · Step 2 · Comparison, sum and difference"
L["guide_url"] = "https://drive.google.com/file/d/1F8bPOzP724bz7Gnk4Jc6l-BPFZ5D9Xz-/view"
L["guide"] = guide(
    one="Read the scale or key first, then choose the operation: compare, difference (subtract) or total (add): “The difference between ___ and ___ is ___.” “Altogether there are ___.”",
    dnm="read the scale or key BEFORE any calculation (a symbol or interval is not 1); find the question, then draw the bar: Compare for how many more or fewer, Put together for in all.",
    model="Values read off the graph, then a bar model: 2 bars side by side for a difference, one long bar of parts for a total.",
    avoid="Reading symbols or intervals as 1. Mixing difference with total. Line graphs (next step).",
    strands=["times tables (fluency)", "24-hour time (last week)", "perimeter (last month)", "subtract 3-digit numbers (last term)"],
    checks=["9 is 5 more than 4.", "Reads a bar on a scale of 2.", "13 is greater than 6."],
    gate="if students read each interval or symbol as 1, stop: run the instructional assistant pre-teach (key = 4 cars) until they read values through the key or scale.",
    vocab=[("difference", "how many more or fewer: subtract"), ("total", "all the parts together"), ("scale", "the numbers up the side of a bar graph")],
    words=["“What does one step on the scale stand for?”", "“How many more ___ than ___? Find the difference.”", "“What is the total? Add all the values.”"],
    routine="Read the scale, read the values, find the question, draw a quick bar model (Compare or Put together), calculate, check on the graph.",
    route=["Read the scale or key.", "Read each value, also between gridlines.", "Underline the question word.", "Choose: compare, subtract or add.",
           "Draw a quick bar model, then calculate.", "Check the answer on the graph."],
    ido_watch=["<b>Reads Monday as 6:</b> “Is it on 6 or between 6 and 8?”", "<b>Adds for “how many more”:</b> “Compare: find the gap, subtract.”"],
    talk="Partner A reads the values aloud; partner B says “add” or “subtract” and why. Swap.",
    wedo_watch=["<b>Team C = 3 symbols = 3:</b> “Read the key: 1 circle is 4.”", "<b>Leaves out Team B in the total:</b> “Check off each value as you add it.”"],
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
_NOTES = {
    "prereq": [
        N("In this problem we find how many more.", "How many more is the difference: 9 − 4 = 5.", ["Count on from 4 to 9.", "5 more."], "Frame: “9 is 5 more than 4.”",
          "2 cube towers; count the extra cubes.", "Writing 13. Response: “How many MORE: compare.”", tools=[CMPT(9, "9", 4, "4")],
          stuck="Gate: if difference is not secure, compare cube towers first."),
        N("In this problem we read a bar.", "The scale goes up in 2s; the bar ends on the 6 line.", ["Read the scale: 0, 2, 4, 6.", "Read 6."], "Frame: “The bar shows 6.”",
          "Ruler across from the top.", "Writing 3 (gridlines). Response: " + TS, tools=[BAR(["A"], [6], 2)]),
        N("In this problem we compare.", "13 is greater than 6.", ["Compare the tens.", "Circle greater than."], "Frame: “13 is greater than 6.”", "Hundred square.",
          "Circling less than. Response: “Which number is greater?”", tools=[{"k": "numberline", "from": 0, "to": 20}]),
    ],
    "ido": [
        N("In this problem we find a difference.", "How many more is a difference: 7 − 3 = 4, the gap between the 2 bars.",
          ["Read the scale: 2s.", "Monday 7, Friday 3.", "Compare: find the gap, subtract.", "7 − 3 = 4."], "Point to the 2 bars, then to the gap.",
          "Draw 2 bars of 7 and 3; shade the gap.", "Adding: 10. Response: " + TQ, say="“How many more? Find the difference.”",
          student="“The difference between 7 and 3 is 4.”", tools=[CMPT(7, "Mon", 3, "Fri"), BAR(DAYS, [7, 4, 5, 0, 3], 2)]),
        N("In this problem we find a total.", "Put together: add every value: 7 + 4 + 5 + 0 + 3 = 19.",
          ["Read every bar.", "Make 10: 7 + 3.", "4 + 5 = 9.", "10 + 9 = 19."], "Frame: “Altogether there are 19 hours.”",
          "Write each value on its bar; check off as you add.", "Forgetting Thursday is 0. Response: “Every day, even 0.”", tools=[BAR(DAYS, [7, 4, 5, 0, 3], 2)]),
    ],
    "wedo": [
        N("In this problem we read a picture graph.", "1 circle = 4: 3 circles are 12 and a quarter circle is 1: 13.", ["Key: 4.", "3 circles: 12.", "A quarter: 1. 13."],
          "Frame: “1 circle stands for 4 points.”", "Write 4 in each circle.", "Writing 3. Response: “Read the key.”", tools=[{"k": "picturegraph", "key": 4}]),
        N("In this problem we compare.", "6 is less than 13.", ["Read A: 6.", "Read C: 13.", "Circle less than."], "Frame: “6 is less than 13.”",
          "Point to the shorter row.", "Circling greater than. Response: “Which row is longer?”", tools=[CMPT(6, "A", 13, "C")]),
        N("In this problem we find a total.", "6 + 6 + 13 + 7 = 32.", ["Read each team.", "6 + 6 = 12.", "13 + 7 = 20.", "12 + 20 = 32."],
          "Partners: A reads, B adds.", "Write each value beside its row.", "Adding the symbols: 8. Response: “Read the key first.”", tools=[{"k": "column", "op": "+", "a": 12, "b": 20}]),
        N("In this problem we find how many more (a CCSS assessment item).", "Scale in 2s: Green 13, Blue 8; 13 − 8 = 5.", ["Read Green: 13.", "Read Blue: 8.", "Subtract: 5."],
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
          "Column addition on the grid.", "Leaving out a bar. Response: “Check off each bar.”", tell="“Check off each bar as you add.”", tools=[FR]),
        N("In this problem we compare.", "★★ 12 is greater than 8.", ["1. Read apple and orange.", "2. Circle greater than."], "Frame: “12 is greater than 8.”",
          "Point to the taller bar.", "Circling less than. Response: “Which bar is taller?”", tell="“The open side faces the greater number.”", tools=[FR]),
        N("In this problem we find 2 fruits that make 20.", "★★ 12 + 8 = 20 (an assessment format: circle 1 answer).", ["1. Read the values.", "2. Try each choice.", "3. Circle a."],
          "Read the choices aloud.", "Write the values under the bars.", "Circling c (18). Response: “Add each pair.”", tell="“Check every choice.”", tools=[FR]),
        N("In this problem we check Dalal's claim.", "★★★ Total 46, half is 23; banana is 20, less than 23, so False.",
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
}

# Visual / concrete support card for every problem (26 Nov) + tools pre-loaded with this problem's values.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
PG = {"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}
SUNB = BAR(DAYS, [7, 4, 5, 0, 3], 2)
VOTE = BAR(["Blue", "Yellow", "Green", "Red"], [8, 5, 13, 12], 2)
TOT = lambda *v: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": list(v), "answer": sum(v)}
_NOTES["wedo"][0]["tools"] = [PG]
_NOTES["wedo"][1]["tools"] = [PG, CMPT(6, "A", 13, "C")]
_NOTES["wedo"][2]["tools"] = [PG, TOT(6, 6, 13, 7)]
_NOTES["wedo"][3]["tools"] = [VOTE, CMPT(13, "Green", 8, "Blue")]
_NOTES["ido"][1]["tools"] = [SUNB, TOT(7, 4, 5, 0, 3)]
_NOTES["youdo"][3]["tools"] = [FR, TOT(12, 20, 6, 8)]
_NOTES["youdo"][4]["tools"] = [FR, {"k": "compare", "a": 12, "b": 8}]
_NOTES["youdo"][5]["tools"] = [FR, TOT(12, 8)]
_NOTES["youdo"][6]["tools"] = [FR, {"k": "barmodel", "mode": "share", "total": 46, "groups": 2, "each": "?", "answer": 23}]
_NOTES["prereq"][2]["tools"] = [{"k": "compare", "a": 13, "b": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [6, 13]}]
_NOTES["exit"][0]["tools"] = [SUNB, CMPT(5, "Wed", 3, "Fri")]
_NOTES["exit"][1]["tools"] = [SUNB, TOT(7, 4)]
_SUP = {
    "prereq": [
        S(["Make a tower of 9 cubes and a tower of 4 cubes.", "Stand them side by side.", "Count the extra cubes: 5."], ["Draw 2 bars: 9 and 4.", "Shade the gap. Count it: 5."],
          "“How many more is the difference: the gap between the 2 towers.”", "Count on from 4 to 9 on fingers.", [CMPT(9, "9", 4, "4")]),
        S(["Put a ruler across the top of the bar.", "Follow it to the scale.", "Count in 2s up the scale: 2, 4, 6."], ["Write 1, 3, 5, 7 between the lines in pencil.", "Read where the bar ends: 6."],
          "“The scale goes up in 2s. Read where the top of the bar meets the scale.”", "Build the bar with cubes: 1 cube for each 1.", [BAR(["A"], [6], 2)]),
        S(["Make a tower of 13 cubes and a tower of 6 cubes.", "Which tower is taller? 13."], ["Mark 6 and 13 on a number line.", "13 is further along: it is greater."],
          "“13 is greater than 6. The open side faces the greater number.”", "Say it with arms: open arms toward 13.", [{"k": "compare", "a": 13, "b": 6}]),
    ],
    "ido": [
        S(["Make a tower of 7 cubes (Monday) and 3 cubes (Friday).", "Stand them side by side. Count the extra cubes: 4."],
          ["Draw 2 bars: 7 and 3.", "Shade the gap: 4."], "“How many more: find the difference. Subtract 7 − 3.”", "Read each bar first and write the number on it.",
          [CMPT(7, "Mon", 3, "Fri"), SUNB]),
        S(["Make a cube tower for each day: 7, 4, 5, 0, 3.", "Join all the towers into 1 long train.", "Count: 19."],
          ["Draw 1 long bar with 5 parts: 7, 4, 5, 0, 3.", "Add: 7 + 3 = 10, 4 + 5 = 9, 10 + 9 = 19."], "“Put together: add every value, even 0.”",
          "Check off each bar as you add it.", [TOT(7, 4, 5, 0, 3), SUNB]),
    ],
    "wedo": [
        S(["Put 4 counters on each whole circle of Team C: 12.", "The quarter circle is 1 counter. Count: 13."], ["Write 4 in each whole circle.", "Write 1 in the quarter. Count on in 4s: 4, 8, 12, 13."],
          "“Read the key first. 1 circle is 4 points, so a quarter circle is 1 point.”", "Cut a paper circle into 4 parts: each part is 1 point.", [PG]),
        S(["Make Team A with 6 cubes and Team C with 13 cubes.", "Which tower is taller? Team C."], ["Write 6 and 13 by the rows.", "The shorter row is less."],
          "“6 is less than 13. The open side faces 13.”", "Point to the longer row first.", [CMPT(6, "A", 13, "C"), {"k": "compare", "a": 6, "b": 13}]),
        S(["Make each team with cubes: 6, 6, 13, 7.", "Join them all. Count: 32."], ["Write each value by its row.", "Add pairs: 6 + 6 = 12, 13 + 7 = 20, 12 + 20 = 32."],
          "“Put together: add every team.”", "Check off each team as you add it.", [TOT(6, 6, 13, 7), PG]),
        S(["Make Green with 13 cubes and Blue with 8 cubes.", "Stand them side by side. Count the extra: 5."], ["Write 13 on Green and 8 on Blue.", "Draw 2 bars and shade the gap."],
          "“Green ends between 12 and 14: 13. Compare: find the gap, subtract 13 − 8.”", "Count on from 8 to 13.", [CMPT(13, "Green", 8, "Blue"), VOTE]),
    ],
    "youdo": [
        S(["Put a ruler across the top of the banana bar.", "Read the scale: 20."], ["Follow the top of the bar to the scale with a finger.", "Write 20 on the bar."],
          "“Read where the top of the bar meets the scale.”", "Count up the scale in 2s first.", [FR]),
        S(["Make banana with 20 cubes and apple with 12 cubes.", "Stand them side by side. Count the extra: 8."], ["Draw 2 bars: 20 and 12.", "Shade the gap: 8."],
          "“How many more: find the difference. 20 − 12 = 8.”", "Count on from 12 to 20.", [CMPT(20, "Banana", 12, "Apple")]),
        S(["Make orange with 8 cubes and grape with 6 cubes.", "Count the extra cubes: 2."], ["Draw 2 bars: 8 and 6.", "Shade the gap: 2."],
          "“How many fewer is also a difference: 8 − 6 = 2.”", "Point to the shorter bar: grape has fewer.", [CMPT(8, "Orange", 6, "Grape")]),
        S(["Write each value on a card: 12, 20, 6, 8.", "Put cards that make 20 together: 12 and 8.", "20 + 20 + 6 = 46."], ["Draw 1 long bar with 4 parts.", "Add: 12 + 8 = 20, 20 + 20 = 40, 40 + 6 = 46."],
          "“Put together: add every bar.”", "Check off each bar as you add it.", [TOT(12, 20, 6, 8), FR]),
        S(["Make apple with 12 cubes and orange with 8 cubes.", "Which tower is taller? Apple."], ["Write 12 and 8 on the bars.", "The taller bar is greater."],
          "“12 is greater than 8. The open side faces 12.”", "Say it with arms: open arms toward 12.", [{"k": "compare", "a": 12, "b": 8}]),
        S(["Make each fruit with cubes.", "Join 2 towers at a time. Which pair makes 20?"], ["Write each value under its bar.", "Add each choice: 12 + 8, 6 + 8, 12 + 6."],
          "“Try every choice. Only 1 pair makes 20.”", "Use a 20 cube train to check each pair.", [TOT(12, 8), FR]),
        S(["Take 46 counters (all the children).", "Share them into 2 equal groups: 23 each.", "Banana is 20. Is 20 more than 23? No."],
          ["Draw a bar of 46 split into 2 halves of 23.", "Draw the banana bar of 20 under it. It is shorter."],
          "“Half of all the children is 23. 20 is less than 23, so it is false.”", "Find the total first, then halve it.",
          [{"k": "barmodel", "mode": "share", "total": 46, "groups": 2, "each": "?", "answer": 23}, FR]),
        S(["Join apple (12 cubes) and grape (6 cubes): 18.", "Stand orange (8 cubes) next to it.", "Count the extra cubes: 10."],
          ["Draw a bar of 12 and 6 together: 18.", "Draw orange, 8, under it. Shade the gap: 10."],
          "“2 steps: add apple and grape, then find the difference with orange.”", "Do step 1, check, then step 2.", [CMPT(18, "Apple and grape", 8, "Orange")]),
    ],
    "exit": [
        S(["Make Wednesday with 5 cubes and Friday with 3 cubes.", "Count the extra cubes: 2."], ["Draw 2 bars: 5 and 3.", "Shade the gap."],
          "“How many more: find the difference.”", "Exit ticket: support only after the student tries alone.", [CMPT(5, "Wed", 3, "Fri")]),
        S(["Make Monday with 7 cubes and Tuesday with 4 cubes.", "Join them. Count: 11."], ["Draw 1 bar with 2 parts: 7 and 4."],
          "“Put together: add.”", "Exit ticket: support only after the student tries alone.", [TOT(7, 4)]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(_NOTES[_sec]), _sec
    for _n, _s in zip(_NOTES[_sec], _ss):
        _n["support"] = _s
attach(L, _NOTES)

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    gd(intro="In this box we multiply 9 by 6.", steps=["Read 9 × 6.", "10 × 6 = 60.", "Take away 1 six: 60 − 6 = 54."],
       point="9 × 6 is 9 groups of 6: 1 group less than 10 groups.", ell="Frame: “9 × 6 = ___.”", tier2="Give a multiplication chart, 6s column.",
       watch="Writing 15 (9 + 6). Response: “9 groups of 6, not 9 add 6.”", tools=[{"k": "multchart", "col": 6, "hit": [9, 6]}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}],
       support=S(["Make 10 rows of 6 counters: 60.", "Take away 1 row: 54."], ["Draw 9 rows of 6 dots.", "Count in 6s, or 60 − 6."],
                 "“9 sixes is 10 sixes take away 1 six.”", "Count in 6s on the multiplication chart.", [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}])),
    gd(intro="In this box we change 24-hour time to p.m.", steps=["18:00 is after 12:00.", "18 − 12 = 6.", "Write 6:00 p.m."],
       point="After midday the 24-hour clock keeps counting: 13:00 is 1 p.m., so subtract 12.", ell="Frame: “18:00 is ___ p.m.”", tier2="Give a 24-hour time line.",
       watch="Writing 8:00 (reading the 8). Response: “18 − 12. What do we get?”", tools=[{"k": "clock", "time": "6:00", "digital": True}],
       support=S(["Count on from 12 on fingers: 13 is 1, 14 is 2 ... 18 is 6."], ["Draw a time line 12:00 to 18:00.", "Write 1 p.m. to 6 p.m. under 13:00 to 18:00."],
                 "“After 12:00, subtract 12 to get p.m. time.”", "Do 13:00 and 15:00 first.", [{"k": "clock", "time": "6:00", "digital": True}])),
    gd(intro="In this box we find the perimeter of a square.", steps=["A square has 4 equal sides.", "4 sides of 4 cm.", "4 + 4 + 4 + 4 = 16 cm."],
       point="Perimeter is the distance all the way around: add every side.", ell="Frame: “The perimeter is ___ cm.”", tier2="Draw the square and write 4 cm on every side.",
       watch="Writing 8 (2 sides) or 16 squares as area. Response: “Go all the way around: 4 sides.”",
       tools=[{"k": "areatiles", "w": 4, "h": 4}, {"k": "grid", "cols": 6, "rows": 6}],
       support=S(["Lay 4 rulers or 4 strips of 4 cm in a square.", "Walk a finger around. Add: 16 cm."], ["Draw a square on grid paper, 4 squares a side.", "Count the edge units all around: 16."],
                 "“All 4 sides of a square are equal. Add all 4.”", "Count in 4s: 4, 8, 12, 16.", [{"k": "areatiles", "w": 4, "h": 4}])),
    gd(intro="In this box we subtract 276 from 503.", steps=["Ones: 3 − 6? Exchange. No tens, so exchange 1 hundred for 10 tens.", "Then 1 ten for 10 ones: 13 − 6 = 7.", "Tens: 9 − 7 = 2.", "Hundreds: 4 − 2 = 2. Write 227."],
       point="When the tens place is 0, exchange 1 hundred first, then 1 ten.", ell="Frame: “503 − 276 = ___.”", tier2="Give base 10 blocks to make 503.",
       watch="Writing 373 (6 − 3, 7 − 0). Response: “Top number first: 3 − 6. Exchange.”",
       tools=[{"k": "column", "op": "-", "a": 503, "b": 276}, {"k": "numberline", "from": 220, "to": 510, "step": 10, "labels": "ends", "marks": [503], "jumps": [[503, 303, "−200"], [303, 233, "−70"], [233, 227, "−6"]]}],
       support=S(["Make 503 with 5 hundreds and 3 ones.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 2 hundreds, 7 tens, 6 ones. Count: 227."],
                 ["Draw a number line.", "Jump back 200 to 303, 70 to 233, 6 to 227."], "“There are no tens, so we exchange a hundred first.”",
                 "Try 503 − 200 first, then the rest.", [{"k": "pvchart", "digits": 503}])),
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
        [{"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "countingstick", "step": 6, "ask": [9]}, {"k": "multchart", "col": 6, "hit": [9, 6]}],
        [{"k": "clock", "time": "6:00", "digital": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
        [{"k": "areatiles", "cols": 6, "rows": 6}, {"k": "grid", "cols": 6, "rows": 6}, {"k": "array", "rows": 6, "cols": 6, "showTotal": True}],
        [{"k": "base10", "a": 503, "b": 276, "op": "-", "cols": ["H", "T", "O"]}, {"k": "column", "op": "-", "a": 503, "b": 276}, {"k": "numberline", "from": 220, "to": 510, "step": 10, "labels": "ends", "marks": [503], "jumps": [[503, 303, "−200"], [303, 233, "−70"], [233, 227, "−6"]]}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "4", "value": 4}], "diff": "?"}, {"k": "column", "op": "-", "a": 9, "b": 4, "mode": "steps"}],
        [{"k": "bargraph", "cats": ["A"], "vals": [6], "step": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["A"], "data": [[6]]}],
        [{"k": "compare", "a": 13, "b": 6}, {"k": "numberline", "from": 6, "to": 13, "step": 1, "labels": "ends", "marks": [13, 6]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 13}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon", "value": 7}, {"label": "Fri", "value": 3}], "diff": "?"}, {"k": "bargraph", "cats": ["Mon", "Tue", "Wed", "Thu", "Fri"], "vals": [7, 4, 5, 0, 3], "step": 2}, {"k": "column", "op": "-", "a": 7, "b": 3, "mode": "steps"}],
        [{"k": "bargraph", "cats": ["Mon", "Tue", "Wed", "Thu", "Fri"], "vals": [7, 4, 5, 0, 3], "step": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 5], "labels": ["Mon", "Wed"], "answer": 12}, {"k": "datatable", "cols": ["Total"], "rows": ["Mon", "Tue", "Wed", "Thu", "Fri"], "data": [[7], [4], [5], [0], [3]]}],
    ],
    "wedo": [
        [{"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}, {"k": "barchart", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "step": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Team A", "Team B", "Team C", "Team D"], "data": [[6], [6], [13], [7]]}],
        [{"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}, {"k": "barchart", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "step": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Team A", "Team B", "Team C", "Team D"], "data": [[6], [6], [13], [7]]}],
        [{"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}, {"k": "barchart", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "step": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Team A", "Team B", "Team C", "Team D"], "data": [[6], [6], [13], [7]]}],
        [{"k": "bargraph", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [8, 5, 13, 12], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Blue", "value": 8}, {"label": "Green", "value": 13}], "diff": "?", "answer": 5}, {"k": "datatable", "cols": ["Total"], "rows": ["Blue", "Yellow", "Green", "Red"], "data": [[8], [5], [13], [12]]}],
    ],
    "youdo": [
        [{"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?", "answer": 8}, {"k": "datatable", "cols": ["Total"], "rows": ["Apple", "Banana", "Grape", "Orange"], "data": [[12], [20], [6], [8]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?"}, {"k": "column", "op": "-", "a": 20, "b": 12, "mode": "steps"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Orange", "value": 8}, {"label": "Grape", "value": 6}], "diff": "?"}, {"k": "column", "op": "-", "a": 8, "b": 6, "mode": "steps"}],
        [{"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 12], "labels": ["Banana", "Apple"], "answer": 32}, {"k": "datatable", "cols": ["Total"], "rows": ["Apple", "Banana", "Grape", "Orange"], "data": [[12], [20], [6], [8]]}],
        [{"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Apple", "value": 12}, {"label": "Orange", "value": 8}], "diff": "?", "answer": 4}, {"k": "datatable", "cols": ["Total"], "rows": ["Apple", "Banana", "Grape", "Orange"], "data": [[12], [20], [6], [8]]}],
        [{"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?", "answer": 8}, {"k": "datatable", "cols": ["Total"], "rows": ["Apple", "Banana", "Grape", "Orange"], "data": [[12], [20], [6], [8]]}],
        [{"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?", "answer": 8}, {"k": "datatable", "cols": ["Total"], "rows": ["Apple", "Banana", "Grape", "Orange"], "data": [[12], [20], [6], [8]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Apple and grape", "value": 18}, {"label": "Orange", "value": 8}], "diff": "?"}, {"k": "column", "op": "-", "a": 18, "b": 8, "mode": "steps"}],
    ],
    "exit": [
        [{"k": "bargraph", "cats": ["Mon", "Tue", "Wed", "Thu", "Fri"], "vals": [7, 4, 5, 0, 3], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wed", "value": 5}, {"label": "Fri", "value": 3}], "diff": "?", "answer": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["Mon", "Tue", "Wed", "Thu", "Fri"], "data": [[7], [4], [5], [0], [3]]}],
        [{"k": "bargraph", "cats": ["Mon", "Tue", "Wed", "Thu", "Fri"], "vals": [7, 4, 5, 0, 3], "step": 2}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4], "labels": ["Mon", "Tue"], "answer": 11}, {"k": "datatable", "cols": ["Total"], "rows": ["Mon", "Tue", "Wed", "Thu", "Fri"], "data": [[7], [4], [5], [0], [3]]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 9, "cols": 6, "showTotal": True}, {"k": "array", "rows": 9, "cols": 6, "showTotal": True}),
        ({"k": "clock", "time": "6:00", "digital": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}),
        ({"k": "perimeter", "sides": [6, 6, 6, 6], "show": "perimeter", "units": "cm"}, {"k": "grid", "cols": 6, "rows": 6}),
        ({"k": "pvchart", "digits": 503}, {"k": "numberline", "from": 220, "to": 510, "step": 10, "labels": "ends", "marks": [503], "jumps": [[503, 303, "−200"], [303, 233, "−70"], [233, 227, "−6"]]}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "4", "value": 4}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "4", "value": 4}], "diff": "?"}),
        ({"k": "bargraph", "cats": ["A"], "vals": [6], "step": 2}, {"k": "datatable", "cols": ["Total"], "rows": ["A"], "data": [[6]]}),
        ({"k": "compare", "a": 13, "b": 6}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "marks": [6, 13]}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon", "value": 7}, {"label": "Fri", "value": 3}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Mon", "value": 7}, {"label": "Fri", "value": 3}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 5, 0, 3], "answer": 19}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 5, 0, 3], "answer": 19}),
    ],
    "wedo": [
        ({"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}, {"k": "barchart", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "step": 2}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "A", "value": 6}, {"label": "C", "value": 13}], "diff": "?"}, {"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 6, 13, 7], "answer": 32}, {"k": "picturegraph", "mode": "picture", "cats": ["Team A", "Team B", "Team C", "Team D"], "vals": [6, 6, 13, 7], "key": 4, "unit": "points"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Green", "value": 13}, {"label": "Blue", "value": 8}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Green", "value": 13}, {"label": "Blue", "value": 8}], "diff": "?"}),
    ],
    "youdo": [
        ({"k": "bargraph", "cats": ["Apple", "Banana", "Grape", "Orange"], "vals": [12, 20, 6, 8], "step": 2}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?", "answer": 8}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Banana", "value": 20}, {"label": "Apple", "value": 12}], "diff": "?"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Orange", "value": 8}, {"label": "Grape", "value": 6}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Orange", "value": 8}, {"label": "Grape", "value": 6}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 20, 6, 8], "answer": 46}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 20, 6, 8], "answer": 46}),
        ({"k": "compare", "a": 12, "b": 8}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Apple", "value": 12}, {"label": "Orange", "value": 8}], "diff": "?", "answer": 4}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [12, 8], "answer": 20}),
        ({"k": "sharemat", "total": 46, "groups": 2, "mode": "share", "answer": 23}, {"k": "barmodel", "mode": "share", "total": 46, "groups": 2, "each": "?", "answer": 23}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Apple and grape", "value": 18}, {"label": "Orange", "value": 8}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Apple and grape", "value": 18}, {"label": "Orange", "value": 8}], "diff": "?"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "Wed", "value": 5}, {"label": "Fri", "value": 3}], "diff": "?"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wed", "value": 5}, {"label": "Fri", "value": 3}], "diff": "?"}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4], "answer": 11}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4], "answer": 11}),
    ],
})
