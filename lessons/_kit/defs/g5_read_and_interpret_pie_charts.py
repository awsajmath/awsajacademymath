"""Grade 5 · Read and interpret pie charts (G5 W36).
Sources: WRM Year 6 Spring Block 6 (Statistics) Step 3 teaching slides, worksheet, answers, true or false, TA pre-teach
and its Guide D teaching guide (Curriculum Hub). The whole pie chart is the total; each sector is a fraction of the
total; count equal parts (or compare with a half and a quarter) to read the fraction, then find that fraction of the
total. Work back from one sector to the total. Compare two charts only by finding the amounts (different totals).
Pictures are our own: pie charts with equal-part lines and a key. Simplified for Grade 5 (SPED / ELL).
Test formats practised: 4-option multiple choice, circle all that apply, True / False, "Explain why", multi-step
problems with their own working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import raw_row, N, attach, finish_warm, guide, gd, big, fr, frs, pick, TF, wq, Wm, calc, mc
from defs._yb24 import finish
from defs._yb70_geo import pie

FR_T = lambda den, sh: {"k": "fractionbar", "den": den, "shaded": sh}
GRID_T = {"k": "grid", "cols": 12, "rows": 8}
TAB_T = lambda rows, data, cols=("Number",): {"k": "datatable", "cols": list(cols), "rows": rows, "data": data}
NOTE = "Write the fraction. Then find that fraction of the total."

# pictures
SPORT = pie([60, 30, 10], ["football", "basketball", "swimming"], inner=["", "", ""], r=140)
COLORS = pie([3, 1, 1], ["blue", "red", "green"], div=5, r=140, shade=["#5fb5ee", "#ef7f6c", "#8fd18a"])
JUICE = pie([4, 2, 1, 1], ["mango", "orange", "apple", "lemon"], div=8, r=140, shade=["#ffd84d", "#f6a04d", "#8fd18a", "#fff3a6"])
TREES = pie([1, 3, 2], ["palm", "ghaf", "sidra"], div=6, inner=["5", "", ""], r=140, shade=["#ffd84d", "#8fd18a", "#5fb5ee"])
SCH = lambda t, k=True: pie([3, 2, 2, 1], ["football", "swimming", "running", "basketball"], div=8, r=120, title=t, kfs=34, fs=34, keyed=k)
FRUIT = pie([4, 2, 1, 1], ["banana", "grapes", "apple", "orange"], div=8, r=140, shade=["#ffd84d", "#c59be6", "#8fd18a", "#f6a04d"])
TV = pie([2, 3, 4, 1], ["1 TV", "2 TVs", "3 TVs", "4 TVs"], div=10, r=140)
TRAVEL = pie([4, 2, 1, 1], ["walk", "bus", "car", "bike"], div=8, r=140)
BUS = lambda t, k=True: pie([1, 3], ["bus", "walk"], div=4, r=110, title=t, kfs=34, fs=34, shade=["#ffd84d", "#5fb5ee"], keyed=k)
CNT = pie([2, 1, 3], ["red", "blue", "yellow"], div=6, r=140, shade=["#ef7f6c", "#5fb5ee", "#ffd84d"])
TV5 = pie([3, 1, 1], ["1 TV", "2 TVs", "0 TVs"], div=5, r=130)

WARM4 = [
    calc("72 ÷ 8 =", "9", "Division", "fluency"),
    Wm(wq("Find 10% of 250.", None, "{B}"), "25", "10% of 250 = ___", "Percentages", "last week"),
    Wm(wq("Find the missing angle.", None, "130° + {B}° = 180°"), "50", "130° + ___° = 180°", "Angles", "last month"),
    Wm(wq("Find the mean of 3, 5 and 7.", None, "{B}"), "5", "The mean of 3, 5 and 7 = ___", "Statistics", "last term"),
]

L = dict(
    id="G5_Read_and_interpret_pie_charts", warm_h=30, check_h=46,
    tools=["fractionbar", "datatable", "multchart", "grid"],
    grade="Grade 5",
    title="Read and interpret pie charts",
    ican="I can read a pie chart: each sector is a fraction of the total.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 6 · Step 3",
    prereq=[
        calc("3/8 of 56 =", "21", "Fraction of an amount", "check"),
        dict(q=wq("What fraction of the circle is blue?", pie([2, 3], None, div=5, r=80, shade=["#5fb5ee", "white"]), "{B}"),
             a="2/5", slide="What fraction of the circle is blue?"),
        dict(q=wq("Is the blue part more or less than half?", pie([3, 5], None, div=8, r=80, shade=["#5fb5ee", "white"]),
                  pick("more than half", "less than half")), a="less than half (3/8)", slide="Is the blue part more or less than half?"),
    ],
    intro=dict(
        vocab=[("pie chart", "a circle that shows all the data split into parts"), ("sector", "one part (slice) of a pie chart"),
               ("total", "all the data: the whole circle")],
        svg=COLORS,
        rule="The whole circle is the total. Each sector is a fraction of the total. Find that fraction of the total.",
        stem="The total is ___. This sector is ___ of the total. ___ of ___ = ___.",
    ),
    ido=[
        dict(prompt="Children chose a favorite sport. Circle more or less.", svg=SPORT,
             work=fr("1. " + pick("More", "Less") + " than half chose football.") + fr("2. " + pick("More", "Less") + " than a quarter chose swimming."),
             a="1. More. 2. Less.", notes="Football is bigger than half the circle. Swimming is smaller than a quarter."),
        dict(prompt="30 children chose a color. How many chose blue?", svg=COLORS, work=fr("3/5 of 30 = {B}"), a="18",
             notes="5 equal parts. Blue is 3 parts: 3/5. 30 ÷ 5 = 6, 6 × 3 = 18."),
        dict(prompt="56 children chose a juice. How many chose mango or apple?", svg=JUICE,
             work=fr("4/8 + 1/8 = 5/8&nbsp;&nbsp; 5/8 of 56 = {B}"), a="35",
             notes="8 equal parts. 56 ÷ 8 = 7 children in 1 part. Mango and apple are 4 + 1 = 5 parts: 5/8. 5 × 7 = 35."),
    ],
    wedo=[
        dict(prompt="There are 5 palm trees in the park. How many trees are there altogether?", svg=TREES,
             work=fr("Altogether: {B} trees"), a="30",
             notes="Palm is 1 of 6 equal parts. 1 part = 5 trees, so 6 parts = 6 × 5 = 30 trees."),
        dict(prompt="56 children chose a juice. What fraction did NOT choose lemon?", svg=JUICE, work=fr("{B}"), a="7/8",
             notes="Lemon is 1 of 8 parts. The other 7 parts did not: 7/8."),
        dict(wide=True, prompt="School A has 64 children. School B has 96 children. Circle True or False.", svg=raw_row([SCH("School A", False), SCH("School B")], letters=False),
             work=fr("More children chose football at School A.") + TF, a="False. A: 3/8 of 64 = 24. B: 3/8 of 96 = 36.",
             notes="The football sectors look the same (3/8), but the totals are different. Find the amounts: 24 and 36."),
    ],
    youdo=[
        dict(stars=1, prompt="Which fruit did the most children choose? Circle.", svg=FRUIT, work=mc(["banana", "grapes", "apple", "orange"]),
             a="a) banana"),
        dict(stars=1, prompt="What fraction of the children chose grapes?", svg=FRUIT, work=fr("{B}"), a="2/8 = 1/4"),
        dict(stars=1, prompt="Did more or less than a quarter choose apple? Circle.", svg=FRUIT, work=fr(pick("more than a quarter", "less than a quarter")),
             a="less than a quarter (1/8)"),
        dict(stars=2, prompt="1,200 people said how many TVs they have. How many people have 2 TVs?", svg=TV,
             work=fr("3/10 of 1,200 = {B}"), a="360"),
        dict(stars=2, prompt="40 children said how they come to school. Circle ALL the true sentences.", svg=TRAVEL,
             work=mc(["20 children walk.", "10 children come by bus.", "More come by car than by bike.", "Half the children walk."]),
             a="a), b) and d)"),
        dict(stars=2, prompt="1,200 people said how many TVs they have. What fraction have fewer than 3 TVs? Write it in its simplest form.",
             svg=TV, work=fr("{B}"), a="5/10 = 1/2"),
        dict(stars=3, wide=True, prompt="School A has 40 children. School B has 80 children. Mona says: “The bus sectors are the same, so the same number of children come by bus.” Is Mona right? Explain why.",
             svg=raw_row([BUS("School A", False), BUS("School B")], letters=False), work=fr("School A: {B}&nbsp;&nbsp; School B: {B}") + fr(pick("Yes", "No") + ", because") + lines(1),
             a="School A 10, School B 20. No: the totals are different, so 1/4 is a different number.", multistep=True),
        dict(stars=3, prompt="A bag has red, blue and yellow counters. There are 30 red counters. How many yellow counters are there?", svg=CNT,
             work=fr("Yellow: {B} counters"), a="45 (1 part = 15)", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="100 children said how many TVs they have. How many children have 1 TV?", svg=TV5, work=fr("3/5 of 100 = {B}"), a="60"),
        dict(wide=True, prompt="School A has 64 children. School B has 96 children. 3/8 of each school chose football. Circle the school where more children chose football.",
             svg=raw_row([SCH("School A", False), SCH("School B")], letters=False), work=fr("School A: {B}&nbsp;&nbsp; School B: {B}") + fr(pick("School A", "School B")), a="24; 36; School B"),
    ],
)
L["student_intro"] = "In this lesson we will read pie charts. Each sector is a fraction of the total. We find that fraction of the total."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a 10% bar for box 2, a straight-line picture for box 3 and counters for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 3 · Read and interpret pie charts"
L["guide_url"] = "https://drive.google.com/file/d/1cQe2ktKw3nJWuxYpJzujuJAfJ4448DNY/view"
L["guide"] = guide(
    one="The whole pie chart is the total and each sector is a fraction of it: “The total is ___. This sector is ___ of the total. ___ of ___ = ___.”",
    dnm="a sector is a fraction, not a number of people. Bigger sector means more people ONLY when the totals are the same.",
    model="A pie chart with thin lines for equal parts and a key: count the parts, write the fraction, find the fraction of the total.",
    avoid="Comparing sector sizes across 2 charts with different totals; percentages and degrees (next steps).",
    strands=["division (fluency)", "percentages (last week)", "angles (last month)", "mean (last term)"],
    checks=["3/8 of 56 = 21.", "2 of 5 equal parts: 2/5.", "3/8 is less than half."],
    gate="if fraction of an amount is not secure (3/8 of 56), re-teach: divide by the bottom number, multiply by the top number.",
    vocab=[("pie chart", "a circle that shows all the data split into parts"), ("sector", "one part of a pie chart"), ("total", "all the data")],
    words=["“What is the total?”", "“How many equal parts? How many parts is this sector?”", "“More or less than half? Than a quarter?”",
           "“Now find that fraction of the total.”"],
    routine="Name the total, count the equal parts, write the fraction, compare with a half or a quarter, find the fraction of the total.",
    route=["More or less than half, than a quarter (by eye).", "Count equal parts: blue is 3/5. 3/5 of 30 = 18.", "Add 2 sectors: 4/8 + 1/8 of 56.",
           "Work back: 1 part = 5 trees, so 6 parts = 30.", "The fraction that did NOT choose.", "Two charts, different totals: find the amounts."],
    ido_watch=["<b>Reads a sector as a number:</b> “How many equal parts make the whole? So this is ___ of ___.”",
               "<b>Stops at the fraction:</b> “Now find that fraction OF the total.”"],
    talk="Partner A says the fraction of a sector. Partner B finds that fraction of the total. Swap for the next sector.",
    wedo_watch=["<b>Says True for School A:</b> “The totals are different. Find the amounts first.”", "<b>Writes 1/8 for NOT lemon:</b> “Count the parts that are not lemon.”"],
    stuck="Put counters in each equal part: total ÷ number of parts in each. Then count the counters in the sector.",
    indep="Check every student's first ★ problem within 2 minutes. Fraction bars and multiplication charts on the tables.",
    skip="Protect: read the fraction and find the amount (★, ★★ TVs). Leave Mona and the counters (★★★) until finding amounts is secure.",
    exits=["60. Shows: fraction of the total from a pie chart.", "24 and 36, School B. Shows: compares by finding amounts, not by sector size."],
    show="Show the juice chart (56 children). “Apple is 1/8. How many children is that? Show me.” (7.)",
    stems="“The total is ___.” “This sector is ___ of the total.” “___ of ___ = ___.” “It is more / less than half because ___.”",
    support="Fraction bars, paper circles folded into halves and quarters, counters, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: pie chart, sector, total.",
                      point="The whole circle shows all 30 children. Blue fills 3 of the 5 equal parts, so 3/5 of the children chose blue: 3/5 of 30 = 18.",
                      ell="Trace the whole circle: “total”. Point to one slice: “sector”. Students echo each word.",
                      student="“The total is 30. Blue is 3/5 of the total. 3/5 of 30 = 18.” Rehearse: choral, partner, on your own.",
                      tier2="Fold a paper circle into 5 equal parts. Put 6 counters in each part. Count the counters in the blue parts.",
                      watch="Students who say “3” for blue. Response: “3 parts out of 5. That is 3/5 of the total.”")

attach(L, {
    "prereq": [
        N("In this problem we find a fraction of an amount.", "1/8 of 56 is 56 ÷ 8 = 7, so 3/8 is 3 × 7 = 21.", ["56 ÷ 8 = 7.", "7 × 3 = 21."],
          "Frame: “3/8 of 56 = ___.”", "A bar split into 8 parts, 7 in each.", "Writing 7. Response: “That is 1/8. We need 3 parts.”",
          stuck="Gate: if this is not secure, re-teach fraction of an amount first.", tools=[FR_T(8, 3)]),
        N("In this problem we name a fraction of a circle.", "5 equal parts, 2 are blue: 2/5.", ["Count all the parts: 5.", "Count the blue parts: 2."],
          "Frame: “2 out of 5 parts: 2/5.”", "Fraction bar with 5 parts.", "Writing 2/3 (blue to white). Response: “The bottom number is ALL the parts.”",
          tools=[FR_T(5, 2)]),
        N("In this problem we compare with a half.", "Half of 8 parts is 4 parts. 3 parts is less than 4, so less than half.", ["Half of 8 is 4.", "3 is less than 4."],
          "Frame: “3/8 is less than half.”", "Fold a paper circle in half and lay it on the picture.", "Saying more. Response: “How many parts make half?”",
          tools=[FR_T(8, 3)]),
    ],
    "ido": [
        N("In this problem we compare sectors with a half and a quarter.", "A half is 2 quarters of the circle; football is bigger than that line, so more than half.",
          ["Picture a line across the middle.", "Football goes past it: more than half.", "Picture a quarter: swimming is smaller."],
          "Point and say “half”, “quarter”. Frame: “___ than half chose ___.”", "Lay a half and a quarter paper circle on the chart.",
          "Comparing the words, not the sectors. Response: “Look at the size of the sector.”", say="“Is it bigger or smaller than half the circle?”",
          tools=[FR_T(4, 2)]),
        N("In this problem we find how many chose blue.", "The circle is all 30 children. Blue is 3 of 5 equal parts, so 3/5 of 30 = 18.",
          ["Total: 30.", "Blue: 3/5.", "30 ÷ 5 = 6.", "6 × 3 = 18."], "Frame: “3/5 of 30 = 18.”", "Put 6 counters in each part.",
          "Answering 3. Response: “3 parts. How many children in 1 part?”", say="“How many children in 1 part?”", tools=[FR_T(5, 3)]),
        N("In this problem we add 2 sectors.", "1 part is 56 ÷ 8 = 7 children. Mango 4 parts = 28, apple 1 part = 7: 35.",
          ["56 ÷ 8 = 7 in 1 part.", "Mango: 4 × 7 = 28.", "Apple: 7.", "28 + 7 = 35."], "Pre-teach “or” (both groups together). Frame: “___ + ___ = ___.”",
          "Label each part 7.", "Finding mango only. Response: “Mango OR apple: add both.”", tools=[FR_T(8, 5), GRID_T]),
    ],
    "wedo": [
        N("In this problem we find the total from 1 sector.", "Palm is 1 of 6 equal parts and is 5 trees, so each part is 5: 6 × 5 = 30.",
          ["Palm: 1 part = 5.", "6 parts.", "6 × 5 = 30."], "Pre-teach “altogether” (all the trees). Frame: “1 part is 5, so 6 parts is ___.”",
          "Write 5 in every part.", "Answering 5. Response: “That is 1 part. How many parts?”", tools=[FR_T(6, 1)]),
        N("In this problem we find what did NOT choose lemon.", "8 parts in all, 1 is lemon, so 7 parts are not: 7/8.", ["Count all parts: 8.", "Not lemon: 8 − 1 = 7.", "7/8."],
          "Pre-teach “NOT”: cover lemon with a hand. Frame: “7 out of 8: 7/8.”", "Cover the lemon part.", "Writing 1/8. Response: “That is lemon. We want NOT lemon.”",
          tools=[FR_T(8, 7)]),
        N("In this problem we compare 2 charts.", "Both football sectors are 3/8, but 3/8 of 64 = 24 and 3/8 of 96 = 36. 24 is less, so False.",
          ["School A: 64 ÷ 8 × 3 = 24.", "School B: 96 ÷ 8 × 3 = 36.", "24 &lt; 36: False."], "Frame: “The totals are different, so ___.”",
          "Write each total above its chart.", "Saying True because the sectors match. Response: “Same fraction, different totals. Find the amounts.”",
          tools=[TAB_T(["School A", "School B"], [["24"], ["36"]], ("Football",)), GRID_T]),
    ],
    "youdo": [
        N("In this problem we find the most popular.", "Banana has the biggest sector (half), so most children chose banana.", ["Find the biggest sector.", "Read the key.", "Circle a)."],
          "Frame: “The most popular is ___.”", "Point to each sector and its key color.", "Circling a small sector. Response: “Most means the biggest sector.”",
          tell="“Biggest sector = most.”", tools=[FR_T(8, 4)]),
        N("In this problem we read a fraction.", "Grapes is 2 of 8 equal parts: 2/8 = 1/4.", ["Count all parts: 8.", "Count grapes: 2.", "Write 2/8 (or 1/4)."],
          "Frame: “Grapes is ___ out of 8.”", "Fraction bar with 8 parts.", "Writing 2. Response: “2 out of how many?”", tell="“Count ALL the parts for the bottom number.”",
          tools=[FR_T(8, 2)]),
        N("In this problem we compare with a quarter.", "A quarter of 8 parts is 2 parts. Apple is 1 part, so less than a quarter.", ["A quarter = 2 parts.", "Apple = 1 part.", "Circle less."],
          "Frame: “Apple is less than a quarter.”", "Lay a quarter paper circle on the chart.", "Circling more. Response: “How many parts is a quarter?”",
          tell="“A quarter is 2 of the 8 parts.”", tools=[FR_T(4, 1)]),
        N("In this problem we find a fraction of 1,200.", "2 TVs is 3 of 10 parts: 1,200 ÷ 10 = 120, 120 × 3 = 360.", ["1,200 ÷ 10 = 120.", "120 × 3 = 360."],
          "Frame: “3/10 of 1,200 = ___.”", "Write 120 in each part.", "Writing 3,600. Response: “Divide by 10 first.”", tell="“Find 1 part first.”",
          tools=[FR_T(10, 3)]),
        N("In this problem we check each sentence.", "1 part is 40 ÷ 8 = 5. Walk 4 parts = 20, bus 2 parts = 10, car = bike = 5. Walk is half.",
          ["1 part = 5 children.", "Check each sentence.", "Circle a), b), d)."], "Frame: “___ is true because ___.”", "Write 5 in every part.",
          "Circling only one. Response: “ALL: check every sentence.”", tell="“Check every sentence. More than 1 can be true.”", tools=[FR_T(8, 4)]),
        N("In this problem we add 2 sectors and simplify.", "Fewer than 3 TVs is 1 TV or 2 TVs: 2 + 3 = 5 parts of 10 = 5/10 = 1/2.",
          ["1 TV: 2 parts. 2 TVs: 3 parts.", "5/10.", "Simplest form: 1/2."], "Pre-teach “fewer than 3”: 1 or 2. Frame: “5/10 = ___.”",
          "Cover 3 TVs and 4 TVs with a hand.", "Including 3 TVs. Response: “Fewer than 3 means 1 or 2.”", tell="“Simplest form: divide top and bottom by the same number.”",
          tools=[FR_T(10, 5)]),
        N("In this problem we explain Mona's mistake.", "1/4 of 40 = 10 and 1/4 of 80 = 20. Same fraction, different totals, different amounts.",
          ["School A: 40 ÷ 4 = 10.", "School B: 80 ÷ 4 = 20.", "Circle No. Explain."], "Frame: “No, because the totals are different.”",
          "Write each total above its chart.", "Agreeing with Mona. Response: “Find the amounts first.”", tell="“Find each amount before you answer.”",
          reveals="Reasons about different totals. Skip if overloaded.", tools=[GRID_T]),
        N("In this problem we work back from red.", "Red is 2 of 6 parts = 30, so 1 part = 15. Yellow is 3 parts: 45.", ["2 parts = 30.", "1 part = 30 ÷ 2 = 15.", "Yellow: 3 × 15 = 45."],
          "Frame: “1 part is ___, so yellow is ___.”", "Write 15 in each red part first.", "Answering 30 × 3. Response: “30 is 2 parts. Find 1 part.”",
          tell="“Find 1 part first.”", reveals="Works back from a sector. Skip if overloaded.", tools=[FR_T(6, 2), GRID_T]),
    ],
    "exit": [
        N("In this problem we find a fraction of 100.", "1 TV is 3 of 5 parts: 100 ÷ 5 = 20, 20 × 3 = 60.", ["100 ÷ 5 = 20.", "20 × 3 = 60."],
          "Read the question aloud.", "Read aloud; no prompting.", "Writing 3. Note it.", reveals="Fraction of the total from a pie chart."),
        N("In this problem we compare 2 schools.", "3/8 of 64 = 24, 3/8 of 96 = 36. School B.", ["Find each amount.", "Compare."],
          "Read the question aloud.", "Read aloud.", "Choosing without finding amounts. Note it.", reveals="Compares by amounts, not sector size."),
    ],
})
finish(L)
