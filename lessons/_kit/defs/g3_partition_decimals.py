"""G3 · Break apart decimals.
Sources: WRM Y4 Summer Block 1 (Decimals B) Step 3 teaching slides, worksheet, TA pre-teach, answers, true or false
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: an Ones | Tenths | Hundredths chart with
place value counters (ones red, tenths yellow, hundredths green), a big decimal point, and part-whole models.
Standard way to break apart only (ones + tenths + hundredths); different ways to break apart is the next step."""
from lessons import choices
from defs._yb13 import dpv, pw, eqs, bubble, finish, sheet_guide, warm_guide, _gd
from defs._g4_fractions_b import col
from lessons import money_svg

PV = lambda d: {"k": "pvchart", "cols": ["O", "t", "h"], "digits": d}
PW = lambda w, p: {"k": "partwhole", "whole": w, "parts": p}
DG = lambda t, h=0: {"k": "decimalgrid", "shaded": t * 10 + h}
NUM = lambda: eqs("The number is {B}", fs=38)

L = dict(
    id="G3_Partition_decimals", warm_h=30, check_h=48,
    tools=["pvchart", "partwhole", "decimalgrid", "counters"],
    grade="Grade 3",
    title="Break apart decimals",
    ican="I can split a decimal into ones, tenths and hundredths.",
    ccss="4.NF.C.6, 5.NBT.A.3.A",
    wrm="WRM Year 4 · Summer Block 1 · Step 3",
    student_intro="In this lesson we will split decimals into ones, tenths and hundredths.",
    warm4=[
        dict(q='<p class="big">6 × 7 =</p>', a="42", slide="6 × 7 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=f'Write 7 tenths as a decimal.<div class="vis">{eqs("7 tenths = {B}", fs=40)}</div>', a="0.7",
             slide="Write 7 tenths as a decimal.", strand="Decimals", when="last week"),
        dict(q=f'Round 347 to the nearest 10.<div class="vis">{eqs("347 is about {B}", fs=40)}</div>', a="350",
             slide="Round 347 to the nearest 10.", strand="Place value", when="last term"),
        dict(q=f'Find the total.<div class="vis">{money_svg([], [50, 25, 10], grade="Grade 3")}</div><div class="vis">{eqs("{B} dh", fs=40)}</div>',
             a="85 dh", slide="Find the total: 50 dh + 25 dh + 10 dh", strand="Money", when="last month"),
    ],
    prereq=[
        dict(q=f'Which column is worth 0.01?{choices(["Ones", "Tenths", "Hundredths"])}', a="Hundredths", slide="Which column is worth 0.01?"),
        dict(q=f'What is the 6 worth in 0.06?{choices(["6 tenths", "6 hundredths"])}', a="6 hundredths", slide="What is the 6 worth in 0.06?"),
        dict(q=f'Complete.<div class="vis">{eqs("1 tenth = {B} hundredths", fs=44)}</div>', a="10", slide="1 tenth = ___ hundredths"),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole: 0.1"), ("hundredth", "1 of 100 equal parts of 1 whole: 0.01"),
               ("partition", "split a number into parts")],
        svg=col(dpv([3, 4, 5]), eqs("3.45 = 3 + 0.4 + 0.05", fs=40), gap=12),
        rule="The column tells the value of a digit. Split the number into ones, tenths and hundredths.",
        stem="There are ___ ones, ___ tenths and ___ hundredths. The number is ___.",
    ),
    ido=[
        dict(prompt="Write the number.", svg=col(dpv([2, 3, 5]), eqs("{B} ones, {B} tenths, {B} hundredths", fs=32), NUM(), gap=10),
             a="2 ones, 3 tenths, 5 hundredths: 2.35"),
        dict(prompt="Write the number.", svg=col(dpv([4, 2, 0]), eqs("{B} ones, {B} tenths, {B} hundredths", fs=32), NUM(), gap=10),
             a="4 ones, 2 tenths, 0 hundredths: 4.20 = 4.2"),
        dict(prompt="Complete the part-whole model.", svg=col(pw("0.65", ["0.6", None]), eqs("0.65 = 0.6 + {B}", fs=40), gap=12),
             a="0.05 (0.65 = 0.6 + 0.05)"),
    ],
    wedo=[
        dict(prompt="Eman talks about the 3 in 20.31. Is Eman right?",
             svg=col(dpv(["2", "0", "3", "1"], cols="TOth", short=True, cw=120, fs=50), bubble("Eman", "The 3 is worth 3 tens."), gap=10),
             work=choices(["Yes", "No"]), a="No. The 3 is in the tenths column: 3 tenths (0.3)."),
        dict(prompt="Write the number. Use a zero.", svg=col(dpv([3, 0, 4]), NUM(), gap=12), a="3.04"),
        dict(prompt="Complete the part-whole model.", svg=col(pw(None, ["0.2", "0.09"]), eqs("{B} = 0.2 + 0.09", fs=40), gap=12), a="0.29"),
        dict(prompt="Break apart 8.75 into 3 parts.", svg=col(pw("8.75", [None, None, None], r=50, gap=34), eqs("8.75 = {B} + {B} + {B}", fs=34), gap=12),
             a="8.75 = 8 + 0.7 + 0.05"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number.", svg=col(dpv([1, 4, 2]), NUM(), gap=12), a="1.42"),
        dict(stars=1, prompt="Write the number.", svg=col(dpv([0, 5, 3]), NUM(), gap=12), a="0.53"),
        dict(stars=1, prompt="Write the value of the 3 in 6.31.", svg=col(dpv(["6", "3", "1"]), eqs("The 3 is worth {B}", fs=38), gap=12),
             a="0.3 (3 tenths)"),
        dict(stars=2, prompt="Write the missing zero. Then write the number.", svg=col(dpv(["2", None, "4"]), NUM(), gap=12), a="0 tenths: 2.04"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=col(pw(None, ["0.3", "0.07"]), eqs("{B} = 0.3 + 0.07", fs=40), gap=12), a="0.37"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=col(pw("0.81", [None, "0.01"]), eqs("0.81 = {B} + 0.01", fs=40), gap=12), a="0.8"),
        dict(stars=3, prompt="Complete the part-whole model.", svg=col(pw("8.75", [None, "0.7", None], r=50, gap=34), eqs("8.75 = {B} + 0.7 + {B}", fs=34), gap=12),
             a="8 and 0.05"),
        dict(stars=3, prompt="Laith says the number is 3.4. Is Laith right?", svg=col(dpv([3, 0, 4]), bubble("Laith", "The number is 3.4."), gap=10),
             work=choices(["Yes", "No"]) + f'<div class="vis">{eqs("The number is {B}", fs=34)}</div>', a="No. 0 tenths, 4 hundredths: 3.04."),
    ],
    exit=[
        dict(wide=True, prompt="Break apart 3.45 into ones, tenths and hundredths.",
             svg=col(pw("3.45", [None, None, None], r=48, gap=34), eqs("3.45 = {B} + {B} + {B}", fs=34), gap=10), a="3.45 = 3 + 0.4 + 0.05"),
        dict(wide=True, prompt="Write the number: 3 ones, 0 tenths, 4 hundredths.", svg=eqs("The number is {B}", fs=40), a="3.04"),
    ],
)

