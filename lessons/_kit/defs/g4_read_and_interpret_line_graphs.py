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
HR = [61, 70, 77, 82, 100, 110, 110, 110, 102, 98, 96]
WK = [str(i) for i in range(7)]
SUN = [0, 15, 35, 60, 72, 79, 80]
M6 = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
DOHA = [18, 19, 22, 26, 31, 34]
LON = [5, 6, 8, 11, 14, 17]


def cars(reads=(), w=560, h=360):
    return lgraph(MON, 3500, 500, [(CARS, LINE1, "")], "month", "cars sold", w=w, h=h, fs=26, reads=reads)


def heart(reads=(), w=600, h=360):
    return lgraph(MIN, 120, 20, [(HR, LINE2, "")], "time (minutes)", "heart rate", w=w, h=h, fs=26, minor=2, reads=reads)


def sunflower(reads=(), w=520, h=380):
    return lgraph(WK, 90, 10, [(SUN, LINE1, "")], "week", "height (cm)", w=w, h=h, fs=26, minor=2, reads=reads)


def temps(w=640, h=360):
    return lgraph(M6, 40, 5, [(DOHA, LINE2, "Doha"), (LON, LINE1, "London")], "month", "temperature (°C)", w=w, h=h, fs=26, key=True)


DIFF = fr("{B} − {B} = {B}")

