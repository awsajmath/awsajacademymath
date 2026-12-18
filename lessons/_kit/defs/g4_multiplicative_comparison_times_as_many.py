"""G4 · Multiplicative comparison: times as many (custom CCSS lesson #38, 4.OA.A.1).
No White Rose step exists. Written for SPED/ELL from the standard and its Essential Element.
Key model: comparison bar models (one bar of 1 cell, the other n cells of the same size). Money is Qatari riyals (QR)."""
import svg
from lessons import SBOX, lines, choices, yes_no
from defs._yb18 import gd as _gd
from defs._g4_fractions import row, col
from defs._g4_problems import S, groups, BLUE, LORANGE
from defs._w10_g4g5 import cmp_bars, times_bars, LGREEN

TA = lambda big, small: f'<p class="frame" style="line-height:10mm">{big} is {SBOX} times as many as {small}.</p>'
SENT = f'<p class="frame" style="line-height:10mm">{SBOX} is {SBOX} times as many as {SBOX}.</p>'

L = dict(
    id="G4_Multiplicative_comparison_times_as_many", warm_h=30, check_h=46,
    tools=["counters", "multchart", "grid", "rod"],
    grade="Grade 4",
    title="Multiplicative comparison: times as many",
    ican="I can say a multiplication equation as a comparison: 35 is 5 times as many as 7.",
    ccss="4.OA.A.1",
    wrm="Custom CCSS lesson · #38",
    warm_domains=["Fractions", "Add", "Place value", "Money"],
    warm=[
        dict(low=dict(q=f'A ribbon is cut into 6 equal parts. What fraction is 1 part?<p class="big">{SBOX}</p>', a="1/6", slide="A ribbon is cut into 6 equal parts. What fraction is 1 part? ___"),
             high=dict(q=f'Which is equal to 2 wholes?{choices(["2/4", "8/4", "4/8"])}', a="8/4", slide="Which is equal to 2 wholes: 2/4, 8/4 or 4/8?")),
        dict(low=dict(q=f'<p class="big">428 + 315 = {SBOX}</p>', a="743", slide="428 + 315 = ___"),
             high=dict(q=f'<p class="big">2,458 + 1,375 = {SBOX}</p>', a="3,833", slide="2,458 + 1,375 = ___")),
        dict(low=dict(q=f'<p class="frame">470 = {SBOX} hundreds {SBOX} tens</p>', a="4 hundreds 7 tens", slide="470 = ___ hundreds ___ tens"),
             high=dict(q=f'<p class="frame">6,305 = 6,000 + {SBOX} + 5</p>', a="300", slide="6,305 = 6,000 + ___ + 5")),
        dict(low=dict(q=f'<p class="big">QR 5 + QR 3 = {SBOX}</p>', a="QR 8", slide="QR 5 + QR 3 = ___"),
                  high=dict(q=f'<p class="big">QR 10 − QR 4 = {SBOX}</p>', a="QR 6", slide="QR 10 − QR 4 = ___")),
    ],
    prereq=[
        dict(q=f'Look at the groups.{groups(15, 5, r=10)}<p class="frame">5 + 5 + 5 = {SBOX} × 5 = {SBOX}</p>', a="3 × 5 = 15",
             slide="5 + 5 + 5 = ___ × 5 = ___"),
        dict(q=f'<p class="big">6 × 4 = {SBOX}</p>', a="24", slide="6 × 4 = ___"),
        dict(q=f'<p class="frame">Double 8 = 2 × 8 = {SBOX}</p>', a="16", slide="Double 8 = 2 × 8 = ___"),
    ],
    intro=dict(
        vocab=[("compare", "look at two amounts"), ("times as many", "copies of the small amount"),
               ("equation", "a number sentence with =")],
        svg=times_bars(3, 4, "Ali", "Bilal", right_s="3", right_b="12"),
        rule="12 = 4 × 3 means 12 is 4 times as many as 3: 4 copies of 3.",
        stem="___ is ___ times as many as ___.",
    ),
    ido=[
        dict(prompt="Ali has 3 cards. Bilal has 4 times as many cards as Ali.",
             svg=times_bars(3, 4, "Ali", "Bilal", right_s="3", right_b="12"),
             work=S("12 = □ × □") + TA("12", "3"), a="12 = 4 × 3. 12 is 4 times as many as 3.",
             notes="DO: Point to Ali's bar: 'Ali has 3.' Count Bilal's cells: 'One 3, two 3s, three 3s, four 3s. Bilal has 4 times as many.' SAY: '12 is 4 times as many as 3.' Write 12 = 4 × 3 under the bars."),
        dict(prompt="35 = 5 × 7. Say it two ways.",
             svg=times_bars(7, 5, "7", "35", right_b="35"),
             work=TA("35", "7") + TA("35", "5"), a="35 is 5 times as many as 7. 35 is 7 times as many as 5.",
             notes="SAY: 'The bars: 5 sevens make 35. 35 is 5 times as many as 7.' Turn it around: '7 fives also make 35. 35 is 7 times as many as 5.' Point to both: 'One equation, two comparisons.'"),
        dict(wide=True, prompt="24 is 6 times as many as 4. Write the equation.",
             svg=times_bars(4, 6, "4", "24", right_b="24", unit=54),
             work=S("□ = □ × □"), a="24 = 6 × 4",
             notes="THINK ALOUD: 'Is means equals. 6 times as many as 4 means 6 × 4.' Write 24 = 6 × 4 word by word under the sentence: 24 | is | 6 times | 4."),
    ],
    wedo=[
        dict(prompt="Write a sentence and an equation.",
             svg=times_bars(2, 5, "Red", "Blue", right_s="2", right_b="?"),
             work=TA("10", "2") + S("10 = □ × □"), a="10 is 5 times as many as 2. 10 = 5 × 2.",
             notes="ASK: 'How many cells in the blue bar?' 5. 'Each cell is 2.' Partners skip count 2, 4, 6, 8, 10, then say the stem."),
        dict(prompt="18 = 3 × 6. Write two sentences.",
             svg=times_bars(6, 3, "6", "18", right_b="18"),
             work=TA("18", "6") + TA("18", "3"), a="18 is 3 times as many as 6. 18 is 6 times as many as 3.",
             notes="Partner A says the bars: 3 sixes. Partner B turns it around: 6 threes. 'One equation, two sentences.'"),
        dict(prompt="A pen costs QR 4. A book costs 5 times as much as the pen. How much is the book?",
             svg=cmp_bars([dict(name="Pen", n=1, cell="4", right="QR 4", fill=LORANGE),
                           dict(name="Book", n=5, cell="4", right="?")]),
             work=S("b = □ × □", "The book costs QR □"), a="b = 5 × 4 = 20. The book costs QR 20.",
             notes="SAY: 'Times as much is for money. b stands for the book.' ASK: 'How many QR 4 cells?' 5. b = 5 × 4 = 20. The book costs QR 20."),
        dict(prompt="Which bars show “12 is 3 times as many as 4”?",
             svg=row(col(svg._svg(60, 30, '<text x="30" y="24" font-size="24" font-weight="700" text-anchor="middle" font-family="Andika, sans-serif">A</text>'),
                         times_bars(4, 3, "", "", right_s="4", right_b="12", unit=50, lw=20)),
                     col(svg._svg(60, 30, '<text x="30" y="24" font-size="24" font-weight="700" text-anchor="middle" font-family="Andika, sans-serif">B</text>'),
                         cmp_bars([dict(name="", n=1, cell="4", right="4", fill=LORANGE),
                                   dict(name="", n=2, cell=["4", "3"], right="7", fill=[BLUE, LGREEN])], unit=50, lw=20)), gap=40),
             work=choices(["A", "B"]) + S("□ = □ × □"), a="A. 12 = 3 × 4. B shows 3 more, not 3 times as many.",
             notes="ASK: 'Which big bar is made of copies of the small bar?' A: three 4s. 'B adds 3 more. That is 3 more, not 3 times.' Forced choice first, then the equation."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the equation.",
             svg=times_bars(7, 4, "7", "28", right_b="28", unit=56), work=S("□ = □ × □"), a="28 = 4 × 7"),
        dict(stars=1, prompt="20 = 4 × 5. Finish the sentence.",
             svg=times_bars(5, 4, "5", "20", right_b="20", unit=56), work=TA("20", "5"), a="20 is 4 times as many as 5."),
        dict(stars=1, prompt="15 is 3 times as many as 5. Write the equation.",
             svg=times_bars(5, 3, "5", "15", right_b="15", unit=56), work=S("□ = □ × □"), a="15 = 3 × 5"),
        dict(stars=2, prompt="42 = 6 × 7. Write two sentences.",
             work=TA("42", "7") + TA("42", "6"), a="42 is 6 times as many as 7. 42 is 7 times as many as 6."),
        dict(stars=2, prompt="Khadija has QR 8. Jaber has 4 times as much money. How much does Jaber have?",
             svg=cmp_bars([dict(name="Khadija", n=1, cell="8", right="QR 8", fill=LORANGE),
                           dict(name="Jaber", n=4, cell="8", right="?")], unit=56, lw=80),
             work=S("j = □ × □", "Jaber has QR □"), a="j = 4 × 8 = 32. Jaber has QR 32."),
        dict(stars=2, prompt="Maha has 7 stickers. Luay has 3 times as many. Shade the bars. Write the equation.",
             svg=cmp_bars([dict(name="Maha", n=5, cell="", fill="white"), dict(name="Luay", n=5, cell="", fill="white")],
                          unit=50, lw=80, write=True),
             work=S("l = □ × □ = □"), a="Maha: shade 1 box (7). Luay: shade 3 boxes (7 each). l = 3 × 7 = 21 stickers."),
        dict(stars=3, prompt="Tiny says: “12 = 3 × 4 means 12 is 3 more than 4.” Is Tiny right?",
             work=yes_no() + lines(2), a="No. 3 more than 4 is 7. 12 is 3 times as many as 4."),
        dict(stars=3, prompt="Fill in both numbers.",
             work=f'<p class="frame" style="line-height:11mm">56 is {SBOX} times as many as 8.</p><p class="frame" style="line-height:11mm">56 is {SBOX} times as many as 7.</p>',
             a="7 and 8, because 56 = 7 × 8."),
    ],
    exit=[
        dict(wide=True, prompt="Write two sentences for 30 = 6 × 5.",
             work=TA("30", "5") + TA("30", "6"), a="30 is 6 times as many as 5. 30 is 5 times as many as 6."),
        dict(wide=True, prompt="A puppy weighs 9 pounds. A big dog weighs 4 times as much. Write an equation. How much does the big dog weigh?",
             work=S("d = □ × □", "d = □ pounds"), a="d = 4 × 9 = 36 pounds."),
    ],
)

