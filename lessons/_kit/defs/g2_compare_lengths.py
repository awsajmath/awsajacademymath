"""G2 · Compare lengths. WRM Y3 Spring Block 2 (Length and perimeter) Step 7.
Sources: the step's teaching slides (circle the longer of two, 120 cm vs 2 m, sort shorter or longer than 1 m, order
heights, Tamim 1 m 12 cm) and worksheet, plus its Guide D teaching guide. Pictures (defs/_yb32.py): lettered bars
lined up at a start line, a double number line. Same unit first, then compare.
CCSS test (MD Q5, 2.MD.A.4): measure the length and the width of a real book in cm and find the difference.
Other test formats: true or false, circle all that apply, explain, ordering, a 2-step problem with a grid."""
from lessons import BOX, choices
from defs._yb04 import finish, N, guide, warm_guide, gd, W, fr, big, vis
from defs._yb32 import dnl, lines_abc, mbars, nobreak
import svg

TF = choices(["True", "False"])
SIGNS = choices(["&lt;", "&gt;", "="])
CV = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
RU = {"k": "ruler", "unit": "cm", "length": 30, "mm": True}

L = dict(
    id="G2_Compare_lengths", warm_h=30, check_h=46,
    tools=["ruler", "convert", "numberline", "barmodel"],
    grade="Grade 2",
    title="Compare lengths",
    ican="I can compare lengths. I change them to the same unit first.",
    ccss="2.MD.A.4",
    wrm="WRM Year 3 · Spring Block 2 · Step 7",
    student_intro="In this lesson we will compare lengths. We change them to the same unit first.",
    warm4=[
        W(big("90 − 45 ="), "45", "90 − 45 = ___", "Subtract", "fluency", calc=True),
        W(f'Complete.{fr(f"6 cm = {BOX} mm")}', "60", "6 cm = ___ mm", "Length", "last week"),
        W(f'Write &lt;, &gt; or =.{big("405 ○ 450")}', "405 &lt; 450", "405 ___ 450", "Compare numbers", "last term"),
        W(big("47 − 25 ="), "22", "47 − 25 = ___", "Subtract", "last month", calc=True),
    ],
    prereq=[
        dict(q=f'How many cm are in 1 m?{fr(f"{BOX} cm")}', a="100", slide="1 m = ___ cm"),
        dict(q=f'How many mm are in 1 cm?{fr(f"{BOX} mm")}', a="10", slide="1 cm = ___ mm"),
        dict(q=f'Circle the longer bar.{vis(lines_abc([6, 9], letters="AB", bars=True, unit=22))}{choices(["A", "B"])}', a="B",
             slide="Which bar is longer, A or B?"),
    ],
    intro=dict(
        vocab=[("longer", "goes further: more length"), ("shorter", "less length"), ("same unit", "both in cm, or both in m")],
        svg=lines_abc([12, 20], letters="AB", bars=True, unit=18, lab=["120 cm", "2 m = 200 cm"]),
        rule="Change both lengths to the same unit. Then compare the numbers. Use &lt;, &gt; or =.",
        stem="Change them to the same unit. ___ is longer than ___. ___ &gt; ___.",
    ),
    ido=[
        dict(prompt="Which is longer: 120 cm or 2 m?", wide=True, svg=lines_abc([12, 20], letters="AB", bars=True, unit=20, lab=["120 cm", "2 m"]),
             work=fr(f"2 m = {BOX} cm") + fr(f"120 cm {BOX} 2 m"), a="200 cm · 120 cm < 2 m",
             notes="SAY: “120 is a bigger number than 2. Is it longer? Change to the same unit.” 2 m = 200 cm. 120 &lt; 200, so 2 m is longer."),
        dict(prompt="Write &lt;, &gt; or =.", wide=True, work=big(f"100 mm {BOX} 1 m") + fr(f"100 mm = {BOX} cm"), a="10 cm · 100 mm < 1 m",
             notes="100 mm = 10 cm. 1 m = 100 cm. 10 &lt; 100. SAY: “A bigger number is not always longer.”"),
        dict(prompt="Order the heights. Start with the shortest.", wide=True,
             work=big("Ali 1 m 12 cm · Sara 98 cm") + big("Omar 109 cm") + fr(f"{BOX}, {BOX}, {BOX}"), a="Sara 98 cm, Omar 109 cm, Ali 112 cm",
             notes="Change all to cm: 112, 98, 109. Order: 98, 109, 112. Sara, Omar, Ali."),
    ],
    wedo=[
        dict(prompt="Circle the longer length.", work=big("250 mm or 20 cm") + choices(["250 mm", "20 cm"]), a="250 mm (25 cm)",
             notes="Partners change 250 mm to cm: 25 cm. 25 &gt; 20."),
        dict(prompt="Write &lt;, &gt; or =.", wide=True, work=big(f"3 m {BOX} 300 cm"), a="=", calc=False,
             notes="3 m = 300 cm. Same length: equals."),
        dict(prompt="Circle all the lengths longer than 1 m.", work=choices(["85 cm", "1 m 10 cm", "150 cm", "99 cm"]), a="1 m 10 cm and 150 cm",
             notes="1 m = 100 cm. ASK for each: “More than 100 cm?”"),
        dict(prompt="Measure your book in cm. Find the difference.", wide=True,
             work=fr(f"Length {BOX} cm") + fr(f"Width {BOX} cm") + fr(f"Difference {BOX} cm"),
             a="Answers vary. Example: length 28 cm, width 21 cm, difference 7 cm",
             notes="Line the ruler up at 0. Measure the long side, then the short side. Compare: take the shorter from the longer."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the longer length.", work=big("5 m or 50 cm") + choices(["5 m", "50 cm"]), a="5 m (500 cm)"),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", wide=True, work=big(f"40 mm {BOX} 4 cm"), a="=", calc=False),
        dict(stars=1, prompt="Write &lt;, &gt; or =.", wide=True, work=big(f"2 m {BOX} 150 cm"), a=">", calc=False),
        dict(stars=2, prompt="Order the lengths. Start with the shortest.", wide=True,
             work=big("1 m 5 cm · 130 cm · 1 m") + fr(f"{BOX}, {BOX}, {BOX}"), a="1 m, 1 m 5 cm, 130 cm"),
        dict(stars=2, prompt="True or false?", work=big("390 mm &gt; 1 m") + TF, a="False. 390 mm = 39 cm, less than 100 cm"),
        dict(stars=2, prompt="Measure the length and the width of your desk in cm. Find the difference.", wide=True,
             work=fr(f"Length {BOX} cm") + fr(f"Width {BOX} cm") + fr(f"Difference {BOX} cm"), a="Answers vary: length − width"),
        dict(stars=3, prompt="Huda says 9 cm is longer than 85 mm because 9 is less than 85. Explain who is right.",
             work=choices(["9 cm is longer", "85 mm is longer"]) + '<div class="wline"></div>', a="9 cm is longer: 9 cm = 90 mm and 90 > 85"),
        dict(stars=3, work=fr(f"{BOX} cm"), multistep=True,
             prompt="A red ribbon is 2 m long. A blue ribbon is 145 cm long. How many cm longer is the red ribbon?",
             a="2 m = 200 cm · 200 − 145 = 55 cm"),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt;, &gt; or =.", work=big(f"170 cm {BOX} 2 m"), a="< (2 m = 200 cm)", calc=False),
        dict(wide=True, prompt="Order the lengths. Start with the longest.", work=big("60 mm · 8 cm · 7 cm") + fr(f"{BOX}, {BOX}, {BOX}"),
             a="8 cm, 7 cm, 60 mm"),
    ],
)