WARM4 = [
    calc("9,000 ÷ 2 =", "4,500", "Divide", "fluency"),
    Wm("The data is 20, 40, 65 and 80. Circle the best scale." + mc(["1s", "10s", "100s"]), "b) 10s",
       "The data is 20, 40, 65 and 80. Which scale is best: 1s, 10s or 100s?", "Statistics", "last week"),
    calc("2,936 − 1,935 =", "1,001", "Subtract", "last month"),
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
        dict(q=f'Find the height at week 3.{vis(G(sunflower(reads=[(3, 60)], w=440, h=320), 5))}{fr("{B} cm")}', a="60 cm",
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
             svg=G(cars(reads=[(0, 1000), (2, 2500)], w=640), 6), work=DIFF, a="2,500 − 1,000 = 1,500 more cars"),
        dict(prompt="Estimate the heart rate at 2 and a half minutes.", svg=G(heart(reads=[(2.5, 80)])), work=fr("about {B}"),
             a="about 80 (between 77 and 82)"),
    ],
    wedo=[
        dict(multistep=False, prompt="Find how much the heart rate went up from minute 0 to minute 1.", svg=G(heart()), work=DIFF,
             a="70 − 61 = 9"),
        dict(wide=True, multistep=False, prompt="Find how much warmer Doha is than London in April.", svg=G(temps(), 6), work=DIFF,
             a="26 − 11 = 15 °C"),
        dict(prompt="Tiny says: “The sunflower is 75 cm at week 4.” Is Tiny right? Explain.", svg=G(sunflower()),
             work=f'<p class="frame">{pick("Yes", "No")}</p>' + lines(1), a="No. At week 4 it is 72 cm, between 70 and 75."),
        dict(wide=True, prompt="Look at the sunflower graph. Circle all that are true.", svg=G(sunflower(w=600, h=320), 4.5),
             work=mc(["It grows every week.", "Week 2 to 3 is the biggest growth.", "It is 90 cm at week 6.", "Week 5 to 6 it grows 1 cm."]),
             a="a), b) and d)"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the height at week 5.", svg=G(sunflower()), work=fr("{B} cm"), a="79"),
        dict(stars=1, prompt="Find the cars sold in April.", svg=G(cars()), work=fr("{B} cars"), a="3,000"),
        dict(stars=1, prompt="Which month had the fewest car sales? Circle one.", svg=None, work=mc(["Jan", "Feb", "May"]), a="a) Jan"),
        dict(stars=2, multistep=False, prompt="Find how much the heart rate went up from minute 3 to minute 4.", svg=G(heart()), work=DIFF,
             a="100 − 82 = 18"),
        dict(stars=2, prompt="In how many months is Doha above 25 °C?", svg=G(temps()), work=fr("{B} months"), a="3 months (Apr, May, Jun)"),
        dict(stars=2, wide=True, prompt="Look at the temperature graph. Circle True or False for each one.",
             svg=G(temps(), 4.5),
             work=tf_rows("London is warmer than Doha in March.", "Doha is 34 °C in June.", "Both lines go up every month."),
             a="False. True. True."),
        dict(stars=3, prompt="Estimate the height at week 4 and a half. Explain why it is an estimate.", svg=G(sunflower()),
             work=fr("about {B} cm") + lines(1), a="About 75 cm. There is no reading at 4 and a half weeks, only between 72 and 79."),
        dict(stars=3, work=True, multistep=True,
             prompt="March has 2,500 car sales. April has 3,000. June has half of April. Find the total for March, April and June.",
             a="June: 3,000 ÷ 2 = 1,500. Total: 2,500 + 3,000 + 1,500 = 7,000 cars."),
    ],
    exit=[
        dict(wide=True, multistep=False, prompt="The heart rate is 102 at minute 8 and 98 at minute 9. Find how much it falls.", work=DIFF,
             a="102 − 98 = 4"),
        dict(wide=True, prompt="Can you know the exact heart rate at 2 and a half minutes? Explain.",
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
    gate="if reading a single point is not secure, stay with 1-point readings (the TA pre-teach) before differences.",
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
    exits=["102 at minute 8, 98 at minute 9: reads and subtracts (4).", "2 and a half minutes: knows it can only be an estimate."],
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
        N("In this problem we read a point.", "Up from week 3 to the line, across to 60: the dashed lines show the path.", ["Go up from week 3.", "Go across.", "Read 60."],
          "Frame: “At week 3, the graph reads 60.”", "Trace with a ruler.", "Reading 3. Response: “Read the scale up the side.”",
          stuck="Gate: if reading 1 point is not secure, practice single readings first.", tools=[RU]),
    ],
    "ido": [
        N("In this problem we find a difference.", "Read March (2,500) and January (1,000) with ruled lines; the difference is 2,500 − 1,000 = 1,500.",
          ["Rule up from January, across: 1,000.", "Rule up from March, across: 2,500.", "Subtract."],
          "Frame: “At March, the graph reads 2,500. At January, it reads 1,000.”", "Use a ruler.", "Adding them. Response: “How many more: subtract.”",
          say="“Read both, then subtract.”", tools=[RU, NL(0, 3500, 500)]),
        N("In this problem we estimate.", "There is no point at 2 and a half, so we read where the line is: between 77 and 82, about 80.",
          ["Find halfway between 2 and 3.", "Rule up to the line.", "Rule across: about 80."], "Frame: “It is about 80.”",
          "Use a ruler.", "Saying exactly 80. Response: “Is there a point here? Then it is about.”",
          say="“Is there a point here? Then we can only estimate.”", tools=[RU]),
    ],
    "wedo": [
        N("In this problem we find a rise.", "Read minute 0 (61) and minute 1 (70). 70 − 61 = 9.", ["Read minute 0.", "Read minute 1.", "Subtract."],
          "Frame: “The difference is 9.”", "Use a ruler.", "Reading 60. Response: “Each small line is worth 10. 61 is just above 60.”", tools=[RU]),
        N("In this problem we compare 2 lines.", "Read April on each line: Doha 26, London 11. 26 − 11 = 15.", ["Find the Doha line.", "Read April.", "Read London at April.", "Subtract."],
          "Frame: “Doha is 15 degrees warmer.”", "Trace each line in its color.", "Reading the wrong line. Response: “Which color is Doha?”", tools=[RU]),
        N("In this problem we check what Tiny says.", "Each small line is 5 cm. The week 4 point is below 75: 72.", ["Read week 4.", "It is 72.", "Tiny is not right."],
          "Frame: “Tiny is not right because ___.”", "Use a ruler.", "Agreeing with Tiny. Response: “Is the point on 75?”", tools=[RU]),
        N("In this problem we check 4 sentences.", "The line always goes up (grows every week); the biggest jump is week 2 to 3 (25 cm); week 5 to 6 is 1 cm.",
          ["Read 1 sentence.", "Check it on the graph.", "Circle every true one."], "Frame: “a is true because ___.”", "Check each one with a ruler.",
          "Circling only 1. Response: “Circle all that are true.”"),
    ],
    "youdo": [
        N("In this problem we read a point.", "★ Up from week 5, across: 79.", ["Rule up from week 5.", "Rule across.", "Read it."],
          "Frame: “At week 5, the graph reads 79.”", "Use a ruler.", "Reading 80. Response: “Is it on the line or below?”", tell="“Use a ruler both ways.”", tools=[RU]),
        N("In this problem we read a point.", "★ Up from April, across: 3,000.", ["Rule up from April.", "Rule across.", "Read it."],
          "Frame: “In April, 3,000 cars.”", "Use a ruler.", "Reading 2,500. Response: “Check the scale: 500s.”", tell="“The scale goes up in 500s.”", tools=[RU]),
        N("In this problem we find the lowest point.", "★ The lowest point is January: 1,000.", ["Find the lowest point.", "Read its month."],
          "Frame: “The fewest cars were in January.”", "Point to the bottom.", "Circling May. Response: “Which is lower: January or May?”",
          tell="“Fewest means the lowest point.”"),
        N("In this problem we find a rise.", "★★ 100 − 82 = 18.", ["Read minute 3.", "Read minute 4.", "Subtract."], "Frame: “The difference is 18.”",
          "Use a ruler.", "Reading 80. Response: “What is each line worth?”", tell="“Read both. Then subtract.”", tools=[RU]),
        N("In this problem we count months.", "★★ Rule a line across at 25: Doha is above it in April, May and June.", ["Rule across at 25.", "Find Doha points above it.", "Count."],
          "Frame: “Doha is above 25 in ___ months.”", "Lay a ruler at 25.", "Counting London. Response: “Which color is Doha?”",
          tell="“Rule a line at 25.”", tools=[RU]),
        N("In this problem we check 3 sentences.", "★★ London is colder; Doha is 34 in June; both lines rise each month.", ["Read 1 sentence.", "Check it on the graph.", "Circle True or False."],
          "Teach True = right, False = not right.", "Check each with a ruler.", "Calling sentence 1 true. Response: “Which line is higher in March?”",
          tell="“Check each line's color.”"),
        N("In this problem we estimate and explain.", "★★★ Halfway between 72 and 79: about 75. No point there, so it is an estimate.",
          ["Find halfway between weeks 4 and 5.", "Rule up and across.", "Write about 75.", "Explain why."], "Frame: “It is an estimate because ___.”",
          "Use a ruler.", "Saying exactly. Response: “Is there a point at 4 and a half?”", tell="“No point means estimate.”",
          reveals="Knows estimate vs exact. Skip if overloaded.", tools=[RU]),
        N("In this problem we solve a 2-step problem.", "★★★ Half of 3,000 is 1,500. 2,500 + 3,000 + 1,500 = 7,000.", ["Find June: 3,000 ÷ 2.", "Add March, April and June."],
          "Frame: “The total is ___ cars.”", "Write each step on the grid.", "Adding 3,000 for June. Response: “June is half of April.”",
          tell="“Step 1: June. Step 2: add.”", reveals="Uses readings in a 2-step problem. Skip if overloaded.", tools=[NL(0, 3500, 500)]),
    ],
    "exit": [
        N("In this problem we find a fall.", "102 − 98 = 4.", ["Subtract."], "Read the question aloud.", "Read aloud.",
          "Adding. Note it; reteach difference.", reveals="Reads 2 points and subtracts."),
        N("In this problem we explain.", "No: only an estimate.", ["Is there a point?"], "Read the question aloud.", "Read aloud.",
          "Saying yes. Note it for tomorrow.", reveals="Knows exact vs estimate."),
    ],
})
big_boxes(L)
finish(L)
