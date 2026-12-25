"""Grade 5 · Numbers to 1,000,000 (G5 W01).
Sources: WRM Year 6 Autumn Block 1 (Place value) Step 1 teaching slides, worksheet, answers and its Guide D teaching
guide (Curriculum Hub). The places O, T, H, Th, TTh, HTh (each 10 times the place to its right); read a 6-digit number
from a grouped chart; change one place and say what changes; the 0 placeholder (Majid reads 308,105 as 38,105); the
value of a digit; break apart in place order and out of order (2,000 + 8 + 60,000 + 500 + 700,000). Words come in Step 3.
Simplified for Grade 5 (SPED / ELL). Test formats practised: 4-option multiple choice, circle all that apply,
True / False, compare with &lt; &gt;, "Explain". Year build yb78."""
from defs._yb78 import (N, attach, finish_warm, guide, gd, big, fr, frs, TF, wq, Wm, calc, mc, choices, pvc, pwl, gat,
                        eq_svg, expand, PVT, lines, Q, bx)

C6 = ["HTh", "TTh", "Th", "H", "T", "O"]

WARM4 = [
    calc("36 × 4 =", "144", "Multiply", "fluency"),
    Wm(wq("Add.", None, "2/5 + 1/5 = {B}"), "3 fifths", "2 fifths + 1 fifth = ___", "Fractions", "last term"),
    Wm(wq("Complete.", None, "A right angle is {B}°"), "90", "A right angle is ___ degrees.", "Angles", "last term"),
    Wm(wq("Complete.", None, "0.7 = {B} tenths"), "7", "0.7 = ___ tenths", "Decimals", "last term"),
]

