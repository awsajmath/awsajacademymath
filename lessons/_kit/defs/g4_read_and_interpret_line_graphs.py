"""G4 · Read and interpret line graphs. Support block lesson (G4 W30).
Sources: WRM Y5 Spring Block 5 (Statistics) Step 2 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Read a line graph: from the axis go up to the line, then across
(a ruled line, never by eye); find a difference by reading 2 points and subtracting; estimate between the lines and
say why it is only an estimate; interpret the shape (highest, lowest, rises, falls) and compare 2 lines with a key.
Test formats: multiple choice, circle all that apply, True / False, explain why, multi-step on grid paper. Contexts
fit a school in Qatar. Pictures are our own. Year build yb61."""
from lessons import lines
from defs._yb61 import (uniq, fr, frs, big, calc, Wm, vis, W, choices, tf_rows, big_boxes, finish, N, attach,
                        finish_warm, guide, gd, mc, pick)
from defs._yb13 import sized
from defs._yb61_a import lgraph, LINE1, LINE2

G = lambda s, k=5.5: uniq(sized(W(s), k))
P = lambda s: uniq(s)
GR = lambda c=10, r=10: {"k": "grid", "cols": c, "rows": r}
RU = {"k": "ruler", "unit": "cm", "length": 15}
NL = lambda a, b, s: {"k": "numberline", "from": a, "to": b, "step": s, "labels": "all"}

MON = ["Jan", "Feb", "Mar", "Apr", "May"]
CARS = [1000, 2000, 2500, 3000, 2000]
MIN = [str(i) for i in range(11)]
HR = [60, 70, 75, 85, 100, 110, 110, 110, 100, 95, 95]
WK = [str(i) for i in range(7)]
SUN = [0, 15, 35, 60, 70, 80, 85]
M6 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
DOHA = [20, 20, 25, 30, 35, 35]
LON = [5, 5, 10, 10, 15, 15]


def cars(reads=(), w=560, h=360):
    return lgraph(MON, 3500, 500, [(CARS, LINE1, "")], "month", "cars sold", w=w, h=h, fs=26, reads=reads)


def heart(reads=(), w=600, h=360):
    return lgraph(MIN, 120, 20, [(HR, LINE2, "")], "time (minutes)", "heart rate", w=w, h=h, fs=26, minor=4, reads=reads)


def sunflower(reads=(), w=520, h=380):
    return lgraph(WK, 90, 10, [(SUN, LINE1, "")], "week", "height (cm)", w=w, h=h, fs=26, minor=2, reads=reads)


def temps(w=640, h=360):
    return lgraph(M6, 40, 5, [(DOHA, LINE2, "Doha"), (LON, LINE1, "London")], "month", "temperature (°C)", w=w, h=h, fs=26, key=True)


DIFF = fr("{B} − {B} = {B}")

WARM4 = [
    calc("72 ÷ 8 =", "9", "Divide", "fluency"),
    Wm("The data is 20, 40, 65 and 80. Circle the best scale." + mc(["1s", "10s", "100s"]), "b) 10s",
       "The data is 20, 40, 65 and 80. Which scale is best: 1s, 10s or 100s?", "Statistics", "last week"),
    calc("642 − 318 =", "324", "Subtract", "last month"),
    Wm("Complete the pattern." + fr("8, 14, 20, {B}"), "26", "Complete: 8, 14, 20, ___", "Number", "last term"),
]