nobreak(L)
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 7 · Compare lengths"
L["guide_url"] = "https://drive.google.com/file/d/127suRzjtuK-Gn6gcQlphuUx9weLMYWhM/view"
L["guide"] = guide(
    one="To compare lengths, put them in the same unit first, then compare the numbers: “Change them to the same unit. ___ is longer than ___.”",
    dnm="a bigger number is not always longer: 390 mm (39 cm) is shorter than 1 m. Use 10 mm = 1 cm and 100 cm = 1 m. Measure from 0 every time.",
    model="Lettered bars lined up at one start line; a conversion line (all in cm) before comparing or ordering.",
    avoid="Adding lengths and decimals. Comparing without converting.",
    strands=["subtract", "cm and mm", "compare numbers", "subtract tens and ones"],
    checks=["1 m = 100 cm.", "1 cm = 10 mm.", "Circle the longer of two bars."],
    gate="if 10 mm = 1 cm and 100 cm = 1 m are not secure, rehearse both facts (instructional assistant pre-teach) before any comparing.",
    vocab=[("longer", "more length"), ("shorter", "less length"), ("same unit", "both in cm, or both in m")],
    words=["“Are the units the same?”", "“Change them to cm first.”", "“Which number is bigger now? So which is longer?”",
           "“The open side of the sign faces the bigger length.”"],
    routine="Read both lengths, change to the same unit, compare the numbers, write the sign, say the stem. Choral, partner, alone.",
    route=["120 cm or 2 m: change 2 m to 200 cm.", "100 mm and 1 m: both to cm.", "Order 3 heights: all to cm, then order."],
    ido_watch=["<b>Bigger number = longer</b> (120 cm &gt; 2 m): “Same unit first.”", "<b>1 m 12 cm read as 1,12</b>: “1 m is 100 cm. 100 + 12.”"],
    talk="Partner A changes the units, partner B compares and says the stem. Swap. For measuring: A holds the ruler at 0, B reads.",
    wedo_watch=["<b>Ruler not at 0</b>: “Line up the end with 0.”", "<b>Subtracts the wrong way</b>: “Longer minus shorter.”"],
    stuck="Draw both lengths as bars on cm grid paper, then compare.",
    indep="Check every student's first ★ problem within 2 minutes. Rulers, meter sticks and a 1 m = 100 cm card on the tables.",
    skip="Protect: change to the same unit, then compare. Leave Huda and the ribbon problem until two comparisons are secure.",
    exits=["170 cm &lt; 2 m. Shows: converts before comparing.", "8 cm, 7 cm, 60 mm. Shows: orders in one unit, longest first."],
    show="“Which is longer: 450 mm or 40 cm?” (450 mm = 45 cm, so 450 mm.)",
    stems="“Change them to the same unit.” · “___ is longer than ___.” · “___ &gt; ___.”",
    support="Rulers (cm and mm), meter sticks, a fact card: 10 mm = 1 cm, 100 cm = 1 m.")
L["warm_guide"] = warm_guide(["subtract", "cm and mm", "compare numbers", "subtract tens and ones"],
                             "Read the boxes aloud. Have a ruler and base 10 on the table.")
L["learn_guide"] = gd(intro="In this lesson we will compare lengths.",
    point="We can only compare numbers when the units match: 2 m is 200 cm, so it is longer than 120 cm even though 2 is a smaller number.",
    ell="Pre-teach 3 words: longer, shorter, same unit. Hold two strips: “longer”, “shorter”. Frame: “___ is longer than ___.”",
    student="“Change them to the same unit. ___ is longer than ___.” Choral, partner, alone.",
    tier2="Real strips: cut 120 cm and 2 m of paper tape and lay them side by side.",
    watch="Students who compare the bare numbers. Response: “Look at the units. Same unit first.”")

