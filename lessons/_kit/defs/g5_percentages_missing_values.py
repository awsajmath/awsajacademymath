"""Grade 5 · Percentages - missing values (G5 W36).
Sources: WRM Year 6 Spring Block 4 (Fractions, decimals and percentages) Step 9 teaching slides, worksheet, answers,
true or false, TA pre-teach and its Guide D teaching guide (Curriculum Hub). We know a part and its percent and find
the whole: count how many lots of the percent make 100%, then multiply (25% = 60, so 100% = 4 × 60), or find a small
unit first (30% = 210, so 10% = 70 and 100% = 700; 12% = 36, so 1% = 3 and 100% = 300). The whole is bigger than the
part. Pictures: a percent bar with the known part filled in and the whole marked "?", a "find 10%, then scale" ladder.
Test formats practised: 4-option multiple choice, circle all that apply, True / False, "Explain why", a 2-step word
problem with its own working grid. Year build yb70."""
from lessons import lines
from defs._yb70 import N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices
from defs._yb70_pct import pb, ladder, BAR_T, COL_T

WARM4 = [
    calc("720 ÷ 6 =", "120", "Divide", "fluency"),
    calc("25% of 80 =", "20", "Percentages", "last week"),
    Wm(wq("Solve.", None, "4y = 36&nbsp;&nbsp; y = {B}"), "9", "Solve 4y = 36.", "Equations", "last month"),
    Wm(big("Round 4.67 to 1 decimal place.<br>{B}"), "4.7", "Round 4.67 to 1 decimal place.", "Decimals", "last term"),
]

