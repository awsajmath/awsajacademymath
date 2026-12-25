"""Grade 1 · Interpret picture graphs (1-1).
Sources: WRM Y2 Summer Block 3 (Statistics) Step 5 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Read a 1-to-1 picture graph: count a row for its total, compare 2 rows with
the gap (how many more or fewer is the difference, not add), find most and least, and the total of all rows. Test
formats added: circle all that apply, explain why, how many in all (1.MD.C.4). Pictures are our own picture graphs with
a key. Year build yb52 (24 Nov)."""
from lessons import yes_no
from defs._yb52 import (N, attach, finish_warm, guide, gd, finish, big, fr, wq, Wm, calc, choices, balance, pictogram, SC,
                        symrow, CT, CMP, NT)

SAND = pictogram(["cheese", "egg", "chicken", "tuna"], [7, 5, 3, 0], sym="square", key="1 child", head=("Sandwich", "Number of children"), slots=7)
COLOR = pictogram(["yellow", "green", "blue", "purple"], [6, 1, 2, 5], sym="circle", key="1 child", head=("Color", "Number of children"), slots=6)
BUGS = pictogram(["butterfly", "ladybug", "ant"], [5, 2, 0], sym="circle", key="1 insect", head=("Insect", "Number of insects"), slots=5)
LUNCH = pictogram(["fish", "rice", "salad"], [3, 6, 2], sym="triangle", key="1 teacher", head=("Lunch", "Number of teachers"), slots=6)
COLOR_S = pictogram(["yellow", "green", "blue", "purple"], [6, 1, 2, 5], sym="circle", key="1 child", head=("Color", "Children"), slots=6, slot=False)
PT = lambda parts: {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": parts, "answer": sum(parts)}

WARM4 = [
    calc("15 − 6 =", "9", "Subtraction", "fluency"),
    Wm(wq("Circle the heavier one.", balance("book", "pencil", "left", s=70, W=300)) + choices(["book", "pencil"]), "book",
       "Which is heavier?", "Mass", "last week"),
    Wm(wq("Write the number.") + big("4 tens and 3 ones = {B}"), "43", "4 tens and 3 ones = ___", "Place value", "last month"),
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
        dict(stars=2, prompt="Tariq says: “4 more children chose yellow than green.” Is Tariq right? Explain why.", svg=COLOR,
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
finish_warm(L, WARM4, "Count back on a number track; act out box 2; build 4 rods and 3 cubes; make 10 first (3 + 7).")

L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 5 · Interpret pictograms (1-1)"
L["guide_url"] = "https://drive.google.com/file/d/1qvJALasAGpKEhw5uGvGEsGr_CrncCK4o/view"
L["guide"] = guide(
    one="We read a 1-to-1 pictogram: count a row for its total, find the gap between rows for how many more or fewer, and add rows for the total: “There are ___ symbols, so ___ children chose ___.”",
    dnm="read the key first (1 symbol = 1). How many more is the gap (subtract), not add. The longest row is the most. An empty row is 0.",
    model="The pictogram with 2 rows lined up; ring the extra symbols in the longer row to show how many more.",
    avoid="A symbol worth more than 1 (next lessons); recounting every symbol instead of counting on.",
    strands=["subtraction (fluency)", "mass (last week)", "place value (last month)", "add 3 numbers (last term)"],
    checks=["Count 7 circles.", "Which is bigger, 9 or 6?", "9 − 6 = 3."],
    gate="if children cannot read the key or count a row, reteach drawing pictograms first (instructional assistant pre-teach: count one row with cubes).",
    vocab=[("total", "how many in all"), ("more / fewer", "the difference between 2 rows"), ("most", "the longest row")],
    words=["“How many chose ___? Count the row.”", "“How many more chose ___ than ___? Where is the gap?”",
           "“Does more mean add here? Show me.”", "“Which is most popular? How can you tell without counting?”"],
    routine="Read the key, count the row, say the total; to compare, find the gap.",
    route=["Read the key.", "Count one row: cheese 7.", "Most and least: longest and shortest row.", "How many more: ring the gap (7 − 5 = 2).",
           "An empty row is 0.", "Put together: add the rows."],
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
        N("In this problem we find altogether.", "Add every row: 5 + 2 + 0 = 7.", ["Butterfly 5.", "Ladybug 2.", "Ant 0.", "5 + 2 + 0 = 7."],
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
        N("In this problem we check Tariq's idea.", "★★ Yellow 6, green 1: the gap is 5, not 4.", ["Yellow 6.", "Green 1.", "6 − 1 = 5.", "Circle No."],
          "Frame: “No. 6 − 1 = 5.”", "Cube towers.", "Agreeing with Tariq. Response: “Count the gap.”", tell="“Check with the gap.”",
          tools=[CMP(6, 1, "yellow", "green")]),
        N("In this problem we find the whole class.", "★★★ Add every row: 6 + 1 + 2 + 5 = 14.", ["Write each row: 6, 1, 2, 5.", "6 + 1 = 7.", "2 + 5 = 7.", "7 + 7 = 14."],
          "Frame: “There are 14 children in the class.”", "Number track.", "Missing a row. Response: “Check off each row as you add.”",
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
# ---- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording (def-only)
def SUP(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, sp in zip(L[sec], lst):
            kw = dict(getattr(p["guide"], "kw", {}) or {})
            kw["support"] = sp
            p["guide"] = gd(**kw)


PG = lambda cats, vals, unit, icon="circle": {"k": "pictogram", "mode": "picture", "cats": cats, "vals": vals, "key": 1, "unit": unit, "icon": icon}
P_SAND = PG(["cheese", "egg", "chicken", "tuna"], [7, 5, 3, 0], "children", "square")
P_COL = PG(["yellow", "green", "blue", "purple"], [6, 1, 2, 5], "children")
P_BUG = PG(["butterfly", "ladybug", "ant"], [5, 2, 0], "insects")
P_LUN = PG(["fish", "rice", "salad"], [3, 6, 2], "teachers")
TOW = lambda a, b, la, lb: SUP([f"Put a cube on each {la} symbol: {a} cubes.", f"Put a cube on each {lb} symbol: {b} cubes.",
                                 "Snap each row into a tower. Stand the towers side by side.", f"Count the extra cubes on the taller tower: {abs(a - b)}."],
                                [f"Draw 2 rows of squares: {a} and {b}, lined up.", "Match the squares in pairs.", f"Ring the squares with no partner: {abs(a - b)}."],
                                f"“The matching cubes are the same. The extra cubes are the difference: {abs(a - b)} more.”", [CMP(a, b, la, lb)])
ROW = lambda n, what, unit, pg: SUP([f"Put 1 cube on each {what} symbol.", f"Lift the cubes and count them: {n}.", f"1 cube = 1 {unit}, so {n} {unit}."],
                                     [f"Draw the {what} row again, one dot for each symbol.", f"Count the dots: {n}."],
                                     f"“1 symbol is 1 {unit}. {n} symbols, so {n} {unit}.”", [pg, CT(n)])
ADDR = lambda parts, unit, pg: SUP([f"Make a cube tower for each row: {', '.join(map(str, parts))}.", "Snap the towers together.", f"Count all the cubes: {sum(parts)}."],
                                    ["Draw a part-whole model.", f"Write each row in a part: {', '.join(map(str, parts))}.", f"Add the parts: the whole is {sum(parts)}."],
                                    f"“Altogether means every row. The parts make the whole: {sum(parts)}.”", [PT(parts), pg])
add_support(L, {
    "prereq": [
        SUP(["Give 7 counters in a line.", "Touch and move each one as you count: 7."], ["Draw 7 circles in a row.", "Tick each one as you count."],
            "“Move each counter once. The last number is how many: 7.”", [CT(7)]),
        SUP(["Build a tower of 9 cubes and a tower of 6 cubes.", "Stand them side by side.", "The taller tower is the bigger number: 9."],
            ["Mark 6 and 9 on a number line.", "9 is further along: 9 is bigger."], "“9 comes after 6, so 9 is bigger.”",
            [{"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}, {"k": "compare", "a": 9, "b": 6}]),
        SUP(["Show 9 counters.", "Take away 6 counters.", "Count what is left: 3."], ["Draw a number line from 6 to 9.", "Jump 1 at a time: 7, 8, 9.", "3 jumps, so 9 − 6 = 3."],
            "“Take 6 away from 9. 3 are left.”", [{"k": "numberline", "from": 0, "to": 10, "marks": [6, 9], "jumps": [[6, 7, "1"], [7, 8, "1"], [8, 9, "1"]]}, CT(9)]),
    ],
    "ido": [ROW(7, "cheese", "children", P_SAND), TOW(7, 5, "cheese", "egg")],
    "wedo": [
        SUP(["Make a cube tower for each row: 7, 5, 3, 0.", "Stand the towers side by side.", "The tallest tower is cheese."],
            ["Point to the end of each row.", "The row that goes furthest is the most: cheese."], "“The longest row has the most symbols, so it is the most popular.”", [P_SAND]),
        SUP(["Put a cube on each tuna symbol.", "There are none: 0 cubes."], ["Point to the empty tuna row.", "No symbols: write 0."],
            "“No symbols means 0 children chose tuna.”", [P_SAND, CT(0)]),
        ADDR([5, 3], "children", P_SAND),
        ADDR([5, 2, 0], "insects", P_BUG),
    ],
    "youdo": [
        ROW(6, "yellow", "children", P_COL),
        SUP(["Make a cube tower for each color: 6, 1, 2, 5.", "Find the shortest tower: green."], ["Point to the end of each row.", "The shortest row is the least: green."],
            "“The shortest row has the fewest symbols, so it is the least popular.”", [P_COL]),
        ROW(2, "blue", "children", P_COL),
        TOW(5, 2, "purple", "blue"),
        SUP(["Make a cube tower for each color.", "Hold a tower of 4 next to each one.", "Taller than 4: yellow (6) and purple (5)."],
            ["Draw a line after the 4th symbol in every row.", "Rows that go past the line are more than 4."], "“More than 4 means 5 or more. Check every row.”", [P_COL, CT(4)]),
        TOW(6, 1, "yellow", "green"),
        ADDR([6, 1, 2, 5], "children", P_COL),
        ADDR([6, 5], "children", P_COL),
    ],
    "exit": [
        SUP(["Make a cube tower for each lunch: 3, 6, 2.", "The tallest tower is rice."], ["Point to the end of each row.", "The longest row is rice."],
            "“The longest row is the most.”", [P_LUN]),
        TOW(6, 3, "rice", "fish"),
    ],
})
L["warm4_guides"] = [
    gd(intro="In this box we subtract 6 from 15.", steps=["Start at 15.", "Count back 5 to 10.", "Count back 1 more to 9."],
       point="15 − 6: count back 5 to reach 10, then 1 more, because 6 is 5 and 1.", ell="Frame: “15 take away 6 is 9.”",
       tier2="Use 15 counters on 2 ten frames; take away 6.", watch="Writing 21 (added). Response: “Minus means take away.”",
       tools=[{"k": "numberline", "from": 5, "to": 15, "marks": [15, 9], "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}],
       support=SUP(["Put 15 counters on 2 ten frames.", "Take away 5 from the second frame.", "Take 1 from the full frame: 9 left."],
                   ["Draw a number line from 5 to 15.", "Jump back 5 to 10, then 1 to 9."], "“Take 5 to get to 10. Take 1 more. 9 is left.”",
                   [{"k": "tenframe", "count": 10, "count2": 5}])),
    gd(intro="In this box we find the heavier one.", steps=["Look at the scale.", "The lower side is heavier.", "Circle book."],
       point="The heavier side pushes the scale down, so the lower side is heavier.", ell="Frame: “The book is heavier than the pencil.”",
       tier2="Hold a book and a pencil, one in each hand.", watch="Circling the higher side. Response: “Which side goes down?”",
       tools=[dict(SC(["teddy"], ["leaf"]), label="Balance: the heavier side goes down")],
       support=SUP(["Hold a book in one hand, a pencil in the other.", "Put them on a balance scale.", "The book side goes down."],
                   ["Point to the low side of the picture.", "Low side = heavier."], "“The heavier one makes its side go down.”", [dict(SC(["teddy"], ["leaf"]), label="Balance: heavier and lighter")])),
    gd(intro="In this box we write a number from tens and ones.", steps=["4 tens is 40.", "3 ones is 3.", "Write 43."],
       point="The tens digit tells how many tens and the ones digit tells how many ones, so 4 tens and 3 ones is 43.",
       ell="Frame: “4 tens and 3 ones is 43.”", tier2="Build 4 rods and 3 cubes.", watch="Writing 34. Response: “Tens digit first.”",
       tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 43}],
       support=SUP(["Build 4 ten rods and 3 cubes.", "Count the rods in 10s: 10, 20, 30, 40.", "Count on the cubes: 41, 42, 43."],
                   ["Draw 4 lines (tens) and 3 dots (ones).", "Count: 40, then 41, 42, 43."], "“4 tens is 40. 3 more ones make 43.”",
                   [{"k": "bundles", "tens": 4, "ones": 3}])),
    gd(intro="In this box we add 3 numbers.", steps=["Find 2 numbers that make 10: 3 + 7.", "10 + 5 = 15."],
       point="We can add in any order, so we make 10 first: 3 + 7 = 10, then 10 + 5 = 15.", ell="Frame: “3 and 7 make 10. 10 and 5 make 15.”",
       tier2="Use 3, 5 and 7 cubes in 3 colors.", watch="Adding only 2 numbers (8). Response: “Add all 3 numbers.”",
       tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5, 7], "answer": 15}],
       support=SUP(["Make towers of 3, 5 and 7 cubes.", "Snap 3 and 7: a ten.", "Add the 5: 15."], ["Draw a part-whole model with 3 parts.", "Ring 3 and 7: 10.", "10 + 5 = 15."],
                   "“Make 10 first. Then add the rest.”", [{"k": "tenframe", "count": 10, "count2": 5}])),
]

finish(L)

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "numberline", "from": 5, "to": 15, "marks": [15, 9], "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}, {"k": "tenframe", "count": 10, "count2": 5}, {"k": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}],
        [{"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Balance: the heavier side goes down"}, {"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Balance: heavier and lighter"}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [3, 5, 7], "answer": 15}, {"k": "tenframe", "count": 10, "count2": 5}, {"k": "partwhole", "whole": "?", "parts": [3, 5, 7], "answer": 15}],
    ],
    "prereq": [
        [{"k": "counters", "n": 7, "rows": 5}, {"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "scatter"}],
        [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "compare", "a": 9, "b": 6}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}],
        [{"k": "counters", "n": 9, "rows": 5}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "6", "value": 6}], "diff": "?", "answer": 3}],
    ],
    "ido": [
        [{"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["cheese", "egg", "chicken", "tuna"], "counts": [7, 5, 3, 0]}, {"k": "barchart", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "cheese", "value": 7}, {"label": "egg", "value": 5}], "diff": "?", "answer": 2}, {"k": "compare", "a": 7, "b": 5}],
    ],
    "wedo": [
        [{"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["cheese", "egg", "chicken", "tuna"], "counts": [7, 5, 3, 0]}, {"k": "barchart", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["cheese", "egg", "chicken", "tuna"], "counts": [7, 5, 3, 0]}, {"k": "barchart", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "tally", "cats": ["cheese", "egg", "chicken", "tuna"], "counts": [7, 5, 3, 0]}, {"k": "barchart", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["butterfly", "ladybug", "ant"], "vals": [5, 2, 0], "key": 1, "unit": "insects", "icon": "circle"}, {"k": "tally", "cats": ["butterfly", "ladybug", "ant"], "counts": [5, 2, 0]}, {"k": "barchart", "cats": ["butterfly", "ladybug", "ant"], "vals": [5, 2, 0], "step": 1}],
    ],
    "youdo": [
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "purple", "value": 5}, {"label": "blue", "value": 2}], "diff": "?", "answer": 3}, {"k": "compare", "a": 5, "b": 2}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "yellow", "value": 6}, {"label": "green", "value": 1}], "diff": "?", "answer": 5}, {"k": "compare", "a": 6, "b": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "tally", "cats": ["yellow", "green", "blue", "purple"], "counts": [6, 1, 2, 5]}, {"k": "barchart", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "step": 1}],
    ],
    "exit": [
        [{"k": "pictogram", "mode": "picture", "cats": ["fish", "rice", "salad"], "vals": [3, 6, 2], "key": 1, "unit": "teachers", "icon": "circle"}, {"k": "tally", "cats": ["fish", "rice", "salad"], "counts": [3, 6, 2]}, {"k": "barchart", "cats": ["fish", "rice", "salad"], "vals": [3, 6, 2], "step": 1}],
        [{"k": "pictogram", "mode": "picture", "cats": ["fish", "rice", "salad"], "vals": [3, 6, 2], "key": 1, "unit": "teachers", "icon": "circle"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "rice", "value": 6}, {"label": "fish", "value": 3}], "diff": "?", "answer": 3}, {"k": "compare", "a": 6, "b": 3}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 5, "to": 15, "marks": [15, 9], "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}),
        ({"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Balance: heavier and lighter"}, {"k": "scale", "mode": "balance", "left": ["teddy"], "right": ["leaf"], "label": "Balance: the heavier side goes down"}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}),
        ({"k": "cube", "towers": [3, 5, 7]}, {"k": "partwhole", "whole": "?", "parts": [3, 5, 7], "answer": 15}),
    ],
    "prereq": [
        ({"k": "counters", "n": 7, "rows": 5}, {"k": "tenframe", "count": 7}),
        ({"k": "cube", "towers": [9, 6]}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9]}),
        ({"k": "counters", "n": 9, "rows": 5}, {"k": "numberline", "from": 0, "to": 10, "marks": [6, 9], "jumps": [[6, 7, "1"], [7, 8, "1"], [8, 9, "1"]]}),
    ],
    "ido": [
        ({"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "dotcards", "n": 7, "layout": "scatter"}),
        ({"k": "cube", "towers": [7, 5]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "cheese", "value": 7}, {"label": "egg", "value": 5}], "diff": "?", "answer": 2}),
    ],
    "wedo": [
        ({"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "counters", "n": 7, "rows": 5}),
        ({"k": "pictogram", "mode": "picture", "cats": ["cheese", "egg", "chicken", "tuna"], "vals": [7, 5, 3, 0], "key": 1, "unit": "children", "icon": "square"}, {"k": "counters", "n": 0, "rows": 5}),
        ({"k": "cube", "towers": [5, 3]}, {"k": "partwhole", "whole": "?", "parts": [5, 3]}),
        ({"k": "cube", "towers": [5, 2, 0]}, {"k": "partwhole", "whole": "?", "parts": [5, 2, 0]}),
    ],
    "youdo": [
        ({"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "dotcards", "n": 6, "layout": "scatter"}),
        ({"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "counters", "n": 1, "rows": 5}),
        ({"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "dotcards", "n": 2, "layout": "scatter"}),
        ({"k": "cube", "towers": [5, 2]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "purple", "value": 5}, {"label": "blue", "value": 2}], "diff": "?", "answer": 3}),
        ({"k": "pictogram", "mode": "picture", "cats": ["yellow", "green", "blue", "purple"], "vals": [6, 1, 2, 5], "key": 1, "unit": "children", "icon": "circle"}, {"k": "counters", "n": 4, "rows": 5}),
        ({"k": "cube", "towers": [6, 1]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "yellow", "value": 6}, {"label": "green", "value": 1}], "diff": "?", "answer": 5}),
        ({"k": "cube", "towers": [6, 1, 2, 5]}, {"k": "partwhole", "whole": "?", "parts": [6, 1, 2, 5]}),
        ({"k": "cube", "towers": [6, 5]}, {"k": "partwhole", "whole": "?", "parts": [6, 5]}),
    ],
    "exit": [
        ({"k": "pictogram", "mode": "picture", "cats": ["fish", "rice", "salad"], "vals": [3, 6, 2], "key": 1, "unit": "teachers", "icon": "circle"}, {"k": "counters", "n": 6, "rows": 5}),
        ({"k": "cube", "towers": [6, 3]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "rice", "value": 6}, {"label": "fish", "value": 3}], "diff": "?", "answer": 3}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 6 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 5, 'to': 15, 'marks': [15, 9], 'jumps': [[15, 10, '−5'], [10, 9, '−1']]}),
        dict(mode='tap', card='word', prompt='Point to the heavier one.', choices=['book', 'pencil'], answer='book', correct_when='Points to or taps book: book', tool={'k': 'scale', 'mode': 'balance', 'left': ['teddy'], 'right': ['leaf'], 'label': 'Balance: the heavier side goes down'}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[42, 43, 44], answer=43, correct_when='Shows 43 (the number cards): 43', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 43}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 5 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [3, 5, 7], 'answer': 15}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'counters', 'n': 7, 'rows': 5}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[9, 6], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 6 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'counters', 'n': 9, 'rows': 5}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose cheese on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cheese', 'egg', 'chicken', 'tuna'], 'vals': [7, 5, 3, 0], 'key': 1, 'unit': 'children', 'icon': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 after the steps: 7 − 5 = 2 more', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cheese', 'egg', 'chicken', 'tuna'], 'vals': [7, 5, 3, 0], 'key': 1, 'unit': 'children', 'icon': 'square'}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cheese', 'egg', 'chicken', 'tuna'], answer='cheese', correct_when='Points to or taps cheese: cheese (the longest row)', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cheese', 'egg', 'chicken', 'tuna'], 'vals': [7, 5, 3, 0], 'key': 1, 'unit': 'children', 'icon': 'square'}),
        dict(mode='hold_up', card='number', prompt='Show how many children chose tuna with your number cards.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): 0 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cheese', 'egg', 'chicken', 'tuna'], 'vals': [7, 5, 3, 0], 'key': 1, 'unit': 'children', 'icon': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose egg or chicken on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: 5 + 3 = 8 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['cheese', 'egg', 'chicken', 'tuna'], 'vals': [7, 5, 3, 0], 'key': 1, 'unit': 'children', 'icon': 'square'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many insects they saw on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 after the steps: 5 + 2 + 0 = 7 insects', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['butterfly', 'ladybug', 'ant'], 'vals': [5, 2, 0], 'key': 1, 'unit': 'insects', 'icon': 'circle'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose yellow on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['yellow', 'green', 'blue', 'purple'], answer='green', correct_when='Points to or taps green: green', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose blue on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 after the steps: 5 − 2 = 3 more', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='tap', card='word', prompt='Point to all the colors chosen by more than 4 children.', choices=['yellow', 'green', 'blue', 'purple'], answers=['yellow', 'purple'], correct_when='Points to yellow and purple', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tariq right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 − 1 = 5 more.', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 after the steps: 6 + 1 + 2 + 5 = 14 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 after the steps: 6 + 5 = 11 children', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['yellow', 'green', 'blue', 'purple'], 'vals': [6, 1, 2, 5], 'key': 1, 'unit': 'children', 'icon': 'circle'}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['fish', 'rice', 'salad'], answer='rice', correct_when='Points to or taps rice: rice', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['fish', 'rice', 'salad'], 'vals': [3, 6, 2], 'key': 1, 'unit': 'teachers', 'icon': 'circle'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 after the steps: 6 − 3 = 3 more', tool={'k': 'pictogram', 'mode': 'picture', 'cats': ['fish', 'rice', 'salad'], 'vals': [3, 6, 2], 'key': 1, 'unit': 'teachers', 'icon': 'circle'}),
    ],
})