L["guide_src"] = "Guide D · WRM Y4 · Summer · Block 1 · Step 3 · Break apart decimals"
L["guide_url"] = "https://drive.google.com/file/d/1AvfZCdwpT9s076BsNIDta_Hbl7KmFleM/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A decimal is built from ones, tenths and hundredths, and we can split it into those parts: “There are ___ ones, ___ tenths and ___ hundredths. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> 3.45 = 3 + 0.4 + 0.05: the column sets the value of each digit. A 0 holds an empty column: 3.04 is not 3.4.</div>
<h4>Key model</h4><p>An Ones | Tenths | Hundredths chart with counters, then a part-whole model.</p>
<h4>Avoid</h4><p>Different ways to break apart (2 + 1.45): that is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, tenths, rounding, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name the columns: ones, tenths, hundredths.</li><li>In 0.06 the 6 is 6 hundredths.</li><li>10 hundredths = 1 tenth.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot tell a tenth from a hundredth column, run the instructional assistant pre-teach: build 12, then 1.2, then 0.12 on the chart and ask what is the same and what is different.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 1 of 10 equal parts: 0.1</li><li><b>hundredth</b> = 1 of 100 equal parts: 0.01</li><li><b>break apart</b> = split into parts</li></ul>
<h4>Teacher words</h4><ul><li>“How many ones? How many tenths? How many hundredths?”</li><li>“Which column is it in? What is it worth?”</li><li>“Do we need a zero to hold that column?”</li></ul>
<h4>Routine</h4><p>Build it, count each column, say the stem, write it, break it apart.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read a chart: 2.35.</li><li>A 0 at the end: 4.20 = 4.2.</li><li>Part-whole: 0.65 = 0.6 + 0.05.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading tenths as hundredths:</b> “Point to the column. Say its name.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A builds with counters, B says the stem; then swap.</p>
<h4>Watch for</h4><ul><li><b>Eman's “3 tens”:</b> “It is after the point. It is tenths.”</li><li><b>Dropping the 0 (3.04 → 3.4):</b> “Which column is empty? Put a 0 there.”</li></ul>
<h4>If stuck</h4><p>One-place numbers first (0.6, 0.06), then back to two places.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value charts and counters on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a chart, the placeholder zero, one part-whole model. Leave the ★★★ problems for later.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>3.45 = 3 + 0.4 + 0.05. Shows: standard way to break apart.</li></ul>
<h4>Show call</h4><p>Show 3.04 and 3.4 on two charts. “Are these the same? Where is the placeholder?”</p>""",
    "Sheet": sheet_guide("“There are ___ ones, ___ tenths and ___ hundredths. The number is ___.” “The 6 is worth 6 hundredths because it is in the hundredths column.”",
                         "Place value charts (ones, tenths, hundredths), place value counters, hundred grids."),
}
L["warm_guide"] = warm_guide(["multiply facts", "tenths", "rounding", "money"], "Give a multiplication chart for box 1 and real dirham coins for box 4.")
L["learn_guide"] = _gd(
    intro="In this lesson we will split decimals into ones, tenths and hundredths.",
    point="Each column has a value: 1, 0.1, 0.01. 3.45 is 3 ones, 4 tenths and 5 hundredths, so 3.45 = 3 + 0.4 + 0.05.",
    ell="Pre-teach tenth, hundredth, break apart. Point to each column and say its full name. Frame: “There are ___ ones, ___ tenths and ___ hundredths.”",
    student="“There are 3 ones, 4 tenths and 5 hundredths. The number is 3.45.” Choral, partner, alone.",
    tier2="Build the number with real counters on a chart first. Then write it. Keep the chart in view.",
    watch="Saying “tens” for “tenths”. Response: “Tenths are after the point. Say the whole word: tenths.”")

finish(L, {
    "prereq": [
        dict(intro="We find the hundredths column.", point="Ones, then tenths, then hundredths. Hundredths are worth 0.01.",
             ell="Point to each column and say its name.", tier2="Give a labeled chart to point to.",
             watch="Choosing Tenths. Response: “0.01 is 1 hundredth. Find the column with that name.”", tools=[PV("0.01")]),
        dict(intro="We find what the 6 is worth.", point="The 6 is in the hundredths column: 6 hundredths.",
             ell="Frame: “The 6 is in the ___ column.”", tier2="Write 0.06 in a chart and point to the 6.",
             watch="Saying 6 tenths. Response: “Count the places after the point: 1, 2. Hundredths.”", tools=[PV("0.06")],
             stuck="Gate: if this fails, run the instructional assistant pre-teach (12, 1.2, 0.12 on the chart) first."),
        dict(intro="We change 1 tenth into hundredths.", point="1 column of a hundred grid is 10 small squares: 1 tenth = 10 hundredths.",
             ell="Frame: “1 tenth = ___ hundredths.”", tier2="Shade 1 column on a hundred grid and count the squares.",
             watch="Writing 100. Response: “Count the squares in 1 column only.”", tools=[DG(1)]),
    ],
    "ido": [
        dict(intro="We read the counters and write the number.", point="2 ones, 3 tenths, 5 hundredths. The point goes after the ones: 2.35.",
             steps=["Count the ones: 2.", "Count the tenths: 3.", "Count the hundredths: 5.", "Write 2.35."],
             say="“How many ones? How many tenths? How many hundredths?”", student="“There are 2 ones, 3 tenths and 5 hundredths. The number is 2.35.”",
             ell="Point to each column, then say its count.", tier2="Touch each counter as you count it.",
             watch="Writing 235. Response: “Where is the point? After the ones.”", tools=[PV("2.35")]),
        dict(intro="We read a chart with no hundredths.", point="0 hundredths: 4.20 = 4.2. A 0 at the end does not change the value.",
             steps=["Count: 4 ones, 2 tenths, 0 hundredths.", "Write 4.20.", "Say “4.20 is the same as 4.2.”"],
             say="“The hundredths column is empty. We can write 4.20 or 4.2.”", student="“4.20 is the same as 4.2.”",
             ell="Frame: “There are ___ hundredths.”", tier2="Show 4.2 on a decimal grid, then 4.20: the same shading.",
             watch="Writing 4.02. Response: “Which column has the 2 counters? Tenths.”", tools=[PV("4.2")]),
        dict(intro="We complete a part-whole model.", point="0.65 is 6 tenths and 5 hundredths. 0.6 is one part, so the other part is 0.05.",
             steps=["Read the whole: 0.65.", "One part is 0.6: 6 tenths.", "What is left? 5 hundredths: 0.05."],
             say="“0.6 is the tenths part. What is the hundredths part?”", student="“0.65 = 0.6 + 0.05.”",
             ell="Point: whole on top, parts below. Frame: “The parts are ___ and ___.”", tier2="Build 0.65 with counters; move 6 tenths aside.",
             watch="Writing 0.5. Response: “The 5 is in the hundredths. Write 0.05.”", tools=[PW(0.65, [0.6, 0.05]), PV("0.65")]),
    ],
    "wedo": [
        dict(intro="We check what Eman says.", point="The 3 comes after the point, in the tenths column: 3 tenths, not 3 tens.",
             steps=["Find the 3 on the chart.", "Read the column name: Tenths.", "The 3 is worth 0.3. Circle No."],
             say="“Tens or tenths? Look at the column name.”", student="“Eman is not right. The 3 is worth 3 tenths.”",
             ell="Say both words slowly: “tens, tenths”. Students repeat and point.", tier2="Forced choice: “tens or tenths?”",
             watch="Agreeing with Eman. Response: “Tens are before the point. This 3 is after it.”", tools=[{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "20.31"}]),
        dict(intro="We write a number with a zero.", point="No tenths: a 0 holds the tenths column. 3.04, not 3.4.",
             steps=["Count: 3 ones, 0 tenths, 4 hundredths.", "Write a 0 for the empty column.", "Write 3.04."],
             ell="Frame: “There are ___ tenths, so I write ___.”", tier2="Put a 0 card in the empty column.",
             watch="Writing 3.4. Response: “Which column is empty? Put a 0 there.”", tools=[PV("3.04")]),
        dict(intro="We find the whole.", point="0.2 and 0.09 make 0.29: 2 tenths and 9 hundredths.",
             steps=["Parts: 2 tenths and 9 hundredths.", "Put them together.", "Write 0.29."],
             ell="Partners: A says the parts, B says the whole.", tier2="Build both parts with counters, then join them.",
             watch="Writing 0.11 (adding 2 + 9). Response: “Tenths and hundredths are different columns.”", tools=[PW(0.29, [0.2, 0.09])]),
        dict(intro="We break apart 8.75 into 3 parts.", point="8 ones, 7 tenths, 5 hundredths: 8.75 = 8 + 0.7 + 0.05.",
             steps=["Ones: 8.", "Tenths: 0.7.", "Hundredths: 0.05."],
             ell="Frame: “8.75 = ___ + ___ + ___.”", tier2="Write 8.75 in a chart. Cover all but one column at a time.",
             watch="Writing 8 + 7 + 5. Response: “What is each digit worth?”", tools=[PW(8.75, [8, 0.7, 0.05]), PV("8.75")]),
    ],
    "youdo": [
        dict(intro="Write the number shown.", point="1 one, 4 tenths, 2 hundredths: 1.42.", steps=["1. Count the ones.", "2. Count the tenths.", "3. Count the hundredths.", "4. Write the number with a point."],
             tell="“The point goes after the ones.”", ell="Frame: “There are ___ ones, ___ tenths and ___ hundredths.”", tier2="Touch each counter.",
             watch="Writing 142. Response: “Where does the point go?”", tools=[PV("1.42")]),
        dict(intro="Write the number shown.", point="0 ones, 5 tenths, 3 hundredths: 0.53.", steps=["1. Ones: 0. Write 0.", "2. Tenths: 5.", "3. Hundredths: 3.", "4. Write 0.53."],
             tell="“No ones? Write a 0 before the point.”", ell="Frame: “There are 0 ones.”", tier2="Point to the empty Ones column first.",
             watch="Writing .53 or 53. Response: “Start with the ones: 0.”", tools=[PV("0.53")]),
        dict(intro="Write the value of the 3.", point="The 3 is in the tenths column: 0.3.", steps=["1. Find the 3.", "2. Read its column: Tenths.", "3. Write 0.3."],
             tell="“Look at the column, not just the digit.”", ell="Frame: “The 3 is worth ___ because it is in the ___ column.”", tier2="Forced choice: 3, 0.3 or 0.03?",
             watch="Writing 3. Response: “Is the 3 in the ones column?”", tools=[PV("6.31")]),
        dict(intro="Write the missing zero. Then write the number.", point="No tenths, so a 0 holds the column: 2.04.", steps=["1. Find the empty column.", "2. Write 0 in it.", "3. Read the digits: 2.04."],
             tell="“An empty column needs a 0.”", ell="Frame: “The tenths column is empty, so I write 0.”", tier2="Give a 0 card to place.",
             watch="Writing 2.4. Response: “Is the 4 in the tenths or the hundredths?”", tools=[PV("2.04")]),
        dict(intro="Find the whole.", point="0.3 + 0.07 = 0.37.", steps=["1. Read the parts: 3 tenths, 7 hundredths.", "2. Put them together.", "3. Write 0.37."],
             tell="“Tenths and hundredths go in different columns.”", ell="Frame: “The whole is ___.”", tier2="Build both parts with counters.",
             watch="Writing 0.10. Response: “Do not add 3 and 7. They are in different columns.”", tools=[PW(0.37, [0.3, 0.07])]),
        dict(intro="Find the missing part.", point="0.81 is 8 tenths and 1 hundredth. The missing part is 0.8.", steps=["1. Read the whole: 0.81.", "2. One part is 0.01.", "3. The other part is the tenths: 0.8."],
             tell="“Which part is missing: tenths or hundredths?”", ell="Frame: “0.81 = ___ + 0.01.”", tier2="Build 0.81; take away 1 hundredth.",
             watch="Writing 0.08. Response: “The 8 is in the tenths column.”", tools=[PW(0.81, [0.8, 0.01])]),
        dict(intro="Find the two missing parts.", point="8.75 = 8 + 0.7 + 0.05.", steps=["1. The middle part is the tenths: 0.7.", "2. The ones part: 8.", "3. The hundredths part: 0.05."],
             tell="“One part for each column.”", ell="Frame: “8.75 = ___ + 0.7 + ___.”", tier2="Write 8.75 in a chart first.",
             watch="Writing 0.5 for the hundredths. Response: “The 5 is in the hundredths: 0.05.”", tools=[PW(8.75, [8, 0.7, 0.05])], reveals="Breaks apart into 3 parts with a missing ones part."),
        dict(intro="Check what Laith says.", point="3 ones, 0 tenths, 4 hundredths: 3.04, not 3.4.", steps=["1. Count each column.", "2. Tenths: 0. Write a 0.", "3. Write 3.04. Circle No."],
             tell="“Look for the empty column.”", ell="Frame: “Laith is not right because ___.”", tier2="Compare 3.04 and 3.4 on two charts.",
             watch="Agreeing with Laith. Response: “Which column has the 4 counters?”", tools=[PV("3.04")], reveals="Uses the placeholder zero and explains."),
    ],
    "exit": [
        dict(intro="Break apart 3.45.", point="3.45 = 3 + 0.4 + 0.05.", ell="Read aloud. Frame: “3.45 = ___ + ___ + ___.”", tier2="Allow a place value chart.",
             watch="Writing 3 + 4 + 5. Response: “What is each digit worth?”", reveals="Standard way to break apart to 2 decimal places.", tools=[PW(3.45, [3, 0.4, 0.05])]),
        dict(intro="Write the number.", point="3.04.", ell="Read the parts aloud.", tier2="Allow a place value chart and counters.",
             watch="Writing 3.4. Response: “0 tenths: put a 0 there.”", reveals="Uses the 0 placeholder correctly.", tools=[PV("3.04")]),
    ],
})

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, PVD, DG, NL, MON, PW  # noqa: E402


def num(x, extra=None):
    """support card: write a number from ones, tenths and hundredths counters."""
    w, _, f = x.partition(".")
    f = (f + "00")[:2]
    o, t, h = int(w), int(f[0]), int(f[1])
    return S([f"Put counters in an O t h chart: {o} ones, {t} tenths, {h} hundredths.", "Write the count under each column. An empty column gets 0.", f"Write the point after the ones: {x}."],
             ["Draw the chart with dots.", "Read: ones, point, tenths, hundredths."], "“Ones, point, tenths, hundredths.”", [PVD(x)], extra)


def pw(whole, parts, extra=None):
    return S([f"Build {whole} with counters in an O t h chart.", "Take each column out as its own part: " + " + ".join(parts) + "."],
             [f"Draw a part-whole model with {whole} at the top.", "Write one part for each column."], "“Each column is one part.”", [PW(whole, parts), PVD(whole)], extra)


done(L, warm=[
    wmul(6, 7),
    W("In this box we write 7 tenths as a decimal.", ["Tenths are the first place after the point.", "0 ones, 7 tenths.", "0.7."],
      "7 tenths is 0.7.", "Frame: “7 tenths is 0.___.”", "Shade 7 of 10 parts on a tenths strip.",
      "Writing 7.0 or 0.07. Response: “1 place after the point is tenths.”", [DG(7, grid=10)],
      S(["Fold a strip into 10 parts. Shade 7.", "7 tenths."], ["Draw an O t chart: 0, 7.", "Read: 0.7."], "“7 tenths is 0.7.”", [DG(7, grid=10)])),
    W("In this box we round 347 to the nearest 10.", ["347 is between 340 and 350.", "The ones digit is 7: 5 or more rounds up.", "350."],
      "Find the 2 tens on each side. Which is nearer?", "Frame: “347 is nearer ___.”", "Use a number line from 340 to 350.",
      "Writing 300 or 340. Response: “Nearest 10: look at the ones.”", [NL(340, 350, 1, labels="ends", marks=[347])],
      S(["Make a floor line from 340 to 350. Stand on 347.", "Walk to the nearer end: 350."], ["Draw the line. Mark the halfway 345.", "347 is past halfway: round up."], "“347 is nearer 350.”", [NL(340, 350, 1, labels="ends", marks=[345, 347])])),
    W("In this box we find the total of 50 dh, 25 dh and 10 dh.", ["Start with the biggest coin: 50.", "Count on: 75, 85.", "85 dh."],
      "Count on from the biggest coin.", "Frame: “The total is ___ dh.”", "Give play coins: 50, 25 and 10 dh.",
      "Writing 3 (counts the coins). Response: “Read the number on each coin.”", [MON([], [50, 25, 10])],
      S(["Lay the coins biggest first.", "Count on: 50, 75, 85."], ["Draw 3 circles: 50, 25, 10.", "Write the running total under each."], "“Count on from the biggest coin.”", [MON([], [50, 25, 10])])),
], sup={
    "prereq": [
        S(["Put a hundredth counter in each column of an O t h chart to test.", "The hundredths column is worth 0.01."], ["Draw the chart. Write 1, 0.1, 0.01 over the columns.", "The last column is 0.01."], "“Hundredths are the second place after the point.”", [PVD("0.01")]),
        S(["Shade 6 small squares on a hundred square.", "6 hundredths."], ["Write 0.06 in the chart.", "The 6 is in the hundredths."], "“The 6 is 6 hundredths.”", [PVD("0.06"), DG(6)]),
        S(["Shade 1 column of a hundred square.", "Count its small squares: 10."], ["Draw a tenth strip next to 10 small squares.", "Same size."], "“1 tenth is 10 hundredths.”", [DG(10)]),
    ],
    "ido": [num("2.35"), num("4.2", "0 hundredths: 4.20 = 4.2."), pw("0.65", ["0.6", "0.05"])],
    "wedo": [
        S(["Build 20.31 in a T O t h chart.", "The 3 is 3 tenth counters: 0.3."], ["Write 20.31 in the chart.", "The 3 is just after the point: tenths."], "“The 3 is in the tenths: 3 tenths.”", [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "20.31"}]),
        num("3.04", "0 tenths: write a 0 to hold the place."),
        pw("0.29", ["0.2", "0.09"]),
        pw("8.75", ["8", "0.7", "0.05"]),
    ],
    "youdo": [
        num("1.42"), num("0.53"),
        S(["Build 6.31 with counters.", "The 3 is 3 tenth counters: 0.3."], ["Write 6.31 in the chart.", "Circle the 3. Read its column: tenths."], "“3 tenths is 0.3.”", [PVD("6.31")]),
        num("2.04", "0 tenths: write a 0 to hold the place."),
        pw("0.37", ["0.3", "0.07"]), pw("0.81", ["0.8", "0.01"]), pw("8.75", ["8", "0.7", "0.05"]),
        num("3.04", "Laith forgot the 0 for the tenths. 3.4 has 4 tenths."),
    ],
    "exit": [pw("3.45", ["3", "0.4", "0.05"]), num("3.04", "0 tenths: write a 0 to hold the place.")],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "countingstick", "step": 7, "ask": [6]}, {"k": "multchart", "col": 7, "hit": [6, 7]}],
        [{"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}, {"k": "zoomline", "n": 347, "from": 340, "to": 350, "showHalf": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 347}],
        [{"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dh"}],
    ],
    "prereq": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}, {"k": "decimalgrid", "grid": 100, "shaded": 1}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.01, "show": "?", "answer": "0.01"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}, {"k": "decimalgrid", "shaded": 6}, {"k": "numberline", "from": 0.0, "to": 0.1, "decimals": 2, "labels": "ends", "marks": [{"at": 0.06, "show": "?", "answer": "0.06"}]}],
        [{"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.10"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.35"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.35, "show": "?", "answer": "2.35"}]}, {"k": "zoomline", "n": 2.35, "from": 2, "to": 3, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.2"}, {"k": "numberline", "from": 4, "to": 5, "decimals": 1, "labels": "ends", "marks": [{"at": 4.2, "show": "?", "answer": "4.2"}]}, {"k": "zoomline", "n": 4.2, "from": 4, "to": 5, "levels": 1}],
        [{"k": "partwhole", "whole": 0.65, "parts": [0.6, 0.05]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.65"}, {"k": "decimalgrid", "grid": 100, "shaded": 65}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "20.31"}, {"k": "numberline", "from": 20, "to": 21, "decimals": 1, "labels": "ends", "marks": [{"at": 20.31, "show": "?", "answer": "20.31"}]}, {"k": "zoomline", "n": 20.31, "from": 20, "to": 21, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.04, "show": "?", "answer": "3.04"}]}, {"k": "zoomline", "n": 3.04, "from": 3, "to": 4, "levels": 2}],
        [{"k": "partwhole", "whole": 0.29, "parts": [0.2, 0.09]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.29"}, {"k": "decimalgrid", "grid": 100, "shaded": 29}],
        [{"k": "partwhole", "whole": 8.75, "parts": [8, 0.7, 0.05]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "8.75"}, {"k": "numberline", "from": 8, "to": 9, "decimals": 1, "labels": "ends", "marks": [{"at": 8.75, "show": "?", "answer": "8.75"}]}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.42"}, {"k": "numberline", "from": 1, "to": 2, "decimals": 1, "labels": "ends", "marks": [{"at": 1.42, "show": "?", "answer": "1.42"}]}, {"k": "zoomline", "n": 1.42, "from": 1, "to": 2, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.53"}, {"k": "decimalgrid", "grid": 100, "shaded": 53}, {"k": "numberline", "from": 0.5, "to": 0.6, "decimals": 2, "labels": "ends", "marks": [{"at": 0.53, "show": "?", "answer": "0.53"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.31"}, {"k": "numberline", "from": 6, "to": 7, "decimals": 1, "labels": "ends", "marks": [{"at": 6.31, "show": "?", "answer": "6.31"}]}, {"k": "zoomline", "n": 6.31, "from": 6, "to": 7, "levels": 2}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.04"}, {"k": "numberline", "from": 2, "to": 3, "decimals": 1, "labels": "ends", "marks": [{"at": 2.04, "show": "?", "answer": "2.04"}]}, {"k": "zoomline", "n": 2.04, "from": 2, "to": 3, "levels": 2}],
        [{"k": "partwhole", "whole": 0.37, "parts": [0.3, 0.07]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.37"}, {"k": "decimalgrid", "grid": 100, "shaded": 37}],
        [{"k": "partwhole", "whole": 0.81, "parts": [0.8, 0.01]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.81"}, {"k": "decimalgrid", "grid": 100, "shaded": 81}],
        [{"k": "partwhole", "whole": 8.75, "parts": [8, 0.7, 0.05]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "8.75"}, {"k": "numberline", "from": 8, "to": 9, "decimals": 1, "labels": "ends", "marks": [{"at": 8.75, "show": "?", "answer": "8.75"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.04, "show": "?", "answer": "3.04"}]}, {"k": "zoomline", "n": 3.04, "from": 3, "to": 4, "levels": 2}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 3.45, "parts": [3, 0.4, 0.05]}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.45"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.45, "show": "?", "answer": "3.45"}]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "numberline", "from": 3, "to": 4, "decimals": 1, "labels": "ends", "marks": [{"at": 3.04, "show": "?", "answer": "3.04"}]}, {"k": "zoomline", "n": 3.04, "from": 3, "to": 4, "levels": 2}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 7, "showTotal": True}, {"k": "array", "rows": 6, "cols": 7, "showTotal": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "decimalgrid", "shaded": 7, "grid": 10}),
        ({"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}, {"k": "numberline", "from": 340, "to": 350, "step": 1, "labels": "ends", "marks": [347]}),
        ({"k": "coins", "bills": [], "coins": [50, 25, 10], "grade": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "ends", "jumps": [[0, 50, "+50"], [50, 75, "+25"], [75, 85, "+10"]], "label": "dh"}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.01"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.06"}),
        ({"k": "decimalgrid", "shaded": 10}, {"k": "numberline", "from": 0.1, "to": 0.2, "decimals": 2, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.10"}]}),
    ],
    "ido": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.35"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.35"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.2"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "4.2"}),
        ({"k": "partwhole", "whole": "0.65", "parts": ["0.6", "0.05"]}, {"k": "partwhole", "whole": 0.65, "parts": [0.6, 0.05]}),
    ],
    "wedo": [
        ({"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "20.31"}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": "20.31"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}),
        ({"k": "partwhole", "whole": "0.29", "parts": ["0.2", "0.09"]}, {"k": "partwhole", "whole": 0.29, "parts": [0.2, 0.09]}),
        ({"k": "partwhole", "whole": "8.75", "parts": ["8", "0.7", "0.05"]}, {"k": "partwhole", "whole": 8.75, "parts": [8, 0.7, 0.05]}),
    ],
    "youdo": [
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.42"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "1.42"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.53"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "0.53"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.31"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "6.31"}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.04"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "2.04"}),
        ({"k": "partwhole", "whole": "0.37", "parts": ["0.3", "0.07"]}, {"k": "partwhole", "whole": 0.37, "parts": [0.3, 0.07]}),
        ({"k": "partwhole", "whole": "0.81", "parts": ["0.8", "0.01"]}, {"k": "partwhole", "whole": 0.81, "parts": [0.8, 0.01]}),
        ({"k": "partwhole", "whole": "8.75", "parts": ["8", "0.7", "0.05"]}, {"k": "partwhole", "whole": 8.75, "parts": [8, 0.7, 0.05]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}),
    ],
    "exit": [
        ({"k": "partwhole", "whole": "3.45", "parts": ["3", "0.4", "0.05"]}, {"k": "partwhole", "whole": 3.45, "parts": [3, 0.4, 0.05]}),
        ({"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": "3.04"}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('youdo', 7)], 46, 150)
