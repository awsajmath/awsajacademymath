"""Grade 2 · Draw pictograms.
Sources: WRM Y3 Summer Block 5 (Statistics) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Draw pictograms from a table with a key of 1, 2, 5 or 10 (half symbols),
find the key from a row, choose a sensible key, and draw from clues. CCSS test type added (gaps_by_lesson.md, MD test
Q11, 2.MD.D.10): draw a picture graph from a table (1 symbol = 1 vote), then find how many voted and how many more, in
We Do and You Do. Pictures are our own pictograms with a key and a data column. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, pictogram, CT, CMP)

SC = lambda step, to: {"k": "numbertrack", "from": 0, "to": to, "label": f"Count in {step}s"}
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}


def blank(cats, head, key, given, ghead="Number", slots=None, sym="circle", **k):
    return pictogram(cats, [None] * len(cats), sym=sym, key=key, head=head, slots=slots or 6, given=given, ghead=ghead, **k)


VOTE_T = pictogram(["blue", "yellow", "green", "red"], [6, 7, 5, 2], key="1 vote", head=("Color", "Votes"), slots=7, slot=False)
FRUIT_T = pictogram(["apple", "banana", "grapes", "melon"], [8, 4, 6, 3], sym="square", key="1 vote", head=("Fruit", "Votes"), slots=8, slot=False)

WARM4 = [
    calc("2 × 7 =", "14", "Multiply by 2", "fluency"),
    Wm(wq("Write the time 30 minutes later.") + fr("4:00 → {S}"), "4:30", "What time is 30 minutes after 4:00?", "Time", "last week"),
    calc("63 − 20 =", "43", "Subtract tens", "last month"),
    Wm(wq("Write how much money.") + fr("50 dh + 25 dh") + fr("= {S} dh"), "75", "50 dh + 25 dh = ___ dh", "Money", "last term"),
]

L = dict(
    id="G2_Draw_pictograms", warm_h=30, check_h=46,
    tools=["numbertrack", "barmodel", "counters", "grid"],
    grade="Grade 2",
    title="Draw pictograms",
    ican="I can draw a pictogram with a key. I can choose a good key.",
    ccss="2.MD.D.10",
    wrm="WRM Year 3 · Summer Block 5 · Step 2",
    prereq=[
        dict(q=big("5 × 4 = {B}"), a="20", slide="5 × 4 = ___", calc=True),
        dict(q=big("Half of 2 = {B}"), a="1", slide="Half of 2 = ___"),
        dict(q=wq("Count in 10s.") + fr("50, 60, {S}"), a="70", slide="Count in 10s: 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("key", "tells what 1 symbol is worth"), ("symbol", "the picture we draw again and again"), ("half symbol", "half of the key")],
        svg=pictogram(["apple", "orange", "banana"], [3, 4, 1.5], key="2 pieces", head=("Fruit", "Pictogram"), given=[6, 8, 3], slots=5),
        rule="Choose a key. Skip count by the key to find how many symbols. A leftover half of the key is half a symbol.",
        stem="The key shows 1 circle = ___. To show ___, I draw ___ circles.",
    ),
    ido=[
        dict(prompt="Complete the pictogram. 1 circle = 1 piece of fruit.", wide=True,
             svg=blank(["apple", "orange", "banana", "pear"], ("Fruit", "Pictogram"), "1 piece", [6, 8, 3, 5], slots=8), a="6, 8, 3 and 5 circles",
             notes="Key 1: 1 circle for each piece. Draw from the left, same size."),
        dict(prompt="Complete the pictogram. 1 circle = 2 pieces of fruit.", wide=True,
             svg=blank(["apple", "orange", "banana", "pear"], ("Fruit", "Pictogram"), "2 pieces", [6, 8, 3, 5], slots=5),
             a="apple 3, orange 4, banana 1 and a half, pear 2 and a half circles",
             notes="Same data, key 2: count in 2s. 3 is 2 and 1 more: the 1 is half a circle. Compare with I Do 1: fewer circles to draw."),
    ],
    wedo=[
        dict(prompt="Eva drew 4 triangles for 8 children. Write the key.", wide=True,
             svg=pictogram(["0 pets"], [4], sym="triangle", key_blank=True, key="children", head=("Pets", "Number of children"), given=[8], slots=5),
             a="1 triangle = 2 children", notes="8 shared into 4 symbols: 2 each. Count in 2s to check: 2, 4, 6, 8."),
        dict(prompt="Complete the pictogram. 1 circle = 2 children.", wide=True,
             svg=blank(["0 pets", "1 pet", "2 pets", "3 pets"], ("Pets", "Pictogram"), "2 children", [8, 14, 9, 5], "Children", slots=7),
             a="4, 7, 4 and a half, 2 and a half circles", notes="9 is 8 and 1 more: 4 circles and half a circle."),
        dict(prompt="Draw a picture graph. 1 circle = 1 vote.", wide=True,
             svg=blank(["blue", "yellow", "green", "red"], ("Color", "Picture graph"), "1 vote", [6, 7, 5, 2], "Votes", slots=7),
             a="blue 6, yellow 7, green 5, red 2 circles", notes="Test format: draw 1 circle for each vote, lined up from the left."),
        dict(prompt="Use the picture graph. 1. Find how many children voted. 2. Find how many more chose yellow than red.", svg=VOTE_T, work=True,
             a="1. 6 + 7 + 5 + 2 = 20 children. 2. 7 − 2 = 5 more", notes="2 steps: total first (add every row), then the difference (7 − 2)."),
    ],
    youdo=[
        dict(stars=1, prompt="1 circle = 10. How many circles show 30?", work=big("{B} circles"), a="3 circles"),
        dict(stars=1, prompt="1 circle = 5. How many circles show 15?", work=big("{B} circles"), a="3 circles"),
        dict(stars=1, prompt="Draw 12 cars. 1 circle = 2 cars.", svg=pictogram(["cars"], [None], key="2 cars", head=("Item", "Pictogram"), given=[12], slots=6),
             a="6 circles"),
        dict(stars=2, prompt="Complete the pictogram. 1 circle = 10 minutes.", wide=True,
             svg=blank(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], ("Day", "Pictogram"), "10 minutes", [60, 20, 50, 50, 80], "Minutes", slots=8),
             a="6, 2, 5, 5 and 8 circles"),
        dict(stars=2, prompt="The data is 10, 20 and 45. Which key is best? Circle.", work=choices(["1 circle = 1", "1 circle = 5", "1 circle = 20"]),
             a="1 circle = 5 (2, 4 and 9 circles)"),
        dict(stars=2, prompt="Draw a picture graph. 1 square = 1 vote.", wide=True,
             svg=blank(["apple", "banana", "grapes", "melon"], ("Fruit", "Picture graph"), "1 vote", [8, 4, 6, 3], "Votes", sym="square", slots=8),
             a="apple 8, banana 4, grapes 6, melon 3 squares"),
        dict(stars=3, prompt="Use the picture graph. 1. Find how many children voted. 2. Find how many more chose apple than melon.", svg=FRUIT_T,
             work=True, a="1. 8 + 4 + 6 + 3 = 21 children. 2. 8 − 3 = 5 more"),
        dict(stars=3, prompt="10 people voted for red. Twice as many voted for blue. Half as many voted for green. Complete the pictogram. 1 circle = 5 people.",
             svg=pictogram(["red", "blue", "green"], [None, None, None], key="5 people", head=("Color", "Pictogram"), slots=5), work=True,
             a="red 10: 2 circles. blue 20: 4 circles. green 5: 1 circle."),
    ],
    exit=[
        dict(prompt="Complete the pictogram. 1 circle = 2 pets.", svg=blank(["cats", "dogs", "fish"], ("Pet", "Pictogram"), "2 pets", [4, 10, 7], slots=5),
             a="cats 2, dogs 5, fish 3 and a half circles"),
        dict(prompt="5 squares show 50 children. Write the key.", work=fr("1 square = {S} children"), a="10"),
    ],
)
L["student_intro"] = "In this lesson we will draw pictograms with a key. We will choose a good key."
finish_warm(L, WARM4, "Count in 2s on a number track; use a clock for box 2; take the tens first; count real dirham coins.")

L["guide_src"] = "Guide D · WRM Y3 · Summer · Block 5 · Step 2 · Draw pictograms"
L["guide_url"] = "https://drive.google.com/file/d/1peWPV6FpxYNnVLKwPgqui3lVIj8UjaPu/view"
L["guide"] = guide(
    one="We draw pictograms with a key of 1, 2, 5 or 10 by skip counting each value by the key (a leftover half of the key is half a symbol), and we choose a key that keeps the pictogram easy to draw and read.",
    dnm="decide the key first and write it. Same symbol, same size, lined up. A good key fits the data: big numbers need a big key, an odd number with key 2 needs a half symbol.",
    model="A table beside an empty pictogram; skip count on a number track and draw a symbol at each count.",
    avoid="Keys that make awkward parts (a quarter of a symbol); different symbols in different rows.",
    strands=["multiply by 2 (fluency)", "time (last week)", "subtract tens (last month)", "money (last term)"],
    checks=["5 × 4 = 20.", "Half of 2 = 1.", "Count in 10s: 50, 60, 70."],
    gate="if skip counting by 2, 5 and 10 is not secure, practise on a number track first (TA pre-teach: laps with a key of 5).",
    vocab=[("key", "tells what 1 symbol is worth"), ("symbol", "the picture we draw again and again"), ("half symbol", "half of the key")],
    words=["“What key will you use? Why?”", "“How many symbols for ___? Skip count to check.”", "“Is there a leftover? Is it half the key?”",
           "“What is the same and what is different about the 2 pictograms?”"],
    routine="Write the key, skip count each value, draw a symbol at each count, check by reading it back.",
    route=["Draw with key 1 (a symbol for each one).", "Same data with key 2: fewer symbols, half symbols.", "Find the key from a row (8 is 4 symbols: key 2).",
           "Draw a picture graph, then answer total and how many more.", "Choose a sensible key.", "Draw from clues (twice as many, half as many)."],
    ido_watch=["<b>Draws 6 circles for 6 with key 2:</b> “Read the key: 1 circle is 2.”", "<b>Leaves out the half circle:</b> “Is there 1 left? Half of 2 is 1.”"],
    talk="Partner A says a value and the key. Partner B says how many symbols and draws them. Swap.",
    wedo_watch=["<b>Adds for how many more:</b> “How many more is the difference: 7 − 2.”", "<b>Forgets a row in the total:</b> “Tick each row as you add.”"],
    stuck="Use a number track in the key's steps: put a counter on each jump, then draw a symbol for each counter.",
    indep="Check every student's first ★ problem within 2 minutes. Number tracks in 2s, 5s and 10s on the tables.",
    skip="Protect: draw with a given key and the picture graph with total and how many more. Leave choosing a key and the clue problem until drawing is secure.",
    exits=["Cats 2, dogs 5, fish 3 and a half: draws with key 2.", "10: finds the key from a row."],
    show="Show the fruit drawn with key 1 and with key 2. “Which is quicker to draw? Which is easier to read exactly?”",
    stems="“The key shows 1 circle = ___.” “To show ___, I draw ___ circles.” “A good key is ___ because ___.”",
    support="Number tracks in 2s, 5s and 10s, counters, paper circles to fold in half, a printed pictogram frame.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: key, symbol, half symbol.",
                      point="A symbol stands for a group the size of the key, so the number of symbols is how many groups fit in the value; a leftover half group is half a symbol.",
                      ell="Point to the key: “1 circle represents 2 pieces of fruit.” Students repeat and skip count the apple row together.",
                      student="“The key shows 1 circle = 2. To show 6, I draw 3 circles.” Rehearse: choral, partner, on your own.",
                      tier2="Group cubes in 2s next to each value before drawing.",
                      watch="Students who draw 1 circle for each one with key 2. Response: “What does the key say?”")

attach(L, {
    "prereq": [
        N("In this problem we multiply 5 by 4.", "4 fives: 5, 10, 15, 20.", ["Count in 5s 4 times.", "20."], "Frame: “5 times 4 is 20.”",
          "Number track in 5s.", "Writing 9. Response: “4 groups of 5.”", tools=[SC(5, 25)]),
        N("In this problem we halve 2.", "2 in 2 equal parts: 1 and 1.", ["Share 2 into 2.", "1 each."], "Frame: “Half of 2 is 1.”",
          "2 cubes.", "Writing 4. Response: “Half: share.”", tools=[CT(2)]),
        N("In this problem we count in 10s.", "50, 60, 70.", ["Say 50, 60.", "Next: 70."], "Frame: “After 60 comes 70.”",
          "Number track in 10s.", "Writing 61. Response: “Count in 10s.”", tools=[SC(10, 80)],
          stuck="Gate: if skip counting is not secure, practise on a number track first."),
    ],
    "ido": [
        N("In this problem the key is 1.", "1 circle for each piece: 6, 8, 3, 5.", ["Read the key: 1.", "Draw 6 circles for apple.", "Then 8, 3, 5."],
          "Frame: “To show 6, I draw 6 circles.”", "Counters first.", "Different sizes. Response: “Same size, lined up.”",
          say="“What key are we using?”", tools=[CT(8)]),
        N("In this problem the key is 2.", "Count in 2s: 6 is 3 circles, 8 is 4, 3 is 1 and a half, 5 is 2 and a half.",
          ["Apple 6: 2, 4, 6: 3 circles.", "Orange 8: 4 circles.", "Banana 3: 1 circle and half.", "Pear 5: 2 and a half."],
          "Frame: “To show 3, I draw 1 and a half circles.”", "Group cubes in 2s.", "Drawing 3 circles for 3. Response: “1 circle is 2.”", tools=[SC(2, 10)]),
    ],
    "wedo": [
        N("In this problem we find the key.", "8 children in 4 triangles: each triangle is 2.", ["8 shared into 4.", "2 each.", "Key: 1 triangle = 2."],
          "Partner checks: count in 2s to 8.", "8 cubes on 4 triangles.", "Writing 4 or 8. Response: “What is 1 triangle worth?”",
          tools=[{"k": "equalgroups", "groups": 4, "each": "?", "total": 8, "answer": 2}]),
        N("In this problem the key is 2.", "8 is 4, 14 is 7, 9 is 4 and a half, 5 is 2 and a half.", ["Count in 2s for each row.", "Leftover 1: half a circle."],
          "Frame: “9 is 4 and a half circles.”", "Number track in 2s.", "Rounding 9 to 5 circles. Response: “Is there 1 left over?”", tools=[SC(2, 16)]),
        N("In this problem we draw a picture graph.", "1 circle = 1 vote: 6, 7, 5, 2 circles.", ["Read each number.", "Draw that many circles.", "Line them up."],
          "Frame: “6 children chose blue, so I draw 6 circles.”", "Counters first.", "Uneven rows. Response: “Start each row at the left.”", tools=[CT(7)]),
        N("In this problem we answer 2 questions.", "Total first: 6 + 7 + 5 + 2 = 20. Then the difference: 7 − 2 = 5.",
          ["1. Add every row: 20.", "2. Yellow 7, red 2.", "7 − 2 = 5."], "Frame: “20 children voted. 5 more chose yellow.”",
          "Number track; ring the extra circles.", "Adding for how many more. Response: “More is the difference.”", tools=[PT([6, 7, 5, 2]), CMP(7, 2, "yellow", "red")]),
    ],
    "youdo": [
        N("In this problem we count in 10s to 30.", "10, 20, 30: 3 circles.", ["Count in 10s.", "3."], "Frame: “30 is 3 circles.”",
          "Number track.", "Writing 30. Response: “How many circles?”", tell="“Count the jumps.”", tools=[SC(10, 40)]),
        N("In this problem we count in 5s to 15.", "5, 10, 15: 3 circles.", ["Count in 5s.", "3."], "Frame: “15 is 3 circles.”",
          "Number track.", "Writing 15. Response: “How many circles?”", tell="“Use the key.”", tools=[SC(5, 20)]),
        N("In this problem we draw 12 with key 2.", "2, 4, 6, 8, 10, 12: 6 circles.", ["Count in 2s to 12.", "Draw 6 circles."], "Frame: “12 is 6 circles.”",
          "Number track in 2s.", "Drawing 12 circles. Response: “1 circle is 2.”", tell="“Read the key first.”", tools=[SC(2, 12)]),
        N("In this problem the key is 10.", "★★ 60 is 6, 20 is 2, 50 is 5, 80 is 8.", ["Count in 10s for each day.", "Draw the circles."],
          "Frame: “60 minutes is 6 circles.”", "Number track in 10s.", "Drawing 60 circles. Response: “1 circle is 10.”",
          tell="“Count in 10s.”", tools=[SC(10, 80)]),
        N("In this problem we choose a key.", "★★ Key 5 gives 2, 4 and 9 circles; key 1 is too many; key 20 makes awkward parts.",
          ["Try key 1: 45 circles. Too many.", "Try key 20: 10 is half, 45 is hard.", "Key 5: 2, 4, 9."], "Frame: “Key 5 is best because ___.”",
          "Test each key with a number track.", "Choosing key 1. Response: “Would you draw 45?”", tell="“A good key is easy to draw.”", tools=[SC(5, 45)]),
        N("In this problem we draw a picture graph.", "★★ 1 square = 1 vote: 8, 4, 6, 3 squares.", ["Read each number.", "Draw that many squares."],
          "Frame: “8 children chose apple, so I draw 8 squares.”", "Counters.", "Different sizes. Response: “Same size, lined up.”",
          tell="“1 square for each vote.”", tools=[CT(8)]),
        N("In this problem we answer 2 questions.", "★★★ Total 8 + 4 + 6 + 3 = 21; difference 8 − 3 = 5.", ["1. Add every row: 21.", "2. Apple 8, melon 3.", "8 − 3 = 5."],
          "Frame: “21 children voted. 5 more chose apple.”", "Write each row's number first.", "Adding for how many more. Response: “More is the difference.”",
          tell="“Do step 1. Then step 2.”", reveals="Solves a 2-step graph problem. Skip if overloaded.", tools=[PT([8, 4, 6, 3]), CMP(8, 3, "apple", "melon")]),
        N("In this problem we use clues.", "★★★ Red 10; blue twice as many is 20; green half as many is 5. Key 5: 2, 4, 1 circles.",
          ["Red 10: 2 circles.", "Blue: double 10 = 20: 4 circles.", "Green: half of 10 = 5: 1 circle."], "Frame: “Twice as many as 10 is 20.”",
          "Cubes: build 10, double it, halve it.", "Blue 12 (added 2). Response: “Twice as many is double.”",
          tell="“Find each number first. Then draw.”", reveals="Uses clues to make data. Skip if overloaded.", tools=[SC(5, 25)]),
    ],
    "exit": [
        N("In this problem the key is 2.", "4 is 2, 10 is 5, 7 is 3 and a half.", ["Count in 2s.", "Draw the circles."], "Read the key aloud.",
          "Read aloud; no prompting.", "No half circle for 7. Note it.", reveals="Draws with key 2 and a half symbol.", tools=[SC(2, 10)]),
        N("In this problem we find the key.", "50 in 5 squares: 10 each.", ["Share 50 into 5.", "Write 10."], "Read aloud.", "Read aloud.",
          "Writing 5. Note it.", reveals="Finds the key from a row.", tools=[SC(10, 50)]),
    ],
})
finish(L)
