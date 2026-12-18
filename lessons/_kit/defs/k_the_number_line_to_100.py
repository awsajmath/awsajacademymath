"""Kindergarten · The number line to 100.
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 4 teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big number lines in 1s and 10s
with write-in boxes under missing marks, arrows to read, and a 0 to 100 line with the midpoint 50."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers, wpencils
from lessons import SBOX, choices, _gd
from defs._g2_numberline import nl
from defs._k_w09 import tfn, trk, fr, frs, TF
from defs._yb09 import add_intros, add_tools, labels_only
from defs._w07_k import objs, two_groups


def ones(a, b, miss, W=600, fs=28):
    """a 1s number line a..b; numbers in `miss` get an empty box."""
    return nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in miss], boxes=miss, W=W, fs=fs)


def tens(miss=(), W=600, fs=25, show=None):
    """0 to 100 in 10s; numbers in `miss` get an empty box."""
    lab = [v for v in range(0, 101, 10) if v not in miss] if show is None else show
    return nl(0, 100, 10, labels=lab, boxes=miss, W=W, fs=fs)


PICK = lambda a, b: f'<p class="frame"><span class="pick">{a}</span> <span class="pick">{b}</span></p>'

L = dict(
    id="K_The_number_line_to_100", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "counters"],
    grade="Kindergarten",
    title="The number line to 100",
    ican="I can find numbers on a number line to 100.",
    ccss="K.CC.A.2, 1.NBT.A.1",
    wrm="WRM Year 1 · Summer Block 4 · Step 4",
    warm_domains=["Number bonds to 10", "Compare", "Add more", "Count in 10s"],
    warm=[
        dict(low=dict(q=f'How many?<div class="vis">{svg.dots(7, per_row=4, r=12, gap=32)}</div>', a="7", slide="How many dots?"),
             high=dict(q=f'How many?<div class="vis">{tfn(13, cell=24)}</div>', a="13", slide="How many counters?")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([10, 16])}', a="16", slide="Which is bigger: 10 or 16?"),
             high=dict(q=f'Circle the <b>smallest</b> number.{choices([29, 19, 21])}', a="19", slide="Which is smallest: 29, 19 or 21?")),
        dict(low=dict(q=f'Circle the <b>small</b> circle.<div class="vis">{wshapes("circle", "square_s", "circle_s")}</div>', a="the small circle (3rd shape)", slide="Circle the small circle."),
             high=dict(q=f'Circle the shape that is <b>not</b> a square.<div class="vis">{wshapes("square_s", "circle", "square")}</div>', a="the circle (2nd shape)", slide="Circle the shape that is not a square.")),
        dict(low=dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{wpencils(110, 200)}</div>', a="the bottom pencil", slide="Circle the longer pencil."),
             high=dict(q=f'Circle the <b>2</b> lines that are the same length.<div class="vis">{wlines(170, 100, 170)}</div>', a="the top and bottom lines", slide="Circle the 2 lines that are the same length.")),
    ],
    prereq=[
        dict(q=f'68, 69, ... Circle the next number.{choices([610, 70])}', a="70", slide="68, 69, ___"),
        dict(q=f'<b>After</b> 79 is<p class="big">{SBOX}</p>', a="80", slide="What comes after 79?"),
        dict(q=f'What number is missing?<div class="vis">{ones(26, 29, (28,), W=280, fs=26)}</div>', a="28", slide="26, 27, ___, 29"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line"), ("mark", "a small line for one number"), ("midpoint", "the middle: 50 on 0 to 100")],
        svg=nl(0, 100, 10, labels="all", red=[50], W=760, fs=26),
        rule="Read the first and last numbers. Count on from a number you know. 50 is the middle of 0 to 100.",
        stem="The first number is ___. The last number is ___. It goes up in ___.",
    ),
    ido=[
        dict(prompt="Complete the number line.", svg=ones(80, 90, (84, 86, 87)), work=fr("The number after 85 is {B}."), a="84, 86, 87. After 85 is 86.",
             notes="SAY: 'The first number is 80. The last is 90. It goes up in 1s.' Count on from 83: '84.' Then from 85: '86, 87.'"),
        dict(prompt="Complete the number line.", svg=ones(53, 63, (54, 55, 62, 63)), a="54, 55 · 62, 63",
             notes="THINK ALOUD: 'Start at 53. Count on: 54, 55, 56. That matches!' Slow at the ten: '59, 60, 61, 62, 63.'"),
        dict(prompt="Complete the number line.", svg=nl(0, 50, 5, labels=[0, 50], boxes=(10, 20, 30, 40), W=760, fs=26),
             work=fr("It goes up in {B}."), a="10, 20, 30, 40. It goes up in 10s.",
             notes="ASK: 'First number? Last number? 5 jumps to get from 0 to 50.' Count in 10s: 10, 20, 30, 40, 50. It goes up in 10s."),
    ],
    wedo=[
        dict(prompt="Write the number at each arrow.", svg=nl(72, 82, 10, labels=[72, 82], arrows=[(73, None), (79, None), (81, None)], W=600, fs=24),
             a="73, 79, 81",
             notes="Partners: A puts a finger on 72 and counts on along the marks; B writes. ASK: 'Is it quicker to count back from 82 for 79 and 81?'"),
        dict(prompt="Complete the number line in 10s.", svg=tens(miss=(20, 40, 60, 80)), a="20, 40, 60, 80",
             notes="Choral count in 10s while pointing to each mark. ASK: 'What is in the middle?' (50)."),
        dict(prompt="Asma says: “21 is to the left of the midpoint.” Is Asma right?", svg=nl(0, 100, 10, labels=[0, 50, 100], red=[50], arrows=[(21, "21")], W=600, fs=22),
             work=PICK("Yes", "No"), a="Yes. 21 is less than 50, so it is left of the middle.",
             notes="ASK: 'Where is 50? Is 21 more or less than 50?' SAY: 'Less than 50 goes on the left half. 21 is closer to 0.'"),
        dict(prompt="Where does 94 go? Circle the arrow.", svg=nl(0, 100, 10, labels=[0, 50, 100], red=[50], arrows=[(15, "A"), (55, "B"), (94, "C")], W=600, fs=22),
             work=choices(["A", "B", "C"]), a="C. 94 is very close to 100.",
             notes="ASK: 'Is 94 more or less than 50? Close to 50 or close to 100?' Then point: C."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number line.", svg=ones(0, 10, (2, 5, 9)), a="2, 5, 9"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(50, 60, (52, 55, 59)), a="52, 55, 59"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(90, 100, (92, 93, 95, 99)), a="92, 93, 95, 99"),
        dict(stars=2, prompt="Complete the number line.", svg=nl(63, 73, 10, labels=[63, 64, 65, 66, 68, 69, 71, 73], boxes=(67, 70, 72), W=600, fs=26), a="67, 70, 72"),
        dict(stars=2, prompt="Complete the number line in 10s.", svg=tens(miss=(30, 50, 70, 90)), a="30, 50, 70, 90"),
        dict(stars=2, prompt="Write the number at each arrow.", svg=nl(70, 80, 10, labels=[70, 80], arrows=[(72, None), (77, None)], W=600, fs=24), a="72, 77"),
        dict(stars=3, prompt="Match each number to an arrow.", svg=nl(0, 100, 10, labels=[0, 50, 100], red=[50], arrows=[(28, "C"), (65, "A"), (92, "B")], W=600, fs=22),
             work=frs("28 is at {S}", "65 is at {S}", "92 is at {S}"), a="28 at C, 65 at A, 92 at B"),
        dict(stars=3, prompt="Dawood says: “59 is to the left of 50.” Is Dawood right?", svg=nl(0, 100, 10, labels=[0, 50, 100], red=[50], W=440, fs=22),
             work=PICK("Yes", "No"), a="No. 59 is more than 50, so it is to the right."),
    ],
    exit=[
        dict(wide=True, prompt="What number is at the arrow?", svg=nl(70, 80, 10, labels=[70, 80], arrows=[(75, "")], W=600, fs=26), work=fr("The arrow is at {B}."), a="75"),
        dict(wide=True, prompt="On a 0 to 100 line, is 39 before or after the middle?", svg=nl(0, 100, 10, labels=[0, 50, 100], red=[50], W=600, fs=24),
             work=PICK("before", "after"), a="Before. 39 is less than 50 (left of the midpoint)."),
    ],
)

# ---------- Guide D (Y1 Sum B4 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 4 · The number line to 100"
L["guide_url"] = "https://drive.google.com/file/d/1TF_G0wNAXyUsQJBpXR4_d-wggpigGIcB/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line has equal marks in order; count on from a labeled mark to find a missing one: “The first number is ___. The last number is ___. It goes up in ___.”</p>
<div class="dnm"><b>Do not miss:</b> count on in 1s from a number you know; slow down at a ten (79, 80, 81). On 0 to 100, find 50 first, then decide left or right.</div>
<h4>Key model</h4><p>A labeled number line (and a bead string), then a 0 to 100 line with the midpoint.</p>
<h4>Avoid</h4><p>Guessing without counting on. Treating estimates as exact.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number bonds to 10 (fluency), compare (last term), add more (last week), count in 10s (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 1s: 68, 69, 70.</li><li>Cross a ten: after 79 is 80.</li><li>Read a short number line: the missing mark is 28.</li></ul>
<div class="dnm"><b>Gate:</b> if counting breaks at a ten (79, 70, 71), stay here. Run the instructional assistant pre-teach: chalk line 25 to 35, jump in 1s across 29, 30, 31.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = numbers in order on a line</li><li><b>mark</b> = a small line for one number</li><li><b>midpoint</b> = the middle (50 on 0 to 100)</li></ul>
<h4>Teacher words</h4><ul><li>“What is the first number? The last number? What is it going up in?”</li><li>“Count on from a number you know.”</li><li>“Is it left or right of 50?”</li></ul>
<h4>Routine</h4><p>Read the ends, point to each mark, say the number, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the ends.</li><li>Check it goes up in 1s (or 10s).</li><li>Count on from a labeled mark to the gap.</li><li>Slow down at a ten.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts the gaps wrong:</b> “Touch each mark, say each number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the marks, B counts on and writes. Swap.</p>
<h4>Watch for</h4><ul><li><b>Places 21 near 50:</b> “Is 21 more or less than 50? Which half?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 100 line and a bead string on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: complete 1s lines, including one across a ten. Leave the estimating (★★★) until counting on is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The middle of 70 to 80 is 75. Shows: reads a mark.</li><li>39 is before the middle (left of 50). Shows: estimates with the midpoint.</li></ul>
<h4>Show call</h4><p>“Where does 47 go on 0 to 100? How do you know?” (Just left of 50: it is a little less than 50.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The first number is ___. The last number is ___. It goes up in ___.” “___ is left / right of 50.”</p><h4>Support</h4><p>A 0 to 100 line, a bead string and a hundred square on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: count the empty spaces in the ten frame; find both numbers on a number track; count on from 5 with fingers; count in 10s with ten rods.")
for p, g in zip(L["prereq"], [
    _gd(point="Counting on, each number is 1 more; after 69 the ones start again and the tens grow: 70.", say="“68, 69, what comes next?”", ell="Choral count; stretch “seven-TY”.", tier2="Count beads on a bead string.",
        watch="Circling 610. Response: “After 69 comes seventy: 70.”"),
    _gd(point="After 79 we have 10 more ones, which make a new ten: 80.", say="“What comes after 79?”", ell="Frame: “After 79 comes 80.”", tier2="Say 77, 78, 79, 80 slowly together.",
        watch="Saying 70. Response: “79, then a new ten: eighty.”", stuck="Gate: if this breaks, run the instructional assistant pre-teach chalk line first."),
    _gd(point="Each mark is the next number, so we count on mark by mark: 26, 27, 28.", say="“Touch each mark and say the number.”", ell="Teach “mark”: point to one small line.", tier2="Put a counter on each mark as you count.",
        watch="Writing 29 (skipping a mark). Response: “Touch every mark.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number line, mark and midpoint.", point="Equal marks, in order; count on from a mark you know.", ell="Pre-teach 3 words: number line, mark, midpoint. Point to each on the line.",
                       student="“The first number is ___. The last number is ___. It goes up in ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: walk a floor number line, one step per mark.")
for p, g in zip(L["ido"], [
    _gd(point="The marks go up in 1s, so counting on from a number we know (83) finds the missing one (84).", say="“Count on from 83: 84.”", student="“The number after 85 is 86.”", ell="Touch each mark and say it together.",
        tier2="Put a counter on 83 and slide it along.", watch="Writing 85 at 84. Response: “Start at 83. Next mark: 84.”"),
    _gd(point="Counting on works past a ten: 59, then a new ten, 60, 61, 62, 63.", say="“59, 60, 61, 62, 63.”", student="“After 59 comes 60.”", ell="Stretch “six-TY”.",
        tier2="Cover the right half while you do 54 and 55.", watch="Writing 610 or 52. Response: “Count on slowly from 61.”"),
    _gd(point="5 equal jumps from 0 reach 50, so each jump is 10: the line goes up in 10s.", say="“First 0, last 50. 5 jumps.”", student="“It goes up in 10s.”", ell="Teach “goes up in”: count with jumps.",
        tier2="Hold up a ten rod for each jump.", watch="Writing 1, 2, 3, 4. Response: “The last number is 50. Count in 10s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read a mark by counting on or back.", say="“Is it quicker from 82?”", student="“The arrow is at 79.”", ell="Frame: “The arrow is at ___.”",
        tier2="Number the marks with a finger, one by one.", watch="Writing 80 for 79. Response: “Count back from 82: 81, 80, 79.”"),
    _gd(point="0 to 100 in 10s; 50 is the middle.", say="“What is in the middle?”", student="“50 is the middle.”", ell="Choral count in 10s.",
        tier2="Lay 10 rods along the line.", watch="Writing 30 at 20. Response: “Count each mark: 10, 20.”"),
    _gd(point="Less than 50 is left of the middle.", say="“Is 21 more or less than 50?”", student="“21 is to the left of 50.”", ell="Teach left and right with hands.",
        tier2="Forced choice: “Left half or right half?”", watch="Saying no. Response: “Find 50. Is 21 smaller?”"),
    _gd(point="Estimate: close to 100.", say="“Close to 50 or close to 100?”", student="“94 is close to 100.”", ell="Teach “close to”: hands near each other.",
        tier2="Count back from 100: 99, 98 ... 94 is near.", watch="Choosing B. Response: “Is 94 near 50?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fill gaps on 0 to 10.", ell="Say the numbers aloud as you point.", tier2="Put a counter on each mark.", steps=["Point to 0.", "Touch each mark and count.", "Write the number in each box."],
        tell="“Touch every mark. Do not skip.”", watch="Writing 3 at 2. Response: “Touch 0, 1, then 2.”"),
    _gd(point="Fill gaps on 50 to 60.", ell="Read “fifty-two” together first.", tier2="Use a bead string from 50.", steps=["Start at 50.", "Count on to each box: 52, 55, 59."],
        tell="“Check: 60 comes after your last box.”", watch="Writing 25. Response: “Fifty-two: 5 then 2.”"),
    _gd(point="Fill gaps up to 100.", ell="Stretch “ninety” and “one hundred”.", tier2="Cover the boxes you are not doing.", steps=["Start at 90.", "Count on: 91, 92, 93.", "Keep going to 99, then 100."],
        tell="“The last mark is 100.”", watch="Writing 910 for 100. Response: “After 99 comes one hundred.”"),
    _gd(point="★★ Count on from 65.", ell="Point and say each mark.", tier2="Write the missing numbers in pencil on every mark first.", steps=["Start at 65.", "Count on along the marks.", "Write 67, 70, 72."],
        tell="“Count on from the last number you know.”", watch="Writing 71 at 70. Response: “Count again from 65.”"),
    _gd(point="★★ A line in 10s.", ell="Choral count in 10s.", tier2="Lay ten rods along it.", steps=["It goes up in 10s.", "Count: 10, 20, 30.", "Write 30, 50, 70, 90."],
        tell="“Each mark is 10 more.”", watch="Writing 31. Response: “Count in 10s, not 1s.”"),
    _gd(point="★★ Read 2 arrows on 70 to 80.", ell="Frame: “The arrow is at ___.”", tier2="Count on from 70 along each mark.", steps=["Ends: 70 and 80.", "Count on to the first arrow: 71, 72.", "Keep counting to the next arrow: 73 ... 77."],
        tell="“Touch every mark. Count on from 70.”", watch="Writing 71 or 76. Response: “Start at 70. Touch the next mark: 71.”"),
    _gd(point="★★★ Estimate with the middle.", ell="Frame: “___ is at ___.”", tier2="First mark 50. Then sort: less than 50, more than 50.", steps=["28 is less than 50: left.", "65 is a bit more than 50.", "92 is close to 100."],
        tell="“Find 50 first. Left or right?”", watch="Matching 28 to A (the first letter). Response: “Is 28 more or less than 50?”", reveals="Estimates with the midpoint. Skip if overloaded."),
    _gd(point="★★★ More than 50 is right of the middle.", ell="Frame: “59 is to the right of 50.”", tier2="Forced choice: left or right half.", steps=["Find 50.", "59 is more than 50.", "More goes right.", "Circle No."],
        tell="“More than 50 goes on the right.”", watch="Agreeing with Dawood. Response: “Is 59 bigger than 50?”", reveals="Uses the midpoint to reason. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Each mark on 70 to 80 is 1 more; 75 is 5 marks on, the middle.", reveals="75. Students who write 74 or 76 need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; let them touch the marks.", watch="Miscounting the marks. Note it; do not correct during the exit ticket."),
    _gd(point="39 is less than 50, so it is before (left of) the middle.", reveals="Before (left of 50).", ell="Teach “before” as “left” on the line, “after” as “right”.",
        tier2="Read aloud; point to 50 first.", watch="Circling after. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
def NL(a, b, hide=(), step=1, marks=(), labels="all"):
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels,
            "marks": [{"at": v, "show": "?"} for v in hide] + list(marks)}
add_intros(L,
    prereq=["In this problem we count on from 68.", "In this problem we find the number after 79.", "In this problem we find the missing number."],
    ido=["In this problem we count on from 80 to 90.", "In this problem we count on from 53, past 60.", "In this problem the line goes up in 10s."],
    wedo=["In this problem we read 3 arrows on 72 to 82.", "In this problem we count in 10s to 100.",
          "In this problem we check Asma. Is 21 left of the midpoint?", "In this problem we find where 94 goes."],
    youdo=["In this problem we count on from 0 to 10.", "In this problem we count on from 50 to 60.",
           "In this problem we count on from 90 to 100.", "In this problem we count on from 65.",
           "In this problem we count in 10s to 100.", "In this problem we read 2 arrows on 70 to 80.",
           "In this problem we match 3 numbers to arrows.", "In this problem we check Dawood. Is 59 left of 50?"],
    exit=["In this problem we read an arrow.", "In this problem we find if 39 is before or after the middle."])
add_tools(L, "prereq", [[{"k": "numbertrack", "from": 68, "to": 70, "hide": [70], "marker": 68}], [{"k": "numbertrack", "from": 77, "to": 81, "hide": [80]}],
                        [NL(26, 29, [28])]])
add_tools(L, "ido", [[NL(80, 90, [84, 86, 87])], [NL(53, 63, [54, 55, 62, 63])], [NL(0, 50, [10, 20, 30, 40], step=10), {"k": "bundles", "tens": 5, "ones": 0}]])
add_tools(L, "wedo", [[NL(72, 82, [73, 79, 81])], [NL(0, 100, [20, 40, 60, 80], step=10)],
                      [NL(0, 100, step=10, marks=[21, 50], labels=[0, 50, 100])], [NL(0, 100, step=10, marks=[94, 50], labels=[0, 50, 100])]])
add_tools(L, "youdo", [[NL(0, 10, [2, 5, 9])], [NL(50, 60, [52, 55, 59])], [NL(90, 100, [92, 93, 95, 99])], [NL(63, 73, [67, 70, 72])],
                       [NL(0, 100, [30, 50, 70, 90], step=10)], [NL(70, 80, [72, 77])],
                       [NL(0, 100, step=10, marks=[28, 65, 92], labels=[0, 50, 100])], [NL(0, 100, step=10, marks=[50, 59], labels=[0, 50, 100])]])
add_tools(L, "exit", [[NL(70, 80, [75])], [NL(0, 100, step=10, marks=[39, 50], labels=[0, 50, 100])]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many more make 10?<div class="vis">{tfn(7, cell=32)}</div><p class="big">{SBOX}</p>', a="3", slide="7 counters. How many more make 10?", strand="Number bonds to 10", when="fluency", calc=False),
    dict(q=f'Circle the <b>bigger</b> number.{choices([18, 12])}', a="18", slide="Circle the bigger number: 18 or 12.", strand="Compare", when="last term", calc=False),
    dict(q=f'5 birds. 2 more come. How many now?<div class="vis">{objs("bird", 7, per=4, s=34)}</div><p class="big">{SBOX}</p>', a="7", slide="5 birds. 2 more come. How many birds now?", strand="Add more", when="last week", calc=False),
    dict(q=f'Count in 10s: 40, 50, 60. Circle the next number.{choices([61, 70, 80])}', a="70", slide="Count in 10s: 40, 50, 60, ___", strand="Count in 10s", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will find numbers on a number line to 100. We count on from a number we know."

from lessons import _gd
# ---------- 26 Nov (Tim 1, 2, 3, 9): Visual / concrete support card on every problem, warm-up guides, pre-loaded tools ----------
def S(concrete, visual, say, tools, ideas=None, ptools=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    if ptools: d["_ptools"] = ptools
    return d


def add_support(L, cards):
    """these notes are plain _gd strings: the card is appended; _ptools adds a Tools row first if the note has none."""
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, c in zip(L[sec], lst):
            c = dict(c); g = p.get("guide", "")
            pt = c.pop("_ptools", None)
            if pt and not g.startswith('<div class="gtools"'):
                g = _gd(tools=pt) + g
            p["guide"] = g + _gd(support=c)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)



def FLOOR(a, b, gaps):
    g = ", ".join(map(str, gaps))
    return ([f"Lay number cards {a} to {b} in a row on the floor, with {g} turned face down.", "Walk along: one step and one number for each card.",
             f"Say the face-down numbers as you step on them: {g}."],
            [f"Draw the line {a} to {b} with a mark for each number.", "Touch each mark and say its number.", f"Write {g} in the boxes."])


def HALF(n):
    side = "left" if n < 50 else "right"
    return ([f"Lay a 0 to 100 bead string (or 10 ten rods) along the floor.", "Put a cone on 50, the middle.", f"Is {n} less or more than 50? Stand on the {side} side."],
            ["Draw a 0 to 100 line and mark 50 in red.", f"Shade the {side} half.", f"{n} goes in the shaded half."])


add_support(L, {
    "prereq": [
        S(["Count beads on a bead string: 68, 69.", "Slide the next bead: 70."], ["Draw a track 67 to 70.", "Write 70 in the last box."], "“After 69 comes 70, not 610.”",
          [{"k": "rekenrek", "beads": 100, "show": 69}]),
        S(["Show 7 ten rods and 9 cubes: 79.", "Add 1 cube: 10 cubes make a new rod.", "8 rods: 80."], ["Draw 7 sticks and 9 dots.", "Add 1 dot and ring 10 dots: a new ten.", "Write 80."],
          "“79 and 1 more is 80: a new ten.”", [{"k": "bundles", "tens": 7, "ones": 9}]),
        S(*FLOOR(26, 29, [28]), "“Each mark is 1 more.”", [NL(26, 29, [28])]),
    ],
    "ido": [
        S(*FLOOR(80, 90, [84, 86, 87]), "“Count on from a number you know.”", [NL(80, 90, [84, 86, 87])]),
        S(*FLOOR(53, 63, [54, 55, 62, 63]), "“59, 60, 61: slow down at the ten.”", [NL(53, 63, [54, 55, 62, 63])]),
        S(["Lay 5 ten rods end to end along the line.", "Count the rods in 10s: 10, 20, 30, 40, 50.", "Each rod is one jump."], ["Draw 0 to 50 with 5 jumps.", "Write 10 under each jump end."],
          "“Each jump is 10.”", [NL(0, 50, [10, 20, 30, 40], step=10), {"k": "bundles", "tens": 5, "ones": 0}]),
    ],
    "wedo": [
        S(*FLOOR(72, 82, [73, 79, 81]), "“Count on from 72, or back from 82.”", [NL(72, 82, [73, 79, 81])]),
        S(["Lay 10 ten rods end to end.", "Count in 10s at each join: 10, 20 ... 100.", "Put a cone at 50: the middle."], ["Draw 0 to 100 with a mark every 10.", "Write 20, 40, 60, 80."],
          "“Each mark is 10 more.”", [NL(0, 100, [20, 40, 60, 80], step=10)]),
        S(*HALF(21), "“21 is less than 50, so it is left of the middle.”", [NL(0, 100, step=10, marks=[21, 50], labels=[0, 50, 100])]),
        S(*HALF(94), "“94 is close to 100.”", [NL(0, 100, step=10, marks=[94, 50], labels=[0, 50, 100])]),
    ],
    "youdo": [
        S(*FLOOR(0, 10, [2, 5, 9]), "“Touch every mark.”", [NL(0, 10, [2, 5, 9]), {"k": "numbertrack", "from": 0, "to": 10, "hide": [2, 5, 9]}]),
        S(*FLOOR(50, 60, [52, 55, 59]), "“Fifty-two: 5 tens and 2.”", [NL(50, 60, [52, 55, 59])]),
        S(*FLOOR(90, 100, [92, 93, 95, 99]), "“After 99 comes 100.”", [NL(90, 100, [92, 93, 95, 99])]),
        S(*FLOOR(63, 73, [67, 70, 72]), "“Count on from 65.”", [NL(63, 73, [67, 70, 72])]),
        S(["Lay 10 ten rods end to end.", "Count in 10s at each join."], ["Draw 0 to 100 in 10s.", "Write 30, 50, 70, 90."], "“Each mark is 10 more.”", [NL(0, 100, [30, 50, 70, 90], step=10)]),
        S(*FLOOR(70, 80, [72, 77]), "“Start at 70. Touch the next mark: 71.”", [NL(70, 80, [72, 77])]),
        S(["Put a cone at 50 on a floor 0 to 100 line.", "28: less than 50, left side. 65 and 92: right side.", "92 is close to 100: the far right."], ["Draw the line with 50 in red.", "Write L or R next to 28, 65, 92.", "Match to the arrows."],
          "“Find 50 first. Left or right?”", [NL(0, 100, step=10, marks=[28, 65, 92], labels=[0, 50, 100])]),
        S(*HALF(59), "“59 is more than 50, so it is right of the middle. Dawood is wrong.”", [NL(0, 100, step=10, marks=[50, 59], labels=[0, 50, 100])]),
    ],
    "exit": [
        S(FLOOR(70, 80, [75])[0] + ["(Reteach after the exit ticket.)"], FLOOR(70, 80, [75])[1], "“5 marks on from 70: 75.”", [NL(70, 80, [75])]),
        S(HALF(39)[0] + ["(Reteach after the exit ticket.)"], HALF(39)[1], "“39 is less than 50: before the middle.”", [NL(0, 100, step=10, marks=[39, 50], labels=[0, 50, 100])]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we find how many more make 10.", steps=["Count the counters: 7.", "Count the empty boxes: 3.", "Write 3."], point="A ten frame has 10 boxes, so the empty boxes are the number that makes 10.",
        ell="Frame: “7 and ___ make 10.”", tier2="Fill the empty boxes with real counters.", watch="Writing 10. Response: “Count only the empty boxes.”", tools=[{"k": "tenframe", "count": 7, "frames": 1}],
        support=S(["Put 7 counters on a ten frame.", "Fill the empty boxes with another color: 3."], ["Draw a ten frame with 7 dots.", "Draw dots in the empty boxes: 3."], "“7 and 3 make 10.”",
                  [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "fingers", "n": 7}])),
    _gd(intro="In this box we find the bigger number.", steps=["Read 18 and 12.", "Both have 1 ten. Look at the ones: 8 and 2.", "Circle 18."], point="Both have 1 ten, so the one with more ones is bigger.",
        ell="Frame: “18 is bigger than 12.”", tier2="Find both on a number track.", watch="Circling 12. Response: “Which comes later when we count?”", tools=[{"k": "compare", "a": 18, "b": 12}],
        support=S(["Build 18 and 12 with a ten stick and cubes.", "Compare the loose cubes: 8 and 2."], ["Draw a track 10 to 20.", "Ring 12 and 18: 18 is later."], "“18 has more ones.”",
                  [{"k": "numbertrack", "from": 10, "to": 20}, {"k": "compare", "a": 18, "b": 12}])),
    _gd(intro="In this box 2 more birds come.", steps=["Count 5 birds.", "Count on 2: 6, 7.", "Write 7."], point="More birds come, so the group gets bigger: count on from 5.",
        ell="Frame: “5 and 2 more is ___.”", tier2="Use 5 counters and add 2.", watch="Writing 2 or 5. Response: “How many birds now?”", tools=[{"k": "tenframe", "count": 7, "frames": 1}],
        support=S(["Put 5 counters out. Add 2 more.", "Count on from 5: 6, 7."], ["Draw 5 dots and 2 dots.", "Count on: 7."], "“5 and 2 more make 7.”", [{"k": "fingers", "n": 7}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 40, 50, 60.", "Add 1 more ten: 70.", "Circle 70."], point="Counting in 10s adds a whole ten each time, so 60 then 70.",
        ell="Frame: “After 60 comes ___.”", tier2="Count ten rods: 4, 5, 6, 7 rods.", watch="Circling 61. Response: “We add a ten, not a one.”", tools=[{"k": "hundred", "end": 100, "multiples": 10}],
        support=S(["Lay 6 ten rods: count 10, 20 ... 60.", "Add 1 rod: 70."], ["Draw 7 sticks.", "Write 10, 20 ... 70 under them."], "“60 and 1 more ten is 70.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Numbers on a number line to 100: the problem's piece of the line with its "?" boxes (the lesson's model) first; the
# same numbers as number cards laid in a row on the floor, some face down (the concrete walk) second; that row of the
# hundred square (the line cut into rows of 10) third. 0 to 100 with only 0, 50 and 100: the 100 bead string (a cone at
# 50, the middle) and the hundred square, to say left or right of the middle.
from lessons import set_best, set_support_tools  # noqa: E402
SEG = lambda lo, hi, *q: {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": [{"at": x, "show": "?", "answer": x} for x in q]}
NC = lambda lo, hi, *q: {"k": "numcards", "from": lo, "to": hi, "hide": list(q)}
HR = lambda lo, hi, *q: {"k": "hundred", "end": 100, "window": [lo - (lo - 1) % 10 if lo % 10 else lo - 9, ((hi + 9) // 10) * 10], "hide": list(q)}
MISS = lambda lo, hi, *q: [SEG(lo, hi, *q), NC(lo, hi, *q), HR(lo, hi, *q)]
TENS = lambda *q: [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [{"at": x, "show": "?", "answer": x} for x in q]}, {"k": "rod", "n": 10}, {"k": "hundred", "end": 100, "multiples": 10, "hide": list(q)}]
MID = lambda *m: [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": [0, 50, 100], "marks": list(m)}, {"k": "rekenrek", "beads": 100, "show": max(x for x in m if x != 50) if any(x != 50 for x in m) else 50}, {"k": "hundred", "end": 100, "shade": list(m)}]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7, "frames": 1}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}, {"k": "fingers", "n": 7}],
        [{"k": "compare", "a": 18, "b": 12}, {"k": "tenframe", "count": 18, "frames": 2}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 18}],
        [{"k": "storymat", "scene": "tree", "item": "bird", "start": 5, "change": 2, "action": "join", "answer": 7}, {"k": "tenframe", "count": 5, "count2": 2}, {"k": "fingers", "n": 7}],
        [{"k": "hundred", "end": 100, "multiples": 10, "hide": [70]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [40, 50, 60, {"at": 70, "show": "?", "answer": 70}]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 67, "to": 71, "hide": [70], "marker": 69}, {"k": "rekenrek", "beads": 100, "show": 69}, HR(61, 70, 70)],
        [{"k": "numbertrack", "from": 77, "to": 81, "hide": [80], "marker": 79}, {"k": "bundles", "tens": 7, "ones": 9}, HR(71, 80, 80)],
        MISS(26, 29, 28),
    ],
    "ido": [MISS(80, 90, 84, 86, 87), MISS(53, 63, 54, 55, 62, 63),
            [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [{"at": x, "show": "?", "answer": x} for x in (10, 20, 30, 40)]}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "end": 50, "multiples": 10}]],
    "wedo": [MISS(72, 82, 73, 79, 81), TENS(20, 40, 60, 80), MID(21, 50), MID(94, 50)],
    "youdo": [[SEG(0, 10, 2, 5, 9), {"k": "numbertrack", "from": 0, "to": 10, "hide": [2, 5, 9]}, NC(0, 10, 2, 5, 9)], MISS(50, 60, 52, 55, 59), MISS(90, 100, 92, 93, 95, 99),
              MISS(63, 73, 67, 70, 72), TENS(30, 50, 70, 90), MISS(70, 80, 72, 77), MID(28, 65, 92), MID(50, 59)],
    "exit": [MISS(70, 80, 75), MID(39, 50)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7, "count2": 3, "frames": 1}, {"k": "tenframe", "count": 7, "frames": 1}),
        ({"k": "bundles", "tens": 1, "ones": 8}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}),
        ({"k": "counters", "n": 7, "rows": 5}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [5, 2]}),
        ({"k": "rod", "n": 7}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all"}),
    ],
    "prereq": [({"k": "rekenrek", "beads": 100, "show": 69}, {"k": "numbertrack", "from": 67, "to": 70, "hide": [70]}), ({"k": "bundles", "tens": 7, "ones": 9}, {"k": "bundles", "tens": 8, "ones": 0}),
               (NC(26, 29, 28), SEG(26, 29, 28))],
    "ido": [(NC(80, 90, 84, 86, 87), SEG(80, 90, 84, 86, 87)), (NC(53, 63, 54, 55, 62, 63), SEG(53, 63, 54, 55, 62, 63)),
            ({"k": "rod", "n": 5}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "jumps": [[i, i + 10, "+10"] for i in range(0, 50, 10)]})],
    "wedo": [(NC(72, 82, 73, 79, 81), SEG(72, 82, 73, 79, 81)), ({"k": "rod", "n": 10}, TENS(20, 40, 60, 80)[0]), ({"k": "rekenrek", "beads": 100, "show": 21}, MID(21, 50)[0]), ({"k": "rekenrek", "beads": 100, "show": 94}, MID(94, 50)[0])],
    "youdo": [(NC(0, 10, 2, 5, 9), SEG(0, 10, 2, 5, 9)), (NC(50, 60, 52, 55, 59), SEG(50, 60, 52, 55, 59)), (NC(90, 100, 92, 93, 95, 99), SEG(90, 100, 92, 93, 95, 99)),
              (NC(63, 73, 67, 70, 72), SEG(63, 73, 67, 70, 72)), ({"k": "rod", "n": 10}, TENS(30, 50, 70, 90)[0]), (NC(70, 80, 72, 77), SEG(70, 80, 72, 77)),
              ({"k": "rekenrek", "beads": 100, "show": 50}, MID(28, 65, 92)[0]), ({"k": "rekenrek", "beads": 100, "show": 59}, MID(50, 59)[0])],
    "exit": [(NC(70, 80, 75), SEG(70, 80, 75)), ({"k": "rekenrek", "beads": 100, "show": 39}, MID(39, 50)[0])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 7, 'frames': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[18, 12], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'compare', 'a': 18, 'b': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[61, 70, 80], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'hundred', 'end': 100, 'multiples': 10, 'hide': [70]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[610, 70], answer=70, correct_when='Points to or taps 70: 70', tool={'k': 'numbertrack', 'from': 67, 'to': 71, 'hide': [70], 'marker': 69}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[79, 80, 81], answer=80, correct_when='Points to or taps 80: 80', tool={'k': 'numbertrack', 'from': 77, 'to': 81, 'hide': [80], 'marker': 79}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[27, 28, 29], answer=28, correct_when='Shows the 28 card: 28', tool={'k': 'numberline', 'from': 26, 'to': 29, 'step': 1, 'labels': 'all', 'marks': [{'at': 28, 'show': '?', 'answer': 28}]}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the numbers.', frame='84, 86, ___.', correct_when='Says it (or points while the adult says it): 84, 86, 87. After 85 is 86.', tool={'k': 'numberline', 'from': 80, 'to': 90, 'step': 1, 'labels': 'all', 'marks': [{'at': 84, 'show': '?', 'answer': 84}, {'at': 86, 'show': '?', 'answer': 86}, {'at': 87, 'show': '?', 'answer': 87}]}),
        dict(mode='say', prompt='Say the numbers.', frame='54, 55 · 62, ___', correct_when='Says it (or points while the adult says it): 54, 55 · 62, 63', tool={'k': 'numberline', 'from': 53, 'to': 63, 'step': 1, 'labels': 'all', 'marks': [{'at': 54, 'show': '?', 'answer': 54}, {'at': 55, 'show': '?', 'answer': 55}, {'at': 62, 'show': '?', 'answer': 62}, {'at': 63, 'show': '?', 'answer': 63}]}),
        dict(mode='say', prompt='Say the numbers.', frame='10, 20, 30, ___.', correct_when='Says it (or points while the adult says it): 10, 20, 30, 40. It goes up in 10s.', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'marks': [{'at': 10, 'show': '?', 'answer': 10}, {'at': 20, 'show': '?', 'answer': 20}, {'at': 30, 'show': '?', 'answer': 30}, {'at': 40, 'show': '?', 'answer': 40}]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='73, 79, ___', correct_when='Says it (or points while the adult says it): 73, 79, 81', tool={'k': 'numberline', 'from': 72, 'to': 82, 'step': 1, 'labels': 'all', 'marks': [{'at': 73, 'show': '?', 'answer': 73}, {'at': 79, 'show': '?', 'answer': 79}, {'at': 81, 'show': '?', 'answer': 81}]}),
        dict(mode='say', prompt='Say the numbers.', frame='20, 40, 60, ___', correct_when='Says it (or points while the adult says it): 20, 40, 60, 80', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 20, 'show': '?', 'answer': 20}, {'at': 40, 'show': '?', 'answer': 40}, {'at': 60, 'show': '?', 'answer': 60}, {'at': 80, 'show': '?', 'answer': 80}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Asma right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 21 is less than 50, so it is left of the middle.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [21, 50]}),
        dict(mode='point', prompt='Point to the arrow.', at=3, correct_when='Points to C. 94 is very close to 100.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [94, 50]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='2, 5, ___', correct_when='Says it (or points while the adult says it): 2, 5, 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 2, 'show': '?', 'answer': 2}, {'at': 5, 'show': '?', 'answer': 5}, {'at': 9, 'show': '?', 'answer': 9}]}),
        dict(mode='say', prompt='Say the numbers.', frame='52, 55, ___', correct_when='Says it (or points while the adult says it): 52, 55, 59', tool={'k': 'numberline', 'from': 50, 'to': 60, 'step': 1, 'labels': 'all', 'marks': [{'at': 52, 'show': '?', 'answer': 52}, {'at': 55, 'show': '?', 'answer': 55}, {'at': 59, 'show': '?', 'answer': 59}]}),
        dict(mode='say', prompt='Say the numbers.', frame='92, 93, 95, ___', correct_when='Says it (or points while the adult says it): 92, 93, 95, 99', tool={'k': 'numberline', 'from': 90, 'to': 100, 'step': 1, 'labels': 'all', 'marks': [{'at': 92, 'show': '?', 'answer': 92}, {'at': 93, 'show': '?', 'answer': 93}, {'at': 95, 'show': '?', 'answer': 95}, {'at': 99, 'show': '?', 'answer': 99}]}),
        dict(mode='say', prompt='Say the numbers.', frame='67, 70, ___', correct_when='Says it (or points while the adult says it): 67, 70, 72', tool={'k': 'numberline', 'from': 63, 'to': 73, 'step': 1, 'labels': 'all', 'marks': [{'at': 67, 'show': '?', 'answer': 67}, {'at': 70, 'show': '?', 'answer': 70}, {'at': 72, 'show': '?', 'answer': 72}]}),
        dict(mode='say', prompt='Say the numbers.', frame='30, 50, 70, ___', correct_when='Says it (or points while the adult says it): 30, 50, 70, 90', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'marks': [{'at': 30, 'show': '?', 'answer': 30}, {'at': 50, 'show': '?', 'answer': 50}, {'at': 70, 'show': '?', 'answer': 70}, {'at': 90, 'show': '?', 'answer': 90}]}),
        dict(mode='say', prompt='Say the numbers.', frame='72, ___', correct_when='Says it (or points while the adult says it): 72, 77', tool={'k': 'numberline', 'from': 70, 'to': 80, 'step': 1, 'labels': 'all', 'marks': [{'at': 72, 'show': '?', 'answer': 72}, {'at': 77, 'show': '?', 'answer': 77}]}),
        dict(mode='point', prompt='Point to the arrow for each number.', correct_when='Points to 28 at C, 65 at A, 92 at B', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [28, 65, 92]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 59 is more than 50, so it is to the right.', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [50, 59]}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[74, 75, 76], answer=75, correct_when='Points to or taps 75: 75', tool={'k': 'numberline', 'from': 70, 'to': 80, 'step': 1, 'labels': 'all', 'marks': [{'at': 75, 'show': '?', 'answer': 75}]}),
        dict(mode='hold_up', card='word', prompt='Show the before card or the after card.', choices=['before', 'after'], answer='before', correct_when='Shows before: 39 is less than 50 (left of the middle)', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': [0, 50, 100], 'marks': [39, 50]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def done_line(a, b, filled, miss, W=600, fs=28):
    """a 1s number line a..b: the `filled` boxes already have their number written in (blue, partly worked), `miss` boxes are empty."""
    s = nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in filled and v not in miss], boxes=tuple(filled) + tuple(miss), W=W, fs=fs)
    lx = 34 + max(0, len(str(b)) - 3) * fs * 0.28
    X = lambda v: lx + (v - a) / (b - a) * (W - 2 * lx)
    t = ''.join(f'<text x="{X(v):.1f}" y="69" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="#1F5FA8" text-anchor="middle">{v}</text>'
                for v in filled)
    return s[:s.rindex('</svg>')] + t + '</svg>'


# decision 7: a partly worked We Do 1 (the I Do 1 type): 63 and 65 are already written; students write 68
add_problem(L, "wedo", dict(prompt="Complete the number line.", svg=done_line(60, 70, (63, 65), (68,)), work=fr("The number after 67 is {B}."),
                            a="63, 65, 68. After 67 is 68.", notes="Partly worked: 63 and 65 are written in blue. Students count on from 67 and write 68."),
            dict(intro="In this problem we finish the last step.", point="The first number is 60. It goes up in 1s. 63 and 65 are done. After 67 comes 68.",
                 steps=["Read 60 to 67. 63 and 65 are done.", "Finger on 67. The next mark is 1 more.", "Students write 68 in the box and in the sentence."],
                 say="“63 and 65 are done. Finger on 67. What comes next?”", student="“The number after 67 is 68.”",
                 ell="Frame: “The number after ___ is ___.”", tier2="Count beads on a bead string from 60.",
                 watch="Writing 69 (skips a mark). Response: “Touch 67, then the next mark: 68.”",
                 stuck="Reteach the prerequisite: count on in 1s. Build 67 with 6 ten rods and 7 cubes, add 1 cube: 68.", tools=[NL(60, 70, [68])]),
            S(*FLOOR(60, 70, [68]), "“60, 61, 62 ... 67, then 68.”", [NL(60, 70, [68])]),
            best=MISS(60, 70, 68), tools=(NC(60, 70, 68), SEG(60, 70, 68)),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[67, 68, 69], answer=68,
                          correct_when='Shows the 68 card: 68', tool=SEG(60, 70, 68)), at=0)
# decision 7: the first 3 You Do problems are already 3 ★ "Complete the number line." (1s lines from 0, 50 and 90)
_ON = "Reteach the prerequisite: count on in 1s from a number. Count beads on a bead string and say each number."
_TN = "Reteach the prerequisite: count in 10s to 100. Lay down ten rods 1 at a time: 10, 20 ... 100."
_HF = "Reteach the prerequisite: less than 50 and more than 50. Put a cone on 50 on a floor line: less is left, more is right."
_XT = "Reteach the prerequisite: count across a ten. Count beads 67, 68, 69, then a new ten: 70."
fill_teacher(L, {
    "prereq": [(None, _XT), (None, None), (None, _ON)],
    "ido": [(None, _ON), (None, _XT), (None, _TN)],
    "wedo": [(None, None), (None, _ON), (None, _TN), (None, _HF), (None, _HF)],
    "youdo": [(None, _ON), (None, _ON), (None, _XT), (None, _XT), (None, _TN), (None, _ON), (None, _HF), (None, _HF)],
    "exit": [("“Read it yourself. Count on from 70.”", _ON), ("“Read it yourself. Where is 50, the middle?”", _HF)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Complete the number line" problems
