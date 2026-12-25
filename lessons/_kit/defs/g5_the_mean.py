"""Grade 5 · The mean.
Sources: WRM Y6 Spring Block 6 (Statistics) Step 6 teaching slides, worksheet, answers, TA pre-teach and its Guide D
teaching guide (Curriculum Hub). The mean is what every item would have if the total were shared equally: level the
cube towers; mean = total ÷ number of items; work back: mean × number of items = total, then a missing value.
Median, mode and range are not taught here. CCSS 5.MD.B.2 (as the site lists it: use data sets and their fair share).
Money is Qatari (QR). Multi-step problems get grid paper (work=True). Test formats practised: circle 1 answer
(a, b, c), True / False with Explain why. Pictures are our own cube towers. Year build yb57."""
from defs._yb47 import N, attach, finish_warm, guide, gd, wq, fr, frs, big, calc, Wm, TF, pick
from defs._yb38 import mc
from defs._yb36 import finish
from defs._yb48 import angle
from defs._yb57 import towers, arrow_between

CUBES = lambda vals: {"k": "cubes", "towers": list(vals)}
SHR = lambda total, n: {"k": "barmodel", "mode": "share", "total": total, "groups": n, "each": "?"}
M = lambda: fr("Mean = {B}")

WARM4 = [
    calc("56 ÷ 7 =", "8", "Division facts", "fluency"),
    Wm(wq("Is the angle acute or obtuse? Circle.", angle(130, R=120)) + f'<p class="frame">{"".join(pick(x) for x in ("acute", "obtuse"))}</p>', "obtuse",
       "Is a 130° angle acute or obtuse?", "Angles", "last week"),
    dict(q='<p class="big">4,250 + 1,875 =</p>', a="6,125", slide="4,250 + 1,875 = ___", strand="Add", when="last month", calc=True),
    dict(q='<p class="big">3/4 of 20 =</p>', a="15", slide="3 quarters of 20 = ___", strand="Fractions", when="last term", calc=True),
]

