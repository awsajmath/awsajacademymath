"""G1 · 10s and 1s on the number line to 100.
Sources: WRM Y2 Autumn Block 1 Step 10 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: one big number line from one 10 to the next (or across a 10)
with every 1 marked, write-in boxes under the marks and orange arrows."""
import svg
import re
from lessons import BOX, SBOX, coins_svg, lines, yes_no, choices, _gd as _gd0
from defs._w07_g1 import nl, eq, eqs, trk, dot_mix, shape_row, RED, BLUE

def _gd(**k):
    """steps written as one "1. ... 2. ..." string become a list (one step per line in the guide)."""
    st = k.get("steps")
    if isinstance(st, str) and st.startswith("1. "):
        parts, rest, n = [], st[3:], 2
        while True:
            m = re.search(rf"\s{n}\.\s+(?!\d\.\s)(?=\S)", rest)
            if not m: break
            parts.append(rest[:m.start()].strip()); rest = rest[m.end():]; n += 1
        k["steps"] = parts + [rest.strip()]
    return _gd0(**k)

W = dict(W=700, fs=24)
STEM = "It is between {S} and {S}. It is {B}."

L = dict(
    id="G1_10s_and_1s_on_the_number_line_to_100", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "cube"],
    grade="Grade 1",
    title="10s and 1s on the number line to 100",
    ican="I can read and place numbers on a number line that counts in 1s.",
    ccss="1.NBT.A.1, 2.MD.B.6",
    wrm="WRM Year 2 · Autumn Block 1 · Step 10",
    warm_domains=["Add", "Time", "Data", "Shapes"],
    warm=[
        dict(low=dict(q=f'<p class="big">4 + 5 + 1 = {SBOX}</p>', a="10", slide="4 + 5 + 1 = ___"),
             high=dict(q=f'<p class="big">7 + 6 + 3 = {SBOX}</p>', a="16", slide="7 + 6 + 3 = ___")),
        dict(low=dict(q=f'Which month comes first in the year?{choices(["January", "March"])}', a="January", slide="Which month comes first in the year: January or March?"),
             high=dict(q=f'What month is 2 months after August?{choices(["September", "October"])}', a="October", slide="What month is 2 months after August: September or October?")),
        dict(low=dict(q=f'How many <b>red</b> counters? <div class="vis">{dot_mix([RED, BLUE, RED, RED, BLUE, RED, BLUE, BLUE, RED], r=13)}</div> {SBOX}', a="5", slide="How many red counters?"),
             high=dict(q=f'How many counters in all? <div class="vis">{dot_mix([BLUE, RED, BLUE, BLUE, RED, BLUE, RED, BLUE, BLUE, RED, BLUE, RED], r=13, per=6)}</div> {SBOX}', a="12", slide="How many counters in all?")),
        dict(low=dict(q=f'A ball is the shape of a{choices(["sphere", "cube"])}', a="sphere", slide="A ball is the shape of a: sphere or cube?"),
             high=dict(q=f'A can of juice is the shape of a{choices(["cylinder", "cone"])}', a="cylinder", slide="A can of juice is the shape of a: cylinder or cone?")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([57, 58, 59, None], cell=50, h=48, fs=23)}</div>', a="60", slide="57, 58, 59, ___"),
        dict(q=f'What number is the arrow pointing to?<div class="vis">{nl(0, 100, 10, labels=[0, 50, 100], arrows=[(70, "")], W=460, fs=20)}</div><p class="frame">It is {BOX}</p>', a="70",
             slide="0 to 100 in 10s. What number is the arrow pointing to?"),
        dict(q=f'How many intervals (gaps) from 30 to 40?<div class="vis">{nl(30, 40, 10, W=460, fs=20)}</div><p class="frame">{BOX} intervals</p>', a="10", slide="How many intervals from 30 to 40?"),
    ],
    intro=dict(
        vocab=[("interval", "the gap between two marks"), ("start, end", "the first and last numbers"), ("count on", "keep counting in 1s")],
        svg=nl(50, 60, 10, labels="all", W=620, fs=22),
        rule="Read the start and the end. Between two 10s, each interval is worth 1. Count on in 1s.",
        stem="The start is ___. The end is ___. Each interval is worth 1. It is ___.",
    ),
    ido=[
        dict(prompt="Fill in the number line.", svg=nl(20, 30, 10, labels=[20, 21, 22, 25, 30], boxes=[23, 24, 26, 27, 28, 29], **W),
             a="23, 24 · 26, 27, 28, 29",
             notes="SAY: 'This line goes from 20 to 30. There are 10 intervals. Each one is worth 1.' DO: Finger on 22, count on: 23, 24. Then from 25: 26, 27, 28, 29. Check: the next mark is 30."),
        dict(prompt="What number is the arrow pointing to?", svg=nl(40, 50, 10, arrows=[(47, None)], **W), work=eq(STEM), a="Between 40 and 50. It is 47.",
             notes="THINK ALOUD: 'Start 40, end 50. Each interval is 1. The arrow is between 40 and 50. I start at 40 and count on: 41, 42 ... 47.' Touch every mark."),
    ],
    wedo=[
        dict(prompt="What numbers are the arrows pointing to?", svg=nl(70, 80, 10, arrows=[(72, None), (78, None)], **W), work=eq("The arrows show {B} and {B}."), a="72 and 78",
             notes="Choral: start and end. ASK: 'Which 10 is 72 closer to?' (count on from 70). 'For 78, count back from 80: 79, 78.' Partners check."),
        dict(prompt="Tiny says the arrow is on 58. What mistake has Tiny made?", svg=nl(28, 38, 10, arrows=[(31, "")], **W), work=eq("The arrow is on {B}.") + lines(1),
             a="Tiny counted in 10s. Each interval is 1, so the arrow is on 31.",
             notes="ASK: 'What are the start and end? So is each interval 10 or 1?' Count on from 28: 29, 30, 31. SAY: 'Tiny counted 38, 48, 58. That is counting in 10s.'"),
        dict(prompt="Fill in the number line.", svg=nl(45, 55, 10, labels=[45, 46, 47, 50, 55], boxes=[48, 49, 51, 52, 53, 54], **W),
             a="48, 49 · 51, 52, 53, 54",
             notes="ASK: 'Where is the 10 on this line?' (50, in the middle). Partners: A counts on from 47, B writes. Swap after 50. Then show a 54 to 64 line: 'Why is 54 in a different place?' (The start is different.)"),
        dict(prompt="Draw arrows to show sixty-one and sixty-eight.", svg=nl(60, 70, 10, room=58, draw=True, **W),
             a="61: 1 mark after 60. 68: 2 marks before 70.",
             notes="Read the words together. Write the numerals first: 61, 68. ASK: 'Is 68 closer to 60 or 70?' Count back from 70: 69, 68. Draw the arrow on the mark, not in a gap."),
    ],
    youdo=[
        dict(stars=1, prompt="Fill in the number line.", svg=nl(30, 40, 10, labels=[30, 31, 32, 35, 40], boxes=[33, 34, 36, 37, 38, 39], **W),
             a="33, 34 · 36, 37, 38, 39"),
        dict(stars=1, prompt="What number is the arrow pointing to?", svg=nl(80, 90, 10, arrows=[(83, None)], **W), work=eq(STEM), a="Between 80 and 90. It is 83."),
        dict(stars=1, prompt="What number is the arrow pointing to?", svg=nl(10, 20, 10, arrows=[(16, None)], **W), work=eq(STEM), a="Between 10 and 20. It is 16."),
        dict(stars=2, prompt="Fill in the number line.", svg=nl(34, 44, 10, labels=[34, 35, 39, 44], boxes=[36, 37, 38, 40, 41, 42, 43], **W),
             a="36, 37, 38 · 40, 41, 42, 43"),
        dict(stars=2, prompt="Draw arrows to show 25, 29 and 30.", svg=nl(24, 34, 10, room=58, draw=True, **W),
             a="25: 1 mark after 24. 29: 5 marks after 24. 30: 6 marks after 24."),
        dict(stars=2, prompt="What numbers are the arrows pointing to?", svg=nl(90, 100, 10, arrows=[(91, None), (96, None)], **W), work=eq("The arrows show {B} and {B}."),
             a="91 and 96"),
        dict(stars=3, prompt="Tiny says the arrow is on 45. Is Tiny correct?", svg=nl(15, 25, 10, arrows=[(18, "")], **W),
             work=yes_no() + eq("The arrow is on {B}."), a="No. Each interval is 1, not 10. The arrow is on 18."),
        dict(stars=3, prompt="Draw arrows to show eighty, eighty-three and eighty-seven.", svg=nl(78, 88, 10, room=58, draw=True, **W),
             a="80: 2 marks after 78. 83: 5 marks after 78. 87: 1 mark before 88."),
    ],
    exit=[
        dict(wide=True, prompt="What number is the arrow pointing to?", svg=nl(50, 60, 10, arrows=[(53, None)], **W), work=eq("The arrow is on {B}."), a="53"),
        dict(wide=True, prompt="Draw an arrow to show fifty-nine.", svg=nl(55, 65, 10, room=58, draw=True, **W), work=eq("59 is between {S} and {S}."),
             a="4 marks after 55 (1 mark before 60). 59 is between 50 and 60."),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 10 · 10s and 1s on the number line to 100"
L["guide_url"] = "https://drive.google.com/file/d/1Vtl5S_F_whp9zx7mHuQMDI3RmX9LOU4h/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Between two 10s the number line is split into 1s, so to read a mark we read the start and end, then count on in 1s: “The start is ___, the end is ___. Each interval is worth 1. It is between ___ and ___, so it is ___.”</p>
<div class="dnm"><b>Do not miss:</b> read the start and the end first. On a 30 to 40 line each interval is 1, not 10.</div>
<h4>Key model</h4><p>One number line from one 10 to the next, every 1 marked. Then lines that do not start at a 10 (12 to 22).</p>
<h4>Avoid</h4><p>Estimating a number with no mark (that is the next lesson). Lines in 10s from 0 to 100 (that was last week).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shape, add, count in 10s, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on across a 10: 57, 58, 59, 60.</li><li>Read a 0 to 100 line in 10s: 70.</li><li>Count the intervals from 30 to 40: 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say the start, the end and how many intervals, stop. Label a 0 to 100 line in 10s together first (the TA pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>start, end</b> = the first and last numbers</li><li><b>count on</b> = keep counting in 1s</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start? What is the end?”</li><li>“Is each interval worth 10 or 1?”</li><li>“Which two 10s is it between? Count on in 1s from ___.”</li></ul>
<h4>Routine</h4><p>Read start and end, say “each is 1”, find the two 10s, count on. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show 0 to 100 in 10s; ask what is inside 50 to 60.</li><li>Zoom in: ten 1s between two 10s.</li><li>Fill a line from 20 to 30.</li><li>Read an arrow: count on from the 10.</li><li>Say it: a line can start at any number (We Do: 28 to 38, 45 to 55).</li></ol>
<h4>Watch for</h4><ul><li><b>Reads each mark as 10:</b> “Start and end are 40 and 50. So each interval is 1.”</li><li><b>Labels the gap, not the mark:</b> “The number lives on the mark. Touch it and say it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the start, the end and the arrow; partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Tiny counts in 10s (58):</b> “Check the start and end first. 28 to 38 is 10 jumps of 1.”</li><li><b>Thinks every line starts at 0:</b> “Read the labels. This line starts at 45.”</li></ul>
<h4>If stuck</h4><p>Go back to a 0 to 10 line, then a line from one 10 to the next, then a line like 45 to 55.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 100 square and a long number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: fill a 1s line and read an arrow on a marked 1. Leave the number words and Tiny until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The arrow is on 53. Shows: reads a 1s arrow between two 10s.</li><li>Fifty-nine: 4 marks after 55. Shows: places a number word on a line that does not start at a 10.</li></ul>
<h4>Show call</h4><p>Show a 60 to 70 line in 1s and a 0 to 100 line in 10s, each with an arrow on the 4th mark: “What is each interval worth? Read the start and end first.” (64 and 40)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The start is ___. The end is ___. Each interval is worth 1.” “It is between ___ and ___. It is ___.”</p><h4>Support</h4><p>A 100 square and a long number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a 100 square and a number line.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: interval, start and end, count on.", point="Between two 10s there are ten 1s. Read the start and end, then count on in 1s.",
                       ell="Pre-teach 3 words only: interval, start / end, count on. Point to a gap: “interval”; to each end: “start”, “end”.",
                       student="“The start is 50. The end is 60. Each interval is worth 1.” Rehearse: choral, partner, on your own.",
                       tier2="Finger on each mark while counting. Keep a long 1s line on the desk.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count on from 57.", point="Count on across a 10.", say="“57, 58, 59 ... what comes next?”", ell="Frame: “After 59 comes ___.”", tier2="Point along a 100 square.",
        watch="Writing 50. Response: “59, then a new ten: sixty.”"),
    _gd(intro="In this problem we read a number line that counts in 10s.", point="Read a 0 to 100 line in 10s (last week).", say="“Count the marks in 10s: 10, 20 ...”", ell="Count in 10s chorally, a finger on each mark.",
        tier2="Write the missing 10s under the marks first.", watch="Writing 7. Response: “Each interval here is 10. Count in 10s.”",
        stuck="Gate: if the 10s line is not secure, label a 0 to 100 line in 10s together before the lesson."),
    _gd(intro="In this problem we count the intervals from 30 to 40.", point="Count the intervals, not the marks.", say="“How many gaps from 30 to 40?”", ell="Teach “interval”: a gap. Frame: “There are ___ intervals.”",
        tier2="Color each gap as you count it.", watch="Writing 11 (counted the marks). Response: “Count the gaps between the marks.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we fill in a number line from 20 to 30.", point="Fill a 1s line from one 10 to the next.", say="“From 20 to 30 there are ten 1s.”", student="“After 22 comes 23.”",
        ell="Read each number aloud; students echo.", tier2="Students write on a printed line with a counter to move.",
        watch="Writing 30, 40 in the boxes (counting in 10s). Response: “Start 20, end 30. Each jump is 1.”"),
    _gd(intro="In this problem we read the number at the arrow.", point="Read an arrow: find the two 10s, count on in 1s.", say="“Start at 40. Count on: 41, 42 ... 47.”", student="“It is between 40 and 50. It is 47.”",
        ell="Point to 40, then to the arrow. Frame: “It is between ___ and ___.”", tier2="Touch each mark with a finger while counting.",
        watch="Saying 46 (counted from the wrong mark). Response: “40 is the start. The first jump lands on 41.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we read 2 arrows between 70 and 80.", point="Read two arrows: count on from 70, or back from 80.", say="“Is 78 nearer to 70 or 80?”", student="“The arrows show 72 and 78.”",
        ell="Teach “count back” with a hand moving left.", tier2="Cover one arrow while reading the other.",
        watch="Writing 82 for 72. Response: “Count on from 70: 71, 72.”"),
    _gd(intro="In this problem we check Tiny. Tiny says the arrow is on 58.", point="Tiny carries the 10s rule to a 1s line.", say="“Is each interval 10 or 1? How do you know?”", student="“Tiny is wrong. The arrow is on 31.”",
        ell="Frame: “Tiny counted in 10s. Each interval is 1.”", tier2="Count on aloud with the class from 28.",
        watch="Agreeing with Tiny. Response: “The line ends at 38. Can 58 be on it?”"),
    _gd(intro="In this problem we fill in a number line that crosses 50.", point="Fill a line that crosses a 10.", say="“Where is the 10 on this line?”", student="“After 49 comes 50.”",
        ell="Partners: A says, B writes.", tier2="Give a 100 square to copy from.",
        watch="Writing 410 after 49. Response: “49, then a new ten: 50.”"),
    _gd(intro="In this problem we draw arrows for 61 and 68.", point="Place a number word on a 1s line.", say="“Write the numeral first. Then find the two 10s.”", student="“68 is 2 before 70.”",
        ell="Read the words together; match “sixty” to 60.", tier2="Label all the marks first, then draw the arrows.",
        watch="Arrow in a gap. Response: “The number lives on the mark.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we fill in a number line from 30 to 40.", point="Fill a 1s line from 30 to 40.", steps="1. Read start 30, end 40. 2. Each interval is 1. 3. Count on from 32: 33, 34. 4. Count on from 35 to 39.",
        tell="“Your last box must be 1 less than 40.”", ell="Read the given numbers aloud first.", tier2="Use a 100 square row 31 to 40.",
        watch="Writing 50, 60. Response: “Start 30, end 40. Count in 1s.”"),
    _gd(intro="In this problem we read the arrow between 80 and 90.", point="Read an arrow between 80 and 90.", steps="1. Start 80, end 90. 2. Each interval is 1. 3. Count on from 80 to the arrow: 81, 82, 83.",
        tell="“Count the jumps, not the marks: the first jump lands on 81.”", ell="Frame: “It is between 80 and 90. It is ___.”",
        tier2="Touch each mark with a pencil.", watch="Writing 84. Response: “Do not count 80. Start counting at 81.”"),
    _gd(intro="In this problem we read the arrow between 10 and 20.", point="Read an arrow between 10 and 20.", steps="1. Start 10, end 20. 2. Is it nearer 10 or 20? 3. Count back from 20: 19, 18, 17, 16.",
        tell="“Near the end? Count back from 20.”", ell="Gesture back for “count back”.", tier2="Label the marks under the line first.",
        watch="Writing 61. Response: “Sixteen is 1 ten and 6 ones: 16.”"),
    _gd(intro="In this problem we fill in a number line from 34 to 44.", point="★★ A line that does not start at a 10.", steps="1. Read the numbers you have. 2. Count on from 35: 36, 37, 38. 3. 39 is there. 4. Count on from 39 to 43.",
        tell="“The 10 is inside the line. After 39 comes 40.”", ell="Read the line aloud with a partner.", tier2="Give a 100 square row to copy.",
        watch="Writing 310 after 39. Response: “39, then a new ten: 40.”"),
    _gd(intro="In this problem we draw arrows for 25, 29 and 30.", point="★★ Place numbers: count on from the start.", steps="1. Start 24, end 34. 2. 25 is 1 jump. 3. 29 is 5 jumps. 4. 30 is 6 jumps.",
        tell="“Write the number above each arrow.”", ell="Frame: “25 is ___ marks after 24.”", tier2="Label every mark lightly first.",
        watch="Putting 30 at the end (thinks lines end on a 10). Response: “The end is 34. Find 30 inside.”"),
    _gd(intro="In this problem we read 2 arrows between 90 and 100.", point="★★ Read two arrows near 100.", steps="1. Start 90, end 100. 2. First arrow: 1 jump, 91. 3. Second arrow: count back from 100, 99, 98, 97, 96.",
        tell="“Near 100? Count back.”", ell="Frame: “The arrows show ___ and ___.”", tier2="Cover one arrow at a time.",
        watch="Writing 910. Response: “Ninety-one: 9 tens and 1 one, 91.”"),
    _gd(intro="In this problem we check Tiny. Tiny says the arrow is on 45.", point="★★★ Spot the 10s mistake.", steps="1. Start 15, end 25. 2. Each interval is 1. 3. Count on: 16, 17, 18.",
        tell="“Can 45 be on a line that ends at 25?”", ell="Frame: “Tiny is not correct. The arrow is on ___.”", tier2="Count on aloud with a partner.",
        watch="Agreeing with Tiny. Response: “Read the end. Is 45 more than 25?”", reveals="Checks the start and end before reading. Skip if overloaded."),
    _gd(intro="In this problem we draw arrows for 80, 83 and 87.", point="★★★ Place number words.", steps="1. Write the numerals: 80, 83, 87. 2. Start 78: 80 is 2 jumps. 3. 83 is 5 jumps. 4. 87 is 1 before 88.",
        tell="“Write the numerals before you draw.”", ell="Read the words together; underline “eighty”.", tier2="Label every mark first.",
        watch="Arrow for 83 on 88 (reads “eighty” as the end). Response: “Eighty-three: 8 tens 3 ones.”", reveals="Reads number words and places them. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we read the arrow between 50 and 60.", point="Read a 1s arrow between two 10s.", reveals="53. Counts on from 50 in 1s.", ell="Read the task aloud once.",
        tier2="No prompting; a finger to touch the marks is fine.", watch="Writing 80 (counted in 10s). Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we draw an arrow for 59.", point="Place a number word on a line that does not start at a 10.", reveals="59 drawn 4 marks after 55; between 50 and 60.",
        ell="Read “fifty-nine” aloud once.", tier2="Read aloud; no other help.", watch="Arrow on 65 or 60. Note it for tomorrow's estimating lesson."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q=f'Circle the shape with 3 sides.<div class="vis">{shape_row(["square", "triangle", "circle"], s=70)}</div>', a="the triangle (in the middle)",
         slide="Circle the shape with 3 sides.", strand="Shape", when="last term", calc=False),
    dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count in 10s.<div class="vis">{trk([30, 40, 50, None], cell=62, h=56, fs=26)}</div>', a="60", slide="Count in 10s: 30, 40, 50, ___",
         strand="Count in 10s", when="last week", calc=False),
    dict(q=f'How much money?{coins_svg([10, 5, 1, 1], grade="Grade 1")}<p class="frame">{BOX} dh</p>', a="17 dh", slide="How much money? 10 dh, 5 dh, 1 dh, 1 dh.",
         strand="Money", when="last month", calc=False),
]
for k in ("ido", "wedo", "youdo"):        # every number line here needs the whole width of the page
    for p in L[k]:
        p["wide"] = True
L["student_intro"] = "In this lesson we will read numbers on a number line. Each interval is worth 1."
