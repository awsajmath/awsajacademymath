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
F6 = (["Saad", "Ali", "Talal"], [70, 45, 40])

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
        dict(q="Count in 10s." + big("10, 20, 30, {B}"), a="40", slide="Count in 10s: 10, 20, 30, ___"),
        dict(q='<p class="big">50 − 30 =</p>', a="20", slide="50 − 30 = ___", calc=True),
        dict(q=f'Count the tally marks.{vis(tally(7))}{big("{B}")}', a="7", slide="Count the tally marks."),
    ],
    intro=dict(
        vocab=[("bar chart", "a chart that shows data with bars"), ("scale", "the numbers up the side: what each mark is worth"),
               ("how many more", "the gap between 2 bars")],
        svg=C1(),
        rule="Read the scale first. Go to the top of the bar. Look across to the scale.",
        stem="The scale goes up in ___. This bar reaches ___.",
    ),
    ido=[
        dict(prompt="Find how many children chose apple.", svg=C1(), work=fr("{B} children"), a="8 children"),
        dict(prompt="Find how many more children chose apple than grapes.", svg=C1(), work=fr("{B} − {B} = {B}"), a="8 − 4 = 4 more"),
    ],
    wedo=[
        dict(prompt="Circle the day with the most children.", svg=C2(), work=mc(["Mon", "Tue", "Wed"]), a="c) Wednesday (50)"),
        dict(prompt="Find how many more children came on Wednesday than Tuesday.", svg=C2(), work=fr("{B} − {B} = {B}"), a="50 − 30 = 20 more"),
        dict(prompt="The scale goes up in 2s. Find how many children chose running.", svg=C3(), work=fr("{B} children"), a="7 (halfway between 6 and 8)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children have a dog.", svg=C4(), work=fr("{B} children"), a="7"),
        dict(stars=1, prompt="Circle the pet with the fewest children.", svg=C4(), work=mc(["cat", "fish", "bird"]), a="c) bird (2)"),
        dict(stars=1, prompt="Find how many more children have a cat than a fish.", svg=C4(), work=fr("{B} − {B} = {B}"), a="5 − 3 = 2 more"),
        dict(stars=2, prompt="The scale goes up in 2s. Find how many books Omar read.", svg=C5(), work=fr("{B} books"), a="9 (halfway between 8 and 10)"),
        dict(stars=2, prompt="Find how many more books Sara read than Mona.", svg=C5(), work=fr("{B} − {B} = {B}"), a="10 − 4 = 6 more"),
        dict(stars=2, wide=True, prompt="Use the chart. Circle True or False for each one.", svg=C5(),
             work=tf_rows("Ali read 6 books.", "Mona read the most books.", "Sara read 2 more than Omar."),
             a="True. False (Sara read the most). False (10 − 9 = 1 more)."),
        dict(stars=3, prompt="Jassim says 25 children came on Tuesday. Is Jassim right? Circle Yes or No. Explain.", svg=C2(), work=yes_no() + lines(1),
             a="No. The scale goes up in 10s. The Tuesday bar reaches 30."),
        dict(stars=3, work=True, multistep=True, svg=C1(), prompt="Use the fruit chart. Find how many children are in the class.",
             a="8 + 6 + 4 + 3 = 21 children"),
    ],
    exit=[
        dict(wide=True, prompt="Find how many points Ali got.", svg=C6(), work=fr("{B} points"), a="45 (halfway between 40 and 50)"),
        dict(wide=True, prompt="Find how many more points Saad got than Talal.", svg=C6(), work=fr("{B} − {B} = {B}"), a="70 − 40 = 30 more"),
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
    gate="if counting in 2s and 10s is not secure, practice on a number line first. Run the instructional assistant pre-teach: read a bar chart with a scale in 1s.",
    vocab=[("bar chart", "a chart that shows data with bars"), ("scale", "the numbers up the side: what each mark is worth"),
           ("how many more", "the gap between 2 bars")],
    words=["“What does the scale go up in?”", "“Where does the top of the bar reach?”", "“Which is the most? Which is the fewest?”", "“How many more? What do we do?”"],
    routine="Read the title, read the scale, put a ruler across from the top of the bar, read the number, answer the question.",
    route=["Recap: count in 1s, 2s, 10s.", "Read the title and the scale.", "Ruler from the top of the bar to the scale.",
           "Between 2 marks: halfway.", "Compare 2 bars: find the gap.", "Put together every bar: add."],
    ido_watch=["<b>Reads the gridline count, not the scale:</b> “What does each mark stand for? Count up the scale.”",
               "<b>Adds for how many more:</b> “Compare: the gap is the difference.”"],
    talk="Partner A asks a question about the chart. Partner B answers with “The scale goes up in ___. The bar reaches ___.” Swap.",
    wedo_watch=["<b>Says 6 or 8 for a bar between them:</b> “It is halfway. What is halfway between 6 and 8?”", "<b>Mixes most and fewest:</b> “Most is the tallest bar.”"],
    stuck="Lay a ruler across from the top of the bar. Count up the scale with a finger.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers and number lines on the tables. Read each question aloud. The ★★★ total problem has grid paper.",
    skip="Protect: read the scale, read a bar, how many more. Leave halfway bars and the ★★★ problems until reading bars in 1s is secure.",
    exits=["Ali 45: reads a bar halfway between 40 and 50.", "Saad − Talal = 30: finds a difference from the chart."],
    show="Show Jassim's 25 for Tuesday. “Do you agree? What does the scale go up in?” (10s: the bar reaches 30.)",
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
          "Frame: “4 more children chose apple than grapes.”", "Hold up 8 cubes and 4 cubes. Count the extra.", "Adding 8 + 4 = 12. Response: “Compare: find the gap.”",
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
          "Count the extra squares on the cat bar.", "Adding. Response: “More than: subtract.”", tell="“Compare: find the gap.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, NL(0, 8)]),
        N("In this problem the scale goes up in 2s.", "★★ Omar is halfway between 8 and 10: 9.", ["Read the scale: 2s.", "Find Omar's bar.", "Halfway: 9."], "Frame: “Omar read 9 books.”",
          "Count up the scale in 2s.", "Writing 8. Response: “Is the top on a mark?”", tell="“Check the scale. It goes up in 2s.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we find how many more.", "★★ 10 − 4 = 6.", ["Read Sara: 10.", "Read Mona: 4.", "Subtract."], "Frame: “Sara read 6 more books.”",
          "Use a number line.", "Reading Mona as 2. Response: “The scale is in 2s.”", tell="“Read both bars. Then subtract.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we check 3 sentences.", "★★ Ali 6 is true; Sara read the most; Sara read 1 more than Omar.", ["Read one sentence.", "Check the chart.", "Circle True or False."],
          "Teach True = right, False = not right.", "Point to the bar for each sentence.", "Saying sentence 3 is true. Response: “Omar is 9. 10 − 9?”",
          tell="“Check each sentence on the chart.”", tools=[{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, NL(0, 12)]),
        N("In this problem we check what Jassim says.", "★★★ The scale goes up in 10s, so the Tuesday bar is 30, not 25.", ["Read the scale.", "Read Tuesday: 30.", "Jassim is not right."],
          "Frame: “Jassim is not right because the scale goes up in ___.”", "Count up the scale in 10s.", "Agreeing with Jassim. Response: “Each mark is 10.”",
          tell="“Check the scale first.”", reveals="Reads the scale. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, NL(0, 60, 10)]),
        N("In this problem we find the total.", "★★★ Add every bar: 8 + 6 + 4 + 3 = 21 children.", ["Read each bar.", "Write the 4 numbers.", "Add: 8 + 6 = 14, + 4 = 18, + 3 = 21."],
          "Frame: “There are 21 children in the class.”", "Add 2 at a time on the grid.", "Missing a bar. Response: “Check off each bar as you add it.”",
          tell="“Step 1: read every bar. Step 2: add.”", reveals="Totals the data. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, NL(0, 25)]),
    ],
    "exit": [
        N("In this problem we read a halfway bar.", "45.", ["Scale in 10s.", "Halfway."], "Read the question aloud.", "Read aloud.",
          "Writing 40 or 50. Note it; reteach halfway.", reveals="Reads between the marks.", tools=[{"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}]),
        N("In this problem we find how many more.", "30.", ["70 − 40."], "Read the question aloud.", "Read aloud.",
          "Writing 110. Note it for tomorrow.", reveals="Finds a difference from a chart.", tools=[{"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}]),
    ],
})
big_boxes(L)
finish(L)

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


def BC(F, step, mx, title, axis):
    return {"k": "barchart", "cats": F[0], "vals": F[1], "step": step, "max": mx, "title": title, "axis": axis}


B1, B2 = BC(F1, 1, 10, "Our favorite fruit", "children"), BC(F2, 10, 60, "After-school club", "children")
B3 = {"k": "barchart", "cats": F3[0], "vals": F3[1], "step": 2, "max": 10, "title": "Our favorite sport", "xlabel": "children"}
B4, B5, B6 = BC(F4, 1, 8, "Our pets", "children"), BC(F5, 2, 12, "Books we read", "books"), BC(F6, 10, 80, "Points in a game", "points")
CMP = lambda a, va, b, vb, u: {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": va}, {"label": b, "value": vb}], "diff": "?", "unit": u}
READ = lambda B, name, v, step: _S([f"Build the {name} bar with cubes: 1 cube for each {'1' if step == 1 else str(step)}.", "Lay a ruler across from the top of the bar.", f"Read the scale: {v}."],
                                   [f"Draw a line from the top of the {name} bar to the scale.", f"Count up the scale in {step}s to the line: {v}."],
                                   "“Read the scale first. Then go across.”", [B, NL(0, max(10, v + step), step)])
MORE = lambda B, a, va, b, vb, u: _S([f"Build 2 cube towers: {va} and {vb}.", "Stand them side by side.", f"Count the extra cubes on the taller tower: {va - vb}."],
                                     [f"Draw 2 bars: {va} and {vb}.", f"Mark the gap: {va} − {vb} = {va - vb}."], "“How many more: find the difference.”", [B, CMP(a, va, b, vb, u)])
_add_support(L, {
    "prereq": [
        _S(["Lay out ten rods one at a time.", "Count in 10s: 10, 20, 30, 40."], ["Draw jumps of 10 on a number line.", "Write the next number: 40."], "“We count in 10s.”", [NL(0, 60, 10)]),
        _S(["Take 5 ten rods. Take 3 away.", "Count what is left: 2 rods, 20."], ["Draw 5 tens. Cross out 3.", "2 tens left: 20."], "“5 tens take away 3 tens is 2 tens.”", [{"k": "bundles", "tens": 5, "ones": 0}]),
        _S(["Put out 7 sticks in a gate of 5 and 2.", "Count the gate: 5, then 6, 7."], ["Draw 1 gate and 2 marks.", "Count in 5s, then on."], "“A gate is 5.”", [{"k": "tally", "n": 7}]),
    ],
    "ido": [READ(B1, "apple", 8, 1), MORE(B1, "apple", 8, "grapes", 4, "children")],
    "wedo": [
        _S(["Build 4 cube towers: 4, 3, 5 and 4 cubes (1 cube for 10).", "Find the tallest tower."], ["Point to each bar.", "Ring the tallest bar: Wednesday."], "“The most is the tallest bar.”", [B2]),
        MORE(B2, "Wednesday", 50, "Tuesday", 30, "children"),
        READ(B3, "running", 7, 2),
    ],
    "youdo": [READ(B4, "dog", 7, 1),
              _S(["Build cube towers: 5, 7, 3, 2.", "Find the shortest tower: bird."], ["Point to each bar.", "Ring the shortest bar."], "“The fewest is the shortest bar.”", [B4]),
              MORE(B4, "cat", 5, "fish", 3, "children"), READ(B5, "Omar", 9, 2), MORE(B5, "Sara", 10, "Mona", 4, "books"),
              _S(["Build cube towers: 6, 10, 9, 4.", "Check each sentence with the towers."], ["Write the number on top of each bar.", "Check each sentence: 6? most? 10 − 9?"],
                 "“Check each sentence on the chart.”", [B5]),
              _S(["Count up the scale with a finger: 10, 20, 30.", "Stop at the top of the Tuesday bar: 30."], ["Write 10, 20, 30 ... next to each mark.", "The Tuesday bar meets 30, not 25."],
                 "“Each mark is 10.”", [B2, NL(0, 60, 10)]),
              _S(["Build cube towers: 8, 6, 4, 3.", "Join them into one tower.", "Count: 21."], ["Write each bar's number.", "Add 2 at a time: 8 + 6 = 14, 14 + 4 = 18, 18 + 3 = 21."],
                 "“Read every bar. Then add.”", [B1, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 6, 4, 3], "unit": "children", "answer": 21}])],
    "exit": [READ(B6, "Ali", 45, 10), MORE(B6, "Saad", 70, "Talal", 40, "points")],
})

L["warm4_guides"] = [
    _G26(intro="In this box we multiply 5 by 3.", steps=["Count in 5s 3 times.", "5, 10, 15.", "Write 15."], point="5 × 3 is 5 groups of 3, the same total as 3 groups of 5: 15.",
         ell="Frame: “5 × 3 = 15.”", tier2="3 hands of 5 fingers.", watch="Writing 8 (added). Response: “× means groups of.”", tools=[{"k": "equalgroups", "groups": 3, "each": 5}],
         support=dict(concrete=["Make 3 towers of 5 cubes.", "Count in 5s: 15."], visual=["Draw 3 jumps of 5.", "Read the end: 15."], say="“3 groups of 5 is 15.”",
                      tools=[{"k": "array", "rows": 3, "cols": 5, "showTotal": True}])),
    _G26(intro="In this box we count tally marks.", steps=["Count the gate: 5.", "Count on: 6, 7, 8.", "Write 8."], point="A gate is 5 marks, so we count it as 5 and count on.",
         ell="Frame: “There are 8 tally marks.”", tier2="Touch each mark.", watch="Counting the gate line as 6. Response: “The line across makes 5.”", tools=[{"k": "tally", "n": 8}],
         support=dict(concrete=["Lay out 8 sticks: 4 and 1 across, then 3.", "Count 5, then 6, 7, 8."], visual=["Draw 1 gate and 3 marks.", "Count in 5s, then on."], say="“A gate is 5.”",
                      tools=[{"k": "tally", "n": 8, "hide": True}])),
    _G26(intro="In this box we subtract 24 from 60.", steps=["Take away 4: 56.", "Take away 20: 36.", "Write 36."], point="Take 24 in parts: 4 ones, then 2 tens.",
         ell="Frame: “60 take away 24 is 36.”", tier2="6 ten rods: swap 1 for 10 cubes.", watch="Writing 44 (0 − 4 as 4). Response: “Exchange a ten.”",
         tools=[NL(30, 60, 2)],
         support=dict(concrete=["Make 60 with 6 rods.", "Swap 1 rod for 10 cubes.", "Take away 2 rods and 4 cubes: 36."], visual=["Draw a number line.", "Jump back 4, then 20."],
                      say="“Take 24 away in 2 jumps.”", tools=[{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": "all", "jumps": [[60, 40, "−20"], [40, 36, "−4"]]}])),
    _G26(intro="In this box we add 45 and 38.", steps=["Add 5 to make 50.", "Add 3 more: 53.", "Add the tens: 53 + 30 = 83."], point="We make the next ten with the ones first, then add the tens.",
         ell="Frame: “45 and 38 make 83.”", tier2="Base 10: exchange 10 ones for 1 ten.", watch="Writing 73 (no exchange). Response: “13 ones is 1 ten and 3.”",
         tools=[{"k": "column", "op": "+", "a": 45, "b": 38}],
         support=dict(concrete=["Make 45 and 38 with base 10.", "Join the cubes: 13. Swap 10 cubes for 1 rod.", "Count: 83."], visual=["Draw a number line from 45.", "Jump 5, then 3, then 30."],
                      say="“Ones first: make the next ten. Then the tens.”", tools=[{"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The bar graph first, then a bar model to compare, then the scale as a number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 3, "each": 5}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "tally", "n": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 5, 10], "jumps": [[0, 5, "+5"], [5, 8, "+3"]]}, {"k": "tenframe", "count": 8, "frames": 2}],
        [{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": "all"}, {"k": "base10", "a": 60, "b": 24, "op": "-"}, {"k": "hundred", "multiples": 2}],
        [{"k": "column", "op": "+", "a": 45, "b": 38}, {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}, {"k": "base10", "a": 45, "b": 38, "op": "+"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "hundred", "multiples": 10}],
        [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "bundles", "tens": 5, "ones": 0}],
        [{"k": "tally", "n": 7}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 5, 10], "jumps": [[0, 5, "+5"], [5, 7, "+2"]]}, {"k": "counters", "n": 7}],
    ],
    "ido": [
        [{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["apple", "banana", "grapes", "orange"], "counts": [8, 6, 4, 3]}],
        [{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 8}, {"label": "grapes", "value": 4}], "diff": "?", "unit": "children"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}],
    ],
    "wedo": [
        [{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "tally", "cats": ["Mon", "Tue", "Wed", "Thu"], "counts": [40, 30, 50, 45]}],
        [{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wednesday", "value": 50}, {"label": "Tuesday", "value": 30}], "diff": "?", "unit": "children"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}],
        [{"k": "barchart", "cats": ["soccer", "basketball", "swimming", "running"], "vals": [8, 4, 6, 7], "step": 2, "max": 10, "title": "Our favorite sport", "xlabel": "children"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["soccer", "basketball", "swimming", "running"], "counts": [8, 4, 6, 7]}],
    ],
    "youdo": [
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [5, 7, 3, 2]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [5, 7, 3, 2]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "cat", "value": 5}, {"label": "fish", "value": 3}], "diff": "?", "unit": "children"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all"}],
        [{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["Ali", "Sara", "Omar", "Mona"], "counts": [6, 10, 9, 4]}],
        [{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 10}, {"label": "Mona", "value": 4}], "diff": "?", "unit": "books"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}],
        [{"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}, {"k": "tally", "cats": ["Ali", "Sara", "Omar", "Mona"], "counts": [6, 10, 9, 4]}],
        [{"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "tally", "cats": ["Mon", "Tue", "Wed", "Thu"], "counts": [40, 30, 50, 45]}],
        [{"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 6, 4, 3], "unit": "children", "answer": 21}, {"k": "numberline", "from": 0, "to": 25, "step": 1, "labels": "all"}],
    ],
    "exit": [
        [{"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}, {"k": "numberline", "from": 0, "to": 55, "step": 10, "labels": "all"}, {"k": "tally", "cats": ["Saad", "Ali", "Talal"], "counts": [70, 45, 40]}],
        [{"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Saad", "value": 70}, {"label": "Talal", "value": 40}], "diff": "?", "unit": "points"}, {"k": "tally", "cats": ["Saad", "Ali", "Talal"], "counts": [70, 45, 40]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 3, "each": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}),
        ({"k": "tally", "n": 8, "hide": True}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 5, 10], "jumps": [[0, 5, "+5"], [5, 8, "+3"]]}),
        ([{"k": "base10", "a": 60, "b": 24, "op": "-"}, {"k": "bundles", "tens": 6, "ones": 0}], {"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": "all"}),
        ([{"k": "base10", "a": 45, "b": 38, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 5}], {"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[45, 75, "+30"], [75, 80, "+5"], [80, 83, "+3"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}),
        ({"k": "tally", "n": 7}, {"k": "counters", "n": 7}),
    ],
    "ido": [
        ({"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}),
        ({"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "apple", "value": 8}, {"label": "grapes", "value": 4}], "diff": "?", "unit": "children"}),
    ],
    "wedo": [
        ({"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}),
        ({"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Wednesday", "value": 50}, {"label": "Tuesday", "value": 30}], "diff": "?", "unit": "children"}),
        ({"k": "barchart", "cats": ["soccer", "basketball", "swimming", "running"], "vals": [8, 4, 6, 7], "step": 2, "max": 10, "title": "Our favorite sport", "xlabel": "children"}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}),
    ],
    "youdo": [
        ({"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all"}),
        ({"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "numberline", "from": 0, "to": 8, "step": 1, "labels": "all"}),
        ({"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [5, 7, 3, 2], "step": 1, "max": 8, "title": "Our pets", "axis": "children"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "cat", "value": 5}, {"label": "fish", "value": 3}], "diff": "?", "unit": "children"}),
        ({"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}),
        ({"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Sara", "value": 10}, {"label": "Mona", "value": 4}], "diff": "?", "unit": "books"}),
        ({"k": "barchart", "cats": ["Ali", "Sara", "Omar", "Mona"], "vals": [6, 10, 9, 4], "step": 2, "max": 12, "title": "Books we read", "axis": "books"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all"}),
        ({"k": "barchart", "cats": ["Mon", "Tue", "Wed", "Thu"], "vals": [40, 30, 50, 45], "step": 10, "max": 60, "title": "After-school club", "axis": "children"}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all"}),
        ({"k": "barchart", "cats": ["apple", "banana", "grapes", "orange"], "vals": [8, 6, 4, 3], "step": 1, "max": 10, "title": "Our favorite fruit", "axis": "children"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [8, 6, 4, 3], "unit": "children", "answer": 21}),
    ],
    "exit": [
        ({"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}, {"k": "numberline", "from": 0, "to": 55, "step": 10, "labels": "all"}),
        ({"k": "barchart", "cats": ["Saad", "Ali", "Talal"], "vals": [70, 45, 40], "step": 10, "max": 80, "title": "Points in a game", "axis": "points"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "Saad", "value": 70}, {"label": "Talal", "value": 40}], "diff": "?", "unit": "points"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tally', 'n': 8}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 60 − 24 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 2, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 45 + 38 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83', tool={'k': 'numberline', 'from': 40, 'to': 90, 'step': 5, 'labels': 'all', 'jumps': [[45, 75, '+30'], [75, 80, '+5'], [80, 83, '+3']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 30 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 60, 'step': 10, 'labels': 'all'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tally', 'n': 7}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 children (fingers or the 8 card): 8 children', tool={'k': 'barchart', 'cats': ['apple', 'banana', 'grapes', 'orange'], 'vals': [8, 6, 4, 3], 'step': 1, 'max': 10, 'title': 'Our favorite fruit', 'axis': 'children'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 more (fingers or the 4 card): 8 − 4 = 4 more', tool={'k': 'barchart', 'cats': ['apple', 'banana', 'grapes', 'orange'], 'vals': [8, 6, 4, 3], 'step': 1, 'max': 10, 'title': 'Our favorite fruit', 'axis': 'children'}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the day with the most children.', correct_when='Points to c) Wednesday (50)', tool={'k': 'barchart', 'cats': ['Mon', 'Tue', 'Wed', 'Thu'], 'vals': [40, 30, 50, 45], 'step': 10, 'max': 60, 'title': 'After-school club', 'axis': 'children'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 more (the number cards): 50 − 30 = 20 more', tool={'k': 'barchart', 'cats': ['Mon', 'Tue', 'Wed', 'Thu'], 'vals': [40, 30, 50, 45], 'step': 10, 'max': 60, 'title': 'After-school club', 'axis': 'children'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 (halfway between 6 and 8)', tool={'k': 'barchart', 'cats': ['soccer', 'basketball', 'swimming', 'running'], 'vals': [8, 4, 6, 7], 'step': 2, 'max': 10, 'title': 'Our favorite sport', 'xlabel': 'children'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [5, 7, 3, 2], 'step': 1, 'max': 8, 'title': 'Our pets', 'axis': 'children'}),
        dict(mode='point', prompt='Point to the pet with the fewest children.', correct_when='Points to c) bird (2)', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [5, 7, 3, 2], 'step': 1, 'max': 8, 'title': 'Our pets', 'axis': 'children'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 more (fingers or the 2 card): 5 − 3 = 2 more', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [5, 7, 3, 2], 'step': 1, 'max': 8, 'title': 'Our pets', 'axis': 'children'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 (halfway between 8 and 10)', tool={'k': 'barchart', 'cats': ['Ali', 'Sara', 'Omar', 'Mona'], 'vals': [6, 10, 9, 4], 'step': 2, 'max': 12, 'title': 'Books we read', 'axis': 'books'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 more (fingers or the 6 card): 10 − 4 = 6 more', tool={'k': 'barchart', 'cats': ['Ali', 'Sara', 'Omar', 'Mona'], 'vals': [6, 10, 9, 4], 'step': 2, 'max': 12, 'title': 'Books we read', 'axis': 'books'}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. False (Sara read the most). False (10 − 9 = 1 more).', tool={'k': 'barchart', 'cats': ['Ali', 'Sara', 'Omar', 'Mona'], 'vals': [6, 10, 9, 4], 'step': 2, 'max': 12, 'title': 'Books we read', 'axis': 'books'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Jassim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The scale goes up in 10s. The Tuesday bar reaches 30.', tool={'k': 'barchart', 'cats': ['Mon', 'Tue', 'Wed', 'Thu'], 'vals': [40, 30, 50, 45], 'step': 10, 'max': 60, 'title': 'After-school club', 'axis': 'children'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 21, 22], answer=21, correct_when='Shows 21 children (the number cards): 8 + 6 + 4 + 3 = 21 children', tool={'k': 'barchart', 'cats': ['apple', 'banana', 'grapes', 'orange'], 'vals': [8, 6, 4, 3], 'step': 1, 'max': 10, 'title': 'Our favorite fruit', 'axis': 'children'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45 (halfway between 40 and 50)', tool={'k': 'barchart', 'cats': ['Saad', 'Ali', 'Talal'], 'vals': [70, 45, 40], 'step': 10, 'max': 80, 'title': 'Points in a game', 'axis': 'points'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 more (the number cards): 70 − 40 = 30 more', tool={'k': 'barchart', 'cats': ['Saad', 'Ali', 'Talal'], 'vals': [70, 45, 40], 'step': 10, 'max': 80, 'title': 'Points in a game', 'axis': 'points'}),
    ],
})

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
F7 = (["Saad", "Ali", "Talal"], [8, 6, 3])
C7 = lambda: _ch(F7, 1, 10, ylab="points", title="Points in a game")
L["exit"][0] = dict(wide=True, prompt="Find how many points Ali got.", work='<p class="frame"><span class="box"></span> points</p>',
                    svg=C7(),
                    a="6", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [8, 6, 3], &quot;step&quot;: 1, &quot;max&quot;: 10, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}]"></div><h4>Introduce</h4><p>In this problem we read 1 bar.</p><h4>Teaching point</h4><p>The scale goes up in 1s. The Ali bar reaches 6.</p><h4>How to do it</h4><ol><li>Find the Ali bar.</li><li>Go across from the top to the scale.</li><li>Write 6.</li></ol><h4>ELL access</h4><p>Read the question aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud.</p><h4>Watch for</h4><p>Writing 5 or 7. Note it; reteach reading across from the top.</p><h4>This shows</h4><p>Reads the top of a bar on the scale.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [8, 6, 3], &quot;step&quot;: 1, &quot;max&quot;: 10, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}, {&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 10, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}]"></div><h5>Concrete (hands-on)</h5><ol><li>Lay a ruler across from the top of the Ali bar.</li><li>Slide a finger along the ruler to the scale.</li><li>Read the number: 6.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [70, 45, 40], &quot;step&quot;: 10, &quot;max&quot;: 80, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}]"></div><h5>Visual</h5><ol><li>Draw a line from the top of the Ali bar to the scale.</li><li>Count up the scale in 1s: 1, 2, 3, 4, 5, 6.</li><li>Write 6.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [8, 6, 3], &quot;step&quot;: 1, &quot;max&quot;: 10, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}]"></div><h5>Teacher words</h5><p>“Read the scale first. Then go across.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [8, 6, 3], &quot;step&quot;: 1, &quot;max&quot;: 10, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}, {&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 10, &quot;step&quot;: 1, &quot;labels&quot;: &quot;all&quot;}, {&quot;k&quot;: &quot;tally&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;counts&quot;: [8, 6, 3]}]"></div><div class="gnopencil" data-np="{&quot;mode&quot;: &quot;hold_up&quot;, &quot;card&quot;: &quot;fingers&quot;, &quot;prompt&quot;: &quot;Show the answer on your fingers or a card.&quot;, &quot;choices&quot;: [5, 6, 7], &quot;answer&quot;: 6, &quot;correct_when&quot;: &quot;Shows 6 (fingers or the 6 card): 6&quot;, &quot;tool&quot;: {&quot;k&quot;: &quot;barchart&quot;, &quot;cats&quot;: [&quot;Saad&quot;, &quot;Ali&quot;, &quot;Talal&quot;], &quot;vals&quot;: [8, 6, 3], &quot;step&quot;: 1, &quot;max&quot;: 10, &quot;title&quot;: &quot;Points in a game&quot;, &quot;axis&quot;: &quot;points&quot;}, &quot;key&quot;: &quot;exit-0&quot;}"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("Ali 45: reads a bar halfway between 40 and 50.", "Ali 6: reads the top of a bar on the scale.")
