"""G2 · Number line to 1,000.
Sources: WRM Y3 Autumn Block 1 Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one clean number line per
problem, labelled start and end, write-in boxes under marks or in arrow boxes above the line. Values are exact
(estimating is the next step)."""
import svg
from lessons import BOX, SBOX, _gd
from defs._yb07 import (w4, fr, big, choices, vis, NLT, warm_guide, guide_url, TF, nl)
from defs._yb03 import flats as _flats
from lessons import yes_no

H = dict(W=420, fs=26, abw=66)          # half-width lines: bigger text
EACH = fr(f'Each interval is {BOX}')

W4, WARM = w4([
    dict(q=big("4 × 5 = {B}"), a="20", slide="4 × 5 = ___", strand="Times tables", when="fluency", calc=True),
    dict(q=big("Double 7 = {B}"), a="14", slide="Double 7 = ___", strand="Doubling", when="last week"),
    dict(q=f'Count the dots.{vis(svg.dot_array(3, 4, r=13, gap=36))}<p class="big">3 × 4 = {SBOX}</p>', a="12",
         slide="3 rows of 4 dots. 3 × 4 = ___", strand="Arrays", when="last month"),
    dict(q=big("64 + 25 = {B}"), a="89", slide="64 + 25 = ___", strand="Add", when="last term", calc=True),
])

