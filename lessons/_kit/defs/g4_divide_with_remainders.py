"""G4 · Divide with remainders.
Sources: WRM Y5 Spring Block 1 (Multiplication and division B) Step 9 teaching slides, worksheet, answers, true or
false and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: equal groups with the remainder in an
orange dashed ring, dots to ring in groups, and short division on squared paper with an 'r' box for the remainder."""
from lessons import BOX, SBOX, choices, yes_no, lines, _gd
from defs._g4_problems import S, groups
from defs._w09_g3g4 import says_t
from defs.g4_recognise_equivalent_fractions import row
from defs._g4_fractions import col
from defs._w07_g4 import bus, dmsb, dotset

B = lambda d, n, **k: bus(d, n, rbox=True, **k)

L = dict(
    id="G4_Divide_with_remainders", warm_h=30, check_h=46,
    tools=["counters", "multchart", "grid", "pvchart"],
    grade="Grade 4",
    title="Divide with remainders",
    ican="I can divide a 4-digit number by a 1-digit number and write the remainder.",
    ccss="4.NBT.B.6",
    wrm="WRM Year 5 · Spring Block 1 · Step 9",
    warm_domains=["Money", "Shapes", "Measure", "Fractions"],
    warm=[
        dict(low=dict(q=f'3 dimes + 5 pennies =<p class="big">{SBOX}¢</p>', a="35¢", slide="3 dimes + 5 pennies = ___¢"),
             high=dict(q=f'You have 2 quarters and 4 nickels. You spend 45¢. How much is left?<p class="big">{SBOX}¢</p>', a="25¢", slide="You have 2 quarters and 4 nickels. You spend 45¢. How much is left?")),
        dict(low=dict(q=f'How many vertices does a pentagon have?<p class="big">{SBOX}</p>', a="5", slide="How many vertices does a pentagon have? ___"),
             high=dict(q=f'Name a quadrilateral with 4 right angles that is not a square.{lines(1)}', a="a rectangle", slide="Name a quadrilateral with 4 right angles that is not a square.")),
        dict(low=dict(q=f'A melon is 900 g. An apple is 200 g. How much heavier is the melon?<p class="big">{SBOX} g</p>', a="700 g", slide="A melon is 900 g. An apple is 200 g. How much heavier is the melon?"),
             high=dict(q=f'A bag of rice is 750 g. A bag of lentils is 480 g. What is the total mass?<p class="big">{SBOX} g</p>', a="1,230 g", slide="A bag of rice is 750 g. A bag of lentils is 480 g. What is the total mass?")),
        dict(low=dict(q=f'Circle the fraction equal to 1/2.{choices(["2/4", "2/3", "1/4"])}', a="2/4", slide="Circle the fraction equal to 1/2: 2/4, 2/3, 1/4"),
             high=dict(q=f'<p class="big">3/4 = {SBOX}/8</p>', a="6", slide="3/4 = ___/8")),
    ],
    prereq=[
        dict(q=f'<p class="big">848 ÷ 4 = {SBOX}</p>', a="212", slide="848 ÷ 4 = ___"),
        dict(q=f'<p class="big">13 ÷ 4 = {SBOX} remainder {SBOX}</p>', a="3 remainder 1", slide="13 ÷ 4 = ___ remainder ___"),
        dict(q=f'In 85 ÷ 5, the divisor is<p class="big">{SBOX}</p>', a="5", slide="In 85 ÷ 5, the divisor is ___"),
    ],
    intro=dict(
        vocab=[("remainder", "what is left over after making equal groups"),
               ("divisor", "the number we divide by"),
               ("r", "short for remainder: 5 r 3")],
        svg=col(groups(23, 4), bus("23", 4, " 5", {1: 2}, rem=3, heads=False), gap=16),
        rule="The remainder is what is left over. It must be less than the divisor.",
        stem="___ ÷ ___ = ___ remainder ___.",
    ),
    ido=[
        dict(prompt="Make triangles with 17 sticks. Each triangle uses 3 sticks. How many triangles? How many sticks are left?", svg=groups(17, 3),
             work=f'<p class="frame">17 ÷ 3 = {BOX} r {BOX}</p>', a="17 ÷ 3 = 5 r 2: 5 triangles, 2 sticks left",
             notes="SAY: 'Each ring is one triangle: 5 triangles. 2 sticks are left. They cannot make a triangle.' Write 17 ÷ 3 = 5 r 2. ASK: 'Could the remainder be 3?' (No: 3 sticks make another triangle.)"),
        dict(prompt="6,253 ÷ 4", svg=B("6253", 4), a="6 ÷ 4 = 1 r 2, 22 ÷ 4 = 5 r 2, 25 ÷ 4 = 6 r 1, 13 ÷ 4 = 3 r 1. 6,253 ÷ 4 = 1,563 r 1",
             notes="THINK ALOUD with DMSB in each place. At the ones: '13 ÷ 4 = 3, 3 × 4 = 12, 13 − 12 = 1. There is no digit left to bring down, so the 1 is the remainder.' Write r 1. CHECK: 1,563 × 4 + 1 = 6,253."),
        dict(prompt="Mo says 4,628 ÷ 5 = 924 r 8. Is Mo right?", svg=row(says_t("Mo", "4,628 ÷ 5 = 924 r 8", w=330, fs=24), B("4628", 5), gap=30),
             work=yes_no() + f'<p class="frame">4,628 ÷ 5 = {BOX} r {BOX}</p>', a="No. A remainder of 8 is more than 5, so there is another group of 5. 4,628 ÷ 5 = 925 r 3",
             notes="ASK: 'Can the remainder be 8 when we divide by 5?' (No: 8 has another 5 in it.) Redo: 4 ÷ 5 = 0 r 4, 46 ÷ 5 = 9 r 1, 12 ÷ 5 = 2 r 2, 28 ÷ 5 = 5 r 3. Answer 925 r 3."),
    ],
    wedo=[
        dict(prompt="2,357 ÷ 3", svg=B("2357", 3), a="2 ÷ 3 = 0 r 2, 23 ÷ 3 = 7 r 2, 25 ÷ 3 = 8 r 1, 17 ÷ 3 = 5 r 2. 2,357 ÷ 3 = 785 r 2",
             notes="Partner A says D and M, partner B says S and B. ASK: 'Is the remainder less than 3?' (Yes, 2.) Answer 785 r 2."),
        dict(prompt="9,743 ÷ 6", svg=B("9743", 6), a="9 ÷ 6 = 1 r 3, 37 ÷ 6 = 6 r 1, 14 ÷ 6 = 2 r 2, 23 ÷ 6 = 3 r 5. 9,743 ÷ 6 = 1,623 r 5",
             notes="Say DMSB together. At the end: '23 ÷ 6 = 3 r 5. Is 5 less than 6? Yes.' Answer 1,623 r 5. CHECK: 1,623 × 6 + 5."),
        dict(prompt="What is the greatest remainder you can have?", work=S("Dividing by 7: □", "Dividing by 4: □", "Dividing by 9: □"), a="6 · 3 · 8",
             notes="ASK: 'If the remainder was 7 when dividing by 7, what could we do?' (Make another group.) SAY: 'The greatest remainder is 1 less than the divisor.'"),
        dict(prompt="254 students go on a trip. Each minibus holds 8 students. How many minibuses are needed?", svg=B("254", 8),
             work=f'<p class="frame">{BOX} minibuses</p>', a="254 ÷ 8 = 31 r 6. 31 minibuses are full, 6 students are left, so 32 minibuses",
             notes="Divide: 31 r 6. ASK: 'What does the 6 mean?' (6 students with no seat.) 'Can they stay at school?' (No: one more minibus.) Answer 32."),
    ],
    youdo=[
        dict(stars=1, prompt="Ring groups of 4. Then complete.", svg=dotset(27, 8), work=f'<p class="frame">27 ÷ 4 = {BOX} r {BOX}</p>', a="27 ÷ 4 = 6 r 3"),
        dict(stars=1, prompt="3,947 ÷ 3", svg=B("3947", 3), a="3 ÷ 3 = 1, 9 ÷ 3 = 3, 4 ÷ 3 = 1 r 1, 17 ÷ 3 = 5 r 2. 3,947 ÷ 3 = 1,315 r 2"),
        dict(stars=1, prompt="5,862 ÷ 5", svg=B("5862", 5), a="5 ÷ 5 = 1, 8 ÷ 5 = 1 r 3, 36 ÷ 5 = 7 r 1, 12 ÷ 5 = 2 r 2. 5,862 ÷ 5 = 1,172 r 2"),
        dict(stars=2, prompt="7,415 ÷ 8", svg=B("7415", 8), a="7 ÷ 8 = 0 r 7, 74 ÷ 8 = 9 r 2, 21 ÷ 8 = 2 r 5, 55 ÷ 8 = 6 r 7. 7,415 ÷ 8 = 926 r 7"),
        dict(stars=2, prompt="Do not divide. Which answer is definitely wrong? Why?",
             work=S("A: 5,431 ÷ 4 = 1,357 r 3", "B: 2,618 ÷ 3 = 871 r 5", "C: 6,045 ÷ 7 = 863 r 4") + f'<p class="frame">{BOX} is wrong because {BOX}</p>',
             a="B: a remainder of 5 is too big when dividing by 3 (A and C could be correct)"),
        dict(stars=2, prompt="Circle the numbers that have a remainder of 1 when you divide by 5.", work=choices(["4,326", "2,105", "6,781", "1,232", "3,551"]),
             a="4,326, 6,781 and 3,551"),
        dict(stars=3, prompt="A factory has 6,485 water bottles. It packs them in packs of 6. How many full packs? How many bottles are not packed?", svg=B("6485", 6),
             work=f'<p class="frame">{BOX} full packs, {BOX} bottles not packed</p>', a="6,485 ÷ 6 = 1,080 r 5: 1,080 full packs, 5 bottles not packed"),
        dict(stars=3, prompt="Find a number from 300 to 330 that has a remainder of 2 when you divide it by 7.", work=f'<p class="big">{BOX} ÷ 7 = {BOX} r 2</p>' + lines(2),
             a="303, 310, 317 or 324 (for example 303 ÷ 7 = 43 r 2)"),
    ],
    exit=[
        dict(wide=True, work="", prompt="Work out 8,407 ÷ 4. Use short division.", svg=B("8407", 4), a="8 ÷ 4 = 2, 4 ÷ 4 = 1, 0 ÷ 4 = 0, 7 ÷ 4 = 1 r 3. 8,407 ÷ 4 = 2,101 r 3"),
        dict(wide=True, work=f'<p class="big">{BOX}</p>' + lines(1), prompt="When you divide by 8, what is the greatest possible remainder? Why?",
             a="7: a remainder of 8 would make another group of 8"),
    ],
)

