"""G3 · Draw scaled picture and bar graphs. Custom CCSS lesson (3.MD.B.3), L8 build 3 (Tim, 12 Dec: "Build all 4 as
shown"; mockup /mnt/project-files/large/L8/build3/3-g3-scaled-graphs.png).
Today G3 only reads scaled graphs (g3-interpret-charts) and G2 draws with a key of 1; this lesson DRAWS a picture graph
and a bar graph with a key (scale) of 2, 5 or 10. One lesson for both graphs (Tim's choice 1): the idea is the same,
count in 2s, 5s or 10s. Half symbols are Harder (★★★) only (Tim's choice 2). K-3 steps: Make it, See it, Write it.
Money in riyals. Pictures: picture graphs (defs/_yb57.picgraph), bar graphs (defs/_yb55.bar_graph), data tables."""
from lessons import BOX, choices, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._cc_b2 import side
from defs._yb36 import dtable
from defs._yb55 import bar_graph
from defs._yb57 import picgraph

BAR = lambda cats, vals, step: {"k": "bargraph", "cats": cats, "vals": vals, "step": step}
PIC = lambda key: {"k": "picturegraph", "key": key}
SKIP = lambda step, to: {"k": "numberline", "from": 0, "to": to, "step": step, "labels": "all"}
TAB = lambda heads, rows, w=(150, 130): dtable(heads, rows, widths=list(w), rh=50, fs=28)
OR, GR, PU, BL = "#f6a04d", "#8fd18a", "#c59be6", "#5fb5ee"

BOOKS = TAB(["Name", "Books read"], [["Sara", 8], ["Omar", 6], ["Mariam", 10]], (150, 170))
FRUIT = TAB(["Fruit", "Children"], [["apple", 15], ["banana", 25], ["dates", 20], ["orange", 10]])
MONEY = TAB(["Class", "Money (QR)"], [["Class A", 30], ["Class B", 50], ["Class C", 40]], (150, 180))