L = dict(
    id="G4_Read_and_interpret_line_graphs", warm_h=30, check_h=46,
    tools=["ruler", "grid", "numberline"],
    grade="Grade 4",
    title="Read and interpret line graphs",
    ican="I can read a line graph and find differences.",
    ccss="5.G.A.2",
    wrm="WRM Year 5 · Spring Block 5 · Step 2",
    prereq=[
        dict(q="Count in 500s." + fr("0, 500, 1,000, {B}, {B}"), a="1,500, 2,000", slide="Count in 500s: 0, 500, 1,000, ___, ___"),
        dict(q='<p class="big">2,500 − 1,000 =</p>', a="1,500", slide="2,500 − 1,000 = ___", calc=True),
        dict(q=f'Find the height at week 3.{vis(G(lgraph(["0", "1", "2", "3"], 60, 20, [([0, 20, 40, 60], LINE1, "")], "week", "height (cm)", w=440, h=320, fs=30), 5))}{fr("{B} cm")}', a="60 cm",
             slide="Go up from week 3 to the line, then across. What is the height?"),
    ],
    intro=dict(
        vocab=[("read off", "go up to the line, then across to find a value"), ("estimate", "a careful guess between 2 lines"),
               ("difference", "how much more: read 2 values and subtract")],
        svg=P(cars(reads=[(0, 1000), (2, 2500)])),
        rule="Go up from the axis to the line. Then go across. Use a ruler. For a difference, read 2 values and subtract.",
        stem="At ___, the graph reads ___. At ___, it reads ___. The difference is ___.",
    ),
    ido=[
        dict(wide=True, multistep=False, prompt="Find how many more cars were sold in March than in January.",
             svg=G(cars(reads=[(0, 1000), (2, 2500)], w=640), 4.5), work=DIFF, a="2,500 − 1,000 = 1,500 more cars"),
        dict(prompt="Estimate the heart rate at 2 and a half minutes.", svg=G(heart(reads=[(2.5, 80)])), work=fr("about {B}"),
             a="about 80 (between 75 and 85)"),
    ],
    wedo=[
        dict(multistep=False, prompt="Find how much the heart rate went up from minute 0 to minute 1.", svg=G(heart(), 4.5), work=DIFF,
             a="70 − 60 = 10"),
        dict(wide=True, multistep=False, prompt="Find how much warmer Doha is than London in April.", svg=G(temps(), 4.5), work=DIFF,
             a="30 − 10 = 20 °C"),
        dict(prompt="Tiny says: “The sunflower is 75 cm at week 4.” Circle Yes or No. Explain why.", svg=G(sunflower()),
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + lines(1), a="No. At week 4 it is 70 cm."),
        dict(wide=True, prompt="Look at the sunflower graph. Circle all that are true.", svg=G(sunflower(w=600, h=320), 4.5),
             work=mc(["It grows every week.", "Week 2 to 3 is the biggest growth.", "It is 90 cm at week 6.", "Week 5 to 6 it grows 5 cm."]),
             a="a), b) and d)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the height at week 5.", svg=G(sunflower(), 7), work=fr("{B} cm"), a="80"),
        dict(stars=1, prompt="Find the cars sold in April.", svg=G(cars(), 5.5), work=fr("{B} cars"), a="3,000"),
        dict(stars=1, prompt="Circle the month with the fewest car sales.", svg=G(cars(), 4), work=mc(["Jan", "Feb", "May"]), a="a) Jan"),
        dict(stars=2, multistep=False, prompt="Find how much the heart rate went up from minute 3 to minute 4.", svg=G(heart()), work=DIFF,
             a="100 − 85 = 15"),
        dict(stars=2, prompt="Count the months when Doha is above 25 °C.", svg=G(temps()), work=fr("{B} months"), a="3 months (Apr, May, Jun)"),
        dict(stars=2, wide=True, prompt="Look at the temperature graph. Circle True or False for each one.",
             svg=G(temps(), 4.5),
             work=tf_rows("London is warmer than Doha in March.", "Doha is 35 °C in June.", "Both lines go up every month."),
             a="False. True. False."),
        dict(stars=3, prompt="Estimate the height at week 4 and a half. Explain why it is an estimate.", svg=G(sunflower()),
             work=fr("about {B} cm") + lines(1), a="About 75 cm. There is no reading at 4 and a half weeks, only between 70 and 80."),
        dict(stars=3, work=True, multistep=True,
             prompt="March has 2,500 car sales. April has 3,000. June has half of April. Find the total for March, April and June.",
             a="June: 3,000 ÷ 2 = 1,500. Total: 2,500 + 3,000 + 1,500 = 7,000 cars."),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="The heart rate is 100 at minute 8 and 95 at minute 9. Find how much it falls.", work=DIFF,
             a="100 − 95 = 5"),
        dict(wide=True, prompt="Can you read the exact heart rate at 2 and a half minutes? Circle Yes or No. Explain why.",
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + lines(1), a="No. There is no reading there, only an estimate."),
    ],
)
L["student_intro"] = "In this lesson we will read line graphs, find differences and estimate."

