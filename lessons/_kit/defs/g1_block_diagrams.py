"""Grade 1 · Block diagrams.
Sources: WRM Y2 Summer Block 3 (Statistics) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: block diagrams with a scale up the side (each block
is 1), empty columns to shade from a table or a tally chart, big and uncluttered for SPED / ELL Grade 1 students.
Test formats added: circle all, explain why, how many in all and how many more (1.MD.C.4). Year build yb36 (24 Nov)."""
import svg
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
        dict(q=wq("Count the blocks.", blocks(["A"], [6], top=8, cw=70, every=2)) + fr("{S}"), a="6", slide="Count the blocks."),
        dict(q=wq("Circle the tallest tower.", blocks(["A", "B", "C"], [4, 7, 2], top=8, cw=80, every=2)) + choices(["A", "B", "C"]), a="B",
             slide="Circle the tallest tower."),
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
        dict(prompt="Circle the flavor 0 children chose.", svg=ICE, work=choices(["mint", "lemon", "vanilla"]), a="lemon",
             notes="ASK: “Which column has no blocks?” “Nothing shaded means 0 children chose it.”"),
        dict(prompt="Circle the most popular color.", svg=COL, work=choices(["yellow", "orange", "red", "blue"]), a="yellow (11)",
             notes="ASK: “Which column is the tallest?” Yellow, 11."),
        dict(prompt="Find how many more like yellow than red.", svg=COL, work=big("{B} more"), a="11 − 5 = 6 more",
             notes="Count the gap from the top of red (5) up to the top of yellow (11): 6."),
        dict(prompt="Shade the block diagram. Use the table.",
             svg=svg.side_by_side(dtable(["Sport", "Children"], [["football", 8], ["tennis", 5], ["running", 2]], widths=[170, 150]),
                                  blocks(["football", "tennis", "running"], [None, None, None], top=10, cw=110, lab_fs=20), gap=40).replace('<svg ', '<svg data-write="1" ', 1),
             a="football 8, tennis 5, running 2 blocks", notes="SAY: “Find 8 on the scale first. Then shade up to it.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose a dog.", svg=PET, work=big("{B}"), a="8"),
        dict(stars=1, prompt="Circle the least popular pet.", svg=PET, work=choices(["cat", "dog", "fish", "bird"]), a="fish (2)"),
        dict(stars=1, prompt="Shade 4 blocks for red.", svg=blocks(["red"], [None], top=6, cw=110, bh=32, fs=24), a="4 blocks shaded"),
        dict(stars=2, prompt="Find how many more chose a dog than a cat.", svg=PET, work=big("{B} more"), a="8 − 6 = 2 more"),
        dict(stars=2, prompt="Shade the block diagram. Use the tally chart.",
             svg=svg.side_by_side(dtable(["Item", "Tally"], [["scissors", ("t", 4)], ["eraser", ("t", 9)], ["pen", ("t", 6)]], widths=[160, 200]),
                                  blocks(["scissors", "eraser", "pen"], [None, None, None], top=10, cw=110, lab_fs=20), gap=40).replace('<svg ', '<svg data-write="1" ', 1),
             a="scissors 4, eraser 9, pen 6 blocks"),
        dict(stars=2, prompt="Circle all the pets chosen by more than 5 children.", svg=PET, work=choices(["cat", "dog", "fish", "bird"]), a="cat and dog"),
        dict(stars=3, prompt="Find how many children chose a cat, a dog or a bird. Write the number.", svg=PET, work=True, a="6 + 8 + 5 = 19 children"),
        dict(stars=3, prompt="Dawood says: “2 more children chose orange than red.” Circle Yes or No. Explain why.", wide=True, svg=COL,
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
    avoid="Counting grid lines. Picture graphs where 1 picture is many (a later grade).",
    strands=["addition (fluency)", "data (last week)", "subtraction (last month)", "doubles (last term)"],
    checks=["A column of 6 blocks.", "The tallest tower.", "9 − 7 = 2."],
    gate="the lesson rests on 1 block is 1. If that is not secure, run the instructional assistant pre-teach: count blocks with a finger, then read the scale.",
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
    skip="Protect: read a column, most and least. Leave the ★★★ problems (total of 3 columns, explain Dawood) until reading heights is secure.",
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
          "Build the column with 6 cubes.", "Writing 7 (counting a line). Response: “Count the blocks.”", tools=[{"k": "barchart", "cats": ["A"], "vals": [6], "step": 1, "max": 8}, CT(6)],
          stuck="Gate: if 1 block is 1 is not secure, run the instructional assistant pre-teach first."),
        N("In this problem we find the tallest tower.", "The tallest has the most blocks: B, 7.", ["Look at the tops.", "B is highest.", "Circle B."],
          "Frame: “B is the tallest.”", "Build 3 cube towers.", "Circling A (first). Response: “Which top is highest?”", tools=[{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 7, 2], "step": 1, "max": 8}, CT(7)]),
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
        N("In this problem we check Dawood's idea.", "★★★ Orange 9 and red 5: the gap is 4, not 2.", ["Read orange: 9.", "Read red: 5.", "9 − 5 = 4.", "Circle no."],
          "Frame: “Dawood is wrong. 9 − 5 = 4.”", "Cube towers 9 and 5.", "Agreeing with Dawood. Response: “Count the gap.”",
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


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
from lessons import _gd  # noqa: E402


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


BC = lambda cats, vals, mx=10: {"k": "barchart", "cats": cats, "vals": vals, "step": 1, "max": mx}
ICE_T = BC(["strawberry", "mint", "lemon", "vanilla", "chocolate"], [7, 3, 0, 4, 9])
COL_T = BC(["yellow", "orange", "red", "blue"], [11, 9, 5, 9], 12)
PET_T = BC(["cat", "dog", "fish", "bird"], [6, 8, 2, 5])


def _read(name, n, chart):
    return dict(concrete=[f"Build a tower of {n} cubes for {name}.", "Stand it next to the scale.", f"Its top lines up with {n}."],
                visual=[f"Put a ruler across the top of the {name} column.", f"Read the number on the scale: {n}."],
                say=f"“Each block is 1. {n} blocks shaded means {n} children chose {name}.”", tools=[chart, CT(n)])


def _gap(a, la, b, lb, chart):
    return dict(concrete=[f"Build a tower of {a} cubes ({la}) and {b} cubes ({lb}).", "Stand them side by side on the table.", f"Count the cubes above the shorter tower: {a - b}."],
                visual=[f"Draw a line across from the top of {lb}.", f"Count the blocks of {la} above the line: {a - b}."],
                say=f"“How many more is the gap. {a} − {b} = {a - b}.”", tools=[chart, CMP(a, b, la, lb)])


_sup(L["prereq"][0], **_read("A", 6, BC(["A"], [6], 8)))
_sup(L["prereq"][1], concrete=["Build towers of 4, 7 and 2 cubes.", "Stand them in a row.", "Find the highest top: B."], visual=["Put a ruler across the tops.", "The highest top is the tallest."],
     say="“The tallest tower has the most blocks.”", tools=[BC(["A", "B", "C"], [4, 7, 2], 8), CT(7)])
_sup(L["prereq"][2], concrete=["Build towers of 9 and 7 cubes.", "Stand them side by side.", "Count the extra cubes: 2."], visual=["Draw a number line 0 to 10.", "Count on from 7 to 9: 2 jumps."],
     say="“9 − 7: the gap from 7 to 9 is 2.”", tools=[CMP(9, 7, "9", "7"), {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 9, "+2"]]}])
