"""G3 · Number line to 1,000.
Sources: WRM Y4 Autumn Block 1 Step 3 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn large, with clearly spaced marks and
write-in boxes, for SPED/ELL (defs/_g3_place_value.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._yb04 import gd as _gd, upgrade, W, vis, fr, big, fit, eq  # noqa: E402  (24 Nov design: intro, steps and tools added below)
from defs._g3_place_value import nline

# the lesson routine as a sentence frame
DIV = f'<p class="frame">{BOX} ÷ {BOX} = {BOX} each</p>'
STEPS = (f'<p class="frame">The difference is {BOX}. There are {BOX} intervals.</p>'
         f'<p class="frame">{BOX} ÷ {BOX} = {BOX} each</p>')

L = dict(
    id="G3_Number_line_to_1000", warm_h=30, check_h=48,
    tools=["numberline", "pv100", "pv10", "flat", "pvchart"],
    grade="Grade 3",
    title="Number line to 1,000",
    ican="I can find the value of each interval and read numbers on a number line to 1,000.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 3",
    prereq=[
        dict(q=f'100 less than 700?{big(BOX)}', a="600", slide="100 less than 700 = ___"),
        dict(q=f'<p class="big">1,000 ÷ 10 =</p>{big(BOX)}', a="100", slide="1,000 ÷ 10 = ___"),
        dict(q=f'Find each gap.{vis(nline(0, 100, 5, W=220, fs=30))}{big(BOX)}', a="20", slide="0 to 100 in 5 equal intervals. Each interval = ___"),
    ],
    intro=dict(
        vocab=[("interval", "the gap between two marks"), ("difference", "end − start"), ("midpoint", "halfway between two marks")],
        svg=nline(0, 1000, 10, labels="all", hl=0),
        rule="Find the difference. Count the intervals (the gaps, not the marks). Divide. Then count on.",
        stem="The difference is ___. There are ___ intervals. ___ ÷ ___ = ___ each.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the number line.", svg=nline(0, 1000, 10, labels=[0, 1000], boxes=[100 * i for i in range(1, 10)]),
             work=DIV, a="1,000 · 10 intervals · 1,000 ÷ 10 = 100 each: 100, 200, 300, 400, 500, 600, 700, 800, 900",
             notes="SAY: 'The start is 0. The end is 1,000. The difference is 1,000.' Point to each GAP and count: 1, 2 … 10. SAY: 'There are 10 intervals. 1,000 ÷ 10 = 100. Each interval is worth 100.' Count on and write 100, 200 … 900."),
        dict(prompt="Write the numbers the arrows point to.", svg=nline(0, 1000, 10, labels=[0, 500, 1000], arrows=[(300, None), (700, None)], jumps=300, W=420),
             work=f'<p class="frame">Each interval is {BOX}</p>', a="300 and 700 (each interval is 100)",
             notes="ASK: 'What is each interval worth?' (100). Jump with your finger from 0: 100, 200, 300. Write 300. For 700: start at 500 (it is labeled) and count on 600, 700. SAY: 'Find the step first. Then count on.'"),
        dict(wide=True, prompt="Find the midpoints. Write the numbers the arrows point to.", svg=nline(0, 1000, 10, labels=[0, 500, 1000], arrows=[(350, None), (550, None)], W=600),
             work=f'<p class="frame">{BOX} and {BOX}</p>',
             a="350 (between 300 and 400) and 550 (between 500 and 600)",
             notes="SAY: 'Halfway between 0 and 1,000 is 500. Count on in 100s to label the marks.' POINT: 'The first arrow is between 300 and 400. Halfway is 350.' Then 'between 500 and 600, so 550.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Complete the number line.", svg=nline(300, 400, 10, labels=[300, 400], boxes=[300 + 10 * i for i in range(1, 10)]),
             work=DIV, a="100 · 10 intervals · 100 ÷ 10 = 10 each: 310, 320 … 390",
             notes="ASK: 'What is the difference between 300 and 400?' (100). 'How many intervals?' Count the gaps together. 'So each interval is…?' (10). Partners count on in 10s and fill the boxes."),
        dict(wide=True, prompt="Write the numbers the arrows point to.", svg=nline(0, 500, 10, labels=[0, 500], arrows=[(150, None), (350, None), (450, None)]),
             work=DIV, a="150, 350, 450 (500 ÷ 10 = 50 each)",
             notes="Dawood says number lines always go up in 10s, 20s or 100s. ASK: 'Is that true here?' Find the step: 500 ÷ 10 = 50. Count on in 50s together: 50, 100, 150."),
        dict(prompt="Draw an arrow to 250 and to 650.", svg=nline(0, 1000, 10, labels=[0, 500, 1000], W=400),
             work="", a="250: halfway between 200 and 300 · 650: halfway between 600 and 700",
             notes="SAY: 'Each interval is 100.' Count on to 200. ASK: 'Is 250 on a mark? No. It is halfway: the midpoint of 200 and 300.' Students draw the arrow, then show a partner. Same for 650."),
        dict(prompt="Find the midpoint.", svg=nline(500, 600, 2, labels=[500, 600], arrows=[(550, None)], W=360),
             work=f'<p class="frame">100 ÷ 2 = {BOX}</p><p class="frame">The midpoint is {BOX}</p>', a="550",
             notes="ASK: 'What is the difference?' (100). 'Half of 100?' (50). 'So the midpoint is 500 + 50.' Cold call the stem: 'The midpoint is 550.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number line.", svg=nline(0, 500, 5, labels=[0, 100, 400, 500], boxes=[200, 300], W=380),
             work="", a="200 · 300"),
        dict(stars=1, prompt="Write the numbers the arrows point to.", svg=nline(0, 500, 5, labels=[0, 500], arrows=[(200, None), (400, None)], W=380),
             work="", a="200 · 400 (each interval is 100)"),
        dict(stars=1, prompt="Write the numbers the arrows point to.", svg=nline(500, 1000, 5, labels=[500, 1000], arrows=[(600, None), (900, None)], W=380),
             work="", a="600 · 900 (each interval is 100)"),
        dict(stars=2, prompt="Each interval is 250. Find B.", svg=nline(0, 1000, 4, labels=[0, 500, 1000], arrows=[(250, "B")], W=380),
             work=f'<p class="frame">B = {BOX}</p>', a="B = 250 (the midpoint of 0 and 500)"),
        dict(stars=2, prompt="Khadija says each interval is 10. Is Khadija correct?", svg=nline(0, 200, 10, labels=[0, 200], W=380),
             work=yes_no() + f'<p class="frame">200 ÷ 10 = {BOX}</p>', a="No. 200 ÷ 10 = 20, so each interval is 20."),
        dict(stars=2, prompt="Write the numbers the arrows point to.", svg=nline(400, 500, 10, labels=[400, 500], arrows=[(420, None), (450, None), (480, None)], W=420),
             work=DIV, a="420 · 450 · 480 (100 ÷ 10 = 10 each)"),
        dict(stars=3, prompt="Estimate the numbers the arrows point to.", svg=nline(0, 1000, 2, labels=[0, 500, 1000], arrows=[(250, None), (900, None)], W=380),
             work="", a="about 250 · about 900"),
        dict(stars=3, prompt="The apples weigh 300 g. Draw an arrow to 300 g.", svg=nline(0, 1000, 10, labels=[0, 1000], unit="g", W=400),
             work=f'<p class="frame">Each interval is {BOX} g</p>', a="Arrow on the 3rd mark after 0 g. Each interval is 100 g."),
    ],
    exit=[
        dict(prompt="Write the number at the arrow.", svg=nline(0, 1000, 10, labels=[0, 1000], arrows=[(800, None)], W=300),
             work="", a="800 (each interval is 100)"),
        dict(prompt="Find the midpoint of 800 and 900.",
             work=fr(f"The midpoint is {BOX}"), a="850 (900 − 800 = 100, 100 ÷ 2 = 50, 800 + 50 = 850)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 3 · Number line to 1,000"
L["guide_url"] = "https://drive.google.com/file/d/1QmakgJmJz_-cZFeuSm-mB9XRLTN1xBic/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The value of each step on a number line is the whole divided by the number of intervals: “The difference is ___. There are ___ intervals. ___ ÷ ___ = ___ each.”</p>
<div class="dnm"><b>Do not miss:</b> count the intervals (gaps), not the marks. 0 to 1,000 has 11 marks but 10 intervals. A midpoint is half of one interval.</div>
<h4>Key model</h4><p>A big number line: find the whole, count the gaps, divide, then count on or halve.</p>
<h4>Avoid</h4><p>Rounding and comparing numbers. They are later steps. Never read an arrow before finding the interval value.</p>""",
    "Warm-up": "",  # set by upgrade() below
    "Check": """<h4>Prerequisite check</h4><ul><li>100 less than 700: 600.</li><li>Divide to share equally: 1,000 ÷ 10 = 100.</li><li>Each interval: 0 to 100 in 5 gaps is 20.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot divide the whole by the number of intervals, every later step stalls: the whole method is a division. Secure 1,000 ÷ 10 = 100 and a bar model 100 ÷ 5 = 20 first, then return to the number line. Run the instructional assistant pre-teach (0 to 100 line, count gaps, halve for midpoints).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>difference</b> = end − start</li><li><b>midpoint</b> = halfway</li></ul>
<h4>Teacher words</h4><ul><li>“What is the difference between the start and the end?”</li><li>“How many intervals? Count the gaps.”</li><li>“Whole ÷ intervals: what is each step worth?”</li><li>“Halfway between these two: what is the midpoint?”</li></ul>
<h4>Routine</h4><p>Find the whole, count the gaps, divide, count on or halve. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Find the whole: end − start.</li><li>Count the intervals (gaps, not marks).</li><li>Divide: whole ÷ intervals = interval value.</li><li>Count on from the start to reach the arrow.</li><li>For a point between marks, halve the interval (midpoint).</li></ol>
<h4>Watch for</h4><ul><li><b>Counting 11 marks:</b> point to each gap. “Count the jumps, not the tick marks.”</li><li><b>Midpoint = a whole interval:</b> “Half of one interval: 100 ÷ 2 = 50.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each gap and counts; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>“Lines always go up in 10s, 20s or 100s”:</b> “Count the gaps and divide. Here it is 50s.”</li><li><b>Assuming each step is 100:</b> always do end − start, then ÷ intervals first.</li></ul>
<h4>If stuck</h4><p>Start on a 0 to 100 line with 10 gaps (each is 10), then scale up to 1,000.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a big labeled 0 to 1,000 line on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: find the whole, count intervals, divide, count on. Leave the ★★★ estimating and the measuring scale until reading a marked line is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0 to 1,000 line, 10 intervals: 100 each, the arrow is at 800. Shows: interval value and count on.</li><li>Midpoint of 800 and 900: 850. Shows: midpoint by halving an interval.</li></ul>
<h4>Show call</h4><p>Show a 0 to 600 line with 4 intervals. “Do you agree with Dawood that number lines always go up in 10s, 20s or 100s? How do you know?” (No: count the gaps, 600 ÷ 4 = 150 each.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The difference is ___. There are ___ intervals. ___ ÷ ___ = ___ each.”</p><h4>Support</h4><p>Keep a large 0 to 1,000 number line visible, and 100 flats to show each interval is 100.</p>""",
}
L["learn_guide"] = _gd(point="Each interval is worth the whole divided by the number of intervals.", ell="Pre-teach 3 words only: interval, difference, midpoint. Point to the gap, the ends and the middle as you say each word.",
                       student="“The difference is ___. There are ___ intervals. ___ ÷ ___ = ___ each.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: sweep a finger across one interval on a big line before any calculation. Keep the labeled line up all lesson.")