# ---------- Awsaj custom guide (Guide D format), 4.OA.A.1 ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 4.OA.A.1"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiplication equation is also a comparison: 35 = 5 × 7 means 35 is 5 times as many as 7, and 7 times as many as 5. “___ is ___ times as many as ___.”</p>
<div class="dnm"><b>Do not miss:</b> times as many is not the same as more. 12 is 3 times as many as 4, but 7 is 3 more than 4.</div>
<h4>Key model</h4><p>Comparison bars: a small bar of 1 cell, and a big bar made of copies of that cell. Count the copies: that is the “times”.</p>
<h4>Avoid</h4><p>Do not teach “times as many” as a key word alone. Always show the copies on the bar.</p>
<h4>EE access (M.EE.4.OA.1-2)</h4><p>Demonstrate the connection between repeated addition and multiplication. Tier 2: build the small amount with cubes, then make 2, 3 or 4 copies; numbers within 30.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: fractions, add, place value, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Repeated addition as multiplication: 5 + 5 + 5 = 3 × 5.</li><li>A times fact: 6 × 4 = 24.</li><li>Double as 2 times: 2 × 8 = 16.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot link 5 + 5 + 5 to 3 × 5, build it with cube towers first: one tower of 5, then 3 towers of 5.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>compare</b> = look at two amounts</li><li><b>times as many</b> = the small amount again and again</li><li><b>equation</b> = a number sentence with =</li></ul>
<h4>Read an equation as a comparison</h4><p>24 = 6 × 4: “24 is 6 times as many as 4.” Point: 24 | is (=) | 6 times | as many as 4.</p>
<h4>Routine</h4><p>Draw the small bar, copy it, count the copies, say the stem, write the equation.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cards: Ali 3, Bilal 4 times as many: 12 = 4 × 3.</li><li>35 = 5 × 7 said two ways.</li><li>Words to an equation: 24 = 6 × 4.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 3 + 4 = 7:</b> “Count the copies of 3 in Bilal's bar.”</li><li><b>Mixes the order:</b> “Which is the big amount? It goes before ‘is’.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the bars, partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says “3 more” for “3 times”:</b> show bars A and B side by side.</li><li><b>Money:</b> “times as much” means the same as “times as many”.</li></ul>
<h4>If stuck</h4><p>Build the small bar with cubes and make copies.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Cubes and a times table square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: say and write one comparison from a bar. Leave the two-sentence and ★★★ problems until that is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>30 = 6 × 5 two ways. Shows: reads an equation as a comparison both ways.</li><li>Puppy 9 pounds, dog 4 times as much: d = 4 × 9 = 36. Shows: writes a comparison as an equation with a letter.</li></ul>
<h4>Show call</h4><p>Show a sample answer: “16 = 2 × 8 means 16 is 2 more than 8.” Ask: “What is 2 more than 8? What is 16?” (16 is 2 times as many as 8.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is ___ times as many as ___.”</p><h4>Support</h4><p>Linking cubes, a times table square, comparison bar strips.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.",
                      tier2="Read the ★ questions aloud. Allow base 10 blocks and play coins.")
