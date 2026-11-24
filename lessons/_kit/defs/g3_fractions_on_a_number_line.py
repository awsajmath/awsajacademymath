"""G3 · Fractions on a number line.
Sources: WRM Y3 Spring Block 3 (Fractions) Step 7 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: number lines from 0 to 1 with 0 and 1 marked clearly and exact equal
intervals, boxes over the intervals, blank lines with gray guide dots to draw equal parts, a line with unequal
intervals (non-example), and lines to match. Students count the intervals (spaces), not the marks. 0 to 1 only."""
from lessons import SBOX, BOX, choices, lines, _gd
from defs._w07_g3 import iline, rparts, xeq, row, col, lab, says_t
from defs._g4_fractions import barsm

FR = lambda fs=30: xeq([(None, None)], fs=fs, write=True)
IV = lambda: (f'<p class="frame">There are {BOX} equal intervals from 0 to 1.</p>'
              + xeq(["Each interval is", (None, None)], fs=26, write=True))

L = dict(
    id="G3_Fractions_on_a_number_line", warm_h=30, check_h=48,
    tools=["numberline", "rod", "grid", "counters"],
    grade="Grade 3",
    title="Fractions on a number line",
    ican="I can split a number line from 0 to 1 into equal intervals and name each interval as a fraction.",
    ccss="3.NF.A.2",
    wrm="WRM Year 3 · Spring Block 3 · Step 7",
    warm_domains=["Place value", "Add and subtract", "Times", "Shapes"],
    warm=[
        dict(low=dict(q=f'Which is greater?{choices([389, 398])}', a="398", slide="Which is greater: 389 or 398?"),
             high=dict(q=f'What is 100 less than 1,000?<p class="big">{SBOX}</p>', a="900", slide="What is 100 less than 1,000?")),
        dict(low=dict(q=f'<p class="big">47 + 47 = {SBOX}</p>', a="94", slide="47 + 47 = ___"),
             high=dict(q=f'<p class="big">621 − 385 = {SBOX}</p>', a="236", slide="621 − 385 = ___")),
        dict(low=dict(q=f'Count in 4s: 12, 16, 20, ___<p class="big">{SBOX}</p>', a="24", slide="Count in 4s: 12, 16, 20, ___"),
             high=dict(q=f'<p class="big">9 × 9 = {SBOX}</p>', a="81", slide="9 × 9 = ___")),
        dict(low=dict(q=f'What shape is each face of a cube?{choices(["square", "triangle", "circle"])}', a="square",
                      slide="What shape is each face of a cube: square, triangle or circle?"),
             high=dict(q=f'How many corners does a cube have?<p class="big">{SBOX}</p>', a="8", slide="How many corners does a cube have?")),
    ],
    prereq=[
        dict(q=f'How many equal parts? {barsm(5, 0, n=1, w=260, h=44)}<p class="big">{SBOX}</p>', a="5", slide="How many equal parts are in the bar?"),
        dict(q=f'Which line is split into equal parts? {col(lab(iline(4, w=260, fs=20), "A", fs=20), lab(iline(4, w=260, fs=20, uneven=[0.15, 0.45, 0.6]), "B", fs=20), gap=6)}{choices(["A", "B"])}',
             a="A", slide="Which line is split into equal parts: A or B?"),
        dict(q=f'What fraction is shaded? {barsm(3, 1, n=1, w=240, h=44)}{FR(26)}', a="1/3", slide="What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("number line", "a line with numbers in order"), ("interval", "the space between two marks"),
               ("equal intervals", "spaces that are all the same size")],
        svg=iline(2, w=520, fs=28, over=(1, 2)),
        rule="Count the intervals (the spaces), not the marks. If 0 to 1 has 2 equal intervals, each interval is 1/2.",
        stem="0 to 1 is split into ___ equal intervals. Each interval is 1/___.",
    ),
    ido=[
        dict(prompt="How many equal intervals from 0 to 1? What fraction is each interval?", svg=iline(4, w=520, fs=26), work=IV(),
             a="4 equal intervals. Each interval is 1/4.",
             notes="DO: Hop a finger from 0 to the first mark: 'That is 1 interval.' Count the hops: 1, 2, 3, 4. SAY: '0 to 1 is split into 4 equal intervals. Each interval is 1/4.' Write 1/4 over each space."),
        dict(prompt="Count the marks between 0 and 1. Then count the intervals.", svg=iline(5, w=520, fs=26),
             work=f'<p class="frame">There are {BOX} marks between 0 and 1.</p><p class="frame">There are {BOX} intervals.</p>' + xeq(["Each interval is", (None, None)], fs=26, write=True),
             a="4 marks, 5 intervals. Each interval is 1/5.",
             notes="THINK ALOUD: 'I see 4 marks between 0 and 1. Is it quarters?' Hop: 1, 2, 3, 4, 5. 'No: 5 spaces. Fifths.' SAY: 'There is always 1 more interval than marks in between.'"),
        dict(prompt="Tiny wants quarters. Tiny draws 4 marks between 0 and 1. Does Tiny's line show quarters?", svg=lab(iline(5, w=480, fs=24), "Tiny's line", fs=20),
             work=choices(["Yes", "No"]) + f'<p class="frame">For quarters, draw {BOX} marks.</p>', a="No. 4 marks make 5 intervals (fifths). For quarters, draw 3 marks.",
             notes="ASK: 'How many intervals did Tiny make?' (5.) 'Quarters need 4.' Show 3 marks make 4 intervals. SAY: 'Marks between = intervals − 1.'"),
    ],
    wedo=[
        dict(prompt="Write the fraction for each interval.", svg=iline(3, w=480, fs=26, boxes=True), a="1/3 in each box",
             notes="Partners count the intervals together: 3. Partner A writes 1/3 in the first box, partner B checks and writes the rest. SAY: 'Each interval is 1/3.'"),
        dict(prompt="Split the line into 4 equal intervals. Use the dots to help.", svg=iline(1, w=480, fs=26, blank=True, guides=12),
             a="3 marks, at the 3rd, 6th and 9th dots.",
             notes="ASK: '4 intervals: how many marks between 0 and 1?' (3.) '12 dots: how many dots in each interval?' (3.) Partners draw a mark every 3 dots, then check the spaces are equal."),
        dict(prompt="Mo says each interval is 1/5. Is Mo right?", svg=iline(5, w=480, fs=26, uneven=[0.12, 0.42, 0.55, 0.82]),
             work=choices(["Yes", "No"]) + f'<p class="frame">The intervals are not {BOX}.</p>', a="No. The intervals are not equal.",
             notes="ASK: 'How many intervals?' (5.) 'Are they the same size?' (No.) SAY: 'Fifths must be 5 EQUAL intervals.' Thumbs up or down first."),
        dict(prompt="Eva says the first mark after 0 is 1/6 because there are 6 marks. Is Eva right?", svg=iline(5, w=480, fs=26, mark=1),
             work=choices(["Yes", "No"]) + xeq(["The mark is", (None, None)], fs=26, write=True), a="No. There are 5 intervals, so the mark is 1/5.",
             notes="ASK: 'Eva counted the marks, with 0 and 1. What should we count?' (The intervals: 5.) SAY: 'The first mark after 0 is 1 interval from 0: 1/5.'"),
    ],
    youdo=[
        dict(stars=1, prompt="How many equal intervals from 0 to 1? What fraction is each interval?", svg=iline(6, w=520, fs=26), work=IV(),
             a="6 equal intervals. Each interval is 1/6."),
        dict(stars=1, prompt="Write the fraction for each interval.", svg=iline(8, w=600, fs=22, boxes=True), a="1/8 in each box"),
        dict(stars=1, prompt="Match each line to its fraction.",
             svg=col(lab(iline(10, w=420, fs=20), "A", fs=20), lab(iline(2, w=420, fs=20), "B", fs=20), lab(iline(3, w=420, fs=20), "C", fs=20), gap=6),
             work=f'<p class="frame">Thirds: {BOX} Tenths: {BOX} Halves: {BOX}</p>', a="Thirds: C. Tenths: A. Halves: B."),
        dict(stars=2, prompt="Split the line into 3 equal intervals.", svg=iline(1, w=480, fs=26, blank=True, guides=6),
             work=f'<p class="frame">I drew {BOX} marks.</p>' + xeq(["Each interval is", (None, None)], fs=26, write=True),
             a="2 marks (at the 2nd and 4th dots). Each interval is 1/3."),
        dict(stars=2, prompt="Split the line into 6 equal intervals.", svg=iline(1, w=480, fs=26, blank=True, guides=12),
             work=f'<p class="frame">I drew {BOX} marks.</p>', a="5 marks (every 2nd dot)."),
        dict(stars=2, prompt="How many marks do you draw between 0 and 1?", svg="",
             work=f'<p class="frame">8 equal intervals: {BOX} marks</p><p class="frame">10 equal intervals: {BOX} marks</p>', a="7 marks and 9 marks"),
        dict(stars=3, prompt="Ali's line shows quarters. Ali wants eighths. Draw a mark in the middle of each interval.", svg=iline(4, w=520, fs=26, guides=8, write=True),
             work=f'<p class="frame">I drew {BOX} more marks.</p>' + xeq(["Each interval is now", (None, None)], fs=26, write=True),
             a="4 more marks (one in the middle of each quarter). Now there are 8 equal intervals: each is 1/8."),
        dict(stars=3, prompt="Which line is the odd one out? Why?",
             svg=col(lab(iline(4, w=360, fs=20), "A", fs=20), lab(iline(4, w=520, fs=20), "B", fs=20), lab(iline(5, w=460, fs=20), "C", fs=20), gap=6),
             work=choices(["A", "B", "C"]) + f'<p class="frame">because</p>{lines(1)}', a="C. It shows fifths (5 intervals). A and B show quarters, even though they are different lengths."),
    ],
    exit=[
        dict(wide=True, prompt="A line from 0 to 1 has 7 equal intervals. What fraction is each interval?", svg=iline(7, w=520, fs=24), work="", a="1/7"),
        dict(wide=True, prompt="You want 5 equal intervals from 0 to 1. How many marks do you draw between 0 and 1?", svg="", work="", a="4"),
    ],
)