for p, g in zip(L["prereq"], [
    _gd(point="Count back in 100s.", say="“900, 800, 700… what comes next?”",
        ell="Choral count back with a hand stepping down. Frame: “After 700 comes ___.”",
        tier2="Count back on fingers, one finger for each hundred.",
        watch="Saying 690 (counting back in 10s). Response: “We take away a whole hundred each time.”"),
    _gd(point="Divide to share equally: 1,000 ÷ 10.", say="“10 groups of 100 make 1,000. So 1,000 ÷ 10 is…?”",
        ell="Pre-teach “groups of” with a circling gesture. Frame: “10 groups of ___ make 1,000.”",
        tier2="Show 10 hundred flats. Share them into 10 groups.",
        watch="Answering 10 or 1,000. Response: “How many are in each group?”",
        stuck="Gate: if this is not secure, use the bar model 100 ÷ 5 = 20 before any number line work."),
    _gd(point="Count intervals (gaps), not marks.", say="“Point to each gap. How many gaps?”",
        ell="Teach: “interval = gap”. Students point and say “gap” for each one.",
        tier2="Students draw a small arc over each gap and count the arcs.",
        watch="Counting 6 marks instead of 5 gaps. Response: “Count the jumps, not the tick marks.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Find the whole, count the gaps, divide: 1,000 ÷ 10 = 100.", say="“The difference is 1,000. There are 10 intervals. 1,000 ÷ 10 = 100 each.”", student="Students echo the full stem.",
        ell="Point to each gap as the class counts aloud.",
        tier2="Lay 10 hundred flats along a floor line, one per gap.",
        watch="Counting 11 marks and dividing by 11. Response: “Point to the gaps. How many jumps from 0 to 1,000?”"),
    _gd(point="Read an arrow: find the step, then count on.", say="“Each interval is 100. Jump: 100, 200, 300.”",
        ell="Frame: “Each interval is ___. The arrow points to ___.” Partners say it after you.",
        tier2="Draw the jumps as arcs; count each arc.",
        watch="Reading the arrow before finding the interval value. Response: “Step first. What is one gap worth?”"),
    _gd(point="Use the midpoint you know (500) to label the marks, then find each arrow's midpoint.",
        steps="1. 500 is halfway. 2. Label the marks: 100, 200 … 900. 3. Find the two marks around the arrow. 4. The arrow is halfway between them.",
        say="“Halfway between 0 and 1,000 is 500. Count on in 100s. The arrow is between 300 and 400. Halfway is 350.”",
        student="“It is between ___ and ___, so it is ___.”",
        ell="Teach “halfway” with a hand chop in the middle of a gap.",
        tier2="Write the 100s under the marks first. Fold a strip from 300 to 400 to find the middle.",
        watch="Writing the next mark (400 or 600). Response: “Is it on a mark or between two marks?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Same routine on a zoomed line: 300 to 400 in 10 gaps is 10 each.", say="“What is the difference? How many intervals?”",
        ell="Partners say the stem together, then one alone.",
        tier2="Give the numbers 300 and 400 on a card; subtract first, then count gaps with a pencil tip.",
        watch="Writing 400, 500 (assuming steps of 100). Response: “Find the difference first: 100.”"),
    _gd(point="Intervals can be any value: 500 ÷ 10 = 50.", say="“Is it 10s, 20s or 100s? Count the gaps and divide.”", student="“Each interval is 50.”",
        ell="Frame: “500 ÷ 10 = ___, so each interval is ___.” Choral count in 50s.",
        tier2="Forced choice first: “Is each step 50 or 100?”",
        watch="Dawood's rule: “Lines always go up in 10s, 20s or 100s.” Response: “Count the gaps and divide. Here it is 50s.”"),
    _gd(point="Place numbers: find the mark, or the midpoint between two marks.", say="“Is 250 on a mark? No. It is halfway.”",
        ell="Teach “draw an arrow” with a pointing gesture. Frame: “250 is halfway between ___ and ___.”",
        tier2="Label every hundred lightly first, then place the arrows.",
        watch="Putting 250 on the 2nd or 3rd mark. Response: “Is 250 a hundred? Then it is between two marks.”"),
    _gd(point="The midpoint of 500 and 600: half the difference.", say="“Difference 100. Half is 50. 500 + 50.”",
        ell="Frame: “Half of 100 is ___. The midpoint is ___.”",
        tier2="Use 10 tens rods for the 100; split them into two equal piles.",
        watch="Writing 50 (forgetting to add on from 500). Response: “Start at 500. Go halfway.”",
        stuck="Use a 0 to 100 line first: the midpoint is 50."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fill the missing hundreds: each interval is 100.",
        steps="1. Look at two labels next to each other: 0 and 100. 2. “Each interval is 100.” 3. Count on: 100, 200, 300. 4. Write 200 and 300.",
        tell="“Some numbers are already there. Use them to find the step.”",
        ell="Choral count in 100s. Frame: “After 100 comes ___.”",
        tier2="Count on in 100s out loud, touching each mark.",
        watch="Writing 150 and 200 (halving instead of counting on). Response: “What is one jump worth? Add it each time.”"),
    _gd(point="0 to 500 in 5 intervals: 500 ÷ 5 = 100 each.",
        steps="1. Difference: 500 − 0 = 500. 2. Count the gaps: 5. 3. 500 ÷ 5 = 100. 4. Count on to each arrow: 200, 400.",
        tell="“Count the gaps, not the marks. There is one less gap than marks.”",
        ell="Frame: “Each interval is ___. The arrows point to ___ and ___.”",
        tier2="Draw the jumps as arcs from 0.",
        watch="Counting marks from 1, not from 0. Response: “0 is the start. The first jump lands on 100.”"),
    _gd(point="Start at 500, not 0. Each interval is 100.",
        steps="1. Difference: 1,000 − 500 = 500. 2. 5 gaps. 3. 500 ÷ 5 = 100. 4. Count on from 500: 600 … 900.",
        tell="“This line starts at 500. Start counting from 500.”",
        ell="Point to the start label and say “start”. Frame: “I start at ___.”",
        tier2="Cover the 1,000 label; count on from 500 with a finger on each mark.",
        watch="Writing 100 and 400 (counting from 0). Response: “Where does this line start?”"),
    _gd(point="★★ Interval of 250: B is the midpoint of 0 and 500.",
        steps="1. Read the clue: each interval is 250. 2. Start at 0. 3. Jump one interval: 0 + 250. 4. B = 250.",
        tell="“The step is given to you. Do not use 100.”",
        ell="Frame: “Each interval is 250, so B is ___.”",
        tier2="“500 is labeled. Halfway to 500 is…?”",
        watch="Answering 100 (assuming steps of 100). Response: “Read the clue again. What is each interval?”"),
    _gd(point="★★ Khadija's mistake: each interval is 20, not 10.", student="“Khadija is wrong. 200 ÷ 10 = 20.”",
        steps="1. Difference: 200. 2. Count the gaps: 10. 3. 200 ÷ 10 = 20. 4. Compare with Khadija: 10 is wrong.",
        tell="“Do not trust Khadija. Count the gaps yourself and divide.”",
        ell="Frame: “Khadija is not correct because 200 ÷ 10 = ___.”",
        tier2="Count in 10s along the line: do you reach 200 at the end, or 100?",
        watch="Agreeing with Khadija. Response: “Count on in 10s. Where do you end?”",
        reveals="Interval value is computed, not assumed."),
    _gd(point="★★ 400 to 500 in 10 gaps: 10 each.",
        steps="1. Difference: 500 − 400 = 100. 2. 10 gaps. 3. 100 ÷ 10 = 10. 4. Count on in 10s from 400 to each arrow.",
        tell="“The line is only 100 long. The steps will be small.”",
        ell="Choral count in 10s from 400. Frame: “The arrows point to ___, ___ and ___.”",
        tier2="Give 10 tens rods to lay across the 10 gaps.",
        watch="Writing 600, 900 and 1,200 (steps of 100). Response: “Find the difference first: 100 ÷ 10 = 10 each.”", reveals="Whether the student finds the interval value before reading."),
    _gd(point="★★★ Estimate with only a midpoint mark.",
        steps="1. Find the midpoint: 500. 2. Is the arrow nearer 0 or 500? 3. Halfway to 500 is 250. 4. Write “about ___”.",
        tell="“There are no small marks. Use the middle to help you guess close.”",
        ell="Pre-teach “estimate” = a close guess. Frame: “It is about ___.”",
        tier2="Fold a strip of the line in half and in half again to make quarter marks.",
        watch="Guessing far off (e.g. 100 for the first arrow). Response: “Is it nearer 0 or 500? Halfway to 500 is 250.” Any answer close to 250 and 900 is good.", reveals="Uses the midpoint 500 to estimate. Skip if overloaded."),
    _gd(point="★★★ A measuring scale is a number line: each interval is 100 g.",
        steps="1. Difference: 1,000 g. 2. 10 gaps. 3. 1,000 ÷ 10 = 100 g. 4. Count 100, 200, 300 and draw the arrow.",
        tell="“The g means grams. It is still a number line, so use the same steps.”",
        ell="Pre-teach “weigh” and “g (grams)”. Frame: “Each interval is ___ g.”",
        tier2="Cover the units; read it as a 0 to 1,000 line first.",
        watch="Drawing the arrow on the 30th or 3rd mark from the right. Response: “Count jumps from 0 g.”",
        reveals="Applies the routine to measures."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Interval value and count on: 100 each, arrow at 800.",
        ell="Read both questions aloud once. Point to “each interval”.",
        tier2="Allow a finger or pencil to jump; no adult prompting.",
        watch="Writing 8 or 80 for the arrow. Note it for tomorrow.",
        reveals="Interval value + count on. Students who write 8 or 80 need the instructional assistant pre-teach tomorrow."),
    _gd(point="Midpoint of 800 and 900 is 850.",
        ell="Point to “midpoint” on the word wall before students start.",
        tier2="No adult prompting; the line is on the sheet.",
        watch="Writing 900 or 50. Note who adds a whole interval or forgets to start at 800.",
        reveals="Midpoint by halving an interval. Students who write 900 added a whole interval."),
]): p["guide"] = g


