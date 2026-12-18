"""G2 · Multiply by 3.
Sources: WRM Y3 Autumn Block 3 Step 6 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 3 counters on
plates and in boxes, arrays of 3s, number lines with jumps of 3 and bar models of 3s."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd, coins_svg
from defs._yb03 import W, eq, calc, picks, upgrade, pv3, shown


def sent(per):
    return frame(f'{BOX} groups of {per}') + frame(f'{BOX} × {per} = {BOX}')
from defs._g2_mult import (cols_array, groups, array, jumps, bar, track4, draw_box, label, roomy, pw, vis, frame, add_frame, sentence, BLUE, RED, GRN, YEL)


def mult():
    return frame(f'{BOX} × {BOX} = {BOX}')


THREE_WAYS = svg.side_by_side(label(array(3, 3, r=12, gap=32), "array"), label(jumps(3, 3, unit=60), "number line"),
                              label(bar(3, 3, 9, w=150), "bar model"), gap=34)

L = dict(
    id="G2_Multiply_by_3", warm_h=30, check_h=48,
    tools=["counters", "numberline", "cube", "multchart"],
    grade="Grade 2",
    title="Multiply by 3",
    ican="I can multiply by 3 using equal groups of 3.",
    ccss="2.OA.C.4, 3.OA.A.1, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 6",
    warm_domains=["Subtract", "Place value", "Money", "Time"],
    prereq=[
        dict(q='Count in 3s.' + eq("6, 9, {B}"), a="12", slide="Count in 3s: 6, 9, ___"),
        dict(q=f'Count the groups of 3.<div class="vis">{groups(4, 3, r=12)}</div>' + eq("{B}"), a="4", slide="How many groups of 3?"),
        dict(q='Find the total.' + eq("3 + 3 + 3 = {B}"), a="9", slide="Find the total. 3 + 3 + 3 = ___", calc=False),
    ],
    intro=dict(
        vocab=[("equal groups", "the same number in each group"), ("multiply", "equal groups (×)"), ("altogether", "the total")],
        svg=svg.stack(groups(5, 3, r=12), jumps(3, 5, unit=64), gap=14),
        rule="5 equal groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15. Each jump on the number line is 3.",
        stem="There are ___ equal groups of 3. ___ × 3 = ___.",
    ),
    ido=[
        dict(prompt="Find how many altogether.", wide=True, svg=groups(5, 3, r=12, color=RED),
             work=frame(f'{BOX} groups of 3') + frame(f'3 + 3 + 3 + 3 + 3 = {BOX}') + frame(f'{BOX} × 3 = {BOX}'),
             a="5 groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15",
             notes="DO: Touch each plate. ASK: 'How many plates? How many on each plate?' SAY: 'There are 5 equal groups of 3.' Count in 3s: 3, 6, 9, 12, 15. Write the addition, then SAY: '5 groups of 3. 5 × 3 = 15.' ASK: 'Is the answer 5?' (No, 5 is the number of groups.)"),
        dict(prompt="Show 3 × 3 three ways.", wide=True, svg=roomy(THREE_WAYS),
             work=frame(f'3 × 3 = {BOX}'), a="3 × 3 = 9",
             notes="DO: Point to each row of the array: '3, 6, 9.' Then the number line: 'Each jump is 3. 3 jumps: 3, 6, 9.' Then the bar: '3 parts of 3 make 9.' SAY: 'Three pictures, one fact: 3 × 3 = 9.'"),
    ],
    wedo=[
        dict(prompt="8 boxes. 3 counters in each box. Find how many counters.", svg=groups(8, 3, r=9, per_row=4, shape="box", color=GRN),
             work=sent(3), a="8 groups of 3. 8 × 3 = 24",
             notes="ASK: 'How many groups? How many in each?' Count in 3s together, touching each box: 3, 6 … 24. Partners say: 'There are 8 equal groups of 3. 8 × 3 = 24.'"),
        dict(prompt="Write two multiplication sentences for the array.", svg=array(5, 3, r=11, gap=30),
             work=mult() + mult(), a="5 × 3 = 15, 3 × 5 = 15",
             notes="Point along the rows: '5 rows of 3: 5 × 3.' Turn the paper: '3 columns of 5: 3 × 5.' ASK: 'Same counters? Same total?' (Yes, 15.)"),
        dict(prompt="Complete the number line.", wide=True, svg=jumps(3, 9, blanks={5, 6, 7, 8, 9}, unit=62),
             work=frame(f'9 × 3 = {BOX}'), a="15, 18, 21, 24, 27. 9 × 3 = 27",
             notes="Jump together with your finger: '+3, +3.' Students write each number. ASK: 'How many jumps of 3 to get to 27?' (9, so 9 × 3 = 27.)"),
        dict(prompt="Jassim knows 5 × 3 = 15. Use it to find 6 × 3.", svg=roomy(label(cols_array(3, 6, extra=1), "6 columns of 3", 22)),
             work=frame('5 × 3 = 15') + frame(f'6 × 3 = 15 + {BOX} = {BOX}'), a="6 × 3 = 15 + 3 = 18",
             notes="Cover the yellow column. SAY: '5 columns of 3 is 15.' Uncover it: 'One more group of 3. 15 + 3 = 18.' ASK: 'Is 6 groups of 3 6 more than 5 groups of 3?' (No, 3 more.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=groups(2, 3, r=11, color=YEL), work=sent(3), a="2 groups of 3. 2 × 3 = 6"),
        dict(stars=1, prompt="Count in 3s. Write the missing numbers.", svg=track4(["3", "6", "", "12", "", "", "21", ""], per_row=4),
             work="", a="9, 15, 18, 24"),
        dict(stars=1, prompt="Write the addition and the multiplication.", svg=groups(3, 3, r=11, color=RED),
             work=frame(f'3 + 3 + 3 = {BOX}') + frame(f'{BOX} × 3 = {BOX}'), a="3 + 3 + 3 = 9. 3 × 3 = 9"),
        dict(stars=2, prompt="Write two multiplication sentences for the bar model.", svg=bar(3, 7, ''),
             work=mult() + mult(), a="7 × 3 = 21, 3 × 7 = 21"),
        dict(stars=2, prompt="Complete the number line.", svg=jumps(3, 10, blanks={3, 5, 7, 10}, unit=48),
             work=frame(f'10 × 3 = {BOX}'), a="9, 15, 21, 30. 10 × 3 = 30"),
        dict(stars=2, prompt="Draw 6 equal groups of 3.", svg=draw_box(340, 140).replace('<svg ', '<svg data-write="1" ', 1),
             work=frame(f'{BOX} × 3 = 18'), a="3 + 3 + 3 + 3 + 3 + 3 = 18. 6 × 3 = 18"),
        dict(stars=3, prompt="Dana says 6 groups of 3 is 6 more than 5 groups of 3. Is Dana correct? Circle Yes or No.",
             svg=svg.speech("Dana", "6 groups of 3 is 6 more|than 5 groups of 3.", 230),
             work=yes_no() + frame(f'It is {BOX} more.'), a="No. It is 3 more (15, then 18)"),
        dict(stars=3, prompt="Use 10 × 3 = 30 to find 12 × 3.", svg=label(bar(3, 12, '', w=420), "10 × 3 = 30, then 2 more 3s", 22),
             work=frame(f'12 × 3 = 30 + {BOX} = {BOX}'), a="12 × 3 = 30 + 6 = 36"),
    ],
    exit=[
        dict(wide=True, prompt="There are 4 equal groups of 3. Write the addition and the multiplication.",
             svg=groups(4, 3, r=11), work=frame(f'3 + 3 + 3 + 3 = {BOX}') + frame(f'{BOX} × 3 = {BOX}'),
             a="3 + 3 + 3 + 3 = 12 · 4 × 3 = 12"),
        dict(wide=True, prompt="Count in 3s. Write the missing numbers. Then complete 6 × 3.",
             svg=jumps(3, 6, blanks={3, 4, 5, 6}, unit=56), work=frame(f'6 × 3 = {BOX}'),
             a="9, 12, 15, 18 · 6 × 3 = 18"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 6 · Multiply by 3"
L["guide_url"] = "https://drive.google.com/file/d/1U7J6HSJOXgdo_y2yn3S5GaHZ3oKULrSL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A group of 3 repeated is multiplying by 3: equal groups, then repeated addition, then the × fact: “There are ___ equal groups of 3 … ___ × 3 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> “groups of 3” = repeated addition of 3 = ___ × 3. The answer is the total, not the number of groups.</div>
<h4>Key model</h4><p>Equal groups of 3, an array of 3s, a number line with jumps of 3, a bar model of 3s.</p>
<h4>Avoid</h4><p>Drilling the whole 3 times-table for recall (that is a later step). Treating 6 × 3 and 3 × 6 as different amounts.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, place value, money, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 3s: 3, 6, 9, 12.</li><li>Equal groups: how many groups of 3?</li><li>Repeated addition: 3 + 3 + 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child counts the starting number (says 3, 4, 5…) they are counting in 1s, not 3s. Fix this on the number line before the worksheet (instructional assistant pre-teach: count on and back in 3s).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = the same number in each group</li><li><b>multiply</b> = equal groups (×)</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Count in 3s with me: 3, 6, 9…”</li><li>“How many groups of 3? How many altogether?”</li><li>“Write it as an addition. Now write it as ___ × 3.”</li><li>“You know 5 × 3. How does that help you find 6 × 3?”</li></ul>
<h4>Routine</h4><p>Count it, build the array, jump on the line, say “___ × 3”, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>See equal groups of 3 and count the total in 3s.</li><li>Write the repeated addition (3 + 3 + …).</li><li>Rewrite it as ___ × 3 = ___.</li><li>Show one fact three ways: array, number line, bar.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes the number of groups as the answer:</b> “5 groups, but how many altogether?”</li><li><b>Counts the start number</b> (3, 4, 5): “Start at 3. Jump 3: 6, 9, 12.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each group, partner B counts in 3s and says the × fact; swap.</p>
<h4>Watch for</h4><ul><li><b>“6 × 3 and 3 × 6 are different”:</b> turn the array. “Same counters, same total.”</li><li><b>Recites from 1 × 3 every time:</b> “You know 5 × 3 = 15. Count on one more 3.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 4 × 3 twelve or fifteen?” Then count the jumps to check.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a 0 to 30 number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal groups of 3, repeated addition, ___ × 3, on the array and number line. Leave the ★★★ Dana and 12 × 3 problems until the core link is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 equal groups of 3: 3 + 3 + 3 + 3 = 12 and 4 × 3 = 12. Shows: groups, repeated addition, × 3.</li><li>Number line 0, 3, 6, 9, 12, 15, 18 and 6 × 3 = 18. Shows: counts in 3s to a × fact.</li></ul>
<h4>Show call</h4><p>Show an array of 9 rows of 3. “Write two multiplication sentences for this array.” (9 × 3 = 27 and 3 × 9 = 27.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ equal groups of 3.” “3 + 3 + 3 … = ___, so ___ × 3 = ___.” “Each jump is 3. ___ jumps is ___ × 3.”</p><h4>Support</h4><p>Counters, cubes and a 0 to 30 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base 10, play dirham coins (1, 5, 10, 25, 50 dh) and a clock on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 3s.", say="“3, 6, 9… keep going.”",
        ell="Point to each number as the class says it together. Frame: “After 9 comes ___.”",
        tier2="Jump along a number line in 3s with a finger.",
        watch="Counting the start number: 3, 4, 5. Response: “Start at 3. Jump 3 more: 6.”",
        stuck="Gate: if counting in 3s is not secure, run the instructional assistant pre-teach (count on and back in 3s on the number line)."),
    _gd(point="Count the groups, not the counters.", say="“How many groups? How many in each?”",
        ell="Point to each plate: “one group, two groups…” Frame: “There are ___ groups of 3.”",
        tier2="Students put a finger on each plate and tally one mark per plate.",
        watch="Answering 12 (the total). Response: “That is the counters. How many plates?”"),
    _gd(point="Repeated addition of 3.", say="“3 + 3 + 3? Count in 3s.”",
        ell="Read the sum aloud together: “3 plus 3 plus 3.” Frame: “Three 3s is ___.”",
        tier2="Build 3 towers of 3 cubes and count all.",
        watch="3 + 3 + 3 = 6 (adding only two 3s). Response: “How many 3s can you see? Touch each one.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal groups, multiply, altogether.", point="Equal groups of 3, repeated addition and the × fact are the same idea.",
                       ell="Pre-teach 3 words only: groups of, multiply by 3, altogether. Say each word, students repeat, point to the groups.",
                       student="“There are ___ equal groups of 3. ___ × 3 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 3 with counters and mark the jumps on a number line before writing anything.")
for p, g in zip(L["ido"], [
    _gd(point="Equal groups of 3 to repeated addition to × 3.", say="“How many groups of 3? How many altogether?”",
        student="“There are 5 equal groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15.”",
        ell="Point to each group and skip count in 3s. Gesture “altogether” with a big circle of both arms.",
        tier2="Cover the plates and reveal one at a time as the class counts on in 3s.",
        watch="Writing 5 as the answer (the number of groups). Response: “5 groups, but how many altogether?”"),
    _gd(point="One fact, three models: array, number line, bar.", say="“Show me 3 × 3 on the number line. How many jumps of 3?”",
        student="“Each jump is 3. 3 jumps is 3 × 3 = 9.”",
        ell="Name each model as you point: “array”, “number line”, “bar”. Students echo the name.",
        tier2="Keep the array and number line on the board all lesson.",
        watch="Thinking three pictures means three answers. Response: “Three pictures, one fact. All show 9.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count equal groups in 3s.", say="“How many groups? How many in each?”", student="“There are 8 equal groups of 3. 8 × 3 = 24.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Touch each box while counting in 3s; give a 3s number line to follow.",
        watch="Losing count past 15. Response: “Stop at 15. Count on from there with fingers: 18, 21, 24.”"),
    _gd(point="Read an array both ways: 5 × 3 = 3 × 5.", say="“Rows or columns? Same total?”", student="“5 × 3 = 15 and 3 × 5 = 15.”",
        ell="Pre-teach “row” (arm sweeps across) and “column” (arm sweeps down). Partners say both facts.",
        tier2="Cover all but one row with paper, then turn the paper round to show columns.",
        watch="“6 × 3 and 3 × 6 are different.” Response: “Turn the array. Same counters, same total.”"),
    _gd(point="Each jump is 3; count the jumps.", say="“How many jumps of 3 to get to 27?”",
        ell="Say “jump” with a jump of the hand. Frame: “9 jumps of 3 is ___.”",
        tier2="Students jump a finger along the line and say each number before writing.",
        watch="Counting in 1s (writing 13 after 12). Response: “Each jump is 3, not 1. 12 and 3 more is…?”"),
    _gd(point="Use a known fact: 6 × 3 is one more 3 than 5 × 3.", say="“You know 5 × 3 = 15. How does that help?”",
        student="“6 groups of 3 is 3 more than 5 groups of 3.”",
        ell="Pre-teach “one more group”. Frame: “5 × 3 is 15. One more 3 is ___.”",
        tier2="Build 5 towers of 3, then add one more tower.",
        watch="Adding 6 or 1 instead of 3. Response: “What is in the new column? How many?”",
        stuck="Cover and uncover the yellow column of the array."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Equal groups of 3 to a × fact.",
        steps="1. Count the groups. 2. Count in one group. 3. Count in 3s: “3, 6.” 4. Write “groups × 3”.",
        tell="“The answer is how many altogether, not how many groups.”",
        ell="Students read the sentence aloud with a partner: “There are ___ equal groups of 3.”",
        tier2="Build 2 groups of 3 with counters first.",
        watch="Writing 2 as the total. Response: “2 is the groups. Count all the counters.”"),
    _gd(point="Count on in 3s on a track.",
        steps="1. Read the numbers you have. 2. Add 3 to get the next one. 3. Check with the next number given.",
        tell="“Every step is 3. Use the numbers that are there to check.”",
        ell="Count the track aloud together: “3, 6, ___.” Point to each box.",
        tier2="Number line in 3s. Fill one box at a time with a finger jump.",
        watch="Steps of 2 or 4. Response: “6 and 3 more is 9. Check: 9 and 3 more is 12. Yes.”"),
    _gd(point="Repeated addition and × 3.",
        steps="1. Count the groups. 2. Write one 3 for each group. 3. Add. 4. Write groups × 3.",
        tell="“Write one 3 for each plate. Touch the plate as you write.”",
        ell="Frame: “3 groups of 3 is ___.” Say it, then write it.",
        tier2="Give 9 counters on 3 plates. Tick each plate as a 3 is written.",
        watch="3 × 3 = 6 (adding only two 3s). Response: “Count your 3s. How many plates?”"),
    _gd(point="★★ Bar model: 7 parts of 3.",
        steps="1. Count the parts. 2. Each part is 3. 3. Count in 3s to find the total. 4. Write it both ways.",
        tell="“Count the parts first. Every part is worth 3. Two facts use the same two numbers.”",
        ell="Point to “part” on the bar. Frame: “7 parts of 3 is ___.”",
        tier2="Touch each part and count in 3s on a number line.",
        watch="Writing 7 × 7 or 3 × 3. Response: “How many parts? How much in each? Use both numbers.”",
        reveals="Whether the student sees the number of parts and the size of each part."),
    _gd(point="★★ Number line in 3s to 30.",
        steps="1. Start at 0. 2. Add 3 for each jump. 3. Fill the boxes. 4. Count the jumps for 10 × 3.",
        tell="“Every jump is 3. Count the jumps at the end.”",
        ell="Students count aloud: “0, 3, 6…” Frame: “10 jumps of 3 is ___.”",
        tier2="Give a 3s counting strip. Jump a finger for each jump.",
        watch="Missing a jump (writing 18 after 12). Response: “12 and 3 more is…? Check the next box.”"),
    _gd(point="★★ Draw equal groups for a fact.",
        steps="1. Draw 6 circles. 2. Put 3 dots in each. 3. Write 3 + 3 + 3 + 3 + 3 + 3. 4. Write 6 × 3.",
        tell="“Draw the groups first, then the dots. Every group has 3.”",
        ell="Students say what they drew: “I drew 6 groups of 3.”",
        tier2="Give 6 paper plates and 18 counters to build before drawing.",
        watch="Drawing 3 groups of 6 (still 18, but not the stem). Response: “How many groups did the question say?”"),
    _gd(point="★★★ One more group of 3 is 3 more, not 6 more.", student="“Dana is wrong. 6 groups of 3 is 3 more than 5 groups of 3.”",
        steps="1. Find 5 × 3. 2. Find 6 × 3. 3. How many more? 4. Say if Dana is correct.",
        tell="“Look at what changes: one more group. How big is one group?”",
        ell="Pre-teach “correct” = right. Frame: “Dana is not correct because ___.”",
        tier2="Build 5 groups of 3, then add one group. Count the new counters.",
        watch="Agreeing with Dana because 6 is in the question. Response: “One more group. How many in a group?”",
        reveals="Whether the student understands the size of a group."),
    _gd(point="★★★ Derive 12 × 3 from 10 × 3.", say="“10 × 3 = 30. Two more 3s?”",
        steps="1. Start with 10 × 3 = 30. 2. Two more 3s is 6. 3. Add: 30 + 6.",
        tell="“Use the fact you know. Then add the extra 3s.”",
        ell="Frame: “10 threes is 30. 2 more threes is ___.”",
        tier2="Cover the last 2 parts of the bar, then uncover them.",
        watch="Adding 2 instead of 6. Response: “2 more groups of 3. How much is that?”",
        reveals="Using a known fact. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Groups of 3 to addition to × 3.",
        ell="Read the prompt aloud. Point to “addition” (+) and “multiplication” (×).",
        tier2="Allow counters to build the 4 groups.",
        watch="Writing 3 × 4 = 7. Response: “Is it adding or groups? Count in 3s.”",
        reveals="Links equal groups, repeated addition and the × fact."),
    _gd(point="Number line in 3s to 6 × 3.",
        ell="Students may whisper the count in 3s. Frame: “6 jumps of 3 is ___.”",
        tier2="Allow a finger to jump the jumps.",
        watch="Writing 10 after 9. Response: “Each jump is 3.”",
        reveals="Counts in 3s to a × fact. Students who write 10 after 9 are counting in 1s."),
]): p["guide"] = g

L["warm4"] = [
    W(calc("50 − 20"), "30", "50 − 20 = ___", "Subtract", "fluency", calc=True),
    W(f'Write the number.<div class="vis">{shown(pv3(1, 4, 9, r=22))}</div>' + eq("{B}"), "149", "Write the number: 1 hundred, 4 tens, 9 ones. ___", "Place value", "last week"),
    W(f'Count the money.<div class="vis">{coins_svg([25, 10, 10, 10], grade="Grade 2")}</div>' + eq("{B} dirhams"), "55 dirhams",
      "Count the money: 25 dh, 10 dh, 10 dh, 10 dh. ___ dirhams", "Money", "last month"),
    W(f'Write the time.<div class="vis">{svg.clock(5, 30)}</div>' + picks("half past 5", "5 o’clock"), "half past 5", "Write the time. Half past 5 or 5 o’clock?", "Time", "last term"),
]
L["student_intro"] = "In this lesson we will multiply by 3. We will use equal groups of 3."

# Upgrade (24 Nov): a student-facing Introduce line on every note, a 'why' on the teaching point, tools set up with the numbers.
upgrade(L, {
    "prereq": [
        ("In this problem we count on in 3s from 6.", "Each step adds one more group of 3.", [{"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]], "marks": [{"at": 12, "show": "?"}], "answer": 12}]),
        ("In this problem we count the groups of 3.", "The number of groups is not the total.", [{"k": "equalgroups", "groups": 4, "each": 3}]),
        ("In this problem we add 3 three times.", "Adding the same number again is the start of multiplying.", [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}]),
    ],
    "ido": [
        ("In this problem we find how many altogether in 5 groups of 3.", "5 groups of 3 is 3 added 5 times, so 5 × 3 is a short way to write 3 + 3 + 3 + 3 + 3.", [{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "multchart", "col": 3, "hit": [5, 3]}]),
        ("In this problem we show 3 × 3 three ways.", "An array, a number line and a bar all show 3 groups of 3, so they all give 9.", [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}]),
    ],
    "wedo": [
        ("In this problem we count 8 boxes of 3 counters.", "Counting in 3s counts one whole group at a time.", [{"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}]),
        ("In this problem we write two multiplications for an array.", "Rows and columns are the same counters, so 5 × 3 = 3 × 5.", [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}]),
        ("In this problem we jump in 3s on a number line.", "Each jump is one group of 3; the number of jumps is the number of groups.", [{"k": "numberline", "from": 0, "to": 27, "step": 3, "labels": [0, 3, 6, 9, 12]}]),
        ("In this problem we use 5 × 3 to find 6 × 3.", "6 groups of 3 is 1 more group of 3 than 5 groups, so add 3.", [{"k": "array", "rows": 3, "cols": 6, "split": 5}]),
    ],
    "youdo": [
        ("In this problem we write the multiplication for 2 groups of 3.", None, [{"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}]),
        ("In this problem we count in 3s to fill the track.", None, [{"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": [3, 6, 12, 21]}]),
        ("In this problem we write the addition and the multiplication.", None, [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}]),
        ("In this problem we write two multiplications for a bar model.", None, [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "answer": 21}]),
        ("In this problem we fill the number line in 3s.", None, [{"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": [0, 3, 6, 12, 18, 24, 27]}]),
        ("In this problem we draw 6 equal groups of 3.", None, [{"k": "equalgroups", "groups": 6, "each": 3, "total": 18}]),
        ("In this problem we check what Dana says.", None, [{"k": "array", "rows": 3, "cols": 6, "split": 5}]),
        ("In this problem we use 10 × 3 to find 12 × 3.", None, [{"k": "array", "rows": 3, "cols": 12, "split": 10}]),
    ],
    "exit": [
        ("In this problem we write the addition and multiplication for 4 groups of 3.", None, [{"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}]),
        ("In this problem we count in 3s to find 6 × 3.", None, [{"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": [0, 3, 6]}]),
    ],
})

# ---------- 26 Nov: visual / concrete support card on every problem; warm-up guides (def-only) ----------
from lessons import _gd as _G26  # noqa: E402


def _S(c, v, s, t):
    return _G26(support=dict(concrete=c, visual=v, say=s, tools=t))


def _add_support(L, cards):
    for k, lst in cards.items():
        assert len(lst) == len(L[k]), (L["id"], k, len(lst), len(L[k]))
        for p, c in zip(L[k], lst):
            p["guide"] = p.get("guide", "") + c


J3 = lambda n: {"k": "numberline", "from": 0, "to": 3 * n, "step": 3, "labels": "all", "jumps": [[3 * i, 3 * i + 3, "+3"] for i in range(n)]}
EGS = lambda n: {"k": "equalgroups", "groups": n, "each": 3, "total": "?", "answer": 3 * n}
GR = lambda n: _S([f"Put 3 counters on each of {n} plates.", f"Touch each plate and count in 3s: {', '.join(str(3 * i) for i in range(1, n + 1))}."],
                  [f"Draw {n} jumps of 3 on a number line.", f"Read the end: {3 * n}."], f"“{n} groups of 3 is {3 * n}. {n} × 3 = {3 * n}.”", [EGS(n), J3(n)])
_add_support(L, {
    "prereq": [
        _S(["Build towers of 3 cubes.", "Count in 3s: 3, 6, 9, 12."], ["Draw jumps of 3 on a number line.", "Write the next number: 12."], "“Each jump is 3.”", [J3(4)]),
        _S(["Put 3 counters on each of 4 plates.", "Count the plates: 4."], ["Draw 4 circles with 3 dots.", "Count the circles."], "“Count the groups, not the counters.”", [{"k": "equalgroups", "groups": 4, "each": 3}]),
        _S(["Make 3 towers of 3 cubes.", "Count all: 9."], ["Draw 3 jumps of 3.", "Read the end: 9."], "“Three 3s is 9.”", [EGS(3), J3(3)]),
    ],
    "ido": [GR(5),
            _S(["Build 3 rows of 3 counters.", "Jump 3 jumps of 3 on a floor line.", "Lay 3 rods of 3 cubes in a bar."], ["Draw an array, a number line and a bar.", "All 3 show 9."],
               "“Three pictures, one fact: 3 × 3 = 9.”", [{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, J3(3)])],
    "wedo": [GR(8),
             _S(["Build 5 rows of 3 counters.", "Turn the mat: 3 rows of 5.", "Count both: 15."], ["Draw the array.", "Ring the rows, then the columns."], "“Same counters, same total.”",
                [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}]),
             _S(["Jump a counter along a floor line in 3s.", "Say each number: 3, 6 ... 27."], ["Draw 9 jumps of 3.", "Write each number under its jump."], "“9 jumps of 3 is 27.”", [J3(9)]),
             _S(["Build 5 towers of 3: 15.", "Add 1 more tower of 3.", "15 + 3 = 18."], ["Draw 5 columns of 3 and 1 more column.", "15 and 3 more: 18."], "“1 more group is 3 more.”",
                [{"k": "array", "rows": 3, "cols": 6, "split": 5}, EGS(6)])],
    "youdo": [GR(2),
              _S(["Jump a counter along a number track in 3s.", "Say each number: 3, 6, 9 ... 24."], ["Draw jumps of 3.", "Write the missing numbers: 9, 15, 18, 24."], "“Every step is 3.”", [J3(8)]),
              GR(3),
              _S(["Lay 7 strips of 3 cubes end to end.", "Count in 3s: 21."], ["Draw a bar of 7 parts, 3 in each.", "Write 7 × 3 = 21 and 3 × 7 = 21."], "“7 parts of 3 is 21.”",
                 [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "answer": 21}, J3(7)]),
              _S(["Jump a counter in 3s from 0.", "Count 10 jumps: 30."], ["Draw 10 jumps of 3.", "Fill the boxes: 9, 15, 21, 30."], "“10 jumps of 3 is 30.”", [J3(10)]),
              _S(["Put 3 counters on each of 6 plates.", "Count in 3s: 18."], ["Draw 6 circles with 3 dots in each.", "Count in 3s."], "“6 groups of 3 is 18.”", [EGS(6)]),
              _S(["Build 5 groups of 3: 15.", "Add 1 more group: 18.", "How many more? 3, not 6."], ["Draw 5 columns of 3, then 1 more.", "The new column has 3."], "“One more group of 3 is 3 more.”",
                 [{"k": "array", "rows": 3, "cols": 6, "split": 5}]),
              _S(["Build 10 towers of 3: 30.", "Add 2 more towers: 6 more.", "30 + 6 = 36."], ["Draw a bar of 12 parts of 3.", "Ring 10 parts: 30. 2 more: 6."], "“Use 10 × 3. Add 2 more 3s.”",
                 [{"k": "array", "rows": 3, "cols": 12, "split": 10}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 3, "total": "?", "answer": 36}])],
    "exit": [GR(4),
             _S(["Jump in 3s on a floor line: 0, 3, 6 ... 18.", "Count the jumps: 6."], ["Draw 6 jumps of 3.", "Write 9, 12, 15, 18."], "“6 jumps of 3 is 18.”", [J3(6)])],
})

L["warm4_guides"] = [
    _G26(intro="In this box we subtract 20 from 50.", steps=["50 is 5 tens.", "Take away 2 tens.", "3 tens: 30."], point="We subtract tens like ones: 5 − 2 = 3, so 5 tens − 2 tens = 3 tens.",
         ell="Frame: “50 take away 20 is 30.”", tier2="5 ten rods.", watch="Writing 3. Response: “3 tens is 30.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}],
         support=dict(concrete=["Lay out 5 ten rods.", "Take 2 away.", "Count in 10s: 30."], visual=["Draw a number line in 10s.", "Jump back 2 tens from 50."], say="“5 tens take away 2 tens.”",
                      tools=[{"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}])),
    _G26(intro="In this box we write a 3-digit number.", steps=["Count the hundreds: 1.", "Count the tens: 4.", "Count the ones: 9.", "Write 149."], point="Each place shows how many: 1 hundred, 4 tens, 9 ones make 149.",
         ell="Frame: “1 hundred, 4 tens, 9 ones is 149.”", tier2="Build it with base 10.", watch="Writing 1,409 or 14. Response: “1 digit for each place.”", tools=[{"k": "pvchart", "digits": 149}],
         support=dict(concrete=["Build 1 flat, 4 rods, 9 cubes.", "Count: 100, 110 ... 140, then 141 ... 149."], visual=["Draw a place value chart.", "Write 1, 4, 9 in H, T, O."], say="“Hundreds, tens, ones.”",
                      tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 149}])),
    _G26(intro="In this box we count dirham coins.", steps=["Start with 25.", "Count on in 10s: 35, 45, 55.", "Write 55."], point="Count on from the biggest coin, then in 10s.",
         ell="Frame: “There are 55 dirhams.”", tier2="Paper coins to touch.", watch="Writing 4 (counts coins). Response: “Read each coin.”", tools=[{"k": "coins", "coins": [25, 10, 10, 10]}],
         support=dict(concrete=["Lay out 25 dh and three 10 dh.", "Touch and count on: 25, 35, 45, 55."], visual=["Draw a number line from 25.", "Jump 10 three times."], say="“Count on from the biggest coin.”",
                      tools=[{"k": "numberline", "from": 20, "to": 60, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 55, "+10"]]}])),
    _G26(intro="In this box we read the time.", steps=["The long hand is on 6: half past.", "The short hand is past 5.", "Circle half past 5."], point="The long hand on 6 is half way round the clock, so it is half past.",
         ell="Frame: “It is half past 5.”", tier2="A geared clock to turn.", watch="Choosing 5 o'clock. Response: “Where is the long hand?”", tools=[{"k": "clock", "time": "5:30"}],
         support=dict(concrete=["Set a geared clock to 5:00.", "Turn the long hand half way round to 6.", "The short hand moves past 5."], visual=["Shade half of a clock face.", "The long hand ends on 6."],
                      say="“Half way round is half past.”", tools=[{"k": "clock", "time": "5:00", "to": "5:30"}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Equal groups of 3 first, then the array, then jumps of 3.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}, {"k": "base10", "a": 50, "b": 20, "op": "-"}],
        [{"k": "pvchart", "digits": 149}, {"k": "base10", "a": 149, "op": "show"}, {"k": "arrowcards", "n": 149, "split": True}],
        [{"k": "coins", "coins": [25, 10, 10, 10]}, {"k": "numberline", "from": 20, "to": 60, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 55, "+10"]]}, {"k": "base10", "a": 25, "b": 30, "op": "+"}],
        [{"k": "clock", "time": "5:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}, {"k": "timeline", "start": "5:00", "end": "5:30", "ticks": 5}],
    ],
    "prereq": [
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "array", "rows": 3, "cols": 3}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]], "marks": [{"at": 12, "show": "?"}], "answer": 12}],
        [{"k": "equalgroups", "groups": 4, "each": 3}, {"k": "array", "rows": 4, "cols": 3}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "array", "rows": 3, "cols": 3}, {"k": "numberline", "from": 0, "to": 9, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}],
    ],
    "ido": [
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "array", "rows": 5, "cols": 3}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}],
    ],
    "wedo": [
        [{"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "array", "rows": 8, "cols": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}],
        [{"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}],
        [{"k": "numberline", "from": 0, "to": 27, "step": 3, "labels": [0, 3, 6, 9, 12]}, {"k": "equalgroups", "groups": 9, "each": 3, "total": "?", "answer": 27}, {"k": "array", "rows": 9, "cols": 3}],
        [{"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "array", "rows": 3, "cols": 6, "split": 5}, {"k": "numberline", "from": 0, "to": 18, "step": 6, "labels": "all", "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"]]}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}, {"k": "array", "rows": 2, "cols": 3}, {"k": "numberline", "from": 0, "to": 6, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"]]}],
        [{"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "array", "rows": 8, "cols": 3}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": [3, 6, 12, 21]}],
        [{"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "array", "rows": 3, "cols": 3}, {"k": "numberline", "from": 0, "to": 9, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}],
        [{"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "array", "rows": 7, "cols": 3}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": [0, 3, 6, 12, 18, 24, 27]}, {"k": "equalgroups", "groups": 10, "each": 3, "total": "?", "answer": 30}, {"k": "array", "rows": 10, "cols": 3}],
        [{"k": "equalgroups", "groups": 6, "each": 3, "total": 18}, {"k": "array", "rows": 6, "cols": 3}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}, {"k": "array", "rows": 3, "cols": 6, "split": 5}, {"k": "numberline", "from": 0, "to": 18, "step": 6, "labels": "all", "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"]]}],
        [{"k": "equalgroups", "groups": 3, "each": 12, "total": "?", "answer": 36}, {"k": "array", "rows": 3, "cols": 12, "split": 10}, {"k": "numberline", "from": 0, "to": 36, "step": 12, "labels": "all", "jumps": [[0, 12, "+12"], [12, 24, "+12"], [24, 36, "+12"]]}],
    ],
    "exit": [
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}, {"k": "array", "rows": 4, "cols": 3}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}],
        [{"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "array", "rows": 6, "cols": 3}, {"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": [0, 3, 6]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 50, "b": 20, "op": "-"}, {"k": "bundles", "tens": 5, "ones": 0}], {"k": "numberline", "from": 0, "to": 60, "step": 10, "labels": "all", "jumps": [[50, 40, "−10"], [40, 30, "−10"]]}),
        ([{"k": "base10", "a": 149, "op": "show"}, {"k": "pvchart", "digits": 149}], {"k": "pvchart", "digits": 149}),
        ({"k": "coins", "coins": [25, 10, 10, 10]}, {"k": "numberline", "from": 20, "to": 60, "step": 5, "labels": "all", "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 55, "+10"]]}),
        ({"k": "clock", "time": "5:30"}, {"k": "fractioncircles", "den": 4, "shaded": 2}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]], "marks": [{"at": 12, "show": "?"}], "answer": 12}),
        ({"k": "equalgroups", "groups": 4, "each": 3}, {"k": "array", "rows": 4, "cols": 3}),
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "numberline", "from": 0, "to": 9, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}),
    ],
    "ido": [
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}),
        ({"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 9, "step": 1, "labels": [0, 3, 6, 9], "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}),
        ({"k": "array", "rows": 5, "cols": 3, "showTotal": True}, {"k": "equalgroups", "groups": 5, "each": 3, "total": "?", "answer": 15}),
        ({"k": "equalgroups", "groups": 9, "each": 3, "total": "?", "answer": 27}, {"k": "numberline", "from": 0, "to": 27, "step": 3, "labels": [0, 3, 6, 9, 12]}),
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}, {"k": "array", "rows": 3, "cols": 6, "split": 5}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 2, "each": 3, "total": "?", "answer": 6}, {"k": "numberline", "from": 0, "to": 6, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"]]}),
        ({"k": "equalgroups", "groups": 8, "each": 3, "total": "?", "answer": 24}, {"k": "numberline", "from": 0, "to": 24, "step": 3, "labels": [3, 6, 12, 21]}),
        ({"k": "equalgroups", "groups": 3, "each": 3, "total": "?", "answer": 9}, {"k": "numberline", "from": 0, "to": 9, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"]]}),
        ({"k": "equalgroups", "groups": 7, "each": 3, "total": "?", "answer": 21}, {"k": "barmodel", "mode": "equal", "groups": 7, "each": 3, "total": "?", "answer": 21}),
        ({"k": "equalgroups", "groups": 10, "each": 3, "total": "?", "answer": 30}, {"k": "numberline", "from": 0, "to": 30, "step": 3, "labels": [0, 3, 6, 12, 18, 24, 27]}),
        ({"k": "equalgroups", "groups": 6, "each": 3, "total": 18}, {"k": "array", "rows": 6, "cols": 3}),
        ({"k": "array", "rows": 3, "cols": 6, "split": 5}, {"k": "equalgroups", "groups": 3, "each": 6, "total": "?", "answer": 18}),
        ({"k": "equalgroups", "groups": 3, "each": 12, "total": "?", "answer": 36}, {"k": "barmodel", "mode": "equal", "groups": 12, "each": 3, "total": "?", "answer": 36}),
    ],
    "exit": [
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": "?", "answer": 12}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}),
        ({"k": "numberline", "from": 0, "to": 18, "step": 3, "labels": [0, 3, 6]}, {"k": "equalgroups", "groups": 6, "each": 3, "total": "?", "answer": 18}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 20 with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[148, 149, 150], answer=149, correct_when='Shows 149 (number cards, arrow cards or base ten): 149', tool={'k': 'pvchart', 'digits': 149}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['45 dirhams', '55 dirhams', '65 dirhams'], answer='55 dirhams', correct_when='Points to or taps 55 dirhams: 55 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10, 10]}),
        dict(mode='hold_up', card='word', prompt="Show the card: Half past 5 or 5 o'clock?", choices=['Half past 5', "5 o'clock"], answer='Half past 5', correct_when='Shows Half past 5: half past 5', tool={'k': 'clock', 'time': '5:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many groups of 3 on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'equalgroups', 'groups': 4, 'each': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 + 3 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 + 3 + 3 + 3 + 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 5 groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': '?', 'answer': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 3 × 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 3 × 3 = 9', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 after the steps: 8 groups of 3. 8 × 3 = 24', tool={'k': 'equalgroups', 'groups': 8, 'each': 3, 'total': '?', 'answer': 24}),
        dict(mode='say', prompt='Tell me your answer.', frame='5 × 3 = 15 and 3 × 5 = ___.', correct_when='Says it (or points while the adult says it): 5 × 3 = 15, 3 × 5 = 15', tool={'k': 'array', 'rows': 5, 'cols': 3, 'showTotal': True}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[26, 27, 28], answer=27, correct_when='Points to or taps 27: 15, 18, 21, 24, 27. 9 × 3 = 27', tool={'k': 'numberline', 'from': 0, 'to': 27, 'step': 3, 'labels': [0, 3, 6, 9, 12]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 3 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 6 × 3 = 15 + 3 = 18', tool={'k': 'equalgroups', 'groups': 6, 'each': 3, 'total': '?', 'answer': 18}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 after the steps: 2 groups of 3. 2 × 3 = 6', tool={'k': 'equalgroups', 'groups': 2, 'each': 3, 'total': '?', 'answer': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 9, 15, 18, 24', tool={'k': 'equalgroups', 'groups': 8, 'each': 3, 'total': '?', 'answer': 24}),
        dict(mode='say', prompt='Tell me the number sentence.', frame='___ + ___ + ___ = ___.', correct_when='Says it (or holds up the number cards): 3 + 3 + 3 = 9. 3 × 3 = 9', tool={'k': 'equalgroups', 'groups': 3, 'each': 3, 'total': '?', 'answer': 9}),
        dict(mode='say', prompt='Tell me your answer.', frame='7 × 3 = 21, 3 × 7 = ___.', correct_when='Says it (or points while the adult says it): 7 × 3 = 21, 3 × 7 = 21', tool={'k': 'barmodel', 'mode': 'equal', 'groups': 7, 'each': 3, 'total': '?', 'answer': 21}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[20, 30, 40], answer=30, correct_when='Points to or taps 30: 9, 15, 21, 30. 10 × 3 = 30', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 3, 'labels': [0, 3, 6, 12, 18, 24, 27]}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 3 + 3 + 3 + 3 + 3 + 3 = 18. 6 × 3 = 18', tool={'k': 'equalgroups', 'groups': 6, 'each': 3, 'total': 18}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It is 3 more (15, then 18)', tool={'k': 'equalgroups', 'groups': 3, 'each': 6, 'total': '?', 'answer': 18}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 12 × 3 with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 12 × 3 = 30 + 6 = 36', tool={'k': 'equalgroups', 'groups': 3, 'each': 12, 'total': '?', 'answer': 36}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me the number sentence.', frame='___ + ___ + ___ + ___ = ___.', correct_when='Says it (or holds up the number cards): 3 + 3 + 3 + 3 = 12 · 4 × 3 = 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': '?', 'answer': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 3 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 9, 12, 15, 18 · 6 × 3 = 18', tool={'k': 'equalgroups', 'groups': 6, 'each': 3, 'total': '?', 'answer': 18}),
    ],
})
