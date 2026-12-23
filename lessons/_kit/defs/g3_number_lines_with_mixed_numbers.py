"""G3 · Number lines with mixed numbers.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 4 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: number lines between two or three whole numbers, every whole number labeled
in large type, exact equal steps, boxes under the marks, arrows to read, blank lines to draw arrows on, and a dashed
midpoint between whole numbers. No improper fractions, no comparing beyond left or right of the midpoint (W09)."""
from lessons import SBOX, BOX, choices, lines
from defs._yb24 import gd as _gd, upgrade, calc as wcalc, Wm, wq, finish, fr
from lessons import coins_svg
from defs._w07_g3 import mline, wline, iline, track, xeq, row, col, lab, M

MX = lambda fs=30: xeq([("m", None, None, None)], fs=fs, write=True)

L = dict(
    id="G3_Number_lines_with_mixed_numbers", warm_h=30, check_h=48,
    tools=["numberline", "rod", "counters", "grid"],
    grade="Grade 3",
    title="Number lines with mixed numbers",
    ican="I can find and place mixed numbers on a number line.",
    ccss="3.NF.A.2",
    wrm="WRM Year 4 · Spring Block 3 · Step 4",
    warm_domains=["Data", "Add and subtract", "Times", "Time"],
    # warm-up: L["warm4"] at the end of the file (yb24 upgrade; the old US-coin warm rows are gone)
    prereq=[
        dict(q=f'What number is the arrow pointing to? {wline(0, 100, 10, 5, arrow=30, w=420, fs=20)}', a="30", slide="What number is the arrow pointing to?"),
        dict(q=f'Count on in fifths. {track(["1", M(1, 1, 5), None], fs=24, ch=76, minw=84)}', a="1 2/5", slide="Count on in fifths: 1, 1 1/5, ___"),
        dict(q=f'What fraction is each interval? {iline(4, w=300, fs=20)}{xeq([(None, None)], fs=26, write=True)}', a="1/4", slide="What fraction is each interval?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 4 and 1 half"), ("interval", "the space between two marks"),
               ("midpoint", "the point halfway between two whole numbers")],
        svg=mline(2, 4, 6, w=600, fs=26, show={1, 3}),
        rule="Find the whole numbers first. Count the equal intervals from one whole number to the next to find the fraction. Then count on from the whole number before.",
        stem="It is between ___ and ___. It is ___ intervals after ___, so it is ___.",
    ),
    ido=[
        dict(prompt="The line goes from 3 to 4. How many equal intervals? What is each interval worth?", svg=mline(5, 3, 4, w=300, fs=28),
             work=fr("There are {S} equal intervals.") + fr("Each interval is 1/{S}."),
             a="5 intervals. Each interval is 1/5.",
             notes="SAY: 'The whole numbers are 3 and 4.' Jump from 3 to 4: 1, 2, 3, 4, 5. 'From one whole number to the next is 1 whole. It is split into 5: each interval is 1/5.' Same as 0 to 1."),
        dict(prompt="What number is the arrow pointing to?", svg=mline(4, 2, 4, w=340, fs=28, arrows={5: "?"}), work=fr("The arrow points to {B}."), a="3 1/4",
             notes="THINK ALOUD: 'The arrow is between 3 and 4. Each interval is 1/4.' Start at 3, jump 1: '3 1/4.' Stress: start at the whole number before the arrow, not at 0."),
        dict(prompt="The red line is the midpoint. Find 5 3/8. Is it to the left or right of the midpoint?", svg=mline(8, 5, 6, w=560, fs=24, mid=True),
             work=choices(["left", "right"]), a="Left. 5 3/8 is 3 intervals after 5; the midpoint is 4 intervals after 5.",
             notes="SAY: 'The midpoint is halfway: 4 of the 8 intervals.' Jump 3 from 5: '5 3/8 is before the midpoint, so it is to the left.' Show 5 5/8: 5 jumps, to the right."),
    ],
    wedo=[
        dict(prompt="Complete the number line.", svg=mline(3, 1, 3, w=480, fs=24, boxes={1, 2, 4, 5}), a="1 1/3, 1 2/3, 2 1/3, 2 2/3",
             notes="ASK: 'How many intervals from 1 to 2?' (3: thirds.) Partners count on together from 1, touching each mark: 1 1/3, 1 2/3, 2, 2 1/3, 2 2/3, 3. Partner A writes, partner B checks."),
        dict(prompt="What numbers are the arrows pointing to?", svg=mline(6, 6, 8, w=520, fs=22, arrows={4: None, 7: None}), a="6 4/6 and 7 1/6",
             notes="ASK: 'Each interval?' (1/6.) 'First arrow: which whole number is before it?' (6.) Jump 4: 6 4/6. 'Second arrow?' (After 7.) Jump 1: 7 1/6."),
        dict(prompt="Draw arrows to 5 3/4 and 6 1/4.", svg=mline(4, 5, 7, w=480, fs=24, write=True), a="Arrows at the 3rd mark after 5 and the 1st mark after 6.",
             notes="ASK: 'What is each interval worth?' (1/4.) 'Where do we start for 5 3/4?' (At 5: jump 3.) 'For 6 1/4?' (At 6: jump 1.) Partners check each other's arrows."),
        dict(prompt="Dhiyab says the line is split into thirds because there are 3 marks between 4 and 5. Is Dhiyab right?", svg=mline(4, 4, 5, w=480, fs=26),
             work=choices(["Yes", "No"]) + f'<p class="frame">There are {BOX} intervals, so it shows {BOX}.</p>', a="No. 4 intervals: quarters.",
             notes="ASK: 'Count the marks or the intervals?' (Intervals.) Hop: 4. SAY: '3 marks make 4 intervals: quarters.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number line.", svg=mline(5, 5, 6, w=440, fs=24, show={2, 4}, boxes={1, 3}), a="5 1/5 and 5 3/5"),
        dict(stars=1, wide=True, prompt="Complete the number line.", svg=mline(4, 3, 5, w=680, fs=22, boxes={1, 2, 3, 5, 6, 7}),
             a="3 1/4, 3 2/4, 3 3/4, 4 1/4, 4 2/4, 4 3/4"),
        dict(stars=1, prompt="What numbers are the arrows pointing to?", svg=mline(3, 7, 9, w=440, fs=24, arrows={2: None, 4: None}), a="7 2/3 and 8 1/3"),
        dict(stars=2, prompt="What numbers are the arrows pointing to?", svg=mline(8, 2, 3, w=480, fs=22, arrows={3: None, 6: None}), a="2 3/8 and 2 6/8"),
        dict(stars=2, prompt="Draw arrows to 3 1/3 and 4 2/3.", svg=mline(3, 3, 5, w=320, fs=28, write=True),
             a="Arrows at the 1st mark after 3 and the 2nd mark after 4."),
        dict(stars=2, prompt="Which letter shows 7 2/4? Circle it.", svg=mline(4, 6, 8, w=460, fs=32, arrows={2: "A", 6: "B", 7: "C"}), work=choices(["A", "B", "C"]), a="B (A is 6 2/4, C is 7 3/4)"),
        dict(stars=3, prompt="Circle all the numbers to the right of the midpoint.", svg=mline(1, 4, 5, w=400, fs=26, mid=True),
             work=choices(["4 1/4", "4 9/10", "4 2/8", "4 3/5"]),
             a="4 9/10 and 4 3/5 (4 1/4 and 4 2/8 are to the left)"),
        dict(stars=3, prompt="Draw an arrow to show about where 4 7/8 is on each line.", svg=col(mline(1, 4, 5, w=480, fs=26, write=True), mline(1, 3, 5, w=480, fs=26, write=True), gap=10),
             a="Just before 5 on both lines: 4 7/8 is 1/8 of a whole before 5."),
    ],
    exit=[
        dict(wide=True, prompt="A line from 2 to 3 has 6 equal intervals. The arrow is 4 intervals after 2. What number is it?", svg=mline(6, 2, 3, w=480, fs=24, arrows={4: None}),
             work="", a="2 4/6"),
        dict(wide=True, prompt="Is 3 1/3 to the left or right of the midpoint between 3 and 4? Circle one.", svg="", work=choices(["left", "right"]), a="Left"),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 4 · Number lines with mixed numbers"
L["guide_url"] = "https://drive.google.com/file/d/1X3ldDAXrsyvcwAKyaf-AR1cZHyTiR8nQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To find a mixed number on a number line, find the whole numbers, count the equal intervals between them, and count on from the whole number before: “It is ___ intervals after ___, so it is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count the intervals between two whole numbers (not the marks) to find the fraction. Start counting at the whole number before the point, not at 0.</div>
<h4>Key model</h4><p>Number lines between whole numbers, every whole number labeled, with arrows and boxes.</p>
<h4>Avoid</h4><p>Improper fractions and comparing (W09). Do not start every count at 0.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: data, add and subtract, times, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a whole-number line: 30.</li><li>Count on past 1: 1 2/5.</li><li>Name an interval: 1/4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read 30 on the line, practice counting in 10s along a line before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction</li><li><b>interval</b> = the space between two marks</li><li><b>midpoint</b> = halfway between two whole numbers</li></ul>
<h4>Teacher words</h4><ul><li>“Which whole numbers is it between?”</li><li>“How many intervals from one whole number to the next?”</li><li>“Start at the whole number before. Jump.”</li></ul>
<h4>Routine</h4><p>Find the whole numbers, count the intervals in one whole, name each interval, jump from the whole number before, write the mixed number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 to 4 in 5 intervals: each is 1/5.</li><li>Read an arrow at 3 1/4.</li><li>Left or right of the midpoint: 5 3/8.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting from 0 every time:</b> “Start at the whole number before.”</li><li><b>Counting marks:</b> “Jump the intervals.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A finds the whole number before, partner B jumps and counts; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Using the wrong whole number (6 1/6 for 7 1/6):</b> “Which whole number is just before the arrow?”</li><li><b>Thirds for 3 marks:</b> “Count the spaces.”</li></ul>
<h4>If stuck</h4><p>Cover all of the line except the whole that holds the arrow.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines and strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read and write mixed numbers on a line. Leave the midpoint and estimating (★★★) until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>2 4/6. Shows: counts intervals from the whole number.</li><li>3 1/3 is to the left of the midpoint. Shows: position within a whole.</li></ul>
<h4>Show call</h4><p>A line from 2 to 4 in quarters, arrow on the 2nd mark after 3. Saad says it is 3 3/4. “True or false?” (False. It is 3 2/4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“It is between ___ and ___.” “It is ___ intervals after ___, so it is ___.”</p><h4>Support</h4><p>Number lines, fraction strips, a ruler.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a clock face with hands.")
L["learn_guide"] = _gd(point="Find the whole numbers, count the intervals in one whole, jump from the whole number before.",
                       ell="Pre-teach 3 words: mixed number, interval (finger and thumb between marks), midpoint (point halfway).",
                       student="“It is ___ intervals after ___, so it is ___.” Rehearse: choral, partner, alone.",
                       tier2="Walk a floor number line from 4 to 6 in halves.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a whole-number line.", say="“Count in 10s.”", ell="Frame: “The arrow points to ___.”",
        tier2="Count each mark aloud.", watch="Saying 3. Response: “Each mark is 10.”"),
    _gd(point="Count on past 1.", say="“1, 1 1/5, 1 2/5.”", ell="Chorus the count.",
        tier2="Point along a strip.", watch="Writing 2/5. Response: “Keep the 1.”"),
    _gd(point="Name an interval.", say="“Count the spaces.”", ell="Frame: “Each interval is 1/___.”",
        tier2="Jump with a finger.", watch="Writing 1/3. Response: “Count the spaces, not the marks.”",
        stuck="Gate: if intervals are not secure, revisit yesterday's 0 to 1 lines."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Each whole is split the same way as 0 to 1.", say="“3 to 4 is 1 whole.”", student="“Each interval is 1/5.”",
        ell="Frame: “There are ___ intervals from 3 to 4.”", tier2="Jump with a finger.",
        watch="Writing 1/4 (counts marks). Response: “Jump the spaces.”"),
    _gd(point="Count on from the whole number before.", say="“Start at 3. Jump 1.”", student="“The arrow points to 3 1/4.”",
        ell="Frame: “It is ___ intervals after ___.”", tier2="Cover the line before 3.",
        watch="Writing 5/4 or 1 1/4 (counts from 0 or 2). Response: “Which whole number is just before?”"),
    _gd(point="Left or right of the midpoint.", say="“The midpoint is 4 of 8 intervals.”", student="“5 3/8 is to the left of the midpoint.”",
        ell="Forced choice: “left or right?”", tier2="Point left and right with hands.",
        watch="Saying right. Response: “Jump 3 from 5. Is that before or after the midpoint?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Label thirds past each whole number.", say="“Start at 1. 1 1/3, 1 2/3, 2 ...”", student="“2 1/3, 2 2/3.”",
        ell="Partners chorus the count.", tier2="Touch each mark.",
        watch="Writing 1 1/3 after 2. Response: “What whole number did you just pass?”"),
    _gd(point="Read two arrows in sixths.", say="“Whole number before? Then jump.”", student="“6 4/6 and 7 1/6.”",
        ell="Frame: “It is ___ intervals after ___.”", tier2="Cover all but one whole.",
        watch="Writing 6 7/6. Response: “Did you pass 7?”"),
    _gd(point="Place mixed numbers with arrows.", say="“Start at 5: jump 3.”", student="“5 3/4 is 3 jumps after 5.”",
        ell="Frame: “Start at ___, jump ___.”", tier2="Put a counter at each jump.",
        watch="Arrow 3 jumps after 6. Response: “5 3/4 starts at 5.”"),
    _gd(point="Count intervals, not marks.", say="“3 marks make how many spaces?”", student="“4 intervals: quarters.”",
        ell="Thumbs up or down, then the stem.", tier2="Jump and count.",
        watch="Agreeing with Dhiyab. Response: “Jump the spaces.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fill missing fifths from 5.",
        steps="1. Each interval: 1/5. 2. Start at 5. 3. 1 hop: 5 1/5; 3 hops: 5 3/5.",
        tell="“Use the labels to check.”", ell="Frame: “___ jumps after 5 is ___.”",
        tier2="Touch each mark.", watch="Writing 1/5 (no whole). Response: “The line starts at 5.”"),
    _gd(point="Count on in quarters across a whole.",
        steps="1. Each interval: 1/4. 2. 3 1/4, 3 2/4, 3 3/4. 3. After 4: 4 1/4, 4 2/4, 4 3/4.",
        tell="“Change the whole number after you pass it.”", ell="Chorus the count.",
        tier2="Count with a finger on each mark.", watch="Writing 3 4/4 or 3 5/4. Response: “You passed 4.”"),
    _gd(point="Read arrows in thirds.",
        steps="1. Each interval: 1/3. 2. First: 2 jumps after 7. 3. Second: 1 jump after 8.",
        tell="“Find the whole number before.”", ell="Frame: “It is ___ intervals after ___.”",
        tier2="Cover the line after the arrow.", watch="Writing 7 4/3. Response: “Did you pass 8?”"),
    _gd(point="★★ Read arrows in eighths.",
        steps="1. 8 intervals: eighths. 2. 3 hops: 2 3/8. 3. 6 hops: 2 6/8.",
        tell="“Count carefully: small intervals.”", ell="Frame: “The arrow points to ___.”",
        tier2="Put a dot on each mark as you count.", watch="Writing 2 3/7. Response: “Count the intervals from 2 to 3.”"),
    _gd(point="★★ Draw arrows to mixed numbers.",
        steps="1. Thirds. 2. 3 1/3: 1 jump after 3. 3. 4 2/3: 2 jumps after 4. 4. 5 1/3: 1 jump after 5.",
        tell="“Find the whole number first.”", ell="Frame: “Start at ___, jump ___.”",
        tier2="Put counters on the marks first.", watch="Arrows counted from 3 every time. Response: “4 2/3 starts at 4.”"),
    _gd(point="★★ Read an arrow on a longer line.",
        steps="1. Quarters. 2. The arrow is after 8. 3. 1 hop: 8 1/4.",
        tell="“Which whole number is just before?”", ell="Frame: “It is ___ intervals after ___.”",
        tier2="Cover 6 to 8.", watch="Writing 6 9/4 or 2 1/4. Response: “Start at the whole number before.”"),
    _gd(point="★★★ Left or right of the midpoint.", student="“4 1/4 is left; 4 9/10 is right.”",
        steps="1. The midpoint is halfway: 2/4, 5/10, 4/8. 2. Fewer parts than halfway: left. 3. More: right.",
        tell="“Is it more or less than half of the whole?”", ell="Forced choice for each: “left or right?”",
        tier2="Draw a quick line in quarters, tenths or eighths for each.", watch="4 3/5: saying left. Response: “Half of 5 parts is 2 1/2 parts. Is 3 more?”",
        reveals="Uses halfway to place mixed numbers. Skip if overloaded."),
    _gd(point="★★★ Estimate on lines with different scales.", student="“4 7/8 is just before 5 on both lines.”",
        steps="1. 4 7/8 is 1/8 before 5. 2. Find 5 on each line. 3. Draw the arrow just before 5.",
        tell="“How far from 5?”", ell="Frame: “It is just before ___.”",
        tier2="Split 4 to 5 in half, then in half again.", watch="Arrow near 4. Response: “7 of 8 parts: nearly the whole way.”",
        reveals="Estimates position without marks."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Read a mixed number on a line.", ell="Read the task aloud once.", tier2="Line on the sheet; no prompting.",
        watch="Writing 4/6 or 6 4/6. Note it for tomorrow.", reveals="Counts from the whole number before."),
    _gd(point="Position within a whole.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Saying right. Note it for tomorrow.", reveals="1/3 of the way is before halfway."),
]): p["guide"] = g