_sup(L["ido"][0], **_read("strawberry", 7, ICE_T))
_sup(L["ido"][1], **_gap(9, "chocolate", 7, "strawberry", ICE_T))
_sup(L["wedo"][0], concrete=["Build a cube tower for each flavor: 7, 3, 0, 4, 9.", "Lemon has no cubes."], visual=["Point to each column on the diagram.", "The lemon column is empty."],
     say="“Nothing shaded means 0 children chose it.”", tools=[ICE_T])
_sup(L["wedo"][1], concrete=["Build towers of 11, 9, 5 and 9 cubes.", "Stand them in a row. Find the tallest: yellow."], visual=["Put a ruler across the tops.", "The highest top is the most popular."],
     say="“The tallest column is the most popular.”", tools=[COL_T, CT(11)])
_sup(L["wedo"][2], **_gap(11, "yellow", 5, "red", COL_T))
_sup(L["wedo"][3], concrete=["Build towers of 8, 5 and 2 cubes from the table.", "Stand each tower on its label.", "Shade the same number of blocks."],
     visual=["Find 8 on the scale. Shade up to it.", "Do 5 for tennis and 2 for running."], say="“Find the number on the scale first, then shade up to it.”",
     tools=[BC(["football", "tennis", "running"], [0, 0, 0]), CT(8)])
