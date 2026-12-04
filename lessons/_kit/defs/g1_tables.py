"""Grade 1 · Tables.
Sources: WRM Y2 Summer Block 3 (Statistics) Step 2 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: animals to count into a table, a tally chart turned
into totals, two-column tables to read across the row, big and uncluttered for SPED / ELL Grade 1 students. Assessment format
added (CCSS Measurement and Data test Q8, 1.MD.C.4): count a picture set of shapes into a table, then which is more,
how many in all, how many more. Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, wq, Wm, calc, choices, tally, dtable, mixed,
                        objs, pie, HALF)

SPORT = dtable(["Sport", "Children"], [["football", 16], ["tennis", 8], ["running", 3]], widths=[190, 160])
FRUIT = dtable(["Fruit", "Children"], [["apple", 7], ["banana", 4], ["orange", 9], ["grapes", 5]], widths=[190, 160])
PET = dtable(["Pet", "Children"], [["cat", 5], ["dog", 12], ["fish", 7]], widths=[190, 160])
WX = dtable(["Weather", "Tally", "Total"], [["sun", ("t", 9), None], ["rain", ("t", 8), None], ["cloud", ("t", 14), None]], widths=[150, 200, 110])

WARM4 = [
    calc("9 + 5 =", "14", "Addition", "fluency"),
    Wm(wq("Count the tally marks.", tally(7)) + big("{B}"), "7", "Count the tally marks.", "Data", "last week"),
    Wm(wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=48)) + yes_no(), "yes", "Is 1 half shaded?", "Fractions", "last month"),
    calc("50 − 20 =", "30", "Subtract tens", "last term"),
]

L = dict(
    id="G1_Tables", warm_h=30, check_h=46,
    tools=["datatable", "tally", "counters", "objects", "cube", "barmodel"],
    grade="Grade 1",
    title="Tables",
    ican="I can read a table. I can fill in a table.",
    ccss="1.MD.C.4",
    wrm="WRM Year 2 · Summer Block 3 · Step 2",
    prereq=[
        dict(q=wq("Count the tally marks.", tally(12)) + fr("{S}"), a="12", slide="Count the tally marks."),
        dict(q=big("14 − 8 = {B}"), a="6", slide="14 − 8 = ___", calc=True),
        dict(q=wq("Circle the bigger number.") + choices(["16", "8"]), a="16", slide="Which is bigger: 16 or 8?"),
    ],
    intro=dict(
        vocab=[("table", "rows and columns that show data"), ("row", "goes across"), ("total", "how many altogether")],
        svg=dtable(["Animal", "Total"], [["cow", 2], ["sheep", 6]], widths=[190, 150]),
        rule="Put your finger on the word. Slide across the row to its number. Biggest number: most. Smallest number: least.",
        stem="The table shows ___. There are ___ (cows).",
    ),
    ido=[
        dict(prompt="Count the animals. Complete the table.", wide=True,
             svg=svg.stack(mixed([("cow", 2), ("sheep", 6), ("bird", 3)], per=6, s=56, seed=5), dtable(["Animal", "Total"], [["cow", None], ["sheep", None], ["bird", None]], widths=[190, 150]), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="",
             a="cow 2, sheep 6, bird 3", notes="Count ONE animal at a time; cross each one off. Write the number in its row."),
        dict(prompt="Count the tally marks. Write the totals.", svg=WX, a="sun 9, rain 8, cloud 14",
             notes="SAY: “The gate is 5.” sun: 5, 6, 7, 8, 9. cloud: 5, 10, 11, 12, 13, 14. Write each total."),
    ],
    wedo=[
        dict(prompt="Find how many children chose tennis.", svg=SPORT, work=big("{B} children"), a="8 children",
             notes="Finger on “tennis”. Slide across the row: 8."),
        dict(prompt="Which sport is the most popular? Circle.", svg=SPORT, work=choices(["football", "tennis", "running"]), a="football (16 is the biggest)",
             notes="ASK: “Which number is biggest?” (16.) “So football is most popular.”"),
        dict(prompt="Find how many more chose football than tennis.", svg=SPORT, work=big("{B} more"), a="16 − 8 = 8 more",
             notes="SAY: “How many more: find the difference.” 16 − 8 = 8. Not 16 + 8."),
        dict(prompt="Count the shapes. Complete the table.", wide=True, svg=svg.stack(mixed([("square", 7), ("triangle", 5), ("circle", 6)], per=9, s=42, seed=4), dtable(["Shape", "Total"], [["square", None], ["triangle", None], ["circle", None]], widths=[190, 150]), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="",
             a="square 7, triangle 5, circle 6", notes="Assessment format: count each shape, cross it off, write the number in its row."),
    ],
    youdo=[
        dict(stars=1, prompt="Find how many children chose banana.", svg=FRUIT, work=big("{B}"), a="4"),
        dict(stars=1, prompt="Which fruit is the most popular? Circle.", svg=FRUIT, work=choices(["apple", "banana", "orange", "grapes"]), a="orange (9)"),
        dict(stars=1, prompt="Count the pictures. Complete the table.", wide=True, svg=svg.stack(mixed([("star", 4), ("circle", 6)], per=10, s=42, seed=9), dtable(["Shape", "Total"], [["star", None], ["circle", None]], widths=[190, 150]), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="", a="star 4, circle 6"),
        dict(stars=2, prompt="Which fruit is the least popular? Circle.", svg=FRUIT, work=choices(["apple", "banana", "orange", "grapes"]), a="banana (4)"),
        dict(stars=2, prompt="Find how many more chose orange than banana.", svg=FRUIT, work=big("{B} more"), a="9 − 4 = 5 more"),
        dict(stars=2, prompt="Count the tally marks. Write the totals.",
             svg=dtable(["Color", "Tally", "Total"], [["red", ("t", 6), None], ["blue", ("t", 11), None], ["green", ("t", 3), None]], widths=[150, 200, 110]),
             a="red 6, blue 11, green 3"),
        dict(stars=3, prompt="Find how many children there are in all. Write the number.", svg=FRUIT, work=True, a="7 + 4 + 9 + 5 = 25 children"),
        dict(stars=3, prompt="Tiny says: “To find how many more, I add.” Is Tiny right? Explain why.", svg=FRUIT,
             work=yes_no() + fr("9 − 4 = {S}"), a="No. How many more is the difference: subtract. 9 − 4 = 5."),
    ],
    exit=[
        dict(wide=True, prompt="Find how many more chose chocolate than vanilla.", svg=dtable(["Flavor", "Children"], [["chocolate", 13], ["vanilla", 7]], widths=[190, 160]),
             work=big("{B} more"), a="13 − 7 = 6 more"),
        dict(wide=True, prompt="Which pet is the most popular? Circle.", svg=PET, work=choices(["cat", "dog", "fish"]), a="dog (12 is the biggest)"),
    ],
)
L["student_intro"] = "In this lesson we will read and fill in tables. We read across the row to find the number."
finish_warm(L, WARM4, "Make 10 first with a ten frame; count the gate in 5s; fold a paper circle; count back in tens on a number line.")

# ---------- Guide D (Y2 Sum B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 2 · Tables"
L["guide_url"] = "https://drive.google.com/file/d/1f9ccDtyoQiiMbmMorxc3zapbvg83MCZ9/view"
L["guide"] = guide(
    one="A table pairs each thing (left column) with its number (right column), so we read across the row: “The table shows ___. There are ___ (cows).”",
    dnm="finger on the word, slide straight across the row to its number. Most is the biggest number, least the smallest. How many more is the difference: subtract, never add.",
    model="The two-column table itself: finger on the word, slide across, read the number.",
    avoid="Calling a table a tally chart (a table shows numbers). Block diagrams and pictograms (later lessons).",
    strands=["addition (fluency)", "data (last week)", "fractions (last month)", "subtract tens (last term)"],
    checks=["2 gates and 2 marks: 12.", "14 − 8 = 6.", "16 is bigger than 8."],
    gate="the tally to total link needs tallies: if gates are not secure, count gates in 5s first (instructional assistant pre-teach).",
    vocab=[("table", "rows and columns that show data"), ("row", "goes across"), ("total", "how many altogether")],
    words=["“What does the table show? What does each column mean?”", "“Point to cow. Now slide your finger across: how many?”",
           "“Which number is biggest? So which is most popular?”", "“How many more: is that add, or find the difference?”"],
    routine="Point to the word, slide across the row, read the number, say the sentence.",
    route=["Count animals and write each number in its row (build a table).", "Turn tallies into totals: gates in 5s, then ones.",
           "Read a row: tennis 8.", "Most and least: biggest and smallest number.", "How many more: subtract (16 − 8)."],
    ido_watch=["<b>Writes the number in the wrong row:</b> “Finger on the word, slide straight across.”",
               "<b>Miscounts the tally (cloud 14):</b> “Gates in 5s: 5, 10, then 11, 12, 13, 14.”"],
    talk="Partner A points to the word. Partner B slides across and says the number in a full sentence. Swap.",
    wedo_watch=["<b>Adds for how many more (24):</b> “More is the difference. Subtract: 16 − 8.”",
                "<b>Picks the first row as most:</b> “Which NUMBER is biggest?”"],
    stuck="Cover the other rows with a card; ask about one row at a time. Use a 2-row table first.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and a card to cover rows on the tables. Read each question aloud.",
    skip="Protect: read a row, most and least. Leave the ★★★ problems (total of all rows, explain Tiny) until reading rows is secure.",
    exits=["Chocolate 13, vanilla 7: 6 more. Knows more is the difference.", "Dog is most popular (12): compares the numbers."],
    show="Show the sport table. “Which sport is most popular? How do you know?” (football, 16 is the biggest number.)",
    stems="“The table shows ___.” “There are ___ (cows).” “___ is most popular. It has the biggest number.” “To find how many more, I subtract.”",
    support="A card to cover rows, cubes to build towers for each row, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: table, row, total.",
                      point="Each row of a table pairs a thing with its number, so reading straight across the row gives the right number.",
                      ell="Pre-teach 3 words: table (point to it), row (sweep a hand across), total (the number). Frame: “There are ___ cows.”",
                      student="“The table shows animals. There are 2 cows.” Rehearse: choral, partner, on your own.",
                      tier2="Finger on the word, slide across. Cover the other rows with a card.",
                      watch="Students who read down the wrong column. Response: “Slide ACROSS the row.”")

CMP = lambda a, b, la, lb: {"k": "barmodel", "mode": "compare", "bars": [{"label": la, "value": a}, {"label": lb, "value": b}], "diff": "?", "answer": a - b}
CT = lambda n: {"k": "counters", "n": n}
attach(L, {
    "prereq": [
        N("In this problem we count tally marks.", "2 gates are 10; 2 more make 12.", ["Gates: 5, 10.", "Count on: 11, 12."], "Frame: “5, 10, 11, 12.”",
          "Lay cubes on the marks.", "Counting each mark and losing count. Response: “Gates in 5s.”", tools=[{"k": "tally", "n": 12, "hide": True}, CT(12)],
          stuck="Gate: if gates are not secure, run the instructional assistant pre-teach (count in 5s)."),
        N("In this problem we subtract 8 from 14.", "14 − 8: take 4 to get to 10, then 4 more: 6.", ["14 − 4 = 10.", "10 − 4 = 6."],
          "Frame: “14 take away 8 is 6.”", "Use 2 ten frames.", "Writing 22 (adds). Response: “The sign is minus.”", tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}]),
        N("In this problem we find the bigger number.", "16 has 1 ten and 6 ones; 8 has no tens, so 16 is bigger.", ["Look at the tens.", "16 has a ten.", "Circle 16."],
          "Frame: “16 is bigger than 8.”", "Build both with cubes.", "Circling 8 (8 looks bigger than 6). Response: “Look at the tens first.”", tools=[{"k": "compare", "a": 16, "b": 8}]),
    ],
    "ido": [
        N("In this problem we count animals into a table.", "Each row pairs an animal with how many there are: cow 2, sheep 6, bird 3.",
          ["Count the cows; cross each off: 2.", "Write 2 in the cow row.", "Do the sheep, then the birds."],
          "Point to the animal word, then its row.", "Use animal counters; sort them first.", "Writing a number in the wrong row. Response: “Finger on the word, slide across.”",
          say="“What does the table show us?”", student="“The table shows animals. There are 2 cows.”", tools=[{"k": "datatable", "cols": ["Total"], "rows": ["cow", "sheep", "bird"], "data": [[""], [""], [""]], "corner": "Animal"}, {"k": "objects", "items": [{"kind": "ball", "n": 2}, {"kind": "cube", "n": 6}]}]),
        N("In this problem we turn tally marks into totals.", "Each gate is 5, so we count gates in 5s and then the ones.",
          ["sun: 5, 6, 7, 8, 9.", "rain: 5, 6, 7, 8.", "cloud: 5, 10, 11, 12, 13, 14.", "Write each total."],
          "Frame: “The tally shows ___.”", "Lay cubes on the marks.", "Counting the gate as 1. Response: “The gate is 5.”",
          say="“One gate is 5. Count in 5s, then the extra marks.”", tools=[{"k": "tally", "cats": ["sun", "rain", "cloud"], "counts": [9, 8, 14], "hide": True}, CT(14)]),
    ],
    "wedo": [
        N("In this problem we read one row.", "Tennis is paired with 8 in its row.", ["Finger on tennis.", "Slide across: 8.", "Write 8."],
          "Partner A points; partner B reads.", "Cover the other rows.", "Writing 16 (the first row). Response: “Finger on tennis.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, CT(8)]),
        N("In this problem we find the most popular sport.", "The biggest number (16) means the most children chose football.",
          ["Read each number: 16, 8, 3.", "Biggest: 16.", "Circle football."], "Frame: “Football is most popular. It has the biggest number.”",
          "Build cube towers 16, 8, 3.", "Circling running (last row). Response: “Which number is biggest?”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, {"k": "compare", "a": 16, "b": 8}]),
        N("In this problem we find how many more chose football than tennis.", "How many more is the difference between the numbers: 16 − 8 = 8.",
          ["Read football: 16.", "Read tennis: 8.", "Subtract: 16 − 8 = 8."], "Frame: “8 more chose football.”",
          "Two cube towers side by side; count the extra.", "Adding (24). Response: “More is the difference. Subtract.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, CMP(16, 8, "football", "tennis")]),
        N("In this problem we count shapes into a table.", "Count one shape at a time; each total goes in its row.",
          ["Count the squares: 7.", "Count the triangles: 5.", "Count the circles: 6.", "Write each number."],
          "Partner A crosses off, partner B writes.", "Sort paper shapes into piles first.", "Missing a shape. Response: “Cross each one off.”",
          tools=[{"k": "datatable", "cols": ["Total"], "rows": ["square", "triangle", "circle"], "data": [[""], [""], [""]], "corner": "Shape"}, {"k": "objects", "items": [{"kind": "cube", "n": 7}, {"kind": "ball", "n": 6}]}]),
    ],
    "youdo": [
        N("In this problem we read the banana row.", "Banana is paired with 4.", ["Finger on banana.", "Slide across: 4."], "Frame: “4 children chose banana.”",
          "Cover the other rows.", "Writing 7 (first row). Response: “Finger on banana.”", tell="“Slide straight across the row.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, CT(4)]),
        N("In this problem we find the most popular fruit.", "9 is the biggest number, so orange is most popular.", ["Read 7, 4, 9, 5.", "Biggest: 9.", "Circle orange."],
          "Frame: “Orange is most popular.”", "Build cube towers.", "Circling apple (first). Response: “Biggest number?”", tell="“Most popular: the biggest number.”",
          tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "compare", "a": 9, "b": 7}]),
        N("In this problem we count pictures into a table.", "Count each kind once: 4 stars, 6 circles.", ["Count the stars: 4.", "Count the circles: 6.", "Write each number."],
          "Frame: “There are ___ stars.”", "Cross off each picture.", "Counting a picture twice. Response: “Cross it off.”", tell="“Cross off each picture as you count.”", tools=[{"k": "datatable", "cols": ["Total"], "rows": ["star", "circle"], "data": [[""], [""]], "corner": "Shape"}, CT(10)]),
        N("In this problem we find the least popular fruit.", "★★ 4 is the smallest number, so banana is least popular.", ["Read the numbers.", "Smallest: 4.", "Circle banana."],
          "Frame: “Banana is least popular.”", "Cube towers: the shortest.", "Circling orange (most). Response: “Least: the smallest number.”",
          tell="“Least: the smallest number.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "compare", "a": 4, "b": 5}]),
        N("In this problem we find how many more chose orange than banana.", "★★ The difference: 9 − 4 = 5.", ["Orange: 9.", "Banana: 4.", "9 − 4 = 5."],
          "Frame: “5 more chose orange.”", "Two cube towers; count the extra.", "Adding (13). Response: “How many more: subtract.”",
          tell="“How many more: subtract.”", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, CMP(9, 4, "orange", "banana")]),
        N("In this problem we turn tally marks into totals.", "★★ Gates in 5s, then the ones: 6, 11, 3.", ["red: 5, 6.", "blue: 5, 10, 11.", "green: 1, 2, 3."],
          "Frame: “The tally shows ___.”", "Lay cubes on the marks.", "blue as 7 (gates counted as 1). Response: “Each gate is 5.”",
          tell="“Each gate is 5.”", tools=[{"k": "tally", "cats": ["red", "blue", "green"], "counts": [6, 11, 3], "hide": True}, CT(11)]),
        N("In this problem we find the total of all the rows.", "★★★ All the children: 7 + 4 + 9 + 5 = 25.",
          ["Add 2 rows: 7 + 4 = 11.", "Add the next: 11 + 9 = 20.", "Add the last: 20 + 5 = 25."], "Frame: “There are 25 children in all.”",
          "Use a number track; jump each number.", "Adding only 2 rows. Response: “In all: every row.”", tell="“Add every row. Find 10 first.”",
          reveals="Totals a table in steps. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 9, 5], "answer": 25}]),
        N("In this problem we check Tiny's idea.", "★★★ How many more is the difference, so we subtract, not add.",
          ["Read orange 9 and banana 4.", "How many more: 9 − 4 = 5.", "Circle no."], "Frame: “Tiny is wrong. To find how many more, I subtract.”",
          "Two cube towers; point to the extra.", "Agreeing with Tiny. Response: “Is the extra part the whole?”", tell="“How many more is the gap.”",
          reveals="Explains why we subtract. Skip if overloaded.", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, CMP(9, 4, "orange", "banana")]),
    ],
    "exit": [
        N("In this problem we find how many more chose chocolate.", "The difference: 13 − 7 = 6.", ["Chocolate 13.", "Vanilla 7.", "13 − 7 = 6."],
          "Read the question aloud.", "Read aloud. Allow cubes.", "Writing 20 (adds). Note it; do not correct during the exit ticket.",
          reveals="More is the difference.", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["chocolate", "vanilla"], "data": [[13], [7]], "corner": "Flavor"}, CMP(13, 7, "chocolate", "vanilla")]),
        N("In this problem we find the most popular pet.", "12 is the biggest: dog.", ["Read 5, 12, 7.", "Circle dog."],
          "Read the question aloud.", "Read aloud.", "Circling the first row without reading. Note it for tomorrow.", reveals="Compares numbers in a table.", tools=[{"k": "datatable", "cols": ["Children"], "rows": ["cat", "dog", "fish"], "data": [[5], [12], [7]], "corner": "Pet"}, {"k": "compare", "a": 12, "b": 7}]),
    ],
})
finish(L)


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def DT(corner, rows, vals):
    return {"k": "datatable", "cols": ["Children"], "rows": rows, "data": [[v] for v in vals], "corner": corner}


def BC(cats, vals):
    return {"k": "barchart", "cats": cats, "vals": vals, "step": 2 if max(vals) > 10 else 1, "showValues": True}


SP = (["football", "tennis", "running"], [16, 8, 3])
FR = (["apple", "banana", "orange", "grapes"], [7, 4, 9, 5])


def _row(corner, rows, vals, want):
    v = vals[rows.index(want)]
    return _s([f"Build a cube tower for each row: {', '.join(f'{r} {n}' for r, n in zip(rows, vals))}.", f"Put a card under the {want} row.", f"Count the {want} tower: {v}."],
              [f"Put your finger on “{want}”.", f"Slide straight across the row to {v}."],
              f"“Each row pairs a word with its number. {want}: {v}.”", [DT(corner, rows, vals), BC(rows, vals)])


def _most(corner, rows, vals, least=False):
    v = min(vals) if least else max(vals); w = rows[vals.index(v)]
    word = "shortest" if least else "tallest"
    return _s([f"Build a cube tower for each row: {', '.join(str(n) for n in vals)}.", "Stand the towers side by side.", f"The {word} tower is {w}: {v}."],
              ["Draw a bar for each row on squared paper.", f"Circle the {word} bar: {w}."],
              f"“{'Least' if least else 'Most'} popular has the {'smallest' if least else 'biggest'} number, so the {word} tower.”", [DT(corner, rows, vals), BC(rows, vals)])


def _more(corner, rows, vals, a, b):
    va, vb = vals[rows.index(a)], vals[rows.index(b)]
    return _s([f"Build a tower of {va} cubes for {a}.", f"Build a tower of {vb} cubes for {b}.", "Stand them side by side.", f"Count the extra cubes on top: {va - vb}."],
              [f"Draw 2 bars: {a} {va}, {b} {vb}.", f"Shade the gap: {va} − {vb} = {va - vb}."],
              "“How many more is the gap between the towers. We subtract.”",
              [{"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": va}, {"label": b, "value": vb}], "diff": "?", "answer": va - vb}, DT(corner, rows, vals)])


def _countin(kinds, items):
    return _s(["Give paper shapes or picture cards to match the picture.", "Sort them into piles, one pile a kind.", "Count each pile. Write the number in its row."],
              ["Cross off each picture as you count it.", "Make a tally mark for each one, then count the tally."],
              "“Count one kind at a time. Each number goes in its own row.”",
              [{"k": "objects", "items": items}, {"k": "tally", "cats": kinds, "counts": [i["n"] for i in items], "hide": True}])


def _tal(cats, counts):
    return _s([f"Lay cubes on the marks: {', '.join(f'{c} {n}' for c, n in zip(cats, counts))}.", "Snap each gate of 5 cubes into a stick.", "Count the sticks in 5s, then the single cubes."],
              ["Circle each gate of 5.", "Count: 5, 10, then 1 more each mark."],
              "“A gate is 5 marks, so we count gates in 5s.”", [{"k": "tally", "cats": cats, "counts": counts, "hide": True}, {"k": "counters", "n": max(counts)}])


_add("prereq", [
    _s(["Lay 12 cubes on the 12 marks.", "Snap each gate of 5 into a stick.", "Count: 5, 10, 11, 12."], ["Circle each gate.", "Count 5, 10, then 11, 12."], "“A gate is 5 marks.”", [{"k": "tally", "n": 12, "hide": True}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}]),
    _s(["Put 14 counters on 2 ten frames.", "Take away 4: 10 left.", "Take away 4 more: 6."], ["Draw a number line 4 to 14.", "Jump back 4 to 10, then 4 more."], "“8 is 4 and 4. 14 − 4 = 10, 10 − 4 = 6.”",
       [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 4, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}]),
    _s(["Build 16 and 8 as cube towers.", "Stand them side by side.", "The taller tower is 16."], ["Draw 16 and 8 on a number line.", "16 is further along."], "“16 has 1 ten and 6 ones. 8 has no tens, so 16 is bigger.”",
       [{"k": "compare", "a": 16, "b": 8}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 16]}]),
])
_add("ido", [_countin(["cow", "sheep", "bird"], [{"kind": "ball", "n": 2}, {"kind": "cube", "n": 6}, {"kind": "star", "n": 3}]),
             _tal(["sun", "rain", "cloud"], [9, 8, 14])])
_add("wedo", [_row("Sport", *SP, "tennis"), _most("Sport", *SP), _more("Sport", *SP, "football", "tennis"),
              _countin(["square", "triangle", "circle"], [{"kind": "cube", "n": 7}, {"kind": "star", "n": 5}, {"kind": "ball", "n": 6}])])
_add("youdo", [_row("Fruit", *FR, "banana"), _most("Fruit", *FR), _countin(["star", "circle"], [{"kind": "star", "n": 4}, {"kind": "ball", "n": 6}]),
               _most("Fruit", *FR, least=True), _more("Fruit", *FR, "orange", "banana"), _tal(["red", "blue", "green"], [6, 11, 3]),
               _s(["Build cube towers 7, 4, 9 and 5.", "Join 7 and 4: 11. Add 9: 20.", "Add 5: 25 cubes."], ["Draw a part-whole model with 4 parts: 7, 4, 9, 5.", "Add 2 parts at a time. Look for 10."],
                  "“In all means every row together.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 9, 5], "answer": 25}, DT("Fruit", *FR)]),
               _more("Fruit", *FR, "orange", "banana")])
_add("exit", [_more("Flavor", ["chocolate", "vanilla"], [13, 7], "chocolate", "vanilla"), _most("Pet", ["cat", "dog", "fish"], [5, 12, 7])])

L["warm4_guides"] = [
    _gd26(intro="In this box we add 9 and 5.", steps=["9 needs 1 to make 10.", "5 is 1 and 4.", "10 + 4 = 14."], point="Make 10 first: 9 + 1 = 10, then 4 more is 14.",
          ell="Frame: “9 and 5 make ___.”", tier2="2 ten frames with counters.", watch="Writing 13. Response: “5 is 1 and 4. 10 and 4?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}],
          support=_s(["Put 9 counters on a ten frame.", "Add 5: 1 fills it, 4 go on the next frame.", "10 and 4: 14."], ["Draw a number line 8 to 15.", "Jump +1 to 10, then +4."], "“Fill the ten first. 10 and 4 make 14.”",
                     [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 8, "to": 15, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}])),
    _gd26(intro="In this box we count tally marks.", steps=["Find the gate: 5.", "Count on: 6, 7.", "Write 7."], point="A gate is 5 marks, so we start at 5 and count on.",
          ell="Frame: “There are ___ marks.”", tier2="Cubes on the marks.", watch="Writing 6 (gate counted as 4). Response: “Count the gate marks: 5.”",
          tools=[{"k": "tally", "n": 7, "hide": True}],
          support=_s(["Lay 7 cubes on the 7 marks.", "Snap the gate of 5 into a stick.", "Count 5, 6, 7."], ["Circle the gate.", "Count on from 5."], "“The gate is 5. 5, 6, 7.”", [{"k": "tally", "n": 7, "hide": True}, {"k": "tenframe", "count": 7}])),
    _gd26(intro="In this box we check if 1 half is shaded.", steps=["Count the parts: 2.", "Are they equal? Yes.", "1 of 2 equal parts is shaded: yes."], point="A half is 1 of 2 equal parts.",
          ell="Frame: “It has ___ equal parts. ___ is shaded.”", tier2="Fold a paper circle in half.", watch="Saying no because the parts look different. Response: “Fold it. Do they match?”",
          tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
          support=_s(["Fold a paper circle in half.", "Do the 2 parts match? Yes.", "Color 1 part: 1 half."], ["Draw a circle and 1 line through the center.", "Shade 1 of the 2 equal parts."], "“2 equal parts. 1 part is shaded: that is 1 half.”",
                     [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}])),
    _gd26(intro="In this box we take 20 from 50.", steps=["50 is 5 tens. 20 is 2 tens.", "5 tens − 2 tens = 3 tens.", "Write 30."], point="We take away tens like ones: 5 tens − 2 tens = 3 tens.",
          ell="Frame: “5 tens − 2 tens = ___ tens.”", tier2="5 ten rods: take away 2.", watch="Writing 3. Response: “3 tens. What is that worth?”",
          tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}],
          support=_s(["Show 5 ten rods.", "Take away 2 rods.", "Count in tens: 10, 20, 30."], ["Draw a number line 0 to 50 in tens.", "Jump back 10 two times."], "“5 tens take away 2 tens is 3 tens: 30.”",
                     [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "shade": [50, 40, 30]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 8, "to": 15, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}, {"k": "partwhole", "whole": "?", "parts": [9, 5], "answer": 14}],
        [{"k": "tally", "n": 7, "hide": True}, {"k": "tenframe", "count": 7}, {"k": "counters", "n": 7, "rows": 5}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "fractioncircles", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}, {"k": "hundred", "shade": [50, 40, 30]}],
    ],
    "prereq": [
        [{"k": "tally", "n": 12, "hide": True}, {"k": "counters", "n": 12}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 4, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}, {"k": "partwhole", "whole": 14, "parts": [8, "?"], "answer": 6}],
        [{"k": "cube", "towers": [16, 8]}, {"k": "compare", "a": 16, "b": 8}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 16]}],
    ],
    "ido": [
        [{"k": "datatable", "cols": ["Total"], "rows": ["cow", "sheep", "bird"], "data": [[""], [""], [""]], "corner": "Animal"}, {"k": "tally", "cats": ["cow", "sheep", "bird"], "counts": [2, 6, 3], "hide": True}, {"k": "pictogram", "cats": ["cow", "sheep", "bird"], "vals": [2, 6, 3], "key": 1}],
        [{"k": "tally", "cats": ["sun", "rain", "cloud"], "counts": [9, 8, 14], "hide": True}, {"k": "datatable", "cols": ["Total"], "rows": ["cow", "sheep", "bird"], "data": [[""], [""], [""]], "corner": "Animal"}, {"k": "pictogram", "cats": ["sun", "rain", "cloud"], "vals": [9, 8, 14], "key": 1}],
    ],
    "wedo": [
        [{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, {"k": "tally", "cats": ["football", "tennis", "running"], "counts": [16, 8, 3]}, {"k": "pictogram", "cats": ["football", "tennis", "running"], "vals": [16, 8, 3], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, {"k": "tally", "cats": ["football", "tennis", "running"], "counts": [16, 8, 3]}, {"k": "pictogram", "cats": ["football", "tennis", "running"], "vals": [16, 8, 3], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "football", "value": 16}, {"label": "tennis", "value": 8}], "diff": "?", "answer": 8}, {"k": "cube", "towers": [16, 8]}],
        [{"k": "datatable", "cols": ["Total"], "rows": ["square", "triangle", "circle"], "data": [[""], [""], [""]], "corner": "Shape"}, {"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [7, 5, 6], "hide": True}, {"k": "pictogram", "cats": ["square", "triangle", "circle"], "vals": [7, 5, 6], "key": 1}],
    ],
    "youdo": [
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "tally", "cats": ["apple", "banana", "orange", "grapes"], "counts": [7, 4, 9, 5]}, {"k": "pictogram", "cats": ["apple", "banana", "orange", "grapes"], "vals": [7, 4, 9, 5], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "tally", "cats": ["apple", "banana", "orange", "grapes"], "counts": [7, 4, 9, 5]}, {"k": "pictogram", "cats": ["apple", "banana", "orange", "grapes"], "vals": [7, 4, 9, 5], "key": 1}],
        [{"k": "datatable", "cols": ["Total"], "rows": ["star", "circle"], "data": [[""], [""]], "corner": "Shape"}, {"k": "tally", "cats": ["star", "circle"], "counts": [4, 6], "hide": True}, {"k": "pictogram", "cats": ["star", "circle"], "vals": [4, 6], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "tally", "cats": ["apple", "banana", "orange", "grapes"], "counts": [7, 4, 9, 5]}, {"k": "pictogram", "cats": ["apple", "banana", "orange", "grapes"], "vals": [7, 4, 9, 5], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "orange", "value": 9}, {"label": "banana", "value": 4}], "diff": "?", "answer": 5}, {"k": "cube", "towers": [9, 4]}],
        [{"k": "tally", "cats": ["red", "blue", "green"], "counts": [6, 11, 3], "hide": True}, {"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "pictogram", "cats": ["red", "blue", "green"], "vals": [6, 11, 3], "key": 1}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 9, 5], "answer": 25}, {"k": "partwhole", "whole": "?", "parts": [7, 4, 9, 5]}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "orange", "value": 9}, {"label": "banana", "value": 4}], "diff": "?", "answer": 5}, {"k": "cube", "towers": [9, 4]}],
    ],
    "exit": [
        [{"k": "datatable", "cols": ["Children"], "rows": ["chocolate", "vanilla"], "data": [[13], [7]], "corner": "Flavor"}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "chocolate", "value": 13}, {"label": "vanilla", "value": 7}], "diff": "?", "answer": 6}, {"k": "cube", "towers": [13, 7]}],
        [{"k": "datatable", "cols": ["Children"], "rows": ["cat", "dog", "fish"], "data": [[5], [12], [7]], "corner": "Pet"}, {"k": "tally", "cats": ["cat", "dog", "fish"], "counts": [5, 12, 7]}, {"k": "pictogram", "cats": ["cat", "dog", "fish"], "vals": [5, 12, 7], "key": 1}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "numberline", "from": 8, "to": 15, "jumps": [[9, 10, "+1"], [10, 14, "+4"]]}),
        ({"k": "tally", "n": 7, "hide": True}, {"k": "tenframe", "count": 7}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}),
    ],
    "prereq": [
        ({"k": "tally", "n": 12, "hide": True}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}),
        ({"k": "tenframe", "count": 10, "frames": 2, "count2": 4}, {"k": "numberline", "from": 4, "to": 14, "jumps": [[14, 10, "−4"], [10, 6, "−4"]]}),
        ({"k": "cube", "towers": [16, 8]}, {"k": "numberline", "from": 0, "to": 20, "marks": [8, 16]}),
    ],
    "ido": [
        ({"k": "objects", "items": [{"kind": "ball", "n": 2}, {"kind": "cube", "n": 6}, {"kind": "star", "n": 3}]}, {"k": "tally", "cats": ["cow", "sheep", "bird"], "counts": [2, 6, 3], "hide": True}),
        ({"k": "tally", "cats": ["sun", "rain", "cloud"], "counts": [9, 8, 14], "hide": True}, {"k": "counters", "n": 14}),
    ],
    "wedo": [
        ({"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}, {"k": "barchart", "cats": ["football", "tennis", "running"], "vals": [16, 8, 3], "step": 2, "showValues": True}),
        ({"k": "cube", "towers": [16, 8]}, {"k": "datatable", "cols": ["Children"], "rows": ["football", "tennis", "running"], "data": [[16], [8], [3]], "corner": "Sport"}),
        ({"k": "cube", "towers": [16, 8]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "football", "value": 16}, {"label": "tennis", "value": 8}], "diff": "?", "answer": 8}),
        ({"k": "objects", "items": [{"kind": "cube", "n": 7}, {"kind": "star", "n": 5}, {"kind": "ball", "n": 6}]}, {"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [7, 5, 6], "hide": True}),
    ],
    "youdo": [
        ({"k": "cube", "towers": [7, 4, 9, 5]}, {"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}),
        ({"k": "cube", "towers": [9, 7]}, {"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}),
        ({"k": "objects", "items": [{"kind": "star", "n": 4}, {"kind": "ball", "n": 6}]}, {"k": "tally", "cats": ["star", "circle"], "counts": [4, 6], "hide": True}),
        ({"k": "cube", "towers": [4, 5]}, {"k": "datatable", "cols": ["Children"], "rows": ["apple", "banana", "orange", "grapes"], "data": [[7], [4], [9], [5]], "corner": "Fruit"}),
        ({"k": "cube", "towers": [9, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "orange", "value": 9}, {"label": "banana", "value": 4}], "diff": "?", "answer": 5}),
        ({"k": "tally", "cats": ["red", "blue", "green"], "counts": [6, 11, 3], "hide": True}, {"k": "counters", "n": 11}),
        ({"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [7, 4, 9, 5], "answer": 25}, {"k": "partwhole", "whole": "?", "parts": [7, 4, 9, 5]}),
        ({"k": "cube", "towers": [9, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "orange", "value": 9}, {"label": "banana", "value": 4}], "diff": "?", "answer": 5}),
    ],
    "exit": [
        ({"k": "cube", "towers": [13, 7]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "chocolate", "value": 13}, {"label": "vanilla", "value": 7}], "diff": "?", "answer": 6}),
        ({"k": "cube", "towers": [12, 7]}, {"k": "datatable", "cols": ["Children"], "rows": ["cat", "dog", "fish"], "data": [[5], [12], [7]], "corner": "Pet"}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 + 5 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tally', 'n': 7, 'hide': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[29, 30, 31], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tally', 'n': 12, 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 8 on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 8], answer=16, correct_when='Points to or taps 16: 16', tool={'k': 'cube', 'towers': [16, 8]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'cow ___.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'sheep ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'bird ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): cow 2, sheep 6, bird 3', tool={'k': 'tally', 'cats': ['cow', 'sheep', 'bird'], 'counts': [2, 6, 3], 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'sun ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'rain ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'cloud ___.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says it (or points while the adult says it): sun 9, rain 8, cloud 14', tool={'k': 'tally', 'cats': ['sun', 'rain', 'cloud'], 'counts': [9, 8, 14], 'hide': True}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose tennis on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 children', tool={'k': 'tally', 'cats': ['football', 'tennis', 'running'], 'counts': [16, 8, 3]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['football', 'tennis', 'running'], answer='football', correct_when='Points to or taps football: football (16 is the biggest)', tool={'k': 'tally', 'cats': ['football', 'tennis', 'running'], 'counts': [16, 8, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 after the steps: 16 − 8 = 8 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'football', 'value': 16}, {'label': 'tennis', 'value': 8}], 'diff': '?', 'answer': 8}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'square ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'triangle ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'circle ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): square 7, triangle 5, circle 6', tool={'k': 'tally', 'cats': ['square', 'triangle', 'circle'], 'counts': [7, 5, 6], 'hide': True}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many children chose banana on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'tally', 'cats': ['apple', 'banana', 'orange', 'grapes'], 'counts': [7, 4, 9, 5]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['apple', 'banana', 'orange', 'grapes'], answer='orange', correct_when='Points to or taps orange: orange (9)', tool={'k': 'tally', 'cats': ['apple', 'banana', 'orange', 'grapes'], 'counts': [7, 4, 9, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'star ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'circle ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): star 4, circle 6', tool={'k': 'tally', 'cats': ['star', 'circle'], 'counts': [4, 6], 'hide': True}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['apple', 'banana', 'orange', 'grapes'], answer='banana', correct_when='Points to or taps banana: banana (4)', tool={'k': 'tally', 'cats': ['apple', 'banana', 'orange', 'grapes'], 'counts': [7, 4, 9, 5]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 after the steps: 9 − 4 = 5 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'orange', 'value': 9}, {'label': 'banana', 'value': 4}], 'diff': '?', 'answer': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'red ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'blue ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': 'green ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): red 6, blue 11, green 3', tool={'k': 'tally', 'cats': ['red', 'blue', 'green'], 'counts': [6, 11, 3], 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 after the steps: 7 + 4 + 9 + 5 = 25 children', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': '?', 'parts': [7, 4, 9, 5], 'answer': 25}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. How many more is the difference: subtract. 9 − 4 = 5.', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'orange', 'value': 9}, {'label': 'banana', 'value': 4}], 'diff': '?', 'answer': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 13 − 7 = 6 more', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'chocolate', 'value': 13}, {'label': 'vanilla', 'value': 7}], 'diff': '?', 'answer': 6}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['cat', 'dog', 'fish'], answer='dog', correct_when='Points to or taps dog: dog (12 is the biggest)', tool={'k': 'tally', 'cats': ['cat', 'dog', 'fish'], 'counts': [5, 12, 7]}),
    ],
})