# ---------- 24 Nov design (year batch yb04): spaced 4-box warm-up, student line, intro, steps and tools on every note ----------
from lessons import money_svg  # noqa: E402
NL = lambda lo, hi, step, **k: dict({"k": "numberline", "from": lo, "to": hi, "step": step}, **k)
upgrade(L, warm4=[
    W(big("7 × 4 ="), "28", "7 × 4 = ___", "Multiply", "fluency", calc=True),
    W(big("84 − 37 ="), "47", "84 − 37 = ___", "Subtract", "last week", calc=True),
    W(f'Write the total.{vis(money_svg([5], [50]))}{fr(f"QR 5 and {BOX} dh")}', "QR 5 and 50 dh", "A QR 5 note and a 50 dh coin. Total = ___",
      "Money", "last month"),
    W(f'Write the time.{vis(svg.clock(3, 40, r=70))}{fr(f"{BOX} : {BOX}")}', "3:40", "What time is it?", "Time", "last term"),
], student_intro="In this lesson we will find what each interval on a number line is worth. Then we read and place numbers to 1,000.",
   warm_tier2="Read the boxes aloud. Have a multiplication chart, base 10 blocks, play QR notes and coins, and a clock.",
   learn=dict(intro="In this lesson we will read number lines to 1,000."),
   extra={
    "prereq": [
        dict(intro="In this problem we find 100 less than 700.", steps=["Find 700 on the number line.", "Jump back 100.", "Write 600."],
             point="Count back in 100s: 100 less changes only the hundreds digit.", say="“700. 100 less is…?”",
             ell="Frame: “100 less than 700 is ___.”", tier2="Count back on fingers, one finger for each hundred.",
             watch="Writing 690 (10 less). Response: “We take away a whole hundred.”",
             tools=[NL(0, 1000, 100, labels="all", marks=[700, 600])]),
        dict(intro="In this problem we divide 1,000 by 10.", steps=["10 groups of 100 make 1,000.", "So each group is 100.", "Write 100."],
             tools=[{"k": "equalgroups", "groups": 10, "each": 100, "total": 1000}, {"k": "pvchart", "digits": 1000}]),
        dict(intro="In this problem we find each interval from 0 to 100.", steps=["The difference is 100.", "There are 5 intervals.", "100 ÷ 5 = 20."],
             point="Each interval is the whole shared equally: 100 ÷ 5 = 20. This is the routine for the whole lesson.",
             say="“5 equal gaps make 100. What is one gap worth?”", ell="Teach: “interval = gap”. Frame: “Each interval is ___.”",
             tier2="Draw a 0 to 100 line with 5 gaps. Count on in 20s.",
             watch="Writing 5 (the number of gaps). Response: “5 gaps. What is ONE gap worth?”",
             tools=[NL(0, 100, 20, labels="ends")]),
    ],
    "ido": [
        dict(intro="In this problem we find what each interval is worth from 0 to 1,000.",
             steps=["Find the difference: 1,000 − 0 = 1,000.", "Count the intervals: 10.", "Divide: 1,000 ÷ 10 = 100.", "Count on in 100s. Write each number."],
             tools=[NL(0, 1000, 100, labels=[0, 1000], marks=[{"at": 100 * i, "show": "?"} for i in range(1, 10)], answers=[str(100 * i) for i in range(1, 10)])]),
        dict(intro="In this problem we read two arrows on a 0 to 1,000 line.",
             steps=["Find each interval: 100.", "Count on from 0: 100, 200, 300.", "Start at 500 for the other arrow: 600, 700."],
             tools=[NL(0, 1000, 100, labels=[0, 500, 1000], marks=[{"at": 300, "show": "?"}, {"at": 700, "show": "?"}], answers=["300", "700"])]),
        dict(intro="In this problem we find two midpoints.",
             tools=[NL(0, 1000, 100, labels=[0, 500, 1000], marks=[{"at": 350, "show": "?"}, {"at": 550, "show": "?"}], answers=["350", "550"])]),
    ],
    "wedo": [
        dict(intro="In this problem we fill a line from 300 to 400.",
             steps=["Difference: 400 − 300 = 100.", "Count the intervals: 10.", "100 ÷ 10 = 10 each.", "Count on in 10s: 310 … 390."],
             tools=[NL(300, 400, 10, labels=[300, 400])]),
        dict(intro="In this problem we read 3 arrows on a 0 to 500 line.",
             steps=["Difference: 500.", "10 intervals: 500 ÷ 10 = 50.", "Count on in 50s to each arrow: 150, 350, 450."],
             tools=[NL(0, 500, 50, labels=[0, 500], marks=[{"at": 150, "show": "?"}, {"at": 350, "show": "?"}, {"at": 450, "show": "?"}], answers=["150", "350", "450"])]),
        dict(intro="In this problem we draw arrows to 250 and 650.",
             steps=["Each interval is 100.", "Find 200 and 300.", "250 is halfway: draw the arrow.", "Do the same for 650."],
             tools=[NL(0, 1000, 100, labels=[0, 500, 1000], marks=[250, 650])]),
        dict(intro="In this problem we find the midpoint of 500 and 600.",
             steps=["Difference: 600 − 500 = 100.", "Half of 100 is 50.", "500 + 50 = 550."],
             tools=[NL(500, 600, 50, labels=[500, 600], marks=[{"at": 550, "show": "?"}], answers=["550"])]),
    ],
    "youdo": [
        dict(intro="In this problem we fill in the missing hundreds.", tools=[NL(0, 500, 100, labels=[0, 100, 400, 500])]),
        dict(intro="In this problem we read 2 arrows on a 0 to 500 line.", tools=[NL(0, 500, 100, labels="ends", marks=[200, 400])]),
        dict(intro="In this problem we read 2 arrows on a 500 to 1,000 line.", tools=[NL(500, 1000, 100, labels="ends", marks=[600, 900])]),
        dict(intro="In this problem we find B. Each interval is 250.", tools=[NL(0, 1000, 250, labels=[0, 500, 1000], marks=[{"at": 250, "show": "?"}], answers=["250"])]),
        dict(intro="In this problem we check Khadija. Khadija says each interval is 10.", tools=[NL(0, 200, 20, labels="ends")]),
        dict(intro="In this problem we read 3 arrows on a 400 to 500 line.", tools=[NL(400, 500, 10, labels="ends", marks=[420, 450, 480])]),
        dict(intro="In this problem we estimate 2 arrows on a line with only a midpoint mark.", tools=[NL(0, 1000, 500, labels="all", marks=[250, 900])]),
        dict(intro="In this problem we draw an arrow to 300 g on a scale.", tools=[NL(0, 1000, 100, labels="ends", marks=[300])]),
    ],
    "exit": [
        dict(intro="In this problem we find each interval and read the arrow.", steps=["1,000 ÷ 10 = 100 each.", "Count on 8 intervals: 800."],
             tools=[NL(0, 1000, 100, labels="ends", marks=[800])]),
        dict(intro="In this problem we find the midpoint of 800 and 900.", steps=["Difference: 100.", "Half of 100 is 50.", "800 + 50 = 850."],
             tools=[NL(800, 900, 50, labels="ends", marks=[850])]),
    ],
})


