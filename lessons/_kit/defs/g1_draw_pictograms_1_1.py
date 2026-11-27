"""Grade 1 · Draw pictograms (1-1).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). A pictogram shows data with one symbol for each item and always has a key
(1 symbol = 1). Draw from a table, a tally chart or a picture; same symbol, same size, in a line; a row with no symbols
is 0. Test formats added: multiple choice, explain why, how many in all (1.MD.C.4). Pictures are our own: pictograms with
a key and empty rows to draw in. Year build yb52 (24 Nov)."""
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
    Wm(wq("Count the tally marks.", tally(13)) + big("{B}"), "13", "Count the tally marks.", "Data", "last month"),
    calc("4 + 3 + 6 + 3 =", "16", "Add 4 numbers", "last term"),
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
        svg=pictogram(["spotty", "stripy", "plain"], [5, 4, 6], key="1 sock", head=("Sock", "Number of socks")),
        rule="Read the key: 1 circle = 1. Draw 1 circle for each one. Same symbol, same size, in a line.",
        stem="The key shows 1 circle = 1 ___. ___ children chose ___, so I draw ___ circles.",
    ),
    ido=[
        dict(prompt="Complete the pictogram. Use the numbers.", wide=True, svg=blank(["spotty", "stripy", "plain"], ("Sock", "Pictogram"), key="1 sock", given=[5, 4, 6]),
             a="spotty 5, stripy 4, plain 6 circles",
             notes="SAY: “The key shows 1 circle = 1 sock.” Spotty is 5: draw 5 circles in a line, same size. Then stripy 4, plain 6."),
        dict(prompt="Count the animals. Complete the pictogram.", wide=True, svg=mixed([("cat", 4), ("dog", 6), ("bird", 3)], per=13, s=44, seed=6),
             work=vis(blank(["cat", "dog", "bird"], ("Animal", "Number of animals"), key="1 animal", slots=7)), a="cat 4, dog 6, bird 3 circles",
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
        dict(stars=1, prompt="Count the shapes. Complete the pictogram.", wide=True, svg=mixed([("square", 5), ("triangle", 3)], per=8, s=46, seed=2),
             work=vis(blank(["square", "triangle"], ("Shape", "Number of shapes"), key="1 shape", slots=6)), a="square 5, triangle 3 circles"),
        dict(stars=2, prompt="Complete the pictogram. Use the tally chart.", wide=True,
             svg=blank(["pencil", "eraser", "ruler"], ("Item", "Pictogram"), key="1 item", given=[("t", 4), ("t", 7), ("t", 6)], ghead="Tally"),
             a="pencil 4, eraser 7, ruler 6 circles"),
        dict(stars=2, prompt="Tiny drew this pictogram. What is missing? Circle.",
             svg=pictogram(["rice", "fish", "salad"], [6, 3, 4], sym="triangle", head=("Lunch", "Number of children"), show_key=False),
             work=choices(["a key", "a row", "a symbol"]), a="a key"),
        dict(stars=2, prompt="7 children chose football. Sam drew this. Is Sam right? Explain why.", svg=symrow(6, s=44),
             work=yes_no() + fr("Sam needs {S} circles."), a="No. 7 children: 7 circles, not 6."),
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
finish_warm(L, WARM4, "Make 10 first with a ten frame; act out box 2; count the gate in 5s; add 4 + 6 first to make 10.")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 4 · Draw pictograms (1-1)"
L["guide_url"] = "https://drive.google.com/file/d/1ZNnjpXTfajBk93LZBelam87ywKS0SQwz/view"
L["guide"] = guide(
    one="A pictogram shows data by drawing one identical symbol for each item, always with a key: “The key shows 1 ___ = 1 ___. ___ chose ___, so I draw ___ symbols.”",
    dnm="1 symbol = 1, and every pictogram needs a key. Same symbol, same size, evenly spaced, lined up from the left. A row with no symbols is 0.",
    model="Real objects in a line with one counter on each (a 3-D pictogram), then the drawn pictogram with its key.",
    avoid="One symbol worth 2, 5 or 10 (the next lessons); hard-to-draw symbols.",
    strands=["addition (fluency)", "mass (last week)", "data (last month)", "add 4 numbers (last term)"],
    checks=["Count a tally of 9.", "Double 3.", "Count 7 apples."],
    gate="if a child cannot match 1 to 1 (one counter on each object), stop: run the TA pre-teach with real objects and counters first.",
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
                "<b>Draws tally marks in the pictogram:</b> “Count the tally first, then draw circles.”"],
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
                      student="“The key shows 1 circle = 1 sock. There are 5 spotty socks, so I draw 5 circles.” Rehearse: choral, partner, on your own.",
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
          ["Read the key: 1 circle = 1 sock.", "Spotty is 5: draw 5 circles.", "Stripy 4, plain 6.", "Count each row to check."],
          "Frame: “The key shows 1 circle = 1 sock. I draw 5 circles.”", "Give a frame with the first row done.", "Drawing different sizes. Response: “Same size, lined up.”",
          say="“How many spotty socks? So how many circles?”", tools=[CT(6), GRID(10, 4)]),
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
          "Frame: “It needs a key.”", "Show a pictogram with a key.", "Circling a symbol. Response: “What does 1 triangle show?”",
          tell="“Every pictogram needs a key.”", tools=[GRID(10, 4)]),
        N("In this problem we check Sam's row.", "★★ 7 children need 7 circles; Sam drew 6.", ["Count Sam's circles: 6.", "7 children need 7.", "Circle No."],
          "Frame: “No. Sam needs 7 circles.”", "Count with a finger.", "Circling Yes. Response: “Count the circles.”",
          tell="“Count every circle.”", tools=[CT(7)]),
        N("In this problem we read a clue.", "★★★ 1 fewer than 4 is 3: draw 3 stars.", ["Sunflowers: 4.", "1 fewer: 3.", "Draw 3 stars."],
          "Frame: “1 fewer than 4 is 3.”", "4 counters; take 1 away.", "Drawing 5 (1 more). Response: “Fewer means take away.”",
          tell="“Fewer means less.”", reveals="Uses a clue to draw. Skip if overloaded.", tools=[CT(4)]),
        N("In this problem we find the total.", "★★★ Add the 3 rows: 4 + 3 + 5 = 12.", ["Count each row: 4, 3, 5.", "4 + 3 = 7.", "7 + 5 = 12."],
          "Frame: “There are 12 flowers in total.”", "Number track: jump each number.", "Adding only 2 rows. Response: “In total: every row.”",
          tell="“In total means add every row.”", reveals="Totals a pictogram. Skip if overloaded.",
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
