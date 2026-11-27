"""G2 · Complements to 100.
Sources: WRM Y3 Autumn Block 2 Step 19 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: a hundred square with the first number shaded, and an empty
number line (not to scale) that jumps to the next ten and then on to 100 (defs/_w07_g2.py, defs/_g2_mult.hsq).
Year build yb23 (24 Nov): spaced 4-box warm-up, Qatari money (dirham coins, 100 dirhams), student line, intro and
tools on every problem, multi-step problems flagged for a working grid."""
import svg
from lessons import BOX, SBOX, choices, lines, coins_svg
from defs._yb18 import gd as _gd   # notes remember their fields (the yb23 upgrade adds intro and tools)
from defs._w07_g2 import hsq, enl, cards, coins, side, tally, speech, frame, eqn, eq, pick, yn_line, bm

L = dict(
    id="G2_Complements_to_100", warm_h=30, check_h=48,
    tools=["hundred", "numberline", "rod", "cube", "tenframe"],
    grade="Grade 2",
    title="Complements to 100",
    ican="I can find the number that adds to a 2-digit number to make 100.",
    ccss="2.NBT.B.5",
    wrm="WRM Year 3 · Autumn Block 2 · Step 19",
    warm_domains=["Fractions", "Mass", "Data", "Multiply"],
    warm=[
        dict(low=dict(q=f'Half of 16 = {SBOX}', a="8", slide="Half of 16 = ___"),
             high=dict(q=f'Three quarters of 8 = {SBOX}', a="6 (a quarter of 8 is 2; 3 quarters is 6)", slide="Three quarters of 8 = ___")),
        dict(low=dict(q=f'On a balance, the heavier side goes:{choices(["up", "down"])}', a="down", slide="On a balance, does the heavier side go up or down?"),
             high=dict(q=f'A bag of rice is 5 kg. A bag of flour is 2 kg. How much heavier is the rice? {SBOX} kg', a="3 kg",
                       slide="A bag of rice is 5 kg. A bag of flour is 2 kg. How much heavier is the rice?")),
        dict(low=dict(q=f'Draw tally marks for 7.{lines(1)}', a="5 marks with a line across, then 2 more", slide="Draw tally marks for 7."),
             high=dict(q=f'How many tally marks are there in all? <div class="vis">{tally(17)}</div>{SBOX}', a="17", slide="How many tally marks are there in all?")),
        dict(low=dict(q=f'5 × 3 = {SBOX}', a="15", slide="5 × 3 = ___"),
             high=dict(q=f'{SBOX} × 10 = 90', a="9", slide="___ × 10 = 90")),
    ],
    prereq=[
        dict(q=f'<p class="big">4 + {SBOX} = 10</p>', a="6", slide="4 + ___ = 10"),
        dict(q=f'What makes 100 with 40?<p class="big">{SBOX}</p>', a="60", slide="40 + ___ = 100"),
        dict(q='<p class="big">70 + 20 =</p>', a="90", slide="70 + 20 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("complement", "the number that makes 100"), ("next ten", "the next number that ends in 0"), ("count on", "jump forward to 100")],
        svg=hsq(100, shade=range(1, 24), cell=30),
        rule="Count on to the next ten. Then count on in tens to 100. Add the jumps.",
        stem="___ and ___ are complements to 100.",
    ),
    ido=[
        dict(prompt="23 squares are shaded. How many squares are not shaded?", svg=hsq(100, shade=range(1, 24), cell=21),
             work=eq("23 + {S} = 100"),
             a="23 + 7 = 30 · 30 + 70 = 100 · 7 + 70 = 77 · 23 and 77 are complements to 100",
             notes="SAY: 'Count on to the next ten: 24, 25 ... 30. That is 7.' Point along the row. 'Now count on in tens: 40, 50 ... 100. That is 7 tens, 70.' '7 + 70 = 77.' ASK: 'Add the ones: 3 + 7. Add the tens: 2 + 7 + the 1 ten. Does it make 100?'"),
        dict(prompt="Find the complement of 52 on a number line.",
             svg=enl([0, 18, 100], jumps=[(0, 18, "+8"), (18, 100, "+40")], lab={0: "52", 18: "60", 100: "100"}),
             work=eq("52 + {S} = 100"), a="52 + 8 = 60 · 60 + 40 = 100 · 8 + 40 = 48",
             notes="SAY: 'Start at 52. Jump to the next ten: 8 to 60.' 'Jump to 100: 4 tens, 40.' '8 + 40 = 48.' Write 52 + 48 = 100. ASK: 'Why do we stop at 60 first?'"),
        dict(prompt="Tiny says 33 and 77 are complements to 100. Is Tiny right?",
             svg=speech("Tiny", "33 + 77 = 100", 240),
             work=frame(pick("Yes", "No")) + eq("33 + {S} = 100"),
             a="No. 33 + 77 = 110. The ones make 10, so the tens should make 9: 33 + 67 = 100",
             notes="SAY: 'Tiny made the ones 10 and the tens 10. But the ones make a new ten!' Show: 3 + 7 = 10 ones = 1 ten. 3 tens + 7 tens + 1 ten = 11 tens = 110. 'The tens need to make 9.' 33 + 67 = 100."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model.", svg=svg.part_whole(100, [34, None], r=32),
             work=eq("34 + {S} = 100"), a="34 + 6 = 40 · 40 + 60 = 100 · 66",
             notes="Partners: A counts on to the next ten, B counts on in tens. 6 and 60: 66. Both say: '34 and 66 are complements to 100.'"),
        dict(prompt="Do they make 100? Circle Yes or No.", work=yn_line("45 + 55") + yn_line("64 + 46") + yn_line("61 + 39") + yn_line("25 + 85"),
             a="Yes · No (110) · Yes · No (110)",
             notes="SAY: 'Ones first: do they make 10? Then the tens: do they make 9?' Thumbs up or down for each. 64 + 46: the tens make 10, plus 1 more ten: 110. ASK: 'How can you fix 64 + 46?' (64 + 36)."),
        dict(prompt="Find the complement of 19. Fill in the jumps.",
             svg=enl([0, 10, 100], jumps=[(0, 10, None), (10, 100, None)], lab={0: "19", 10: "20", 100: "100"}),
             work=eq("19 + {S} = 100"), a="+1 to 20 · +80 to 100 · 81",
             notes="Choral: 'Next ten?' (20, jump 1). 'To 100?' (8 tens, jump 80). '1 + 80 = 81.' ASK: 'Check: 9 + 1 = 10 ones, 1 + 8 + 1 = 10 tens.'"),
        dict(prompt="Noor has these coins. Noor needs 100 dirhams. How much more does Noor need?", multistep=True,
             svg=coins_svg([25, 25, 10, 1, 1], grade="Grade 2"),
             work=eq("Noor has {S} dirhams.") + eq("{S} dirhams more"), a="62 dirhams · 62 + 38 = 100 · 38 dirhams more",
             notes="Count the coins: 25, 50, 60, 61, 62. 100 dirhams is 1 riyal. Count on: 62 + 8 = 70, 70 + 30 = 100: 38 dirhams. Watch for 48 (a tens slip)."),
    ],
    youdo=[
        dict(stars=1, prompt="The whole is 100. One part is 41. Find the other part.", svg=bm(100, [41, "?"], W=380),
             work=eq("41 + {B} = 100"), a="59"),
        dict(stars=1, prompt="Complete the part-whole model.", svg=svg.part_whole(100, [28, None], r=32), work=eq("28 + {B} = 100"), a="72"),
        dict(stars=1, prompt="Find the complements to 100.", work=eq("65 + {B} = 100") + eq("17 + {B} = 100"), a="35 · 83"),
        dict(stars=2, prompt="Find the complement of 58. Fill in the jumps.",
             svg=enl([0, 10, 100], jumps=[(0, 10, None), (10, 100, None)], lab={0: "58", 10: "", 100: "100"}, boxes=(10,)),
             work=eq("58 + {B} = 100"), a="58 + 2 = 60 · 60 + 40 = 100 · 42"),
        dict(stars=2, prompt="A school bus trip has 100 seats. 73 seats are taken. How many seats are empty?",
             work=eq("73 + {B} = 100"), a="27 seats"),
        dict(stars=2, prompt="Tiny says 42 and 68 are complements to 100. Is Tiny right?",
             svg=speech("Tiny", "42 + 68 = 100", 240),
             work=frame(pick("Yes", "No")) + eq("42 + {B} = 100"), a="No (42 + 68 = 110) · 42 + 58 = 100"),
        dict(stars=3, prompt="Which pairs are NOT complements to 100? Circle them.",
             svg=cards(["86 + 16", "23 + 77", "47 + 43", "91 + 9", "55 + 55"], w=118, h=48, per_row=5),
             work="", a="86 + 16 (102) · 47 + 43 (90) · 55 + 55 (110)"),
        dict(stars=3, prompt="Use the cards. Find two pairs that make 100. One card is left over.",
             svg=cards(["37", "45", "63", "55", "64"], w=70, h=56),
             work=eq("{B} + {B} = 100") + eq("{B} + {B} = 100"), a="37 + 63 = 100 · 45 + 55 = 100 (64 is left)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the complement to 100.", work=eq("46 + {B} = 100"), a="54"),
        dict(wide=True, prompt="Are 18 and 92 complements to 100?",
             work=frame(pick("Yes", "No")) + eq("18 + {B} = 100"), a="No (18 + 92 = 110) · 18 + 82 = 100"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 19), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 19 · Complements to 100"
L["guide_url"] = "https://drive.google.com/file/d/1v6YgZjr2ayQZaqhQsqSOqz1zqI2g01Zt/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Count on to the next ten, then in tens to 100, and add the jumps: “___ and ___ are complements to 100.”</p>
<div class="dnm"><b>Do not miss:</b> when the ones make 10, the tens make 9, not 10. 33 + 67 = 100, but 33 + 77 = 110.</div>
<h4>Key model</h4><p>A hundred square with the first number shaded, then an empty number line.</p>
<h4>Avoid</h4><p>Making the tens add to 10 as well as the ones. Counting on in ones all the way to 100.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, mass, data, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Number bonds to 10: 4 + 6 = 10.</li><li>Multiples of 10 to 100: 40 + 60 = 100.</li><li>Add tens: 70 + 20 = 90.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not quick, practice them with a ten frame first. Every complement to 100 uses one. TA pre-teach: 23 + 77 on a hundred square.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>complement</b> = the number that makes 100</li><li><b>next ten</b> = the next number that ends in 0</li><li><b>count on</b> = jump forward to 100</li></ul>
<h4>Teacher words</h4><ul><li>“What is the next ten?”</li><li>“How many tens to 100?”</li><li>“Do the ones make 10? Do the tens make 9?”</li></ul>
<h4>Routine</h4><p>Start at the number, jump to the next ten, jump in tens to 100, add the two jumps, check with ones and tens.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Hundred square: 23 shaded, count the rest in two jumps.</li><li>The same two jumps on an empty number line (52 + 48).</li><li>Tiny's mistake: 33 + 77 makes 110.</li></ol>
<h4>Watch for</h4><ul><li><b>Tens make 10 (33 and 77):</b> “The ones made a new ten. The tens need 9.”</li><li><b>Counting in ones to 100:</b> “Stop at the next ten, then jump in tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A jumps to the next ten, B jumps in tens to 100, both say the complement; swap.</p>
<h4>Watch for</h4><ul><li><b>Writing 71 for 19:</b> “What is the next ten after 19? Jump 1, not 9.”</li><li><b>48 dirhams, not 38:</b> “From 70 to 100 is 3 tens.”</li></ul>
<h4>If stuck</h4><p>Use a hundred square: shade the number, then count the empty squares to the end of the row, then the empty rows.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a hundred square and ten frames on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: jump to the next ten, then in tens. Leave the ★★★ sorting and card pairs until the two jumps are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>46 + 54 = 100. Shows: two jumps.</li><li>18 and 92: no (110); 82. Shows: tens make 9, not 10.</li></ul>
<h4>Show call</h4><p>Show 45 + 55 = 100. “How do the ones and the tens make 100? Prove it on the hundred square.” (5 + 5 = 10 ones, a new ten; 4 + 5 + 1 = 10 tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ and ___ are complements to 100.” “I jump ___ to the next ten, then ___ to 100.”</p><h4>Support</h4><p>A hundred square, ten frames, base 10 rods and cubes, and a number line.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Show one tally group of 5 on the board. Have counters on the table.")
L["learn_guide"] = _gd(point="Jump to the next ten, then in tens to 100. Add the jumps.",
                       ell="Pre-teach 3 words only: complement, next ten, count on. Gesture two jumps with a hand.",
                       student="“___ and ___ are complements to 100.” Choral, partner, alone.",
                       tier2="Model before procedure: shade the number on a hundred square and count the unshaded squares in a row, then in rows.")
for p, g in zip(L["prereq"], [
    _gd(point="Number bonds to 10.", say="“4 and what make 10?”",
        ell="Frame: “4 and ___ make 10.”",
        tier2="A ten frame with 4 counters.",
        watch="Writing 14 (adding). Response: “What makes 10 with 4?”",
        stuck="Gate: if bonds to 10 are not quick, practice them before the lesson."),
    _gd(point="Tens that make 100.", say="“4 tens and how many tens make 10 tens?”",
        ell="Frame: “40 and ___ make 100.”",
        tier2="10 ten rods: take 4, count the rest.",
        watch="Writing 6. Response: “6 what? 6 tens is 60.”"),
    _gd(point="Add tens: 7 tens and 2 tens make 9 tens.", say="“70. Count on 2 tens.”",
        ell="Frame: “70 and 20 make 90.”",
        tier2="Count on in tens on a hundred square.",
        watch="Writing 72. Response: “20 is 2 tens, not 2 ones.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Two jumps on a hundred square: to the next ten, then in tens.", say="“To 30 is 7. To 100 is 70.”",
        student="“23 and 77 are complements to 100.”",
        ell="Point along the row, then down the rows. Students echo the jumps.",
        tier2="Students shade 23 on their own hundred square.",
        watch="87 (counts 8 tens). Response: “From 30 to 100: 40, 50, 60, 70, 80, 90, 100. 7 tens.”"),
    _gd(point="The same jumps on an empty number line.", say="“Jump to 60. Then jump to 100.”",
        student="“I jump 8 to the next ten, then 40 to 100.”",
        ell="Frame: “I jump ___ to the next ten, then ___ to 100.”",
        tier2="Count on in tens with fingers: 70, 80, 90, 100.",
        watch="58 (tens jump of 50). Response: “From 60 to 100 is 4 tens.”"),
    _gd(point="Find the mistake: the tens make 9.", say="“The ones made a new ten.”",
        student="“The ones make 10, so the tens make 9.”",
        ell="Frame: “Tiny is not right because ___.”",
        tier2="Build 33 and 77 with base 10: count 11 tens.",
        watch="Agreeing with Tiny. Response: “Add them with base 10. How many tens?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="A part-whole model of 100.", say="“34 is a part. What is the other part?”",
        student="“34 and 66 are complements to 100.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A counts on to 40 with cubes; partner B counts tens with rods.",
        watch="76 (tens make 10). Response: “Do the ones make 10? Then the tens make 9.”"),
    _gd(point="Check pairs: ones make 10, tens make 9.", say="“Ones first. Then the tens.”",
        student="“64 + 46 is 110, so it is not 100.”",
        ell="Thumbs up / down first, then the frame: “They make / do not make 100.”",
        tier2="Base 10 to build any pair you are unsure of.",
        watch="Yes for 64 + 46. Response: “The ones make 10. Add the tens: 6 + 4 + 1.”"),
    _gd(point="A small first jump.", say="“What is the next ten after 19?”",
        student="“I jump 1 to the next ten, then 80 to 100.”",
        ell="Frame: “The next ten after 19 is ___.”",
        tier2="A hundred square beside the number line.",
        watch="71 (jumps 9 first). Response: “19 to 20 is 1 jump.”"),
    _gd(point="Money to 100 dirhams (1 riyal): 62 and 38 are complements to 100.", say="“100 dirhams is 1 riyal. Count on from 62.”",
        student="“62 dirhams and 38 dirhams make 100 dirhams.”",
        ell="Pre-teach “coin” and “dirham” with play coins. Frame: “Noor needs ___ dirhams more.”",
        tier2="Play dirham coins; count on in tens with 10 dh coins.",
        watch="48 dirhams. Response: “From 70 to 100 is 3 tens.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="The two parts make the whole 100: jump from 41 to the next ten, then in tens.",
        steps="1. Next ten: 41 to 50 is 9. 2. 50 to 100 is 5 tens, 50. 3. 9 + 50 = 59.",
        tell="“Jump to the next ten first.”",
        ell="Say the stem after: “41 and ___ are complements to 100.”",
        tier2="A hundred square: shade 41, count the rest of the row, then the empty rows.",
        watch="69 (counts 6 tens). Response: “From 50 to 100 is 5 tens.”"),
    _gd(point="Find the missing part of 100.",
        steps="1. 28 to 30 is 2. 2. 30 to 100 is 70. 3. 2 + 70 = 72.",
        tell="“Jump to the next ten first.”",
        ell="Frame: “28 and ___ make 100.”",
        tier2="Ten rods and cubes.",
        watch="82 (tens make 10). Response: “The ones make 10. The tens make 9.”"),
    _gd(point="Two complements.",
        steps="1. 65 to 70 is 5, 70 to 100 is 30: 35. 2. 17 to 20 is 3, 20 to 100 is 80: 83.",
        tell="“Two jumps for each.”",
        ell="Frame: “I jump ___ then ___.”",
        tier2="A hundred square to count on.",
        watch="45 for 65 (tens make 10). Response: “Check: 6 + 4 + 1 tens is 11 tens.”"),
    _gd(point="Fill in the number line.",
        steps="1. Next ten after 58: 60 (jump 2). 2. 60 to 100: jump 40. 3. 2 + 40 = 42.",
        tell="“Write the next ten in the box. Write each jump above.”",
        ell="Frame: “The next ten after 58 is ___.”",
        tier2="A hundred square beside the line.",
        watch="52 (jumps 50). Response: “From 60 to 100 is 4 tens.”"),
    _gd(point="A complement in a real problem.",
        steps="1. 100 seats. 73 taken. 2. 73 to 80 is 7. 3. 80 to 100 is 20. 4. 27 empty.",
        tell="“Taken and empty make 100.”",
        ell="Pre-teach “seats”, “taken” and “empty” with chairs in the room.",
        tier2="Draw a bar of 100 split into 73 and ?.",
        watch="37 (tens make 10). Response: “Check: 3 + 7 = 10 ones. Then the tens make 9.”"),
    _gd(point="Find the mistake: the tens make 9.",
        steps="1. Ones: 2 + 8 = 10. 2. Tens: 4 + 6 = 10, plus 1 more is 11 tens: 110. 3. Fix: 42 + 58 = 100.",
        tell="“Add Tiny's numbers. Is it 100?”",
        ell="Frame: “Tiny is not right because ___.”",
        tier2="Base 10 for 42 and 68.",
        watch="Agreeing with Tiny. Response: “The ones made a new ten. Count the tens.”",
        reveals="Uses ones make 10, tens make 9."),
    _gd(point="Sort pairs: complements or not.",
        steps="1. For each card, add the ones. 2. Add the tens, plus 1 if the ones made 10. 3. Circle the cards that do not make 100.",
        tell="“Check every card. Three are not 100.”",
        ell="Frame: “___ is not a complement because it makes ___.”",
        tier2="A hundred square to check each pair.",
        watch="Missing 86 + 16 (makes 102). Response: “Do 6 and 6 make 10?”",
        reveals="Checks both the ones and the tens. Skip if overloaded."),
    _gd(point="Find pairs that make 100.",
        steps="1. Take 37: its complement is 63. Is 63 a card? Yes. 2. Take 45: complement 55. Yes. 3. 64 is left (it needs 36).",
        tell="“Find each card's complement. Is it on a card?”",
        ell="Frame: “___ and ___ make 100.”",
        tier2="Cut out the cards and pair them.",
        watch="Pairing 37 and 64 (101). Response: “Do 7 and 4 make 10?”",
        reveals="Uses complements flexibly. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find a complement to 100.",
        ell="Read the task aloud once.",
        tier2="Hundred square on the desk; no adult prompting.",
        watch="64 (tens make 10). Note it for tomorrow.",
        reveals="Jumps to the next ten, then in tens."),
    _gd(point="Check a pair; find the real complement.",
        ell="Read the question aloud once.",
        tier2="No adult prompting.",
        watch="Circling Yes. Note who still makes the tens 10.",
        reveals="Knows the tens make 9 when the ones make 10."),
]): p["guide"] = g

# ---------- Year build yb23 (24 Nov): spaced 4-box warm-up, student line, intro / tools on every problem ----------
from defs._yb18 import upgrade as _up, calc as _calc, Wm as _Wm, wq as _wq, big as _big, rect_parts as _rp
WARM4 = [
    _calc("9 + 6 =", "15", "Addition", "fluency"),
    _Wm(_wq("What fraction is shaded?", _rp([1, 1, 1, 1], shaded=(0, 1, 2), w=220, h=80), "{B}"), "3 quarters", "What fraction is shaded?", "Fractions", "last term"),
    _Wm(_big("3 hundreds, 4 tens and 2 ones = {B}"), "342", "3 hundreds, 4 tens and 2 ones = ___", "Place value", "last month"),
    _calc("63 − 27 =", "36", "Subtraction", "last week"),
]
HS = lambda n: {"k": "hundred", "shade": list(range(1, n + 1))}
NLJ = lambda a: {"k": "numberline", "from": a, "to": 100, "open": True, "jumps": [[a, (a // 10 + 1) * 10, f"+{(a // 10 + 1) * 10 - a}"], [(a // 10 + 1) * 10, 100, f"+{100 - (a // 10 + 1) * 10}"]]}
PW = lambda a: {"k": "partwhole", "whole": 100, "parts": [a, 100 - a]}
_up(L, {
    "prereq": [dict(intro="In this problem we find a bond to 10.", tools=[{"k": "tenframe", "count": 4}]),
               dict(intro="In this problem we find the tens that make 100.", tools=[HS(40)]),
               dict(intro="In this problem we add 2 multiples of 10.", tools=[{"k": "numberline", "from": 0, "to": 100, "step": 10}])],
    "ido": [dict(intro="In this problem 23 squares of 100 are shaded.", steps=["Count on to the next ten: 23 to 30 is 7.", "Count on in tens: 30 to 100 is 70.", "7 + 70 = 77."], tools=[HS(23), NLJ(23)]),
            dict(intro="In this problem we find the complement of 52 on a number line.", steps=["Jump to the next ten: 8, to 60.", "Jump to 100: 40.", "8 + 40 = 48."], tools=[NLJ(52)]),
            dict(intro="In this problem we check Tiny's pair.", steps=["Ones: 3 + 7 = 10, a new ten.", "Tens: 3 + 7 + 1 = 11 tens: 110.", "Fix it: the tens make 9. 33 + 67 = 100."],
                 tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 110}, NLJ(33)])],
    "wedo": [dict(intro="In this problem 34 is a part of 100.", steps=["34 to 40 is 6.", "40 to 100 is 60.", "6 + 60 = 66."], tools=[PW(34), NLJ(34)]),
             dict(intro="In this problem we check 4 pairs.", steps=["Ones: do they make 10?", "Tens: do they make 9?", "Both yes: circle Yes."], tools=[HS(64)]),
             dict(intro="In this problem we find the complement of 19.", steps=["19 to 20 is 1.", "20 to 100 is 80.", "1 + 80 = 81."], tools=[NLJ(19)]),
             dict(intro="In this problem Noor counts coins to 100 dirhams.", steps=["Count the coins: 62 dirhams.", "62 to 70 is 8.", "70 to 100 is 30.", "8 + 30 = 38 dirhams."],
                  tools=[{"k": "coins", "coins": [25, 25, 10, 1, 1], "grade": "G2"}, NLJ(62)])],
    "youdo": [dict(intro="In this problem 41 is a part of 100.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [41, 59]}, HS(41)]),
              dict(intro="In this problem 28 is a part of 100.", tools=[PW(28)]),
              dict(intro="In this problem we find 2 complements.", tools=[NLJ(65), NLJ(17)]),
              dict(intro="In this problem we fill in the jumps from 58.", tools=[NLJ(58)]),
              dict(intro="In this problem a bus has 100 seats.", tools=[NLJ(73)]),
              dict(intro="In this problem we check Tiny's pair 42 and 68.", tools=[NLJ(42)]),
              dict(intro="In this problem we find pairs that do not make 100.", tools=[HS(86)]),
              dict(intro="In this problem we pair number cards.", tools=[NLJ(37), NLJ(45)])],
    "exit": [dict(intro="In this problem we find the complement of 46.", steps=["46 to 50 is 4.", "50 to 100 is 50.", "Write 54."]),
             dict(intro="In this problem we check 18 and 92.", steps=["Ones: 8 + 2 = 10.", "Tens: 1 + 9 + 1 = 11 tens: 110.", "No. 18 + 82 = 100."])],
}, WARM4, "In this lesson we will find complements to 100. We jump to the next ten, then jump in tens to 100.",
   "Count on from 9 with fingers; use rods and cubes to take away 27; build 342 with base 10; fold a strip into 4.",
   learn=dict(intro="In this part we learn 3 words: complement, next ten, count on.",
              point="Two numbers are complements to 100 when they make 100 together. The ones make 10, a new ten, so the tens make 9."))


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, BUN, NLJ, TF, PWT, FBAR, COL, HUND  # noqa: E402


def _c(a):
    """open number line from a to 100: to the next ten, then to 100."""
    t = (a // 10 + 1) * 10
    return NLJ(a, 100, 10, [[a, t, f"+{t - a}"], [t, 100, f"+{100 - t}"]], labels=[a, t, 100], open_=True)


def _cs(a, b):
    """support card: complement of a is b."""
    t = (a // 10 + 1) * 10
    return S([f"Shade {a} squares on a hundred square (or build {a} with base 10).", f"Count on to the next ten: {t - a}. Then the tens to 100: {100 - t}.", f"{t - a} + {100 - t} = {b}."],
             [f"Draw an open line: {a}, {t}, 100.", f"Jump +{t - a}, then +{100 - t}. Add the jumps."],
             "“The ones make 10. The tens make 9.”", [HUND(list(range(1, a + 1))), _c(a)])


close_gaps(L, {
    "prereq": [
        S(["Put 4 counters in a ten frame.", "Fill the empty squares: 6."], ["Draw a ten frame with 4 dots. Count the empty boxes."], "“4 and 6 make 10.”", [TF(4)]),
        S(["Put out 4 rods. Add rods until there are 10 rods.", "Count what you added: 6 rods, 60."], ["Shade 4 rows of a hundred square. Count the rows left."], "“4 and 6 make 10, so 40 and 60 make 100.”", [HUND(list(range(1, 41))), BUN(40)]),
        S(["Put out 7 rods and 2 rods. Count in 10s: 90."], ["Draw a line in 10s. Jump 2 tens from 70."], "“7 tens and 2 tens is 9 tens.”", [NLJ(0, 100, 10, [[70, 90, "+20"]])]),
    ],
    "ido": [
        _cs(23, 77), _cs(52, 48),
        S(["Build 33 and 77 with base 10.", "10 cubes make a rod: 11 rods, 110. Too many."], ["Draw the part-whole: 33 and ? make 100.", "Jump +7 to 40, +60 to 100: 67."],
          "“The ones make 10, so the tens make 9, not 10.”", [_c(33), PV(110)]),
    ],
    "wedo": [
        _cs(34, 66),
        S(["Build each pair with base 10.", "Count the rods after swapping 10 cubes: 10 rods is 100."], ["Add the ones first: 10? Then the tens must make 9."], "“Ones make 10, tens make 9.”", [HUND(list(range(1, 46))), PV(110)]),
        _cs(19, 81),
        S(["Count Noor's play coins: 25, 50, 60, 61, 62.", "Add coins to make 100: 8 dh and 30 dh."], ["Draw an open line: 62, 70, 100.", "Jump +8, then +30."], "“Count on to 100.”",
          [{"k": "coins", "coins": [25, 25, 10, 1, 1]}, _c(62)]),
    ],
    "youdo": [
        _cs(41, 59), _cs(28, 72),
        S(["Shade 65 on a hundred square. Count on: 5, then 30: 35.", "Shade 17. Count on: 3, then 80: 83."], ["Draw 2 open lines to 100."], "“To the next ten, then to 100.”", [_c(65), _c(17)]),
        _cs(58, 42),
        S(["Shade 73 squares on a hundred square: the seats taken.", "Count the empty squares: 27."], ["Draw an open line: 73, 80, 100."], "“Taken and empty make 100.”", [HUND(list(range(1, 74))), _c(73)]),
        S(["Build 42 and 68: 11 rods. Too many.", "Count on from 42 to 100: 58."], ["Jump +8 to 50, +50 to 100."], "“The tens make 9 when the ones make 10.”", [_c(42), PV(110)]),
        S(["Build each pair with base 10.", "Count the total: 100 or not?"], ["Add the ones, then the tens, for each pair."], "“Is it exactly 100?”", [HUND(list(range(1, 87))), PV(102)]),
        S(["Write each card on paper. Try pairs: ones must make 10.", "37 and 63. 45 and 55."], ["Match the ones that make 10. Check the tens make 9."], "“Ones make 10, tens make 9.”", [_c(37), _c(45)]),
    ],
    "exit": [
        _cs(46, 54),
        S(["Build 18 and 92: 11 rods. Too many.", "Count on from 18 to 100: 82."], ["Jump +2 to 20, +80 to 100."], "“Is it exactly 100?”", [_c(18), PV(110)]),
    ],
}, [
    dict(intro="In this box we add 9 + 6.", steps=["Take 1 from 6 to make 10 with 9.", "10 + 5 = 15."], point="Make 10 first: 9 + 1 = 10, then 5 more.",
         ell="Frame: “9 + 6 = ___.”", tier2="Use 2 ten frames.", watch="Writing 14. Response: “Count on from 9.”", tools=[TF(9, 6)],
         support=S(["Put 9 and 6 counters in 2 ten frames.", "Move 1 over: 10 and 5."], ["Draw 2 ten frames. Move 1 dot."], "“9 and 1 make 10.”", [TF(9, 6)])),
    dict(intro="In this box we name the shaded fraction.", steps=["Count all the equal parts: 4.", "Count the shaded parts: 3.", "3 quarters."], point="The bottom number is all the equal parts. The top number is the shaded parts.",
         ell="Frame: “___ out of 4 equal parts are shaded.”", tier2="Fold a paper strip in 4. Color 3.", watch="Writing 1 quarter. Response: “Count the shaded parts.”", tools=[FBAR(4, 3)],
         support=S(["Fold a paper strip into 4 parts. Color 3."], ["Draw a bar of 4. Shade 3."], "“3 of 4 equal parts: 3 quarters.”", [FBAR(4, 3)])),
    dict(intro="In this box we write a number from its parts.", steps=["3 hundreds: 3.", "4 tens: 4.", "2 ones: 2. 342."], point="Each digit shows how many of that place.",
         ell="Frame: “3 hundreds, 4 tens and 2 ones is ___.”", tier2="Build it with base 10.", watch="Writing 30042. Response: “One digit in each place.”", tools=[PV(342)],
         support=S(["Build 3 flats, 4 rods, 2 cubes."], ["Write 3, 4, 2 in the H T O chart."], "“Hundreds, tens, ones.”", [PV(342)])),
    dict(intro="In this box we find 63 − 27.", steps=["Ones: 3 − 7 cannot. Exchange 1 ten for 10 ones.", "13 − 7 = 6.", "Tens: 5 − 2 = 3. 36."], point="Exchange 1 ten for 10 ones when there are not enough ones.",
         ell="Frame: “63 − 27 = ___.”", tier2="Build 63 with base 10.", watch="Writing 44 (takes 3 from 7). Response: “Top number first. Exchange.”", tools=[COL("-", 63, 27)],
         support=S(["Build 63. Swap 1 rod for 10 cubes: 13 cubes.", "Take away 7 cubes and 2 rods: 36."], ["Draw sticks and dots. Break 1 stick into 10 dots."], "“1 ten is 10 ones.”", [BUN(63), COL("-", 63, 27)])),
])
