"""Grade 2 · Collect and represent data.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 5 teaching slides, worksheet, answers, true / false and its Guide D
teaching guide (Curriculum Hub). Collect data with one clear question and set choices; make 1 tally mark for each
answer in groups of 5; then show the totals as a picture graph (key: 1 circle = 1 child) or a bar graph. One key for
the whole graph; a total of 0 gets no pictures. Fixed words: tally chart, picture graph, bar graph (not picture graph or
bar chart). Simplified for Grade 2 (SPED / ELL). CCSS test type added (gaps_by_lesson, G2 MD test Q11, 2.MD.D.10):
draw a picture graph from a table, then the total and how many more (You Do, with a working grid). Test formats: True /
False, "Explain". Year build yb55. The site lists this title in G2 W25."""
import svg
from defs._yb55 import (N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, nc, W, choices, tally, dtable,
                        pic_graph, bar_graph, ttable, mixed, clock, pg_draw, vis)

GRID = lambda c=10, r=6: {"k": "grid", "cols": c, "rows": r}
CT = lambda n: {"k": "counters", "n": n, "rows": 5}
NL = lambda a, b, s=1: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}


def tchart(rows, tw=250, nw=120, cw=170, total=True):
    """a tally chart to fill: rows = [(name, tally or None, total or None)]."""
    heads = ["Choice", "Tally", "Total"] if total else ["Choice", "Tally"]
    data = [[n, (("t", t) if t else ("",)) if isinstance(t, int) else t] + ([v] if total else []) for n, t, v in rows]
    return dtable(heads, data, widths=[cw, tw, nw][:len(heads)], rh=56, fs=28)


WARM4 = [
    calc("8 + 7 =", "15", "Addition facts", "fluency"),
    Wm(wq("How many more chose red than blue?", pic_graph(["Red", "Blue"], [6, 4], per=6)) + big("{B} more"), "2", "How many more chose red than blue?", "Picture graphs", "last week"),
    calc("50 dh + 25 dh =", "75 dh", "Money", "last month"),
    calc("46 + 27 =", "73", "Add 2-digit numbers", "last term"),
]