L = dict(
    id="G5_Numbers_to_1000000", warm_h=30, check_h=46,
    tools=["pvchart", "partwhole", "numberline", "grid"],
    grade="Grade 5",
    title="Numbers to 1,000,000",
    ican="I can read, show and break apart numbers to 1,000,000 and say the value of each digit.",
    ccss="5.NBT.A.1, 4.NBT.A.2",
    wrm="WRM Year 6 · Autumn Block 1 · Step 1",
    prereq=[
        Q("Write the number shown.", "31,043", "Write the number shown: ___", pvc(31043, ["TTh", "Th", "H", "T", "O"]), bx("31,043")),
        Q("Complete.", "2,000", "42,305 = 40,000 + ___ + 300 + 5", None, "42,305 = 40,000 + {B} + 300 + 5"),
        Q("Write the value of the 3 in 42,305.", "300", "The value of the 3 in 42,305 is ___.", None, bx("300")),
    ],
    intro=dict(
        vocab=[("place value", "what a digit is worth in its place: the 7 in 371,250 is 70,000"), ("placeholder", "a 0 that holds an empty place: 308,105"),
               ("partition", "split a number into parts: 230,405 = 200,000 + 30,000 + 400 + 5")],
        svg=pvc(371250, C6, group=True, vals=True, mode="digits"),
        rule="Each place is 10 times the place to its right. An empty place still needs a 0.",
        stem="The value of the ___ in ___ is ___.",
    ),
    ido=[
        dict(prompt="Write the number shown.", svg=pvc(512407, C6, group=True), work=fr(bx("512,407")), a="512,407",
             notes="Thousands group: 5 hundreds, 1 ten, 2 ones = 512 thousand. Ones group: 4 hundreds, 0 tens, 7 ones = 407."),
        dict(prompt="Break apart 503,962.", svg=pvc(503962, C6, mode="digits", vals=True), work=fr("503,962 = 500,000 + {B} + 900 + 60 + 2"),
             a="3,000", notes="Each digit times its place. The ten thousands are empty, so there is no ten thousands part."),
    ],
    wedo=[
        dict(prompt="Majid says: “The number is 38,105.” Circle True or False.", svg=pvc(308105, C6), work=TF + fr(bx("308,105")),
             a="False: 308,105. The ten thousands place is empty, so write 0."),
        dict(prompt="Add 2 counters to the thousands. What is the number now?", svg=pvc(245130, C6, group=True, ring=2), work=fr(bx("247,130")),
             a="247,130"),
        dict(prompt="Find the total.", svg=eq_svg([["2,000", "+", "8", "+", "60,000"], ["+", "500", "+", "700,000"], ["=", None]]), work="",
             calc=False, a="762,508"),
        dict(prompt="Circle the value of the 6 in 362,415.", work=mc(["6", "6,000", "60,000", "600,000"]), a="c) 60,000"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number shown.", svg=pvc(430562, C6, group=True), work=fr(bx("430,562")), a="430,562"),
        dict(stars=1, prompt="Write the value of the 9 in 591,036.", work=fr(bx("90,000")), a="90,000"),
        dict(stars=1, prompt="Break apart 352,140.", svg=expand(352140, per=2)[0], work="", calc=False, a="300,000 + 50,000 + 2,000 + 100 + 40"),
        dict(stars=2, prompt="Circle all the numbers with a 4 worth 40,000.", work=choices(["142,300", "41,230", "400,123", "324,001"]),
             a="142,300 and 41,230"),
        dict(stars=2, prompt="Write &lt; or &gt;.", work=fr("409,999 {B} 410,000"), a="&lt;"),
        dict(stars=2, prompt="Find the missing part.", svg=pwl("1,000,000", ["900,000", None]), work=fr("1,000,000 = 900,000 + {B}"), a="100,000"),
        dict(stars=3, prompt="True or False? 5,000 + 40 + 300,000 + 7 = 305,047.", work=TF, a="True: 300,000 + 5,000 + 40 + 7 = 305,047."),
        dict(stars=3, prompt="Explain why 7 has a different value in 274,815 and 27,481.", work=frs("In 274,815 the 7 is worth {B}.", "In 27,481 the 7 is worth {B}.") + lines(1),
             a="70,000 and 7,000. The 7 is in a different place: ten thousands, then thousands."),
    ],
    exit=[
        dict(wide=True, prompt="Write the value of the 4 in 472,692.", work=fr(bx("400,000")), a="400,000"),
        dict(wide=True, prompt="Complete.", work=fr("604,821 = 600,000 + {B} + {B} + 20 + 1"), a="4,000 and 800"),
    ],
)
L["student_intro"] = "In this lesson we will read and break apart numbers to 1,000,000. We say the value of each digit."
finish_warm(L, WARM4, "Give a multiplication chart for box 1, fraction strips for box 2, a right-angle checker for box 3 and a tenths strip for box 4.")

L["guide_src"] = "Guide D · WRM Y6 · Autumn · Block 1 · Step 1 · Numbers to 1,000,000"
L["guide_url"] = "https://drive.google.com/file/d/1st3pAXS7XmYvrOhEwVg8gWM1FlePWWQs/view"
L["guide"] = guide(
    one="Every 6-digit number is built place by place (O, T, H, Th, TTh, HTh), so the place of a digit sets its value: “The value of the ___ in ___ is ___.”",
    dnm="an empty place still needs a 0 (308,105 is not 38,105). Parts can come in any order: 2,000 + 8 + 60,000 + 500 + 700,000 = 762,508.",
    model="A grouped place value chart (Thousands H T O | Ones H T O) with counters; values written under the digits.",
    avoid="Number words (Step 3); 7-digit numbers (Step 2).",
    strands=["multiply (fluency)", "fractions (last term)", "angles (last term)", "decimals (last term)"],
    checks=["31,043 from a chart.", "42,305 = 40,000 + 2,000 + 300 + 5.", "The 3 in 42,305 is 300."],
    gate="if students cannot draw or read 31,043 and break apart 42,305, reteach 5-digit place value first (instructional assistant pre-teach).",
    vocab=[("place value", "what a digit is worth in its place"), ("placeholder", "a 0 that holds an empty place"), ("partition", "split into parts")],
    words=["“Which place is this? What is each counter worth here?”", "“Read it from the biggest place.”", "“The place is empty: what do we write?”"],
    routine="Build it, read it in groups, say a digit's value, break apart, check the 0s.",
    route=["Read 512,407 from the grouped chart.", "Break apart 503,962.", "We Do 1, partly worked: the 2 groups are read; students write 326,158.", "Majid forgets the 0.", "Add 2 thousands.",
           "Parts out of order: 762,508.", "Value of the 6."],
    ido_watch=["<b>Reads 51,247:</b> “Count every place, even empty ones.”", "<b>Writes 40,000 for the 4:</b> “Which place is the 4 in?”"],
    talk="Partner A builds a number, partner B breaks it apart; then swap.",
    wedo_watch=["<b>Agrees with Majid:</b> “Is the 3 worth 300,000 or 30,000?”", "<b>Adds the parts in the order given and loses track:</b> “Put each part in the chart first.”"],
    stuck="Write each part in the grouped chart, one digit per place, then read the number.",
    indep="Check every student's first ★ problem within 2 minutes. Grouped charts and counters on the tables.",
    skip="Protect: read, value of a digit, standard way to break apart. Leave the out-of-order True or False and the Explain until the chart is secure.",
    exits=["400,000. Shows: value of a digit by place.", "4,000 and 800. Shows: break apart by place."],
    show="Show a chart with an empty ten thousands place. “What number is this? Why must we write a 0?”",
    stems="“The value of the ___ in ___ is ___.” “The place is empty, so I write 0.” “Each place is 10 times the place to its right.”",
    support="A grouped place value chart, counters, a Gattegno chart, mini whiteboards.",
)
L["learn_guide"] = gd(intro="In this part we learn 3 words: place value, placeholder, break apart.",
                      point="Each place is 10 times the place to its right, so the same digit 7 is 70,000 in one place and 7,000 in the next.",
                      ell="Point to each place and say it. Students echo. Arabic support on the vocab card.",
                      student="“The value of the 7 in 371,250 is 70,000.” Choral, partner, on your own.",
                      tier2="Write the value under each digit. Cover places not in use.",
                      watch="Students who say the digit, not the value. Response: “Which place? So it is worth ___.”")

attach(L, {
    "prereq": [
        N("In this problem we read a 5-digit number.", "3 ten thousands, 1 thousand, 0 hundreds, 4 tens, 3 ones: 31,043.", ["Count each place.", "Write it."],
          "Frame: “There are ___ ten thousands ...”", "Counters.", "Writing 3,143. Response: “The hundreds are empty: 0.”",
          stuck="Gate: if this is not secure, reteach 5-digit place value first.", tools=[PVT(31043, ["TTh", "Th", "H", "T", "O"])]),
        N("In this problem we find a missing part.", "42,305: the 2 is in the thousands: 2,000.", ["Read each place.", "Find the missing one."],
          "Frame: “The 2 is worth ___.”", "Part-whole model.", "Writing 200. Response: “Count the places.”", tools=[{"k": "partwhole", "whole": 42305, "parts": [40000, 2000, 300, 5]}]),
        N("In this problem we find a value.", "The 3 is in the hundreds: 300.", ["Find the 3.", "Name its place."], "Frame: “The 3 is in the ___ place.”",
          "Chart.", "Writing 3. Response: “3 what?”", tools=[PVT(42305, ["TTh", "Th", "H", "T", "O"])]),
    ],
    "ido": [
        N("In this problem we read a 6-digit number.", "Thousands group 512, ones group 407: 512,407. The tens are empty: 0.",
          ["Count the thousands group: 512.", "Say “thousand”.", "Count the ones group: 407.", "Write 512,407."], "Point to each group.",
          "Cover one group.", "Writing 512,47. Response: “Every place needs a digit.”", say="“Start from the biggest place.”", tools=[PVT(512407, C6)]),
        N("In this problem we break apart.", "Each digit times its place: 500,000 + 3,000 + 900 + 60 + 2. No ten thousands part.",
          ["Read the values under the chart.", "The 3 is in the thousands: 3,000.", "Skip the 0."], "Frame: “The ___ is worth ___.”",
          "Values written under the digits.", "Writing 30,000. Response: “Which place is the 3 in?”", student="“We skip the empty place.”", tools=[PVT(503962, C6)]),
    ],
    "wedo": [
        N("In this problem we check Majid.", "3 hundred thousands, no ten thousands: 308,105. Majid dropped the 0.", ["Count each place.", "The ten thousands is empty.", "Circle False."],
          "Frame: “Majid forgot the ___.”", "Point to the empty place.", "Circling True. Response: “Is the 3 worth 300,000?”", tools=[PVT(308105, C6)]),
        N("In this problem we add 2 thousands.", "5 thousands + 2 = 7 thousands: 247,130. Only that digit changes.", ["Read 245,130.", "Add 2 thousands.", "247,130."],
          "Frame: “The ___ place changed.”", "Move counters.", "Writing 245,330. Response: “Which place did we add to?”", tools=[PVT(245130, C6)]),
        N("In this problem the parts are out of order.", "Put each part in its place: 7 HTh, 6 TTh, 2 Th, 5 H, 0 T, 8 O: 762,508.",
          ["Write each part in a chart.", "Fill empty places with 0.", "Read 762,508."], "Frame: “The total is ___.”", "Chart.",
          "Writing 2,860,500,700... Response: “Put each part in its place.”", tools=[PVT(762508, C6)]),
        N("In this problem we choose a value.", "The 6 is in the ten thousands: 60,000.", ["Find the 6.", "Count its place.", "Circle c)."], "Read the choices aloud.",
          "Chart.", "Circling d). Response: “Count from the right.”", tools=[PVT(362415, C6)]),
    ],
    "youdo": [
        N("In this problem we read a number from counters.", "Thousands group 430, ones group 562: 430,562.", ["Count each place.", "Read in groups.", "Write it."],
          "Frame: “___ thousand, ___.”", "Cover a group.", "Writing 43,562. Response: “The thousands are empty: 0.”", tell="“Count every place.”", tools=[PVT(430562, C6)]),
        N("In this problem we find a value.", "The 9 is in the ten thousands: 90,000.", ["Find the 9.", "Count its place.", "Write the value."],
          "Frame: “The 9 is worth ___.”", "Chart.", "Writing 9,000. Response: “Count from the right.”", tell="“Find the place first.”", tools=[PVT(591036, C6)]),
        N("In this problem we break apart.", "300,000 + 50,000 + 2,000 + 100 + 40. No ones part.", ["Chart.", "Write each value.", "Skip the 0."],
          "Frame: “The ___ is worth ___.”", "Values under a chart.", "Writing a part for the 0. Response: “0 ones is no part.”", tell="“One part for each digit that is not 0.”",
          tools=[PVT(352140, C6)]),
        N("In this problem we find a 4 worth 40,000.", "40,000 means a 4 in the ten thousands, 5th from the right: 142,300 and 41,230.",
          ["Count 5 places from the right.", "Is it 4?", "Circle all."], "Frame: “The 4 is worth ___.”", "Charts.", "Circling 400,123. Response: “That 4 is worth 400,000.”",
          tell="“There may be more than 1.”", tools=[PVT(142300, C6)]),
        N("In this problem we compare.", "Compare from the biggest place: both 4 HTh; 0 TTh vs 1 TTh. 409,999 &lt; 410,000.", ["Line up the places.", "Find the first different digit.", "Write &lt;."],
          "Frame: “___ is less than ___.”", "Both in charts.", "Writing &gt; because of the 9s. Response: “Look at the biggest place first.”",
          tell="“Start at the biggest place.”", tools=[PVT(410000, C6)]),
        N("In this problem we break apart 1 million.", "1,000,000 = 10 hundred thousands. 900,000 is 9 of them, so 1 more: 100,000.", ["Count in hundred thousands.", "9 + 1 = 10.", "100,000."],
          "Frame: “900,000 + ___ = 1,000,000.”", "Number line in 100,000s.", "Writing 10,000. Response: “Count in hundred thousands.”",
          tell="“Count in 100,000s.”", tools=[{"k": "partwhole", "whole": 1000000, "parts": [900000, 100000]}]),
        N("In this problem the parts are out of order.", "300,000 + 5,000 + 40 + 7: 3 HTh, 0 TTh, 5 Th, 0 H, 4 T, 7 O = 305,047. True.",
          ["Write each part in a chart.", "Read the number.", "Circle True."], "Frame: “It is true because ___.”", "Chart.",
          "Circling False because of the order. Response: “Does the order matter when we add?”", tell="“Put each part in its place.”",
          reveals="Break apart out of order. Skip if overloaded.", tools=[PVT(305047, C6)]),
        N("In this problem we explain.", "The 7 is in the ten thousands in 274,815 (70,000) and in the thousands in 27,481 (7,000).",
          ["Find each 7.", "Name each place.", "Write the reason."], "Frame: “The 7 is in a different ___.”", "Two charts.",
          "Saying “the numbers are different”. Response: “Use the word place.”", tell="“Use the word place.”", tools=[PVT(274815, C6)]),
    ],
    "exit": [
        N("In this problem we find a value.", "The 4 is in the hundred thousands: 400,000.", ["Find the place.", "Write the value."], "Read the question aloud.",
          "Read aloud; no prompting.", "Writing 40,000. Note it.", reveals="Value of a digit from its place.", tools=[{"k": "pvchart", "digits": 472692, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}]),
        N("In this problem we break apart.", "604,821 = 600,000 + 4,000 + 800 + 20 + 1.", ["Find the thousands and hundreds.", "Write the values."], "Read aloud.",
          "Read aloud.", "Writing 4 and 8. Note it.", reveals="Break apart by place.", tools=[{"k": "pvchart", "digits": 604821, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 604821, "parts": [600000, 4000, 800, 21]}]),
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


C6_ = ["HTh", "TTh", "Th", "H", "T", "O"]
PVC = lambda n, cols=C6_: {"k": "pvchart", "digits": n, "cols": cols}
NAMES = ["hundred thousands", "ten thousands", "thousands", "hundreds", "tens", "ones"]


def _pw(v):
    """partwhole takes 2 to 4 parts: join the smallest ones."""
    return v if len(v) <= 4 else v[:3] + [sum(v[3:])]


def PV(n, ask=None, extra=None):
    """support: build n on a place value chart."""
    s = f"{n:06d}"
    parts = [f"{int(c) * 10 ** (5 - i):,}" for i, c in enumerate(s) if c != "0"]
    conc = [f"Build {n:,} with place value counters: " + ", ".join(f"{c} {NAMES[i]}" for i, c in enumerate(s) if c != "0") + ".",
            "Read each column from the left and say its value."]
    if ask: conc.append(ask)
    return _sup(conc, [f"Arrow cards / part-whole: {n:,} = " + " + ".join(parts) + "."] + ([extra] if extra else []),
                "“Each place is 10 times the place to its right. The column tells the value.”", [PVC(n), {"k": "partwhole", "whole": n, "parts": _pw([int(p.replace(',', '')) for p in parts])}])


_cards("prereq", [_sup(["Build 31,043 with counters: 3 ten thousands, 1 thousand, 0 hundreds, 4 tens, 3 ones.", "The empty hundreds column needs a 0."],
                       ["31,043 = 30,000 + 1,000 + 40 + 3."], "“Count each column. An empty column is a 0.”", [PVC(31043, ["TTh", "Th", "H", "T", "O"])]),
                  _sup(["Build 42,305 with counters.", "Take away 4 ten thousands, 3 hundreds and 5 ones.", "2 thousands are left: 2,000."],
                       ["Part-whole: 42,305 = 40,000 + 2,000 + 300 + 5."], "“Which column is missing from the sum?”", [PVC(42305, ["TTh", "Th", "H", "T", "O"]), {"k": "partwhole", "whole": 42305, "parts": [40000, "?", 300, 5]}]),
                  _sup(["Build 42,305. Point to the 3 counters.", "They are in the hundreds column: 300."], ["Label the columns above 4 2 3 0 5."], "“The 3 is in the hundreds, so it is 300.”",
                       [PVC(42305, ["TTh", "Th", "H", "T", "O"])])])
_cards("ido", [PV(512407), PV(503962, "The ten thousands column is empty: 0.")])
_cards("wedo", [PV(308105, "The ten thousands column is empty, so we must write 0: 308,105, not 38,105."),
                PV(247130, "Start with 245,130. Add 2 counters to the thousands: 5 becomes 7. Only that digit changes."),
                PV(762508, "Sort the parts biggest first: 700,000 + 60,000 + 2,000 + 500 + 8."),
                PV(362415, "The 6 is in the ten thousands column: 60,000.")])
_cards("youdo", [PV(430562), PV(591036, "The 9 is in the ten thousands column: 90,000."), PV(352140),
                 _sup(["Build each number on a place value chart.", "Look in the ten thousands column for 4 counters.", "142,300 and 41,230 have them."],
                      ["Write each number under column labels. Ring the ten thousands digit."], "“40,000 means 4 in the ten thousands.”",
                      [PVC(142300), PVC(41230), PVC(400123), PVC(324001)]),
                 _sup(["Build 409,999 and 410,000.", "Compare from the left: hundred thousands both 4.", "Ten thousands: 0 and 1. 409,999 is less."],
                      ["Number line 409,990 to 410,010: 409,999 is 1 before 410,000."], "“Compare the biggest place first.”",
                      [PVC(409999), PVC(410000), {"k": "numberline", "from": 409990, "to": 410010, "step": 1, "labels": [409990, 410000, 410010], "marks": [409999, 410000]}]),
                 _sup(["Count in hundred thousands: 100,000, 200,000 ... 900,000, 1,000,000.", "From 900,000 to 1,000,000 is 1 more hundred thousand."],
                      ["Number line 0 to 1,000,000 in steps of 100,000."], "“10 hundred thousands make 1 million.”",
                      [{"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": [0, 500000, 900000, 1000000], "marks": [900000], "jumps": [[900000, 1000000, "?"]]}]),
                 PV(305047, "Put 5,000, 40, 300,000 and 7 in their columns: the order of the parts does not matter."),
                 _sup(["Build 274,815 and 27,481 on 2 charts.", "In the first the 7 is in the ten thousands: 70,000.", "In the second it is in the thousands: 7,000."],
                      ["Write both under column labels. Ring each 7."], "“Same digit, different place, different value.”", [PVC(274815), PVC(27481)])])
_cards("exit", [PV(472692, "The 4 is in the hundred thousands column: 400,000."), PV(604821)])

L["warm4_guides"] = [
    _gd(intro="In this box we multiply a 2-digit number by 4.", steps=["36 = 30 + 6.", "30 × 4 = 120. 6 × 4 = 24.", "120 + 24 = 144."], point="We multiply the tens and the ones, then add.",
        ell="Frame: “36 times 4 is ___.”", tier2="Base 10: 4 groups of 36.", watch="Writing 124 (forgetting to exchange).",
        tools=[{"k": "column", "op": "x", "a": 36, "b": 4}],
        support=dict(concrete=["Make 4 groups of 36 with base 10 (3 tens, 6 ones).", "12 tens and 24 ones.", "Exchange: 144."], visual=["Area model: 30 | 6 by 4: 120 + 24."],
                     say="“4 groups of 3 tens and 6 ones.”", tools=[{"k": "equalgroups", "groups": 4, "each": 36, "total": 144}, {"k": "column", "op": "x", "a": 36, "b": 4}])),
    _gd(intro="In this box we add fractions with the same denominator.", steps=["Both are fifths.", "2 fifths + 1 fifth = 3 fifths."], point="Same size parts: add how many parts.",
        ell="Frame: “2 fifths and 1 fifth is ___ fifths.”", tier2="Fraction strip of 5.", watch="Writing 3/10.", tools=[{"k": "fractionbar", "den": 5, "shaded": 3}],
        support=dict(concrete=["Take 2 fifth pieces and 1 fifth piece.", "Count: 3 fifths."], visual=["Bar of 5: shade 2, then 1 more."], say="“The parts are still fifths.”",
                     tools=[{"k": "fractionbar", "den": 5, "shaded": 3}])),
    _gd(intro="In this box we recall a right angle.", steps=["A right angle is a square corner.", "It is 90°."], point="A right angle is a quarter turn: 360° ÷ 4 = 90°.",
        ell="Frame: “A right angle is ___ degrees.”", tier2="Show the corner of a book.", watch="Writing 180 or 100.", tools=[{"k": "angle", "deg": 90}],
        support=dict(concrete=["Fold a paper circle in half, then in half again.", "The corner is a right angle: a quarter turn."], visual=["Angle with the square mark."],
                     say="“A quarter turn is 90°.”", tools=[{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90, "protractor": True}])),
    _gd(intro="In this box we read a decimal as tenths.", steps=["0.7: the 7 is in the tenths column.", "0.7 = 7 tenths."], point="The first place after the decimal point is tenths.",
        ell="Frame: “0.7 is ___ tenths.”", tier2="Place value chart O and t.", watch="Writing 70 or 0.7.", tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}],
        support=dict(concrete=["Put 7 tenth counters on the chart.", "Read: 0.7."], visual=["Bar of 10 parts, 7 shaded."], say="“7 of the 10 equal parts.”",
                     tools=[{"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}])),
]
for w, g in zip(L["warm4"], L["warm4_guides"]): w["guide"] = g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart arrowcards partwhole numberline (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "column", "op": "x", "a": 36, "b": 4}, {"k": "equalgroups", "groups": 4, "each": 36, "total": 144}, {"k": "pvchart", "digits": "36", "cols": ["T", "O"]}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}],
        [{"k": "angle", "deg": 90}, {"k": "protractor", "deg": 90, "protractor": True}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [0.7]}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": 31043, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "31043"}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [31043]}],
        [{"k": "pvchart", "digits": 42305, "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "42305"}, {"k": "partwhole", "whole": 42305, "parts": [40000, 2000, 300, 5]}],
        [{"k": "pvchart", "digits": 42305, "show": "hidden", "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "42305"}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [42305]}],
    ],
    "ido": [
        [{"k": "pvchart", "digits": 512407, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "512407"}, {"k": "partwhole", "whole": 512407, "parts": [500000, 10000, 2000, 407]}],
        [{"k": "pvchart", "digits": 503962, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "503962"}, {"k": "partwhole", "whole": 503962, "parts": [500000, 3000, 900, 62]}],
    ],
    "wedo": [
        [{"k": "pvchart", "digits": 308105, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "308105"}, {"k": "partwhole", "whole": 308105, "parts": [300000, 8000, 100, 5]}],
        [{"k": "pvchart", "digits": 245130, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "245130"}, {"k": "partwhole", "whole": 247130, "parts": [200000, 40000, 7000, 130]}],
        [{"k": "pvchart", "digits": 762508, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "762508"}, {"k": "partwhole", "whole": 762508, "parts": [700000, 60000, 2000, 508]}],
        [{"k": "pvchart", "digits": 362415, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "362415"}, {"k": "partwhole", "whole": 362415, "parts": [300000, 60000, 2000, 415]}],
    ],
    "youdo": [
        [{"k": "pvchart", "digits": 430562, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "430562"}, {"k": "partwhole", "whole": 430562, "parts": [400000, 30000, 500, 62]}],
        [{"k": "pvchart", "digits": 591036, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "591036"}, {"k": "partwhole", "whole": 591036, "parts": [500000, 90000, 1000, 36]}],
        [{"k": "pvchart", "digits": 352140, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "352140"}, {"k": "partwhole", "whole": 352140, "parts": [300000, 50000, 2000, 140]}],
        [{"k": "pvchart", "digits": 142300, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "142300"}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [142300]}],
        [{"k": "pvchart", "digits": 410000, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "410000"}, {"k": "numberline", "from": 409990, "to": 410010, "step": 1, "labels": [409990, 410000, 410010], "marks": [409999, 410000]}],
        [{"k": "partwhole", "whole": 1000000, "parts": [900000, 100000]}, {"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": [0, 500000, 900000, 1000000], "marks": [900000], "jumps": [[900000, 1000000, "?"]]}, {"k": "barmodel", "mode": "partwhole", "whole": 1000000, "parts": [900000, 100000]}],
        [{"k": "pvchart", "digits": 305047, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "305047"}, {"k": "partwhole", "whole": 305047, "parts": [300000, 5000, 40, 7]}],
        [{"k": "pvchart", "digits": 274815, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "274815"}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [274815]}],
    ],
    "exit": [
        [{"k": "pvchart", "digits": 472692, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "472692"}, {"k": "partwhole", "whole": 472692, "parts": [400000, 70000, 2000, 692]}],
        [{"k": "pvchart", "digits": 604821, "show": "hidden", "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "arrowcards", "n": "604821"}, {"k": "partwhole", "whole": 604821, "parts": [600000, 4000, 800, 21]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "pvchart", "digits": "36", "cols": ["T", "O"]}, {"k": "areamodel", "a": 36, "b": 4, "split": "place"}),
        ({"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "labels": "ends", "marks": [{"at": "3/5", "show": "?", "answer": "3/5"}]}),
        ({"k": "protractor", "deg": 90, "protractor": True}, {"k": "angle", "deg": 90}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}, {"k": "decimalgrid", "grid": 10, "shaded": 7}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": 31043, "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 30000, "to": 40000, "step": 1000, "labels": "ends", "marks": [31043]}),
        ({"k": "pvchart", "digits": 42305, "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 42305, "parts": [40000, "?", 300, 5]}),
        ({"k": "pvchart", "digits": 42305, "cols": ["TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 40000, "to": 50000, "step": 1000, "labels": "ends", "marks": [42305]}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 512407, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 512407, "parts": [500000, 10000, 2000, 407]}),
        ({"k": "pvchart", "digits": 503962, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 503962, "parts": [500000, 3000, 900, 62]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 308105, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 308105, "parts": [300000, 8000, 100, 5]}),
        ({"k": "pvchart", "digits": 247130, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 247130, "parts": [200000, 40000, 7000, 130]}),
        ({"k": "pvchart", "digits": 762508, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 762508, "parts": [700000, 60000, 2000, 508]}),
        ({"k": "pvchart", "digits": 362415, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 362415, "parts": [300000, 60000, 2000, 415]}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 430562, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 430562, "parts": [400000, 30000, 500, 62]}),
        ({"k": "pvchart", "digits": 591036, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 591036, "parts": [500000, 90000, 1000, 36]}),
        ({"k": "pvchart", "digits": 352140, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 352140, "parts": [300000, 50000, 2000, 140]}),
        ({"k": "pvchart", "digits": 142300, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 100000, "to": 200000, "step": 10000, "labels": "ends", "marks": [142300]}),
        ({"k": "pvchart", "digits": 409999, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 409990, "to": 410010, "step": 1, "labels": [409990, 410000, 410010], "marks": [409999, 410000]}),
        ({"k": "numberline", "from": 0, "to": 1000000, "step": 100000, "labels": [0, 500000, 900000, 1000000], "marks": [900000], "jumps": [[900000, 1000000, "?"]]}, {"k": "partwhole", "whole": 1000000, "parts": [900000, 100000]}),
        ({"k": "pvchart", "digits": 305047, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 305047, "parts": [300000, 5000, 40, 7]}),
        ({"k": "pvchart", "digits": 274815, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "numberline", "from": 200000, "to": 300000, "step": 10000, "labels": "ends", "marks": [274815]}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 472692, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 472692, "parts": [400000, 70000, 2000, 692]}),
        ({"k": "pvchart", "digits": 604821, "cols": ["HTh", "TTh", "Th", "H", "T", "O"]}, {"k": "partwhole", "whole": 604821, "parts": [600000, 4000, 800, 21]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, set_stars  # noqa: E402


def _rd(n):
    """a 'Write the number shown' problem's support card, best tools and tools (the I Do 1 type)."""
    s = f"{n:06d}"
    parts = [int(c) * 10 ** (5 - i) for i, c in enumerate(s) if c != "0"]
    sup = dict(concrete=[f"Build {n:,} with place value counters: " + ", ".join(f"{c} {NAMES[i]}" for i, c in enumerate(s) if c != "0") + ".",
                         "Cover the ones group. Read the thousands group. Then read the ones group."],
               visual=[f"Write the digits under the column labels, one per column. Write 0 in an empty column: {n:,}."],
               say="“Read the thousands group, say “thousand”, then read the ones group.”", tools=[PVC(n), {"k": "partwhole", "whole": n, "parts": _pw(parts)}])
    best = [{"k": "pvchart", "digits": n, "show": "hidden", "cols": C6}, {"k": "arrowcards", "n": str(n)}, {"k": "partwhole", "whole": n, "parts": _pw(parts)}]
    return sup, best, (PVC(n), {"k": "partwhole", "whole": n, "parts": _pw(parts)})


# decision 7: a partly worked We Do 1 (the I Do 1 type): the 2 groups are read; students write the number
_s, _b, _t = _rd(326158)
add_problem(L, "wedo", dict(prompt="Write the number shown.", svg=pvc(326158, C6, group=True), work=fr("Thousands group: 326. Ones group: 158.") + fr(bx("326,158")),
                            a="326,158", notes="Partly worked: the thousands group and the ones group are read. Students write the number."),
            dict(intro="In this problem we finish the last step.", point="The thousands group is 326 and the ones group is 158, so the number is 326,158. The comma goes between the groups.",
                 steps=["Read the first part together: thousands group 326.", "Read the second part: ones group 158.", "Students write 326,158 in the box."],
                 say="“The groups are read. 326 thousand and 158. Write the number. Where does the comma go?”", student="“326 thousand, 158. The number is 326,158.”",
                 ell="Frame: “The thousands group is ___. The ones group is ___. The number is ___.”", tier2="Build it with counters on a grouped chart. Cover one group at a time.",
                 watch="Writing 326158 with no comma, or 32,6158. Response: “The comma goes between the thousands group and the ones group.”",
                 stuck="Reteach the prerequisite: read a 3-digit group. Cover the thousands group and read 158 with counters.", tools=[PVT(326158, C6)]),
            _s, best=_b, tools=_t, at=0)
# decision 7: 3 ★ problems of one type in a row (write the number shown from a grouped chart)
for _i, _n in ((1, 274031), (2, 605280)):
    _s, _b, _t = _rd(_n)
    _th, _on = divmod(_n, 1000)
    add_problem(L, "youdo", dict(stars=1, prompt="Write the number shown.", svg=pvc(_n, C6, group=True), work=fr(bx(f"{_n:,}")), a=f"{_n:,}"),
                dict(intro="In this problem we read a number from counters.", point=f"★ Thousands group {_th}, ones group {_on:03d}: {_n:,}. An empty place still needs a 0.",
                     steps=["Count each place in the thousands group.", "Count each place in the ones group.", "Write the number with a comma."],
                     tell="“Count every place. Write 0 if it is empty.”", ell="Frame: “___ thousand, ___.”", tier2="Cover one group with a card.",
                     watch=f"Dropping a 0. Response: “Is every place filled? Count 6 digits.”",
                     stuck="Reteach the prerequisite: an empty place needs a 0. Build 305 with counters and write it.", tools=[PVT(_n, C6)]),
                _s, best=_b, tools=_t, at=_i)
set_stars(L["youdo"][3], 2)     # the value of the 9 and the way to break apart follow as ★★
set_stars(L["youdo"][4], 2)
_V = "Reteach the prerequisite: the value of a digit. Build 42,305 with counters and point to each column: “The 3 is in the hundreds, so it is 300.”"
_R = "Reteach the prerequisite: read a 5-digit number in 2 groups. Build 31,043 with counters: 31 thousand, 43."
_P = "Reteach the prerequisite: break apart a 5-digit number. Write 42,305 in a chart and write the value under each digit."
_Z = "Reteach the prerequisite: an empty place needs a 0. Build 308 with counters: no tens, so write 0."
fill_teacher(L, {
    "prereq": [("“Count each place. What do we write for an empty place?”", None), ("“Which place is the 2 in? What is it worth?”", _V), ("“Which place is the 3 in?”", "Reteach the prerequisite: the places O, T, H. Build 305 with base 10 and name each place.")],
    "ido": [(None, _R), (None, _P)],
    "wedo": [(None, None), ("“Count every place. Is any place empty?”", _Z), ("“Which place gets 2 more counters?”", "Reteach the prerequisite: add 1 or 2 to one place. Build 3,412 and add 2 counters to the hundreds."),
             ("“Put each part in its place. Fill the empty places with 0.”", _P), ("“Find the 6. Count its place from the right.”", _V)],
    "youdo": [(None, _R), (None, _R), (None, _R), (None, _V), (None, _P), (None, _V),
              (None, "Reteach the prerequisite: compare from the greatest place. Build 409 and 410 with base 10 and compare the tens."),
              (None, "Reteach the prerequisite: count in 100,000s to 1,000,000 on a number line."), (None, _P), (None, _V)],
    "exit": [("“Read it yourself. Find the place first.”", _V), ("“Read it yourself. Write the value of each digit.”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the number shown" problems
