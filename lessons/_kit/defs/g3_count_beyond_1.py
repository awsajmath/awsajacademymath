"""G3 · Count beyond 1.
Sources: WRM Y4 Spring Block 3 (Fractions) Step 2 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn: number lines from 0 to 2 with every whole number marked and equal steps,
arrows to read, boxes to fill, and number tracks to count on and back in unit and non-unit fractions past 1 whole
(mixed numbers, always stacked). No improper fractions, no comparing (W09). Upgraded 24 Nov: warm4, student intro,
full notes, Qatari money, no slash fractions in pictures."""
from defs._yb20 import BOX, choices, finish, sheet_guide, warm_guide, _gd, big, fr, xeq, barsm, mline, track, M, NC, poly
from lessons import money_svg

MX = lambda fs=36: xeq([("m", None, None, None)], fs=fs, write=True)       # a mixed number to write
NL2 = lambda d, hi=2, marks=(): [{"k": "numberline", "from": 0, "to": hi, "den": d, "labels": "ends", "marks": [round(k / d, 4) for k in marks]}]

L = dict(
    id="G3_Count_beyond_1", warm_h=30, check_h=48,
    tools=["numberline", "fractionbar", "mixedfrac", "numbertrack"],
    grade="Grade 3",
    title="Count beyond 1",
    ican="I can count on and back in fractions past 1 whole.",
    ccss="3.NF.A.1",
    wrm="WRM Year 4 · Spring Block 3 · Step 2",
    student_intro="In this lesson we will count in fractions past 1 whole. After 1 we keep the 1 and count the parts again.",
    warm4=[
        dict(q=big("7 × 4 ="), a="28", slide="7 × 4 = ___", strand="Multiply", when="fluency", calc=True),
        dict(q=big("703 − 256 ="), a="447", slide="703 − 256 = ___", strand="Add and subtract", when="last month", calc=True),
        dict(q=f'Count the money.<div class="vis">{money_svg([1, 1], [50], grade="Grade 3")}</div>{big(f"QR {BOX} and {BOX} dh")}', a="QR 2 and 50 dh",
             slide="Count the money: QR 1, QR 1 and 50 dh.", strand="Money", when="last term"),
        dict(q=f'Name the shape. Circle.<div class="vis">{poly(4, r=50)}</div>{choices(["triangle", "quadrilateral", "pentagon"])}', a="quadrilateral",
             slide="A shape has 4 sides. Is it a triangle, a quadrilateral or a pentagon?", strand="Shapes", when="last term"),
    ],
    prereq=[
        dict(q=f'Count in fifths.<div class="vis">{track([(1, 5), (2, 5), None], fs=26, ch=80, minw=80)}</div>', a="3/5", slide="Count in fifths: 1/5, 2/5, ___"),
        dict(q=f'Write the whole number.<div class="vis">{xeq([(4, 4), "=", "box"], fs=40, write=True)}</div>', a="1", slide="4/4 = ___"),
        dict(q=f'What fraction is shaded?<div class="vis">{NC(barsm(3, 2, n=1, w=200, h=60))}</div>{xeq([(None, None)], fs=30, write=True)}', a="2/3", slide="What fraction is shaded?"),
    ],
    intro=dict(
        vocab=[("mixed number", "a whole number and a fraction, like 1 1/4"), ("count on", "say the next number each time"),
               ("whole number", "0, 1, 2, 3 and so on")],
        svg=mline(2, 0, 3, w=600, fs=26, show={1, 3, 5}),
        rule="When we count past 1 whole, we keep the whole number and count the parts again: 1/2, 1, 1 1/2, 2, 2 1/2, 3.",
        stem="After 1 comes 1 and ___. After 1 ___ comes ___.",
    ),
    ido=[
        dict(prompt="What number is the arrow pointing to?", svg=mline(5, 0, 1, w=420, fs=26, arrows={3: None}), work="", a="3/5"),
        dict(prompt="Count on in quarters. Complete the number line.", svg=mline(4, 0, 2, w=600, fs=24, show={1, 2, 3}, boxes={5, 6, 7}, bw=62), work="",
             a="1 1/4, 1 2/4, 1 3/4"),
        dict(prompt="Count on in 2/6. Write the next 2 numbers.", svg=track([(2, 6), (4, 6), "1", M(1, 2, 6), None, None], fs=24, ch=84, minw=90),
             work="", a="1 4/6, 2"),
    ],
    wedo=[
        dict(prompt="Count on in thirds. Complete the number line.", svg=mline(3, 0, 2, w=520, fs=24, show={1, 2}, boxes={4, 5}, bw=62), work="", a="1 1/3, 1 2/3"),
        dict(prompt="What number is the arrow pointing to?", svg=mline(5, 0, 2, w=560, fs=24, arrows={8: None}), work="", a="1 3/5"),
        dict(prompt="Tiny counts on in sixths. Is Tiny right?", svg=track([M(1, 4, 6), M(1, 5, 6), M(2, 1, 6)], fs=24, ch=84, minw=96),
             work=choices(["Yes", "No"]) + big(f'Tiny missed {BOX}'), a="No. Tiny missed 2: 1 4/6, 1 5/6, 2, 2 1/6."),
        dict(prompt="Count back in quarters. Write the next 2 numbers.", svg=track(["2", M(1, 3, 4), M(1, 2, 4), None, None], fs=24, ch=84, minw=90),
             work="", a="1 1/4, 1"),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count on in fifths. Complete the number line.", svg=mline(5, 0, 2, w=680, fs=22, show={1, 2, 3, 4}, boxes={6, 7, 8, 9}, bw=58),
             work="", a="1 1/5, 1 2/5, 1 3/5, 1 4/5"),
        dict(stars=1, prompt="Count on in tenths. Write the next 2 numbers.", svg=track([(8, 10), (9, 10), "1", None, None], fs=24, ch=84, minw=96),
             work="", a="1 1/10, 1 2/10"),
        dict(stars=1, prompt="What number is the arrow pointing to?", svg=mline(6, 0, 2, w=560, fs=22, arrows={11: None}), work="", a="1 5/6"),
        dict(stars=2, prompt="Count on in fifths. Write the missing numbers.", svg=track([M(1, 2, 5), M(1, 3, 5), None, "2", None, M(2, 2, 5)], fs=22, ch=80, minw=84),
             work="", a="1 4/5 and 2 1/5"),
        dict(stars=2, prompt="Tiny counts on in quarters. What comes after 1? Circle.", svg=track([(2, 4), (3, 4), "1", None], fs=24, ch=84, minw=90),
             work=choices(["1/4", "1 1/4", "2"]), a="1 1/4 (not 1/4)"),
        dict(stars=2, prompt="Count back in eighths. Write the next 2 numbers.", svg=track([M(2, 1, 8), "2", None, None], fs=24, ch=84, minw=96),
             work="", a="1 7/8, 1 6/8"),
        dict(stars=3, prompt="What is each jump? Write the next 2 numbers.", svg=track([M(1, 2, 8), M(1, 4, 8), M(1, 6, 8), None, None], fs=24, ch=84, minw=96),
             work=xeq(["Each jump is", (None, None)], fs=30, write=True), a="Each jump is 2/8. 2, 2 2/8"),
        dict(stars=3, prompt="Sam counts back in 2/5 from 2. Write the missing numbers.", svg=track(["2", M(1, 3, 5), M(1, 1, 5), None, None, None], fs=22, ch=80, minw=84),
             work="", a="4/5, 2/5, 0"),
    ],
    exit=[
        dict(wide=True, prompt="Count on in eighths. Write the next 3 numbers.", svg=track([(6, 8), (7, 8), "1", None, None, None], fs=24, ch=84, minw=90),
             work="", a="1 1/8, 1 2/8, 1 3/8"),
        dict(wide=True, prompt="Count on in 3/7. Write the next 2 numbers.", svg=track([M(1, 1, 7), M(1, 4, 7), None, None], fs=24, ch=84, minw=96),
             work="", a="2, 2 3/7"),
    ],
)