finish(L, {
    "prereq": [
        N("In this problem we find how many cm are in 1 m.", "1 m = 100 cm. We use it to change m to cm.", ["Look at a meter stick.", "It ends at 100 cm.", "Write 100."],
          "Frame: “1 m is ___ cm.”", "Meter stick.", "Writing 10. Response: “Look at the end of the meter stick.”", tools=[CV("m-cm", [1])],
          stuck="Gate: if this is not secure, rehearse 1 m = 100 cm and 1 cm = 10 mm first."),
        N("In this problem we find how many mm are in 1 cm.", "1 cm has 10 small marks: 10 mm. We use it to change cm to mm.", ["Look at 0 to 1 cm on a ruler.", "Count the small marks.", "Write 10."],
          "Frame: “1 cm is ___ mm.”", "Real ruler.", "Writing 100. Response: “Count the small marks.”", tools=[CV("cm-mm", [1])]),
        N("In this problem we circle the longer bar.", "Both bars start at the same line, so the one that goes further is longer.", ["Look at the start line.", "Look at the ends.", "Circle B."],
          "Frame: “___ is longer.”", "Two paper strips lined up.", "Circling the bar on top. Response: “Which goes further?”", tools=[RU]),
    ],
    "ido": [
        N("In this problem we compare 120 cm and 2 m.", "2 m = 200 cm. 120 &lt; 200, so 2 m is longer, even though 120 is a bigger number than 2.",
          ["Units: cm and m. Not the same.", "2 m = 200 cm.", "120 &lt; 200.", "2 m is longer."], "Frame: “Change them to the same unit.”",
          "Paper tape: 120 cm and 200 cm.", "Saying 120 cm is longer. Response: “Same unit first.”", tools=[CV("m-cm", [1, 2])],
          say="“Is a bigger number always longer?”", student="“2 m is longer than 120 cm.”"),
        N("In this problem we compare 100 mm and 1 m.", "100 mm = 10 cm and 1 m = 100 cm. 10 &lt; 100, so 100 mm &lt; 1 m.",
          ["100 mm = 10 cm.", "1 m = 100 cm.", "10 &lt; 100.", "Write &lt;."], "Frame: “100 mm is ___ cm.”", "A 10 cm strip beside a meter stick.",
          "Writing &gt;. Response: “Same unit first.”", tools=[CV("cm-mm", [10]), CV("m-cm", [1])]),
        N("In this problem we order 3 heights.", "Change all to cm: 112, 98, 109. Then order: 98, 109, 112.",
          ["Ali: 1 m 12 cm = 112 cm.", "Sara 98, Omar 109.", "Order: Sara, Omar, Ali."], "Frame: “The shortest is ___.”",
          "Write all three in cm in a list first.", "Putting Ali first (1 is small). Response: “1 m 12 cm is 112 cm.”", tools=[CV("m-cm", [1])]),
    ],
    "wedo": [
        N("In this problem we circle the longer: 250 mm or 20 cm.", "250 mm = 25 cm. 25 &gt; 20, so 250 mm is longer.", ["250 mm = 25 cm.", "25 &gt; 20.", "Circle 250 mm."],
          "Partners say the stem.", "Ruler.", "Circling 20 cm without converting. Response: “Same unit first.”", tools=[CV("cm-mm", [25])]),
        N("In this problem we compare 3 m and 300 cm.", "3 m = 300 cm: the same length, so =.", ["3 m = 300 cm.", "300 = 300.", "Write =."], "Frame: “They are the same length.”",
          "3 meter sticks.", "Writing &lt;. Response: “Change 3 m to cm.”", tools=[CV("m-cm", [3])]),
        N("In this problem we circle all the lengths longer than 1 m.", "1 m = 100 cm. 1 m 10 cm = 110 cm and 150 cm are more than 100 cm.",
          ["1 m = 100 cm.", "Check each card.", "Circle 1 m 10 cm and 150 cm."], "Frame: “___ is longer than 1 m.”", "Meter stick.",
          "Circling 99 cm. Response: “Is 99 more than 100?”", tools=[CV("m-cm", [1])]),
        N("In this problem we measure a book and find the difference.", "Measure each side from 0 in cm. The difference is longer minus shorter.",
          ["Measure the length.", "Measure the width.", "Subtract: length − width."], "Act out “length” (long side) and “width” (short side).",
          "Mark 0 with a sticker on the ruler.", "Starting at 1. Response: “Line up at 0.”", tools=[RU]),
    ],
    "youdo": [
        N("In this problem we circle the longer: 5 m or 50 cm.", "5 m = 500 cm. 500 &gt; 50.", ["1. 5 m = 500 cm.", "2. 500 &gt; 50.", "3. Circle 5 m."],
          "Frame: “___ is longer.”", "Meter sticks.", "Circling 50 cm. Response: “Same unit first.”", tell="“Same unit first.”", tools=[CV("m-cm", [5])]),
        N("In this problem we compare 40 mm and 4 cm.", "4 cm = 40 mm: equal.", ["1. 4 cm = 40 mm.", "2. 40 = 40.", "3. Write =."], "Frame: “They are the same.”",
          "Ruler.", "Writing &gt;. Response: “Change 4 cm to mm.”", tell="“Change one length.”", tools=[CV("cm-mm", [4])]),
        N("In this problem we compare 2 m and 150 cm.", "2 m = 200 cm. 200 &gt; 150.", ["1. 2 m = 200 cm.", "2. 200 &gt; 150.", "3. Write &gt;."], "Frame: “___ &gt; ___.”",
          "Meter sticks.", "Writing &lt;. Response: “Same unit first.”", tell="“The open side faces the longer one.”", tools=[CV("m-cm", [2])]),
        N("In this problem we order 3 lengths, shortest first.", "All in cm: 105, 130, 100. Order: 100, 105, 130.", ["1. Change all to cm.", "2. Order the numbers.", "3. Write the lengths."],
          "Frame: “The shortest is ___.”", "List in cm first.", "Putting 1 m 5 cm first. Response: “1 m 5 cm is 105 cm.”", tell="“All in cm first.”", tools=[CV("m-cm", [1])]),
        N("In this problem we decide true or false: 390 mm &gt; 1 m.", "390 mm = 39 cm. 1 m = 100 cm. 39 &lt; 100. False.", ["1. 390 mm = 39 cm.", "2. 1 m = 100 cm.", "3. Circle False."],
          "Frame: “It is false because ___.”", "Ruler and meter stick.", "Circling True (390 is big). Response: “Same unit first.”", tell="“Work it out first.”",
          tools=[CV("cm-mm", [39])]),
        N("In this problem we measure a desk and find the difference.", "Two real lengths in cm; the difference is longer minus shorter.",
          ["1. Measure the length.", "2. Measure the width.", "3. Length − width."], "Frame: “The length is ___ cm. The width is ___ cm.”",
          "Use a meter stick for long sides.", "Adding. Response: “Compare: the gap is the difference.”", tell="“Start at 0. Write cm.”", tools=[RU],
          reveals="Measures two lengths and subtracts (assessment format)."),
        N("In this problem we decide if Huda is right and explain.", "Huda’s answer is right, but her reason is wrong: 9 cm and 85 mm have different units. 9 cm = 90 mm, and 90 &gt; 85, so 9 cm is longer.",
          ["1. 9 cm = 90 mm.", "2. 90 &gt; 85.", "3. Circle 9 cm is longer. Explain."], "Frame: “9 cm is longer because ___.”",
          "Ruler: show 9 cm and 85 mm.", "Agreeing because 85 &gt; 9. Response: “Are the units the same?”", tell="“Explain with the same unit.”", tools=[CV("cm-mm", [9])],
          reveals="Explains why the unit matters."),
        N("In this problem we find how many cm longer the red ribbon is.", "2 m = 200 cm. 200 − 145 = 55 cm.", ["1. 2 m = 200 cm.", "2. 200 − 145 = 55.", "3. Write 55 cm."],
          "Frame: “The red ribbon is ___ cm longer.”", "Draw two bars on the grid.", "Writing 2 − 145. Response: “Same unit first.”",
          tell="“2 steps: change the unit, then subtract.”", tools=[CV("m-cm", [2])], reveals="Converts and finds a difference."),
    ],
    "exit": [
        N("In this problem we compare 170 cm and 2 m.", "2 m = 200 cm. 170 &lt; 200.", ["2 m = 200 cm.", "Write &lt;."], "Read the prompt aloud once.", "No help: this is the check.",
          "Writing &gt;. Note who compares bare numbers.", tools=[CV("m-cm", [2])], reveals="Converts before comparing."),
        N("In this problem we order 3 lengths, longest first.", "All in mm: 60, 80, 70. Longest first: 8 cm, 7 cm, 60 mm.", ["Change to mm.", "Order longest first."],
          "Frame: “The longest is ___.”", "Ruler allowed.", "Starting with 60 mm. Note it.", tools=[CV("cm-mm", [7, 8])], reveals="Orders mixed units."),
    ],
})