_sup(L["youdo"][0], **_read("dog", 8, PET_T))
_sup(L["youdo"][1], concrete=["Build towers of 6, 8, 2 and 5 cubes.", "Find the shortest: fish."], visual=["Look at the tops.", "The lowest top is the least popular."],
     say="“The shortest column is the least popular.”", tools=[PET_T, CT(2)])
_sup(L["youdo"][2], concrete=["Build a tower of 4 cubes.", "Stand it next to the red column.", "Shade 1 block for each cube."], visual=["Count as you shade from the bottom: 1, 2, 3, 4.", "Stop at 4 on the scale."],
     say="“1 block is 1. Shade 4 blocks.”", tools=[BC(["red"], [0], 6), CT(4)])
_sup(L["youdo"][3], **_gap(8, "dog", 6, "cat", PET_T))
_sup(L["youdo"][4], concrete=["Count each tally: scissors 4, eraser 9, pen 6.", "Make a cube tower for each.", "Shade the same number of blocks."],
     visual=["Write the number next to each tally.", "Find it on the scale and shade up."], say="“Count the tally first, then shade.”",
     tools=[{"k": "tally", "cats": ["scissors", "eraser", "pen"], "counts": [4, 9, 6]}, BC(["scissors", "eraser", "pen"], [0, 0, 0])])
_sup(L["youdo"][5], concrete=["Build the 4 towers: 6, 8, 2, 5.", "Make a tower of 5 as a guide.", "Which towers are taller than 5? cat, dog."],
     visual=["Lay a ruler across at 5 on the scale.", "Circle the columns that go above the ruler."], say="“More than 5 means above 5. 5 is not more than 5.”", tools=[PET_T, CT(5)])
_sup(L["youdo"][6], concrete=["Build towers for cat 6, dog 8, bird 5.", "Snap them into one long tower.", "Count: 19."],
     visual=["Draw a bar model: 6, 8 and 5.", "Add: 6 + 8 = 14, 14 + 5 = 19."], say="“Put together: add the 3 columns.”",
     tools=[PET_T, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 5], "answer": 19}])
_sup(L["youdo"][7], **_gap(9, "orange", 5, "red", COL_T))
_sup(L["exit"][0], **_gap(11, "yellow", 5, "red", BC(["yellow", "red"], [11, 5], 12)))
_sup(L["exit"][1], **_read("mint", 3, ICE_T))