L = dict(
    id="G5_Percentages_missing_values", warm_h=30, check_h=46,
    tools=["barmodel", "decimalgrid", "column", "multchart"],
    grade="Grade 5",
    title="Percentages - missing values",
    ican="I can find the whole when I know a percent of it.",
    ccss="6.RP.A.3",
    wrm="WRM Year 6 · Spring Block 4 · Step 9",
    prereq=[
        dict(q=big("10% of 350 = {B}"), a="35", slide="Find 10% of 350."),
        dict(q=big("How many lots of 25% make 100%?<br>{B}"), a="4", slide="How many lots of 25% make 100%?"),
        calc("70 × 10 =", "700", "Multiply", "check"),
    ],
    intro=dict(
        vocab=[("the whole", "100%: all of the amount"), ("lots of", "how many copies: 4 lots of 25% make 100%"),
               ("missing value", "the number we must find")],
        svg=pb(4, top="?", cells=["20", "20", "20", "20"], shade=1),
        rule="Find how many lots of the percent make 100%. Multiply the part by that number. The whole is bigger than the part.",
        stem="If ___% is ___, then 100% is ___.",
    ),
    ido=[
        dict(prompt="50% of a number is 250. Find the number.", svg=pb(2, top="?", cells=["250", None], shade=1),
             work=fr("50% of {B} = 250"), a="500", notes="2 lots of 50% make 100%. 250 × 2 = 500. The whole is bigger than the part."),
        dict(prompt="25% of a number is 250. Find the number.", svg=pb(4, top="?", cells=["250", None, None, None], shade=1),
             work=fr("25% of {B} = 250"), a="1,000", notes="4 lots of 25% make 100%. 250 × 4 = 1,000."),
        dict(wide=True, prompt="30% of a number is 210. Find the number.", svg=pb(10, top="?", shade=3, brace=(0, 2, "30% = 210")),
             work=frs("210 ÷ 3 = {B}", "So 10% = {B}", "100% = {B}"), a="70; 70; 700",
             notes="30% is 3 lots of 10%, so 10% is 210 ÷ 3 = 70. 10 lots of 10% make 100%: 70 × 10 = 700."),
    ],
    wedo=[
        dict(wide=True, prompt="Find the missing number.", svg=pb(10, top="?", cells=["342"] + [None] * 9, shade=1), work=fr("10% of {B} = 342"),
             a="3,420", notes="10 lots of 10% make 100%: 342 × 10 = 3,420."),
        dict(prompt="Maha says: “10% of a number is 200. I divide by 10, so the number is 20.” Circle True or False.",
             work=TF + fr("The number is {B}."), a="False. 200 × 10 = 2,000.",
             notes="200 is only a part. The whole must be bigger: 10 lots of 200 = 2,000."),
        dict(prompt="12% of a number is 36. Find 1%. Then find the number.", work=frs("1% = {B}", "100% = {B}"), a="3; 300",
             notes="12 is not easy to scale, so find 1%: 36 ÷ 12 = 3. 100 lots of 1%: 3 × 100 = 300."),
        dict(prompt="25% of a number is 35. What is the number? Circle one.", work=mc(["8.75", "70", "140", "350"]), a="c) 140",
             notes="4 lots of 25% make 100%: 35 × 4 = 140."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the missing number.", svg=pb(4, top="?", cells=["60", None, None, None], shade=1),
             work=fr("25% of {B} = 60"), a="240"),
        dict(stars=1, prompt="Find the missing number.", svg=pb(2, top="?", cells=["342", None], shade=1), work=fr("50% of {B} = 342"), a="684"),
        dict(stars=1, prompt="20% of a number is 30. Complete the steps.", svg=ladder([("20%", "30"), ("10%", None), ("100%", None)], ["÷ 2", "× 10"]),
             work="", a="10% = 15; 100% = 150"),
        dict(stars=2, prompt="Find the missing numbers.", work=frs("20% of {B} = 60", "10% of {B} = 40"), a="300; 400"),
        dict(stars=2, prompt="Write the missing percent.", work=frs("{B}% of 400 = 100", "{B}% of 300 = 30"), a="25; 10"),
        dict(stars=2, prompt="Circle all that are true.", work=choices(["50% of 80 = 40", "25% of 40 = 80", "10% of 300 = 30", "75% of 40 = 30"]),
             a="50% of 80 = 40; 10% of 300 = 30; 75% of 40 = 30"),
        dict(stars=3, prompt="40% of the children in a school are boys. There are 188 boys. The rest are girls. How many girls are there?",
             work=frs("10% = {B}", "100% = {B}", "Girls = {B}"), a="47; 470; 282 girls", multistep=True),
        dict(stars=3, prompt="Hamad says: “60% of a number is 30, so the number is 18.” Explain why Hamad is wrong.",
             work=fr("The number is {B}") + fr("because") + lines(1),
             a="The number is 50. 10% = 30 ÷ 6 = 5, so 100% = 50. The whole must be bigger than 30.", multistep=True),
    ],
    exit=[
        dict(wide=True, prompt="25% of a number is 45. What is the number?", work=fr("The number is {B}."), a="180"),
        dict(wide=True, prompt="15% of a number is 90. What is the number? Show how.", work=fr("1% = {B}&nbsp;&nbsp;&nbsp; 100% = {B}"), a="6; 600"),
    ],
)
L["student_intro"] = "In this lesson we will find the whole when we know a percent of it. The whole is bigger than the part."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, a bar in 4 parts for box 2, cubes for box 3 and a number line for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 4 · Step 9 · Percentages – missing values"
L["guide_url"] = "https://drive.google.com/file/d/1_UeP3iXwpVm7_7ti5_o_4LQkw2L60eV2/view"
L["guide"] = guide(
    one="We know a percent of a number and find the whole: “If ___% is ___, then 1% (or 10%) is ___, so 100% is ___.”",
    dnm="count how many lots of the percent make 100%, then scale up. The whole is always bigger than the part (sense-check).",
    model="A percent bar with the known part filled in, the other equal parts empty and “?” over the whole; a ladder: part, small unit, 100%.",
    avoid="Multiplying by the percent number (210 × 30); finding a percent OF the part (this is the reverse of the last 2 lessons); 1% when 50%, 25% or 10% is simpler.",
    strands=["divide (fluency)", "percentages (last week)", "equations (last month)", "decimals (last term)"],
    checks=["10% of 350 = 35.", "4 lots of 25% make 100%.", "70 × 10 = 700."],
    gate="if students cannot say how many lots of a percent fit in 100%, fold paper strips into halves and quarters first (instructional assistant pre-teach).",
    vocab=[("the whole", "100%: all of the amount"), ("lots of", "how many copies"), ("missing value", "the number we must find")],
    words=["“How many lots of ___% are in 100%?”", "“If you know ___%, how can you find 10%? Then 100%?”", "“What is the simplest percent to find first?”",
           "“Is the whole bigger than the part?”"],
    routine="Read which percent we know, draw the bar, find the small unit, multiply up to 100%, sense-check.",
    route=["50% = 250: × 2 = 500.", "25% = 250: × 4 = 1,000.", "30% = 210: 10% = 70, 100% = 700.",
           "10% = 342: × 10.", "Maha's mistake: divided instead of multiplied.", "12% = 36: 1% = 3, 100% = 300."],
    ido_watch=["<b>210 × 30:</b> “How many 30% parts make 100%? Find 10% first.”", "<b>Divides the part:</b> “Is the whole bigger or smaller?”"],
    talk="Partner A reads the part and the percent, partner B says “If ___% is ___, then 100% is ___.” Swap.",
    wedo_watch=["<b>Agrees with Maha:</b> “Is 20 bigger than 200? The whole is bigger.”", "<b>12% → ÷ 10:</b> “Find 1%: ÷ 12.”"],
    stuck="Draw the bar. Write the part in 1 box. Write it in every box. Add them up.",
    indep="Check every student's first ★ bar within 2 minutes. Bar strips and grid paper on the tables.",
    skip="Protect: the whole from 50%, 25% and 10% with a bar (★). Leave the 1% route, the school story and Hamad until the simple routes are secure.",
    exits=["180. Shows: × 4 for 25%.", "6, then 600. Shows: the 1% route."],
    show="Maha: 10% of a number is 200, so the number is 20. “Is that the whole? Is it bigger than the part?” (No: 2,000.)",
    stems="“There are ___ lots of ___% in 100%.” “If ___% is ___, then 1% is ___, so 100% is ___.” “The whole must be bigger than the part.”",
    support="Bar model strips (2, 4 and 10 parts), paper strips to fold, a multiplication chart, grid paper.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: the whole, lots of and missing value.",
                      point="1 part is 25% = 20. 4 lots of 25% make 100%, so the whole is 4 × 20 = 80.",
                      ell="Point to 1 part: “25% is 20.” Point to the whole: “100% is ?” Students echo.",
                      student="“If 25% is 20, then 100% is 80.” Choral, partner, alone.",
                      tier2="Fold a paper strip in 4. Write 20 in each part. Add the 4 parts.",
                      watch="Students who write 5 (20 ÷ 4). Response: “Is the whole bigger or smaller than 1 part?”")