L = dict(
    id="G2_Collect_and_represent_data", warm_h=30, check_h=46,
    tools=["tally", "pictogram", "barchart", "counters", "numberline", "objects"],
    grade="Grade 2",
    title="Collect and represent data",
    ican="I can collect data in a tally chart and show it in a graph.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 5",
    prereq=[
        dict(q=wq("Count the tally marks.", tally(11, h=60, step=16, gx=26)) + big("{B}"), a="11", slide="How many tally marks?"),
        dict(q=big("Count in 5s.") + fr("5, 10, {B}, {B}"), a="15, 20", slide="5, 10, ___, ___"),
        dict(q=wq("How many chose blue?", pic_graph(["Red", "Blue"], [4, 6], per=7)) + big("{B}"), a="6", slide="How many chose blue?"),
    ],
    intro=dict(
        vocab=[("tally chart", "1 mark for each answer, in groups of 5"), ("data", "the facts we collect"), ("key", "what 1 picture means")],
        svg=tchart([("Red", 4, 4), ("Blue", 2, 2), ("Green", 7, 7)]),
        rule="Ask 1 question. Make 1 tally mark for each answer. Show the totals in a graph.",
        stem="I asked ___. ___ children chose ___.",
    ),
    ido=[
        dict(prompt="Make a tally chart for the shapes.", svg=mixed([("square", 5), ("circle", 3), ("triangle", 4)], per=6, s=56),
             work=vis(W(tchart([("square", None, None), ("circle", None, None), ("triangle", None, None)], tw=220))), a="square 5, circle 3, triangle 4"),
        dict(prompt="Draw a picture graph. 1 circle = 1 child.", svg=pg_draw(["Red", "Blue", "Green"], [4, 2, 3], head=("Choice", "Children")),
             work="", a="4, 2 and 3 circles"),
    ],
    wedo=[
        dict(prompt="Count the tally marks. Write the totals.", svg=tchart([("Cat", 7, None), ("Dog", 5, None), ("Fish", 0, None), ("Bird", 3, None)]),
             work="", a="7, 5, 0, 3"),
        dict(prompt="Draw a picture graph. 1 circle = 1 child.", svg=pg_draw(["Swim", "Run", "Jump"], [5, 3, 6], head=("Choice", "Children")),
             work="", a="5, 3 and 6 circles"),
        dict(prompt="Use the picture graph. 1. How many children in all? 2. How many more chose Jump than Run?",
             svg=pic_graph(["Swim", "Run", "Jump"], [5, 3, 6], per=6), work=frs("1. {B} children", "2. {B} more"), a="14; 3", multistep=True),
        dict(prompt="Majid says: “Each row needs a different key picture.” Circle True or False.", svg=pic_graph(["Bus", "Car"], [3, 5], per=6), work=TF,
             a="False. One key is for the whole graph."),
    ],
    youdo=[
        dict(stars=1, prompt="Show 8 with tally marks.", svg=dtable(["Tally", "Total"], [[None, 8]], widths=[320, 120], rh=80, fs=30), work="",
             a="1 group of 5 and 3 more"),
        dict(stars=1, prompt="Count the tally marks. Write the totals.", svg=tchart([("Apple", 6, None), ("Pear", 9, None)]), work="", a="6; 9"),
        dict(stars=1, prompt="How many chose blue?", svg=pic_graph(["Red", "Blue", "Green"], [3, 5, 2], per=6), work=big("{B} children"), a="5"),
        dict(stars=2, prompt="Draw a picture graph. 1 circle = 1 child.", svg=pg_draw(["Bus", "Car", "Walk"], [4, 6, 2], head=("Choice", "Children")),
             work="", a="4, 6 and 2 circles"),
        dict(stars=2, prompt="Make a tally chart for the shapes.", svg=mixed([("circle", 6), ("star", 4)], per=5, s=56),
             work=vis(W(tchart([("circle", None, None), ("star", None, None)], tw=220))), a="circle 6, star 4"),
        dict(stars=2, prompt="1. How many children in all? 2. How many more chose Dog than Cat?", svg=pic_graph(["Cat", "Dog", "Fish"], [4, 7, 2], per=7),
             work=frs("1. {B} children", "2. {B} more"), a="13; 3", multistep=True),
        dict(stars=3, wide=True, prompt="Draw a picture graph. 1 circle = 1 vote.",
             svg=pg_draw(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], key="1 vote", head=("Color", "Votes")), work="", a="6, 7, 5 and 2 circles"),
        dict(stars=3, prompt="1. How many children voted? 2. How many more chose Yellow than Red?",
             svg=pic_graph(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], per=7, key="1 vote"), work=frs("1. {B} children", "2. {B} more"),
             a="20; 5", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="Show 13 with tally marks.", svg=dtable(["Tally", "Total"], [[None, 13]], widths=[360, 120], rh=80, fs=30), work="",
             a="2 groups of 5 and 3 more"),
        dict(wide=True, prompt="In a picture graph, 1 circle = 1 child. How many circles show 5 children?", work=big("{B} circles"), a="5"),
    ],
)
L["student_intro"] = "In this lesson we will collect data in a tally chart. Then we show it in a picture graph."
finish_warm(L, WARM4, "Give counters for box 1 and box 2, dirham coins for box 3 and base 10 blocks for box 4.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 5 · Collect and represent data"
L["guide_url"] = "https://drive.google.com/file/d/1Wb33TtFCrGJkXoSTnLt0_YShZpzDrwQx/view"
L["guide"] = guide(
    one="Collect data with 1 question and set choices, make 1 tally mark for each answer in groups of 5, then show the totals in a picture graph or bar graph.",
    dnm="1 mark for each answer, cross each one off so none is counted twice. One key for the whole picture graph. A total of 0 gets no pictures.",
    model="Tally chart (groups of 5) next to a picture graph with the key 1 circle = 1 child.",
    avoid="“picture graph” and “bar chart” (say picture graph and bar graph); open questions with no set choices; a different key for each row.",
    strands=["addition facts (fluency)", "picture graphs (last week)", "money (last month)", "add 2-digit numbers (last term)"],
    checks=["Reads 11 in tally marks.", "Counts in 5s.", "Reads a picture graph."],
    gate="if tally marks in groups of 5 are not secure, tally a set of shapes together, crossing each one off.",
    vocab=[("tally chart", "1 mark for each answer, groups of 5"), ("data", "the facts we collect"), ("key", "what 1 picture means")],
    words=["“1 mark for each answer. Cross it off.”", "“The 5th mark goes across.”", "“What does 1 circle mean?”"],
    routine="Ask, tally (cross off), count in 5s, write the total, draw the graph, read it back.",
    route=["Ask 1 question with set choices.", "1 tally mark for each answer; cross each one off.", "Groups of 5; count in 5s for the total.",
           "Picture graph: 1 circle = 1 child, one key.", "A total of 0: leave the row empty.", "Read the graph: in all, how many more."],
    ido_watch=["<b>Counts a shape twice:</b> “Cross it off when you tally it.”", "<b>Draws 5 separate marks:</b> “The 5th mark goes across.”"],
    talk="Partner A reads a choice; partner B makes the tally mark; swap. Then both say “___ children chose ___.”",
    wedo_watch=["<b>Draws a picture for 0:</b> “No one chose fish. Leave it empty.”", "<b>Adds for how many more:</b> “Compare: 6 is how many more than 3?”"],
    stuck="Give the question and choices ready-made; students only tally and draw.",
    indep="Check every student's first ★ problem within 2 minutes. Keep the intro tally chart on display.",
    skip="Protect: tally, total, draw a picture graph. Leave the in-all and how-many-more questions until it is secure.",
    exits=["2 groups of 5 and 3 more.", "5 circles."],
    show="Show a picture graph with a different picture in each row. “Majid says each row needs its own key. True or false?” (False: one key.)",
    stems="“I asked ___. ___ children chose ___.” “On my key, 1 circle means 1 child.”",
    support="Shape cards to tally, counters, grid paper, a class survey question with 3 choices.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tally chart, data, key.",
                      point="A tally mark stands for 1 answer, and groups of 5 let us count fast in 5s; a graph shows the same totals as a picture.",
                      ell="Draw 4 marks and 1 across: “a group of 5”. Point to the key: “1 circle means 1 child”.",
                      student="“I asked what color you like. 4 children chose red.” Rehearse: choral, partner, on your own.",
                      tier2="Give shape cards to move into piles before tallying.",
                      watch="Students who draw 5 marks in a row. Response: “The 5th mark goes across.”")

attach(L, {
    "prereq": [
        N("In this problem we read tally marks.", "2 groups of 5 and 1 more: 5, 10, 11.", ["Count the groups in 5s.", "Add the ones."],
          "Frame: “There are 11 marks.”", "Count in 5s on fingers.", "Counting each mark one by one and losing count. Response: “Count in 5s.”", tools=[{"k": "tally", "n": 11, "hide": True}, NL(0, 15)]),
        N("In this problem we count in 5s.", "Each jump is 5: 15, 20.", ["Say 5, 10.", "Keep going: 15, 20."], "Frame: “5, 10, 15, 20.”",
          "Use a number line.", "Writing 11, 12. Response: “Jump 5 each time.”", tools=[NL(0, 20, 5)]),
        N("In this problem we read a picture graph.", "1 circle = 1 child. Blue has 6 circles.", ["Find the Blue row.", "Count the circles."],
          "Frame: “6 children chose blue.”", "Touch each circle.", "Reading the red row. Response: “Find Blue first.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [4, 6], "key": 1, "unit": "child"}, CT(6)]),
    ],
    "ido": [
        N("In this problem we make a tally chart.", "1 mark for each shape; cross each shape off so none is counted twice.", ["Pick a shape. Cross it off.", "Make 1 mark in its row.", "Count the marks. Write the totals."],
          "Frame: “5 shapes are squares.”", "Give shape cards to move as they tally.", "Counting a shape twice. Response: “Cross it off.”",
          say="“1 mark for each answer. Cross it off.”", tools=[{"k": "tally", "cats": ["square", "circle", "triangle"], "counts": [0, 0, 0]}, {"k": "objects"}, CT(12)]),
        N("In this problem we draw a picture graph.", "1 circle = 1 child, so Red gets 4 circles, Blue 2, Green 3.", ["Read the table row.", "Draw that many circles.", "Line them up."],
          "Frame: “4 children chose red, so I draw 4 circles.”", "Put counters on the row first.", "Drawing circles of different sizes far apart. Response: “Line them up, same size.”",
          tools=[GRID(8, 4)]),
    ],
    "wedo": [
        N("In this problem we count tally marks.", "Count groups in 5s, then the ones. Fish has 0 marks: total 0.", ["Count each row.", "Write the total.", "No marks: write 0."],
          "Frame: “7 children chose cat.”", "Count in 5s with a finger.", "Leaving Fish blank. Response: “No marks is 0.”", tools=[{"k": "tally", "cats": ["Cat", "Dog", "Fish", "Bird"], "counts": [7, 5, 0, 3], "hide": True}, NL(0, 10)]),
        N("In this problem we draw a picture graph.", "Each child is 1 circle: 5, 3 and 6.", ["Read each row of the table.", "Draw the circles.", "Check: count them again."],
          "Frame: “5 children chose swim.”", "Draw on grid paper: 1 circle in each square.", "Missing the key. Response: “1 circle means 1 child.”", tools=[GRID(8, 4)]),
        N("In this problem there are 2 questions.", "In all: 5 + 3 + 6 = 14. How many more: 6 − 3 = 3.", ["1. Add all the rows: 14.", "2. Compare Jump and Run: 6 − 3 = 3."],
          "Frame: “14 children in all. 3 more chose Jump.”", "Match Jump and Run circles 1 to 1; count the extra.", "Adding 6 + 3 for how many more. Response: “Compare: match them.”",
          tools=[{"k": "barchart", "mode": "picture", "cats": ["Swim", "Run", "Jump"], "vals": [5, 3, 6], "key": 1, "unit": "child"}, NL(0, 15)]),
        N("In this problem we check Majid's idea.", "A key tells what 1 picture means for the whole graph. One key is enough.", ["Read Majid's words.", "Look at the key.", "Circle False."],
          "Frame: “One key is for the whole graph.”", "Point to the key, then each row.", "Circling True. Response: “Does a circle mean 1 child in every row?”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Bus", "Car"], "vals": [3, 5], "key": 1, "unit": "child"}]),
    ],
    "youdo": [
        N("In this problem we show 8 in tally marks.", "8 is a group of 5 and 3 more.", ["1. Draw 4 marks.", "2. Draw the 5th across.", "3. Draw 3 more."],
          "Frame: “8 is 5 and 3.”", "Count each mark aloud.", "Drawing 8 marks in a row. Response: “The 5th goes across.”", tell="“Make groups of 5.”", tools=[{"k": "tally", "n": 0}, NL(0, 10)]),
        N("In this problem we count tally marks.", "Apple: 5 + 1 = 6. Pear: 5 + 4 = 9.", ["1. Count the group of 5.", "2. Count on the ones.", "3. Write the totals."],
          "Frame: “6 children chose apple.”", "Count in 5s.", "Writing 5 for 6. Response: “Count the ones too.”", tell="“Count in 5s, then 1s.”", tools=[{"k": "tally", "cats": ["Apple", "Pear"], "counts": [6, 9], "hide": True}, NL(0, 10)]),
        N("In this problem we read a picture graph.", "Blue has 5 circles; 1 circle = 1 child.", ["1. Find Blue.", "2. Count the circles."], "Frame: “5 children chose blue.”",
          "Touch each circle.", "Reading Red. Response: “Find the label first.”", tell="“Find the row, then count.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [3, 5, 2], "key": 1, "unit": "child"}, CT(5)]),
        N("In this problem we draw a picture graph.", "Bus 4, Car 6, Walk 2 circles.", ["1. Read the table.", "2. Draw 1 circle for each child.", "3. Count again."],
          "Frame: “6 children came by car.”", "Draw circles in a line, same size.", "Drawing 6 in the Bus row. Response: “Check the row label.”",
          tell="“1 circle = 1 child.”", tools=[GRID(8, 4)]),
        N("In this problem we collect the data.", "Cross off each shape and tally it: 6 circles, 4 stars.", ["1. Cross off a shape.", "2. Make 1 mark.", "3. Write the totals."],
          "Frame: “6 shapes are circles.”", "Cover the shapes you have counted.", "Missing a shape. Response: “Cross each one off.”", tell="“Cross off every shape.”",
          tools=[{"k": "tally", "cats": ["circle", "star"], "counts": [0, 0]}, CT(10)]),
        N("In this problem there are 2 questions.", "In all: 4 + 7 + 2 = 13. How many more: 7 − 4 = 3.", ["1. Add the rows: 13.", "2. Compare Dog and Cat: 7 − 4 = 3."],
          "Frame: “13 children in all. 3 more chose Dog.”", "Match Dog and Cat circles.", "Writing 11 (7 + 4) for how many more. Response: “Compare, do not add.”",
          tell="“Put together: add. Compare: find the gap.”", tools=[{"k": "barchart", "mode": "picture", "cats": ["Cat", "Dog", "Fish"], "vals": [4, 7, 2], "key": 1, "unit": "child"}, NL(0, 15)]),
        N("In this problem we draw a picture graph.", "1 circle = 1 vote: 6, 7, 5 and 2 circles.", ["1. Read each row.", "2. Draw that many circles.", "3. Count again."],
          "Frame: “7 children chose yellow, so I draw 7 circles.”", "Put counters in the row first.", "Drawing different sizes. Response: “Same size, in a line.”",
          tell="“1 circle for each vote.”", tools=[GRID(10, 5)]),
        N("In this problem there are 2 questions.", "In all: 6 + 7 + 5 + 2 = 20. Yellow − Red: 7 − 2 = 5.", ["1. Add all the rows: 20.", "2. Compare Yellow and Red: 5."],
          "Frame: “20 children voted. 5 more chose yellow.”", "Add on the grid: 6 + 7 = 13, 13 + 5 = 18, 18 + 2 = 20.", "Adding only 2 rows. Response: “All the rows.”",
          tell="“Use the grid for your adding.”", reveals="Answers test-style questions from a picture graph. Skip if overloaded.", tools=[{"k": "barchart", "mode": "picture", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1, "unit": "vote"}, NL(0, 20)]),
    ],
    "exit": [
        N("In this problem we show 13 in tally marks.", "2 groups of 5 and 3 more.", ["Make groups of 5."], "Read the question aloud.",
          "Read aloud; no prompting.", "13 marks in a row. Note it.", reveals="Records in groups of 5.", tools=[{"k": "tally", "n": 0}]),
        N("In this problem we use the key.", "1 circle = 1 child, so 5 circles.", ["Read the key."], "Read the question aloud.",
          "Read aloud.", "Writing 1. Note it.", reveals="Uses the key to show a total."),
    ],
})


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, TF, COL, BUN, NLJ  # noqa: E402