for p, g in zip(L["prereq"], [
    _gd(point="Repeated addition is multiplication: 3 groups of 5 = 3 × 5.", say="“How many groups? How many in each?”",
        ell="Point to “groups”. Frame: “There are 3 groups of 5.”", tier2="Build 3 cube towers of 5.",
        watch="Writing 5 × 5. “Count the groups, not the dots in one group.”",
        stuck="Gate: if this fails, build towers with cubes before using bars."),
    _gd(point="Recall a times fact.", say="“6 fours. Skip count in 4s.”",
        ell="Read it aloud: “6 times 4 is 24.” Students echo.", tier2="Skip count in 4s on fingers, or use a times table square.",
        watch="Adding: 6 + 4 = 10. “Is it plus or times? 6 groups of 4.”"),
    _gd(point="Double means 2 times.", say="“Double 8 is 2 eights.”",
        ell="Gesture two hands for “double”. Frame: “Double 8 is 16.”", tier2="Two towers of 8 cubes side by side.",
        watch="Writing 10 (8 + 2). “Double means 2 times, not 2 more.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A times equation is a comparison: 12 = 4 × 3 means 12 is 4 times as many as 3.",
                       ell="Pre-teach 3 words: compare, times as many, equation. Point to each part of 12 = 4 × 3 as you say “12 is 4 times as many as 3.”",
                       student="“___ is ___ times as many as ___.” Rehearse: choral, partner, on your own.",
                       tier2="EE M.EE.4.OA.1-2: repeated addition and multiplication. Make the small bar with cubes, then copy it.")
for p, g in zip(L["ido"], [
    _gd(point="The big bar is 4 copies of the small bar: 12 = 4 × 3.", say="“How many 3s are in Bilal's bar?”",
        student="“12 is 4 times as many as 3.”",
        steps="1. Look at the small bar: 3. 2. Count the copies in the big bar: 4. 3. Say “12 is 4 times as many as 3.” 4. Write 12 = 4 × 3.",
        ell="Teach “times as many” with cubes: one tower, then 4 towers. Students echo the stem.",
        tier2="Build Ali's 3 cubes, then 4 copies for Bilal.",
        watch="Saying “Bilal has 4 more.” “Count: are there 4 more cubes, or 4 copies of 3?”"),
    _gd(point="One equation gives two comparisons: 5 times as many as 7, and 7 times as many as 5.", say="“Which bar has 5 copies? Which has 7?”",
        ell="Sentence frames on the board for both. Choral read each one.",
        tier2="Build 5 towers of 7 cubes; then regroup as 7 towers of 5.",
        watch="Thinking 35 = 5 × 7 has only one meaning. “Look at the bottom bars: 7 fives.”"),
    _gd(point="Words to an equation: “is” means =, “6 times as many as 4” means 6 × 4.", say="“What does ‘is’ mean in math?”",
        ell="Write the sentence and the equation one under the other; draw arrows from each word to its symbol.",
        tier2="Give the frame □ = □ × □ and point to each box as you read.",
        watch="Writing 24 × 6 = 4. “The big amount goes first, then =.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the bars: 5 copies of 2 is 10. 10 = 5 × 2.", say="“How many cells? What is in each one?”",
        ell="Frame: “10 is 5 times as many as 2.” Partners say it before writing.",
        tier2="Skip count 2s on the cells with a finger.", watch="Writing 2 × 2 = 4. “Count all the cells in the blue bar.”"),
    _gd(point="Two sentences from 18 = 3 × 6.", say="“18 is 3 times as many as what? 6 times as many as what?”",
        ell="Partner A says “18 is 3 times as many as 6.” Partner B turns it around.",
        tier2="Forced choice: “18 is 3 times as many as 6, or 3 times as many as 3?”",
        watch="Writing 18 is 3 times as many as 3. “Look at the bar: 3 copies of which number?”"),
    _gd(point="Times as much is for money: b = 5 × 4 = QR 20.", say="“What does b stand for?”", student="“The book costs 5 times as much as the pen.”",
        ell="Teach “costs” and “times as much” (money). Point to “QR”.",
        tier2="Use play QR 1 notes: 5 piles of QR 4.", watch="Answering QR 9 (4 + 5). “Is it 5 more, or 5 times as much?”"),
    _gd(point="Times as many is copies, not more. A is 3 copies of 4; B is 3 more.", say="“Which big bar is made of copies of the small bar?”",
        ell="Teach “more” vs “times”. Gesture: add one block (more) vs make copies (times).",
        tier2="Build both with cubes: 4 then 4, 4, 4 (A); 4 then 4 and 3 (B).",
        watch="Choosing B because it has a 3. “Is 7 three copies of 4?”", reveals="Separates additive from multiplicative comparison."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Bars to equation: 28 = 4 × 7.",
        steps="1. Small bar: 7. 2. Count the copies: 4. 3. Write big = copies × small: 28 = 4 × 7.",
        tell="“Count the cells in the long bar. That is the times number.”",
        ell="Frame: “28 is 4 times as many as 7.” Say it, then write it.",
        tier2="Point and count the cells with a pencil.", watch="Writing 28 = 7 × 7. “How many cells did you count?”"),
    _gd(point="Equation to sentence: 20 is 4 times as many as 5.",
        steps="1. Find the big number: 20. 2. Find 5 in the equation. 3. The other number is the times: 4. 4. Write it.",
        tell="“The number after ‘is’ is how many copies.”",
        ell="Read the sentence aloud with a finger under each word.",
        tier2="Count the 5 cells on the bar.", watch="Writing 5. “How many copies of 5 make 20?”"),
    _gd(point="Sentence to equation: 15 = 3 × 5.",
        steps="1. Big number first: 15. 2. “is” → =. 3. “3 times as many as 5” → 3 × 5.",
        tell="“Look for ‘is’: it means equals.”",
        ell="Underline “is” and write = above it.",
        tier2="Give the frame 15 = □ × □.", watch="Writing 15 + 3 = 5 or 3 + 5. “Times, not plus.”"),
    _gd(point="★★ One equation, two sentences.",
        steps="1. 42 is 6 times as many as 7. 2. Swap: 42 is 7 times as many as 6.",
        tell="“Use both numbers. Each one gets a turn as the small amount.”",
        ell="Frame both sentences; partners say them before writing.",
        tier2="Draw a quick bar for 7 with 6 copies.", watch="Writing the same sentence twice. “Swap the 6 and the 7.”"),
    _gd(point="★★ Money: j = 4 × 8 = QR 32.",
        steps="1. Khadija has QR 8. 2. Jaber has 4 copies of QR 8. 3. j = 4 × 8 = 32. 4. Answer: Jaber has QR 32.",
        tell="“Times as much money means copies of QR 8. Look out: do not add 4.”",
        ell="Point to “times as much”. Frame: “Jaber has 4 times as much as Khadija.”",
        tier2="Times table square: find 4 × 8. Or skip count 8s on the cells.",
        watch="Answering QR 12 (8 + 4). “Is it 4 more riyals or 4 copies of QR 8?”"),
    _gd(point="★★ Draw it: shade 1 cell for Maha, 3 cells for Luay; l = 3 × 7 = 21.",
        steps="1. Shade 1 cell for Maha and write 7. 2. Shade 3 cells for Luay, 7 in each. 3. l = 3 × 7 = 21.",
        tell="“Every cell is 7. Luay's bar is 3 copies.”",
        ell="Teach “shade” = color in. Frame: “Luay has 3 times as many as Maha.”",
        tier2="Build with cubes first: 1 tower of 7, then 3 towers.",
        watch="Shading 7 cells. “Each cell stands for 7 stickers.”"),
    _gd(point="★★★ Tiny mixes up more and times: 12 is 3 times as many as 4.", student="“Tiny is wrong. 3 more than 4 is 7. 12 is 3 times as many as 4.”",
        steps="1. Find 3 more than 4: 7. 2. Is that 12? No. 3. Circle No. 4. Write: “12 is 3 times as many as 4.”",
        tell="“Check Tiny: what is 3 more than 4?”",
        ell="Frame: “Tiny is wrong because ___.” Partners say it first.",
        tier2="Show bars A and B from We Do.", watch="Agreeing because 12 is bigger than 4. “What is 4 + 3?”",
        reveals="Separates times as many from more. Skip if overloaded."),
    _gd(point="★★★ 56 = 7 × 8: 7 times as many as 8, 8 times as many as 7.",
        steps="1. 56 = 7 × 8. 2. 56 is 7 times as many as 8. 3. 56 is 8 times as many as 7.",
        tell="“Find the fact for 56 first.”",
        ell="Read both frames aloud; students echo.",
        tier2="Times table square: find 56.", watch="Writing 8 and 8. “Which number times 7 makes 56?”",
        reveals="Uses both comparisons in one fact. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="30 = 6 × 5 both ways.", reveals="Reads one equation as two comparisons.",
        ell="Read the question aloud. Point to the frames.",
        tier2="Times table square allowed. No other help: this is the check.",
        watch="Writing only one sentence, or the same one twice. Note it for tomorrow."),
    _gd(point="d = 4 × 9 = 36 pounds.", reveals="Writes a verbal comparison as an equation with a letter. Students who write 13 need the bars again.",
        ell="Read the question aloud. Point to “times as much”.",
        tier2="Read aloud and allow cubes or a times table square.",
        watch="Writing 9 + 4 = 13. Note it: re-teach with bars."),
]): p["guide"] = g


# ---------- Year build yb31 (24 Nov): 4-box spaced warm-up, student line, intro / steps / tools on every note,
# Qatari money, landscape boxes, test formats (a) b) c) d), true / false) ----------
from defs._yb31 import upgrade, done, big_boxes, Wm, big, mc, TF, BAR, MC, ARR, BOX, COL

L["youdo"][2].update(prompt="15 is 3 times as many as 5. Circle the equation.",
                     work=mc(["15 = 3 + 5", "15 = 3 × 5", "5 = 3 × 15", "15 = 5 − 3"]), a="b) 15 = 3 × 5")
L["youdo"][6].update(prompt="Tiny says: “12 = 3 × 4 means 12 is 3 more than 4.” Is it true or false?",
                     work=TF + lines(1), a="False. 3 more than 4 is 7. 12 is 3 times as many as 4.")

WARM4 = [
    Wm(big("6 × 8 ="), "48", "6 × 8 = ___", "Multiply", "fluency", calc=True),
    Wm(f'What time is 40 minutes after 2:30?{big("{B}")}', "3:10", "What time is 40 minutes after 2:30?", "Time", "last week"),
    Wm(big("458 + 375 ="), "833", "458 + 375 = ___", "Add", "last month", calc=True),
    Wm(f'Write the value of the 3 in 6,305.{big("{B}")}', "300", "Write the value of the 3 in 6,305.", "Place value", "last term"),
]
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we see equal groups as ×.", steps=["3 groups of 5.", "5 + 5 + 5 = 3 × 5.", "= 15."], tools=[ARR(3, 5)]),
        dict(intro="In this problem we multiply 6 by 4.", steps=["6 × 4: 4 groups of 6.", "= 24."], tools=[MC(4)]),
        dict(intro="In this problem we double 8.", steps=["Double means 2 times.", "2 × 8 = 16."], tools=[BAR(("8", 8), ("double", 16))]),
    ],
    "ido": [
        dict(intro="In this problem Bilal has 4 times as many cards as Ali.", steps=["Ali: 3 cards, 1 bar.", "Bilal: 4 copies of 3.", "12 = 4 × 3.", "12 is 4 times as many as 3."], tools=[BAR(("Ali", 3), ("Bilal", 12))]),
        dict(intro="In this problem we say 35 = 5 × 7 two ways.", steps=["5 copies of 7: 35 is 5 times as many as 7.", "7 copies of 5: 35 is 7 times as many as 5."], tools=[BAR(("7", 7), ("35", 35))]),
        dict(intro="In this problem we write a sentence as an equation.", steps=["24 is 6 times as many as 4.", "Is → =. Times as many as → ×.", "24 = 6 × 4."], tools=[BAR(("4", 4), ("24", 24))]),
    ],
    "wedo": [
        dict(intro="In this problem we write a sentence and an equation.", steps=["Blue is 5 copies of 2.", "10 is 5 times as many as 2.", "10 = 5 × 2."], tools=[BAR(("Red", 2), ("Blue", 10))]),
        dict(intro="In this problem we write 18 = 3 × 6 two ways.", steps=["18 is 3 times as many as 6.", "18 is 6 times as many as 3."], tools=[BAR(("6", 6), ("18", 18))]),
        dict(intro="In this problem a book costs 5 times as much as a pen.", steps=["5 copies of QR 4.", "b = 5 × 4 = 20.", "The book costs QR 20."], tools=[BAR(("Pen", 4), ("Book", 20))]),
        dict(intro="In this problem we choose the right bars.", steps=["A: 3 copies of 4 = 12.", "B: 4 and 3 more = 7.", "A matches. 12 = 3 × 4."], tools=[BAR(("4", 4), ("12", 12))]),
    ],
    "youdo": [
        dict(intro="In this problem we write the equation for the bars.", tools=[BAR(("7", 7), ("28", 28))]),
        dict(intro="In this problem we finish the sentence.", tools=[BAR(("5", 5), ("20", 20))]),
        dict(intro="In this problem we choose the equation.", point="★ “Times as many” is ×, “is” is =: 15 = 3 × 5.",
             steps="1. 15 is → 15 =. 2. 3 times as many as 5 → 3 × 5. 3. Circle b).",
             tell="“Times means ×. Is means =.”", ell="Read each choice aloud. Point to the × sign.",
             tier2="Bars: 1 bar of 5, then 3 copies of 5.", watch="Circling a) 15 = 3 + 5. Response: “Is 3 + 5 equal to 15?”",
             tools=[BAR(("5", 5), ("15", 15))]),
        dict(intro="In this problem we write two sentences for 42.", tools=[MC(7)]),
        dict(intro="In this problem Jaber has 4 times as much money.", tools=[BAR(("Khadija", 8), ("Jaber", 32))]),
        dict(intro="In this problem we shade the bars.", tools=[BAR(("Maha", 7), ("Luay", 21))]),
        dict(intro="In this problem we check Tiny's sentence.", point="★★★ 12 = 3 × 4 means 3 copies of 4, not 3 more, so it is false.",
             steps="1. 3 more than 4 is 7. 2. 3 times as many as 4 is 12. 3. Tiny is wrong: circle False.",
             tell="“More means add. Times as many means copies.”", ell="Frame: “It is false because 12 is ___ times as many as 4.”",
             tier2="Cubes: build 4, then 3 copies of 4.", watch="Circling True. Response: “Is 4 + 3 equal to 12?”", tools=[BAR(("4", 4), ("12", 12))]),
        dict(intro="In this problem we fill in both numbers for 56.", tools=[MC(8)]),
    ],
    "exit": [
        dict(intro="In this problem we write two sentences for 30.", steps=["30 is 6 times as many as 5.", "30 is 5 times as many as 6."]),
        dict(intro="In this problem a big dog weighs 4 times as much as a puppy.", steps=["d = 4 × 9.", "d = 36 pounds."]),
    ],
}, WARM4, "In this lesson we will say times as many. 12 = 4 × 3 means 12 is 4 times as many as 3.",
   "Multiplication chart for box 1; a clock for box 2; grid paper for box 3; place value chart for box 4.",
   learn=dict(intro="In this part we learn 3 words: compare, times as many, equation.",
              point="Times as many means copies of the small amount: 4 copies of 3 make 12, so 12 = 4 × 3."))
