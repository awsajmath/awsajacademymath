"""Kindergarten · The number line to 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 6 teaching slides, worksheet, answers, true or false,
TA pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a number track next to a
number line, big lines in 1s and 10s that start at different numbers, write-in boxes under the marks and arrows."""
import svg
from lessons import SBOX, choices, yes_no, _gd
from defs.k_number_bonds_to_10 import wshapes, wtowers
from defs._k_w09 import tfn, trk
from defs._g2_numberline import nl
from defs._w07_k import objs, two_groups, fr, frs, pick, _w


def ones(a, b, miss, W=560, fs=26):
    """a 1s number line a..b; numbers in `miss` get an empty box."""
    return nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in miss], boxes=miss, W=W, fs=fs)


STEM3 = ("The first number is {S}.", "The last number is {S}.", "It goes up in {S}.")

L = dict(
    id="K_The_number_line_to_50", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "rod", "counters"],
    grade="Kindergarten",
    title="The number line to 50",
    ican="I can find numbers on a number line to 50.",
    ccss="K.CC.A.2, 1.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 3 · Step 6",
    warm_domains=["Count", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'How many cars?<div class="vis">{objs("car", 6, s=42)}</div><p class="big">{SBOX}</p>', a="6", slide="How many cars?"),
             high=dict(q=f'How many cookies?<div class="vis">{objs("cookie", 14, s=38)}</div><p class="big">{SBOX}</p>', a="14", slide="How many cookies?")),
        dict(low=dict(q=f'Which box has <b>more</b> pears? Circle it.<div class="vis">{two_groups("pear", 9, 6, s=32)}</div>', a="the 1st box (9 pears)", slide="Which box has more pears? Circle it."),
             high=dict(q=f'Which number is the <b>greatest</b>? Circle it.{choices([18, 12, 15])}', a="18", slide="Which number is the greatest? Circle it: 18, 12 or 15.")),
        dict(low=dict(q=f'Put an X on the <b>circle</b>.<div class="vis">{wshapes("tri", "square", "circle")}</div>', a="the circle (3rd shape)", slide="Put an X on the circle."),
             high=dict(q=f'How many <b>squares</b>?<div class="vis">{wshapes("square", "rect", "square_s", "circle")}</div><p class="big">{SBOX}</p>', a="2", slide="How many squares?")),
        dict(low=dict(q=f'Which tower is <b>shorter</b>? Circle it.<div class="vis">{wtowers(8, 5)}</div>', a="the 2nd tower", slide="Which tower is shorter? Circle it."),
             high=dict(q=f'Which tower is the <b>tallest</b>? Circle it.<div class="vis">{wtowers(5, 9, 7)}</div>', a="the middle tower", slide="Which tower is the tallest? Circle it.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([36, 37, 38, None], cell=50, h=48, fs=24)}</div>', a="39", slide="Count on: 36, 37, 38, ___"),
        dict(q=f'Count in 10s.<div class="vis">{trk([0, 10, 20, None], cell=50, h=48, fs=24)}</div>', a="30", slide="Count in 10s: 0, 10, 20, ___"),
        dict(q=f'<b>1 more</b> than 27 is<p class="big">{SBOX}</p>', a="28", slide="1 more than 27 is ___"),
    ],
    intro=dict(
        vocab=[("number line", "numbers in order on a line"), ("first number", "where the line starts"), ("last number", "where the line ends")],
        svg=nl(0, 50, 50, labels=[0, 10, 20, 30, 40, 50], major=10, W=760, fs=26),
        rule="Numbers go on the marks, not between them. Read the first and last numbers. Check: does it go up in 1s or 10s?",
        stem="The first number is ___. The last number is ___. It goes up in ___.",
    ),
    ido=[
        dict(prompt="A number track and a number line. What is the same? What is different?",
             svg=svg.stack(trk([0, 10, 20, 30, 40, 50], cell=76, h=52, fs=25), nl(0, 50, 5, labels="all", W=470, fs=25), gap=18),
             work=fr("On a number line, numbers go " + pick("on the marks", "in boxes") + "."), a="Both go from 0 to 50 in 10s. On a number line, numbers go on the marks.",
             notes="ASK: 'What is the same?' (0 to 50, in 10s). 'What is different?' SAY: 'On a track the numbers are in boxes. On a line they sit ON the marks.' Point to each mark."),
        dict(prompt="Complete the number line.", svg=ones(30, 40, (33, 36, 38)), work=frs(*STEM3), a="33, 36, 38. First 30, last 40, goes up in 1s.",
             notes="SAY: 'The first number is 30. The last is 40. Each jump is 1.' Count on from 32: '33.' From 35: '36.' From 37: '38.'"),
        dict(prompt="Complete the number line.", svg=nl(10, 50, 4, labels=[10, 20, 50], boxes=(30, 40), W=560, fs=26), work=frs(*STEM3),
             a="30, 40. First 10, last 50, goes up in 10s.",
             notes="THINK ALOUD: 'This line starts at 10, not 0. The next mark is 20: each jump is 10.' Count in 10s: 30, 40, 50."),
    ],
    wedo=[
        dict(prompt="Circle all the numbers that are <b>less than</b> 23.", svg=_w(nl(20, 30, 10, labels="all", W=600, fs=26)), a="20, 21, 22",
             notes="ASK: 'Where is 23? Less than 23 is to the left.' Partners circle 20, 21, 22. 'Is 23 less than 23?' (no, it is equal)."),
        dict(prompt="Circle all the numbers that are <b>greater than</b> 45.", svg=_w(nl(40, 50, 10, labels="all", W=600, fs=26)), a="46, 47, 48, 49, 50",
             notes="ASK: 'Greater than 45 is to the right of 45.' Partners circle 46 to 50. Remind: do not circle 45."),
        dict(prompt="Omar draws an arrow on the number line. What is Omar's number?", svg=nl(30, 40, 10, labels=[30, 40], arrows=[(37, None)], W=600, fs=26),
             a="37",
             notes="ASK: 'First number? Last number? Each jump?' Count on from 30, touching each mark: 31, 32 ... 37."),
        dict(prompt="Sam says: “The arrows point to the same number.” Mo says: “They point to different numbers.” Who is right?",
             svg=svg.stack(nl(28, 34, 6, labels="all", arrows=[(30, "")], W=470, fs=24), nl(0, 50, 5, labels="all", arrows=[(30, "")], W=470, fs=24),
                           nl(20, 50, 3, labels="all", arrows=[(30, "")], W=470, fs=24), gap=12),
             work=fr("Who is right? " + pick("Sam", "Mo")), a="Sam. All three arrows point to 30.",
             notes="ASK for each line: 'First number? Each jump?' Read each arrow: 30, 30, 30. The lines are different, the number is the same."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the number line.", svg=ones(20, 30, (21, 24, 28)), a="21, 24, 28"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(40, 50, (41, 44, 48)), a="41, 44, 48"),
        dict(stars=1, prompt="Complete the number line.", svg=ones(10, 20, (11, 14, 18)), a="11, 14, 18"),
        dict(stars=2, prompt="Complete the number line.", svg=nl(25, 32, 7, labels=[28, 29, 30], boxes=(25, 26, 27, 31, 32), W=560, fs=26), a="25, 26, 27 · 31, 32"),
        dict(stars=2, prompt="What number is at the arrow?", svg=nl(20, 30, 10, labels=[20, 30], arrows=[(26, None)], W=560, fs=26), a="26"),
        dict(stars=2, prompt="Write the numbers at the arrows.", svg=nl(0, 50, 5, labels=[0, 50], arrows=[(10, None), (40, None)], W=560, fs=26), a="10, 40"),
        dict(stars=3, prompt="Noor's number is 43. Amir's number is 46. Salma's number is greater than 43. It is less than 46. What can Salma's number be?",
             svg=nl(40, 50, 10, labels=[40, 50], arrows=[(43, "Noor"), (46, "Amir")], W=600, fs=26), work=fr("Salma's number can be {B}."), a="44 or 45"),
        dict(stars=3, prompt="Tiny says: “This line goes up in 1s.” Is Tiny right?", svg=nl(0, 50, 5, labels=[0, 10, 50], W=560, fs=26),
             work=yes_no() + fr("It goes up in {S}."), a="No. 10 is on the next mark, so it goes up in 10s."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number line: 30, 31, ___, ___, ___, 35.", svg=nl(30, 35, 5, labels=[30, 31, 35], boxes=(32, 33, 34), W=560, fs=26),
             work="", a="32, 33, 34"),
        dict(wide=True, prompt="A number line goes 0, 10, ___, ___, 40, 50. Fill the gaps. What does it go up in?",
             svg=nl(0, 50, 5, labels=[0, 10, 40, 50], boxes=(20, 30), W=560, fs=26), work=fr("It goes up in {S}."), a="20, 30. It goes up in 10s."),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 6 · The number line to 50"
L["guide_url"] = "https://drive.google.com/file/d/1wxeU1dUJzNvR9qtUqlYNGkvEPFrzmJ01/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>On a number line each number sits on a mark; lines can start and end at different numbers and go up in 1s or 10s: “The first number is ___. The last number is ___. It goes up in ___.”</p>
<div class="dnm"><b>Do not miss:</b> numbers go on the marks, not between. Read the step: 1s or 10s. Not every line starts at 0.</div>
<h4>Key model</h4><p>A big 0 to 50 number line with tall marks at the tens; count on along the marks.</p>
<h4>Avoid</h4><p>Treating the line like a track (numbers in boxes). Only ever showing lines that start at 0 and go up in 1s.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: count, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on: 36, 37, 38, 39.</li><li>Count in 10s: 0, 10, 20, 30.</li><li>1 more than 27 is 28.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count on from a number or count in 10s to 50, they cannot label a line. Run the instructional assistant pre-teach: order 11 to 19 cards and place them ON the marks of a 10 to 20 line.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number line</b> = numbers in order on a line</li><li><b>first number</b> = where the line starts</li><li><b>last number</b> = where the line ends</li></ul>
<h4>Teacher words</h4><ul><li>“Where does the line start? Where does it end?”</li><li>“How much is each jump: 1s or 10s?”</li><li>“Do the numbers go on the marks or between them?”</li></ul>
<h4>Routine</h4><p>Find the start, find the step, count on, write on the mark.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Compare a track and a line.</li><li>Read the first and last numbers.</li><li>Find the step: 1s or 10s.</li><li>Count on along the marks; write each number on its mark.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 11 after 10 on a 10s line:</b> “Look at the next number. Each jump is 10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the first number, last number and step. B counts on to the arrow or box. Swap.</p>
<h4>Watch for</h4><ul><li><b>Circles 23 as less than 23:</b> “Is 23 less than itself?”</li><li><b>Says the arrows differ:</b> “Read each line. Which number is each arrow on?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 50 number line on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: label lines in 1s and in 10s on the marks. Leave Salma's number and Tiny (★★★) until labeling is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>32, 33, 34: labels a 1s line on the marks.</li><li>20, 30 and 10s: reads a 10s step.</li></ul>
<h4>Show call</h4><p>Show a 20 to 30 line with an arrow on the middle mark. “What number is it? How do you know?” (25: count on from 20.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The first number is ___.” “The last number is ___.” “It goes up in ___.” “The number goes on the mark.”</p><h4>Support</h4><p>A 0 to 50 number line and number cards on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: touch and count each car or cookie once, in rows; match the pears one to one, and find the numbers on a number track to compare; trace each shape with a finger; build the towers with real cubes.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on past 30.", say="“Count on from 36.”", ell="Choral count with a finger on each box.", tier2="Use a 1 to 50 grid; move a counter.",
        watch="Writing 310 or 40. Response: “After 38 comes 39. Then a new ten.”"),
    _gd(point="Count in 10s from 0.", say="“0, 10, 20 ... what comes next?”", ell="Clap on each ten.", tier2="Lay a ten rod down for each count.",
        watch="Writing 21. Response: “We count in 10s: 20, then 30.”", stuck="Gate: if counting in 10s breaks, run the instructional assistant pre-teach first."),
    _gd(point="1 more is the next number.", say="“1 more than 27?”", ell="Frame: “1 more than 27 is 28.”", tier2="Step one box on the grid.",
        watch="Writing 26. Response: “More means the next number, not the one before.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Numbers sit on the marks; read the start, the end and the step.", ell="Pre-teach 3 words: number line, first number, last number. Point to each on a big line.",
                       student="“The first number is ___. The last number is ___. It goes up in ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: hop along a floor number line, one hop per mark, then in 10s.")
for p, g in zip(L["ido"], [
    _gd(point="Track or line: numbers in boxes, or on marks.", say="“On a line the numbers sit on the marks.”", student="“On a number line, numbers go on the marks.”",
        ell="Point to a box, then to a mark; say each word.", tier2="Put a counter in a box on the track, then on a mark on the line.", watch="Writing numbers between the marks. Response: “The number sits ON the mark.”"),
    _gd(point="Label a 1s line that starts at 30.", say="“First 30, last 40, each jump is 1.”", student="“It goes up in 1s.”", ell="Read the three stems together.",
        tier2="Touch every mark and say its number.", watch="Writing 34 at 33. Response: “Count on from 32: next mark is 33.”"),
    _gd(point="A line can go up in 10s and start at 10.", say="“The next mark is 20: each jump is 10.”", student="“It goes up in 10s.”", ell="Teach “jump” with a hop.",
        tier2="Lay a ten rod for each jump.", watch="Writing 21, 22. Response: “Look at 10 and 20. How big is each jump?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Less than is to the left on the line.", say="“Less than 23 is to the left.”", student="“20, 21 and 22 are less than 23.”", ell="Teach left and right with hands.",
        tier2="Cover 23 and everything to its right.", watch="Circling 23 too. Response: “Is 23 less than 23?”"),
    _gd(point="Greater than is to the right on the line.", say="“Greater than 45 is to the right.”", student="“46 is greater than 45.”", ell="Point right for greater.",
        tier2="Cover 45 and everything to its left.", watch="Circling 40 to 44. Response: “Greater means further along.”"),
    _gd(point="Read an arrow by counting on from the start.", say="“Start at 30. Count on.”", student="“Omar's number is 37.”", ell="Frame: “The arrow is at ___.”",
        tier2="Put a finger on 30 and touch each mark.", watch="Writing 36 or 38. Response: “Touch every mark from 30.”"),
    _gd(point="Different lines, same number: read the step.", say="“First number? Each jump?”", student="“All the arrows point to 30.”", ell="Frame: “Sam is right because ___.”",
        tier2="Read one line at a time; cover the others.", watch="Choosing Mo (the arrows look different). Response: “Read the number under each arrow.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Label a 1s line from 20.", ell="Say each number as you touch its mark.", tier2="Put a counter on each mark.",
        steps="1. Start at 20. 2. Touch each mark and count. 3. Write 21, 24, 28 in the boxes.", tell="“Touch every mark.”", watch="Writing 22 at 21. Response: “Start at 20. Next mark?”"),
    _gd(point="Label a 1s line from 40.", ell="Read “forty-one” together.", tier2="Count on along a bead string from 40.",
        steps="1. Start at 40. 2. Count on to each box. 3. Write 41, 44, 48.", tell="“Check: 50 comes at the end.”", watch="Writing 14 for 41. Response: “Forty-one: 4 then 1.”"),
    _gd(point="Label a 1s line from 10.", ell="Stretch the teen words.", tier2="Cover the boxes you are not doing.",
        steps="1. Start at 10. 2. Count on: 11. 3. Keep going to 14, then 18.", tell="“What do you notice? The ones are the same as before.”", watch="Writing 41 for 14. Response: “Fourteen: 1 then 4.”"),
    _gd(point="★★ Count out both ways from the middle.", ell="Frame: “Before 28 is 27.”", tier2="Fill the right side first, then the left.",
        steps="1. Find 28, 29, 30. 2. Count back: 27, 26, 25. 3. Count on: 31, 32.", tell="“Start from the numbers you know.”", watch="Writing 24 in the first box. Response: “Count back one mark at a time from 28.”"),
    _gd(point="★★ Read an arrow from the start.", ell="Frame: “The arrow is at 26.”", tier2="Number every mark in pencil first.",
        steps="1. Start at 20. 2. Count each mark to the arrow. 3. Write 26.", tell="“Count the marks, not the gaps.”", watch="Writing 25 or 27. Response: “Touch each mark from 20.”"),
    _gd(point="★★ Read arrows on a 10s line.", ell="Choral count in 10s.", tier2="Lay ten rods along the line.",
        steps="1. Each jump is 10. 2. First arrow: 10. 3. Count on: 20, 30, 40. 4. Write 40.", tell="“Each mark is 10 more.”", watch="Writing 1 and 4. Response: “Count in 10s, not 1s.”"),
    _gd(point="★★★ A number between two numbers.", ell="Frame: “Salma's number can be 44.”", tier2="Put counters on 43 and 46; look between.",
        steps="1. Noor is 43. 2. Amir is 46. 3. Between them: 44, 45. 4. Write one.", tell="“Greater than 43 and less than 46.”",
        watch="Writing 43 or 46. Response: “Is it more than 43? Less than 46?”", reveals="Uses the line to compare. Skip if overloaded."),
    _gd(point="★★★ Read the step from the labels.", ell="Frame: “No. It goes up in 10s.”", tier2="Forced choice: “1s or 10s?”",
        steps="1. First number: 0. 2. Next mark: 10. 3. Each jump is 10. 4. Circle No.", tell="“Look at the first two numbers.”",
        watch="Agreeing with Tiny. Response: “If it went up in 1s, what would the next mark be?”", reveals="Reads the step, not a pattern. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Label a 1s line on the marks.", reveals="32, 33, 34.", ell="Read the numbers aloud.",
        tier2="Read aloud; let them touch the marks.", watch="Skipping a mark. Note it; do not correct during the exit ticket."),
    _gd(point="Read a 10s step.", reveals="20, 30 and 10s. Students who write 11, 12 assume every line goes up in 1s.", ell="Read “goes up in” aloud.",
        tier2="Read aloud; point to 0 and 10.", watch="Writing 1s. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, test formats, K cap 4) ----------
from defs._yb22 import add_intros, add_tools, big_boxes, warm_text, warm_guide

L["student_intro"] = "In this lesson we will find numbers on a number line to 50."
L["warm4"] = [
    dict(q=f'How many cars?<div class="vis">{objs("car", 8, per=4, s=40)}</div><p class="big">{SBOX}</p>', a="8", slide="How many cars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the triangle (3rd shape)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
    dict(q=f'Count in 10s. What comes next?{choices([31, 40])}', a="40", slide="10, 20, 30, ___ : 31 or 40?", strand="Count in 10s", when="last week", calc=False),
    dict(q=f'Circle the <b>taller</b> tower.<div class="vis">{wtowers(3, 6)}</div>', a="the 2nd tower", slide="Circle the taller tower.", strand="Length", when="last month", calc=False),
]
L["warm4"][2]["q"] = f'10, 20, 30, ? Circle.{choices([31, 40])}'
warm_text(L, "count objects (fluency), shape (last term), count in 10s (last week), height (last month)")
L["warm_guide"] = warm_guide("Touch and count each car once; trace each shape; count in 10s on the hundred square; stand cubes side by side.")
L["prereq"][0].update(q=f'36, 37, 38, ? Circle.{choices([39, 40])}', slide="36, 37, 38, ___ : 39 or 40?")
L["prereq"][1].update(q=f'0, 10, 20, ? Circle.{choices([21, 30])}', slide="0, 10, 20, ___ : 21 or 30?")
L["prereq"][2].update(q=f'1 more than 27? Circle.{choices([26, 28])}', slide="1 more than 27: 26 or 28?")
add_intros(L,
    prereq=["In this problem we count on from 36.", "In this problem we count in 10s.", "In this problem we find 1 more than 27."],
    ido=["In this problem we compare a number track and a number line.", "In this problem we fill a number line in 1s.", "In this problem we fill a number line in 10s."],
    wedo=["In this problem we circle all the numbers less than 23.", "In this problem we circle all the numbers greater than 45.",
          "In this problem we find Omar's number.", "In this problem we check who is right: Sam or Mo."],
    youdo=["In this problem we fill a number line from 20 to 30.", "In this problem we fill a number line from 40 to 50.",
           "In this problem we fill a number line from 10 to 20.", "In this problem we fill a number line from 25 to 32.",
           "In this problem we find the number at the arrow.", "In this problem we write the numbers at the arrows.",
           "In this problem we find Salma's number.", "In this problem we check Tiny's idea."],
    exit=["In this problem we fill a number line from 30 to 35.", "In this problem we fill a number line in 10s."])
def NL(a, b, step=1, marks=(), labels="all"):
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": labels, "marks": list(marks)}
add_tools(L, "prereq", [[NL(34, 40, marks=[39])], [NL(0, 50, 10, marks=[30])], [NL(25, 30, marks=[28])]])
add_tools(L, "ido", [[NL(0, 50, 10), {"k": "numbertrack", "from": 0, "to": 50}], [NL(30, 40, marks=[33, 36, 38])], [NL(10, 50, 10, marks=[30, 40])]])
add_tools(L, "wedo", [[NL(20, 30, marks=[23])], [NL(40, 50, marks=[45])], [NL(30, 40, marks=[37], labels="ends")], [NL(0, 50, 10, marks=[30])]])
add_tools(L, "youdo", [[NL(20, 30, marks=[21, 24, 28])], [NL(40, 50, marks=[41, 44, 48])], [NL(10, 20, marks=[11, 14, 18])], [NL(25, 32)],
                       [NL(20, 30, marks=[26], labels="ends")], [NL(0, 50, 10, marks=[10, 40])], [NL(40, 50, marks=[43, 46])], [NL(0, 50, 10)]])
add_tools(L, "exit", [[NL(30, 35, marks=[32, 33, 34])], [NL(0, 50, 10, marks=[20, 30])]])
# K cap 4 pages: the 10s line is practised in You Do 6; the 3-lines puzzle stays as a slide discussion
L["ido"].pop(2)
L["wedo"].pop(3)
big_boxes(L)
L["ido"][0].update(prompt="A number track and a number line. On a number line, where do the numbers go? Circle.",
                   work=choices(["on the marks", "in boxes"]))
L["wedo"][0]["wide"] = True
L["wedo"][1]["wide"] = True

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def NLQ(a, b, step, miss):
    """a number line a..b with the missing numbers as tap-to-show "?" boxes (their labels hidden)."""
    return {"k": "numberline", "from": a, "to": b, "step": step, "labels": [v for v in range(a, b + 1, step) if v not in miss],
            "marks": [{"at": v, "show": "?"} for v in miss]}


def FILL(a, b, miss, say):
    """fill a 1s line: count on along the marks."""
    return S(["Lay number cards " + str(a) + " to " + str(b) + " on a floor number line, 1 on each mark.", "Hop along: 1 hop for each mark. Say each number.",
              "Put the missing cards " + ", ".join(map(str, miss)) + " on their marks."],
             ["Draw the line with " + str(b - a + 1) + " marks.", "Start at " + str(a) + ". Write a number under every mark."],
             say, [NLQ(a, b, 1, miss), {"k": "hundred", "end": 100, "window": [(a // 10) * 10 + 1, (a // 10) * 10 + 20], "shade": list(miss)}])


add_support(L, {
    "prereq": [
        S(["Show 3 tens and 6 ones with rods and cubes: 36.", "Add 1 cube at a time: 37, 38, 39."], ["Draw the track 36, 37, 38, ___.", "Hop on 1 box: 39."], "“1 more than 38 is 39, not 40.”",
          [NLQ(34, 40, 1, [39]), {"k": "bundles", "tens": 3, "ones": 9}]),
        S(["Lay ten rods down 1 at a time: 10, 20, 30.", "3 rods is 30."], ["Draw jumps of 10 on a line from 0.", "Write 10, 20, 30 under them."], "“Count in 10s: 1 more ten each time.”",
          [NLQ(0, 50, 10, [30]), {"k": "bundles", "tens": 3, "ones": 0}]),
        S(["Build 27 with 2 rods and 7 cubes.", "Add 1 cube: 28."], ["Draw the track 26, 27, ___.", "Hop on 1 from 27: 28."], "“1 more is the next number: 28.”", [NLQ(25, 30, 1, [28])]),
    ],
    "ido": [
        S(["Put number cards in the boxes of a floor track.", "Now put the same cards on the marks of a floor line."], ["Draw a track with 10 in a box.", "Draw a line with 10 under a mark."],
          "“On a number line the number sits on the mark.”", [{"k": "numbertrack", "from": 0, "to": 10}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all"}]),
        FILL(30, 40, [33, 36, 38], "“First 30, last 40, it goes up in 1s.”"),
    ],
    "wedo": [
        S(["Stand on 23 on a floor line.", "Step left: 22, 21, 20. These are less than 23."], ["Draw the line 20 to 30.", "Ring 23. Color the marks to its left."], "“Less than 23 is to the left. 23 is not less than 23.”",
          [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": "all", "marks": [23], "jumps": [[23, 22, ""], [22, 21, ""], [21, 20, ""]]}]),
        S(["Stand on 45 on a floor line.", "Step right: 46, 47, 48, 49, 50. These are greater than 45."], ["Draw the line 40 to 50.", "Ring 45. Color the marks to its right."],
          "“Greater than 45 is to the right. Do not circle 45.”", [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [45], "jumps": [[45 + i, 46 + i, ""] for i in range(5)]}]),
        S(["Put a counter on 30 on a floor line.", "Hop 1 mark at a time and count: 31 to 37.", "Stop at the arrow: 37."], ["Draw the line 30 to 40.", "Write a number under each mark from 30 to the arrow."],
          "“Start at 30. Count every mark: the arrow is on 37.”", [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 40], "marks": [{"at": 37, "show": "?"}]}]),
    ],
    "youdo": [
        FILL(20, 30, [21, 24, 28], "“Start at 20. Touch every mark: 21, 24, 28.”"),
        FILL(40, 50, [41, 44, 48], "“Start at 40. Count on to each box.”"),
        FILL(10, 20, [11, 14, 18], "“Start at 10. 11, 14, 18: the ones are the same as before.”"),
        S(["Put cards 28, 29, 30 on a floor line.", "Step back: 27, 26, 25. Step on: 31, 32."], ["Draw the line 25 to 32.", "Write the numbers from 28 back, then from 30 on."],
          "“Start from the numbers you know. Count back, then count on.”", [NLQ(25, 32, 1, [25, 26, 27, 31, 32])]),
        S(["Put a counter on 20 on a floor line.", "Hop 1 mark at a time: 21 to 26."], ["Draw the line 20 to 30.", "Write a number under each mark up to the arrow: 26."],
          "“Count the marks from 20, not the gaps: 26.”", [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 30], "marks": [{"at": 26, "show": "?"}]}]),
        S(["Lay ten rods along a 0 to 50 line, 1 for each jump.", "Count in tens to each arrow: 10, then 40."], ["Draw jumps of 10 from 0.", "Write 10, 20, 30, 40 under the marks."],
          "“Each mark is 10 more: 10 and 40.”", [NLQ(0, 50, 10, [10, 40]), {"k": "bundles", "tens": 4, "ones": 0}]),
        S(["Put counters on 43 and 46 on a floor line.", "Stand on the marks between them: 44, 45."], ["Draw the line 40 to 50.", "Ring 43 and 46. Color the marks between."],
          "“Greater than 43 and less than 46: 44 or 45.”", [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": "all", "marks": [43, 46]}]),
        S(["Lay ten rods along a 0 to 50 line.", "Each rod reaches the next mark: 10 each time."], ["Write 0 and 10 on the first 2 marks.", "Keep going in 10s: 20, 30, 40, 50."],
          "“0, then 10 on the next mark: it goes up in 10s, not 1s.”", [NLQ(0, 50, 10, [20, 30, 40]), {"k": "bundles", "tens": 5, "ones": 0}]),
    ],
    "exit": [
        FILL(30, 35, [32, 33, 34], "“30, 31, then 32, 33, 34, 35.”"),
        S(["Lay ten rods along a 0 to 50 line.", "Count in tens: 10, 20, 30, 40, 50."], ["Draw jumps of 10 from 0.", "Write 20 and 30 in the gaps."], "“Each jump is 10: it goes up in 10s.”",
          [NLQ(0, 50, 10, [20, 30]), {"k": "bundles", "tens": 3, "ones": 0}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count cars.", steps=["Touch each car.", "Say one number for each car.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 cars.”", tier2="Put a counter on each car.",
        watch="Counting a car twice. Response: “Touch each car once.”", tools=[{"k": "objects", "kind": "car", "n": 8}],
        support=S(["Put 8 toy cars in 2 rows of 4.", "Move each one as you count: 1 to 8."], ["Draw 8 dots.", "Tick each dot as you count."], "“The last number tells how many: 8.”",
                  [{"k": "objects", "kind": "car", "n": 8}, {"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the sides: 3 is a triangle.", "Circle it."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"], "hideNames": True}],
        support=S(["Hold a square, a circle and a triangle tile.", "Put a counter on each side. Find the one with 3."], ["Draw the 3 shapes.", "Number the sides. Ring the one with 3."],
                  "“3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "The next ten is 40.", "Circle 40."],
        point="Counting in tens adds 1 ten each time: 30, then 40, not 31.", ell="Choral: “10, 20, 30, 40.”", tier2="Lay down a ten rod for each count.",
        watch="Circling 31. Response: “1 more ten, not 1 more.”", tools=[NLQ(0, 50, 10, [40])],
        support=S(["Lay ten rods down 1 at a time: 10, 20, 30.", "1 more rod: 40."], ["Draw jumps of 10 from 0.", "Write 10, 20, 30, 40."], "“30 and 1 more ten is 40.”",
                  [{"k": "bundles", "tens": 4, "ones": 0}, NLQ(0, 50, 10, [40])])),
    _gd(intro="In this box we find the taller tower.", steps=["Look at the 2 towers.", "Line up the bottoms.", "Circle the one that goes higher."],
        point="When the bottoms line up, the taller tower goes higher: 6 cubes is taller than 3.", ell="Frame: “This tower is taller.”", tier2="Build the towers with real cubes.",
        watch="Circling the shorter tower. Response: “Which goes higher?”", tools=[{"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "1st", "len": 3, "color": "red"}, {"name": "2nd", "len": 6, "color": "blue"}]}],
        support=S(["Build towers of 3 and 6 cubes.", "Stand them side by side. Which goes higher?"], ["Draw the 2 towers from the same bottom line.", "Ring the higher one."], "“Same bottom. The taller one goes higher.”",
                  [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "1st", "len": 3, "color": "red"}, {"name": "2nd", "len": 6, "color": "blue"}]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Numbers on a number line to 50: the problem's piece of the line, its missing labels as "?" (the lesson's model:
# numbers sit on the marks, count on mark by mark) first; number cards laid on the floor line, one per mark (the walk)
# second; the same row of the hundred square (or ten rods along a 0 to 50 line counted in tens) third.
from lessons import set_best, set_support_tools  # noqa: E402
def SEG(lo, hi, *q, step=1, marks=()):
    lab = [x for x in range(lo, hi + 1, step) if x not in q]
    return {"k": "numberline", "from": lo, "to": hi, "step": step, "labels": lab, "marks": list(marks) + [{"at": x, "show": "?", "answer": x} for x in q]}
NC = lambda lo, hi, *q: {"k": "numcards", "from": lo, "to": hi, "hide": list(q)}
HR = lambda lo, hi, *q: {"k": "hundred", "end": 100, "window": [(lo // 10) * 10 + 1 if lo % 10 else lo - 9, ((hi + 9) // 10) * 10], "hide": list(q)}
MISS = lambda lo, hi, *q: [SEG(lo, hi, *q), NC(lo, hi, *q), HR(lo, hi, *q)]
TENS = lambda *q: [SEG(0, 50, *q, step=10), {"k": "bundles", "tens": max(q) // 10, "ones": 0}, {"k": "hundred", "end": 50, "multiples": 10, "hide": list(q)}]
NL = lambda lo, hi, **k: dict({"k": "numberline", "from": lo, "to": hi, "step": 1, "labels": "all"}, **k)
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 8, "kind": "car", "layout": "array"}, {"k": "objects", "kind": "car", "n": 8}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        TENS(40),
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "items": [{"name": "1st", "len": 3, "color": "red"}, {"name": "2nd", "len": 6, "color": "blue"}]}, {"k": "cube", "towers": [3, 6]}, {"k": "matchline", "a": 3, "b": 6, "mode": "towers"}],
    ],
    "prereq": [[SEG(34, 40, 39), {"k": "bundles", "tens": 3, "ones": 9}, HR(34, 40, 39)], TENS(30), [SEG(25, 30, 28), {"k": "bundles", "tens": 2, "ones": 8}, {"k": "numbertrack", "from": 25, "to": 30, "marker": 27, "hide": [28]}]],
    "ido": [[{"k": "numbertrack", "from": 0, "to": 10}, NL(0, 50, step=10), {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}], MISS(30, 40, 33, 36, 38)],
    "wedo": [
        [NL(20, 30, marks=[23], jumps=[[23, 22, ""], [22, 21, ""], [21, 20, ""]]), {"k": "numbertrack", "from": 20, "to": 30, "marker": 23}, HR(20, 30)],
        [NL(40, 50, marks=[45], jumps=[[45 + i, 46 + i, ""] for i in range(5)]), {"k": "numbertrack", "from": 40, "to": 50, "marker": 45}, HR(41, 50)],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 40], "marks": [{"at": 37, "show": "?", "answer": 37}]}, {"k": "numbertrack", "from": 30, "to": 40, "marker": 30}, {"k": "rekenrek", "beads": 100, "show": 37}],
    ],
    "youdo": [
        MISS(20, 30, 21, 24, 28), MISS(40, 50, 41, 44, 48), MISS(10, 20, 11, 14, 18), MISS(25, 32, 25, 26, 27, 31, 32),
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 30], "marks": [{"at": 26, "show": "?", "answer": 26}]}, {"k": "numbertrack", "from": 20, "to": 30, "marker": 20}, {"k": "rekenrek", "beads": 100, "show": 26}],
        TENS(10, 40),
        [NL(40, 50, marks=[43, 46, {"at": 44, "show": "?", "answer": "44 or 45"}]), {"k": "numbertrack", "from": 40, "to": 50, "marker": 43}, {"k": "cube", "towers": [3, 5, 6]}],
        [SEG(0, 50, 20, 30, 40, step=10), {"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all"}],
    ],
    "exit": [MISS(30, 35, 32, 33, 34), TENS(20, 30)],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 4}, {"k": "objects", "kind": "car", "n": 8}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "circle", "triangle"], "show": ["sides"]}),
        ({"k": "rod", "n": 4}, SEG(0, 50, 40, step=10)),
        ({"k": "cube", "towers": [3, 6]}, {"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": True, "items": [{"name": "1st", "len": 3, "color": "red"}, {"name": "2nd", "len": 6, "color": "blue"}]}),
    ],
    "prereq": [({"k": "bundles", "tens": 3, "ones": 9}, {"k": "numbertrack", "from": 36, "to": 39, "hide": [39]}), ({"k": "rod", "n": 3}, SEG(0, 50, 30, step=10)), ({"k": "bundles", "tens": 2, "ones": 8}, {"k": "numbertrack", "from": 26, "to": 28, "hide": [28]})],
    "ido": [({"k": "numbertrack", "from": 0, "to": 10}, NL(0, 50, step=10)), (NC(30, 40, 33, 36, 38), SEG(30, 40, 33, 36, 38))],
    "wedo": [({"k": "numbertrack", "from": 20, "to": 30, "marker": 23}, NL(20, 30, marks=[23], jumps=[[23, 22, ""], [22, 21, ""], [21, 20, ""]])),
             ({"k": "numbertrack", "from": 40, "to": 50, "marker": 45}, NL(40, 50, marks=[45], jumps=[[45 + i, 46 + i, ""] for i in range(5)])),
             ({"k": "numbertrack", "from": 30, "to": 40, "marker": 30}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 40], "marks": [{"at": 37, "show": "?", "answer": 37}]})],
    "youdo": [(NC(20, 30, 21, 24, 28), SEG(20, 30, 21, 24, 28)), (NC(40, 50, 41, 44, 48), SEG(40, 50, 41, 44, 48)), (NC(10, 20, 11, 14, 18), SEG(10, 20, 11, 14, 18)),
              (NC(25, 32, 25, 26, 27, 31, 32), SEG(25, 32, 25, 26, 27, 31, 32)), ({"k": "numbertrack", "from": 20, "to": 30, "marker": 20}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 30], "marks": [{"at": 26, "show": "?", "answer": 26}]}),
              ({"k": "rod", "n": 4}, SEG(0, 50, 10, 40, step=10)), ({"k": "numbertrack", "from": 40, "to": 50, "marker": 43}, NL(40, 50, marks=[43, 46])), ({"k": "rod", "n": 5}, SEG(0, 50, 20, 30, 40, step=10))],
    "exit": [(NC(30, 35, 32, 33, 34), SEG(30, 35, 32, 33, 34)), ({"k": "rod", "n": 3}, SEG(0, 50, 20, 30, step=10))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'countmat', 'n': 8, 'kind': 'car', 'layout': 'array'}),
        dict(mode='point', prompt='Point to the triangle.', at=3, correct_when='Points to the triangle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'circle', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 10, 20, 30, 50], 'marks': [{'at': 40, 'show': '?', 'answer': 40}]}),
        dict(mode='point', prompt='Point to the taller tower.', at=2, correct_when='Points to the 2nd tower', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'items': [{'name': '1st', 'len': 3, 'color': 'red'}, {'name': '2nd', 'len': 6, 'color': 'blue'}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[39, 40], answer=39, correct_when='Points to or taps 39: 39', tool={'k': 'numberline', 'from': 34, 'to': 40, 'step': 1, 'labels': [34, 35, 36, 37, 38, 40], 'marks': [{'at': 39, 'show': '?', 'answer': 39}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[21, 30], answer=30, correct_when='Points to or taps 30: 30', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 10, 20, 40, 50], 'marks': [{'at': 30, 'show': '?', 'answer': 30}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[26, 28], answer=28, correct_when='Points to or taps 28: 28', tool={'k': 'numberline', 'from': 25, 'to': 30, 'step': 1, 'labels': [25, 26, 27, 29, 30], 'marks': [{'at': 28, 'show': '?', 'answer': 28}]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to where the numbers go on the number line.', correct_when='Points to the marks: on a number line the numbers go on the marks', tool={'k': 'numbertrack', 'from': 0, 'to': 10}),
        dict(mode='say', prompt='Say the numbers.', frame='33, 36, ___.', correct_when='Says it (or points while the adult says it): 33, 36, 38. First 30, last 40, goes up in 1s.', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 31, 32, 34, 35, 37, 39, 40], 'marks': [{'at': 33, 'show': '?', 'answer': 33}, {'at': 36, 'show': '?', 'answer': 36}, {'at': 38, 'show': '?', 'answer': 38}]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to all the numbers that are less than 23.', correct_when='Points to 20, 21, 22', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': 'all', 'marks': [23], 'jumps': [[23, 22, ''], [22, 21, ''], [21, 20, '']]}),
        dict(mode='point', prompt='Point to all the numbers that are greater than 45.', correct_when='Points to 46, 47, 48, 49, 50', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': 'all', 'marks': [45], 'jumps': [[45, 46, ''], [46, 47, ''], [47, 48, ''], [48, 49, ''], [49, 50, '']]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[36, 37, 38], answer=37, correct_when='Shows the 37 card: 37', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 40], 'marks': [{'at': 37, 'show': '?', 'answer': 37}]}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='21, 24, ___', correct_when='Says it (or points while the adult says it): 21, 24, 28', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': [20, 22, 23, 25, 26, 27, 29, 30], 'marks': [{'at': 21, 'show': '?', 'answer': 21}, {'at': 24, 'show': '?', 'answer': 24}, {'at': 28, 'show': '?', 'answer': 28}]}),
        dict(mode='say', prompt='Say the numbers.', frame='41, 44, ___', correct_when='Says it (or points while the adult says it): 41, 44, 48', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': [40, 42, 43, 45, 46, 47, 49, 50], 'marks': [{'at': 41, 'show': '?', 'answer': 41}, {'at': 44, 'show': '?', 'answer': 44}, {'at': 48, 'show': '?', 'answer': 48}]}),
        dict(mode='say', prompt='Say the numbers.', frame='11, 14, ___', correct_when='Says it (or points while the adult says it): 11, 14, 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'step': 1, 'labels': [10, 12, 13, 15, 16, 17, 19, 20], 'marks': [{'at': 11, 'show': '?', 'answer': 11}, {'at': 14, 'show': '?', 'answer': 14}, {'at': 18, 'show': '?', 'answer': 18}]}),
        dict(mode='say', prompt='Say the numbers.', frame='25, 26, 27 · 31, ___', correct_when='Says it (or points while the adult says it): 25, 26, 27 · 31, 32', tool={'k': 'numberline', 'from': 25, 'to': 32, 'step': 1, 'labels': [28, 29, 30], 'marks': [{'at': 25, 'show': '?', 'answer': 25}, {'at': 26, 'show': '?', 'answer': 26}, {'at': 27, 'show': '?', 'answer': 27}, {'at': 31, 'show': '?', 'answer': 31}, {'at': 32, 'show': '?', 'answer': 32}]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[25, 26, 27], answer=26, correct_when='Points to or taps 26: 26', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': [20, 30], 'marks': [{'at': 26, 'show': '?', 'answer': 26}]}),
        dict(mode='say', prompt='Say the numbers.', frame='10, ___', correct_when='Says it (or points while the adult says it): 10, 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 20, 30, 50], 'marks': [{'at': 10, 'show': '?', 'answer': 10}, {'at': 40, 'show': '?', 'answer': 40}]}),
        dict(mode='say', prompt="Tell me: what can Salma's number be?", frame='44 or ___', correct_when='Says it (or points while the adult says it): 44 or 45', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': 'all', 'marks': [43, 46, {'at': 44, 'show': '?', 'answer': '44 or 45'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 10 is on the next mark, so it goes up in 10s.', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 10, 50], 'marks': [{'at': 20, 'show': '?', 'answer': 20}, {'at': 30, 'show': '?', 'answer': 30}, {'at': 40, 'show': '?', 'answer': 40}]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Say the numbers.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [31, 32, 33], 'answer': 32, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 32, 33, 34', tool={'k': 'numberline', 'from': 30, 'to': 35, 'step': 1, 'labels': [30, 31, 35], 'marks': [{'at': 32, 'show': '?', 'answer': 32}, {'at': 33, 'show': '?', 'answer': 33}, {'at': 34, 'show': '?', 'answer': 34}]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 20, 30. It goes up in 10s.', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': [0, 10, 40, 50], 'marks': [{'at': 20, 'show': '?', 'answer': 20}, {'at': 30, 'show': '?', 'answer': 30}]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def done_line(a, b, filled, miss, W=560, fs=26):
    """a 1s number line a..b: the `filled` boxes already have their number written in (blue, partly worked), `miss` boxes are empty."""
    s = nl(a, b, b - a, labels=[v for v in range(a, b + 1) if v not in filled and v not in miss], boxes=tuple(filled) + tuple(miss), W=W, fs=fs)
    lx = 34 + max(0, len(str(b)) - 3) * fs * 0.28
    X = lambda v: lx + (v - a) / (b - a) * (W - 2 * lx)
    t = ''.join(f'<text x="{X(v):.1f}" y="69" font-family="Andika, sans-serif" font-size="{fs}" font-weight="700" fill="#1F5FA8" text-anchor="middle">{v}</text>'
                for v in filled)
    return s[:s.rindex('</svg>')] + t + '</svg>'


# decision 7: a partly worked We Do 1 (the I Do 2 type: complete the number line in 1s): 37 and 40 are already written; students write 43
add_problem(L, "wedo", dict(wide=True, prompt="Complete the number line.", svg=done_line(35, 45, (37, 40), (43,)), a="37, 40, 43",
                            notes="Partly worked: 37 and 40 are written in blue. Students count on from 42 and write 43."),
            dict(intro="In this problem we finish the last step.", point="The first number is 35. Each mark is 1 more. 37 and 40 are done. After 42 comes 43.",
                 steps=["Read 35 to 42. 37 and 40 are done.", "Finger on 42. The next mark is 1 more.", "Students write 43."],
                 say="“37 and 40 are done. Finger on 42. What comes next?”", student="“After 42 comes 43.”",
                 ell="Frame: “After ___ comes ___.”", tier2="Touch every mark and say its number.",
                 watch="Writing 44 (skips a mark). Response: “Touch 42, then the next mark: 43.”",
                 stuck="Reteach the prerequisite: count on in 1s past 40. Build 42 with 4 ten rods and 2 cubes, add 1 cube: 43.",
                 tools=[NL(35, 45, marks=[{"at": 43, "show": "?"}])]),
            FILL(35, 45, [43], "“After 42 comes 43.”"), best=MISS(35, 45, 43), tools=(NC(35, 45, 43), SEG(35, 45, 43)),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[42, 43, 44], answer=43,
                          correct_when='Shows the 43 card: 43', tool=SEG(35, 45, 43)), at=0)
# decision 7: the first 3 You Do problems are already 3 ★ "Complete the number line." (1s lines from 20, 40 and 10)
_ON = "Reteach the prerequisite: count on in 1s from a number. Walk a floor number line and say each number."
_TN = "Reteach the prerequisite: count in 10s to 50. Lay down ten rods 1 at a time: 10, 20, 30, 40, 50."
_LR = "Reteach the prerequisite: before and after. Stand on a number on a floor line: left is less, right is greater."
_MK = "Reteach the prerequisite: 1 number for each mark. Put a counter on each mark and count on from the first number."
fill_teacher(L, {
    "prereq": [(None, _ON), (None, None), (None, "Reteach the prerequisite: 1 more. Build 27 with rods and cubes and add 1 cube.")],
    "ido": [(None, "Reteach the prerequisite: a number track. Put number cards in the boxes of a floor track and say each one."), (None, _MK)],
    "wedo": [(None, None), (None, _LR), (None, _LR), (None, _MK)],
    "youdo": [(None, _MK), (None, _ON), (None, _ON), (None, _ON), (None, _MK), (None, _TN), (None, _LR), (None, _TN)],
    "exit": [("“Read it yourself. Touch every mark.”", _ON), ("“Read it yourself. Look at the first two numbers.”", _TN)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Complete the number line" problems
