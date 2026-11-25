"""G4 · Short division.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 7 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: place value counters in groups of the
divisor, the DMSB steps card (Divide, Multiply, Subtract, Bring down) and short division on squared paper with
place value headings and small red exchanged digits."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S
from defs._w09_g3g4 import says_t
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col
from defs._w07_g4 import bus, dmsb, pvc

TINY = lambda t: says_t("Tiny", t, w=330, fs=24)

L = dict(
    id="G4_Short_division", warm_h=30, check_h=46,
    tools=["pvchart", "counters", "multchart", "grid"],
    grade="Grade 4",
    title="Short division",
    ican="I can divide a 2-digit or 3-digit number by a 1-digit number using short division.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 5 · Spring Block 1 · Step 7",
    warm_domains=["Measure", "Fractions", "Time", "Money"],
    warm=[
        dict(low=dict(q=f'A rectangle is 10 cm long and 3 cm wide. What is its perimeter?<p class="big">{SBOX} cm</p>', a="26 cm", slide="A rectangle is 10 cm long and 3 cm wide. What is its perimeter?"),
             high=dict(q=f'A rectangle has a perimeter of 24 cm. It is 8 cm long. How wide is it?<p class="big">{SBOX} cm</p>', a="4 cm", slide="A rectangle has a perimeter of 24 cm. It is 8 cm long. How wide is it?")),
        dict(low=dict(q=f'How many eighths make 1 whole?<p class="big">{SBOX}</p>', a="8", slide="How many eighths make 1 whole? ___"),
             high=dict(q=f'How many quarters make 3 wholes?<p class="big">{SBOX}</p>', a="12", slide="How many quarters make 3 wholes? ___")),
        dict(low=dict(q=f'It is 9:35. What time will it be in 20 minutes?<p class="big">{SBOX}</p>', a="9:55", slide="It is 9:35. What time will it be in 20 minutes?"),
             high=dict(q=f'Art class ends at 9:35. It started 50 minutes earlier. When did it start?<p class="big">{SBOX}</p>', a="8:45", slide="Art class ends at 9:35. It started 50 minutes earlier. When did it start?")),
        dict(low=dict(q=f'4 nickels + 3 dimes =<p class="big">{SBOX}¢</p>', a="50¢", slide="4 nickels + 3 dimes = ___¢"),
             high=dict(q=f'Make 70¢ with exactly 4 coins. Which coins?{lines(1)}', a="2 quarters and 2 dimes", slide="Make 70¢ with exactly 4 coins. Which coins?")),
    ],
    prereq=[
        dict(q=f'<p class="big">24 ÷ 3 = {SBOX}</p>', a="8", slide="24 ÷ 3 = ___"),
        dict(q=f'<p class="big">1 hundred = {SBOX} tens</p>', a="10", slide="1 hundred = ___ tens"),
        dict(q=f'<p class="big">93 ÷ 3 = {SBOX}</p>', a="31 (90 ÷ 3 = 30 and 3 ÷ 3 = 1)", slide="93 ÷ 3 = ___"),
    ],
    intro=dict(
        vocab=[("short division", "a written way to divide, one place at a time"),
               ("greatest place", "the column on the left: start there"),
               ("exchange", "1 ten left over makes 10 ones in the next column")],
        svg=col(dmsb(), bus("51", 3, "17", {1: 2}), gap=18),
        rule="Start with the greatest place. Divide, Multiply, Subtract, Bring down: bring what is left to the next digit and write it small (exchange). Then do the next place.",
        stem="First I divide the ___. I exchange the ___ left over for ___. Then I divide the ___.",
    ),
    ido=[
        dict(prompt="69 ÷ 3", svg=row(pvc([6, 9], divisor=3), bus("69", 3), gap=40), a="2 groups of 3 tens, 3 groups of 3 ones: 69 ÷ 3 = 23",
             notes="SAY: 'How many groups of 3 tens? Count the rings: 2.' Write 2 in the tens column. 'How many groups of 3 ones? 3.' Write 3. SAY: 'D: 6 tens ÷ 3 = 2 tens. M: 2 × 3 = 6. S: 6 − 6 = 0. B: nothing to bring down.' Answer 23."),
        dict(prompt="742 ÷ 2", svg=bus("742", 2), a="7 ÷ 2 = 3 r 1, exchange: 14 ÷ 2 = 7, 2 ÷ 2 = 1. 742 ÷ 2 = 371",
             notes="THINK ALOUD with DMSB: 'D: 7 hundreds ÷ 2 = 3. M: 3 × 2 = 6. S: 7 − 6 = 1 hundred left. B: exchange it, write a small 1 before the 4: 14 tens.' 14 ÷ 2 = 7. 2 ÷ 2 = 1. Answer 371. CHECK: 371 × 2 = 742."),
        dict(prompt="624 ÷ 6", svg=bus("624", 6), a="6 ÷ 6 = 1, 2 ÷ 6 = 0 r 2, exchange: 24 ÷ 6 = 4. 624 ÷ 6 = 104",
             notes="SAY: '6 ÷ 6 = 1.' ASK: 'How many 6s in 2 tens?' (0.) SAY: 'Write 0 as a placeholder. Exchange 2 tens for 20 ones: 24.' 24 ÷ 6 = 4. Answer 104. Point: never skip the 0."),
    ],
    wedo=[
        dict(prompt="963 ÷ 3. Ring groups of 3 in each column.", svg=row(pvc([9, 6, 3], per_row=3), bus("963", 3), gap=30), a="3 groups of 3 hundreds, 2 groups of 3 tens, 1 group of 3 ones: 321",
             notes="Partners ring groups of 3 counters in each column, then count the rings: 3, 2, 1. Write each digit in its column: 321."),
        dict(prompt="756 ÷ 6", svg=bus("756", 6), a="7 ÷ 6 = 1 r 1, 15 ÷ 6 = 2 r 3, 36 ÷ 6 = 6. 756 ÷ 6 = 126",
             notes="Say DMSB together for each column. ASK: 'What is left after 7 ÷ 6?' (1 hundred.) 'Where does it go?' (Small 1 before the 5.) 15 ÷ 6 = 2 r 3. 36 ÷ 6 = 6."),
        dict(prompt="296 ÷ 4", svg=bus("296", 4), a="2 ÷ 4 = 0 r 2, 29 ÷ 4 = 7 r 1, 16 ÷ 4 = 4. 296 ÷ 4 = 74",
             notes="ASK: 'How many 4s in 2 hundreds?' (0.) 'What do we write?' (0 in the hundreds, then bring the 2 hundreds to the tens: 29 tens.) 29 ÷ 4 = 7 r 1. 16 ÷ 4 = 4. Answer 74."),
        dict(prompt="Tiny says 952 ÷ 4 = 210. Is Tiny right?", svg=row(bus("952", 4, "210", write=False), TINY("952 ÷ 4 = 210"), gap=30),
             work=yes_no() + f'<p class="frame">952 ÷ 4 = {BOX}</p>', a="No. Tiny did not exchange the remainders. 9 ÷ 4 = 2 r 1, 15 ÷ 4 = 3 r 3, 32 ÷ 4 = 8. 952 ÷ 4 = 238",
             notes="ASK: 'Check: 210 × 4 = 840. Is that 952?' SAY: '9 ÷ 4 = 2 with 1 hundred left. Tiny lost it.' Redo with exchanges: 238."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out 648 ÷ 2, one place at a time.",
             work=S("6 hundreds ÷ 2 = □ hundreds", "4 tens ÷ 2 = □ tens", "8 ones ÷ 2 = □ ones", "648 ÷ 2 = □"), a="3 · 2 · 4 · 324"),
        dict(stars=1, prompt="78 ÷ 3. Use the counters to help.", svg=row(pvc([7, 8], per_row=3), bus("78", 3), gap=30), a="7 ÷ 3 = 2 r 1, 18 ÷ 3 = 6. 78 ÷ 3 = 26"),
        dict(stars=1, prompt="484 ÷ 4", svg=bus("484", 4), a="121"),
        dict(stars=2, prompt="672 ÷ 4", svg=bus("672", 4), a="6 ÷ 4 = 1 r 2, 27 ÷ 4 = 6 r 3, 32 ÷ 4 = 8. 672 ÷ 4 = 168"),
        dict(stars=2, prompt="927 ÷ 9", svg=bus("927", 9), a="9 ÷ 9 = 1, 2 ÷ 9 = 0 r 2, 27 ÷ 9 = 3. 927 ÷ 9 = 103"),
        dict(stars=2, prompt="Write &lt;, &gt; or =.", work=f'<p class="big">525 ÷ 5 {SBOX} 312 ÷ 3</p>', svg=row(bus("525", 5), bus("312", 3), gap=40),
             a="525 ÷ 5 = 105 and 312 ÷ 3 = 104, so 525 ÷ 5 &gt; 312 ÷ 3"),
        dict(stars=3, prompt="Tiny says 618 ÷ 3 = 26. Find the mistake.", svg=row(TINY("618 ÷ 3 = 26"), bus("618", 3), gap=30),
             work=f'<p class="frame">The mistake is {BOX}</p><p class="frame">618 ÷ 3 = {BOX}</p>', a="Tiny missed the 0 in the tens: 1 ÷ 3 = 0 r 1. 618 ÷ 3 = 206"),
        dict(stars=3, prompt="Use each digit card once: 2, 4, 6, 8. Make a division with no remainder.",
             work=f'<p class="big">{SBOX}{SBOX}{SBOX} ÷ {SBOX} = {BOX}</p>' + lines(2),
             a="Many answers, for example 864 ÷ 2 = 432, 468 ÷ 2 = 234, 624 ÷ 8 = 78, 264 ÷ 8 = 33"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Work out 615 ÷ 5. Use short division.", svg=bus("615", 5), a="6 ÷ 5 = 1 r 1, 11 ÷ 5 = 2 r 1, 15 ÷ 5 = 3. 615 ÷ 5 = 123"),
        dict(wide=True, work=f'<p class="frame">In the hundreds place I write {SBOX}</p><p class="frame">552 ÷ 6 = {BOX}</p>',
             prompt="Work out 552 ÷ 6. What do you write in the hundreds place?", svg=bus("552", 6),
             a="0 (no 6s in 5 hundreds: exchange them for 50 tens). 55 ÷ 6 = 9 r 1, 12 ÷ 6 = 2. 552 ÷ 6 = 92"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 7 · Short division"
L["guide_url"] = "https://drive.google.com/file/d/13113q8k41Auzj2skZkXe-6o3tnque4gf/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Short division works one place at a time from the greatest place, using Divide, Multiply, Subtract, Bring down, and exchanging what is left into the next place: “I exchange the ___ left over for ___.”</p>
<div class="dnm"><b>Do not miss:</b> when a place cannot be divided, write 0 in the answer, then exchange. 624 ÷ 6 = 104, not 14.</div>
<h4>Key model</h4><p>Place value counters in groups of the divisor next to short division on squared paper. The DMSB card stays on the board.</p>
<h4>Avoid</h4><p>Starting from the ones. Writing the exchanged digit as a full-size digit.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: measure, fractions, time, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A division fact: 24 ÷ 3 = 8.</li><li>Exchange: 1 hundred = 10 tens.</li><li>Divide by partitioning: 93 ÷ 3 = 31.</li></ul>
<div class="dnm"><b>Gate:</b> if division facts are not secure, give a multiplication chart (read down the column).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>short division</b> = divide one place at a time</li><li><b>greatest place</b> = start on the left</li><li><b>exchange</b> = what is left moves to the next place</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 3 tens?”</li><li>“What is left? Where does it go?”</li><li>“D, M, S, B. Say it with me.”</li></ul>
<h4>Routine</h4><p>Divide, Multiply, Subtract, Bring down (exchange), then the next place. Check with multiplication.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>69 ÷ 3: counters, no exchange.</li><li>742 ÷ 2: exchange 1 hundred into tens.</li><li>624 ÷ 6: a 0 in the answer.</li></ol>
<h4>Watch for</h4><ul><li><b>Lost remainder:</b> “What is left? Write it small in front of the next digit.”</li><li><b>Missing 0:</b> “No 6s in 2 tens: write 0.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says D and M, partner B says S and B. Swap each column.</p>
<h4>Watch for</h4><ul><li><b>Tiny's 210:</b> “Check: 210 × 4 = 840.”</li><li><b>Writes 15 in the answer:</b> “One digit in each place.”</li><li><b>296 ÷ 4, stuck on 2 ÷ 4:</b> “No 4s in 2 hundreds: write 0, then bring the 2 to the tens.”</li></ul>
<h4>If stuck</h4><p>Back to counters: ring groups of the divisor, exchange one counter for 10 of the next place.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, place value charts and multiplication charts on the tables (read the chart down the column).</p>
<h4>Skip if overloaded</h4><p>Protect: short division with one exchange. Leave the ★★★ problems until two problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Ali's 236 marbles shared by himself and his 3 friends: 236 ÷ 4 = 59. Shows: finds the hidden divisor (4 people) and exchanges.</li><li>Extra Practice: 552 ÷ 6 = 92, with 0 in the hundreds place. Shows: the placeholder 0 when the first digit is smaller than the divisor.</li></ul>
<h4>Show call</h4><p>“Is 856 ÷ 4 = 214? How do you know?” (Check: 214 × 4 = 856.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“First I divide the ___.” “I exchange the ___ left over for ___.” “Then I divide the ___.”</p><h4>Support</h4><p>DMSB card, counters, multiplication chart, squared paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins, a clock and a ruler ready.")
L["learn_guide"] = _gd(point="Divide one place at a time from the greatest place. Exchange what is left.",
                       ell="Pre-teach 3 words: short division, greatest place, exchange. Gesture DMSB with four fingers.",
                       student="“First I divide the tens. I exchange the 2 tens left over for 20 ones. Then I divide the ones.” Rehearse: choral, partner, alone.",
                       tier2="DMSB card on every desk. Counters for the first problems.")
for p, g in zip(L["prereq"], [
    _gd(point="Recall a division fact.", say="“How many 3s make 24?”",
        ell="Frame: “24 divided by 3 is ___.”", tier2="Multiplication chart: find 24 in the 3s column.",
        watch="Writing 21 (subtracting). Response: “How many groups of 3?”"),
    _gd(point="Exchange between places.", say="“1 hundred is how many tens?”",
        ell="Frame: “1 hundred equals ___ tens.”", tier2="Swap a hundred flat for ten rods.",
        watch="Writing 100. Response: “How many tens, not how many ones.”",
        stuck="Gate: if exchange is not secure, model it with base 10 first."),
    _gd(point="Divide each place.", say="“9 tens ÷ 3 and 3 ones ÷ 3.”",
        ell="Frame: “90 divided by 3 is ___.”", tier2="Counters on a place value chart.",
        watch="Writing 13. Response: “9 tens ÷ 3 is 3 tens.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count the rings in each column.", say="“How many groups of 3 tens?”",
        student="“First I divide the tens. Then I divide the ones.”",
        ell="Point to each ring while counting.", tier2="Real counters on a place value chart.",
        steps="1. 6 tens ÷ 3 = 2 tens. 2. 9 ones ÷ 3 = 3 ones. 3. Answer 23.",
        watch="Writing 32. Response: “Tens answer goes in the tens column.”"),
    _gd(point="Exchange a hundred into tens.", say="“What is left? Write it small.”",
        student="“I exchange the 1 hundred left over for 10 tens.”",
        ell="Gesture sliding the 1 to the next column.", tier2="Swap one hundred counter for 10 tens.",
        steps="1. 7 ÷ 2 = 3 r 1. 2. Small 1 before 4: 14. 3. 14 ÷ 2 = 7. 4. 2 ÷ 2 = 1.",
        watch="Writing 321 (lost the 1). Response: “Where did the 1 hundred go?”"),
    _gd(point="A 0 in the answer.", say="“How many 6s in 2 tens?”",
        student="“There are no 6s in 2, so I write 0 and exchange.”",
        ell="Frame: “There are ___ sixes in ___.”", tier2="Counters: 2 tens cannot make a group of 6.",
        steps="1. 6 ÷ 6 = 1. 2. 2 ÷ 6 = 0 r 2. 3. 24 ÷ 6 = 4. 4. Answer 104.",
        watch="Writing 14. Response: “Check: 14 × 6 = 84.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Ring groups of 3 in each place.", say="“Ring, count, write.”", student="“963 divided by 3 is 321.”",
        ell="Partner A rings, partner B counts aloud.", tier2="Real counters.",
        watch="Ringing groups of 2. Response: “We divide by 3: groups of 3.”"),
    _gd(point="Exchange twice.", say="“D, M, S, B for each column.”", student="“756 divided by 6 is 126.”",
        ell="Partner A says D and M, B says S and B.", tier2="DMSB card: tick each step.",
        watch="Forgetting the 3 left after 15 ÷ 6. Response: “What is left? Write it small.”"),
    _gd(point="0 in the hundreds: the first digit is smaller than the divisor.", say="“How many 4s in 2 hundreds?”", student="“There are no 4s in 2, so I write 0 and exchange 2 hundreds for 20 tens.”",
        ell="Frame: “There are ___ fours in ___.”", tier2="Counters: 2 hundreds cannot make 4. Swap them for 20 tens.",
        watch="Writing 0 and stopping, or 2 ÷ 4 = 2. Response: “Bring the 2 hundreds to the tens: 29 tens.”"),
    _gd(point="Check with multiplication (Tiny).", say="“Multiply Tiny's answer by 4.”", student="“Tiny is wrong. 952 divided by 4 is 238.”",
        ell="Frame: “Tiny forgot to ___.”", tier2="Counters for the first column.",
        watch="Agreeing with Tiny. Response: “What is left after 9 ÷ 4?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Divide each place.",
        steps="1. 6 hundreds ÷ 2. 2. 4 tens ÷ 2. 3. 8 ones ÷ 2. 4. Put them together.",
        tell="“One place at a time, from the left.”", ell="Frame: “6 hundreds divided by 2 is ___ hundreds.”",
        tier2="Counters on a place value chart.", watch="Writing 300 in the first box. Response: “How many hundreds?”"),
    _gd(point="One exchange, with counters.",
        steps="1. Ring groups of 3 tens: 2. 2. 1 ten left: exchange for 10 ones. 3. 18 ones ÷ 3 = 6.",
        tell="“What is left? Exchange it.”", ell="Frame: “I exchange the 1 ten left over for 10 ones.”",
        tier2="Real counters.", watch="Writing 2 r 1 and stopping. Response: “Exchange the ten and keep going.”"),
    _gd(point="No exchange.",
        steps="1. 4 ÷ 4 = 1. 2. 8 ÷ 4 = 2. 3. 4 ÷ 4 = 1.",
        tell="“Divide each digit from the left.”", ell="Frame: “4 hundreds divided by 4 is ___.”",
        tier2="Counters.", watch="Writing 12. Response: “One digit for each place.”"),
    _gd(point="★★ Two exchanges.",
        steps="1. 6 ÷ 4 = 1 r 2. 2. 27 ÷ 4 = 6 r 3. 3. 32 ÷ 4 = 8.",
        tell="“Write each remainder small in front of the next digit.”", ell="Frame: “There are ___ fours in ___.”",
        tier2="Multiplication chart: 4s column.", watch="Using 7 instead of 27. Response: “Read the small digit too.”"),
    _gd(point="★★ A 0 in the tens.",
        steps="1. 9 ÷ 9 = 1. 2. 2 ÷ 9 = 0 r 2. 3. 27 ÷ 9 = 3.",
        tell="“No 9s? Write 0.”", ell="Frame: “There are no nines in 2, so I write 0.”",
        tier2="Check: 13 × 9 = 117.", watch="Writing 13. Response: “Check with multiplication.”"),
    _gd(point="★★ Compare two divisions.",
        steps="1. 525 ÷ 5 = 105. 2. 312 ÷ 3 = 104. 3. Compare.",
        tell="“Work out both, then compare.”", ell="Frame: “___ is greater than ___.”",
        tier2="Forced choice: &gt; or &lt;.", watch="Comparing 525 and 312 only. Response: “Compare the answers.”"),
    _gd(point="★★★ Find the missing 0.", student="“Tiny forgot the 0 in the tens.”",
        steps="1. Check: 26 × 3 = 78. 2. 6 ÷ 3 = 2. 3. 1 ÷ 3 = 0 r 1. 4. 18 ÷ 3 = 6.",
        tell="“Check Tiny with multiplication.”", ell="Frame: “The mistake is ___.”",
        tier2="Counters for 1 ten.", watch="Saying 26 is right. Response: “Is 26 × 3 = 618?”",
        reveals="Understands the placeholder 0."),
    _gd(point="★★★ Make a division.", student="“864 ÷ 2 = 432 has no remainder.”",
        steps="1. Choose a divisor. 2. Make a 3-digit number. 3. Divide. 4. Check there is no remainder.",
        tell="“Try dividing by 2 first.”", ell="Frame: “I made ___ ÷ ___ = ___.”",
        tier2="Start with ÷ 2 and an even ones digit.", watch="Using a digit twice. Response: “Each card once.”",
        reveals="Reasons about divisibility."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Exchange and record the small digit.", ell="Read the prompt aloud. Frame: “There are ___ fives in ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 1 r 1 and stopping, or 101 (lost the remainders). Response: “Bring the 1 left over to the next digit.”",
        reveals="Short division with exchanges: 123."),
    _gd(point="0 in the hundreds place.", ell="Frame: “There are no sixes in 5, so I write ___.”",
        tier2="Allow counters.", watch="Writing 1 in the hundreds (6 ÷ 5). Response: “We divide 5 by 6, not 6 by 5.”",
        reveals="Writes the placeholder 0 and divides 55 tens: 92."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb21, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# fitted landscape boxes, CCSS test formats (circle all that apply; hidden divisor "himself and his 3 friends").
from lessons import coins_svg
from defs._yb21 import intros, fit_boxes, warm_guide, FR, BIG
L["warm4"] = [
    dict(q='<p class="big">7 × 8 =</p>', a="56", slide="7 × 8 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Write the value of the 6 in 4,682.{FR(BOX)}', a="600", slide="Write the value of the 6 in 4,682.",
         strand="Place value", when="last month"),
    dict(q='<p class="big">213 × 3 =</p>', a="639", slide="213 × 3 = ___", strand="Multiply", when="last week", calc=True),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 25, 10], grade="Grade 4")}</div>{FR("QR " + BOX)}', a="QR 1.10",
         slide="Find the total: 0.50, 0.25, 0.25 and 0.10.", strand="Money", when="last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["student_intro"] = "In this lesson we will divide with short division. We divide one place at a time, from the greatest place."
warm_guide(L, ["multiply facts", "place value", "multiply", "money"],
           extra_tier2="Read each box aloud. Allow a multiplication chart and play coins (QR 0.50, 0.25, 0.10).")

# You Do 6: circle all that apply (test format)
L["youdo"][5] = dict(stars=2, prompt="Circle all the divisions that equal 104.",
                     work=choices(["525 ÷ 5", "312 ÷ 3", "624 ÷ 6", "832 ÷ 8"]),
                     a="312 ÷ 3, 624 ÷ 6 and 832 ÷ 8 (525 ÷ 5 = 105)")
L["youdo"][5]["guide"] = _gd(point="★★ Circle all that apply: work out each one, there can be more than one answer.",
    steps="1. Divide each one with short division. 2. Is the answer 104? 3. Circle every one that is.",
    tell="“More than one can be right. Check all 4.”", ell="Frame: “___ ÷ ___ = 104, so I circle it.”",
    tier2="Do them on squared paper, one at a time. Tick or cross each card.",
    watch="Stopping after the first one. Response: “Circle ALL. Check every card.”")
# You Do 8: hidden divisor (Noor and 4 friends = 5 people)
L["youdo"][7] = dict(stars=3, prompt="Noor and 4 friends share 145 stickers equally. How many stickers does each person get?",
                     work="", multistep=True, a="5 people. 145 ÷ 5 = 29 stickers each")
L["youdo"][7]["guide"] = _gd(point="★★★ Count the people first: Noor and 4 friends is 5 people, so divide by 5.",
    steps="1. Count the people: Noor + 4 friends = 5. 2. Divide: 145 ÷ 5. 3. 14 ÷ 5 = 2 r 4. 4. 45 ÷ 5 = 9. 5. 29 stickers each.",
    tell="“Look out: Noor gets stickers too. Count Noor.”", ell="Frame: “There are ___ people, so I divide by ___.”",
    tier2="Draw 5 faces: Noor and 4 friends. Then divide.",
    watch="Dividing by 4. Response: “Does Noor get stickers? Count Noor too.”", reveals="Finds a hidden divisor.")
# Exit 1: the NBT test item (hidden divisor)
L["exit"][0] = dict(wide=True, prompt="Ali has 236 marbles. He shares them equally with himself and his 3 friends. How many marbles does each person get?",
                    work="", multistep=True, a="Ali and 3 friends = 4 people. 236 ÷ 4 = 59 marbles each")
L["exit"][0]["guide"] = _gd(point="Hidden divisor: “himself and his 3 friends” is 4 people. 236 ÷ 4 = 59.",
    reveals="Reads the story for the divisor, then divides with exchanges: 23 ÷ 4 = 5 r 3, 36 ÷ 4 = 9.",
    ell="Read the question aloud once. Point to “himself and his 3 friends”.",
    tier2="Allow a multiplication chart. No other help: this is the check.",
    watch="Dividing by 3 (answer 78 r 2). Note it: re-teach “count everyone who shares”.")
intros(L,
    learn="In this part we learn 3 words: short division, greatest place and exchange.",
    prereq=["In this problem we recall a division fact.", "In this problem we exchange 1 hundred for tens.",
            "In this problem we divide each place."],
    ido=["In this problem we divide 69 by 3 with counters.", "In this problem we exchange a hundred for tens.",
         "In this problem we write a 0 in the answer."],
    wedo=["In this problem we ring groups of 3 in each column.", "In this problem we exchange twice.",
          "In this problem we start with no groups in the hundreds.", "In this problem we check what Tiny says."],
    youdo=["In this problem we divide one place at a time.", "In this problem we divide 78 by 3 with counters.",
           "In this problem we divide with no exchange.", "In this problem we exchange twice.",
           "In this problem we write a 0 in the tens.", "In this problem we circle all the divisions that equal 104.",
           "In this problem we find Tiny's mistake.", "In this problem we find how many stickers each person gets."],
    exit=["In this problem we find how many marbles each person gets.", "In this problem we divide 552 by 6."])
fit_boxes(L)