L = dict(
    id="G5_The_mean", warm_h=30, check_h=46,
    tools=["cubes", "barmodel", "column", "counters"],
    grade="Grade 5",
    title="The mean",
    ican="I can find the mean: the total shared equally.",
    ccss="5.MD.B.2",
    wrm="WRM Year 6 · Spring Block 6 · Step 6",
    prereq=[
        dict(q=big("7 + 3 + 5 = {B}"), a="15", slide="7 + 3 + 5 = ___", calc=False),
        dict(q='<p class="big">15 ÷ 3 =</p>', a="5", slide="15 ÷ 3 = ___", calc=True),
        dict(q='<p class="big">6 × 4 =</p>', a="24", slide="6 × 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("mean", "the total shared equally between the items"), ("total", "all the values added"),
               ("number of items", "how many values there are")],
        svg=arrow_between(towers([7, 3, 5], s=30), towers([7, 3, 5], s=30, level=True, mean=5)),
        rule="Mean = total ÷ number of items. Add all the values. Then divide by how many values there are.",
        stem="The total is ___. There are ___ numbers. Mean = ___ ÷ ___ = ___.",
    ),
    ido=[
        dict(prompt="Level the towers. Find the mean of 7, 3 and 5.", svg=towers([7, 3, 5], s=34, mean=5), work=frs("Total = {B}", "Mean = {B} ÷ 3 = {B}"),
             a="Total 15. Mean = 15 ÷ 3 = 5.",
             notes="Move cubes from the tall tower to the short one until all are the same height: 5. That is the mean. Check: 15 cubes ÷ 3 towers = 5."),
        dict(prompt="Find the mean of 3, 9, 6 and 10.", svg="", work=True, a="3 + 9 + 6 + 10 = 28. 28 ÷ 4 = 7.",
             notes="Add all: 28. How many numbers? 4 (not 10, the biggest). 28 ÷ 4 = 7."),
    ],
    wedo=[
        dict(prompt="Find the mean of 2, 6 and 4.", svg=towers([2, 6, 4], s=34), work=M(), a="4"),
        dict(prompt="Find the mean of 12, 15 and 9.", svg="", work=True, a="12 + 15 + 9 = 36. 36 ÷ 3 = 12."),
        dict(prompt="The mean of 5 numbers is 6. What is the total of the 5 numbers?", svg="", work=fr("Total = {B}"), a="30",
             notes="Work back: mean × number of items = total. 6 × 5 = 30."),
        dict(prompt="Find the mean of 3, 5 and 10. Khadija says: “18 ÷ 10.” Circle True or False. Explain why.", svg=towers([3, 5, 10], s=26),
             work=TF + fr("18 ÷ {B} = {B}"), a="False. Divide by the number of items (3), not the biggest number: 18 ÷ 3 = 6."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the mean of 6, 2 and 4.", svg=towers([6, 2, 4], s=34), work=M(), a="4"),
        dict(stars=1, prompt="Find the mean of 10, 20 and 30.", svg="", work=True, a="60 ÷ 3 = 20"),
        dict(stars=1, prompt="Find the mean of 5, 7, 9 and 3.", svg="", work=True, a="24 ÷ 4 = 6"),
        dict(stars=2, prompt="4 glasses hold 200 mL, 150 mL, 250 mL and 200 mL of juice. Find the mean.", svg="", work=True, a="800 ÷ 4 = 200 mL"),
        dict(stars=2, prompt="Ali saves QR 3, QR 5 and QR 4 in 3 weeks. Find the mean each week.", svg="", work=True, a="QR 12 ÷ 3 = QR 4"),
        dict(stars=2, prompt="What is the mean of 1, 3, 5 and 7? Circle.", svg="", work=mc(["16", "4", "5"]), a="b) 4"),
        dict(stars=3, prompt="The mean of 3 numbers is 8. Two of the numbers are 6 and 10. Find the third number.", svg="", work=True,
             a="Total 8 × 3 = 24. 6 + 10 = 16. 24 − 16 = 8."),
        dict(stars=3, prompt="A team scored a mean of 3 goals in 5 games. The first 4 games: 2, 4, 3 and 1 goals. How many goals in game 5?", svg="", work=True,
             a="Total 3 × 5 = 15. 2 + 4 + 3 + 1 = 10. 15 − 10 = 5 goals."),
    ],
    exit=[
        dict(wide=True, prompt="Find the mean of 4, 8, 9 and 3.", svg="", work=True, a="24 ÷ 4 = 6"),
        dict(wide=True, prompt="The mean of 4 numbers is 11. What is their total?", svg="", work=fr("Total = {B}"), a="44"),
    ],
)
L["student_intro"] = "In this lesson we will find the mean. The mean is the total shared equally."
finish_warm(L, WARM4, "Times table grid for box 1; a protractor for box 2; a place value chart for box 3; a bar model of 20 in 4 parts for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 6 · Step 6 · The mean"
L["guide_url"] = "https://drive.google.com/file/d/1gl4uGBnZsnvyBYh4_l8T9zFyGF6y5Odp/view"
L["guide"] = guide(
    one="The mean is what everyone would have if the total were shared equally: “The total is ___. There are ___ numbers. Mean = ___ ÷ ___.”",
    dnm="pool it, then level it: add ALL the values, then divide by HOW MANY values (not by the biggest value). Work back: mean × number of items = total.",
    model="Cube towers of different heights levelled to equal height; the written step “total ÷ number of items” beside them.",
    avoid="Median, mode and range (not this step). Accepting the total as the mean. Dividing by a value in the set.",
    strands=["division facts (fluency)", "angles (last week)", "add (last month)", "fractions (last term)"],
    checks=["7 + 3 + 5 = 15.", "15 ÷ 3 = 5.", "6 × 4 = 24."],
    gate="if addition or division is shaky, the mean fails on arithmetic, not the idea: secure both first (instructional assistant pre-teach).",
    vocab=[("mean", "the total shared equally between the items"), ("total", "all the values added"), ("number of items", "how many values there are")],
    words=["“What is the total? How many numbers are there?”", "“Mean = total ÷ number of items. Say it with me.”",
           "“If we shared it equally, how much would each get?”", "“The mean is known. How do we find the total?”"],
    routine="Build it (towers), level it, say the structure, add, divide by the count, check.",
    route=["Recap: add a set; share equally with cubes.", "Level uneven towers: the equal height is the mean.", "Name it: mean = total ÷ number of items.",
           "Model add all, then divide (3, 9, 6, 10).", "Stress: divide by the count of numbers.", "Then work back: mean × items = total, then a missing value."],
    ido_watch=["<b>Gives 15 as the mean:</b> “That is the total. Now share it equally.”", "<b>Divides by 10 (the biggest):</b> “How many numbers are in the set?”"],
    talk="Partner A says the total; partner B says how many numbers. Together: “Mean = ___ ÷ ___.”",
    wedo_watch=["<b>Mean 6 × 5 shown as 6 ÷ 5:</b> “The mean is known; to find the total, multiply.”", "<b>Agrees with Khadija:</b> “Count the numbers: 3.”"],
    stuck="Build the numbers as cube towers and level them. Write “total” and “number of items” labels before calculating.",
    indep="Check every student's first ★ problem within 2 minutes. Grid paper for working. Read each question aloud.",
    skip="Protect: add all, divide by the count, state the mean. Leave the work-back problems (★★★) until the forward mean is secure.",
    exits=["Mean of 4, 8, 9 and 3: 24 ÷ 4 = 6.", "Mean of 4 numbers is 11: total 44."],
    show="Show 2 uneven cube towers. “Level them. What is the mean? How did you work it out?”",
    stems="“The total is ___.” “There are ___ numbers.” “Mean = ___ ÷ ___.” “To find the total, I multiply the mean by the number of items.”",
    support="Interlocking cubes, grid paper, mini whiteboards, a multiplication chart.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: mean, total, number of items.",
                      point="Levelling the towers shares the total equally, so the equal height is the mean; that is why we divide the total by the number of towers.",
                      ell="Point to all the cubes: “total”. Count the towers: “number of items”. Point to the level line: “mean”. Students echo.",
                      student="“The total is 15. There are 3 numbers. Mean = 15 ÷ 3 = 5.” Rehearse: choral, partner, on your own.",
                      tier2="Real cube towers; move cubes one at a time until level, then write the division.",
                      watch="Students who stop at the total. Response: “Now share it equally.”")

TC = "“Add all, then divide by how many numbers.”"
attach(L, {
    "prereq": [
        N("In this problem we add 3 numbers.", "7 + 3 + 5: make 10 first (7 + 3), then 15.", ["7 + 3 = 10.", "10 + 5 = 15."], "Frame: “The total is 15.”", "Cube towers.",
          "Adding 2 numbers only. Response: “Check off each number.”", tools=[CUBES([7, 3, 5])], stuck="Gate: if adding or dividing is shaky, practice both first."),
        N("In this problem we divide.", "15 shared into 3 equal parts is 5.", ["3 × 5 = 15.", "So 15 ÷ 3 = 5."], "Frame: “15 shared into 3 is 5.”", "15 cubes into 3 towers.",
          "Writing 45. Response: “Share, not multiply.”", tools=[SHR(15, 3)]),
        N("In this problem we multiply.", "6 × 4 = 24.", ["6 × 4 = 24."], "Frame: “6 fours are 24.”", "Multiplication chart.", "Writing 10. Response: “Groups of, not add.”",
          tools=[{"k": "multchart"}]),
    ],
    "ido": [
        N("In this problem we level cube towers.", "Moving cubes until the towers are level shares the 15 cubes equally: each tower is 5, the mean.",
          ["Total: 7 + 3 + 5 = 15.", "Move cubes until level.", "3 towers of 5.", "Mean = 15 ÷ 3 = 5."], "Point to the total, then the towers, then the level line.",
          "Real cubes: students move them.", "Saying 15. Response: “That is the total. Share it equally.”", say="“If we shared it equally, how much would each get?”",
          student="“The total is 15. There are 3 numbers. Mean = 15 ÷ 3 = 5.”", tools=[CUBES([7, 3, 5])]),
        N("In this problem we find the mean of 4 numbers.", "Add all 4: 28; there are 4 numbers, so 28 ÷ 4 = 7.", ["Add: 3 + 9 + 6 + 10 = 28.", "Count the numbers: 4.", "28 ÷ 4 = 7."],
          "Frame: “There are 4 numbers. Mean = 28 ÷ 4.”", "Label: total, number of items.", "Dividing by 10. Response: “How many numbers?”", tools=[SHR(28, 4)]),
    ],
    "wedo": [
        N("In this problem we find the mean of 3 towers.", "2 + 6 + 4 = 12; 12 ÷ 3 = 4: level towers of 4.", ["Total: 12.", "3 towers.", "12 ÷ 3 = 4."],
          "Partners: A adds, B divides.", "Real cubes to level.", "Writing 12. Response: “Share it equally.”", tools=[CUBES([2, 6, 4])]),
        N("In this problem we find the mean of 3 numbers.", "12 + 15 + 9 = 36; 36 ÷ 3 = 12.", ["Add: 36.", "3 numbers.", "36 ÷ 3 = 12."], "Frame: “Mean = 36 ÷ 3 = 12.”",
          "Column addition, then share 36 into 3.", "Dividing by 15. Response: " + TC, tools=[SHR(36, 3)]),
        N("In this problem we work back to the total.", "The mean is the equal share; 5 shares of 6 make the total: 6 × 5 = 30.", ["Mean 6, 5 numbers.", "6 × 5 = 30."],
          "Frame: “To find the total, I multiply the mean by the number of items.”", "5 towers of 6 cubes.", "Writing 6 ÷ 5. Response: “The mean is known. Find the total.”",
          tools=[CUBES([6, 6, 6, 6, 6])]),
        N("In this problem we check Khadija's working.", "There are 3 numbers, so divide 18 by 3 (6), not by 10.", ["Total: 18.", "Number of items: 3.", "18 ÷ 3 = 6. Circle False."],
          "Frame: “It is false. I divide by 3, the number of items.”", "Level the 3 towers.", "Agreeing with Khadija. Response: “How many numbers?”", tools=[CUBES([3, 5, 10])]),
    ],
    "youdo": [
        N("In this problem we find a mean from towers.", "6 + 2 + 4 = 12; 12 ÷ 3 = 4.", ["1. Total: 12.", "2. 3 towers.", "3. 12 ÷ 3 = 4."], "Frame: “Mean = 12 ÷ 3 = 4.”",
          "Level real cubes.", "Writing 12. Response: “Share it.”", tell=TC, tools=[CUBES([6, 2, 4])]),
        N("In this problem we find the mean of 3 tens.", "60 ÷ 3 = 20.", ["1. Add: 60.", "2. 60 ÷ 3 = 20."], "Frame: “The total is 60.”", "Base ten rods.",
          "Writing 60. Response: " + TC, tell=TC, tools=[SHR(60, 3)]),
        N("In this problem we find the mean of 4 numbers.", "5 + 7 + 9 + 3 = 24; 24 ÷ 4 = 6.", ["1. Add: 24.", "2. 4 numbers.", "3. 24 ÷ 4 = 6."], "Frame: “There are 4 numbers.”",
          "Cubes.", "Dividing by 3. Response: “Count the numbers.”", tell=TC, tools=[SHR(24, 4)]),
        N("In this problem we find a mean in mL.", "★★ 200 + 150 + 250 + 200 = 800 mL; 800 ÷ 4 = 200 mL.", ["1. Add: 800.", "2. 4 glasses.", "3. 800 ÷ 4 = 200."],
          "Frame: “The mean is 200 mL.”", "Pair 150 and 250 to make 400.", "Writing 800. Response: “Share it between 4 glasses.”", tell="“Keep the unit: mL.”", tools=[SHR(800, 4)]),
        N("In this problem we find a mean of money.", "★★ QR 3 + QR 5 + QR 4 = QR 12; QR 12 ÷ 3 = QR 4.", ["1. Add: QR 12.", "2. 3 weeks.", "3. QR 12 ÷ 3 = QR 4."],
          "Frame: “The mean is QR 4 each week.”", "Plain QR notes to share.", "Writing QR 12. Response: “Each week, shared equally.”", tell="“Write QR.”", tools=[SHR(12, 3)]),
        N("In this problem we choose the mean.", "★★ 1 + 3 + 5 + 7 = 16; 16 ÷ 4 = 4 (an assessment format: circle 1 answer).", ["1. Add: 16.", "2. 16 ÷ 4 = 4.", "3. Circle b."],
          "Read the choices aloud.", "Cube towers.", "Circling 16 (the total). Response: “Now divide.”", tell="“The total is not the mean.”", tools=[SHR(16, 4)]),
        N("In this problem we find a missing number.", "★★★ Mean 8 for 3 numbers: total 24; 6 + 10 = 16; 24 − 16 = 8.",
          ["1. Total: 8 × 3 = 24.", "2. Known: 6 + 10 = 16.", "3. 24 − 16 = 8."], "Frame: “The total is 24. The missing number is 8.”",
          "3 towers levelled at 8; take away 6 and 10.", "Writing 8 ÷ 3. Response: “Find the total first.”", tell="“Total first: mean × how many.”",
          reveals="Works back from the mean. Skip if overloaded.", tools=[CUBES([8, 8, 8])]),
        N("In this problem we find the missing goals.", "★★★ Mean 3 for 5 games: 15 goals; first 4 games 10; game 5: 5 goals.",
          ["1. Total: 3 × 5 = 15.", "2. Add the 4 games: 10.", "3. 15 − 10 = 5."], "Frame: “The team needs 15 goals in all.”",
          "Bar model of 15 in 5 games.", "Writing 3. Response: “Find the total first.”", tell="“Total first.”",
          reveals="Missing value from a mean. Skip if overloaded.", tools=[SHR(15, 5)]),
    ],
    "exit": [
        N("In this problem we find a mean.", "24 ÷ 4 = 6.", ["Add.", "Divide by 4."], "Read aloud.", "Read aloud; no prompting.", "Writing 24 or dividing by 9. Note it.",
          reveals="Total, then divide by the count."),
        N("In this problem we work back.", "11 × 4 = 44.", ["Multiply."], "Read aloud.", "Read aloud.", "Writing 11 ÷ 4. Note it.", reveals="Mean × number of items = total."),
    ],
})
finish(L)


# ---- 26 Nov additions: support card on every problem, warm-up guides, tools pre-loaded with each problem's numbers ----
from lessons import _gd as _gdl


def SC(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _support(L, cards, warm):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide", "")
            kw = getattr(g, "kw", None)
            if kw is not None:
                kw = dict(kw, support=s); kw.setdefault("tools", s["tools"])
                g2 = type(g)(_gdl(**kw)); g2.kw = kw; p["guide"] = g2
            else:
                p["guide"] = ("" if "gtools" in g else _gdl(tools=s["tools"])) + g + _gdl(support=s)
    assert len(warm) == 4
    L["warm4_guides"] = [_gdl(**w) for w in warm]
    for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

def _mean(vals, unit=""):
    t = sum(vals); n = len(vals); m = t // n
    u = f" {unit}" if unit else ""
    small = max(vals) <= 12
    return SC([f"Build cube towers of {', '.join(map(str, vals))}." if small else f"Show {', '.join(map(str, vals))}{u} with base-10 pieces (or play money).",
               "Move cubes from the tall towers to the short ones until all are the same height." if small else f"Put it all together: {t}{u}. Share it equally into {n} groups.",
               f"Each is {m}{u}: the mean."],
              [f"Bar graph of {', '.join(map(str, vals))} with a line at {m}: the bits above fill the gaps below.", f"Total {t} ÷ {n} items = {m}."],
              "“The mean is what each one gets if we share the total equally.”",
              ([CUBES(vals)] if small else []) + [SHR(t, n), {"k": "barchart", "cats": [str(i + 1) for i in range(n)], "vals": vals}])
def _back(m, n, known=(), unit=""):
    t = m * n; rest = t - sum(known)
    return SC([f"Make {n} towers of {m} cubes: {t} cubes in all (the total)." + (f" Build the known towers: {', '.join(map(str, known))}." if known else ""),
               ("Count the cubes left over for the last one: " + str(rest) + ".") if known else f"Count them all: {t}."],
              [f"Bar of {n} equal parts of {m} = {t}.", f"{t} − {sum(known)} = {rest}." if known else f"{m} × {n} = {t}."], "“Mean × number of items = total.”",
              [{"k": "barmodel", "mode": "equal", "groups": n, "each": m, "total": "?"}, CUBES([m] * n)])
_support(L, {
    "prereq": [SC(["Make towers of 7, 3 and 5 cubes; stack them into one tower: 15."], ["Number line: 7, + 3 = 10, + 5 = 15."], "“Total means all of them together.”", [CUBES([7, 3, 5])]),
               SC(["Share 15 cubes into 3 equal towers: 5 each."], ["Bar of 15 in 3 parts."], "“Divide means share equally.”", [SHR(15, 3)]),
               SC(["Make 6 rows of 4 cubes: 24."], ["Array 6 by 4."], "“6 fours.”", [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}])],
    "ido": [_mean([7, 3, 5]), _mean([3, 9, 6, 10])],
    "wedo": [_mean([2, 6, 4]), _mean([12, 15, 9]), _back(6, 5),
             SC(["Build towers 3, 5 and 10 and level them: 3 towers of 6.", "Khadija divided by 10, the biggest number, not by the 3 towers."], ["18 ÷ 3 = 6, not 18 ÷ 10."], "“Divide by how many items there are.”",
                [CUBES([3, 5, 10]), SHR(18, 3)])],
    "youdo": [_mean([6, 2, 4]), _mean([10, 20, 30]), _mean([5, 7, 9, 3]), _mean([200, 150, 250, 200], "mL"), _mean([3, 5, 4], "QR"), _mean([1, 3, 5, 7]),
              _back(8, 3, (6, 10)), _back(3, 5, (2, 4, 3, 1), "goals")],
    "exit": [_mean([4, 8, 9, 3]), _back(11, 4)],
}, [
    dict(intro="In this box we use a division fact.", point="56 ÷ 7 asks how many 7s make 56: 8 × 7 = 56, so 8.", steps=["Think 7 × ___ = 56.", "7 × 8 = 56: 8."], ell="Frame: “56 divided by 7 is ___.”",
         tier2="Times table grid: the 7 column.", watch="Writing 9 or 7. Response: “Count in 7s to 56.”", tools=[{"k": "multchart", "col": 7}],
         support=SC(["Take 56 counters. Make groups of 7: 8 groups."], ["Array 8 by 7."], "“Division undoes multiplication.”", [{"k": "array", "rows": 8, "cols": 7, "showTotal": True}])),
    dict(intro="In this box we name an angle.", point="130° is more than a right angle (90°) and less than a straight line (180°): obtuse.", steps=["Compare with a right angle corner.", "Bigger than 90°: obtuse."],
         ell="Frame: “The angle is obtuse because ___.”", tier2="Hold a paper corner (90°) against it.", watch="Circling acute. Response: “Is it wider than the paper corner?”",
         tools=[{"k": "angle", "deg": 130, "hideDeg": True}],
         support=SC(["Fold a paper corner: a right angle.", "Put it in the angle: the angle is wider: obtuse."], ["Draw 90° and 130° side by side."], "“Acute is less than 90°, obtuse is more.”",
                    [{"k": "angle", "deg": 130, "hideDeg": True}])),
    dict(intro="In this box we add two 4-digit numbers.", point="Ones 0 + 5 = 5; tens 5 + 7 = 12, regroup; hundreds 2 + 8 + 1 = 11, regroup; thousands 4 + 1 + 1 = 6: 6,125.",
         steps=["Ones: 5.", "Tens: 12. Write 2, regroup 1.", "Hundreds: 11. Write 1, regroup 1.", "Thousands: 6."], ell="Frame: “The total is ___.”", tier2="Place value counters.",
         watch="Not regrouping. Response: “12 tens: more than 9?”", tools=[{"k": "column", "op": "+", "a": "4,250", "b": "1,875"}],
         support=SC(["Build both numbers with counters. Join each column; exchange 10 for 1 of the next place."], ["Column method with regrouped 1s written above."], "“10 of a place make 1 of the next.”",
                    [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,250"}, {"k": "column", "op": "+", "a": "4,250", "b": "1,875"}])),
    dict(intro="In this box we find 3 quarters of 20.", point="1 quarter of 20 is 5, so 3 quarters is 15.", steps=["20 ÷ 4 = 5.", "5 × 3 = 15."], ell="Frame: “3 quarters of 20 is ___.”",
         tier2="Bar of 20 in 4 parts.", watch="Writing 5. Response: “How many quarters?”", tools=[{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}],
         support=SC(["Share 20 counters into 4 cups; take 3 cups: 15."], ["Bar of 20 in 4 parts; shade 3."], "“Quarters: 4 equal parts. We take 3.”",
                    [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "fractionbar", "den": 4, "shaded": 3}])),
])

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# cubes barmodel barchart (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 7, "area": 56, "answer": 8}],
        [{"k": "angle", "deg": 130, "hideDeg": True}, {"k": "protractor", "deg": 130}],
        [{"k": "column", "op": "+", "a": "4,250", "b": "1,875"}, {"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,250"}, {"k": "base10", "a": 4250, "b": 1875, "op": "+"}],
        [{"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}, {"k": "fractionbar", "den": 4, "shaded": 3}, {"k": "barbuilder", "target": {"mode": "share", "total": 20, "groups": 4, "each": 5, "k": "barmodel"}}],
    ],
    "prereq": [
        [{"k": "cubes", "towers": [7, 3, 5]}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [7, 3, 5], "showValues": True}],
        [{"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?"}, {"k": "barbuilder", "story": "15 ÷ 3 =", "target": {"mode": "share", "total": 15, "groups": 3, "each": "?", "k": "barmodel"}}, {"k": "column", "op": "÷", "a": "15", "b": "3", "mode": "steps"}],
        [{"k": "multchart"}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "areamodel", "a": 4, "b": 6, "split": [[4], [5, 1]]}],
    ],
    "ido": [
        [{"k": "cubes", "towers": [7, 3, 5]}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [7, 3, 5]}],
        [{"k": "cubes", "towers": [3, 9, 6, 10]}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [3, 9, 6, 10]}],
    ],
    "wedo": [
        [{"k": "cubes", "towers": [2, 6, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [2, 6, 4]}],
        [{"k": "barmodel", "mode": "share", "total": 36, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [12, 15, 9]}, {"k": "barbuilder", "story": "Find the mean of 12, 15 and 9.", "target": {"mode": "share", "total": 36, "groups": 3, "each": "?", "k": "barmodel"}}],
        [{"k": "cubes", "towers": [6, 6, 6, 6, 6]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": "?"}, {"k": "barchart", "cats": ["A", "B", "C", "D", "E"], "vals": [6, 6, 6, 6, 6], "showValues": True}],
        [{"k": "cubes", "towers": [3, 5, 10]}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [3, 5, 10], "showValues": True}],
    ],
    "youdo": [
        [{"k": "cubes", "towers": [6, 2, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [6, 2, 4]}],
        [{"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [10, 20, 30]}, {"k": "barbuilder", "story": "Find the mean of 10, 20 and 30.", "target": {"mode": "share", "total": 60, "groups": 3, "each": "?", "k": "barmodel"}}],
        [{"k": "cubes", "towers": [5, 7, 9, 3]}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [5, 7, 9, 3]}],
        [{"k": "barmodel", "mode": "share", "total": 800, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [200, 150, 250, 200]}, {"k": "barbuilder", "story": "4 glasses hold 200 mL, 150 mL, 250 mL and 200 mL of juice. Find the mean.", "target": {"mode": "share", "total": 800, "groups": 4, "each": "?", "k": "barmodel"}}],
        [{"k": "cubes", "towers": [3, 5, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3"], "vals": [3, 5, 4]}],
        [{"k": "cubes", "towers": [1, 3, 5, 7]}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [1, 3, 5, 7]}],
        [{"k": "cubes", "towers": [8, 8, 8]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?"}, {"k": "barchart", "cats": ["A", "B", "C"], "vals": [8, 8, 8], "showValues": True}],
        [{"k": "cubes", "towers": [3, 3, 3, 3, 3]}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 5, "each": "?"}, {"k": "barchart", "cats": ["A", "B", "C", "D", "E"], "vals": [3, 3, 3, 3, 3], "showValues": True}],
    ],
    "exit": [
        [{"k": "cubes", "towers": [4, 8, 9, 3]}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [4, 8, 9, 3]}],
        [{"k": "cubes", "towers": [11, 11, 11, 11]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 11, "total": "?"}, {"k": "barchart", "cats": ["A", "B", "C", "D"], "vals": [11, 11, 11, 11], "showValues": True}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 56, "rows": 7}, {"k": "array", "rows": 8, "cols": 7, "showTotal": True}),
        ({"k": "protractor", "deg": 130}, {"k": "angle", "deg": 130, "hideDeg": True}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "4,250"}, {"k": "column", "op": "+", "a": "4,250", "b": "1,875"}),
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 20, "groups": 4, "each": 5}),
    ],
    "prereq": [
        ({"k": "cubes", "towers": [7, 3, 5]}, {"k": "numberline", "open": True, "from": 7, "to": 10, "jumps": [[7, 10, "+3"]]}),
        ({"k": "sharemat", "total": 15, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?"}),
        ({"k": "counters", "n": 24, "rows": 4}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
    ],
    "ido": [
        ({"k": "cubes", "towers": [7, 3, 5]}, {"k": "barmodel", "mode": "share", "total": 15, "groups": 3, "each": "?"}),
        ({"k": "cubes", "towers": [3, 9, 6, 10]}, {"k": "barmodel", "mode": "share", "total": 28, "groups": 4, "each": "?"}),
    ],
    "wedo": [
        ({"k": "cubes", "towers": [2, 6, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}),
        ({"k": "sharemat", "total": 36, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 36, "groups": 3, "each": "?"}),
        ({"k": "cubes", "towers": [6, 6, 6, 6, 6]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 6, "total": "?"}),
        ({"k": "cubes", "towers": [3, 5, 10]}, {"k": "barmodel", "mode": "share", "total": 18, "groups": 3, "each": "?"}),
    ],
    "youdo": [
        ({"k": "cubes", "towers": [6, 2, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}),
        ({"k": "sharemat", "total": 60, "groups": 3, "mode": "share"}, {"k": "barmodel", "mode": "share", "total": 60, "groups": 3, "each": "?"}),
        ({"k": "cubes", "towers": [5, 7, 9, 3]}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}),
        ({"k": "barmodel", "mode": "share", "total": 800, "groups": 4, "each": "?"}, {"k": "barchart", "cats": ["1", "2", "3", "4"], "vals": [200, 150, 250, 200]}),
        ({"k": "cubes", "towers": [3, 5, 4]}, {"k": "barmodel", "mode": "share", "total": 12, "groups": 3, "each": "?"}),
        ({"k": "cubes", "towers": [1, 3, 5, 7]}, {"k": "barmodel", "mode": "share", "total": 16, "groups": 4, "each": "?"}),
        ({"k": "cubes", "towers": [8, 8, 8]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 8, "total": "?"}),
        ({"k": "cubes", "towers": [3, 3, 3, 3, 3]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 3, "total": "?"}),
    ],
    "exit": [
        ({"k": "cubes", "towers": [4, 8, 9, 3]}, {"k": "barmodel", "mode": "share", "total": 24, "groups": 4, "each": "?"}),
        ({"k": "cubes", "towers": [11, 11, 11, 11]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 11, "total": "?"}),
    ],
})
