"""Grade 5 · Pie charts with percentages (G5 enrichment, beyond CCSS).
Sources: WRM Y6 Spring Block 6 (Statistics) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). The whole pie chart is 100% of the data, half is 50%, a quarter is 25%.
Find a part: find 10% (or 25%, 50%) of the total first, then build the percent you need. Find the total from a part:
work backwards (25% is worth 30, so 100% is 4 × 30 = 120). Two pie charts only compare parts when the totals match.
Pictures are our own: pie charts with percent labels and a color key. Test formats practised: multiple choice,
"circle all that apply", True / False with "Explain", multi-step problems with their own working grid. Year build yb71."""
from defs._yb71 import N, attach, finish_warm, guide, gd, fr, frs, TF, wq, Wm, calc, mc, choices, piechart, raw_row

DG = lambda n: {"k": "decimalgrid", "shaded": n}
FLAV = [("Strawberry", 40), ("Chocolate", 30), ("Mint", 20), ("Vanilla", 10)]
ACT = [("Reading", 50), ("Football", 20), ("Cricket", 15), ("Swimming", 10), ("Dancing", 5)]

WARM4 = [
    calc("7 × 9 =", "63", "Multiplication facts", "fluency"),
    Wm(wq("A square has sides of 6 cm. Find its perimeter.", None, "{B} cm"), "24", "Find the perimeter of a square with sides of 6 cm.", "Perimeter", "last week"),
    Wm(wq("Solve x + 7 = 15.") + fr("x = {B}"), "8", "Solve: x + 7 = 15", "Equations", "last month"),
    Wm(wq("An angle is 120°. Circle the type.") + choices(["acute", "right", "obtuse"]), "obtuse", "An angle is 120°. Circle the type.", "Angles", "last term"),
]

FKEY = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 180" width="190" height="180">' + "".join(
    f'<rect x="2" y="{y}" width="30" height="30" fill="{c}" stroke="#222" stroke-width="2" data-cell="0"/>'
    f'<text x="42" y="{y + 25}" font-family="Andika, sans-serif" font-size="30" font-weight="700" fill="#222" text-anchor="start">{t}</text>'
    for y, c, t in ((48, "#7fb6e8", "Football"), (96, "#f6c85f", "Other"))) + '</svg>')      # the color key of the 2 class pies

