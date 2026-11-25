"""G2 · Interpret bar charts. Lesson (G2 W24), CCSS 2.MD.D.10.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 3 teaching slides, worksheet, TA pre-teach, answers, true or false and
its Guide D teaching guide (Curriculum Hub). Pictures are our own: vertical and horizontal bar charts with scales in 1s,
2s and 10s (bars ending halfway between 2 marks). CCSS test formats practiced: read a value, compare (how many more),
find the total. Drawing bar charts is the next step. Year build yb54 (24 Nov)."""
from lessons import yes_no, lines
from defs._yb54 import (bar_chart, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach, finish_warm, guide, gd,
                        nc, mc, T)
import svg

F1 = (["apple", "banana", "grapes", "orange"], [8, 6, 4, 3])
F2 = (["Mon", "Tue", "Wed", "Thu"], [40, 30, 50, 45])
F3 = (["soccer", "basketball", "swimming", "running"], [8, 4, 6, 7])
F4 = (["cat", "dog", "fish", "bird"], [5, 7, 3, 2])
F5 = (["Ali", "Sara", "Omar", "Mona"], [6, 10, 9, 4])
F6 = (["Sam", "Ali", "Teddy"], [70, 45, 40])

_k = [0]


def _ch(data, step, top, **kw):
    """each use gets its own size (1 px wider), so the sheet sizes each one to fill its own cell."""
    _k[0] += 1
    kw.setdefault("w", 500 + _k[0])
    kw.setdefault("h", 360)
    return W(bar_chart(*data, step, top, fs=24, **kw).replace(" data-cell=\"0\"", ""))


C1 = lambda: _ch(F1, 1, 10, ylab="children", title="Our favorite fruit")
C2 = lambda: _ch(F2, 10, 60, ylab="children", title="After-school club", half=True)
C3 = lambda: _ch(F3, 2, 10, horiz=True, xlab="children", title="Our favorite sport", h=320)
C4 = lambda: _ch(F4, 1, 8, ylab="children", title="Our pets")
C5 = lambda: _ch(F5, 2, 12, ylab="books", title="Books we read", half=True)
C6 = lambda: _ch(F6, 10, 80, ylab="points", title="Points in a game", half=True)


def tally(n, s=1.0):
    """tally marks: gates of 5."""
    b, x = "", 14
    for g in range(0, n, 5):
        k = min(5, n - g)
        for i in range(min(k, 4)):
            b += f'<line x1="{x + i * 18}" y1="14" x2="{x + i * 18}" y2="86" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
        if k == 5:
            b += f'<line x1="{x - 8}" y1="74" x2="{x + 62}" y2="26" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
        x += 100
    return nc(svg._svg(x, 100, b))


WARM4 = [
    calc("5 × 3 =", "15", "Multiply", "fluency"),
    Wm(f'Count the tally marks.{vis(tally(8))}{big("{B}")}', "8", "Count the tally marks: 1 gate of 5 and 3 more.", "Data", "last month"),
    calc("60 − 24 =", "36", "Subtract", "last week"),
    calc("45 + 38 =", "83", "Add", "last term"),
]

