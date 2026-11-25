"""Grade 2 · Draw bar charts.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 4 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). A bar graph shows each total as a bar up to its number on the scale. The scale starts
at 0 and goes up in equal steps (1s or 2s here); it must fit the greatest total. Bars are the same width with the same
gaps. Fixed words: bar graph, scale, axis (the site title keeps "bar charts"). Simplified for Grade 2 (SPED / ELL).
CCSS test types added (gaps_by_lesson, G2 MD test Q11 and G3 MD Q3 pattern, 2.MD.D.10): draw a bar graph from a table,
then the total and how many more (You Do, with a working grid). Test formats: 3-option multiple choice, True / False,
"Explain". Year build yb55. The site lists this title in G2 W25."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc, nc, W, choices, tally, bar_graph,
                        pic_graph, ttable, clock)

GRID = lambda c=8, r=8: {"k": "grid", "cols": c, "rows": r}
NL = lambda a, b, s=1: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
CT = lambda n: {"k": "counters", "n": n, "rows": 5}


def tab_graph(cats, vals, top, step=1, heads=("Choice", "Children"), **k):
    """the data table beside an empty bar graph to draw on."""
    return W(svg.side_by_side(ttable(list(heads), [[c, v] for c, v in zip(cats, vals)], w0=130, w=130, rh=50, fs=26),
                              bar_graph(cats, [None] * len(cats), top, step, H=240, cw=80, gap=26, **k), gap=30))


WARM4 = [
    calc("9 + 6 =", "15", "Addition facts", "fluency"),
    Wm(wq("How many chose cat?", pic_graph(["Cat", "Dog"], [4, 6], per=6)) + big("{B}"), "4", "Read the Cat row.", "Picture graphs", "last week"),
    calc("25 dh + 5 dh =", "30 dh", "Money", "last month"),
    calc("52 − 18 =", "34", "Subtract 2-digit numbers", "last term"),
]

L = dict(
    id="G2_Draw_bar_charts", warm_h=30, check_h=46,
    tools=["barchart", "datatable", "numberline", "counters", "ruler"],
    grade="Grade 2",
    title="Draw bar charts",
    ican="I can draw a bar graph from a table.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 4",
    prereq=[
        dict(q=wq("Count the tally marks.", tally(9, h=60, step=16, gx=26)) + big("{B}"), a="9", slide="How many tally marks?"),
        dict(q=big("Count in 2s.") + fr("2, 4, {B}, {B}"), a="6, 8", slide="2, 4, ___, ___"),
        dict(q=wq("How many chose red?", bar_graph(["Red", "Blue"], [5, 3], 6, H=180, cw=80)) + big("{B}"), a="5", slide="Read the red bar."),
    ],
    intro=dict(
        vocab=[("bar graph", "a graph with bars to show data"), ("scale", "the numbers up the side"), ("axis", "a labeled side of the graph")],
        svg=bar_graph(["Red", "Blue", "Green"], [4, 6, 3], 8, ylab="Children"),
        rule="Find the number on the scale. Draw the bar up to that line. Same width, same gap.",
        stem="The scale goes up in ___. This bar reaches ___.",
    ),
    ido=[
        dict(prompt="Draw the bar for Green. 3 children chose green.", svg=bar_graph(["Red", "Blue", "Green"], [4, 6, None], 8), work="", a="a bar up to 3"),
        dict(prompt="Draw the bars. Use the table.", svg=tab_graph(["Apple", "Pear", "Plum"], [5, 2, 4], 6), work="", a="bars to 5, 2 and 4"),
        dict(prompt="The scale goes up in 2s. Draw a bar for Car: 7.", svg=bar_graph(["Bus", "Car"], [6, None], 10, step=2), work="",
             a="a bar halfway between 6 and 8"),
    ],
    wedo=[
        dict(wide=True, prompt="Draw the bars. Use the table.", svg=tab_graph(["Sun", "Rain", "Wind"], [3, 5, 1], 6, heads=("Weather", "Days")), work="",
             a="bars to 3, 5 and 1"),
        dict(prompt="The scale goes up in 2s. Write the missing numbers.", svg=bar_graph(["Red", "Blue"], [6, 4], 10, step=2, scale=False), work="",
             a="2, 4, 6, 8, 10"),
        dict(prompt="The greatest total is 9. The scale goes from 0 to 5. Circle True or False: all the data fits.", work=TF,
             a="False. 9 is greater than 5."),
        dict(prompt="Circle True or False. The bars must be the same width.", svg=bar_graph(["A", "B", "C"], [3, 5, 2], 6, H=200, cw=70), work=TF,
             a="True. Only the height shows the total."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the bar for Fish. 4 children chose fish.", svg=bar_graph(["Cat", "Dog", "Fish"], [5, 3, None], 6), work="", a="a bar up to 4"),
        dict(stars=1, prompt="Draw the bar for Blue. 2 children chose blue.", svg=bar_graph(["Red", "Blue", "Green"], [6, None, 4], 8), work="", a="a bar up to 2"),
        dict(stars=1, prompt="How many chose Dog?", svg=bar_graph(["Cat", "Dog", "Fish"], [4, 7, 2], 8), work=big("{B} children"), a="7"),
        dict(stars=2, wide=True, prompt="Draw the bars. Use the table.", svg=tab_graph(["Red", "Blue", "Yellow", "Green"], [3, 6, 4, 1], 8, heads=("Color", "Children")),
             work="", a="bars to 3, 6, 4 and 1"),
        dict(stars=2, prompt="The scale goes up in 2s. Draw a bar for Run: 5.", svg=bar_graph(["Swim", "Run"], [8, None], 10, step=2), work="",
             a="a bar halfway between 4 and 6"),
        dict(stars=2, prompt="Tiny drew the graph. Circle the wrong bar.",
             svg=svg.side_by_side(ttable(["Way", "Children"], [["Bus", 4], ["Car", 6], ["Walk", 3]], w0=110, w=130, rh=50, fs=26),
                                  bar_graph(["Bus", "Car", "Walk"], [4, 6, 5], 7, H=230, cw=64, gap=20), gap=24),
             work=choices(["Bus", "Car", "Walk"]), a="Walk (it shows 5, the table says 3)"),
        dict(stars=3, wide=True, prompt="Draw the bars. Use the table.", svg=tab_graph(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], 8, heads=("Color", "Votes")),
             work="", a="bars to 6, 7, 5 and 2"),
        dict(stars=3, prompt="1. How many votes in all? 2. How many more chose Yellow than Red?",
             svg=bar_graph(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], 8, cw=70, gap=24), work=frs("1. {B} votes", "2. {B} more"),
             a="20; 5", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Draw the bar for Pear. 5 children chose pear.", svg=bar_graph(["Apple", "Pear"], [3, None], 6, H=220), work="", a="a bar up to 5"),
        dict(wide=True, prompt="How many more chose Red than Blue?", svg=bar_graph(["Red", "Blue"], [7, 4], 8, H=200), work=big("{B} more"), a="3"),
    ],
)
L["student_intro"] = "In this lesson we will draw bar graphs. We use the scale to make each bar the right height."
finish_warm(L, WARM4, "Give counters for box 1 and box 2, dirham coins for box 3 and base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 4 · Draw bar charts"
L["guide_url"] = "https://drive.google.com/file/d/16DAp2xslJ9X6mxCVQmFUxHxDGUCvqtW_/view"
L["guide"] = guide(
    one="A bar graph shows each total as a bar up to its number on the scale: “The scale goes up in ___. This bar reaches ___.”",
    dnm="the scale starts at 0, goes up in equal steps and must fit the greatest total. Bars are the same width with the same gaps.",
    model="Squared paper and a ruler: line the ruler up with the number, draw the top of the bar, then the sides.",
    avoid="“bar chart” in teacher talk (say bar graph); counting squares instead of reading the scale; scales that do not fit.",
    strands=["addition facts (fluency)", "picture graphs (last week)", "money (last month)", "subtract 2-digit numbers (last term)"],
    checks=["Reads 9 in tally marks.", "Counts in 2s.", "Reads a bar."],
    gate="if reading a bar is not secure, read the intro graph together with a ruler across from each bar top.",
    vocab=[("bar graph", "bars show the data"), ("scale", "the numbers up the side"), ("axis", "a labeled side")],
    words=["“Find the number on the scale.”", "“Line up the ruler, draw the top, then the sides.”", "“Same width, same gap.”"],
    routine="Read the total, find it on the scale, draw the top with a ruler, draw the sides, check.",
    route=["Read a bar graph: label, scale, bar top.", "Draw one bar on a scale in 1s.", "Draw all the bars from a table.",
           "Scale in 2s: an odd number is halfway.", "Does the scale fit the greatest total?", "Answer questions: in all, how many more."],
    ido_watch=["<b>Draws the bar to the wrong line:</b> “Ruler across from the number.”", "<b>Bars of different widths:</b> “Count 2 squares wide every time.”"],
    talk="Partner A reads a total from the table; partner B points to it on the scale; both say “This bar reaches ___.”",
    wedo_watch=["<b>Writes 1, 2, 3 on a scale in 2s:</b> “Count in 2s up the side.”", "<b>Thinks wider bars mean more:</b> “Only the height shows the total.”"],
    stuck="Use a ruler across the graph from the number; put a dot, then draw the bar to the dot.",
    indep="Check every student's first ★ problem within 2 minutes. Give each student a ruler.",
    skip="Protect: draw one bar and all the bars from a table on a scale in 1s. Leave scales in 2s and the Explain until it is secure.",
    exits=["a bar up to 5.", "3 more."],
    show="Show a graph with one bar too tall. “Does this bar match the table? How do you know?” (No: it reaches 5, the table says 3.)",
    stems="“The scale goes up in ___. This bar reaches ___, so ___ children chose ___.”",
    support="Grid paper, rulers, counters, the class tally chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: bar graph, scale, axis.",
                      point="The height of a bar is read from the scale, so the bar shows the total like a tower of counters.",
                      ell="Point up the side: “scale”. Run a finger along the bottom: “axis”. Students point and say.",
                      student="“The scale goes up in 1s. This bar reaches 6.” Rehearse: choral, partner, on your own.",
                      tier2="Build a tower of cubes for each total next to the graph first.",
                      watch="Students who count squares above the bar. Response: “Read the scale across from the top.”")

attach(L, {
    "prereq": [
        N("In this problem we read tally marks.", "1 group of 5 and 4 more: 9.", ["Count the group: 5.", "Count on: 6, 7, 8, 9."], "Frame: “There are 9 marks.”",
          "Count in 5s, then 1s.", "Writing 5. Response: “Count the ones too.”", tools=[{"k": "tally", "n": 9, "hide": True}, NL(0, 10)]),
        N("In this problem we count in 2s.", "Each step is 2: 6, 8.", ["Say 2, 4.", "Keep going: 6, 8."], "Frame: “2, 4, 6, 8.”", "Use a number line.",
          "Writing 5, 6. Response: “Jump 2.”", tools=[NL(0, 10, 2)]),
        N("In this problem we read a bar.", "Look across from the top of the Red bar: 5.", ["Find the Red bar.", "Look across to the scale.", "Read 5."],
          "Frame: “5 children chose red.”", "Lay a ruler across the bar top.", "Reading Blue. Response: “Find the label first.”", tools=[{"k": "barchart", "cats": ["Red", "Blue"], "vals": [5, 3], "step": 1, "max": 6}]),
    ],
    "ido": [
        N("In this problem we draw one bar.", "3 on the scale: the bar top is on the 3 line.", ["Find 3 on the scale.", "Draw the top with a ruler.", "Draw the sides down to 0."],
          "Frame: “The Green bar reaches 3.”", "Put a dot on the 3 line first.", "Drawing to 4. Response: “Ruler across from 3.”",
          say="“Line up the ruler, draw the top, then the sides.”", tools=[{"k": "barchart", "cats": ["Red", "Blue", "Green"], "vals": [4, 6, 0], "step": 1, "max": 8}]),
        N("In this problem we draw from a table.", "Each row of the table gives one bar: 5, 2, 4.", ["Read a row.", "Find the number on the scale.", "Draw the bar. Do the next row."],
          "Frame: “5 children chose apple, so the bar reaches 5.”", "Tick each row when its bar is drawn.", "Mixing up the order. Response: “Match the label.”",
          tools=[{"k": "datatable", "cols": ["Children"], "rows": ["Apple", "Pear", "Plum"], "data": [[5], [2], [4]], "corner": "Choice"}, {"k": "barchart", "cats": ["Apple", "Pear", "Plum"], "vals": [0, 0, 0], "step": 1, "max": 6}]),
        N("In this problem the scale goes up in 2s.", "7 is not on the scale; it is halfway between 6 and 8.", ["Find 6 and 8.", "Go halfway.", "Draw the bar top there."],
          "Frame: “7 is halfway between 6 and 8.”", "Count in 1s between the lines with a finger.", "Drawing to the 7th line (14). Response: “Read the numbers, not the lines.”",
          student="“The scale goes up in 2s.”", tools=[{"k": "barchart", "cats": ["Bus", "Car"], "vals": [6, 0], "step": 2, "max": 10}, NL(0, 10, 1)]),
    ],
    "wedo": [
        N("In this problem we draw 3 bars.", "Sun 3, Rain 5, Wind 1 on a scale in 1s.", ["Read each row.", "Find the number.", "Draw each bar, same width."],
          "Frame: “The Rain bar reaches 5.”", "Tick each row.", "Unequal widths. Response: “Same width, same gap.”", tools=[{"k": "datatable", "cols": ["Days"], "rows": ["Sun", "Rain", "Wind"], "data": [[3], [5], [1]], "corner": "Weather"}, {"k": "barchart", "cats": ["Sun", "Rain", "Wind"], "vals": [0, 0, 0], "step": 1, "max": 6}]),
        N("In this problem we write a scale.", "The scale goes up in 2s from 0: 2, 4, 6, 8, 10.", ["Start at 0.", "Count in 2s up the side.", "Write each number."],
          "Frame: “The scale goes up in 2s.”", "Use a number line in 2s.", "Writing 1, 2, 3. Response: “Count in 2s.”", tools=[{"k": "barchart", "cats": ["Red", "Blue"], "vals": [6, 4], "step": 2, "max": 10}, NL(0, 10, 2)]),
        N("In this problem we check the scale.", "The scale stops at 5, so a total of 9 does not fit.", ["Find the greatest total: 9.", "Find the top of the scale: 5.", "9 &gt; 5: False."],
          "Frame: “It does not fit. 9 is greater than 5.”", "Show a scale to 5 and try to draw 9.", "Circling True. Response: “Where would the 9 bar stop?”", tools=[NL(0, 10)]),
        N("In this problem we check a rule.", "Only the height shows the total, so all bars are the same width.", ["Look at the bars.", "Circle True."],
          "Frame: “The bars are the same width.”", "Compare 2 bars with a ruler.", "Circling False. Response: “Does a wide bar mean more?”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [3, 5, 2], "step": 1, "max": 6}]),
    ],
    "youdo": [
        N("In this problem we draw one bar.", "The Fish bar reaches 4.", ["1. Find 4.", "2. Draw the top.", "3. Draw the sides."], "Frame: “The Fish bar reaches 4.”",
          "Put a dot on the 4 line.", "Drawing to 5. Response: “Ruler across from 4.”", tell="“Use a ruler.”", tools=[{"k": "barchart", "cats": ["Cat", "Dog", "Fish"], "vals": [5, 3, 0], "step": 1, "max": 6}]),
        N("In this problem we draw one bar.", "The Blue bar reaches 2.", ["1. Find 2.", "2. Draw the top.", "3. Draw the sides."], "Frame: “The Blue bar reaches 2.”",
          "Put a dot on the 2 line.", "A thin bar. Response: “Same width as the others.”", tell="“Same width, same gap.”", tools=[{"k": "barchart", "cats": ["Red", "Blue", "Green"], "vals": [6, 0, 4], "step": 1, "max": 8}]),
        N("In this problem we read a bar.", "Across from the Dog bar top: 7.", ["1. Find Dog.", "2. Look across to the scale."], "Frame: “7 children chose dog.”",
          "Lay a ruler across.", "Reading 6. Response: “Check the line with a ruler.”", tell="“Look across, not up.”", tools=[{"k": "barchart", "cats": ["Cat", "Dog", "Fish"], "vals": [4, 7, 2], "step": 1, "max": 8}]),
        N("In this problem we draw 4 bars.", "Red 3, Blue 6, Yellow 4, Green 1.", ["1. Read each row.", "2. Find the number.", "3. Draw the bar."],
          "Frame: “The Blue bar reaches 6.”", "Tick each row.", "Skipping a row. Response: “4 rows, 4 bars.”", tell="“Tick each row when it is done.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["Red", "Blue", "Yellow", "Green"], "data": [[3], [6], [4], [1]], "corner": "Color"}, {"k": "barchart", "cats": ["Red", "Blue", "Yellow", "Green"], "vals": [0, 0, 0, 0], "step": 1, "max": 8}]),
        N("In this problem the scale goes up in 2s.", "5 is halfway between 4 and 6.", ["1. Find 4 and 6.", "2. Go halfway.", "3. Draw the bar."],
          "Frame: “5 is halfway between 4 and 6.”", "Count 4, 5, 6 along the side.", "Drawing to the 10 line. Response: “Read the numbers.”",
          tell="“Odd numbers go halfway.”", tools=[{"k": "barchart", "cats": ["Swim", "Run"], "vals": [8, 0], "step": 2, "max": 10}, NL(0, 10)]),
        N("In this problem we check Tiny's graph.", "The Walk bar reaches 5, but the table says 3.", ["1. Read each row.", "2. Check each bar.", "3. Circle Walk."],
          "Frame: “The Walk bar is wrong. It should reach 3.”", "Check one bar at a time with a ruler.", "Circling Car. Response: “Car is 6 in the table. Is the bar 6?”",
          tell="“Check every bar with the table.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["Bus", "Car", "Walk"], "data": [[4], [6], [3]], "corner": "Way"}, {"k": "barchart", "cats": ["Bus", "Car", "Walk"], "vals": [4, 6, 5], "step": 1, "max": 7}]),
        N("In this problem we draw 4 bars.", "Blue 6, Yellow 7, Green 5, Red 2.", ["1. Read each row.", "2. Find the number on the scale.", "3. Draw the bar."],
          "Frame: “The Yellow bar reaches 7.”", "Tick each row when its bar is drawn.", "Skipping a row. Response: “4 rows, 4 bars.”",
          tell="“Same width, same gap.”", tools=[{"k": "datatable", "cols": ["Votes"], "rows": ["Blue", "Yellow", "Green", "Red"], "data": [[6], [7], [5], [2]], "corner": "Color"}, {"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [0, 0, 0, 0], "step": 1, "max": 8}]),
        N("In this problem there are 2 questions.", "In all: 6 + 7 + 5 + 2 = 20. Yellow − Red: 7 − 2 = 5.", ["1. Add all the bars: 20.", "2. Compare Yellow and Red: 5."],
          "Frame: “20 votes in all. 5 more chose yellow.”", "Add on the grid: 6 + 7 = 13, 13 + 5 = 18, 18 + 2 = 20.", "Adding 7 + 2 for how many more. Response: “Compare: find the difference.”",
          tell="“Use the grid to add.”", reveals="Answers test-style questions from a bar graph. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "step": 1, "max": 8}, NL(0, 20)]),
    ],
    "exit": [
        N("In this problem we draw one bar.", "The Pear bar reaches 5.", ["Use a ruler."], "Read the question aloud.", "Read aloud; no prompting.",
          "Wrong height. Note it.", reveals="Draws a bar to the right height.", tools=[{"k": "barchart", "cats": ["Apple", "Pear"], "vals": [3, 0], "step": 1, "max": 6}]),
        N("In this problem we compare 2 bars.", "7 − 4 = 3 more.", ["Read both bars."], "Read the question aloud.", "Read aloud.",
          "Writing 11 (adding). Note it.", reveals="Reads and compares bars.", tools=[{"k": "barchart", "cats": ["Red", "Blue"], "vals": [7, 4], "step": 1, "max": 8}]),
    ],
})