# ---------- Guide D (WRM Y4 Spring Block 3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y4 · Spring · Block 3 · Step 2 · Count beyond 1"
L["guide_url"] = "https://drive.google.com/file/d/1BKfUojooR3P6K45Jtvwx_xF6V1ZsXp6Y/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When we count in fractions past 1, we keep the whole number and count the parts again: “3/4, 1, 1 1/4, 1 2/4, 1 3/4, 2.”</p>
<div class="dnm"><b>Do not miss:</b> say every whole number as you pass it (1, 2). After 1 comes 1 1/4, not 1/4. Counting back, the fraction part gets smaller and the whole number drops after it reaches 0 parts.</div>
<h4>Key model</h4><p>A number line from 0 to 2 with every whole number marked, and a number track.</p>
<h4>Avoid</h4><p>Improper fractions (W09) and comparing. Do not write 1 4/4: it is 2.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, easy to hard. 4 minutes. Rotate: multiply facts, subtract 3-digit numbers, money in QR, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in fifths: 3/5, 4/5.</li><li>4/4 = 1.</li><li>Name 2/3.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count 1/5, 2/5, 3/5, practice counting in fractions up to 1 on a fraction strip before the lesson.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>mixed number</b> = a whole number and a fraction, like 1 1/4</li><li><b>count on</b> = say the next number each time</li><li><b>whole number</b> = 0, 1, 2, 3</li></ul>
<h4>Teacher words</h4><ul><li>“Say the whole number, then the parts.”</li><li>“After 1 comes 1 and 1/4.”</li><li>“How many parts make the next whole?”</li></ul>
<h4>Routine</h4><p>Find the step size, count on with a finger on each tick, say each whole number out loud, write the mixed number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read an arrow in fifths up to 1.</li><li>Count on in quarters past 1 on a 0 to 2 line.</li><li>Count on in 2/6 on a track past 1 and on to 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Starting again at 1/4 after 1:</b> “You still have the 1 whole. Say 1 and 1/4.”</li><li><b>Counting the ticks, not the jumps:</b> “Count the jumps.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners count aloud together, touching each tick; one writes, one checks.</p>
<h4>Watch for</h4><ul><li><b>Missing the whole number (1 5/6, 2 1/6):</b> “What is 1 5/6 and 1/6 more?”</li><li><b>Counting back: 1 2/4, 1 3/4:</b> “Back means smaller.”</li></ul>
<h4>If stuck</h4><p>Lay fraction strips end to end: one whole strip, then count parts on the second strip.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Number lines from 0 to 2 on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count on past 1 in unit fractions. Leave counting in non-unit steps (★★★) until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6/8, 7/8, 1, 1 1/8, 1 2/8, 1 3/8. Shows: counts on past 1.</li><li>1 1/7, 1 4/7, 2, 2 3/7. Shows: counts in a non-unit step past a whole.</li></ul>
<h4>Show call</h4><p>Ben counts in tenths: 1 8/10, 1 9/10, 1 1/10. “Is Ben right?” (No. After 1 9/10 comes 2.)</p>""",
    "Sheet": sheet_guide("“After 1 comes 1 and ___.” “Each jump is ___.”", "Number lines from 0 to 2, fraction strips, a floor number line."),
}
L["warm_guide"] = warm_guide(["multiply facts", "subtract 3-digit numbers", "money in QR", "shapes"],
                             "Read the boxes aloud. Have a multiplication chart, base ten blocks, plain QR notes and coins, shape cards.")
L["learn_guide"] = _gd(intro="In this lesson we will count in fractions past 1 whole. After 1 we keep the 1 and count the parts again.",
    point="Counting past 1: the whole stays, the parts start again. 1 1/4 means 1 whole and 1 more quarter, 5 jumps of 1/4 from 0.",
    ell="Pre-teach 3 words: mixed number (point to the 1 and the 1/4), count on (step forward), whole number (point to the big ticks).",
    student="“After 1 comes 1 and ___.” Rehearse: choral, partner, alone.",
    tier2="Walk a floor number line from 0 to 2 in quarters, saying each number. Lay fraction strips end to end: 1 whole strip, then parts.",
    watch="Students who say 1/4 after 1. Response: “You still have the 1 whole. Say 1 and 1/4.”")

finish(L, {
    "prereq": [
        dict(intro="In this problem we count in fifths.", point="Each step is 1/5: 1/5, 2/5, 3/5.", ell="Chorus the count.",
             tier2="Point to a 5-part strip as you count.", watch="Writing 3/6 (changes the bottom). Response: “The parts stay fifths.”"),
        dict(intro="In this problem we write 4/4 as a whole number.", point="All 4 quarters make 1 whole.", ell="Frame: “4/4 is ___ whole.”",
             tier2="Shade all 4 parts of a strip.", watch="Writing 4 or 0. Response: “All the parts make 1 whole.”"),
        dict(intro="In this problem we name a fraction.", point="3 equal parts, 2 shaded: 2/3.", ell="Frame: “___ is shaded.”",
             tier2="Touch and count the parts.", watch="Writing 2/1. Response: “Count ALL the parts.”",
             stuck="Gate: if counting to 1 in fractions is not secure, practice it first.", tools=[{"k": "fractionbar", "den": 3, "shaded": 2}]),
    ],
    "ido": [
        dict(intro="In this problem we read an arrow in fifths.", point="5 equal steps from 0 to 1: fifths. The arrow is 3 jumps from 0: 3/5.",
             steps=["Count the jumps from 0 to 1: 5.", "Count the jumps to the arrow: 3.", "Write 3/5."],
             say="“Count the jumps, not the lines.”", student="“The arrow points to 3/5.”",
             ell="Hop a finger on each jump; chorus 1/5, 2/5, 3/5.", tier2="Lay a fifths strip on the line.",
             watch="Writing 3/6 (counts the marks). Response: “Count the jumps from 0 to 1.”", tools=NL2(5, 1, [3])),
        dict(intro="In this problem we count on past 1.", point="After 1 we keep the 1 whole and count quarters again: 1 1/4 is 1 whole and 1 quarter.",
             steps=["Count 1/4, 2/4, 3/4, 1.", "Keep the 1: 1 1/4.", "Then 1 2/4, 1 3/4, 2."],
             say="“After 1, I do not start again at 1/4. I have 1 whole AND 1/4.”", student="“After 1 comes 1 and 1/4.”",
             ell="Point to the 1 and the 1/4 as you say “1 and 1/4”.", tier2="A whole strip, then a quarters strip after it.",
             watch="Writing 1/4 after 1. Response: “Where is the 1 whole? Keep it.”", tools=NL2(4, 2, [5, 6, 7])),
        dict(intro="In this problem we count on in 2/6.", point="Each jump is 2/6. 6/6 is 1, so after 4/6 comes 1, then 1 2/6, 1 4/6, then 1 6/6 = 2.",
             steps=["Each jump is 2/6.", "4/6 and 2/6 make 6/6: 1.", "Keep the 1: 1 2/6, 1 4/6.", "1 4/6 and 2/6 make 2."],
             say="“1 4/6 and 2/6 more?”", student="“1 6/6 is 2.”",
             ell="Frame: “The next number is ___.”", tier2="Hop 2 sixths at a time on a 0 to 2 line.",
             watch="Writing 1 6/6. Response: “6/6 is a whole. What whole number is it?”", tools=NL2(6, 2)),
    ],
    "wedo": [
        dict(intro="In this problem we count on in thirds past 1.", point="1/3, 2/3, 1, then keep the 1: 1 1/3, 1 2/3, 2.",
             steps=["Touch each tick: 1/3, 2/3, 1.", "Keep the 1: 1 1/3.", "Then 1 2/3."],
             ell="Partners count aloud together; A writes, B checks.", tier2="Count on fingers in thirds.",
             watch="Writing 4/3. Response: “Use the whole number: 1 and 1/3.”", tools=NL2(3, 2, [4, 5])),
        dict(intro="In this problem we read an arrow past 1.", point="5 steps make 1: fifths. Start at 1 and count on: 1 1/5, 1 2/5, 1 3/5.",
             steps=["Find the step size: fifths.", "Start at 1.", "Count on to the arrow: 1 3/5."],
             say="“Start counting from the nearest whole number.”", ell="Frame: “The arrow points to ___.”",
             tier2="Hop a counter from 1.", watch="Writing 3/5. Response: “Is the arrow before or after 1?”", tools=NL2(5, 2, [8])),
        dict(intro="In this problem we check Tiny's count.", point="1 5/6 and 1/6 more is 1 6/6 = 2. Tiny jumped over the whole number 2.",
             steps=["Read 1 5/6.", "Add 1/6: 1 6/6.", "6/6 is 1, so it is 2.", "Circle No. Write 2."],
             ell="Frame: “Tiny missed ___.”", tier2="Count on in sixths on a 0 to 3 line.",
             watch="Circling Yes. Response: “What is 1 5/6 and 1/6 more?”", tools=NL2(6, 3)),
        dict(intro="In this problem we count back in quarters.", point="Counting back, the fraction part gets smaller: 1 3/4, 1 2/4, 1 1/4, then 1.",
             steps=["Start at 2.", "Back 1/4: 1 3/4, 1 2/4.", "Then 1 1/4, then 1."],
             ell="Frame: “Before ___ comes ___.”", tier2="Point to a 0 to 2 line in quarters while counting back.",
             watch="Writing 1 3/4 again. Response: “Back means smaller.”", tools=NL2(4, 2)),
    ],
    "youdo": [
        dict(intro="Complete the number line.", point="After 1 keep the 1: 1 1/5, 1 2/5, 1 3/5, 1 4/5, then 2.",
             steps=["1. Count on from 0 in fifths.", "2. At 1, keep the 1.", "3. Write 1 1/5, 1 2/5, 1 3/5, 1 4/5."],
             tell="“Say every whole number out loud.”", ell="Frame: “After 1 comes 1 and ___.”",
             tier2="Count on fingers.", watch="Writing 1/5 after 1. Response: “Where is the 1 whole?”", tools=NL2(5, 2, [6, 7, 8, 9])),
        dict(intro="Count on in tenths.", point="9/10, then 1, then 1 1/10, 1 2/10.",
             steps=["1. After 9/10 comes 1.", "2. Keep the 1.", "3. Write 1 1/10 and 1 2/10."],
             tell="“10/10 is 1.”", ell="Frame: “After 1 comes ___.”",
             tier2="Use a 0 to 2 tenths line.", watch="Writing 11/10. Response: “Write it with the whole number.”", tools=NL2(10, 2)),
        dict(intro="Read the arrow.", point="6 steps make 1: sixths. The arrow is 5 steps after 1: 1 5/6.",
             steps=["1. Count the steps from 0 to 1: 6.", "2. Start at 1.", "3. Count to the arrow: 1 5/6."],
             tell="“Start at the whole number before the arrow.”", ell="Frame: “The arrow points to ___.”",
             tier2="Hop a counter.", watch="Writing 5/6. Response: “Is the arrow after 1?”", tools=NL2(6, 2, [11])),
        dict(intro="Fill in the missing numbers.", point="Fifths: 1 3/5, 1 4/5, 2, 2 1/5, 2 2/5.",
             steps=["1. Count on in fifths.", "2. After 1 4/5 comes 2.", "3. After 2 comes 2 1/5."],
             tell="“Say the whole number when you reach it.”", ell="Frame: “After ___ comes ___.”",
             tier2="Use a 0 to 3 line in fifths.", watch="Writing 1 5/5. Response: “5/5 is a whole: 2.”", tools=NL2(5, 3)),
        dict(intro="Choose what comes after 1.", point="After 1, keep the 1 whole: 1 1/4.",
             steps=["1. Count 2/4, 3/4, 1.", "2. Keep the 1.", "3. Circle 1 1/4."],
             tell="“Do not start again at 1/4.”", ell="Frame: “After 1 comes ___.”",
             tier2="A whole strip and a quarter strip.", watch="Circling 1/4. Response: “Where did the 1 whole go?”", tools=NL2(4, 2)),
        dict(intro="Count back in eighths.", point="Before 2 comes 1 7/8, then 1 6/8.",
             steps=["1. Start at 2 1/8.", "2. Back 1/8: 2.", "3. Back again: 1 7/8, 1 6/8."],
             tell="“Back past 2: 1 and 7/8.”", ell="Frame: “Before 2 comes ___.”",
             tier2="Use a 0 to 3 line in eighths.", watch="Writing 2 7/8. Response: “Is 2 7/8 more or less than 2?”", tools=NL2(8, 3)),
        dict(intro="Find the jump, then count on.", point="Each jump is 2/8. 1 6/8 + 2/8 = 2, then 2 2/8.",
             steps=["1. Compare 2 numbers: 2/8 more.", "2. 1 6/8 and 2/8 make 2.", "3. 2 and 2/8: 2 2/8."],
             tell="“Find the jump first.”", ell="Frame: “Each jump is ___.”",
             tier2="Hop on an eighths line.", watch="Writing 1 8/8. Response: “8/8 is a whole: 2.”",
             reveals="Counts in non-unit steps past a whole.", tools=NL2(8, 3)),
        dict(intro="Count back in 2/5.", point="1 1/5 back 2/5 is 4/5, then 2/5, then 0.",
             steps=["1. 1 1/5 is 6/5.", "2. Back 2/5: 4/5.", "3. Then 2/5, then 0."],
             tell="“Go back past 1.”", ell="Frame: “Before ___ comes ___.”",
             tier2="Hop back on a fifths line.", watch="Writing 1 4/5. Response: “Back means smaller.”",
             reveals="Counts back in non-unit steps past a whole.", tools=NL2(5, 2)),
    ],
    "exit": [
        dict(intro="Count on in eighths.", point="1, 1 1/8, 1 2/8, 1 3/8.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 1/8 after 1. Note it for tomorrow.", reveals="Counts on past 1."),
        dict(intro="Count on in 3/7.", point="1 4/7 + 3/7 = 2, then 2 3/7.", ell="Read the task aloud once.", tier2="No prompting.",
             watch="Writing 1 7/7. Note it for tomorrow.", reveals="Counts in a non-unit step past a whole."),
    ],
})

from defs._yb20 import no_slash  # noqa: E402
no_slash(L)