# Visual / concrete support card for every problem (26 Nov), in the order of the lists above.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
EX = "Exit ticket: support only after the student tries alone."
GAP = "Draw a small arc over each gap and count the arcs."
FLR = "Make a floor number line with tape; walk 1 step for each interval."
_SUP = {
    "prereq": [
        S(["Make 700 with 7 hundred flats.", "Take 1 flat away.", "Count: 600."], ["Draw a number line in 100s.", "Jump back 100 from 700."], "“100 less: the hundreds digit goes down 1.”", "Count back in 100s from 1,000.", [NL(0, 1000, 100, labels="all", marks=[700, 600])]),
        S(["Take 10 hundred flats (1,000).", "Share them into 10 groups: 1 flat each.", "Each group is 100."], ["Draw a bar of 1,000 in 10 equal parts.", "Write 100 in each part."], "“10 groups of 100 make 1,000.”", "Do 100 ÷ 10 = 10 first.",
          [{"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?", "answer": 100}]),
        S(["Take 10 ten rods (100).", "Share them along 5 gaps: 2 rods each.", "Each gap is 20."], ["Draw the line 0 to 100 with 5 gaps.", GAP, "Count on in 20s."], "“5 equal gaps make 100. 100 ÷ 5 = 20.”", FLR, [NL(0, 100, 20, labels="ends")]),
    ],
    "ido": [
        S(["Lay 10 hundred flats along a floor line, 1 in each gap.", "Count on: 100, 200 ... 1,000."], ["Draw an arc over each gap.", "Write 100 on each arc.", "Count on in 100s."], "“Count the gaps, not the marks: 10 gaps.”", FLR,
          [NL(0, 1000, 100, labels="all")]),
        S(["Walk the floor line: 1 step is 100.", "Walk 3 steps: 300.", "Start at 500, walk 2 steps: 700."], ["Draw the jumps from 0 to the first arrow.", "Count 100, 200, 300."], "“Find the step first. Then count on.”", "Use the labeled 500 for the second arrow.",
          [NL(0, 1000, 100, labels=[0, 500, 1000], marks=[300, 700])]),
        S(["Make 300 to 400 with a paper strip.", "Fold it in half: the fold is 350."], ["Label the 100s under the marks.", "Mark the middle of each gap with the arrow."], "“The arrow is between 2 marks: halfway.”", "Fold a strip to find halfway.",
          [NL(300, 400, 50, labels="all", marks=[350]), NL(500, 600, 50, labels="all", marks=[550])]),
    ],
    "wedo": [
        S(["Lay 10 ten rods between 300 and 400.", "Count on in 10s: 310, 320 ... 390."], ["Draw an arc over each gap. Write 10 on each.", "Count on from 300."], "“100 ÷ 10 = 10 each.”", GAP, [NL(300, 400, 10, labels="all")]),
        S(["Use 10 cards of 50 along the line.", "Count on in 50s: 50, 100, 150."], ["Write 50 over each gap.", "Count on to each arrow."], "“500 ÷ 10 = 50 each. Not every line goes up in 10s.”", "Count in 50s aloud first.", [NL(0, 500, 50, labels="all", marks=[150, 350, 450])]),
        S(["Walk the floor line to 200, then half a step: 250.", "Walk to 600, then half a step: 650."], ["Label the 100s.", "Draw each arrow in the middle of its gap."], "“250 is halfway between 200 and 300.”", FLR, [NL(0, 1000, 50, labels=[0, 500, 1000], marks=[250, 650])]),
        S(["Take 10 ten rods for 100.", "Split them into 2 equal piles: 5 rods, 50.", "500 + 50 = 550."], ["Fold a strip from 500 to 600 in half.", "Write 550 at the fold."], "“Half the difference, then add to the start.”", "Do 0 to 100 first: halfway is 50.", [NL(500, 600, 10, labels=[500, 550, 600])]),
    ],
    "youdo": [
        S(["Count on in 100s with flats: 100, 200, 300."], ["Write 100 over each gap.", "Count on."], "“Each interval is 100.”", "Touch each mark as you count.", [NL(0, 500, 100, labels="all")]),
        S(["Walk the floor line in steps of 100.", "Stop at each arrow."], ["Draw jumps from 0 to each arrow."], "“500 ÷ 5 = 100 each.”", GAP, [NL(0, 500, 100, labels="all", marks=[200, 400])]),
        S(["Start at 500 on the floor line.", "Step 100 each time: 600 ... 900."], ["Write 500 at the start.", "Count on in 100s."], "“This line starts at 500.”", "Cover the 0 side of a long line.", [NL(500, 1000, 100, labels="all", marks=[600, 900])]),
        S(["Make 4 strips of 250.", "Lay them along 0 to 1,000.", "B is at the end of the first strip."], ["Write 250 over each gap.", "Count on: 250."], "“The step is given: 250.”", "Fold 0 to 500 in half.", [NL(0, 1000, 250, labels="all")]),
        S(["Count on in 10s along the 10 gaps.", "You reach 100, not 200: Khadija is wrong."], ["Write 20 over each gap.", "Count on in 20s to 200."], "“200 ÷ 10 = 20. Check: do you reach 200?”", GAP, [NL(0, 200, 20, labels="all")]),
        S(["Lay 10 ten rods between 400 and 500.", "Count on in 10s to each arrow."], ["Write 10 over each gap.", "Count on from 400."], "“100 ÷ 10 = 10 each.”", "Count in 10s from 400 aloud.", [NL(400, 500, 10, labels="all", marks=[420, 450, 480])]),
        S(["Fold a strip 0 to 1,000 in half, then in half again.", "Use the folds: 250, 500, 750."], ["Mark 250 and 750 lightly.", "Which mark is each arrow near?"], "“Use 500 to help: halfway to 500 is 250.”", "Any answer close to 250 and 900 is good.", [NL(0, 1000, 250, labels="all", marks=[250, 900])]),
        S(["Put a 1 kg bag of rice on a kitchen scale.", "Each step on the scale is 100 g.", "Count on 3 steps: 300 g."], ["Write 100 over each gap.", "Count 100, 200, 300 g."], "“A scale is a number line. 1,000 ÷ 10 = 100 g.”", "Use real 100 g weights.", [NL(0, 1000, 100, labels="all", marks=[300])]),
    ],
    "exit": [
        S(["Lay 10 hundred flats along the line.", "Count on 8 flats: 800."], ["Draw an arc over each gap.", "Count on in 100s."], "“1,000 ÷ 10 = 100 each.”", EX, [NL(0, 1000, 100, labels="ends", marks=[800])]),
        S(["Take 10 ten rods for 100.", "Split into 2 piles: 50.", "800 + 50 = 850."], ["Fold a strip 800 to 900 in half."], "“Half the difference, then add to 800.”", EX, [NL(800, 900, 10, labels="ends")]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _gd(**dict(_p["guide"].kw, support=_s))

# Warm-up teacher wording, tools and support for each of the 4 boxes (26 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply.", steps=["Read 7 × 4.", "Double 7 = 14. Double 14 = 28.", "Write 28."], point="× 4 is double, then double again.",
        ell="Frame: “7 × 4 = ___.”", tier2="Give a multiplication chart.", watch="Writing 11 (7 + 4). Response: “7 groups of 4.”",
        tools=[{"k": "multchart", "col": 4, "hit": [7, 4]}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}],
        support=S(["Make 7 groups of 4 counters.", "Count in 4s: 28."], ["Draw 7 rows of 4 dots."], "“Double 7, then double again.”", "Count in 4s on the chart.", [{"k": "equalgroups", "groups": 7, "each": 4, "total": 28}])),
    _gd(intro="In this box we subtract.", steps=["Write 84 − 37 in columns.", "4 − 7? Exchange 1 ten: 14 − 7 = 7.", "7 tens − 3 tens = 4 tens: 47."], point="Exchange 1 ten for 10 ones when there are not enough ones.",
        ell="Frame: “84 − 37 = ___.”", tier2="Give base 10 blocks.", watch="Writing 53 (7 − 4). Response: “Top number first: 4 − 7. Exchange.”",
        tools=[{"k": "column", "op": "-", "a": 84, "b": 37}, NL(40, 85, 5, jumps=[[84, 54, "−30"], [54, 47, "−7"]])],
        support=S(["Make 84 with 8 tens and 4 ones.", "Exchange 1 ten for 10 ones.", "Take away 3 tens and 7 ones: 47."], ["Draw a number line.", "Jump back 30, then 7."], "“Not enough ones: exchange a ten.”", "Try 84 − 30 first.",
                  [{"k": "column", "op": "-", "a": 84, "b": 37}])),
    _gd(intro="In this box we find the total of money.", steps=["The note is QR 5.", "The coin is 50 dh.", "Write QR 5 and 50 dh."], point="Count the riyals, then the dirhams.",
        ell="Frame: “It is QR 5 and ___ dh.”", tier2="Give play notes and coins.", watch="Writing 55. Response: “QR 5 is riyals. 50 is dirhams.”",
        tools=[{"k": "coins", "bills": [5], "coins": [50]}],
        support=S(["Put out a QR 5 note and a 50 dh coin.", "Say: QR 5 and 50 dh."], ["Draw the note and the coin.", "Write QR under the note, dh under the coin."], "“Riyals first, then dirhams.”", "Use real-size play money.", [{"k": "coins", "bills": [5], "coins": [50]}])),
    _gd(intro="In this box we read the time.", steps=["The short hand is between 3 and 4.", "The long hand is on 8: 40 minutes.", "Write 3 : 40."], point="Count the minute hand in 5s: 8 × 5 = 40.",
        ell="Frame: “It is ___ : ___.”", tier2="Give a clock to move the hands.", watch="Writing 4:40 or 8:15. Response: “The short hand has not reached 4 yet.”",
        tools=[{"k": "clock", "time": "3:40"}],
        support=S(["Set a clock to 3:40.", "Count the minutes in 5s: 5 ... 40."], ["Draw a clock.", "Write 5, 10 ... 40 by the numbers."], "“Short hand: hour. Long hand: minutes.”", "Color the hour hand red.", [{"k": "clock", "time": "3:40"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "array", "rows": 7, "cols": 4, "showTotal": True}, {"k": "countingstick", "step": 4, "ask": [7]}, {"k": "multchart", "col": 4, "hit": [7, 4]}],
        [{"k": "base10", "a": 84, "b": 37, "op": "-", "cols": ["T", "O"]}, {"k": "column", "op": "-", "a": 84, "b": 37}, {"k": "numberline", "from": 40, "to": 85, "step": 5, "jumps": [[84, 54, "−30"], [54, 47, "−7"]]}],
        [{"k": "coins", "bills": [5], "coins": [50]}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 550, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 600, "step": 100, "label": "dh"}, "pairs": [["QR 5 and 50 dh", "?"]], "answers": [550]}],
        [{"k": "clock", "time": "3:40"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}], "label": "Minutes past the hour"}, {"k": "countingstick", "step": 5, "ask": [8]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [700, 600]}, {"k": "compare", "a": 700, "b": 600, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}],
        [{"k": "pvchart", "digits": 1000}, {"k": "base10", "a": 1000, "op": "show", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?", "answer": 100}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "ends"}, {"k": "estimateline", "from": 0, "to": 100, "half": True, "ticks": "none"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [{"at": 100, "show": "?"}, {"at": 200, "show": "?"}, {"at": 300, "show": "?"}, {"at": 400, "show": "?"}, {"at": 500, "show": "?"}, {"at": 600, "show": "?"}, {"at": 700, "show": "?"}, {"at": 800, "show": "?"}, {"at": 900, "show": "?"}], "answers": ["100", "200", "300", "400", "500", "600", "700", "800", "900"]}, {"k": "estimateline", "from": 0, "to": 1000, "half": True, "ticks": "none", "n": 100}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 300, "show": "?"}, {"at": 700, "show": "?"}], "answers": ["300", "700"]}, {"k": "compare", "a": 300, "b": 700, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 350, "show": "?"}, {"at": 550, "show": "?"}], "answers": ["350", "550"]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}, {"k": "estimateline", "from": 0, "to": 1000, "half": True, "ticks": "none", "n": 350}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 400]}, {"k": "estimateline", "from": 300, "to": 400, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 500], "marks": [{"at": 150, "show": "?"}, {"at": 350, "show": "?"}, {"at": 450, "show": "?"}], "answers": ["150", "350", "450"]}, {"k": "compare", "a": 150, "b": 350, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 150}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [250, 650]}, {"k": "compare", "a": 250, "b": 650, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 250}],
        [{"k": "numberline", "from": 500, "to": 600, "step": 50, "labels": [500, 600], "marks": [{"at": 550, "show": "?"}], "answers": ["550"]}, {"k": "estimateline", "from": 500, "to": 600, "n": 550, "half": True, "ticks": "none"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": [0, 100, 400, 500]}, {"k": "estimateline", "from": 0, "to": 500, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "marks": [200, 400]}, {"k": "compare", "a": 200, "b": 400, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 200}],
        [{"k": "numberline", "from": 500, "to": 1000, "step": 100, "labels": "ends", "marks": [600, 900]}, {"k": "compare", "a": 600, "b": 900, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 600}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": [0, 500, 1000], "marks": [{"at": 250, "show": "?"}], "answers": ["250"]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "ends"}, {"k": "estimateline", "from": 0, "to": 200, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [420, 450, 480]}, {"k": "compare", "a": 420, "b": 450, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 420}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 500, "labels": "all", "marks": [250, 900]}, {"k": "compare", "a": 250, "b": 900, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 250}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [300]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 300, "half": True, "ticks": "none"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [800]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 800, "half": True, "ticks": "none"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 800}],
        [{"k": "numberline", "from": 800, "to": 900, "step": 50, "labels": "ends", "marks": [850]}, {"k": "estimateline", "from": 800, "to": 900, "n": 850, "half": True, "ticks": "none"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 850}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "array", "rows": 7, "cols": 4, "showTotal": True}),
        ({"k": "column", "op": "-", "a": 84, "b": 37}, {"k": "numberline", "from": 40, "to": 85, "step": 5, "jumps": [[84, 54, "−30"], [54, 47, "−7"]]}),
        ({"k": "coins", "bills": [5], "coins": [50]}, {"k": "numberline", "from": 0, "to": 600, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 550, "+50"]], "label": "dh"}),
        ({"k": "clock", "time": "3:40"}, {"k": "clock", "time": "3:40"}),
    ],
    "prereq": [
        ({"k": "base10", "a": 700, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [700, 600]}),
        ({"k": "base10", "a": 1000, "op": "show", "cols": ["Th", "H", "T", "O"]}, {"k": "barmodel", "mode": "share", "total": 1000, "groups": 10, "each": "?", "answer": 100}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "ends"}, {"k": "numberline", "from": 0, "to": 100, "step": 20, "labels": "ends"}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000], "marks": [{"at": 100, "show": "?"}, {"at": 200, "show": "?"}, {"at": 300, "show": "?"}, {"at": 400, "show": "?"}, {"at": 500, "show": "?"}, {"at": 600, "show": "?"}, {"at": 700, "show": "?"}, {"at": 800, "show": "?"}, {"at": 900, "show": "?"}], "answers": ["100", "200", "300", "400", "500", "600", "700", "800", "900"]}, {"k": "estimateline", "from": 0, "to": 1000, "half": True, "ticks": "none", "n": 100}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [{"at": 300, "show": "?"}, {"at": 700, "show": "?"}], "answers": ["300", "700"]}, {"k": "compare", "a": 300, "b": 700, "towers": True}),
        ({"k": "numberline", "from": 300, "to": 400, "step": 50, "labels": "all", "marks": [350]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 350}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "all"}, {"k": "estimateline", "from": 300, "to": 400, "half": True, "ticks": "none"}),
        ({"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": "all", "marks": [150, 350, 450]}, {"k": "compare", "a": 150, "b": 350, "towers": True}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 500, 1000], "marks": [250, 650]}, {"k": "compare", "a": 250, "b": 650, "towers": True}),
        ({"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600]}, {"k": "estimateline", "from": 500, "to": 600, "n": 550, "half": True, "ticks": "none"}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 500, "half": True, "ticks": "none"}),
        ({"k": "numberline", "from": 0, "to": 500, "step": 100, "labels": "ends", "marks": [200, 400]}, {"k": "compare", "a": 200, "b": 400, "towers": True}),
        ({"k": "numberline", "from": 500, "to": 1000, "step": 100, "labels": "ends", "marks": [600, 900]}, {"k": "compare", "a": 600, "b": 900, "towers": True}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 1000, "n": 250, "half": True, "ticks": "none"}),
        ({"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "all"}, {"k": "estimateline", "from": 0, "to": 200, "half": True, "ticks": "none"}),
        ({"k": "base10", "a": 420, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends", "marks": [420, 450, 480]}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 250, "labels": "all", "marks": [250, 900]}, {"k": "compare", "a": 250, "b": 900, "towers": True}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [300]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 300, "half": True, "ticks": "none"}),
    ],
    "exit": [
        ({"k": "base10", "a": 800, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends", "marks": [800]}),
        ({"k": "base10", "a": 850, "op": "show", "cols": ["H", "T", "O"]}, {"k": "numberline", "from": 800, "to": 900, "step": 50, "labels": "ends", "marks": [850]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_ML = lambda lo, hi, step, vals, **k: NL(lo, hi, step, marks=[{"at": v, "show": "?"} for v in vals], answers=[fmt_ for fmt_ in (f"{v:,}" for v in vals)], **k)
# decision 7: a partly worked We Do 1 (the I Do 1 type): the difference, the intervals and the division are done; students count on and fill the boxes
add_problem(L, "wedo", dict(wide=True, prompt="Complete the number line.", svg=nline(500, 1000, 5, labels=[500, 1000], boxes=[600, 700, 800, 900]),
                            work=fr("The difference is 500. There are 5 intervals. 500 ÷ 5 = 100 each."), a="600 · 700 · 800 · 900",
                            notes="Partly worked: the difference, the intervals and 500 ÷ 5 = 100 are done. Students count on in 100s and fill the boxes."),
            dict(intro="In this problem we finish the last step.", point="Each interval is 100, so we count on in 100s from 500: 600, 700, 800, 900.",
                 steps=["Read the line together: the difference is 500. There are 5 intervals.", "500 ÷ 5 = 100 each.", "Students count on from 500 and write 600, 700, 800, 900."],
                 say="“The first steps are done. Each interval is 100. Start at 500 and count on.”", student="“500, 600, 700, 800, 900.”",
                 ell="Frame: “After 500 comes ___.” Choral count in 100s.", tier2="Touch each mark and count on in 100s out loud.",
                 watch="Writing 501, 502 (counting in 1s) or 100, 200 (starting at 0). Response: “Where does the line start? Each jump is 100.”",
                 stuck="Reteach the prerequisite: count on in 100s from any hundred. Count from 500 to 1,000 with 5 hundred flats.",
                 tools=[_ML(500, 1000, 100, [600, 700, 800, 900], labels=[500, 1000])]),
            S(["Put 5 hundred flats along a floor line from 500 to 1,000.", "Count on: 600, 700, 800, 900, 1,000."], ["Write 100 over each gap.", "Count on from 500."],
              "“Start at 500. Each interval is 100.”", "Count in 100s from 500 aloud first.", [NL(500, 1000, 100, labels="all")]),
            best=[_ML(500, 1000, 100, [600, 700, 800, 900], labels=[500, 1000]), {"k": "estimateline", "from": 500, "to": 1000, "half": True, "ticks": "none"}],
            tools=({"k": "base10", "a": 500, "op": "show", "cols": ["H", "T", "O"]}, NL(500, 1000, 100, labels="all")), at=0)
# decision 7: 3 ★ problems of one type in a row (write the numbers the arrows point to): 0 to 500, 500 to 1,000 and a new 0 to 1,000
move(L, "youdo", 0, 2)          # "Complete the number line" (★) now follows the 3 arrow problems
add_problem(L, "youdo", dict(stars=1, prompt="Write the numbers the arrows point to.", svg=nline(0, 1000, 10, labels=[0, 1000], arrows=[(400, None), (900, None)], W=380),
                             work="", a="400 · 900 (each interval is 100)"),
            dict(intro="In this problem we read 2 arrows on a 0 to 1,000 line.", point="★ 1,000 ÷ 10 = 100 each. Count on in 100s to each arrow.",
                 steps=["Difference: 1,000.", "Count the gaps: 10.", "1,000 ÷ 10 = 100 each.", "Count on in 100s: 400 and 900."],
                 tell="“Find the step first. Then count on.”", ell="Frame: “Each interval is ___. The arrows point to ___ and ___.”", tier2="Draw the jumps as arcs from 0.",
                 watch="Writing 4 and 9 (counting the marks). Response: “What is one jump worth? 100.”",
                 stuck="Reteach the prerequisite: 1,000 ÷ 10 = 100. Share 10 hundred flats along the 10 gaps.", tools=[NL(0, 1000, 100, labels="ends", marks=[400, 900])]),
            S(["Lay 10 hundred flats along a floor line, 1 in each gap.", "Count on to each arrow: 400, 900."], ["Write 100 over each gap.", "Count on from 0."],
              "“1,000 ÷ 10 = 100 each.”", GAP, [NL(0, 1000, 100, labels="all", marks=[400, 900])]),
            best=[_ML(0, 1000, 100, [400, 900], labels="ends"), {"k": "compare", "a": 400, "b": 900, "towers": True}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 400}],
            tools=({"k": "base10", "a": 400, "op": "show", "cols": ["H", "T", "O"]}, NL(0, 1000, 100, labels="all", marks=[400, 900])), at=2)
_I = "Reteach the prerequisite: count the intervals, not the marks. Draw an arc over each gap of a 0 to 100 line and count the arcs."
_D = "Reteach the prerequisite: divide the whole by the intervals. Share 10 hundred flats into 10 groups: 1,000 ÷ 10 = 100."
_C = "Reteach the prerequisite: count on in equal steps. Count in 10s, 50s and 100s on a 0 to 1,000 floor line."
_M = "Reteach the prerequisite: halfway. Fold a strip from 0 to 100 in half: the fold is 50."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count back in 100s. Take away 1 hundred flat at a time from 7 flats."), (None, None), (None, _I)],
    "ido": [(None, _I), (None, _D), (None, _M)],
    "wedo": [(None, None), (None, _D), (None, _C), (None, _M), (None, None)],
    "youdo": [(None, _D), (None, "Reteach the prerequisite: start at the first label, not 0. Count on in 100s from 500 on a floor line."), (None, None),
              (None, _C), (None, _M), (None, _D), (None, _C), (None, _M), (None, _D)],
    "exit": [("“Read it yourself. Find each interval first.”", _D), ("“Read it yourself. Halve the difference.”", _M)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the numbers the arrows point to" problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the 3 ★ block fits

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 2), ('exit', 0)], 40, 170)

# Picture fixes G3 (Tim, 4 Dec: clocks): every analog clock prints at least 3.5 cm across (defs/_pic_size.py).
from defs._pic_size import clocks_on_paper as _clocks  # noqa: E402
_clocks(L)