# ---------- Guide D (WRM Y3 Spring Block 3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 3 · Step 7 · Fractions on a number line"
L["guide_url"] = "https://drive.google.com/file/d/17rKe6oOClBbEXJvHvwmr4wFXbo0fDbiL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line from 0 to 1 split into equal intervals shows a fraction: count the intervals, not the marks: “0 to 1 is split into ___ equal intervals. Each interval is 1/___.”</p>
<div class="dnm"><b>Do not miss:</b> the denominator is the number of intervals (spaces). There is 1 more interval than marks between 0 and 1. Intervals must be equal.</div>
<h4>Key model</h4><p>A number line from 0 to 1 with 0 and 1 marked clearly. Hop a finger along each interval.</p>
<h4>Avoid</h4><p>Lines past 1 (next lesson) and comparing. Do not count the marks to find the denominator.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: place value, add and subtract, times, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count equal parts: 5.</li><li>Equal intervals: A.</li><li>Name 1/3.</li></ul>
<div class="dnm"><b>Gate:</b> if students choose B, fold a paper strip into equal parts and lay it along a line before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = a line with numbers in order</li><li><b>interval</b> = the space between two marks</li><li><b>equal intervals</b> = spaces that are all the same size</li></ul>
<h4>Teacher words</h4><ul><li>“Hop, do not count the marks.”</li><li>“How many hops from 0 to 1?”</li><li>“Marks between = intervals − 1.”</li></ul>
<h4>Routine</h4><p>Check the intervals are equal, hop and count them, name each interval 1/n.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0 to 1 in 4: each interval 1/4.</li><li>4 marks but 5 intervals: fifths.</li><li>Tiny's 4 marks make fifths, not quarters.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting marks:</b> “Hop the spaces.”</li><li><b>Counting 0 and 1 as marks:</b> “Start at 0. Hop to the next mark: 1 interval.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A hops and counts the intervals, partner B checks they are equal; both say the stem.</p>
<h4>Watch for</h4><ul><li><b>Drawing 4 marks for 4 intervals:</b> “Count the spaces you made.”</li><li><b>Accepting unequal intervals:</b> “Are the spaces the same size?”</li></ul>
<h4>If stuck</h4><p>Lay a folded paper strip (4 parts) along the line; mark at each fold.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Rulers and paper strips on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count intervals, name 1/n. Leave the ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 intervals: each is 1/7. Shows: counts intervals.</li><li>5 intervals need 4 marks. Shows: marks and intervals.</li></ul>
<h4>Show call</h4><p>Tiny draws 6 marks between 0 and 1 and says the line shows sixths. “Is Tiny right?” (No. 6 marks make 7 intervals: sevenths.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“0 to 1 is split into ___ equal intervals. Each interval is 1/___.” “I drew ___ marks.”</p><h4>Support</h4><p>Paper strips to fold, rulers, number lines from 0 to 1.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a cube to hold for the shapes row.")
L["learn_guide"] = _gd(point="Count the intervals, not the marks. n equal intervals: each is 1/n.",
                       ell="Pre-teach 3 words: number line, interval (spread finger and thumb between two marks), equal intervals.",
                       student="“0 to 1 is split into ___ equal intervals. Each interval is 1/___.” Rehearse: choral, partner, alone.",
                       tier2="Walk a floor number line; take one step for each interval.")
for p, g in zip(L["prereq"], [
    _gd(point="Count equal parts.", say="“Count the spaces.”", ell="Frame: “There are ___ equal parts.”",
        tier2="Touch and count.", watch="Writing 6 (lines). Response: “Count the spaces.”"),
    _gd(point="Equal intervals.", say="“Are the spaces the same size?”", ell="Forced choice: “A or B?”",
        tier2="Lay a paper strip along each line.", watch="Choosing B. Response: “Look at the spaces.”",
        stuck="Gate: if equal parts on a line are not secure, fold paper strips first."),
    _gd(point="Name a unit fraction.", say="“1 out of 3 equal parts.”", ell="Frame: “1/___ is shaded.”",
        tier2="Fold a paper strip into 3.", watch="Writing 1/2 (counts white). Response: “Count ALL the parts.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count intervals: 4, each is 1/4.", say="“Hop from 0: 1, 2, 3, 4.”", student="“Each interval is 1/4.”",
        ell="Hop and count together.", tier2="Hop a finger along a paper line.",
        watch="Saying 3 (counts inner marks). Response: “Hop the spaces.”"),
    _gd(point="Marks between 0 and 1 are 1 fewer than intervals.", say="“4 marks, 5 intervals.”", student="“Each interval is 1/5.”",
        ell="Frame: “There are ___ intervals.”", tier2="Color each interval a different color.",
        watch="Writing 1/4. Response: “Count the spaces, not the marks.”"),
    _gd(point="To make n intervals, draw n − 1 marks.", say="“Tiny made 5 spaces.”", student="“For quarters, draw 3 marks.”",
        ell="Frame: “For quarters, draw ___ marks.”", tier2="Fold a strip into 4 and count the folds: 3.",
        watch="Saying yes. Response: “Count Tiny's intervals.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Label intervals 1/3.", say="“3 intervals: each is 1/3.”", student="“Each interval is 1/3.”",
        ell="Partners say the stem.", tier2="Color each interval.",
        watch="Writing 1/3, 2/3, 3/3 in the boxes. Response: “Each SPACE is 1/3.”"),
    _gd(point="Draw equal intervals.", say="“12 dots: 3 in each interval.”", student="“I drew 3 marks.”",
        ell="Frame: “I drew ___ marks.”", tier2="Fold a paper strip into 4 and copy the folds.",
        watch="Drawing 4 marks. Response: “Count the spaces you made.”"),
    _gd(point="Intervals must be equal.", say="“Same size?”", student="“No. The intervals are not equal.”",
        ell="Thumbs up or down, then the stem.", tier2="Lay a paper strip along each interval.",
        watch="Agreeing (5 intervals). Response: “Fifths are EQUAL.”"),
    _gd(point="The first mark is 1 interval from 0.", say="“Count the intervals, not the marks.”", student="“The mark is 1/5.”",
        ell="Frame: “The mark is ___.”", tier2="Hop from 0 to the dot: 1 hop of 5.",
        watch="Agreeing with Eva. Response: “How many hops from 0 to 1?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="6 intervals: each is 1/6.",
        steps="1. Start at 0. 2. Hop and count: 6. 3. Each interval is 1/6.",
        tell="“Hop the spaces.”", ell="Frame: “There are ___ equal intervals.”",
        tier2="Hop a finger.", watch="Writing 1/5 (counts marks). Response: “Count the spaces.”"),
    _gd(point="Label each interval 1/8.",
        steps="1. Count the intervals: 8. 2. Write 1/8 in every box.",
        tell="“Every space is the same size.”", ell="Frame: “Each interval is ___.”",
        tier2="Count with a finger first.", watch="Writing 1/7. Response: “Count the spaces again.”"),
    _gd(point="Match lines to fractions.",
        steps="1. Count the intervals on each line. 2. 3 = thirds, 10 = tenths, 2 = halves.",
        tell="“Count spaces on each line.”", ell="Forced choice for each: “thirds, tenths or halves?”",
        tier2="Write the number of intervals next to each line.", watch="Matching A to thirds. Response: “Count A's spaces.”"),
    _gd(point="★★ Draw 3 equal intervals.",
        steps="1. 3 intervals need 2 marks. 2. 6 dots: a mark every 2 dots. 3. Each is 1/3.",
        tell="“Marks between = intervals − 1.”", ell="Frame: “I drew ___ marks.”",
        tier2="Fold a strip into 3.", watch="Drawing 3 marks. Response: “Count your spaces.”"),
    _gd(point="★★ Draw 6 equal intervals.",
        steps="1. 6 intervals need 5 marks. 2. 12 dots: a mark every 2 dots.",
        tell="“Check every space is the same.”", ell="Frame: “I drew ___ marks.”",
        tier2="Count 2 dots, mark; count 2 dots, mark.", watch="Unequal spaces. Response: “Count the dots in each space.”"),
    _gd(point="★★ Marks are 1 fewer than intervals.",
        steps="1. 8 intervals: 7 marks. 2. 10 intervals: 9 marks.",
        tell="“Draw it if you are not sure.”", ell="Frame: “___ intervals: ___ marks.”",
        tier2="Draw a quick line to check.", watch="Writing 8 and 10. Response: “Draw 8 marks. How many spaces?”"),
    _gd(point="★★★ Cut every interval in half: quarters become eighths.", student="“I drew 4 more marks. Now there are 8 equal intervals. Each is 1/8.”",
        steps="1. Count the intervals: 4. 2. Draw a mark in the middle of each one: 4 marks. 3. Count the intervals again: 8. 4. Each is 1/8.",
        tell="“Cut every quarter in half.”", ell="Frame: “I drew ___ more marks. Each interval is ___.”",
        tier2="Fold a paper strip into 4, then fold it in half again and count the parts.", watch="Drawing 8 more marks. Response: “You need 8 intervals. You already have 4.”",
        reveals="Links halving each interval to a new unit fraction. Skip if overloaded."),
    _gd(point="★★★ Same fraction, different line lengths.", student="“C is the odd one out. It shows fifths.”",
        steps="1. Count intervals on each line. 2. A: 4, B: 4, C: 5. 3. Length does not change the fraction.",
        tell="“Count spaces, not length.”", ell="Frame: “___ is the odd one out because ___.”",
        tier2="Write the number of intervals next to each line.", watch="Choosing B (longest). Response: “Count the spaces on B.”",
        reveals="Knows the number of equal intervals sets the fraction."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count intervals.", ell="Read the task aloud once.", tier2="Line on the sheet; no prompting.",
        watch="Writing 1/6 (counts marks). Note it for tomorrow.", reveals="Counts intervals, not marks."),
    _gd(point="Marks between = intervals − 1.", ell="Read the task aloud once.", tier2="No adult prompting.",
        watch="Writing 5 or 6. Note it for tomorrow.", reveals="Knows how to draw equal intervals."),
]): p["guide"] = g

# ---------- CCSS test gap (G3 NF test Q5, Q6): label a NON-unit fraction as a point; which letter shows a fraction (branch tgaps) ----------
from defs._tgaps import exit_swap
import svg


def _lettered(n, pts, w=520, fs=26):
    """a 0 to 1 line in n intervals with dots and letters over some markers: pts = {marker index: letter}."""
    import re
    s = iline(n, w=w, fs=fs)
    vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
    inner = s[s.index('>') + 1:s.rindex('</svg>')]
    add = "".join(f'<circle cx="{30 + k / n * w:.1f}" cy="30" r="8" fill="#e8772e" stroke="#222" stroke-width="1.5"/>'
                  f'<text x="{30 + k / n * w:.1f}" y="2" font-size="{fs}" font-weight="bold" text-anchor="middle" font-family="Arial">{t}</text>'
                  for k, t in pts.items())
    return svg._svg(round(vw), round(vh + 30), f'<g transform="translate(0,30)">{inner}{add}</g>')


L["youdo"].insert(3, dict(stars=2, prompt="Split the line into 6 equal parts. Mark 5/6 as point A.", svg=iline(1, w=480, fs=26, blank=True, guides=12),
    a="5 marks between 0 and 1 at the sixths; point A on the 5th mark (one interval before 1)",
    guide=_gd(intro="In this problem we split a line into sixths. Then we mark 5/6 with the letter A.",
        point="★★ 5/6 means 5 intervals of 1/6 from 0. It is a point, not a space: A goes on the 5th mark, one sixth before 1.",
        steps=["Use every second dot: draw 5 marks. Now there are 6 equal intervals.", "Each interval is 1/6.",
               "Start at 0. Hop 5 intervals: 1/6, 2/6, 3/6, 4/6, 5/6.", "Put a dot on that mark. Write A above it."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "step": "1/6", "labels": ["0", "1"]}],
        tell="“Hop the spaces from 0. Stop on the 5th mark.”",
        ell="Frame: “A is 5 sixths. I hopped 5 intervals from 0.”",
        tier2="Fold a paper strip into 6 equal parts. Lay it on the line. Count 5 parts from 0.",
        watch="Putting A in the middle of the 5th space. Response: “A fraction is a point on a mark. Put A on the mark where the 5th hop lands.”")))