# ---------- Year build yb24 (24 Nov): spaced 4-box warm-up (Qatari money), student line, intro / steps / tools,
# the test's "which letter shows ...?" format, teacher wording with fractions in words ----------
NL = lambda lo, hi, d, **k: dict({"k": "numberline", "from": lo, "to": hi, "den": d}, **k)
WARM4 = [
    wcalc("7 × 6 =", "42", "Multiplication facts", "fluency"),
    Wm(wq("Count the money.", coins_svg([100, 100, 50, 25], grade="Grade 2")) + fr(f"QR&nbsp;{SBOX} and {SBOX}&nbsp;dh"), "QR 2 and 75 dh",
       "Count the money: QR 1, QR 1, 50 dh, 25 dh. QR ___ and ___ dh", "Money", "last term"),
    Wm(wq("What fraction is each interval?", iline(6, w=300, fs=20), None) + xeq([(None, None)], fs=26, write=True), "1/6",
       "A line from 0 to 1 has 6 equal intervals. What fraction is each interval?", "Fractions", "last week"),
    wcalc("8 × 30 =", "240", "Multiplication", "last month"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we read a number line in tens.", steps=["Each mark is 10.", "Count 0, 10, 20, 30.", "Write 30."], tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [30]}]),
        dict(intro="In this problem we count on in fifths past 1.", steps=["Say 1, 1 and 1 fifth.", "Count 1 more fifth.", "Write 1 and 2 fifths."], tools=[NL(1, 2, 5)]),
        dict(intro="In this problem we name each interval.", steps=["Count the spaces from 0 to 1: 4.", "Each interval is 1 quarter.", "Write 1 over 4."], tools=[NL(0, 1, 4)]),
    ],
    "ido": [
        dict(intro="In this problem the line goes from 3 to 4.", steps=["Find the whole numbers: 3 and 4.", "Jump the intervals: 5.", "Each interval is 1 fifth."], tools=[NL(3, 4, 5)],
             point="3 to 4 is 1 whole, the same size as 0 to 1, so 5 equal intervals make fifths here too."),
        dict(intro="In this problem we read an arrow between 3 and 4.", steps=["Each interval is 1 quarter.", "Find the whole number before: 3.", "Jump 1: 3 and 1 quarter."], tools=[NL(2, 4, 4, marks=["3 1/4"])],
             point="A mixed number is the wholes we passed plus the part of the next whole, so start at 3, not at 0."),
        dict(intro="In this problem we use the midpoint.", steps=["The midpoint is 4 of 8 intervals.", "5 and 3 eighths is 3 jumps after 5.", "3 is less than 4: left."], tools=[NL(5, 6, 8, marks=["5 3/8", "5 1/2"])]),
    ],
    "wedo": [
        dict(intro="In this problem we fill in thirds from 1 to 3.", steps=["Each interval is 1 third.", "Count from 1: 1 and 1 third, 1 and 2 thirds, 2.", "Keep going: 2 and 1 third, 2 and 2 thirds."], tools=[NL(1, 3, 3)]),
        dict(intro="In this problem we read two arrows in sixths.", steps=["Each interval is 1 sixth.", "First arrow: 4 jumps after 6.", "Second arrow: 1 jump after 7."], tools=[NL(6, 8, 6, marks=["6 4/6", "7 1/6"])]),
        dict(intro="In this problem we draw two arrows.", steps=["Each interval is 1 quarter.", "5 and 3 quarters: start at 5, jump 3.", "6 and 1 quarter: start at 6, jump 1."], tools=[NL(5, 7, 4)]),
        dict(intro="In this problem we check Dhiyab's idea.", steps=["Count the marks between 4 and 5: 3.", "Jump the intervals: 4.", "4 intervals make quarters. Circle No."], tools=[NL(4, 5, 4)]),
    ],
    "youdo": [
        dict(intro="In this problem we fill in fifths after 5.", tools=[NL(5, 6, 5)]),
        dict(intro="In this problem we count on in quarters from 3 to 5.", tools=[NL(3, 5, 4)]),
        dict(intro="In this problem we read two arrows in thirds.", tools=[NL(7, 9, 3)]),
        dict(intro="In this problem we read two arrows in eighths.", tools=[NL(2, 3, 8)]),
        dict(intro="In this problem we draw two arrows in thirds.", tools=[NL(3, 5, 3)],
             steps="1. Each interval is 1 third. 2. 3 and 1 third: start at 3, jump 1. 3. 4 and 2 thirds: start at 4, jump 2. 4. Draw an arrow at each.",
             watch="Both arrows counted from 3. Response: “4 and 2 thirds starts at 4.”"),
        dict(intro="In this problem we find which letter shows 7 and 2 quarters.", tools=[NL(6, 8, 4, marks=["6 2/4", "7 2/4", "7 3/4"])],
             point="Find the whole number first, then hop: 7 and 2 quarters is 2 jumps after 7.",
             steps="1. Each interval is 1 quarter. 2. Find 7. 3. Jump 2 intervals after 7. 4. Which letter is there? B. 5. Circle B.",
             tell="“Find the whole number 7 first. Then jump.”",
             ell="Frame: “Letter ___ is ___ intervals after ___.”", tier2="Cover the line before 7 and after 8.",
             watch="Circling A (2 jumps after 6). Response: “Which whole number does 7 and 2 quarters start at?”"),
        dict(intro="In this problem we circle all the numbers to the right of the midpoint.", tools=[NL(4, 5, 8, marks=["4 1/2"])],
             point="The midpoint is half of the whole. More than half of the parts: right. Less than half: left.",
             steps="1. Look at the fraction part only. 2. Find half of the denominator: 4 is half of 8. 3. More than half: right. Less: left. 4. Circle every number on the right.",
             tell="“Circle ALL the numbers on the right. There may be more than one.”",
             ell="Frame: “___ is more than half, so it is to the right.”", tier2="Draw a quick line for each fraction and mark half.",
             watch="Circling only one number. Response: “Check every number. Circle all of them on the right.”"),
        dict(intro="In this problem we estimate where 4 and 7 eighths is.", tools=[NL(4, 5, 8, marks=["4 7/8"])]),
    ],
    "exit": [
        dict(intro="In this problem we read an arrow in sixths.", steps=["Find the whole number before: 2.", "Jump 4 intervals.", "Write 2 and 4 sixths."]),
        dict(intro="In this problem we place 3 and 1 third.", steps=["Half of 1 whole is the midpoint.", "1 third is less than half.", "Circle left."]),
    ],
}, WARM4, "In this lesson we will find mixed numbers on a number line. We find the whole numbers, count the equal intervals, then count on.",
   "Multiplication chart for 7 × 6; play coins; a 0 to 1 strip folded in 6; 8 × 3 tens with ten rods.",
   learn=dict(intro="In this part we learn 3 words: mixed number, interval, midpoint.",
              point="Every whole on the line is split the same way as 0 to 1, so a mixed number is the wholes we pass plus the intervals into the next whole."))
