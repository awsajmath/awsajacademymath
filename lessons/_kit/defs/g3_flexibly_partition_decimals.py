"""G3 · Break apart decimals in different ways.
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 4 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a row of tenths (yellow) and hundredths
(green) counters split into two red-ringed groups, an Ones | Tenths | Hundredths chart with counters, and
part-whole models. Different ways to break apart: the parts need not be one column each (0.73 = 0.6 + 0.13)."""
from lessons import choices
from defs._yb13 import dpv, pw, strip, eqs, bubble, hstack, finish, sheet_guide, warm_guide, _gd
from defs._g4_fractions_b import col, xeq as _xeq

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
DG = lambda n, n2=0: {"k": "decimalgrid", "shaded": n, "shaded2": n2}

L = dict(
    id="G3_Flexibly_partition_decimals", warm_h=30, check_h=48,
    tools=["pvchart", "partwhole", "decimalgrid", "counters"],
    grade="Grade 3",
    title="Break apart decimals in different ways",
    ican="I can split a decimal into parts in different ways.",
    ccss="4.NF.C.6, 5.NBT.A.3.A",
    wrm="WRM Year 4 · Summer Block 1 · Step 4",
    student_intro="In this lesson we will split decimals into parts in different ways.",
    warm4=[
        dict(q='<p class="big">8 × 4 =</p>', a="32", slide="8 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write the number.<div class="vis">{dpv([2, 0, 6], cw=120, r=14, short=True)}</div><div class="vis">{eqs("{B}", fs=40)}</div>', a="2.06",
             slide="2 ones, 0 tenths, 6 hundredths = ___", strand="Decimals", when="last week"),
        dict(q='<p class="big">456 + 238 =</p>', a="694", slide="456 + 238 = ___", strand="Add and subtract", when="last term", calc=True),
        dict(q=f'Find 1/4 of 20.<div class="vis">{_xeq([(1, 4), "of 20 =", "box"], fs=40)}</div>', a="5", slide="Find 1/4 of 20.", strand="Fractions", when="last month"),
    ],
    prereq=[
        dict(q=f'Complete.<div class="vis">{pw("68", ["60", None], r=40, gap=30, fs=30)}</div>', a="8", slide="68 = 60 + ___"),
        dict(q=f'How many tenths are in 0.73?<div class="vis">{eqs("{B} tenths", fs=40)}</div>', a="7 tenths", slide="How many tenths are in 0.73?"),
        dict(q=f'How many hundredths are in 0.73?<div class="vis">{eqs("{B} hundredths", fs=40)}</div>', a="73 hundredths", slide="How many hundredths are in 0.73?"),
    ],
    intro=dict(
        vocab=[("partition", "split a number into parts"), ("hundredth", "1 of 100 equal parts of 1 whole: 0.01"),
               ("exchange", "swap 1 tenth for 10 hundredths")],
        svg=col(strip(7, 3, 6), eqs("0.73 = 0.6 + 0.13", fs=40), gap=12),
        rule="We can split a decimal in many ways. 1 tenth = 10 hundredths. The parts always make the whole.",
        stem="___ = ___ + ___.",
    ),
    ido=[
        dict(prompt="Write the two parts.", svg=col(strip(7, 3, 7), eqs("0.73 = {B} + {B}", fs=40), gap=12), a="0.73 = 0.7 + 0.03"),
        dict(prompt="Write the two parts.", svg=col(strip(7, 3, 6), eqs("0.73 = {B} + {B}", fs=40), gap=12), a="0.73 = 0.6 + 0.13"),
        dict(prompt="Write the two parts.", svg=col(strip(7, 3, 5), eqs("0.73 = {B} + {B}", fs=40), gap=12), a="0.73 = 0.5 + 0.23"),
    ],
    wedo=[
        dict(prompt="Break apart 0.35 in 2 ways.", svg=col(dpv([0, 3, 5]), eqs("0.35 = 0.3 + {B}", "0.35 = 0.2 + {B}", fs=38), gap=12),
             a="0.05 and 0.15"),
        dict(prompt="Break apart 0.52 in 2 ways.", svg=col(dpv([0, 5, 2]), eqs("0.52 = 0.5 + {B}", "0.52 = 0.51 + {B}", fs=38), gap=12),
             a="0.02 and 0.01"),
        dict(prompt="Find the missing number.", svg=col(dpv([3, 0, 6]), eqs("3.06 = 3 + {B} + 0.06", fs=38), gap=12), a="0 (no tenths)"),
        dict(prompt="Complete each part-whole model.", svg=hstack(pw("0.68", ["0.6", None], r=46, gap=30, fs=30), pw("0.68", ["0.15", None], r=46, gap=30, fs=30), gap=60),
             a="0.08 and 0.53"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the two parts.", svg=col(strip(8, 5, 7, r=17), eqs("0.85 = {B} + {B}", fs=40), gap=12), a="0.85 = 0.7 + 0.15"),
        dict(stars=1, prompt="Write the two parts.", svg=col(strip(8, 5, 4, r=17), eqs("0.85 = {B} + {B}", fs=40), gap=12), a="0.85 = 0.4 + 0.45"),
        dict(stars=1, prompt="Break apart 0.74 in 2 ways.", svg=col(dpv([0, 7, 4]), eqs("0.74 = 0.7 + {B}", "0.74 = 0.6 + {B}", fs=38), gap=12),
             a="0.04 and 0.14"),
        dict(stars=2, prompt="Complete each part-whole model.", svg=hstack(pw("0.47", ["0.4", None], r=46, gap=30, fs=30), pw("0.47", ["0.3", None], r=46, gap=30, fs=30), gap=60),
             a="0.07 and 0.17"),
        dict(stars=2, prompt="Find the missing numbers.", svg=eqs("0.25 = 0.1 + {B}", "0.73 = 0.5 + {B}", fs=40), a="0.15 and 0.23"),
        dict(stars=2, prompt="Find the missing numbers.", svg=eqs("{B} + 0.16 = 0.86", "0.95 = {B} + 0.7", fs=40), a="0.7 and 0.25"),
        dict(stars=3, prompt="Find the missing numbers.", svg=eqs("1.53 = 1.1 + {B} + 0.03", "2.78 = 1 + 0.08 + {B}", fs=36), a="0.4 and 1.7"),
        dict(stars=3, prompt="Majid breaks apart 0.57. Is Majid right?", svg=col(bubble("Majid", "0.57 = 0.4 + 0.01 + 0.07"), eqs("0.57 = 0.4 + {B} + 0.07", fs=36), gap=10),
             work=choices(["Yes", "No"]), a="No. 0.4 + 0.01 + 0.07 = 0.48. 0.57 = 0.4 + 0.1 + 0.07."),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 0.62 in 2 different ways.", svg=eqs("0.62 = {B} + {B}", "0.62 = {B} + {B}", fs=40),
             a="For example 0.6 + 0.02 and 0.5 + 0.12"),
        dict(wide=True, prompt="Find the missing number.", svg=eqs("0.91 = 0.7 + {B}", fs=40), a="0.21"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 4 · Break apart decimals in different ways"
L["guide_url"] = "https://drive.google.com/file/d/12uPtQKxflVthgnTgf7U8Kv4Lr874N33V/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A decimal can be split into parts in many ways, because 1 tenth is 10 hundredths: “0.73 = 0.6 + 0.13.”</p>
<div class="dnm"><b>Do not miss:</b> the parts must always make the whole. Check by adding the parts back together.</div>
<h4>Key model</h4><p>A row of tenths and hundredths counters split into 2 groups; then a place value chart and a part-whole model.</p>
<h4>Avoid</h4><p>Adding decimals with exchange as a written method. Keep to breaking apart.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, decimals, add, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Break apart 68 = 60 + 8.</li><li>0.73 has 7 tenths.</li><li>0.73 is also 73 hundredths.</li></ul>
<div class="dnm"><b>Gate:</b> if “0.73 is 73 hundredths” is not secure, shade 0.73 on a hundred grid and count the squares (7 columns and 3 squares).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>break apart</b> = split into parts</li><li><b>hundredth</b> = 1 of 100 equal parts: 0.01</li><li><b>exchange</b> = swap 1 tenth for 10 hundredths</li></ul>
<h4>Teacher words</h4><ul><li>“Move 1 tenth into the other group. It is worth 10 hundredths.”</li><li>“Is the whole still the same?”</li></ul>
<h4>Routine</h4><p>Build it, split it, say the parts, write the number sentence, check by adding.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0.73 = 0.7 + 0.03 (the standard way).</li><li>Move 1 tenth: 0.6 + 0.13.</li><li>Move another: 0.5 + 0.23.</li></ol>
<h4>Watch for</h4><ul><li><b>Writing 0.6 + 0.4:</b> “Count the group: 1 tenth and 3 hundredths is 0.13.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A splits the counters, B writes the number sentence; then swap.</p>
<h4>Watch for</h4><ul><li><b>Parts that do not make the whole:</b> “Add the parts back. Do you get the whole?”</li></ul>
<h4>If stuck</h4><p>Use a hundred grid: shade the whole, then color one part in a second color.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, charts and hundred grids on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: the counter rows and two ★★ part-whole models. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0.62 two ways. Shows: different ways to break apart.</li><li>0.91 = 0.7 + 0.21. Shows: exchanges a tenth.</li></ul>
<h4>Show call</h4><p>Show 0.57 = 0.4 + 0.01 + 0.07. “What went wrong?”</p>""",
    "Sheet": sheet_guide("“___ = ___ + ___.” “1 tenth is the same as 10 hundredths.”", "Place value counters, place value charts, hundred grids in two colors."),
}
L["warm_guide"] = warm_guide(["multiply facts", "decimals", "add", "fractions"], "Give a multiplication chart for box 1 and counters for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will split decimals into parts in different ways.",
    point="1 tenth = 10 hundredths, so we can move a tenth into the hundredths part: 0.73 = 0.7 + 0.03 = 0.6 + 0.13. The whole stays the same.",
    ell="Pre-teach break apart, hundredth, exchange. Gesture “exchange” by swapping a yellow counter for 10 green ones. Frame: “___ = ___ + ___.”",
    student="“0.73 is the same as 0.6 plus 0.13.” Choral, partner, alone.",
    tier2="Use real counters: move 1 tenth across, swap it for 10 hundredths, count the group again.",
    watch="Parts that do not add up to the whole. Response: “Add the parts back together. Is it 0.73?”")

finish(L, {
    "prereq": [
        dict(intro="We break apart 68.", point="68 = 60 + 8.", ell="Frame: “68 is 60 and ___.”", tier2="Base 10: 6 tens and 8 ones.",
             watch="Writing 6. Response: “60 is 6 tens. How many ones are left?”", tools=[PW(68, [60, 8])]),
        dict(intro="We count the tenths in 0.73.", point="The 7 is in the tenths column: 7 tenths.", ell="Frame: “There are ___ tenths.”", tier2="Write 0.73 in a chart.",
             watch="Saying 73 tenths. Response: “Which digit is in the tenths column?”", tools=[PV("0.73")]),
        dict(intro="We count all the hundredths in 0.73.", point="7 tenths = 70 hundredths, plus 3: 73 hundredths.", ell="Frame: “0.73 is ___ hundredths.”",
             tier2="Shade 0.73 on a hundred grid and count the squares.", watch="Saying 3 hundredths. Response: “Count every small square.”", tools=[DG(73)],
             stuck="Gate: if this fails, shade hundred grids before the lesson."),
    ],
    "ido": [
        dict(intro="We split 0.73 the usual way.", point="7 tenths and 3 hundredths: 0.73 = 0.7 + 0.03.", steps=["Count the first group: 7 tenths.", "Count the second group: 3 hundredths.", "Write 0.7 + 0.03."],
             say="“How many tenths in this group? How many hundredths?”", student="“0.73 = 0.7 + 0.03.”", ell="Point to each group, then to its box.",
             tier2="Lay out real counters in the same 2 groups.", watch="Writing 0.7 + 0.3. Response: “Green counters are hundredths.”", tools=[PV("0.73")]),
        dict(intro="We move 1 tenth into the other group.", point="1 tenth moves across: the second group is 1 tenth and 3 hundredths, 0.13. 0.73 = 0.6 + 0.13.",
             steps=["Move 1 tenth to the second group.", "First group: 0.6.", "Second group: 0.1 + 0.03 = 0.13."],
             say="“1 tenth is 10 hundredths. So this group is 13 hundredths.”", student="“0.73 = 0.6 + 0.13.”", ell="Frame: “This group is ___ hundredths.”",
             tier2="Swap the moved tenth for 10 green counters and count 13.", watch="Writing 0.6 + 0.4. Response: “Count the group: 1 tenth and 3 hundredths.”", tools=[DG(60, 13)]),
        dict(intro="We move another tenth.", point="0.73 = 0.5 + 0.23. The whole does not change.", steps=["First group: 5 tenths.", "Second group: 2 tenths and 3 hundredths: 0.23.", "Check: 0.5 + 0.23 = 0.73."],
             say="“Is the whole still 0.73?”", student="“Yes. 0.5 + 0.23 = 0.73.”", ell="Choral: “The whole stays the same.”",
             tier2="Hundred grid: 5 columns one color, 23 squares another.", watch="Writing 0.5 + 0.32. Response: “Tenths first: 2 tenths, 3 hundredths: 0.23.”", tools=[DG(50, 23)]),
    ],
    "wedo": [
        dict(intro="We break apart 0.35 in 2 ways.", point="0.35 = 0.3 + 0.05 = 0.2 + 0.15.", steps=["0.3 is 3 tenths: 0.05 is left.", "0.2 is 2 tenths: 1 tenth and 5 hundredths are left: 0.15."],
             ell="Partners: A says the first part, B says the other part.", tier2="Move counters on the chart.",
             watch="Writing 0.2 + 0.05. Response: “Add the parts back. Is it 0.35?”", tools=[PV("0.35")]),
        dict(intro="We break apart 0.52 in 2 ways.", point="0.52 = 0.5 + 0.02 = 0.51 + 0.01.", steps=["0.5 leaves 2 hundredths: 0.02.", "0.51 leaves 1 hundredth: 0.01."],
             ell="Frame: “0.52 = ___ + ___.”", tier2="Count on in hundredths from 0.51 to 0.52.",
             watch="Writing 0.1 for 0.51 + ? Response: “1 hundredth is 0.01.”", tools=[PV("0.52")]),
        dict(intro="We find the missing number in 3.06.", point="No tenths: the tenths part is 0. 3.06 = 3 + 0 + 0.06.", steps=["Ones: 3.", "Tenths: none, so 0.", "Hundredths: 0.06."],
             ell="Frame: “There are ___ tenths.”", tier2="Point to the empty tenths column.",
             watch="Writing 0.6. Response: “The 6 is in the hundredths.”", tools=[PV("3.06")]),
        dict(intro="We complete 2 part-whole models for 0.68.", point="0.68 = 0.6 + 0.08 and 0.68 = 0.15 + 0.53.", steps=["0.6 + ___ = 0.68: 0.08.", "0.15 + ___ = 0.68: count on 0.05 to 0.2, then 0.48: 0.53."],
             say="“Same whole, different parts.”", ell="Frame: “The other part is ___.”", tier2="Hundred grid: shade 68, color 15 of them in a new color.",
             watch="Writing 0.58 for the second. Response: “Check: 0.15 + 0.58 = 0.73, too much.”", tools=[PW(0.68, [0.15, 0.53]), DG(15, 53)]),
    ],
    "youdo": [
        dict(intro="Write the two parts of 0.85.", point="0.85 = 0.7 + 0.15.", steps=["1. Count the first group: tenths.", "2. Count the second group: tenths and hundredths.", "3. Write both parts."],
             tell="“Count both colors in the second group.”", ell="Frame: “0.85 = ___ + ___.”", tier2="Use real counters.",
             watch="Writing 0.7 + 0.5. Response: “1 tenth and 5 hundredths is 0.15.”", tools=[DG(70, 15)]),
        dict(intro="Write the two parts of 0.85.", point="0.85 = 0.4 + 0.45.", steps=["1. First group: 4 tenths.", "2. Second group: 4 tenths and 5 hundredths.", "3. Write 0.4 + 0.45."],
             tell="“Check: do the parts make 0.85?”", ell="Frame: “This group is ___.”", tier2="Touch and count each counter.",
             watch="Writing 0.4 + 0.5. Response: “Count the green counters too.”", tools=[DG(40, 45)]),
        dict(intro="Break apart 0.74 in 2 ways.", point="0.74 = 0.7 + 0.04 = 0.6 + 0.14.", steps=["1. 0.7 leaves 0.04.", "2. 0.6 leaves 1 tenth and 4 hundredths: 0.14."],
             tell="“Same whole. Different parts.”", ell="Frame: “0.74 = 0.6 + ___.”", tier2="Move 1 tenth on the chart.",
             watch="Writing 0.04 twice. Response: “0.6 + 0.04 = 0.64. What is missing?”", tools=[PV("0.74")]),
        dict(intro="Complete both part-whole models.", point="0.47 = 0.4 + 0.07 = 0.3 + 0.17.", steps=["1. 0.4 + ___ = 0.47.", "2. 0.3 + ___ = 0.47.", "3. Check each by adding."],
             tell="“The parts always make the whole.”", ell="Frame: “The other part is ___.”", tier2="Hundred grid in two colors.",
             watch="Writing 0.7 for the second. Response: “0.3 + 0.7 = 1. Too much.”", tools=[PW(0.47, [0.3, 0.17])]),
        dict(intro="Find the missing numbers.", point="0.25 = 0.1 + 0.15. 0.73 = 0.5 + 0.23.", steps=["1. Read the whole.", "2. Take away the part you know.", "3. Write the other part. Check."],
             tell="“How much more to make the whole?”", ell="Frame: “0.1 and ___ make 0.25.”", tier2="Count on in tenths, then hundredths.",
             watch="Writing 0.24. Response: “0.1 is 10 hundredths, not 1.”", tools=[DG(10, 15)]),
        dict(intro="Find the missing numbers.", point="0.7 + 0.16 = 0.86. 0.95 = 0.25 + 0.7.", steps=["1. Find the part you know.", "2. Find what is left.", "3. Check by adding."],
             tell="“The box can be first or in the middle.”", ell="Frame: “___ + 0.16 = 0.86.”", tier2="Use counters for 0.86.",
             watch="Writing 0.07. Response: “The 7 is tenths: 0.7.”", tools=[PV("0.86")]),
        dict(intro="Find the missing numbers.", point="1.53 = 1.1 + 0.4 + 0.03. 2.78 = 1 + 0.08 + 1.7.", steps=["1. Add the parts you know.", "2. Find what is left of the whole.", "3. Check by adding all 3 parts."],
             tell="“Add the parts you know first.”", ell="Frame: “1.1 + 0.03 = ___.”", tier2="Build 1.53 with counters.",
             watch="Writing 0.7 for 2.78. Response: “Check: 1 + 0.08 + 0.7 = 1.78.”", tools=[PV("1.53")], reveals="Breaks apart numbers greater than 1 flexibly."),
        dict(intro="Check what Majid says.", point="0.4 + 0.01 + 0.07 = 0.48, not 0.57. It should be 0.4 + 0.1 + 0.07.", steps=["1. Add Majid's parts.", "2. Compare with 0.57.", "3. Fix the middle part. Circle No."],
             tell="“Add the parts back. Do they make the whole?”", ell="Frame: “Majid is not right because ___.”", tier2="Build Majid's parts with counters and count.",
             watch="Agreeing with Majid. Response: “Is 0.01 one tenth?”", tools=[DG(40, 17)], reveals="Checks a way to break apart by adding."),
    ],
    "exit": [
        dict(intro="Break apart 0.62 in 2 ways.", point="For example 0.6 + 0.02 and 0.5 + 0.12.", ell="Read aloud. Frame: “0.62 = ___ + ___.”", tier2="Allow counters.",
             watch="The same way twice. Response: “Move 1 tenth.”", reveals="Breaks apart flexibly.", tools=[PV("0.62")]),
        dict(intro="Find the missing number.", point="0.91 = 0.7 + 0.21.", ell="Frame: “0.7 and ___ make 0.91.”", tier2="Allow a hundred grid.",
             watch="Writing 0.2. Response: “Check: 0.7 + 0.2 = 0.9.”", reveals="Exchanges a tenth for hundredths.", tools=[DG(70, 21)]),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PVD, DG, PW, ARR, EG  # noqa: E402


def split(whole, part, other, extra=None):
    """support card: whole = part + other (hundredths), exchanging a tenth when needed."""
    hw, hp = round(float(whole) * 100), round(float(part) * 100)
    t, h = divmod(hw, 10)
    st = [f"Build {whole} with counters: {t} tenths and {h} hundredths."]
    st.append(f"Take {part} as the first part. Count what is left: {other}.")
    return S(st, [f"Shade {hw} squares of a hundred square.", f"Ring {hp} squares for the first part. Count the rest: {hw - hp} hundredths = {other}."],
             "“The parts change. The whole stays the same.”", [PVD(whole), DG(hp, hw - hp), PW(whole, [part, "?"])], extra)


done(L, warm=[
    wmul(8, 4),
    W("In this box we write 2 ones, 0 tenths, 6 hundredths.", ["Write each digit in its column: 2, 0, 6.", "0 tenths: write 0 to hold the place.", "2.06."],
      "A 0 holds an empty place.", "Frame: “The number is ___.”", "Put counters in an O t h chart: 2, 0, 6.",
      "Writing 2.6. Response: “There are 0 tenths. Write a 0 to hold the place.”", [PVD("2.06")],
      S(["Put 2 one counters and 6 hundredth counters in a chart.", "The tenths column is empty: write 0."], ["Draw the O t h chart. Write 2, 0, 6.", "Read: 2.06."], "“0 tenths still needs a 0.”", [PVD("2.06")])),
    wadd(456, 238),
    W("In this box we find 1 quarter of 20.", ["Share 20 into 4 equal groups.", "Each group has 5.", "1 quarter of 20 is 5."],
      "1 quarter means 1 of 4 equal parts.", "Frame: “1 quarter of 20 is ___.”", "Share 20 counters into 4 cups.",
      "Writing 16 or 80. Response: “Share 20 into 4 equal groups. How many in 1 group?”", [EG(4, 5, 20)],
      S(["Share 20 counters into 4 cups, one at a time.", "Count one cup: 5."], ["Draw a bar of 20 in 4 equal parts.", "Each part is 5."], "“1 quarter is 1 of 4 equal parts.”", [EG(4, 5, 20), ARR(4, 5, showTotal=True)])),
], sup={
    "prereq": [
        S(["Build 68 with 6 tens and 8 ones.", "Take away the 6 tens (60). 8 ones are left."], ["Draw a part-whole model: 68 = 60 + ?.", "The ones are 8."], "“68 is 60 and 8.”", [PW(68, [60, "?"])]),
        S(["Build 0.73 with 7 tenth counters and 3 hundredth counters.", "Count the tenth counters: 7."], ["Write 0.73 in the O t h chart.", "The 7 is in the tenths."], "“0.73 has 7 tenths.”", [PVD("0.73")]),
        S(["Shade 0.73 on a hundred square: 7 columns and 3 squares.", "Count every small square: 73 hundredths."], ["7 columns of 10 is 70. 3 more: 73.", "Write 73 hundredths."], "“7 tenths is 70 hundredths. 3 more is 73.”", [DG(73)]),
    ],
    "ido": [split("0.73", "0.7", "0.03"), split("0.73", "0.6", "0.13", "1 tenth and 3 hundredths is 13 hundredths."), split("0.73", "0.5", "0.23", "2 tenths and 3 hundredths is 23 hundredths.")],
    "wedo": [
        split("0.35", "0.3", "0.05", "Then try 0.2 + ?: 1 tenth and 5 hundredths are left, 0.15."),
        split("0.52", "0.5", "0.02", "Then try 0.51 + 0.01."),
        S(["Build 3.06: 3 ones, 0 tenths, 6 hundredths.", "3 and 0.06 are already there. The tenths part is 0."], ["Write 3.06 in the chart.", "The tenths column is empty: 0."], "“No tenths: the missing part is 0.”", [PVD("3.06")]),
        split("0.68", "0.6", "0.08", "For 0.68 = 0.15 + ?, ring 15 squares: 53 are left."),
    ],
    "youdo": [
        split("0.85", "0.7", "0.15"), split("0.85", "0.4", "0.45"),
        split("0.74", "0.7", "0.04", "Then try 0.6 + 0.14."),
        split("0.47", "0.4", "0.07", "For 0.3 + ?, 1 tenth and 7 hundredths are left: 0.17."),
        S(["Build 0.25. Take 0.1: 15 hundredths are left.", "Build 0.73. Take 0.5: 23 hundredths are left."], ["Shade 25 squares. Ring 10. Count the rest.", "Shade 73 squares. Ring 50. Count the rest."],
          "“Take away the part you know.”", [DG(10, 15), DG(50, 23)]),
        S(["Build 0.86. Take away 0.16: 7 tenths are left.", "Build 0.95. Take away 0.7: 25 hundredths are left."], ["Shade 86 squares. Ring 16. Count the rest.", "Shade 95 squares. Ring 70. Count the rest."],
          "“Take away the part you know.”", [DG(16, 70), DG(70, 25)]),
        S(["Build 1.53: 1.1 is 1 one and 1 tenth. 0.03 is 3 hundredths. 4 tenths are left: 0.4.", "Build 2.78: take 1 and 0.08. 1 one and 7 tenths are left: 1.7."], ["Write each number in the O t h chart.", "Cross out the parts you know. Read what is left."],
          "“Take away the parts you know.”", [PVD("1.53"), PVD("2.78")]),
        S(["Build Majid's parts: 0.4, 0.01, 0.07. Count: 0.48.", "0.57 needs 5 tenths: 0.4 + 0.1 + 0.07."], ["Shade 0.57 on a hundred square: 5 columns and 7.", "Ring 4 columns, 1 column, 7 squares."],
          "“0.01 is 1 hundredth. 0.1 is 1 tenth.”", [DG(40, 17), PVD("0.57")]),
    ],
    "exit": [
        split("0.62", "0.6", "0.02", "Then try 0.5 + 0.12."),
        split("0.91", "0.7", "0.21"),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [8]}, {"k": "multchart", "col": 4, "hit": [8, 4]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.06, "show": "?", "answer": "2.06"}]}, {"k": "zoomline", "n": 2.06, "from": 2, "to": 3, "levels": 2}],
        [{"k": "base10", "a": 456, "b": 238, "op": "+", "cols": ["H", "T", "O"]}, {"k": "column", "op": "+", "a": 456, "b": 238, "mode": "steps"}, {"k": "pvchart", "digits": 694}],
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 68, "parts": [60, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 68, "parts": [60, 8]}, {"k": "base10", "a": 68, "op": "show", "cols": ["T", "O"]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "decimalgrid", "grid": 100, "shaded": 73}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.73, "show": "?", "answer": "0.73"}]}],
        [{"k": "decimalgrid", "shaded": 73, "shaded2": 0}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.73, "show": "?", "answer": "0.73"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 3}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.73, "show": "?", "answer": "0.73"}]}],
        [{"k": "decimalgrid", "shaded": 60, "shaded2": 13}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.60"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}],
        [{"k": "decimalgrid", "shaded": 50, "shaded2": 23}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.50"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 5}, {"k": "numberline", "from": 0.3, "to": 0.4, "decimals": 2, "labels": "ends", "marks": [{"at": 0.35, "show": "?", "answer": "0.35"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 2}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.52, "show": "?", "answer": "0.52"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.06"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.06, "show": "?", "answer": "3.06"}]}, {"k": "zoomline", "n": 3.06, "from": 3, "to": 4, "levels": 2}],
        [{"k": "partwhole", "whole": 0.68, "parts": [0.15, 0.53]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.68"}, {"k": "decimalgrid", "shaded": 15, "shaded2": 53}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "shaded": 70, "shaded2": 15}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}],
        [{"k": "decimalgrid", "shaded": 40, "shaded2": 45}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 4}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.74, "show": "?", "answer": "0.74"}]}],
        [{"k": "partwhole", "whole": 0.47, "parts": [0.3, 0.17]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}, {"k": "decimalgrid", "shaded": 40, "shaded2": 7}],
        [{"k": "decimalgrid", "shaded": 10, "shaded2": 15}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.86"}, {"k": "decimalgrid", "shaded": 16, "shaded2": 70}, {"k": "numberline", "from": 0.8, "to": 0.9, "decimals": 2, "labels": "ends", "marks": [{"at": 0.86, "show": "?", "answer": "0.86"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.53"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.53, "show": "?", "answer": "1.53"}]}, {"k": "zoomline", "n": 1.53, "from": 1, "to": 2, "levels": 2}],
        [{"k": "decimalgrid", "shaded": 40, "shaded2": 17}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.57"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 2}, {"k": "numberline", "from": 0.6, "to": 0.7, "decimals": 2, "labels": "ends", "marks": [{"at": 0.62, "show": "?", "answer": "0.62"}]}],
        [{"k": "decimalgrid", "shaded": 70, "shaded2": 21}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.70"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.91"}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 8, "cols": 4, "showTotal": True}, {"k": "array", "rows": 8, "cols": 4, "showTotal": True}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.06"}),
        ({"k": "base10", "a": 456, "b": 238, "op": "+", "cols": ["H", "T", "O"]}, {"k": "pvchart", "digits": 694}),
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, {"k": "barmodel", "mode": "group", "total": 20, "groups": 4, "each": 5}),
    ],
    "prereq": [
        ({"k": "partwhole", "whole": 68, "parts": [60, "?"]}, {"k": "partwhole", "whole": 68, "parts": [60, 8]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}),
        ({"k": "decimalgrid", "shaded": 73}, {"k": "numberline", "from": 0.7, "to": 0.8, "decimals": 2, "labels": "ends", "marks": [{"at": 0.73, "show": "?", "answer": "0.73"}]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 3}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 13}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.73"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 23}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.35"}, {"k": "decimalgrid", "shaded": 30, "shaded2": 5}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.52"}, {"k": "decimalgrid", "shaded": 50, "shaded2": 2}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.06"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.06"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.68"}, {"k": "partwhole", "whole": 0.68, "parts": [0.15, 0.53]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 15}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.85"}, {"k": "decimalgrid", "shaded": 40, "shaded2": 45}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.74"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 4}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.47"}, {"k": "partwhole", "whole": 0.47, "parts": [0.3, 0.17]}),
        ({"k": "decimalgrid", "shaded": 10, "shaded2": 15}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}),
        ({"k": "decimalgrid", "shaded": 16, "shaded2": 70}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.86"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.53"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.53"}),
        ({"k": "decimalgrid", "shaded": 40, "shaded2": 17}, {"k": "numberline", "from": 0.4, "to": 0.5, "decimals": 2, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.40"}]}),
    ],
    "exit": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.62"}, {"k": "decimalgrid", "shaded": 60, "shaded2": 2}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.91"}, {"k": "decimalgrid", "shaded": 70, "shaded2": 21}),
    ],
})