L = dict(
    id="G2_Interpret_bar_charts", warm_h=30, check_h=46,
    tools=["barchart", "numberline", "hundred", "counters", "timer"],
    grade="Grade 2",
    title="Interpret bar charts",
    ican="I can read a bar chart. I check the scale first.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 3",
    prereq=[
        dict(q=big("10, 20, 30, {B}"), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q='<p class="big">50 − 30 =</p>', a="20", slide="50 − 30 = ___", calc=True),
        dict(q=f'Count the tally marks.{vis(tally(7))}{big("{B}")}', a="7", slide="Count the tally marks."),
    ],
    intro=dict(
        vocab=[("bar chart", "a chart that shows data with bars"), ("scale", "the numbers up the side: what each mark is worth"),
               ("how many more", "the difference: subtract")],
        svg=C1(),
        rule="Read the scale first. Go to the top of the bar. Look across to the scale.",
        stem="The scale goes up in ___. This bar reaches ___.",
    ),
    ido=[
        dict(prompt="How many children chose apple?", svg=C1(), work=fr("{B} children"), a="8 children"),
        dict(prompt="How many more children chose apple than grapes?", svg=C1(), work=fr("{B} − {B} = {B}"), a="8 − 4 = 4 more"),
    ],
    wedo=[
        dict(prompt="Which day had the most children?", svg=C2(), work=mc(["Mon", "Tue", "Wed"]), a="c) Wednesday (50)"),
        dict(prompt="How many more children came on Wednesday than Tuesday?", svg=C2(), work=fr("{B} − {B} = {B}"), a="50 − 30 = 20 more"),
        dict(prompt="The scale goes up in 2s. How many children chose running?", svg=C3(), work=fr("{B} children"), a="7 (halfway between 6 and 8)"),
    ],
    youdo=[
        dict(stars=1, prompt="How many children have a dog?", svg=C4(), work=fr("{B} children"), a="7"),
        dict(stars=1, prompt="Which pet has the fewest children?", svg=C4(), work=mc(["cat", "fish", "bird"]), a="c) bird (2)"),
        dict(stars=1, prompt="How many more children have a cat than a fish?", svg=C4(), work=fr("{B} − {B} = {B}"), a="5 − 3 = 2 more"),
        dict(stars=2, prompt="The scale goes up in 2s. How many books did Omar read?", svg=C5(), work=fr("{B} books"), a="9 (halfway between 8 and 10)"),
        dict(stars=2, prompt="How many more books did Sara read than Mona?", svg=C5(), work=fr("{B} − {B} = {B}"), a="10 − 4 = 6 more"),
        dict(stars=2, wide=True, prompt="Use the chart. Circle True or False for each one.", svg=C5(),
             work=tf_rows("Ali read 6 books.", "Mona read the most books.", "Sara read 2 more books than Omar."),
             a="True. False (Sara read the most). False (10 − 9 = 1 more)."),
        dict(stars=3, prompt="Tiny says 25 children came on Tuesday. Is Tiny right? Explain.", svg=C2(), work=yes_no() + lines(1),
             a="No. The scale goes up in 10s. The Tuesday bar reaches 30."),
        dict(stars=3, work=True, multistep=True, svg=C1(), prompt="How many children are in the class? Use the fruit chart.",
             a="8 + 6 + 4 + 3 = 21 children"),
    ],
    exit=[
        dict(wide=True, prompt="How many points did Ali get?", svg=C6(), work=fr("{B} points"), a="45 (halfway between 40 and 50)"),
        dict(wide=True, prompt="How many more points did Sam get than Teddy?", svg=C6(), work=fr("{B} − {B} = {B}"), a="70 − 40 = 30 more"),
    ],
)
L["student_intro"] = "In this lesson we will read bar charts. We check the scale first. Then we answer questions."

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 3 · Interpret bar charts"
L["guide_url"] = "https://drive.google.com/file/d/1IR2Cf_udsOJrmnU86dT7GLLuhzewDJ2Y/view"
L["guide"] = guide(
    one="A bar chart shows data as bars; to read one, check the scale first (what each mark is worth), then go across from the top of the bar to the scale: “The scale goes up in ___. This bar reaches ___.”",
    dnm="Read the scale before any bar. A bar between 2 marks is halfway. How many more = subtract. The total = add all the bars.",
    model="A bar chart with a ruler laid across from the top of the bar to the scale.",
    avoid="Drawing bar charts (next step). Counting the gridlines as 1s when the scale goes up in 2s or 10s.",
    strands=["multiply (fluency)", "data (last month)", "subtract (last week)", "add (last term)"],
    checks=["Count in 10s: 40.", "50 − 30 = 20.", "Read a tally: 7."],
    gate="if counting in 2s and 10s is not secure, practice on a number line first. Run the TA pre-teach: read a bar chart with a scale in 1s.",
    vocab=[("bar chart", "a chart that shows data with bars"), ("scale", "the numbers up the side: what each mark is worth"),
           ("how many more", "the difference: subtract")],
    words=["“What does the scale go up in?”", "“Where does the top of the bar reach?”", "“Which is the most? Which is the fewest?”", "“How many more? What do we do?”"],
    routine="Read the title, read the scale, put a ruler across from the top of the bar, read the number, answer the question.",
    route=["Recap: count in 1s, 2s, 10s.", "Read the title and the scale.", "Ruler from the top of the bar to the scale.",
           "Between 2 marks: halfway.", "How many more: subtract 2 bars.", "Total: add every bar."],
    ido_watch=["<b>Reads the gridline count, not the scale:</b> “What does each mark stand for? Count up the scale.”",
               "<b>Adds for how many more:</b> “How many more is the difference: subtract.”"],
    talk="Partner A asks a question about the chart. Partner B answers with “The scale goes up in ___. The bar reaches ___.” Swap.",
    wedo_watch=["<b>Says 6 or 8 for a bar between them:</b> “It is halfway. What is halfway between 6 and 8?”", "<b>Mixes most and fewest:</b> “Most is the tallest bar.”"],
    stuck="Lay a ruler across from the top of the bar. Count up the scale with a finger.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and number lines on the tables. Read each question aloud. The ★★★ total problem has grid paper.",
    skip="Protect: read the scale, read a bar, how many more. Leave halfway bars and the ★★★ problems until reading bars in 1s is secure.",
    exits=["Ali 45: reads a bar halfway between 40 and 50.", "Sam − Teddy = 30: finds a difference from the chart."],
    show="Show Tiny's 25 for Tuesday. “Do you agree? What does the scale go up in?” (10s: the bar reaches 30.)",
    stems="“The scale goes up in ___.” “This bar reaches ___.” “___ is the most.” “___ more children chose ___ than ___.”",
    support="Rulers, number lines, a hundred square, a bar chart made from real cube towers.",
)
finish_warm(L, WARM4, "Counters in groups for box 1; draw the tally gates for box 2; a number line for boxes 3 and 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: bar chart, scale and how many more.",
                      point="Each bar shows how many. The scale tells us what each mark is worth, so we read the scale first, then go across from the top of the bar: the apple bar reaches 8.",
                      ell="Trace a bar up with a finger, then slide across: “top of the bar, across to the scale.” Students echo.",
                      student="“The scale goes up in 1s. The apple bar reaches 8.” Choral, partner, alone.",
                      tier2="Build the fruit chart with cube towers (8, 6, 4, 3), then compare the towers to the bars.",
                      watch="Reading the bar label, not the scale. Response: “Go across to the numbers on the side.”")