L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 5 · Step 2 · Read and interpret line graphs"
L["guide_url"] = "https://drive.google.com/file/d/19pdP0euqz16m3hnyqWEguJChv6QMy3AL/view"
L["guide"] = guide(
    one="Read a line graph by ruling a line up to the graph and across to the axis, then compare, subtract or estimate: “At ___, the graph reads ___; at ___, it reads ___; the difference is ___.”",
    dnm="Rule the lines; never read by eye. Know what each grid line is worth. Between 2 readings you can only estimate, and say why.",
    model="A ruler on the graph: up from the axis to the line, then across to the scale. Mark both readings, then subtract.",
    avoid="Treating an estimate as exact. Reading the wrong line on a graph with 2 lines.",
    strands=["divide (fluency)", "statistics (last week)", "subtract (last month)", "patterns (last term)"],
    checks=["Count in 500s.", "2,500 − 1,000.", "Read a value from a graph: week 3."],
    gate="if reading a single point is not secure, stay with 1-point readings (the instructional assistant pre-teach) before differences.",
    vocab=[("read off", "go up to the line, then across to find a value"), ("estimate", "a careful guess between 2 lines"),
           ("difference", "how much more: read 2 values and subtract")],
    words=["“Go up from the axis to the line, then across.”", "“What is each line worth?”", "“Read both, then subtract.”",
           "“Is there a point here? Then we can only estimate.”", "“Which line is Doha? Trace only that line.”"],
    routine="Put a ruler up from the axis to the line. Turn it across to the scale. Read and write the value. For a difference: do it twice, then subtract.",
    route=["Read the title and both axes: what does the graph show?", "Read 1 point with ruled lines.", "Read 2 points and subtract.",
           "Estimate between 2 points and say why.", "Interpret: highest, lowest, rises, falls; compare 2 lines."],
    ido_watch=["<b>Reads by eye:</b> “Rule the line. Where does it meet the scale?”", "<b>Calls an estimate exact:</b> “Is there a point at 2 and a half? Then it is about.”"],
    talk="Partner A says “At March, the graph reads ___.” Partner B checks with a ruler and says “At January, it reads ___. The difference is ___.” Swap.",
    wedo_watch=["<b>Agrees with Tiny:</b> “What is each small line worth? Is the point on 75?”", "<b>Reads the wrong line:</b> “Which color is London? Trace it.”",
                "<b>Circles only 1:</b> “Circle all. Check every sentence.”"],
    stuck="Give a ruler. Read 1 point only. Then the second. Then subtract.",
    indep="Check every student's first ★ problem within 2 minutes. A ruler for every student. Read each question aloud.",
    skip="Protect: read 1 point; read 2 points and subtract. Leave the ★★★ problems until reading is secure.",
    exits=["100 at minute 8, 95 at minute 9: reads and subtracts (5).", "2 and a half minutes: knows it can only be an estimate."],
    show="Show the car sales graph. “Rule the lines. How many more cars in March than in January?” (2,500 − 1,000 = 1,500.)",
    stems="“At ___, the graph reads ___.” “The difference is ___.” “It is an estimate because ___.” “The highest is ___.”",
    support="Rulers, a strip of paper to mark the scale, a number line for counting the scale, colored pencils for 2 lines.",
)
finish_warm(L, WARM4, "Place value counters for box 1; a number line for boxes 2 and 3; count on a number line for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: read off, estimate and difference.",
                      point="Each point on the line is a pair: a time and an amount. Ruled lines take us from the time to the amount exactly. Between points we can only estimate.",
                      ell="Slide a ruler up, then across: “read off.” Wave a hand: “about … estimate.” Hold 2 towers: “difference.” Students copy and echo.",
                      student="“At March, the graph reads 2,500. At January, it reads 1,000. The difference is 1,500.” Choral, partner, alone.",
                      tier2="Put a ruler on the graph. Read 1 point. Write it. Then read the next one.",
                      watch="Reading by eye. Response: “Rule the line. Where does it meet the scale?”")