L = dict(
    id="G2_Number_line_to_1000", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "pvchart"],
    grade="Grade 2",
    title="Number line to 1,000",
    ican="I can read and write numbers on a number line to 1,000.",
    ccss="2.MD.B.6, 2.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 1 · Step 10",
    warm_domains=["Times tables", "Doubling", "Arrays", "Add"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Write the number.{vis(nl(0, 100, 10, labels=[0, 50, 100], arrows=[(70, None)], W=340, fs=24, abw=60))}', a="70",
             slide="0 to 100 in 10s. The arrow points to ___."),
        dict(q=f'Count in 100s.<p class="big">200, 300, {SBOX}</p>', a="400", slide="Count in 100s: 200, 300, ___"),
        dict(q=f'Count in 50s.<p class="big">50, 100, {SBOX}</p>', a="150", slide="Count in 50s: 50, 100, ___"),
    ],
    intro=dict(
        vocab=[("number line", "numbers at points on a line"), ("interval", "the gap between two marks"), ("halfway", "in the middle")],
        svg=nl(0, 1000, 10, labels="all", red=[500], W=760, fs=20),
        rule="Read the start and the end. Count the intervals. 0 to 1,000 with 10 intervals: each interval is 100.",
        stem="The start is ___. The end is ___. There are ___ intervals. Each interval is ___.",
    ),
    ido=[
        dict(wide=True, prompt="1. Write the missing numbers. 2. Complete.",   # picture option (decision 8): a hundred flat under each interval
             svg=svg.stack(nl(0, 1000, 10, labels=[0, 100, 200, 1000], boxes=[400, 700], W=760, fs=22), _flats(10, s=5, per_row=10, gap=21), gap=6).replace("<svg ", '<svg data-write="1" ', 1),
             work=EACH, a="400 and 700 · each interval is 100",
             notes="DO: Touch each gap and count: 10 intervals. SAY: “The start is 0. The end is 1,000. 10 intervals. Each interval is 100.” Count in 100s along the line to fill the boxes."),
        dict(wide=True, prompt="Write the number halfway.", svg=nl(600, 700, 2, labels="ends", red=[650], boxes=[650], W=520, fs=26), work="", a="650",
             notes="THINK ALOUD: “600 to 700 is 100. Half of 100 is 50. 600 and 50 more is 650.” SAY: “650 is halfway between 600 and 700.”"),
        dict(wide=True, prompt="1. Complete. 2. Write the missing numbers.", svg=nl(0, 500, 10, labels=[0, 500], arrows=[(150, None), (350, None)], W=760, fs=22),
             work=EACH, a="each interval is 50 · 150 and 350",
             notes="ASK: “Does it count in 100s?” Count the intervals: 10. SAY: “0 to 500 in 10 intervals: each interval is 50.” Count in 50s: 50, 100, 150."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the missing numbers.", svg=nl(200, 300, 10, labels=[200, 300], arrows=[(240, None), (270, None)], W=760, fs=22), work="",
             a="240 and 270", notes="ASK: “Start? End? How many intervals?” (200, 300, 10.) “Each interval is 10.” Count in 10s from 200."),
        dict(wide=True, prompt="Draw an arrow to 600.", svg=nl(0, 1000, 10, labels=[0, 1000], draw=True, room=40, W=760, fs=22), work="",
             a="An arrow at the 6th mark", notes="Partners: count in 100s, touching each mark. Stop at 600. Draw the arrow above the mark."),
        dict(prompt="Write the number halfway.", svg=nl(500, 900, 4, labels="ends", boxes=[700], **H), work="", a="700",
             notes="ASK: “What is halfway between 500 and 900?” Count the intervals: 4. Each is 100. Halfway is 2 intervals: 700."),
        dict(prompt="Write the number.", svg=nl(210, 220, 10, labels="ends", arrows=[(214, None)], **H), work="", a="214",
             notes="ASK: “210 to 220 in 10 intervals. Each interval is?” (1.) Count on in 1s: 211, 212, 213, 214."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the missing numbers.", svg=nl(0, 1000, 10, labels=[0, 1000], boxes=[200, 500, 800], W=760, fs=22), work="", a="200, 500, 800"),
        dict(stars=1, prompt="Write the number halfway.", svg=nl(300, 400, 2, labels="ends", boxes=[350], **H), work="", a="350"),
        dict(stars=1, prompt="Complete.", svg=nl(400, 500, 10, labels="ends", **H), work=EACH, a="10"),
        dict(stars=2, wide=True, prompt="Write the missing numbers.", svg=nl(100, 200, 10, labels=[100, 200], arrows=[(130, None), (180, None)], W=760, fs=22), work="", a="130 and 180"),
        dict(stars=2, wide=True, prompt="Draw an arrow to 480.", svg=nl(400, 500, 10, labels="ends", draw=True, room=40, W=760, fs=22), work="", a="An arrow at the 8th mark"),
        dict(stars=2, prompt="1. Complete. 2. Write the number.", svg=nl(0, 200, 10, labels="ends", arrows=[(60, None)], **H), work=EACH, a="20 · 60"),
        dict(stars=3, wide=True, prompt="Tiny says: “This number line counts in 100s.” Is Tiny right? Circle Yes or No.", svg=nl(0, 1000, 20, labels=[0, 1000], W=760, fs=22),
             work=yes_no() + EACH, a="No · each interval is 50"),
        dict(stars=3, wide=True, prompt="A is 450. B is 100 less. Write B.", svg=nl(0, 1000, 20, labels=[0, 500, 1000], arrows=[(450, "A"), (350, "B")], W=760, fs=22, abw=48),
             work=fr(f'B = {BOX}'), a="350"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", svg=nl(0, 1000, 10, labels="ends", W=640, fs=22), work=EACH, a="100"),
        dict(wide=True, prompt="Write the number.", svg=nl(200, 400, 2, labels="ends", arrows=[(300, None)], W=520, fs=24), work="", a="300"),
    ],
)
L["student_intro"] = "In this lesson we will read and write numbers on a number line to 1,000."

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 10 · Number line to 1,000"
L["guide_url"] = guide_url("G2", 1, 10)
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The value of each interval depends on the start, the end and how many intervals there are: “The start is ___. The end is ___. There are ___ intervals. Each interval is ___.”</p>
<div class="dnm"><b>Do not miss:</b> count the intervals (gaps), not the marks. Not every line counts in 100s: 50s, 10s, 20s and 1s too. Label the marks first.</div>
<h4>Key model</h4><p>One number line, start and end labeled; label every mark before placing a number.</p>
<h4>Avoid</h4><p>Estimating positions (next step): here every value is exact.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: times tables, doubling, arrays, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a 0 to 100 line in 10s.</li><li>Count in 100s.</li><li>Count in 50s.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count on in 100s from 200 or fill a 0 to 100 line in 10s, run the instructional assistant pre-teach (0 to 50 in 5 intervals) first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = numbers at points on a line</li><li><b>interval</b> = the gap between two marks</li><li><b>halfway</b> = in the middle</li></ul>
<h4>Teacher words</h4><ul><li>“What is the start? What is the end?”</li><li>“How many intervals? What is each interval worth?”</li><li>“What number is halfway? How do you know?”</li></ul>
<h4>Routine</h4><p>Read the ends, count the gaps, find the interval, label the marks, then read or place.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>0 to 1,000 in 10 intervals: each is 100.</li><li>Halfway between 600 and 700: 650.</li><li>0 to 500 in 10 intervals: each is 50.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the marks</b> (11) not the gaps (10): “Touch each gap.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the start, end and intervals. B says what each interval is worth. Then both label the marks.</p>
<h4>Watch for</h4><ul><li><b>Assumes 100s on every line:</b> “Read both ends first. How many gaps?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Students label marks in pencil before writing answers.</p>
<h4>Skip if overloaded</h4><p>Protect: read the ends, count the intervals, find the value, label. Leave the ★★★ problems until lines in 100s are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Each interval is 100. Shows: interval value from the ends and the count.</li><li>300. Shows: reads an exact value at the midpoint.</li></ul>
<h4>Show call</h4><p>Show Tiny's line (0 to 1,000, 20 intervals): “It goes up in 100s.” “Is Tiny correct? How do you know?” (No: 50s.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The start is ___. The end is ___.” “There are ___ intervals.” “Each interval is ___.”</p><h4>Support</h4><p>A blank number line strip and a pencil to label marks.</p>""",
}
L["warm_guide"] = warm_guide("Read every box aloud. Help: count in 5s 4 times; double 7 is 7 + 7; count the dots in rows of 4; add tens, then ones.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a number line to 100.", steps=["Each interval is 10.", "Count in 10s to the arrow.", "Write 70."], tools=[NLT(0, 100, 10, labels=[0, 50, 100], marks=[{"at": 70, "show": "?"}], answer=70)],
        point="Read a line in 10s.", say="“Count the jumps in 10s.”", ell="Frame: “The arrow points to ___.”", tier2="Touch each mark and count in 10s.",
        watch="Writing 7. Response: “Each mark is 10 more.”", stuck="Gate: run the instructional assistant pre-teach (0 to 50 in 5 intervals)."),
    _gd(intro="In this problem we count in 100s.", steps=["200, 300 ...", "Add 100: 400."], tools=[NLT(0, 1000, 100, labels="all")],
        point="Count in 100s.", say="“What comes after 300?”", ell="Choral count in 100s.", tier2="Use flats: add one each time.", watch="Writing 301. Response: “Count in 100s, not 1s.”"),
    _gd(intro="In this problem we count in 50s.", steps=["50, 100 ...", "Add 50: 150."], tools=[NLT(0, 300, 50, labels="all")],
        point="Count in 50s.", say="“50 more than 100?”", ell="Choral count in 50s.", tier2="Count QR 50 notes: 50, 100, 150.", watch="Writing 200. Response: “50 more, not 100 more.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number line, interval and halfway.",
                       point="Each interval is the same size. Start to end is shared equally into the intervals, so 1,000 in 10 intervals makes 100 each.",
                       ell="Point to one gap: “This gap is one interval.” Chorus it. Say “gap” alongside “interval”.",
                       student="“The start is ___. The end is ___. There are ___ intervals. Each interval is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Give a paper strip line. Students touch and count each gap, then write each mark's number.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find the missing numbers on 0 to 1,000.", steps=["Start 0. End 1,000.", "Count the intervals: 10.", "Each interval is 100.", "Count in 100s: 400, 700."],
        tools=[NLT(0, 1000, 100, labels=[0, 100, 200, 1000], marks=[{"at": 400, "show": "?"}, {"at": 700, "show": "?"}])],
        point="Find the interval, then label.", say="“How many intervals? What is each worth?”", student="“There are 10 intervals. Each interval is 100.”",
        ell="Point to one gap and say “interval”.", tier2="Label every mark in pencil first.", watch="Counting 11 marks. Response: “Count the gaps, not the marks.”"),
    _gd(intro="In this problem we find halfway between 600 and 700.", steps=["600 to 700 is 100.", "Half of 100 is 50.", "600 + 50 = 650."], tools=[NLT(600, 700, 10, labels="ends", marks=[{"at": 650, "show": "?"}], answer=650)],
        point="Halfway is the middle mark.", say="“Half of 100?”", student="“650 is halfway between 600 and 700.”", ell="Frame: “Halfway is ___.”",
        tier2="Fold a paper strip in half.", watch="Writing 605. Response: “Halfway is 50 more, not 5 more.”"),
    _gd(intro="In this problem the line is 0 to 500.", steps=["Start 0. End 500.", "10 intervals.", "Each interval is 50.", "Count in 50s: 150, 350."],
        tools=[NLT(0, 500, 50, labels=[0, 500], marks=[{"at": 150, "show": "?"}, {"at": 350, "show": "?"}])],
        point="Not every line counts in 100s.", say="“Does it count in 100s? How do you know?”", student="“The number line is counting up in 50s.”",
        ell="Forced choice: “100s or 50s?”", tier2="Count QR 50 notes along the marks.", watch="Writing 300 and 700 (100s). Response: “The end is 500. Read both ends.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem the line is 200 to 300.", steps=["10 intervals.", "Each interval is 10.", "Count in 10s: 240, 270."], tools=[NLT(200, 300, 10, labels=[200, 300], marks=[{"at": 240, "show": "?"}, {"at": 270, "show": "?"}])],
        point="Lines in 10s.", say="“Start? End? How many intervals?”", student="“Each interval is 10.”", ell="Partners say the stem.", tier2="Label every mark first.",
        watch="Writing 600 and 900. Response: “The start is 200, the end is 300.”"),
    _gd(intro="In this problem we draw an arrow to 600.", steps=["Each interval is 100.", "Count in 100s to 600.", "Draw the arrow."], tools=[NLT(0, 1000, 100, labels=[0, 1000])],
        point="Place an exact number.", say="“Touch each mark as you count.”", student="“600 is 6 intervals from 0.”", ell="Count aloud together.", tier2="Label the marks in pencil first.",
        watch="Arrow at the 7th mark (counted 0 as 100). Response: “Start at 0. The first jump is 100.”"),
    _gd(intro="In this problem we find halfway between 500 and 900.", steps=["4 intervals.", "Each is 100.", "Halfway is 2 intervals: 700."], tools=[NLT(500, 900, 100, labels="ends", marks=[{"at": 700, "show": "?"}], answer=700)],
        point="Halfway between two hundreds numbers.", say="“How many intervals to the middle?”", student="“700 is halfway between 500 and 900.”", ell="Frame: “Halfway is ___.”",
        tier2="Count 500, 600, 700, 800, 900 on fingers. The middle finger is 700.", watch="Writing 600. Response: “Count back from 900 too.”"),
    _gd(intro="In this problem the line is 210 to 220.", steps=["10 intervals.", "Each interval is 1.", "Count on: 211, 212, 213, 214."], tools=[NLT(210, 220, 1, labels="ends", marks=[{"at": 214, "show": "?"}], answer=214)],
        point="Lines in 1s.", say="“210 to 220 is 10. 10 intervals. Each is?”", student="“Each interval is 1.”", ell="Count on together.", tier2="Label every mark.",
        watch="Writing 250. Response: “Read the end: 220.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem the line is 0 to 1,000.", steps=["10 intervals: each is 100.", "Count in 100s.", "Write 200, 500, 800."], tools=[NLT(0, 1000, 100, labels=[0, 1000])],
        point="★ Lines in 100s.", tell="“Count the gaps. Each is 100.”", ell="Frame: “Each interval is 100.”", tier2="Label every mark first.", watch="Writing 2, 5, 8. Response: “Each interval is 100.”"),
    _gd(intro="In this problem we find halfway between 300 and 400.", steps=["300 to 400 is 100.", "Half of 100 is 50.", "Write 350."], tools=[NLT(300, 400, 10, labels="ends", marks=[{"at": 350, "show": "?"}], answer=350)],
        point="★ Halfway.", tell="“Halfway is 50 more.”", ell="Frame: “Halfway is ___.”", tier2="Fold a strip in half.", watch="Writing 305. Response: “Half of 100 is 50.”"),
    _gd(intro="In this problem the line is 400 to 500.", steps=["Count the intervals: 10.", "400 to 500 is 100.", "Each interval is 10."], tools=[NLT(400, 500, 10, labels="ends")],
        point="★ Find the interval.", tell="“Count the gaps, not the marks.”", ell="Point to one interval.", tier2="Count in 10s from 400 to check.", watch="Writing 100. Response: “Is one gap 100? 400 + 100 is 500, the end.”"),
    _gd(intro="In this problem the line is 100 to 200.", steps=["Each interval is 10.", "Count in 10s: 130, 180."], tools=[NLT(100, 200, 10, labels=[100, 200], marks=[{"at": 130, "show": "?"}, {"at": 180, "show": "?"}])],
        point="★★ Lines in 10s.", tell="“Read both ends first.”", ell="Frame: “The start is 100. The end is 200.”", tier2="Label every mark.", watch="Writing 300 and 800. Response: “The end is 200.”"),
    _gd(intro="In this problem we draw an arrow to 480.", steps=["Each interval is 10.", "Count in 10s: 410 ... 480.", "Draw the arrow."], tools=[NLT(400, 500, 10, labels="ends")],
        point="★★ Place a number.", tell="“Touch each mark. Count in 10s.”", ell="Count aloud.", tier2="Label marks in pencil first.", watch="Arrow at 470 or 490. Response: “Count again from 400.”"),
    _gd(intro="In this problem the line is 0 to 200.", steps=["10 intervals.", "Each interval is 20.", "Count in 20s: 20, 40, 60."], tools=[NLT(0, 200, 20, labels="ends", marks=[{"at": 60, "show": "?"}], answer=60)],
        point="★★ Lines in 20s.", tell="“200 shared into 10 intervals.”", ell="Frame: “Each interval is ___.”", tier2="Count 2 tens for each jump.", watch="Writing 30 (counted in 10s). Response: “The end is 200, not 100.”"),
    _gd(intro="In this problem Tiny says the line counts in 100s.", steps=["Count the intervals: 20.", "1,000 in 20 intervals: 50 each.", "Circle No. Write 50."], tools=[NLT(0, 1000, 50, labels=[0, 1000])],
        point="★★★ Check the interval.", tell="“Count the gaps first.”", ell="Frame: “Tiny is wrong. Each interval is 50.”", tier2="Count in 50s along the line.",
        watch="Circling Yes. Response: “Count in 100s along the marks. Do you reach 1,000 at the end?”", reveals="Finds the interval from the ends. Skip if overloaded."),
    _gd(intro="In this problem A is 450 and B is 100 less.", steps=["Each interval is 50.", "100 less is 2 intervals back.", "Write 350."], tools=[NLT(0, 1000, 50, labels=[0, 500, 1000], marks=[{"at": 350, "show": "?"}], answer=350)],
        point="★★★ Move 100 on a line in 50s.", tell="“100 is 2 intervals here.”", ell="Frame: “100 less than 450 is ___.”", tier2="Count back in 50s: 400, 350.",
        watch="Writing 440 or 400. Response: “100 less: count back 2 jumps of 50.”", reveals="Reasons with intervals. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find each interval.", steps=["0 to 1,000.", "10 intervals.", "Each is 100."], tools=[NLT(0, 1000, 100, labels="ends")],
        point="Interval from the ends and the count.", reveals="100.", ell="Read the prompt aloud.", tier2="Allow a strip to count gaps.", watch="Writing 10. Note it for tomorrow."),
    _gd(intro="In this problem the arrow is at the middle mark.", steps=["200 to 400.", "The middle is 300."], tools=[NLT(200, 400, 100, labels="ends", marks=[{"at": 300, "show": "?"}], answer=300)],
        point="Reads an exact value at the midpoint.", reveals="300.", ell="Read the prompt aloud.", tier2="Allow counting in 100s.", watch="Writing 250 or 301. Note it for tomorrow."),
]): p["guide"] = g