NL = lambda a, b, s=1: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}
attach(L, {
    "prereq": [
        N("In this problem we count in 10s.", "Each jump is 10: 40 is next.", ["Say 10, 20, 30.", "Add 10: 40."], "Frame: “After 30 comes 40.”", "Use a number line in 10s.",
          "Writing 31. Response: “We count in 10s, not 1s.”", tools=[NL(0, 60, 10)]),
        N("In this problem we subtract 10s.", "5 tens take away 3 tens is 2 tens: 20.", ["5 tens − 3 tens = 2 tens.", "20."], "Frame: “50 minus 30 is 20.”",
          "Use tens rods.", "Writing 80. Response: “Minus: take away.”", tools=[NL(0, 60, 10)]),
        N("In this problem we read a tally.", "1 gate is 5, then 2 more: 7.", ["Count the gate: 5.", "Count on: 6, 7."], "Frame: “There are 7 tally marks.”",
          "Touch each mark.", "Counting the gate line as 1 more. Response: “A gate is 5.”", stuck="Gate: if counting in 2s and 10s is not secure, practice on a number line first.",
          tools=[{"k": "counters", "n": 7}]),
    ],
    "ido": [
        N("In this problem we read 1 bar.", "The scale goes up in 1s. The top of the apple bar is level with 8, so 8 children.",
          ["Read the scale: 1s.", "Find the apple bar.", "Go across from the top: 8."], "Frame: “The scale goes up in 1s. This bar reaches 8.”",
          "Lay a ruler across from the top of the bar.", "Reading 7 (the gridline below). Response: “Go across from the very top.”",
          say="“What does the scale go up in?”", tools=[{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, NL(0, 10)]),
        N("In this problem we find how many more.", "How many more is the difference between the 2 bars: 8 − 4 = 4.", ["Read apple: 8.", "Read grapes: 4.", "Subtract: 8 − 4 = 4."],
          "Frame: “4 more children chose apple than grapes.”", "Hold up 8 cubes and 4 cubes. Count the extra.", "Adding 8 + 4 = 12. Response: “How many MORE: subtract.”",
          say="“How many more? What do we do?”", tools=[{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, NL(0, 10)]),
    ],
    "wedo": [
        N("In this problem we find the most.", "The tallest bar is the most: Wednesday, 50. The shortest is the fewest: Tuesday.",
          ["Find the tallest bar.", "Read its day.", "Circle Wednesday."], "Frame: “Wednesday had the most.”",
          "Point to the tallest, then the shortest.", "Mixing them up. Response: “Most: tallest bar.”", tools=[{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, NL(0, 60, 10)]),
        N("In this problem we find how many more.", "50 − 30 = 20.", ["Read Wednesday: 50.", "Read Tuesday: 30.", "Subtract: 20."],
          "Frame: “20 more children came on Wednesday.”", "Jump on a number line from 30 to 50.", "Writing 80. Response: “More than: subtract.”", tools=[{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, NL(0, 60, 10)]),
        N("In this problem the bars go across.", "The scale is along the bottom in 2s. Running ends halfway between 6 and 8: 7.",
          ["Read the scale: 2s.", "Go down from the end of the bar.", "Halfway between 6 and 8: 7."], "Frame: “The running bar reaches 7.”",
          "Lay a ruler down from the end of the bar.", "Saying 6. Response: “Is it on a mark or between?”", tools=[{"k": "barchart", "cats": ["soccer", "basketball", "swimming", "running"], "vals": [8, 4, 6, 7], "step": 2, "max": 10, "title": "Our favorite sport", "xlabel": "children"}, NL(0, 10)]),
    ],
    "youdo": [
        N("In this problem we read 1 bar.", "★ The dog bar reaches 7.", ["Find the dog bar.", "Go across to the scale.", "Write 7."], "Frame: “7 children have a dog.”",
          "Use a ruler.", "Writing 6. Response: “Go across from the very top.”", tell="“Use a ruler from the top of the bar.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, NL(0, 8)]),
        N("In this problem we find the fewest.", "★ The shortest bar is bird: 2.", ["Find the shortest bar.", "Circle its name."], "Frame: “Bird has the fewest.”",
          "Point to each bar.", "Circling dog (the most). Response: “Fewest: shortest bar.”", tell="“Fewest is the shortest bar.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, NL(0, 8)]),
        N("In this problem we find how many more.", "★ 5 − 3 = 2.", ["Read cat: 5.", "Read fish: 3.", "Subtract."], "Frame: “2 more children have a cat.”",
          "Count the extra squares on the cat bar.", "Adding. Response: “More than: subtract.”", tell="“How many more: subtract.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, NL(0, 8)]),
        N("In this problem the scale goes up in 2s.", "★★ Omar is halfway between 8 and 10: 9.", ["Read the scale: 2s.", "Find Omar's bar.", "Halfway: 9."], "Frame: “Omar read 9 books.”",
          "Count up the scale in 2s.", "Writing 8. Response: “Is the top on a mark?”", tell="“Check the scale. It goes up in 2s.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we find how many more.", "★★ 10 − 4 = 6.", ["Read Sara: 10.", "Read Mona: 4.", "Subtract."], "Frame: “Sara read 6 more books.”",
          "Use a number line.", "Reading Mona as 2. Response: “The scale is in 2s.”", tell="“Read both bars. Then subtract.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we check 3 sentences.", "★★ Ali 6 is true; Sara read the most; Sara read 1 more than Omar.", ["Read one sentence.", "Check the chart.", "Circle True or False."],
          "Teach True = right, False = not right.", "Point to the bar for each sentence.", "Saying sentence 3 is true. Response: “Omar is 9. 10 − 9?”",
          tell="“Check each sentence on the chart.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we check what Tiny says.", "★★★ The scale goes up in 10s, so the Tuesday bar is 30, not 25.", ["Read the scale.", "Read Tuesday: 30.", "Tiny is not right."],
          "Frame: “Tiny is not right because the scale goes up in ___.”", "Count up the scale in 10s.", "Agreeing with Tiny. Response: “Each mark is 10.”",
          tell="“Check the scale first.”", reveals="Reads the scale. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, NL(0, 60, 10)]),
        N("In this problem we find the total.", "★★★ Add every bar: 8 + 6 + 4 + 3 = 21 children.", ["Read each bar.", "Write the 4 numbers.", "Add: 8 + 6 = 14, + 4 = 18, + 3 = 21."],
          "Frame: “There are 21 children in the class.”", "Add 2 at a time on the grid.", "Missing a bar. Response: “Tick each bar as you add it.”",
          tell="“Step 1: read every bar. Step 2: add.”", reveals="Totals the data. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, NL(0, 25)]),
    ],
    "exit": [
        N("In this problem we read a halfway bar.", "45.", ["Scale in 10s.", "Halfway."], "Read the question aloud.", "Read aloud.",
          "Writing 40 or 50. Note it; reteach halfway.", reveals="Reads between the marks.", tools=[{"k": "barchart", "cats": ["Sam", "Ali", "Teddy"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}]),
        N("In this problem we find how many more.", "30.", ["70 − 40."], "Read the question aloud.", "Read aloud.",
          "Writing 110. Note it for tomorrow.", reveals="Finds a difference from a chart.", tools=[{"k": "barchart", "cats": ["Sam", "Ali", "Teddy"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}]),
    ],
})
big_boxes(L)
finish(L)