L["youdo"][7]["work"] = f'<p class="frame">56 is {BOX} times as many as 8.</p><p class="frame">56 is {BOX} times as many as 7.</p>'
big_boxes(L)
done(L)


# ---- 27 Nov (QA qw7): Visual / concrete support card on every problem, warm-up wording and tools (pre-loaded)
from lessons import _gd as _gd0


def _sup(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    """append the support card to each problem's note; a note with no Tools row gets the card's tools as its Tools row."""
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = str(p.get("guide") or "")
            if 'class="gtools"' not in g.split("<details")[0]: g = _gd0(tools=s["tools"]) + g
            p["guide"] = g + _gd0(support=s)


EQG = lambda g, e: {"k": "barmodel", "mode": "equal", "groups": g, "each": e, "total": g * e}


def _times(small, n, a="the small amount", b="the big amount", unit="cubes", both=False):
    """support card: n times as many as small, built as copies of a cube tower."""
    big_ = small * n
    c = [f"Build a tower of {small} cubes for {a}.", f"Make {n} towers just like it for {b}.", f"Count all the cubes: {n} × {small} = {big_}."]
    if both: c.append(f"Regroup the {big_} cubes into towers of {n}: there are {small} of them. So it is also {small} times as many as {n}.")
    v = [f"Draw 1 box with {small} in it. Under it draw {n} boxes, each with {small}.", f"Write {big_} = {n} × {small}."]
    return _sup(c, v, f"“{big_} is {n} times as many as {small}: {n} copies of {small}, not {n} more.”",
                [BAR((str(small), small), (str(big_), big_)), EQG(n, small)])


_add_support(L, {
    "prereq": [
        _sup(["Make 3 cube towers of 5.", "Count in 5s: 5, 10, 15."], ["Draw 3 rows of 5 dots. Write 5 + 5 + 5 = 3 × 5 = 15."], "“3 groups of 5 is 3 × 5.”", [ARR(3, 5), EQG(3, 5)]),
        _sup(["Make 6 towers of 4 cubes.", "Count in 4s: 4, 8, 12, 16, 20, 24."], ["Draw a 6 by 4 array. Count in 4s."], "“6 groups of 4 is 24.”",
             [{"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "multchart", "hit": [6, 4]}]),
        _sup(["Make a tower of 8 cubes. Make 1 more the same.", "Count both: 16."], ["Draw 2 bars of 8 side by side: 16."], "“Double means 2 times.”", [EQG(2, 8)]),
    ],
    "ido": [_times(3, 4, "Ali", "Bilal", "cards"), _times(7, 5, both=True), _times(4, 6)],
    "wedo": [_times(2, 5, "Red", "Blue"), _times(6, 3, both=True), _times(4, 5, "the pen (QR 4)", "the book"),
             _sup(["Build A: a tower of 4, then 3 towers of 4: 12.", "Build B: a tower of 4, then a tower of 4 and 3 more cubes: 7.", "Only A is copies of 4."],
                  ["Draw both bars. Ring each copy of 4. A has 3 copies; B has 1 copy and 3 more."], "“Times as many is copies, not more.”",
                  [BAR(("4", 4), ("12", 12)), BAR(("4", 4), ("7", 7))])],
    "youdo": [_times(7, 4), _times(5, 4), _times(5, 3), _times(7, 6, both=True), _times(8, 4, "Khadija (QR 8)", "Jaber"), _times(7, 3, "Maha", "Luay", "stickers"),
              _sup(["Build a tower of 4. Add 3 more cubes: 7.", "Build 3 towers of 4: 12.", "12 is 3 times as many, not 3 more."],
                   ["Draw 4 + 3 = 7 and 3 × 4 = 12 side by side."], "“More means add. Times as many means copies.”", [BAR(("4", 4), ("12", 12)), EQG(3, 4)]),
              _sup(["Take 56 cubes. Make towers of 8: 7 towers.", "Make towers of 7 instead: 8 towers."], ["Draw a 7 by 8 array: 7 rows of 8, or 8 columns of 7."],
                   "“56 = 7 × 8, so it is 7 times as many as 8 and 8 times as many as 7.”", [{"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "multchart", "hit": [7, 8]}])],
    "exit": [_times(5, 6, both=True), _times(9, 4, "the puppy (9 pounds)", "the big dog")],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we multiply 6 × 8.", steps=["Think 5 × 8 = 40.", "Add 1 more eight: 48.", "Write 48."],
       point="6 eights is 5 eights and 1 more eight: 40 + 8 = 48.", ell="Frame: “6 × 8 = 48.”", tier2="Count in 8s on a multiplication chart.",
       watch="Writing 42 or 56. Response: “Count 6 groups of 8.”", tools=[{"k": "multchart", "hit": [6, 8]}],
       support=_sup(["Make 6 rows of 8 counters.", "5 rows: 40. 1 more row: 48."], ["Draw a 6 by 8 array split after 5 rows."],
                    "“5 eights and 1 more eight.”", [{"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}])),
    _gd0(intro="In this box we find the time 40 minutes after 2:30.", steps=["2:30 + 30 minutes = 3:00.", "10 more minutes: 3:10.", "Write 3:10."],
       point="Count on to the next hour first: 30 minutes to 3:00, then 10 more.", ell="Frame: “40 minutes after 2:30 is 3:10.”",
       tier2="Move the minute hand on a clock in 5s.", watch="Writing 2:70. Response: “60 minutes make 1 hour.”", tools=[{"k": "clock", "time": "2:30", "to": "3:10"}],
       support=_sup(["Set a clock to 2:30.", "Move the minute hand 30 minutes to 3:00.", "Move 10 more: 3:10."], ["Time line: 2:30 to 3:00 is 30, 3:00 to 3:10 is 10."],
                    "“Go to the next hour first.”", [{"k": "clock", "time": "2:30", "to": "3:10"}])),
    _gd0(intro="In this box we add 458 + 375.", steps=["Ones: 8 + 5 = 13. Exchange 10 ones.", "Tens: 5 + 7 + 1 = 13. Exchange 10 tens.", "Hundreds: 4 + 3 + 1 = 8. Write 833."],
       point="When a place has 10 or more, we exchange 10 for 1 in the next place.", ell="Frame: “458 + 375 = 833.”", tier2="Base 10 on a place value chart.",
       watch="Writing 723 (no exchange). Response: “13 ones: exchange 10 ones for 1 ten.”", tools=[COL("+", 458, 375)],
       support=_sup(["Build 458 and 375 with base 10.", "Ones: 13, swap 10 for 1 ten. Tens: 13, swap 10 for 1 hundred.", "Read 833."],
                    ["Number line: 458, jump 300 to 758, jump 75 to 833."], "“10 ones make 1 ten. 10 tens make 1 hundred.”",
                    [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": "458"}, {"k": "numberline", "from": 450, "to": 840, "open": True, "jumps": [[458, 758, "+300"], [758, 833, "+75"]]}])),
    _gd0(intro="In this box we find the value of the 3 in 6,305.", steps=["Write 6,305 in a place value chart.", "The 3 is in the hundreds.", "Write 300."],
       point="A digit's value depends on its place: 3 hundreds is 300.", ell="Frame: “The 3 is worth 300.”", tier2="Name the places from the right.",
       watch="Writing 3 or 3,000. Response: “Which place is it in?”", tools=[{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,305"}],
       support=_sup(["Build 6,305 with counters.", "Count the hundreds counters: 3. 3 hundreds = 300."], ["Part-whole: 6,305 = 6,000 + 300 + 5."],
                    "“The place tells what the digit is worth.”", [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,305"}, {"k": "partwhole", "whole": 6305, "parts": [6000, 300, 5]}])),
]


# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "multchart", "hit": [6, 8]}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "column", "op": "x", "a": "6", "b": "8"}],
        [{"k": "clock", "time": "2:30", "to": "3:10"}, {"k": "timeline", "start": "2:30", "end": "3:10", "ticks": 5}],
        [{"k": "column", "op": "+", "a": "458", "b": "375", "mode": "steps"}, {"k": "base10", "a": 458, "b": 375, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "458"}],
        [{"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,305"}, {"k": "arrowcards", "n": 6305, "split": True}, {"k": "numberline", "from": 6000, "to": 7000, "step": 100, "labels": "ends", "marks": [6305]}],
    ],
    "prereq": [
        [{"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "barbuilder", "story": "Look at the groups. 5 + 5 + 5 = × 5 =", "target": {"mode": "equal", "groups": 3, "each": 5, "total": 15}}, {"k": "column", "op": "+", "a": "5", "b": "5"}],
        [{"k": "multchart", "col": 4}, {"k": "column", "op": "x", "a": "6", "b": "4"}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "double", "value": 16}]}, {"k": "barbuilder", "story": "Double 8 = 2 × 8 =", "target": {"mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "double", "value": 16}]}}, {"k": "column", "op": "x", "a": "2", "b": "8"}],
    ],
    "ido": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Ali", "value": 3}, {"label": "Bilal", "value": 12}]}, {"k": "barbuilder", "story": "Ali has 3 cards. Bilal has 4 times as many cards as Ali.", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 3}, {"label": "Bilal", "value": 12}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "35", "value": 35}]}, {"k": "barbuilder", "story": "35 = 5 × 7. Say it two ways.", "target": {"mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "35", "value": 35}]}}, {"k": "column", "op": "x", "a": "5", "b": "7"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "24", "value": 24}]}, {"k": "barbuilder", "story": "24 is 6 times as many as 4. Write the equation.", "target": {"mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "24", "value": 24}]}}],
    ],
    "wedo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Red", "value": 2}, {"label": "Blue", "value": 10}]}, {"k": "barbuilder", "story": "Write a sentence and an equation.", "target": {"mode": "compare", "bars": [{"label": "Red", "value": 2}, {"label": "Blue", "value": 10}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "18", "value": 18}]}, {"k": "barbuilder", "story": "18 = 3 × 6. Write two sentences.", "target": {"mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "18", "value": 18}]}}, {"k": "column", "op": "x", "a": "3", "b": "6"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Pen", "value": 4}, {"label": "Book", "value": 20}]}, {"k": "barbuilder", "story": "A pen costs QR 4. A book costs 5 times as much as the pen. How much is the book?", "target": {"mode": "compare", "bars": [{"label": "Pen", "value": 4}, {"label": "Book", "value": 20}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}, {"k": "barbuilder", "story": "Which bars show “12 is 3 times as many as 4”?", "target": {"mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}}],
    ],
    "youdo": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "28", "value": 28}]}, {"k": "barbuilder", "story": "Write the equation.", "target": {"mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "28", "value": 28}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "20", "value": 20}]}, {"k": "barbuilder", "story": "20 = 4 × 5. Finish the sentence.", "target": {"mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "20", "value": 20}]}}, {"k": "column", "op": "x", "a": "4", "b": "5"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "15", "value": 15}]}, {"k": "barbuilder", "story": "15 is 3 times as many as 5. Circle the equation.", "target": {"mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "15", "value": 15}]}}],
        [{"k": "multchart", "col": 7}, {"k": "barbuilder", "story": "42 = 6 × 7. Write two sentences.", "target": {"mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "42", "value": 42}]}}, {"k": "column", "op": "x", "a": "6", "b": "7"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Khadija", "value": 8}, {"label": "Jaber", "value": 32}]}, {"k": "barbuilder", "story": "Khadija has QR 8. Jaber has 4 times as much money. How much does Jaber have?", "target": {"mode": "compare", "bars": [{"label": "Khadija", "value": 8}, {"label": "Jaber", "value": 32}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "Maha", "value": 7}, {"label": "Luay", "value": 21}]}, {"k": "barbuilder", "story": "Maha has 7 stickers. Luay has 3 times as many. Shade the bars. Write the equation.", "target": {"mode": "compare", "bars": [{"label": "Maha", "value": 7}, {"label": "Luay", "value": 21}]}}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}, {"k": "barbuilder", "story": "Tiny says: “12 = 3 × 4 means 12 is 3 more than 4.” Is it true or false?", "target": {"mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}}, {"k": "column", "op": "x", "a": "3", "b": "4"}],
        [{"k": "multchart", "col": 8}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "countingstick", "step": 8}],
    ],
    "exit": [
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "30", "value": 30}]}, {"k": "barbuilder", "story": "Write two sentences for 30 = 6 × 5.", "target": {"mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "30", "value": 30}]}}, {"k": "column", "op": "x", "a": "6", "b": "5"}],
        [{"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "36", "value": 36}]}, {"k": "barbuilder", "story": "A puppy weighs 9 pounds. A big dog weighs 4 times as much. Write an equation. How much does the big dog weigh?", "target": {"mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "36", "value": 36}]}}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}, {"k": "array", "rows": 6, "cols": 8, "split": 5, "showTotal": True}),
        ({"k": "clock", "time": "2:30", "to": "3:10"}, [{"k": "timeline", "start": "2:30", "end": "3:10", "ticks": 5}, {"k": "clock", "time": "2:30", "to": "3:10"}]),
        ([{"k": "base10", "a": 458, "b": 375, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": "458"}], {"k": "numberline", "from": 450, "to": 840, "open": True, "jumps": [[458, 758, "+300"], [758, 833, "+75"]]}),
        ({"k": "pvchart", "cols": ["Th", "H", "T", "O"], "digits": "6,305"}, {"k": "partwhole", "whole": 6305, "parts": [6000, 300, 5]}),
    ],
    "prereq": [
        ({"k": "array", "rows": 3, "cols": 5, "showTotal": True}, {"k": "array", "rows": 3, "cols": 5, "showTotal": True}),
        ({"k": "array", "rows": 6, "cols": 4, "showTotal": True}, {"k": "array", "rows": 6, "cols": 4, "showTotal": True}),
        ({"k": "array", "rows": 8, "cols": 2, "showTotal": True}, {"k": "barmodel", "mode": "equal", "groups": 2, "each": 8, "total": 16}),
    ],
    "ido": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "3", "value": 3}, {"label": "12", "value": 12}]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 3, "total": 12}),
        ({"k": "array", "rows": 7, "cols": 5, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "35", "value": 35}]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "24", "value": 24}]}, {"k": "barmodel", "mode": "equal", "groups": 6, "each": 4, "total": 24}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "2", "value": 2}, {"label": "10", "value": 10}]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 2, "total": 10}),
        ({"k": "array", "rows": 6, "cols": 3, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "6", "value": 6}, {"label": "18", "value": 18}]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "20", "value": 20}]}, {"k": "barmodel", "mode": "equal", "groups": 5, "each": 4, "total": 20}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}),
    ],
    "youdo": [
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "28", "value": 28}]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 7, "total": 28}),
        ({"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "20", "value": 20}]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "15", "value": 15}]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 5, "total": 15}),
        ({"k": "array", "rows": 7, "cols": 6, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "42", "value": 42}]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "8", "value": 8}, {"label": "32", "value": 32}]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 8, "total": 32}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "7", "value": 7}, {"label": "21", "value": 21}]}, {"k": "barmodel", "mode": "equal", "groups": 3, "each": 7, "total": 21}),
        ({"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "4", "value": 4}, {"label": "12", "value": 12}]}),
        ({"k": "array", "rows": 7, "cols": 8, "showTotal": True}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}),
    ],
    "exit": [
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "5", "value": 5}, {"label": "30", "value": 30}]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "9", "value": 9}, {"label": "36", "value": 36}]}, {"k": "barmodel", "mode": "equal", "groups": 4, "each": 9, "total": 36}),
    ],
})
# ---- end best tools ----
