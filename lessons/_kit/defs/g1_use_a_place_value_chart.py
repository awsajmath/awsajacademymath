"""G1 · Use a place value chart.
Sources: WRM Y2 Autumn Block 1 (Place value) Step 4 teaching slides, worksheet, answers, true or false, TA pre-teach and
its Guide D teaching guide (Curriculum Hub). Pictures are our own: a Tens | Ones chart with tens rods and ones cubes
(base 10, not place value counters yet, as WRM says), charts with digits, empty charts to draw in, base 10 laid flat.
Year build yb61 (25 Nov)."""
from lessons import yes_no, lines
from defs._yb61 import (fr, frs, big, calc, Wm, vis, choices, tf_rows, big_boxes, finish, N, attach, finish_warm, guide, gd, nc, mc)
from defs._cc_b1 import col
from defs._yb61_b import pvc, hrods
from defs._k_w09 import trk

BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
TO = "{B} tens and {B} ones"
NUM = "The number is {B}."


def chart(t, o, **k):
    return pvc(t, o, kind="base10", **k)


def digits(t, o):
    return pvc(kind=None, digits=(t, o), body_h=0, cw=90)


WARM4 = [
    calc("8 + 5 =", "13", "Add", "fluency"),
    Wm(f'How many tens? How many ones?{vis(nc(hrods(3, 4)))}{fr(TO)}', "3 tens and 4 ones", "How many tens? How many ones?", "Tens and ones", "last week"),
    Wm(f'Subtract.{vis(col(15, "−", 4, fs=58))}', "11", "15 − 4 in a column", "Subtract", "last month"),
    Wm(f'Count in tens.{vis(trk([10, 20, 30, None], cell=80, h=70))}', "40", "Count in tens: 10, 20, 30, ___", "Count in tens", "last term"),
]