L = dict(
    id="G5_Pie_charts_with_percentages", warm_h=30, check_h=46,
    tools=["decimalgrid", "barmodel", "datatable", "grid"],
    grade="Grade 5",
    title="Pie charts with percentages",
    ican="I can use percentages to read a pie chart.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 6 · Step 4",
    prereq=[
        dict(q=wq("Write the percent for the whole circle.", piechart([("All", 100, "")], r=80, key=False)) + fr("{B}%"), a="100", slide="The whole circle is what percent?"),
        calc("50% of 40 =", "20", "Percentages", "check"),
        calc("25% of 80 =", "20", "Percentages", "check"),
    ],
    intro=dict(
        vocab=[("pie chart", "a circle split into parts to show data"), ("percent", "out of 100: %"), ("total", "all the data together")],
        svg=piechart(FLAV, r=130),
        rule="The whole pie chart is 100%. Find 10% of the total first. Then use it to find the other parts.",
        stem="___% of ___ is ___. If ___% is ___, the total is ___.",
    ),
    ido=[
        dict(wide=True, prompt="150 children chose a flavor. Find how many chose strawberry.", svg=piechart(FLAV, r=130),
             work=fr("40% of 150 = {B}"), a="60 (10% is 15, so 40% is 4 × 15)",
             notes="Find 10% first: 150 ÷ 10 = 15. Strawberry is 40%, that is 4 × 10%: 4 × 15 = 60."),
        dict(wide=True, prompt="200 children chose an activity. Find how many more chose football than dancing.", svg=piechart(ACT, r=130),
             work=fr("{B} more children"), a="30 (football 40, dancing 10)", multistep=True,
             notes="10% of 200 is 20. 20% is 40. 5% is half of 10%: 10. 40 − 10 = 30 more."),
        dict(wide=True, prompt="The blue part is 25%. It is worth 30. Find the total.", svg=piechart([("Blue", 25), ("Yellow", 75, "")], r=110),
             work=fr("Total = {B}"), a="120", notes="4 quarters make 100%. 25% is worth 30, so 100% is 4 × 30 = 120. Work backwards."),
    ],
    wedo=[
        dict(wide=True, prompt="40 children chose a fruit. Find how many chose each fruit.", svg=piechart([("Apple", 50), ("Banana", 25), ("Orange", 25)], r=130),
             work=fr("Apple {B} Banana {B} Orange {B}"), a="20; 10; 10"),
        dict(prompt="A 10% part is worth 9. Find the total.", work=fr("Total = {B}"), a="90 (10 × 9)"),
        dict(wide=True, prompt="Class A has 20 children. Class B has 40 children. Dana says: “The same number chose football.” Circle True or False. Explain.",
             svg=raw_row([piechart([("Football", 50), ("Other", 50, "")], r=80, key=False, title="Class A"),
                          piechart([("Football", 50), ("Other", 50, "")], r=80, key=False, title="Class B"),
                          FKEY], gap=50, letters=False).replace('font-size="30" font-weight="700" fill="#222" text-anchor="middle">50%', 'font-size="26" font-weight="700" fill="#222" text-anchor="middle">50%').replace('x="138.0"', 'x="131.0"'),
             work=TF, a="False. 50% of 20 is 10. 50% of 40 is 20. The totals are different."),
        dict(prompt="300 people chose a color. Red is 20%. Circle how many chose red.", work=mc(["20", "60", "30", "150"]), a="b) 60"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="100 children chose a game. Find how many chose chess.", svg=piechart([("Chess", 40), ("Cards", 35), ("Puzzles", 25)], r=130),
             work=fr("Chess: {B} children"), a="40"),
        dict(stars=1, wide=True, prompt="Find the missing percent.", svg=piechart([("A", 50), ("B", 30), ("C", None)], r=100), work=fr("C = {B}%"), a="20"),
        dict(stars=1, prompt="60 children chose a club. The games club is 50%. Find how many chose games.", work=fr("{B} children"), a="30"),
        dict(stars=2, wide=True, prompt="80 people chose a sport. Find how many chose football and basketball.", svg=piechart([("Football", 25), ("Basketball", 40), ("Tennis", 35)], r=130),
             work=fr("Football {B} Basketball {B}"), a="20; 32 (tennis is 28)"),
        dict(stars=2, prompt="The 20% part is worth 16. Find the total.", work=fr("Total = {B}"), a="80 (5 × 16)"),
        dict(stars=2, wide=True, prompt="200 children chose a snack. Circle all the snacks with more than 50 children.",
             svg=piechart([("A", 30), ("B", 20), ("C", 35), ("D", 15)], r=100), work=choices(["A", "B", "C", "D"]), a="A (60) and C (70)"),
        dict(stars=3, prompt="The 5% part is worth 4. Find the number in the 40% part.", work=fr("40% = {B}"), a="32 (40% is 8 × 5%: 8 × 4)", multistep=True),
        dict(stars=3, prompt="120 people chose a drink. Nasser says: “25% means 25 people.” Circle True or False. Explain.", work=TF + fr("25% of 120 = {B}"),
             a="False. 25% is a quarter of the total: 120 ÷ 4 = 30 people."),
    ],
    exit=[
        dict(wide=True, prompt="200 children chose an activity. Football is 20%. Find how many chose football.", work=fr("{B} children"), a="40"),
        dict(wide=True, prompt="A 10% part is worth 12. Find the total.", work=fr("Total = {B}"), a="120"),
    ],
)
L["student_intro"] = "In this lesson we will read pie charts with percentages. We find how many are in each part."

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 4 · Pie charts with percentages"
L["guide_url"] = "https://drive.google.com/file/d/1plOtJh_6Ysg-6yl7a3W5jljiKVlBLkjd/view"
L["guide"] = guide(
    one="The whole pie chart is 100%, so a part is a percent of the total: “If the total is 150, then the part for 40% is worth 60.”",
    dnm="Find 10% first and build from it. From a part to the total, work backwards (25% × 4 = 100%). 2 pie charts are only the same size of data if the totals are the same.",
    model="A pie chart with percent labels and a key, beside a 10 by 10 grid (1 square = 1%).",
    avoid="Reading a percent as a number of people (25% = 25 people). Finding a percent of the part when the total is asked for.",
    strands=["multiplication facts (fluency)", "perimeter (last week)", "equations (last month)", "angles (last term)"],
    checks=["The whole circle is 100%.", "50% of 40 = 20.", "25% of 80 = 20."],
    gate="if students cannot find 10%, 25% and 50% of an amount, stop: 10% is ÷ 10, 50% is ÷ 2, 25% is ÷ 4. Use a bar split into 10 equal parts.",
    vocab=[("pie chart", "a circle split into parts to show data"), ("percent", "out of 100: %"), ("total", "all the data together")],
    words=["“What percent is the whole pie chart?”", "“What is 10% of the total? How does it help?”", "“If 25% is 30, what is the total?”",
           "“Are the totals the same?”"],
    routine="Read the total. Find 10% (÷ 10). Build the percent you need (× how many 10%s). Check: the parts add to the total.",
    route=["The whole is 100%; half is 50%; a quarter is 25%.", "Find 10% of the total, then 20%, 40%.", "5% is half of 10%.", "Compare 2 parts: find both, then subtract.",
           "Part to total: 25% is 30, so 100% is 120.", "2 pie charts with different totals."],
    ido_watch=["<b>Writes 40 for strawberry:</b> “40% is not 40 children. 40% of what total?”", "<b>Finds 25% of 30:</b> “30 is the part. What is the whole?”"],
    talk="Partner A finds 10% of the total. Partner B builds the percent asked for. Swap for the next part.",
    wedo_watch=["<b>Says the same number chose football:</b> “Are the 2 totals the same?”", "<b>Circles 20:</b> “20% is not 20 people. Find 10% of 300 first.”"],
    stuck="Draw a bar split into 10 equal parts for the total. Write 10% in each part. Count the parts you need.",
    indep="Check every student's first ★ problem within 2 minutes. Read each problem aloud. Multi-step problems have a grid to work on.",
    skip="Protect: find 10% of the total, then any multiple of 10%. Leave the 5% part (★★★ 7) and Nasser (★★★ 8) until finding a part is secure.",
    exits=["20% of 200 = 40.", "10% is 12, so the total is 120."],
    show="Show a pie chart where a 25% part is worth 30. “What is the total? How do you know?” 25% × 4 = 100%, so 30 × 4 = 120.",
    stems="“___% of ___ is ___.” “If ___% is ___, then 10% is ___.” “If ___% is ___, the total is ___.”",
    support="A 10 by 10 grid, a bar split into 10 parts, a multiplication chart.",
)
finish_warm(L, WARM4, "Give a multiplication chart for box 1, squared paper for box 2, cubes and counters for box 3 and an angle card (90°) for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: pie chart, percent and total.",
                      point="The whole circle is all the data: 100%. Strawberry is 40 of every 100 parts. With 150 children, 10% is 15, so 40% is 4 × 15 = 60.",
                      ell="Point to the whole circle: “100%.” Half: “50%.” Students echo and show with hands.",
                      student="“10% of 150 is 15. 40% of 150 is 60.” Choral, partner, alone.",
                      tier2="Shade 40 squares of a 100 grid. Each column of 10 is 10%.",
                      watch="Students who say 40% means 40 children. Response: “40% of what total?”")

