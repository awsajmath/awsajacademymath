"""Grade 1 · Block diagrams.
Sources: WRM Y2 Summer Block 3 (Statistics) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: block diagrams with a scale up the side (each block
is 1), empty columns to shade from a table or a tally chart, big and uncluttered for SPED / ELL Grade 1 students.
Test formats added: circle all, explain why, how many in all and how many more (1.MD.C.4). Year build yb36 (24 Nov)."""
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, wq, Wm, calc, choices, tally, dtable, blocks)

ICE = blocks(["strawberry", "mint", "lemon", "vanilla", "chocolate"], [7, 3, 0, 4, 9], top=10, cw=96, lab_fs=19)
COL = blocks(["yellow", "orange", "red", "blue"], [11, 9, 5, 9], top=12, cw=90, bh=22, cols=["#ffd84d", "#f6a04d", "#ef7f6c", "#5fb5ee"])
PET = blocks(["cat", "dog", "fish", "bird"], [6, 8, 2, 5], top=10, cw=84, cols=["#c59be6", "#8fd18a", "#5fb5ee", "#ffd84d"])

WARM4 = [
    calc("8 + 7 =", "15", "Addition", "fluency"),
    Wm(wq("Count the tally marks.", tally(11)) + big("{B}"), "11", "Count the tally marks.", "Data", "last week"),
    calc("12 − 5 =", "7", "Subtraction", "last month"),
    Wm(big("Double 4 = {B}"), "8", "Double 4 = ___", "Doubles", "last term"),
]