exit_swap(L, dict(wide=True, prompt="Which letter shows 1/6? Circle it.", svg=_lettered(6, {1: "A", 3: "B", 5: "C"}),
    work=choices(["A", "B", "C"]), a="A",
    guide=_gd(intro="In this problem the line is in sixths. We find the letter at 1/6.",
        steps=["Count the intervals: 6. Each is 1/6.", "Hop 1 interval from 0.", "The letter there is A. Circle A."],
        tools=[{"k": "numberline", "from": 0, "to": 1, "step": "1/6", "labels": ["0", "1"]}],
        point="1/6 is 1 interval from 0.",
        reveals="A. Students who circle C may count back from 1, or read 5/6.",
        ell="Read the letters aloud.", tier2="Read aloud; let them hop with a finger.",
        watch="Circling B or C. Note it for tomorrow.")), steps=["5 intervals need 2 end marks: 0 and 1.", "The marks between make the other spaces.", "Marks between = intervals − 1: 5 − 1 = 4."])
# Page caps: none of these is a multi-step word problem, but the sheet's word-count test gave some of them a grid working
# area ("How many equal intervals ...? What fraction ...?"). Mark them single-step so the sheet keeps to 5 pages.
for _k in ("ido", "wedo", "youdo", "exit"):
    for _q in L[_k]:
        _q.setdefault("multistep", False)
# The exit holds 1 problem on this sheet: the test item (which letter shows 1/6) goes first; the 7 intervals item follows.
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]
