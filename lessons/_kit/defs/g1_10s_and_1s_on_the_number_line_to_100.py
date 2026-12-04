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
        dict(q=f'Write the number the arrow points to.<div class="vis">{nl(0, 100, 10, labels=[0, 50, 100], arrows=[(70, "")], W=460, fs=20)}</div><p class="frame">It is {BOX}</p>', a="70",
             slide="0 to 100 in 10s. Write the number the arrow points to."),
        dict(q=f'Count the intervals (gaps) from 30 to 40.<div class="vis">{nl(30, 40, 10, W=460, fs=20)}</div><p class="frame">{BOX} intervals</p>', a="10", slide="Count the intervals from 30 to 40."),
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
        dict(prompt="Write the number the arrow points to.", svg=nl(40, 50, 10, arrows=[(47, None)], **W), work=eq(STEM), a="Between 40 and 50. It is 47.",
             notes="THINK ALOUD: 'Start 40, end 50. Each interval is 1. The arrow is between 40 and 50. I start at 40 and count on: 41, 42 ... 47.' Touch every mark."),
    ],
    wedo=[
        dict(prompt="Write the numbers the arrows point to.", svg=nl(70, 80, 10, arrows=[(72, None), (78, None)], **W), work=eq("The arrows show {B} and {B}."), a="72 and 78",
             notes="Choral: start and end. ASK: 'Which 10 is 72 closer to?' (count on from 70). 'For 78, count back from 80: 79, 78.' Partners check."),
        dict(prompt="Tiny says the arrow is on 58. Find the mistake.", svg=nl(28, 38, 10, arrows=[(31, "")], **W), work=eq("The arrow is on {B}.") + lines(1),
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
        dict(stars=1, prompt="Write the number the arrow points to.", svg=nl(80, 90, 10, arrows=[(83, None)], **W), work=eq(STEM), a="Between 80 and 90. It is 83."),
        dict(stars=1, prompt="Write the number the arrow points to.", svg=nl(10, 20, 10, arrows=[(16, None)], **W), work=eq(STEM), a="Between 10 and 20. It is 16."),
        dict(stars=2, prompt="Fill in the number line.", svg=nl(34, 44, 10, labels=[34, 35, 39, 44], boxes=[36, 37, 38, 40, 41, 42, 43], **W),
             a="36, 37, 38 · 40, 41, 42, 43"),
        dict(stars=2, prompt="Draw arrows to show 25, 29 and 30.", svg=nl(24, 34, 10, room=58, draw=True, **W),
             a="25: 1 mark after 24. 29: 5 marks after 24. 30: 6 marks after 24."),
        dict(stars=2, prompt="Write the numbers the arrows point to.", svg=nl(90, 100, 10, arrows=[(91, None), (96, None)], **W), work=eq("The arrows show {B} and {B}."),
             a="91 and 96"),
        dict(stars=3, prompt="Tiny says the arrow is on 45. Circle Yes or No.", svg=nl(15, 25, 10, arrows=[(18, "")], **W),
             work=yes_no() + eq("The arrow is on {B}."), a="No. Each interval is 1, not 10. The arrow is on 18."),
        dict(stars=3, prompt="Draw arrows to show eighty, eighty-three and eighty-seven.", svg=nl(78, 88, 10, room=58, draw=True, **W),
             a="80: 2 marks after 78. 83: 5 marks after 78. 87: 1 mark before 88."),
    ],
    exit=[
        dict(wide=True, prompt="Write the number the arrow points to.", svg=nl(50, 60, 10, arrows=[(53, None)], **W), work=eq("The arrow is on {B}."), a="53"),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: shape, add, count in 10s, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on across a 10: 57, 58, 59, 60.</li><li>Read a 0 to 100 line in 10s: 70.</li><li>Count the intervals from 30 to 40: 10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say the start, the end and how many intervals, stop. Label a 0 to 100 line in 10s together first (the instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>interval</b> = the gap between two marks</li><li><b>start, end</b> = the first and last numbers</li><li><b>count on</b> = keep counting in 1s</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start? What is the end?”</li><li>“Is each interval worth 10 or 1?”</li><li>“Which two 10s is it between? Count on in 1s from ___.”</li></ul>
<h4>Routine</h4><p>Read start and end, say “each is 1”, find the two 10s, count on. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show 0 to 100 in 10s; ask what is inside 50 to 60.</li><li>Zoom in: ten 1s between two 10s.</li><li>Fill a line from 20 to 30.</li><li>Read an arrow: count on from the 10.</li><li>Say it: a line can start at any number (We Do: 28 to 38, 45 to 55).</li></ol>
<h4>Watch for</h4><ul><li><b>Reads each mark as 10:</b> “Start and end are 40 and 50. So each interval is 1.”</li><li><b>Labels the gap, not the mark:</b> “The number lives on the mark. Touch it and say it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the start, the end and the arrow; partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Tiny counts in 10s (58):</b> “Check the start and end first. 28 to 38 is 10 jumps of 1.”</li><li><b>Thinks every line starts at 0:</b> “Read the labels. This line starts at 45.”</li></ul>
<p>We Do 1 is partly worked: “It is between 60 and 70.” is written. Students count on and write 64.</p>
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
    dict(q=f'Count the tens and ones.{svg.base10(1, 7)}<p class="frame">{BOX}</p>', a="17", slide="Count the tens and ones: 1 ten and 7 ones.",
         strand="Place value", when="last month", calc=False),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]
for k in ("ido", "wedo", "youdo"):        # every number line here needs the whole width of the page
    for p in L[k]:
        p["wide"] = True
L["student_intro"] = "In this lesson we will read numbers on a number line. Each interval is worth 1."


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): problem tools, visual / concrete support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    g = p.get("guide", "")
    if not g.startswith('<div class="gtools"'): g = _gd0(tools=tools) + g      # Tools row pre-loaded with this problem
    p["guide"] = g + _gd0(support=d)


def _nl(a, b, marks=(), hide=False, **k):
    d = {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "ends" if hide else "all"}
    if marks: d["marks"] = [{"at": m, "show": "?"} for m in marks] if hide else list(marks)
    d.update(k); return d


def _read(a, n):
    """support card: read the arrow at n on a line from a to a + 10."""
    near = n - a <= 5
    return dict(concrete=[f"Make a track of 10 cubes. Label the start {a}, the end {a + 10}.",
                          f"Move a counter 1 cube at a time from {a if near else a + 10}.", f"Stop at the arrow: {n}."],
                visual=[f"Write {a} and {a + 10} at the ends.", "Write every number under the marks.",
                        f"Count {'on' if near else 'back'} to the arrow: {n}."],
                say=f"“Each interval is worth 1. {n} is between {a // 10 * 10} and {a // 10 * 10 + 10}.”",
                tools=[_nl(a, a + 10, [n], hide=True, answer=n), {"k": "hundred", "window": [a // 10 * 10 + 1, a // 10 * 10 + 20], "shade": [n]}])


def _fill(a, missing):
    return dict(concrete=[f"Lay 10 cubes in a line from {a} to {a + 10}.", "Point to each cube and say its number.", "Write the numbers in the boxes."],
                visual=["Draw a jump of 1 over each interval.", f"Write each number: {', '.join(map(str, missing))}."],
                say="“Each jump is 1. After 9 ones comes a new ten.”",
                tools=[_nl(a, a + 10, missing, hide=True), {"k": "numbertrack", "from": a, "to": a + 10, "hide": list(missing)}])


def _draw(a, ns):
    return dict(concrete=[f"Make a line of 10 cubes from {a} to {a + 10}.", "Count on from the start in 1s.", f"Put a counter on {', '.join(map(str, ns))}."],
                visual=["Label every mark lightly in pencil.", "Draw each arrow on its mark, not in a gap."],
                say="“The number lives on the mark. Count the jumps from the start.”",
                tools=[_nl(a, a + 10, ns, hide=True), {"k": "numbertrack", "from": a, "to": a + 10, "marker": a}])


_sup(L["prereq"][0], concrete=["Put cubes on a number track 55 to 60.", "Count on: 57, 58, 59.", "The next one starts a new ten: 60."],
     visual=["Find 57 on the hundred square.", "Move right: 58, 59, 60. 60 ends the row."],
     say="“After 59 comes a new ten: 60.”", tools=[{"k": "numbertrack", "from": 55, "to": 62, "hide": [60], "marker": 57}, {"k": "hundred", "window": [51, 70], "hide": [60]}])
_sup(L["prereq"][1], concrete=["Lay 10 rods in a row.", "Count in 10s along them: 10, 20 ... 70.", "Stop at the arrow: 7 rods is 70."],
     visual=["Write 10, 20, 30 ... under each mark.", "Read the mark under the arrow: 70."],
     say="“Each interval is worth 10 here. 7 jumps of 10 is 70.”", tools=[_nl(0, 100, [70], hide=True, step=10, labels=[0, 50, 100]), {"k": "bundles", "tens": 7, "ones": 0}])
_sup(L["prereq"][2], concrete=["Lay 10 cubes end to end from 30 to 40.", "Count the cubes: 10.", "Each cube is 1 interval."],
     visual=["Color each gap on the line.", "Count the colored gaps: 10."],
     say="“Count the gaps, not the marks.”", tools=[_nl(30, 40), {"k": "rekenrek", "beads": 20, "show": 10}])
_sup(L["ido"][0], **_fill(20, [23, 24, 26, 27, 28, 29]))
_sup(L["ido"][1], **_read(40, 47))
_sup(L["wedo"][0], concrete=["Make a line of 10 cubes from 70 to 80.", "Count on from 70 to the first arrow: 72.", "Count back from 80 to the second arrow: 78."],
     visual=["Write 70 and 80 at the ends.", "Count on 2 jumps: 72. Count back 2 jumps: 78."],
     say="“Each interval is worth 1. Near 80? Count back.”", tools=[_nl(70, 80, [72, 78], hide=True), {"k": "hundred", "window": [61, 80], "shade": [72, 78]}])
_sup(L["wedo"][1], concrete=["Make a line of 10 cubes from 28 to 38.", "Count on from 28: 29, 30, 31.", "Can 58 be on a line that ends at 38?"],
     visual=["Label the marks 28 to 38.", "Read the mark under the arrow: 31."],
     say="“Tiny counted in 10s. Each interval here is worth 1.”", tools=[_nl(28, 38, [31], hide=True, answer=31), {"k": "numbertrack", "from": 28, "to": 38, "marker": 28}])
_sup(L["wedo"][2], **_fill(45, [48, 49, 51, 52, 53, 54]))
_sup(L["wedo"][3], **_draw(60, [61, 68]))
_sup(L["youdo"][0], **_fill(30, [33, 34, 36, 37, 38, 39]))
_sup(L["youdo"][1], **_read(80, 83))
_sup(L["youdo"][2], **_read(10, 16))
_sup(L["youdo"][3], **_fill(34, [36, 37, 38, 40, 41, 42, 43]))
_sup(L["youdo"][4], **_draw(24, [25, 29, 30]))
_sup(L["youdo"][5], concrete=["Make a line of 10 cubes from 90 to 100.", "Count on 1 from 90: 91.", "Count back from 100: 99, 98, 97, 96."],
     visual=["Write 90 and 100 at the ends.", "Label the marks. Read the 2 arrows: 91 and 96."],
     say="“Each interval is worth 1. Near 100? Count back.”", tools=[_nl(90, 100, [91, 96], hide=True), {"k": "hundred", "window": [81, 100], "shade": [91, 96]}])
_sup(L["youdo"][6], concrete=["Make a line of 10 cubes from 15 to 25.", "Count on from 15: 16, 17, 18.", "Can 45 be on a line that ends at 25?"],
     visual=["Label the marks 15 to 25.", "Read the mark under the arrow: 18."],
     say="“The end is 25. Each interval is worth 1, not 10.”", tools=[_nl(15, 25, [18], hide=True, answer=18), {"k": "numbertrack", "from": 15, "to": 25, "marker": 15}])
_sup(L["youdo"][7], **_draw(78, [80, 83, 87]))
_sup(L["exit"][0], **_read(50, 53))
_sup(L["exit"][1], **_draw(55, [59]))

L["warm4_guides"] = [
    _gd0(intro="In this box we find the shape with 3 sides.", steps=["Point to each shape.", "Count the sides.", "Circle the triangle."],
         point="A triangle has 3 straight sides. A circle has no straight sides.", ell="Frame: “It has ___ sides.”", tier2="Trace each side with a finger and count.",
         watch="Circling the square. Response: “Count the sides with your finger: 1, 2, 3, 4.”",
         tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}],
         support=dict(concrete=["Give a square, a triangle and a circle cut from card.", "Run a finger along each side and count.", "Hold up the one with 3."],
                      visual=["Draw a tally for each side.", "Square 4, triangle 3, circle 0."],
                      say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
    _gd0(intro="In this box we add 8 and 5.", steps=["Show 8 on a ten frame.", "Move 2 from the 5 to make 10.", "10 and 3 is 13."],
         point="Make 10 first: 5 is 2 and 3, so 8 + 5 = 10 + 3.", ell="Frame: “8 + 5 = ___.”", tier2="Use two ten frames and counters.",
         watch="Answer 12 or 14. Response: “Fill the frame first. How many are left?”",
         tools=[{"k": "tenframe", "count": 8, "count2": 5}],
         support=dict(concrete=["Put 8 counters and 5 counters on two ten frames.", "Move 2 to fill the first frame.", "Count: 10 and 3 is 13."],
                      visual=["Draw a number line 0 to 20.", "Jump from 8 to 10, then 3 more to 13."],
                      say="“Make 10. 10 and 3 is 13.”", tools=[{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}])),
    _gd0(intro="In this box we count in 10s.", steps=["Point to 30, 40, 50.", "Count 1 more ten.", "Write 60."],
         point="Each box is 1 more ten.", ell="Count aloud together in 10s.", tier2="Lay down ten rods while counting.",
         watch="Writing 51. Response: “We count in tens. 50, then 1 more ten.”",
         tools=[{"k": "numbertrack", "from": 0, "to": 60, "hide": [60], "marker": 50}, {"k": "bundles", "tens": 6, "ones": 0}],
         support=dict(concrete=["Lay down 3 rods: 30. Add rods: 40, 50.", "Add 1 more rod. Count: 60."],
                      visual=["Shade the 10s column on a hundred square.", "Read down: 30, 40, 50, 60."],
                      say="“1 more ten each time.”", tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [60]}])),
    _gd0(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10.", "Count on the ones to 17.", "Write 17."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “1 ten and 7 ones is 17.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10.”",
        tools=[{"k": "bundles", "tens": 1, "ones": 7}],
        support=dict(concrete=["Take 1 ten rod and 7 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 1 stick and 7 dots.", "Count 10, then the dots."],
                     say="“1 ten and 7 ones is 17.”", tools=[{"k": "bundles", "tens": 1, "ones": 7}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}],
        [{"k": "numbertrack", "from": 0, "to": 60, "hide": [60], "marker": 50}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [60]}],
        [{"k": "bundles", "tens": 1, "ones": 7}, {"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 17}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 50, "to": 70, "step": 1, "labels": "ends", "marks": [60]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "window": [51, 70], "hide": [60]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 70, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "hundred", "end": 100, "shade": [70]}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all"}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "numbertrack", "from": 30, "to": 40}],
    ],
    "ido": [
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "marks": [{"at": 23, "show": "?"}, {"at": 24, "show": "?"}, {"at": 26, "show": "?"}, {"at": 27, "show": "?"}, {"at": 28, "show": "?"}, {"at": 29, "show": "?"}]}, {"k": "numbertrack", "from": 20, "to": 30, "hide": [23, 24, 26, 27, 28, 29]}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [{"at": 47, "show": "?"}], "answer": 47}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "hundred", "window": [41, 60], "shade": [47]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": "ends", "marks": [{"at": 72, "show": "?"}, {"at": 78, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 2}, {"k": "hundred", "window": [61, 80], "shade": [72, 78]}],
        [{"k": "numberline", "from": 28, "to": 38, "step": 1, "labels": "ends", "marks": [{"at": 31, "show": "?"}], "answer": 31}, {"k": "numbertrack", "from": 28, "to": 38, "marker": 28}],
        [{"k": "numberline", "from": 45, "to": 55, "step": 1, "labels": "ends", "marks": [{"at": 48, "show": "?"}, {"at": 49, "show": "?"}, {"at": 51, "show": "?"}, {"at": 52, "show": "?"}, {"at": 53, "show": "?"}, {"at": 54, "show": "?"}]}, {"k": "numbertrack", "from": 45, "to": 55, "hide": [48, 49, 51, 52, 53, 54]}],
        [{"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [{"at": 61, "show": "?"}, {"at": 68, "show": "?"}]}, {"k": "numbertrack", "from": 60, "to": 70, "marker": 60}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [{"at": 33, "show": "?"}, {"at": 34, "show": "?"}, {"at": 36, "show": "?"}, {"at": 37, "show": "?"}, {"at": 38, "show": "?"}, {"at": 39, "show": "?"}]}, {"k": "numbertrack", "from": 30, "to": 40, "hide": [33, 34, 36, 37, 38, 39]}],
        [{"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": "ends", "marks": [{"at": 83, "show": "?"}], "answer": 83}, {"k": "bundles", "tens": 8, "ones": 3}, {"k": "hundred", "window": [81, 100], "shade": [83]}],
        [{"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "ends", "marks": [{"at": 16, "show": "?"}], "answer": 16}, {"k": "bundles", "tens": 1, "ones": 6}, {"k": "hundred", "window": [11, 30], "shade": [16]}],
        [{"k": "numberline", "from": 34, "to": 44, "step": 1, "labels": "ends", "marks": [{"at": 36, "show": "?"}, {"at": 37, "show": "?"}, {"at": 38, "show": "?"}, {"at": 40, "show": "?"}, {"at": 41, "show": "?"}, {"at": 42, "show": "?"}, {"at": 43, "show": "?"}]}, {"k": "numbertrack", "from": 34, "to": 44, "hide": [36, 37, 38, 40, 41, 42, 43]}],
        [{"k": "numberline", "from": 24, "to": 34, "step": 1, "labels": "ends", "marks": [{"at": 25, "show": "?"}, {"at": 29, "show": "?"}, {"at": 30, "show": "?"}]}, {"k": "numbertrack", "from": 24, "to": 34, "marker": 24}],
        [{"k": "numberline", "from": 90, "to": 100, "step": 1, "labels": "ends", "marks": [{"at": 91, "show": "?"}, {"at": 96, "show": "?"}]}, {"k": "bundles", "tens": 9, "ones": 1}, {"k": "hundred", "window": [81, 100], "shade": [91, 96]}],
        [{"k": "numberline", "from": 15, "to": 25, "step": 1, "labels": "ends", "marks": [{"at": 18, "show": "?"}], "answer": 18}, {"k": "numbertrack", "from": 15, "to": 25, "marker": 15}],
        [{"k": "numberline", "from": 78, "to": 88, "step": 1, "labels": "ends", "marks": [{"at": 80, "show": "?"}, {"at": 83, "show": "?"}, {"at": 87, "show": "?"}]}, {"k": "numbertrack", "from": 78, "to": 88, "marker": 78}],
    ],
    "exit": [
        [{"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "ends", "marks": [{"at": 53, "show": "?"}], "answer": 53}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "hundred", "window": [51, 70], "shade": [53]}],
        [{"k": "numberline", "from": 55, "to": 65, "step": 1, "labels": "ends", "marks": [{"at": 59, "show": "?"}]}, {"k": "numbertrack", "from": 55, "to": 65, "marker": 55}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "tenframe", "count": 8, "count2": 5}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 13, "+3"]]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "multiples": 10, "hide": [60]}),
        ({"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 7}),
    ],
    "prereq": [
        ({"k": "numbertrack", "from": 55, "to": 62, "hide": [60], "marker": 57}, {"k": "hundred", "window": [51, 70], "hide": [60]}),
        ({"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 70, "show": "?"}]}, {"k": "bundles", "tens": 7, "ones": 0}),
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "all"}, {"k": "rekenrek", "beads": 20, "show": 10}),
    ],
    "ido": [
        ({"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "ends", "marks": [{"at": 23, "show": "?"}, {"at": 24, "show": "?"}, {"at": 26, "show": "?"}, {"at": 27, "show": "?"}, {"at": 28, "show": "?"}, {"at": 29, "show": "?"}]}, {"k": "numbertrack", "from": 20, "to": 30, "hide": [23, 24, 26, 27, 28, 29]}),
        ({"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "ends", "marks": [{"at": 47, "show": "?"}], "answer": 47}, {"k": "hundred", "window": [41, 60], "shade": [47]}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 70, "to": 80, "step": 1, "labels": "ends", "marks": [{"at": 72, "show": "?"}, {"at": 78, "show": "?"}]}, {"k": "hundred", "window": [61, 80], "shade": [72, 78]}),
        ({"k": "numberline", "from": 28, "to": 38, "step": 1, "labels": "ends", "marks": [{"at": 31, "show": "?"}], "answer": 31}, {"k": "numbertrack", "from": 28, "to": 38, "marker": 28}),
        ({"k": "numberline", "from": 45, "to": 55, "step": 1, "labels": "ends", "marks": [{"at": 48, "show": "?"}, {"at": 49, "show": "?"}, {"at": 51, "show": "?"}, {"at": 52, "show": "?"}, {"at": 53, "show": "?"}, {"at": 54, "show": "?"}]}, {"k": "numbertrack", "from": 45, "to": 55, "hide": [48, 49, 51, 52, 53, 54]}),
        ({"k": "numberline", "from": 60, "to": 70, "step": 1, "labels": "ends", "marks": [{"at": 61, "show": "?"}, {"at": 68, "show": "?"}]}, {"k": "numbertrack", "from": 60, "to": 70, "marker": 60}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": "ends", "marks": [{"at": 33, "show": "?"}, {"at": 34, "show": "?"}, {"at": 36, "show": "?"}, {"at": 37, "show": "?"}, {"at": 38, "show": "?"}, {"at": 39, "show": "?"}]}, {"k": "numbertrack", "from": 30, "to": 40, "hide": [33, 34, 36, 37, 38, 39]}),
        ({"k": "numberline", "from": 80, "to": 90, "step": 1, "labels": "ends", "marks": [{"at": 83, "show": "?"}], "answer": 83}, {"k": "hundred", "window": [81, 100], "shade": [83]}),
        ({"k": "numberline", "from": 10, "to": 20, "step": 1, "labels": "ends", "marks": [{"at": 16, "show": "?"}], "answer": 16}, {"k": "hundred", "window": [11, 30], "shade": [16]}),
        ({"k": "numberline", "from": 34, "to": 44, "step": 1, "labels": "ends", "marks": [{"at": 36, "show": "?"}, {"at": 37, "show": "?"}, {"at": 38, "show": "?"}, {"at": 40, "show": "?"}, {"at": 41, "show": "?"}, {"at": 42, "show": "?"}, {"at": 43, "show": "?"}]}, {"k": "numbertrack", "from": 34, "to": 44, "hide": [36, 37, 38, 40, 41, 42, 43]}),
        ({"k": "numberline", "from": 24, "to": 34, "step": 1, "labels": "ends", "marks": [{"at": 25, "show": "?"}, {"at": 29, "show": "?"}, {"at": 30, "show": "?"}]}, {"k": "numbertrack", "from": 24, "to": 34, "marker": 24}),
        ({"k": "numberline", "from": 90, "to": 100, "step": 1, "labels": "ends", "marks": [{"at": 91, "show": "?"}, {"at": 96, "show": "?"}]}, {"k": "hundred", "window": [81, 100], "shade": [91, 96]}),
        ({"k": "numberline", "from": 15, "to": 25, "step": 1, "labels": "ends", "marks": [{"at": 18, "show": "?"}], "answer": 18}, {"k": "numbertrack", "from": 15, "to": 25, "marker": 15}),
        ({"k": "numberline", "from": 78, "to": 88, "step": 1, "labels": "ends", "marks": [{"at": 80, "show": "?"}, {"at": 83, "show": "?"}, {"at": 87, "show": "?"}]}, {"k": "numbertrack", "from": 78, "to": 88, "marker": 78}),
    ],
    "exit": [
        ({"k": "numberline", "from": 50, "to": 60, "step": 1, "labels": "ends", "marks": [{"at": 53, "show": "?"}], "answer": 53}, {"k": "hundred", "window": [51, 70], "shade": [53]}),
        ({"k": "numberline", "from": 55, "to": 65, "step": 1, "labels": "ends", "marks": [{"at": 59, "show": "?"}]}, {"k": "numbertrack", "from": 55, "to": 65, "marker": 55}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='point', prompt='Point to the shape with 3 sides.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'count2': 5}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numbertrack', 'from': 0, 'to': 60, 'hide': [60], 'marker': 50}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'bundles', 'tens': 1, 'ones': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[59, 60, 61], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'numberline', 'from': 50, 'to': 70, 'step': 1, 'labels': 'ends', 'marks': [60]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[69, 70, 71], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [{'at': 70, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [25, 26, 27], 'answer': 26, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [27, 28, 29], 'answer': 28, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [28, 29, 30], 'answer': 29, 'card': 'number'}], correct_when='Says 23, 24 · 26, 27, 28, 29 (or holds up the cards): 23, 24 · 26, 27, 28, 29', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': 'ends', 'marks': [{'at': 23, 'show': '?'}, {'at': 24, 'show': '?'}, {'at': 26, 'show': '?'}, {'at': 27, 'show': '?'}, {'at': 28, 'show': '?'}, {'at': 29, 'show': '?'}]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'It is between ___ and ....', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'It is between 40 and ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'It is ___.', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}], correct_when='Says 40, 50 and 47 (or holds up the cards): Between 40 and 50. It is 47.', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': 'ends', 'marks': [{'at': 47, 'show': '?'}], 'answer': 47}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The arrows show ___ and ....', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}, {'prompt': 'The arrows show 72 and ___.', 'choices': [77, 78, 79], 'answer': 78, 'card': 'number'}], correct_when='Says 72 and 78 (or holds up the cards): 72 and 78', tool={'k': 'numberline', 'from': 70, 'to': 80, 'step': 1, 'labels': 'ends', 'marks': [{'at': 72, 'show': '?'}, {'at': 78, 'show': '?'}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[30, 31, 32], answer=31, correct_when='Points to or taps 31: Tiny counted in 10s. Each interval is 1, so the arrow is on 31.', tool={'k': 'numberline', 'from': 28, 'to': 38, 'step': 1, 'labels': 'ends', 'marks': [{'at': 31, 'show': '?'}], 'answer': 31}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [48, 49, 50], 'answer': 49, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [50, 51, 52], 'answer': 51, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [51, 52, 53], 'answer': 52, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [52, 53, 54], 'answer': 53, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}], correct_when='Says 48, 49 · 51, 52, 53, 54 (or holds up the cards): 48, 49 · 51, 52, 53, 54', tool={'k': 'numberline', 'from': 45, 'to': 55, 'step': 1, 'labels': 'ends', 'marks': [{'at': 48, 'show': '?'}, {'at': 49, 'show': '?'}, {'at': 51, 'show': '?'}, {'at': 52, 'show': '?'}, {'at': 53, 'show': '?'}, {'at': 54, 'show': '?'}]}),
        dict(mode='build', prompt='Put counters on the number line to show sixty-one and sixty-eight.', correct_when='Builds it: 61: 1 mark after 60. 68: 2 marks before 70.', tool={'k': 'numberline', 'from': 60, 'to': 70, 'step': 1, 'labels': 'ends', 'marks': [{'at': 61, 'show': '?'}, {'at': 68, 'show': '?'}]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [37, 38, 39], 'answer': 38, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}], correct_when='Says 33, 34 · 36, 37, 38, 39 (or holds up the cards): 33, 34 · 36, 37, 38, 39', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': 'ends', 'marks': [{'at': 33, 'show': '?'}, {'at': 34, 'show': '?'}, {'at': 36, 'show': '?'}, {'at': 37, 'show': '?'}, {'at': 38, 'show': '?'}, {'at': 39, 'show': '?'}]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'It is between ___ and ....', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': 'It is between 80 and ___.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}, {'prompt': 'It is ___.', 'choices': [82, 83, 84], 'answer': 83, 'card': 'number'}], correct_when='Says 80, 90 and 83 (or holds up the cards): Between 80 and 90. It is 83.', tool={'k': 'numberline', 'from': 80, 'to': 90, 'step': 1, 'labels': 'ends', 'marks': [{'at': 83, 'show': '?'}], 'answer': 83}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'It is between ___ and ....', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'It is between 10 and ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'It is ___.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}], correct_when='Says 10, 20 and 16 (or holds up the cards): Between 10 and 20. It is 16.', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'ends', 'marks': [{'at': 16, 'show': '?'}], 'answer': 16}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [35, 36, 37], 'answer': 36, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [37, 38, 39], 'answer': 38, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [40, 41, 42], 'answer': 41, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [41, 42, 43], 'answer': 42, 'card': 'number'}, {'prompt': 'Show the 7th missing number.', 'choices': [42, 43, 44], 'answer': 43, 'card': 'number'}], correct_when='Says 36, 37, 38 · 40, 41, 42, 43 (or holds up the cards): 36, 37, 38 · 40, 41, 42, 43', tool={'k': 'numberline', 'from': 34, 'to': 44, 'step': 1, 'labels': 'ends', 'marks': [{'at': 36, 'show': '?'}, {'at': 37, 'show': '?'}, {'at': 38, 'show': '?'}, {'at': 40, 'show': '?'}, {'at': 41, 'show': '?'}, {'at': 42, 'show': '?'}, {'at': 43, 'show': '?'}]}),
        dict(mode='build', prompt='Put counters on the number line to show 25, 29 and 30.', correct_when='Builds it: 25: 1 mark after 24. 29: 5 marks after 24. 30: 6 marks after 24.', tool={'k': 'numberline', 'from': 24, 'to': 34, 'step': 1, 'labels': 'ends', 'marks': [{'at': 25, 'show': '?'}, {'at': 29, 'show': '?'}, {'at': 30, 'show': '?'}]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The arrows show ___ and ....', 'choices': [90, 91, 92], 'answer': 91, 'card': 'number'}, {'prompt': 'The arrows show 91 and ___.', 'choices': [95, 96, 97], 'answer': 96, 'card': 'number'}], correct_when='Says 91 and 96 (or holds up the cards): 91 and 96', tool={'k': 'numberline', 'from': 90, 'to': 100, 'step': 1, 'labels': 'ends', 'marks': [{'at': 91, 'show': '?'}, {'at': 96, 'show': '?'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Each interval is 1, not 10. The arrow is on 18.', tool={'k': 'numberline', 'from': 15, 'to': 25, 'step': 1, 'labels': 'ends', 'marks': [{'at': 18, 'show': '?'}], 'answer': 18}),
        dict(mode='build', prompt='Put counters on the number line to show eighty, eighty-three and eighty-seven.', correct_when='Builds it: 80: 2 marks after 78. 83: 5 marks after 78. 87: 1 mark before 88.', tool={'k': 'numberline', 'from': 78, 'to': 88, 'step': 1, 'labels': 'ends', 'marks': [{'at': 80, 'show': '?'}, {'at': 83, 'show': '?'}, {'at': 87, 'show': '?'}]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[52, 53, 54], answer=53, correct_when='Points to or taps 53: 53', tool={'k': 'numberline', 'from': 50, 'to': 60, 'step': 1, 'labels': 'ends', 'marks': [{'at': 53, 'show': '?'}], 'answer': 53}),
        dict(mode='build', prompt='Put a counter on the number line to show fifty-nine.', correct_when='Builds it: 4 marks after 55 (1 mark before 60). 59 is between 50 and 60.', tool={'k': 'numberline', 'from': 55, 'to': 65, 'step': 1, 'labels': 'ends', 'marks': [{'at': 59, 'show': '?'}]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def _arrow(a, n):
    """one 1s arrow on the line a to a + 10: its best tools, support tools and No writing way."""
    nl1 = {"k": "numberline", "from": a, "to": a + 10, "step": 1, "labels": "ends", "marks": [{"at": n, "show": "?"}], "answer": n}
    hs = {"k": "hundred", "window": [a // 10 * 10 + 1, a // 10 * 10 + 20], "shade": [n]}
    return dict(best=[nl1, {"k": "bundles", "tens": n // 10, "ones": n % 10}, hs], tools=(nl1, hs),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[n - 1, n, n + 1], answer=n,
                              correct_when=f'Shows {n} (the number cards): {n}', tool=nl1))


# decision 7: a partly worked We Do 1 (the I Do 2 type): the two 10s are found; students count on and write the number
add_problem(L, "wedo", dict(wide=True, prompt="Write the number the arrow points to.", svg=nl(60, 70, 10, arrows=[(64, None)], **W),
                            work=eq("It is between 60 and 70. It is {B}."), a="64",
                            notes="Partly worked: the two 10s are found (60 and 70). Students count on in 1s and write 64."),
            dict(intro="In this problem we finish the last step.", point="The first step is done: the arrow is between 60 and 70. Each interval is worth 1. Count on from 60: 61, 62, 63, 64.",
                 steps=["Read the done part together: between 60 and 70.", "Each interval is worth 1.", "Count on from 60, a finger on each mark: 61, 62, 63, 64.", "Students write 64."],
                 say="“The arrow is between 60 and 70. Count on from 60. What number is it?”", student="“It is between 60 and 70. It is 64.”",
                 ell="Frame: “It is between 60 and 70. It is ___.”", tier2="Touch each mark with a finger while counting.",
                 watch="Writing 65 (counted the 60 mark as 1). Response: “60 is the start. The first jump lands on 61.”",
                 stuck="Reteach the prerequisite: count on in 1s from a 10. Point along a 100 square: 60, 61, 62, 63, 64.",
                 tools=[_nl(60, 70, [64], hide=True, answer=64)]),
            _read(60, 64), at=0, **_arrow(60, 64))
# decision 7: 3 ★ "Fill in the number line." in a row (the I Do 1 type: 30 to 40 and new 50 to 60 and 70 to 80); the arrows follow
for _a, _at in ((50, 1), (70, 2)):
    _miss = [_a + 3, _a + 4, _a + 6, _a + 7, _a + 8, _a + 9]
    add_problem(L, "youdo", dict(stars=1, wide=True, prompt="Fill in the number line.", svg=nl(_a, _a + 10, 10, labels=[_a, _a + 1, _a + 2, _a + 5, _a + 10], boxes=_miss, **W),
                                 a=f"{_a + 3}, {_a + 4} · {_a + 6}, {_a + 7}, {_a + 8}, {_a + 9}"),
                dict(intro=f"In this problem we fill in a number line from {_a} to {_a + 10}.", point=f"★ Fill a 1s line from {_a} to {_a + 10}.",
                     steps=[f"Read start {_a}, end {_a + 10}.", "Each interval is 1.", f"Count on from {_a + 2}: {_a + 3}, {_a + 4}.", f"Count on from {_a + 5} to {_a + 9}."],
                     tell=f"“Your last box must be 1 less than {_a + 10}.”", ell="Read the given numbers aloud first.", tier2=f"Use a 100 square row {_a + 1} to {_a + 10}.",
                     watch=f"Writing {_a + 20}, {_a + 30}. Response: “Start {_a}, end {_a + 10}. Count in 1s.”",
                     stuck="Reteach the prerequisite: count on in 1s from a 10. Point along a 100 square row and say each number.",
                     tools=[_nl(_a, _a + 10, _miss, hide=True)]),
                _fill(_a, _miss),
                best=[{"k": "numberline", "from": _a, "to": _a + 10, "step": 1, "labels": "ends", "marks": [{"at": m, "show": "?"} for m in _miss]}, {"k": "numbertrack", "from": _a, "to": _a + 10, "hide": _miss}],
                tools=({"k": "numberline", "from": _a, "to": _a + 10, "step": 1, "labels": "ends", "marks": [{"at": m, "show": "?"} for m in _miss]}, {"k": "numbertrack", "from": _a, "to": _a + 10, "hide": _miss}),
                nopencil=dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.',
                              steps=[{'prompt': f'Show the {o} missing number.', 'choices': [m - 1, m, m + 1], 'answer': m, 'card': 'number'} for o, m in zip(["1st", "2nd", "3rd", "4th", "5th", "6th"], _miss)],
                              correct_when=f'Says {_miss[0]}, {_miss[1]} · {", ".join(map(str, _miss[2:]))} (or holds up the cards)', tool=_nl(_a, _a + 10, _miss, hide=True)),
                at=_at)
_R = "Reteach the prerequisite: count on in 1s from a 10. Point along a 100 square from the start of the row."
_F = "Reteach the prerequisite: count on in 1s across a 10 (28, 29, 30). Use a number track of 10 cubes."
_I = "Reteach the prerequisite: each interval is worth 1 between two 10s. Lay 10 cubes from one 10 to the next and count them."
_P = "Reteach the prerequisite: read a number word as tens and ones. Sixty-one: 6 tens and 1 one, 61. Build it with rods and cubes."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count on in 1s to 10, then say the next ten: 58, 59, 60."), (None, None),
               (None, "Reteach the prerequisite: count the spaces, not the marks. Lay 10 cubes end to end and count them.")],
    "ido": [(None, _F), (None, _R)],
    "wedo": [(None, None), (None, _R), (None, _I), (None, _F), (None, _P)],
    "youdo": [(None, _F), (None, None), (None, None), (None, _R), (None, _R), (None, _F), (None, _I), (None, _R), (None, _I), (None, _P)],
    "exit": [("“Read it yourself. Start, end, then count on.”", _R), ("“Read it yourself. Write the number first.”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Fill in the number line." problems
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
