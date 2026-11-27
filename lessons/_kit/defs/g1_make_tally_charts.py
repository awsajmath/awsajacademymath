"""Grade 1 · Make tally charts.
Sources: WRM Y2 Summer Block 3 (Statistics) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: tally marks in five-bar gates, mixed sets of shapes
and fruit to sort and tally, tally charts with Tally and Total columns, big and uncluttered for SPED / ELL Grade 1
students. Test format added (CCSS Measurement and Data test Q8, 1.MD.C.4): count a picture set of shapes into a tally
chart, then which is more, how many in all, how many more. Year build yb36 (24 Nov)."""
import svg
from lessons import yes_no
from defs._yb36 import (N, attach, finish_warm, guide, gd, finish, vis, big, fr, frs, wq, Wm, calc, W, choices, pick, tally,
                        dtable, mixed, objs, pie, HALF, INK)

TCOLS = ["Shape", "Tally", "Total"]
TW = [150, 200, 110]


def pad(w=420, h=110):
    """an empty box to draw tally marks in."""
    return W(svg._svg(w + 8, h + 8, f'<rect x="4" y="4" width="{w}" height="{h}" rx="8" fill="white" stroke="#999" stroke-width="2" '
                                    f'stroke-dasharray="7 6" data-cell="1"/>'))


def track5(seq, w=60, h=54, fs=28):
    """a number track counting in 5s; None = an empty box."""
    b = ""
    for i, v in enumerate(seq):
        x = 4 + i * w
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" fill="white" stroke="{INK}" stroke-width="2.2" data-cell="{1 if v is None else 0}"/>'
        if v is not None:
            b += f'<text x="{x + w / 2}" y="{4 + h / 2 + fs * 0.36:.1f}" font-family="Andika, sans-serif" font-size="{fs}" text-anchor="middle">{v}</text>'
    out = svg._svg(8 + len(seq) * w, h + 8, b)
    return W(out) if None in seq else out


SH6 = [("square", 6), ("triangle", 8), ("circle", 4)]           # the test-format set (We Do 3 and You Do 5, 6)
CH6 = dtable(TCOLS, [["square", ("t", 6), 6], ["triangle", ("t", 8), 8], ["circle", ("t", 4), 4]], widths=TW)

WARM4 = [
    Wm(wq("Count in 5s. Complete.", track5([5, 10, 15, None, None])), "20, 25", "Count in 5s: 5, 10, 15, ___, ___", "Counting", "fluency"),
    Wm(wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=48)) + yes_no(), "yes", "Is 1 half shaded?", "Fractions", "last week"),
    Wm(big("4 tens and 7 ones = {B}"), "47", "4 tens and 7 ones = ___", "Place value", "last term"),
    calc("26 + 10 =", "36", "Add tens", "last month"),
]