attach(L, {
    "prereq": [
        N("In this problem we find 10%.", "10 equal parts: 350 ÷ 10 = 35.", ["÷ 10.", "Each digit moves 1 place right."], "Frame: “10% of 350 is ___.”",
          "Bar in 10 parts.", "Writing 3.5. Response: “÷ 10 once.”", tools=[BAR_T(350, 10)]),
        N("In this problem we count lots of 25%.", "25% + 25% + 25% + 25% = 100%: 4 lots.", ["Count up in 25%.", "Stop at 100%."],
          "Frame: “There are 4 lots of 25% in 100%.”", "Fold a paper strip in 4.", "Writing 25. Response: “How many parts?”",
          stuck="Gate: if this is not secure, fold paper strips first.", tools=[BAR_T(100, 4)]),
        N("In this problem we multiply by 10.", "70 × 10: each digit moves 1 place left: 700.", ["7 tens × 10 = 7 hundreds."],
          "Frame: “70 × 10 = ___.”", "Place value chart.", "Writing 7,000. Response: “× 10 once.”",
          tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "700"}]),
    ],
    "ido": [
        N("In this problem we find the whole from 50%.", "2 lots of 50% make 100%: 250 × 2 = 500.",
          ["Write 250 in 1 part.", "2 parts make the whole.", "250 × 2 = 500."], "Frame: “If 50% is 250, then 100% is 500.”",
          "Fold a strip in half.", "Halving (125). Response: “Is the whole bigger or smaller than the part?”",
          say="“How many lots of 50% are in 100%?”", tools=[BAR_T(500, 2)]),
        N("In this problem we find the whole from 25%.", "4 lots of 25% make 100%: 250 × 4 = 1,000.", ["Write 250 in each part.", "× 4."],
          "Frame: “If 25% is 250, then 100% is 1,000.”", "Fold a strip in 4.", "× 25. Response: “Count the parts: 4.”", tools=[BAR_T(1000, 4)]),
        N("In this problem we go through 10%.", "30% is 3 lots of 10%: 210 ÷ 3 = 70. 100% is 10 lots: 700.",
          ["Divide by 3: 10% = 70.", "Multiply by 10: 700."], "Frame: “If 30% is 210, then 10% is 70, so 100% is 700.”",
          "Point to the 3 parts under the brace.", "210 × 30. Response: “Find 10% first.”", tools=[BAR_T(700, 10)]),
    ],
    "wedo": [
        N("In this problem we find the whole from 10%.", "10 lots of 10%: 342 × 10 = 3,420.", ["× 10.", "Each digit moves 1 place left."],
          "Frame: “If 10% is 342, then 100% is ___.”", "Place value chart.", "Writing 34.2. Response: “The whole is bigger.”", tools=[BAR_T(3420, 10)]),
        N("In this problem we check Maha.", "200 is a part, so the whole is bigger: 200 × 10 = 2,000. Maha divided.",
          ["Is 20 bigger than 200? No.", "Circle False.", "× 10: 2,000."], "Frame: “Maha is wrong because ___.”", "Bar in 10 parts: 200 in each.",
          "Agreeing. Response: “Is the whole bigger than the part?”", tools=[BAR_T(2000, 10)]),
        N("In this problem we go through 1%.", "36 ÷ 12 = 3 is 1%. 100 lots of 1%: 300.", ["÷ 12: 3.", "× 100: 300."],
          "Frame: “If 12% is 36, then 1% is 3, so 100% is 300.”", "Hundred square: 12 squares make 36.", "× 12. Response: “Find 1% first.”",
          tools=[{"k": "decimalgrid", "grid": 100, "shaded": 12}]),
        N("In this problem we choose the whole.", "4 lots of 25%: 35 × 4 = 140.", ["4 parts.", "× 4.", "Circle c)."], "Frame: “If 25% is 35, then 100% is ___.”",
          "Forced choice: × 4 or ÷ 4?", "Circling 8.75 (÷ 4). Response: “The whole is bigger.”", tools=[BAR_T(140, 4)]),
    ],
    "youdo": [
        N("In this problem we use a bar.", "4 lots of 25%: 60 × 4 = 240.", ["4 parts.", "60 × 4."], "Frame: “If 25% is 60, then 100% is ___.”",
          "Write 60 in every part.", "Writing 15. Response: “Bigger or smaller?”", tell="“The whole is bigger than the part.”", tools=[BAR_T(240, 4)]),
        N("In this problem we use a bar.", "2 lots of 50%: 342 × 2 = 684.", ["Double 342."], "Frame: “If 50% is 342, then 100% is ___.”",
          "Write 342 in both parts.", "Writing 171. Response: “Double, not halve.”", tell="“50% is half the whole.”", tools=[BAR_T(684, 2)]),
        N("In this problem we use a ladder.", "20% = 30, so 10% = 15 and 100% = 150.", ["÷ 2: 15.", "× 10: 150."], "Frame: “If 20% is 30, then 10% is ___.”",
          "Bar in 10 parts: 2 parts make 30.", "Writing 60. Response: “Find 10%, then × 10.”", tell="“Follow the arrows.”", tools=[BAR_T(150, 10)]),
        N("In this problem we find 2 wholes.", "20% is 1 of 5 parts: 60 × 5 = 300. 10% is 1 of 10 parts: 40 × 10 = 400.",
          ["How many lots of 20% in 100%? 5.", "× 5.", "10%: × 10."], "Frame: “There are ___ lots of ___% in 100%.”", "Bar strips.",
          "60 × 20. Response: “How many 20% parts?”", tell="“Count the groups first.”", tools=[BAR_T(300, 5)]),
        N("In this problem we find the percent.", "100 is 1 quarter of 400: 25%. 30 is 1 tenth of 300: 10%.",
          ["How many 100s make 400? 4.", "1 of 4 parts is 25%.", "30 × 10 = 300, so 10%."], "Frame: “___ is ___% of ___.”", "Bar strips.",
          "Writing 100%. Response: “Is 100 all of 400?”", tell="“How many parts make the whole?”", tools=[BAR_T(400, 4)]),
        N("In this problem we circle all that are true.", "40 is half of 80. 10% of 300 = 30. 75% of 40 = 30. 25% of 40 is 10, not 80.",
          ["Work out each card.", "Circle every true one."], "Frame: “It is true because ___.”", "Bar strips.",
          "Circling 25% of 40 = 80. Response: “Can a part be bigger than the whole?”", tell="“Circle all, not just 1.”", tools=[BAR_T(40, 4)]),
        N("In this problem we solve a 2-step story.", "40% = 188, so 10% = 47 and 100% = 470. Girls: 470 − 188 = 282.",
          ["10% = 188 ÷ 4 = 47.", "100% = 47 × 10 = 470.", "Girls = 470 − 188 = 282."], "Pre-teach “the rest”. Frame: “There are ___ girls.”",
          "Bar in 10 parts: 4 parts are boys.", "Stopping at 470. Response: “How many are girls?”", tell="“Find all the children. Then subtract the boys.”",
          reveals="The whole from 40%, then a part. Skip if overloaded.", tools=[BAR_T(470, 10)]),
        N("In this problem we explain a mistake.", "60% = 30, so 10% = 5 and 100% = 50. 18 is smaller than 30, so it cannot be the whole.",
          ["10% = 30 ÷ 6 = 5.", "100% = 50.", "Write why 18 is wrong."], "Frame: “The whole must be bigger than ___.”", "Bar in 10 parts: 6 parts make 30.",
          "Agreeing with 18. Response: “Is 18 bigger than 30?”", tell="“Check: the whole is bigger.”", reveals="Uses the sense-check to reason.",
          tools=[BAR_T(50, 10)]),
    ],
    "exit": [
        N("In this problem we find the whole from 25%.", "45 × 4 = 180.", ["× 4."], "Read the question aloud.", "Read aloud; no prompting.",
          "Writing 11.25. Note it.", reveals="The whole from a simple percent.", tools=[{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 45, "answer": 180}]),
        N("In this problem we go through 1%.", "90 ÷ 15 = 6; 6 × 100 = 600.", ["÷ 15.", "× 100."], "Read the question aloud.", "Read aloud.",
          "90 × 15. Note it.", reveals="The whole from a harder percent via 1%.", tools=[{"k": "decimalgrid", "grid": 100, "shaded": 15}, {"k": "column", "op": "÷", "a": 90, "b": 15}]),
    ],
})


