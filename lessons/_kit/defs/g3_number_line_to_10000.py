"""G3 · Number line to 10,000.
Sources: WRM Y4 Autumn Block 1 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Number lines are redrawn large and full width, with clearly
spaced marks and write-in boxes, for SPED/ELL (nline from defs/_g3_place_value.py)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, coins_svg, _gd
from defs._w09_g3g4 import fbars, R, C1, C2
from defs._g3_place_value import nline

STEPS = f'<p class="frame">{BOX} ÷ {BOX} = {BOX} each</p>'
EACH = f'<p class="frame">Each interval is {BOX}</p>'
W = 720

L = dict(
    id="G3_Number_line_to_10000", warm_h=30, check_h=48,
    tools=["numberline", "pvchart", "pv100", "flat"],
    grade="Grade 3",
    title="Number line to 10,000",
    ican="I can read numbers on a number line to 10,000.",
    ccss="3.NBT.A.1",
    wrm="WRM Year 4 · Autumn Block 1 · Step 9",
    prereq=[
        dict(q=f'Find halfway between 0 and 1,000.<p class="frame">{BOX}</p>', a="500", slide="What is halfway between 0 and 1,000?"),
        dict(q=f'Complete.<p class="frame">1,000 ÷ 5 = {BOX}</p>', a="200", slide="1,000 ÷ 5 = ___", calc=False),
        dict(q=f'How many <b>intervals</b> (gaps)?<div class="vis">{nline(0, 1000, 5, W=330)}</div><p class="frame">{BOX}</p>', a="5", slide="How many intervals (gaps) from 0 to 1,000?"),
    ],
    intro=dict(
        vocab=[("interval", "the gap between two marks"), ("difference", "end − start"), ("midpoint", "halfway between two marks")],
        svg=nline(0, 10000, 10, labels="all", hl=0, W=W, fs=17),
        rule="Read both ends. Find the difference. Count the intervals (gaps, not marks). Divide. Then count on.",
        stem="The difference is ___. There are ___ intervals. Each interval is worth ___.",
    ),
    ido=[
        dict(wide=True, prompt="Complete the number line.", svg=nline(0, 10000, 10, labels=[0, 10000], boxes=[1000 * i for i in range(1, 10)], W=W),
             work=STEPS, a="10,000 · 10 intervals · 10,000 ÷ 10 = 1,000 each: 1,000, 2,000 … 9,000",
             notes="SAY: 'The start is 0. The end is 10,000. The difference is 10,000.' Point to each GAP and count: 1, 2 … 10. SAY: 'There are 10 intervals. 10,000 ÷ 10 = 1,000. Each interval is worth 1,000.' Count on and write 1,000, 2,000 … 9,000."),
        dict(wide=True, prompt="What number is the arrow pointing to?", svg=nline(0, 10000, 10, labels=[0, 5000, 6000, 7000, 10000], arrows=[(6500, None)], W=W, fs=17),
             work=f'<p class="frame">It is halfway between 6,000 and 7,000. It is {BOX}</p>', a="6,500 (halfway between 6,000 and 7,000)",
             notes="ASK: 'Is the arrow on a mark?' (No.) 'Which marks is it between?' (6,000 and 7,000). THINK ALOUD: 'It is halfway. Half of 1,000 is 500. 6,000 + 500 = 6,500.'"),
        dict(wide=True, prompt="Complete the number line.", svg=nline(3000, 4000, 5, labels=[3000, 4000], boxes=[3200, 3400, 3600, 3800], W=W),
             work=STEPS, a="1,000 · 5 intervals · 1,000 ÷ 5 = 200 each: 3,200, 3,400, 3,600, 3,800",
             notes="ASK: 'Start? End? Difference?' (1,000). Count the gaps: 5. SAY: '1,000 ÷ 5 = 200. Each interval is 200.' Count on: 3,200, 3,400, 3,600, 3,800. Watch for 3,100 (assuming 100s)."),
    ],
    wedo=[
        dict(wide=True, prompt="What numbers are the arrows pointing to?", svg=nline(8000, 9000, 5, labels="all", arrows=[(8100, None), (8600, None)], W=W),
             work=EACH, a="8,100 and 8,600 (each interval is 200)",
             notes="ASK: 'What is each interval worth?' (200: the labels go 8,000, 8,200 …). 8,600 is on a mark. 8,100 is halfway between 8,000 and 8,200: half of 200 is 100."),
        dict(wide=True, prompt="Khadija says each interval is 500 ÷ 6. Is Khadija right? Complete the number line.", svg=nline(5000, 5500, 5, labels=[5000, 5500], boxes=[5100, 5200, 5300, 5400], W=W),
             work=yes_no() + f'<p class="frame">500 ÷ {BOX} = {BOX} each</p>', a="No. 5 intervals, not 6 marks: 500 ÷ 5 = 100. 5,100, 5,200, 5,300, 5,400",
             notes="ASK: 'Khadija counted 6. What did Khadija count?' (the marks). 'Count the gaps with me.' (5). SAY: '500 ÷ 5 = 100.' Partners fill the boxes, counting on in 100s."),
        dict(prompt="Draw arrows to 3,000 and 7,000.", svg=nline(0, 10000, 10, labels=[0, 10000], W=380, fs=22),
             work="", a="3,000: the 3rd mark after 0 · 7,000: the 7th mark",
             notes="ASK: 'What is each interval?' (10,000 ÷ 10 = 1,000). Students count the jumps from 0 with a finger: 1,000, 2,000, 3,000, and draw the arrow. Same for 7,000. Show a partner."),
        dict(prompt="What is the midpoint of 3,000 and 4,000?", svg=nline(3000, 4000, 2, labels=[3000, 4000], arrows=[(3500, None)], W=380, fs=22),
             work=f'<p class="frame">1,000 ÷ 2 = {BOX}</p><p class="frame">The midpoint is {BOX}</p>', a="3,500",
             notes="ASK: 'What is the difference?' (1,000). 'Half of 1,000?' (500). 'So the midpoint is 3,000 + 500.' Cold call the stem: 'Halfway between 3,000 and 4,000 is 3,500.'"),
    ],
    youdo=[
        dict(stars=1, prompt="What numbers are the arrows pointing to?", svg=nline(0, 10000, 10, labels=[0, 5000, 10000], arrows=[(2000, None), (8000, None)], W=380, fs=22),
             work="", a="2,000 · 8,000 (each interval is 1,000)"),
        dict(stars=1, prompt="What number is the arrow pointing to?", svg=nline(1000, 2000, 10, labels=[1000, 2000], arrows=[(1600, None)], W=380, fs=22),
             work=EACH, a="1,600 (each interval is 100)"),
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=nline(5000, 10000, 5, labels=[5000, 10000], boxes=[6000, 7000, 8000, 9000], W=W),
             work="", a="6,000 · 7,000 · 8,000 · 9,000"),
        dict(stars=2, prompt="What numbers are the arrows pointing to?", svg=nline(0, 5000, 10, labels=[0, 5000], arrows=[(1500, None), (3500, None)], W=380, fs=22),
             work=EACH, a="1,500 · 3,500 (5,000 ÷ 10 = 500 each)"),
        dict(stars=2, prompt="What number is the arrow pointing to?", svg=nline(7100, 7200, 10, labels=[7100, 7200], arrows=[(7140, None)], W=380, fs=22),
             work=EACH, a="7,140 (100 ÷ 10 = 10 each)"),
        dict(stars=2, wide=True, prompt="Complete the number line.", svg=nline(2000, 3000, 5, labels=[2000, 2200, 3000], boxes=[2400, 2600, 2800], W=W),
             work="", a="2,400 · 2,600 · 2,800 (each interval is 200)"),
        dict(stars=3, prompt="Amna says this number line goes up in 1,000s. Is Amna correct?", svg=nline(0, 10000, 20, labels=[0, 10000], W=380, fs=22),
             work=yes_no() + f'<p class="frame">10,000 ÷ 20 = {BOX}</p>', a="No. There are 20 intervals: 10,000 ÷ 20 = 500. It goes up in 500s."),
        dict(stars=3, prompt="What could the missing numbers be?", svg=nline(2300, 2500, 2, labels=[2400], boxes=[2300, 2500], W=380, fs=22),
             work="", a="e.g. 2,300 and 2,500, or 2,200 and 2,600 (equal steps each side of 2,400)"),
    ],
    exit=[
        dict(prompt="What number is the arrow pointing to?", svg=nline(0, 5000, 5, labels=[0, 5000], arrows=[(3000, None)], W=300, fs=20),
             work="", a="3,000 (each interval is 1,000)"),
        dict(prompt="What is halfway between 2,000 and 3,000?", work=f'<p class="frame">{BOX}</p>', a="2,500 (1,000 ÷ 2 = 500)"),
    ],
)

# ---------- Guide D (Y4 Aut B1 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Autumn · Block 1 · Step 9 · Number line to 10,000"
L["guide_url"] = "https://drive.google.com/file/d/1Pk1-eHEAB9sZdhZTD4JDqMM41O4zv-po/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To read a number line to 10,000, first find the value of one interval: the difference ÷ the number of intervals, then count on: “The difference is ___. There are ___ intervals. Each interval is worth ___.”</p>
<div class="dnm"><b>Do not miss:</b> count the intervals (gaps), not the divisions (marks). 6 marks make only 5 gaps.</div>
<h4>Key model</h4><p>A number line with both ends labeled and the midpoint marked; count the intervals with jumps.</p>
<h4>Avoid</h4><p>Reading only the start number, assuming steps of 1 or 1,000, or placing a number before finding one interval's value.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply, fractions, rounding, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number lines to 1,000: halfway between 0 and 1,000 is 500.</li><li>Divide: 1,000 ÷ 5 = 200.</li><li>Intervals, not marks: 0 to 1,000 with 5 gaps.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot divide mentally (1,000 ÷ 10, 10,000 ÷ 10, then 1,000 ÷ 5 and 1,000 ÷ 2), stay here: every interval value is one of those divisions. Run the flashback and the WR instructional assistant Pre-teach.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>difference</b> = end − start</li><li><b>midpoint</b> = halfway</li></ul>
<h4>Teacher words</h4><ul><li>“What are the start and end values?”</li><li>“How many intervals? Count the gaps.”</li><li>“Difference ÷ intervals: what is one worth?”</li><li>“Where is the midpoint of this interval?”</li></ul>
<h4>Routine</h4><p>Read the ends, find the difference, count intervals, divide, count on, say the value. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the start and end values.</li><li>Find the difference (end − start).</li><li>Count the intervals (gaps, not marks).</li><li>Divide: difference ÷ intervals = one interval.</li><li>Count on in that value to read or place the number.</li><li>Only then find midpoints.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting divisions:</b> “6 marks make only 5 gaps: divide by 5.”</li><li><b>Assuming steps of 1,000:</b> “Read BOTH ends first, then work out one interval.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each gap and counts; partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Khadija's 500 ÷ 6:</b> Khadija counted marks. Count the jumps.</li><li><b>Stuck on the midpoint:</b> “Half of one interval: 1,000 ÷ 2 = 500.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is the arrow nearer 2,000 or 3,000?” before asking for the exact number.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a big 0 to 10,000 line on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: read both ends, difference ÷ intervals, read a marked point. Leave the ★★★ Amna and missing numbers problems until the interval method is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>0 to 5,000 with 5 intervals: 1,000 each, the arrow is at 3,000. Shows: difference ÷ intervals, then count on.</li><li>Halfway between 2,000 and 3,000: 2,500. Shows: the midpoint of an interval.</li></ul>
<h4>Show call</h4><p>Show a 0 to 10,000 line with 10 gaps and one arrow at 4,000. “What is one interval worth? What number is the arrow on?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The difference is ___. There are ___ intervals. Each interval is worth ___.”</p><h4>Support</h4><p>A large 0 to 10,000 number line on the board; a ruler or measuring pitcher scale makes it real.</p>""",
}
L["warm_guide"] = _gd(intro='In this warm-up we practice 4 skills from before.', steps=['Read each box aloud.', 'Students do box 1 and box 2.', 'Then box 3 and box 4.', 'Check the answers together.'], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read the boxes aloud. Have a multiplication chart, fraction strips and play dirham coins.")
for p, g in zip(L["prereq"], [
    _gd(intro='In this problem we find halfway between 0 and 1,000.', steps=['Find the difference: 1,000.', 'Half of 1,000 is 500.', 'Halfway is 500.'], tools=[{'k': 'numberline', 'from': 0, 'to': 1000, 'step': 500, 'labels': 'all'}], point="Halfway on a line to 1,000 is 500.", say="“What is halfway between 0 and 1,000?”", ell="Teach “halfway = in the middle”. Point to the middle of a ruler.", tier2="Fold a paper strip labeled 0 and 1,000 in half.", watch="Saying 50. Response: “Half of 1,000. 500 + 500 = 1,000.”"),
    _gd(intro='In this problem we divide 1,000 by 5.', steps=['Say 10 hundreds ÷ 5.', '10 ÷ 5 = 2.', '2 hundreds = 200.'], tools=[{'k': 'barmodel', 'mode': 'share', 'total': 1000, 'groups': 5, 'each': 200}], point="Divide to share equally: 1,000 ÷ 5.", say="“Share 1,000 into 5 equal parts.”", ell="Frame: “1,000 shared into 5 is ___.”", tier2="Use 10 hundred flats shared into 5 groups.", watch="Answering 500 or 5. Response: “5 groups of what make 1,000?”", stuck="Gate: if this is not secure, practice 1,000 ÷ 10, 10,000 ÷ 10, 1,000 ÷ 2 first."),
    _gd(intro='In this problem we count the intervals.', steps=['Put a finger on 0.', 'Count each gap, not each mark.', 'There are 5 gaps.'], tools=[{'k': 'numberline', 'from': 0, 'to': 1000, 'step': 200, 'labels': 'ends'}], point="Count intervals (gaps), not marks.", say="“Point to each gap. How many gaps?”", ell="Teach “interval = gap”. Students point and say “gap” for each one.", tier2="Draw a jump arc over each gap, then count the arcs.", watch="Counting 6 marks. Response: “Count the jumps, not the tick marks.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro='In this lesson we will find what each interval is worth. Then we read numbers on a number line to 10,000.', point="One interval = the difference ÷ the number of intervals. Find it first, then every point is easy.", ell="Pre-teach 3 words only: interval, difference, midpoint. Point to the gap, the ends and the middle as you say each word.", student="“The difference is ___. There are ___ intervals. Each interval is worth ___.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: sweep a finger across one interval on a big line before any calculation. Keep the labeled line up all lesson.")
for p, g in zip(L["ido"], [
    _gd(intro='In this problem we find each interval from 0 to 10,000.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'ends'}], point="0 to 10,000 in 10 intervals: 10,000 ÷ 10 = 1,000 each.", say="“The difference is 10,000. There are 10 intervals. Each interval is worth 1,000.”",
        steps="1. Read both ends. 2. Difference: end − start. 3. Count the gaps. 4. Divide. 5. Count on and write.", student="Students echo the full stem.",
        ell="Point to each gap as the class counts aloud.", tier2="Draw jump arcs over the gaps and number them 1 to 10.", watch="Counting 11 marks and dividing by 11. Response: “Count the gaps: 10.”"),
    _gd(intro='In this problem we read an arrow between two marks.', steps=['Each interval is 1,000.', 'The arrow is between 6,000 and 7,000.', 'It is halfway: 6,000 + 500.', '6,500.'], tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': [0, 5000, 6000, 7000, 10000], 'marks': [{'at': 6500, 'show': '?'}], 'answer': '6,500'}], point="A point between two marks: find the midpoint. 6,500 is halfway between 6,000 and 7,000.", say="“Is it on a mark? No. It is halfway. Half of 1,000 is 500.”",
        student="“Halfway between 6,000 and 7,000 is 6,500.”", ell="Gesture: two hands for the ends, then meet in the middle.", tier2="Cover the rest of the line; show only 6,000 to 7,000.",
        watch="Reading the arrow as 7,000. Response: “Is the arrow on the mark or halfway?”"),
    _gd(intro='In this problem we find each interval from 3,000 to 4,000.', steps=['The difference is 1,000.', 'Count the gaps: 5.', '1,000 ÷ 5 = 200.', 'Count on in 200s.'], tools=[{'k': 'numberline', 'from': 3000, 'to': 4000, 'step': 200, 'labels': 'ends'}], point="Not every line goes up in 1,000s or 100s: 1,000 ÷ 5 = 200.", say="“Difference 1,000. 5 intervals. 1,000 ÷ 5 = 200.”", student="“There are 5 intervals. Each is worth 200.”",
        ell="Choral then partner: say the full stem before writing.", tier2="Use 10 hundred flats: share into 5 groups of 2.", watch="Writing 3,100, 3,200 … (assuming 100s). Response: “Divide first.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro='In this problem we read two arrows from 8,000 to 9,000.', steps=['Read the labels: 8,000, 8,200.', 'Each interval is 200.', '8,600 is on a mark.', '8,100 is halfway to 8,200.'], tools=[{'k': 'numberline', 'from': 8000, 'to': 9000, 'step': 200, 'labels': 'all', 'marks': [8100, 8600]}], point="Read the labels to find the interval (200), then find a midpoint (8,100).", say="“The labels go up in 200. Half of 200 is 100.”",
        ell="Partner frame: “Each interval is ___. The arrow is at ___.”", tier2="Count on in 200s with a finger touching each mark.", watch="Reading 8,100 as 8,200. Response: “Is it on the mark or between?”"),
    _gd(intro='In this problem we check Khadija. Khadija divides 500 by 6.', steps=['Count the gaps: 5, not 6.', '500 ÷ 5 = 100.', 'Count on in 100s.'], tools=[{'k': 'numberline', 'from': 5000, 'to': 5500, 'step': 100, 'labels': 'ends'}], point="Khadija's mistake: count the intervals (5), not the marks (6). 500 ÷ 5 = 100.", say="“Khadija counted 6. What did Khadija count?”", student="“Khadija counted the marks. There are 5 intervals.”",
        ell="Contrast words: “marks” (point to the lines) and “gaps” (sweep between).", tier2="Number each gap 1 to 5 above the line.", watch="500 ÷ 6. Response: “6 marks make only 5 gaps.”"),
    _gd(intro='In this problem we draw arrows to 3,000 and 7,000.', steps=['Each interval: 10,000 ÷ 10 = 1,000.', 'Count 3 jumps from 0: 3,000.', 'Count 7 jumps from 0: 7,000.'], tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': 'ends'}], point="Place numbers: count the intervals from 0.", say="“Each interval is 1,000. Count the jumps: 1,000, 2,000, 3,000.”", ell="Students say each number as they touch each mark.",
        tier2="Label each mark lightly in pencil first.", watch="Putting 3,000 on the 4th mark (counting 0 as one). Response: “Start at 0. Jump.”"),
    _gd(intro='In this problem we find the midpoint of 3,000 and 4,000.', steps=['The difference is 1,000.', 'Half of 1,000 is 500.', '3,000 + 500 = 3,500.'], tools=[{'k': 'numberline', 'from': 3000, 'to': 4000, 'step': 500, 'labels': 'all'}], point="Midpoint of 3,000 and 4,000: half of the difference, 3,500.", say="“Difference 1,000. Half is 500. 3,000 + 500.”", ell="Frame: “Halfway between ___ and ___ is ___.”",
        tier2="Fold a strip labeled 3,000 and 4,000.", watch="Answering 3,000 + 1,000 = 4,000 or 350. Response: “Half of one interval.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro='In this problem we read two arrows.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 1000, 'labels': [0, 5000, 10000], 'marks': [2000, 8000]}], point="0 to 10,000 in 10 intervals: 1,000 each.", steps="1. Read both ends. 2. Count the gaps: 10. 3. 10,000 ÷ 10 = 1,000. 4. Count on to each arrow.",
        tell="“Use 5,000 in the middle to help you.”", ell="Frame: “The arrow is at ___.”", tier2="Count the jumps out loud, touching each mark.",
        watch="Writing 2 and 8. Response: “Each jump is 1,000.”"),
    _gd(intro='In this problem each interval is 100.', tools=[{'k': 'numberline', 'from': 1000, 'to': 2000, 'step': 100, 'labels': 'ends', 'marks': [1600]}], point="1,000 to 2,000 in 10 intervals: 100 each.", steps="1. Difference: 2,000 − 1,000 = 1,000. 2. 10 gaps. 3. 1,000 ÷ 10 = 100. 4. Count on from 1,000.",
        tell="“The line starts at 1,000, not 0.”", ell="Read the ends aloud: “one thousand, two thousand”.", tier2="Write 100 above each jump first.",
        watch="Writing 600 (counting from 0). Response: “Start at 1,000.”"),
    _gd(intro='In this problem we fill the boxes in 1,000s.', tools=[{'k': 'numberline', 'from': 5000, 'to': 10000, 'step': 1000, 'labels': 'ends'}], point="Fill in the 1,000s: 5,000 to 10,000, 5,000 ÷ 5 = 1,000 each.", steps="1. Difference: 10,000 − 5,000 = 5,000. 2. Count the gaps: 5. 3. 5,000 ÷ 5 = 1,000. 4. Count on from 5,000 and write each box.",
        tell="“The line starts at 5,000. Check: your last box plus one jump should make 10,000.”", ell="Count on chorally: “6,000, 7,000 …”.", tier2="Use thousand cubes: one per jump.",
        watch="Writing 5,100, 5,200, 5,300. Response: “Divide first: 5,000 ÷ 5.”"),
    _gd(intro='In this problem each interval is 500.', tools=[{'k': 'numberline', 'from': 0, 'to': 5000, 'step': 500, 'labels': 'ends', 'marks': [1500, 3500]}], point="★★ 0 to 5,000 in 10 intervals: 500 each.", steps="1. Count the gaps: 10. 2. 5,000 ÷ 10 = 500. 3. Count on in 500s to each arrow.",
        tell="“It is not 1,000s. Count the gaps first.”", ell="Frame: “Each interval is 500.”", tier2="Write 500, 1,000, 1,500 … under the marks in pencil.",
        watch="Reading 3 and 7, or 3,000 and 7,000. Response: “10 gaps make 5,000. Each is 500.”"),
    _gd(intro='In this problem each interval is 10.', tools=[{'k': 'numberline', 'from': 7100, 'to': 7200, 'step': 10, 'labels': 'ends', 'marks': [7140]}], point="★★ 7,100 to 7,200 in 10 intervals: 10 each.", steps="1. Difference: 100. 2. 10 gaps. 3. 100 ÷ 10 = 10. 4. Count on: 7,110, 7,120 …",
        tell="“Look at the ends: they are only 100 apart.”", ell="Point and count: “seven thousand one hundred and ten …”.", tier2="Cover the 7,1 and think 0 to 100.",
        watch="Writing 7,500 (steps of 100). Response: “What is the difference between the ends?”"),
    _gd(intro='In this problem we fill the boxes in 200s.', tools=[{'k': 'numberline', 'from': 2000, 'to': 3000, 'step': 200, 'labels': [2000, 2200, 3000]}], point="★★ Use the labels to find the interval: 200.", steps="1. Look at the first two labels: 2,000 and 2,200. 2. Each interval is 200. 3. Count on to fill the boxes.",
        tell="“The labels tell you the jump.”", ell="Frame: “It goes up in ___.”", tier2="Draw the jumps and write +200 on each.", watch="Writing 2,300, 2,400. Response: “Each jump is 200.”"),
    _gd(intro='In this problem we check Amna. Amna says 1,000s.', tools=[{'k': 'numberline', 'from': 0, 'to': 10000, 'step': 500, 'labels': 'ends'}], point="★★★ Amna's mistake: 20 intervals, so 10,000 ÷ 20 = 500.", steps="1. Count the gaps: 20. 2. 10,000 ÷ 20 = 500. 3. Say if Amna is correct and why.",
        tell="“Count every gap. Are there 10?”", student="“Amna is wrong. There are 20 intervals, so it goes up in 500s.”", ell="Frame: “Amna is ___ because ___.”",
        tier2="Count the gaps in 5s with a partner.", watch="Agreeing with Amna. Response: “Count the gaps: 20, not 10.”", reveals="Interval value is computed, not assumed."),
    _gd(intro='In this problem we find the missing end numbers.', tools=[{'k': 'numberline', 'from': 2200, 'to': 2600, 'step': 100, 'labels': [2400]}], point="★★★ Open: equal steps either side of 2,400.", steps="1. Choose a jump (for example 100). 2. One less jump: 2,400 − 100. 3. One more jump: 2,400 + 100.",
        tell="“The two jumps must be the same size.”", ell="Compare answers with a partner: “My jump is ___.”", tier2="Give the jump: 100.",
        watch="Unequal steps (2,300 and 2,600). Response: “Are the two gaps the same length?”", reveals="Reasoning about interval size. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro='In this problem we read the arrow.', steps=['Each interval: 5,000 ÷ 5 = 1,000.', 'Count 3 jumps from 0.', 'The arrow is at 3,000.'], tools=[{'k': 'numberline', 'from': 0, 'to': 5000, 'step': 1000, 'labels': 'ends', 'marks': [3000]}], point="0 to 5,000 in 5 intervals: 1,000 each, the arrow is at 3,000.", ell="Read the question aloud.", tier2="Allow students to draw the jumps.",
        watch="Writing 3 or 300. Response: “Each jump is 1,000.”", reveals="Difference ÷ intervals, then count on."),
    _gd(intro='In this problem we find halfway between 2,000 and 3,000.', steps=['The difference is 1,000.', 'Half is 500.', '2,000 + 500 = 2,500.'], tools=[{'k': 'numberline', 'from': 2000, 'to': 3000, 'step': 500, 'labels': 'ends'}], point="Halfway between 2,000 and 3,000 is 2,500.", ell="Frame on the board: “Halfway between ___ and ___ is ___.”", tier2="Allow a paper strip to fold.",
        watch="Writing 2,050 or 2,000.5. Response: “Half of 1,000 is 500.”", reveals="Midpoint of an interval. Students who miss it need the instructional assistant pre-teach."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov).
L["warm4"] = [
    dict(q='<p class="big">7 × 6 =</p>', a="42", slide="7 × 6 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Circle the <b>greater</b> fraction.<div class="vis">{fbars([R(8, 3, nb=1, lab=(3, 8)), R(8, 5, nb=1, fill=C2, lab=(5, 8))], unit=150, h=36)}</div>',
         a="5/8", slide="Circle the greater fraction: 3/8 or 5/8.", strand="Fractions", when="last month"),
    dict(q=f'Round 460 to the nearest 100.<p class="frame">{BOX}</p>', a="500", slide="Round 460 to the nearest 100.", strand="Rounding", when="last week"),
    dict(q=f'Find the total.<div class="vis">{coins_svg([100, 50, 25])}</div><p class="frame">QR {BOX} and {BOX} dh</p>', a="QR 1 and 75 dh",
         slide="Find the total: QR 1, 50 dh and 25 dh.", strand="Money", when="last term"),
]
L["student_intro"] = "In this lesson we will find what each interval is worth. Then we read numbers on a number line to 10,000."

# Visual / concrete support card for every problem (27 Nov), appended to each problem's note.
SP = lambda c, v, say, ideas, tools: dict(concrete=c, visual=v, say=say, ideas=ideas, tools=tools)
NLS = lambda a, b, st, marks=(), labels="ends": {"k": "numberline", "from": a, "to": b, "step": st, "labels": labels, **({"marks": list(marks)} if marks else {})}
SH = lambda t, g: {"k": "barmodel", "mode": "share", "total": t, "groups": g, "each": "?", "answer": t // g}


def IV(a, b, n, say, ideas, marks=(), extra=()):
    """support card: a line from a to b with n intervals."""
    d, st = b - a, (b - a) // n
    return SP([f"Make a floor number line with tape: {a:,} at one end, {b:,} at the other.", f"Put {n} equal steps between them. Walk them and count the gaps: {n}.",
               f"{d:,} ÷ {n} = {st:,}. Say the number at each step."],
              [f"Draw jump arcs over the {n} gaps.", f"Write {st:,} on each jump.", "Count on from the start."], say, ideas,
              [NLS(a, b, st, marks), SH(d, n), *extra])


_SUP = {
    "prereq": [
        SP(["Fold a paper strip labeled 0 and 1,000 in half.", "The fold is halfway: 500."], ["Draw a line from 0 to 1,000.", "Mark the middle: 500."],
           "“Halfway is in the middle. 500 + 500 = 1,000.”", "Find halfway between 0 and 10 first: 5.", [NLS(0, 1000, 500, labels="all")]),
        SP(["Take 10 hundred flats (1,000).", "Share them into 5 groups.", "Each group has 2 flats: 200."], ["Draw a bar of 1,000 in 5 equal parts.", "Write 200 in each part."],
           "“1,000 shared into 5 equal parts is 200 each.”", "Do 10 ÷ 5 = 2 first.", [SH(1000, 5)]),
        SP(["Walk a floor line from 0 to 1,000 with 5 big steps.", "Count the steps, not the marks: 5."], ["Draw an arc over each gap.", "Count the arcs: 5."],
           "“An interval is a gap. Count the gaps, not the marks.”", "Put a finger in each gap.", [NLS(0, 1000, 200)]),
    ],
    "ido": [
        IV(0, 10000, 10, "“The difference is 10,000. 10 intervals. Each is 1,000.”", "Use 10 thousand cubes, one per jump."),
        SP(["Make a floor line from 6,000 to 7,000.", "Stand halfway.", "Half of 1,000 is 500: 6,500."], ["Draw only the part from 6,000 to 7,000.", "Mark the middle: 6,500."],
           "“The arrow is halfway between 6,000 and 7,000.”", "Fold a strip labeled 6,000 and 7,000.", [NLS(6000, 7000, 500, [6500], "all")]),
        IV(3000, 4000, 5, "“1,000 ÷ 5 = 200. Count on in 200s.”", "Share 10 hundred flats into 5 groups."),
    ],
    "wedo": [
        IV(8000, 9000, 5, "“Each interval is 200. 8,100 is halfway to 8,200.”", "Count on in 200s, then find half of 200.", [8100, 8600]),
        IV(5000, 5500, 5, "“6 marks make 5 gaps. 500 ÷ 5 = 100.”", "Number each gap 1 to 5."),
        IV(0, 10000, 10, "“Each jump is 1,000. Count 3 jumps, then 7 jumps.”", "Walk the jumps on a floor line.", [3000, 7000]),
        SP(["Fold a strip labeled 3,000 and 4,000 in half.", "The fold is 3,500."], ["Draw a line from 3,000 to 4,000.", "Mark the middle."],
           "“Half of 1,000 is 500. 3,000 + 500 = 3,500.”", "Find halfway between 3 and 4 tens first: 35.", [NLS(3000, 4000, 500, [3500], "all")]),
    ],
    "youdo": [
        IV(0, 10000, 10, "“Each jump is 1,000. Use 5,000 to help.”", "Count the jumps aloud.", [2000, 8000]),
        IV(1000, 2000, 10, "“Start at 1,000. Each jump is 100.”", "Write 100 over each jump first.", [1600]),
        IV(5000, 10000, 5, "“5,000 ÷ 5 = 1,000. Count on from 5,000.”", "Use thousand cubes, one per jump."),
        IV(0, 5000, 10, "“10 gaps make 5,000. Each gap is 500.”", "Count in 500s: 500, 1,000, 1,500.", [1500, 3500]),
        IV(7100, 7200, 10, "“The ends are 100 apart. Each gap is 10.”", "Think 0 to 100 first.", [7140]),
        IV(2000, 3000, 5, "“2,000 to 2,200 is one jump: 200.”", "Draw +200 on each jump."),
        IV(0, 10000, 20, "“20 gaps, not 10. 10,000 ÷ 20 = 500.”", "Count the gaps in 5s with a partner."),
        SP(["Make a floor line with 2,400 in the middle.", "Take 1 step back and 1 step forward. The steps must be the same.", "Say the numbers for a step of 100: 2,300 and 2,500."],
           ["Draw 2 equal jumps from 2,400.", "Write the jump on each: +100 and −100."], "“The 2 gaps must be the same size.”", "Give the jump: 100.", [NLS(2200, 2600, 100, [2400], "all")]),
    ],
    "exit": [
        IV(0, 5000, 5, "“5,000 ÷ 5 = 1,000. Count 3 jumps.”", "Exit ticket: support only after the student tries alone.", [3000]),
        SP(["Fold a strip labeled 2,000 and 3,000 in half."], ["Mark the middle of the line."], "“Half of 1,000 is 500.”", "Exit ticket: support only after the student tries alone.",
           [NLS(2000, 3000, 500, [2500], "all")]),
    ],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] += _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we multiply 7 by 6.", steps=["Read 7 × 6.", "Use 5 × 6 = 30.", "Add 2 more 6s: 42."],
        point="7 × 6 is 7 groups of 6.", ell="Frame: “7 × 6 = ___.”", tier2="Give a multiplication chart, 7s column.",
        watch="Writing 13 (7 + 6). Response: “7 groups of 6.”", tools=[{"k": "multchart", "col": 7, "hit": [6, 7]}, {"k": "array", "rows": 7, "cols": 6, "split": 5, "showTotal": True}],
        support=SP(["Make 7 rows of 6 counters.", "Count 5 rows: 30. Add 2 rows: 42."], ["Draw 7 rows of 6 dots.", "Ring 5 rows."], "“5 sixes and 2 more sixes.”",
                   "Count in 6s on fingers.", [{"k": "equalgroups", "groups": 7, "each": 6}])),
    _gd(intro="In this box we compare 2 fractions.", steps=["Both are eighths.", "Count the shaded parts: 3 and 5.", "5 eighths is more: circle it."],
        point="Same size parts: more parts is the greater fraction.", ell="Frame: “5 eighths is greater than 3 eighths.”", tier2="Give eighths fraction strips.",
        watch="Circling 3 eighths. Response: “Which bar has more shaded?”", tools=[{"k": "fractionbar", "den": 8, "shaded": 5}, {"k": "fractionbar", "den": 8, "shaded": 3}],
        support=SP(["Take 2 eighths strips.", "Shade 3 on one and 5 on the other.", "Lay them side by side."], ["Look at the 2 bars in the box.", "Which shaded part is longer?"],
                   "“The parts are the same size, so 5 parts is more than 3 parts.”", "Count the shaded parts aloud.", [{"k": "fractionbar", "den": 8, "shaded": 5}])),
    _gd(intro="In this box we round to the nearest 100.", steps=["460 is between 400 and 500.", "Look at the tens: 6.", "6 tens is past halfway: 500."],
        point="We find the closer hundred; 450 is halfway.", ell="Frame: “460 is closer to ___.”", tier2="Give a number line from 400 to 500.",
        watch="Writing 400 or 460. Response: “Is 460 before or after 450?”", tools=[NLS(400, 500, 10, [450, 460])],
        support=SP(["Walk a floor number line from 400 to 500.", "Stand on 460. Which end is closer?"], ["Draw a line from 400 to 500.", "Mark 450 and 460."],
                   "“460 is past 450, so it rounds to 500.”", "Round 60 to the nearest 100 first.", [NLS(400, 500, 10, [460], "all")])),
    _gd(intro="In this box we count money.", steps=["Count the note: QR 1.", "Count the coins: 50 dh and 25 dh is 75 dh.", "Write QR 1 and 75 dh."],
        point="Count the notes first, then the coins. 100 dh make QR 1.", ell="Frame: “QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 76 or QR 3. Response: “Count the QR first, then the dh.”", tools=[{"k": "coins", "bills": [1], "coins": [50, 25], "grade": "Grade 2"}],
        support=SP(["Put out a QR 1 note, a 50 dh coin and a 25 dh coin.", "Count the coins: 50, 75.", "QR 1 and 75 dh."], ["Draw the note and the coins.", "Write QR under the note and dh under the coins."],
                   "“Notes are riyals. Coins are dirhams.”", "Count only the coins first.", [{"k": "coins", "bills": [1], "coins": [50, 25], "grade": "Grade 2"}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Numbers to 10,000 are Grade 4 (4.NBT.A.2)."
