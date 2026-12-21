"""G2 · Multiply by 4.
Sources: WRM Y3 Autumn Block 3 Step 9 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 4 in boxes and on
plates, arrays, towers of cubes, number lines with jumps of 4, bar models of 4s and a "double, double" chain.
Money is in dirhams (generic Qatari money)."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._yb03 import W, eq, eqs, calc, picks, upgrade, pv3, shown, poly


def sent(per):
    return frame(f'{BOX} groups of {per}') + frame(f'{BOX} × {per} = {BOX}')
from defs._g2_mult import (cols_array, groups, array, jumps, bar, chain, label, roomy, pw, vis, frame, add_frame, sentence,
                           BLUE, RED, GRN, YEL)


def mult():
    return frame(f'{BOX} × {BOX} = {BOX}')


def dd(n, blank=True):
    """n, doubled, doubled again."""
    return chain([n, None, None] if blank else [n, 2 * n, 4 * n], ["double", "double"])


L = dict(
    id="G2_Multiply_by_4", warm_h=30, check_h=48,
    tools=["counters", "numberline", "cube", "multchart"],
    grade="Grade 2",
    title="Multiply by 4",
    ican="I can multiply by 4 using equal groups of 4 and doubling.",
    ccss="2.OA.C.4, 3.OA.A.1, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 9",
    warm_domains=["Add", "Place value", "Money", "Shapes"],
    prereq=[
        dict(q='Count in 4s.' + eq("8, 12, {B}"), a="16", slide="Count in 4s: 8, 12, ___"),
        dict(q=f'<p class="big">Double 6 = {SBOX}</p>', a="12", slide="Double 6 = ___"),
        dict(q=f'Count the groups of 4.<div class="vis">{groups(3, 4, r=8)}</div>' + eq("{B}"), a="3", slide="How many groups of 4?"),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("repeated addition", "add the same number again"), ("double", "2 times as many")],
        svg=svg.stack(groups(3, 4, r=12), jumps(4, 3, unit=96), gap=14),
        rule="3 equal groups of 4. 4 + 4 + 4 = 12. 3 × 4 = 12. To multiply by 4: double, then double again.",
        stem="___ groups of 4 = ___ × 4 = ___.",
    ),
    ido=[
        dict(prompt="How many counters?", svg=groups(8, 4, r=8, per_row=8, shape="box", color=RED),
             work=frame(f'{BOX} × 4 = {BOX}'), a="8 groups of 4. 8 × 4 = 32",
             notes="DO: Touch each box. ASK: 'How many boxes? How many in each box?' SAY: 'There are 8 equal groups of 4.' Count in 4s: 4, 8, 12 … 32. SAY: '8 groups of 4. 8 × 4 = 32.' ASK: 'Is the answer 8?' (No, 8 is the number of groups.)"),
        dict(prompt="Double, then double again: 7 × 4.", svg=roomy(chain([7, 14, 28], ["double", "double"], w=96, h=96)),
             work=frame(f'7 × 2 = {BOX}' + '&nbsp;' * 6 + f'7 × 4 = {BOX}'), a="7 × 2 = 14, so 7 × 4 = 28",
             notes="SAY: '4 is double 2. So to multiply by 4, double, then double again.' Point: 'Double 7 is 14. That is 7 × 2. Double 14 is 28. That is 7 × 4.' ASK: 'Why double twice?' (2 × 2 = 4)."),
    ],
    wedo=[
        dict(prompt="Count in 4s on the number line.", wide=True, svg=jumps(4, 5, blanks={3, 4, 5}, unit=80),
             work=frame(f'5 × 4 = {BOX}'), a="12, 16, 20. 5 × 4 = 20",
             notes="Jump together with your finger: '+4, +4.' Students write each number. ASK: 'How many jumps of 4 to get to 20?' (5, so 5 × 4 = 20.)"),
        dict(prompt="Write two multiplication sentences for the array.", svg=array(4, 10, r=9, gap=24, color=BLUE),
             work=mult() + mult(), a="4 × 10 = 40, 10 × 4 = 40",
             notes="Point along the rows: '4 rows of 10: 4 × 10.' Then down the columns: '10 columns of 4: 10 × 4.' ASK: 'Same counters? Same total?' (Yes, 40.)"),
        dict(prompt="Dana sells 9 cards. Each card is 4 dirhams. Find how much money Dana gets.", svg=bar(4, 9, None, w=330),
             work=frame(f'9 × 4 = {BOX}' + '&nbsp;' * 6 + f'{BOX} dirhams'), a="9 × 4 = 36. 36 dirhams",
             notes="ASK: 'How many parts? How much in each part?' Count in 4s along the bar together. Partners say: '9 groups of 4 is 36.'"),
        dict(prompt="Pencils come in sets of 4. There are 29 children. The teacher has 8 sets. Are there enough pencils?",
             svg=label(groups(8, 4, r=9, per_row=4, shape="box", color=YEL), "8 sets of 4 pencils", 22),
             work=frame(f'8 × 4 = {BOX}') + yes_no(), a="8 × 4 = 32. Yes, 32 is more than 29",
             notes="ASK: 'What do we need to find?' (how many pencils). Double, double: 8, 16, 32. ASK: 'Is 32 more than 29?' Cold call for the stem."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=groups(5, 4, r=10, color=GRN, shape="box"),
             work=eqs("{B} boxes", "{B} in each box", "{B} in total"), a="5 · 4 · 20"),
        dict(stars=1, prompt="Complete.", svg=groups(2, 4, r=12, color=YEL), work=frame(f'{BOX} × 4 = {BOX}'), a="2 × 4 = 8"),
        dict(stars=1, prompt="4 towers of 3 cubes. How many cubes?", svg=roomy(label(cols_array(3, 4, r=13, gap=36, color=GRN), "4 towers of 3", 22)),
             work=frame(f'3 + 3 + 3 + 3 = {BOX}') + frame(f'4 × 3 = {BOX}'), a="12 · 12"),
        dict(stars=2, prompt="Fill in the missing number.", svg=bar(4, 7, None, w=330), work=mult(), a="7 × 4 = 28"),
        dict(stars=2, prompt="Double, then double again.", svg=dd(11), work=frame(f'11 × 4 = {BOX}'), a="22, 44. 11 × 4 = 44"),
        dict(stars=2, prompt="Count in 4s. Fill in the number line.", svg=jumps(4, 6, blanks={2, 4, 5, 6}, unit=56),
             work=frame(f'6 × 4 = {BOX}'), a="8, 16, 20, 24. 6 × 4 = 24"),
        dict(stars=3, prompt="Rashid says: to multiply by 4, double the number, then double again. Is Rashid correct? Try it with 5 × 4.",
             work=yes_no() + frame(f'5 → {BOX} → {BOX}') + frame(f'5 × 4 = {BOX}'), a="Yes. 5 → 10 → 20, and 5 × 4 = 20"),
        dict(stars=3, prompt="A bottle holds 4 liters of juice. Ms Huda needs 30 liters. Ms Huda has 7 bottles. Is that enough?",
             work=frame(f'7 × 4 = {BOX}') + yes_no(), a="7 × 4 = 28. No, 28 is less than 30"),
    ],
    exit=[
        dict(wide=True, prompt="An array has 4 rows of 5. Write two × facts.",
             svg=array(4, 5, r=11, gap=30), work=mult() + mult(), a="4 × 5 = 20, 5 × 4 = 20"),
        dict(wide=True, prompt="Double it twice to find 6 × 4.",
             svg=dd(6), work=frame(f'6 × 4 = {BOX}'), a="6 → 12 → 24. 6 × 4 = 24"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 9), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 9 · Multiply by 4"
L["guide_url"] = "https://drive.google.com/file/d/16Hprw8fztKGyk2Yo_BaChbVzC2Ceo5rr/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Multiplying by 4 means equal groups of 4: equal groups, repeated addition, then the × fact, and × 4 is “double, then double again”: “___ groups of 4 = ___ × 4 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> the answer is the total, not the number of groups. × 4 = double, double (7 → 14 → 28).</div>
<h4>Key model</h4><p>Equal groups of 4, an array, a number line with jumps of 4, a bar model of 4s.</p>
<h4>Avoid</h4><p>Drilling the whole 4 times-table for recall (that is a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, place value, money, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 4s: 4, 8, 12, 16.</li><li>Double 6.</li><li>Count groups of 4.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 4s is not reliable, run the instructional assistant pre-teach first (count in 4s; 5 rows of 4; 3 rows of 4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each group</li><li><b>repeated addition</b> = add the same number again</li><li><b>double</b> = 2 times as many</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups? How many in each group?”</li><li>“Write the repeated addition, then the × fact.”</li><li>“Double it, then double again. What do you get?”</li></ul>
<h4>Routine</h4><p>Count it in 4s, say the stem, write the × fact, check by doubling twice. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count on in 4s (groups, dice, number line).</li><li>Write equal groups as repeated addition.</li><li>Write it as ___ × 4; read the array both ways.</li><li>Double, then double again.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes the number of groups as the answer:</b> “8 groups, but how many altogether?”</li><li><b>Doubles once only</b> (7 × 4 = 14): “That is 7 × 2. Double again.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the groups, partner B says the × fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Miscounts in 4s:</b> “Point to each jump of 4.”</li><li><b>Word problems:</b> “How many groups? How many in each?” before calculating.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 8 × 4 28 or 32?” Then double, double to check.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal groups of 4, repeated addition and the × fact, with the array and number line. Leave the ★★★ Rashid and juice problems until the core link is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 rows of 5: 4 × 5 = 20 and 5 × 4 = 20. Shows: links the array to × 4 both ways.</li><li>6 → 12 → 24, so 6 × 4 = 24. Shows: applies the double, double strategy.</li></ul>
<h4>Show call</h4><p>“7 × 4: show me double, double.” (7 → 14 → 28.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of 4 = ___ × 4 = ___.” “Double ___ is ___. Double again is ___.”</p><h4>Support</h4><p>Counters, cubes and a 0 to 40 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10, play dirham coins (1, 5, 10, 25, 50 dh) and shape cards on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 4s.", say="“4, 8, 12… keep going.”",
        ell="Point to each number as students say it together. Frame: “After 12 comes ___.”",
        tier2="Count along a number line in 4s, or whisper 1, 2, 3 and say the 4s loudly.",
        watch="Uneven steps such as 14. Response: “Start at 12. Count on 4 more on your fingers: 13, 14, 15, 16.”",
        stuck="Gate: if counting in 4s is not reliable, run the instructional assistant pre-teach first."),
    _gd(point="Double a number.", say="“Double 6? 6 and 6 more.”",
        ell="Pre-teach “double” with two hands showing the same number. Frame: “Double 6 is ___.”",
        tier2="Build 6 and 6 more on two ten frames and count the total.",
        watch="Double 6 = 8 (adding 2). Response: “Double means the same number again. 6 and 6.”"),
    _gd(point="Count the groups, not the counters.", say="“How many groups? How many in each?”",
        ell="Point to each plate: “one group of 4, two groups of 4…” Frame: “There are ___ groups.”",
        tier2="Students circle each group with a finger and tally one mark per group.",
        watch="Answering 12 (the total). Response: “That is how many counters. How many groups?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal groups, repeated addition, double.", point="Equal groups of 4, repeated addition and × 4 are the same idea. × 4 is double, then double again.",
                       ell="Pre-teach 3 words only: equal groups, repeated addition, double. Say each word, students repeat, point to the picture.",
                       student="“___ groups of 4 = ___ × 4 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 4 with counters and mark the jumps on the number line before writing.")
for p, g in zip(L["ido"], [
    _gd(point="Equal groups of 4 to a × fact.", say="“How many groups? How many in each group?”", student="“There are 8 equal groups of 4. 8 × 4 = 32.”",
        ell="Point to each box and count in 4s. Students echo “8 groups of 4” twice, choral then partner.",
        tier2="Cover all but the first box, then uncover one box at a time as the class counts on in 4s.",
        watch="Writing 8 (the number of groups) as the answer. Response: “8 is the groups. How many counters altogether?”"),
    _gd(point="× 4 is double, then double again.", say="“Double it, then double again. What do you get?”", student="“Double 7 is 14. Double 14 is 28. 7 × 4 = 28.”",
        ell="Gesture “double” with two hands each time you say it. Frame: “Double ___ is ___.”",
        tier2="Keep the chain on the board all lesson. Build 7 and 7 with cubes, then push two of those together.",
        watch="Doubling once only (14). Response: “That is 7 × 2. Double again.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Each jump is 4; count the jumps.", say="“How many jumps of 4 to get to 20?”",
        ell="Say “jump” with a jump of the hand. Frame: “5 jumps of 4 is ___.”",
        tier2="Jump a finger along the line and say each number aloud before writing it.",
        watch="Writing 13 after 12 (counting in 1s). Response: “Each jump is 4. 12 and 4 more is…?”"),
    _gd(point="Read an array both ways.", say="“Rows or columns? Same total?”", student="“4 × 10 = 40 and 10 × 4 = 40.”",
        ell="Pre-teach “row” (sweep your arm across) and “column” (sweep down). Partners say both facts.",
        tier2="Cover all but one row with paper, count it in 10s, then reveal the next row.",
        watch="Writing 4 × 4 or 10 × 10. Response: “Count the rows. Now count in one row. Use both numbers.”"),
    _gd(point="Bar model: 9 parts of 4 dirhams.", say="“How many parts? How much in each part?”", student="“9 groups of 4 is 36.”",
        ell="Point to “each” and “cards” in the question. Frame: “Each card is 4 dirhams. 9 cards is ___.”",
        tier2="Count in 4s along the bar, touching each part. Give a 4s number line to check.",
        watch="Adding 9 + 4 = 13. Response: “There are 9 parts and each part is 4. Count in 4s 9 times.”"),
    _gd(point="Use × 4 to solve a problem, then compare.", say="“What do we need to find first?”", student="“8 × 4 = 32. 32 is more than 29, so yes.”",
        ell="Pre-teach “enough”: “enough means every child gets one.” Frame: “___ is more than 29, so ___.”",
        tier2="Smaller numbers first: “3 sets of 4 for 10 children?” Then do 8 sets.",
        watch="Stopping at 32 and not answering yes or no. Response: “Now compare. Is 32 more or less than 29?”",
        stuck="Forced choice: “Is 8 × 4 28 or 32?” then double, double."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Groups of 4: boxes, in each, total.",
        steps="1. Count the boxes. 2. Count in one box. 3. Count in 4s: “4, 8, 12, 16, 20.”",
        tell="“Look for three different numbers: the boxes, the number in each box, and the total.”",
        ell="Point to “boxes”, “in each”, “total” in the sentences. Students read each sentence aloud with a partner.",
        tier2="Build 5 groups of 4 with counters and fill one sentence at a time.",
        watch="Mixing up the boxes and the total. Response: “How many boxes can you touch? Write that first.”"),
    _gd(point="Two groups of 4.",
        steps="1. Count the groups. 2. Count in one group. 3. Write “groups × 4 = total”.",
        tell="“The first box is how many groups. The last box is how many altogether.”",
        ell="Frame: “2 groups of 4 is ___.” Say it, then write it.",
        tier2="Give 8 counters on 2 plates. Touch and count.",
        watch="Writing 4 × 4. Response: “How many groups can you see? Is it 4 or 2?”"),
    _gd(point="Towers of cubes: repeated addition and ×.",
        steps="1. Count the towers. 2. Count cubes in one tower. 3. Add 3 for each tower. 4. Write 4 × 3.",
        tell="“Write one 3 for each tower. Touch the tower as you write.”",
        ell="Pre-teach “tower” by building one. Frame: “4 towers of 3 is ___.”",
        tier2="Build 4 towers of 3 cubes and tick each tower as they write a 3.",
        watch="3 + 3 + 3 + 3 = 9 (missing a 3). Response: “Count your 3s. Are there 4 of them?”"),
    _gd(point="★★ Bar model: 7 parts of 4.",
        steps="1. Count the parts. 2. Read the number in each part. 3. Count in 4s: “parts × 4 = total.”",
        tell="“Count the parts first. Every part is worth 4.”",
        ell="Point to “part” and “total” on the bar. Frame: “7 parts of 4 is ___.”",
        tier2="Give a 4s number line and touch one part for each jump. Double, double as a check (7, 14, 28).",
        watch="Writing 11 (7 + 4). Response: “That is adding. How many 4s are there?”",
        reveals="Whether the student sees the number of parts and the size of each part."),
    _gd(point="★★ Double, double: 11 → 22 → 44.",
        steps="1. Double 11. 2. Double the answer. 3. Write 11 × 4 = the last number.",
        tell="“There are two doubles. Do not stop after the first one.”",
        ell="Students say each arrow: “Double 11 is ___. Double ___ is ___.”",
        tier2="Build 11 with base 10 (1 ten, 1 one) and double it, then double 22: double the tens, double the ones.",
        watch="Stopping at 22. Response: “22 is 11 × 2. Double again for × 4.”",
        reveals="The doubling strategy is secure."),
    _gd(point="★★ Number line in 4s to 24.",
        steps="1. Start at 0. 2. Add 4 for each jump. 3. Fill each box. 4. Count the jumps: “6 jumps of 4.”",
        tell="“Every jump is the same size: 4. Check the numbers you are given.”",
        ell="Students count aloud: “0, 4, 8…” Frame: “6 jumps of 4 is ___.”",
        tier2="Give a 4s hundred square or counting strip. Fill one box at a time with a finger jump.",
        watch="Steps of 2 or 3. Response: “Check: 4 to 12 is two jumps. What goes in between?”"),
    _gd(point="★★★ Test Rashid's rule with 5 × 4.", student="“Rashid is right. 5, 10, 20, and 5 × 4 = 20.”",
        steps="1. Double 5. 2. Double again. 3. Check 5 × 4 by counting in 4s. 4. Are they the same?",
        tell="“Test the rule. Do it, then check with another way.”",
        ell="Pre-teach “correct” = right. Frame: “Rashid is correct because ___.”",
        tier2="Forced choice first: “Is 5 × 4 10 or 20?” Then build 5 groups of 4 to check.",
        watch="Saying yes without trying it. Response: “Show me. Double 5. Now double again.”",
        reveals="Whether the student can test a rule with an example."),
    _gd(point="★★★ Use × 4, then compare with 30.", student="“7 × 4 = 28. 28 is less than 30, so no.”",
        steps="1. Find the total: 7 × 4. 2. Compare with 30. 3. Answer yes or no.",
        tell="“Two steps: find how much juice, then check if it is enough.”",
        ell="Pre-teach “enough” and “liters”. Frame: “28 is less than 30, so ___.”",
        tier2="Double, double with 7 (14, 28). Use a number line to compare 28 and 30.",
        watch="Saying yes because 28 is close to 30. Response: “Is 28 more or less than 30?”",
        reveals="Problem solving with × 4. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Two × facts for 4 rows of 5.",
        ell="Read the prompt aloud and point to rows. Frame: “4 rows of 5 is ___.”",
        tier2="Allow a ruler or card to cover rows while counting.",
        watch="Writing the same fact twice. Response: “Swap the numbers. Rows first, then columns.”",
        reveals="Links the array to × 4 both ways."),
    _gd(point="6 × 4 by doubling twice.",
        ell="Point to each arrow and say “double”. Frame: “Double 6 is ___.”",
        tier2="Allow cubes to build double 6 and double 12.",
        watch="Writing 12 for 6 × 4. Response: “12 is 6 × 2. Double again.”",
        reveals="Applies the double, double strategy. Students who write 12 doubled once only."),
]): p["guide"] = g

L["warm4"] = [
    W(calc("36 + 20"), "56", "36 + 20 = ___", "Add", "fluency", calc=True),
    W(f'Write the number.<div class="vis">{shown(pv3(6, 1, 2, r=15))}</div>' + eq("{B}"), "612", "Write the number: 6 hundreds, 1 ten, 2 ones. ___", "Place value", "last week"),
    W(f'Count the money.<div class="vis">{coins_svg([50, 10, 1, 1, 1], grade="Grade 2")}</div>' + eq("{B} dirhams"), "63 dirhams",
      "Count the money: 50 dh, 10 dh, 1 dh, 1 dh, 1 dh. ___ dirhams", "Money", "last month"),
    W(f'Count the sides.<div class="vis">{poly(8)}</div>' + eq("{B} sides"), "8 sides", "Count the sides of the shape. ___ sides", "Shapes", "last term"),
]
L["student_intro"] = "In this lesson we will multiply by 4. We will use equal groups of 4 and doubling."

# Upgrade (24 Nov): a student-facing Introduce line on every note, a 'why' on the teaching point, tools set up with the numbers.
upgrade(L, {
    "prereq": [
        ("In this problem we count on in 4s.", "Each step adds one more group of 4.", [{"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": [0, 4, 8, 12], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]], "marks": [{"at": 16, "show": "?"}], "answer": 16}]),
        ("In this problem we double 6.", "Double is 2 groups of the same number.", [{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}]),
        ("In this problem we count the groups of 4.", "The number of groups is not the total.", [{"k": "equalgroups", "groups": 3, "each": 4}]),
    ],
    "ido": [
        ("In this problem we count 8 boxes of 4 counters.", "8 groups of 4 is 4 added 8 times, so 8 × 4 is a short way to write it.", [{"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "answer": 32}, {"k": "multchart", "col": 4, "hit": [8, 4]}]),
        ("In this problem we double, then double again, to find 7 × 4.", "4 is 2 twos, so doubling twice multiplies by 4.", [{"k": "array", "rows": 4, "cols": 7, "split": 7, "showTotal": True}, {"k": "multchart", "col": 4, "hit": [7, 4]}]),
    ],
    "wedo": [
        ("In this problem we jump in 4s on a number line.", "Each jump is one group of 4; 5 jumps is 5 groups.", [{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0, 4, 8]}]),
        ("In this problem we write two multiplications for an array.", "Rows and columns are the same counters, so 4 × 10 = 10 × 4.", [{"k": "array", "rows": 4, "cols": 10, "showTotal": True}]),
        ("In this problem Dana sells 9 cards at 4 dirhams each.", "Each part of the bar is 4 dirhams, so 9 parts is 9 × 4.", [{"k": "barmodel", "mode": "equal", "groups": 9, "each": 4, "total": "?", "unit": "dirhams", "answer": 36}]),
        ("In this problem we check if 8 sets of 4 pencils are enough for 29 children.", "We find the total first, then compare it with 29.", [{"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "item": "pencils", "answer": 32}]),
    ],
    "youdo": [
        ("In this problem we count the boxes, the counters in each box, and the total.", None, [{"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}]),
        ("In this problem we write the multiplication for 2 groups of 4.", None, [{"k": "equalgroups", "groups": 2, "each": 4, "total": "?", "answer": 8}]),
        ("In this problem we count 4 towers of 3 cubes.", None, [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
        ("In this problem we find the whole of a bar with 7 parts of 4.", None, [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}]),
        ("In this problem we double 11 twice to find 11 × 4.", None, [{"k": "multchart", "col": 4, "hit": [11, 4]}]),
        ("In this problem we count in 4s to fill the number line.", None, [{"k": "numberline", "from": 0, "to": 24, "step": 4, "labels": [0, 4, 12]}]),
        ("In this problem we check Rashid's way to multiply by 4.", None, [{"k": "multchart", "col": 4, "hit": [5, 4]}]),
        ("In this problem we check if 7 bottles of 4 liters make 30 liters.", None, [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}]),
    ],
    "exit": [
        ("In this problem we write two multiplications for 4 rows of 5.", None, [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}]),
        ("In this problem we double twice to find 6 × 4.", None, [{"k": "multchart", "col": 4, "hit": [6, 4]}]),
    ],
})

# ---------------------------------------------------------------- qw3 (27 Nov): why on every You Do / exit point
from defs._yb03 import add_note as _why
for p, w in zip(L["youdo"] + L["exit"], [
    "5 boxes with 4 in each is 5 equal groups of 4, so counting in 4s 5 times gives the total: 5 × 4 = 20.",
    "2 groups of 4 is 4 + 4, so 2 × 4 = 8.",
    "4 towers with 3 in each is 4 equal groups of 3, so 3 + 3 + 3 + 3 and 4 × 3 both give 12.",
    "Every part of the bar is 4 and there are 7 parts, so the whole is 7 groups of 4: 28.",
    "4 is 2 × 2, so doubling twice multiplies by 4: 11, 22, 44.",
    "Each jump adds one more group of 4, so the 6th jump lands on 6 × 4 = 24.",
    "Doubling twice is × 2 × 2, which is × 4, so Rashid's rule always works.",
    "7 bottles of 4 liters is 7 groups of 4: 28 liters, and 28 is less than 30.",
    "The same 20 counters can be read as 4 rows of 5 or 5 columns of 4, so both facts are true.",
    "4 is 2 × 2, so doubling 6 twice gives 6 × 4: 12, then 24.",
]):
    p["guide"] = _why(p["guide"], None, w)

# ---------------------------------------------------------------- qw3 (27 Nov): every problem on paper
# The renderer left We Do 3 (Dana, 9 × 4 dirhams) and We Do 4 (pencils) on the slides only (Extra Practice full).
# Taken out instead: You Do ★ 2 × 4 (the same type as ★ 5 boxes of 4) and ★★ the 4s number line (the same as We Do 1).
L["youdo"].pop(5)
L["youdo"].pop(1)

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


EG = lambda g, e=4: {"k": "equalgroups", "groups": g, "each": e, "total": "?", "answer": g * e}
NL4 = lambda n: {"k": "numberline", "from": 0, "to": 4 * n + 4, "step": 4, "labels": "all", "jumps": [[4 * i, 4 * i + 4, "+4"] for i in range(n)]}


def _groups(n, what="counters"):
    return _S([f"Put out {n} plates.", f"Put 4 {what} on each plate.", f"Count in 4s: {', '.join(str(4 * i) for i in range(1, n + 1))}."],
              [f"Draw {n} rings with 4 dots in each.", f"Or jump in 4s {n} times on a number line."], f"“{n} groups of 4 is {4 * n}.”", [EG(n), NL4(n)])


def _dd(n):
    return _S([f"Make {n} with cubes.", f"Make another {n}: push them together. That is double: {2 * n}.", f"Make the same again and push together: {4 * n}."],
              [f"Draw {n} → {2 * n} → {4 * n} with 2 arrows.", f"Or draw 4 rows of {n} as an array: 2 rows is {2 * n}, 4 rows is {4 * n}."],
              f"“Double {n} is {2 * n}. Double {2 * n} is {4 * n}. So {n} × 4 = {4 * n}.”", [{"k": "array", "rows": 4, "cols": n, "split": n, "showTotal": True}, EG(n)])


_add_support(L, {
    "prereq": [
        _S(["Build cube towers of 4.", "Count them in 4s: 4, 8, 12, 16."], ["Number line 0 to 20: jump 4 each time.", "After 12 comes 16."], "“Add 4 each time.”", [NL4(4)]),
        _S(["Put 6 counters in one ten frame and 6 in another.", "Move 4 to fill the first frame: 10 and 2. 12."], ["Draw 6 dots and 6 more dots. Count all: 12."], "“Double means the same again.”",
           [{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}]),
        _S(["Put 4 counters on each of 3 plates.", "Touch each plate: 1, 2, 3 groups."], ["Draw a ring round each group.", "Count the rings: 3."], "“Count the groups, not the counters.”",
           [{"k": "equalgroups", "groups": 3, "each": 4}]),
    ],
    "ido": [_groups(8), _dd(7)],
    "wedo": [
        _S(["Jump a toy along a floor number line, 4 steps at a time.", "Count the jumps: 5. Land on 20."], ["Draw the number line 0 to 20 with 5 jumps of 4."], "“5 jumps of 4 is 20.”", [NL4(5)]),
        _S(["Build 4 rows of 10 cubes.", "Count the rows in 10s: 40.", "Turn the tray: 10 rows of 4. Still 40."], ["Draw the array. Ring a row of 10, then a column of 4."], "“Same counters, so same total.”",
           [{"k": "array", "rows": 4, "cols": 10, "showTotal": True}]),
        _S(["Put out 9 cards. Put 4 dh in coins on each card.", "Count the dirhams in 4s: 36."], ["Draw a bar with 9 parts of 4.", "Count in 4s along the bar."], "“9 cards, 4 dirhams each: 9 groups of 4.”",
           [{"k": "barmodel", "mode": "equal", "groups": 9, "each": 4, "total": "?", "unit": "dirhams", "answer": 36}, {"k": "coins", "coins": [1, 1, 1, 1]}]),
        _S(["Put 4 pencils (or straws) in each of 8 cups.", "Count in 4s: 32.", "Give one to each of 29 children: 3 left."], ["Double, double: 8, 16, 32.", "Number line: 32 is past 29."],
           "“Find the total. Then compare with 29.”", [EG(8), {"k": "compare", "a": 32, "b": 29}]),
    ],
    "youdo": [_groups(5),
              _S(["Build 4 towers of 3 cubes.", "Add the towers: 3, 6, 9, 12."], ["Draw 4 columns of 3 dots.", "Write 3 + 3 + 3 + 3 under it."], "“4 towers of 3 is 12.”",
                 [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}]),
              _S(["Lay 7 strips of 4 cubes end to end.", "Count in 4s: 28."], ["Draw the bar with 7 parts of 4.", "Count in 4s along it."], "“7 parts of 4 is 28.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}]),
              _dd(11), _dd(5),
              _S(["Put 4 liters (4 cubes) in each of 7 bottles (cups).", "Count in 4s: 28.", "Compare with 30: 2 short."], ["Bar of 7 parts of 4 = 28 next to a bar of 30."],
                 "“Find the total, then check if it is enough.”", [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "compare", "a": 28, "b": 30}])],
    "exit": [
        _S(["Build 4 rows of 5 cubes.", "Count rows: 5, 10, 15, 20. Count columns: 4, 8 ... 20."], ["Draw the array. Ring a row, then a column."], "“4 × 5 and 5 × 4 are the same 20.”",
           [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}]),
        _dd(6),
    ],
})

L["warm4_guides"] = [
    _gd(intro="Box 1: we add 20 to 36.", steps=["36 and 2 tens.", "Count on in 10s: 46, 56."], point="20 is 2 tens, so only the tens change: 3 tens + 2 tens = 5 tens.", ell="Frame: “36 + 20 = ___.”",
        tier2="Use a hundred square.", watch="Writing 38. Response: “20 is 2 tens.”", tools=[{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": [30, 36, 46, 56, 60], "jumps": [[36, 46, "+10"], [46, 56, "+10"]]}],
        support=_S(["Make 36 with 3 rods and 6 cubes.", "Add 2 rods.", "5 rods and 6 cubes: 56."], ["Hundred square: start at 36, go down 2 rows: 56."], "“Add the tens.”", [{"k": "hundred", "shade": [36, 46, 56]}])),
    _gd(intro="Box 2: we read a place value chart.", steps=["6 hundreds.", "1 ten.", "2 ones.", "612."], point="The column tells what each counter is worth: hundreds, tens, ones.", ell="Frame: “6 hundreds, 1 ten, 2 ones is ___.”",
        tier2="Use base 10.", watch="Writing 9 (counts counters). Response: “What is each column worth?”", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 612}],
        support=_S(["Build 612 with 6 flats, 1 rod, 2 cubes."], ["Write 6, 1, 2 in the H, T, O columns."], "“Each column has its own value.”", [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 612}])),
    _gd(intro="Box 3: we count dirhams.", steps=["50.", "60.", "61, 62, 63."], point="Start with the coin worth the most, then count on.", ell="Frame: “There are ___ dirhams.”",
        tier2="Use play coins.", watch="Writing 5 (coins). Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [50, 10, 1, 1, 1]}],
        support=_S(["Lay out play coins 50, 10, 1, 1, 1.", "Count on: 50, 60, 61, 62, 63."], ["Write the count under each coin."], "“Start with the biggest coin.”", [{"k": "coins", "coins": [50, 10, 1, 1, 1]}])),
    _gd(intro="Box 4: we count the sides.", steps=["Put a dot on one side.", "Count round: 8.", "8 sides."], point="Marking the first side stops us counting a side twice.", ell="Frame: “The shape has ___ sides.”",
        tier2="Trace each side with a finger.", watch="Writing 7 or 9. Response: “Start at the dot.”", tools=[{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}],
        support=_S(["Make the shape with 8 straws.", "Count the straws: 8."], ["Draw the shape. Number each side 1 to 8."], "“Each straw is one side.”", [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Equal groups of 4 first, then the array, then jumps of 4.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 30, "to": 60, "step": 2, "labels": [30, 36, 46, 56, 60], "jumps": [[36, 46, "+10"], [46, 56, "+10"]]}, {"k": "hundred", "shade": [36, 46, 56]}, {"k": "base10", "a": 36, "b": 20, "op": "+"}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 612}, {"k": "base10", "a": 612, "op": "show"}, {"k": "arrowcards", "n": 612, "split": True}],
        [{"k": "coins", "coins": [50, 10, 1, 1, 1]}, {"k": "numberline", "from": 50, "to": 63, "step": 1, "labels": [50, 60, 61, 62, 63], "jumps": [[50, 60, "+10"], [60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"]]}],
        [{"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "array", "rows": 3, "cols": 4}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": [0, 4, 8, 12], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]], "marks": [{"at": 16, "show": "?"}], "answer": 16}],
        [{"k": "tenframe", "count": 6, "count2": 6, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "equalgroups", "groups": 3, "each": 4}, {"k": "array", "rows": 3, "cols": 4}, {"k": "numberline", "from": 0, "to": 12, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "answer": 32}, {"k": "array", "rows": 8, "cols": 4}, {"k": "numberline", "from": 0, "to": 36, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"]]}],
        [{"k": "equalgroups", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "array", "rows": 4, "cols": 7, "split": 7, "showTotal": True}, {"k": "numberline", "from": 0, "to": 28, "step": 7, "labels": "all", "jumps": [[0, 7, "+7"], [7, 14, "+7"], [14, 21, "+7"], [21, 28, "+7"]]}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0, 4, 8]}, {"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "array", "rows": 5, "cols": 4}],
        [{"k": "array", "rows": 4, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}, {"k": "numberline", "from": 0, "to": 40, "step": 10, "labels": "all", "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"]]}],
        [{"k": "coins", "coins": [1, 1, 1, 1]}, {"k": "numberline", "from": 1, "to": 4, "step": 1, "labels": [1, 2, 3, 4], "jumps": [[1, 2, "+1"], [2, 3, "+1"], [3, 4, "+1"]]}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 4, "total": "?", "unit": "dirhams", "answer": 36}],
        [{"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "item": "pencils", "answer": 32}, {"k": "array", "rows": 8, "cols": 4}, {"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"]]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "array", "rows": 5, "cols": 4}, {"k": "numberline", "from": 0, "to": 24, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}],
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "barbuilder", "story": "Fill in the missing number.", "target": {"mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}}],
        [{"k": "equalgroups", "groups": 11, "each": 4, "total": "?", "answer": 44}, {"k": "array", "rows": 4, "cols": 11, "split": 11, "showTotal": True}, {"k": "numberline", "from": 0, "to": 44, "step": 11, "labels": "all", "jumps": [[0, 11, "+11"], [11, 22, "+11"], [22, 33, "+11"], [33, 44, "+11"]]}],
        [{"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "split": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "numberline", "from": 20, "to": 40, "step": 10, "labels": "ends", "marks": [28, 30]}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "compare", "a": 28, "b": 30}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}],
        [{"k": "equalgroups", "groups": 6, "each": 4, "total": "?", "answer": 24}, {"k": "array", "rows": 4, "cols": 6, "split": 6, "showTotal": True}, {"k": "numberline", "from": 0, "to": 24, "step": 6, "labels": "all", "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"], [18, 24, "+6"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 36, "b": 20, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 6}], {"k": "hundred", "shade": [36, 46, 56]}),
        ([{"k": "base10", "a": 612, "op": "show"}, {"k": "pvchart", "digits": 612}], {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 612}),
        ({"k": "coins", "coins": [50, 10, 1, 1, 1]}, {"k": "numberline", "from": 50, "to": 63, "step": 1, "labels": [50, 60, 61, 62, 63], "jumps": [[50, 60, "+10"], [60, 61, "+1"], [61, 62, "+1"], [62, 63, "+1"]]}),
        ({"k": "shapes2d", "shape": "octagon", "show": ["sides"]}, [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides"]}, {"k": "shapes2d", "shape": "octagon", "show": ["sides"]}]),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": [0, 4, 8, 12], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]], "marks": [{"at": 16, "show": "?"}], "answer": 16}),
        ({"k": "tenframe", "count": 6, "count2": 6, "frames": 2}, {"k": "tenframe", "count": 6, "count2": 6, "frames": 2}),
        ({"k": "equalgroups", "groups": 3, "each": 4}, {"k": "array", "rows": 3, "cols": 4}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "answer": 32}, {"k": "numberline", "from": 0, "to": 36, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"]]}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "array", "rows": 4, "cols": 7, "split": 7, "showTotal": True}),
    ],
    "wedo": [
        ({"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0, 4, 8]}, {"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}),
        ({"k": "array", "rows": 4, "cols": 10, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 10, "total": "?", "answer": 40}),
        ({"k": "coins", "coins": [1, 1, 1, 1]}, {"k": "barmodel", "mode": "equal", "groups": 9, "each": 4, "total": "?", "unit": "dirhams", "answer": 36}),
        ({"k": "equalgroups", "groups": 8, "each": 4, "total": "?", "item": "pencils", "answer": 32}, {"k": "numberline", "from": 0, "to": 32, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"]]}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "numberline", "from": 0, "to": 24, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}),
        ({"k": "equalgroups", "groups": 11, "each": 4, "total": "?", "answer": 44}, {"k": "array", "rows": 4, "cols": 11, "split": 11, "showTotal": True}),
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": "?", "answer": 20}, {"k": "array", "rows": 4, "cols": 5, "split": 5, "showTotal": True}),
        ({"k": "barmodel", "mode": "equal", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "compare", "a": 28, "b": 30}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
        ({"k": "equalgroups", "groups": 6, "each": 4, "total": "?", "answer": 24}, {"k": "array", "rows": 4, "cols": 6, "split": 6, "showTotal": True}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 + 20 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56', tool={'k': 'numberline', 'from': 30, 'to': 60, 'step': 2, 'labels': [30, 36, 46, 56, 60], 'jumps': [[36, 46, '+10'], [46, 56, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[611, 612, 613], answer=612, correct_when='Shows 612 (number cards, arrow cards or base ten): 612', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 612}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['53 dirhams', '63 dirhams', '73 dirhams'], answer='63 dirhams', correct_when='Points to or taps 63 dirhams: 63 dirhams', tool={'k': 'coins', 'coins': [50, 10, 1, 1, 1]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 sides (fingers or the 8 card): 8 sides', tool={'k': 'shapes2d', 'shape': 'octagon', 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': '?', 'answer': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 6, 'count2': 6, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 4 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'equalgroups', 'groups': 3, 'each': 4}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show how many counters with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 after the steps: 8 groups of 4. 8 × 4 = 32', tool={'k': 'equalgroups', 'groups': 8, 'each': 4, 'total': '?', 'answer': 32}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 2 with your number cards.', choices=[13, 14, 15], answer=14, correct_when='Shows 14 (the number cards): 7 × 2 = 14, so 7 × 4 = 28', tool={'k': 'equalgroups', 'groups': 7, 'each': 4, 'total': '?', 'answer': 28}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[10, 20, 30], answer=20, correct_when='Points to or taps 20: 12, 16, 20. 5 × 4 = 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 4, 'labels': [0, 4, 8]}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 10 = 40 and 10 × 4 = ___.', correct_when='Says it (or points while the adult says it): 4 × 10 = 40, 10 × 4 = 40', tool={'k': 'array', 'rows': 4, 'cols': 10, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 × 4 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 9 × 4 = 36. 36 dirhams', tool={'k': 'coins', 'coins': [1, 1, 1, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 4 with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 (the number cards): 8 × 4 = 32. Yes, 32 is more than 29', tool={'k': 'equalgroups', 'groups': 8, 'each': 4, 'total': '?', 'item': 'pencils', 'answer': 32}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 and ___ and ....', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '5 and 4 and ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 5 · 4 · 20', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': '?', 'answer': 20}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 · 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': '?', 'answer': 12}),
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[27, 28, 29], answer=28, correct_when='Points to or taps 28: 7 × 4 = 28', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 7, 'each': 4, 'total': '?', 'answer': 28}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 11 × 4 with your number cards.', choices=[43, 44, 45], answer=44, correct_when='Shows 44 (the number cards): 22, 44. 11 × 4 = 44', tool={'k': 'equalgroups', 'groups': 11, 'each': 4, 'total': '?', 'answer': 44}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid correct?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 5 → 10 → 20, and 5 × 4 = 20', tool={'k': 'equalgroups', 'groups': 5, 'each': 4, 'total': '?', 'answer': 20}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 × 4 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 7 × 4 = 28. No, 28 is less than 30', tool={'k': 'numberline', 'from': 20, 'to': 40, 'step': 10, 'labels': 'ends', 'marks': [28, 30]}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 5 = 20, 5 × 4 = ___.', correct_when='Says it (or points while the adult says it): 4 × 5 = 20, 5 × 4 = 20', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 4 with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 (the number cards): 6 → 12 → 24. 6 × 4 = 24', tool={'k': 'equalgroups', 'groups': 6, 'each': 4, 'total': '?', 'answer': 24}),
    ],
})