attach(L, {
    "prereq": [
        N("In this problem we name the whole.", "The whole circle is all the data: 100%.", ["Look at the whole circle.", "Write 100."], "Frame: “The whole is 100%.”",
          "Shade a full 100 grid.", "Writing 1 or 10. Response: “Percent means out of 100. How many out of 100 is all?”", tools=[DG(100)]),
        N("In this problem we find 50%.", "50% is half: 40 ÷ 2 = 20.", ["50% is half.", "40 ÷ 2 = 20."], "Frame: “50% of 40 is 20.”", "Bar of 40 split in 2.",
          "Writing 90 (40 + 50). Response: “50% means half.”", tools=[DG(50)]),
        N("In this problem we find 25%.", "25% is a quarter: 80 ÷ 4 = 20.", ["25% is a quarter.", "80 ÷ 4 = 20."], "Frame: “25% of 80 is 20.”", "Bar of 80 split in 4.",
          "Writing 25. Response: “25% is a quarter of 80.”", tools=[DG(25)]),
    ],
    "ido": [
        N("In this problem we find a part.", "Strawberry is 40% of 150 children. 10% is 150 ÷ 10 = 15. 40% is 4 lots of 10%: 60.",
          ["Find 10%: 150 ÷ 10 = 15.", "40% = 4 × 10%.", "4 × 15 = 60."], "Frame: “10% of 150 is 15, so 40% is 60.”",
          "Bar of 150 split into 10 parts of 15. Shade 4.", "Writing 40. Response: “40% of 150. Find 10% first.”", say="“What is 10% of the total?”", tools=[DG(40)]),
        N("In this problem we compare 2 parts.", "10% of 200 is 20. Football 20% is 40. Dancing 5% is half of 10%: 10. 40 − 10 = 30 more.",
          ["10% of 200 = 20.", "Football: 2 × 20 = 40.", "Dancing: half of 20 = 10. 40 − 10 = 30."], "Frame: “30 more chose football.”",
          "Write each number in its part of the pie.", "Writing 15 (20 − 5). Response: “Those are percents. Find the numbers first.”", tools=[DG(20)]),
        N("In this problem we find the total.", "4 quarters make the whole. 25% is 30, so 100% is 4 × 30 = 120.", ["25% is 30.", "4 × 25% = 100%.", "4 × 30 = 120."],
          "Frame: “If 25% is 30, the total is 120.”", "Draw 4 equal parts, write 30 in each.", "Writing 7.5 (25% of 30). Response: “30 is the part. Find the whole.”",
          tools=[{"k": "barmodel", "mode": "equal", "groups": 4, "each": 30, "total": "?"}]),
    ],
    "wedo": [
        N("In this problem we find each part.", "Apple is 50%: half of 40 = 20. Banana is 25%: a quarter of 40 = 10. Orange is also 10.",
          ["Apple: 40 ÷ 2 = 20.", "Banana: 40 ÷ 4 = 10.", "Check: 20 + 10 + 10 = 40."], "Frame: “50% of 40 is 20.”",
          "Bar of 40 split in 4.", "Writing 50 and 25. Response: “Those are percents. How many children?”", tools=[DG(50)]),
        N("In this problem we find the total.", "10 lots of 10% make 100%. 10% is 9, so the total is 10 × 9 = 90.", ["10% is 9.", "100% = 10 × 10%.", "10 × 9 = 90."],
          "Frame: “If 10% is 9, the total is 90.”", "Bar of 10 parts, write 9 in each.", "Writing 0.9. Response: “9 is 1 part of 10. What are 10 parts?”",
          tools=[DG(10)]),
        N("In this problem we compare 2 pie charts.", "Both are 50%, but 50% of 20 is 10 and 50% of 40 is 20. Different totals, different numbers.",
          ["50% of 20 = 10.", "50% of 40 = 20.", "Circle False."], "Frame: “The totals are different.”", "Draw 20 and 40 counters; take half of each.",
          "Circling True (same size part). Response: “Are the totals the same?”"),
        N("In this problem we choose the answer.", "10% of 300 is 30. 20% is 2 × 30 = 60.", ["10% of 300 = 30.", "20% = 60.", "Circle b)."],
          "Frame: “20% of 300 is 60.”", "Bar of 10 parts of 30.", "Circling 20. Response: “20% is not 20 people.”", tools=[DG(20)]),
    ],
    "youdo": [
        N("In this problem we find a part of 100.", "The total is 100, so 40% is 40 children.", ["40% of 100.", "Write 40."], "Frame: “40% of 100 is 40.”",
          "Shade 40 squares of a 100 grid.", "Writing 60. Response: “Which part is chess?”", tell="“Use the key to find chess.”", tools=[DG(40)]),
        N("In this problem we find a missing percent.", "The parts add to 100%. 50 + 30 = 80, so C is 100 − 80 = 20%.", ["50 + 30 = 80.", "100 − 80 = 20.", "Write 20."],
          "Frame: “The parts add to 100%.”", "Shade 50 and 30 on a 100 grid. Count what is left.", "Writing 80. Response: “What is left of 100%?”",
          tell="“All the parts make 100%.”", tools=[DG(80)]),
        N("In this problem we find 50%.", "50% is half: 60 ÷ 2 = 30.", ["50% is half.", "60 ÷ 2 = 30."], "Frame: “50% of 60 is 30.”", "Bar of 60 split in 2.",
          "Writing 50. Response: “Half of 60.”", tell="“50% means half.”", tools=[DG(50)]),
        N("In this problem we find 3 parts.", "10% of 80 is 8. 25% is a quarter: 20. 40% is 4 × 8 = 32. Tennis is what is left: 80 − 20 − 32 = 28.",
          ["Football: 80 ÷ 4 = 20.", "Basketball: 4 × 8 = 32.", "Tennis: 80 − 20 − 32 = 28."], "Frame: “10% of 80 is 8.”",
          "Bar of 10 parts of 8.", "Writing 25, 40, 35. Response: “Those are percents. Find the numbers.”",
          tell="“Check: the 3 numbers add to 80.”", tools=[DG(35)]),
        N("In this problem we find the total.", "5 lots of 20% make 100%. 20% is 16, so the total is 5 × 16 = 80.", ["20% is 16.", "5 × 20% = 100%.", "5 × 16 = 80."],
          "Frame: “If 20% is 16, the total is 80.”", "Draw 5 equal parts, write 16 in each.", "Writing 3.2 (20% of 16). Response: “16 is the part. Find the whole.”",
          tell="“How many 20%s make 100%?”", tools=[DG(20)]),
        N("In this problem we circle all that are more than 50.", "10% of 200 is 20. A 30% = 60, B 20% = 40, C 35% = 70, D 15% = 30. A and C.",
          ["10% of 200 = 20.", "Find each part.", "Circle those over 50."], "Frame: “30% of 200 is 60.”", "Write each number in its part of the pie.",
          "Circling only C. Response: “Check every part.”", tell="“There can be more than 1 answer.”", tools=[DG(30)]),
        N("In this problem we use 5%.", "40% is 8 lots of 5%. 5% is 4, so 40% is 8 × 4 = 32.", ["40 ÷ 5 = 8.", "8 × 4 = 32."], "Frame: “40% is 8 times 5%.”",
          "Bar: 8 boxes of 4.", "Writing 160 (40 × 4). Response: “How many 5%s are in 40%?”", tell="“Find how many 5%s make 40%.”",
          reveals="Reasons in proportion without the total."),
        N("In this problem we explain Nasser's mistake.", "25% is a quarter of the total, not 25 people. 120 ÷ 4 = 30.", ["25% is a quarter.", "120 ÷ 4 = 30.", "Circle False."],
          "Frame: “25% of 120 is 30, not 25.”", "Bar of 120 split in 4.", "Circling True. Response: “Is the total 100?”", tell="“A percent is part of the total.”",
          reveals="Knows a percent depends on the total."),
    ],
    "exit": [
        N("In this problem we find a part.", "10% of 200 is 20, so 20% is 40.", ["Find 10%.", "Double it."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 20. Note it.", reveals="Percent of a total."),
        N("In this problem we find the total.", "10 × 12 = 120.", ["10 lots of 10% make 100%."], "Read the question aloud.", "Read aloud.",
          "Writing 1.2. Note it.", reveals="Finds the whole from a part."),
    ],
})


# ---- 26 Nov additions: Visual / concrete support card on every problem + warm-up notes (qw6 part 3) ----
from lessons import _gd


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _part(tot, pc, ans):
    ten = tot // 10
    return _S([f"Share {tot} counters into 10 equal piles: {ten} in each. Each pile is 10%.", f"{pc}% is {pc // 10 if pc % 10 == 0 else pc / 10} piles: {ans}." if pc % 10 == 0 else f"{pc}%: use whole piles and half piles: {ans}."],
              [f"Draw a bar of {tot} split into 10 parts of {ten}.", f"Shade {pc}% of the bar: {ans}."], f"“10% of {tot} is {ten}. Build {pc}% from it.”",
              [DG(pc), {"k": "barmodel", "mode": "share", "total": tot, "groups": 10, "each": ten}])


def _total(pc, val):
    n = 100 // pc
    return _S([f"Put {val} counters in one cup: that cup is {pc}%.", f"{n} cups make 100%. Fill {n} cups with {val}: {n * val}."],
              [f"Draw {n} equal boxes (each {pc}%). Write {val} in each.", f"{n} × {val} = {n * val}."], f"“{n} lots of {pc}% make the whole.”",
              [{"k": "barmodel", "mode": "equal", "groups": n, "each": val, "total": "?", "answer": n * val}, DG(pc)])


SUP = {
    "prereq": [
        _S(["Fold a paper circle into 4: all 4 parts together are the whole.", "The whole data is 100 out of 100."], ["Shade a whole 100 grid."], "“The whole is 100%.”", [DG(100)]),
        _S(["Share 40 counters into 2 equal piles: 20."], ["Draw a bar of 40 in 2 parts."], "“50% is half.”", [{"k": "barmodel", "mode": "share", "total": 40, "groups": 2, "each": "?", "answer": 20}]),
        _S(["Share 80 counters into 4 equal piles: 20."], ["Draw a bar of 80 in 4 parts."], "“25% is a quarter.”", [{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}]),
    ],
    "ido": [_part(150, 40, 60),
            _S(["Share 200 counters into 10 piles of 20.", "Football 20%: 2 piles = 40. Dancing 5%: half a pile = 10.", "40 − 10 = 30."],
               ["Draw a bar of 10 parts of 20. Shade 2 and a half part.", "Draw a compare bar: 40 and 10."], "“Find both numbers, then the difference.”",
               [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Football", "value": 40}, {"label": "Dancing", "value": 10}], "diff": "?"}, DG(20)]),
            _total(25, 30)],
    "wedo": [_S(["Share 40 counters onto a paper pie folded into 4.", "Apple has 2 quarters: 20. Banana 1 quarter: 10."], ["Draw a bar of 40 in 4 parts of 10."], "“50% is half, 25% is a quarter.”",
                [{"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10}, DG(50)]),
             _total(10, 9),
             _S(["Make Class A with 20 counters and Class B with 40.", "Take half of each: 10 and 20. Not the same."], ["Draw 2 bars of 20 and 40. Shade half of each."], "“Same percent, different totals.”",
                [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Class A", "value": 10}, {"label": "Class B", "value": 20}], "diff": "?"}]),
             _part(300, 20, 60)],
    "youdo": [_S(["Shade the chess part on a 100 grid: 40 squares.", "The total is 100, so 40% is 40 children."], ["Count 4 columns of 10."], "“Out of 100, the percent is the number.”", [DG(40)]),
              _S(["Shade 50 and 30 squares of a 100 grid.", "Count the white squares: 20."], ["Draw a bar of 100%: 50, 30, ?."], "“All the parts make 100%.”",
                 [DG(80), {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [50, 30, "?"], "answer": 20, "unit": "%"}]),
              _S(["Share 60 counters into 2 equal piles: 30."], ["Draw a bar of 60 in 2 parts."], "“50% is half.”", [{"k": "barmodel", "mode": "share", "total": 60, "groups": 2, "each": "?", "answer": 30}]),
              _S(["Share 80 counters into 10 piles of 8.", "Football 25%: a quarter of 80 = 20. Basketball 40%: 4 piles = 32."], ["Draw a bar of 10 parts of 8. Shade 4: 32."],
                 "“10% of 80 is 8.”", [{"k": "barmodel", "mode": "share", "total": 80, "groups": 10, "each": 8}, DG(40)]),
              _total(20, 16),
              _S(["Share 200 counters into 10 piles of 20.", "A 30% = 3 piles = 60. B = 40. C 35% = 70. D = 30.", "Over 50: A and C."], ["Write the number in each part of the pie."],
                 "“Find each part, then compare with 50.”", [{"k": "barmodel", "mode": "share", "total": 200, "groups": 10, "each": 20}, DG(30), DG(35)]),
              _S(["Put 4 counters in a cup: 5%.", "40% is 8 cups of 5%: 8 × 4 = 32."], ["Draw 8 boxes of 4."], "“How many 5%s make 40%?”",
                 [{"k": "barmodel", "mode": "equal", "groups": 8, "each": 4, "total": "?", "answer": 32}]),
              _S(["Share 120 counters into 4 equal piles: 30.", "25% is one pile: 30 people, not 25."], ["Draw a bar of 120 in 4 parts of 30."], "“A percent is part of the total.”",
                 [{"k": "barmodel", "mode": "share", "total": 120, "groups": 4, "each": "?", "answer": 30}, DG(25)])],
    "exit": [_part(200, 20, 40), _total(10, 12)],
}
for _k, _lst in SUP.items():
    assert len(_lst) == len(L[_k]), (_k, len(_lst), len(L[_k]))
    for _p, _s in zip(L[_k], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)
L["exit"][0]["guide"] = _gd(tools=[DG(20), {"k": "barmodel", "mode": "share", "total": 200, "groups": 10, "each": 20}]) + L["exit"][0]["guide"]
L["exit"][1]["guide"] = _gd(tools=[{"k": "barmodel", "mode": "equal", "groups": 10, "each": 12, "total": "?", "answer": 120}]) + L["exit"][1]["guide"]
L["wedo"][2]["guide"] = _gd(tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "Class A", "value": 10}, {"label": "Class B", "value": 20}], "diff": "?"}]) + L["wedo"][2]["guide"]

L["warm4_guides"] = [
    _gd(intro="We multiply 7 by 9.", steps=["7 × 10 = 70.", "Take 1 seven: 63."], point="9 sevens is 1 seven less than 10 sevens.", ell="Frame: “7 times 9 is ___.”",
        tier2="Read down the 9 column of the chart.", watch="Writing 56 or 72. Response: “70 take away 7.”", tools=[{"k": "multchart", "col": 9, "hit": [7, 9]}],
        support=_S(["Build 7 rows of 10 cubes, then take 1 cube off each row: 63."], ["Draw a 7 by 9 array."], "“7 nines.”", [{"k": "array", "rows": 7, "cols": 9, "showTotal": True}])),
    _gd(intro="We find the perimeter of a square.", steps=["4 equal sides.", "6 + 6 + 6 + 6 = 24.", "Write 24 cm."], point="A square has 4 equal sides, so the perimeter is 4 × 6.",
        ell="Frame: “The perimeter is ___ cm.”", tier2="Trace the 4 sides.", watch="Writing 36 (area). Response: “Around, not inside.”", tools=[{"k": "grid", "cols": 10, "rows": 8}],
        support=_S(["Make the square with 4 straws of 6 cm. Lay them end to end: 24 cm."], ["Draw it on squared paper. Write 6 on each side."], "“All the way around.”",
                   [{"k": "barmodel", "mode": "equal", "groups": 4, "each": 6, "total": "?", "answer": 24}])),
    _gd(intro="We solve an equation.", steps=["x + 7 = 15.", "15 − 7 = 8.", "x = 8."], point="x and 7 are the parts; 15 is the whole, so x = 15 − 7.", ell="Frame: “x is ___.”",
        tier2="Use a part-whole model.", watch="Writing 22. Response: “x and 7 make 15.”", tools=[{"k": "partwhole", "whole": 15, "parts": ["?", 7]}],
        support=_S(["Put 15 cubes. Take 7 away: 8 left."], ["Draw a bar of 15: x and 7."], "“The parts make the whole.”", [{"k": "barmodel", "mode": "partwhole", "whole": 15, "parts": ["?", 7], "answer": 8}])),
    _gd(intro="We classify an angle.", steps=["120° is more than 90°.", "Less than 180°.", "Circle obtuse."], point="Obtuse is between a right angle and a straight line.",
        ell="Frame: “120° is obtuse.”", tier2="Use the angle maker.", watch="Circling acute. Response: “Is it bigger than a square corner?”", tools=[{"k": "angle", "deg": 120}],
        support=_S(["Make 120° with 2 straws. Hold a paper right angle in it: the angle is wider."], ["Draw the angle and a square corner inside it."], "“Wider than a right angle: obtuse.”",
                   [{"k": "angle", "deg": 120}])),
]

# the renderer shows a warm-up box note from L["warm4"][i]["guide"]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# Enrichment (Tim, 27 Nov 2026): pie charts are not in the K-5 CCSS (White Rose Year 6; 6.RP.A.3 / 6.SP). The lesson
# stays published, but it is off the G5 calendar, Units tab and unit tests; the site lists it under
# "Enrichment (beyond CCSS)" and the slides show an ENRICHMENT badge (patch_site_enrich.py, render_html.py).
L["enrichment"] = "Beyond CCSS: pie charts are White Rose Year 6 (Grade 6 statistics), not in the K-5 Common Core."
