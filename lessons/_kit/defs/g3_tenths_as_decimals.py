"""G3 · Tenths as decimals (support block, G3 W08).
Sources: WRM Y4 Spring Block 4 (Decimals A) Step 2 teaching slides and its Guide D teaching guide (Curriculum Hub;
site Grade 3 resources, block 8 step 2). Pictures are redrawn (defs/_yb24.py, defs/_yb08.py): a bar of 10 equal
parts (1 whole), a Ones | Tenths chart with 1 and 0.1 counters and the decimal point on the line, and a 0 to 1
number line in tenths. Tenths from 0 to 1 only: no hundredths. Fractions are always stacked."""
from lessons import _gd, coins_svg, SBOX
from defs._yb24 import bars, vstack, xeq, choices, fr, finish, calc, Wm, wq, W, nc, FBT
from defs._yb08 import dpv, dline

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
BAR = lambda k, big=True: bars([(k, 10)], unit=360, h=56, label=False, big=big)                 # 1 whole in 10 equal parts
CH = lambda d: W(dpv(0, d, 0, hund=False, cw=170, r=18))                                      # Ones | Tenths with 0.1 counters
NLT = lambda **k: dline(0, 1, 10, w=560, fs=26, **k)
DG = lambda n: {"k": "decimalgrid", "grid": 10, "shaded": n}
NL = lambda *marks: {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": list(marks)}
PV = lambda v: {"k": "pvchart", "cols": ["O", "t"], "digits": v}
FR = xeq([(None, None)], fs=34, write=True)

L = dict(
    id="G3_Tenths_as_decimals", warm_h=30, check_h=48,
    tools=["decimalgrid", "pvchart", "numberline", "fractionbar"],
    grade="Grade 3",
    title="Tenths as decimals",
    ican="I can write tenths as fractions and as decimals.",
    ccss="3.NF.A.1, 4.NF.C.6",
    wrm="WRM Year 4 · Spring Block 4 · Step 2",
    warm_domains=["Multiplication facts", "Addition", "Fractions", "Time"],
    prereq=[
        dict(q=f'Find the fraction shaded.<div class="vis">{BAR(3, big=False)}</div>' + FR, a="3/10", slide="3 of 10 equal parts are shaded. What fraction is shaded?"),
        dict(q='How many ones make 1 ten?' + fr("{S} ones"), a="10", slide="How many ones make 1 ten?"),
        dict(q=f'What fraction is each interval?<div class="vis">{nc(dline(0, 1, 10, w=420, fs=24))}</div>' + FR, a="1/10", slide="A line from 0 to 1 has 10 equal intervals. What fraction is each interval?"),
    ],
    intro=dict(
        vocab=[("tenth", "1 of 10 equal parts of 1 whole: 0.1"), ("decimal point", "it separates the ones from the tenths"),
               ("decimal", "a number with a decimal point, like 0.3")],
        svg=vstack(nc(bars([(3, 10)], unit=340, h=50, label=False)), xeq(["3 tenths", "=", (3, 10), "=", "0.3"], fs=32), gap=12),
        rule="1 tenth = 1/10 = 0.1. The digit after the decimal point shows the tenths. 10 tenths = 1 whole.",
        stem="___ tenths is ___/10 as a fraction and 0.___ as a decimal.",
    ),
    ido=[
        dict(prompt="1 part is shaded. Write it as a decimal.", svg=BAR(1), work=fr("1 tenth = 1/10 = {B}"), a="0.1",
             notes="SAY: 'The whole is split into 10 equal parts. 1 part is 1 tenth: 1/10.' 'One tenth has a second name: zero point one, 0.1.' Write 0.1. ASK: 'Is 0.1 more or less than 1 whole?' (Less.)"),
        dict(prompt="Write the shaded part 3 ways.", svg=BAR(8).replace('fill="white"', 'fill="white" data-cell="0"'),   # the white tenths are not answer boxes
              work=fr("{S} tenths") + FR + fr("0.{S}"), a="8 tenths, 8/10, 0.8",
             notes="THINK ALOUD: 'I count the shaded tenths: 8.' Write 8 tenths, 8/10 and 0.8. SAY: 'Same amount, three ways: words, fraction, decimal.' Students say it three ways."),
        dict(prompt="What number is the arrow pointing to?", svg=NLT(labels={0: "0", 10: "1"}, arrows=(3,)), work=fr("{B}"), a="0.3",
             notes="ASK: 'How many intervals from 0 to 1?' (10: tenths.) Count along: 0.1, 0.2, 0.3. SAY: 'The arrow is at 3 tenths: 0.3.' Not 3: the line only goes to 1."),
    ],
    wedo=[
        dict(prompt="Write the number as a decimal.", svg=CH(4), work=fr("{B}"), a="0.4",
             notes="Partner A counts the 0.1 counters: 0.1, 0.2, 0.3, 0.4. Partner B writes 0.4. Both say: 'Zero point four is equal to 4 tenths.' Point to the decimal point on the chart."),
        dict(prompt="Shade 6 tenths. Write the decimal.", svg=bars([(0, 10)], unit=360, h=56, label=False, write=True), work=fr("{B}"), a="0.6",
             notes="Partners shade 6 parts, then write 0.6. ASK: 'How many parts are not shaded?' (4 tenths: 0.4.)"),
        dict(prompt="Rashid says 10 tenths = 0.10. True or false?", svg=CH(10), work=TF, a="False. 10 tenths = 1 whole = 1",
             notes="ASK: 'Count the counters: 0.1 ... 1.0. 10 tenths fill the whole.' SAY: 'Exchange 10 tenths for 1 one. 10 tenths is 1, not 0.10.'"),
        dict(wide=True, prompt="Draw arrows to 0.7 and 0.2.", svg=W(NLT(labels={0: "0", 5: "0.5", 10: "1"})), work="", a="Arrows at the 7th mark and the 2nd mark after 0.",
             notes="ASK: 'Where is 0.5?' (Halfway.) 'Is 0.7 before or after 0.5?' (After: 2 more.) 'And 0.2?' (2 marks after 0.) Partners check each other's arrows."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the shaded part as a decimal.", svg=BAR(5), work=fr("{B}"), a="0.5"),
        dict(stars=1, prompt="Complete.", svg="", work=xeq([(2, 10), "=", "box"], fs=40, write=True) + xeq([(None, None), "=", "0.9"], fs=40, write=True), a="0.2 and 9/10"),
        dict(stars=1, wide=True, prompt="What number is the arrow pointing to?", svg=NLT(labels={0: "0", 10: "1"}, arrows=(6,)), work=fr("{B}"), a="0.6"),
        dict(stars=2, prompt="Write the number as a decimal and in words.", svg=CH(7), work=fr("{B}") + fr("{S} tenths"), a="0.7, 7 tenths"),
        dict(stars=2, prompt="Which is 3 tenths? Circle one.", svg="", work=choices(["3", "0.3", "30", "0.03"]), a="0.3"),
        dict(stars=2, prompt="Circle all the ways to show 5 tenths.", svg="", work=choices(["5/10", "0.5", "5", "50"]), a="5/10 and 0.5"),
        dict(stars=3, prompt="Complete the number line.", svg=NLT(labels={0: "0", 10: "1"}, boxes=(4, 9)), work="", a="0.4 and 0.9"),
        dict(stars=3, prompt="Order from smallest to greatest.", svg="", work='<p class="big">0.7 &nbsp; 0.2 &nbsp; 0.9 &nbsp; 0.4</p>' + fr("{S}, {S}, {S}, {S}"), a="0.2, 0.4, 0.7, 0.9"),
    ],
    exit=[
        dict(wide=True, prompt="Write 7 tenths as a fraction and as a decimal.", svg="", work=FR + fr("{B}"), a="7/10 and 0.7"),
        dict(wide=True, prompt="10 tenths: is it 0.10 or 1? Circle one.", svg="", work=choices(["0.10", "1"]), a="1 (10 tenths make 1 whole)"),
    ],
)

L["warm4"] = [
    calc("7 × 4 =", "28", "Multiplication facts", "fluency"),
    calc("2,346 + 1,528 =", "3,874", "Addition", "last week"),
    Wm("Circle the greater fraction." + choices(["4/7", "4/9"]), "4/7", "Which is greater, 4/7 or 4/9?", "Fractions", "last month"),
    Wm(wq("How many minutes are in half an hour?", None, "{B} minutes"), "30", "How many minutes are in half an hour?", "Time", "last term"),
]
L["student_intro"] = "In this lesson we will write tenths as fractions and as decimals. We see that 1 tenth can be written 2 ways: as a fraction and as 0.1."

# ---------- Guide D (Y4 Spr B4 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 4 · Step 2 · Tenths as decimals"
L["guide_url"] = "https://drive.google.com/file/d/1XkDGJyEWPOQBPgdjL2vzsXoJ3auyl3hk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A tenth can be written as a decimal, 1/10 = 0.1, and the same amount can be read 3 ways: “___ tenths is ___/10 as a fraction and 0.___ as a decimal.”</p>
<div class="dnm"><b>Do not miss:</b> the digit after the decimal point is the tenths. 10 tenths is 1 whole, not 0.10.</div>
<h4>Key model</h4><p>A bar of 10 equal parts, a Ones | Tenths chart with 0.1 counters, and a 0 to 1 number line in tenths.</p>
<h4>Avoid</h4><p>Hundredths and numbers past 1. Say “zero point three”, never “point thirty”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiplication facts (fluency), addition (last week), fractions (last month), time (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Tenths as a fraction: 3/10.</li><li>10 ones make 1 ten.</li><li>A 0 to 1 line in 10 intervals: each is 1/10.</li></ul>
<div class="dnm"><b>Gate:</b> if tenths as fractions are not secure, decimals have nothing to attach to. Show a 0.1 counter next to 1/10 and make 1 whole from ten of them.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 1 of 10 equal parts of 1 whole: 0.1</li><li><b>decimal point</b> = it separates the ones from the tenths</li><li><b>decimal</b> = a number with a decimal point, like 0.3</li></ul>
<h4>Teacher words</h4><ul><li>“One tenth as a fraction is 1/10; as a decimal it is 0.1.”</li><li>“The digit after the decimal point shows the tenths.”</li><li>“Ten tenths make 1 whole: is it 0.10 or 1?”</li></ul>
<h4>Routine</h4><p>See it (shade), say it 3 ways (tenths, fraction, decimal), write both 3/10 and 0.3.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>1/10 = 0.1 on a bar of 10.</li><li>8 tenths three ways: 8 tenths, 8/10, 0.8.</li><li>Read an arrow on a 0 to 1 line: 0.3.</li></ol>
<h4>Watch for</h4><ul><li><b>Reading 0.3 as “three”:</b> “Zero point three: 3 tenths, less than 1.”</li><li><b>“Arrow at 3 is 3”:</b> “The line goes 0 to 1, so it is 0.3.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A counts in tenths (0.1, 0.2 ...), partner B writes; both say the number 3 ways.</p>
<h4>Watch for</h4><ul><li><b>Rashid's 0.10:</b> “Exchange ten 0.1s for 1 one. It is 1.”</li><li><b>“7 tenths = 7 tens”:</b> stress the -ths: “Tens are big. Tenths are parts of 1.”</li></ul>
<h4>If stuck</h4><p>Count aloud along the number line 0.1, 0.2, 0.3, pointing, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. 0.1 counters and a 0 to 1 line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: 1/10 = 0.1, shade and write both. Leave the number line and ordering (★★★) until fraction to decimal is automatic.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7/10 and 0.7. Shows: fraction and decimal for the same amount.</li><li>1. Shows: 10 tenths is 1 whole, not 0.10.</li></ul>
<h4>Show call</h4><p>Show a bar of 10 with 6 shaded. “Say it 3 ways: tenths, fraction, decimal.” (6 tenths, 6/10, 0.6.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Zero point ___ is equal to ___ tenths.” “1/10 = 0.1.”</p><h4>Support</h4><p>0.1 counters, a Ones | Tenths chart, a 0 to 1 number line.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier, 3 and 4 harder.",
    ell="Read each box aloud once. Point to the key word.", tier2="Multiplication chart, a place value chart, fraction strips, a clock.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tenth, decimal point, decimal.",
    point="The place after the ones is worth 1 tenth of a one, so 3 in that place is 3 tenths: 0.3 and 3/10 are the same amount.",
    ell="Point to the decimal point and say “decimal point”. Say “zero point three” and “3 tenths”; students echo both.",
    student="“Zero point three is equal to 3 tenths.” Choral, partner, alone.",
    tier2="A bar of 10 on the table: shade, then write the fraction and the decimal under it.")

for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name the shaded tenths.", steps=["Count all the parts: 10.", "Count the shaded parts: 3.", "Write 3 over 10."], tools=[DG(3), FBT(10, 3)],
        point="10 equal parts of 1 whole are tenths.", ell="Frame: “3 out of 10 equal parts are shaded.”", tier2="Touch and count each part.",
        watch="Writing 3 over 7. Response: “Count all the parts.”", stuck="Gate: if tenths as fractions are not secure, review them before the lesson."),
    _gd(intro="In this problem 10 ones make a ten.", steps=["Count 10 ones.", "They make 1 ten.", "Write 10."], tools=[PV(10)],
        point="10 of one place make 1 of the next place; today 10 tenths make 1 one.", ell="Frame: “10 ones make 1 ten.”", tier2="10 cubes and a ten rod.",
        watch="Writing 1. Response: “How many ones?”"),
    _gd(intro="In this problem we name each interval.", steps=["Count the intervals from 0 to 1: 10.", "Each one is 1 tenth.", "Write 1 over 10."], tools=[NL()],
        point="A 0 to 1 line in 10 equal steps counts in tenths.", ell="Frame: “Each interval is 1/10.”", tier2="Hop along the line with a finger.",
        watch="Writing 1 over 9 (counts the marks). Response: “Count the spaces.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we write 1 tenth as a decimal.", steps=["1 of 10 parts: 1 tenth.", "As a fraction: 1 over 10.", "As a decimal: 0.1.", "Say: zero point one."], tools=[DG(1), PV(0.1)],
        point="0.1 means 0 ones and 1 tenth: the digit after the decimal point is the tenths.", say="“One tenth as a fraction is 1/10. As a decimal it is 0.1.”",
        student="“One tenth is 1/10, which is 0.1.”", ell="Point to the decimal point; say “decimal point”.", tier2="A 0.1 counter with 1/10 written on the back.",
        watch="Writing 1.0 or 0.10. Response: “0 ones, 1 tenth: 0.1.”"),
    _gd(intro="In this problem we write 8 tenths 3 ways.", steps=["Count the shaded parts: 8.", "Write 8 tenths.", "Write 8 over 10.", "Write 0.8."], tools=[DG(8)],
        point="One amount, three names: the decimal is just another way to write 8/10.", say="“Say it 3 ways.”",
        student="“8 tenths is 8/10 and 0.8.”", ell="Choral: words, fraction, decimal.", tier2="Write the 3 ways in a 3-box frame.",
        watch="Writing 0.08. Response: “How many tenths? Write that digit right after the point.”"),
    _gd(intro="In this problem we read an arrow on a 0 to 1 line.", steps=["10 intervals: tenths.", "Count 0.1, 0.2, 0.3.", "Write 0.3."], tools=[NL("0.3")],
        point="The line goes from 0 to 1, so each step is 0.1 and the arrow is at 0.3, not 3.", say="“The line goes 0 to 1.”",
        student="“The arrow points to 0.3.”", ell="Frame: “The arrow points to ___.”", tier2="Hop and count aloud.",
        watch="Writing 3. Response: “Is it more than 1? The line stops at 1.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read 0.1 counters.", steps=["Count the counters: 0.1, 0.2, 0.3, 0.4.", "4 tenths.", "Write 0.4."], tools=[PV(0.4)],
        point="4 counters in the tenths place: 4 tenths, 0.4.", student="“Zero point four is equal to 4 tenths.”",
        ell="Partners say it together, then alone.", tier2="Real 0.1 counters on a chart.", watch="Writing 4. Response: “Which column are the counters in?”"),
    _gd(intro="In this problem we shade 6 tenths.", steps=["Shade 6 of the 10 parts.", "6 tenths.", "Write 0.6."], tools=[DG(6)],
        point="Shading shows the amount; the decimal names it.", student="“6 tenths is 0.6.”",
        ell="Frame: “I shaded ___ tenths. That is 0.___.”", tier2="Fold a strip into 10.", watch="Shading 6 then writing 6. Response: “Is 6 parts of 1 bar more than 1?”"),
    _gd(intro="In this problem we check Rashid's idea.", steps=["Count 10 tenths.", "They fill 1 whole.", "10 tenths = 1: circle False."], tools=[PV(1.0), DG(10)],
        point="10 tenths are exchanged for 1 one, so 10 tenths is 1, not 0.10.", student="“False. 10 tenths is 1 whole.”",
        ell="Pre-teach “true” and “false” with a thumbs up and down.", tier2="10 counters: swap them for a 1 counter.",
        watch="Agreeing with Rashid. Response: “Is 10 tenths the whole bar?”"),
    _gd(intro="In this problem we place 2 decimals.", steps=["0.5 is halfway.", "0.7: 2 marks after 0.5.", "0.2: 2 marks after 0.", "Draw the arrows."], tools=[NL("0.7", "0.2")],
        point="Use 0.5 as a landmark: count on or back from halfway.", student="“0.7 is 2 tenths after 0.5.”",
        ell="Frame: “0.7 is after 0.5.”", tier2="Count from 0 with a finger.", watch="Arrow at 7 marks from 1. Response: “Start at 0.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 5 tenths are shaded.", tools=[DG(5)], point="5 of 10 parts: 0.5.",
        steps="1. Count the shaded parts: 5. 2. 5 tenths. 3. Write 0.5.", tell="“Write 0, the decimal point, then the tenths.”",
        ell="Frame: “5 tenths is 0.5.”", tier2="Touch and count each part.", watch="Writing 5. Response: “Is it more than 1 whole?”"),
    _gd(intro="In this problem we change fractions and decimals.", tools=[DG(2), DG(9)], point="The tenths digit and the numerator are the same.",
        steps="1. 2/10: 2 tenths: 0.2. 2. 0.9: 9 tenths: 9 over 10.", tell="“The numerator is the digit after the point.”",
        ell="Frame: “___/10 = 0.___.”", tier2="A bar of 10 to shade.", watch="Writing 9 over 1. Response: “0.9 is 9 tenths. What is the denominator?”"),
    _gd(intro="In this problem we read an arrow.", tools=[NL("0.6")], point="Count the tenths from 0.",
        steps="1. 10 intervals: tenths. 2. Count to the arrow: 6. 3. Write 0.6.", tell="“The line goes from 0 to 1.”",
        ell="Frame: “The arrow points to ___.”", tier2="Hop and count aloud.", watch="Writing 6. Response: “The line stops at 1.”"),
    _gd(intro="In this problem we read counters 2 ways.", tools=[PV(0.7)], point="7 counters in the tenths: 0.7, 7 tenths.",
        steps="1. Count the 0.1 counters: 7. 2. Write 0.7. 3. Write 7 tenths.", tell="“Tenths, not tens.”",
        ell="Stress the -ths: “tenths”.", tier2="Real counters on a chart.", watch="Writing 7 tens. Response: “Tens are big. Tenths are parts of 1.”"),
    _gd(intro="In this problem we choose 3 tenths.", tools=[PV(0.3)], point="3 tenths: 0 ones and 3 in the tenths place.",
        steps="1. 3 tenths is less than 1. 2. 0 ones, then the point, then 3. 3. Circle 0.3.", tell="“Read each choice aloud.”",
        ell="Frame: “3 tenths is 0.3.”", tier2="A chart: put 3 counters in tenths.", watch="Circling 0.03. Response: “How many places after the point?”"),
    _gd(intro="In this problem we circle all the ways to show 5 tenths.", tools=[DG(5)], point="5/10 and 0.5 are both 5 tenths.",
        steps="1. Read each choice. 2. Is it 5 tenths? 3. Circle 5/10 and 0.5. 4. Check all 4.", tell="“Circle ALL the right ones. There is more than one.”",
        ell="Frame: “___ is 5 tenths.”", tier2="A bar with 5 shaded beside the choices.", watch="Circling 5. Response: “Is 5 more than 1 whole?”"),
    _gd(intro="In this problem we fill in a number line.", tools=[NL()], point="Count in tenths from 0.",
        steps="1. Count the intervals: 10. 2. First box: 4 marks after 0: 0.4. 3. Second box: 0.9.", tell="“Count from 0, one tenth each hop.”",
        ell="Frame: “4 hops is 0.4.”", tier2="Hop with a finger.", watch="Writing 4 and 9. Response: “The line goes to 1.”", reveals="Places tenths on a line. Skip if overloaded."),
    _gd(intro="In this problem we order 4 decimals.", tools=[NL("0.7", "0.2", "0.9", "0.4")], point="All tenths: order the tenths digits.",
        steps="1. Look at the tenths: 7, 2, 9, 4. 2. Smallest first: 0.2. 3. Then 0.4, 0.7, 0.9.", tell="“Smallest first.”",
        ell="Frame: “The smallest is ___.”", tier2="Place them on a number line first.", watch="Writing 0.9 first. Response: “Smallest first.”", reveals="Compares tenths. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we write 7 tenths 2 ways.", steps=["Fraction: 7 over 10.", "Decimal: 0.7."], tools=[DG(7)],
        point="Fraction and decimal for the same amount.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="7 over 1 or 0.07. Note it for tomorrow.", reveals="Converts tenths both ways."),
    _gd(intro="In this problem we decide what 10 tenths is.", steps=["10 tenths fill 1 whole.", "Circle 1."], tools=[DG(10)],
        point="10 tenths = 1.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Circling 0.10. Note who for tomorrow.", reveals="Knows 10 tenths make 1 whole."),
]): p["guide"] = g
finish(L)

# ---------- 27 Nov gap fix: warm-up box notes, a support card on every problem (defs/_g3gap.py)
from defs._g3gap import done, S, W, wmul, wadd, PV, DG, NL, FB, CLK  # noqa: E402

OT = lambda x: PV(str(x), ["O", "t"])
NL1 = lambda *m: NL(0, 1, 0.1, decimals=1, labels="ends", marks=list(m))


def td(n, extra=None):
    """support card: n tenths as a decimal."""
    return S([f"Fold a strip into 10 equal parts. Shade {n}.", f"Each part is 1 tenth: {n} tenth{'s' if n != 1 else ''}.", f"Write 0 ones, then the point, then {n}: 0.{n}."],
             [f"Draw an O t chart. Write 0 in the ones and {n} in the tenths.", f"Read: 0.{n}."], f"“{n} tenth{'s' if n != 1 else ''} is 0.{n}.”", [DG(n, grid=10), OT(f"0.{n}")], extra)


def arrow(n):
    return S(["Make a floor line from 0 to 1 with 10 equal steps.", f"Start at 0. Count the steps to the arrow: {n}.", f"{n} tenths: 0.{n}."],
             ["Draw the line. Write 0.1, 0.2 … under each mark.", f"The arrow is {n} jumps from 0: 0.{n}."], "“Count the jumps from 0.”", [NL1(round(n / 10, 1))])


done(L, warm=[
    wmul(7, 4),
    wadd(2346, 1528),
    W("In this box we compare 4 sevenths and 4 ninths.", ["Both have 4 parts.", "Sevenths are bigger parts than ninths.", "4 sevenths is greater."],
      "Same numerator: fewer parts in the whole means bigger parts.", "Frame: “4 sevenths is greater than 4 ninths.”", "Fold 2 strips: 7 parts and 9 parts. Shade 4 of each.",
      "Circling 4 ninths because 9 is bigger. Response: “More parts means smaller parts.”", [FB(7, 4), FB(9, 4)],
      S(["Fold one strip into 7 parts and one into 9. Shade 4 of each.", "Lay them side by side."], ["Draw 2 bars the same length: 7 parts and 9 parts.", "Shade 4 of each. Which is longer?"], "“Sevenths are bigger than ninths.”", [FB(7, 4), FB(9, 4)])),
    W("In this box we find the minutes in half an hour.", ["1 hour is 60 minutes.", "Half of 60 is 30.", "30 minutes."],
      "Half an hour: the minute hand goes halfway round.", "Frame: “Half an hour is ___ minutes.”", "Move the minute hand of a real clock from 12 to 6.",
      "Writing 50 or 12. Response: “Count in 5s from 12 to 6.”", [CLK("3:00", "3:30")],
      S(["Move the minute hand from 12 to 6, counting in 5s: 30."], ["Draw a clock. Shade half of it.", "Count in 5s on the shaded half: 30."], "“Half an hour is 30 minutes.”", [CLK("3:00", "3:30")])),
], sup={
    "prereq": [
        S(["Fold a strip into 10 equal parts. Shade 3.", "3 out of 10 parts: 3/10."], ["Draw the bar. Shade 3.", "Write 3 on top, 10 under."], "“3 out of 10 equal parts.”", [FB(10, 3)]),
        S(["Count 10 cubes. Snap them into a ten rod.", "10 ones make 1 ten."], ["Draw 10 dots. Ring them: 1 ten.", "10 ones = 1 ten."], "“10 ones make 1 ten.”", [PV(10, ["T", "O"])]),
        S(["Make a floor line from 0 to 1 with 10 equal steps.", "Each step is 1 tenth."], ["Draw the line in 10 jumps.", "Write 1/10 over one jump."], "“10 equal intervals: each is 1 tenth.”", [NL1()]),
    ],
    "ido": [td(1), td(8, "8 tenths = 8/10 = 0.8: 3 ways to write the same amount."), arrow(3)],
    "wedo": [
        td(4), td(6),
        S(["Fold a strip into 10 parts. Shade all 10.", "10 tenths fill the whole strip: 1 whole, not 0.10."], ["Draw an O t chart. 10 tenths: exchange for 1 one.", "Write 1 in the ones, 0 in the tenths: 1."], "“10 tenths make 1 whole.”", [DG(10, grid=10), OT(1)]),
        S(["Make a floor line from 0 to 1 in tenths.", "Count 7 steps from 0 and put a counter. Count 2 steps and put another."], ["Draw the line. Draw an arrow at the 7th mark and the 2nd mark.", "Label 0.7 and 0.2."], "“Count the jumps from 0.”", [NL1(0.7, 0.2)]),
    ],
    "youdo": [
        td(5),
        S(["Shade 2 parts of a tenths strip: 0.2.", "Shade 9 parts of another: 9/10."], ["Draw both strips.", "Write each as a decimal and a fraction."], "“2 tenths is 0.2. 9 tenths is 9/10.”", [DG(2, grid=10), DG(9, grid=10)]),
        arrow(6),
        td(7, "In words: 7 tenths."),
        td(3),
        S(["Shade 5 parts of a tenths strip.", "Match it to each card: 5/10 and 0.5 show the same."], ["Draw the strip. Write 5/10 and 0.5 under it.", "0.05 is 5 hundredths: different."], "“5 tenths is 5/10 and 0.5.”", [DG(5, grid=10)]),
        S(["Make a floor line from 0 to 1 in tenths.", "Count the steps to each empty box: 4 and 9."], ["Draw the line. Write 0.1, 0.2 … under each mark.", "Fill the boxes."], "“Count in tenths.”", [NL1(0.4, 0.9)]),
        S(["Write each number on a card. Put each one on a floor line in tenths.", "Read them from left to right: 0.2, 0.4, 0.7, 0.9."], ["Draw the line. Mark each number.", "Left to right is smallest to greatest."], "“Further right is greater.”", [NL1(0.7, 0.2, 0.9, 0.4)]),
    ],
    "exit": [
        td(7, "7 tenths = 7/10 = 0.7."),
        S(["Fold a strip into 10 parts. Shade all 10.", "10 tenths fill the strip: 1 whole."], ["Draw an O t chart. Exchange 10 tenths for 1 one.", "Write 1."], "“10 tenths make 1 whole.”", [DG(10, grid=10)]),
    ],
})

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [7]}, {"k": "multchart", "col": 4, "hit": [7, 4]}],
        [{"k": "base10", "a": 2346, "b": 1528, "op": "+", "cols": ["Th", "H", "T", "O"]}, {"k": "column", "op": "+", "a": 2346, "b": 1528, "mode": "steps"}, {"k": "pvchart", "digits": 3874}],
        [{"k": "fractionbar", "den": 7, "shaded": 4}, {"k": "fractionstrips", "dens": [1, 7, 9], "shade": {"7": 4, "9": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 7, "labels": "ends", "marks": [{"at": "4/7", "show": "?"}]}],
        [{"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "timeline", "start": "3:00", "end": "3:30", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 0, "show": "?", "answer": 0}], "label": "Minutes past the hour"}],
    ],
    "prereq": [
        [{"k": "decimalgrid", "grid": 10, "shaded": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.3"}]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 10}, {"k": "arrowcards", "n": 10, "split": True}, {"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends"}, {"k": "fractionbar", "den": 10, "shaded": 1, "labelParts": True}, {"k": "decimalgrid", "grid": 10, "shaded": 1}],
    ],
    "ido": [
        [{"k": "decimalgrid", "grid": 10, "shaded": 1}, {"k": "fractionbar", "den": 10, "shaded": 1, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.1, "show": "?", "answer": "0.1"}]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 8}, {"k": "fractionbar", "den": 10, "shaded": 8, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.8, "show": "?", "answer": "0.8"}]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.3"]}, {"k": "zoomline", "n": 0.3, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 3}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 0.4}, {"k": "decimalgrid", "shaded": 4, "grid": 10}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.4, "show": "?", "answer": "0.4"}]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 6}, {"k": "fractionbar", "den": 10, "shaded": 6, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.6, "show": "?", "answer": "0.6"}]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 1.0}, {"k": "decimalgrid", "grid": 10, "shaded": 10}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 1.0, "show": "?", "answer": "1.0"}]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2"]}, {"k": "zoomline", "n": 0.7, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 7}],
    ],
    "youdo": [
        [{"k": "decimalgrid", "grid": 10, "shaded": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.5"}]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 2}, {"k": "fractionbar", "den": 10, "shaded": 2, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.2, "show": "?", "answer": "0.2"}]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.6"]}, {"k": "zoomline", "n": 0.6, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 6}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}, {"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 0.3}, {"k": "decimalgrid", "shaded": 3, "grid": 10}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.3, "show": "?", "answer": "0.3"}]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 5}, {"k": "fractionbar", "den": 10, "shaded": 5, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.5, "show": "?", "answer": "0.5"}]}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": []}, {"k": "zoomline", "n": 0.4, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 4}],
        [{"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2", "0.9", "0.4"]}, {"k": "zoomline", "n": 0.7, "from": 0, "to": 1, "levels": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 7}],
    ],
    "exit": [
        [{"k": "decimalgrid", "grid": 10, "shaded": 7}, {"k": "fractionbar", "den": 10, "shaded": 7, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 0.7, "show": "?", "answer": "0.7"}]}],
        [{"k": "decimalgrid", "grid": 10, "shaded": 10}, {"k": "fractionbar", "den": 10, "shaded": 10, "labelParts": True}, {"k": "numberline", "from": 0, "to": 1, "decimals": 1, "labels": "ends", "marks": [{"at": 1.0, "show": "?", "answer": "1"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}),
        ({"k": "base10", "a": 2346, "b": 1528, "op": "+", "cols": ["Th", "H", "T", "O"]}, {"k": "pvchart", "digits": 3874}),
        ({"k": "paperfold", "shape": "strip", "parts": 7, "shade": 4}, {"k": "fractionbar", "den": 7, "shaded": 4}),
        ({"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "clock", "time": "3:00", "to": "3:30"}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 3}, {"k": "fractionbar", "den": 10, "shaded": 3}),
        ({"k": "base10", "a": 10, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["O", "t"], "digits": 10}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": []}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": []}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 1}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.1}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 8}, {"k": "pvchart", "digits": "0.8", "cols": ["O", "t"]}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.3"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.3"]}),
    ],
    "wedo": [
        ({"k": "decimalgrid", "shaded": 4, "grid": 10}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.4}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 6}, {"k": "pvchart", "digits": "0.6", "cols": ["O", "t"]}),
        ({"k": "decimalgrid", "shaded": 10, "grid": 10}, {"k": "pvchart", "cols": ["O", "t"], "digits": 1.0}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2"]}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "pvchart", "digits": "0.5", "cols": ["O", "t"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 2}, {"k": "decimalgrid", "grid": 10, "shaded": 2}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.6"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.6"]}),
        ({"k": "decimalgrid", "shaded": 7, "grid": 10}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.7}),
        ({"k": "decimalgrid", "shaded": 3, "grid": 10}, {"k": "pvchart", "cols": ["O", "t"], "digits": 0.3}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 5}, {"k": "decimalgrid", "grid": 10, "shaded": 5}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": []}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": []}),
        ({"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2", "0.9", "0.4"]}, {"k": "numberline", "from": 0, "to": 1, "step": 0.1, "decimals": 1, "labels": "ends", "marks": ["0.7", "0.2", "0.9", "0.4"]}),
    ],
    "exit": [
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 7}, {"k": "pvchart", "digits": "0.7", "cols": ["O", "t"]}),
        ({"k": "paperfold", "shape": "strip", "parts": 10, "shade": 10}, {"k": "decimalgrid", "grid": 10, "shaded": 10}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 2), ('ido', 2)], 40, 170)

# the question gives the words "7 tenths", so the answer keeps the fraction (finish() writes answers in words)
L["exit"][0]["a"] = "7/10 and 0.7"