def _tal(cats, counts, hide=True):
    return {"k": "tally", "cats": cats, "counts": counts, "hide": hide}


def _pg(cats, vals, unit="child"):
    return {"k": "barchart", "mode": "picture", "cats": cats, "vals": vals, "key": 1, "unit": unit}


close_gaps(L, {
    "prereq": [
        S(["Make tally marks with lolly sticks: a gate of 5, a gate of 5, 1 more.", "Count: 5, 10, 11."], ["Draw the marks. Ring each gate of 5."],
          "“A gate is 5. Count in 5s, then 1s.”", [{"k": "tally", "n": 11, "hide": True}]),
        S(["Make towers of 5 cubes. Add one tower at a time.", "Count: 5, 10, 15, 20."], ["Draw a number line. Jump 5 each time."], "“Add 5 each time.”", [NLJ(0, 20, 5, [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]])]),
        S(["Put a counter on each blue picture.", "Count the counters: 6."], ["Point to the blue row. Count each picture once."], "“1 picture is 1 child.”", [_pg(["Red", "Blue"], [4, 6]), {"k": "counters", "n": 6}]),
    ],
    "ido": [
        S(["Give out shape cards: 5 squares, 3 circles, 4 triangles.", "Sort them in piles. Make a mark for each card."], ["Cross out each shape on the picture as you tally it."],
          "“1 shape, 1 mark. The 5th mark goes across.”", [_tal(["square", "circle", "triangle"], [5, 3, 4])]),
        S(["Give each child a cube to put in a row: 4, 2, 3.", "Each cube is 1 child."], ["Draw 1 circle for each child in each row. Line them up."],
          "“1 circle is 1 child. Line up the circles.”", [_pg(["A", "B", "C"], [4, 2, 3]), {"k": "grid", "cols": 8, "rows": 4}]),
    ],
    "wedo": [
        S(["Make each row with lolly sticks.", "Count the gates in 5s, then the 1s."], ["Ring each gate of 5. Write the total."], "“No marks: 0.”", [_tal(["Cat", "Dog", "Fish", "Bird"], [7, 5, 0, 3])]),
        S(["Put cubes in rows: 5, 3, 6.", "1 cube is 1 child."], ["Draw 1 circle a child. Start each row at the line."], "“1 circle is 1 child.”", [_pg(["A", "B", "C"], [5, 3, 6]), {"k": "grid", "cols": 8, "rows": 4}]),
        S(["Make the rows with cubes: 5, 3, 6.", "Push all together: 14.", "Line Jump and Run up: 3 more in Jump."], ["Count all the circles.", "Match Run and Jump circles. Count the extra ones."],
          "“How many more: match them up, count the extra.”", [_pg(["Swim", "Run", "Jump"], [5, 3, 6]), NLJ(0, 15, 1, [[3, 6, "+3"]])]),
        S(["Use the same cube for every row.", "Count each row: 3 and 5."], ["Draw the graph with one key: 1 circle = 1 child."], "“One key for the whole graph.”", [_pg(["Bus", "Car"], [3, 5])]),
    ],
    "youdo": [
        S(["Lay 8 lolly sticks: 4 up, 1 across, then 3 up."], ["Draw 4 marks, 1 across. Then 3 marks."], "“5 is a gate. 5 and 3 is 8.”", [{"k": "tally", "n": 8, "hide": True}]),
        S(["Make each row with lolly sticks.", "Count: 5, 6. Then 5, 6, 7, 8, 9."], ["Ring each gate of 5."], "“Count the gate as 5.”", [_tal(["Apple", "Pear"], [6, 9])]),
        S(["Put a counter on each blue picture. Count: 5."], ["Point to the blue row only."], "“Find the row first.”", [_pg(["Red", "Blue", "Green"], [3, 5, 2])]),
        S(["Put cubes in rows: 4, 6, 2."], ["Draw 1 circle a child. Line them up."], "“1 circle is 1 child.”", [_pg(["A", "B", "C"], [4, 6, 2]), {"k": "grid", "cols": 8, "rows": 4}]),
        S(["Give out shape cards: 6 circles, 4 stars. Sort them.", "Make a mark for each card."], ["Cross out each shape as you tally it."], "“1 shape, 1 mark.”", [_tal(["circle", "star"], [6, 4])]),
        S(["Make the rows with cubes: 4, 7, 2.", "Push all together: 13. Match Dog and Cat: 3 extra."], ["Count all the circles.", "Match Cat and Dog circles."], "“Match them, count the extra.”", [_pg(["Cat", "Dog", "Fish"], [4, 7, 2])]),
        S(["Put cubes in rows: 6, 7, 5, 2."], ["Draw 1 circle a vote. Line them up."], "“1 circle is 1 vote.”", [_pg(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], "vote"), {"k": "grid", "cols": 10, "rows": 5}]),
        S(["Make the rows with cubes. Push all together: 20.", "Line up Yellow and Red: 5 extra."], ["Count all the circles.", "Match Red and Yellow circles."], "“Match them, count the extra.”", [_pg(["Blue", "Yellow", "Green", "Red"], [6, 7, 5, 2], "vote")]),
    ],
    "exit": [
        S(["Lay 13 lolly sticks in gates of 5."], ["Draw 2 gates and 3 marks."], "“5, 10, then 3 more.”", [{"k": "tally", "n": 13, "hide": True}]),
        S(["Put out 1 cube for each of 5 children."], ["Draw 5 circles in a row."], "“1 circle for each child.”", [_pg(["Children"], [5])]),
    ],
}, [
    dict(intro="In this box we add 8 + 7.", steps=["Take 2 from 7 to make 10 with 8.", "10 + 5 = 15."], point="Make 10 first: 8 + 2 = 10, then 5 more.",
         ell="Frame: “8 + 7 = ___.”", tier2="Use 2 ten frames.", watch="Writing 14. Response: “Count on from 8.”", tools=[TF(8, 7)],
         support=S(["Put 8 and 7 counters in 2 ten frames.", "Move 2 over: 10 and 5."], ["Draw 2 ten frames. Move 2 dots."], "“8 and 2 make 10.”", [TF(8, 7)])),
    dict(intro="In this box we compare 2 rows of a picture graph.", steps=["Count red. Count blue.", "Match them up.", "Count the extra red ones."],
         point="How many more: match the pictures one to one, then count the extra.", ell="Frame: “___ more chose red.”", tier2="Put a counter on each picture.",
         watch="Writing the red total. Response: “How many more? Match them first.”", tools=[_pg(["Red", "Blue"], [6, 4])],
         support=S(["Make the 2 rows with cubes.", "Line them up. Count the extra."], ["Draw lines from each blue to a red."], "“Match, then count the extra.”", [_pg(["Red", "Blue"], [6, 4])])),
    dict(intro="In this box we add money.", steps=["50 + 25.", "50 + 20 = 70. 70 + 5 = 75.", "Write 75 dh."], point="Add the tens, then the ones.",
         ell="Frame: “50 dh and 25 dh is ___ dh.”", tier2="Use play coins.", watch="Writing 70. Response: “Add the 5 too.”", tools=[{"k": "coins", "coins": [50, 25]}],
         support=S(["Use play coins: 50 and 25.", "Count on from 50: 75."], ["Draw the 2 coins. Count on."], "“Start with 50, count on 25.”", [{"k": "coins", "coins": [50, 25]}])),
    dict(intro="In this box we add 46 + 27.", steps=["Ones: 6 + 7 = 13. Exchange 10 ones.", "Tens: 4 + 2 + 1 = 7.", "Write 73."],
         point="13 ones is 1 ten and 3 ones.", ell="Frame: “46 + 27 = ___.”", tier2="Build both numbers with base 10.",
         watch="Writing 63. Response: “Add the exchanged ten.”", tools=[COL("+", 46, 27)],
         support=S(["Build 46 and 27. 13 cubes: swap 10 for a rod.", "7 rods, 3 cubes: 73."], ["Draw sticks and dots. Ring 10 dots."], "“10 ones make 1 ten.”", [BUN(73), COL("+", 46, 27)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The tally chart first, then the bar graph of the same counts, then a picture graph.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [6, 4], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Red", "Blue"], "vals": [6, 4], "key": 1}, {"k": "tally", "cats": ["Red", "Blue"], "counts": [6, 4]}],
        [{"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 50, "to": 75, "step": 5, "labels": [50, 75], "jumps": [[50, 75, "+25"]]}],
        [{"k": "column", "op": "+", "a": 46, "b": 27, "mode": "steps"}, {"k": "bundles", "tens": 7, "ones": 3}, {"k": "base10", "a": 46, "b": 27, "op": "+"}],
    ],
    "prereq": [
        [{"k": "tally", "n": 11, "hide": True}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all"}, {"k": "hundred", "multiples": 5, "window": [1, 20]}],
        [{"k": "pictogram", "cats": ["Red", "Blue"], "vals": [4, 6], "key": 1}, {"k": "tally", "cats": ["Red", "Blue"], "counts": [4, 6]}, {"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [4, 6], "key": 1, "unit": "child"}],
    ],
    "ido": [
        [{"k": "tally", "cats": ["square", "circle", "triangle"], "counts": [0, 0, 0]}, {"k": "barchart", "cats": ["square", "circle", "triangle"], "vals": [0, 0, 0], "step": 1}, {"k": "pictogram", "cats": ["square", "circle", "triangle"], "vals": [0, 0, 0], "key": 1}],
        [{"k": "pictogram", "cats": ["A", "B", "C"], "vals": [4, 2, 3], "key": 1}, {"k": "tally", "cats": ["A", "B", "C"], "counts": [4, 2, 3]}, {"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [4, 2, 3], "key": 1, "unit": "child"}],
    ],
    "wedo": [
        [{"k": "tally", "cats": ["Cat", "Dog", "Fish", "Bird"], "counts": [7, 5, 0, 3], "hide": True}, {"k": "barchart", "cats": ["Cat", "Dog", "Fish", "Bird"], "vals": [7, 5, 0, 3], "step": 1}, {"k": "pictogram", "cats": ["Cat", "Dog", "Fish", "Bird"], "vals": [7, 5, 0, 3], "key": 1}],
        [{"k": "pictogram", "cats": ["A", "B", "C"], "vals": [5, 3, 6], "key": 1}, {"k": "tally", "cats": ["A", "B", "C"], "counts": [5, 3, 6]}, {"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [5, 3, 6], "key": 1, "unit": "child"}],
        [{"k": "pictogram", "cats": ["Swim", "Run", "Jump"], "vals": [5, 3, 6], "key": 1}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["Swim", "Run", "Jump"], "counts": [5, 3, 6]}],
        [{"k": "tally", "cats": ["Bus", "Car"], "counts": [3, 5]}, {"k": "barchart", "mode": "picture", "cats": ["Bus", "Car"], "vals": [3, 5], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Bus", "Car"], "vals": [3, 5], "key": 1}],
    ],
    "youdo": [
        [{"k": "tally", "n": 0}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}],
        [{"k": "tally", "cats": ["Apple", "Pear"], "counts": [6, 9], "hide": True}, {"k": "barchart", "cats": ["Apple", "Pear"], "vals": [6, 9], "step": 1}, {"k": "pictogram", "cats": ["Apple", "Pear"], "vals": [6, 9], "key": 1}],
        [{"k": "tally", "cats": ["Red", "Blue", "Green"], "counts": [3, 5, 2]}, {"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [3, 5, 2], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Red", "Blue", "Green"], "vals": [3, 5, 2], "key": 1}],
        [{"k": "pictogram", "cats": ["A", "B", "C"], "vals": [4, 6, 2], "key": 1}, {"k": "tally", "cats": ["A", "B", "C"], "counts": [4, 6, 2]}, {"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [4, 6, 2], "key": 1, "unit": "child"}],
        [{"k": "tally", "cats": ["circle", "star"], "counts": [0, 0]}, {"k": "barchart", "cats": ["circle", "star"], "vals": [0, 0], "step": 1}, {"k": "pictogram", "cats": ["circle", "star"], "vals": [0, 0], "key": 1}],
        [{"k": "tally", "cats": ["Cat", "Dog", "Fish"], "counts": [4, 7, 2]}, {"k": "barchart", "mode": "picture", "cats": ["Cat", "Dog", "Fish"], "vals": [4, 7, 2], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Cat", "Dog", "Fish"], "vals": [4, 7, 2], "key": 1}],
        [{"k": "pictogram", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1}, {"k": "tally", "cats": ["Blue", "Yellow", "Green", "Red"], "counts": [6, 7, 5, 2]}, {"k": "barchart", "mode": "picture", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1, "unit": "vote"}],
        [{"k": "tally", "cats": ["Blue", "Yellow", "Green", "Red"], "counts": [6, 7, 5, 2]}, {"k": "barchart", "mode": "picture", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1, "unit": "vote"}, {"k": "pictogram", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1}],
    ],
    "exit": [
        [{"k": "tally", "n": 0}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 13, "+3"]]}],
        [{"k": "pictogram", "cats": ["Children"], "vals": [5], "key": 1}, {"k": "tally", "cats": ["Children"], "counts": [5]}, {"k": "barchart", "mode": "picture", "cats": ["Children"], "vals": [5], "key": 1, "unit": "child"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}),
        ({"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [6, 4], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Red", "Blue"], "vals": [6, 4], "key": 1}),
        ({"k": "coins", "coins": [50, 25]}, {"k": "numberline", "from": 50, "to": 75, "step": 5, "labels": [50, 75], "jumps": [[50, 75, "+25"]]}),
        ([{"k": "base10", "a": 46, "b": 27, "op": "+"}, {"k": "pvchart", "digits": 46}], {"k": "bundles", "tens": 7, "ones": 3}),
    ],
    "prereq": [
        ({"k": "tally", "n": 11, "hide": True}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}),
        ({"k": "counters", "n": 6, "rows": 5}, {"k": "barchart", "mode": "picture", "cats": ["Red", "Blue"], "vals": [4, 6], "key": 1, "unit": "child"}),
    ],
    "ido": [
        ({"k": "tally", "cats": ["square", "circle", "triangle"], "counts": [5, 3, 4], "hide": True}, {"k": "objects"}),
        ({"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [4, 2, 3], "key": 1, "unit": "child"}, {"k": "grid", "cols": 8, "rows": 4}),
    ],
    "wedo": [
        ({"k": "tally", "cats": ["Cat", "Dog", "Fish", "Bird"], "counts": [7, 5, 0, 3], "hide": True}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}),
        ({"k": "grid", "cols": 8, "rows": 4}, {"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [5, 3, 6], "key": 1, "unit": "child"}),
        ({"k": "barchart", "mode": "picture", "cats": ["Swim", "Run", "Jump"], "vals": [5, 3, 6], "key": 1, "unit": "child"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}),
        ({"k": "barchart", "mode": "picture", "cats": ["Bus", "Car"], "vals": [3, 5], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Bus", "Car"], "vals": [3, 5], "key": 1}),
    ],
    "youdo": [
        ({"k": "tally", "n": 8, "hide": True}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}),
        ({"k": "tally", "cats": ["Apple", "Pear"], "counts": [6, 9], "hide": True}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}),
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "barchart", "mode": "picture", "cats": ["Red", "Blue", "Green"], "vals": [3, 5, 2], "key": 1, "unit": "child"}),
        ({"k": "grid", "cols": 8, "rows": 4}, {"k": "barchart", "mode": "picture", "cats": ["A", "B", "C"], "vals": [4, 6, 2], "key": 1, "unit": "child"}),
        ({"k": "tally", "cats": ["circle", "star"], "counts": [6, 4], "hide": True}, {"k": "counters", "n": 10, "rows": 5}),
        ({"k": "barchart", "mode": "picture", "cats": ["Cat", "Dog", "Fish"], "vals": [4, 7, 2], "key": 1, "unit": "child"}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all"}),
        ({"k": "grid", "cols": 10, "rows": 5}, {"k": "barchart", "mode": "picture", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1, "unit": "vote"}),
        ({"k": "barchart", "mode": "picture", "cats": ["Blue", "Yellow", "Green", "Red"], "vals": [6, 7, 5, 2], "key": 1, "unit": "vote"}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all"}),
    ],
    "exit": [
        ({"k": "tally", "n": 13, "hide": True}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": [0, 5, 10, 15], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 13, "+3"]]}),
        ({"k": "barchart", "mode": "picture", "cats": ["Children"], "vals": [5], "key": 1, "unit": "child"}, {"k": "pictogram", "cats": ["Children"], "vals": [5], "key": 1}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7, 'frames': 2}),
        dict(mode='tap', card='fingers', prompt='Compare the rows and point to how many more chose red than blue.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'barchart', 'mode': 'picture', 'cats': ['Red', 'Blue'], 'vals': [6, 4], 'key': 1, 'unit': 'child'}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['65 dh', '75 dh', '85 dh'], answer='75 dh', correct_when='Points to or taps 75 dh: 75 dh', tool={'k': 'coins', 'coins': [50, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 27 with your number cards.', choices=[72, 73, 74], answer=73, correct_when='Shows 73 (the number cards): 73', tool={'k': 'bundles', 'tens': 7, 'ones': 3}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Count the tally marks and point to how many.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'tally', 'n': 11, 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 15, 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'labels': 'all'}),
        dict(mode='tap', card='fingers', prompt='Read the picture graph and point to how many chose blue.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'pictogram', 'cats': ['Red', 'Blue'], 'vals': [4, 6], 'key': 1}),
    ],
    "ido": [
        dict(mode='build', prompt='Use tally marks to show a tally chart for the shapes.', correct_when='Builds it: square 5, circle 3, triangle 4', tool={'k': 'tally', 'cats': ['square', 'circle', 'triangle'], 'counts': [0, 0, 0]}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: 4, 2 and 3 circles', tool={'k': 'pictogram', 'cats': ['A', 'B', 'C'], 'vals': [4, 2, 3], 'key': 1}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'They are ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or points to them): 7, 5, 0, 3', tool={'k': 'tally', 'cats': ['Cat', 'Dog', 'Fish', 'Bird'], 'counts': [7, 5, 0, 3], 'hide': True}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: 5, 3 and 6 circles', tool={'k': 'pictogram', 'cats': ['A', 'B', 'C'], 'vals': [5, 3, 6], 'key': 1}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': '14 and ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 14; 3', tool={'k': 'pictogram', 'cats': ['Swim', 'Run', 'Jump'], 'vals': [5, 3, 6], 'key': 1}),
        dict(mode='hold_up', card='word', prompt='Majid says each row needs a different key picture: true or false?', choices=['true', 'false'], answer='false', correct_when='Shows false: False. One key is for the whole graph.', tool={'k': 'tally', 'cats': ['Bus', 'Car'], 'counts': [3, 5]}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use tally marks to show 8 with tally marks.', correct_when='Builds it: 1 group of 5 and 3 more', tool={'k': 'tally', 'n': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 and ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 6; 9', tool={'k': 'tally', 'cats': ['Apple', 'Pear'], 'counts': [6, 9], 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many chose blue on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tally', 'cats': ['Red', 'Blue', 'Green'], 'counts': [3, 5, 2]}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: 4, 6 and 2 circles', tool={'k': 'pictogram', 'cats': ['A', 'B', 'C'], 'vals': [4, 6, 2], 'key': 1}),
        dict(mode='build', prompt='Use tally marks to show a tally chart for the shapes.', correct_when='Builds it: circle 6, star 4', tool={'k': 'tally', 'cats': ['circle', 'star'], 'counts': [0, 0]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': '13 and ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 13; 3', tool={'k': 'tally', 'cats': ['Cat', 'Dog', 'Fish'], 'counts': [4, 7, 2]}),
        dict(mode='build', prompt='Use the tool to make a picture graph.', correct_when='Builds it: 6, 7, 5 and 2 circles', tool={'k': 'pictogram', 'cats': ['Blue', 'Yellow', 'Green', 'Red'], 'vals': [6, 7, 5, 2], 'key': 1}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 and ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says them (or holds up the number cards): 20; 5', tool={'k': 'tally', 'cats': ['Blue', 'Yellow', 'Green', 'Red'], 'counts': [6, 7, 5, 2]}),
    ],
    "exit": [
        dict(mode='build', prompt='Use tally marks to show 13 with tally marks.', correct_when='Builds it: 2 groups of 5 and 3 more', tool={'k': 'tally', 'n': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many circles show 5 children on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'pictogram', 'cats': ['Children'], 'vals': [5], 'key': 1}),
    ],
})