# ---------- 26 Nov additions (qw6): support card on every problem, warm-up guides with tools ----------
from lessons import _gd


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return _gd(support=d)


def _cards(kind, cards):
    assert len(cards) == len(L[kind]), (kind, len(cards), len(L[kind]))
    for p, c in zip(L[kind], cards):
        p["guide"] = p.get("guide", "") + c


import json as _json, html as _html, re as _re


def _whole_unknown(p):
    """qw6: in a find-the-whole problem the bar model tool opened with the whole already shown; make it the "?" (tap to show)."""
    def fix(m):
        t = _json.loads(_html.unescape(m.group(1)))
        for d in t:
            if d.get("k") == "barmodel" and d.get("mode") == "share" and isinstance(d.get("total"), (int, float)):
                d["answer"] = d["total"]; d["total"] = "?"
        return f'data-tools="{_html.escape(_json.dumps(t))}"'
    p["guide"] = _re.sub(r'data-tools="([^"]*)"', fix, p["guide"], count=1)


for _k, _ix in (("ido", (0, 1, 2)), ("wedo", (0, 1, 3)), ("youdo", (0, 1, 2, 3, 6, 7))):
    for _i in _ix:
        _whole_unknown(L[_k][_i])

SHW = lambda pct, part, whole: {"k": "barmodel", "mode": "share", "total": "?", "groups": 100 // pct if 100 % pct == 0 else 10, "each": part if 100 % pct == 0 else part * 10 // pct, "answer": whole}


def WH(pct, part, whole, via=None):
    """support: pct% of the whole is part; find the whole."""
    if 100 % pct == 0:
        n = 100 // pct
        conc = [f"Make 1 tower of {part} cubes (or a {part} card): it is {pct}%.", f"{pct}% fits into 100% {n} times: make {n} equal towers.", f"Count them all: {n} × {part} = {whole:,}."]
        vis = [f"Bar model: {n} equal parts, one labeled {part}.", f"The whole bar: {part} × {n} = {whole:,}."]
        say = f"“{n} lots of {pct}% make 100%. So {n} lots of {part}.”"
    else:
        u = 10 if pct % 10 == 0 else 1
        k = pct // u
        one = part // k
        conc = [f"{pct}% is {k} lots of {u}%. Share {part} counters into {k} groups: {u}% = {one}.", f"100% is {100 // u} lots of {u}%: {one} × {100 // u} = {whole:,}."]
        vis = [f"Bar of 10 parts (or a hundred square): shade {pct}%. Label it {part}.", f"Each {u}% is {one}. Fill the whole bar."]
        say = f"“Find {u}% first. Then make 100%.”"
    if via: conc.append(via)
    return _sup(conc, vis, say, [SHW(pct, part, whole), {"k": "decimalgrid", "grid": 100, "shaded": pct}])


_cards("prereq", [
    _sup(["Make 350 with counters: 3 hundreds, 5 tens.", "Share into 10 equal groups: 35 each."], ["Bar of 350 in 10 equal parts."], "“10% is 1 of 10 equal parts.”",
         [{"k": "barmodel", "mode": "share", "total": 350, "groups": 10, "each": "?", "answer": 35}]),
    _sup(["Cut a hundred square into 25% pieces.", "Count the pieces: 4."], ["Bar of 100% in 4 parts of 25%."], "“4 quarters make a whole.”",
         [{"k": "barmodel", "mode": "share", "total": 100, "groups": "?", "each": 25, "answer": 4}, {"k": "decimalgrid", "grid": 100, "shaded": 25}]),
    _sup(["Make 70 with 7 ten counters.", "Make it 10 times bigger: exchange each 10 for 100: 700."], ["Place value chart: 7 moves from tens to hundreds."],
         "“10 times bigger: each digit is worth 10 times as much.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}]),
])
_cards("ido", [WH(50, 250, 500), WH(25, 250, 1000), WH(30, 210, 700)])
_cards("wedo", [WH(10, 342, 3420), WH(10, 200, 2000, "Maha divided, but the whole must be bigger than the part: 200 × 10."), WH(12, 36, 300), WH(25, 35, 140)])
_cards("youdo", [WH(25, 60, 240), WH(50, 342, 684), WH(20, 30, 150),
                 _sup(["20% = 60: 5 towers of 60 make 100%: 300.", "10% = 40: 10 towers of 40 make 100%: 400."], ["Two bars: 5 parts of 60; 10 parts of 40."],
                      "“How many lots of the percent make 100%?”", [SHW(20, 60, 300), SHW(10, 40, 400)]),
                 _sup(["Share 400 into equal parts until 1 part is 100: 4 parts, so 25%.", "Share 300 into parts of 30: 10 parts, so 10%."],
                      ["Bar of 400 in 4 parts; bar of 300 in 10 parts."], "“How many of the part fit in the whole?”",
                      [{"k": "barmodel", "mode": "share", "total": 400, "groups": "?", "each": 100, "answer": 4}, {"k": "barmodel", "mode": "share", "total": 300, "groups": "?", "each": 30, "answer": 10}]),
                 _sup(["Check each one with counters: 80 in 2 groups (40).", "40 in 4 groups is 10, not 80.", "300 in 10 groups is 30. 40 in 4 groups is 10; 3 groups is 30."],
                      ["Bar models for each line."], "“A part is never bigger than the whole.”",
                      [{"k": "barmodel", "mode": "share", "total": 80, "groups": 2, "each": "?", "answer": 40}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": "?", "answer": 10}]),
                 WH(40, 188, 470, "Girls are the other 60%: 470 − 188 = 282."),
                 WH(60, 30, 50, "Hamad's 18 is smaller than 30. The whole must be bigger than the part.")])
_cards("exit", [WH(25, 45, 180), WH(15, 90, 600)])

L["warm4_guides"] = [
    _gd(intro="In this box we divide a 3-digit number by 6.", steps=["720 is 72 tens.", "72 tens ÷ 6 = 12 tens.", "120."], point="72 ÷ 6 = 12, so 72 tens ÷ 6 = 12 tens.",
        ell="Frame: “720 divided by 6 is ___.”", tier2="Multiplication chart: 6 × 12.", watch="Writing 12 or 1,200.", tools=[{"k": "column", "op": "÷", "a": 720, "b": 6, "layout": "short"}],
        support=dict(concrete=["Make 720 with 72 ten counters.", "Share into 6 groups: 12 tens each.", "12 tens = 120."], visual=["Bar of 720 in 6 parts of 120."],
                     say="“Think in tens: 72 tens.”", tools=[{"k": "barmodel", "mode": "share", "total": 720, "groups": 6, "each": "?", "answer": 120}])),
    _gd(intro="In this box we find 25% of an amount.", steps=["25% is 1 quarter.", "80 ÷ 4 = 20."], point="25 out of 100 is 1 out of 4 equal parts.",
        ell="Frame: “25% of 80 is ___.”", tier2="Bar of 80 in 4 parts.", watch="Writing 25 or 320.", tools=[{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}],
        support=dict(concrete=["Take 80 counters.", "Share into 4 groups: 20."], visual=["Bar of 80 in 4 parts of 20."], say="“25% is a quarter.”",
                     tools=[{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}])),
    _gd(intro="In this box we solve an equation.", steps=["4y means 4 × y.", "4 × ? = 36.", "y = 9."], point="4y = 36 means 4 equal groups make 36.",
        ell="Frame: “y is ___.”", tier2="Bar of 36 in 4 parts.", watch="Writing 32 (36 − 4).", tools=[{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}],
        support=dict(concrete=["Take 36 cubes.", "Share into 4 bags (4 y's).", "Each bag: 9."], visual=["Bar: y | y | y | y = 36."], say="“4 equal bags make 36.”",
                     tools=[{"k": "equalgroups", "groups": 4, "each": 9, "total": 36}])),
    _gd(intro="In this box we round to 1 decimal place.", steps=["4.67 is between 4.6 and 4.7.", "Look at the hundredths: 7.", "Round up: 4.7."], point="4.67 is closer to 4.7.",
        ell="Frame: “4.67 is closer to ___.”", tier2="Number line 4.6 to 4.7.", watch="Writing 4.6 or 5.",
        tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}],
        support=dict(concrete=["Shade 4.67 on decimal grids.", "67 hundredths is closer to 70 than 60."], visual=["Number line 4.6 to 4.7 with 4.67 marked."], say="“Which tenth is closer?”",
                     tools=[{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}, {"k": "decimalgrid", "shaded": 67}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# barmodel doublenumberline percentgrid decimalgrid column (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "column", "op": "÷", "a": 720, "b": 6, "layout": "short"}, {"k": "barmodel", "mode": "share", "total": 720, "groups": 6, "each": "?", "answer": 120}, {"k": "pvchart", "digits": "720", "cols": ["H", "T", "O"]}],
        [{"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}, {"k": "barbuilder", "story": "25% of 80 =", "target": {"mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}, {"k": "equalgroups", "groups": 4, "each": 9, "total": 36}, {"k": "barbuilder", "story": "Solve. 4y = 36 y =", "target": {"mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9, "k": "barmodel"}}],
        [{"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}, {"k": "decimalgrid", "shaded": 67}, {"k": "zoomline", "n": "4.67"}],
    ],
    "prereq": [
        [{"k": "barmodel", "mode": "share", "total": 350, "groups": 10, "each": 35.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 350, "step": 35, "label": "amount"}, "pairs": [[100, 350], [10, "?"]], "answers": [35]}, {"k": "percentgrid", "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": 100, "groups": 4, "each": 25.0}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
        [{"k": "column", "op": "x", "a": "70", "b": "10", "mode": "steps"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "700"}, {"k": "base10", "a": 700, "op": "show"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 2, "each": 250.0, "answer": 500}, {"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 250.0, "answer": 1000}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 70.0, "answer": 700}, {"k": "percentgrid", "shaded": 30}, {"k": "decimalgrid", "grid": 100, "shaded": 30}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 342.0, "answer": 3420}, {"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 200.0, "answer": 2000}, {"k": "percentgrid", "shaded": 10}, {"k": "decimalgrid", "grid": 100, "shaded": 10}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 30, "answer": 300}, {"k": "percentgrid", "shaded": 12}, {"k": "decimalgrid", "grid": 100, "shaded": 12}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 35.0, "answer": 140}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 60.0, "answer": 240}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 2, "each": 342.0, "answer": 684}, {"k": "percentgrid", "shaded": 50}, {"k": "decimalgrid", "grid": 100, "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 15.0, "answer": 150}, {"k": "percentgrid", "shaded": 20}, {"k": "decimalgrid", "grid": 100, "shaded": 20}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 5, "each": 60.0, "answer": 300}, {"k": "percentgrid", "shaded": 20}, {"k": "barbuilder", "story": "Find the missing numbers.", "target": {"mode": "share", "total": "?", "groups": 5, "each": 60.0, "answer": 300, "k": "barmodel"}}],
        [{"k": "barmodel", "mode": "share", "total": 400, "groups": 4, "each": 100.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 300, "step": 30, "label": "amount"}, "pairs": [[100, 300], [100, "?"]], "answers": [300]}, {"k": "percentgrid", "shaded": 100}],
        [{"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": 10.0}, {"k": "doublenumberline", "top": {"from": 0, "to": 100, "step": 10, "label": "%"}, "bottom": {"from": 0, "to": 80, "step": 8, "label": "amount"}, "pairs": [[100, 80], [50, "?"]], "answers": [40]}, {"k": "percentgrid", "shaded": 50}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 47.0, "answer": 470}, {"k": "percentgrid", "shaded": 40}, {"k": "decimalgrid", "grid": 100, "shaded": 40}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 5.0, "answer": 50}, {"k": "percentgrid", "shaded": 60}, {"k": "decimalgrid", "grid": 100, "shaded": 60}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 45, "answer": 180}, {"k": "percentgrid", "shaded": 25}, {"k": "decimalgrid", "grid": 100, "shaded": 25}],
        [{"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 60, "answer": 600}, {"k": "percentgrid", "shaded": 15}, {"k": "decimalgrid", "grid": 100, "shaded": 15}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "barmodel", "mode": "share", "total": 720, "groups": 6, "each": "?", "answer": 120}, {"k": "column", "op": "÷", "a": 720, "b": 6, "layout": "short"}),
        ({"k": "barmodel", "mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20}, {"k": "barbuilder", "story": "25% of 80 =", "target": {"mode": "share", "total": 80, "groups": 4, "each": "?", "answer": 20, "k": "barmodel"}}),
        ({"k": "sharemat", "total": 36, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 4, "each": "?", "answer": 9}),
        ({"k": "decimalgrid", "shaded": 67}, {"k": "numberline", "from": 4.6, "to": 4.7, "step": 0.01, "decimals": 2, "marks": [4.67]}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "share", "total": 350, "groups": 10, "each": "?", "answer": 35}, {"k": "barmodel", "mode": "share", "total": 350, "groups": 10, "each": 35.0}),
        ({"k": "decimalgrid", "grid": 100, "shaded": 25}, {"k": "barmodel", "mode": "share", "total": 100, "groups": "?", "each": 25, "answer": 4}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}, {"k": "column", "op": "x", "a": "70", "b": "10", "mode": "steps"}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 2, "each": 250, "answer": 500}, {"k": "decimalgrid", "grid": 100, "shaded": 50}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 250, "answer": 1000}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 70, "answer": 700}, {"k": "decimalgrid", "grid": 100, "shaded": 30}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 342, "answer": 3420}, {"k": "decimalgrid", "grid": 100, "shaded": 10}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 200, "answer": 2000}, {"k": "decimalgrid", "grid": 100, "shaded": 10}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 30, "answer": 300}, {"k": "decimalgrid", "grid": 100, "shaded": 12}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 35, "answer": 140}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 60, "answer": 240}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 2, "each": 342, "answer": 684}, {"k": "decimalgrid", "grid": 100, "shaded": 50}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 5, "each": 30, "answer": 150}, {"k": "decimalgrid", "grid": 100, "shaded": 20}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 5, "each": 60, "answer": 300}, {"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 40, "answer": 400}),
        ({"k": "barmodel", "mode": "share", "total": 400, "groups": "?", "each": 100, "answer": 4}, {"k": "barmodel", "mode": "share", "total": 300, "groups": "?", "each": 30, "answer": 10}),
        ({"k": "barmodel", "mode": "share", "total": 80, "groups": 2, "each": "?", "answer": 40}, {"k": "barmodel", "mode": "share", "total": 40, "groups": 4, "each": "?", "answer": 10}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 47, "answer": 470}, {"k": "decimalgrid", "grid": 100, "shaded": 40}),
        ({"k": "equalgroups", "groups": 10, "each": 5, "total": "?"}, {"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 5, "answer": 50}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 4, "each": 45, "answer": 180}, {"k": "decimalgrid", "grid": 100, "shaded": 25}),
        ({"k": "barmodel", "mode": "share", "total": "?", "groups": 10, "each": 60, "answer": 600}, {"k": "decimalgrid", "grid": 100, "shaded": 15}),
    ],
})

# Off-grade audit (Tim, 28 Nov: GCF/LCM and percent are Grade 6; "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 5 CCSS: Percentages are Grade 6 (6.RP.A.3); not in the K-5 CCSS."