attach(L, {
    "prereq": [
        N("In this problem we count in 500s.", "Equal jumps of 500: the car sales scale counts like this.", ["Say 0, 500, 1,000.", "Add 500 each time."],
          "Frame: “1,500, 2,000.”", "Jump on a number line.", "Writing 1,100. Response: “Each jump is 500.”", tools=[NL(0, 3500, 500)]),
        N("In this problem we subtract.", "The difference between 2 readings: 2,500 − 1,000 = 1,500.", ["Take 1 thousand from 2 thousand.", "Keep the 500."],
          "Frame: “The difference is 1,500.”", "Use place value counters.", "Writing 3,500. Response: “Difference means subtract.”"),
        N("In this problem we read a point.", "Up from week 3 to the line, then across to 60. Each line on the scale is 20.", ["Go up from week 3.", "Go across.", "Read 60."],
          "Frame: “At week 3, the graph reads 60.”", "Trace with a ruler.", "Reading 3. Response: “Read the scale up the side.”",
          stuck="Gate: if reading 1 point is not secure, practice single readings first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we find a difference.", "Read March (2,500) and January (1,000) with ruled lines; the difference is 2,500 − 1,000 = 1,500.",
          ["Rule up from January, across: 1,000.", "Rule up from March, across: 2,500.", "Subtract."],
          "Frame: “At March, the graph reads 2,500. At January, it reads 1,000.”", "Use a ruler.", "Adding them. Response: “How many more: subtract.”",
          say="“Read both, then subtract.”", tools=[RU, NL(0, 3500, 500)]),
        N("In this problem we estimate.", "There is no point at 2 and a half, so we read where the line is: between 75 and 85, about 80.",
          ["Find halfway between 2 and 3.", "Rule up to the line.", "Rule across: about 80."], "Frame: “It is about 80.”",
          "Use a ruler.", "Saying exactly 80. Response: “Is there a point here? Then it is about.”",
          say="“Is there a point here? Then we can only estimate.”", tools=[RU]),
    ],
    "wedo": [
        N("In this problem we find a rise.", "Read minute 0 (60) and minute 1 (70). 70 − 60 = 10. Each small line is worth 5.", ["Read minute 0.", "Read minute 1.", "Subtract."],
          "Frame: “The difference is 10.”", "Use a ruler.", "Reading 65 for 70. Response: “Each small line is worth 5. Count up in 5s.”", tools=[RU]),
        N("In this problem we compare 2 lines.", "Read April on each line: Doha 30, London 10. 30 − 10 = 20.", ["Find the Doha line.", "Read April.", "Read London at April.", "Subtract."],
          "Frame: “Doha is 20 degrees warmer.”", "Trace each line in its color.", "Reading the wrong line. Response: “Which color is Doha?”", tools=[RU]),
        N("In this problem we check what Tiny says.", "Each small line is 5 cm. The week 4 point is on 70, not 75.", ["Read week 4.", "It is 70.", "Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Use a ruler.", "Agreeing with Tiny. Response: “Is the point on 75?”", tools=[RU]),
        N("In this problem we check 4 sentences.", "The line always goes up (grows every week); the biggest jump is week 2 to 3 (25 cm); week 5 to 6 is 80 to 85: 5 cm; week 6 is 85, not 90.",
          ["Read 1 sentence.", "Check it on the graph.", "Circle every true one."], "Frame: “a is true because ___.”", "Check each one with a ruler.",
          "Circling only 1. Response: “Circle all that are true.”"),
    ],
    "youdo": [
        N("In this problem we read a point.", "★ Up from week 5, across: 80.", ["Rule up from week 5.", "Rule across.", "Read it."],
          "Frame: “At week 5, the graph reads 80.”", "Use a ruler.", "Reading 75. Response: “Each small line is 5. Count up from 70.”", tell="“Use a ruler both ways.”", tools=[RU]),
        N("In this problem we read a point.", "★ Up from April, across: 3,000.", ["Rule up from April.", "Rule across.", "Read it."],
          "Frame: “In April, 3,000 cars.”", "Use a ruler.", "Reading 2,500. Response: “Check the scale: 500s.”", tell="“The scale goes up in 500s.”", tools=[RU]),
        N("In this problem we find the lowest point.", "★ The lowest point is January: 1,000.", ["Find the lowest point.", "Read its month."],
          "Frame: “The fewest cars were in January.”", "Point to the bottom.", "Circling May. Response: “Which is lower: January or May?”",
          tell="“Fewest means the lowest point.”"),
        N("In this problem we find a rise.", "★★ Minute 3 reads 85, minute 4 reads 100. 100 − 85 = 15.", ["Read minute 3.", "Read minute 4.", "Subtract."], "Frame: “The difference is 15.”",
          "Use a ruler.", "Reading 80 for 85. Response: “What is each small line worth? 5.”", tell="“Read both. Then subtract.”", tools=[RU]),
        N("In this problem we count months.", "★★ Rule a line across at 25: Doha is above it in April, May and June. March is on 25, not above.", ["Rule across at 25.", "Find Doha points above it.", "Count."],
          "Frame: “Doha is above 25 in ___ months.”", "Lay a ruler at 25.", "Counting London. Response: “Which color is Doha?”",
          tell="“Rule a line at 25.”", tools=[RU]),
        N("In this problem we check 3 sentences.", "★★ London is colder; Doha is 35 in June; the lines stay flat some months (Doha Jan to Feb, London Mar to Apr), so they do not go up every month.", ["Read 1 sentence.", "Check it on the graph.", "Circle True or False."],
          "Teach True = right, False = not right.", "Check each with a ruler.", "Calling sentence 1 true. Response: “Which line is higher in March?”",
          tell="“Check each line's color.”"),
        N("In this problem we estimate and explain.", "★★★ Halfway between 70 and 80: about 75. No point there, so it is an estimate.",
          ["Find halfway between weeks 4 and 5.", "Rule up and across.", "Write about 75.", "Explain why."], "Frame: “It is an estimate because ___.”",
          "Use a ruler.", "Saying exactly. Response: “Is there a point at 4 and a half?”", tell="“No point means estimate.”",
          reveals="Knows estimate vs exact. Skip if overloaded.", tools=[RU]),
        N("In this problem we solve a 2-step problem.", "★★★ Half of 3,000 is 1,500. 2,500 + 3,000 + 1,500 = 7,000.", ["Find June: 3,000 ÷ 2.", "Add March, April and June."],
          "Frame: “The total is ___ cars.”", "Write each step on the grid.", "Adding 3,000 for June. Response: “June is half of April.”",
          tell="“Step 1: June. Step 2: add.”", reveals="Uses readings in a 2-step problem. Skip if overloaded.", tools=[NL(0, 3500, 500)]),
    ],
    "exit": [
        N("In this problem we find a fall.", "100 − 95 = 5.", ["Subtract."], "Read the question aloud.", "Read aloud.",
          "Adding. Note it; reteach difference.", reveals="Reads 2 points and subtracts."),
        N("In this problem we explain.", "No: only an estimate.", ["Is there a point?"], "Read the question aloud.", "Read aloud.",
          "Saying yes. Note it for tomorrow.", reveals="Knows exact vs estimate."),
    ],
})
big_boxes(L)
finish(L)


# ---------- QA qw5 b06 (27 Nov): tools pre-loaded with each problem's numbers, Visual / concrete support cards,
# warm-up teacher notes (Tim's requests 1, 2, 3, 9). Steps written "1. .. 2. .." become a numbered list.
import re as _re
from lessons import _gd as _g26


def _steps_ol(h):
    def fix(m):
        t = m.group(1)
        if not t.startswith("1. "): return m.group(0)
        parts, pos, i = [], 3, 1
        while True:
            j = t.find(f" {i + 1}. ", pos)
            if j < 0: parts.append(t[pos:].strip()); break
            parts.append(t[pos:j].strip()); pos = j + len(f" {i + 1}. "); i += 1
        if len(parts) < 2: return m.group(0)
        return "<h4>How to do it</h4><ol>" + "".join(f"<li>{x}</li>" for x in parts) + "</ol>"
    return _re.sub(r"<h4>How to do it</h4><p>(.*?)</p>", fix, h, flags=_re.S)


def _sup(p, tools, concrete, visual, say, ideas=None):
    """Set this problem's tools (pre-loaded with its numbers; replaces a generic Tools row) and add its Visual /
    concrete support card."""
    g = _re.sub(r'<div class="gtools" data-tools="[^"]*"></div>', "", _steps_ol(p.get("guide", "")))
    ol = lambda v: [_re.sub(r"^\d+\.\s+", "", x) for x in v] if isinstance(v, list) else v    # the card numbers its lists
    p["guide"] = g + _g26(tools=tools, support=dict(concrete=ol(concrete), visual=ol(visual), say=say, ideas=ideas, tools=tools))


def _warm(L, guides):
    """Teacher notes for the 4 warm-up boxes (the sheet view reads each box's own guide)."""
    L["warm4_guides"] = guides
    guides = [_re.sub(r"<li>\d+\.\s+", "<li>", g) for g in guides]          # the lists number themselves
    L["warm4_guides"] = guides
    for w, g in zip(L["warm4"], guides): w["guide"] = g

DT = lambda title, cols, vals, row: {"k": "datatable", "title": title, "cols": cols, "rows": [row], "data": [vals]}
T_CARS = DT("Cars sold", MON, CARS, "cars")
T_HR = DT("Heart rate", MIN, HR, "heart rate")
T_SUN = DT("Sunflower height (cm)", WK, SUN, "height")
T_TMP = {"k": "datatable", "title": "Temperature (°C)", "cols": M6, "rows": ["Doha", "London"], "data": [DOHA, LON]}
RULE = ["1. Put a ruler up from the axis to the line.", "2. Turn the ruler across to the scale.", "3. Read the number. Write it."]


def _read(p, tools, label, value, extra=None):
    _sup(p, tools, RULE + ([extra] if extra else []),
         [f"1. Draw a dashed line up from {label} to the point.", "2. Draw a dashed line across to the scale.",
          f"3. Count up the scale in its steps to {value}."],
         f"“Go up from {label} to the line, then across: {value}.” The point is a pair: a time and an amount.")


def _diff(p, tools, a_lab, a, b_lab, b):
    big_, small = max(a, b), min(a, b)
    _sup(p, tools + [{"k": "barmodel", "mode": "compare", "bars": [{"label": a_lab, "value": a}, {"label": b_lab, "value": b}], "diff": "?", "answer": big_ - small}],
         [f"1. Rule up and across at {a_lab}: {a}.", f"2. Rule up and across at {b_lab}: {b}.",
          f"3. Make 2 towers of cubes, 1 cube for each step of the scale. Line them up. The extra part is the difference."],
         ["1. Draw a compare bar model with the 2 readings.", f"2. The difference is the gap: {big_} − {small} = {big_ - small}."],
         "“Difference means how much more. We read both, then subtract.”")


_read(L["prereq"][2], [{"k": "ruler", "unit": "cm", "length": 15}, {"k": "numberline", "from": 0, "to": 60, "step": 20, "labels": "all", "marks": [60]}],
      "week 3", 60)
_sup(L["prereq"][0], [NL(0, 3500, 500) | {"marks": [1500, 2000]}],
     ["1. Lay 7 strips of paper end to end. Label them 500, 1,000, 1,500 ...", "2. Count along: 500 more each time."],
     ["1. Draw a number line from 0 to 3,500 in jumps of 500.", "2. Write the next 2 numbers: 1,500, 2,000."],
     "“2 jumps of 500 make 1,000. Each jump adds 500.”")
_sup(L["prereq"][1], [{"k": "column", "op": "-", "a": 2500, "b": 1000}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": 2500}],
     ["1. Make 2,500 with place value counters: 2 thousands, 5 hundreds.", "2. Take away 1 thousand.", "3. Count what is left: 1,500."],
     ["1. Draw a bar of 2,500.", "2. Mark a part of 1,000. The other part is 1,500."], "“We take 1 thousand away. The 5 hundreds stay.”")
_diff(L["ido"][0], [T_CARS], "March", 2500, "January", 1000)
_sup(L["ido"][1], [T_HR, {"k": "numberline", "from": 75, "to": 85, "step": 5, "labels": "all", "marks": [80]}],
     ["1. Put a ruler up from halfway between 2 and 3 minutes.", "2. Turn it across: it meets the scale near 80.",
      "3. Say “about 80”: there is no point there."],
     ["1. Draw a number line from 75 to 85.", "2. Halfway between 75 and 85 is 80."],
     "“We only know the points. Between 2 points the line shows about how much.”")
_diff(L["wedo"][0], [T_HR], "minute 1", 70, "minute 0", 60)
_diff(L["wedo"][1], [T_TMP], "Doha", 30, "London", 10)
_read(L["wedo"][2], [T_SUN, {"k": "numberline", "from": 60, "to": 80, "step": 5, "labels": "all", "marks": [70, 75]}], "week 4", 70,
      "4. Compare with Tiny: 70 is not 75.")
_sup(L["wedo"][3], [T_SUN, {"k": "barchart", "cats": ["wk 1", "wk 2", "wk 3", "wk 4", "wk 5", "wk 6"], "vals": [15, 20, 25, 10, 10, 5], "title": "Growth each week (cm)", "step": 5}],
     ["1. Read each week with a ruler: 0, 15, 35, 60, 70, 80, 85.", "2. Find the growth each week: 15, 20, 25, 10, 10, 5.",
      "3. Check each sentence with these numbers."],
     ["1. Make a table of the readings.", "2. The steepest part of the line is the biggest growth: week 2 to 3."],
     "“A steeper line means more growth in that week.”")
_read(L["youdo"][0], [T_SUN, RU], "week 5", 80)
_read(L["youdo"][1], [T_CARS, NL(0, 3500, 500) | {"marks": [3000]}], "April", "3,000")
_sup(L["youdo"][2], [T_CARS],
     ["1. Put a ruler flat across the graph at the bottom.", "2. Slide it up until it touches the first point: January."],
     ["1. Write the readings in a table: 1,000, 2,000, 2,500, 3,000, 2,000.", "2. The lowest point is the smallest number."],
     "“Fewest cars is the lowest point on the line.”")
_diff(L["youdo"][3], [T_HR], "minute 4", 100, "minute 3", 85)
_sup(L["youdo"][4], [T_TMP, {"k": "numberline", "from": 0, "to": 40, "step": 5, "labels": "all", "marks": [25]}],
     ["1. Lay a ruler across at 25 °C.", "2. Touch each red Doha point above the ruler.", "3. Count them: April, May, June."],
     ["1. Write Doha's readings: 20, 20, 25, 30, 35, 35.", "2. Circle the numbers above 25. March is on 25, not above."],
     "“Above 25 means more than 25. 25 is not above 25.”")
_sup(L["youdo"][5], [T_TMP],
     ["1. Trace the London line with a blue pencil, Doha with red.", "2. For each sentence, put a ruler on that month and read both lines."],
     ["1. Write both lines in a table.", "2. Compare the numbers month by month: flat parts do not go up."],
     "“A flat part of the line means no change.”")
_sup(L["youdo"][6], [T_SUN, {"k": "numberline", "from": 70, "to": 80, "step": 5, "labels": "all", "marks": [75]}],
     ["1. Put a ruler up from halfway between week 4 and week 5.", "2. Turn it across: it meets the scale about 75.",
      "3. Say why: there is no point at 4 and a half."],
     ["1. Draw a number line from 70 to 80.", "2. Halfway is 75."], "“The line between 2 points is about, not exact.”")
_sup(L["youdo"][7], [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [2500, 3000, 1500], "labels": ["March", "April", "June"], "answer": 7000},
                     {"k": "column", "op": "+", "a": 2500, "b": 3000}],
     ["1. Fold a strip for April (3,000) in half: June is 1,500.", "2. Lay the 3 strips end to end: 2,500, 3,000, 1,500.", "3. Add: 7,000."],
     ["1. Draw a bar model with 3 parts.", "2. Write the total above: 7,000."], "“Step 1: find June. Step 2: add the 3 months.”")
_diff(L["exit"][0], [T_HR], "minute 8", 100, "minute 9", 95)
_sup(L["exit"][1], [T_HR, {"k": "numberline", "from": 75, "to": 85, "step": 5, "labels": "all"}],
     ["1. Put a ruler up from 2 and a half minutes.", "2. There is no point there: we can only say about 80."],
     ["1. Point to the dots: they are the readings.", "2. Between the dots we estimate."], "“No point means no exact reading. We estimate.”")

from defs._yb61 import gd as _gw
_warm(L, [
    _gw(intro="In this box we divide 72 by 8.", point="72 ÷ 8 asks how many 8s make 72. 8 × 9 = 72, so 72 ÷ 8 = 9.",
        steps=["Think: 8 times what is 72?", "Count in 8s: 8, 16 ... 72.", "9 groups."], ell="Frame: “72 divided by 8 is ___.”",
        tier2="Multiplication chart: column 8, find 72.", watch="Writing 8 or 7. Response: “Check: 8 × 9 = 72.”",
        tools=[{"k": "multchart", "col": 8, "row": 9}, {"k": "equalgroups", "groups": 9, "each": 8, "total": 72}],
        support=dict(concrete=["1. Take 72 counters.", "2. Put them in groups of 8.", "3. Count the groups: 9."],
                     visual=["1. Draw an array of 9 rows of 8.", "2. Count the rows."], say="“72 ÷ 8 = 9 because 9 groups of 8 make 72.”",
                     tools=[{"k": "array", "rows": 9, "cols": 8, "showTotal": True}])),
    _gw(intro="In this box we choose a scale for some data.", point="Counting in 10s reaches 80 in 8 steps. 1s needs too many lines; 100s is too big to read 20.",
        steps=["Look at the biggest number: 80.", "Count in 10s to 80.", "Circle 10s."], ell="Frame: “The best scale is ___ because ___.”",
        tier2="Hold up a number line in 10s.", watch="Choosing 100s. Response: “Where is 20 on a scale of 100s?”",
        tools=[{"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "marks": [20, 40, 65, 80]}],
        support=dict(concrete=["1. Lay a strip with marks every 10 up to 80.", "2. Put a counter at 20, 40, 65 and 80."],
                     visual=["1. Draw a scale in 10s from 0 to 80.", "2. Mark the data on it."], say="“10s fits the data in a few clear steps.”",
                     tools=[{"k": "barchart", "cats": ["A", "B", "C", "D"], "vals": [20, 40, 65, 80], "step": 10}])),
    _gw(intro="In this box we subtract 318 from 642.", point="2 ones take away 8 ones needs an exchange: 1 ten for 10 ones.",
        steps=["Line up the digits.", "Exchange 1 ten: 12 − 8 = 4.", "3 − 1 = 2 tens.", "6 − 3 = 3 hundreds: 324."], ell="Frame: “The difference is ___.”",
        tier2="Column method mat with counters.", watch="Writing 336 (8 − 2). Response: “Top digit first: 2 − 8. Exchange a ten.”",
        tools=[{"k": "column", "op": "-", "a": 642, "b": 318}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 642}],
        support=dict(concrete=["1. Make 642 with place value counters.", "2. Exchange 1 ten for 10 ones.", "3. Take away 3 hundreds, 1 ten, 8 ones."],
                     visual=["1. Draw the column method.", "2. Show the exchange: 3 tens, 12 ones."], say="“We exchange a ten so we can take away 8 ones.”",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 642}])),
    _gw(intro="In this box we complete a pattern.", point="Each step adds 6: 8, 14, 20, 26.",
        steps=["Find the jump: 14 − 8 = 6.", "Check: 20 − 14 = 6.", "20 + 6 = 26."], ell="Frame: “The pattern adds ___.”",
        tier2="Number line jumps of 6.", watch="Writing 22 or 30. Response: “What is the jump each time?”",
        tools=[{"k": "numberline", "from": 0, "to": 30, "step": 2, "labels": "all", "jumps": [[8, 14, "+6"], [14, 20, "+6"], [20, 26, "+6"]]}],
        support=dict(concrete=["1. Build towers of 8, 14 and 20 cubes.", "2. Each tower is 6 more.", "3. Build the next: 26."],
                     visual=["1. Draw jumps of 6 on a number line.", "2. Land on 26."], say="“The same jump each time makes a pattern.”",
                     tools=[{"k": "numberline", "from": 0, "to": 30, "step": 2, "labels": "all", "jumps": [[8, 14, "+6"], [14, 20, "+6"], [20, 26, "+6"]]}])),
])

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 4 CCSS: Line graphs are not in the K-5 CCSS (nearest: graphing points, 5.G.A.2)."
