"""G2 · Multiply by 3.
Sources: WRM Y3 Autumn Block 3 Step 6 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 3 counters on
plates and in boxes, arrays of 3s, number lines with jumps of 3 and bar models of 3s."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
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
    warm_domains=["Number", "Add", "Shapes", "Mass"],
    warm=[
        dict(low=dict(q=f'<p class="big">8 tens and 1 one = {SBOX}</p>', a="81", slide="8 tens and 1 one = ___"),
             high=dict(q=f'<p class="big">400 + 9 = {SBOX}</p>', a="409", slide="400 + 9 = ___")),
        dict(low=dict(q=f'<p class="big">8 + 5 = {SBOX}</p>', a="13", slide="8 + 5 = ___"),
             high=dict(q=f'<p class="big">26 + 7 = {SBOX}</p>', a="33", slide="26 + 7 = ___")),
        dict(low=dict(q=f'A shape with 5 sides is a…{choices(["square", "pentagon"])}', a="pentagon", slide="A shape with 5 sides is a square or a pentagon?"),
             high=dict(q=f'A cube has {SBOX} faces.', a="6", slide="A cube has ___ faces.")),
        dict(low=dict(q=f'A camel is about 500 {SBOX}. g or kg?', a="kg", slide="A camel is about 500 ___. g or kg?"),
             high=dict(q=f'An apple is about…{choices(["1 g", "100 g", "100 kg"])}', a="100 g", slide="An apple is about 1 g, 100 g or 100 kg?")),
    ],
    prereq=[
        dict(q=f'Count in 3s.<p class="big">3, 6, 9, {SBOX}</p>', a="12", slide="Count in 3s: 3, 6, 9, ___"),
        dict(q=f'How many groups?<div class="vis">{groups(4, 3, r=8)}</div><p class="big">{SBOX} groups of 3</p>', a="4", slide="How many groups of 3?"),
        dict(q=f'<p class="big">3 + 3 + 3 = {SBOX}</p>', a="9", slide="3 + 3 + 3 = ___"),
    ],
    intro=dict(
        vocab=[("lots of", "groups of the same amount"), ("multiply by 3", "make lots of 3"), ("altogether", "the total")],
        svg=svg.stack(groups(5, 3, r=12), jumps(3, 5, unit=64), gap=14),
        rule="5 equal groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15. Each jump on the number line is 3.",
        stem="There are ___ equal groups of 3. ___ × 3 = ___.",
    ),
    ido=[
        dict(prompt="How many altogether?", wide=True, svg=groups(5, 3, r=12, color=RED),
             work=frame(f'There are {BOX} equal groups of 3.') + add_frame(5) + frame(f'{BOX} × 3 = {BOX}'),
             a="5 groups of 3. 3 + 3 + 3 + 3 + 3 = 15. 5 × 3 = 15",
             notes="DO: Touch each plate. ASK: 'How many plates? How many on each plate?' SAY: 'There are 5 equal groups of 3.' Count in 3s: 3, 6, 9, 12, 15. Write the addition, then SAY: '5 lots of 3. 5 × 3 = 15.' ASK: 'Is the answer 5?' (No, 5 is the number of groups.)"),
        dict(prompt="3 × 3 three ways.", wide=True, svg=roomy(THREE_WAYS),
             work=frame(f'3 × 3 = {BOX}'), a="3 × 3 = 9",
             notes="DO: Point to each row of the array: '3, 6, 9.' Then the number line: 'Each jump is 3. 3 jumps: 3, 6, 9.' Then the bar: '3 parts of 3 make 9.' SAY: 'Three pictures, one fact: 3 × 3 = 9.'"),
    ],
    wedo=[
        dict(prompt="8 boxes. 3 counters in each box. How many counters?", svg=groups(8, 3, r=9, per_row=4, shape="box", color=GRN),
             work=sentence(3), a="8 groups of 3. 8 × 3 = 24",
             notes="ASK: 'How many groups? How many in each?' Count in 3s together, touching each box: 3, 6 … 24. Partners say: 'There are 8 equal groups of 3. 8 × 3 = 24.'"),
        dict(prompt="Write two multiplication sentences for the array.", svg=array(5, 3, r=11, gap=30),
             work=mult() + mult(), a="5 × 3 = 15, 3 × 5 = 15",
             notes="Point along the rows: '5 rows of 3: 5 × 3.' Turn the paper: '3 columns of 5: 3 × 5.' ASK: 'Same counters? Same total?' (Yes, 15.)"),
        dict(prompt="Complete the number line.", wide=True, svg=jumps(3, 9, blanks={5, 6, 7, 8, 9}, unit=62),
             work=frame(f'9 × 3 = {BOX}'), a="15, 18, 21, 24, 27. 9 × 3 = 27",
             notes="Jump together with your finger: '+3, +3.' Students write each number. ASK: 'How many jumps of 3 to get to 27?' (9, so 9 × 3 = 27.)"),
        dict(prompt="Jack knows 5 × 3 = 15. Use it to find 6 × 3.", svg=roomy(label(cols_array(3, 6, extra=1), "6 columns of 3", 22)),
             work=frame('5 × 3 = 15') + frame(f'6 × 3 = 15 + {BOX} = {BOX}'), a="6 × 3 = 15 + 3 = 18",
             notes="Cover the yellow column. SAY: '5 columns of 3 is 15.' Uncover it: 'One more group of 3. 15 + 3 = 18.' ASK: 'Is 6 lots of 3 6 more than 5 lots of 3?' (No, 3 more.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Complete.", svg=groups(2, 3, r=11, color=YEL), work=sentence(3), a="2 groups of 3. 2 × 3 = 6"),
        dict(stars=1, prompt="Count in 3s. Fill in the missing numbers.", svg=track4(["3", "6", "", "12", "", "", "21", ""], per_row=4),
             work="", a="9, 15, 18, 24"),
        dict(stars=1, prompt="Write the addition and the multiplication.", svg=groups(3, 3, r=11, color=RED),
             work=add_frame(3) + frame(f'{BOX} × 3 = {BOX}'), a="3 + 3 + 3 = 9. 3 × 3 = 9"),
        dict(stars=2, prompt="Write two multiplication sentences for the bar model.", svg=bar(3, 7, ''),
             work=mult() + mult(), a="7 × 3 = 21, 3 × 7 = 21"),
        dict(stars=2, prompt="Complete the number line.", svg=jumps(3, 10, blanks={3, 5, 7, 10}, unit=48),
             work=frame(f'10 × 3 = {BOX}'), a="9, 15, 21, 30. 10 × 3 = 30"),
        dict(stars=2, prompt="Draw 6 equal groups of 3.", svg=draw_box(340, 140).replace('<svg ', '<svg data-write="1" ', 1),
             work=frame(' + '.join([BOX] * 6) + ' = 18') + frame(f'{BOX} × 3 = 18'), a="3 + 3 + 3 + 3 + 3 + 3 = 18. 6 × 3 = 18"),
        dict(stars=3, prompt="Dora says 6 lots of 3 is 6 more than 5 lots of 3. Is Dora correct?",
             svg=svg.speech("Dora", "6 lots of 3 is 6 more|than 5 lots of 3.", 230),
             work=yes_no() + frame(f'It is {BOX} more.'), a="No. It is 3 more (15, then 18)"),
        dict(stars=3, prompt="Use 10 × 3 = 30 to find 12 × 3.", svg=label(bar(3, 12, '', w=420), "10 × 3 = 30, then 2 more 3s", 22),
             work=frame(f'12 × 3 = 30 + {BOX} = {BOX}'), a="12 × 3 = 30 + 6 = 36"),
    ],
    exit=[
        dict(wide=True, prompt="There are 4 equal groups of 3. Write the addition and the multiplication.",
             work=vis(groups(4, 3, r=11)) + add_frame(4) + frame(f'{BOX} × 3 = {BOX}'),
             a="3 + 3 + 3 + 3 = 12 · 4 × 3 = 12"),
        dict(wide=True, prompt="Count in 3s: 0, 3, 6, ___, ___, ___, ___. Then finish 6 × 3.",
             work=vis(jumps(3, 6, blanks={3, 4, 5, 6}, unit=56)) + frame(f'6 × 3 = {BOX}'),
             a="9, 12, 15, 18 · 6 × 3 = 18"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 6), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 6 · Multiply by 3"
L["guide_url"] = "https://drive.google.com/file/d/1U7J6HSJOXgdo_y2yn3S5GaHZ3oKULrSL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A group of 3 repeated is multiplying by 3: equal groups, then repeated addition, then the × fact: “There are ___ equal groups of 3 … ___ × 3 = ___.”</p>
<div class="dnm"><b>Do not miss:</b> “lots of 3” = repeated addition of 3 = ___ × 3. The answer is the total, not the number of groups.</div>
<h4>Key model</h4><p>Equal groups of 3, an array of 3s, a number line with jumps of 3, a bar model of 3s.</p>
<h4>Avoid</h4><p>Drilling the whole 3 times-table for recall (that is a later step). Treating 6 × 3 and 3 × 6 as different amounts.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, shapes, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 3s: 3, 6, 9, 12.</li><li>Equal groups: how many groups of 3?</li><li>Repeated addition: 3 + 3 + 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a child counts the starting number (says 3, 4, 5…) they are counting in 1s, not 3s. Fix this on the number line before the worksheet (TA pre-teach: count on and back in 3s).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>lots of / groups of</b> = the same amount again and again</li><li><b>multiply by 3</b> = make lots of 3</li><li><b>altogether</b> = the total</li></ul>
<h4>Teacher words</h4><ul><li>“Count in 3s with me: 3, 6, 9…”</li><li>“How many groups of 3? How many altogether?”</li><li>“Write it as an addition. Now write it as ___ × 3.”</li><li>“You know 5 × 3. How does that help you find 6 × 3?”</li></ul>
<h4>Routine</h4><p>Count it, build the array, jump on the line, say “___ × 3”, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>See equal groups of 3 and count the total in 3s.</li><li>Write the repeated addition (3 + 3 + …).</li><li>Rewrite it as ___ × 3 = ___.</li><li>Show one fact three ways: array, number line, bar.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes the number of groups as the answer:</b> “5 groups, but how many altogether?”</li><li><b>Counts the start number</b> (3, 4, 5): “Start at 3. Jump 3: 6, 9, 12.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to each group, partner B counts in 3s and says the × fact; swap.</p>
<h4>Watch for</h4><ul><li><b>“6 × 3 and 3 × 6 are different”:</b> turn the array. “Same counters, same total.”</li><li><b>Recites from 1 × 3 every time:</b> “You know 5 × 3 = 15. Count on one more 3.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 4 × 3 twelve or fifteen?” Then count the jumps to check.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and a 0 to 30 number line on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: equal groups of 3, repeated addition, ___ × 3, on the array and number line. Leave the ★★★ Dora and 12 × 3 problems until the core link is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 equal groups of 3: 3 + 3 + 3 + 3 = 12 and 4 × 3 = 12. Shows: groups, repeated addition, × 3.</li><li>Number line 0, 3, 6, 9, 12, 15, 18 and 6 × 3 = 18. Shows: counts in 3s to a × fact.</li></ul>
<h4>Show call</h4><p>Show an array of 9 rows of 3. “Write two multiplication sentences for this array.” (9 × 3 = 27 and 3 × 9 = 27.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ equal groups of 3.” “3 + 3 + 3 … = ___, so ___ × 3 = ___.” “Each jump is 3. ___ jumps is ___ × 3.”</p><h4>Support</h4><p>Counters, cubes and a 0 to 30 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, a cube and a 1 kg bag on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 3s.", say="“3, 6, 9… keep going.”",
        ell="Point to each number as the class says it together. Frame: “After 9 comes ___.”",
        tier2="Jump along a number line in 3s with a finger.",
        watch="Counting the start number: 3, 4, 5. Response: “Start at 3. Jump 3 more: 6.”",
        stuck="Gate: if counting in 3s is not secure, run the TA pre-teach (count on and back in 3s on the number line)."),
    _gd(point="Count the groups, not the counters.", say="“How many groups? How many in each?”",
        ell="Point to each plate: “one group, two groups…” Frame: “There are ___ groups of 3.”",
        tier2="Students put a finger on each plate and tally one mark per plate.",
        watch="Answering 12 (the total). Response: “That is the counters. How many plates?”"),
    _gd(point="Repeated addition of 3.", say="“3 + 3 + 3? Count in 3s.”",
        ell="Read the sum aloud together: “3 plus 3 plus 3.” Frame: “Three 3s is ___.”",
        tier2="Build 3 towers of 3 cubes and count all.",
        watch="3 + 3 + 3 = 6 (adding only two 3s). Response: “How many 3s can you see? Touch each one.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Equal groups of 3, repeated addition and the × fact are the same idea.",
                       ell="Pre-teach 3 words only: lots of, multiply by 3, altogether. Say each word, students repeat, point to the groups.",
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
        ell="Say “jump” with a hop of the hand. Frame: “9 jumps of 3 is ___.”",
        tier2="Students hop a finger along the line and say each number before writing.",
        watch="Counting in 1s (writing 13 after 12). Response: “Each jump is 3, not 1. 12 and 3 more is…?”"),
    _gd(point="Use a known fact: 6 × 3 is one more 3 than 5 × 3.", say="“You know 5 × 3 = 15. How does that help?”",
        student="“6 lots of 3 is 3 more than 5 lots of 3.”",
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
        tier2="Number line in 3s. Fill one box at a time with a finger hop.",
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
        tier2="Give a 3s counting strip. Hop a finger for each jump.",
        watch="Missing a jump (writing 18 after 12). Response: “12 and 3 more is…? Check the next box.”"),
    _gd(point="★★ Draw equal groups for a fact.",
        steps="1. Draw 6 circles. 2. Put 3 dots in each. 3. Write 3 + 3 + 3 + 3 + 3 + 3. 4. Write 6 × 3.",
        tell="“Draw the groups first, then the dots. Every group has 3.”",
        ell="Students say what they drew: “I drew 6 groups of 3.”",
        tier2="Give 6 paper plates and 18 counters to build before drawing.",
        watch="Drawing 3 groups of 6 (still 18, but not the stem). Response: “How many groups did the question say?”"),
    _gd(point="★★★ One more group of 3 is 3 more, not 6 more.", student="“Dora is wrong. 6 lots of 3 is 3 more than 5 lots of 3.”",
        steps="1. Find 5 × 3. 2. Find 6 × 3. 3. How many more? 4. Say if Dora is correct.",
        tell="“Look at what changes: one more group. How big is one group?”",
        ell="Pre-teach “correct” = right. Frame: “Dora is not correct because ___.”",
        tier2="Build 5 groups of 3, then add one group. Count the new counters.",
        watch="Agreeing with Dora because 6 is in the question. Response: “One more group. How many in a group?”",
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
        tier2="Allow a finger to hop the jumps.",
        watch="Writing 10 after 9. Response: “Each jump is 3.”",
        reveals="Counts in 3s to a × fact. Students who write 10 after 9 are counting in 1s."),
]): p["guide"] = g
