"""Grade 1 · Draw picture graphs (1-1).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). A picture graph shows data with one symbol for each item and always has a key
(1 symbol = 1). Draw from a table, a tally chart or a picture; same symbol, same size, in a line; a row with no symbols
is 0. Assessment formats added: multiple choice, explain why, how many in all (1.MD.C.4). Pictures are our own: picture graphs with
a key and empty rows to draw in. Year build yb52 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, wq, Wm, calc, choices, tally, dtable, mixed,
                        balance, pictogram, symrow, CT, GRID, CMP)

V = "1 vote"


def blank(cats, head, key=V, sym="circle", slots=None, given=None, ghead="Number"):
    n = slots or max([g[1] if isinstance(g, tuple) else g for g in given] if given else [6]) + 1
    return pictogram(cats, [None] * len(cats), sym=sym, key=key, head=head, slots=n, given=given, ghead=ghead)


FLOWERS = pictogram(["sunflower", "daisy", "tulip"], [4, 3, 5], sym="star", key="1 flower", head=("Flower", "Flowers"), slots=5, slot=False)

WARM4 = [
    calc("8 + 6 =", "14", "Addition", "fluency"),
    Wm(wq("Circle the heavier one.", balance("melon", "apple", "left", s=70, W=300)) + choices(["melon", "apple"]), "melon",
       "Which is heavier?", "Mass", "last week"),
    calc("Half of 12 =", "6", "Halves", "last month"),
    calc("20 + 30 =", "50", "Add 10s", "last term"),
]

L = dict(
    id="G1_Draw_pictograms_1_1", warm_h=30, check_h=46,
    tools=["counters", "objects", "grid", "barmodel"],
    grade="Grade 1",
    title="Draw pictograms (1-1)",
    ican="I can draw a pictogram. I draw 1 symbol for each one.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 4",
    prereq=[
        dict(q=wq("Count the tally marks.", tally(9)) + fr("{S}"), a="9", slide="Count the tally marks."),
        dict(q=wq("Double 3.", None, "3 + 3 = {B}"), a="6", slide="Double 3 = ___"),
        dict(q=wq("Count the apples.", mixed([("apple", 7)], per=4, s=40)) + fr("{S}"), a="7", slide="Count the apples."),
    ],
    intro=dict(
        vocab=[("pictogram", "a chart that uses symbols to show how many"), ("key", "tells what 1 symbol shows"),
               ("symbol", "the picture we draw again and again")],
        svg=pictogram(["spotted", "striped", "plain"], [5, 4, 6], key="1 sock", head=("Sock", "Number of socks")),
        rule="Read the key: 1 circle = 1. Draw 1 circle for each one. Same symbol, same size, in a line.",
        stem="The key shows 1 circle = 1 ___. ___ children chose ___, so I draw ___ circles.",
    ),
    ido=[
        dict(prompt="Complete the pictogram. Use the numbers.", wide=True, svg=blank(["spotted", "striped", "plain"], ("Sock", "Pictogram"), key="1 sock", given=[5, 4, 6]),
             a="spotted 5, striped 4, plain 6 circles",
             notes="SAY: “The key shows 1 circle = 1 sock.” Spotted is 5: draw 5 circles in a line, same size. Then striped 4, plain 6."),
        dict(prompt="Count the animals. Complete the pictogram.", wide=True, svg=svg.stack(mixed([("cat", 4), ("dog", 6), ("bird", 3)], per=13, s=44, seed=6), blank(["cat", "dog", "bird"], ("Animal", "Number of animals"), key="1 animal", slots=7), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="", a="cat 4, dog 6, bird 3 circles",
             notes="Count ONE kind at a time; cross each one off. Then draw 1 circle for each animal."),
    ],
    wedo=[
        dict(prompt="Complete the pictogram. Use the tally chart.", wide=True, svg=blank(["apple", "banana", "pear"], ("Fruit", "Pictogram"), key="1 child", given=[("t", 7), ("t", 3), ("t", 5)], ghead="Tally"),
             a="apple 7, banana 3, pear 5 circles", notes="Count each tally first (5 is the gate). Then draw that many circles."),
        dict(prompt="Find how many children chose tennis.",
             svg=pictogram(["football", "tennis", "rugby"], [5, 0, 6], sym="square", key="1 child", head=("Sport", "Number of children")),
             work=big("{B} children"), a="0 children", notes="SAY: “No symbols means 0 children chose it. The row is not unfinished.”"),
        dict(prompt="Complete the pictogram. 1 circle = 1 vote.", wide=True, svg=blank(["blue", "yellow", "green"], ("Color", "Pictogram"), given=[6, 7, 5], ghead="Votes"),
             a="blue 6, yellow 7, green 5 circles", notes="Line up the circles from the left so the rows are easy to compare."),
    ],
    youdo=[
        dict(stars=1, prompt="4 children chose red. Draw the circles.", svg=pictogram(["red"], [None], key="1 child", head=("Color", "Number of children"), slots=6),
             a="4 circles"),
        dict(stars=1, prompt="Complete the pictogram. Use the numbers.", wide=True, svg=blank(["cat", "dog"], ("Pet", "Pictogram"), key="1 child", given=[3, 5]), a="cat 3, dog 5 circles"),
        dict(stars=1, prompt="Count the shapes. Complete the pictogram.", wide=True, svg=svg.stack(mixed([("square", 5), ("triangle", 3)], per=8, s=46, seed=2), blank(["square", "triangle"], ("Shape", "Number of shapes"), key="1 shape", slots=6), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="", a="square 5, triangle 3 circles"),
        dict(stars=2, prompt="Complete the pictogram. Use the tally chart.", wide=True,
             svg=blank(["pencil", "eraser", "ruler"], ("Item", "Pictogram"), key="1 item", given=[("t", 4), ("t", 7), ("t", 6)], ghead="Tally"),
             a="pencil 4, eraser 7, ruler 6 circles"),
        dict(stars=2, prompt="Tamim drew this pictogram. What is missing? Circle.",
             svg=pictogram(["rice", "fish", "salad"], [6, 3, 4], sym="triangle", head=("Lunch", "Number of children"), show_key=False),
             work=choices(["a key", "a row", "a symbol"]), a="a key"),
        dict(stars=2, prompt="7 children chose football. Saad drew this. Is Saad right? Explain why.", svg=symrow(6, s=44),
             work=yes_no() + fr("Saad needs {S} circles."), a="No. 7 children: 7 circles, not 6."),
        dict(stars=3, prompt="There are 4 sunflowers. There is 1 fewer daisy than sunflowers. Complete the pictogram.",
             svg=pictogram(["sunflower", "daisy"], [4, None], sym="star", key="1 flower", head=("Flower", "Number of flowers"), slots=6),
             a="daisy: 3 stars", multistep=False),
        dict(stars=3, prompt="How many flowers are there in total? Write the number sentence.", svg=FLOWERS, work=True, a="4 + 3 + 5 = 12 flowers"),
    ],
    exit=[
        dict(prompt="Complete the pictogram. Use the numbers.", svg=blank(["blue", "red"], ("Color", "Pictogram"), given=[5, 3], ghead="Votes"), a="blue 5, red 3 circles"),
        dict(prompt="1 circle = 1 vote. How many circles do you draw for 8 votes?", work=big("{B} circles"), a="8 circles"),
    ],
)
L["student_intro"] = "In this lesson we will draw pictograms. 1 symbol shows 1. Every pictogram has a key."
finish_warm(L, WARM4, "Make 10 first with a ten frame; act out box 2; share 12 cubes onto 2 plates for box 3; count ten rods for box 4.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 4 · Draw pictograms (1-1)"
L["guide_url"] = "https://drive.google.com/file/d/1ZNnjpXTfajBk93LZBelam87ywKS0SQwz/view"
L["guide"] = guide(
    one="A pictogram shows data by drawing one identical symbol for each item, always with a key: “The key shows 1 ___ = 1 ___. ___ chose ___, so I draw ___ symbols.”",
    dnm="1 symbol = 1, and every pictogram needs a key. Same symbol, same size, evenly spaced, lined up from the left. A row with no symbols is 0.",
    model="Real objects in a line with one counter on each (a 3-D pictogram), then the drawn pictogram with its key.",
    avoid="One symbol worth 2, 5 or 10 (the next lessons); hard-to-draw symbols.",
    strands=["addition (fluency)", "mass (last week)", "halves (last month)", "add 10s (last term)"],
    checks=["Count a tally of 9.", "Double 3.", "Count 7 apples."],
    gate="if a child cannot match 1 to 1 (one counter on each object), stop: run the instructional assistant pre-teach with real objects and counters first.",
    vocab=[("pictogram", "a chart that uses symbols to show how many"), ("key", "tells what 1 symbol shows"),
           ("symbol", "the picture we draw again and again")],
    words=["“What does the key tell us? 1 symbol equals how many?”", "“How many chose ___? So how many symbols do we draw?”",
           "“Same symbol? Same size? Lined up?”", "“No symbols means 0.”"],
    routine="Read the number, read the key, draw 1 symbol each, count the row to check.",
    route=["Read the data (table or tally): count each one.", "Read the key: 1 circle = 1.", "Draw 1 circle for each one, same size, from the left.",
           "Count the row to check.", "A row of 0 gets no symbols.", "Spot a missing key."],
    ido_watch=["<b>Draws different sizes or gaps:</b> “Same size, lined up, so we can compare the rows.”",
               "<b>Draws a different symbol in each row:</b> “Use ONE symbol for every row.”"],
    talk="Partner A reads the number. Partner B draws the symbols and counts the row aloud. Swap for the next row.",
    wedo_watch=["<b>Reads an empty row as unfinished:</b> “No symbols means 0 chose it.”",
                "<b>Draws tally marks in the picture graph:</b> “Count the tally first, then draw circles.”"],
    stuck="Place a counter on the table for each one first, then draw a circle for each counter.",
    indep="Check every student's first ★ problem within 2 minutes. Counters on the tables. Read each table aloud.",
    skip="Protect: read the key, draw 1 symbol for each, count to check. Leave the ★★★ clue and total problems until drawing is secure.",
    exits=["Blue 5 circles, red 3 circles: draws from a table.", "8 circles: 1 symbol for each vote."],
    show="Show a pictogram with no key. “Can you read it? What is missing?” (the key).",
    stems="“The key shows 1 circle = 1 ___.” “___ children chose ___, so I draw ___ circles.” “There are none, so I draw 0 circles.”",
    support="Counters, small stickers, a printed pictogram frame with the key written, tally charts.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pictogram, key, symbol.",
                      point="A pictogram uses 1 symbol for 1 thing, so counting the symbols tells how many. The key says what 1 symbol shows.",
                      ell="Point to the key and say “1 circle = 1 sock”. Students repeat. Then point to a row and count the circles together.",
                      student="“The key shows 1 circle = 1 sock. There are 5 spotted socks, so I draw 5 circles.” Rehearse: choral, partner, on your own.",
                      tier2="Put 1 counter on each real sock, then draw 1 circle for each counter.",
                      watch="Students who forget the key. Response: “The key tells what 1 circle shows.”")

attach(L, {
    "prereq": [
        N("In this problem we count tally marks.", "A gate is 5, then count on: 6, 7, 8, 9.", ["Count the gate: 5.", "Count on: 6, 7, 8, 9."], "Frame: “There are 9 tally marks.”",
          "Touch each mark.", "Counting the gate as 4. Response: “The gate is 5.”", tools=[CT(9)]),
        N("In this problem we double 3.", "Double 3 is 3 and 3 more: 6.", ["3 and 3.", "3 + 3 = 6."], "Frame: “Double 3 is 6.”",
          "Show 3 fingers on each hand.", "Writing 5. Response: “Count both hands.”", tools=[CT(6)]),
        N("In this problem we count apples.", "Count each apple once: 7.", ["Touch each apple.", "Count: 7."], "Frame: “There are 7 apples.”",
          "Cross off each apple as you count.", "Counting one twice. Response: “Cross it off.”", tools=[CT(7)],
          stuck="Gate: if 1-to-1 matching is not secure, use real objects and counters first."),
    ],
    "ido": [
        N("In this problem we draw a pictogram from a table.", "1 circle = 1 sock, so we draw as many circles as the table says: 5, 4, 6.",
          ["Read the key: 1 circle = 1 sock.", "Spotted is 5: draw 5 circles.", "Striped 4, plain 6.", "Count each row to check."],
          "Frame: “The key shows 1 circle = 1 sock. I draw 5 circles.”", "Give a frame with the first row done.", "Drawing different sizes. Response: “Same size, lined up.”",
          say="“How many spotted socks? So how many circles?”", tools=[CT(6), GRID(10, 4)]),
        N("In this problem we count animals and draw them.", "Count each kind, then draw 1 circle for each animal.",
          ["Count the cats: 4.", "Count the dogs: 6.", "Count the birds: 3.", "Draw the circles."], "Frame: “There are 4 cats, so I draw 4 circles.”",
          "Cross off each animal as you count.", "Missing an animal. Response: “Cross it off when you count it.”", tools=[{"k": "objects", "items": [{"kind": "fish", "n": 4}]}]),
    ],
    "wedo": [
        N("In this problem we use a tally chart.", "Count the tally first (7, 3, 5), then draw that many circles.", ["Count the apple tally: 7.", "Draw 7 circles.", "Do banana and pear."],
          "Partner A counts the tally; partner B draws.", "Write the number next to each tally first.", "Drawing the tally marks. Response: “Count, then draw circles.”",
          tools=[CT(7)]),
        N("In this problem the tennis row is empty.", "No symbols means 0 children chose tennis.", ["Look at the tennis row.", "No squares.", "Write 0."],
          "Frame: “0 children chose tennis.”", "Point to each row.", "Saying the row is not finished. Response: “No symbols means 0.”", tools=[CT(0)]),
        N("In this problem we draw from a table.", "1 circle = 1 vote: 6, 7, 5 circles.", ["Read each number.", "Draw that many circles.", "Count to check."],
          "Frame: “6 children chose blue, so I draw 6 circles.”", "Counters first.", "Starting rows in different places. Response: “Line them up from the left.”",
          tools=[CT(7)]),
    ],
    "youdo": [
        N("In this problem we draw 4 circles.", "4 children: 4 circles.", ["Read 4.", "Draw 4 circles.", "Count to check."], "Frame: “I draw 4 circles.”",
          "4 counters first.", "Drawing 5. Response: “Count as you draw.”", tell="“1 circle for each child.”", tools=[CT(4)]),
        N("In this problem we use a table.", "Cat 3, dog 5: draw 3 and 5 circles.", ["Read cat: 3.", "Draw 3 circles.", "Read dog: 5.", "Draw 5 circles."],
          "Frame: “3 children chose cat, so I draw 3 circles.”", "Counters.", "Drawing in the wrong row. Response: “Finger on the word first.”",
          tell="“Check the row name.”", tools=[CT(5)]),
        N("In this problem we count shapes.", "Squares 5, triangles 3: draw 5 and 3 circles.", ["Count the squares: 5.", "Count the triangles: 3.", "Draw the circles."],
          "Frame: “There are 5 squares.”", "Cross off each shape.", "Drawing squares and triangles. Response: “Use circles: the key.”",
          tell="“Cross off each shape.”", tools=[CT(5)]),
        N("In this problem we use a tally chart.", "★★ Count each tally (4, 7, 6), then draw.", ["Count the tally.", "Write the number.", "Draw the circles."],
          "Frame: “The tally shows 7, so I draw 7 circles.”", "Write the totals first.", "Counting the gate as 4. Response: “The gate is 5.”",
          tell="“Count the tally. Then draw.”", tools=[CT(7)]),
        N("In this problem we find what is missing.", "★★ No key: we cannot tell what 1 triangle shows.", ["Look for the key.", "Circle a key."],
          "Frame: “It needs a key.”", "Show a picture graph with a key.", "Circling a symbol. Response: “What does 1 triangle show?”",
          tell="“Every pictogram needs a key.”", tools=[GRID(10, 4)]),
        N("In this problem we check Saad's row.", "★★ 7 children need 7 circles; Saad drew 6.", ["Count Saad's circles: 6.", "7 children need 7.", "Circle No."],
          "Frame: “No. Saad needs 7 circles.”", "Count with a finger.", "Circling Yes. Response: “Count the circles.”",
          tell="“Count every circle.”", tools=[CT(7)]),
        N("In this problem we read a clue.", "★★★ 1 fewer than 4 is 3: draw 3 stars.", ["Sunflowers: 4.", "1 fewer: 3.", "Draw 3 stars."],
          "Frame: “1 fewer than 4 is 3.”", "4 counters; take 1 away.", "Drawing 5 (1 more). Response: “Compare: find the gap.”",
          tell="“Fewer means less.”", reveals="Uses a clue to draw. Skip if overloaded.", tools=[CT(4)]),
        N("In this problem we find the total.", "★★★ Add the 3 rows: 4 + 3 + 5 = 12.", ["Count each row: 4, 3, 5.", "4 + 3 = 7.", "7 + 5 = 12."],
          "Frame: “There are 12 flowers in total.”", "Number track: jump each number.", "Adding only 2 rows. Response: “In total: every row.”",
          tell="“Put together: add every row.”", reveals="Totals a pictogram. Skip if overloaded.",
          tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5], "answer": 12}]),
    ],
    "exit": [
        N("In this problem we draw from a table.", "Blue 5, red 3.", ["Draw 5 circles.", "Draw 3 circles."], "Read the table aloud.",
          "Read aloud; no prompting.", "Different sizes. Note it.", reveals="Draws a 1-to-1 pictogram.", tools=[CT(5)]),
        N("In this problem we use the key.", "1 circle = 1 vote: 8 votes is 8 circles.", ["Write 8."], "Read the question aloud.", "Read aloud.",
          "Writing 1. Note it.", reveals="Uses the key.", tools=[CT(8)]),
    ],
})
finish(L)

# 26 Nov (Tim): tools pre-loaded with each problem's data, a visual / concrete support card on every problem, and
# teacher wording + tools for each warm-up box.
import re as _re  # noqa: E402
from lessons import _gd  # noqa: E402


def PG(cats, vals, unit="children", icon="circle", **k):
    return {"k": "pictogram", "mode": "picture", "cats": cats, "vals": vals, "key": 1, "unit": unit, "icon": icon, **k}


def TL(cats, counts):
    return {"k": "tally", "cats": cats, "counts": counts}


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def DRAWP(cats, vals, unit, icon="circle", src="number"):
    """support card: draw a 1-1 picture graph from the data."""
    rows = ", ".join(f"{c} {v}" for c, v in zip(cats, vals))
    first = "Count each tally first (the gate is 5). " if src == "tally" else ""
    return S([first + f"Put 1 counter in a line for each one: {rows}.", "Line the rows up from the left.", "Count each line to check."],
             ["Draw 1 circle for each counter, the same size.", "Start each row at the left.", "Write the key: 1 circle = 1."],
             f"“1 circle shows 1. {vals[0]} {cats[0]}, so {vals[0]} circles.”", [PG(cats, vals, unit, icon), CT(max(vals))])


TOOLS = {
    "prereq": [[TL(["marks"], [9])], [{"k": "tenframe", "count": 3, "count2": 3}], [{"k": "objects", "kind": "apple", "n": 7, "color": "red"}]],
    "ido": [[PG(["spotted", "striped", "plain"], [5, 4, 6], "socks"), CT(6)], [TL(["cat", "dog", "bird"], [4, 6, 3]), PG(["cat", "dog", "bird"], [4, 6, 3], "animals")]],
    "wedo": [[TL(["apple", "banana", "pear"], [7, 3, 5]), PG(["apple", "banana", "pear"], [7, 3, 5])],
             [PG(["football", "tennis", "rugby"], [5, 0, 6], icon="square")],
             [PG(["blue", "yellow", "green"], [6, 7, 5], "votes"), CT(7)]],
    "youdo": [[PG(["red"], [4]), CT(4)], [PG(["cat", "dog"], [3, 5]), CT(5)], [PG(["square", "triangle"], [5, 3], "shapes"), CT(5)],
              [TL(["pencil", "eraser", "ruler"], [4, 7, 6]), PG(["pencil", "eraser", "ruler"], [4, 7, 6], "items")],
              [PG(["rice", "fish", "salad"], [6, 3, 4], icon="triangle", hideKey=True)], [CT(7), PG(["football"], [7])],
              [PG(["sunflower", "daisy"], [4, 3], "flowers", "star"), {"k": "numberline", "from": 0, "to": 6, "marks": [4], "jumps": [[4, 3, "1 fewer"]]}],
              [PG(["sunflower", "daisy", "tulip"], [4, 3, 5], "flowers", "star"), {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5], "answer": 12}]],
    "exit": [[PG(["blue", "red"], [5, 3], "votes"), CT(5)], [CT(8)]],
}
SUP = {
    "prereq": [
        S(["Make 1 bundle of 5 sticks and 4 more sticks.", "Count the bundle as 5, then 6, 7, 8, 9."], ["Point to the gate: say 5.", "Touch each mark after it: 6, 7, 8, 9."],
          "“A gate is 5 marks. We count on from 5.”", [TL(["marks"], [9])]),
        S(["Show 3 fingers on each hand.", "Count all: 6."], ["Draw 3 dots and 3 more dots.", "Count them all."], "“Double means the same again: 3 and 3.”", [{"k": "tenframe", "count": 3, "count2": 3}]),
        S(["Put 1 counter on each apple.", "Count the counters: 7."], ["Cross off each apple as you count."], "“Touch each one once.”", [{"k": "objects", "kind": "apple", "n": 7, "color": "red"}]),
    ],
    "ido": [DRAWP(["spotted", "striped", "plain"], [5, 4, 6], "socks"),
            S(["Put a counter on each animal picture, one kind at a time.", "Move the cat counters into a line: 4. Then dogs: 6. Then birds: 3."],
              ["Cross off each animal as you count.", "Draw 1 circle in the row for each one crossed off."], "“Count one kind at a time. 1 animal, 1 circle.”",
              [TL(["cat", "dog", "bird"], [4, 6, 3]), PG(["cat", "dog", "bird"], [4, 6, 3], "animals")])],
    "wedo": [DRAWP(["apple", "banana", "pear"], [7, 3, 5], "children", src="tally"),
             S(["Make the chart with cubes: 5 football, 0 tennis, 6 rugby.", "Point to the tennis row: no cubes."], ["Count the squares in each row.", "The tennis row has none: write 0."],
               "“No symbols means nobody chose it: 0.”", [PG(["football", "tennis", "rugby"], [5, 0, 6], icon="square")]),
             DRAWP(["blue", "yellow", "green"], [6, 7, 5], "votes")],
    "youdo": [DRAWP(["red"], [4], "children"), DRAWP(["cat", "dog"], [3, 5], "children"),
              S(["Put a counter on each shape: squares, then triangles.", "Line them up: 5 and 3."], ["Cross off each shape as you count.", "Draw 5 circles, then 3 circles."],
                "“1 shape, 1 circle.”", [PG(["square", "triangle"], [5, 3], "shapes"), CT(5)]),
              DRAWP(["pencil", "eraser", "ruler"], [4, 7, 6], "items", src="tally"),
              S(["Show a pictogram card with its key covered.", "Ask: “How many does 1 triangle show?” We cannot tell."], ["Point to where the key goes.", "Draw the key: 1 triangle = 1 child."],
                "“The key tells what 1 symbol shows.”", [PG(["rice", "fish", "salad"], [6, 3, 4], icon="triangle", hideKey=True)]),
              S(["Put 7 counters in a line for 7 children.", "Put 6 counters under them, 1 under each.", "1 child has no counter."], ["Draw 7 circles under Saad's 6.", "Ring the one Saad missed."],
                "“7 children need 7 circles, 1 for each.”", [CT(7), PG(["football"], [7])]),
              S(["Make a line of 4 cubes for sunflowers.", "Make the daisy line 1 shorter: 3 cubes."], ["Draw 4 stars. Under them draw stars, stop 1 before the end: 3."],
                "“1 fewer means 1 less than 4: 3.”", [PG(["sunflower", "daisy"], [4, 3], "flowers", "star"), {"k": "numberline", "from": 0, "to": 6, "jumps": [[4, 3, "1 fewer"]]}]),
              S(["Put 1 cube on each star: 4, 3, 5.", "Join all the cubes in one tower.", "Count the tower: 12."], ["Draw a bar model: 4, 3 and 5 make the whole.", "Add 4 + 3 = 7, then 7 + 5 = 12."],
                "“In total means all the rows together.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5], "answer": 12}])],
    "exit": [DRAWP(["blue", "red"], [5, 3], "votes"),
             S(["Put 8 counters in a line, 1 for each vote."], ["Draw 8 circles, 1 for each vote."], "“1 circle shows 1 vote. 8 votes, 8 circles.”", [CT(8)])],
}
for sec in SUP:
    assert len(SUP[sec]) == len(L[sec]) == len(TOOLS[sec]), sec
    for p, t, c in zip(L[sec], TOOLS[sec], SUP[sec]):
        p["guide"] = _gd(tools=t) + _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', "", p["guide"]) + c

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 6.", steps=["Start at 8.", "Make 10: 8 + 2.", "4 more: 14."], point="8 + 6 is 10 + 4: we move 2 to make a ten.",
        ell="Frame: “8 + 6 = 14.”", tier2="Give 2 ten frames and counters.", watch="Answering 13. Response: “Start at 8, count on 6.”", tools=[{"k": "tenframe", "count": 8, "count2": 6}],
        support=dict(concrete=["Put 8 counters in a ten frame.", "Add 6: 2 fill the frame, 4 go in the next.", "1 ten and 4: 14."], visual=["Draw a number line 8 to 14.", "Jump 2 to 10, then 4 to 14."],
                     say="“Fill the ten first, then count the rest.”", tools=[{"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 7, "to": 15, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}])),
    _gd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The melon side is down.", "Circle melon."], point="The heavier side goes down.",
        ell="Frame: “The melon is heavier.”", tier2="Hold a heavy and a light object, one in each hand.", watch="Circling the higher side. Response: “Heavy goes down.”",
        tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}],
        support=dict(concrete=["Put 2 objects on a balance.", "Watch which side goes down."], visual=["Draw the scale. Draw an arrow down on the heavy side."],
                     say="“The heavier one pulls its side down.”", tools=[{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}])),
    _gd(intro="In this box we find half of 12.", steps=["Share 12 onto 2 plates.", "1 each, again and again.", "6 on each plate."], point="Half is 1 of 2 equal parts: 6 + 6 = 12.",
        ell="Frame: “Half of 12 is 6.”", tier2="Give 12 cubes and 2 plates.", watch="Writing 10 (taking 2 away). Response: “Share into 2 equal groups.”",
        tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}],
        support=dict(concrete=["Take 12 cubes and 2 plates.", "Deal 1 to each plate until none are left.", "Count 1 plate: 6."], visual=["Draw 12 dots in 2 rows of 6.", "Ring 1 row."],
                     say="“Double 6 is 12, so half of 12 is 6.”", tools=[{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}])),
    _gd(intro="In this box we add 2 tens and 3 tens.", steps=["20 is 2 tens.", "30 is 3 tens.", "5 tens is 50."], point="2 tens and 3 tens make 5 tens, like 2 + 3 = 5.",
        ell="Frame: “2 tens and 3 tens is 5 tens: 50.”", tier2="Give ten rods.", watch="Writing 5. Response: “5 tens: how much is that?”",
        tools=[{"k": "bundles", "tens": 5, "ones": 0}],
        support=dict(concrete=["Take 2 ten rods and 3 ten rods.", "Count the rods in 10s: 10, 20, 30, 40, 50."], visual=["Draw 2 long lines and 3 long lines.", "Count in 10s."],
                     say="“2 + 3 = 5, so 2 tens + 3 tens = 5 tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[20, 50, "+30"]]}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 7, "to": 15, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 6], "answer": 14}],
        [{"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "balance", "left": ["ball"], "right": ["apple"]}],
        [{"k": "equalgroups", "groups": 2, "each": 6, "total": 12}, {"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "array", "rows": 2, "cols": 6}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[20, 50, "+30"]]}, {"k": "base10", "a": 20, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 50}],
    ],
    "prereq": [
        [{"k": "tally", "cats": ["marks"], "counts": [9]}, {"k": "pictogram", "cats": ["marks"], "vals": [9], "key": 1}, {"k": "barchart", "cats": ["marks"], "vals": [9], "step": 1}],
        [{"k": "pictogram", "cats": ["marks"], "vals": [9], "key": 1}, {"k": "tenframe", "count": 3, "count2": 3}, {"k": "partwhole", "whole": 6, "parts": [3, 3]}],
        [{"k": "pictogram", "cats": ["marks"], "vals": [9], "key": 1}, {"k": "objects", "kind": "apple", "n": 7, "color": "red"}, {"k": "counters", "n": 7, "rows": 5}],
    ],
    "ido": [
        [{"k": "pictogram", "mode": "picture", "cats": ["spotted", "striped", "plain"], "vals": [5, 4, 6], "key": 1, "unit": "socks", "icon": "circle"}, {"k": "tally", "cats": ["spotted", "striped", "plain"], "counts": [5, 4, 6]}, {"k": "counters", "n": 6, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cat", "dog", "bird"], "vals": [4, 6, 3], "key": 1, "unit": "animals", "icon": "circle"}, {"k": "tally", "cats": ["cat", "dog", "bird"], "counts": [4, 6, 3]}, {"k": "barchart", "cats": ["cat", "dog", "bird"], "vals": [4, 6, 3], "step": 1}],
    ],
    "wedo": [
        [{"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [7, 3, 5]}, {"k": "pictogram", "mode": "picture", "cats": ["apple", "banana", "pear"], "vals": [7, 3, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["football", "tennis", "rugby"], "vals": [5, 0, 6], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["football", "tennis", "rugby"], "counts": [5, 0, 6]}, {"k": "barchart", "cats": ["football", "tennis", "rugby"], "vals": [5, 0, 6], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["blue", "yellow", "green"], "vals": [6, 7, 5], "key": 1, "unit": "votes", "icon": "circle"}, {"k": "tally", "cats": ["blue", "yellow", "green"], "counts": [6, 7, 5]}, {"k": "counters", "n": 7, "rows": 5}],
    ],
    "youdo": [
        [{"k": "pictogram", "mode": "picture", "cats": ["red"], "vals": [4], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["red"], "counts": [4]}, {"k": "counters", "n": 4, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cat", "dog"], "vals": [3, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["cat", "dog"], "counts": [3, 5]}, {"k": "counters", "n": 5, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["square", "triangle"], "vals": [5, 3], "key": 1, "unit": "shapes", "icon": "circle"}, {"k": "tally", "cats": ["square", "triangle"], "counts": [5, 3]}, {"k": "counters", "n": 5, "rows": 5}],
        [{"k": "tally", "cats": ["pencil", "eraser", "ruler"], "counts": [4, 7, 6]}, {"k": "pictogram", "mode": "picture", "cats": ["pencil", "eraser", "ruler"], "vals": [4, 7, 6], "key": 1, "unit": "items", "icon": "circle"}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["rice", "fish", "salad"], "vals": [6, 3, 4], "key": 1, "unit": "children", "icon": "triangle", "hideKey": True}, {"k": "tally", "cats": ["rice", "fish", "salad"], "counts": [6, 3, 4]}, {"k": "barchart", "cats": ["rice", "fish", "salad"], "vals": [6, 3, 4], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["football"], "vals": [7], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["football"], "counts": [7]}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["sunflower", "daisy"], "vals": [4, 3], "key": 1, "unit": "flowers", "icon": "star"}, {"k": "tally", "cats": ["sunflower", "daisy"], "counts": [4, 3]}, {"k": "barchart", "cats": ["sunflower", "daisy"], "vals": [4, 3], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["sunflower", "daisy", "tulip"], "vals": [4, 3, 5], "key": 1, "unit": "flowers", "icon": "star"}, {"k": "tally", "cats": ["sunflower", "daisy", "tulip"], "counts": [4, 3, 5]}, {"k": "barchart", "cats": ["sunflower", "daisy", "tulip"], "vals": [4, 3, 5], "step": 1}],
    ],
    "exit": [
        [{"k": "pictogram", "mode": "picture", "cats": ["blue", "red"], "vals": [5, 3], "key": 1, "unit": "votes", "icon": "circle"}, {"k": "tally", "cats": ["blue", "red"], "counts": [5, 3]}, {"k": "counters", "n": 5, "rows": 5}],
        [{"k": "pictogram", "mode": "picture", "cats": ["blue", "red"], "vals": [5, 3], "key": 1, "unit": "votes", "icon": "circle"}, {"k": "counters", "n": 8, "rows": 5}, {"k": "tenframe", "count": 8}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 6}, {"k": "numberline", "from": 7, "to": 15, "jumps": [[8, 10, "+2"], [10, 14, "+4"]]}),
        ({"k": "scale", "mode": "balance", "left": ["ball"], "right": ["apple"]}, {"k": "balance", "left": ["ball"], "right": ["apple"]}),
        ({"k": "sharemat", "total": 12, "groups": 2, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "jumps": [[20, 50, "+30"]]}),
    ],
    "prereq": [
        ({"k": "tally", "cats": ["marks"], "counts": [9]}, {"k": "pictogram", "cats": ["marks"], "vals": [9], "key": 1}),
        ({"k": "tenframe", "count": 3, "count2": 3}, {"k": "pictogram", "cats": ["marks"], "vals": [9], "key": 1}),
        ({"k": "counters", "n": 7, "rows": 5}, {"k": "objects", "kind": "apple", "n": 7, "color": "red"}),
    ],
    "ido": [
        ({"k": "counters", "n": 6, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["spotted", "striped", "plain"], "vals": [5, 4, 6], "key": 1, "unit": "socks", "icon": "circle"}),
        ({"k": "tally", "cats": ["cat", "dog", "bird"], "counts": [4, 6, 3]}, {"k": "pictogram", "mode": "picture", "cats": ["cat", "dog", "bird"], "vals": [4, 6, 3], "key": 1, "unit": "animals", "icon": "circle"}),
    ],
    "wedo": [
        ({"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [7, 3, 5]}, {"k": "pictogram", "mode": "picture", "cats": ["apple", "banana", "pear"], "vals": [7, 3, 5], "key": 1, "unit": "children", "icon": "circle"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["football", "tennis", "rugby"], "vals": [5, 0, 6], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["football", "tennis", "rugby"], "counts": [5, 0, 6]}),
        ({"k": "counters", "n": 7, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["blue", "yellow", "green"], "vals": [6, 7, 5], "key": 1, "unit": "votes", "icon": "circle"}),
    ],
    "youdo": [
        ({"k": "counters", "n": 4, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["red"], "vals": [4], "key": 1, "unit": "children", "icon": "circle"}),
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["cat", "dog"], "vals": [3, 5], "key": 1, "unit": "children", "icon": "circle"}),
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["square", "triangle"], "vals": [5, 3], "key": 1, "unit": "shapes", "icon": "circle"}),
        ({"k": "tally", "cats": ["pencil", "eraser", "ruler"], "counts": [4, 7, 6]}, {"k": "pictogram", "mode": "picture", "cats": ["pencil", "eraser", "ruler"], "vals": [4, 7, 6], "key": 1, "unit": "items", "icon": "circle"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["rice", "fish", "salad"], "vals": [6, 3, 4], "key": 1, "unit": "children", "icon": "triangle", "hideKey": True}, {"k": "tally", "cats": ["rice", "fish", "salad"], "counts": [6, 3, 4]}),
        ({"k": "counters", "n": 7, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["football"], "vals": [7], "key": 1, "unit": "children", "icon": "circle"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["sunflower", "daisy"], "vals": [4, 3], "key": 1, "unit": "flowers", "icon": "star"}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[4, 3, "1 fewer"]]}),
        ({"k": "cube", "towers": [4, 3, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [4, 3, 5], "answer": 12}),
    ],
    "exit": [
        ({"k": "counters", "n": 5, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["blue", "red"], "vals": [5, 3], "key": 1, "unit": "votes", "icon": "circle"}),
        ({"k": "counters", "n": 8, "rows": 5}, {"k": "pictogram", "mode": "picture", "cats": ["blue", "red"], "vals": [5, 3], "key": 1, "unit": "votes", "icon": "circle"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 6 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 8, 'count2': 6}),
        dict(mode='tap', card='word', prompt='Point to the heavier one.', choices=['melon', 'apple'], answer='melon', correct_when='Points to or taps melon: melon', tool={'k': 'scale', 'mode': 'balance', 'left': ['ball'], 'right': ['apple']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 6, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 30 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tally', 'cats': ['marks'], 'counts': [9]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 + 3 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'pictogram', 'cats': ['marks'], 'vals': [9], 'key': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'pictogram', 'cats': ['marks'], 'vals': [9], 'key': 1}),
    ],
    "ido": [
        dict(mode='build', prompt='Put picture cards in the rows to complete the pictogram.', correct_when='Builds it: spotted 5, striped 4, plain 6 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['spotted', 'striped', 'plain'], 'vals': [5, 4, 6], 'key': 1, 'unit': 'socks', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'cat ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'dog ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'bird ___ circles.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): cat 4, dog 6, bird 3 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cat', 'dog', 'bird'], 'vals': [4, 6, 3], 'key': 1, 'unit': 'animals', 'icon': 'circle'}),
    ],
    "wedo": [
        dict(mode='build', prompt='Put picture cards in the rows to complete the pictogram.', correct_when='Builds it: apple 7, banana 3, pear 5 circles', tool={'k': 'tally', 'cats': ['apple', 'banana', 'pear'], 'counts': [7, 3, 5]}),
        dict(mode='hold_up', card='number', prompt='Show how many children chose tennis with your number cards.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): 0 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['football', 'tennis', 'rugby'], 'vals': [5, 0, 6], 'key': 1, 'unit': 'children', 'icon': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'blue ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'yellow ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'green ___ circles.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): blue 6, yellow 7, green 5 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['blue', 'yellow', 'green'], 'vals': [6, 7, 5], 'key': 1, 'unit': 'votes', 'icon': 'circle'}),
    ],
    "youdo": [
        dict(mode='build', prompt='Use picture cards to show the circles.', correct_when='Builds it: 4 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['red'], 'vals': [4], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='build', prompt='Put picture cards in the rows to complete the pictogram.', correct_when='Builds it: cat 3, dog 5 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cat', 'dog'], 'vals': [3, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'square ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'triangle ___ circles.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): square 5, triangle 3 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['square', 'triangle'], 'vals': [5, 3], 'key': 1, 'unit': 'shapes', 'icon': 'circle'}),
        dict(mode='build', prompt='Put picture cards in the rows to complete the pictogram.', correct_when='Builds it: pencil 4, eraser 7, ruler 6 circles', tool={'k': 'tally', 'cats': ['pencil', 'eraser', 'ruler'], 'counts': [4, 7, 6]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['a key', 'a row', 'a symbol'], answer='a key', correct_when='Points to or taps a key: a key', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['rice', 'fish', 'salad'], 'vals': [6, 3, 4], 'key': 1, 'unit': 'children', 'icon': 'triangle', 'hideKey': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 7 children: 7 circles, not 6.', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['football'], 'vals': [7], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): daisy: 3 stars', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['sunflower', 'daisy'], 'vals': [4, 3], 'key': 1, 'unit': 'flowers', 'icon': 'star'}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 after the steps: 4 + 3 + 5 = 12 flowers', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['sunflower', 'daisy', 'tulip'], 'vals': [4, 3, 5], 'key': 1, 'unit': 'flowers', 'icon': 'star'}),
    ],
    "exit": [
        dict(mode='build', prompt='Put picture cards in the rows to complete the pictogram.', correct_when='Builds it: blue 5, red 3 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['blue', 'red'], 'vals': [5, 3], 'key': 1, 'unit': 'votes', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many circles on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 circles', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['blue', 'red'], 'vals': [5, 3], 'key': 1, 'unit': 'votes', 'icon': 'circle'}),
    ],
})