L = dict(
    id="G3_Draw_scaled_picture_and_bar_graphs", warm_h=30, check_h=46,
    tools=["picturegraph", "bargraph", "datatable", "numberline"],
    grade="Grade 3",
    title="Draw scaled picture and bar graphs",
    ican="I can draw a picture graph and a bar graph with a key of 2, 5 or 10.",
    ccss="3.MD.B.3",
    wrm="Custom CCSS lesson · L8 build 3",
    student_intro="In this lesson we will draw picture graphs and bar graphs where 1 picture or 1 square stands for 2, 5 or 10.",
    warm4=[
        dict(q='<p class="big">5 × 6 =</p>', a="30", slide="5 × 6 = ___", strand="Multiplication", when="fluency", calc=True),
        dict(q='<p class="big">40 ÷ 10 =</p>', a="4", slide="40 ÷ 10 = ___", strand="Division", when="last week", calc=True),
        dict(q=f'How many children chose pears?{picgraph(["Apples", "Pears"], [8, 6], key=2, col=GR)}{frame(f"{BOX} children")}', a="6",
             slide="1 circle = 2 children. How many chose pears?", strand="Statistics", when="last week"),
        dict(q='<p class="big">246 + 138 =</p>', a="384", slide="246 + 138 = ___", strand="Add 3-digit numbers", when="last term", calc=True),
    ],
    prereq=[
        dict(q=f'Count in 5s. Circle the next number. <p class="big">5, 10, 15, ___</p>{choices([16, 20, 25])}', a="20", slide="Count in 5s: 5, 10, 15, ___"),
        dict(q=f'Count in 2s. Circle the next number. <p class="big">2, 4, 6, 8, ___</p>{choices([9, 10, 12])}', a="10", slide="Count in 2s: 2, 4, 6, 8, ___"),
        dict(q=f'1 circle stands for 10 riyals. How many riyals?{picgraph(["Ali"], [30], key=10, what="riyal", col=OR)}{frame(f"{BOX} riyals")}', a="30",
             slide="1 circle = 10 riyals. Ali has 3 circles. How many riyals?"),
    ],
    intro=dict(
        vocab=[("key", "what 1 picture stands for"), ("scale", "the numbers up the side of a bar graph"), ("count in 2s, 5s, 10s", "2, 4, 6 ... 5, 10, 15 ... 10, 20, 30")],
        svg=side(picgraph(["Sara", "Omar"], [8, 6], key=2, what="book", r=24, fs=28, lab_w=120),
                 bar_graph(["apple", "banana"], [15, 25], 30, step=5, cw=90, gap=30, fs=26, H=200), gap=40),
        rule="Read the key or the scale. Count in 2s, 5s or 10s to the number. Draw that many pictures, or draw the bar up to the number.",
        stem="1 picture stands for ___. I count in ___s. ___ is ___ pictures.",
    ),
    ido=[
        dict(prompt="Draw the picture graph. 1 circle stands for 2 books.", wide=True,
             svg=side(BOOKS, picgraph(["Sara", "Omar", "Mariam"], [None, None, None], key=2, what="book", per=6, title="Books read"), gap=40),
             work=frame(f'Sara: 8 books = {BOX} circles'), a="4 circles (8 ÷ 2 = 4). Omar 3 circles, Mariam 5 circles."),
        dict(prompt="Draw the bar for dates: 20 children. The scale counts in 5s.",
             svg=bar_graph(["apple", "banana", "dates"], [15, 25, None], 30, step=5, cw=96, gap=34, ylab="Children", fs=30),
             work=frame(f'The dates bar stops at {BOX}'), a="20"),
    ],
    wedo=[
        dict(prompt="Draw the bars for dates and orange. The scale counts in 5s.", wide=True,
             svg=side(FRUIT, bar_graph(["apple", "banana", "dates", "orange"], [15, 25, None, None], 30, step=5, cw=84, gap=26, fs=26, H=210), gap=36),
             work=frame(f'dates: the bar stops at {BOX}') + frame(f'orange: the bar stops at {BOX}'), a="20 and 10"),
        dict(prompt="Draw the picture graph. 1 circle stands for 5 children.", wide=True,
             svg=side(TAB(["Sport", "Children"], [["Football", 20], ["Swimming", 15], ["Running", 10]], (170, 140)),
                      picgraph(["Football", "Swimming", "Running"], [None, None, None], key=5, per=5, lab_w=190, col=GR), gap=36),
             work=frame(f'Football: {BOX} circles'), a="4 circles (20 ÷ 5). Swimming 3 circles, Running 2 circles."),
        dict(prompt="Draw the bars. The scale counts in 10s.", wide=True,
             svg=side(TAB(["Car", "Number"], [["red", 30], ["blue", 50], ["white", 40]]),
                      bar_graph(["red", "blue", "white"], [None, None, None], 60, step=10, cw=90, gap=30, fs=26, H=210), gap=36),
             work=frame(f'blue: the bar stops at {BOX}'), a="50. Red stops at 30, white at 40."),
    ],
    youdo=[
        dict(stars=1, prompt="Draw the picture graph. 1 circle stands for 2 stickers.", wide=True,
             svg=side(TAB(["Name", "Stickers"], [["Ali", 6], ["Noor", 4]]), picgraph(["Ali", "Noor"], [None, None], key=2, what="sticker", per=4, col=PU), gap=36),
             work=frame(f'Ali: {BOX} circles'), a="3 circles. Noor 2 circles."),
        dict(stars=1, prompt="Draw the bar for red: 8 votes. The scale counts in 2s.",
             svg=bar_graph(["blue", "red", "green"], [6, None, 4], 10, step=2, cw=96, gap=34, ylab="Votes", fs=30),
             work=frame(f'The red bar stops at {BOX}'), a="8"),
        dict(stars=2, prompt="Draw the picture graph. 1 circle stands for 10 riyals.", wide=True,
             svg=side(MONEY, picgraph(["Class A", "Class B", "Class C"], [None, None, None], key=10, what="riyal", per=5, lab_w=170, title="Money for the book fair"), gap=36),
             work=frame(f'Class B needs {BOX} circles'), a="5 circles (50 ÷ 10). Class A 3 circles, Class C 4 circles."),
        dict(stars=2, prompt="Draw the bars for Monday and Tuesday. The scale counts in 5s.", wide=True,
             svg=side(TAB(["Day", "Cups sold"], [["Monday", 25], ["Tuesday", 35]], (160, 150)),
                      bar_graph(["Monday", "Tuesday"], [None, None], 40, step=5, cw=110, gap=40, fs=26, H=210), gap=36),
             work=frame(f'Tuesday: the bar stops at {BOX}'), a="35. Monday stops at 25."),
        dict(stars=2, prompt="1 circle stands for 5 shells. Huda has 45 shells. How many circles does Huda need?",
             svg=picgraph(["Huda"], [None], key=5, what="shell", per=9, col=BL), work=frame(f'{BOX} circles'), a="9 (45 ÷ 5)"),
        dict(stars=3, prompt="1 circle stands for 10 riyals. Class D has QR 35. How many circles? Draw them.",
             svg=picgraph(["Class D"], [None], key=10, what="riyal", per=5, lab_w=170), work=frame(f'{BOX} circles'), a="3 and a half circles (3 circles = 30, half a circle = 5)"),
        dict(stars=3, prompt="Ahmed has 40 shells, Mona has 25 and Ali has 50. Which key gives whole circles for every row? Circle.",
             work=choices(["key of 2", "key of 5", "key of 10"]), a="key of 5 (8, 5 and 10 circles)"),
    ],
    exit=[
        dict(wide=True, prompt="1 circle stands for 5 books. Draw the circles for 20 books.", svg=picgraph(["Ali"], [None], key=5, what="book", per=5),
             work=frame(f'{BOX} circles'), a="4"),
        dict(wide=True, prompt="Draw the bar for Red: 30. The scale counts in 10s.",
             svg=bar_graph(["Blue", "Red", "Green"], [20, None, 10], 40, step=10, cw=90, gap=30, fs=28, H=200), work=frame(f'The bar stops at {BOX}'), a="30"),
    ],
)