# ---------- qw3 (27 Nov): visual / concrete support card on every problem, warm-up guides, tools preloaded ----------
from lessons import _gd as _g0  # noqa: E402


def _S(c, v, s, *t, i=None):
    d = dict(concrete=c, visual=v, say=s, tools=list(t))
    if i: d["ideas"] = i
    return d


def _sup(L, sups):
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            kw = getattr(p.get("guide"), "kw", None)
            if kw is not None:
                kw = dict(kw); kw.setdefault("tools", s["tools"])
                p["guide"] = _g0(**{**kw, "support": s})
            else:
                p["guide"] = p.get("guide", "") + _g0(support=s)


def _cmp(a, b, cm_a, cm_b, unit="cm"):
    """support card: compare 2 lengths a and b, both changed to the same unit (cm_a, cm_b)"""
    return _S([f"Cut 2 paper strips: {a} and {b}." if max(cm_a, cm_b) <= 300 and unit == "cm" else f"Show {a} and {b} on a ruler or meter stick.",
               "Line up the ends at one start line.", "Which strip goes further? That one is longer."],
              [f"Draw both as bars from one start line, in {unit}: {cm_a} {unit} and {cm_b} {unit}.", "Compare the numbers in the same unit."],
              f"“Same unit first: {cm_a} {unit} and {cm_b} {unit}. Now the numbers tell us which is longer.”",
              {"k": "barmodel", "mode": "compare", "bars": [{"label": a, "value": cm_a}, {"label": b, "value": cm_b}], "diff": "?", "answer": abs(cm_a - cm_b), "unit": unit})


