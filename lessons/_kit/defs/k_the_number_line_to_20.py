"""Kindergarten · The number line to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 8 teaching slides, worksheet, TA pre-teach, TA worksheet,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: marked number lines in
1s with write-in boxes under the missing marks (start given, end given, middle given), Rami's number and Faisal's
start/end mistake. Reading and labeling a marked line only: no estimating, no adding on the line (later steps)."""
from lessons import SBOX, choices, _gd
from defs._g2_numberline import nl
from defs._k_w09 import tfn, fr
from defs._w07_k import objs, two_groups
from defs._k_w11 import crow
from defs.k_number_bonds_to_10 import wshapes
from defs._yb09 import add_intros, add_tools, labels_only

W = 600


def ones(a, b, miss, W=W, fs=28):
    """a 1s number line a..b; numbers in `miss` get an empty box under their mark."""
    return nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in miss], boxes=miss, W=W, fs=fs)


def NL(a, b, hide=(), marks=(), labels="all"):
    """the number-line tool set up with this problem's line; hidden numbers show '?' until tapped."""
    return {"k": "numberline", "from": a, "to": b, "step": 1, "labels": labels,
            "marks": [{"at": v, "show": "?"} for v in hide] + list(marks)}


L = dict(
    id="K_The_number_line_to_20", warm_h=30, check_h=46,
    tools=["numberline", "numbertrack", "tenframe", "counters"],
    grade="Kindergarten",
    title="The number line to 20",
    ican="I can label a number line to 20.",
    ccss="K.CC.A.3",
    wrm="WRM Year 1 · Spring Block 1 · Step 8",
    warm_domains=["Count", "Shape", "Add", "Count in 10s"],
    warm=[
        dict(low=dict(q=f'How many stars?<div class="vis">{objs("star", 8, per=4, s=30)}</div><p class="big">{SBOX}</p>', a="8", slide="How many stars?"),
             high=dict(q=f'How many stars?<div class="vis">{objs("star", 12, per=6, s=34)}</div><p class="big">{SBOX}</p>', a="12", slide="How many stars?")),
        dict(low=dict(q=f'Circle the circle.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the circle", slide="Circle the circle."),
             high=dict(q=f'Circle the triangle.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the triangle", slide="Circle the triangle.")),
        dict(low=dict(q=f'<b>1 more</b> than 9 is<p class="big">{SBOX}</p>', a="10", slide="1 more than 9 is ___"),
             high=dict(q=f'<b>1 less</b> than 15 is<p class="big">{SBOX}</p>', a="14", slide="1 less than 15 is ___")),
        dict(low=dict(q=f'Count in 10s: 10, 20, 30. Circle the next number.{choices([31, 40])}', a="40", slide="10, 20, 30, ___"),
             high=dict(q=f'Count in 10s: 50, 60, 70. Circle the next number.{choices([80, 71])}', a="80", slide="50, 60, 70, ___")),
    ],
    prereq=[
        dict(q=f'14, 15, ... Circle the next number.{choices([16, 61])}', a="16", slide="14, 15, ___"),
        dict(q=f'<b>1 less</b> than 13 is<p class="big">{SBOX}</p>', a="12", slide="1 less than 13 is ___"),
        dict(q=f'Write <b>seventeen</b>.<p class="big">{SBOX}</p>', a="17", slide="Write seventeen."),
    ],
    intro=dict(
        vocab=[("number line", "a line with marks; each mark is one number"), ("first number", "where the line starts"),
               ("last number", "where the line ends")],
        svg=nl(0, 20, 20, labels="all", W=760, fs=24),
        rule="Each mark is one number. Read the start and the end. Count on or count back in 1s.",
        stem="The first number is ___. The last number is ___.",
    ),
    ido=[
        dict(prompt="Complete the number line.", svg=ones(10, 20, (16, 17, 18, 19, 20)),
             work=fr("The last number is {B}."), a="16, 17, 18, 19, 20. The last number is 20.",
             notes="SAY: 'The first number is 10. Each mark is one number.' Point to 15: 'The next mark is 1 more: 16.' "
                   "Finger on the mark, then write ON the mark. Count on to 20. 'The last number is 20.'"),
        dict(prompt="Complete the number line. Count back.", svg=ones(10, 20, (10, 11, 12, 13)),
             work=fr("The first number is {B}."), a="13, 12, 11, 10. The first number is 10.",
             notes="THINK ALOUD: 'I can see 14 to 20. The marks before 14 are 1 less each time.' Point left and count back: "
                   "'13, 12, 11, 10.' 'The first number is 10.'"),
        dict(prompt="Complete the number line. Count on and back.", svg=ones(8, 16, (8, 9, 10, 14, 15, 16)),
             a="8, 9, 10 · 14, 15, 16",
             notes="ASK: 'Which numbers can you see?' (11, 12, 13). 'After 13: count on, 14, 15, 16. Before 11: count back, 10, 9, 8.' "
                   "SAY: 'The first number is 8. The last number is 16.' This line does not start at 0 or 10."),
    ],
    wedo=[
        dict(prompt="Write the missing numbers.", svg=nl(10, 20, 10, labels=[10, 11, 12, 14, 15, 16, 18, 19, 20], boxes=(13, 17), W=W, fs=28),
             a="13, 17",
             notes="Partners: A puts a finger on 11 and counts on mark by mark; B writes 13. Then from 15: 16, 17. "
                   "ASK: 'How did you work it out?' ('I counted on from 11.')"),
        dict(prompt="Rami's number is after 13. Circle a number Rami can have.", svg=labels_only(nl(10, 20, 10, labels="all", red=[13], W=W, fs=26)),
             work=choices([9, 12, 16]), a="16 (any number from 14 to 20 is after 13)",
             notes="ASK: 'Where is 13? After 13 means further along: to the right.' Test each card: 'Is 9 after 13? Is 12?' "
                   "16 is after 13. SAY: 'Many numbers can be right: 14 to 20.'"),
        dict(prompt="Complete the number line.", svg=ones(5, 12, (6, 10, 11, 12)),
             a="6 · 10, 11, 12",
             notes="ASK: 'What is the first number? 5. Then 1 more: 6.' Count on from 9: 10, 11, 12. 'The last number is 12.'"),
        dict(prompt="Faisal says the start is 10. Is Faisal right? Circle.", svg=labels_only(nl(9, 19, 10, labels=[12, 13], W=W, fs=28)),
             work=choices(["Yes", "No"]), a="No. Count back from 12: 11, 10, 9. The start is 9. The end is 19.",
             notes="ASK: 'Which numbers can you see? 12 and 13.' Count back mark by mark: 11, 10, 9. 'The start is 9, not 10.' "
                   "Count on from 13 to the end: 19. SAY: 'Read the marks. Do not guess the start.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number line.", svg=ones(0, 10, (3, 6, 9)), a="3, 6, 9"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(10, 20, (12, 15, 18)), a="12, 15, 18"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(10, 20, (17, 18, 19, 20)), a="17, 18, 19, 20"),
        dict(stars=2, prompt="Complete the number line. Count back.", svg=nl(13, 18, 5, labels=[17, 18], boxes=(13, 14, 15, 16), W=W, fs=28),
             a="16, 15, 14, 13"),
        dict(stars=2, prompt="Complete the number line.", svg=nl(10, 16, 6, labels=[12, 13], boxes=(10, 11, 14, 15, 16), W=W, fs=28),
             a="10, 11 · 14, 15, 16"),
        dict(stars=2, prompt="Write the number at the arrow.", svg=nl(10, 20, 10, labels=[10, 20], arrows=[(14, None)], W=W, fs=28),
             a="14"),
        dict(stars=3, prompt="Write the start and the end.", svg=nl(7, 17, 10, labels=[11, 12], boxes=(7, 17), W=W, fs=28),
             a="The start is 7. The end is 17."),
        dict(stars=3, prompt="Count back from 20. Complete the number line.", svg=nl(16, 20, 4, labels=[20], boxes=(16, 17, 18, 19), W=W, fs=28),
             a="19, 18, 17, 16"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number line.", svg=nl(8, 13, 5, labels=[8, 11, 13], boxes=(9, 10, 12), W=W, fs=28),
             a="9, 10, 12"),
        dict(wide=True, prompt="Write the 2 numbers before 20.", svg=nl(17, 20, 3, labels=[17, 20], boxes=(18, 19), W=W, fs=28),
             a="18, 19"),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 8 · The number line to 20"
L["guide_url"] = "https://drive.google.com/file/d/1jE4nBYQxdXB6pXlyZ7ns9YgW6L-PiGRf/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number line is split into equal parts and each mark is one number; read the start and end, then label the marks by counting on or back in 1s: “The first number is ___. The last number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> write the number ON the mark, not in the gap. Read the numbers you can see: a teens line does not always start at 10 or end at 20.</div>
<h4>Key model</h4><p>A big marked 0 to 20 number line; work in the teens, 10 to 20. Finger on the mark, say the number, then write it.</p>
<h4>Avoid</h4><p>Estimating on an unmarked line, or adding and subtracting along the line: those are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count (fluency), shape (last term), add together (last week), count in 10s (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 1s: 14, 15, 16.</li><li>1 less: 1 less than 13 is 12.</li><li>Write teen numbers: seventeen is 17.</li></ul>
<div class="dnm"><b>Gate:</b> if counting back in 1s is shaky, stay here: several lines are given end first. Run the instructional assistant pre-teach (0 to 10 line, sort digit cards), then chant 20 back to 10 along a big line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = a line with marks; each mark is one number</li><li><b>first number</b> = where the line starts</li><li><b>last number</b> = where the line ends</li></ul>
<h4>Teacher words</h4><ul><li>“Where does the number line start? Where does it end?”</li><li>“Is it counting on in 1s, or back in 1s?”</li><li>“Which numbers can you already see? Point to them.”</li><li>“Write the number ON the mark, not in the gap.”</li></ul>
<h4>Routine</h4><p>See it, touch the mark, say the number, write it on the mark. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Name the parts: marks, start, end.</li><li>Read the numbers you can see; check it goes up in 1s.</li><li>Start given: count on to fill the marks.</li><li>End given: count back in 1s.</li><li>Middle given: count both ways.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes between the marks:</b> “Finger on the mark first, then write.”</li><li><b>Only counts on:</b> “Start at the first number you can see and count back.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to a mark. B says the number and how they know. Swap.</p>
<h4>Watch for</h4><ul><li><b>Thinks a teens line starts at 10:</b> “What numbers can you see? Count back from those.”</li><li><b>Rami: only one answer:</b> “Any number after 13 works: 14 to 20.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a big 0 to 20 line on the wall and small lines on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: read the numbers you can see, then count on in 1s on a 10 to 20 line. Leave the end-given and middle-given lines and Faisal's start and end (★★★) until counting on is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8, 9, 10, 11, 12, 13: counts on in 1s and writes on the mark.</li><li>18, 19 before 20: counts back from the end.</li></ul>
<h4>Show call</h4><p>Show a line with only 12 and 13 on it. “Faisal says the start is 10 and the end is 20. What mistake has Faisal made?” (Count the marks: the start is 9 and the end is 19.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More problems are on the Extra Practice sheet.</p>
<h4>Sentence stems</h4><p>“The first number is ___. The last number is ___.” “It counts on / back in 1s.”</p><h4>Support</h4><p>A big 0 to 20 number line, a bead string and number cards 11 to 20 on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch and count each star once; trace each shape with a finger; count on from 5 with fingers; count in 10s with ten rods.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 1s: 14, 15, then 16.", say="“14, 15, what comes next?”", ell="Choral count with a finger on each number.",
        tier2="Count along a number track to 20.", watch="Circling 61. Response: “Sixteen is 1 ten and 6 ones: 16.”"),
    _gd(point="1 less is the number before.", say="“What is 1 less than 13?”", ell="Frame: “1 less than 13 is 12.” Point back for less.",
        tier2="Count back on a number track: 13, then 12.", watch="Writing 14 (1 more). Response: “Less goes back. Count back 1.”",
        stuck="Gate: if counting back is shaky, run the instructional assistant pre-teach and chant 20 back to 10 first."),
    _gd(point="Write teen numbers: seven-TEEN is 17.", say="“Seven-TEEN: 1 ten and 7. Write it.”", ell="Stretch the ending: seven-TEEN, seven-TY.",
        tier2="Show 1 ten frame and 7 counters for 17.", watch="Writing 71. Response: “Seventeen is 1 ten and 7: 17.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number line, first number and last number.",
                       point="Each mark on a number line is one number. The marks go up in 1s, so we count on or back from a number we know.",
                       ell="Pre-teach 3 words: number line, first number, last number. Point to each on the big line. Students echo.",
                       student="“The first number is ___. The last number is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: walk a floor number line, one step for each mark, and say each number.")
for p, g in zip(L["ido"], [
    _gd(point="Start given: count on in 1s, one number on each mark.", steps=["Read 10 to 15.", "Put a finger on the next mark: 16.", "Count on to the end.", "Say: “The last number is 20.”"],
        say="“Finger on the mark, then write.”", student="“The last number is 20.”", ell="Touch and say each mark together.",
        tier2="Put a counter on each mark as you count.", watch="Writing 16 in the gap between marks. Response: “On the line, not the gap.”"),
    _gd(point="End given: count back in 1s.", steps=["Read 14 to 20.", "Point to the mark before 14.", "Count back: 13, 12, 11, 10.", "Say: “The first number is 10.”"],
        say="“Before 14 is 1 less: 13.”", student="“The first number is 10.”", ell="Point left and say “back” as you count.",
        tier2="Forced choice: “Count on or count back?”", watch="Writing 15 before 14 (counting on). Response: “The marks before 14 are smaller.”"),
    _gd(point="Middle given: count on and count back.", steps=["Read 11, 12, 13.", "Count on: 14, 15, 16.", "Count back: 10, 9, 8.", "Say the start and the end."],
        say="“This line starts at 8, not 10.”", student="“The first number is 8. The last number is 16.”", ell="Frame: “The first number is ___.”",
        tier2="Cover the left side while counting on, then the right side while counting back.",
        watch="Writing 0 or 10 at the start. Response: “Count back from 11. What do you land on?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find a hidden number by counting on from one you can see.", steps=["Find 11.", "Count on mark by mark: 12, 13.", "Find 15. Count on: 16, 17."],
        say="“How did you work it out?”", student="“I counted on from 11.”", ell="Frame: “I counted on from ___.”",
        tier2="Touch each mark with a counter.", watch="Writing 12 for 13 (skipping a mark). Response: “Touch every mark.”"),
    _gd(point="After 13 means further along the line: to the right.", steps=["Find 13.", "Point to the right: after 13.", "Test each card: is it after 13?", "Circle 16."],
        say="“Is 9 after 13? Is 12?”", student="“16 is after 13.”", ell="Teach “after” with a pointing hand moving right.",
        tier2="Put a counter on 13; slide it right and read the numbers it passes.", watch="Circling 12. Response: “12 is before 13. Look to the right.”"),
    _gd(point="Count on from the start, and count on from the middle.", steps=["The start is 5. 1 more: 6.", "Read 7, 8, 9.", "Count on: 10, 11, 12."],
        say="“What comes after 5?”", student="“The last number is 12.”", ell="Choral count along the line.",
        tier2="Use a number track 5 to 12 beside the line.", watch="Writing 20 after 9. Response: “1 more than 9 is 10.”"),
    _gd(point="Read the marks; do not guess the start. Count back from 12.", steps=["Read 12 and 13.", "Count back: 11, 10, 9.", "The start is 9.", "Circle No."],
        say="“Count back to the start. What do you land on?”", student="“Faisal is not right. The start is 9.”", ell="Frame: “The start is ___.”",
        tier2="Put a finger on 12 and jump back one mark at a time.", watch="Circling Yes (teens start at 10). Response: “Count the marks before 12.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fill gaps on 0 to 10.", steps=["Point to 0.", "Touch each mark and count.", "Write the number on each box."],
        tell="“Touch every mark. Do not skip.”", ell="Say the numbers aloud as you point.", tier2="Put a counter on each mark.",
        watch="Writing 4 at 3. Response: “Touch 0, 1, 2, then 3.”"),
    _gd(point="Fill gaps on 10 to 20.", steps=["Start at 10.", "Count on to each box.", "Write 12, 15, 18."],
        tell="“Check: 20 comes at the end.”", ell="Read “twelve” together first.", tier2="Use a bead string from 10.",
        watch="Writing 21 for 12. Response: “Twelve: 1 ten and 2.”"),
    _gd(point="Start given: count on to the end.", steps=["Read 10 to 16.", "Count on: 17, 18, 19, 20.", "Say: “The last number is 20.”"],
        tell="“Count on from 16.”", ell="Frame: “The last number is 20.”", tier2="Cover the boxes you are not doing.",
        watch="Writing 16 again. Response: “Start after 16.”"),
    _gd(point="★★ End given: count back.", steps=["Read 17, 18.", "Count back: 16, 15, 14, 13."],
        tell="“Count back from 17. Each mark is 1 less.”", ell="Point left and say “back”.", tier2="Forced choice: “On or back?”",
        watch="Writing 18, 19 (counting on). Response: “The boxes come before 17.”"),
    _gd(point="★★ Middle given: count both ways.", steps=["Read 12, 13.", "Count back: 11, 10.", "Count on: 14, 15, 16."],
        tell="“Count back on the left. Count on on the right.”", ell="Frame: “The first number is 10.”", tier2="Cover one side at a time.",
        watch="Writing 0 at the start. Response: “Count back from 12: 11, 10.”"),
    _gd(point="★★ Read a mark at the arrow by counting on.", steps=["Start at 10.", "Touch each mark: 11, 12, 13.", "Stop at the arrow: 14."],
        tell="“Touch every mark from 10.”", ell="Frame: “The arrow is at ___.”", tier2="Count the marks with a counter.",
        watch="Writing 15 or 13. Response: “Count again from 10. Touch each mark.”"),
    _gd(point="★★★ Find the start and the end from 2 numbers.", steps=["Read 11, 12.", "Count back to the start: 10, 9, 8, 7.", "Count on to the end: 13 ... 17."],
        tell="“Do not guess 10 and 20. Count the marks.”", ell="Frame: “The start is 7. The end is 17.”", tier2="Write each number lightly on every mark first.",
        watch="Writing 10 and 20. Response: “Count back from 11. Where do you stop?”", reveals="Reads the marks, not a guess. Skip if overloaded."),
    _gd(point="★★★ Count back from the end, 20.", steps=["Read 20.", "Count back: 19, 18, 17, 16."],
        tell="“Each mark is 1 less.”", ell="Chant 20 back to 16 together.", tier2="Use fingers to count back.",
        watch="Writing 21. Response: “Back means smaller.”", reveals="Counts back in 1s. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count on in 1s and write on the mark.", reveals="9, 10, 12. Students who write in the gaps need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; let them touch the marks.", watch="Skipping a mark. Note it; do not correct during the exit ticket."),
    _gd(point="Count back from the end.", reveals="18, 19.", ell="Teach “before” as “to the left” once.",
        tier2="Read aloud; point to 20 first.", watch="Writing 21, 22. Note it for tomorrow."),
]): p["guide"] = g

# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
add_intros(L,
    prereq=["In this problem we count on from 14.", "In this problem we find 1 less than 13.", "In this problem we write seventeen."],
    ido=["In this problem we count on from 10 to 20.", "In this problem we count back from 14.", "In this problem we count on and count back."],
    wedo=["In this problem we find 2 hidden numbers.", "In this problem we find Rami's number.", "In this problem we count on from 5.",
          "In this problem we check Faisal's start."],
    youdo=["In this problem we count on from 0 to 10.", "In this problem we count on from 10 to 20.", "In this problem we count on to 20.",
           "In this problem we count back from 17.", "In this problem we count on and count back.", "In this problem we read the arrow.",
           "In this problem we find the start and the end.", "In this problem we count back from 20."],
    exit=["In this problem we count on from 8.", "In this problem we count back from 20."])
add_tools(L, "prereq", [[{"k": "numbertrack", "from": 14, "to": 16, "hide": [16], "marker": 14}], [{"k": "numbertrack", "from": 10, "to": 15, "hide": [12]}],
                        [{"k": "tenframe", "count": 10, "frames": 2, "count2": 7}]])
add_tools(L, "ido", [[NL(10, 20, [16, 17, 18, 19, 20])], [NL(10, 20, [10, 11, 12, 13])], [NL(8, 16, [8, 9, 10, 14, 15, 16])]])
add_tools(L, "wedo", [[NL(10, 20, [13, 17])], [NL(10, 20, marks=[13])], [NL(5, 12, [6, 10, 11, 12])], [NL(9, 19, [9, 10, 11, 14, 15, 16, 17, 18, 19])]])
add_tools(L, "youdo", [[NL(0, 10, [3, 6, 9])], [NL(10, 20, [12, 15, 18])], [NL(10, 20, [17, 18, 19, 20])], [NL(13, 18, [13, 14, 15, 16])],
                       [NL(10, 16, [10, 11, 14, 15, 16])], [NL(10, 20, [14])], [NL(7, 17, [7, 17])], [NL(16, 20, [16, 17, 18, 19])]])
add_tools(L, "exit", [[NL(8, 13, [9, 10, 12])], [NL(17, 20, [18, 19])]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many stars?<div class="vis">{objs("star", 8, per=4, s=30)}</div><p class="big">{SBOX}</p>', a="8", slide="How many stars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the circle.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the circle (in the middle)", slide="Circle the circle.", strand="Shape", when="last term", calc=False),
    dict(q=f'5 and 2 more. Circle how many altogether.{choices([7, 3])}', a="7", slide="5 and 2 more. How many altogether?", strand="Add together", when="last week", calc=False),
    dict(q=f'30, 40, 50, ... Circle the next ten.{choices([51, 60])}', a="60", slide="Count in 10s: 30, 40, 50, ___", strand="Count in 10s", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will label a number line to 20. Each mark is one number."

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
# The notes are plain _gd strings, so each card (_gd(support=...) alone) is added at the end of its note.
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def LINE(a, b, miss, how="on"):
    """support card: label the missing marks of an a..b line."""
    miss = list(miss)
    seen = [v for v in range(a, b + 1) if v not in miss]
    return S([f"Lay number cards {a} to {b} on a floor line, face down where the boxes are ({', '.join(map(str, miss))}).",
              f"Stand on {seen[0]}. Step mark by mark and say each number.", "Turn each card over to check."],
             [f"Touch each mark from {seen[0]}, one number a mark.", f"Count {'on' if how == 'on' else 'back' if how == 'back' else 'on and back'} and write on the mark: {', '.join(map(str, miss))}."],
             "“Each mark is one number. Finger on the mark, then write.”",
             [NL(a, b, miss), {"k": "numbertrack", "from": a, "to": b, "hide": miss}, {"k": "rekenrek", "beads": 20, "show": seen[0]}])


_cards = {
    "prereq": [S(["Walk a floor number track: 14, 15.", "One more step: 16."], ["Point to 14, 15 on a track. The next box is 16."], "“After 15 comes 16.”",
                 [{"k": "numbertrack", "from": 10, "to": 20, "marker": 15}]),
               S(["Make 13 on a bead string.", "Slide 1 bead back: 12."], ["Find 13 on a number track. Step 1 back: 12."], "“1 less than 13 is 12.”",
                 [{"k": "rekenrek", "beads": 20, "show": 13}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}]),
               S(["Fill 1 ten frame (10) and put 7 on the next.", "Say “ten and 7: seven-TEEN”."], ["Write 1 for the ten, then 7 for the ones: 17."], "“Seventeen is 1 ten and 7 ones: 17.”",
                 [{"k": "tenframe", "count": 10, "count2": 7, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 7}])],
    "ido": [LINE(10, 20, (16, 17, 18, 19, 20)), LINE(10, 20, (10, 11, 12, 13), "back"), LINE(8, 16, (8, 9, 10, 14, 15, 16), "both")],
    "wedo": [LINE(10, 20, (13, 17)),
             S(["Stand on 13 on a floor number line.", "Walk forwards: every number you step on is after 13.", "Hold up the cards 9, 12, 16: only 16 is ahead of you."],
               ["Put a finger on 13.", "Color the line to the right of 13.", "Circle the card that is in the colored part: 16."], "“After 13 means to the right: 14 to 20.”",
               [NL(10, 20, marks=[13]), {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}]),
             LINE(5, 12, (6, 10, 11, 12)),
             S(["Lay cards 12 and 13 on a floor line.", "Step back from 12: 11, 10, 9. That is the start.", "Faisal said 10: No."],
               ["Write 11, 10, 9 on the marks before 12.", "The first mark is 9, not 10."], "“Count the marks. Do not guess the start.”",
               [NL(9, 19, [9, 10, 11]), {"k": "numbertrack", "from": 9, "to": 19, "hide": [9, 10, 11]}])],
    "youdo": [LINE(0, 10, (3, 6, 9)), LINE(10, 20, (12, 15, 18)), LINE(10, 20, (17, 18, 19, 20)), LINE(13, 18, (13, 14, 15, 16), "back"),
              LINE(10, 16, (10, 11, 14, 15, 16), "both"),
              S(["Put a counter on 10 on a floor line.", "Jump it mark by mark to the arrow: 11, 12, 13, 14."], ["Write the numbers under the marks from 10 to the arrow.", "The arrow is on 14."],
                "“Touch every mark from 10.”", [NL(10, 20, [14]), {"k": "rekenrek", "beads": 20, "show": 14}]),
              LINE(7, 17, (7, 17), "both"), LINE(16, 20, (16, 17, 18, 19), "back")],
    "exit": [LINE(8, 13, (9, 10, 12)), LINE(17, 20, (18, 19), "back")],
}
for _sec, _lst in _cards.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _c in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_c)

L["warm4_guides"] = [
    _gd(intro="How many stars?", steps=["Touch each star once.", "Count the top row: 4.", "Count on: 5, 6, 7, 8.", "Write 8."], point="The last number we say tells how many.",
        ell="Frame: “There are 8 stars.”", tier2="Put a counter on each star.", watch="Counting a star twice. Response: “Touch each one once.”",
        tools=[{"k": "objects", "kind": "star", "n": 8}],
        support=S(["Put 8 counters in 2 rows of 4.", "Move each one as you count."], ["Cross off each star as you count it."], "“Touch, then say the number.”",
                  [{"k": "tenframe", "count": 8}])),
    _gd(intro="Find the circle.", steps=["Look at each shape.", "A circle is round with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
        tier2="Hold a real round plate.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"]}],
        support=S(["Feel a round plate, a square block and a triangle.", "Find the one with no corners."], ["Put a dot on every corner. The circle has none."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shape": "circle"}])),
    _gd(intro="5 and 2 more.", steps=["Show 5 fingers.", "Put up 2 more.", "Count all: 7.", "Circle 7."], point="Adding puts the parts together: 5 and 2 make 7.",
        ell="Frame: “5 and 2 make 7.”", tier2="Use 5 red and 2 yellow counters.", watch="Circling 3 (takes away). Response: “More means we add.”",
        tools=[{"k": "tenframe", "count": 7}, {"k": "fingers", "n": 7}],
        support=S(["Put 5 red and 2 yellow counters on a ten frame.", "Count them all: 7."], ["Draw 5 dots and 2 dots.", "Count all the dots: 7."],
                  "“5 and 2 more is 7.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="Count in 10s: 30, 40, 50.", steps=["Say 30, 40, 50.", "Say the next ten: 60.", "Circle 60."], point="Counting in 10s adds a whole ten each time.",
        ell="Choral count with a clap on each ten.", tier2="Lay down bundles of 10 straws.", watch="Circling 51. Response: “Jump a whole ten.”",
        tools=[{"k": "hundred", "multiples": 10, "window": [21, 70]}],
        support=S(["Lay down bundles of 10 straws: 30, 40, 50.", "Add 1 more bundle: 60."], ["Point down the 10s column of a hundred square: 30, 40, 50, 60."],
                  "“Each bundle is 10.”", [{"k": "bundles", "tens": 6, "ones": 0}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Labelling a number line to 20: the problem's line with its "?" marks (the lesson's model: one number per mark, count
# on or back from a known mark) first; number cards laid on a floor line, face down where the boxes are (the concrete
# walk) second; the 20 bead rekenrek (a teen is 10 and some more beads: where on the line it sits) third.
from lessons import set_best, set_support_tools  # noqa: E402
SEG = lambda lo, hi, *q, marks=(): {"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all", "marks": list(marks) + [{"at": x, "show": "?", "answer": x} for x in q]}
NC = lambda lo, hi, *q: {"k": "numcards", "from": lo, "to": hi, "hide": list(q)}
RK = lambda n: {"k": "rekenrek", "beads": 20, "show": n}
MISS = lambda lo, hi, *q: [SEG(lo, hi, *q), NC(lo, hi, *q), RK(max(q))]
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["vertices"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "tenframe", "count": 5, "count2": 2}, {"k": "fingers", "n": 7}, {"k": "partwhole", "whole": "?", "parts": [5, 2], "answer": 7}],
        [{"k": "hundred", "multiples": 10, "window": [21, 70], "hide": [60]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "marks": [30, 40, 50, {"at": 60, "show": "?", "answer": 60}]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 10, "to": 20, "marker": 15, "hide": [16]}, SEG(10, 20, 16, marks=[14, 15]), RK(16)],
        [{"k": "numbertrack", "from": 10, "to": 15, "marker": 13, "hide": [12]}, RK(13), SEG(10, 20, 12, marks=[13])],
        [{"k": "tenframe", "count": 10, "count2": 7, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 7}, {"k": "numeralwrite", "n": 17, "show_amount": True}],
    ],
    "ido": [MISS(10, 20, 16, 17, 18, 19, 20), MISS(10, 20, 10, 11, 12, 13), MISS(8, 16, 8, 9, 10, 14, 15, 16)],
    "wedo": [MISS(10, 20, 13, 17),
             [SEG(10, 20, marks=[13, {"at": 16, "show": "?", "answer": "14 to 20"}]), {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}, {"k": "compare", "a": 16, "b": 13}],
             MISS(5, 12, 6, 10, 11, 12), [SEG(9, 19, 9, 10, 11, 19, marks=[12, 13]), NC(9, 19, 9, 10, 11), RK(19)]],
    "youdo": [[SEG(0, 10, 3, 6, 9), NC(0, 10, 3, 6, 9), {"k": "tenframe", "count": 9}], MISS(10, 20, 12, 15, 18), MISS(10, 20, 17, 18, 19, 20), MISS(13, 18, 13, 14, 15, 16),
              MISS(10, 16, 10, 11, 14, 15, 16), [SEG(10, 20, 14), RK(14), {"k": "tenframe", "count": 14, "frames": 2}], MISS(7, 17, 7, 17), MISS(16, 20, 16, 17, 18, 19)],
    "exit": [MISS(8, 13, 9, 10, 12), MISS(17, 20, 18, 19)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "objects", "kind": "star", "n": 8}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shape": "circle"}),
        ({"k": "tenframe", "count": 5, "count2": 2}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [5, 2]}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [21, 70]}),
    ],
    "prereq": [({"k": "numbertrack", "from": 10, "to": 20, "marker": 15}, SEG(10, 20, 16, marks=[14, 15])), (RK(13), {"k": "numbertrack", "from": 10, "to": 20, "marker": 13}),
               ({"k": "tenframe", "count": 10, "count2": 7, "frames": 2}, {"k": "bundles", "tens": 1, "ones": 7})],
    "ido": [(NC(10, 20, 16, 17, 18, 19, 20), SEG(10, 20, 16, 17, 18, 19, 20)), (NC(10, 20, 10, 11, 12, 13), SEG(10, 20, 10, 11, 12, 13)), (NC(8, 16, 8, 9, 10, 14, 15, 16), SEG(8, 16, 8, 9, 10, 14, 15, 16))],
    "wedo": [(NC(10, 20, 13, 17), SEG(10, 20, 13, 17)), ({"k": "numbertrack", "from": 10, "to": 20, "marker": 13}, SEG(10, 20, marks=[13])), (NC(5, 12, 6, 10, 11, 12), SEG(5, 12, 6, 10, 11, 12)),
             (NC(9, 19, 9, 10, 11), SEG(9, 19, 9, 10, 11, marks=[12, 13]))],
    "youdo": [(NC(0, 10, 3, 6, 9), SEG(0, 10, 3, 6, 9)), (NC(10, 20, 12, 15, 18), SEG(10, 20, 12, 15, 18)), (NC(10, 20, 17, 18, 19, 20), SEG(10, 20, 17, 18, 19, 20)),
              (NC(13, 18, 13, 14, 15, 16), SEG(13, 18, 13, 14, 15, 16)), (NC(10, 16, 10, 11, 14, 15, 16), SEG(10, 16, 10, 11, 14, 15, 16)), (RK(14), SEG(10, 20, marks=[14])),
              (NC(7, 17, 7, 17), SEG(7, 17, 7, 17)), (NC(16, 20, 16, 17, 18, 19), SEG(16, 20, 16, 17, 18, 19))],
    "exit": [(NC(8, 13, 9, 10, 12), SEG(8, 13, 9, 10, 12)), (NC(17, 20, 18, 19), SEG(17, 20, 18, 19))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the circle.', at='middle', correct_when='Points to the circle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 5, 'count2': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[50, 60, 70], answer=60, correct_when='Shows the 60 card: 60', tool={'k': 'hundred', 'multiples': 10, 'window': [21, 70], 'hide': [60]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 61], answer=16, correct_when='Points to or taps 16: 16', tool={'k': 'numbertrack', 'from': 10, 'to': 20, 'marker': 15, 'hide': [16]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[11, 12, 13], answer=12, correct_when='Shows the 12 card: 12', tool={'k': 'numbertrack', 'from': 10, 'to': 15, 'marker': 13, 'hide': [12]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[16, 17, 18], answer=17, correct_when='Shows the 17 card: 17', tool={'k': 'tenframe', 'count': 10, 'count2': 7, 'frames': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the numbers.', frame='16, 17, 18, 19, ___.', correct_when='Says it (or points while the adult says it): 16, 17, 18, 19, 20. The last number is 20.', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 16, 'show': '?', 'answer': 16}, {'at': 17, 'show': '?', 'answer': 17}, {'at': 18, 'show': '?', 'answer': 18}, {'at': 19, 'show': '?', 'answer': 19}, {'at': 20, 'show': '?', 'answer': 20}]}),
        dict(mode='say', prompt='Say the numbers.', frame='13, 12, 11, ___.', correct_when='Says it (or points while the adult says it): 13, 12, 11, 10. The first number is 10.', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 10, 'show': '?', 'answer': 10}, {'at': 11, 'show': '?', 'answer': 11}, {'at': 12, 'show': '?', 'answer': 12}, {'at': 13, 'show': '?', 'answer': 13}]}),
        dict(mode='say', prompt='Say the numbers.', frame='8, 9, 10 · 14, 15, ___', correct_when='Says it (or points while the adult says it): 8, 9, 10 · 14, 15, 16', tool={'k': 'numberline', 'from': 8, 'to': 16, 'step': 1, 'labels': 'all', 'marks': [{'at': 8, 'show': '?', 'answer': 8}, {'at': 9, 'show': '?', 'answer': 9}, {'at': 10, 'show': '?', 'answer': 10}, {'at': 14, 'show': '?', 'answer': 14}, {'at': 15, 'show': '?', 'answer': 15}, {'at': 16, 'show': '?', 'answer': 16}]}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='13, ___', correct_when='Says it (or points while the adult says it): 13, 17', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 13, 'show': '?', 'answer': 13}, {'at': 17, 'show': '?', 'answer': 17}]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16 (any number from 14 to 20 is after 13)', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [13, {'at': 16, 'show': '?', 'answer': '14 to 20'}]}),
        dict(mode='say', prompt='Say the numbers.', frame='6 · 10, 11, ___', correct_when='Says it (or points while the adult says it): 6 · 10, 11, 12', tool={'k': 'numberline', 'from': 5, 'to': 12, 'step': 1, 'labels': 'all', 'marks': [{'at': 6, 'show': '?', 'answer': 6}, {'at': 10, 'show': '?', 'answer': 10}, {'at': 11, 'show': '?', 'answer': 11}, {'at': 12, 'show': '?', 'answer': 12}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Count back from 12: 11, 10, 9. The start is 9. The end is 19.', tool={'k': 'numberline', 'from': 9, 'to': 19, 'step': 1, 'labels': 'all', 'marks': [12, 13, {'at': 9, 'show': '?', 'answer': 9}, {'at': 10, 'show': '?', 'answer': 10}, {'at': 11, 'show': '?', 'answer': 11}, {'at': 19, 'show': '?', 'answer': 19}]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='3, 6, ___', correct_when='Says it (or points while the adult says it): 3, 6, 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'marks': [{'at': 3, 'show': '?', 'answer': 3}, {'at': 6, 'show': '?', 'answer': 6}, {'at': 9, 'show': '?', 'answer': 9}]}),
        dict(mode='say', prompt='Say the numbers.', frame='12, 15, ___', correct_when='Says it (or points while the adult says it): 12, 15, 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 12, 'show': '?', 'answer': 12}, {'at': 15, 'show': '?', 'answer': 15}, {'at': 18, 'show': '?', 'answer': 18}]}),
        dict(mode='say', prompt='Say the numbers.', frame='17, 18, 19, ___', correct_when='Says it (or points while the adult says it): 17, 18, 19, 20', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 17, 'show': '?', 'answer': 17}, {'at': 18, 'show': '?', 'answer': 18}, {'at': 19, 'show': '?', 'answer': 19}, {'at': 20, 'show': '?', 'answer': 20}]}),
        dict(mode='say', prompt='Say the numbers.', frame='16, 15, 14, ___', correct_when='Says it (or points while the adult says it): 16, 15, 14, 13', tool={'k': 'numberline', 'from': 13, 'to': 18, 'step': 1, 'labels': 'all', 'marks': [{'at': 13, 'show': '?', 'answer': 13}, {'at': 14, 'show': '?', 'answer': 14}, {'at': 15, 'show': '?', 'answer': 15}, {'at': 16, 'show': '?', 'answer': 16}]}),
        dict(mode='say', prompt='Say the numbers.', frame='10, 11 · 14, 15, ___', correct_when='Says it (or points while the adult says it): 10, 11 · 14, 15, 16', tool={'k': 'numberline', 'from': 10, 'to': 16, 'step': 1, 'labels': 'all', 'marks': [{'at': 10, 'show': '?', 'answer': 10}, {'at': 11, 'show': '?', 'answer': 11}, {'at': 14, 'show': '?', 'answer': 14}, {'at': 15, 'show': '?', 'answer': 15}, {'at': 16, 'show': '?', 'answer': 16}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[13, 14, 15], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 14, 'show': '?', 'answer': 14}]}),
        dict(mode='say', prompt='Say the answer.', frame='The start is ___.', correct_when='Says it (or points while the adult says it): The start is 7. The end is 17.', tool={'k': 'numberline', 'from': 7, 'to': 17, 'step': 1, 'labels': 'all', 'marks': [{'at': 7, 'show': '?', 'answer': 7}, {'at': 17, 'show': '?', 'answer': 17}]}),
        dict(mode='say', prompt='Say the numbers.', frame='19, 18, 17, ___', correct_when='Says it (or points while the adult says it): 19, 18, 17, 16', tool={'k': 'numberline', 'from': 16, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 16, 'show': '?', 'answer': 16}, {'at': 17, 'show': '?', 'answer': 17}, {'at': 18, 'show': '?', 'answer': 18}, {'at': 19, 'show': '?', 'answer': 19}]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='9, 10, ___', correct_when='Says it (or points while the adult says it): 9, 10, 12', tool={'k': 'numberline', 'from': 8, 'to': 13, 'step': 1, 'labels': 'all', 'marks': [{'at': 9, 'show': '?', 'answer': 9}, {'at': 10, 'show': '?', 'answer': 10}, {'at': 12, 'show': '?', 'answer': 12}]}),
        dict(mode='say', prompt='Say the numbers.', frame='18, ___', correct_when='Says it (or points while the adult says it): 18, 19', tool={'k': 'numberline', 'from': 17, 'to': 20, 'step': 1, 'labels': 'all', 'marks': [{'at': 18, 'show': '?', 'answer': 18}, {'at': 19, 'show': '?', 'answer': 19}]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def done_line(a, b, filled, miss, W=W, fs=28):
    """a 1s number line a..b: the `filled` boxes already have their number written in (blue, partly worked), `miss` boxes are empty."""
    s = nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in filled and v not in miss], boxes=tuple(filled) + tuple(miss), W=W, fs=fs)
    lx = 34 + max(0, len(str(b)) - 3) * fs * 0.28
    X = lambda v: lx + (v - a) / (b - a) * (W - 2 * lx)
    t = ''.join(f'<text x="{X(v):.1f}" y="69" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="#1F5FA8" text-anchor="middle">{v}</text>'
                for v in filled)
    return s[:s.rindex('</svg>')] + t + '</svg>'


# decision 7: a partly worked We Do 1 (the I Do 1 type: start given, count on): 14 and 15 are already written; students finish 16, 17, 18
add_problem(L, "wedo", dict(prompt="Complete the number line.", svg=done_line(8, 18, (14, 15), (16, 17, 18)), work=fr("The last number is {B}."),
                            a="16, 17, 18. The last number is 18.", notes="Partly worked: 14 and 15 are written in blue. Students count on to the end: 16, 17, 18."),
            dict(intro="In this problem we finish the last step.", point="The first number is 8. 14 and 15 are done. Count on 1 each mark: 16, 17, 18.",
                 steps=["Read 8 to 15. 14 and 15 are done.", "Finger on the next mark: 16.", "Count on: 17, 18.", "Say: “The last number is 18.”"],
                 say="“14, 15 are done. Finger on the next mark. What comes next?”", student="“The last number is 18.”",
                 ell="Frame: “The last number is ___.”", tier2="Put a counter on each mark as you count.",
                 watch="Writing 16 in the gap between marks. Response: “On the mark, not the gap.”",
                 stuck="Reteach the prerequisite: count on in 1s from a number. Walk a floor number track from 13 and say each number.",
                 tools=[NL(8, 18, [16, 17, 18])]),
            LINE(8, 18, (16, 17, 18)), best=MISS(8, 18, 16, 17, 18), tools=(NC(8, 18, 16, 17, 18), SEG(8, 18, 16, 17, 18)),
            nopencil=dict(mode='say', prompt='Say the numbers.', frame='15, ___, ___, ___', correct_when='Says it (or points while the adult says it): 16, 17, 18',
                          tool=SEG(8, 18, 16, 17, 18)), at=0)
# decision 7: the first 3 You Do problems are already 3 ★ "Complete the number line." (count on in 1s)
_ON = "Reteach the prerequisite: count on in 1s from a number. Walk a floor number track and say each number."
_BK = "Reteach the prerequisite: count back in 1s. Chant 20 back to 10 along a big number line, finger on each mark."
_MK = "Reteach the prerequisite: 1 number for each mark. Put a counter on each mark of a 0 to 10 line and count."
fill_teacher(L, {
    "prereq": [(None, _ON), (None, None), (None, "Reteach the prerequisite: teen numbers. Show 1 full ten frame and 7 counters: 17.")],
    "ido": [(None, _MK), (None, _BK), (None, _BK)],
    "wedo": [(None, None), (None, _ON), (None, "Reteach the prerequisite: after means to the right. Stand on 13 on a floor line and step forward."), (None, _ON), (None, _BK)],
    "youdo": [(None, _MK), (None, _ON), (None, _ON), (None, _BK), (None, _BK), (None, _MK), (None, _BK), (None, _BK)],
    "exit": [("“Read it yourself. Touch each mark.”", _ON), ("“Read it yourself. Count back from 20.”", _BK)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Complete the number line" problems