L["guide_src"] = "Our custom guide (Guide D format) · 3.MD.B.3"
L["guide_url"] = ""
L["guide"] = guide(
    one="To draw a scaled graph, read the key or the scale, count in 2s, 5s or 10s to the number, and draw that many pictures or a bar up to the number.",
    dnm="1 picture is not 1 any more: say the key out loud first (“1 circle stands for 2”). Count in the key, touching each picture.",
    model="A picture graph with a key (1 circle = 2, 5 or 10) and a bar graph with a scale in 2s, 5s or 10s, each next to its data table.",
    avoid="Drawing one picture for each thing (8 circles for 8 books). Ask: “What does 1 circle stand for?”",
    strands=["multiplication", "division", "statistics", "add 3-digit numbers"],
    checks=["Count in 5s: 20.", "Count in 2s: 10.", "3 circles of 10 riyals: 30."],
    gate="if counting in 2s, 5s or 10s is not secure, count on a number line first (G2 Draw picture graphs keeps a key of 1).",
    vocab=[("key", "what 1 picture stands for"), ("scale", "the numbers up the side of a bar graph"), ("count in 2s, 5s, 10s", "2, 4, 6 ... 5, 10, 15 ... 10, 20, 30")],
    words=["“What does 1 picture stand for?”", "“Count in the key: 2, 4, 6, 8.”", "“Where does the bar stop?”"],
    routine="Make it: count out cubes in groups of the key. See it: one picture for each group. Write it: ___ is ___ pictures.",
    route=["Picture graph, key of 2 (books).", "Bar graph, scale of 5: the bar stops at the number."],
    ido_watch=["<b>8 circles for 8 books:</b> “1 circle stands for 2 books. Count in 2s.”"],
    talk="A reads the key, B counts in the key and draws. Change jobs for each row.",
    wedo_watch=["<b>Bar stops one gridline short or long:</b> “Count up the scale in 5s. Stop at 20.”"],
    stuck="Make it with cubes: put the cubes in groups of the key, then draw 1 circle for each group.",
    indep="Check every student's first ★ problem within 2 minutes. Number lines (2s, 5s, 10s) and cubes on the tables.",
    skip="Protect: one picture graph and one bar graph with whole pictures. Half circles and choosing the key (★★★) are the Harder level.",
    exits=["20 books, key of 5: 4 circles. Shows: divides by the key.", "Red 30, scale of 10: the bar stops at 30. Shows: reads the scale."],
    show="“1 circle stands for 10 riyals. Omar has QR 60. How many circles?” (6.) “How did you count?”",
    stems="“1 picture stands for ___. I count in ___s. ___ is ___ pictures.” “The bar stops at ___.”",
    support="Cubes, number lines counting in 2s, 5s and 10s, and squared paper for the bars.",
)
L["warm_guide"] = warm_guide(["multiplication", "division", "statistics", "add 3-digit numbers"], "Give a multiplication chart for boxes 1 and 2 and base 10 blocks for box 4.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will draw picture graphs and bar graphs where 1 picture or 1 square stands for 2, 5 or 10.",
    point="Read the key or the scale first. Count in 2s, 5s or 10s to the number. Draw that many pictures, or draw the bar up to the number.",
    ell="Pre-teach key and scale: point to the key under the picture graph and the numbers up the side of the bar graph. Frame: “1 circle stands for 2.”",
    student="“1 picture stands for 2. I count in 2s.” Choral, partner, alone.",
    tier2="Make it with cubes: 8 cubes in groups of 2 make 4 groups, so 4 circles.",
    watch="One picture for each thing. Response: “What does 1 circle stand for?”")