finish(L)


# ---------- Visual / concrete support card for every problem (QA 27 Nov) ----------
from lessons import _gd as _gd0
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_DW = {2: "halves", 3: "thirds", 4: "quarters", 5: "fifths", 6: "sixths", 8: "eighths", 10: "tenths"}


def RD(lo, hi, d, w, k, ideas=None):
    """support for reading or placing w and k d-ths on a line from lo to hi."""
    return S([f"Make a floor line from {lo} to {hi} with tape. Put {d} equal steps in each whole.", f"Stand on {w}.", f"Take {k} small steps: {w} and {k} {_DW[d]}."],
             [f"Draw the line from {lo} to {hi}.", f"Count the intervals from one whole number to the next: {d}.", f"Start at {w}. Draw {k} jumps."],
             f"“Start at the whole number before. Each jump is 1 of the {_DW[d]}.”",
             ideas or "Cover the line before the whole number with a card.", [NL(lo, hi, d, marks=[f"{w} {k}/{d}"])])


_SUP = {
    "prereq": [
        S(["Walk a floor line from 0 to 100 in 10s.", "Count each step: 10, 20, 30.", "Stop at the arrow: 30."], ["Draw the line.", "Write 10, 20, 30 under the marks."],
          "“Each mark is 10. Count in 10s.”", "Count in 10s on fingers.", [{"k": "numberline", "from": 0, "to": 100, "step": 10, "marks": [30]}]),
        S(["Put fifth pieces one after another past a whole strip.", "Count: 1, 1 and 1 fifth, 1 and 2 fifths."], ["Draw a line from 1 to 2 in 5 parts.", "Jump 2 parts from 1."],
          "“Keep the 1. Count on the fifths.”", "Chorus the count with a clap on each fifth.", [NL(1, 2, 5, marks=["1 2/5"])]),
        S(["Fold a paper strip into 4 equal parts.", "Count the parts: 4. Each part is 1 quarter."], ["Draw a line 0 to 1.", "Count the spaces, not the marks: 4."],
          "“Count the intervals: the spaces between the marks.”", "Jump a finger along each space.", [NL(0, 1, 4)]),
    ],
    "ido": [
        S(["Fold a strip into 5 equal parts. Lay it from 3 to 4.", "Count the parts: 5. Each is 1 fifth."], ["Draw a line from 3 to 4.", "Count the spaces: 5."],
          "“3 to 4 is 1 whole, the same as 0 to 1.”", "Put a 0 to 1 strip next to the 3 to 4 part.", [NL(3, 4, 5)]),
        RD(2, 4, 4, 3, 1), RD(5, 6, 8, 5, 3, "Mark the midpoint first: 4 jumps after 5. Is 3 jumps before it?"),
    ],
    "wedo": [
        S(["Make a floor line 1 to 3 with 3 steps in each whole.", "Walk and say each step: 1 and 1 third, 1 and 2 thirds, 2 ..."], ["Draw the line 1 to 3.", "Write the number under each mark as you count."],
          "“After 3 thirds we reach the next whole number.”", "Partners: one touches, one says.", [NL(1, 3, 3)]),
        RD(6, 8, 6, 6, 4, "Do the first arrow, then the second: 1 jump after 7."),
        RD(5, 7, 4, 5, 3, "Do 6 and 1 quarter next: start at 6, jump 1."),
        S(["Fold a strip from 4 to 5 with 3 marks inside.", "Count the parts, not the marks: 4."], ["Draw the line 4 to 5.", "Number the spaces 1, 2, 3, 4."],
          "“3 marks make 4 intervals: quarters.”", "Ask: how many spaces?", [NL(4, 5, 4)]),
    ],
    "youdo": [
        RD(5, 6, 5, 5, 1, "Then 3 jumps after 5: 5 and 3 fifths."),
        S(["Make a floor line 3 to 5 with 4 steps in each whole.", "Walk and say each step.", "Change the whole number when you pass 4."], ["Draw the line 3 to 5.", "Write each quarter under its mark."],
          "“Change the whole number after you pass it.”", "Chorus the count together first.", [NL(3, 5, 4)]),
        RD(7, 9, 3, 7, 2, "Then the second arrow: 1 jump after 8."),
        RD(2, 3, 8, 2, 3, "Then the second arrow: 6 jumps after 2."),
        RD(3, 5, 3, 3, 1, "Then 4 and 2 thirds: start at 4, jump 2."),
        RD(6, 8, 4, 7, 2, "Cover the line before 7."),
        S(["Fold a strip in half: that is the midpoint.", "For each number, fold a strip into its parts.", "More than half the parts: right of the midpoint."], ["Draw a line 4 to 5 and mark the middle.", "Place each number: 4 1/4, 4 9/10, 4 2/8, 4 3/5."],
          "“The midpoint is half of the whole. More than half: right.”", "Compare each fraction with a half strip.", [NL(4, 5, 8, marks=["4 1/2"]), NL(4, 5, 10, marks=["4 9/10", "4 3/5"])]),
        S(["Fold a strip from 4 to 5 into 8 parts.", "Count 7 parts: just before 5."], ["Draw the line 4 to 5.", "Split it in half, then in half again, then again: eighths.", "Mark 7 of 8 parts."],
          "“4 and 7 eighths is 1 eighth before 5.”", "Ask: how far from 5?", [NL(4, 5, 8, marks=["4 7/8"])]),
    ],
    "exit": [RD(2, 3, 6, 2, 4, "Exit ticket: support only after the student tries alone."),
             S(["Fold a strip from 3 to 4 in half: the midpoint.", "Fold another strip into thirds.", "1 third is shorter than 1 half: left."], ["Draw a line 3 to 4.", "Mark the midpoint and 3 and 1 third."],
               "“1 third is less than half.”", "Exit ticket: support only after the student tries alone.", [NL(3, 4, 6, marks=["3 1/3", "3 1/2"])])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = str(_p.get("guide", "")) + _gd0(support=_s)

# ---------- Warm-up teacher wording, tools and support for each of the 4 boxes (QA 27 Nov) ----------
L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 7 × 6.", steps=["7 × 6 is 7 groups of 6.", "5 × 6 = 30.", "2 more 6s: 30 + 12 = 42."],
         point="7 groups of 6 is 5 groups of 6 and 2 more groups.", ell="Frame: “7 × 6 = ___.”", tier2="Give a multiplication chart.",
         watch="Writing 13 (7 + 6). Response: “× means groups of.”", tools=[{"k": "multchart", "col": 6, "hit": [7, 6]}],
         support=S(["Make 7 cups of 6 counters.", "Count in 6s to 42."], ["Draw 7 rows of 6 dots.", "Draw a line after 5 rows: 30 and 12."],
                   "“5 sixes and 2 more sixes.”", "Use 6 × 6 = 36, then 1 more 6.", [{"k": "array", "rows": 7, "cols": 6, "split": 5}])),
    _gd0(intro="In this box we count the money.", steps=["QR 1 + QR 1 = QR 2.", "50 dh + 25 dh = 75 dh.", "Write QR 2 and 75 dh."],
         point="Count the notes in riyals, then the coins in dirhams.", ell="Frame: “QR ___ and ___ dh.”", tier2="Give 2 play QR 1 notes and 50 dh and 25 dh coins.",
         watch="Writing QR 4 (counting the pieces). Response: “Count the value on each one.”", tools=[{"k": "coins", "coins": [50, 25], "bills": [1, 1], "grade": "Grade 3", "total": False}],
         support=S(["Put the 2 notes in one pile and the 2 coins in another.", "Count the notes: QR 2.", "Count the coins: 50, 75 dh."], ["Draw the notes and coins.", "Ring the notes, then the coins."],
                   "“Riyals first, then dirhams.”", "Ask: is 75 dh more or less than QR 1?", [{"k": "coins", "coins": [50, 25], "bills": [1, 1], "grade": "Grade 3", "total": False}])),
    _gd0(intro="In this box we name each interval.", steps=["Count the spaces from 0 to 1: 6.", "Each interval is 1 sixth.", "Write 1 over 6."],
         point="1 whole is cut into 6 equal intervals, so each is 1 sixth.", ell="Frame: “Each interval is 1 ___.”", tier2="Fold a strip into 6.",
         watch="Writing 1 fifth (counting marks). Response: “Count the spaces.”", tools=[NL(0, 1, 6)],
         support=S(["Fold a paper strip into 6 equal parts.", "Count the parts: 6."], ["Draw the line 0 to 1.", "Number the spaces 1 to 6."],
                   "“Count the intervals, not the marks.”", "Jump a finger along each space.", [NL(0, 1, 6)])),
    _gd0(intro="In this box we multiply 8 × 30.", steps=["8 × 3 = 24.", "8 × 3 tens = 24 tens.", "24 tens = 240."],
         point="30 is 3 tens, so 8 × 30 is 8 × 3 tens = 24 tens = 240.", ell="Frame: “8 × 3 tens = ___ tens.”", tier2="Give ten rods.",
         watch="Writing 24. Response: “24 what? 24 tens.”", tools=[{"k": "equalgroups", "groups": 8, "each": 30, "total": 240}],
         support=S(["Make 8 groups of 3 ten rods.", "Count the rods: 24.", "24 tens is 240."], ["Draw 8 rows of 3 rods.", "Count in 30s: 30, 60 ... 240."],
                   "“3 tens × 8 = 24 tens.”", "Say 8 × 3 = 24 first.", [{"k": "equalgroups", "groups": 8, "each": 30, "total": 240}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Grade 3 CCSS: Mixed numbers (3 1/4) are Grade 4 (4.NF.B.3c); Grade 3 places fractions on a number line (3.NF.A.2)."

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('prereq', 0), ('prereq', 2), ('youdo', 5)], 40, 170)
