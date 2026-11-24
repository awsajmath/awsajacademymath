"""Grade 1 · Interpret pictograms (1-1).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read a 1-to-1 pictogram: count a row for its total, compare 2 rows with
the gap (how many more or fewer is the difference, not add), find most and least, and the total of all rows. Test
formats added: circle all that apply, explain why, how many in all (1.MD.C.4). Pictures are our own pictograms with
a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, tally, balance, pictogram,
                        symrow, CT, CMP, NT)

SAND = pictogram(["cheese", "egg", "chicken", "tuna"], [7, 5, 3, 0], sym="square", key="1 child", head=("Sandwich", "Number of children"), slots=7)
COLOR = pictogram(["yellow", "green", "blue", "purple"], [6, 1, 2, 5], sym="circle", key="1 child", head=("Color", "Number of children"), slots=6)
BUGS = pictogram(["butterfly", "ladybird", "ant"], [5, 2, 0], sym="circle", key="1 insect", head=("Insect", "Number of insects"), slots=5)
LUNCH = pictogram(["fish", "rice", "salad"], [3, 6, 2], sym="triangle", key="1 teacher", head=("Lunch", "Number of teachers"), slots=6)
COLOR_S = pictogram(["yellow", "green", "blue", "purple"], [6, 1, 2, 5], sym="circle", key="1 child", head=("Color", "Children"), slots=6, slot=False)
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}

WARM4 = [
    calc("15 − 6 =", "9", "Subtraction", "fluency"),
    Wm(wq("Circle the heavier one.", balance("book", "pencil", "left", s=70, W=300)) + choices(["book", "pencil"]), "book",
       "Which is heavier?", "Mass", "last week"),
    Wm(wq("Count the tally marks.", tally(11)) + big("{B}"), "11", "Count the tally marks.", "Data", "last month"),
    calc("3 + 5 + 7 =", "15", "Add 3 numbers", "last term"),
]

L = dict(
    id="G1_Interpret_pictograms_1_1", warm_h=30, check_h=46,
    tools=["counters", "barmodel", "numbertrack", "grid"],
    grade="Grade 1",
    title="Interpret pictograms (1-1)",
    ican="I can read a pictogram. I can find how many more and how many in all.",
    ccss="1.MD.C.4, 2.MD.D.10",
    wrm="WRM Year 2 · Summer Block 3 · Step 5",
    prereq=[
        dict(q=wq("Count the circles.", symrow(7, s=34)) + fr("{S}"), a="7", slide="Count the circles."),
        dict(q=wq("Circle the bigger number.") + choices(["9", "6"]), a="9", slide="Which is bigger: 9 or 6?"),
        dict(q=big("9 − 6 = {B}"), a="3", slide="9 − 6 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("total", "how many in all"), ("more / fewer", "the difference between 2 rows"), ("most", "the longest row")],
        svg=SAND,
        rule="Read the key. Count the symbols in a row. The longest row is the most. How many more: find the gap.",
        stem="There are ___ symbols, so ___ children chose ___. ___ more chose ___ than ___.",
    ),
    ido=[
        dict(prompt="Find how many children chose cheese.", svg=SAND, work=big("{B} children"), a="7 children",
             notes="SAY: “The key shows 1 square = 1 child.” Touch and count the cheese row: 7."),
        dict(prompt="Find how many more children chose cheese than egg.", svg=SAND, work=big("{B} more"), a="7 − 5 = 2 more",
             notes="Line up the rows. Ring the extra squares in the cheese row: 2. “More is the gap, not add.”"),
    ],
    wedo=[
        dict(prompt="Which sandwich is the most popular? Circle.", svg=SAND, work=choices(["cheese", "egg", "chicken", "tuna"]), a="cheese (the longest row)",
             notes="ASK: “Which row is the longest?” We can tell without counting."),
        dict(prompt="Find how many children chose tuna.", svg=SAND, work=big("{B} children"), a="0 children",
             notes="SAY: “No symbols means 0 chose tuna.”"),
        dict(prompt="Find how many children chose egg or chicken.", svg=SAND, work=big("{B} children"), a="5 + 3 = 8 children",
             notes="Count egg (5), count chicken (3), add: 8."),
        dict(prompt="Find how many insects they saw altogether.", svg=BUGS, work=big("{B} insects"), a="5 + 2 + 0 = 7 insects",
             notes="Add every row. The ant row is 0, so it adds nothing."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose yellow.", svg=COLOR, work=big("{B}"), a="6"),
        dict(stars=1, prompt="Which color is the least popular? Circle.", svg=COLOR, work=choices(["yellow", "green", "blue", "purple"]), a="green"),
        dict(stars=1, prompt="Find how many children chose blue.", svg=COLOR, work=big("{B}"), a="2"),
        dict(stars=2, prompt="Find how many more chose purple than blue.", svg=COLOR, work=big("{B} more"), a="5 − 2 = 3 more"),
        dict(stars=2, prompt="Circle all the colors chosen by more than 4 children.", svg=COLOR, work=choices(["yellow", "green", "blue", "purple"]),
             a="yellow and purple"),
        dict(stars=2, prompt="Tiny says: “4 more children chose yellow than green.” Is Tiny right? Explain why.", svg=COLOR,
             work=yes_no() + fr("6 − 1 = {S}"), a="No. 6 − 1 = 5 more."),
        dict(stars=3, prompt="Find how many children are in the class. Write the number sentence.", svg=COLOR_S, work=True, a="6 + 1 + 2 + 5 = 14 children"),
        dict(stars=3, prompt="Find how many children chose yellow or purple. Write the number sentence.", svg=COLOR_S, work=True, a="6 + 5 = 11 children"),
    ],
    exit=[
        dict(prompt="Which lunch did the most teachers have? Circle.", svg=LUNCH, work=choices(["fish", "rice", "salad"]), a="rice"),
        dict(prompt="Find how many more teachers had rice than fish.", svg=LUNCH, work=big("{B} more"), a="6 − 3 = 3 more"),
    ],
)
L["student_intro"] = "In this lesson we will read pictograms. We will find how many more and how many in all."
finish_warm(L, WARM4, "Count back on a number track; act out box 2; count the gate in 5s; make 10 first (3 + 7).")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 5 · Interpret pictograms (1-1)"
L["guide_url"] = "https://drive.google.com/file/d/1qvJALasAGpKEhw5uGvGEsGr_CrncCK4o/view"
L["guide"] = guide(
    one="We read a 1-to-1 pictogram: count a row for its total, find the gap between rows for how many more or fewer, and add rows for the total: “There are ___ symbols, so ___ children chose ___.”",
    dnm="read the key first (1 symbol = 1). How many more is the gap (subtract), not add. The longest row is the most. An empty row is 0.",
    model="The pictogram with 2 rows lined up; ring the extra symbols in the longer row to show how many more.",
    avoid="A symbol worth more than 1 (next lessons); recounting every symbol instead of counting on.",
    strands=["subtraction (fluency)", "mass (last week)", "data (last month)", "add 3 numbers (last term)"],
    checks=["Count 7 circles.", "Which is bigger, 9 or 6?", "9 − 6 = 3."],
    gate="if children cannot read the key or count a row, reteach drawing pictograms first (TA pre-teach: count one row with cubes).",
    vocab=[("total", "how many in all"), ("more / fewer", "the difference between 2 rows"), ("most", "the longest row")],
    words=["“How many chose ___? Count the row.”", "“How many more chose ___ than ___? Where is the gap?”",
           "“Does more mean add here? Show me.”", "“Which is most popular? How can you tell without counting?”"],
    routine="Read the key, count the row, say the total; to compare, find the gap.",
    route=["Read the key.", "Count one row: cheese 7.", "Most and least: longest and shortest row.", "How many more: ring the gap (7 − 5 = 2).",
           "An empty row is 0.", "Total: add the rows."],
    ido_watch=["<b>Adds for how many more (12):</b> “More is the gap. Ring the extra squares.”",
               "<b>Recounts every symbol:</b> “Count on from the shorter row.”"],
    talk="Partner A says a row total. Partner B finds the gap to the next row and says “___ more chose ___ than ___.”",
    wedo_watch=["<b>Says tuna is unfinished:</b> “No symbols means 0 chose tuna.”",
                "<b>Adds only some rows for altogether:</b> “Altogether means every row.”"],
    stuck="Put a cube on each symbol, build 2 towers and compare their heights: the gap is how many more.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and number tracks on the tables. Read each question aloud.",
    skip="Protect: count a row, most and least. Leave the ★★★ totals until how many more is secure.",
    exits=["Rice: the longest row is the most.", "3 more: 6 − 3, the gap."],
    show="Show the color pictogram. “How many more chose yellow than green? How do you know?” (5: the gap.)",
    stems="“There are ___ symbols, so ___ children chose ___.” “___ more chose ___ than ___.” “___ is most popular. It has the longest row.” “Altogether there are ___.”",
    support="Cubes to put on symbols, number tracks, a pictogram printed big.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: total, more and fewer, most.",
                      point="Each symbol is 1, so counting a row gives its total; the gap between 2 rows is how many more, because the matching symbols cancel out.",
                      ell="Point to a row and count together. Ring the extra symbols and say “2 more”. Students repeat with the frame.",
                      student="“There are 7 squares, so 7 children chose cheese.” Rehearse: choral, partner, on your own.",
                      tier2="Put a cube on each symbol and build towers to compare.",
                      watch="Students who add for how many more. Response: “Find the gap.”")

attach(L, {
    "prereq": [
        N("In this problem we count circles.", "Count each circle once: 7.", ["Touch each circle.", "Count: 7."], "Frame: “There are 7 circles.”",
          "Put a counter on each.", "Writing 6. Response: “Touch every circle.”", tools=[CT(7)]),
        N("In this problem we find the bigger number.", "9 comes after 6: 9 is bigger.", ["Count to 9.", "Circle 9."], "Frame: “9 is bigger than 6.”",
          "Towers of 9 and 6.", "Circling 6. Response: “Which tower is taller?”", tools=[NT(0, 10)]),
        N("In this problem we subtract 6 from 9.", "Count on from 6 to 9: 3.", ["Start at 6.", "Count on: 7, 8, 9.", "3 jumps."],
          "Frame: “9 take away 6 is 3.”", "Number track.", "Writing 15. Response: “It is minus.”", tools=[CMP(9, 6, "9", "6")],
          stuck="Gate: if counting a row is not secure, reteach with cubes on each symbol."),
    ],
    "ido": [
        N("In this problem we read the cheese row.", "1 square = 1 child, so 7 squares is 7 children.", ["Read the key.", "Find cheese.", "Count: 7."],
          "Frame: “There are 7 squares, so 7 children chose cheese.”", "A cube on each square.", "Counting another row. Response: “Finger on the word first.”",
          say="“What does the key tell us?”", tools=[CT(7)]),
        N("In this problem we compare cheese and egg.", "The extra squares in the cheese row are the difference: 7 − 5 = 2.",
          ["Cheese 7, egg 5.", "Ring the extra squares: 2.", "7 − 5 = 2."], "Frame: “2 more children chose cheese than egg.”",
          "Two cube towers.", "Adding: 12. Response: “More is the gap.”", say="“Where is the gap?”", tools=[CMP(7, 5, "cheese", "egg")]),
    ],
    "wedo": [
        N("In this problem we find the most popular.", "The longest row is the most: cheese.", ["Look at the rows.", "Find the longest.", "Circle cheese."],
          "Partner says: “Cheese is most popular. It has the longest row.”", "Use a ruler along the rows.", "Circling tuna. Response: “Most is the longest.”",
          tools=[CT(7)]),
        N("In this problem the tuna row is empty.", "No symbols means 0.", ["Look at the tuna row.", "Write 0."], "Frame: “0 children chose tuna.”",
          "Point to each row.", "Writing 1. Response: “How many squares?”", tools=[CT(0)]),
        N("In this problem we add 2 rows.", "Egg or chicken: 5 + 3 = 8.", ["Egg 5.", "Chicken 3.", "5 + 3 = 8."], "Frame: “8 children chose egg or chicken.”",
          "Count on from 5.", "Subtracting. Response: “Egg or chicken: put them together.”", tools=[PT([5, 3])]),
        N("In this problem we find altogether.", "Add every row: 5 + 2 + 0 = 7.", ["Butterfly 5.", "Ladybird 2.", "Ant 0.", "5 + 2 + 0 = 7."],
          "Frame: “Altogether they saw 7 insects.”", "Count on.", "Writing 5 (one row). Response: “Altogether: every row.”", tools=[PT([5, 2, 0])]),
    ],
    "youdo": [
        N("In this problem we read the yellow row.", "6 circles: 6 children.", ["Find yellow.", "Count: 6."], "Frame: “6 children chose yellow.”",
          "Cubes on the circles.", "Writing 5. Response: “Touch each circle.”", tell="“Read the key first.”", tools=[CT(6)]),
        N("In this problem we find the least popular.", "The shortest row: green, 1.", ["Find the shortest row.", "Circle green."], "Frame: “Green is least popular.”",
          "Ruler along the rows.", "Circling yellow. Response: “Least is the shortest.”", tell="“Least: the shortest row.”", tools=[CT(1)]),
        N("In this problem we read the blue row.", "2 circles: 2 children.", ["Find blue.", "Count: 2."], "Frame: “2 children chose blue.”",
          "Cubes.", "Reading the green row. Response: “Finger on blue.”", tell="“Check the row name.”", tools=[CT(2)]),
        N("In this problem we compare purple and blue.", "★★ The gap is 3: 5 − 2 = 3.", ["Purple 5, blue 2.", "Ring the extra: 3."], "Frame: “3 more chose purple.”",
          "Cube towers 5 and 2.", "Adding: 7. Response: “More is the gap.”", tell="“How many more: find the gap.”", tools=[CMP(5, 2, "purple", "blue")]),
        N("In this problem we circle all colors more than 4.", "★★ More than 4 means 5 or more: yellow 6, purple 5.", ["Check each row.", "Circle yellow.", "Circle purple."],
          "Frame: “Yellow and purple are more than 4.”", "Count each row aloud.", "Circling only one. Response: “Check every row.”",
          tell="“Circle ALL the colors.”", tools=[CT(6)]),
        N("In this problem we check Tiny's idea.", "★★ Yellow 6, green 1: the gap is 5, not 4.", ["Yellow 6.", "Green 1.", "6 − 1 = 5.", "Circle No."],
          "Frame: “No. 6 − 1 = 5.”", "Cube towers.", "Agreeing with Tiny. Response: “Count the gap.”", tell="“Check with the gap.”",
          tools=[CMP(6, 1, "yellow", "green")]),
        N("In this problem we find the whole class.", "★★★ Add every row: 6 + 1 + 2 + 5 = 14.", ["Write each row: 6, 1, 2, 5.", "6 + 1 = 7.", "2 + 5 = 7.", "7 + 7 = 14."],
          "Frame: “There are 14 children in the class.”", "Number track.", "Missing a row. Response: “Tick each row as you add.”",
          tell="“The class is every row.”", reveals="Totals a pictogram. Skip if overloaded.", tools=[PT([6, 1, 2, 5])]),
        N("In this problem we add 2 rows.", "★★★ Yellow 6 + purple 5 = 11.", ["Yellow 6.", "Purple 5.", "6 + 5 = 11."], "Frame: “11 children chose yellow or purple.”",
          "Double 5 and 1 more.", "Adding all rows. Response: “Only yellow and purple.”", tell="“Read the 2 colors first.”",
          reveals="Combines 2 rows. Skip if overloaded.", tools=[PT([6, 5])]),
    ],
    "exit": [
        N("In this problem we find the most.", "Rice has the longest row.", ["Circle rice."], "Read the question aloud.", "Read aloud; no prompting.",
          "Circling fish. Note it.", reveals="Finds the most.", tools=[CT(6)]),
        N("In this problem we find how many more.", "6 − 3 = 3.", ["Rice 6, fish 3.", "6 − 3 = 3."], "Read the question aloud.", "Read aloud.",
          "Writing 9. Note it.", reveals="More is the gap.", tools=[CMP(6, 3, "rice", "fish")]),
    ],
})
finish(L)