# ---- 27 Nov (G2 gaps, half B): Visual / concrete support card on every problem; tools on every problem;
# teacher wording and pre-loaded tools for each of the 4 warm-up boxes (defs/_g2b.py)
from defs._g2b import S, sup, W, warm, NL, EQ, ARR, BUN, PV, TF, COL, HUND


def _int(a, b, n):
    step = (b - a) // n
    return S([f"Lay a string from {a} to {b} on the floor.", f"Count the gaps between the marks: {n}.", f"{b - a} shared into {n} gaps is {step} each."],
             [f"Draw the line {a} to {b}. Count the gaps.", f"Jump in {step}s from {a} to check you reach {b}."], f"“Count the gaps. Each gap is {step}.”",
             [NL(a, b, step, labels="ends"), PV(step)])


def _miss(a, b, step, vals):
    v = " and ".join(str(x) for x in vals)
    return S([f"Put a counter on {a}. Jump along the marks in {step}s.", f"Say each number. Stop at {v}."],
             [f"Draw the line {a} to {b}. Write the {step}s under the marks.", f"Circle {v}."], f"“Each jump is {step}.”",
             [NL(a, b, step, labels=[a, b], marks=[{"at": x, "show": "?"} for x in vals]), PV(vals[0])])


def _half(a, b):
    m = (a + b) // 2
    return S([f"Cut a strip from {a} to {b}. Fold it in half.", f"The fold is half way: {m}."], [f"Draw {a} and {b}. Mark the middle.", f"{a} and {m - a} more is {m}."],
             f"“Half way between {a} and {b} is {m}.”", [NL(a, b, (b - a) // 10, labels="ends", marks=[{"at": m, "show": "?"}]), PV(m)])


def _arrow(a, b, step, v):
    return S([f"Put a finger on {a}. Count the marks in {step}s to {v}.", f"Draw the arrow at {v}."], [f"Draw the line {a} to {b} with marks every {step}.", f"Mark {v}."],
             f"“Count the jumps of {step} to {v}.”", [NL(a, b, step, labels="ends", marks=[v]), PV(v)])


sup(L, {
    "prereq": [
        S(["Put a counter on 0. Jump in 10s to the arrow: 70."], ["Draw 0 to 100 in 10s. Write the 10s under the marks."], "“Each jump is 10.”",
          [NL(0, 100, 10, labels=[0, 50, 100], marks=[{"at": 70, "show": "?"}]), BUN(70)]),
        S(["Lay out hundred flats one at a time: 100, 200, 300, 400."], ["Draw jumps of 100 on a line from 0 to 1,000."], "“Count in 100s.”",
          [NL(0, 1000, 100), PV(400)]),
        S(["Lay out QR 50 notes: 50, 100, 150."], ["Draw jumps of 50 on a line from 0."], "“Each jump is 50.”", [NL(0, 300, 50), PV(150)]),
    ],
    "ido": [_miss(0, 1000, 100, [400, 700]), _half(600, 700), _miss(0, 500, 50, [150, 350])],
    "wedo": [_miss(200, 300, 10, [240, 270]), _arrow(0, 1000, 100, 600), _half(500, 900),
             S(["Put a finger on 210. Count the small marks in 1s: 211, 212, 213, 214."], ["Draw 210 to 220 with 10 small jumps.", "Mark 214."],
               "“Each jump is 1.”", [NL(210, 220, 1, labels="ends", marks=[{"at": 214, "show": "?"}]), PV(214)])],
    "youdo": [_miss(0, 1000, 100, [200, 500, 800]), _half(300, 400), _int(400, 500, 10), _miss(100, 200, 10, [130, 180]),
              _arrow(400, 500, 10, 480), _int(0, 200, 10),
              S(["Count the gaps from 0 to 1,000: 20.", "1,000 ÷ 20 is 50, not 100.", "Jump in 50s to check."], ["Draw 0 to 1,000 with 20 gaps.", "Jump in 50s: 50, 100, 150 ..."],
                "“Count the gaps. Each gap is 50.”", [NL(0, 1000, 50, labels=[0, 1000]), NL(0, 1000, 100)]),
              S(["Put a counter on 450.", "Jump back 100: 350."], ["Draw 0 to 1,000 in 50s. Mark 450. Jump back 2 marks to 350."], "“100 less: the hundreds go down by 1.”",
                [NL(0, 1000, 50, labels=[0, 500, 1000], marks=[450, 350], jumps=[[450, 350, "−100"]]), PV(350)])],
    "exit": [_int(0, 1000, 10), _half(200, 400)],
})

warm(L, [
    W("In this box we find 4 × 5.", ["4 groups of 5.", "Count in 5s: 5, 10, 15, 20.", "Write 20."],
      "4 × 5 is 4 equal groups of 5.", "Frame: “4 groups of 5 is ___.”", "Hold up 4 hands. Count the fingers in 5s.",
      "Writing 9 (4 + 5). Response: “× means groups. Count in 5s.”", [EQ(4, 5), ARR(4, 5)],
      S(["Make 4 groups of 5 counters.", "Count in 5s: 5, 10, 15, 20."], ["Draw 4 rows of 5 dots."], "“4 fives is 20.”", [ARR(4, 5)])),
    W("In this box we double 7.", ["Double means 2 groups of the same.", "7 + 7.", "Write 14."],
      "Double 7 is 7 + 7 = 14.", "Frame: “Double 7 is ___.”", "Show 7 fingers, then 7 more.",
      "Writing 9 (7 + 2). Response: “Double is 2 groups of 7.”", [TF(7, 7)],
      S(["Put 7 counters in each ten frame.", "Move 3 to fill the first frame: 10 and 4."], ["Draw 2 ten frames with 7 dots each. Count: 14."],
        "“7 and 7 is 14.”", [TF(7, 7)])),
    W("In this box we find 3 rows of 4.", ["Count one row: 4.", "There are 3 rows.", "4, 8, 12. Write 12."],
      "3 rows of 4 is 3 equal groups of 4.", "Frame: “3 rows of 4 is ___.”", "Build 3 rows of 4 cubes.",
      "Writing 7 (3 + 4). Response: “3 rows, each with 4. Add 4 three times.”", [ARR(3, 4)],
      S(["Make 3 rows of 4 counters.", "Count along: 4, 8, 12."], ["Draw 3 rows of 4 dots. Write 4, 8, 12."], "“4 + 4 + 4 is 12.”", [ARR(3, 4), EQ(3, 4)])),
    W("In this box we add 64 and 25.", ["Ones: 4 + 5 = 9.", "Tens: 6 + 2 = 8.", "Write 89."],
      "Add the ones, then the tens.", "Frame: “6 tens and 2 tens is 8 tens.”", "Build both numbers with base 10.",
      "Writing 69 (added 5 only). Response: “25 has 2 tens too.”", [COL("+", 64, 25)],
      S(["Build 64 and 25 with rods and cubes.", "Count the tens: 8. Count the ones: 9."], ["Draw sticks and dots for both. Count: 89."],
        "“Tens with tens. Ones with ones.”", [BUN(89), COL("+", 64, 25)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line first, then the estimate line, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "tenframe", "count": 7, "count2": 7, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "partwhole", "whole": 14, "parts": [7, 7]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "grid", "cols": 4, "rows": 3}],
        [{"k": "column", "op": "+", "a": 64, "b": 25}, {"k": "bundles", "tens": 8, "ones": 9}, {"k": "base10", "a": 64, "b": 25, "op": "+"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 70, "show": "?"}], "answer": 70}, {"k": "estimateline", "from": 0, "to": 100, "n": 70, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 70}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, {"k": "pvchart", "digits": 400}, {"k": "base10", "a": 400, "op": "show"}],
        [{"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all"}, {"k": "pvchart", "digits": 150}, {"k": "base10", "a": 150, "op": "show"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 1000], "marks": [{"at": 400, "show": "?"}, {"at": 700, "show": "?"}]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 400, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 400}],
        [{"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [{"at": 650, "show": "?"}], "answer": 650}, {"k": "estimateline", "from": 600, "to": 700, "n": 650, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 650}],
        [{"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 500], "marks": [{"at": 150, "show": "?"}, {"at": 350, "show": "?"}]}, {"k": "estimateline", "from": 0, "to": 500, "n": 150, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 150}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 300], "marks": [{"at": 240, "show": "?"}, {"at": 270, "show": "?"}]}, {"k": "estimateline", "from": 200, "to": 300, "n": 240, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 240}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 600, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 600}],
        [{"k": "numberline", "from": 500, "to": 900, "step": 100, "labels": "ends", "marks": [{"at": 700, "show": "?"}], "answer": 700}, {"k": "estimateline", "from": 500, "to": 900, "n": 700, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 700}],
        [{"k": "numberline", "from": 210, "to": 220, "step": 1, "labels": "ends", "marks": [{"at": 214, "show": "?"}], "answer": 214}, {"k": "estimateline", "from": 210, "to": 220, "n": 214, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 214}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000]}, {"k": "estimateline", "from": 0, "to": 1000, "n": 200, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 200}],
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [{"at": 350, "show": "?"}], "answer": 350}, {"k": "estimateline", "from": 300, "to": 400, "n": 350, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 350}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends"}, {"k": "pvchart", "digits": 10}, {"k": "base10", "a": 10, "op": "show"}],
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 200], "marks": [{"at": 130, "show": "?"}, {"at": 180, "show": "?"}]}, {"k": "estimateline", "from": 100, "to": 200, "n": 130, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 130}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends"}, {"k": "estimateline", "from": 400, "to": 500, "n": 480, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 480}],
        [{"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "ends", "marks": [{"at": 60, "show": "?"}], "answer": 60}, {"k": "estimateline", "from": 0, "to": 200, "n": 60, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 20}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 1000]}, {"k": "countingstick", "step": 50, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 500, 1000], "marks": [{"at": 350, "show": "?"}], "answer": 350}, {"k": "estimateline", "from": 0, "to": 1000, "n": 350, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 350}],
    ],
    "exit": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends"}, {"k": "pvchart", "digits": 100}, {"k": "base10", "a": 100, "op": "show"}],
        [{"k": "numberline", "from": 200, "to": 400, "step": 100, "labels": "ends", "marks": [{"at": 300, "show": "?"}], "answer": 300}, {"k": "estimateline", "from": 200, "to": 400, "n": 300, "half": True, "ticks": "none"}, {"k": "pvchart", "digits": 300}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "showTotal": True}),
        ({"k": "tenframe", "count": 7, "count2": 7, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 14}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
        ([{"k": "base10", "a": 64, "b": 25, "op": "+"}, {"k": "pvchart", "digits": 64}], {"k": "bundles", "tens": 8, "ones": 9}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": [{"at": 70, "show": "?"}]}),
        ([{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}], {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}),
        ({"k": "pvchart", "digits": 150}, {"k": "numberline", "from": 0, "to": 300, "step": 50, "labels": "all"}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 400}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 100, 200, 1000], "marks": [{"at": 400, "show": "?"}, {"at": 700, "show": "?"}]}),
        ({"k": "pvchart", "digits": 650}, {"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": "ends", "marks": [{"at": 650, "show": "?"}]}),
        ({"k": "pvchart", "digits": 150}, {"k": "numberline", "from": 0, "to": 500, "step": 50, "labels": [0, 500], "marks": [{"at": 150, "show": "?"}, {"at": 350, "show": "?"}]}),
    ],
    "wedo": [
        ({"k": "pvchart", "digits": 240}, {"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 300], "marks": [{"at": 240, "show": "?"}, {"at": 270, "show": "?"}]}),
        ({"k": "pvchart", "digits": 600}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000]}),
        ({"k": "pvchart", "digits": 700}, {"k": "numberline", "from": 500, "to": 900, "step": 40, "labels": "ends", "marks": [{"at": 700, "show": "?"}]}),
        ({"k": "pvchart", "digits": 214}, {"k": "numberline", "from": 210, "to": 220, "step": 1, "labels": "ends", "marks": [{"at": 214, "show": "?"}], "answer": 214}),
    ],
    "youdo": [
        ({"k": "pvchart", "digits": 200}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": [0, 1000]}),
        ({"k": "pvchart", "digits": 350}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": "ends", "marks": [{"at": 350, "show": "?"}]}),
        ({"k": "pvchart", "digits": 10}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends"}),
        ({"k": "pvchart", "digits": 130}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 200], "marks": [{"at": 130, "show": "?"}, {"at": 180, "show": "?"}]}),
        ({"k": "pvchart", "digits": 480}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": "ends"}),
        ({"k": "pvchart", "digits": 20}, {"k": "numberline", "from": 0, "to": 200, "step": 20, "labels": "ends", "marks": [{"at": 60, "show": "?"}], "answer": 60}),
        ({"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 1000]}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 1000]}),
        ({"k": "pvchart", "digits": 350}, {"k": "numberline", "from": 0, "to": 1000, "step": 50, "labels": [0, 500, 1000], "marks": [{"at": 350, "show": "?"}], "answer": 350}),
    ],
    "exit": [
        ({"k": "pvchart", "digits": 100}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "ends"}),
        ({"k": "pvchart", "digits": 300}, {"k": "numberline", "from": 200, "to": 400, "step": 20, "labels": "ends", "marks": [{"at": 300, "show": "?"}]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 5 with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'equalgroups', 'groups': 4, 'each': 5, 'total': '?', 'answer': 20}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 14', tool={'k': 'tenframe', 'count': 7, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 4 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 64 + 25 with your number cards.', choices=[88, 89, 90], answer=89, correct_when='Shows 89 (the number cards): 89', tool={'k': 'bundles', 'tens': 8, 'ones': 9}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the number the arrow shows.', choices=[60, 70, 80], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [{'at': 70, 'show': '?'}], 'answer': 70}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[140, 150, 160], answer=150, correct_when='Shows 150 (number cards, arrow cards or base ten): 150', tool={'k': 'numberline', 'from': 0, 'to': 300, 'step': 50, 'labels': 'all'}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='There are 10 intervals. Each interval is ___.', correct_when='Says it (or points while the adult says it): 400 and 700 · each interval is 100', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 100, 200, 1000], 'marks': [{'at': 400, 'show': '?'}, {'at': 700, 'show': '?'}]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[640, 650, 660], answer=650, correct_when='Shows 650 (number cards, arrow cards or base ten): 650', tool={'k': 'numberline', 'from': 600, 'to': 700, 'step': 10, 'labels': 'ends', 'marks': [{'at': 650, 'show': '?'}], 'answer': 650}),
        dict(mode='say', prompt='Tell me your answer.', frame='The number line is counting up in ___s.', correct_when='Says it (or points while the adult says it): each interval is 50 · 150 and 350', tool={'k': 'numberline', 'from': 0, 'to': 500, 'step': 50, 'labels': [0, 500], 'marks': [{'at': 150, 'show': '?'}, {'at': 350, 'show': '?'}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [239, 240, 241], 'answer': 240, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [269, 270, 271], 'answer': 270, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 240 and 270', tool={'k': 'numberline', 'from': 200, 'to': 300, 'step': 10, 'labels': [200, 300], 'marks': [{'at': 240, 'show': '?'}, {'at': 270, 'show': '?'}]}),
        dict(mode='build', prompt='Use the number line to show an arrow to 600.', correct_when='Builds it: An arrow at the 6th mark', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 1000]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700', tool={'k': 'numberline', 'from': 500, 'to': 900, 'step': 100, 'labels': 'ends', 'marks': [{'at': 700, 'show': '?'}], 'answer': 700}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[213, 214, 215], answer=214, correct_when='Shows 214 (number cards, arrow cards or base ten): 214', tool={'k': 'numberline', 'from': 210, 'to': 220, 'step': 1, 'labels': 'ends', 'marks': [{'at': 214, 'show': '?'}], 'answer': 214}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [799, 800, 801], 'answer': 800, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 200, 500, 800', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 1000]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[340, 350, 360], answer=350, correct_when='Shows 350 (number cards, arrow cards or base ten): 350', tool={'k': 'numberline', 'from': 300, 'to': 400, 'step': 10, 'labels': 'ends', 'marks': [{'at': 350, 'show': '?'}], 'answer': 350}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'numberline', 'from': 400, 'to': 500, 'step': 10, 'labels': 'ends'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [129, 130, 131], 'answer': 130, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [179, 180, 181], 'answer': 180, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 130 and 180', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10, 'labels': [100, 200], 'marks': [{'at': 130, 'show': '?'}, {'at': 180, 'show': '?'}]}),
        dict(mode='build', prompt='Use the number line to show an arrow to 480.', correct_when='Builds it: An arrow at the 8th mark', tool={'k': 'numberline', 'from': 400, 'to': 500, 'step': 10, 'labels': 'ends'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '20 and ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 20 · 60', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 20, 'labels': 'ends', 'marks': [{'at': 60, 'show': '?'}], 'answer': 60}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · each interval is 50', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 50, 'labels': [0, 1000]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[340, 350, 360], answer=350, correct_when='Shows 350 (number cards, arrow cards or base ten): 350', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 50, 'labels': [0, 500, 1000], 'marks': [{'at': 350, 'show': '?'}], 'answer': 350}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[0, 100, 200], answer=100, correct_when='Shows 100 (number cards, arrow cards or base ten): 100', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'ends'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'numberline', 'from': 200, 'to': 400, 'step': 100, 'labels': 'ends', 'marks': [{'at': 300, 'show': '?'}], 'answer': 300}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move, set_stars  # noqa: E402


def _missing(vals, wedo=False, at=0):
    v = ", ".join(str(x) for x in vals)
    prob = dict(wide=True, prompt="Write the missing numbers.", svg=nl(0, 1000, 10, labels=[0, 1000] if not wedo else [0, 100, 1000], boxes=vals, W=760, fs=22),
                work=fr("10 intervals. 1,000 ÷ 10 = 100. Each interval is 100.") if wedo else "", a=v)
    if wedo: prob["notes"] = "Partly worked: the interval value is found. Students count in 100s and fill the boxes."
    else: prob["stars"] = 1
    note = dict(intro="In this problem we finish the last step." if wedo else "In this problem we write the missing numbers.",
                point=f"10 intervals share 1,000: each interval is 100. Count in 100s to fill the boxes: {v}.",
                steps=["Count the intervals: 10.", "Each interval is 100.", f"Count in 100s and write {v}."],
                ell="Frame: “Each interval is ___.”", tier2="Touch each mark and count in 100s.", watch="Writing 3 and 6 (counting marks in 1s). Response: “Each interval is 100.”",
                stuck="Reteach the prerequisite: count in 100s to 1,000 with flats, then on the line.",
                tools=[NL(0, 1000, 100, labels=[0, 1000], marks=[{"at": x, "show": "?"} for x in vals])])
    if wedo: note["say"] = "“The first step is done: each interval is 100. Count in 100s with me. Write the numbers.”"
    else: note["tell"] = "“Count the intervals first. Then count in 100s.”"
    add_problem(L, "wedo" if wedo else "youdo", prob, note, _miss(0, 1000, 100, vals),
                best=[NL(0, 1000, 100, labels=[0, 1000], marks=[{"at": x, "show": "?"} for x in vals])],
                tools=({"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all"}, NL(0, 1000, 100, labels=[0, 1000], marks=[{"at": x, "show": "?"} for x in vals])),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the first missing number with your number cards.', choices=[vals[0] // 100, vals[0], vals[0] + 100], answer=vals[0],
                              correct_when=f'Shows {vals[0]}: {v}', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': [0, 1000]}),
                at=at)


_missing([300, 600], wedo=True, at=0)   # decision 7: a partly worked We Do 1 (the I Do 1 type)
# decision 7: 3 ★ "Write the missing numbers." in a row; halfway and "Complete." follow as ★★
move(L, "youdo", 3, 1)
_missing([300, 700], at=2)
for _i in (3, 4): set_stars(L["youdo"][_i], 2)
_I = "Reteach the prerequisite: count the intervals (the gaps, not the marks), then share the whole."
_C = "Reteach the prerequisite: count in 100s, 50s and 10s on a counting stick."
_HW = "Reteach the prerequisite: halfway. Fold a paper strip from start to end in half."
fill_teacher(L, {
    "prereq": [(None, None), (None, _C), (None, _I)],
    "ido": [(None, _I), (None, _HW), (None, _I)],
    "wedo": [(None, None), (None, _I), (None, _C), (None, _HW), (None, _I)],
    "youdo": [(None, _I), (None, _I), (None, None), (None, _HW), (None, _I), (None, _C), (None, _I), (None, _I),
              (None, "Reteach the prerequisite: 100 less on a line marked in 100s. Jump back 1 hundred.")],
    "exit": [("“Read it yourself. Count the intervals.”", _I), ("“Read it yourself. Find halfway.”", _HW)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the missing numbers." problems
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