def _order(names, vals, unit="cm", first="shortest"):
    return _S(["Cut a paper strip for each length (or mark it on a meter stick).", "Line them up at one start line.", f"Put them in order, {first} first."],
              [f"Write each length in {unit}: " + ", ".join(f"{n} = {v} {unit}" for n, v in zip(names, vals)) + ".", "Draw a bar for each. Order the bars."],
              "“All in the same unit. Now we can order the numbers.”",
              {"k": "numberline", "from": (min(vals) // 10) * 10, "to": (max(vals) // 10 + 1) * 10, "step": 10 if max(vals) - min(vals) > 20 else 1,
               "labels": "ends", "marks": sorted(vals)})


CVS = lambda pair, rows: {"k": "convert", "pair": pair, "rows": rows}
_sup(L, {
    "prereq": [_S(["Lay 1 cm cubes along a meter stick in tens.", "Count the tens: 10, 20 ... 100."], ["Draw a meter stick split into 10 parts of 10 cm.", "Count in 10s to 100."],
                  "“1 m is 100 cm, because 100 cm fit along it.”", CVS("m-cm", [1]), {"k": "ruler", "unit": "cm", "length": 30}),
               _S(["Look at 0 to 1 cm on a ruler with a magnifier.", "Touch each small mark and count: 10."], ["Draw 1 cm big with 10 small marks.", "Count the marks."],
                  "“1 cm has 10 mm, because 10 small steps fill it.”", {"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 1}),
               _S(["Cut 2 strips: 6 cubes and 9 cubes long.", "Line them up at one end."], ["Draw 2 bars from one start line.", "Ring the bar that goes further."],
                  "“Same start. The one that goes further is longer.”", {"k": "unitmeasure", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}], "unit": "cubes"})],
    "ido": [_cmp("120 cm", "2 m", 120, 200), _cmp("100 mm", "1 m", 10, 100), _order(["Ali", "Sara", "Omar"], [112, 98, 109])],
    "wedo": [_cmp("250 mm", "20 cm", 25, 20), _cmp("3 m", "300 cm", 300, 300),
             _S(["Hold a meter stick (100 cm).", "Cut a strip for each length. Hold it next to the stick.", "Is it past the end? Then it is longer than 1 m."],
                ["Draw a line at 100 cm on a number line.", "Mark 85, 110, 150, 99. Which are past 100?"], "“1 m is 100 cm. Longer than 1 m means more than 100 cm.”",
                {"k": "numberline", "from": 80, "to": 160, "step": 10, "labels": "all", "marks": [85, 99, 100, 110, 150]}),
             _S(["Put the ruler at 0 on one end of the book. Read the other end.", "Measure the long side, then the short side.", "Lay 2 strips: cut the short one from the long one. What is left?"],
                ["Draw 2 bars: length and width.", "The difference is the extra part of the long bar."], "“Difference: how much longer one length is.”",
                {"k": "ruler", "unit": "cm", "length": 30, "start": 0, "end": 28, "object": "ribbon"},
                {"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": 28}, {"label": "width", "value": 21}], "diff": "?", "answer": 7, "unit": "cm"})],
    "youdo": [_cmp("5 m", "50 cm", 500, 50), _cmp("40 mm", "4 cm", 40, 40, "mm"), _cmp("2 m", "150 cm", 200, 150),
              _order(["1 m 5 cm", "130 cm", "1 m"], [105, 130, 100]), _cmp("390 mm", "1 m", 39, 100),
              _S(["Put a meter stick at the end of the desk, at 0.", "Read the long side. Then the short side.", "Cut the short length from a long strip. Measure what is left."],
                 ["Draw a bar for the length and a bar for the width.", "Ring the extra part: that is the difference."], "“Longer minus shorter gives the difference.”",
                 {"k": "ruler", "unit": "cm", "length": 30}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": "?"}, {"label": "width", "value": "?"}], "diff": "?"}),
              _cmp("9 cm", "85 mm", 90, 85, "mm"),
              _S(["Cut a red strip 200 cm (2 m) and a blue strip 145 cm.", "Line them up. Measure the extra red part."],
                 ["Draw 2 bars: red 200 cm, blue 145 cm.", "The gap is 200 − 145. Count on: 145 to 150 is 5, 150 to 200 is 50."], "“2 m is 200 cm. Then find the difference.”",
                 {"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 200}, {"label": "blue", "value": 145}], "diff": "?", "answer": 55, "unit": "cm"},
                 {"k": "numberline", "from": 140, "to": 200, "step": 5, "labels": [140, 145, 150, 200], "jumps": [[145, 150, "+5"], [150, 200, "+50"]]})],
    "exit": [_cmp("170 cm", "2 m", 170, 200), _order(["60 mm", "8 cm", "7 cm"], [60, 80, 70], "mm", "longest")],
})

L["warm4_guides"] = [
    gd(intro="We subtract 45 from 90.", steps=["Count back 40 from 90: 50.", "Count back 5 more: 45.", "Write 45."],
       point="Subtracting the tens, then the ones, keeps each step small; the answer is what is left.", ell="Frame: “90 take away 45 is ___.”",
       tier2="Use a hundred square: up 4 rows, back 5.", watch="Writing 55 (added back). Response: “Take away means count back.”",
       tools=[{"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[90, 50, "−40"], [50, 45, "−5"]]}],
       support=_S(["Make 90 with 9 rods.", "Take away 4 rods. Swap 1 rod for 10 cubes. Take away 5 cubes."], ["Draw 9 sticks. Cross out 4 sticks and 5 dots."],
                  "“90 take away 45 leaves 45.”", {"k": "bundles", "tens": 9, "ones": 0})),
    gd(intro="We change cm to mm.", steps=["1 cm is 10 mm.", "6 cm is 6 tens of mm.", "Write 60."],
       point="Each cm holds 10 mm, so 6 cm is 6 groups of 10 mm.", ell="Frame: “6 cm is ___ mm.”", tier2="Count the mm on a ruler in 10s.",
       watch="Writing 6 or 600. Response: “Count the small marks to 6 cm.”", tools=[{"k": "convert", "pair": "cm-mm", "rows": [1, 6]}],
       support=_S(["Put a ruler on the table. Find 6 cm.", "Count the mm in 10s: 10, 20 ... 60."], ["Draw 6 boxes of 10 mm.", "Count in 10s."],
                  "“6 groups of 10 mm is 60 mm.”", {"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 6})),
    gd(intro="We compare 405 and 450.", steps=["Hundreds: 4 and 4.", "Tens: 0 and 5.", "0 tens is less: 405 < 450."],
       point="We compare the biggest place first because a ten is worth more than any ones.", ell="Frame: “___ is less than ___.”", tier2="Build both with base 10.",
       watch="Saying 405 is more (5 ones). Response: “Hundreds first, then tens.”", tools=[{"k": "compare", "a": 405, "b": 450}],
       support=_S(["Build 405 and 450 with base 10.", "Match the flats. Compare the rods: 0 and 5."], ["Draw both on place value charts.", "Ring the tens."],
                  "“Same hundreds. 0 tens is less than 5 tens.”", {"k": "pvchart", "digits": 405}, {"k": "pvchart", "digits": 450})),
    gd(intro="We subtract 25 from 47.", steps=["Ones: 7 − 5 = 2.", "Tens: 4 − 2 = 2.", "Write 22."],
       point="We take ones from ones and tens from tens because they are different sizes.", ell="Frame: “___ ones take away ___ ones is ___.”",
       tier2="Build 47 with rods and cubes.", watch="Writing 72 (subtracts the wrong way). Response: “Take the bottom number away from the top.”",
       tools=[{"k": "column", "op": "-", "a": 47, "b": 25}],
       support=_S(["Build 47: 4 rods, 7 cubes.", "Take away 2 rods and 5 cubes. Count what is left."], ["Draw 4 sticks and 7 dots.", "Cross out 2 sticks and 5 dots."],
                  "“Ones from ones, tens from tens.”", {"k": "bundles", "tens": 4, "ones": 7})),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Bars side by side first (compare), then the ruler, then units on one scale.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 40, "to": 90, "step": 5, "labels": "all", "jumps": [[90, 50, "−40"], [50, 45, "−5"]]}, {"k": "bundles", "tens": 9, "ones": 0}, {"k": "base10", "a": 90, "b": 45, "op": "-"}],
        [{"k": "convert", "pair": "cm-mm", "rows": [1, 6]}, {"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 6}],
        [{"k": "compare", "a": 405, "b": 450}, {"k": "pvchart", "digits": 405}, {"k": "numberline", "from": 400, "to": 500, "step": 100, "labels": "ends", "marks": [405, 450]}],
        [{"k": "column", "op": "-", "a": 47, "b": 25}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "b": 25, "op": "-"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}],
        [{"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 1}, {"k": "convert", "pair": "cm-mm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 10, "step": 10, "label": "mm"}, "pairs": [[1, 10]]}],
        [{"k": "ruler", "unit": "cm", "length": 30, "mm": True}, {"k": "unitmeasure", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}], "unit": "cubes"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "120 cm", "value": 120}, {"label": "2 m", "value": 200}], "diff": "?", "answer": 80, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "100 mm", "value": 10}, {"label": "1 m", "value": 100}], "diff": "?", "answer": 90, "unit": "cm"}, {"k": "convert", "pair": "cm-mm", "rows": [10]}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 100, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "numberline", "from": 90, "to": 120, "step": 1, "labels": "ends", "marks": [98, 109, 112]}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "250 mm", "value": 25}, {"label": "20 cm", "value": 20}], "diff": "?", "answer": 5, "unit": "cm"}, {"k": "convert", "pair": "cm-mm", "rows": [25]}, {"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 250, "step": 10, "label": "mm"}, "pairs": [[25, 250]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "3 m", "value": 300}, {"label": "300 cm", "value": 300}], "diff": "?", "answer": 0, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [3]}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[3, 300]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "numberline", "from": 80, "to": 160, "step": 10, "labels": "all", "marks": [85, 99, 100, 110, 150]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": 28}, {"label": "width", "value": 21}], "diff": "?", "answer": 7, "unit": "cm"}, {"k": "ruler", "unit": "cm", "length": 30, "mm": True}, {"k": "numberline", "from": 0, "to": 28, "step": 1, "labels": "all", "jumps": [[0, 28, "28 cm"]]}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "5 m", "value": 500}, {"label": "50 cm", "value": 50}], "diff": "?", "answer": 450, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [5]}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "cm"}, "pairs": [[5, 500]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "40 mm", "value": 40}, {"label": "4 cm", "value": 40}], "diff": "?", "answer": 0, "unit": "mm"}, {"k": "convert", "pair": "cm-mm", "rows": [4]}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[4, 40]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "2 m", "value": 200}, {"label": "150 cm", "value": 150}], "diff": "?", "answer": 50, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}],
        [{"k": "convert", "pair": "m-cm", "rows": [1]}, {"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "numberline", "from": 100, "to": 140, "step": 10, "labels": "ends", "marks": [100, 105, 130]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "390 mm", "value": 39}, {"label": "1 m", "value": 100}], "diff": "?", "answer": 61, "unit": "cm"}, {"k": "convert", "pair": "cm-mm", "rows": [39]}, {"k": "doublenumberline", "top": {"from": 0, "to": 39, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 390, "step": 10, "label": "mm"}, "pairs": [[39, 390]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": "?"}, {"label": "width", "value": "?"}], "diff": "?"}, {"k": "ruler", "unit": "cm", "length": 30, "mm": True}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "9 cm", "value": 90}, {"label": "85 mm", "value": 85}], "diff": "?", "answer": 5, "unit": "mm"}, {"k": "convert", "pair": "cm-mm", "rows": [9]}, {"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[9, 90]]}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 200}, {"label": "blue", "value": 145}], "diff": "?", "answer": 55, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "170 cm", "value": 170}, {"label": "2 m", "value": 200}], "diff": "?", "answer": 30, "unit": "cm"}, {"k": "convert", "pair": "m-cm", "rows": [2]}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}],
        [{"k": "convert", "pair": "cm-mm", "rows": [7, 8]}, {"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 80, "step": 10, "label": "mm"}, "pairs": [[7, 70], [8, 80]]}, {"k": "numberline", "from": 60, "to": 90, "step": 1, "labels": "ends", "marks": [60, 70, 80]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 90, "b": 45, "op": "-"}, {"k": "pvchart", "digits": 90}], {"k": "bundles", "tens": 9, "ones": 0}),
        ({"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 6}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}),
        ([{"k": "base10", "a": 405, "op": "show"}, {"k": "pvchart", "digits": 405}], {"k": "pvchart", "digits": 405}),
        ([{"k": "base10", "a": 47, "b": 25, "op": "-"}, {"k": "pvchart", "digits": 47}], {"k": "bundles", "tens": 4, "ones": 7}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "length": 30}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "length": 10, "mm": True, "start": 0, "end": 1}, {"k": "convert", "pair": "cm-mm", "rows": [1]}),
        ({"k": "unitmeasure", "items": [{"name": "A", "len": 6, "color": "red"}, {"name": "B", "len": 9, "color": "blue"}], "unit": "cubes"}, {"k": "ruler", "unit": "cm", "length": 30, "mm": True}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "120 cm", "value": 120}, {"label": "2 m", "value": 200}], "diff": "?", "answer": 80, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[1, 100], [2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [1, 2]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "100 mm", "value": 10}, {"label": "1 m", "value": 100}], "diff": "?", "answer": 90, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 100, "step": 10, "label": "mm"}, "pairs": [[10, 100]]}, {"k": "convert", "pair": "cm-mm", "rows": [10]}]),
        ({"k": "numberline", "from": 90, "to": 120, "step": 1, "labels": "ends", "marks": [98, 109, 112]}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "250 mm", "value": 25}, {"label": "20 cm", "value": 20}], "diff": "?", "answer": 5, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 25, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 250, "step": 10, "label": "mm"}, "pairs": [[25, 250]]}, {"k": "convert", "pair": "cm-mm", "rows": [25]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "3 m", "value": 300}, {"label": "300 cm", "value": 300}], "diff": "?", "answer": 0, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 300, "step": 100, "label": "cm"}, "pairs": [[3, 300]]}, {"k": "convert", "pair": "m-cm", "rows": [3]}]),
        ({"k": "numberline", "from": 80, "to": 160, "step": 10, "labels": "all", "marks": [85, 99, 100, 110, 150]}, [{"k": "doublenumberline", "top": {"from": 0, "to": 1, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 100, "step": 100, "label": "cm"}, "pairs": [[1, 100]]}, {"k": "convert", "pair": "m-cm", "rows": [1]}]),
        ({"k": "ruler", "unit": "cm", "length": 30, "mm": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": 28}, {"label": "width", "value": 21}], "diff": "?", "answer": 7, "unit": "cm"}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "5 m", "value": 500}, {"label": "50 cm", "value": 50}], "diff": "?", "answer": 450, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 500, "step": 100, "label": "cm"}, "pairs": [[5, 500]]}, {"k": "convert", "pair": "m-cm", "rows": [5]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "40 mm", "value": 40}, {"label": "4 cm", "value": 40}], "diff": "?", "answer": 0, "unit": "mm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[4, 40]]}, {"k": "convert", "pair": "cm-mm", "rows": [4]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "2 m", "value": 200}, {"label": "150 cm", "value": 150}], "diff": "?", "answer": 50, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [2]}]),
        ({"k": "numberline", "from": 100, "to": 140, "step": 10, "labels": "ends", "marks": [100, 105, 130]}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "390 mm", "value": 39}, {"label": "1 m", "value": 100}], "diff": "?", "answer": 61, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 39, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 390, "step": 10, "label": "mm"}, "pairs": [[39, 390]]}, {"k": "convert", "pair": "cm-mm", "rows": [39]}]),
        ({"k": "ruler", "unit": "cm", "length": 30, "mm": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "length", "value": "?"}, {"label": "width", "value": "?"}], "diff": "?"}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "9 cm", "value": 90}, {"label": "85 mm", "value": 85}], "diff": "?", "answer": 5, "unit": "mm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[9, 90]]}, {"k": "convert", "pair": "cm-mm", "rows": [9]}]),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "red", "value": 200}, {"label": "blue", "value": 145}], "diff": "?", "answer": 55, "unit": "cm"}, {"k": "numberline", "from": 140, "to": 200, "step": 5, "labels": [140, 145, 150, 200], "jumps": [[145, 150, "+5"], [150, 200, "+50"]]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "170 cm", "value": 170}, {"label": "2 m", "value": 200}], "diff": "?", "answer": 30, "unit": "cm"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 200, "step": 100, "label": "cm"}, "pairs": [[2, 200]]}, {"k": "convert", "pair": "m-cm", "rows": [2]}]),
        ({"k": "numberline", "from": 60, "to": 90, "step": 1, "labels": "ends", "marks": [60, 70, 80]}, {"k": "convert", "pair": "cm-mm", "rows": [7, 8]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 90 − 45 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 90, 'step': 5, 'labels': 'all', 'jumps': [[90, 50, '−40'], [50, 45, '−5']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [1, 6]}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 405 < 450', tool={'k': 'compare', 'a': 405, 'b': 450}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 47 − 25 with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 (the number cards): 22', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'ruler', 'unit': 'cm', 'length': 30}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'ruler', 'unit': 'cm', 'length': 10, 'mm': True, 'start': 0, 'end': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: A or B?', choices=['A', 'B'], answer='B', correct_when='Shows B: B', tool={'k': 'ruler', 'unit': 'cm', 'length': 30, 'mm': True}),
    ],
    "ido": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 200 cm · 120 cm < 2 m', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '120 cm', 'value': 120}, {'label': '2 m', 'value': 200}], 'diff': '?', 'answer': 80, 'unit': 'cm'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): 10 cm · 100 mm < 1 m', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '100 mm', 'value': 10}, {'label': '1 m', 'value': 100}], 'diff': '?', 'answer': 90, 'unit': 'cm'}),
        dict(mode='tap', card='word', prompt='Ali is 1 m 12 cm, Sara is 98 cm and Omar is 109 cm: order them from the shortest, one at a time.', steps=[{'prompt': 'The shortest is ___.', 'choices': ['Ali', 'Sara', 'Omar'], 'answer': 'Sara', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['Ali', 'Sara', 'Omar'], 'answer': 'Omar', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['Ali', 'Sara', 'Omar'], 'answer': 'Ali', 'card': 'word'}], correct_when='Points to Sara (98 cm), then Omar (109 cm), then Ali (112 cm)', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1]}),
    ],
    "wedo": [
        dict(mode='tap', card='word', prompt='Point to the longer length: 250 mm or 20 cm.', choices=['250 mm', '20 cm'], answer='250 mm', correct_when='Points to or taps 250 mm: 250 mm (25 cm)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '250 mm', 'value': 25}, {'label': '20 cm', 'value': 20}], 'diff': '?', 'answer': 5, 'unit': 'cm'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): =', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '3 m', 'value': 300}, {'label': '300 cm', 'value': 300}], 'diff': '?', 'answer': 0, 'unit': 'cm'}),
        dict(mode='tap', card='word', prompt='Point to all the lengths longer than 1 m.', choices=['85 cm', '1 m 10 cm', '150 cm', '99 cm'], answers=['1 m 10 cm', '150 cm'], correct_when='Points to 1 m 10 cm and 150 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1]}),
        dict(mode='say', prompt='Measure the length and the width of your book in cm and tell me the difference.', frame='The difference is ___ cm.', correct_when='Says it: answers vary. Example: length 28 cm, width 21 cm, difference 7 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'length', 'value': 28}, {'label': 'width', 'value': 21}], 'diff': '?', 'answer': 7, 'unit': 'cm'}),
    ],
    "youdo": [
        dict(mode='tap', card='word', prompt='Point to the longer length: 5 m or 50 cm.', choices=['5 m', '50 cm'], answer='5 m', correct_when='Points to or taps 5 m: 5 m (500 cm)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '5 m', 'value': 500}, {'label': '50 cm', 'value': 50}], 'diff': '?', 'answer': 450, 'unit': 'cm'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='=', correct_when='Shows = (equal to): =', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '40 mm', 'value': 40}, {'label': '4 cm', 'value': 40}], 'diff': '?', 'answer': 0, 'unit': 'mm'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): >', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '2 m', 'value': 200}, {'label': '150 cm', 'value': 150}], 'diff': '?', 'answer': 50, 'unit': 'cm'}),
        dict(mode='say', prompt='Tell me the order, from the start.', frame='___, then ___, then ___.', correct_when='Says it (or points while the adult says it): 1 m, 1 m 5 cm, 130 cm', tool={'k': 'convert', 'pair': 'm-cm', 'rows': [1]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. 390 mm = 39 cm, less than 100 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '390 mm', 'value': 39}, {'label': '1 m', 'value': 100}], 'diff': '?', 'answer': 61, 'unit': 'cm'}),
        dict(mode='say', prompt='Measure the length and the width of your desk in cm and tell me the difference.', frame='The difference is ___ cm.', correct_when='Says it: answers vary (length − width)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'length', 'value': '?'}, {'label': 'width', 'value': '?'}], 'diff': '?'}),
        dict(mode='say', prompt='Tell me your answer and how you know.', frame='I know because ___.', correct_when='Says it (or points while the adult says it): 9 cm is longer: 9 cm = 90 mm and 90 > 85', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '9 cm', 'value': 90}, {'label': '85 mm', 'value': 85}], 'diff': '?', 'answer': 5, 'unit': 'mm'}),
        dict(mode='hold_up', card='number', prompt='Show how many cm longer with your number cards.', choices=[54, 55, 56], answer=55, correct_when='Shows 55 cm after the steps: 2 m = 200 cm · 200 − 145 = 55 cm', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': 'red', 'value': 200}, {'label': 'blue', 'value': 145}], 'diff': '?', 'answer': 55, 'unit': 'cm'}),
    ],
    "exit": [
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='<', correct_when='Shows < (less than): < (2 m = 200 cm)', tool={'k': 'barmodel', 'mode': 'compare', 'bars': [{'label': '170 cm', 'value': 170}, {'label': '2 m', 'value': 200}], 'diff': '?', 'answer': 30, 'unit': 'cm'}),
        dict(mode='tap', card='word', prompt='Order 60 mm, 8 cm and 7 cm from the longest, one at a time.', steps=[{'prompt': 'The longest is ___.', 'choices': ['60 mm', '8 cm', '7 cm'], 'answer': '8 cm', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['60 mm', '8 cm', '7 cm'], 'answer': '7 cm', 'card': 'word'}, {'prompt': 'Then ___.', 'choices': ['60 mm', '8 cm', '7 cm'], 'answer': '60 mm', 'card': 'word'}], correct_when='Points to 8 cm, then 7 cm, then 60 mm (60 mm = 6 cm)', tool={'k': 'convert', 'pair': 'cm-mm', 'rows': [7, 8]}),
    ],
})