L = dict(
    id="G1_Block_diagrams", warm_h=30, check_h=46,
    tools=["barchart", "tally", "cube", "counters", "barmodel"],
    grade="Grade 1",
    title="Block diagrams",
    ican="I can read a block diagram. I can shade a block diagram.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 3",
    prereq=[
        dict(q=wq("Count the blocks.", blocks(["A"], [6], top=8, cw=70, every=2)) + fr("{S}"), a="6", slide="How many blocks are shaded?"),
        dict(q=wq("Which is the tallest tower? Circle.", blocks(["A", "B", "C"], [4, 7, 2], top=8, cw=56, every=2)) + choices(["A", "B", "C"]), a="B",
             slide="Which tower is the tallest?"),
        dict(q=big("9 − 7 = {B}"), a="2", slide="9 − 7 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("block diagram", "columns of blocks: 1 block is 1"), ("scale", "the numbers up the side"), ("column", "the blocks for one thing")],
        svg=blocks(["red", "blue"], [3, 5], top=6, cw=110, bh=32, fs=26, cols=["#ef7f6c", "#5fb5ee"]),
        rule="1 block is 1. Go to the top of the column. Read across to the scale. The tallest column is the most.",
        stem="There are ___ blocks shaded. This means ___ children chose ___.",
    ),
    ido=[
        dict(prompt="Find how many children chose strawberry.", svg=ICE, work=big("{B} children"), a="7 children",
             notes="SAY: “Each block is 1.” Finger on the top of the strawberry column; slide across to the scale: 7."),
        dict(prompt="Find how many more chose chocolate than strawberry.", svg=ICE, work=big("{B} more"), a="9 − 7 = 2 more",
             notes="Point to the gap between the tops of the 2 columns: 2 blocks. “How many more is the gap.” 9 − 7 = 2."),
    ],
    wedo=[
        dict(prompt="Which flavor did 0 children choose? Circle.", svg=ICE, work=choices(["mint", "lemon", "vanilla"]), a="lemon",
             notes="ASK: “Which column has no blocks?” “Nothing shaded means 0 children chose it.”"),
        dict(prompt="Which color is the most popular? Circle.", svg=COL, work=choices(["yellow", "orange", "red", "blue"]), a="yellow (11)",
             notes="ASK: “Which column is the tallest?” Yellow, 11."),
        dict(prompt="Find how many more like yellow than red.", svg=COL, work=big("{B} more"), a="11 − 5 = 6 more",
             notes="Count the gap from the top of red (5) up to the top of yellow (11): 6."),
        dict(prompt="Shade the block diagram. Use the table.",
             svg=blocks(["football", "tennis", "running"], [None, None, None], top=10, cw=110, lab_fs=20),
             work=vis(dtable(["Sport", "Children"], [["football", 8], ["tennis", 5], ["running", 2]], widths=[170, 150])),
             a="football 8, tennis 5, running 2 blocks", notes="SAY: “Find 8 on the scale first. Then shade up to it.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose a dog.", svg=PET, work=big("{B}"), a="8"),
        dict(stars=1, prompt="Which pet is the least popular? Circle.", svg=PET, work=choices(["cat", "dog", "fish", "bird"]), a="fish (2)"),
        dict(stars=1, prompt="Shade 4 blocks for red.", svg=blocks(["red"], [None], top=6, cw=110, bh=32, fs=24), a="4 blocks shaded"),
        dict(stars=2, prompt="Find how many more chose a dog than a cat.", svg=PET, work=big("{B} more"), a="8 − 6 = 2 more"),
        dict(stars=2, prompt="Shade the block diagram. Use the tally chart.",
             svg=blocks(["scissors", "eraser", "pen"], [None, None, None], top=10, cw=110, lab_fs=20),
             work=vis(dtable(["Item", "Tally"], [["scissors", ("t", 4)], ["eraser", ("t", 9)], ["pen", ("t", 6)]], widths=[160, 200])),
             a="scissors 4, eraser 9, pen 6 blocks"),
        dict(stars=2, prompt="Circle all the pets chosen by more than 5 children.", svg=PET, work=choices(["cat", "dog", "fish", "bird"]), a="cat and dog"),
        dict(stars=3, prompt="Find how many children chose a cat, a dog or a bird. Write the number.", svg=PET, work=True, a="6 + 8 + 5 = 19 children"),
        dict(stars=3, prompt="Tiny says: “2 more children chose orange than red.” Is Tiny right? Explain why.", svg=COL,
             work=yes_no() + fr("9 − 5 = {S}"), a="No. Orange 9, red 5. 9 − 5 = 4 more."),
    ],
    exit=[
        dict(prompt="Find how many more like yellow than red.", svg=blocks(["yellow", "red"], [11, 5], top=12, cw=110, bh=20, cols=["#ffd84d", "#ef7f6c"]),
             work=big("{B} more"), a="11 − 5 = 6 more"),
        dict(prompt="Find how many children chose mint.", svg=ICE, work=big("{B}"), a="3"),
    ],
)
L["student_intro"] = "In this lesson we will read and shade block diagrams. 1 block is 1."
finish_warm(L, WARM4, "Make 10 first with a ten frame; count the gate in 5s; count back on a number track; build the double with cubes.")

# ---------- Guide D (Y2 Sum B3 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 3 · Block diagrams"
L["guide_url"] = "https://drive.google.com/file/d/1gWazVcr2ut4oWjEIM2AYLj8prc_Zm27V/view"
L["guide"] = guide(
    one="A block diagram shows data as columns of blocks, and each block is 1, so we read the top of a column across to the scale: “There are ___ blocks shaded. This means ___ children chose ___.”",
    dnm="1 block is 1. Read the TOP of the column across to the scale; do not count the lines. A column of 0 has nothing shaded. How many more is the gap: subtract.",
    model="The column of blocks itself: build it with cubes and line the top up with the scale.",
    avoid="Counting grid lines. Pictograms where 1 picture is many (a later grade).",
    strands=["addition (fluency)", "data (last week)", "subtraction (last month)", "doubles (last term)"],
    checks=["A column of 6 blocks.", "The tallest tower.", "9 − 7 = 2."],
    gate="the lesson rests on 1 block is 1. If that is not secure, run the TA pre-teach: count blocks with a finger, then read the scale.",
    vocab=[("block diagram", "columns of blocks: 1 block is 1"), ("scale", "the numbers up the side"), ("column", "the blocks for one thing")],
    words=["“Each block is 1. Point to the top of the column. Read across to the scale.”", "“Which column is tallest? So which is most popular?”",
           "“How many more? Look at the gap between the 2 columns.”", "“Find the number on the scale first, then shade up to it.”"],
    routine="Build the tower, line it up with the scale, read the number, compare the gap.",
    route=["1 block is 1 (like 1 tally mark).", "Read one column: strawberry 7.", "A 0 column; most and least.", "How many more: the gap (9 − 7 = 2).",
           "Build a column from a table: find the number on the scale, shade up."],
    ido_watch=["<b>Counts the lines, not the blocks (off by 1):</b> “Read the top of the column across to the scale.”",
               "<b>Adds for how many more:</b> “More is the gap. Count from one top to the other.”"],
    talk="Partner A points to the top of a column. Partner B reads across to the scale and says the sentence. Swap.",
    wedo_watch=["<b>Skips the 0 column:</b> “Nothing shaded means 0 chose it.”",
                "<b>Shades the wrong height:</b> “Find 8 on the scale first, then shade up to it.”"],
    stuck="Stand 2 cube towers side by side and count the gap between their tops.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and a ruler (to read across) on the tables. Read each question aloud.",
    skip="Protect: read a column, most and least. Leave the ★★★ problems (total of 3 columns, explain Tiny) until reading heights is secure.",
    exits=["Yellow 11, red 5: 6 more. Finds the gap.", "Mint: 3. Reads one column."],
    show="Show the ice cream diagram. “Which flavor is most popular? How do you know?” (chocolate, the tallest column, 9.)",
    stems="“There are ___ blocks shaded.” “This means ___ children chose ___.” “___ is most popular. It is the tallest column.” “The gap is ___.”",
    support="Cubes to build towers, a ruler to read across to the scale, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: block diagram, scale, column.",
                      point="Each block stands for 1, so the top of a column across to the scale tells how many. Taller columns show more.",
                      ell="Pre-teach 3 words: column (point up), scale (run a finger up the numbers), block diagram (the whole picture). Frame: “This means ___ children chose ___.”",
                      student="“There are 3 blocks shaded. This means 3 children chose red.” Rehearse: choral, partner, on your own.",
                      tier2="Build each column with cubes next to the picture. Use a ruler to read across.",
                      watch="Students who count lines. Response: “Count the blocks, or read the top.”")

CMP = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?", "answer": a - b}
CT = lambda n: {"k": "counters", "n": n}
GR = {"k": "grid", "cols": 6, "rows": 10}
attach(L, {
    "prereq": [
        N("In this problem we count the shaded blocks.", "Each block is 1, so 6 blocks is 6.", ["Touch each block.", "Count: 6."], "Frame: “There are 6 blocks.”",
          "Build the column with 6 cubes.", "Writing 7 (counting a line). Response: “Count the blocks.”", tools=[{"k": "barchart", "cats": ["A"], "vals": [6], "step": 2, "max": 8}, CT(6)],
          stuck="Gate: if 1 block is 1 is not secure, run the TA pre-teach first."),
        N("In this problem we find the tallest tower.", "The tallest has the most blocks: B, 7.", ["Look at the tops.", "B is highest.", "Circle B."],
          "Frame: “B is the tallest.”", "Build 3 cube towers.", "Circling A (first). Response: “Which top is highest?”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 7, 2], "step": 2, "max": 8}, CT(7)]),
        N("In this problem we subtract 7 from 9.", "9 − 7: count on from 7 to 9: 2.", ["Start at 7.", "Count on: 8, 9.", "2 jumps: 2."],
          "Frame: “9 take away 7 is 2.”", "Cube towers 9 and 7; count the extra.", "Writing 16. Response: “It is minus.”", tools=[CMP(9, 7, "9", "7")]),
    ],
    "ido": [
        N("In this problem we read one column.", "1 block is 1; the top of the strawberry column reads 7 on the scale.",
          ["Find strawberry.", "Go to the top of the column.", "Read across to the scale: 7."], "Frame: “This means 7 children chose strawberry.”",
          "Build the column with 7 cubes.", "Reading 8 (the line above). Response: “Read the top of the shaded blocks.”",
          say="“Each block is 1. Point to the top of the bar. Read across to the scale.”", student="“There are 7 blocks shaded. 7 children chose strawberry.”", tools=[{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, CT(7)]),
        N("In this problem we find how many more chose chocolate.", "The gap between the 2 tops is the difference: 9 − 7 = 2.",
          ["Read chocolate: 9.", "Read strawberry: 7.", "Count the gap: 2.", "9 − 7 = 2."], "Frame: “2 more chose chocolate.”",
          "Two cube towers side by side.", "Adding (16). Response: “More is the gap.”", say="“How many more? Look at the gap between the two columns.”",
          tools=[{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, CMP(9, 7, "chocolate", "strawberry")]),
    ],
    "wedo": [
        N("In this problem we find the 0 column.", "Lemon has nothing shaded, so 0 children chose it.", ["Look at each column.", "Lemon has no blocks.", "Circle lemon."],
          "Frame: “0 children chose lemon.”", "Point to each column with a finger.", "Circling mint (smallest shaded). Response: “No blocks means 0.”", tools=[{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}]),
        N("In this problem we find the most popular color.", "The tallest column is the most: yellow, 11.", ["Find the tallest column.", "Yellow: 11.", "Circle yellow."],
          "Frame: “Yellow is most popular. It is the tallest column.”", "Use a ruler across the tops.", "Circling blue or orange (9). Response: “Which is tallest?”", tools=[{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, CT(11)]),
        N("In this problem we find how many more like yellow than red.", "The gap from 5 to 11 is 6.", ["Yellow: 11.", "Red: 5.", "Count the gap: 6.", "11 − 5 = 6."],
          "Partner A reads yellow, partner B reads red.", "Cube towers 11 and 5.", "Adding (16). Response: “How many more: the gap.”", tools=[{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, CMP(11, 5, "yellow", "red")]),
        N("In this problem we shade the block diagram from a table.", "Find the number on the scale, then shade up to it: 8, 5, 2.",
          ["Read football: 8.", "Find 8 on the scale.", "Shade up to 8.", "Do tennis and running."], "Frame: “I shade ___ blocks for ___.”",
          "Build each column with cubes first.", "Shading 1 too many. Response: “Find the number on the scale first.”", tools=[{"k": "barchart", "cats": ["football", "tennis", "running"], "vals": [0, 0, 0], "step": 1, "max": 10}, {"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[8], [5], [2]], "corner": "Sport"}, CT(8)]),
    ],
    "youdo": [
        N("In this problem we read the dog column.", "The top of the dog column reads 8.", ["Find dog.", "Top of the column.", "Read across: 8."],
          "Frame: “8 children chose a dog.”", "Use a ruler across.", "Reading 9. Response: “Read the top of the shaded blocks.”", tell="“Read the top across to the scale.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, CT(8)]),
        N("In this problem we find the least popular pet.", "The shortest column is the least: fish, 2.", ["Find the shortest column.", "Fish: 2.", "Circle fish."],
          "Frame: “Fish is least popular.”", "Cube towers.", "Circling dog (most). Response: “Least: the shortest.”", tell="“Least: the shortest column.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, CT(2)]),
        N("In this problem we shade 4 blocks.", "1 block is 1, so shade 4 blocks up to 4 on the scale.", ["Find 4 on the scale.", "Shade from the bottom up to 4."],
          "Frame: “I shade 4 blocks.”", "Build a tower of 4 cubes.", "Shading 5. Response: “Count as you shade.”", tell="“Start at the bottom.”", tools=[{"k": "barchart", "cats": ["red"], "vals": [0], "step": 1, "max": 6}, CT(4)]),
        N("In this problem we find how many more chose a dog than a cat.", "★★ The gap from 6 to 8 is 2.", ["Dog: 8.", "Cat: 6.", "8 − 6 = 2."],
          "Frame: “2 more chose a dog.”", "Cube towers 8 and 6.", "Adding (14). Response: “More is the gap.”", tell="“How many more: the gap.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, CMP(8, 6, "dog", "cat")]),
        N("In this problem we shade the block diagram from a tally chart.", "★★ Count each tally first (4, 9, 6), then shade up to it.",
          ["Count the scissors tally: 4.", "Shade 4 blocks.", "Do eraser (9) and pen (6)."], "Frame: “The tally shows ___. I shade ___ blocks.”",
          "Write the total next to each tally first.", "Shading the tally lines, not the number. Response: “Count the tally first.”",
          tell="“Count the tally. Then shade.”", tools=[{"k": "barchart", "cats": ["scissors", "eraser", "pen"], "vals": [0, 0, 0], "step": 1, "max": 10}, {"k": "tally", "cats": ["scissors", "eraser", "pen"], "counts": [4, 9, 6]}, CT(9)]),
        N("In this problem we find all the pets chosen by more than 5 children.", "★★ More than 5 means 6 or more: cat 6, dog 8.",
          ["Find 5 on the scale.", "Which columns go above 5?", "Circle cat and dog."], "Frame: “Cat and dog are more than 5.”",
          "Lay a ruler across at 5.", "Circling bird (5 is not more than 5). Response: “More than 5: above the line.”",
          tell="“Circle ALL the pets above 5.”", tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}]),
        N("In this problem we add 3 columns.", "★★★ Cat, dog and bird together: 6 + 8 + 5 = 19.",
          ["Read cat 6, dog 8, bird 5.", "6 + 8 = 14.", "14 + 5 = 19."], "Frame: “19 children chose a cat, a dog or a bird.”",
          "Use a number track; jump each number.", "Adding fish too (21). Response: “Only cat, dog and bird.”",
          tell="“Read the 3 pets first. Then add.”", reveals="Totals columns in steps. Skip if overloaded.",
          tools=[{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 5], "answer": 19}]),
        N("In this problem we check Tiny's idea.", "★★★ Orange 9 and red 5: the gap is 4, not 2.", ["Read orange: 9.", "Read red: 5.", "9 − 5 = 4.", "Circle no."],
          "Frame: “Tiny is wrong. 9 − 5 = 4.”", "Cube towers 9 and 5.", "Agreeing with Tiny. Response: “Count the gap.”",
          tell="“Read both columns. Then find the gap.”", reveals="Checks a claim with the gap. Skip if overloaded.", tools=[{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, CMP(9, 5, "orange", "red")]),
    ],
    "exit": [
        N("In this problem we find how many more like yellow.", "The gap: 11 − 5 = 6.", ["Yellow: 11.", "Red: 5.", "11 − 5 = 6."],
          "Read the question aloud.", "Read aloud. Allow cubes.", "Writing 16. Note it; do not correct during the exit ticket.", reveals="More is the gap.",
          tools=[{"k": "barchart", "cats": ["yellow", "red"], "vals": [11, 5], "step": 1, "max": 12}, CMP(11, 5, "yellow", "red")]),
        N("In this problem we read the mint column.", "The top of mint reads 3.", ["Find mint.", "Read across: 3."],
          "Read the question aloud.", "Read aloud.", "Reading 4. Note it for tomorrow.", reveals="Reads a column height.", tools=[{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, CT(3)]),
    ],
})
finish(L)