L = dict(
    id="G1_Use_a_place_value_chart", warm_h=30, check_h=46,
    tools=["bundles", "pvchart", "hundred", "numberline"],
    grade="Grade 1",
    title="Use a place value chart",
    ican="I can show a number in a place value chart. I write 1 digit in each column.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 4",
    prereq=[
        dict(q=big("2 tens and 6 ones is {B}"), a="26", slide="2 tens and 6 ones is ___"),
        dict(q=big("43 is {B} tens and {B} ones"), a="4 tens and 3 ones", slide="43 is ___ tens and ___ ones"),
        dict(q=f'Count in tens.{vis(trk([50, 60, None], cell=80, h=70))}', a="70", slide="Count in tens: 50, 60, ___"),
    ],
    intro=dict(
        vocab=[("place value chart", "a chart with a column for tens and a column for ones"), ("column", "an up and down part of the chart"),
               ("digit", "one number symbol from 0 to 9")],
        svg=chart(6, 4, digits=(6, 4)),
        rule="Rods go in the Tens column. Cubes go in the Ones column. Write 1 digit in each column.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the sentences.", svg=chart(5, 3), work=frs(TO, NUM), a="5 tens and 3 ones. 53."),
        dict(prompt="Draw base 10 to show 25.", svg=pvc(kind=None, body_h=260, cw=170), a="2 rods in Tens. 5 cubes in Ones."),
        dict(prompt="Write the digits in the chart.", svg=chart(4, 0, digits=(None, None)), work=fr(NUM), a="4 in Tens, 0 in Ones. 40."),
    ],
    wedo=[
        dict(prompt="Complete the sentences.", svg=digits(3, 2), work=frs(TO, NUM), a="3 tens and 2 ones. 32."),
        dict(prompt="Draw base 10 to show 47.", svg=pvc(kind=None, body_h=260, cw=170), a="4 rods in Tens. 7 cubes in Ones."),
        dict(prompt="Hamad writes 70 in the Tens column. Is Hamad correct? Explain.", svg=chart(7, 5), work=yes_no() + lines(1),
             a="No. Write 7 in Tens, not 70. The 7 means 7 tens. The number is 75."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the sentences.", svg=chart(6, 2), work=frs(TO, NUM), a="6 tens and 2 ones. 62."),
        dict(stars=1, prompt="What number is shown?", svg=chart(2, 6, digits=(None, None)), work=big("{B}"), a="26"),
        dict(stars=1, prompt="Complete the sentences.", svg=digits(0, 9), work=frs(TO, NUM), a="0 tens and 9 ones. 9."),
        dict(stars=2, prompt="Draw base 10 to show 36.", svg=pvc(kind=None, body_h=260, cw=170), a="3 rods in Tens. 6 cubes in Ones."),
        dict(stars=2, prompt="There are 9 tens and 4 ones. Write the digits.", svg=pvc(kind=None, digits=(None, None), body_h=0, cw=90), work=fr(NUM),
             a="9 in Tens, 4 in Ones. 94."),
        dict(stars=2, prompt="Which number has 8 tens and 1 one? Circle it.", work=mc(["18", "81", "80"]), a="b) 81"),
        dict(stars=3, wide=True, prompt="Circle True or False for each one.",
             work=tf_rows("In 64, the 6 is 6 tens.", "In 40, the 0 shows no ones.", "3 tens and 5 ones is 53."),
             a="True. True. False (it is 35)."),
        dict(stars=3, prompt="Hamad has 3 ones and 6 tens. Saad says the number is 63. Is Saad correct? Explain.",
             svg=pvc(kind=None, digits=(None, None), body_h=0, cw=90), work=yes_no() + lines(1), a="Yes. 6 tens and 3 ones is 63. The tens digit comes first."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", svg=chart(4, 7), work=frs(TO, NUM), a="4 tens and 7 ones. 47."),
        dict(wide=True, prompt="Write 60 in the chart.", svg=pvc(kind=None, digits=(None, None), body_h=0, cw=90), a="6 in Tens, 0 in Ones."),
    ],
)
L["student_intro"] = "In this lesson we will show numbers in a place value chart. Tens go in the Tens column. Ones go in the Ones column."

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 4 · Use a place value chart"
L["guide_url"] = "https://drive.google.com/file/d/1yxnClJ4Pz2I8Fv-2ruKVLSRbgGvLXlSo/view"
L["guide"] = guide(
    one="A place value chart puts tens in the Tens column and ones in the Ones column, 1 digit in each: “There are ___ tens and ___ ones. The number is ___.”",
    dnm="Each column holds 1 digit (0 to 9). The column tells the value: write 2 for 2 tens, not 20. No ones: write 0 in Ones.",
    model="A Tens | Ones chart mat with base 10: rods under Tens, cubes under Ones, then the digits under them.",
    avoid="Place value counters (later). Writing the whole number in one column. Writing 20 for 2 tens.",
    strands=["add (fluency)", "tens and ones (last week)", "subtract in a column (last month)", "count in tens (last term)"],
    checks=["2 tens and 6 ones is 26.", "43 is 4 tens and 3 ones.", "Count in tens: 50, 60, 70."],
    gate="if students cannot say how many tens and ones are in a base 10 picture, stop. Go back to the last step with rods and cubes.",
    vocab=[("place value chart", "a chart with a column for tens and a column for ones"), ("column", "an up and down part of the chart"),
           ("digit", "one number symbol from 0 to 9")],
    words=["“Which column does this piece go in?”", "“What does the digit ___ show?”", "“How does the chart show the number?”",
           "“What do we write if there are no ones?”"],
    routine="Place it → say the column → count it → write the digit.",
    route=["Base 10 for 64: what does the 6 show? The 4?", "Put rods under Tens, cubes under Ones.", "Draw base 10 in the chart.",
           "Write the digit for each column (2, not 20).", "0 as a placeholder: 40.", "Same digits in the same columns: same number."],
    ido_watch=["<b>Writes 20 for 2 tens:</b> “The column says tens. Write just the digit: 2.”", "<b>Leaves the Ones column empty for 40:</b> “No ones. Write 0.”"],
    talk="Partner A puts base 10 in the chart. Partner B says “There are ___ tens and ___ ones. The number is ___.” Swap.",
    wedo_watch=["<b>Agrees with Hamad (70 in Tens):</b> “Count the rods: 7. The column already says tens.”", "<b>Draws 47 cubes:</b> “Use rods for tens: 4 rods.”"],
    stuck="Forced choice: “Does this rod go in Tens or Ones?” Do the Tens column first, cover the Ones column.",
    indep="Check every student's first ★ problem within 2 minutes. Chart mats and base 10 on the tables. Read each question aloud.",
    skip="Protect: put base 10 in the right column and write the digit. Leave the ★★★ problems until the chart is secure.",
    exits=["47 from rods and cubes: reads a chart.", "60 with a 0 in Ones: uses 0 as a placeholder."],
    show="Show a chart with 4 rods in Tens and nothing in Ones. “What digits do we write? Why a 0?” (40: 0 ones.)",
    stems="“There are ___ tens and ___ ones.” “The number is ___.” “The digit ___ shows ___ tens.” “I write 0 because there are no ones.”",
    support="Tens | Ones chart mats, base 10 rods and cubes, digit cards.",
)
finish_warm(L, WARM4, "Ten frames for box 1; touch each rod and cube for box 2; base 10 for box 3; a hundred square for box 4.")
L["learn_guide"] = gd(intro="In this part we learn 3 words: place value chart, column, digit.",
                      point="The column gives the digit its value. The 6 in the Tens column is 6 tens (60); the 4 in the Ones column is 4 ones. So we write only 1 digit in each column.",
                      ell="Point to each column and say its name. Gesture up and down for “column”. Hold up a digit card for “digit”. Choral, partner, alone.",
                      student="“There are 6 tens and 4 ones. The number is 64.”",
                      tier2="A chart mat on the desk. Rods first, under Tens. Then cubes, under Ones. Then a digit card under each column.",
                      watch="Writing 60 in the Tens column. Response: “1 digit in each column. How many rods? 6.”")

attach(L, {
    "prereq": [
        N("In this problem we read base 10.", "2 rods are 2 tens (20) and 6 cubes are 6 ones, so the number is 26.",
          ["Count the rods in tens: 10, 20.", "Count on the cubes: 21 ... 26.", "Write 26."], "Frame: “2 tens and 6 ones is 26.”",
          "Real rods and cubes.", "Writing 8 (counted all pieces as ones). Response: “Each rod is 10.”", tools=[BU(2, 6)]),
        N("In this problem we count tens and ones.", "4 rods and 3 cubes: 4 tens and 3 ones.",
          ["Count the rods: 4.", "Count the cubes: 3.", "Write 4 and 3."], "Frame: “There are 4 tens and 3 ones.”",
          "Rods and cubes to touch.", "Swapping tens and ones. Response: “Rods are tens.”",
          stuck="Gate: if tens and ones are not secure, go back to the last step.", tools=[BU(4, 3)]),
        N("In this problem we count in tens.", "Each ten is 10 more: 50, 60, 70.", ["Say 50, 60.", "Add 1 more ten: 70.", "Write 70."],
          "Choral count in tens.", "Point on a hundred square down a column.", "Writing 61. Response: “We count in tens, not ones.”",
          tools=[{"k": "hundred", "multiples": 10}]),
    ],
    "ido": [
        N("In this problem we read a chart.", "5 rods in the Tens column are 5 tens; 3 cubes in Ones are 3 ones: 53.",
          ["Count the rods in Tens: 5.", "Count the cubes in Ones: 3.", "Say the number: 53.", "Write it."], "Frame: “There are 5 tens and 3 ones. The number is 53.”",
          "Chart mat with base 10.", "Writing 35. Response: “Tens first: how many rods?”", say="“How does the chart show the number?”", tools=[BU(5, 3), PV(53)]),
        N("In this problem we draw base 10.", "25 is 2 tens and 5 ones: 2 rods in Tens, 5 cubes in Ones.",
          ["Say 25: 2 tens and 5 ones.", "Draw 2 rods in Tens.", "Draw 5 cubes in Ones.", "Check: 10, 20, 21 ... 25."],
          "Frame: “25 is 2 tens and 5 ones.”", "Place real base 10 first, then draw.", "Drawing 25 cubes. Response: “Use rods for the tens.”",
          say="“Which column does this piece go in?”", tools=[BU(2, 5)]),
        N("In this problem we write a 0.", "4 rods and no cubes: 4 tens, 0 ones. The 0 holds the Ones place, so the number is 40.",
          ["Count the rods: 4. Write 4 in Tens.", "Count the cubes: 0. Write 0 in Ones.", "The number is 40."],
          "Frame: “I write 0 because there are no ones.”", "Chart mat: point to the empty Ones column.",
          "Writing 4 only. Response: “Is 4 the same as 40?”", say="“What do we write if there are no ones?”", tools=[BU(4, 0), PV(40)]),
    ],
    "wedo": [
        N("In this problem we read digits in a chart.", "The 3 is in Tens, so it is 3 tens; the 2 is in Ones: 32.",
          ["Read the Tens digit: 3.", "Read the Ones digit: 2.", "Say 32."], "Frame: “There are 3 tens and 2 ones.”",
          "Build 32 with base 10 on the chart.", "Saying 23. Response: “Which column is first?”", tools=[PV(32)]),
        N("In this problem we draw 47.", "47 is 4 tens and 7 ones: 4 rods and 7 cubes.",
          ["Say: 4 tens and 7 ones.", "Draw 4 rods in Tens.", "Draw 7 cubes in Ones."], "Frame: “47 is 4 tens and 7 ones.”",
          "Partners place base 10, then draw.", "Drawing 7 rods. Response: “Which digit is the tens?”", tools=[BU(4, 7)]),
        N("In this problem we check Hamad's chart.", "The column already says tens, so 7 tens is the digit 7. Writing 70 would be 70 tens.",
          ["Count the rods: 7.", "Write 7 in Tens.", "Count the cubes: 5.", "Hamad is not correct: 75."], "Frame: “Hamad is not correct because ___.”",
          "Point to the heading “Tens”.", "Agreeing with Hamad. Response: “How many digits go in a column?”", tools=[BU(7, 5), PV(75)]),
    ],
    "youdo": [
        N("In this problem we read a chart.", "★ 6 rods and 2 cubes: 62.", "1. Count the rods: 6. 2. Count the cubes: 2. 3. Write 62.",
          "Frame: “There are 6 tens and 2 ones.”", "Chart mat and base 10.", "Writing 26. Response: “Tens first.”",
          tell="“Count the rods first.”", tools=[BU(6, 2)]),
        N("In this problem we read digits.", "★ 2 in Tens, 6 in Ones: 26.", "1. Read Tens: 2. 2. Read Ones: 6. 3. Write 26.",
          "Frame: “The number is 26.”", "Build it with base 10.", "Writing 62. Response: “Which column comes first?”",
          tell="“Read the Tens column first.”", tools=[PV(26)]),
        N("In this problem the tens digit is 0.", "★ 0 tens and 9 ones: the number is 9.", "1. Tens: 0. 2. Ones: 9. 3. The number is 9.",
          "Frame: “There are 0 tens and 9 ones.”", "Chart mat: no rods, 9 cubes.", "Writing 90. Response: “How many rods? 0.”",
          tell="“0 tens means no rods.”", tools=[BU(0, 9)]),
        N("In this problem we draw 36.", "★★ 3 rods in Tens, 6 cubes in Ones.", "1. Say 3 tens and 6 ones. 2. Draw 3 rods. 3. Draw 6 cubes.",
          "Frame: “36 is 3 tens and 6 ones.”", "Place base 10 first.", "Drawing 36 cubes. Response: “Use rods.”",
          tell="“Draw a rod as a long box.”", tools=[BU(3, 6)]),
        N("In this problem we write digits.", "★★ 9 tens and 4 ones: write 9 in Tens and 4 in Ones: 94.", "1. Write 9 in Tens. 2. Write 4 in Ones. 3. The number is 94.",
          "Frame: “The number is 94.”", "Digit cards on the chart mat.", "Writing 90 in Tens. Response: “1 digit in each column.”",
          tell="“1 digit in each column.”", tools=[PV(94)]),
        N("In this problem we choose the number.", "★★ 8 tens and 1 one is 81.", "1. Tens digit: 8. 2. Ones digit: 1. 3. Circle 81.",
          "Read the 3 choices aloud.", "Build it with base 10.", "Circling 18. Response: “Where is the 8 in 18?”",
          tell="“Find the tens digit first.”", tools=[BU(8, 1)]),
        N("In this problem we check 3 sentences.", "★★★ The 6 in 64 is 6 tens; the 0 in 40 shows no ones; 3 tens and 5 ones is 35, not 53.",
          "1. Read one sentence. 2. Build it. 3. Circle True or False.", "Teach True = right, False = not right.", "Base 10 for each one.",
          "Calling the last one true. Response: “Build 3 tens and 5 ones. What number is it?”", tell="“Build it to check.”",
          tools=[PV(35)], reveals="Separates digit and value. Skip if overloaded."),
        N("In this problem we check what Saad says.", "★★★ The ones are said first, but tens go first: 6 tens and 3 ones is 63. Saad is correct.",
          "1. Write 6 in Tens. 2. Write 3 in Ones. 3. Read: 63. 4. Saad is correct.", "Frame: “Saad is correct because ___.”",
          "Base 10 on the chart mat.", "Writing 36. Response: “Which is the tens digit?”", tell="“Put each digit in its column first.”",
          tools=[BU(6, 3)], reveals="Reads tens and ones in any order. Skip if overloaded."),
    ],
    "exit": [
        N("In this problem we read a chart.", "4 tens and 7 ones: 47.", ["Count the rods.", "Count the cubes.", "Write the number."],
          "Read it aloud once.", "No prompting.", "Writing 74. Note it: reteach tens first.", reveals="Reads a place value chart."),
        N("In this problem we write 60.", "6 in Tens, 0 in Ones.", ["Say 6 tens and 0 ones.", "Write 6 and 0."],
          "Read it aloud once.", "No prompting.", "Writing 60 in Tens. Note it for tomorrow's warm-up.", reveals="Uses 0 as a placeholder."),
    ],
})
big_boxes(L)
finish(L)


# ---------- 26 Nov additions (qw2 part05): support cards, warm4_guides, tools pre-loaded ----------
from lessons import _gd as _gd26


def _s(c, v, say, tools, ideas=None):
    d = dict(concrete=c, visual=v, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add(sec, sups):
    assert len(sups) == len(L[sec]), (sec, len(sups), len(L[sec]))
    for p, s in zip(L[sec], sups): p["guide"] = p.get("guide", "") + _gd26(support=s)


def _pv(t, o, say=None, draw=False):
    n = 10 * t + o
    c = [f"Put a Tens | Ones mat on the desk.", f"Put {t} rods under Tens." if t else "Put no rods under Tens.", f"Put {o} cubes under Ones." if o else "Put no cubes under Ones.",
         f"Put a digit card under each column: {t} and {o}. The number is {n}."]
    if draw: c[-1] = f"Now draw them: {t} long boxes in Tens, {o} small squares in Ones."
    return _s(c, [f"Sketch {t} sticks in Tens and {o} dots in Ones.", f"Write {t} under Tens and {o} under Ones."],
              say or f"“The column gives the value. {t} in Tens is {10 * t}. {o} in Ones is {o}. The number is {n}.”",
              [PV(n), BU(t, o)], "Students build it, then a partner reads it aloud with the stem.")


_add("prereq", [_pv(2, 6), _pv(4, 3),
                _s(["Line up 5 rods, then 1 more, then 1 more.", "Count in tens: 50, 60, 70."], ["Count down the 10s column of a 100 square."], "“Each rod is 10 more.”", [{"k": "hundred", "multiples": 10}, BU(7, 0)])])
_add("ido", [_pv(5, 3), _pv(2, 5, draw=True), _pv(4, 0, "“4 rods, no cubes. The 0 keeps the 4 in the Tens place: 40, not 4.”")])
_add("wedo", [_pv(3, 2), _pv(4, 7, draw=True), _pv(7, 5, "“7 rods in Tens: the digit is 7, because the column already says tens.”")])
_add("youdo", [_pv(6, 2), _pv(2, 6), _pv(0, 9, "“No rods, so 0 tens. 9 ones is the number 9.”"), _pv(3, 6, draw=True), _pv(9, 4), _pv(8, 1, "“8 tens and 1 one: the 8 goes first, 81.”"),
               _s(["Build 64: 6 rods, 4 cubes. The 6 is 6 rods.", "Build 40: 4 rods, no cubes.", "Build 3 tens and 5 ones: 35, not 53."], ["Sketch each one in a Tens | Ones chart."], "“Build it to check it.”", [PV(35), BU(3, 5), PV(64)]),
               _pv(6, 3, "“We can say the ones first, but the 6 tens still go in the Tens column: 63.”")])
_add("exit", [_pv(4, 7), _pv(6, 0, "“6 tens and 0 ones. The 0 holds the Ones place: 60.”")])
for p, t in zip(L["exit"], [[BU(4, 7), PV(47)], [PV(60)]]):
    p["guide"] = _gd26(tools=t) + p["guide"]

L["warm4_guides"] = [
    _gd26(intro="In this box we add 8 and 5.", steps=["8 needs 2 to make 10.", "5 is 2 and 3.", "10 + 3 = 13."], point="Make 10 first: 8 + 2 = 10, then 3 more is 13.",
          ell="Frame: “8 and 5 make ___.”", tier2="2 ten frames.", watch="Writing 12. Response: “5 is 2 and 3. 10 and 3?”",
          tools=[{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}],
          support=_s(["Put 8 counters on a ten frame.", "Add 5: 2 fill it, 3 go on the next frame.", "10 and 3: 13."], ["Draw a number line 8 to 13.", "Jump +2 to 10, then +3."], "“Fill the ten first.”",
                     [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}])),
    _gd26(intro="In this box we count tens and ones.", steps=["Count the rods: 3.", "Count the cubes: 4.", "Write 3 and 4."], point="Each rod is 1 ten; each cube is 1 one.",
          ell="Frame: “3 tens and 4 ones.”", tier2="Real rods and cubes.", watch="Writing 7 (all pieces). Response: “Rods are tens.”",
          tools=[BU(3, 4)], support=_pv(3, 4)),
    _gd26(intro="In this box we subtract in a column.", steps=["Ones: 5 − 4 = 1.", "Tens: 1 − 0 = 1.", "Write 11."], point="Take ones from ones; the ten stays.",
          ell="Frame: “5 ones take away 4 ones is ___ one.”", tier2="Build 15 with base 10.", watch="Writing 19 (added). Response: “Read the sign: take away.”",
          tools=[{"k": "column", "op": "-", "a": 15, "b": 4}],
          support=_s(["Build 15: 1 rod, 5 cubes.", "Take 4 cubes away.", "1 rod and 1 cube: 11."], ["Draw 15 on a ten frame pair. Cross out 4."], "“Only the ones change. The ten stays.”", [BU(1, 5), {"k": "column", "op": "-", "a": 15, "b": 4}])),
    _gd26(intro="In this box we count in tens.", steps=["Say 10, 20, 30.", "1 more ten: 40.", "Write 40."], point="Counting in tens adds 1 ten each time.",
          ell="Frame: “After 30 comes ___.”", tier2="Ten rods.", watch="Writing 31. Response: “Add a ten, not a one.”",
          tools=[{"k": "hundred", "multiples": 10, "window": [1, 50]}],
          support=_s(["Line up ten rods: 10, 20, 30.", "Add 1 more rod: 40."], ["Count down the 10s column of a 100 square."], "“Each rod is 10 more.”", [BU(4, 0), {"k": "hundred", "multiples": 10, "window": [1, 50]}])),
]

for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 3}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "bundles", "tens": 3, "ones": 4}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}, {"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}],
        [{"k": "column", "op": "-", "a": 15, "b": 4}, {"k": "bundles", "tens": 1, "ones": 5}, {"k": "base10", "a": 15, "b": 4, "op": "-", "cols": ["T", "O"]}],
        [{"k": "hundred", "multiples": 10, "window": [1, 50]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 26}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 43}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 3}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 70}, {"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 0}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 53}, {"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}],
        [{"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}, {"k": "bundles", "tens": 2, "ones": 5}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 40}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 32}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}],
        [{"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}, {"k": "bundles", "tens": 4, "ones": 7}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 75}, {"k": "base10", "a": 75, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 5}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 62}, {"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 2}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 26}, {"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 6}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 9}, {"k": "base10", "a": 9, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 0, "ones": 9}],
        [{"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}, {"k": "bundles", "tens": 3, "ones": 6}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 94}, {"k": "base10", "a": 94, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 4}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 81}, {"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 8, "ones": 1}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 35}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 5}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 63}, {"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 3}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 47}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 60}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 0}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 6, "to": 14, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "base10", "a": 34, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 34}),
        ({"k": "base10", "a": 15, "b": 4, "op": "-", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
    ],
    "prereq": [
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 26}),
        ({"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 43}),
        ({"k": "hundred", "multiples": 10}, {"k": "hundred", "end": 100, "shade": [70]}),
    ],
    "ido": [
        ({"k": "base10", "a": 53, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 53}),
        ({"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 25}),
        ({"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}),
    ],
    "wedo": [
        ({"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 32}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}),
        ({"k": "base10", "a": 75, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 75}),
    ],
    "youdo": [
        ({"k": "base10", "a": 62, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 62}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 26}),
        ({"k": "base10", "a": 9, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 9}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 36}),
        ({"k": "base10", "a": 94, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 94}),
        ({"k": "base10", "a": 81, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 81}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 35}),
        ({"k": "base10", "a": 63, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 63}),
    ],
    "exit": [
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 47}),
        ({"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 60}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 10, 'frames': 2, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 tens and ___ ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 3 and 4 (or holds up the cards): 3 tens and 4 ones', tool={'k': 'bundles', 'tens': 3, 'ones': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 11, 12], answer=11, correct_when='Shows 11 (the number cards): 11', tool={'k': 'bundles', 'tens': 1, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'hundred', 'multiples': 10, 'window': [1, 50]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 26}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens and ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 4 and 3 (or holds up the cards): 4 tens and 3 ones', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 43}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 70}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 tens and ___ ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [52, 53, 54], 'answer': 53, 'card': 'number'}], correct_when='Says 5, 3 and 53 (or holds up the cards): 5 tens and 3 ones. 53.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 53}),
        dict(mode='build', prompt='Use base ten blocks to show 25.', correct_when='Builds it: 2 rods in Tens. 5 cubes in Ones.', tool={'k': 'base10', 'a': 25, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[39, 40, 41], answer=40, correct_when='Shows 40 (the number cards): 4 in Tens, 0 in Ones. 40.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 40}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 tens and ___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [31, 32, 33], 'answer': 32, 'card': 'number'}], correct_when='Says 3, 2 and 32 (or holds up the cards): 3 tens and 2 ones. 32.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 32}),
        dict(mode='build', prompt='Use base ten blocks to show 47.', correct_when='Builds it: 4 rods in Tens. 7 cubes in Ones.', tool={'k': 'base10', 'a': 47, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Write 7 in Tens, not 70. The 7 means 7 tens. The number is 75.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 75}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 tens and ___ ones.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [61, 62, 63], 'answer': 62, 'card': 'number'}], correct_when='Says 6, 2 and 62 (or holds up the cards): 6 tens and 2 ones. 62.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 62}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 26}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': '0 tens and ___ ones.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 0, 9 and 9 (or holds up the cards): 0 tens and 9 ones. 9.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 9}),
        dict(mode='build', prompt='Use base ten blocks to show 36.', correct_when='Builds it: 3 rods in Tens. 6 cubes in Ones.', tool={'k': 'base10', 'a': 36, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[93, 94, 95], answer=94, correct_when='Shows 94 (the number cards): 9 in Tens, 4 in Ones. 94.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 94}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[18, 81, 80], answer=81, correct_when='Points to or taps 81: b) 81', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 81}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. True. False (it is 35).', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 35}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Saad correct?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 6 tens and 3 ones is 63. The tens digit comes first.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 63}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens and ... ones.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 tens and ___ ones.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}, {'prompt': 'The number is ___.', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}], correct_when='Says 4, 7 and 47 (or holds up the cards): 4 tens and 7 ones. 47.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 47}),
        dict(mode='build', prompt='Put 60 on the place value chart with counters.', correct_when='Builds it: 6 in Tens, 0 in Ones.', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 60}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_RD = "Reteach the prerequisite: count rods in tens, then cubes in ones. Put real base 10 on a Tens | Ones mat and count each column."


def _read(t, o, sec, at, wedo=False):
    """read base 10 in a Tens | Ones chart (the I Do 1 type). wedo: partly worked, the tens and ones sentence is written."""
    n = 10 * t + o
    if wedo:
        prob = dict(wide=True, prompt="Complete the sentences.", svg=chart(t, o), work=fr(f"{t} tens and {o} {'one' if o == 1 else 'ones'}") + fr(NUM), a=f"{t} tens and {o} {'one' if o == 1 else 'ones'}. {n}.",
                    notes=f"Partly worked: the tens and ones are counted ({t} tens and {o} {'one' if o == 1 else 'ones'}). Students write the number {n}.")
        note = dict(intro="In this problem we finish the last step.", say=f"“{t} tens and {o} {'one' if o == 1 else 'ones'} is done. Tens digit first. What is the number?”",
                    student=f"“There are {t} tens and {o} {'one' if o == 1 else 'ones'}. The number is {n}.”")
    else:
        prob = dict(stars=1, prompt="Complete the sentences.", svg=chart(t, o), work=frs(TO, NUM), a=f"{t} tens and {o} {'one' if o == 1 else 'ones'}. {n}.")
        note = dict(intro="In this problem we read a chart.", tell="“Count the rods first.”")
    note.update(point=("★ " if not wedo else "") + f"{t} {'rod' if t == 1 else 'rods'} in Tens and {o} {'cube' if o == 1 else 'cubes'} in Ones: {n}.",
                steps=[f"Count the rods in Tens: {t}.", f"Count the cubes in Ones: {o}.", f"Write {n}."],
                ell=f"Frame: “There are {t} tens and {o} {'one' if o == 1 else 'ones'}.”", tier2="Chart mat and base 10.",
                watch=f"Writing {o}{t}. Response: “Tens first: how many rods?”", stuck=_RD, tools=[BU(t, o), PV(n)])
    add_problem(L, sec, prob, note, _pv(t, o), best=[PV(n), BU(t, o)], tools=(BU(t, o), PV(n)),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=sorted({n, n + 1, 10 * o + t}), answer=n,
                              correct_when=f'Shows {n} (the number cards): {t} tens and {o} {'one' if o == 1 else 'ones'}. {n}.', tool=BU(t, o)), at=at)


_read(3, 8, "wedo", 0, wedo=True)   # decision 7: a partly worked We Do 1 (the I Do 1 type)
_read(7, 1, "youdo", 1)             # decision 7: 3 ★ "complete the sentences" chart problems in a row: 62, 71, 29
_read(2, 9, "youdo", 2)
_DG = "Reteach the prerequisite: 1 digit in each column. Put digit cards on a Tens | Ones mat and read the Tens column first."
_Z = "Reteach the prerequisite: 0 holds a place. Build the number with no rods (or no cubes) and put a 0 card in the empty column."
fill_teacher(L, {
    "prereq": [("“Count the rods in tens. Then count on the cubes.”", _RD), ("“How many rods? How many cubes?”", None),
               ("“Count in tens with me: 50, 60. What comes next?”", "Reteach the prerequisite: count in tens. Point down the last column of a hundred square: 10, 20, 30.")],
    "ido": [(None, _RD), (None, "Reteach the prerequisite: a rod is 10 cubes. Lay 10 cubes next to a rod, then build 25 with rods and cubes."), (None, _Z)],
    "wedo": [(None, None), ("“Which digit is in Tens? Which is in Ones?”", _DG), ("“4 tens and 7 ones. Which column for the rods?”", _RD),
             ("“How many digits go in a column? Is Hamad correct?”", _DG)],
    "youdo": [(None, _RD), (None, None), (None, None), (None, _DG), (None, _Z), (None, _RD), (None, _DG), (None, _DG), (None, _DG), (None, _DG)],
    "exit": [("“Read it yourself. Count the rods first.”", _RD), ("“Read it yourself. 1 digit in each column.”", _Z)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "complete the sentences" chart problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; off the main sheet, so the ★ block fits