L["warm4_guides"] = [
    _gd(intro="In this box we add 8 and 7.", steps=["Show 8 on a ten frame.", "Move 2 from the 7 to make 10.", "10 and 5 is 15."], point="Make 10 first: 7 is 2 and 5.",
        ell="Frame: “8 + 7 = ___.”", tier2="Use two ten frames.", watch="Writing 14 or 16. Response: “Fill the frame first. How many are left?”",
        tools=[{"k": "tenframe", "count": 8, "count2": 7}],
        support=dict(concrete=["Put 8 and 7 counters on two ten frames.", "Move 2 to fill the first frame.", "10 and 5 is 15."], visual=["Draw a number line 0 to 20.", "Jump 2 to 10, then 5 more."],
                     say="“Make 10. 10 and 5 is 15.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
    _gd(intro="In this box we count tally marks.", steps=["A gate is 5.", "Count the gates in 5s: 5, 10.", "Count on 1: 11."], point="A gate of 5 lets us count in 5s.",
        ell="Frame: “There are ___ tally marks.”", tier2="Touch each mark.", watch="Counting the gate as 4. Response: “The line across is the 5th mark.”",
        tools=[{"k": "tally", "n": 11}],
        support=dict(concrete=["Lay 11 straws: 2 bundles of 5 and 1 more.", "Count in 5s, then 1: 5, 10, 11."], visual=["Ring each gate.", "Write 5 under each gate, then 1."],
                     say="“5, 10, then 11.”", tools=[{"k": "tally", "n": 11}, {"k": "counters", "n": 11, "rows": 5}])),
    _gd(intro="In this box we take 5 from 12.", steps=["Show 12: a full ten frame and 2.", "Take away 2, then 3 more.", "Write 7."], point="5 is 2 and 3: back to 10, then 3 more.",
        ell="Frame: “12 − 5 = ___.”", tier2="Use two ten frames.", watch="Writing 17 (added). Response: “Take away means fewer.”",
        tools=[{"k": "tenframe", "count": 10, "count2": 2}],
        support=dict(concrete=["Put 12 counters on two ten frames.", "Take 2 off the small frame, then 3 off the full one.", "Count: 7."], visual=["Draw a number line 0 to 12.", "Jump back 2 to 10, then 3 to 7."],
                     say="“Back to 10, then 3 more.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}])),
    _gd(intro="In this box we double 4.", steps=["Show 4 cubes.", "Show 4 more.", "Count: 8."], point="Double means the same number again: 4 + 4.",
        ell="Frame: “Double 4 is ___.”", tier2="Use 2 towers of 4 cubes.", watch="Writing 44 or 6. Response: “Double 4 is 4 and 4 more.”",
        tools=[{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}],
        support=dict(concrete=["Build 2 towers of 4 cubes.", "Stand them together. Count: 8."], visual=["Draw 4 dots and 4 dots on a domino.", "Count all: 8."],
                     say="“Double 4 is 4 and 4: 8.”", tools=[{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "tenframe", "count": 8}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
        [{"k": "tally", "n": 11}, {"k": "counters", "n": 11, "rows": 5}, {"k": "tenframe", "count": 11, "frames": 2}],
        [{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 12, "parts": [5, "?"], "answer": 7}],
        [{"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}],
    ],
    "prereq": [
        [{"k": "barchart", "cats": ["A"], "vals": [6], "step": 1, "max": 8}, {"k": "cube", "towers": [6]}, {"k": "tally", "cats": ["A"], "counts": [6]}],
        [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 7, 2], "step": 1, "max": 8}, {"k": "cube", "towers": [4, 7, 2]}, {"k": "tally", "cats": ["A", "B", "C"], "counts": [4, 7, 2]}],
        [{"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 7, 2], "step": 1, "max": 8}, {"k": "cube", "towers": [9, 7]}, {"k": "compare", "a": 9, "b": 7}],
    ],
    "ido": [
        [{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, {"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "tally", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "counts": [7, 3, 0, 4, 9]}],
        [{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "chocolate", "value": 9}, {"label": "strawberry", "value": 7}], "diff": "?", "answer": 2}, {"k": "cube", "towers": [7, 3, 0, 4]}],
    ],
    "wedo": [
        [{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, {"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "tally", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "counts": [7, 3, 0, 4, 9]}],
        [{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, {"k": "cube", "towers": [11, 9, 5, 9]}, {"k": "tally", "cats": ["yellow", "orange", "red", "blue"], "counts": [11, 9, 5, 9]}],
        [{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "yellow", "value": 11}, {"label": "red", "value": 5}], "diff": "?", "answer": 6}, {"k": "cube", "towers": [11, 9, 5, 9]}],
        [{"k": "barchart", "cats": ["football", "tennis", "running"], "vals": [0, 0, 0], "step": 1, "max": 10}, {"k": "cube", "towers": [0, 0, 0]}, {"k": "tally", "cats": ["football", "tennis", "running"], "counts": [0, 0, 0]}],
    ],
    "youdo": [
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [6, 8, 2, 5]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [6, 8, 2, 5]}],
        [{"k": "barchart", "cats": ["red"], "vals": [0], "step": 1, "max": 6}, {"k": "cube", "towers": [0]}, {"k": "tally", "cats": ["red"], "counts": [0]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "dog", "value": 8}, {"label": "cat", "value": 6}], "diff": "?", "answer": 2}, {"k": "cube", "towers": [6, 8, 2, 5]}],
        [{"k": "tally", "cats": ["scissors", "eraser", "pen"], "counts": [4, 9, 6]}, {"k": "barchart", "cats": ["scissors", "eraser", "pen"], "vals": [0, 0, 0], "step": 1, "max": 10}, {"k": "cube", "towers": [0, 0, 0]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [6, 8, 2, 5]}],
        [{"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}, {"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "tally", "cats": ["cat", "dog", "fish", "bird"], "counts": [6, 8, 2, 5]}],
        [{"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}, {"k": "cube", "towers": [11, 9, 5, 9]}, {"k": "tally", "cats": ["yellow", "orange", "red", "blue"], "counts": [11, 9, 5, 9]}],
    ],
    "exit": [
        [{"k": "barchart", "cats": ["yellow", "red"], "vals": [11, 5], "step": 1, "max": 12}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "yellow", "value": 11}, {"label": "red", "value": 5}], "diff": "?", "answer": 6}, {"k": "cube", "towers": [11, 5]}],
        [{"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}, {"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "tally", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "counts": [7, 3, 0, 4, 9]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
        ({"k": "tally", "n": 11}, {"k": "counters", "n": 11, "rows": 5}),
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}),
        ({"k": "dice", "n": 2, "values": [4, 4], "doubles": True}, {"k": "dotcards", "n": 8, "layout": "frame"}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [6]}, {"k": "barchart", "cats": ["A"], "vals": [6], "step": 1, "max": 8}),
        ({"k": "cube", "towers": [4, 7, 2]}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [4, 7, 2], "step": 1, "max": 8}),
        ({"k": "cube", "towers": [9, 7]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 9, "+2"]]}),
    ],
    "ido": [
        ({"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}),
        ({"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}),
        ({"k": "cube", "towers": [11, 9, 5, 9]}, {"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}),
        ({"k": "cube", "towers": [11, 9, 5, 9]}, {"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}),
        ({"k": "cube", "towers": [0, 0, 0]}, {"k": "barchart", "cats": ["football", "tennis", "running"], "vals": [0, 0, 0], "step": 1, "max": 10}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}),
        ({"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}),
        ({"k": "cube", "towers": [0]}, {"k": "barchart", "cats": ["red"], "vals": [0], "step": 1, "max": 6}),
        ({"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}),
        ({"k": "tally", "cats": ["scissors", "eraser", "pen"], "counts": [4, 9, 6]}, {"k": "tally", "cats": ["scissors", "eraser", "pen"], "counts": [0, 0, 0]}),
        ({"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "barchart", "cats": ["cat", "dog", "fish", "bird"], "vals": [6, 8, 2, 5], "step": 1, "max": 10}),
        ({"k": "cube", "towers": [6, 8, 2, 5]}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 5], "answer": 19}),
        ({"k": "cube", "towers": [11, 9, 5, 9]}, {"k": "barchart", "cats": ["yellow", "orange", "red", "blue"], "vals": [11, 9, 5, 9], "step": 1, "max": 12}),
    ],
    "exit": [
        ({"k": "cube", "towers": [11, 5]}, {"k": "barchart", "cats": ["yellow", "red"], "vals": [11, 5], "step": 1, "max": 12}),
        ({"k": "cube", "towers": [7, 3, 0, 4]}, {"k": "barchart", "cats": ["strawberry", "mint", "lemon", "vanilla", "chocolate"], "vals": [7, 3, 0, 4, 9], "step": 1, "max": 10}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'tally', 'n': 11}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'barchart', 'cats': ['A'], 'vals': [6], 'step': 1, 'max': 8}),
        dict(mode='point', prompt='Point to the tallest tower.', at=2, correct_when='Points to B', tool={'k': 'barchart', 'cats': ['A', 'B', 'C'], 'vals': [4, 7, 2], 'step': 1, 'max': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 7 on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'barchart', 'cats': ['A', 'B', 'C'], 'vals': [4, 7, 2], 'step': 1, 'max': 8}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose strawberry on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 children', tool={'k': 'barchart', 'cats': ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate'], 'vals': [7, 3, 0, 4, 9], 'step': 1, 'max': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 after the steps: 9 − 7 = 2 more', tool={'k': 'barchart', 'cats': ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate'], 'vals': [7, 3, 0, 4, 9], 'step': 1, 'max': 10}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['mint', 'lemon', 'vanilla'], answer='lemon', correct_when='Points to or taps lemon: lemon', tool={'k': 'barchart', 'cats': ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate'], 'vals': [7, 3, 0, 4, 9], 'step': 1, 'max': 10}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['yellow', 'orange', 'red', 'blue'], answer='yellow', correct_when='Points to or taps yellow: yellow (11)', tool={'k': 'barchart', 'cats': ['yellow', 'orange', 'red', 'blue'], 'vals': [11, 9, 5, 9], 'step': 1, 'max': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 11 − 5 = 6 more', tool={'k': 'barchart', 'cats': ['yellow', 'orange', 'red', 'blue'], 'vals': [11, 9, 5, 9], 'step': 1, 'max': 12}),
        dict(mode='build', prompt='Stack cubes to show each number in the block diagram.', correct_when='Builds it: football 8, tennis 5, running 2 blocks', tool={'k': 'barchart', 'cats': ['football', 'tennis', 'running'], 'vals': [0, 0, 0], 'step': 1, 'max': 10}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose a dog on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [6, 8, 2, 5], 'step': 1, 'max': 10}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cat', 'dog', 'fish', 'bird'], answer='fish', correct_when='Points to or taps fish: fish (2)', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [6, 8, 2, 5], 'step': 1, 'max': 10}),
        dict(mode='build', prompt='Use cubes to show 4 blocks for red.', correct_when='Builds it: 4 blocks shaded', tool={'k': 'barchart', 'cats': ['red'], 'vals': [0], 'step': 1, 'max': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 after the steps: 8 − 6 = 2 more', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [6, 8, 2, 5], 'step': 1, 'max': 10}),
        dict(mode='build', prompt='Stack cubes to show each number in the block diagram.', correct_when='Builds it: scissors 4, eraser 9, pen 6 blocks', tool={'k': 'tally', 'cats': ['scissors', 'eraser', 'pen'], 'counts': [4, 9, 6]}),
        dict(mode='tap', card='word', prompt='Point to all the pets chosen by more than 5 children.', choices=['cat', 'dog', 'fish', 'bird'], answers=['cat', 'dog'], correct_when='Points to cat and dog', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [6, 8, 2, 5], 'step': 1, 'max': 10}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[18, 19, 20], answer=19, correct_when='Shows 19 after the steps: 6 + 8 + 5 = 19 children', tool={'k': 'barchart', 'cats': ['cat', 'dog', 'fish', 'bird'], 'vals': [6, 8, 2, 5], 'step': 1, 'max': 10}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Orange 9, red 5. 9 − 5 = 4 more.', tool={'k': 'barchart', 'cats': ['yellow', 'orange', 'red', 'blue'], 'vals': [11, 9, 5, 9], 'step': 1, 'max': 12}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 11 − 5 = 6 more', tool={'k': 'barchart', 'cats': ['yellow', 'red'], 'vals': [11, 5], 'step': 1, 'max': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose mint on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'barchart', 'cats': ['strawberry', 'mint', 'lemon', 'vanilla', 'chocolate'], 'vals': [7, 3, 0, 4, 9], 'step': 1, 'max': 10}),
    ],
})