L = dict(
    id="G1_Make_tally_charts", warm_h=30, check_h=46,
    tools=["tally", "datatable", "counters", "objects", "cube", "numbertrack"],
    grade="Grade 1",
    title="Make tally charts",
    ican="I can make a tally chart. I draw 1 mark for each thing and count in 5s.",
    ccss="1.MD.C.4",
    wrm="WRM Year 2 · Summer Block 3 · Step 1",
    prereq=[
        dict(q=wq("Count in 5s. Complete.", track5([5, 10, None, 20, None])), a="15, 25", slide="Count in 5s: 5, 10, ___, 20, ___"),
        dict(q=wq("Find 2 more than 10.") + fr("{S}"), a="12", slide="What is 2 more than 10?"),
        dict(q=wq("Count the circles.", mixed([("circle", 4), ("square", 3)], per=4, s=40)) + big("{B} circles"), a="4 circles",
             slide="How many circles?"),
    ],
    intro=dict(
        vocab=[("tally chart", "a chart with 1 mark for each thing"), ("total", "how many altogether"), ("data", "the facts we count")],
        svg=tally(7, h=70, step=18, gx=30),
        rule="Draw 1 mark for each thing. The 5th mark goes across the 4 marks: a group of 5. Count the groups in 5s, then count on the ones.",
        stem="One mark for each. The 5th mark closes the gate. 5, 10, and ___ more is ___.",
    ),
    ido=[
        dict(prompt="Count the tally marks.", svg=tally(8, h=70, step=18, gx=30), work=big("{B}"), a="8 (5 and 3)",
             notes="SAY: “The gate is a group of 5. 5, then 6, 7, 8.” Point to each mark as you count on."),
        dict(prompt="Draw tally marks for 12.", svg=pad(), a="2 gates and 2 marks (5, 10, 11, 12)",
             notes="THINK ALOUD: “12 is 5, 10 and 2 more.” Draw 4 marks, the 5th across. Again. Then 2 marks. Count: 5, 10, 11, 12."),
        dict(prompt="Count the shapes. Complete the tally chart.", wide=True, svg=mixed([("square", 5), ("triangle", 7), ("circle", 3)], per=8, s=44),
             work=vis(dtable(TCOLS, [["square", None, None], ["triangle", None, None], ["circle", None, None]], widths=TW)),
             a="square 5, triangle 7, circle 3", notes="Sort first: count ONE shape at a time and cross each one off. Draw 1 mark for each. Write the total."),
    ],
    wedo=[
        dict(prompt="Count the tally marks.", svg=tally(17, h=64, step=16, gx=26), work=big("{B}"), a="17 (5, 10, 15, 16, 17)",
             notes="Partners count the gates in 5s together, then count on the ones."),
        dict(prompt="Draw tally marks for 6.", svg=pad(), a="1 gate and 1 mark",
             notes="ASK: “How many in a gate?” (5.) “6 is 5 and 1 more.”"),
        dict(prompt="Count the shapes. Complete the tally chart.", wide=True, svg=mixed(SH6, per=9, s=42, seed=7),
             work=vis(dtable(TCOLS, [["square", None, None], ["triangle", None, None], ["circle", None, None]], widths=TW)),
             a="square 6, triangle 8, circle 4", notes="Test format: count each shape, cross it off, draw its mark. Check: 6 + 8 + 4 = 18 shapes."),
        dict(prompt="Are there more triangles or squares? Circle.", svg=CH6, work=choices(["triangles", "squares"]), a="triangles (8 is more than 6)",
             notes="Read the totals: 8 and 6. ASK: “Which is more?”"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tally marks.", svg=tally(9, h=70, step=18, gx=30), work=big("{B}"), a="9"),
        dict(stars=1, prompt="Draw tally marks for 7.", svg=pad(), a="1 gate and 2 marks"),
        dict(stars=1, prompt="Draw tally marks for 13.", svg=pad(), a="2 gates and 3 marks"),
        dict(stars=2, prompt="Complete the tally chart.", svg=dtable(["Fruit", "Tally", "Total"], [["apple", ("t", 11), None], ["banana", None, 8], ["pear", ("t", 6), None]], widths=TW),
             a="apple 11, banana: draw 8 marks, pear 6"),
        dict(stars=2, prompt="Find how many shapes there are in all. Write the number.", svg=dtable(["Shape", "Total"], [["square", 6], ["triangle", 8], ["circle", 4]], widths=[120, 80], rh=44, fs=24), work=True, a="6 + 8 + 4 = 18 shapes"),
        dict(stars=2, prompt="Find how many more squares than circles.", svg=CH6, work=big("{B} more"), a="6 − 4 = 2 more"),
        dict(stars=3, prompt="Count the shapes. Make a tally chart.", wide=True,
             svg=mixed([("star", 9), ("circle", 5)], per=7, s=44, seed=11),
             work=vis(dtable(TCOLS, [["star", None, None], ["circle", None, None]], widths=TW)), a="star 9 (1 gate and 4), circle 5 (1 gate)"),
        dict(stars=3, prompt="Sam says: “1 gate and 1 more mark is 5.” Is Sam right? Explain why.", svg=tally(6, h=70, step=18, gx=30),
             work=yes_no() + fr("5 + 1 = {B}"), a="No. The gate is 5. 5 + 1 = 6."),
    ],
    exit=[
        dict(wide=True, prompt="Draw tally marks for 12.", svg=pad(), a="2 gates and 2 marks"),
        dict(wide=True, prompt="Count the tally marks.", svg=tally(6, h=70, step=18, gx=30), work=big("{B}"), a="6"),
    ],
)
L["student_intro"] = "In this lesson we will make tally charts. We draw 1 mark for each thing. The 5th mark makes a group of 5."
finish_warm(L, WARM4, "Count in 5s on a number track; fold a paper circle in 2; build 47 with tens and ones; add a ten with cubes.")

# ---------- Guide D (Y2 Sum B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 1 · Make tally charts"
L["guide_url"] = "https://drive.google.com/file/d/1IQQ6cSSNWYePpl7VvWsC6ibThvv0nV9w/view"
L["guide"] = guide(
    one="A tally chart shows how many: 1 mark for each thing, and the 5th mark goes across the 4 to make a group of 5, so we count in 5s: “One mark for each. The 5th mark closes the gate. Count in 5s.”",
    dnm="one mark for one thing. The 5th mark goes ACROSS (a gate), so we count the gates in 5s and then the ones. Sort first, then tally one kind at a time.",
    model="Real objects sorted into groups, a tally mark for each, a gate on every 5th, count 5, 10, 15 ...",
    avoid="Counting grouped marks one at a time. Drawing the 5th mark as another line. Skipping the sorting.",
    strands=["counting in 5s (fluency)", "fractions (last week)", "place value (last term)", "add tens (last month)"],
    checks=["Count in 5s: 5, 10, 15, 20, 25.", "10 + 2 = 12.", "Count one kind of shape in a mixed set."],
    gate="if counting in 5s is not secure, the gate has no point. Rehearse 5, 10, 15, 20 with fingers before tallying bigger numbers.",
    vocab=[("tally chart", "1 mark for each thing"), ("total", "how many altogether"), ("data", "the facts we count")],
    words=["“One mark for one thing. Touch it, then draw its mark.”", "“Watch: the 5th mark goes across. That closes the gate.”",
           "“Count the gates in 5s: 5, 10, 15. Then the extra ones.”", "“Tally one shape at a time. Cross each one off.”"],
    routine="Sort it, mark it (one for each), close the gate on 5, count in 5s.",
    route=["Count in 5s; 5 + 1, 10 + 2.", "Single lines are hard to count; the gate makes a group of 5.", "Count gates in 5s, then the ones (8 = 5 + 3).",
           "Draw tallies for 12: 5, 10, then 2.", "Make a chart: sort, tally each kind, write the total."],
    ido_watch=["<b>Counts every mark one at a time:</b> “Count the gate as 5. Then count on.”",
               "<b>Draws the 5th mark as a 5th line:</b> “The 5th mark goes ACROSS.”"],
    talk="Partner A points to each shape and crosses it off. Partner B draws its mark. Swap for the next shape.",
    wedo_watch=["<b>Misses or counts a shape twice:</b> “Cross each one off as you count.”",
                "<b>Writes 1 for 1 gate and 1 mark:</b> “The gate is 5. 5 and 1 more is 6.”"],
    stuck="Give exactly 5 cubes: “Make 1 gate.” Then 6 and 7. Tally one kind of shape at a time.",
    indep="Check every student's first ★ problem within 2 minutes. Cubes and a 5s number track on the tables. Read each question aloud.",
    skip="Protect: the gate (4 and 1 across) and counting in 5s. Leave the ★★★ problems (make your own chart, explain Sam) until the gate is secure.",
    exits=["Tally marks for 12: 2 gates and 2. Uses gates and ones.", "1 gate and 1 mark: 6. Reads the gate as 5."],
    show="Show 1 gate and 3 marks. “How many? Count in 5s.” (8.)",
    stems="“One mark for each.” “The 5th mark closes the gate.” “5, 10, and ___ more is ___.” “There are ___ in all.”",
    support="Cubes to sort, shape tiles, a 5s number track, mini whiteboards to draw tallies.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: tally chart, total, data.",
                      point="1 mark stands for 1 thing. Grouping marks in 5s (the gate) lets us count fast in 5s instead of one at a time.",
                      ell="Pre-teach 3 words with real cubes: data (the cubes we count), tally chart (the marks), total (the number). Gesture the 5th mark across.",
                      student="“One mark for each. The 5th mark closes the gate. 5, 10, and 2 more is 12.” Rehearse: choral, partner, on your own.",
                      tier2="Put real objects out, sort them first, then draw 1 mark per object while touching it. Make 1 gate with exactly 5 cubes.",
                      watch="Students who count every mark one at a time. Response: “The gate is 5. Start at 5.”")

CT = lambda n: {"k": "counters", "n": n}
NT = {"k": "numbertrack", "from": 0, "to": 30}
OB = lambda **k: dict({"k": "objects"}, **k)
attach(L, {
    "prereq": [
        N("In this problem we count in 5s.", "Counting in 5s adds 5 each time: 15 comes after 10, 25 after 20.",
          ["Say: 5, 10.", "Next: 15.", "Then 20, 25."], "Count in 5s together with 5 fingers up each time.", "Show hands: 1 hand is 5.",
          "Writing 11 after 10. Response: “Add 5 more, not 1.”", tools=[NT],
          stuck="Gate: rehearse 5, 10, 15, 20 before tallying."),
        N("In this problem we add 10 and 2.", "10 and 2 more is 12: 1 ten and 2 ones.", ["Start at 10.", "Count on 2: 11, 12."],
          "Frame: “10 and 2 more is 12.”", "A full ten frame and 2 more counters.", "Writing 3. Response: “Start at 10, not 1.”", tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}]),
        N("In this problem we count one kind of shape.", "We count only the circles, so each circle is counted once.",
          ["Find a circle.", "Touch it and count.", "Count every circle: 4."], "Frame: “There are 4 circles.”", "Cross off each circle as you count.",
          "Counting all the shapes (7). Response: “Only the circles.”", tools=[OB(items=[{"kind": "ball", "n": 4}])]),
    ],
    "ido": [
        N("In this problem we count tally marks.", "The gate is a group of 5, so we start at 5 and count on the rest: 8.",
          ["Point to the gate: 5.", "Count on the marks: 6, 7, 8.", "Write 8."], "Frame: “5 and 3 more is 8.”",
          "Lay 5 cubes on the gate, then 3 more.", "Counting the gate as 4 or as 1. Response: “4 marks and 1 across: 5.”",
          say="“Now count the gates in 5s, and the extra ones.”", student="“The gate is 5. 5, 6, 7, 8.”", tools=[{"k": "tally", "n": 8, "hide": True}, CT(8), NT]),
        N("In this problem we draw tally marks for 12.", "12 is 5, 10 and 2 more, so 2 gates and 2 marks.",
          ["Draw 4 marks. Draw the 5th across.", "Draw a 2nd gate.", "Draw 2 more marks.", "Count: 5, 10, 11, 12."],
          "Frame: “12 is 5, 10 and 2 more.”", "Use 12 cubes: make 2 towers of 5 and 2 more.", "Drawing 12 single marks. Response: “Close a gate on every 5th mark.”",
          say="“Watch: on the 5th mark we draw a line across.”", tools=[CT(12)]),
        N("In this problem we make a tally chart from a set of shapes.", "Sorting by shape and crossing each one off means every shape gets exactly 1 mark.",
          ["Count the squares; draw 1 mark for each.", "Do the triangles, then the circles.", "Cross each shape off.", "Write each total."],
          "Point to each shape name, then its row.", "Use real shape tiles; sort them into 3 piles first.",
          "Missing a shape. Response: “Cross each one off as you count.”", say="“Tally one shape at a time.”", tools=[{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [0, 0, 0]}, OB(items=[{"kind": "cube", "n": 5}, {"kind": "ball", "n": 3}])]),
    ],
    "wedo": [
        N("In this problem we count 3 gates and 2 marks.", "3 gates is 5, 10, 15; 2 more is 17.", ["Count the gates: 5, 10, 15.", "Count on: 16, 17.", "Write 17."],
          "Partners count the gates aloud together.", "Touch each gate as you say the 5s.", "Counting each mark (and losing count). Response: “Gates in 5s.”", tools=[{"k": "tally", "n": 17, "hide": True}, NT, CT(17)]),
        N("In this problem we draw tally marks for 6.", "6 is 5 and 1 more: 1 gate and 1 mark.", ["Draw 4 marks.", "Draw the 5th across.", "Draw 1 more mark."],
          "Frame: “6 is 5 and 1 more.”", "6 cubes: a tower of 5 and 1.", "Drawing 6 single marks. Response: “Where is the gate?”", tools=[CT(6)]),
        N("In this problem we count shapes into a tally chart.", "Each shape gets 1 mark; the totals are 6, 8 and 4.",
          ["Count the squares: draw a mark for each.", "Then the triangles.", "Then the circles.", "Write the totals."],
          "Partner A points and crosses off; partner B draws the mark.", "Sort paper shapes into 3 piles first.",
          "A total that does not match the marks. Response: “Count your marks in 5s again.”", tools=[{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [0, 0, 0]}, OB(items=[{"kind": "cube", "n": 6}, {"kind": "ball", "n": 4}])]),
        N("In this problem we compare 2 totals.", "8 is more than 6, so there are more triangles.", ["Read the triangles: 8.", "Read the squares: 6.", "8 is more: circle triangles."],
          "Frame: “There are more triangles.”", "Build 2 cube towers, 8 and 6, side by side.", "Circling squares (first row). Response: “Which number is bigger?”",
          tools=[{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}, {"k": "compare", "a": 8, "b": 6}]),
    ],
    "youdo": [
        N("In this problem we count tally marks.", "1 gate is 5, and 4 more make 9.", ["Gate: 5.", "Count on: 6, 7, 8, 9.", "Write 9."],
          "Frame: “5 and 4 more is 9.”", "Lay cubes on the marks.", "Writing 10 (counting the gate line as a mark). Response: “The gate is 5.”",
          tell="“Start at 5 for the gate.”", tools=[{"k": "tally", "n": 9, "hide": True}, CT(9)]),
        N("In this problem we draw tally marks for 7.", "7 is 5 and 2 more.", ["Draw a gate.", "Draw 2 more marks."], "Frame: “7 is 5 and 2 more.”",
          "7 cubes: 5 and 2.", "7 single marks. Response: “Close the gate on the 5th.”", tell="“Close the gate on the 5th mark.”", tools=[CT(7)]),
        N("In this problem we draw tally marks for 13.", "13 is 5, 10 and 3 more.", ["Draw 2 gates.", "Draw 3 more marks.", "Count: 5, 10, 11, 12, 13."],
          "Frame: “13 is 5, 10 and 3 more.”", "13 cubes: 2 towers of 5 and 3.", "Drawing 1 gate and 8 marks. Response: “Close a gate every 5.”",
          tell="“Count in 5s to check.”", tools=[CT(13)]),
        N("In this problem we complete a tally chart.", "★★ The tally and the total show the same number in 2 ways.",
          ["Apple: count the tally, write 11.", "Banana: draw 8 marks.", "Pear: count the tally, write 6."],
          "Frame: “The tally shows ___.”", "Do one row at a time; cover the others.", "Drawing 8 single marks for banana. Response: “Gate on the 5th.”",
          tell="“Some rows need a number. Some need marks.”", tools=[{"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 0, 6], "hide": True}, CT(11)]),
        N("In this problem we find the total of the chart.", "★★ All the shapes together: 6 + 8 + 4 = 18.",
          ["Read the totals: 6, 8, 4.", "Add 2 numbers: 6 + 8 = 14.", "Add the last: 14 + 4 = 18."],
          "Frame: “There are ___ shapes in all.”", "Use a number track; jump 8, then 4.", "Adding only 2 numbers. Response: “Add ALL the rows.”",
          tell="“In all means add every row.”", tools=[{"k": "datatable", "cols": ["Total"], "rows": ["square", "triangle", "circle"], "data": [[6], [8], [4]], "corner": "Shape"}, NT, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 4], "answer": 18}]),
        N("In this problem we find how many more squares than circles.", "★★ How many more is the difference: 6 − 4 = 2.",
          ["Read squares: 6.", "Read circles: 4.", "Subtract: 6 − 4 = 2."], "Frame: “There are 2 more squares.”",
          "Build cube towers 6 and 4; count the extra.", "Adding (10). Response: “How many MORE: find the difference.”",
          tell="“How many more: take away to find the difference.”", tools=[{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "squares", "value": 6}, {"label": "circles", "value": 4}], "diff": "?", "answer": 2}]),
        N("In this problem we make our own tally chart.", "★★★ Sort, tally one shape at a time, then total: 9 stars, 5 circles.",
          ["Count the stars: draw a mark for each.", "Count the circles.", "Write the totals."],
          "Frame: “There are ___ stars.”", "Cross off each shape as you count.", "9 stars drawn as 9 single marks. Response: “Gate on the 5th.”",
          tell="“Cross off each shape.”", reveals="Makes a chart alone. Skip if overloaded.", tools=[{"k": "tally", "cats": ["star", "circle"], "counts": [0, 0]}, CT(9)]),
        N("In this problem we check Sam's idea.", "★★★ The gate is already 5, so 1 more mark makes 6, not 5.",
          ["Count the gate: 5.", "1 more: 6.", "Circle no.", "Write 5 + 1 = 6."], "Frame: “Sam is wrong. The gate is 5. 5 + 1 = 6.”",
          "Lay 5 cubes on the gate and 1 on the mark.", "Agreeing with Sam. Response: “How many does the gate show?”",
          tell="“The gate is 5 marks.”", reveals="Explains the gate. Skip if overloaded.", tools=[{"k": "tally", "n": 6, "hide": True}, CT(6)]),
    ],
    "exit": [
        N("In this problem we draw tally marks for 12.", "12 is 5, 10 and 2.", ["Draw 2 gates.", "Draw 2 more marks."],
          "Read the question aloud.", "Read aloud.", "12 single marks. Note it; do not correct during the exit ticket.", reveals="Uses gates and ones.", tools=[CT(12)]),
        N("In this problem we count 1 gate and 1 mark.", "The gate is 5; 1 more is 6.", ["Gate: 5.", "1 more: 6."],
          "Read the question aloud.", "Read aloud.", "Writing 2 or 5. Note it for tomorrow.", reveals="Reads the gate as 5.", tools=[{"k": "tally", "n": 6, "hide": True}, CT(6)]),
    ],
})
finish(L)