def S(concrete, visual, say, tools):
    return dict(concrete=concrete, visual=visual, say=say, tools=tools)


def pg(n, key, thing, circles, tools):
    """a picture graph row: Make it, See it, Write it."""
    return S([f"Make it: count out {n} cubes.", f"Put them in groups of {key}.", f"Count the groups: {circles}."],
             [f"See it: draw 1 circle for each group of {key}.", f"Count in {key}s as you draw: {', '.join(str(key * i) for i in range(1, circles + 1))}."],
             f"“1 circle stands for {key} {thing}. {n} is {circles} circles.”", tools)


def bg(n, step, tools):
    return S([f"Make it: build a tower of cubes, 1 cube for each {step}.", f"Count up the tower in {step}s to {n}."],
             [f"See it: count up the scale in {step}s: {', '.join(str(step * i) for i in range(1, n // step + 1))}.", f"Draw the bar up to {n}."],
             f"“The scale counts in {step}s. The bar stops at {n}.”", tools)


finish(L, {
    "prereq": [
        N("We count in 5s.", "Counting in 5s adds 5 each time.", ["Say 5, 10, 15.", "Add 5 more: 20.", "Circle 20."], "Frame: “5, 10, 15, 20.”", "Count fingers in 5s (hands).",
          "Circling 16 (adds 1). Response: “We count in 5s, not 1s.”", tools=[SKIP(5, 30)], best=[SKIP(5, 30), {"k": "hundred", "multiples": 5}],
          support=S(["Hold up hands one at a time: 5, 10, 15, 20."], ["Number line in 5s."], "“Add 5 each time.”", [SKIP(5, 30)])),
        N("We count in 2s.", "Counting in 2s adds 2 each time.", ["Say 2, 4, 6, 8.", "Add 2 more: 10.", "Circle 10."], "Frame: “2, 4, 6, 8, 10.”", "Count pairs of socks.",
          "Circling 9 (adds 1). Response: “We count in 2s.”", tools=[SKIP(2, 12)], best=[SKIP(2, 12), {"k": "hundred", "multiples": 2}],
          support=S(["Put out pairs of cubes. Count 2, 4, 6, 8, 10."], ["Number line in 2s."], "“Add 2 each time.”", [SKIP(2, 12)])),
        N("We read a key of 10.", "Each circle stands for 10 riyals, so 3 circles is 10, 20, 30.", ["Read the key: 1 circle = 10 riyals.", "Count in 10s: 10, 20, 30.", "Write 30."],
          "Frame: “3 circles is 30 riyals.”", "Use QR 10 notes: 3 notes.", "Writing 3 (counts circles). Response: “1 circle stands for 10.”",
          tools=[PIC(10)], best=[PIC(10), SKIP(10, 50)],
          support=S(["Put out 3 play QR 10 notes.", "Count 10, 20, 30."], ["Count the circles in 10s."], "“1 circle is 10 riyals.”", [PIC(10)])),
    ],
    "ido": [
        N("We draw a picture graph with a key of 2.", "1 circle stands for 2 books, so we count in 2s to each number.",
          ["Read the key: 1 circle = 2 books.", "Count in 2s to 8: 2, 4, 6, 8.", "Draw 4 circles for Sara.", "Omar 6: 3 circles. Mariam 10: 5 circles."],
          "Point to the key. Frame: “1 circle stands for 2 books.”", "Make it: 8 cubes in pairs, 4 pairs.", "Drawing 8 circles. Response: “1 circle is 2 books.”",
          tools=[PIC(2), SKIP(2, 10)], best=[PIC(2), SKIP(2, 10)], say="“I count in 2s and draw 1 circle each time.”",
          support=pg(8, 2, "books", 4, [PIC(2)])),
        N("We draw a bar on a scale of 5.", "The scale counts in 5s. The bar stops at 20.", ["Count up the scale: 5, 10, 15, 20.", "Draw the bar up to 20."],
          "Frame: “The bar stops at 20.”", "Make it: a tower of 4 cubes, 1 cube for each 5.", "Stopping at 4 (counts lines). Response: “Read the numbers: 5, 10, 15, 20.”",
          tools=[BAR(["apple", "banana", "dates"], [15, 25, 20], 5)], best=[BAR(["apple", "banana", "dates"], [15, 25, 20], 5), SKIP(5, 30)],
          support=bg(20, 5, [BAR(["apple", "banana", "dates"], [15, 25, 20], 5)])),
    ],
    "wedo": [
        N("We draw 2 bars on a scale of 5.", "Each gridline is 5 more. Dates stop at 20, orange at 10.", ["Dates: count 5, 10, 15, 20. Stop.", "Orange: count 5, 10. Stop."],
          "Partners: A counts up the scale, B draws.", "Make it: towers of 4 and 2 cubes.", "Orange bar to 15. Response: “Count in 5s: stop at 10.”",
          tools=[BAR(["apple", "banana", "dates", "orange"], [15, 25, 20, 10], 5)], best=[BAR(["apple", "banana", "dates", "orange"], [15, 25, 20, 10], 5), SKIP(5, 30)],
          support=bg(20, 5, [BAR(["apple", "banana", "dates", "orange"], [15, 25, 20, 10], 5)])),
        N("We draw a picture graph with a key of 5.", "1 circle stands for 5 children: 20 is 4 circles.", ["Read the key: 1 circle = 5.", "Football 20: 5, 10, 15, 20: 4 circles.", "Swimming 15: 3 circles. Running 10: 2 circles."],
          "Frame: “20 is 4 circles.”", "Make it: 20 cubes in groups of 5.", "Drawing 20 circles. Response: “What does 1 circle stand for?”",
          tools=[PIC(5)], best=[PIC(5), SKIP(5, 20)], support=pg(20, 5, "children", 4, [PIC(5)])),
        N("We draw bars on a scale of 10.", "The scale counts in 10s: red 30, blue 50, white 40.", ["Red: 10, 20, 30.", "Blue: 10, 20, 30, 40, 50.", "White: up to 40."],
          "Frame: “The blue bar stops at 50.”", "Make it: towers of 3, 5 and 4 cubes.", "Blue bar to 5. Response: “The scale counts in 10s.”",
          tools=[BAR(["red", "blue", "white"], [30, 50, 40], 10)], best=[BAR(["red", "blue", "white"], [30, 50, 40], 10), SKIP(10, 60)],
          support=bg(50, 10, [BAR(["red", "blue", "white"], [30, 50, 40], 10)])),
    ],
    "youdo": [
        N("We draw a picture graph with a key of 2.", "★ 1 circle stands for 2 stickers: 6 is 3 circles, 4 is 2 circles.", ["Count in 2s to 6: 3 circles.", "Count in 2s to 4: 2 circles."],
          "Frame: “6 is ___ circles.”", "Make it with cubes in pairs.", "Drawing 6 circles. Response: “1 circle is 2.”", tell="“Count in 2s as you draw.”",
          tools=[PIC(2)], best=[PIC(2), SKIP(2, 8)], support=pg(6, 2, "stickers", 3, [PIC(2)])),
        N("We draw a bar on a scale of 2.", "★ The scale counts in 2s: 2, 4, 6, 8.", ["Count up in 2s to 8.", "Draw the bar to 8."], "Frame: “The bar stops at 8.”", "Point to each gridline as you count.",
          "Bar to 4 (counts lines). Response: “Read the numbers.”", tell="“Read the scale. Stop at 8.”",
          tools=[BAR(["blue", "red", "green"], [6, 8, 4], 2)], best=[BAR(["blue", "red", "green"], [6, 8, 4], 2), SKIP(2, 10)], support=bg(8, 2, [BAR(["blue", "red", "green"], [6, 8, 4], 2)])),
        N("We draw a picture graph with a key of 10.", "★★ 1 circle stands for 10 riyals: 30 is 3, 50 is 5, 40 is 4 circles.", ["Count in 10s to 30: 3 circles.", "To 50: 5 circles.", "To 40: 4 circles."],
          "Frame: “Class B needs ___ circles.”", "Use QR 10 notes: 1 note for each circle.", "Drawing 50 circles. Response: “1 circle is 10 riyals.”", tell="“Count in 10s.”",
          tools=[PIC(10)], best=[PIC(10), SKIP(10, 50)], support=pg(50, 10, "riyals", 5, [PIC(10)])),
        N("We draw bars on a scale of 5.", "★★ Count up in 5s: Monday 25, Tuesday 35.", ["Monday: 5, 10, 15, 20, 25.", "Tuesday: on to 35."], "Frame: “Tuesday stops at ___.”", "Towers of 5 and 7 cubes.",
          "Tuesday to 30. Response: “Count on 5 more: 35.”", tell="“The scale counts in 5s.”",
          tools=[BAR(["Monday", "Tuesday"], [25, 35], 5)], best=[BAR(["Monday", "Tuesday"], [25, 35], 5), SKIP(5, 40)], support=bg(35, 5, [BAR(["Monday", "Tuesday"], [25, 35], 5)])),
        N("We find how many circles make 45.", "★★ 1 circle stands for 5, so count in 5s to 45: 9 circles.", ["Count in 5s: 5, 10, 15 ... 45.", "Count the jumps: 9.", "45 ÷ 5 = 9."],
          "Frame: “45 is ___ circles.”", "Number line in 5s to 45.", "Writing 45 (one per shell). Response: “1 circle is 5 shells.”", tell="“Count in 5s and keep track.”",
          tools=[SKIP(5, 45)], best=[PIC(5), SKIP(5, 45)], support=pg(45, 5, "shells", 9, [SKIP(5, 45)])),
        N("We draw 35 with a key of 10.", "★★★ 3 circles make 30. 5 more is half of 10, so draw half a circle.", ["Count in 10s: 10, 20, 30.", "5 is left: half of 10.", "Draw 3 circles and half a circle."],
          "Frame: “35 is 3 and a half circles.”", "QR 10 notes and a QR 5 note.", "Drawing 4 circles (40). Response: “Is 4 circles 35 or 40?”", tell="“Half a circle is half the key.”",
          tools=[PIC(10)], best=[PIC(10), {"k": "fractionbar", "den": 2, "shaded": 1}],
          support=S(["Make it: 3 QR 10 notes and 1 QR 5 note.", "QR 5 is half of QR 10."], ["See it: 3 circles and a half circle."], "“Half a circle is 5 riyals.”", [PIC(10)])),
        N("We choose the key.", "★★★ The key must count to every number: 40, 25 and 50 are all in the 5s count.", ["Key of 2: 25 is not in the 2s count.", "Key of 10: 25 is not in the 10s count.", "Key of 5: 8, 5 and 10 circles."],
          "Forced choice: “2, 5 or 10?”", "Count in 2s, 5s and 10s on a number line; mark 25.", "Circling key of 10. Response: “Can you count to 25 in 10s?”", tell="“Try each key on 25.”",
          tools=[SKIP(5, 50)], best=[SKIP(5, 50), {"k": "hundred", "multiples": 5}],
          support=S(["Make 25 with cubes. Try groups of 2, 5 and 10.", "Only groups of 5 use every cube."], ["Number lines in 2s, 5s and 10s. Find 25."], "“The key must count to every number.”", [SKIP(5, 50)])),
    ],
    "exit": [
        N("We draw 20 books with a key of 5.", "1 circle stands for 5 books: 20 is 4 circles.", ["Count in 5s to 20: 4 circles.", "Draw 4 circles."], "Read the problem aloud once.", "Allow the 5s number line.",
          "Drawing 20 circles. Note who draws one per book.", reveals="Divides by the key.", tools=[PIC(5)], best=[PIC(5), SKIP(5, 20)], support=pg(20, 5, "books", 4, [PIC(5)])),
        N("We draw a bar to 30 on a scale of 10.", "The scale counts in 10s: the bar stops at 30.", ["Count up: 10, 20, 30.", "Draw the bar to 30."], "Read the problem aloud once.", "Point to the scale.",
          "Bar to 3 or 40. Note who counts lines.", reveals="Reads the scale.", tools=[BAR(["Blue", "Red", "Green"], [20, 30, 10], 10)],
          best=[BAR(["Blue", "Red", "Green"], [20, 30, 10], 10), SKIP(10, 40)], support=bg(30, 10, [BAR(["Blue", "Red", "Green"], [20, 30, 10], 10)])),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we multiply 5 × 6.", steps=["5 groups of 6.", "Count in 5s 6 times: 5, 10, 15, 20, 25, 30.", "Write 30."], point="5 × 6 is 6 fives: 30.",
        ell="Frame: “5 times 6 is 30.”", tier2="Multiplication chart: the 5s column.", watch="Writing 11 (5 + 6). Response: “5 groups of 6.”",
        tools=[{"k": "multchart", "col": 5, "hit": [5, 6]}], support=S(["Make 5 rows of 6 counters.", "Count: 30."], ["Draw 5 rows of 6 dots."], "“5 groups of 6 is 30.”", [{"k": "array", "rows": 5, "cols": 6, "showTotal": True}])),
    _gd(intro="In this box we divide 40 by 10.", steps=["How many 10s make 40?", "10, 20, 30, 40: 4 tens.", "Write 4."], point="40 is 4 tens, so 40 ÷ 10 = 4.",
        ell="Frame: “40 divided by 10 is 4.”", tier2="4 ten rods.", watch="Writing 30 (40 − 10). Response: “How many 10s?”",
        tools=[SKIP(10, 40)], support=S(["Put out 40 cubes in towers of 10.", "Count the towers: 4."], ["Number line in 10s to 40."], "“40 is 4 tens.”", [SKIP(10, 40)])),
    _gd(intro="In this box we read a picture graph.", steps=["Read the key: 1 circle = 2.", "Pears: 3 circles.", "Count in 2s: 2, 4, 6."], point="Each circle stands for 2 children, so 3 circles is 6.",
        ell="Frame: “1 circle stands for 2.”", tier2="Point and count in 2s.", watch="Writing 3 (counts circles). Response: “Read the key.”",
        tools=[PIC(2)], support=S(["Make 3 pairs of cubes.", "Count in 2s: 6."], ["Count the circles in 2s."], "“1 circle is 2 children.”", [PIC(2)])),
    _gd(intro="In this box we add 246 + 138.", steps=["Ones: 6 + 8 = 14: write 4, exchange 1 ten.", "Tens: 4 + 3 + 1 = 8.", "Hundreds: 2 + 1 = 3. Write 384."], point="14 ones is 1 ten and 4 ones: exchange.",
        ell="Frame: “6 + 8 is 14. I exchange 10 ones for 1 ten.”", tier2="Base 10 blocks.", watch="Writing 374 (forgets the ten). Response: “14 ones: 1 ten and 4 ones.”",
        tools=[{"k": "column", "op": "+", "a": 246, "b": 138}], support=S(["Build 246 and 138 with base 10.", "Exchange 10 ones for 1 ten.", "Read 384."], ["Column method."], "“10 ones make 1 ten.”", [{"k": "base10", "a": 246, "b": 138, "op": "+"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---- K-3 steps (Tim): Make it, See it, Write it, on every drawing problem (How to do it) ----
import defs._wordprob as _WP  # noqa: E402


def _pgs(n, key, circ, thing):
    return [f"Read the key: 1 circle = {key} {thing}.", f"Make it: {n} cubes in groups of {key}: {circ} groups.",
            f"See it: draw {circ} circles. Count in {key}s: {', '.join(str(key * i) for i in range(1, circ + 1))}.", f"Write it: {n} {thing} = {circ} circles."]


def _bgs(n, step):
    return [f"Read the scale: it counts in {step}s.", f"Make it: a tower of {n // step} cubes, 1 cube for each {step}.",
            f"See it: count up the scale: {', '.join(str(step * i) for i in range(1, n // step + 1))}.", f"Write it: the bar stops at {n}."]


for (_sec, _i), _st in {
    ("ido", 0): _pgs(8, 2, 4, "books") + ["Omar 6: 3 circles. Mariam 10: 5 circles."],
    ("ido", 1): _bgs(20, 5),
    ("wedo", 0): _bgs(20, 5) + ["Orange: count 5, 10. The bar stops at 10."],
    ("wedo", 1): _pgs(20, 5, 4, "children") + ["Swimming 15: 3 circles. Running 10: 2 circles."],
    ("wedo", 2): _bgs(50, 10) + ["Red stops at 30. White stops at 40."],
    ("youdo", 0): _pgs(6, 2, 3, "stickers") + ["Noor 4: 2 circles."],
    ("youdo", 1): _bgs(8, 2),
    ("youdo", 2): _pgs(50, 10, 5, "riyals") + ["Class A 30: 3 circles. Class C 40: 4 circles."],
    ("youdo", 3): _bgs(35, 5) + ["Monday stops at 25."],
    ("youdo", 4): _pgs(45, 5, 9, "shells"),
    ("youdo", 5): ["Read the key: 1 circle = 10 riyals.", "Make it: 3 QR 10 notes and 1 QR 5 note.", "See it: 3 circles and half a circle (half of 10 is 5).", "Write it: QR 35 = 3 and a half circles."],
    ("exit", 0): _pgs(20, 5, 4, "books"),
    ("exit", 1): _bgs(30, 10),
}.items():
    _WP.note(L[_sec][_i], steps=_st)