# ---------- Guide D (Y5 Spr B1 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y5 · Spring · Block 1 · Step 9 · Divide with remainders"
L["guide_url"] = "https://drive.google.com/file/d/1Um6fsbOjBxqA0QOo10voaLu5uTIzpuqG/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the last place does not divide exactly, what is left is the remainder, and it is always less than the divisor: “___ ÷ ___ = ___ remainder ___.”</p>
<div class="dnm"><b>Do not miss:</b> a remainder equal to or bigger than the divisor means another group was missed. 924 r 8 for ÷ 5 is wrong.</div>
<h4>Key model</h4><p>Equal groups in blue rings with the remainder in an orange dashed ring, then short division with an r box.</p>
<h4>Avoid</h4><p>Writing the remainder as a decimal or a fraction (later). Rounding up unless the story needs it.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, shapes, measure, fractions.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A fact with a remainder: 13 ÷ 4 = 3 r 1.</li><li>True or false: 848 ÷ 4 = 212 (true).</li><li>Circle the divisor: 5 in 85 ÷ 5.</li></ul>
<div class="dnm"><b>Gate:</b> if 13 ÷ 4 is not secure, ring groups of 4 in 13 counters first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>remainder</b> = what is left over</li><li><b>divisor</b> = the number we divide by</li><li><b>r</b> = short for remainder</li></ul>
<h4>Teacher words</h4><ul><li>“How many full groups? How many left?”</li><li>“Is the remainder less than the divisor?”</li><li>“Check: answer × divisor + remainder.”</li></ul>
<h4>Routine</h4><p>DMSB in each place. At the ones, what is left is the remainder. Check that it is less than the divisor.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>17 sticks into triangles: 5 r 2.</li><li>6,253 ÷ 4: a remainder at the end.</li><li>Mo's 924 r 8: the remainder is too big.</li></ol>
<h4>Watch for</h4><ul><li><b>Remainder too big:</b> “Can you make another group?”</li><li><b>Remainder written in the ones:</b> “The r goes after the answer.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says D and M, partner B says S and B. Both check the remainder.</p>
<h4>Watch for</h4><ul><li><b>Says 31 minibuses:</b> “Where do the 6 students sit?”</li><li><b>Greatest remainder = divisor:</b> “A remainder of 7 makes another 7.”</li></ul>
<h4>If stuck</h4><p>Counters: make groups of the divisor and look at what is left.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Counters, DMSB cards and multiplication charts on the tables (read the chart down the column).</p>
<h4>Skip if overloaded</h4><p>Protect: short division with a remainder. Leave the ★★★ problems until two ★★ problems are correct.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>8,407 ÷ 4 = 2,101 r 3. Shows: short division with a remainder.</li><li>Greatest remainder for ÷ 8 is 7. Shows: remainder less than the divisor.</li></ul>
<h4>Show call</h4><p>“5,626 ÷ 5 = 1,124 r 6. Is it correct?” (No: 1,125 r 1.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ ÷ ___ = ___ remainder ___.” “The remainder is less than ___.”</p><h4>Support</h4><p>DMSB card, counters, multiplication chart, squared paper.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Have play coins and fraction strips ready.")
L["learn_guide"] = _gd(point="The remainder is what is left over, and it is less than the divisor.",
                       ell="Pre-teach 3 words: remainder, divisor, r. Gesture: hands around a group, one finger for a leftover.",
                       student="“23 divided by 4 is 5 remainder 3.” Rehearse: choral, partner, alone.",
                       tier2="Counters in rings. Color the remainder orange.")
for p, g in zip(L["prereq"], [
    _gd(point="Short division, no remainder.", say="“One place at a time.”",
        ell="Frame: “848 divided by 4 is ___.”", tier2="DMSB card.",
        watch="Writing 21 (stopped after the tens). Response: “Divide every place, the ones too.”"),
    _gd(point="A fact with a remainder.", say="“How many 4s in 13? What is left?”",
        ell="Frame: “13 divided by 4 is ___ remainder ___.”", tier2="13 counters: ring groups of 4.",
        watch="Writing 3 r 4. Response: “4 left makes another group.”",
        stuck="Gate: if this is not secure, ring groups of 4 in counters first."),
    _gd(point="Name the divisor.", say="“What are we dividing by?”",
        ell="Point: divisor = the number after ÷.", tier2="Forced choice: 85 or 5.",
        watch="Writing 85. Response: “85 is the number we share. We divide by 5.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Full groups and a remainder.", say="“How many triangles? How many sticks left?”",
        student="“17 divided by 3 is 5 remainder 2.”",
        ell="Gesture: a triangle with three fingers.", tier2="Real sticks or straws.",
        steps="1. Make groups of 3. 2. Count the groups: 5. 3. Count what is left: 2.",
        watch="Writing 5 r 3. Response: “3 sticks make another triangle.”"),
    _gd(point="The remainder at the end.", say="“No next place, so it is the remainder.”",
        student="“6,253 divided by 4 is 1,563 remainder 1.”",
        ell="Frame: “There is ___ left over.”", tier2="DMSB card: tick each step.",
        steps="1. 6 ÷ 4 = 1 r 2. 2. 22 ÷ 4 = 5 r 2. 3. 25 ÷ 4 = 6 r 1. 4. 13 ÷ 4 = 3 r 1.",
        watch="Writing 15,631. Response: “The 1 is the remainder: write r 1.”"),
    _gd(point="Remainder too big (Mo).", say="“Can the remainder be 8 when we divide by 5?”",
        student="“Mo is wrong. 8 has another 5 in it.”",
        ell="Frame: “The remainder must be less than ___.”", tier2="8 counters: ring a group of 5.",
        steps="1. 8 is more than 5. 2. Redo: 4 ÷ 5 = 0 r 4. 3. 46 ÷ 5 = 9 r 1. 4. 12 ÷ 5 = 2 r 2. 5. 28 ÷ 5 = 5 r 3.",
        watch="Agreeing with Mo. Response: “Is 8 less than 5?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="No thousands, remainder 2.", say="“2 ÷ 3: exchange all of it.”", student="“2,357 divided by 3 is 785 remainder 2.”",
        ell="Partner A says D and M, B says S and B.", tier2="Multiplication chart: 3s column.",
        watch="Writing 0,785. Response: “No digit in the thousands.”"),
    _gd(point="Remainder 5 when dividing by 6.", say="“Is 5 less than 6?”", student="“9,743 divided by 6 is 1,623 remainder 5.”",
        ell="Frame: “The remainder is ___.”", tier2="Multiplication chart: 6s column.",
        watch="Writing 1,624 r 1. Response: “23 ÷ 6: 6 × 4 = 24 is too big.”"),
    _gd(point="Greatest remainder = divisor − 1.", say="“What if the remainder was 7?”", student="“The greatest remainder is 1 less than the divisor.”",
        ell="Frame: “When I divide by 7, the greatest remainder is ___.”", tier2="Counters: 7 left makes a group.",
        watch="Writing 7. Response: “7 makes another group of 7.”"),
    _gd(point="Use the remainder in a story.", say="“What does the 6 mean?”", student="“We need 32 minibuses.”",
        ell="Key words: each, needed. Frame: “___ students are left, so ___.”", tier2="Draw the last minibus.",
        watch="Answering 31 or 31 r 6. Response: “Can the 6 students stay behind?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Ring groups and count what is left.",
        steps="1. Ring groups of 4. 2. Count the rings: 6. 3. Count the dots left: 3.",
        tell="“Full groups first, then what is left.”", ell="Frame: “27 divided by 4 is ___ remainder ___.”",
        tier2="Cross off each dot as you ring it.", watch="Writing 7 r 1. Response: “Count the full rings only.”"),
    _gd(point="Remainder at the ones.",
        steps="1. 3 ÷ 3 = 1. 2. 9 ÷ 3 = 3. 3. 4 ÷ 3 = 1 r 1. 4. 17 ÷ 3 = 5 r 2.",
        tell="“What is left at the end goes in the r box.”", ell="Frame: “The remainder is ___.”",
        tier2="DMSB card.", watch="Writing 1,315 and no remainder. Response: “What is left at the end?”"),
    _gd(point="Exchanges and a remainder.",
        steps="1. 5 ÷ 5 = 1. 2. 8 ÷ 5 = 1 r 3. 3. 36 ÷ 5 = 7 r 1. 4. 12 ÷ 5 = 2 r 2.",
        tell="“Write each exchange small.”", ell="Frame: “There are ___ fives in ___.”",
        tier2="Multiplication chart: 5s column.", watch="Using 6 instead of 36. Response: “Read the small digit too.”"),
    _gd(point="★★ Greatest possible remainder.",
        steps="1. 7 ÷ 8 = 0 r 7. 2. 74 ÷ 8 = 9 r 2. 3. 21 ÷ 8 = 2 r 5. 4. 55 ÷ 8 = 6 r 7.",
        tell="“Is the remainder less than 8?”", ell="Frame: “There are ___ eights in ___.”",
        tier2="Multiplication chart: 8s column.", watch="Writing 927 for the ones (8 × 7). Response: “8 × 7 = 56 is more than 55.”"),
    _gd(point="★★ Check the remainder only.",
        steps="1. Look at each divisor. 2. Look at each remainder. 3. Remainder 5 with divisor 3 is too big.",
        tell="“Remainder less than the divisor?”", ell="Frame: “___ is wrong because ___.”",
        tier2="Forced choice: A, B or C.", watch="Dividing all three. Response: “Just compare remainder and divisor.”"),
    _gd(point="★★ Remainders when dividing by 5.",
        steps="1. Look at the ones digit. 2. Multiples of 5 end in 0 or 5. 3. Ones 1 or 6 leave remainder 1.",
        tell="“Which ones digits are 1 more than a multiple of 5?”", ell="Frame: “___ has a remainder of 1.”",
        tier2="Count in 5s on a number line.", watch="Circling 2,105. Response: “2,105 ends in 5: no remainder.”"),
    _gd(point="★★★ Remainder in a story.", student="“1,080 full packs and 5 bottles not packed.”",
        steps="1. 6,485 ÷ 6. 2. 0 in the hundreds and the ones. 3. 1,080 r 5. 4. Answer in words.",
        tell="“What does the remainder mean here?”", ell="Key words: full packs, not packed.",
        tier2="Check: 1,080 × 6 + 5.", watch="Writing 18 r 5. Response: “What goes in the hundreds and ones?”",
        reveals="Interprets the remainder."),
    _gd(point="★★★ Work backwards.", student="“303 divided by 7 is 43 remainder 2.”",
        steps="1. List multiples of 7 near 300: 301, 308, 315, 322. 2. Add 2. 3. Pick one from 300 to 330.",
        tell="“A multiple of 7, then add 2.”", ell="Frame: “___ divided by 7 is ___ remainder 2.”",
        tier2="Multiplication chart: 7 × 43 = 301.", watch="Choosing 302. Response: “Is 300 a multiple of 7?”",
        reveals="Reasons about remainders."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Short division with a remainder.", ell="Read the prompt aloud. Frame: “The remainder is ___.”",
        tier2="Allow a multiplication chart.", watch="Writing 211 r 3 (dropped the 0). Response: “0 tens ÷ 4 = 0. Write the 0.”",
        reveals="Divides and writes the remainder: 2,101 r 3."),
    _gd(point="Remainder less than the divisor.", ell="Frame: “The greatest remainder is ___ because ___.”",
        tier2="Allow counters.", watch="Writing 8. Response: “8 left makes another group of 8.”",
        reveals="Knows the remainder rule: 7."),
]): p["guide"] = g

# ---------- Upgrade (year batch yb21, 24 Nov rules): 4 spaced warm-up boxes, student lines, Qatari money,
# fitted landscape boxes, check problems that fit their cells.
from lessons import coins_svg
from defs._yb21 import intros, fit_boxes, warm_guide, FR
L["warm4"] = [
    dict(q='<p class="big">8 × 7 =</p>', a="56", slide="8 × 7 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q='<p class="big">2,468 ÷ 2 =</p>', a="1,234", slide="2,468 ÷ 2 = ___", strand="Divide", when="last week", calc=True),
    dict(q=f'Round 7,850 to the nearest 1,000.{FR(BOX)}', a="8,000", slide="Round 7,850 to the nearest 1,000.",
         strand="Place value", when="last month"),
    dict(q=f'Find the total.<div class="vis">{coins_svg([50, 25, 10, 5, 5], grade="Grade 4")}</div>{FR("QR " + BOX)}', a="QR 0.95",
         slide="Find the total: 0.50, 0.25, 0.10, 0.05 and 0.05.", strand="Money", when="last term"),
]
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]
L["student_intro"] = "In this lesson we will divide and find the remainder. The remainder is what is left over."
warm_guide(L, ["multiply facts", "short division", "rounding", "money"],
           extra_tier2="Read each box aloud. Allow a multiplication chart and play coins (QR 0.50, 0.25, 0.10, 0.05).")
L["prereq"][0] = dict(q='<p class="big">848 ÷ 4 =</p>', a="212", slide="848 ÷ 4 = ___", calc=True, guide=L["prereq"][0]["guide"])
L["prereq"][1]["q"] = f'<p class="big">13 ÷ 4 =</p>{FR(BOX + " r " + BOX)}'
L["prereq"][1]["slide"] = "13 ÷ 4 = ___ r ___"
L["prereq"][2]["q"] = f'Circle the divisor.<p class="big">85 ÷ 5</p>{choices(["85", "5"])}'
L["prereq"][2]["slide"] = "Circle the divisor: 85 ÷ 5"
L["ido"][0]["multistep"] = False
intros(L,
    learn="In this part we learn 3 words: remainder, divisor and r.",
    prereq=["In this problem we divide with no remainder.", "In this problem we find a remainder.",
            "In this problem we find the divisor."],
    ido=["In this problem we make triangles with 17 sticks.", "In this problem we divide 6,253 by 4.",
         "In this problem we check Mo's remainder."],
    wedo=["In this problem we start with no groups in the thousands.", "In this problem we divide 9,743 by 6.",
          "In this problem we find the greatest remainder.", "In this problem we find how many minibuses are needed."],
    youdo=["In this problem we ring groups of 4.", "In this problem we divide 3,947 by 3.",
           "In this problem we divide 5,862 by 5.", "In this problem we divide 7,415 by 8.",
           "In this problem we find the answer that is wrong.", "In this problem we circle all the numbers with remainder 1.",
           "In this problem we find full packs and bottles left.", "In this problem we find a number with remainder 2."],
    exit=["In this problem we divide 8,407 by 4.", "In this problem we find the greatest remainder."])
fit_boxes(L)
L["prereq"][0] = dict(q=f'<p class="big">848 ÷ 4 = {SBOX}</p>', a="212", slide="848 ÷ 4 = ___", guide=L["prereq"][0]["guide"])
L["wedo"][2]["work"] = "".join(f'<p class="big">÷ {d}: {BOX}</p>' for d in (7, 4, 9))
L["wedo"][2]["prompt"] = "Write the greatest remainder you can have."
L["wedo"][3] = dict(L["wedo"][3], svg=None, work="", multistep=True)
L["prereq"][0], L["prereq"][1] = L["prereq"][1], L["prereq"][0]     # the wide remainder frame first, the grid cell gets room
from defs._yb21 import tf
L["prereq"][1] = dict(q=f'True or false?<p class="big">848 ÷ 4 = 212</p>{tf()}', a="True", slide="True or false? 848 ÷ 4 = 212",
                      guide=L["prereq"][1]["guide"])
