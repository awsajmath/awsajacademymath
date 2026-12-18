"""G5 · Find a percent of a number with a percent bar. Key lesson with G6 content (6.RP.A.3c), for struggling learners
(Tim, 11 Dec: "put percents, ratios and one-step equations into G5 as key lessons"). Built like the area model
division lessons (defs/_area_div.py): one model for the whole lesson, the percent bar (defs/_g6_key.py): 100% on top
in 10 parts of 10%, the amount under it in the same 10 parts. Find 10% first (÷ 10, a G5 skill), then count the parts.
50% and 25% are shown as 2 and 4 equal parts. ★: 10%, 20%, 30% of numbers that ÷ 10 cleanly; ★★: 25%, 70%, 80%;
★★★: word problems in riyals and a True / False. No percent increase or decrease (G7). Pictures are our own."""
from lessons import BOX, _gd
from defs._cc_b5 import frame, finish, warm_guide, N, guide, learn_guide
from defs._g6_key import pbar, tens_card, fmt
from defs._area_div import side_by_side

BAR = lambda total, parts=10: {"k": "barmodel", "mode": "share", "total": total, "groups": parts, "each": "?", "answer": total // parts}
PG = lambda pct: {"k": "percentgrid", "shaded": pct}


def val(total, pct):
    v = total * pct / 100
    return int(v) if v == int(v) else v


def parts_of(pct):
    return 4 if pct in (25, 75) else 10


def pic(total, pct, upto=0, helper=False, unit=""):
    p = parts_of(pct)
    m = pbar(total, pct, parts=p, upto=upto, unit=unit)
    return side_by_side(tens_card(total, unit=unit), m) if helper and p == 10 else m


def P(total, pct, prompt=None, upto=0, stars=None, helper=False, unit="", **kw):
    q = "QR " if unit == "riyals" else ""
    p = dict(prompt=prompt or f"Find {pct}% of {q}{fmt(total)}. Use the percent bar.", svg=pic(total, pct, upto, helper, unit),
             work=frame(f'{pct}% of {q}{fmt(total)} = {q}{BOX}'), wide=True, a=f"{q}{fmt(val(total, pct))}", **kw)
    if stars:
        p["stars"] = stars
    return p


def steps(total, pct):
    p = parts_of(pct)
    each_p = 100 // p
    k = pct // each_p
    e = val(total, each_p)
    out = [f"100% is {fmt(total)}. Split the bar into {p} equal parts."]
    out.append(f"{each_p}% = {fmt(total)} ÷ {p} = {fmt(e)}.")
    if k > 1:
        out.append(f"{pct}% is {k} parts: {k} × {fmt(e)} = {fmt(val(total, pct))}.")
    out.append(f"So {pct}% of {fmt(total)} = {fmt(val(total, pct))}.")
    return out


def sup(total, pct):
    p = parts_of(pct)
    e = val(total, 100 // p)
    return dict(
        concrete=[f"Fold a paper strip into {p} equal parts. Write 100% at the end and {fmt(total)} under it.",
                  f"Write {fmt(e)} in every part. Shade {pct // (100 // p)} parts with a pencil."],
        visual=[f"Draw the percent bar: {p} parts on top, {fmt(total)} under it.", f"Find one part: {fmt(total)} ÷ {p}.",
                "Count the shaded parts."],
        say=f"“Find one part. Count the parts.”",
        tools=[BAR(total, p)])


def note(total, pct, star="", ell=None, watch=None, tell=None, reveals=None, tier2=None):
    p = parts_of(pct)
    each_p = 100 // p
    k = pct // each_p
    e = val(total, each_p)
    t = dict(
        intro=f"We find {pct}% of {fmt(total)} with a percent bar.",
        point=(star + " " if star else "") + f"100% is the whole: {fmt(total)}. {each_p}% is one part: {fmt(e)}. "
              + (f"{pct}% is {k} parts." if k > 1 else f"{pct}% is one part."),
        steps=steps(total, pct),
        ell=ell or f"Frame: “{each_p}% of {fmt(total)} is {fmt(e)}. {pct}% is {fmt(val(total, pct))}.”",
        tier2=tier2 or f"Find {each_p}% first with the teacher: {fmt(total)} ÷ {p} = {fmt(e)}. Then count the parts.",
        watch=watch or (f"Writing {fmt(e)} (stops at one part). Response: “That is {each_p}%. How many parts make {pct}%?”" if k > 1
                        else f"Writing {fmt(total - e)} (the parts not colored). Response: “Which parts are colored?”"),
        tools=[BAR(total, p), PG(pct)], best=[BAR(total, p), PG(pct)], support=sup(total, pct))
    if tell:
        t["tell"] = tell
    if reveals:
        t["reveals"] = reveals
    return N(**t)


L = dict(
    id="G5_Find_a_percent_of_a_number_with_a_percent_bar", warm_h=30, check_h=46,
    slug="g5-find-a-percent-of-a-number-with-a-percent-bar",
    tools=["barmodel", "percentgrid", "fractionbar", "multchart"],
    grade="Grade 5",
    title="Find a percent of a number with a percent bar",
    ican="I can find a percent of a number with a percent bar.",
    ccss="6.RP.A.3c",
    wrm="Custom CCSS lesson · key lesson (Grade 6 content)",
    student_intro="In this lesson we will find a percent of a number with a percent bar: find 10% first, then count the parts.",
    warm4=[
        dict(q='<p class="big">60 ÷ 10 =</p>', a="6", slide="60 ÷ 10 = ___", strand="Divide", when="fluency", calc=True),
        dict(q='<p class="big">3 × 8 =</p>', a="24", slide="3 × 8 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q='<p class="big">450 ÷ 10 =</p>', a="45", slide="450 ÷ 10 = ___", strand="Divide", when="last term", calc=True),
        dict(q='<p class="big">Half of 36 =</p>', a="18", slide="Half of 36 = ___", strand="Fractions", when="last month", calc=True),
    ],
    prereq=[
        dict(q='<p class="big">90 ÷ 10 =</p>', a="9", slide="90 ÷ 10 = ___", calc=True),
        dict(q='<p class="big">4 × 7 =</p>', a="28", slide="4 × 7 = ___", calc=True),
        dict(q='<p class="big">80 ÷ 4 =</p>', a="20", slide="80 ÷ 4 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("percent", "out of 100; the sign is %"), ("whole", "all of it: 100%"), ("part", "one equal piece of the bar")],
        svg=side_by_side(tens_card(80), pbar(80, 30)),
        rule="100% is the whole. Find 10% first: divide by 10. Then count the parts.",
        stem="10% of ___ is ___. ___% is ___ parts: ___.",
    ),
    ido=[
        P(60, 10, upto=None, helper=True),
        P(50, 40, upto=None, helper=True),
        P(80, 25, upto=None),
    ],
    wedo=[
        P(70, 20, upto=1, helper=True),
        P(40, 60, upto=1, helper=True),
        P(200, 90, upto=1, helper=True),
        P(36, 25, upto=0),
    ],
    youdo=[
        P(90, 10, upto=1, stars=1, helper=True),
        P(50, 30, upto=1, stars=1, helper=True),
        P(120, 20, upto=1, stars=1, helper=True),
        P(60, 75, stars=2),
        P(120, 70, stars=2, helper=True),
        P(350, 80, stars=2, helper=True),
        P(60, 20, stars=3, unit="riyals", prompt="A shirt costs QR 60. It is 20% off. How many riyals off?"),
        P(40, 75, stars=3, prompt="There are 40 students. 75% walk to school. How many students walk?", multistep=True),
        dict(stars=3, prompt="Asma says: “10% of 50 is 10.” Circle True or False. Explain.", svg=pbar(50, 10, upto=0, ask=False),
             work=frame('True &nbsp; False') + frame(f'10% of 50 = {BOX}'), wide=True, a="5 (False: 10% of 50 = 50 ÷ 10 = 5)"),
    ],
    exit=[
        dict(P(90, 30), wide=False),
        dict(P(60, 25), wide=False),
    ],
)

L["guide_src"] = "Awsaj custom guide (Guide D format) · 6.RP.A.3c (key lesson in Grade 5)"
L["guide_url"] = ""
L["guide"] = guide(
    one="To find a percent of a number, draw a percent bar: 100% is the whole number, 10% is the whole ÷ 10, then count the parts you need.",
    dnm="Percent means out of 100. The top bar is always 100% in equal parts; the bottom bar is the number in the same parts. 10% = ÷ 10. 25% = ÷ 4 (4 parts). 50% = half.",
    model="A percent bar: 100% on top in 10 parts of 10% (or 4 parts of 25%), the number underneath in the same parts, the parts we want colored, a brace under them with the answer.",
    avoid="Stopping at 10% (writing 8 for 30% of 80), taking the parts not colored, and thinking 10% of a number is always 10.",
    strands=["divide by 10", "multiply facts", "divide by 4", "half of a number"],
    checks=["90 ÷ 10 = 9.", "4 × 7 = 28.", "80 ÷ 4 = 20."],
    gate="if ÷ 10 is not secure (450 ÷ 10), work the G5 lesson Divide by 10, 100 and 1,000 first, and give the FIND 10% FIRST card for every problem.",
    vocab=[("percent", "out of 100; the sign is %"), ("whole", "all of it: 100%"), ("part", "one equal piece of the bar")],
    words=["“100% is the whole.”", "“Find 10% first: divide by 10.”", "“Count the parts.”"],
    routine="Write the number under 100%. Find one part (÷ 10, or ÷ 4 for 25%). Write it in every part. Color the parts you need. Add them (or multiply).",
    route=["10% of 60: 60 ÷ 10 = 6.", "40% of 50: 10% is 5, 4 parts is 20.", "25% of 80: 4 parts, 80 ÷ 4 = 20."],
    ido_watch=["<b>Writing 5 for 40% of 50:</b> “That is 10%. How many parts make 40%?”"],
    talk="A says what 10% is, B says how many parts. Swap for the next problem.",
    wedo_watch=["<b>Writing 10 for 10% of 50:</b> “10% is not always 10. Divide the whole by 10.”"],
    stuck="Give the FIND 10% FIRST card and a bar with every part filled in. The student colors and counts.",
    indep="Check every student's first ★ problem within 2 minutes. The 10% card stays on the ★ problems.",
    skip="Protect: 10%, 20%, 30% and 25% of numbers that divide by 10 or 4. Word problems (★★★) are the Harder level.",
    exits=["30% of 90 = 27. Shows: 10% = 9, then 3 parts.", "25% of 60 = 15. Shows: 4 equal parts, 60 ÷ 4."],
    show="“Find 30% of 80.” (24.) “What did you find first? Why?”",
    stems="“10% of ___ is ___.” “___% is ___ parts: ___.”",
    support="FIND 10% FIRST cards, paper strips to fold into 10 and 4 parts, and printed blank percent bars.",
)
L["warm_guide"] = warm_guide(["divide by 10", "multiply facts", "divide by 4", "half of a number"],
                             "Give place value counters for boxes 1 and 3 and a multiplication chart for box 2.")
L["learn_guide"] = learn_guide(
    intro="In this lesson we will find a percent of a number with a percent bar.",
    point="30% of 80: 100% is 80. 10% is 80 ÷ 10 = 8. 30% is 3 parts: 8 + 8 + 8 = 24.",
    ell="Pre-teach percent, whole, part. Point to the % sign: “out of 100.” Frame: “10% of 80 is 8.”",
    student="“100% is the whole. Find 10% first. Count the parts.” Choral, partner, alone.",
    tier2="Fold a paper strip into 10 parts. Write 8 in each part. Color 3 parts.",
    watch="Stopping at 10% (says 8). Response: “That is one part. How many parts make 30%?”")

finish(L, {
    "prereq": [
        N("We divide 90 by 10.", "Each digit moves one place right: 9 tens is 9 ones.", ["90 is 9 tens.", "9 tens ÷ 10 = 9 ones.", "90 ÷ 10 = 9."],
          "Frame: “90 divided by 10 is 9.”", "Place value chart: move the 9 one place right.", "Writing 900 (multiplies). Response: “Divide makes it smaller.”",
          tools=[{"k": "pvchart"}], best=[{"k": "pvchart"}],
          support=dict(concrete=["Place value counters: 9 tens. Exchange them for 90 ones. Share them into 10 equal groups: 9 in each."],
                       visual=["Place value chart: 9 0 moves to 9."], say="“Divide by 10: one place right.”", tools=[{"k": "pvchart"}])),
        N("We multiply 4 by 7.", "4 groups of 7.", ["7, 14, 21, 28.", "4 × 7 = 28."],
          "Frame: “4 times 7 is 28.”", "Multiplication chart: column 7, row 4.", "Writing 11 (adds). Response: “4 groups of 7.”",
          tools=[{"k": "multchart", "col": 7}], best=[{"k": "multchart", "col": 7}],
          support=dict(concrete=["4 groups of 7 counters."], visual=["Count by 7: 7, 14, 21, 28."], say="“4 groups of 7.”",
                       tools=[{"k": "multchart", "col": 7}])),
        N("We divide 80 by 4.", "Share 80 into 4 equal parts.", ["8 tens ÷ 4 = 2 tens.", "80 ÷ 4 = 20."],
          "Frame: “80 divided by 4 is 20.”", "Bar model: 80 in 4 equal parts.", "Writing 2 (forgets the tens). Response: “8 tens ÷ 4 is 2 tens.”",
          tools=[BAR(80, 4)], best=[BAR(80, 4)],
          support=dict(concrete=["8 ten sticks shared into 4 groups."], visual=["Bar model: 80 in 4 parts of 20."], say="“Share into 4.”",
                       tools=[BAR(80, 4)])),
    ],
    "ido": [note(60, 10, watch="Writing 10 (thinks 10% is always 10). Response: “Divide the whole by 10: 60 ÷ 10.”"),
            note(50, 40), note(80, 25, watch="Writing 8 (finds 10%, not 25%). Response: “25% is one of 4 equal parts: 80 ÷ 4.”")],
    "wedo": [note(70, 20, ell="Frame: “10% of 70 is 7. 20% is 14.” Partners say the next part."),
             note(40, 60), note(200, 90, tier2="Give 10%: “200 ÷ 10 = 20.” Students count 9 parts."),
             note(36, 25)],
    "youdo": [
        note(90, 10, "★", tell="“Use the 10% card.”"),
        note(50, 30, "★", tell="“Find 10% first. Then 3 parts.”"),
        note(120, 20, "★", tell="“Find 10% first. Then 2 parts.”"),
        note(60, 75, "★★", tell="“75% is 3 of 4 equal parts.”", watch="Writing 15 (one part). Response: “That is 25%. 75% is 3 parts.”"),
        note(120, 70, "★★", tell="“10% first, then 7 parts.”"),
        note(350, 80, "★★", tell="“350 ÷ 10 first.”"),
        note(60, 20, "★★★ 20% off means the riyals taken off the price.", tell="“Find 20% of QR 60.”",
             watch="Writing QR 48 (the new price). Response: “The question asks how many riyals off.”"),
        note(40, 75, "★★★", tell="“75% is 3 of 4 equal parts.”", ell="Show 4 groups of 10 students. Frame: “30 students walk.”"),
        N("We check if 10% of 50 is 10.", "★★★ 10% is the whole ÷ 10, so it depends on the whole.", ["100% is 50.", "10% = 50 ÷ 10 = 5.", "Asma is wrong: False."],
          "Frame: “False. 10% of 50 is 5.”", "Give the bar with 50 written under 100%. Student finds one part.",
          "Circling True. Response: “What is 50 ÷ 10?”", tell="“Find 10% of 50. Then decide.”",
          tools=[BAR(50)], best=[BAR(50), PG(10)], support=sup(50, 10)),
    ],
    "exit": [
        note(90, 30, reveals="Finds 10% first, then 3 parts: 27."),
        note(60, 25, reveals="Uses 4 equal parts for 25%: 15."),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we divide 60 by 10.", steps=["60 is 6 tens.", "6 tens ÷ 10 = 6 ones.", "6."], point="Divide by 10: one place right.",
        ell="Frame: “60 divided by 10 is 6.”", tier2="Place value chart: move 6 one place right.", watch="Writing 600. Response: “Divide makes it smaller.”",
        tools=[{"k": "pvchart"}]),
    _gd(intro="In this box we multiply 3 × 8.", steps=["8, 16, 24.", "3 × 8 = 24."], point="3 groups of 8.",
        ell="Frame: “3 times 8 is 24.”", tier2="Multiplication chart: column 8.", watch="Writing 11 (adds). Response: “3 groups of 8.”",
        tools=[{"k": "multchart", "col": 8}]),
    _gd(intro="In this box we divide 450 by 10.", steps=["450 is 45 tens.", "45 tens ÷ 10 = 45 ones.", "45."], point="Each digit moves one place right.",
        ell="Frame: “450 divided by 10 is 45.”", tier2="Place value chart: move 4 and 5 one place right.", watch="Writing 4,500. Response: “Divide makes it smaller.”",
        tools=[{"k": "pvchart"}]),
    _gd(intro="In this box we find half of 36.", steps=["Half of 30 = 15.", "Half of 6 = 3.", "15 + 3 = 18."], point="Half: 2 equal parts.",
        ell="Frame: “Half of 36 is 18.”", tier2="Bar model: 36 in 2 equal parts.", watch="Writing 13 (half of 26). Response: “Split 36 into 30 and 6.”",
        tools=[BAR(36, 2)]),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g
