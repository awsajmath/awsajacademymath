"""Grade 1 · Make tally charts.
Sources: WRM Y2 Summer Block 3 (Statistics) Step 1 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: tally marks in five-bar gates, mixed sets of shapes
and fruit to sort and tally, tally charts with Tally and Total columns, big and uncluttered for SPED / ELL Grade 1
students. Assessment format added (CCSS Measurement and Data test Q8, 1.MD.C.4): count a picture set of shapes into a tally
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
    Wm(wq("Count in 2s. Complete.", track5([2, 4, 6, None, None])), "8, 10", "Count in 2s: 2, 4, 6, ___, ___", "Counting", "fluency"),
    Wm(wq(f"Is {HALF} shaded? Circle.", pie(2, 1, r=48)) + yes_no(), "yes", "Is 1 half shaded?", "Fractions", "last week"),
    Wm(big("4 tens and 7 ones = {B}"), "47", "4 tens and 7 ones = ___", "Place value", "last term"),
    calc("30 + 20 =", "50", "Add tens", "last month"),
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
        dict(prompt="Count the shapes. Complete the tally chart.", wide=True, svg=svg.stack(mixed([("square", 5), ("triangle", 7), ("circle", 3)], per=8, s=44), dtable(TCOLS, [["square", None, None], ["triangle", None, None], ["circle", None, None]], widths=TW), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="",
             a="square 5, triangle 7, circle 3", notes="Sort first: count ONE shape at a time and cross each one off. Draw 1 mark for each. Write the total."),
    ],
    wedo=[
        dict(prompt="Count the tally marks.", svg=tally(17, h=64, step=16, gx=26), work=big("{B}"), a="17 (5, 10, 15, 16, 17)",
             notes="Partners count the gates in 5s together, then count on the ones."),
        dict(prompt="Draw tally marks for 6.", svg=pad(), a="1 gate and 1 mark",
             notes="ASK: “How many in a gate?” (5.) “6 is 5 and 1 more.”"),
        dict(prompt="Count the shapes. Complete the tally chart.", wide=True, svg=svg.stack(mixed(SH6, per=9, s=42, seed=7), dtable(TCOLS, [["square", None, None], ["triangle", None, None], ["circle", None, None]], widths=TW), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="",
             a="square 6, triangle 8, circle 4", notes="Assessment format: count each shape, cross it off, draw its mark. Check: 6 + 8 + 4 = 18 shapes."),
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
             svg=svg.stack(mixed([("star", 9), ("circle", 5)], per=7, s=44, seed=11), dtable(TCOLS, [["star", None, None], ["circle", None, None]], widths=TW), gap=24).replace('<svg ', '<svg data-write="1" ', 1),
             work="", a="star 9 (1 gate and 4), circle 5 (1 gate)"),
        dict(stars=3, prompt="Saad says: “1 gate and 1 more mark is 5.” Is Saad right? Explain why.", svg=tally(6, h=70, step=18, gx=30),
             work=yes_no() + fr("5 + 1 = {B}"), a="No. The gate is 5. 5 + 1 = 6."),
    ],
    exit=[
        dict(wide=True, prompt="Draw tally marks for 14.", svg=pad(), a="2 gates and 4 marks"),
        dict(wide=True, prompt="Count the tally marks.", svg=tally(11, h=70, step=18, gx=30), work=big("{B}"), a="11"),
    ],
)
L["student_intro"] = "In this lesson we will make tally charts. We draw 1 mark for each thing. The 5th mark makes a group of 5."
finish_warm(L, WARM4, "Count in 2s on a number track; fold a paper circle in 2; build 47 with tens and ones; add 3 tens and 2 tens with ten rods.")

# ---------- Guide D (Y2 Sum B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Summer · Block 3 · Step 1 · Make tally charts"
L["guide_url"] = "https://drive.google.com/file/d/1IQQ6cSSNWYePpl7VvWsC6ibThvv0nV9w/view"
L["guide"] = guide(
    one="A tally chart shows how many: 1 mark for each thing, and the 5th mark goes across the 4 to make a group of 5, so we count in 5s: “One mark for each. The 5th mark closes the gate. Count in 5s.”",
    dnm="one mark for one thing. The 5th mark goes ACROSS (a gate), so we count the gates in 5s and then the ones. Sort first, then tally one kind at a time.",
    model="Real objects sorted into groups, a tally mark for each, a gate on every 5th, count 5, 10, 15 ...",
    avoid="Counting grouped marks one at a time. Drawing the 5th mark as another line. Skipping the sorting.",
    strands=["counting in 2s (fluency)", "fractions (last week)", "place value (last term)", "add tens (last month)"],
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
    skip="Protect: the gate (4 and 1 across) and counting in 5s. Leave the ★★★ problems (make your own chart, explain Saad) until the gate is secure.",
    exits=["Tally marks for 14: 2 gates and 4. Uses gates and ones.", "2 gates and 1 mark: 11. Reads the gates as 5s."],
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
          tell="“Put together: add every row.”", tools=[{"k": "datatable", "cols": ["Total"], "rows": ["square", "triangle", "circle"], "data": [[6], [8], [4]], "corner": "Shape"}, NT, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 4], "answer": 18}]),
        N("In this problem we find how many more squares than circles.", "★★ How many more is the difference: 6 − 4 = 2.",
          ["Read squares: 6.", "Read circles: 4.", "Subtract: 6 − 4 = 2."], "Frame: “There are 2 more squares.”",
          "Build cube towers 6 and 4; count the extra.", "Adding (10). Response: “How many MORE: find the difference.”",
          tell="“Compare: find the gap, subtract to find the difference.”", tools=[{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "squares", "value": 6}, {"label": "circles", "value": 4}], "diff": "?", "answer": 2}]),
        N("In this problem we make our own tally chart.", "★★★ Sort, tally one shape at a time, then total: 9 stars, 5 circles.",
          ["Count the stars: draw a mark for each.", "Count the circles.", "Write the totals."],
          "Frame: “There are ___ stars.”", "Cross off each shape as you count.", "9 stars drawn as 9 single marks. Response: “Gate on the 5th.”",
          tell="“Cross off each shape.”", reveals="Makes a chart alone. Skip if overloaded.", tools=[{"k": "tally", "cats": ["star", "circle"], "counts": [0, 0]}, CT(9)]),
        N("In this problem we check Saad's idea.", "★★★ The gate is already 5, so 1 more mark makes 6, not 5.",
          ["Count the gate: 5.", "1 more: 6.", "Circle no.", "Write 5 + 1 = 6."], "Frame: “Saad is wrong. The gate is 5. 5 + 1 = 6.”",
          "Lay 5 cubes on the gate and 1 on the mark.", "Agreeing with Saad. Response: “How many does the gate show?”",
          tell="“The gate is 5 marks.”", reveals="Explains the gate. Skip if overloaded.", tools=[{"k": "tally", "n": 6, "hide": True}, CT(6)]),
    ],
    "exit": [
        N("In this problem we draw tally marks for 14.", "14 is 5, 10 and 4.", ["Draw 2 gates.", "Draw 4 more marks."],
          "Read the question aloud.", "Read aloud.", "14 single marks. Note it; do not correct during the exit ticket.", reveals="Uses gates and ones.", tools=[{"k": "tally", "n": 14, "hide": True}, CT(14)]),
        N("In this problem we count 2 gates and 1 mark.", "Each gate is 5: 5, 10; 1 more is 11.", ["Gates: 5, 10.", "1 more: 11."],
          "Read the question aloud.", "Read aloud.", "Writing 3 or 9. Note it for tomorrow.", reveals="Reads the gates as 5s.", tools=[{"k": "tally", "n": 11, "hide": True}, CT(11)]),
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
            assert kw, (L["id"], sec)
            kw["support"] = sp
            p["guide"] = gd(**kw)

TL = lambda n: {"k": "tally", "n": n, "hide": True}


def READ(n):
    g, r = divmod(n, 5)
    fives = ", ".join(str(5 * i) for i in range(1, g + 1))
    return SUP([f"Lay {g} tower{'s' if g > 1 else ''} of 5 cubes on the gate{'s' if g > 1 else ''}.", f"Lay 1 cube on each of the other {r} marks." if r else "No marks are left over.",
                f"Count the towers in 5s ({fives}), then count on: {n}."],
               ["Ring each gate and write 5 inside.", f"Count in 5s, then count on the single marks: {n}."],
               f"“Each gate is 5, so we count in 5s first: {fives}, then the ones. {n}.”", [TL(n), CT(n)])


def DRAW(n):
    g, r = divmod(n, 5)
    return SUP([f"Count out {n} cubes.", f"Make towers of 5: {g} tower{'s' if g > 1 else ''}" + (f" and {r} left." if r else "."), "Draw 1 gate for each tower and 1 mark for each cube left."],
               ["Draw 4 marks, then the 5th mark across: 1 gate.", f"Draw {g} gate{'s' if g > 1 else ''}" + (f", then {r} single mark{'s' if r > 1 else ''}." if r else "."),
                f"Count in 5s to check: {n}."], f"“The 5th mark closes the gate, so each gate is 5. {n} is {' + '.join(['5'] * g + ([str(r)] if r else []))}.”", [TL(n), CT(n)])


def CHART(cats, counts, kinds):
    return SUP(["Sort real shape tiles into piles, one pile for each shape.", "Take 1 tile at a time and draw 1 mark for it.", "Close a gate on every 5th mark. Write each total."],
               ["Cross off each shape in the picture as you draw its mark.", "Count each row's marks in 5s to check the total."],
               "“1 mark for 1 thing. Crossing off means no shape is counted twice.”",
               [{"k": "tally", "cats": cats, "counts": counts, "hide": True}, {"k": "objects", "items": [{"kind": k, "n": c} for k, c in zip(kinds, counts)]}])


add_support(L, {
    "prereq": [
        SUP(["Hold up 1 hand: 5. Another hand: 10.", "Keep going with friends' hands: 15, 20, 25."], ["Jump in 5s on a number line: 5, 10, 15, 20, 25."], "“Counting in 5s adds 5 each time.”",
            [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}]),
        SUP(["Fill a ten frame: 10.", "Put 2 more counters next to it.", "Count on: 11, 12."], ["Draw 1 ten stick and 2 dots.", "Count: 10, 11, 12."], "“10 and 2 more is 12.”",
            [{"k": "tenframe", "count": 10, "count2": 2}]),
        SUP(["Use shape tiles: 4 circles and 3 squares mixed up.", "Pick out only the circles.", "Count them: 4."], ["Cross off each circle in the picture as you count."],
            "“We count only the circles, each one once.”", [{"k": "objects", "items": [{"kind": "ball", "n": 4}, {"kind": "cube", "n": 3}]}]),
    ],
    "ido": [READ(8), DRAW(12), CHART(["square", "triangle", "circle"], [5, 7, 3], ["cube", "star", "ball"])],
    "wedo": [READ(17), DRAW(6), CHART(["square", "triangle", "circle"], [6, 8, 4], ["cube", "star", "ball"]),
             SUP(["Build cube towers of 8 (triangles) and 6 (squares).", "Stand them side by side.", "The taller tower is more: triangles."],
                 ["Draw the 2 tally rows lined up.", "The longer row is more."], "“8 is more than 6, so there are more triangles.”",
                 [{"k": "compare", "a": 8, "b": 6}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "triangles", "value": 8}, {"label": "squares", "value": 6}], "diff": "?", "answer": 2}])],
    "youdo": [READ(9), DRAW(7), DRAW(13),
              SUP(["Use cubes for each row: 11 apples, 8 bananas, 6 pears.", "For apple and pear: count the marks in 5s, write the number.", "For banana: make 8 cubes into a 5 and 3; draw a gate and 3 marks."],
                  ["Ring each gate in the chart and write 5.", "Count in 5s and on."], "“The tally and the total show the same number in 2 ways.”",
                  [{"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 8, 6], "hide": True}]),
              SUP(["Build cube towers of 6, 8 and 4.", "Snap them into 1 long train.", "Count all: 18."], ["Draw a part-whole model: parts 6, 8, 4.", "6 + 4 = 10, then 10 + 8 = 18."],
                  "“In all means every row. Make 10 first: 6 and 4, then 8 more.”", [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [6, 8, 4], "answer": 18}]),
              SUP(["Build cube towers of 6 (squares) and 4 (circles).", "Stand them side by side.", "Count the extra cubes: 2."], ["Draw 6 and 4 marks lined up.", "Ring the marks with no partner: 2."],
                  "“How many more is the difference: 6 − 4 = 2.”", [{"k": "barmodel", "mode": "compare", "bars": [{"label": "squares", "value": 6}, {"label": "circles", "value": 4}], "diff": "?", "answer": 2}]),
              CHART(["star", "circle"], [9, 5], ["star", "ball"]),
              SUP(["Lay 5 cubes on the gate and 1 cube on the extra mark.", "Count: 5, 6."], ["Ring the gate and write 5.", "5 + 1 = 6."], "“The gate is already 5, so 1 more is 6, not 5.”", [TL(6), CT(6)])],
    "exit": [DRAW(14), READ(11)],
})
L["warm4_guides"] = [
    gd(intro="In this box we count in 2s.", steps=["Say 2, 4, 6.", "Then 8, 10."], point="Each step adds 2, so after 6 come 8 and 10.", ell="Frame: “2, 4, 6, 8, 10.”",
       tier2="Make towers of 2 cubes.", watch="Writing 7. Response: “We jump 2.”",
       tools=[{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}],
       support=SUP(["Make 5 towers of 2 cubes.", "Count them in 2s: 2, 4, 6, 8, 10."], ["Shade every 2nd number on a 100 square: 2, 4, 6, 8, 10."], "“Each jump is 2 more.”",
                   [{"k": "hundred", "multiples": 2, "window": [1, 20]}])),
    gd(intro="In this box we check if 1 half is shaded.", steps=["Count the equal parts: 2.", "1 part is shaded.", "Circle yes."],
       point="A half is 1 of 2 equal parts, so 1 shaded part of 2 equal parts is 1 half.", ell="Frame: “1 half is shaded.”", tier2="Fold a paper circle in 2.",
       watch="Circling no. Response: “How many equal parts?”", tools=[{"k": "fractionbar", "den": 2, "shaded": 1}],
       support=SUP(["Fold a paper circle in half.", "Open it: 2 equal parts.", "Color 1: 1 half."], ["Count the parts: 2. Shaded: 1."], "“A half is 1 of 2 equal parts.”",
                   [{"k": "fractionbar", "den": 2, "shaded": 1}])),
    gd(intro="In this box we write a number from tens and ones.", steps=["4 tens is 40.", "7 ones is 7.", "Write 47."],
       point="The tens digit tells how many tens and the ones digit how many ones, so 4 tens and 7 ones is 47.", ell="Frame: “4 tens and 7 ones is 47.”",
       tier2="Build 4 rods and 7 cubes.", watch="Writing 74. Response: “Tens digit first.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 47}],
       support=SUP(["Build 4 ten rods and 7 cubes.", "Count the rods: 10, 20, 30, 40.", "Count on the cubes: 41 to 47."], ["Draw 4 lines and 7 dots.", "Count: 40, then on to 47."],
                   "“4 tens is 40. 7 more ones make 47.”", [{"k": "bundles", "tens": 4, "ones": 7}])),
    gd(intro="In this box we add 30 and 20.", steps=["30 is 3 tens.", "20 is 2 tens.", "5 tens: 50."], point="3 tens and 2 tens make 5 tens, just like 3 + 2 = 5, so 30 + 20 = 50.",
       ell="Frame: “30 and 20 make 50.”", tier2="3 rods and 2 rods.", watch="Writing 5. Response: “5 tens is 50.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}],
       support=SUP(["Lay 3 ten rods, then 2 more.", "Count in 10s: 10, 20, 30, 40, 50."], ["Jump 2 tens on a number line from 30: 40, 50."], "“3 tens and 2 tens is 5 tens: 50.”",
                   [{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}])),
]

finish(L)

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}, {"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "numbertrack", "from": 0, "to": 12}],
        [{"k": "fractionbar", "den": 2, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 2, "shade": 1}, {"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 47}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}, {"k": "base10", "a": 30, "b": 20, "op": "+", "cols": ["T", "O"], "answer": 50}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 0, "to": 30}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}],
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 2}, {"k": "partwhole", "whole": 12, "parts": [10, 2]}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "objects", "items": [{"kind": "ball", "n": 4}]}, {"k": "objects", "items": [{"kind": "ball", "n": 4}, {"kind": "cube", "n": 3}]}],
    ],
    "ido": [
        [{"k": "tally", "n": 8, "hide": True}, {"k": "counters", "n": 8}, {"k": "numbertrack", "from": 0, "to": 30}],
        [{"k": "tally", "n": 12, "hide": True}, {"k": "counters", "n": 12}, {"k": "tenframe", "count": 12, "frames": 2}],
        [{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [0, 0, 0]}, {"k": "pictogram", "cats": ["square", "triangle", "circle"], "vals": [0, 0, 0], "key": 1}, {"k": "objects", "items": [{"kind": "cube", "n": 5}, {"kind": "ball", "n": 3}]}],
    ],
    "wedo": [
        [{"k": "tally", "n": 17, "hide": True}, {"k": "counters", "n": 17}, {"k": "numbertrack", "from": 0, "to": 30}],
        [{"k": "tally", "n": 6, "hide": True}, {"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
        [{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [0, 0, 0]}, {"k": "pictogram", "cats": ["square", "triangle", "circle"], "vals": [0, 0, 0], "key": 1}, {"k": "objects", "items": [{"kind": "cube", "n": 6}, {"kind": "ball", "n": 4}]}],
        [{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}, {"k": "pictogram", "cats": ["square", "triangle", "circle"], "vals": [6, 8, 4], "key": 1}, {"k": "cube", "towers": [8, 6]}],
    ],
    "youdo": [
        [{"k": "tally", "n": 9, "hide": True}, {"k": "counters", "n": 9}, {"k": "tenframe", "count": 9}],
        [{"k": "tally", "n": 7, "hide": True}, {"k": "counters", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "tally", "n": 13, "hide": True}, {"k": "counters", "n": 13}, {"k": "tenframe", "count": 13, "frames": 2}],
        [{"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 0, 6], "hide": True}, {"k": "pictogram", "cats": ["apple", "banana", "pear"], "vals": [11, 0, 6], "key": 1}, {"k": "counters", "n": 11}],
        [{"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 0, 6], "hide": True}, {"k": "datatable", "cols": ["Total"], "rows": ["square", "triangle", "circle"], "data": [[6], [8], [4]], "corner": "Shape"}, {"k": "cube", "towers": [6, 8, 4]}],
        [{"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "squares", "value": 6}, {"label": "circles", "value": 4}], "diff": "?", "answer": 2}, {"k": "pictogram", "cats": ["square", "triangle", "circle"], "vals": [6, 8, 4], "key": 1}],
        [{"k": "tally", "cats": ["star", "circle"], "counts": [0, 0]}, {"k": "pictogram", "cats": ["star", "circle"], "vals": [0, 0], "key": 1}, {"k": "counters", "n": 9}],
        [{"k": "tally", "n": 6, "hide": True}, {"k": "counters", "n": 6}, {"k": "tenframe", "count": 6}],
    ],
    "exit": [
        [{"k": "tally", "n": 14, "hide": True}, {"k": "counters", "n": 14}, {"k": "tenframe", "count": 14, "frames": 2}],
        [{"k": "tally", "n": 11, "hide": True}, {"k": "counters", "n": 11}, {"k": "tenframe", "count": 11, "frames": 2}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "numberline", "from": 0, "to": 12, "step": 2, "labels": "all", "jumps": [[6, 8, "+2"], [8, 10, "+2"]]}),
        ({"k": "paperfold", "shape": "strip", "parts": 2, "shade": 1}, {"k": "fractionbar", "den": 2, "shaded": 1}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}),
        ({"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[30, 40, "+10"], [40, 50, "+10"]]}, {"k": "numberline", "from": 30, "to": 50, "step": 10, "labels": "all", "jumps": [[30, 50, "+20"]]}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"]]}, {"k": "numberline", "from": 0, "to": 30}),
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "tenframe", "count": 10, "frames": 2, "count2": 2}),
        ({"k": "objects", "items": [{"kind": "ball", "n": 4}, {"kind": "cube", "n": 3}]}, {"k": "objects", "items": [{"kind": "ball", "n": 4}]}),
    ],
    "ido": [
        ({"k": "tally", "n": 8, "hide": True}, {"k": "counters", "n": 8}),
        ({"k": "tally", "n": 12, "hide": True}, {"k": "counters", "n": 12}),
        ({"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [5, 7, 3], "hide": True}, {"k": "objects", "items": [{"kind": "cube", "n": 5}, {"kind": "star", "n": 7}, {"kind": "ball", "n": 3}]}),
    ],
    "wedo": [
        ({"k": "tally", "n": 17, "hide": True}, {"k": "counters", "n": 17}),
        ({"k": "tally", "n": 6, "hide": True}, {"k": "counters", "n": 6}),
        ({"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4], "hide": True}, {"k": "objects", "items": [{"kind": "cube", "n": 6}, {"kind": "star", "n": 8}, {"kind": "ball", "n": 4}]}),
        ({"k": "cube", "towers": [8, 6]}, {"k": "tally", "cats": ["square", "triangle", "circle"], "counts": [6, 8, 4]}),
    ],
    "youdo": [
        ({"k": "tally", "n": 9, "hide": True}, {"k": "counters", "n": 9}),
        ({"k": "tally", "n": 7, "hide": True}, {"k": "counters", "n": 7}),
        ({"k": "tally", "n": 13, "hide": True}, {"k": "counters", "n": 13}),
        ({"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 8, 6], "hide": True}, {"k": "tally", "cats": ["apple", "banana", "pear"], "counts": [11, 0, 6], "hide": True}),
        ({"k": "cube", "towers": [6, 8, 4]}, {"k": "partwhole", "whole": "?", "parts": [6, 8, 4]}),
        ({"k": "cube", "towers": [6, 4]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "squares", "value": 6}, {"label": "circles", "value": 4}], "diff": "?", "answer": 2}),
        ({"k": "tally", "cats": ["star", "circle"], "counts": [9, 5], "hide": True}, {"k": "objects", "items": [{"kind": "star", "n": 9}, {"kind": "ball", "n": 5}]}),
        ({"k": "tally", "n": 6, "hide": True}, {"k": "counters", "n": 6}),
    ],
    "exit": [
        ({"k": "tally", "n": 14, "hide": True}, {"k": "counters", "n": 14}),
        ({"k": "tally", "n": 11, "hide": True}, {"k": "counters", "n": 11}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 8 and 10 (or holds up the cards): 8, 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 2, 'labels': 'all', 'jumps': [[6, 8, '+2'], [8, 10, '+2']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is a half shaded?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: yes', tool={'k': 'fractionbar', 'den': 2, 'shaded': 1}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 47}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}], correct_when='Says 15 and 25 (or holds up the cards): 15, 25', tool={'k': 'numbertrack', 'from': 0, 'to': 30}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 circles', tool={'k': 'objects', 'items': [{'kind': 'ball', 'n': 4}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 (5 and 3)', tool={'k': 'tally', 'n': 8, 'hide': True}),
        dict(mode='build', prompt='Use sticks to show tally marks for 12.', correct_when='Builds it: 2 gates and 2 marks (5, 10, 11, 12)', tool={'k': 'tally', 'n': 12, 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'square ___.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'triangle ___.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'circle ___.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): square 5, triangle 7, circle 3', tool={'k': 'tally', 'cats': ['square', 'triangle', 'circle'], 'counts': [0, 0, 0]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17 (5, 10, 15, 16, 17)', tool={'k': 'tally', 'n': 17, 'hide': True}),
        dict(mode='build', prompt='Use sticks to show tally marks for 6.', correct_when='Builds it: 1 gate and 1 mark', tool={'k': 'tally', 'n': 6, 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'square ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'triangle ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'circle ___.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): square 6, triangle 8, circle 4', tool={'k': 'tally', 'cats': ['square', 'triangle', 'circle'], 'counts': [0, 0, 0]}),
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['triangles', 'squares'], answer='triangles', correct_when='Points to or taps triangles: triangles (8 is more than 6)', tool={'k': 'tally', 'cats': ['square', 'triangle', 'circle'], 'counts': [6, 8, 4]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tally', 'n': 9, 'hide': True}),
        dict(mode='build', prompt='Use sticks to show tally marks for 7.', correct_when='Builds it: 1 gate and 2 marks', tool={'k': 'tally', 'n': 7, 'hide': True}),
        dict(mode='build', prompt='Use sticks to show tally marks for 13.', correct_when='Builds it: 2 gates and 3 marks', tool={'k': 'tally', 'n': 13, 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'apple ___.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}, {'prompt': 'banana: draw ___ marks.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'pear ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says it (or points while the adult says it): apple 11, banana: draw 8 marks, pear 6', tool={'k': 'tally', 'cats': ['apple', 'banana', 'pear'], 'counts': [11, 0, 6], 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 after the steps: 6 + 8 + 4 = 18 shapes', tool={'k': 'tally', 'cats': ['apple', 'banana', 'pear'], 'counts': [11, 0, 6], 'hide': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 after the steps: 6 − 4 = 2 more', tool={'k': 'tally', 'cats': ['square', 'triangle', 'circle'], 'counts': [6, 8, 4]}),
        dict(mode='build', prompt='Use sticks to make the tally marks.', correct_when='Builds it: star 9 (1 gate and 4), circle 5 (1 gate)', tool={'k': 'tally', 'cats': ['star', 'circle'], 'counts': [0, 0]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The gate is 5. 5 + 1 = 6.', tool={'k': 'tally', 'n': 6, 'hide': True}),
    ],
    "exit": [
        dict(mode='build', prompt='Use sticks to show tally marks for 14.', correct_when='Builds it: 2 gates and 4 marks', tool={'k': 'tally', 'n': 14, 'hide': True}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'tally', 'n': 11, 'hide': True}),
    ],
})
