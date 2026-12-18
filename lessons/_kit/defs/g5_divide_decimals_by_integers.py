"""G5 · Divide decimals by integers.
Sources: WRM Y6 Spring Block 3 (Decimals) Step 8 teaching slides, worksheet, TA pre-teach, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: place value charts (ones, tenths, hundredths)
with counters shared into equal groups, and short division on squared paper with the decimal point lined up."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._g5_w09 import dpv, bus

OT = ("Ones", "Tenths")

L = dict(
    id="G5_Divide_decimals_by_integers", warm_h=30, check_h=44,
    tools=["pvchart", "counters", "grid", "numberline"],
    grade="Grade 5",
    title="Divide decimals by integers",
    ican="I can divide a decimal by a whole number by sharing each place value column, exchanging when I need to.",
    ccss="5.NBT.B.7",
    wrm="WRM Year 6 · Spring Block 3 · Step 8",
    warm_domains=["Fractions", "Measurement", "Geometry", "Patterns"],
    warm=[
        dict(low=dict(q=f'Circle the bigger fraction.{choices(["⅜", "⅝"])}', a="⅝", slide="Which is bigger: ⅜ or ⅝?"),
             high=dict(q=f'Circle the bigger fraction.{choices(["⅔", "¾"])}', a="¾ (it is ¼ from 1; ⅔ is ⅓ from 1)", slide="Which is bigger: ⅔ or ¾?")),
        dict(low=dict(q=f'<p class="big">6 kg = {BOX} g</p>', a="6,000", slide="6 kg = ___ g"),
             high=dict(q=f'<p class="frame">4,500 g = {SBOX} kg {SBOX} g</p>', a="4 kg 500 g", slide="4,500 g = ___ kg ___ g")),
        dict(low=dict(q=f'How many lines of symmetry does a rectangle have?<p class="big">{BOX}</p>', a="2", slide="How many lines of symmetry does a rectangle have?"),
             high=dict(q=f'How many lines of symmetry does a regular hexagon have?<p class="big">{BOX}</p>', a="6", slide="How many lines of symmetry does a regular hexagon have?")),
        dict(low=dict(q=f'Rule: add 25.<p class="big">40, 65, 90, {BOX}</p>', a="115", slide="Rule: add 25. 40, 65, 90, ___"),
             high=dict(q=f'Rule: subtract 15.<p class="big">200, 185, 170, {SBOX}, {SBOX}</p>', a="155, 140", slide="Rule: subtract 15. 200, 185, 170, ___, ___")),
    ],
    prereq=[
        dict(q=f'<p class="big">24 ÷ 2 = {BOX}</p>', a="12", slide="24 ÷ 2 = ___"),
        dict(q=f'<p class="frame">1 one = {SBOX} tenths</p>', a="10", slide="1 one = ___ tenths"),
        dict(q=f'Use short division.{bus("96", 3, cell=40, fs=26)}', a="32", slide="96 ÷ 3 = ___ (short division)"),
    ],
    intro=dict(
        vocab=[("tenth", "0.1: one whole split into 10"), ("hundredth", "0.01: one whole split into 100"),
               ("exchange", "swap 1 one for 10 tenths")],
        svg=dpv([0, 1, 2], groups=2, labels="0.24 ÷ 2 = 0.12"),
        rule="Share each column into equal groups, starting with the biggest. Exchange what is left over. Keep the decimal point in line.",
        stem="I know ___ ÷ ___ = ___, so I also know ___ ÷ ___ = ___.",
    ),
    ido=[
        dict(prompt="24 ÷ 2 = 12. What is 2.4 ÷ 2? What is 0.24 ÷ 2?",
             svg=dpv([1, 2], cols=OT, groups=2, labels="2.4 ÷ 2"),
             work=S("2.4 ÷ 2 = □", "0.24 ÷ 2 = □"), a="1.2 and 0.12",
             notes="DO: Make 2.4 with 2 ones and 4 tenths. Share into 2 rows: 1 one and 2 tenths each. SAY: “2.4 ÷ 2 = 1.2.” “The number is 10 times smaller than 24, so the answer is 10 times smaller.” Then 0.24 ÷ 2 = 0.12."),
        dict(prompt="A plank is 3.96 m long. It is cut into 3 equal pieces. How long is each piece?",
             svg=dpv([1, 3, 2], groups=3),
             work=S("3.96 ÷ 3 = □ m"), a="1.32 m",
             notes="THINK ALOUD: “3 ones into 3 groups: 1 each. 9 tenths: 3 each. 6 hundredths: 2 each.” Point to one row: “1 one, 3 tenths, 2 hundredths: 1.32 m.”"),
        dict(prompt="Work out 5.28 ÷ 4. Exchange what is left over.",
             svg=bus("5.28", 4, "1.32", carries={2: "1"}),
             work=S("5.28 ÷ 4 = □"), a="1.32",
             notes="SAY: “5 ones ÷ 4 = 1, with 1 one left. Exchange it for 10 tenths: now 12 tenths. 12 ÷ 4 = 3. 8 hundredths ÷ 4 = 2.” “The point goes straight up into the answer.”"),
    ],
    wedo=[
        dict(prompt="Work out 4.08 ÷ 4.",
             svg=dpv([4, 0, 8], per_row=4, gap=34, r=15),
             work=S("4.08 ÷ 4 = □"), a="1.02",
             notes="Partners share the counters into 4 rows. ASK: “How many tenths in each group?” None. “Write 0 to hold the place: 1.02, not 1.2.”"),
        dict(prompt="Work out 6.45 ÷ 3 with short division.",
             svg=bus("6.45", 3),
             work=S("6.45 ÷ 3 = □"), a="2.15",
             notes="Partners: “6 ÷ 3 = 2. Point up. 4 ÷ 3 = 1 r 1: exchange. 15 ÷ 3 = 5.” 2.15."),
        dict(prompt="Work out 4.2 ÷ 4. Exchange the tenths left over for hundredths.",
             svg=bus("4.20", 4),
             work=S("4.2 ÷ 4 = □"), a="1.05",
             notes="ASK: “2 tenths ÷ 4?” 0, with 2 left. “Exchange 2 tenths for 20 hundredths. 4.2 has 0 hundredths, so the hundredths column is there to use: 4.2 = 4.20.” 20 ÷ 4 = 5. Answer 1.05."),
        dict(prompt="36 ÷ 6 = 6. Use this to complete.",
             work=S("3.6 ÷ 6 = □", "0.36 ÷ 6 = □"), a="0.6 and 0.06",
             notes="ASK: “3.6 is 10 times smaller than 36. So the answer is?” 0.6. “0.36 is 100 times smaller.” 0.06."),
    ],
    youdo=[
        dict(stars=1, prompt="Share the counters into 3 equal groups. 3.9 ÷ 3 = ?",
             svg=dpv([3, 9], cols=OT),
             work=S("3.9 ÷ 3 = □"), a="1.3"),
        dict(stars=1, prompt="Complete the divisions.",
             work=S("54 ÷ 6 = □ &nbsp;&nbsp; 5.4 ÷ 6 = □", "72 ÷ 9 = □ &nbsp;&nbsp; 0.72 ÷ 9 = □"), a="9, 0.9. 8, 0.08."),
        dict(stars=1, prompt="Share the counters into 4 equal groups. 8.4 ÷ 4 = ?",
             svg=dpv([8, 4], cols=OT, per_row=4, gap=32, r=14),
             work=S("8.4 ÷ 4 = □"), a="2.1"),
        dict(stars=2, prompt="Use short division: 13.2 ÷ 6",
             svg=bus("13.2", 6), work=S("13.2 ÷ 6 = □"), a="2.2"),
        dict(stars=2, prompt="Use short division: 25.6 ÷ 8",
             svg=bus("25.6", 8), work=S("25.6 ÷ 8 = □"), a="3.2"),
        dict(stars=2, prompt="Use short division: 18.48 ÷ 6",
             svg=bus("18.48", 6), work=S("18.48 ÷ 6 = □"), a="3.08"),
        dict(stars=3, prompt="Joud says: “4.12 ÷ 2 = 2.6.” Is Joud correct? Explain.",
             work=yes_no() + lines(2), a="No. 4.12 ÷ 2 = 2.06. 1 tenth ÷ 2 = 0 tenths with 1 left, so a 0 holds the tenths place."),
        dict(stars=3, prompt="5 friends share $9.75 equally. How much does each friend get?",
             svg=bus("9.75", 5), work=S("Each friend gets $□"), a="$1.95"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 7.32 ÷ 3 using short division.",
             svg=bus("7.32", 3), work=S("7.32 ÷ 3 = □"), a="2.44"),
        dict(wide=True, prompt="8.24 ÷ 4 = 2.06. What is 82.4 ÷ 4? How do you know?",
             work=S("82.4 ÷ 4 = □") + lines(1), a="20.6. 82.4 is 10 times bigger than 8.24, so the answer is 10 times bigger."),
    ],
)

# ---------- Guide D (Y6 Spr B3 Step 8), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y6 · Spring · Block 3 · Step 8 · Divide decimals by integers"
L["guide_url"] = "https://drive.google.com/file/d/11cAw9SjFX29fFX3Zy4Ju8Mk335LX1yO7/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Divide a decimal by a whole number by sharing each column (ones, tenths, hundredths) into equal groups, exchanging what is left over, with the decimal point lined up. “I know ___ ÷ ___ = ___, so I also know ___ ÷ ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> an empty column needs a 0 to hold the place (4.08 ÷ 4 = 1.02, not 1.2). The point goes straight up.</div>
<h4>Key model</h4><p>Place value counters shared into rows → short division on squared paper.</p>
<h4>Avoid</h4><p>Short division before the counters make sense. Saying “move the point”: the point stays and lines up.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, measurement, geometry, number patterns.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>24 ÷ 2 = 12.</li><li>1 one = 10 tenths.</li><li>96 ÷ 3 = 32 by short division.</li></ul>
<div class="dnm"><b>Gate:</b> students must know 1 one = 10 tenths and use short division with whole numbers. If not, run the instructional assistant Pre-teach with counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tenth</b> = 0.1</li><li><b>hundredth</b> = 0.01</li><li><b>exchange</b> = swap 1 one for 10 tenths (or 1 tenth for 10 hundredths)</li></ul>
<h4>Routine</h4><p>Make it with counters → share the biggest column → exchange leftovers → next column → read one group.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>24 ÷ 2 → 2.4 ÷ 2 → 0.24 ÷ 2: 10 times smaller.</li><li>3.96 ÷ 3: share each column, no exchange.</li><li>5.28 ÷ 4: exchange 1 one for 10 tenths.</li></ol>
<h4>Watch for</h4><ul><li><b>Leftover ignored:</b> “1 one is left. Exchange it for 10 tenths.”</li><li><b>Point in the wrong place:</b> “Take the point straight up into the answer.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the column and shares. Partner B says what is left and exchanges. Swap.</p>
<h4>Watch for</h4><ul><li><b>1.2 for 4.08 ÷ 4:</b> “No tenths in each group: write 0.”</li><li><b>Stops at a remainder:</b> “Exchange the tenths left over for hundredths: 2 tenths = 20 hundredths.”</li></ul>
<h4>If stuck</h4><p>Back to counters: “Make 4.2. Share into 4 rows.”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Place value counters and squared paper on every desk.</p>
<h4>Skip if overloaded</h4><p>Protect: sharing with counters and short division without exchange. Leave ★★★ until exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7.32 ÷ 3 = 2.44. Shows: exchange with the point lined up.</li><li>82.4 ÷ 4 = 20.6. Shows: scales the answer by 10.</li></ul>
<h4>Show call</h4><p>Show two answers to 6.12 ÷ 3: 2.4 and 2.04. “Which is right? Why does the zero matter?” (2.04)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I know ___ ÷ ___ = ___, so I also know ___ ÷ ___ = ___.” “___ shared into ___ equal groups is ___ each.” “I exchange 1 ___ for 10 ___.”</p><h4>Support</h4><p>Place value counters, a place value chart, squared paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow fraction strips and a number line.")
for p, g in zip(L["prereq"], [
    _gd(point="Divide a 2-digit number.", say="“Share 2 tens and 4 ones into 2 groups.”",
        ell="Frame: “24 shared into 2 groups is 12.”", tier2="Base 10 blocks into 2 rows.",
        watch="Writing 14. “Share the tens: 1 each. The ones: 2 each.”",
        stuck="Gate: if sharing is weak, run the instructional assistant Pre-teach with counters first."),
    _gd(point="1 one = 10 tenths.", say="“How many tenths make 1 whole?”",
        ell="Teach “tenth”: 1 whole cut into 10.", tier2="Show a 1 counter swapped for ten 0.1 counters.",
        watch="Writing 100. “Tenths: 10. Hundredths: 100.”"),
    _gd(point="Short division with whole numbers.", say="“9 tens ÷ 3? 6 ones ÷ 3?”",
        ell="Frame: “9 divided by 3 is 3.”", tier2="Place value counters for 96.",
        watch="Writing the answer under the line. “The answer goes on top.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Share each column into equal groups. Exchange leftovers. Keep the point in line.",
                       ell="Pre-teach 3 words: tenth, hundredth, exchange. Act out exchange: give 1, get 10.",
                       student="“I know ___ ÷ ___ = ___, so I also know ___ ÷ ___ = ___.” “___ shared into ___ equal groups is ___ each.” Choral, partner, alone.",
                       tier2="Counters and a place value chart on the desk. One column at a time.")
for p, g in zip(L["ido"], [
    _gd(point="10 times smaller number, 10 times smaller answer.", say="“2.4 is 10 times smaller than 24.”",
        student="“I know 24 ÷ 2 = 12, so I also know 2.4 ÷ 2 = 1.2.”",
        steps="1. 24 ÷ 2 = 12. 2. 2.4 is 10 times smaller. 3. So 1.2. 4. Then 0.12.",
        ell="Point to each column as you say “ones”, “tenths”.", tier2="Counters: share 2 ones and 4 tenths.",
        watch="Writing 12 for 2.4 ÷ 2. “Is 12 bigger than 2.4? Check the place value.”"),
    _gd(point="Share each column: 1.32 m.", say="“Ones first, then tenths, then hundredths.”",
        student="“3.96 shared into 3 equal groups is 1.32 each.”",
        steps="1. 3 ones ÷ 3 = 1. 2. 9 tenths ÷ 3 = 3. 3. 6 hundredths ÷ 3 = 2.",
        ell="Teach “equal pieces”. Gesture cutting.", tier2="Counters on the chart, 3 rows.",
        watch="Writing 1.3 or 132. “Read one row: 1 one, 3 tenths, 2 hundredths.”"),
    _gd(point="Exchange the leftover one for 10 tenths.", say="“1 one left: exchange for 10 tenths.”",
        student="“I exchange 1 one for 10 tenths.”",
        steps="1. 5 ÷ 4 = 1 r 1. 2. Exchange: 12 tenths. 3. 12 ÷ 4 = 3. 4. 8 ÷ 4 = 2.",
        ell="Act it out: hand over 1, take back 10.", tier2="Counters: really swap the 1 for ten 0.1s.",
        watch="Ignoring the leftover (1.22). “What happened to the 1 left over?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="0 holds the tenths place: 1.02.", say="“How many tenths in each group?”",
        ell="Frame: “There are no tenths, so I write 0.”", tier2="Counters: share 4 ones and 8 hundredths into 4 rows.",
        watch="Writing 1.2. “Where are the 2 hundredths? Hold the tenths with 0.”"),
    _gd(point="Short division with one exchange: 2.15.", say="“4 ÷ 3 = 1, 1 left. Exchange.”",
        ell="Partners say each step aloud.", tier2="Counters alongside the written method.",
        watch="Point in the wrong place. “Point straight up.”"),
    _gd(point="Exchange leftover tenths for hundredths: 1.05.", say="“2 tenths left: exchange them for 20 hundredths.”",
        ell="Teach “the same as”.", tier2="Swap 2 tenths for 20 hundredths with counters.",
        watch="Stopping at 1.0 r 2. “Exchange the 2 tenths into hundredths.”"),
    _gd(point="Use a known fact, then scale.", say="“10 times smaller, so the answer is?”",
        ell="Frame: “3.6 is 10 times smaller than 36.”", tier2="Place value chart: slide 36 one place right.",
        watch="Writing 6 again. “3.6 is not 36.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Share ones, then tenths, into 3 groups.",
        steps="1. 3 ones into 3 groups: 1 each. 2. 9 tenths into 3: 3 each. 3. Read one group: 1.3.",
        tell="“Share the ones first. Then the tenths.”",
        ell="Frame: “3.9 shared into 3 groups is 1.3.”", tier2="Real counters on the chart.",
        watch="Writing 13. “Is the 3 ones or tenths?”"),
    _gd(point="Known fact, then 10 or 100 times smaller.",
        steps="1. Do the whole-number fact. 2. How many times smaller? 3. Move the digits.",
        tell="“Look out: 0.72 is 100 times smaller than 72.”",
        ell="Frame: “5.4 is 10 times smaller, so ___.”", tier2="Place value chart for each answer.",
        watch="0.8 for 0.72 ÷ 9. “100 times smaller: 0.08.”"),
    _gd(point="Share 8 ones and 4 tenths into 4 groups.",
        steps="1. 8 ones ÷ 4 = 2. 2. 4 tenths ÷ 4 = 1. 3. 2.1.",
        tell="“Each group gets the same from each column.”",
        ell="Frame: “8.4 shared into 4 groups is ___.”", tier2="Counters into 4 rows.",
        watch="Writing 2.4 or 21. “Read one row.”"),
    _gd(point="★★ Exchange: 13 ÷ 6 = 2 r 1.",
        steps="1. 13 ones ÷ 6 = 2 r 1. 2. Exchange: 12 tenths. 3. 12 ÷ 6 = 2. 4. 2.2.",
        tell="“Look at the first two digits: 13. Point straight up.”",
        ell="Say each step: “13 divided by 6 is 2, 1 left.”", tier2="Give the answer grid with the point placed.",
        watch="Writing 0.2 for the tenths. “1 left: exchange to 12 tenths.”"),
    _gd(point="★★ Exchange: 25 ÷ 8 = 3 r 1.",
        steps="1. 25 ÷ 8 = 3 r 1. 2. Exchange: 16 tenths. 3. 16 ÷ 8 = 2. 4. 3.2.",
        tell="“Use the 8 times table. Look out for the leftover.”",
        ell="Frame: “I exchange 1 one for 10 tenths.”", tier2="Times table square: the 8 row.",
        watch="Writing 3.6 or 3 r 1. “Did you exchange the 1 left over?”"),
    _gd(point="★★ 0 placeholder: 3.08.",
        steps="1. 18 ÷ 6 = 3. 2. 4 tenths ÷ 6 = 0 r 4. 3. Exchange: 48 hundredths. 4. 48 ÷ 6 = 8.",
        tell="“If a column does not share, write 0 and exchange.”",
        ell="Frame: “There are 0 tenths, so I write 0.”", tier2="Counters for the tenths and hundredths.",
        watch="Writing 3.8. “How many tenths in each group? 0.”"),
    _gd(point="★★★ Spot the missing 0: 2.06.",
        steps="1. 4 ÷ 2 = 2. 2. 1 tenth ÷ 2 = 0 r 1. 3. 12 hundredths ÷ 2 = 6. 4. 2.06.",
        tell="“Check every column. Is a 0 needed?”",
        ell="Frame: “Joud is not correct because ___.”", tier2="Counters: share 4.12 into 2 rows.",
        watch="Agreeing with Joud. “2.6 × 2 = 5.2, not 4.12.”", reveals="Understands placeholders. Skip if overloaded."),
    _gd(point="★★★ Share money: $1.95.",
        steps="1. 9 ÷ 5 = 1 r 4. 2. 47 dimes ÷ 5 = 9 r 2. 3. 25 cents ÷ 5 = 5.",
        tell="“Money has 2 decimal places. Keep the point in line.”",
        ell="Teach “share equally” and “dollars, dimes, cents”.", tier2="Play money: $1 bills, dimes, pennies.",
        watch="Writing $1.9. “Money needs 2 places: $1.95.”", reveals="Divides money with exchange. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="7.32 ÷ 3 = 2.44 with two exchanges.", reveals="Divides with exchange, point aligned.",
        ell="Read it aloud. Point to the grid.", tier2="Counters allowed. No other help.",
        watch="2.4 or 24.4. Note it: re-teach exchange with counters."),
    _gd(point="82.4 is 10 times 8.24, so 20.6.", reveals="Scales the answer by 10.",
        ell="Read it aloud. Teach “how do you know?” = explain.", tier2="Allow a place value chart.",
        watch="Writing 2.06 again. Note it: re-teach 10 times bigger."),
]): p["guide"] = g


# ---------- Upgrade (year batch yb25, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money (QR, not
# US money), test formats (true or false, multiple choice), a multi-step money problem with grid paper beside it.
from defs._yb25 import up, mc, tf_rows, split_frames
FR = lambda t: f'<p class="frame">{t}</p>'
NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'
L["youdo"][1] = dict(stars=1, wide=True, prompt="Circle True or False.",
                     work=tf_rows("5.4 ÷ 6 = 0.9", "0.72 ÷ 9 = 0.8", "3.6 ÷ 4 = 0.9"),
                     a="True (54 ÷ 6 = 9), False (0.72 ÷ 9 = 0.08), True (36 ÷ 4 = 9)",
                     guide=_gd(point="★ Use the whole-number fact, then keep the place value: 72 hundredths ÷ 9 = 8 hundredths = 0.08.",
                               steps="1. Find the fact: 54 ÷ 6 = 9. 2. 54 tenths ÷ 6 = 9 tenths = 0.9. 3. Compare. 4. Circle.",
                               tell="“Say the number in tenths or hundredths first.”",
                               ell="Frame: “___ hundredths ÷ 9 = ___ hundredths.”", tier2="Place value counters: share 72 hundredths into 9 groups.",
                               watch="Circling True for 0.72 ÷ 9 = 0.8. Response: “0.72 is 72 hundredths. 8 what?”"))
L["youdo"][5] = dict(stars=2, prompt="Find 18.48 ÷ 6. Circle the answer.", work=mc(["3.8", "3.08", "30.8", "3.008"]), a="b) 3.08",
                     guide=_gd(point="★★ Short division: 18 ÷ 6 = 3, 4 tenths ÷ 6 = 0 r 4, 48 hundredths ÷ 6 = 8: 3.08.",
                               steps="1. 18 ÷ 6 = 3. 2. 4 tenths ÷ 6 = 0, exchange 4 tenths. 3. 48 hundredths ÷ 6 = 8. 4. 3.08. 5. Circle b).",
                               tell="“Estimate: 18 ÷ 6 = 3, so the answer is about 3.”",
                               ell="Read the choices aloud. Frame: “18.48 ÷ 6 = ___.”", tier2="Squared paper with the decimal point column shaded.",
                               watch="Circling 3.8 (missed the 0 in the tenths). Response: “4 tenths ÷ 6: how many? Write 0.”"))
L["youdo"][7] = dict(stars=3, prompt="5 friends share QR 9.75 equally. Each friend spends QR 0.80. How much does each friend have left?",
                     work=FR(f"Each share: {NW('QR ' + BOX)}") + FR(f"Left: {NW('QR ' + BOX)}"), multistep=True,
                     a="9.75 ÷ 5 = QR 1.95. 1.95 − 0.80 = QR 1.15 left",
                     guide=_gd(point="★★★ Two steps: divide to find each share (9.75 ÷ 5 = 1.95), then subtract what is spent: QR 1.15.",
                               steps="1. 9.75 ÷ 5: 9 ÷ 5 = 1 r 4. 2. 47 tenths ÷ 5 = 9 r 2. 3. 25 hundredths ÷ 5 = 5. 4. QR 1.95. 5. 1.95 − 0.80 = 1.15.",
                               tell="“2 steps: share first. Then take away.”",
                               ell="Teach “share equally” and “left”. Frame: “Each friend has QR ___ left.”",
                               tier2="Play money: QR 1 notes and 0.25, 0.10 and 0.05 coins.",
                               watch="Writing QR 1.9 (money needs 2 places) or stopping at QR 1.95. Response: “What do they spend? What is left?”",
                               reveals="Multi-step money problem with decimal division."))
up(L,
   warm4=[
       dict(q='<p class="big">8 × 6 =</p>', a="48", slide="8 × 6 = ___", strand="Multiply", when="fluency", calc=True),
       dict(q='<p class="big">⅖ + ⅕ =</p>', a="⅗", slide="⅖ + ⅕ = ___", strand="Fractions", when="last week", calc=True),
       dict(q=f'How many minutes from 3:45 to 4:20?<p class="frame">{BOX} minutes</p>', a="35 minutes",
            slide="How many minutes from 3:45 to 4:20?", strand="Time", when="last month"),
       dict(q=f'A square has sides of 7 cm. Find the perimeter.<p class="frame">{BOX} cm</p>', a="28 cm",
            slide="A square has sides of 7 cm. Find the perimeter.", strand="Measurement", when="last term"),
   ],
   student_intro="In this lesson we will divide decimals by whole numbers. We share one place at a time.",
   strands=["multiply facts", "fractions", "time", "measurement"],
   tier2="Read each box aloud. Allow a multiplication chart, fraction strips, a clock and a drawing of the square.",
   learn_intro="In this part we learn 3 words: tenth, hundredth and exchange.",
   prereq=["In this problem we recall a division fact.", "In this problem we exchange 1 one for tenths.",
           "In this problem we use short division."],
   ido=["In this problem we use 24 ÷ 2 to divide decimals.", "In this problem we cut a 3.96 m plank into 3 pieces.",
        "In this problem we divide 5.28 by 4 with an exchange."],
   wedo=["In this problem we divide 4.08 by 4.", "In this problem we divide 6.45 by 3 with short division.",
         "In this problem we divide 4.2 by 4 and exchange tenths.", "In this problem we use 36 ÷ 6 to divide decimals."],
   youdo=["In this problem we share counters into 3 groups.", "In this problem we decide true or false.",
          "In this problem we share counters into 4 groups.", "In this problem we divide 13.2 by 6.",
          "In this problem we divide 25.6 by 8.", "In this problem we choose the answer to 18.48 ÷ 6.",
          "In this problem we check what Joud says.", "In this problem we find the money each friend has left."],
   exit=["In this problem we divide 7.32 by 3.", "In this problem we use 8.24 ÷ 4 to find 82.4 ÷ 4."])
split_frames(L)
L["ido"][1]["work"] = FR("3.96 ÷ 3") + FR(f"= {BOX} m")


# ---------- qw7 (27 Nov): every problem's tools pre-loaded + a visual / concrete support card; warm-up guides ----------
import json as _json, html as _html, re as _re


def _sup(L, S):
    """S: {part: [(tools, concrete, visual, say), ...]} one per problem. Tools row first, support card last (def-only)."""
    for sec, lst in S.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, (tools, conc, vis, say) in zip(L[sec], lst):
            g0 = p.get("guide", "")
            g = _re.sub(r'^<div class="gtools"[^>]*></div>', '', str(g0))
            g = (f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g
                 + _gd(support=dict(concrete=conc, visual=vis, say=say, tools=tools)))
            ng = type(g0)(g) if isinstance(g0, str) else g
            if hasattr(g0, "kw"): ng.kw = dict(g0.kw, tools=tools, support=dict(concrete=conc, visual=vis, say=say, tools=tools))
            p["guide"] = ng


PV = lambda d, cols=("O", "t", "h"): {"k": "pvchart", "cols": list(cols), "digits": d}
SH = lambda total, groups, ans, unit="": {"k": "barmodel", "mode": "share", "total": total, "groups": groups, "each": "?", "answer": ans, **({"unit": unit} if unit else {})}
COL = lambda op, a, b, **k: {"k": "column", "op": op, "a": a, "b": b, **k}
_sup(L, {
    "prereq": [
        ([COL("÷", 24, 2, layout="short"), {"k": "bundles", "tens": 2, "ones": 4}],
         ["Show 24 with 2 ten rods and 4 cubes.", "Share into 2 rows: 1 rod and 2 cubes each.", "Each row is 12."],
         ["Draw 2 circles.", "Draw 1 ten and 2 ones in each circle: 12."], "“We share the tens, then the ones. Each group gets 12.”"),
        ([PV(1, ("O", "t")), {"k": "decimalgrid", "grid": 10, "shaded": 10, "show": "hidden"}],
         ["Put a 1 counter in the ones column.", "Exchange it for 0.1 counters.", "Count them: 10 tenths."],
         ["Shade a strip cut into 10 equal parts.", "All 10 parts make 1 whole."], "“1 whole cut into 10 equal parts: 10 tenths make 1 one.”"),
        ([COL("÷", 96, 3, layout="short"), PV(96, ("T", "O"))],
         ["Show 96: 9 tens and 6 ones.", "Share the 9 tens into 3 rows: 3 each.", "Share the 6 ones: 2 each. 32."],
         ["Draw 3 circles.", "Put 3 tens and 2 ones in each."], "“Short division is sharing one column at a time.”"),
    ],
    "ido": [
        ([PV(2.4, ("O", "t")), SH(2.4, 2, 1.2)],
         ["Show 2.4: 2 ones, 4 tenths.", "Share into 2 rows: 1 one and 2 tenths each: 1.2.", "Show 0.24 and share again: 0.12."],
         ["Draw a bar of 2.4 cut into 2 equal parts.", "Each part is 1.2. Do the same for 0.24."], "“The same digits as 24 ÷ 2, but tenths and hundredths, so the answer is 10 times smaller.”"),
        ([PV(3.96), SH(3.96, 3, 1.32, "m")],
         ["Show 3.96 with counters.", "Share each column into 3 rows: ones, tenths, hundredths.", "Read one row: 1.32."],
         ["Draw a 3.96 m bar cut into 3 equal pieces.", "Label each piece 1.32 m."], "“Each piece gets 1 one, 3 tenths and 2 hundredths.”"),
        ([PV(5.28), SH(5.28, 4, 1.32)],
         ["Show 5.28. Share the 5 ones into 4 rows: 1 each, 1 left.", "Exchange the 1 one for 10 tenths: 12 tenths.", "Share 12 tenths, then 8 hundredths: 1.32."],
         ["Draw 4 circles.", "Write 1, then 0.3, then 0.02 in each: 1.32."], "“A one we cannot share becomes 10 tenths. Nothing is lost.”"),
    ],
    "wedo": [
        ([PV(4.08), SH(4.08, 4, 1.02)],
         ["Show 4.08: 4 ones, 0 tenths, 8 hundredths.", "Share into 4 rows: 1 one, 0 tenths, 2 hundredths.", "Read one row: 1.02."],
         ["Draw a place value chart with 4 rows.", "Write 0 in the empty tenths."], "“No tenths in each group. The 0 holds the tenths place.”"),
        ([PV(6.45), SH(6.45, 3, 2.15)],
         ["Show 6.45. Share 6 ones into 3 rows: 2 each.", "Share 4 tenths: 1 each, 1 left. Exchange it: 15 hundredths.", "Share 15 hundredths: 5 each. 2.15."],
         ["Draw a bar of 6.45 cut into 3 equal parts.", "Each part is 2.15."], "“We exchange the tenth that is left for 10 hundredths.”"),
        ([PV(4.2), SH(4.2, 4, 1.05)],
         ["Show 4.2. Share 4 ones into 4 rows: 1 each.", "2 tenths cannot share into 4. Exchange for 20 hundredths.", "Share 20 hundredths: 5 each. 1.05."],
         ["Draw 4 circles. Write 1 in each.", "Split 20 hundredths: 0.05 in each."], "“4.2 is the same as 4.20. The hundredths are there to use.”"),
        ([PV(3.6, ("O", "t")), SH(3.6, 6, 0.6)],
         ["Show 36 tenths: 3 ones exchanged for 30 tenths, plus 6 tenths.", "Share into 6 rows: 6 tenths each: 0.6.", "Do the same with 36 hundredths: 0.06."],
         ["Bar of 3.6 cut into 6 equal parts.", "Each part is 0.6."], "“36 tenths ÷ 6 = 6 tenths. 36 hundredths ÷ 6 = 6 hundredths.”"),
    ],
    "youdo": [
        ([PV(3.9, ("O", "t")), SH(3.9, 3, 1.3)],
         ["Show 3 ones and 9 tenths.", "Share into 3 rows.", "Read one row: 1 one, 3 tenths."],
         ["Draw 3 circles.", "Write 1 and 0.3 in each: 1.3."], "“Each group gets 1 one and 3 tenths.”"),
        ([PV(0.72), SH(0.72, 9, 0.08), {"k": "multchart", "col": 9, "hit": [8, 9]}],
         ["Show 0.72: 7 tenths, 2 hundredths.", "Exchange the 7 tenths: 72 hundredths.", "Share into 9 rows: 8 hundredths each."],
         ["Write each one in tenths or hundredths: 54 tenths, 72 hundredths, 36 tenths.", "Use the fact, then the unit."], "“72 hundredths ÷ 9 = 8 hundredths. That is 0.08, not 0.8.”"),
        ([PV(8.4, ("O", "t")), SH(8.4, 4, 2.1)],
         ["Show 8 ones and 4 tenths.", "Share into 4 rows: 2 ones and 1 tenth each.", "Read one row: 2.1."],
         ["Draw 4 circles.", "Write 2 and 0.1 in each."], "“Share each column. Every group gets the same.”"),
        ([PV(13.2, ("T", "O", "t")), SH(13.2, 6, 2.2)],
         ["Show 13.2. Exchange the 1 ten for 10 ones: 13 ones.", "Share 13 ones into 6 rows: 2 each, 1 left.", "Exchange: 12 tenths. Share: 2 each. 2.2."],
         ["Bar of 13.2 cut into 6 equal parts.", "Each part is 2.2."], "“13 ones ÷ 6 = 2, 1 left. The 1 left becomes 10 tenths.”"),
        ([PV(25.6, ("T", "O", "t")), SH(25.6, 8, 3.2), {"k": "multchart", "col": 8}],
         ["Show 25.6: 25 ones and 6 tenths.", "Share 25 ones into 8 rows: 3 each, 1 left.", "Exchange: 16 tenths. Share: 2 each. 3.2."],
         ["Bar of 25.6 cut into 8 equal parts.", "Each part is 3.2."], "“3 eights is 24. 1 one is left: exchange it for 10 tenths.”"),
        ([PV(18.48, ("T", "O", "t", "h")), SH(18.48, 6, 3.08)],
         ["Show 18.48: 18 ones, 4 tenths, 8 hundredths.", "Share 18 ones into 6 rows: 3 each.", "4 tenths cannot share: exchange for 40 hundredths. 48 ÷ 6 = 8."],
         ["Draw 6 circles. Write 3, 0 tenths, 0.08 in each.", "Read one: 3.08."], "“No tenths in each group, so 0 holds the place: 3.08.”"),
        ([PV(4.12), SH(4.12, 2, 2.06)],
         ["Show 4.12. Share into 2 rows: 2 ones each.", "1 tenth cannot share: exchange for 10 hundredths: 12 hundredths.", "6 hundredths each: 2.06."],
         ["Draw 2 circles: 2, 0 tenths, 0.06 in each.", "Check Joud: 2.6 + 2.6 = 5.2, not 4.12."], "“Check by multiplying back: 2.06 × 2 = 4.12.”"),
        ([{"k": "coins", "bills": [5, 1, 1, 1, 1], "coins": [0.5, 0.25], "price": "QR 9.75", "grade": "Grade 5"}, SH(9.75, 5, 1.95, "QR"), COL("-", "1.95", "0.80")],
         ["Make QR 9.75 with notes and coins.", "Share into 5 piles; exchange notes for coins when needed: QR 1.95 each.", "Take away QR 0.80 from one pile: QR 1.15."],
         ["Bar of QR 9.75 cut into 5 equal parts: QR 1.95.", "Part-whole bar: 1.95 = 0.80 + ?"], "“First share. Then take away what each friend spends.”"),
    ],
    "exit": [
        ([PV(7.32), SH(7.32, 3, 2.44)],
         ["Show 7.32. Share 7 ones into 3 rows: 2 each, 1 left.", "Exchange: 13 tenths. Share: 4 each, 1 left.", "Exchange: 12 hundredths. Share: 4 each. 2.44."],
         ["Bar of 7.32 cut into 3 equal parts.", "Each part is 2.44."], "“Every leftover moves to the next column as 10 smaller units.”"),
        ([PV(82.4, ("T", "O", "t")), PV(8.24)],
         ["Show 8.24 and 82.4 on two charts.", "Each digit of 82.4 is one place left: 10 times bigger.", "So the answer 2.06 becomes 20.6."],
         ["Write 8.24 ÷ 4 = 2.06 under 82.4 ÷ 4 = ?", "Draw arrows: × 10 on both sides."], "“10 times bigger number, same groups, so 10 times bigger answer.”"),
    ],
})

_W = lambda intro, steps, point, ell, tier2, watch, tools, sup: _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch,
                                                                     tools=tools, support=dict(zip(("concrete", "visual", "say"), sup), tools=tools))
L["warm4_guides"] = [
    _W("In this box we multiply 8 × 6.", ["Think 8 groups of 6.", "Double 4 × 6 = 24.", "Write 48."],
       "8 × 6 is double 4 × 6, because 8 groups is 2 lots of 4 groups.", "Frame: “8 times 6 is ___.”", "Multiplication chart: column 6, down to row 8.",
       "Writing 46 or 54. Response: “4 sixes is 24. Double it.”", [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6}],
       (["Make 8 rows of 6 counters.", "Count in 6s: 6, 12 ... 48."], ["Draw an array 8 rows of 6.", "Split it into two 4 × 6 arrays: 24 + 24."], "“8 × 6 is 8 equal groups of 6.”")),
    _W("In this box we add fifths.", ["Look at the denominators: both fifths.", "Add the numerators: 2 + 1 = 3.", "Write 3 fifths."],
       "Fifths are the same size parts, so we count them: 2 fifths and 1 fifth is 3 fifths. The denominator stays 5.", "Frame: “2 fifths plus 1 fifth is ___ fifths.”",
       "Fraction strips in fifths.", "Writing 3 tenths (adding the denominators). Response: “Are the parts still fifths? Count the parts.”",
       [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "jumps": [[0, 0.4, "2 fifths"], [0.4, 0.6, "1 fifth"]]}],
       (["Take a strip of 5 equal parts.", "Shade 2 parts, then 1 more part.", "Count the shaded parts: 3 fifths."], ["Draw a bar in 5 equal parts.", "Shade 2, then 1: 3 of 5 parts."], "“We count fifths, like counting apples. The size of the part stays the same.”")),
    _W("In this box we find the time from 3:45 to 4:20.", ["Count on from 3:45 to 4:00: 15 minutes.", "Count on from 4:00 to 4:20: 20 minutes.", "Add: 35 minutes."],
       "We bridge to the hour because an hour has 60 minutes, not 100.", "Frame: “From 3:45 to 4:20 is ___ minutes.”", "A clock and a time number line.",
       "Writing 75 (4:20 − 3:45 as numbers). Response: “An hour is 60 minutes. Stop at 4:00 first.”",
       [{"k": "clock", "time": "3:45", "to": "4:20"}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[0, 15, "to 4:00"], [15, 35, "to 4:20"]]}],
       (["Set a clock to 3:45.", "Move the minute hand to 4:00: 15 minutes.", "Move on to 4:20: 20 more. 35 in all."], ["Draw a time line 3:45, 4:00, 4:20.", "Label the jumps 15 and 20."], "“Jump to the hour first, then on.”")),
    _W("In this box we find the perimeter of a square.", ["A square has 4 equal sides.", "Add 7 four times, or 4 × 7.", "Write 28 cm."],
       "Perimeter is the distance all the way around. A square has 4 sides of 7 cm.", "Frame: “The perimeter is ___ cm.”", "Draw the square and label all 4 sides 7 cm.",
       "Writing 49 (the area). Response: “Walk your finger around the edge. How many sides?”",
       [{"k": "grid", "cols": 9, "rows": 9}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}],
       (["Make a square with 4 sticks of 7 cm.", "Lay the sticks in a line and measure: 28 cm."], ["Draw a 7 by 7 square on grid paper.", "Write 7 on each side: 7 + 7 + 7 + 7 = 28."], "“Perimeter is all 4 sides added.”")),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G5 wave, 27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# pvchart barmodel column base10 decimalgrid (lesson order); word problems: barbuilder (planned) then barmodel. Support: (concrete_tool, visual_tool).
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "col": 6, "hit": [8, 6]}, {"k": "array", "rows": 8, "cols": 6}, {"k": "areamodel", "a": 6, "b": 8, "split": [[6], [5, 3]]}],
        [{"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "jumps": [[0, 0.4, "2 fifths"], [0.4, 0.6, "1 fifth"]]}, {"k": "fractionstrips", "dens": [1, 5], "shade": {"5": 3}}],
        [{"k": "clock", "time": "3:45", "to": "4:20"}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[0, 15, "to 4:00"], [15, 35, "to 4:20"]]}, {"k": "timeline", "start": "3:45", "end": "4:20", "ticks": 5}],
        [{"k": "grid", "cols": 9, "rows": 9}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": "?", "answer": 28, "unit": "cm"}, {"k": "array", "rows": 9, "cols": 9, "showTotal": True}],
    ],
    "prereq": [
        [{"k": "pvchart", "digits": "24", "cols": ["T", "O"]}, {"k": "column", "op": "÷", "a": 24, "b": 2, "layout": "short"}, {"k": "areamodel", "mode": "divide", "a": "?", "b": 2, "area": 24, "answer": 12}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 1}, {"k": "base10", "a": 1, "op": "show"}, {"k": "decimalgrid", "grid": 10, "shaded": 10, "show": "hidden"}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 96}, {"k": "column", "op": "÷", "a": 96, "b": 3, "layout": "short"}, {"k": "base10", "a": 96, "op": "show"}],
    ],
    "ido": [
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 2.4}, {"k": "barmodel", "mode": "share", "total": 2.4, "groups": 2, "each": "?", "answer": 1.2}, {"k": "column", "op": "÷", "a": "24", "b": "2", "mode": "steps"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.96}, {"k": "barmodel", "mode": "share", "total": 3.96, "groups": 3, "each": "?", "answer": 1.32, "unit": "m"}, {"k": "base10", "a": "3.96", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.28}, {"k": "barmodel", "mode": "share", "total": 5.28, "groups": 4, "each": "?", "answer": 1.32}, {"k": "base10", "a": "5.28", "op": "show", "whole": "flat"}],
    ],
    "wedo": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.08}, {"k": "barmodel", "mode": "share", "total": 4.08, "groups": 4, "each": "?", "answer": 1.02}, {"k": "base10", "a": "4.08", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.45}, {"k": "barmodel", "mode": "share", "total": 6.45, "groups": 3, "each": "?", "answer": 2.15}, {"k": "base10", "a": "6.45", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.2}, {"k": "barmodel", "mode": "share", "total": 4.2, "groups": 4, "each": "?", "answer": 1.05}, {"k": "base10", "a": "4.2", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 3.6}, {"k": "barmodel", "mode": "share", "total": 3.6, "groups": 6, "each": "?", "answer": 0.6}, {"k": "column", "op": "÷", "a": "36", "b": "6", "mode": "steps"}],
    ],
    "youdo": [
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 3.9}, {"k": "barmodel", "mode": "share", "total": 3.9, "groups": 3, "each": "?", "answer": 1.3}, {"k": "base10", "a": "3.9", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 0.72}, {"k": "barmodel", "mode": "share", "total": 0.72, "groups": 9, "each": "?", "answer": 0.08}, {"k": "base10", "a": "0.72", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["O", "t"], "digits": 8.4}, {"k": "barmodel", "mode": "share", "total": 8.4, "groups": 4, "each": "?", "answer": 2.1}, {"k": "base10", "a": "8.4", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 13.2}, {"k": "barmodel", "mode": "share", "total": 13.2, "groups": 6, "each": "?", "answer": 2.2}, {"k": "numberline", "from": 13, "to": 14, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [13.2]}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 25.6}, {"k": "barmodel", "mode": "share", "total": 25.6, "groups": 8, "each": "?", "answer": 3.2}, {"k": "numberline", "from": 25, "to": 26, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [25.6]}],
        [{"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 18.48}, {"k": "barmodel", "mode": "share", "total": 18.48, "groups": 6, "each": "?", "answer": 3.08}, {"k": "numberline", "from": 18.4, "to": 18.5, "step": 0.01, "decimals": 2, "labels": "ends", "marks": [18.48]}],
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.12}, {"k": "barmodel", "mode": "share", "total": 4.12, "groups": 2, "each": "?", "answer": 2.06}, {"k": "base10", "a": "4.12", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "digits": "1.95", "cols": ["O", "t", "h"]}, {"k": "barmodel", "mode": "share", "total": 9.75, "groups": 5, "each": "?", "answer": 1.95, "unit": "QR"}, {"k": "column", "op": "-", "a": "1.95", "b": "0.80"}],
    ],
    "exit": [
        [{"k": "pvchart", "cols": ["O", "t", "h"], "digits": 7.32}, {"k": "barmodel", "mode": "share", "total": 7.32, "groups": 3, "each": "?", "answer": 2.44}, {"k": "base10", "a": "7.32", "op": "show", "whole": "flat"}],
        [{"k": "pvchart", "cols": ["T", "O", "t"], "digits": 82.4}, {"k": "numberline", "from": 82, "to": 83, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [82.4]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "counters", "n": 48, "rows": 6}, {"k": "array", "rows": 8, "cols": 6}),
        ({"k": "fractionbar", "den": 5, "shaded": 3}, {"k": "numberline", "from": 0, "to": 1, "den": 5, "jumps": [[0, 0.4, "2 fifths"], [0.4, 0.6, "1 fifth"]]}),
        ({"k": "clock", "time": "3:45", "to": "4:20"}, {"k": "numberline", "from": 0, "to": 40, "step": 5, "jumps": [[0, 15, "to 4:00"], [15, 35, "to 4:20"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 7, "total": "?"}, {"k": "grid", "cols": 9, "rows": 9}),
    ],
    "prereq": [
        ({"k": "pvchart", "digits": "24", "cols": ["T", "O"]}, {"k": "column", "op": "÷", "a": 24, "b": 2, "layout": "short"}),
        ({"k": "pvchart", "cols": ["O", "t"], "digits": 1}, {"k": "decimalgrid", "grid": 10, "shaded": 10, "show": "hidden"}),
        ({"k": "pvchart", "cols": ["T", "O"], "digits": 96}, {"k": "column", "op": "÷", "a": 96, "b": 3, "layout": "short"}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "share", "total": 2.4, "groups": 2, "each": "?", "answer": 1.2}, {"k": "pvchart", "cols": ["O", "t"], "digits": 2.4}),
        ({"k": "barmodel", "mode": "share", "total": 3.96, "groups": 3, "each": "?", "answer": 1.32, "unit": "m"}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 3.96}),
        ({"k": "barmodel", "mode": "share", "total": 5.28, "groups": 4, "each": "?", "answer": 1.32}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 5.28}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "share", "total": 4.08, "groups": 4, "each": "?", "answer": 1.02}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.08}),
        ({"k": "barmodel", "mode": "share", "total": 6.45, "groups": 3, "each": "?", "answer": 2.15}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 6.45}),
        ({"k": "barmodel", "mode": "share", "total": 4.2, "groups": 4, "each": "?", "answer": 1.05}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.2}),
        ({"k": "barmodel", "mode": "share", "total": 3.6, "groups": 6, "each": "?", "answer": 0.6}, {"k": "pvchart", "cols": ["O", "t"], "digits": 3.6}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "share", "total": 3.9, "groups": 3, "each": "?", "answer": 1.3}, {"k": "pvchart", "cols": ["O", "t"], "digits": 3.9}),
        ({"k": "barmodel", "mode": "share", "total": 0.72, "groups": 9, "each": "?", "answer": 0.08}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 0.72}),
        ({"k": "barmodel", "mode": "share", "total": 8.4, "groups": 4, "each": "?", "answer": 2.1}, {"k": "pvchart", "cols": ["O", "t"], "digits": 8.4}),
        ({"k": "barmodel", "mode": "share", "total": 13.2, "groups": 6, "each": "?", "answer": 2.2}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 13.2}),
        ({"k": "barmodel", "mode": "share", "total": 25.6, "groups": 8, "each": "?", "answer": 3.2}, {"k": "pvchart", "cols": ["T", "O", "t"], "digits": 25.6}),
        ({"k": "barmodel", "mode": "share", "total": 18.48, "groups": 6, "each": "?", "answer": 3.08}, {"k": "pvchart", "cols": ["T", "O", "t", "h"], "digits": 18.48}),
        ({"k": "barmodel", "mode": "share", "total": 4.12, "groups": 2, "each": "?", "answer": 2.06}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 4.12}),
        ({"k": "coins", "bills": [5, 1, 1, 1, 1], "coins": [0.5, 0.25], "price": "QR 9.75", "grade": "Grade 5"}, {"k": "barmodel", "mode": "share", "total": 9.75, "groups": 5, "each": "?", "answer": 1.95, "unit": "QR"}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "share", "total": 7.32, "groups": 3, "each": "?", "answer": 2.44}, {"k": "pvchart", "cols": ["O", "t", "h"], "digits": 7.32}),
        ({"k": "pvchart", "cols": ["T", "O", "t"], "digits": 82.4}, {"k": "numberline", "from": 82, "to": 83, "step": 0.1, "decimals": 1, "labels": "ends", "marks": [82.4]}),
    ],
})
