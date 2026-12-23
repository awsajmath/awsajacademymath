"""Kindergarten · Count from 50 to 100.
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 1 teaching slides, worksheet, instructional assistant pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: big number tracks across the
tens, a 51 to 100 hundred-square window, and number cards to put in order."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import SBOX, choices, _gd
from defs._pk_a import stack, _w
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
        dict(q=f'Count forwards.<div class="vis">{trk([43, 44, 45, None], cell=50, h=48, fs=24)}</div>', a="46", slide="Count forwards from 43: 43, 44, 45, ___"),
        dict(q=f'Write the number <b>before</b> 40.<div class="vis">{trk([None, 40, 41], **T)}</div>', a="39", slide="Write the number before 40: ___, 40, 41"),
        dict(q=f'Circle <b>sixty</b>.<div class="vis">{ncards([16, 60], w=96, h=80)}</div>', a="60", slide="Which number is sixty: 16 or 60?"),
    ],
    intro=dict(
        vocab=[("after", "the number just after: 1 more"), ("before", "the number just before: 1 less"), ("forwards · backwards", "1 more each time · 1 less each time")],
        svg=hwin(51, rows=5, cols=10, cell=52, fs=22, shade=(60, 70, 80, 90, 100)),
        rule="The count goes on from 50 to 100 in the same pattern. After 59 comes 60.",
        stem="The number after ___ is ___. The number before ___ is ___.",
    ),
    ido=[
        dict(prompt="1. Complete the number track. 2. Say: “The number after 49 is ___.”", svg=trk([48, 49, None, None, None, None, None], **T),
             a="50, 51, 52, 53, 54. The number after 49 is 50.",
             notes="DO: Finger on each space. SAY: '48, 49, fifty, fifty-one ...' Say the space as you touch it. 'The number after 49 is 50.'"),
        dict(prompt="1. Complete the number track. 2. Say: “The number after 99 is ___.”", svg=trk([94, 95, None, None, None, None, None], **T),
             a="96, 97, 98, 99, 100. The number after 99 is 100.",
             notes="SAY slowly at the end: '... 98, 99, ONE HUN-DRED.' Point to 100 on the hundred square: it is the last box."),
        dict(prompt="1. Complete the number track. 2. Say: “The number before 70 is ___.”", svg=trk([None, None, 70, 71, None, None, None], **T),
             a="68, 69, 70, 71, 72, 73, 74. The number before 70 is 69.",
             notes="THINK ALOUD: 'Before 70 means 1 less: 69. Before that: 68.' Then count forwards: 72, 73, 74. Point down for backwards, up for forwards."),
    ],
    wedo=[
        dict(prompt="Aisha counts forwards from 71. Circle the numbers Aisha says.", work=choices([58, 99, 17, 80, 70, 85, 76, 64]), a="99, 80, 85, 76",
             notes="ASK: 'Forwards from 71: are the numbers bigger or smaller than 71?' Partners check each card: 'Is it after 71?'"),
        dict(prompt="Wafa counts from 87 to 92: “87, 88, 89, 91, 92.” What number is missing?", svg=trk([87, 88, 89, None, 91, 92], **T),
             work=fr("The missing number is {B}."), a="90",
             notes="ASK: 'What comes after 89?' Stop at 89 and say 'ninety' together. Wafa skipped the new ten."),
        dict(prompt="Saad says: “sixty-eight, sixty-nine, seventeen.” Circle what Saad should say.", work=choices([17, 70]), a="70, seventy",
             notes="Stretch the ending: 'seven-TEEN is 17. seven-TY is 70.' Partners say both and point to the right card."),
        dict(prompt="Count backwards from 75.", svg=trk([75, 74, 73, None, None, None], **T), a="72, 71, 70",
             notes="ASK: 'Forwards or backwards?' Point down. Say together: '75, 74, 73, 72, 71, 70.' The numbers get smaller."),
    ],
    youdo=[
        dict(stars=1, prompt="Amir counts forwards from 50. Fill the 3 empty boxes.", svg=trk([50, 51, 52, None, None, None], **T), a="53, 54, 55"),
        dict(stars=1, prompt="Aisha counts backwards from 85. Fill the 3 empty boxes.", svg=trk([85, 84, 83, None, None, None], **T), a="82, 81, 80"),
        dict(stars=1, prompt="Complete the number track.", svg=trk([65, 66, None, None, 69, 70], **T), a="67, 68"),
        dict(stars=2, prompt="Complete the number track.", svg=trk([80, None, None, None, 84, None, 86], **T), a="81, 82, 83, 85"),
        dict(stars=2, prompt="Count backwards. Complete the track.", svg=trk([95, 94, 93, None, None, None], **T), a="92, 91, 90"),
        dict(stars=2, prompt="Asma counts forwards from 57. Circle the numbers Asma says.", work=choices([50, 59, 16, 84, 48, 60, 56, 100]), a="59, 84, 60, 100"),
        dict(stars=3, prompt="Complete the hundred square.", svg=hwin(66, rows=3, cols=5, blanks=(67, 70, 76, 79, 88), cell=58, fs=25),
             a="67, 70 · 76, 79 · 88"),
        dict(stars=3, prompt="Put the numbers in order. Start at 78.", svg=_w(stack(ncards([81, 79, 83, 78, 82, 80]), trk([78, None, None, None, None, None], write=False, **T), gap=24)), a="78, 79, 80, 81, 82, 83"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the number track.", svg=trk([57, 58, None, None, None, None, None], **T),
             a="59, 60, 61, 62, 63"),
        dict(wide=True, prompt="Noor says: “After 79 comes 90.” Circle True or False.", svg=trk([77, 78, 79], **T), work=TF + fr("After 79 comes {B}."),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number, shape, compare, count in 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count forwards to 50: 43, 44, 45, 46.</li><li>Number before a ten: before 40 is 39.</li><li>“ty” and “teen”: sixty is 60.</li></ul>
<div class="dnm"><b>Gate:</b> if crossing a ten (39 to 40) is shaky, stay here. Run the instructional assistant pre-teach fifty-grid game first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>after</b> = the number just after: 1 more</li><li><b>before</b> = the number just before: 1 less</li><li><b>forwards · backwards</b> = 1 more each time · 1 less each time (point up, point down)</li></ul>
<h4>Teacher words</h4><ul><li>“What number comes after ___? What comes before ___?”</li><li>“We are at 59. What comes next? Say it slowly.”</li><li>“Am I pointing up or down?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral count 50 to 60, then partner, then alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count 50 to 100 together on the hundred square.</li><li>Fill a track: say each space.</li><li>Say the number after, then the number before.</li><li>Cross a ten slowly (49, 50; 69, 70) and count on to 100.</li></ol>
<h4>Watch for</h4><ul><li><b>Skips the ten (59, 61):</b> “Stop at 59. What ten comes next? Sixty.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A chooses a start and points up or down. B counts forwards or backwards. Swap.</p>
<h4>Watch for</h4><ul><li><b>“Seventeen” for seventy:</b> stretch the ending and show 70 on the hundred square.</li><li><b>Counts back when asked forwards:</b> “Forwards means bigger.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 1 to 100 hundred square on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: tracks forwards and back, with a ten crossing. Leave the hundred-square gaps and the ordering until the count is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>57 to 63: counts on and crosses 60.</li><li>After 79 comes 80, not 90: number after at a ten.</li></ul>
<h4>Show call</h4><p>“Amir counts back: 67, 66, 65, 63. What number did Amir miss? How do you know?” (64: counting back, each number is 1 less.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The number after ___ is ___.” “The number before ___ is ___.”</p><h4>Support</h4><p>A hundred square and a counter to move on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch each counter; trace each shape with a finger; find both numbers on the number track; count in 10s on fingers.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count forwards from 43. What comes next?",
        steps=["Touch 43, 44, 45.", "Say the number after 45.", "Write 46."],
        tools=[{"k": "numbertrack", "from": 43, "to": 46, "hide": [46], "marker": 43}, {"k": "hundred", "end": 100, "window": [41, 50], "hide": [46]}],
        point="Count forwards to 50.", say="“Count forwards from 43.”", ell="Choral count with a finger on each box.", tier2="Use the hundred square to 50; point to each number.",
        watch="Starting again from 1. Response: “Start at 43. Say the next one.”"),
    _gd(intro="In this problem we find the number before 40.",
        steps=["Find 40 on the number track.", "Count backwards 1.", "Say: “The number before 40 is 39.”"],
        tools=[{"k": "numbertrack", "from": 37, "to": 41, "hide": [39]}, {"k": "hundred", "end": 100, "window": [31, 40], "hide": [39]}],
        point="The number before a ten.", say="“What comes before 40?”", ell="Point down for “before”. Frame: “Before 40 is 39.”", tier2="Count backwards on a track: 41, 40, 39.",
        watch="Saying 41 (after). Response: “Before is 1 less.”", stuck="Gate: if 39 to 40 is shaky, run the instructional assistant pre-teach fifty-grid game first."),
    _gd(intro="In this problem we find sixty: 60.",
        steps=["Say six-TY, then six-TEEN.", "Six-TY is 6 tens.", "Circle 60."],
        tools=[{"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "end": 100, "shade": [16, 60]}],
        point="“ty” is not “teen”.", say="“Six-TY. Six-TEEN. Which is 60?”", ell="Say both, stretching the ending; students echo.", tier2="Show 6 full ten frames for 60.",
        watch="Circling 16. Response: “Sixty ends in TY: 6 tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: after, before, forwards and backwards.", point="The count from 50 to 100 has the same pattern as 0 to 50.", ell="Pre-teach 3 words: after, before, forwards and backwards. Point up and down as you say them.",
                       student="“The number after ___ is ___. The number before ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: finger on each space of the hundred square as you count.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count forwards from 48, past 50.",
        steps=["Touch 48, then 49.", "Say: “The number after 49 is 50.”", "Count forwards: 51, 52, 53, 54.", "Write each number in its box."],
        tools=[{"k": "numbertrack", "from": 48, "to": 54, "hide": [50, 51, 52, 53, 54], "marker": 48}, {"k": "hundred", "end": 100, "window": [41, 60], "hide": [50, 51, 52, 53, 54]}],
        point="Count forwards past 50: each space is 1 more, and after 49 the tens digit changes to 5 because we have 5 tens.", say="“Say the space as you touch it.”", student="“The number after 49 is 50.”", ell="Touch and say together.",
        tier2="Students move a counter along a printed track.", watch="Skipping a box. Response: “Touch each space.”"),
    _gd(intro="In this problem we count forwards from 94 to 100.",
        steps=["Touch 94, then 95.", "Count forwards: 96, 97, 98, 99.", "Say slowly: “The number after 99 is 100.”", "Write each number in its box."],
        tools=[{"k": "numbertrack", "from": 94, "to": 100, "hide": [96, 97, 98, 99, 100], "marker": 94}, {"k": "hundred", "end": 100, "window": [91, 100], "hide": [96, 97, 98, 99, 100]}],
        point="Count forwards to 100: 1 more than 99 makes 10 tens, and 10 tens is 100, the last box of the hundred square.", say="“98, 99, ONE HUNDRED.”", student="“The number after 99 is 100.”", ell="Say “one hundred” slowly; students echo.",
        tier2="Show the hundred square: 100 is the last box.", watch="Writing 910 or 200 after 99. Response: “99, then one hundred.”"),
    _gd(intro="In this problem we know 70 and 71. We count backwards and forwards.",
        steps=["Start at 70. Count backwards: 69, 68.", "Say: “The number before 70 is 69.”", "Start at 71. Count forwards: 72, 73, 74.", "Write each number in its box."],
        tools=[{"k": "numbertrack", "from": 68, "to": 74, "hide": [68, 69, 72, 73, 74]}, {"k": "hundred", "end": 100, "window": [61, 80], "hide": [68, 69, 72, 73, 74]}],
        point="Count backwards for “before”: before is 1 less, so we go back 1 space on the track.", say="“Before 70 means 1 less.”", student="“The number before 70 is 69.”", ell="Point down for backwards.",
        tier2="Cover the boxes after 71 while working backwards.", watch="Writing 60 or 71. Response: “1 less than 70: 69.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count forwards from 71.",
        steps=["Find 71 on the hundred square.", "Read a number. Is it after 71?", "After 71: circle it.", "Check all 8 numbers."],
        tools=[{"k": "hundred", "end": 100, "shade": [71]}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 60, 70, 71, 80, 90, 100], "marks": [71]}],
        point="Forwards from 71: only bigger numbers.", say="“Is it after 71?”", student="“Aisha says 76, 80, 85 and 99.”",
        ell="Teach “circle” with a finger loop.", tier2="Check each card on the hundred square.", watch="Circling 70 or 64. Response: “Is 64 before or after 71?”"),
    _gd(intro="In this problem we find the number Wafa missed. Wafa counts forwards from 87.",
        steps=["Touch 87, 88, 89.", "Say: “The number after 89 is 90.”", "Find the gap on the number track.", "Write 90."],
        tools=[{"k": "numbertrack", "from": 87, "to": 92, "hide": [90], "marker": 87}, {"k": "hundred", "end": 100, "window": [81, 100], "hide": [90]}],
        point="Do not skip the ten: 1 more than 89 is 9 tens, 90, before 91.", say="“What comes after 89?”", student="“The missing number is 90.”", ell="Frame: “The missing number is ___.”",
        tier2="Count along the track together, touching each box.", watch="Saying 91. Response: “Count again slowly: 88, 89 ...”"),
    _gd(intro="In this problem we find the number after 69.",
        steps=["Count forwards: 68, 69.", "Say: “The number after 69 is 70.”", "Stretch the end: seven-TY.", "Circle 70."],
        tools=[{"k": "numbertrack", "from": 67, "to": 70, "hide": [70], "marker": 67}, {"k": "bundles", "tens": 7, "ones": 0}],
        point="Seventy, not seventeen.", say="“seven-TEEN is 17. seven-TY is 70.”", student="“Saad should say seventy.”", ell="Over-stress the endings; choral then partner.",
        tier2="Forced choice: point to 17 or 70.", watch="Choosing 17. Response: “Seventy comes after sixty-nine.”"),
    _gd(intro="In this problem we count backwards from 75.",
        steps=["Put your finger on 75.", "Count backwards: 74, 73.", "Keep going: 72, 71, 70.", "Write each number in its box."],
        tools=[{"k": "numbertrack", "from": 70, "to": 75, "hide": [70, 71, 72], "marker": 75}, {"k": "hundred", "end": 100, "window": [61, 80], "hide": [70, 71, 72]}],
        point="Count backwards from 75: each step back is 1 less, so the numbers get smaller and reach the ten, 70.", say="“Forwards or backwards?”", student="“75, 74, 73, 72, 71, 70.”", ell="Point down while counting backwards.",
        tier2="Move a counter left on the track.", watch="Writing 76, 77. Response: “Backwards: smaller numbers.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count forwards from 50.",
        steps=["Read 50, 51, 52.", "Say the number after 52: 53.", "Count forwards: 54, 55.", "Write 53, 54, 55."],
        tools=[{"k": "numbertrack", "from": 50, "to": 55, "hide": [53, 54, 55], "marker": 50}, {"k": "hundred", "end": 100, "window": [41, 60], "hide": [53, 54, 55]}],
        point="Count forwards from 50.", ell="Say the count to a partner before writing.", tier2="Use the hundred square to point.",
        tell="“Forwards: each box is 1 more.”", watch="Writing 52, 53, 54 (repeating 52). Response: “Start after 52.”"),
    _gd(intro="In this problem we count backwards from 85.",
        steps=["Read 85, 84, 83.", "Say the number before 83: 82.", "Count backwards: 81, 80.", "Write 82, 81, 80."],
        tools=[{"k": "numbertrack", "from": 80, "to": 85, "hide": [80, 81, 82], "marker": 85}, {"k": "hundred", "end": 100, "window": [71, 90], "hide": [80, 81, 82]}],
        point="Count backwards from 85.", ell="Point down: “backwards.”", tier2="Move a counter back on the hundred square.",
        tell="“Backwards: each box is 1 less.”", watch="Writing 86. Response: “Backwards means smaller.”"),
    _gd(intro="In this problem we fill the gaps in a number track.",
        steps=["Read 65, 66.", "Count forwards: 67, 68.", "Check: the number after 68 is 69."],
        tools=[{"k": "numbertrack", "from": 65, "to": 70, "hide": [67, 68], "marker": 65}, {"k": "hundred", "end": 100, "window": [61, 70], "hide": [67, 68]}],
        point="Fill the gap in a track.", ell="Say the whole track aloud.", tier2="Count from 65, touching each box.",
        tell="“Check your numbers fit before 69.”", watch="Writing 76, 86. Response: “Say the number: sixty-seven.”"),
    _gd(intro="In this problem we fill the gaps in the 80s.",
        steps=["Start at 80.", "Count forwards: 81, 82, 83.", "Read 84. Say the number after 84: 85.", "Check: the number after 85 is 86."],
        tools=[{"k": "numbertrack", "from": 80, "to": 86, "hide": [81, 82, 83, 85], "marker": 80}, {"k": "hundred", "end": 100, "window": [71, 90], "hide": [81, 82, 83, 85]}],
        point="★★ Gaps in the 80s.", ell="Read “eighty” with the class first.", tier2="Cover all but the 80s row of the hundred square.",
        tell="“Every box is 1 more. 84 and 86 help you check.”",
        watch="Writing 18, 28 (teen and ty mix). Response: “Eighty-one: 8 tens and 1.”"),
    _gd(intro="In this problem we count backwards from 95.",
        steps=["Read 95, 94, 93.", "Say the number before 93: 92.", "Count backwards: 91, 90.", "Write 92, 91, 90."],
        tools=[{"k": "numbertrack", "from": 90, "to": 95, "hide": [90, 91, 92], "marker": 95}, {"k": "hundred", "end": 100, "window": [81, 100], "hide": [90, 91, 92]}],
        point="★★ Count backwards across a ten.", ell="Point down while counting backwards.", tier2="Hundred square: move left along the 90s row.",
        tell="“The numbers get smaller.”", watch="Writing 89 after 91. Response: “91, then 90.”"),
    _gd(intro="In this problem we count forwards from 57.",
        steps=["Find 57 on the hundred square.", "Read a number. Is it after 57?", "After 57: circle it.", "Check all 8 numbers."],
        tools=[{"k": "hundred", "end": 100, "shade": [57]}, {"k": "numberline", "from": 50, "to": 100, "step": 1, "labels": [50, 57, 60, 70, 80, 90, 100], "marks": [57]}],
        point="★★ Which numbers come after 57?", ell="Read each number aloud with the class.", tier2="Check each number on the hundred square: is it after 57?",
        tell="“Look out for 16: is it sixteen or sixty?”",
        watch="Circling 16 or 56. Response: “Is 56 after 57? Is 16 sixty?”"),
    _gd(intro="In this problem we fill the gaps in the hundred square.",
        steps=["Read along a row: the number after.", "Fill each gap in the row.", "At the end of a row, go to the next row."],
        tools=[{"k": "hundred", "end": 100, "window": [61, 90], "hide": [67, 70, 76, 79, 88]}],
        point="★★★ Hundred-square gaps.", ell="Point along a row: “1 more.”", tier2="Give a full hundred square to check.",
        tell="“Read along the row. The last box ends in 0.”",
        watch="Writing 610 for 70. Response: “After 69 comes seventy.”", reveals="Uses the row pattern. Skip if overloaded."),
    _gd(intro="In this problem we put the numbers in order. We start at 78.",
        steps=["Start at 78.", "Find the number after 78: 79.", "Count forwards: 80, 81, 82, 83.", "Cross off each card you use."],
        tools=[{"k": "numbertrack", "from": 78, "to": 83, "hide": [79, 80, 81, 82, 83], "marker": 78}, {"k": "hundred", "end": 100, "window": [71, 90]}],
        point="★★★ Put numbers in order.", ell="Teach “in order”: smallest to greatest, 1 more each time.", tier2="Give cut-out cards to move.",
        tell="“Cross off each card when you use it.”",
        watch="Missing 80 after 79. Response: “What comes after 79?”", reveals="Orders numbers across a ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count forwards from 57, past 60.",
        steps=["Read 57, 58.", "Count forwards: 59, 60.", "Keep going: 61, 62, 63."],
        tools=[{"k": "numbertrack", "from": 57, "to": 63, "hide": [59, 60, 61, 62, 63], "marker": 57}, {"k": "hundred", "end": 100, "window": [51, 70], "hide": [59, 60, 61, 62, 63]}],
        point="Count forwards and cross 60.", reveals="59 to 63, after 59 is 60. Students who skip 60 need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; allow the hundred square.", watch="Missing 60. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Noor. Noor says after 79 comes 90.",
        steps=["Find 79 on the number track.", "Say the number after 79.", "Circle false. Write 80."],
        tools=[{"k": "numbertrack", "from": 77, "to": 80, "hide": [80], "marker": 77}, {"k": "hundred", "end": 100, "window": [71, 90], "hide": [80]}],
        point="Number after at a ten.", reveals="False, 80. Knows the next ten.", ell="Teach “true” (thumbs up) and “false” (thumbs down) before they start.",
        tier2="Read aloud; let them count along the track.", watch="Circling True. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q=f'Count the counters.<div class="vis">{tfn(7, cell=40)}</div>', a="7", slide="Count the counters.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the square.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square (in the middle)", slide="Circle the square.", strand="Shape", when="last term", calc=False),
    dict(q=f'Circle the <b>bigger</b> number.{choices([14, 19])}', a="19", slide="Circle the bigger number: 14 or 19.", strand="Compare", when="last month", calc=False),
    dict(q=f'Count in 10s.<div class="vis">{trk([10, 20, 30, None], cell=62, h=58, fs=27)}</div>', a="40", slide="Count in 10s: 10, 20, 30, ___", strand="Count in 10s", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will count from 50 to 100. We will count forwards and backwards."
# QA (g6): the last 2 We Do leave the sheet (K cap 4 + Extra cap 2, every number track takes a full row);
# keep the teen/ty item (seventeen or seventy) on the sheet: it moves up to We Do 2.
L["wedo"][1], L["wedo"][2] = L["wedo"][2], L["wedo"][1]

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


NTK = lambda a, b, hide, marker=None: dict({"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}, **({"marker": marker} if marker is not None else {}))
BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}


add_support(L, {
    "prereq": [
        S(["Build 43 with 4 tens rods and 3 cubes.", "Add 1 cube: 44. Add 1 more: 45. Add 1 more: 46."], ["Draw the track 43, 44, 45, ___.", "Jump on 1 box: 46."],
          "“Each box is 1 more. After 45 comes 46.”", [NTK(43, 46, [46], 43), BU(4, 3)]),
        S(["Build 40 with 4 tens rods.", "Swap 1 rod for 10 cubes. Take 1 cube away: 39."], ["Draw the track ___, 40, 41.", "Jump back 1 box from 40: 39."],
          "“Before is 1 less. 1 less than 40 is 39: 3 tens and 9 ones.”", [NTK(37, 41, [39]), BU(3, 9)]),
        S(["Show 6 tens rods: sixty.", "Show 1 rod and 6 cubes: sixteen.", "Point to the 6 rods for six-TY."], ["Draw 6 long sticks and write 60.", "Draw 1 stick and 6 dots and write 16."],
          "“Six-TY is 6 tens: 60. Six-TEEN is 1 ten and 6: 16.”", [BU(6), BU(1, 6)]),
    ],
    "ido": [
        S(["Build 49 with 4 rods and 9 cubes.", "Add 1 cube: 10 cubes. Swap them for a rod: 5 tens, 50.", "Add cubes: 51, 52, 53, 54."], ["Draw the track 48 to 54.", "Jump 1 box at a time. Say each number."],
          "“After 49 the ones make a new ten: 50. Then the ones start again: 51.”", [BU(4, 9), NTK(48, 54, [50, 51, 52, 53, 54], 48)]),
        S(["Build 95 with 9 rods and 5 cubes.", "Add cubes: 96, 97, 98, 99.", "1 more makes 10 rods: one hundred."], ["Draw the track 94 to 100.", "Jump 1 box at a time to 100."],
          "“1 more than 99 makes 10 tens. 10 tens is 100.”", [BU(9, 5), NTK(94, 100, [96, 97, 98, 99, 100], 94)]),
        S(["Build 70 with 7 rods.", "Swap 1 rod for 10 cubes. Take 1 away: 69, then 68.", "Build 71 and add cubes: 72, 73, 74."], ["Draw the track 68 to 74.", "Jump back from 70: 69, 68. Jump on from 71: 72, 73, 74."],
          "“Before is 1 less: 69. After is 1 more: 72.”", [BU(7), NTK(68, 74, [68, 69, 72, 73, 74])]),
    ],
    "wedo": [
        S(["Put a counter on 71 on a hundred square.", "Put each number card on the square.", "Keep the cards after 71: 76, 80, 85, 99."],
          ["Draw a line from 50 to 100. Ring 71.", "Write each number on the line. Circle the ones to the right of 71."], "“Counting forwards from 71, we only say bigger numbers.”",
          [{"k": "hundred", "end": 100, "window": [51, 100], "shade": [71]}]),
        S(["Build 69 with 6 rods and 9 cubes.", "Add 1 cube: swap 10 cubes for a rod. 7 rods: seventy.", "Show 1 rod and 7 cubes: seventeen."], ["Draw 7 sticks: 70.", "Draw 1 stick and 7 dots: 17."],
          "“seven-TY is 7 tens: 70. It comes after 69.”", [BU(6, 9), BU(7), NTK(67, 70, [70], 67)]),
        S(["Build 89 with 8 rods and 9 cubes.", "Add 1 cube: swap 10 cubes for a rod. 9 rods: 90.", "Add 1 more cube: 91."], ["Draw the track 87 to 92.", "Jump 1 box at a time. Find the box Wafa missed."],
          "“After 89 comes a new ten: 90. Wafa jumped over it.”", [BU(8, 9), NTK(87, 92, [90], 87)]),
        S(["Build 75 with 7 rods and 5 cubes.", "Take 1 cube away each time: 74, 73, 72, 71, 70."], ["Draw the track 75 to 70.", "Jump back 1 box at a time."],
          "“Backwards, each box is 1 less. We stop at 7 tens: 70.”", [BU(7, 5), NTK(75, 70, [72, 71, 70], 75)]),
    ],
    "youdo": [
        S(["Build 52 with 5 rods and 2 cubes.", "Add 1 cube at a time: 53, 54, 55."], ["Draw the track 50 to 55.", "Jump on 1 box at a time."], "“Forwards, each box is 1 more: 53, 54, 55.”",
          [BU(5, 2), NTK(50, 55, [53, 54, 55], 50)]),
        S(["Build 83 with 8 rods and 3 cubes.", "Take 1 cube away each time: 82, 81, 80."], ["Draw the track 85 to 80.", "Jump back 1 box at a time."], "“Backwards, each box is 1 less: 82, 81, 80.”",
          [BU(8, 3), NTK(85, 80, [82, 81, 80], 85)]),
        S(["Build 66 with 6 rods and 6 cubes.", "Add 1 cube: 67. Add 1 more: 68.", "Check: 1 more is 69."], ["Draw the track 65 to 70.", "Jump on from 66: 67, 68."],
          "“1 more each time: 67, 68, then 69.”", [BU(6, 6), NTK(65, 70, [67, 68], 65)]),
        S(["Build 80 with 8 rods.", "Add 1 cube at a time: 81, 82, 83, 84, 85, 86."], ["Draw the track 80 to 86.", "Jump on 1 box at a time. Write the gaps."],
          "“Eighty-one is 8 tens and 1. Each box is 1 more.”", [BU(8), NTK(80, 86, [81, 82, 83, 85], 80)]),
        S(["Build 93 with 9 rods and 3 cubes.", "Take 1 cube away each time: 92, 91, 90."], ["Draw the track 95 to 90.", "Jump back 1 box at a time."], "“Backwards: 92, 91, then 9 tens: 90.”",
          [BU(9, 3), NTK(95, 90, [92, 91, 90], 95)]),
        S(["Put a counter on 57 on a hundred square.", "Put each number card on the square.", "Keep the cards after 57: 59, 60, 84, 100."],
          ["Draw a line from 50 to 100. Ring 57.", "Write each number on the line. Circle the ones to the right of 57."], "“Forwards from 57 we only say bigger numbers. 16 is sixteen, not sixty.”",
          [{"k": "hundred", "end": 100, "window": [41, 100], "shade": [57]}]),
        S(["Lay number cards 61 to 90 in rows of 10.", "Turn over the gap cards: 67, 70, 76, 79, 88."], ["Draw the rows of the square.", "Read along each row: 1 more each box. Fill the gaps."],
          "“Along a row each box is 1 more. Down a column each box is 10 more.”", [{"k": "hundred", "end": 100, "window": [61, 90], "hide": [67, 70, 76, 79, 88]}]),
        S(["Give cards 78 to 83 in a mixed pile.", "Find 78. Then find 1 more each time: 79, 80, 81, 82, 83."], ["Draw the track starting at 78.", "Write the cards in, 1 more each time."],
          "“In order means 1 more each time: 78, 79, 80, 81, 82, 83.”", [{"k": "numcards", "from": 78, "to": 83, "order": "shuffle"}, NTK(78, 83, [79, 80, 81, 82, 83], 78)]),
    ],
    "exit": [
        S(["Build 58 with 5 rods and 8 cubes.", "Add 1 cube: 59. Add 1 more: 10 cubes, swap for a rod: 60.", "Add cubes: 61, 62, 63."], ["Draw the track 57 to 63.", "Jump on 1 box at a time."],
          "“After 59 comes a new ten: 60.”", [BU(5, 8), NTK(57, 63, [59, 60, 61, 62, 63], 57)]),
        S(["Build 79 with 7 rods and 9 cubes.", "Add 1 cube: swap 10 cubes for a rod. 8 rods: 80."], ["Draw the track 77, 78, 79, ___.", "Jump on 1 box: 80."],
          "“1 more than 79 is 80, not 90. 90 is 10 more.”", [BU(7, 9), NTK(77, 80, [80], 77)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count 7 counters.", steps=["Touch each counter once.", "Say one number for each.", "Write the last number: 7."],
        point="The last number we say tells how many. 7 is 5 and 2 more on the ten frame.", ell="Frame: “There are 7 counters.”",
        tier2="Count the row of 5, then count on: 6, 7.", watch="Counting a counter twice. Response: “Touch each one once.”",
        tools=[{"k": "tenframe", "count": 7}],
        support=S(["Put 7 counters on a ten frame.", "Count the top row: 5. Count on: 6, 7."], ["Draw 7 dots on a ten frame.", "Tick each dot as you count."],
                  "“A full row is 5. 5 and 2 more is 7.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the square.", steps=["Look at each shape.", "Find 4 straight sides, all the same.", "Circle the square."],
        point="A square has 4 straight sides that are the same length and 4 corners.", ell="Frame: “This is a square. It has 4 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the triangle. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        support=S(["Hold a circle, a square and a triangle block.", "Run a finger around each. Count the sides."], ["Draw a square.", "Number its 4 sides."],
                  "“4 sides, all the same: a square.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we find the bigger number: 14 or 19.", steps=["Both have 1 ten.", "Compare the ones: 4 and 9.", "9 is more, so circle 19."],
        point="14 and 19 both have 1 ten, so the ones tell which is bigger.", ell="Frame: “19 is bigger than 14.”",
        tier2="Find 14 and 19 on a number track.", watch="Circling 14. Response: “Which comes later when we count?”",
        tools=[{"k": "compare", "a": 14, "b": 19}],
        support=S(["Build 14 and 19 with a ten rod and cubes.", "Line up the rods. Compare the cubes: 4 and 9."], ["Draw a track 10 to 20.", "Ring 14 and 19. 19 is further along."],
                  "“Same tens. 9 ones is more than 4 ones, so 19 is bigger.”", [{"k": "compare", "a": 14, "b": 19}, {"k": "numbertrack", "from": 10, "to": 20}])),
    _gd(intro="In this box we count in 10s.", steps=["Say 10, 20, 30.", "Say the next ten: 40.", "Write 40."],
        point="Counting in 10s, each number is 1 more ten: 3 tens, then 4 tens.", ell="Frame: “10, 20, 30, 40.”",
        tier2="Touch a tens rod for each count.", watch="Writing 31. Response: “We count tens, not ones.”",
        tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [{"at": 40, "show": "?"}], "answer": 40}],
        support=S(["Lay 4 tens rods in a row.", "Touch each rod: 10, 20, 30, 40."], ["Draw 4 long sticks.", "Write 10, 20, 30, 40 under them."],
                  "“Each rod is 1 ten. 4 tens is 40.”", [{"k": "bundles", "tens": 4, "ones": 0}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "cube", "towers": [14, 19, 14]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [14, 19, 14]}, {"k": "compare", "a": 14, "b": 19}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [{"at": 40, "show": "?"}], "answer": 40}, {"k": "hundred", "window": [1, 50]}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 43, "to": 46, "hide": [46], "marker": 43}, {"k": "numberline", "from": 43, "to": 46, "labels": "all", "marks": [{"at": 46, "show": "?", "answer": 46}]}, {"k": "numcards", "from": 43, "to": 46, "hide": [46]}],
        [{"k": "numbertrack", "from": 37, "to": 41, "hide": [39]}, {"k": "numberline", "from": 37, "to": 41, "labels": "all", "marks": [{"at": 39, "show": "?", "answer": 39}]}, {"k": "numcards", "from": 37, "to": 41, "hide": [39]}],
        [{"k": "bundles", "tens": 6, "ones": 0}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "window": [1, 100], "shade": [60]}],
    ],
    "ido": [
        [{"k": "numbertrack", "from": 48, "to": 54, "hide": [50, 51, 52, 53, 54], "marker": 48}, {"k": "numberline", "from": 48, "to": 54, "labels": "all", "marks": [{"at": 50, "show": "?", "answer": 50}, {"at": 51, "show": "?", "answer": 51}, {"at": 52, "show": "?", "answer": 52}, {"at": 53, "show": "?", "answer": 53}, {"at": 54, "show": "?", "answer": 54}]}, {"k": "numcards", "from": 48, "to": 54, "hide": [50, 51, 52, 53, 54]}],
        [{"k": "numbertrack", "from": 94, "to": 100, "hide": [96, 97, 98, 99, 100], "marker": 94}, {"k": "numberline", "from": 94, "to": 100, "labels": "all", "marks": [{"at": 96, "show": "?", "answer": 96}, {"at": 97, "show": "?", "answer": 97}, {"at": 98, "show": "?", "answer": 98}, {"at": 99, "show": "?", "answer": 99}, {"at": 100, "show": "?", "answer": 100}]}, {"k": "numcards", "from": 94, "to": 100, "hide": [96, 97, 98, 99, 100]}],
        [{"k": "numbertrack", "from": 68, "to": 74, "hide": [68, 69, 72, 73, 74]}, {"k": "numberline", "from": 68, "to": 74, "labels": "all", "marks": [{"at": 68, "show": "?", "answer": 68}, {"at": 69, "show": "?", "answer": 69}, {"at": 72, "show": "?", "answer": 72}, {"at": 73, "show": "?", "answer": 73}, {"at": 74, "show": "?", "answer": 74}]}, {"k": "numcards", "from": 68, "to": 74, "hide": [68, 69, 72, 73, 74]}],
    ],
    "wedo": [
        [{"k": "hundred", "end": 100, "shade": [71]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [71]}, {"k": "bundles", "tens": 7, "ones": 1}],
        [{"k": "numbertrack", "from": 67, "to": 70, "hide": [70], "marker": 67}, {"k": "numberline", "from": 67, "to": 70, "labels": "all", "marks": [{"at": 70, "show": "?", "answer": 70}]}, {"k": "numcards", "from": 67, "to": 70, "hide": [70]}],
        [{"k": "numbertrack", "from": 87, "to": 92, "hide": [90], "marker": 87}, {"k": "numberline", "from": 87, "to": 92, "labels": "all", "marks": [{"at": 90, "show": "?", "answer": 90}]}, {"k": "numcards", "from": 87, "to": 92, "hide": [90]}],
        [{"k": "numbertrack", "from": 70, "to": 75, "hide": [70, 71, 72], "marker": 75}, {"k": "numberline", "from": 70, "to": 75, "labels": "all", "marks": [{"at": 70, "show": "?", "answer": 70}, {"at": 71, "show": "?", "answer": 71}, {"at": 72, "show": "?", "answer": 72}]}, {"k": "numcards", "from": 70, "to": 75, "hide": [70, 71, 72]}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 50, "to": 55, "hide": [53, 54, 55], "marker": 50}, {"k": "numberline", "from": 50, "to": 55, "labels": "all", "marks": [{"at": 53, "show": "?", "answer": 53}, {"at": 54, "show": "?", "answer": 54}, {"at": 55, "show": "?", "answer": 55}]}, {"k": "numcards", "from": 50, "to": 55, "hide": [53, 54, 55]}],
        [{"k": "numbertrack", "from": 80, "to": 85, "hide": [80, 81, 82], "marker": 85}, {"k": "numberline", "from": 80, "to": 85, "labels": "all", "marks": [{"at": 80, "show": "?", "answer": 80}, {"at": 81, "show": "?", "answer": 81}, {"at": 82, "show": "?", "answer": 82}]}, {"k": "numcards", "from": 80, "to": 85, "hide": [80, 81, 82]}],
        [{"k": "numbertrack", "from": 65, "to": 70, "hide": [67, 68], "marker": 65}, {"k": "numberline", "from": 65, "to": 70, "labels": "all", "marks": [{"at": 67, "show": "?", "answer": 67}, {"at": 68, "show": "?", "answer": 68}]}, {"k": "numcards", "from": 65, "to": 70, "hide": [67, 68]}],
        [{"k": "numbertrack", "from": 80, "to": 86, "hide": [81, 82, 83, 85], "marker": 80}, {"k": "numberline", "from": 80, "to": 86, "labels": "all", "marks": [{"at": 81, "show": "?", "answer": 81}, {"at": 82, "show": "?", "answer": 82}, {"at": 83, "show": "?", "answer": 83}, {"at": 85, "show": "?", "answer": 85}]}, {"k": "numcards", "from": 80, "to": 86, "hide": [81, 82, 83, 85]}],
        [{"k": "numbertrack", "from": 90, "to": 95, "hide": [90, 91, 92], "marker": 95}, {"k": "numberline", "from": 90, "to": 95, "labels": "all", "marks": [{"at": 90, "show": "?", "answer": 90}, {"at": 91, "show": "?", "answer": 91}, {"at": 92, "show": "?", "answer": 92}]}, {"k": "numcards", "from": 90, "to": 95, "hide": [90, 91, 92]}],
        [{"k": "hundred", "end": 100, "shade": [57]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [57]}, {"k": "bundles", "tens": 5, "ones": 7}],
        [{"k": "hundred", "end": 100, "window": [61, 90], "hide": [67, 70, 76, 79, 88]}, {"k": "numberline", "from": 61, "to": 90, "labels": "all"}],
        [{"k": "numbertrack", "from": 78, "to": 83, "hide": [79, 80, 81, 82, 83], "marker": 78}, {"k": "numberline", "from": 78, "to": 83, "labels": "all", "marks": [{"at": 79, "show": "?", "answer": 79}, {"at": 80, "show": "?", "answer": 80}, {"at": 81, "show": "?", "answer": 81}, {"at": 82, "show": "?", "answer": 82}, {"at": 83, "show": "?", "answer": 83}]}, {"k": "numcards", "from": 78, "to": 83, "hide": [79, 80, 81, 82, 83]}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 57, "to": 63, "hide": [59, 60, 61, 62, 63], "marker": 57}, {"k": "numberline", "from": 57, "to": 63, "labels": "all", "marks": [{"at": 59, "show": "?", "answer": 59}, {"at": 60, "show": "?", "answer": 60}, {"at": 61, "show": "?", "answer": 61}, {"at": 62, "show": "?", "answer": 62}, {"at": 63, "show": "?", "answer": 63}]}, {"k": "numcards", "from": 57, "to": 63, "hide": [59, 60, 61, 62, 63]}],
        [{"k": "numbertrack", "from": 77, "to": 80, "hide": [80], "marker": 77}, {"k": "numberline", "from": 77, "to": 80, "labels": "all", "marks": [{"at": 80, "show": "?", "answer": 80}]}, {"k": "numcards", "from": 77, "to": 80, "hide": [80]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "dotcards", "n": 7, "layout": "frame"}),
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}),
        ({"k": "bundles", "tens": 1, "ones": 4}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 14}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [{"at": 40, "show": "?"}], "answer": 40}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 4, "ones": 3}, {"k": "numbertrack", "from": 43, "to": 45}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "numbertrack", "from": 40, "to": 41}),
        ({"k": "bundles", "tens": 6, "ones": 0}, {"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 4, "ones": 9}, {"k": "numbertrack", "from": 48, "to": 54}),
        ({"k": "bundles", "tens": 9, "ones": 5}, {"k": "numbertrack", "from": 94, "to": 100}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numbertrack", "from": 68, "to": 74}),
    ],
    "wedo": [
        ({"k": "hundred", "end": 100, "shade": [71]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [71]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numbertrack", "from": 67, "to": 70, "hide": [70], "marker": 67}),
        ({"k": "bundles", "tens": 8, "ones": 9}, {"k": "numbertrack", "from": 87, "to": 92}),
        ({"k": "bundles", "tens": 7, "ones": 5}, {"k": "numbertrack", "from": 75, "to": 70}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 5, "ones": 2}, {"k": "numbertrack", "from": 50, "to": 55}),
        ({"k": "bundles", "tens": 8, "ones": 3}, {"k": "numbertrack", "from": 85, "to": 80}),
        ({"k": "bundles", "tens": 6, "ones": 6}, {"k": "numbertrack", "from": 65, "to": 70}),
        ({"k": "bundles", "tens": 8, "ones": 0}, {"k": "numbertrack", "from": 80, "to": 86}),
        ({"k": "bundles", "tens": 9, "ones": 3}, {"k": "numbertrack", "from": 95, "to": 90}),
        ({"k": "hundred", "end": 100, "shade": [57]}, {"k": "numberline", "from": 0, "to": 100, "labels": "all", "step": 10, "marks": [57]}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "hundred", "end": 100, "window": [61, 90], "hide": [67, 70, 76, 79, 88]}),
        ({"k": "numcards", "from": 78, "to": 83, "hide": [79, 80, 81, 82, 83]}, {"k": "numbertrack", "from": 78, "to": 83, "hide": [79, 80, 81, 82, 83], "marker": 78}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 5, "ones": 8}, {"k": "numbertrack", "from": 57, "to": 63}),
        ({"k": "bundles", "tens": 7, "ones": 9}, {"k": "numbertrack", "from": 77, "to": 79}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 19], answer=19, correct_when='Points to or taps 19: 19', tool={'k': 'cube', 'towers': [14, 19, 14]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 40, 50], answer=40, correct_when='Shows the 40 card: 40', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'marks': [{'at': 40, 'show': '?'}], 'answer': 40}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[45, 46, 47], answer=46, correct_when='Shows the 46 card: 46', tool={'k': 'numbertrack', 'from': 43, 'to': 46, 'hide': [46], 'marker': 43}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[38, 39, 40], answer=39, correct_when='Points to or taps 39: 39', tool={'k': 'numbertrack', 'from': 37, 'to': 41, 'hide': [39]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 60], answer=60, correct_when='Points to or taps 60: 60', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the sentence.', frame='The number after 49 is ___.', correct_when='Says it (or points while the adult says it): 50, 51, 52, 53, 54. The number after 49 is 50.', tool={'k': 'numbertrack', 'from': 48, 'to': 54, 'hide': [50, 51, 52, 53, 54], 'marker': 48}),
        dict(mode='say', prompt='Say the sentence.', frame='The number after 99 is ___.', correct_when='Says it (or points while the adult says it): 96, 97, 98, 99, 100. The number after 99 is 100.', tool={'k': 'numbertrack', 'from': 94, 'to': 100, 'hide': [96, 97, 98, 99, 100], 'marker': 94}),
        dict(mode='say', prompt='Say the sentence.', frame='The number before 70 is ___.', correct_when='Says it (or points while the adult says it): 68, 69, 70, 71, 72, 73, 74. The number before 70 is 69.', tool={'k': 'numbertrack', 'from': 68, 'to': 74, 'hide': [68, 69, 72, 73, 74]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the numbers Aisha says.', choices=[58, 99, 17, 80, 70, 85, 76, 64], answers=[99, 80, 85, 76], correct_when='Points to 99, 80, 85, 76', tool={'k': 'hundred', 'end': 100, 'shade': [71]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[69, 70, 71], answer=70, correct_when='Shows the 70 card: 70, seventy', tool={'k': 'numbertrack', 'from': 67, 'to': 70, 'hide': [70], 'marker': 67}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[89, 90, 91], answer=90, correct_when='Shows the 90 card: 90', tool={'k': 'numbertrack', 'from': 87, 'to': 92, 'hide': [90], 'marker': 87}),
        dict(mode='say', prompt='Count out loud.', frame='72, 71, ___', correct_when='Says it (or points while the adult says it): 72, 71, 70', tool={'k': 'numbertrack', 'from': 70, 'to': 75, 'hide': [70, 71, 72], 'marker': 75}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='53, 54, ___', correct_when='Says it (or points while the adult says it): 53, 54, 55', tool={'k': 'numbertrack', 'from': 50, 'to': 55, 'hide': [53, 54, 55], 'marker': 50}),
        dict(mode='say', prompt='Say the numbers.', frame='82, 81, ___', correct_when='Says it (or points while the adult says it): 82, 81, 80', tool={'k': 'numbertrack', 'from': 80, 'to': 85, 'hide': [80, 81, 82], 'marker': 85}),
        dict(mode='say', prompt='Say the numbers.', frame='67, ___', correct_when='Says it (or points while the adult says it): 67, 68', tool={'k': 'numbertrack', 'from': 65, 'to': 70, 'hide': [67, 68], 'marker': 65}),
        dict(mode='say', prompt='Say the numbers.', frame='81, 82, 83, ___', correct_when='Says it (or points while the adult says it): 81, 82, 83, 85', tool={'k': 'numbertrack', 'from': 80, 'to': 86, 'hide': [81, 82, 83, 85], 'marker': 80}),
        dict(mode='say', prompt='Say the answer.', frame='92, 91, ___', correct_when='Says it (or points while the adult says it): 92, 91, 90', tool={'k': 'numbertrack', 'from': 90, 'to': 95, 'hide': [90, 91, 92], 'marker': 95}),
        dict(mode='tap', card='number', prompt='Point to the numbers Asma says.', choices=[50, 59, 16, 84, 48, 60, 56, 100], answers=[59, 84, 60, 100], correct_when='Points to 59, 84, 60, 100', tool={'k': 'hundred', 'end': 100, 'shade': [57]}),
        dict(mode='say', prompt='Say the answer.', frame='67, 70 · 76, 79 · ___', correct_when='Says it (or points while the adult says it): 67, 70 · 76, 79 · 88', tool={'k': 'hundred', 'end': 100, 'window': [61, 90], 'hide': [67, 70, 76, 79, 88]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 78, 79, 80, 81, 82, 83', tool={'k': 'numbertrack', 'from': 78, 'to': 83, 'hide': [79, 80, 81, 82, 83], 'marker': 78}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='59, 60, 61, 62, ___', correct_when='Says it (or points while the adult says it): 59, 60, 61, 62, 63', tool={'k': 'numbertrack', 'from': 57, 'to': 63, 'hide': [59, 60, 61, 62, 63], 'marker': 57}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Noor right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. After 79 comes 80.', tool={'k': 'numbertrack', 'from': 77, 'to': 80, 'hide': [80], 'marker': 77}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
import re as _re  # noqa: E402
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402


def trk_done(vals, done, **kw):
    """a number track where the numbers in `done` are already written in (blue, bold): the partly worked steps."""
    out = trk(vals, write=True, **kw)
    for v in done:
        out = _re.sub(rf'text-anchor="middle">{v}</text>', f'text-anchor="middle" fill="#1f5fbf" font-weight="700">{v}</text>', out, count=1)
    return out


# decision 7: a partly worked We Do 1 (the I Do 1 type): across the ten, 60 and 61 are already written; students write 62, 63, 64
add_problem(L, "wedo", dict(prompt="Complete the number track. 60 and 61 are done.", svg=trk_done([58, 59, 60, 61, None, None, None], (60, 61), **T),
                            a="62, 63, 64. The number after 59 is 60.",
                            notes="Partly worked: the new ten is done (60 and 61 in blue). Students write the last 3 numbers: 62, 63, 64."),
            dict(intro="In this problem we finish the last step.", point="60 and 61 are written. Each box is 1 more: 62, 63, 64.",
                 steps=["Read 58, 59.", "Read the blue numbers: 60, 61. The number after 59 is 60.", "Count forwards: 62, 63, 64.", "Students write 62, 63, 64."],
                 say="“60 and 61 are done. Touch 61. What comes next? Keep going.”", student="“The number after 59 is 60. 62, 63, 64.”",
                 ell="Frame: “The number after ___ is ___.”", tier2="Move a counter along the hundred square, 1 box at a time.",
                 watch="Writing 72 or 70 (thinks the tens change again). Response: “61, then sixty-two. Say it with me.”",
                 stuck="Reteach the prerequisite: count forwards to 50 on a number track: 43, 44, 45, 46. Finger on each box.",
                 tools=[{"k": "numbertrack", "from": 58, "to": 64, "hide": [62, 63, 64], "marker": 58}, {"k": "hundred", "end": 100, "window": [51, 70], "hide": [62, 63, 64]}]),
            dict(concrete=["Build 61 with 6 rods and 1 cube.", "Add 1 cube each time: 62, 63, 64."], visual=["Draw the track 58 to 64.", "Jump 1 box at a time from 61."],
                 say="“Each box is 1 more. After 61 comes 62.”", tools=[BU(6, 1), NTK(58, 64, [62, 63, 64], 58)]),
            best=[{"k": "numbertrack", "from": 58, "to": 64, "hide": [62, 63, 64], "marker": 58}, {"k": "hundred", "end": 100, "window": [51, 70], "hide": [62, 63, 64]}, {"k": "numcards", "from": 58, "to": 64, "hide": [62, 63, 64]}],
            tools=({"k": "bundles", "tens": 6, "ones": 1}, {"k": "numbertrack", "from": 58, "to": 64}),
            nopencil=dict(mode='say', prompt='Count out loud.', frame='61, ___, ___, ___', correct_when='Says it (or points while the adult says it): 62, 63, 64',
                          tool={'k': 'numbertrack', 'from': 58, 'to': 64, 'hide': [62, 63, 64], 'marker': 58}),
            at=0)
move(L, "wedo", 2, 1)     # keep the teen/ty item (seventeen or seventy) on the sheet: it follows the partly worked one
# decision 7: the first 3 You Do are already ★ number tracks (forwards from 50, backwards from 85, fill the gaps): the I Do type
_F = "Reteach the prerequisite: count forwards to 50 on a number track. Finger on each box, say each number."
_B = "Reteach the prerequisite: count backwards from 45 on a number track: 45, 44, 43. Point down as you go."
_T = "Reteach the prerequisite: cross a ten: 39, 40. Build 39 with rods and cubes, add 1 cube, swap 10 cubes for a rod."
_Y = "Reteach the prerequisite: teen and ty. Say six-TEEN (1 rod, 6 cubes) and six-TY (6 rods)."
fill_teacher(L, {
    "prereq": [(None, _F), (None, None), (None, _Y)],
    "ido": [(None, _T), (None, _T), (None, _B)],
    "wedo": [(None, None), (None, _Y), (None, _F), (None, _T), (None, _B)],
    "youdo": [(None, _F), (None, _B), (None, _F), (None, _T), (None, _B), (None, _Y), (None, _F), (None, _T)],
    "exit": [("“Read it yourself. Say each number as you write it.”", _T), ("“Read it yourself. What comes after 79?”", _T)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ number-track problems
