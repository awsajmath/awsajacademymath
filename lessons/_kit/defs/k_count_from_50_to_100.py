"""Kindergarten · Count from 50 to 100.
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 1 teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big number tracks across the
tens, a 51 to 100 hundred-square window, and number cards to put in order."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import SBOX, choices, _gd
from defs._k_w09 import tfn, trk, hwin, fr, frs, TF

T = dict(cell=62, h=56, fs=27)


def ncards(nums, w=66, h=58):
    body = "".join(f'<rect x="{4+i*(w+12)}" y="4" width="{w}" height="{h}" rx="8" fill="#fde2ef" stroke="#222" stroke-width="2"/>'
                   f'<text x="{4+i*(w+12)+w/2}" y="{4+h/2+11}" font-family="Andika, sans-serif" font-size="30" text-anchor="middle">{n}</text>'
                   for i, n in enumerate(nums))
    return svg._svg(8 + len(nums) * (w + 12) - 12, h + 8, body)


L = dict(
    id="K_Count_from_50_to_100", warm_h=30, check_h=46,
    tools=["hundred", "counters", "tenframe", "rod"],
    grade="Kindergarten",
    title="Count from 50 to 100",
    ican="I can count from 50 to 100, forwards and backwards.",
    ccss="K.CC.A.1, 1.NBT.A.1",
    wrm="WRM Year 1 · Summer Block 4 · Step 1",
    warm_domains=["More/less", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'<b>1 more</b> than 24 is<p class="big">{SBOX}</p>', a="25", slide="1 more than 24 is ___"),
             high=dict(q=f'<b>1 less</b> than 40 is<p class="big">{SBOX}</p>', a="39", slide="1 less than 40 is ___")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([13, 8])}', a="13", slide="Which is bigger: 13 or 8?"),
             high=dict(q=f'Circle the <b>biggest</b> number.{choices([19, 9, 16])}', a="19", slide="Which is biggest: 19, 9 or 16?")),
        dict(low=dict(q=f'Circle the <b>square</b>.<div class="vis">{svg.shapes_row()}</div>', a="the square", slide="Circle the square."),
             high=dict(q=f'Circle the <b>big</b> triangle.<div class="vis">{wshapes("tri_s", "square", "tri")}</div>', a="the big triangle (3rd shape)", slide="Circle the big triangle.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> line.<div class="vis">{wlines(120, 210)}</div>', a="the top line", slide="Circle the shorter line."),
             high=dict(q=f'Circle the <b>longest</b> line.<div class="vis">{wlines(140, 90, 200)}</div>', a="the bottom line", slide="Circle the longest line.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([43, 44, 45, None], cell=50, h=48, fs=24)}</div>', a="46", slide="Count on from 43: 43, 44, 45, ___"),
        dict(q=f'What comes <b>before</b> 40?<p class="big">{SBOX}</p>', a="39", slide="What comes before 40?"),
        dict(q=f'Circle <b>sixty</b>.{choices([16, 60])}', a="60", slide="Which number is sixty: 16 or 60?"),
    ],
    intro=dict(
        vocab=[("after", "the next number"), ("before", "the number just past"), ("forwards · backwards", "count up · count down")],
        svg=hwin(51, rows=5, cols=10, cell=52, fs=22, shade=(60, 70, 80, 90, 100)),
        rule="The count goes on from 50 to 100 in the same pattern. After 59 comes 60.",
        stem="The number after ___ is ___. The number before ___ is ___.",
    ),
    ido=[
        dict(prompt="Complete the number track.", svg=trk([48, 49, None, None, None, None, None], **T), work=fr("The number after 49 is {B}."),
             a="50, 51, 52, 53, 54. The number after 49 is 50.",
             notes="DO: Finger on each space. SAY: '48, 49, fifty, fifty-one ...' Say the space as you touch it. 'The number after 49 is 50.'"),
        dict(prompt="Complete the number track.", svg=trk([94, 95, None, None, None, None, None], **T), work=fr("The number after 99 is {B}."),
             a="96, 97, 98, 99, 100. The number after 99 is 100.",
             notes="SAY slowly at the end: '... 98, 99, ONE HUN-DRED.' Point to 100 on the hundred square: it is the last box."),
        dict(prompt="Complete the number track.", svg=trk([None, None, 70, 71, None, None, None], **T), work=fr("The number before 70 is {B}."),
             a="68, 69, 70, 71, 72, 73, 74. The number before 70 is 69.",
             notes="THINK ALOUD: 'Before 70 means 1 less: 69. Before that: 68.' Then count on: 72, 73, 74. Point down for backwards, up for forwards."),
    ],
    wedo=[
        dict(prompt="Kim counts forwards from 71. Circle the numbers Kim will say.", work=choices([58, 99, 17, 80, 70, 85, 76, 64]), a="99, 80, 85, 76",
             notes="ASK: 'Forwards from 71: are the numbers bigger or smaller than 71?' Partners test each card: 'Is it after 71?'"),
        dict(prompt="Tiny counts to 92 from 87: “87, 88, 89, 91, 92.” What number did Tiny miss?", svg=trk([87, 88, 89, None, 91, 92], **T),
             work=fr("Tiny missed {B}."), a="90",
             notes="ASK: 'What comes after 89?' Stop at 89 and say 'ninety' together. Tiny skipped the new ten."),
        dict(prompt="Tiny says: “sixty-eight, sixty-nine, seventeen.” What should Tiny say? Circle it.", work=choices([17, 70]), a="70, seventy",
             notes="Stretch the ending: 'seven-TEEN is 17. seven-TY is 70.' Partners say both and point to the right card."),
        dict(prompt="Count back from 75.", svg=trk([75, 74, 73, None, None, None], **T), a="72, 71, 70",
             notes="ASK: 'Forwards or backwards?' Point down. Say together: '75, 74, 73, 72, 71, 70.' The numbers get smaller."),
    ],
    youdo=[
        dict(stars=1, prompt="Ron counts forwards from 50. Write the next 3 numbers.", svg=trk([50, 51, 52, None, None, None], **T), a="53, 54, 55"),
        dict(stars=1, prompt="Kim counts backwards from 85. Write the next 3 numbers.", svg=trk([85, 84, 83, None, None, None], **T), a="82, 81, 80"),
        dict(stars=1, prompt="Complete the number track.", svg=trk([65, 66, None, None, 69, 70], **T), a="67, 68"),
        dict(stars=2, prompt="Complete the number track.", svg=trk([80, None, None, None, 84, None, 86], **T), a="81, 82, 83, 85"),
        dict(stars=2, prompt="Count backwards. Complete the track.", svg=trk([95, 94, 93, None, None, None], **T), a="92, 91, 90"),
        dict(stars=2, prompt="Tiny counts forwards from 57. Circle the numbers Tiny will say.", work=choices([50, 59, 16, 84, 48, 60, 56, 100]), a="59, 84, 60, 100"),
        dict(stars=3, prompt="Fill in the missing numbers.", svg=hwin(66, rows=3, cols=5, blanks=(67, 70, 76, 79, 88), cell=58, fs=25),
             a="67, 70 · 76, 79 · 88"),
        dict(stars=3, prompt="Put the numbers in order. Start at 78.", svg=ncards([81, 79, 83, 78, 82, 80]),
             work=frs("78, {S}, {S},", "{S}, {S}, {S}"), a="78, 79, 80, 81, 82, 83"),
    ],
    exit=[
        dict(wide=True, prompt="Fill in the track.", svg=trk([57, 58, None, None, None, None, None], **T),
             a="59, 60, 61, 62, 63"),
        dict(wide=True, prompt="Jo says: “After 79 comes 90.” True or false?", svg=trk([77, 78, 79], **T), work=TF + fr("After 79 comes {B}."),
             a="False. After 79 comes 80."),
    ],
)

# ---------- Guide D (Y1 Sum B4 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 1 · Count from 50 to 100"
L["guide_url"] = "https://drive.google.com/file/d/1aOTV71Hzz1LAsoUYHVXW1_NmkwwoSLmV/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The count goes on past 50 in the same pattern to 100, forwards and backwards: “The number after ___ is ___. The number before ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> slow down at every ten (59, 60; 69, 70). Stretch the ending: six-TY (60) is not six-TEEN (16).</div>
<h4>Key model</h4><p>A number track and the 51 to 100 hundred square. Finger on each space as you say it.</p>
<h4>Avoid</h4><p>Tens and ones partitioning and the number line: those are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: 1 more and 1 less, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on to 50: 43, 44, 45, 46.</li><li>Number before a ten: before 40 is 39.</li><li>“ty” and “teen”: sixty is 60.</li></ul>
<div class="dnm"><b>Gate:</b> if crossing a ten (39 to 40) is shaky, stay here. Run the TA pre-teach fifty-grid game first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>after</b> = the next number</li><li><b>before</b> = the number just past</li><li><b>forwards · backwards</b> = count up · count down (point up, point down)</li></ul>
<h4>Teacher words</h4><ul><li>“What number comes after ___? What comes before ___?”</li><li>“We are at 59. What comes next? Say it slowly.”</li><li>“Am I pointing up or down?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral count 50 to 60, then partner, then alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 50 to 100 together on the hundred square.</li><li>Fill a track: say each space.</li><li>Say the number after, then the number before.</li><li>Cross a ten slowly (49, 50; 69, 70) and count on to 100.</li></ol>
<h4>Watch for</h4><ul><li><b>Skips the ten (59, 61):</b> “Stop at 59. What ten comes next? Sixty.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A chooses a start and points up or down. B counts on or back. Swap.</p>
<h4>Watch for</h4><ul><li><b>“Seventeen” for seventy:</b> stretch the ending and show 70 on the grid.</li><li><b>Counts back when asked forwards:</b> “Forwards means bigger.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 1 to 100 hundred square on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: tracks forwards and back, with a ten crossing. Leave the hundred-square gaps and the ordering until the count is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>57 to 63: counts on and crosses 60.</li><li>After 79 comes 80, not 90: number after at a ten.</li></ul>
<h4>Show call</h4><p>“Ron counts back: 67, 66, 65, 63. What number did Ron miss? How do you know?” (64: counting back, each number is 1 less.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The number after ___ is ___.” “The number before ___ is ___.”</p><h4>Support</h4><p>A hundred square and a counter to move on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: step one place on the number track for 1 more or 1 less; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on to 50.", say="“Count on from 43.”", ell="Choral count with a finger on each box.", tier2="Use a 1 to 50 grid; point to each number.",
        watch="Starting again from 1. Response: “Start at 43. Say the next one.”"),
    _gd(point="The number before a ten.", say="“What comes before 40?”", ell="Point left for “before”. Frame: “Before 40 is 39.”", tier2="Count back on a track: 41, 40, 39.",
        watch="Saying 41 (after). Response: “Before is 1 less.”", stuck="Gate: if 39 to 40 is shaky, run the TA pre-teach fifty-grid game first."),
    _gd(point="“ty” is not “teen”.", say="“Six-TY. Six-TEEN. Which is 60?”", ell="Say both, stretching the ending; students echo.", tier2="Show 6 full ten frames for 60.",
        watch="Circling 16. Response: “Sixty ends in TY: 6 tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The count from 50 to 100 has the same pattern as 0 to 50.", ell="Pre-teach 3 words: after, before, forwards and backwards. Point up and down as you say them.",
                       student="“The number after ___ is ___. The number before ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: finger on each space of the hundred square as you count.")
for p, g in zip(L["ido"], [
    _gd(point="Count on past 50.", say="“Say the space as you touch it.”", student="“The number after 49 is 50.”", ell="Touch and say together.",
        tier2="Students move a counter along a printed track.", watch="Skipping a box. Response: “Touch each space.”"),
    _gd(point="Count on to 100.", say="“98, 99, ONE HUNDRED.”", student="“The number after 99 is 100.”", ell="Say “one hundred” slowly; students echo.",
        tier2="Show the hundred square: 100 is the last box.", watch="Writing 910 or 200 after 99. Response: “99, then one hundred.”"),
    _gd(point="Count back for “before”.", say="“Before 70 means 1 less.”", student="“The number before 70 is 69.”", ell="Point down for backwards.",
        tier2="Cover the boxes after 71 while working backwards.", watch="Writing 60 or 71. Response: “1 less than 70: 69.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Forwards from 71: only bigger numbers.", say="“Is it after 71?”", student="“Kim will say 76, 80, 85 and 99.”",
        ell="Teach “circle” with a finger loop.", tier2="Test each card on the hundred square.", watch="Circling 70 or 64. Response: “Is 64 before or after 71?”"),
    _gd(point="Do not skip the ten.", say="“What comes after 89?”", student="“Tiny missed 90.”", ell="Frame: “Tiny missed ___.”",
        tier2="Count along the track together, touching each box.", watch="Saying 91. Response: “Count again slowly: 88, 89 ...”"),
    _gd(point="Seventy, not seventeen.", say="“seven-TEEN is 17. seven-TY is 70.”", student="“Tiny should say seventy.”", ell="Over-stress the endings; choral then partner.",
        tier2="Forced choice: point to 17 or 70.", watch="Choosing 17. Response: “Seventy comes after sixty-nine.”"),
    _gd(point="Count back from 75.", say="“Forwards or backwards?”", student="“75, 74, 73, 72, 71, 70.”", ell="Point down while counting back.",
        tier2="Move a counter left on the track.", watch="Writing 76, 77. Response: “Backwards: smaller numbers.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count on from 50.", ell="Say the count to a partner before writing.", tier2="Use the hundred square to point.",
        steps="1. Read 50, 51, 52. 2. Say the next: 53. 3. Write 53, 54, 55.", tell="“Forwards: each box is 1 more.”", watch="Writing 52, 53, 54 (repeating 52). Response: “Start after 52.”"),
    _gd(point="Count back from 85.", ell="Point down: “backwards.”", tier2="Move a counter back on the hundred square.",
        steps="1. Read 85, 84, 83. 2. 1 less: 82. 3. Write 82, 81, 80.", tell="“Backwards: each box is 1 less.”", watch="Writing 86. Response: “Backwards means smaller.”"),
    _gd(point="Fill the gap in a track.", ell="Say the whole track aloud.", tier2="Count from 65, touching each box.",
        steps="1. Read 65, 66. 2. Say the next two: 67, 68. 3. Check: 69 comes next.", tell="“Check your numbers fit before 69.”", watch="Writing 76, 86. Response: “Say the number: sixty-seven.”"),
    _gd(point="★★ Gaps in the 80s.", ell="Read “eighty” with the class first.", tier2="Cover all but the 80s row of the hundred square.",
        steps="1. Start at 80. 2. Count on: 81, 82, 83. 3. 84 is there. 4. Next gap: 85.", tell="“Every box is 1 more. 84 and 86 help you check.”",
        watch="Writing 18, 28 (teen and ty mix). Response: “Eighty-one: 8 tens and 1.”"),
    _gd(point="★★ Count back across a ten.", ell="Point down while counting back.", tier2="Hundred square: move left along the 90s row.",
        steps="1. 95, 94, 93. 2. Back 1: 92. 3. Then 91, 90.", tell="“The numbers get smaller.”", watch="Writing 89 after 91. Response: “91, then 90.”"),
    _gd(point="★★ Which numbers come after 57?", ell="Read each number aloud with the class.", tier2="Test each number on the hundred square: is it after 57?",
        steps="1. Read a number. 2. Is it bigger than 57? 3. Circle it if yes.", tell="“Look out for 16: is it sixteen or sixty?”",
        watch="Circling 16 or 56. Response: “Is 56 after 57? Is 16 sixty?”"),
    _gd(point="★★★ Hundred-square gaps.", ell="Point along a row: “1 more.”", tier2="Give a full hundred square to check.",
        steps="1. Read along the row. 2. Each box is 1 more. 3. At the end of a row, the next row starts.", tell="“Read along the row. The last box ends in 0.”",
        watch="Writing 610 for 70. Response: “After 69 comes seventy.”", reveals="Uses the row pattern. Skip if overloaded."),
    _gd(point="★★★ Put numbers in order.", ell="Teach “in order”: smallest to biggest, 1 more each time.", tier2="Give cut-out cards to move.",
        steps="1. Start at 78. 2. Find 1 more: 79. 3. Keep going: 80, 81, 82, 83.", tell="“Cross off each card when you use it.”",
        watch="Missing 80 after 79. Response: “What comes after 79?”", reveals="Orders numbers across a ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count on and cross 60.", reveals="59 to 63, after 59 is 60. Students who skip 60 need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; allow the hundred square.", watch="Missing 60. Note it; do not correct during the exit ticket."),
    _gd(point="Number after at a ten.", reveals="False, 80. Knows the next ten.", ell="Teach “true” (thumbs up) and “false” (thumbs down) before they start.",
        tier2="Read aloud; let them count along the track.", watch="Circling True. Note it for tomorrow."),
]): p["guide"] = g
