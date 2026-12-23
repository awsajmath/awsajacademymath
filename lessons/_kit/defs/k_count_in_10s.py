"""Kindergarten · Count in 10s.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 2 teaching slides, worksheet, TA pre-teach,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a bead string in tens,
full ten frames, trays of 10, rows of 10 bread rolls, bags of 10 and big 10s number tracks."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._k_w09 import tfn, trk, trays, beads, hwin, fr, frs, TF
from defs._g1_w10 import rows10, packs10

GRP = "There are {B} groups of 10. There are {B} in all."
STEM = "There are {S} groups of 10. There are {S} in all."

L = dict(
    id="K_Count_in_10s", warm_h=30, check_h=46,
    tools=["tenframe", "counters", "hundred", "rod"],
    grade="Kindergarten",
    title="Count in 10s",
    ican="I can count in 10s to 50 and back.",
    ccss="K.CC.A.1, 2.NBT.A.2",
    wrm="WRM Year 1 · Summer Block 1 · Step 2",
    warm_domains=["More/less", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'<b>1 more</b> than 8 is<p class="big">{SBOX}</p>', a="9", slide="1 more than 8 is ___"),
             high=dict(q=f'<b>1 less</b> than 16 is<p class="big">{SBOX}</p>', a="15", slide="1 less than 16 is ___")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([12, 21])}', a="21", slide="Which is bigger: 12 or 21?"),
             high=dict(q=f'Circle the <b>smallest</b> number.{choices([30, 13, 31])}', a="13", slide="Which is smallest: 30, 13 or 31?")),
        dict(low=dict(q=f'Circle the <b>circle</b>.<div class="vis">{svg.shapes_row()}</div>', a="the circle", slide="Circle the circle."),
             high=dict(q=f'Circle the <b>rectangle</b>.<div class="vis">{wshapes("square", "circle", "rect")}</div>', a="the long rectangle (3rd shape)", slide="Circle the rectangle.")),
        dict(low=dict(q=f'Circle the <b>taller</b> tower.<div class="vis">{wtowers(2, 5)}</div>', a="the 2nd tower", slide="Circle the taller tower."),
             high=dict(q=f'Circle the <b>shortest</b> tower.<div class="vis">{wtowers(4, 5, 2)}</div>', a="the 3rd tower", slide="Circle the shortest tower.")),
    ],
    prereq=[
        dict(q=f'How many?<div class="vis">{tfn(10, cell=30)}</div><p class="big">{SBOX}</p>', a="10", slide="A full ten frame. How many?"),
        dict(q=f'Circle <b>fifty</b>.{choices([15, 50])}', a="50", slide="Which number is fifty: 15 or 50?"),
        dict(q=f'Count in 10s.<div class="vis">{trk([10, 20, 30, None], cell=50, h=48, fs=24)}</div>', a="40", slide="10, 20, 30, ___"),
    ],
    intro=dict(
        vocab=[("ten frame", "holds 10"), ("groups of 10", "10 in each group"), ("in all", "the whole amount")],
        svg=tfn(30, cell=40, per=3),
        rule="Each full ten frame is 10. Count in 10s: 10, 20, 30. 3 groups of 10 are equal to 30.",
        stem="There are ___ groups of 10. There are ___ in all.",
    ),
    ido=[
        dict(prompt="Use the bead string. Count in 10s.", svg=beads(5, s=22, per=2), work=fr("10, 20, {B}, {B}, {B}"), a="10, 20, 30, 40, 50",
             notes="DO: Touch each color block. SAY: 'Each color is 10 beads. I count the tens: 10, 20, 30, 40, 50.' Do not count the beads in 1s."),
        dict(prompt="How many counters?", svg=tfn(40, cell=30, per=2), work=frs("I have {B} full ten frames.", "I have {B} in total."), a="4 full ten frames. 40 in total.",
             notes="DO: Touch each full frame. SAY: '10, 20, 30, 40. I have 4 full ten frames. I have 40 in total.' ASK: 'Is it 4 or 40?' (4 frames, 40 counters)."),
        dict(prompt="How many bread rolls?", svg=rows10(3, s=30), work=fr(GRP), a="3 groups of 10. 30 in all.",
             notes="DO: Point to each row. SAY: 'Each row has 10. 10, 20, 30. There are 3 groups of 10. There are 30 in all.'"),
    ],
    wedo=[
        dict(prompt="Complete the number track.", svg=trk([0, 10, None, None, 40, 50], cell=64, h=58, fs=28), a="20, 30",
             notes="Choral: '0, 10, 20 ...' Partners: A points to each box, B says the ten. ASK: 'Each step is 1 more ten.'"),
        dict(prompt="Count back in 10s.", svg=trk([40, 30, None, None, 0], cell=64, h=58, fs=28), a="20, 10",
             notes="ASK: 'Forwards or backwards?' (back). Take 1 ten away each time: 40, 30, 20, 10, 0. Zero is the end."),
        dict(prompt="Ebtisam counts back in 10s from 50. Which numbers will Ebtisam say? Circle them.", work=choices([12, 40, 30, 28, 20, 45, 10, 0]),
             a="40, 30, 20, 10, 0",
             notes="SAY together: '50, 40, 30, 20, 10, 0.' Tick each one you say. ASK: 'Did we say 45? No. Counting in 10s, the ones digit stays 0.'"),
        dict(prompt="Khadija counts in 10s from 10. Which numbers does Khadija say?", svg=hwin(1, rows=5, cols=10, shade=(10, 20, 30, 40, 50), cell=40, fs=18),
             work=fr("10, 20, {S}, {S}, {S}"), a="10, 20, 30, 40, 50",
             notes="Point down the yellow column. SAY: 'Each step down is 10 more.' ASK: 'What stays the same?' (the 0 at the end)."),
    ],
    youdo=[
        dict(stars=1, prompt="How many muffins?", svg=trays(3, "muffin", s=30, per=2), work=fr("There are {B} trays of 10.") + fr("There are {B} muffins."), a="3 trays. 30 muffins."),
        dict(stars=1, prompt="How many apples?", svg=trays(2, "apple", s=30), work=fr(GRP), a="2 groups of 10. 20 in all."),
        dict(stars=1, prompt="How many counters?", svg=tfn(20, cell=30, per=2), work=frs("I have {B} full ten frames.", "I have {B} in total."), a="2 frames. 20 in total."),
        dict(stars=2, prompt="Complete the number track.", svg=trk([10, 20, None, None, None], cell=66, h=58, fs=28), a="30, 40, 50"),
        dict(stars=2, prompt="Count back in 10s. Complete the track.", svg=trk([None, 40, None, 20, None, 0], cell=66, h=58, fs=28), a="50, 30, 10"),
        dict(stars=2, prompt="How many?", svg=tfn(50, cell=24, per=3), work=fr("5 groups of 10 are equal to {B}."), a="50"),
        dict(stars=3, prompt="Tariq has these bags of balloons. Tariq needs 40 balloons. Does Tariq have enough?", svg=packs10(5, s=44),
             work=yes_no() + fr("Tariq has {B} balloons."), a="Yes. 10, 20, 30, 40, 50. Tariq has 50."),
        dict(stars=3, prompt="Dawood says: “There are 3 full ten frames, so there are 3 counters.” Is Dawood right?", svg=tfn(30, cell=26, per=2),
             work=yes_no() + fr("There are {B} counters."), a="No. Each frame is 10: 30 counters."),
    ],
    exit=[
        dict(wide=True, prompt="Fill the track. Count back in 10s.", svg=trk([50, 40, None, None, 10], cell=70, h=60, fs=30), a="30, 20"),
        dict(wide=True, prompt="Saad starts at 6 and counts in 10s. Will Saad say 26?", svg=trk([6, 16, None, None, None], cell=70, h=60, fs=30),
             work=yes_no(), a="Yes. 6, 16, 26, 36, 46: the ones digit stays 6."),
    ],
)

# ---------- Guide D (Y1 Sum B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 2 · Count in 10s"
L["guide_url"] = "https://drive.google.com/file/d/1Ma62qQccr5sZwUjOFDzx5bS0uIvIkWf_/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 10s adds one full ten each time: “There are ___ groups of 10. There are ___ in all.”</p>
<div class="dnm"><b>Do not miss:</b> one full ten frame (or group) is 10. Each step on the track is a whole ten, forwards or back. Count the tens, not the frames: 4 frames is 40, not 4.</div>
<h4>Key model</h4><p>Full ten frames and groups of 10, then a 0 to 50 tens track.</p>
<h4>Avoid</h4><p>The × sign (later). Counting the objects in 1s.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: 1 more and 1 less, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A full ten frame is 10.</li><li>“ty” and “teen”: fifty is 50.</li><li>Say 10, 20, 30, 40.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say 10, 20, 30, 40, 50 unaided, stop. Run the instructional assistant pre-teach: fill 5 ten frames from bags of 10 counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten frame</b> = holds 10</li><li><b>groups of 10</b> = 10 in each group</li><li><b>in all</b> = the whole amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 10 are there? What number is this?”</li><li>“When you count in 10s, what comes after ___? Before ___?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Chant 10 to 50 and back: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fill a ten frame: one full frame is 10.</li><li>Add frames or groups one at a time: 10, 20, 30.</li><li>Say “___ groups of 10 are equal to ___.”</li><li>Move to the track, then count back.</li></ol>
<h4>Watch for</h4><ul><li><b>Says 4, not 40:</b> “Each frame is 10. 10, 20, 30, 40.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to each box or frame, B says the ten. Swap and count back.</p>
<h4>Watch for</h4><ul><li><b>Picks 45 or 28 for Ebtisam:</b> “Counting in 10s, the ones digit stays the same.”</li><li><b>13 for 30:</b> stretch the ending: “thir-TY.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and a tens track on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: full frames and groups, then the tracks. Leave Tariq's balloons and Dawood until counting to 50 is fluent.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50, 40, 30, 20, 10. Shows: counts back in 10s.</li><li>Saad: 6, 16, 26, 36, 46. Yes, Saad says 26. Shows: sees the pattern, not just reciting.</li></ul>
<h4>Show call</h4><p>“4 groups of 10 is equal to 40. True or false?” (True: 10, 20, 30, 40.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ groups of 10. There are ___ in all.” “I have ___ full ten frames. I have ___ in total.”</p><h4>Support</h4><p>Ten frames, bags of 10 counters and a 0 to 50 track on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: step one place on the number track for 1 more or 1 less; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="A full ten frame is 10.", say="“Is it full? How many?”", ell="Teach “full”: hands show a full box. Frame: “It is full. It is 10.”",
        tier2="Touch each counter once.", watch="Counting a counter twice. Response: “Touch each one and slide your finger.”"),
    _gd(point="“ty” is not “teen”: fifty is 50.", say="“Fif-TEEN. Fif-TY. Which is 50?”", ell="Say both, stretching the ending; students echo.",
        tier2="Show 5 full ten frames for 50, and 1 full frame and 5 more for 15.", watch="Circling 15. Response: “Fifty ends in TY: 5 tens.”"),
    _gd(point="Count in 10s to 50.", say="“10, 20, 30, what comes next?”", ell="Stretch the ending: “for-TY.”", tier2="Put a full ten frame on each box as you count.",
        watch="Saying 31 (counting on 1). Response: “1 more ten: 40.”", stuck="Gate: if 10 to 50 is not fluent, run the instructional assistant pre-teach first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each full frame or group is 10; count the groups in 10s.", ell="Pre-teach 3 words: ten frame, groups of 10, in all. Sweep both hands round all the frames for “in all”.",
                       student="“There are ___ groups of 10. There are ___ in all.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill real ten frames from bags of 10, touch each frame as you say the ten.")
for p, g in zip(L["ido"], [
    _gd(point="A bead string shows tens in color blocks.", say="“Each color is 10 beads.”", student="“10, 20, 30, 40, 50.”",
        ell="Touch each block as students chant.", tier2="Students use a real bead string or 5 tens rods.",
        watch="Counting every bead. Response: “Count the color blocks. Each one is 10.”"),
    _gd(point="4 full ten frames is 40, not 4.", say="“I have 4 full ten frames. I have 40 in total.”", student="“I have 4 full ten frames. I have 40 in total.”",
        ell="Point and say “frames” for 4, “counters” for 40.", tier2="Forced choice: “Is it 4 or 40?”",
        watch="Writing 4 in both boxes. Response: “4 frames. Each is 10. 10, 20, 30, 40.”"),
    _gd(point="Groups of 10 in real objects.", say="“Each row has 10.”", student="“There are 3 groups of 10. There are 30 in all.”",
        ell="Teach “row”: run your finger along it.", tier2="Cover all but the first row, then show one row at a time.",
        watch="Counting rolls in 1s. Response: “Each row is 10. Count the rows in 10s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="A tens track: each step is 1 more ten.", say="“0, 10, what comes next?”", student="“After 10 comes 20.”",
        ell="Choral first, then partners.", tier2="Put a full ten frame on each box.", watch="Writing 11 and 12. Response: “We count in 10s, not 1s.”"),
    _gd(point="Count back in 10s: take 1 ten away.", say="“Forwards or backwards?”", student="“40, 30, 20, 10, 0.”",
        ell="Point down or left for “backwards”.", tier2="Take away 1 full frame each time.", watch="Writing 29 (back 1). Response: “Take away a whole ten.”"),
    _gd(point="Counting in 10s from 50, the ones digit stays 0.", say="“Did we say 45?”", student="“Ebtisam says 40, 30, 20, 10, 0.”",
        ell="Teach “circle” with a finger loop.", tier2="Say the count first, then look for each number.", watch="Circling 45 or 28. Response: “Say the count. Did you say it?”"),
    _gd(point="On the grid, 10 more is 1 step down.", say="“What stays the same?”", student="“Each number ends in 0.”",
        ell="Teach “column”: run your finger down.", tier2="Cover the grid except the yellow column.", watch="Moving right (11, 12). Response: “Go down, not across.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Trays of 10: count the trays in 10s.", ell="Frame: “There are 3 trays of 10.”", tier2="Touch each tray as you say the ten.",
        steps=["Each tray has 10.", "Count the trays: 3.", "Count in 10s: 10, 20, 30."], tell="“Do not count every muffin. Each tray is 10.”",
        watch="Writing 3 for muffins. Response: “3 trays. How many muffins?”"),
    _gd(point="Groups of 10 apples.", ell="Point to each tray: “group.”", tier2="Count one tray in 1s to check it is 10, then count in 10s.",
        steps=["Count the groups: 2.", "Count in 10s: 10, 20.", "Write 2 and 20."], tell="“Groups first, then in all.”",
        watch="Writing 2 in both boxes. Response: “2 groups. How many apples in all?”"),
    _gd(point="Full frames: count in 10s.", ell="Frame: “I have 2 full ten frames. I have 20 in total.”", tier2="Forced choice: “2 or 20?”",
        steps=["Count the frames: 2.", "Touch each: 10, 20."], tell="“Look: are all the frames full?”", watch="Writing 2 in total. Response: “Each frame is 10.”"),
    _gd(point="★★ Tens track forwards.", ell="Say the count aloud before writing.", tier2="Give a tens track with ten frames to copy.",
        steps=["Read 10, 20.", "Say the next ten: 30.", "Keep going: 40, 50."], tell="“Each box is 1 more ten. The last digit is 0.”",
        watch="Writing 21, 22. Response: “Count in 10s, not 1s.”"),
    _gd(point="★★ Tens track backwards, to 0.", ell="Point left: “backwards.”", tier2="Take away 1 full frame each time.",
        steps=["Read 40, then 20: the numbers get smaller.", "Before 40: 50.", "Between 40 and 20: 30.", "After 20: 10, then 0."],
        tell="“Each box is 1 ten less. The track ends at 0.”", watch="Writing 30 in the first box. Response: “What comes just before 40 when we count back? 50.”"),
    _gd(point="★★ 5 groups of 10 are equal to 50.", ell="Read the stem chorally: “5 groups of 10 are equal to ___.”", tier2="Count each frame with a finger.",
        steps=["Count the frames: 5.", "Count in 10s: 10, 20, 30, 40, 50.", "Write 50."], tell="“Each full frame is 10.”",
        watch="Writing 5. Response: “5 groups. How many counters?”"),
    _gd(point="★★★ Count in 10s to answer a question.", ell="Teach “enough”: “as many as you need, or more.”", tier2="Use 5 real bags of 10.",
        steps=["Count the bags in 10s: 10, 20, 30, 40, 50.", "Tariq has 50.", "50 is more than 40, so yes."], tell="“Count first, then compare with 40.”",
        watch="Saying no (5 bags is less than 40). Response: “Each bag is 10. Count in 10s.”", reveals="Uses counting in 10s to compare. Skip if overloaded."),
    _gd(point="★★★ Spot the mistake: frames are tens.", ell="Thumbs up for right, thumbs down for wrong. Frame: “Dawood is wrong. There are 30.”",
        tier2="Count one frame in 1s to show it is 10.", steps=["Count the frames: 3.", "Each frame is 10.", "10, 20, 30.", "Circle No, write 30."],
        tell="“Dawood counted the frames, not the counters.”", watch="Agreeing with Dawood. Response: “How many counters in one frame?”", reveals="Unitizes a ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count back in 10s on a track.", reveals="30, 20. Students who write 49, 48 need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; allow ten frames.", watch="Writing 39 and 38. Note it; do not correct during the exit ticket."),
    _gd(point="Counting in 10s, the ones digit stays the same.", reveals="Yes: 6, 16, 26. Sees the pattern, not just reciting.",
        ell="Read aloud. Teach “will Saad say” as “does Saad say”.", tier2="Read aloud; let them fill the track first.",
        watch="Saying no because 26 is not a ten. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): yb22 upgrade (warm4, intros, tools, test formats) ----------
from defs._yb22 import add_intros, add_tools, big_boxes, warm_text, warm_guide
from defs._w07_k import objs, two_groups

L["student_intro"] = "In this lesson we will count in 10s to 50 and back."
L["warm4"] = [
    dict(q=f'How many stars?<div class="vis">{objs("star", 7, per=4, s=40)}</div><p class="big">{SBOX}</p>', a="7", slide="How many stars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the <b>circle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the circle (3rd shape)", slide="Circle the circle.", strand="Shape", when="last term", calc=False),
    dict(q=f'What comes next?<div class="vis">{trk([36, 37, 38, None], cell=50, h=48, fs=24)}</div>', a="39", slide="36, 37, 38, ___", strand="Count to 50", when="last week", calc=False),
    dict(q=f'Circle the group with <b>more</b>.<div class="vis">{two_groups("apple", 6, 9, s=30)}</div>', a="the 2nd group (9 apples)", slide="Which group has more apples?", strand="Compare", when="last month", calc=False),
]
warm_text(L, "count objects (fluency), shape (last term), count to 50 (last week), compare groups (last month)")
L["warm_guide"] = warm_guide("Touch and count each star once; trace each shape with a finger; count on from 36 on the hundred square; count both groups.")
# test format (K.CC.A.1): 3-option choice "What comes next when we count in 10s?"
L["youdo"][5] = dict(stars=2, prompt="Count in 10s. What comes next? Circle.", svg=trk([20, 30, 40, None], cell=66, h=58, fs=28),
                     work=choices([41, 50, 60]), a="50",
                     guide=_gd(point="★★ Each step in 10s adds one whole ten: 40, then 50.",
                               steps=["Say the track: 20, 30, 40.", "One more ten.", "Circle 50."],
                               tell="“Counting in 10s, the last digit stays 0.”",
                               ell="Read the 3 choices aloud. Frame: “After 40 comes ___.”",
                               tier2="Add a full ten frame for each number on the track; count the frames in 10s.",
                               watch="Circling 41 (counted on 1). Response: “Are we counting in 1s or in 10s? Add a whole ten.”"))
add_intros(L,
    prereq=["In this problem we count a full ten frame.", "In this problem we find fifty.", "In this problem we count in 10s."],
    ido=["In this problem we count the bead string in 10s.", "In this problem we count full ten frames.", "In this problem we count rows of 10."],
    wedo=["In this problem we count in 10s on a track.", "In this problem we count back in 10s.",
          "In this problem we circle the numbers Ebtisam says.", "In this problem we count in 10s on the hundred square."],
    youdo=["In this problem we count trays of 10 muffins.", "In this problem we count groups of 10 apples.", "In this problem we count full ten frames.",
           "In this problem we count in 10s on a track.", "In this problem we count back in 10s.", "In this problem we choose what comes next.",
           "In this problem we check if Tariq has enough balloons.", "In this problem we check Dawood's idea."],
    exit=["In this problem we count back in 10s.", "In this problem we count in 10s from 6."])
TF = lambda n: {"k": "tenframe", "count": 10, "frames": n}
HS = lambda sh: {"k": "hundred", "window": [1, 50], "shade": sh}
NT = lambda a, b, hide=(): {"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}
add_tools(L, "prereq", [[{"k": "tenframe", "count": 10}], [HS([15, 50])], [HS([10, 20, 30, 40])]])
add_tools(L, "ido", [[{"k": "rekenrek", "beads": 100, "show": 50}], [{"k": "counters", "n": 40, "rows": 10}], [{"k": "counters", "n": 30, "rows": 10}]])
add_tools(L, "wedo", [[HS([0, 10, 20, 30, 40, 50][1:])], [HS([10, 20, 30, 40])], [HS([10, 20, 30, 40, 50])], [HS([10, 20, 30, 40, 50])]])
add_tools(L, "youdo", [[{"k": "counters", "n": 30, "rows": 10}], [{"k": "counters", "n": 20, "rows": 10}], [{"k": "counters", "n": 20, "rows": 10}],
                       [HS([10, 20, 30, 40, 50])], [HS([10, 20, 30, 40, 50])], [HS([20, 30, 40])], [{"k": "bundles", "tens": 5, "ones": 0}],
                       [{"k": "counters", "n": 30, "rows": 10}]])
add_tools(L, "exit", [[HS([10, 20, 30, 40, 50])], [HS([6, 16, 26, 36, 46])]])
big_boxes(L)
# layout: short frames (big digits beside the boxes), smaller pictures in the check row
G2 = frs("{B} groups of 10", "{B} in all")
L["ido"][2]["work"] = G2
L["youdo"][0]["work"] = frs("{B} trays of 10", "{B} muffins")
L["youdo"][1]["work"] = G2
L["prereq"][0]["q"] = f'How many?<div class="vis">{tfn(10, cell=22)}</div><p class="big">{BOX}</p>'
L["prereq"][2]["q"] = f'Count in 10s.<div class="vis">{trk([10, 20, 30, None], cell=36, h=44, fs=20)}</div>'
big_boxes(L)
L["prereq"][0].update(q=f'A full ten frame has how many? Circle.{choices([5, 10])}', slide="A full ten frame has how many? 5 or 10?")
L["prereq"][2].update(q=f'10, 20, 30, ? Circle.{choices([31, 40])}', a="40", slide="10, 20, 30, ___ : 31 or 40?")
L["ido"].pop(2)  # groups of 10 objects are practised in You Do 1 and 2; K cap 4 pages
L["wedo"].pop(3)  # counting in 10s on the hundred square stays as a tool (Tools row); K cap 4 pages
L["ido"][0]["wide"] = False; L["ido"][1]["wide"] = False
L["ido"].pop(1)  # full ten frames are practised in You Do 3; K cap 4 pages


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _S(con, vis, say, tools, ideas=None):
    d = dict(concrete=con, visual=vis, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _frames(n, what="counters", grp="ten frame"):
    """support: n groups of 10."""
    tens = ", ".join(str(10 * i) for i in range(1, n + 1))
    return _S([f"Fill {n} real ten frames with counters.", "Check 1 frame: count it in 1s, it is 10.", f"Touch each frame and say the tens: {tens}."],
              [f"Draw {n} long boxes. Write 10 in each.", f"Count the boxes in 10s: {tens}.", f"Write {n} {grp}s and {n * 10}."],
              f"“{n} groups of 10. {tens}. There are {n * 10} {what}.”",
              [{"k": "tenframe", "count": 10, "frames": 2} if n == 2 else {"k": "bundles", "tens": n, "ones": 0}, HS([10 * i for i in range(1, n + 1)])],
              ideas="Bundle straws in tens with an elastic band; each bundle is 10.")


def _track(vals, missing, back=False):
    """support: a tens track."""
    lo, hi = min(vals + missing), max(vals + missing)
    seq = sorted(set(vals + missing), reverse=back)
    say = ", ".join(map(str, seq))
    return _S([f"Put a bag of 10 cubes (or a ten rod) on each box you say.", ("Take 1 ten away each step." if back else "Add 1 ten each step."),
               f"Say each ten aloud: {say}."],
              [f"Ring the tens on a hundred square: {say}.", ("Each ring is 1 row up: 10 less." if back else "Each ring is 1 row down: 10 more."),
               "Write the missing tens: " + ", ".join(map(str, missing)) + "."],
              f"“{'Count back' if back else 'Count'} in 10s: {say}. The last digit stays 0.”",
              [{"k": "bundles", "tens": hi // 10, "ones": 0}, HS([v for v in seq if v])])


_SUP = {
    "prereq": [
        _S(["Fill a ten frame with counters, 1 in each box.", "Count them: 10.", "Every box is full: a full frame is 10."],
           ["Draw a ten frame: 2 rows of 5.", "Draw a dot in every box. Count: 10."], "“A full ten frame is 10. 5 and 5.”", [{"k": "tenframe", "count": 10}]),
        _S(["Show 5 full ten frames: fif-TY, 50.", "Show 1 full frame and 5 more: fif-TEEN, 15.", "Point to 50."],
           ["Find 15 and 50 on a hundred square.", "50 ends in 0: 5 tens."], "“Fifty: 5 tens. Fifteen: 1 ten and 5.”", [HS([15, 50]), {"k": "bundles", "tens": 5, "ones": 0}]),
        _S(["Put out ten rods one at a time: 10, 20, 30.", "Add 1 more rod: 40.", "31 is only 1 more cube, not 1 more ten."],
           ["Point down the 10s column of a hundred square: 10, 20, 30.", "The next one down is 40."], "“10, 20, 30, 40. 1 more ten each time.”",
           [HS([10, 20, 30, 40]), {"k": "bundles", "tens": 4, "ones": 0}]),
    ],
    "ido": [_S(["Use a real bead string of 50 in color blocks of 10.", "Slide 1 block at a time.", "Say 10, 20, 30, 40, 50."],
               ["Draw 5 long boxes, each in a new color.", "Write 10 in each. Count the boxes in 10s."], "“Each color block is 10 beads: 10, 20, 30, 40, 50.”",
               [{"k": "rekenrek", "beads": 100, "show": 50}, HS([10, 20, 30, 40, 50])])],
    "wedo": [_track([0, 10, 40, 50], [20, 30]), _track([40, 30, 0], [20, 10], back=True),
             _S(["Put 5 ten rods in a line: 50.", "Take 1 rod away at a time and say the number: 40, 30, 20, 10, 0.", "Circle only the numbers you said."],
                ["Ring 50, 40, 30, 20, 10 on a hundred square.", "Check each card: is it ringed?", "12, 28, 45 are not tens."],
                "“Counting back in 10s, each number ends in 0. 45 does not.”", [HS([10, 20, 30, 40, 50]), {"k": "bundles", "tens": 5, "ones": 0}])],
    "youdo": [_frames(3, "muffins", "tray"), _frames(2, "apples", "group"), _frames(2, "counters", "full ten frame"),
              _track([10, 20], [30, 40, 50]), _track([40, 20, 0], [50, 30, 10], back=True),
              _S(["Put out ten rods: 20, 30, 40.", "Add 1 more rod.", "Count: 50. Not 41: that is 1 cube, not 1 ten."],
                 ["Ring 20, 30, 40 on a hundred square.", "Go 1 row down: 50."], "“20, 30, 40, 50. 1 more ten is 50.”",
                 [HS([20, 30, 40]), {"k": "bundles", "tens": 5, "ones": 0}]),
              _S(["Give 5 bags of 10 cubes.", "Count the bags in 10s: 10, 20, 30, 40, 50.", "Line up 40 cubes next to 50: 50 is more. Yes, enough."],
                 ["Draw 5 bags. Write 10 on each.", "Count in 10s: 50.", "Ring 40 and 50 on a track: 50 is after 40."],
                 "“Tariq has 50. 50 is more than 40, so Tariq has enough.”", [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "compare", "a": 50, "b": 40}]),
              _frames(3, "counters", "full ten frame")],
    "exit": [_track([50, 40, 10], [30, 20], back=True),
             _S(["Put 6 cubes. Add a ten rod: 16.", "Add another ten rod: 26.", "Yes: Saad says 26."],
                ["Ring 6 on a hundred square.", "Go 1 row down: 16. 1 more row: 26."], "“6, 16, 26, 36, 46. The last digit stays 6.”",
                [HS([6, 16, 26, 36, 46]), {"k": "bundles", "tens": 2, "ones": 6}])],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star once.", "Say 1 number for each star.", "Write 7."],
        point="The last number we say is how many: 7.", ell="Frame: “There are 7 stars.”", tier2="Count 7 real counters, moving each one.",
        watch="Counting a star twice. Response: “Touch each one once.”", tools=[{"k": "objects", "kind": "star", "n": 7}],
        support=_S(["Put a counter on each star.", "Move each counter off as you count.", "The last number: 7."], ["Cross each star as you count.", "Write 7."],
                   "“1, 2, 3, 4, 5, 6, 7. There are 7 stars.”", [{"k": "objects", "kind": "star", "n": 7}, {"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round shape with no corners.", "Circle it."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”", tier2="Roll a real circle shape.",
        watch="Circling the square. Response: “Does it have corners?”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
        support=_S(["Give a square, triangle and circle block.", "Run a finger round each edge.", "The one with no corners is the circle."],
                   ["Put a dot on each corner.", "The shape with no dots is the circle."], "“A circle is round. No corners.”",
                   [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we count on from 36.", steps=["Read 36, 37, 38.", "Say the next number: 39.", "Write 39."],
        point="Counting on: each number is 1 more.", ell="Frame: “After 38 comes 39.”", tier2="Point along a hundred square row.",
        watch="Writing 40. Response: “1 more than 38. Say it.”", tools=[{"k": "numbertrack", "from": 36, "to": 39, "hide": [39]}],
        support=_S(["Show 3 ten rods and 8 cubes: 38.", "Add 1 cube.", "Now 3 tens and 9: 39."], ["Point to 36, 37, 38 on a hundred square.", "The next box: 39."],
                   "“36, 37, 38, 39. 1 more each time.”", [HS([36, 37, 38]), {"k": "bundles", "tens": 3, "ones": 8}])),
    _gd(intro="In this box we compare 2 groups of apples.", steps=["Count the first group: 6.", "Count the second group: 9.", "Circle the group with more: 9."],
        point="More means the bigger amount: 9 is more than 6.", ell="Frame: “9 is more than 6.”", tier2="Match the apples 1 to 1 with counters.",
        watch="Circling the first group. Response: “Count both. Which number is bigger?”", tools=[{"k": "compare", "a": 6, "b": 9}],
        support=_S(["Make a row of 6 cubes and a row of 9.", "Match them 1 to 1.", "The row with cubes left over has more: 9."],
                   ["Draw lines to match the apples.", "3 apples have no partner: that group has more."], "“9 is more than 6.”",
                   [{"k": "compare", "a": 6, "b": 9}, {"k": "objects", "items": [{"kind": "apple", "n": 6, "color": "red"}, {"kind": "apple", "n": 9, "color": "green"}]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 7}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}],
        [{"k": "numbertrack", "from": 36, "to": 39, "hide": [39]}, {"k": "numberline", "from": 36, "to": 39, "labels": "all", "marks": [{"at": 39, "show": "?", "answer": 39}]}, {"k": "numcards", "from": 36, "to": 39, "hide": [39]}],
        [{"k": "compare", "a": 6, "b": 9}, {"k": "matchline", "a": 6, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [6, 9]}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10}, {"k": "countingstick", "step": 10, "from": 0, "ask": [1]}, {"k": "hundred", "window": [1, 20], "shade": [10]}],
        [{"k": "hundred", "window": [1, 50], "shade": [15, 50]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [15, 50]}, {"k": "bundles", "tens": 1, "ones": 5}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [10, 20, 30, 40]}, {"k": "bundles", "tens": 1, "ones": 0}],
    ],
    "ido": [
        [{"k": "rekenrek", "beads": 100, "show": 50}, {"k": "countingstick", "step": 10, "from": 0, "ask": [1]}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}],
    ],
    "wedo": [
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [2]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [2]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [4]}, {"k": "numberline", "from": 0, "to": 40, "labels": "all", "step": 10}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30, "item": "muffins"}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"]]}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "equalgroups", "groups": 2, "each": 10, "total": "?", "answer": 20, "item": "apples"}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "equalgroups", "groups": 2, "each": 10, "total": "?", "answer": 20, "item": "counters"}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"]]}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [3]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [5]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10}],
        [{"k": "hundred", "window": [1, 50], "shade": [20, 30, 40]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [5]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "countingstick", "step": 10, "from": 0, "ask": [1]}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}],
        [{"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30, "item": "counters"}, {"k": "counters", "n": 30, "rows": 10}, {"k": "countingstick", "step": 10, "from": 0, "ask": [1]}],
    ],
    "exit": [
        [{"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "countingstick", "step": 10, "from": 0, "ask": [3]}, {"k": "numberline", "from": 0, "to": 30, "labels": "all", "step": 10}],
        [{"k": "hundred", "window": [1, 50], "shade": [6, 16, 26, 36, 46]}, {"k": "countingstick", "step": 10, "from": 0}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 7}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}),
        ({"k": "bundles", "tens": 3, "ones": 8}, {"k": "hundred", "window": [1, 50], "shade": [36, 37, 38]}),
        ({"k": "cube", "n": 1}, {"k": "compare", "a": 6, "b": 9}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 1}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 50, "frames": 5}, {"k": "hundred", "window": [1, 50], "shade": [15, 50]}),
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}),
    ],
    "ido": [
        ({"k": "rekenrek", "beads": 100, "show": 50}, {"k": "countingstick", "step": 10, "from": 0, "ask": [1]}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 3}, {"k": "equalgroups", "groups": 3, "each": 10, "total": "?", "answer": 30, "item": "muffins"}),
        ({"k": "tenframe", "count": 2}, {"k": "equalgroups", "groups": 2, "each": 10, "total": "?", "answer": 20, "item": "apples"}),
        ({"k": "tenframe", "count": 2}, {"k": "tenframe", "count": 20, "frames": 2}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [20, 30, 40]}),
        ({"k": "cube", "n": 5}, {"k": "equalgroups", "groups": 5, "each": 10, "total": "?", "answer": 50}),
        ({"k": "tenframe", "count": 3}, {"k": "tenframe", "count": 30, "frames": 3}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "window": [1, 50], "shade": [10, 20, 30, 40, 50]}),
        ({"k": "bundles", "tens": 2, "ones": 6}, {"k": "hundred", "window": [1, 50], "shade": [6, 16, 26, 36, 46]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'objects', 'kind': 'star', 'n': 7}),
        dict(mode='point', prompt='Point to the circle.', at=3, correct_when='Points to the circle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[38, 39, 40], answer=39, correct_when='Points to or taps 39: 39', tool={'k': 'numbertrack', 'from': 36, 'to': 39, 'hide': [39]}),
        dict(mode='point', prompt='Point to the group with more.', at=2, correct_when='Points to the 2nd group (9 apples)', tool={'k': 'compare', 'a': 6, 'b': 9}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[5, 10], answer=10, correct_when='Points to or taps 10: 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 50], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'hundred', 'window': [1, 50], 'shade': [15, 50]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 40], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40]}),
    ],
    "ido": [
        dict(mode='say', prompt='Count out loud.', frame='10, 20, 30, 40, ___', correct_when='Says it (or points while the adult says it): 10, 20, 30, 40, 50', tool={'k': 'rekenrek', 'beads': 100, 'show': 50}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the numbers.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 30', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
        dict(mode='say', prompt='Count out loud.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 10', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40]}),
        dict(mode='tap', card='number', prompt='Point to the numbers Ebtisam will say.', choices=[12, 40, 30, 28, 20, 45, 10, 0], answers=[40, 30, 20, 10, 0], correct_when='Points to 40, 30, 20, 10, 0', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many muffins with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 trays. 30 muffins.', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': '?', 'answer': 30, 'item': 'muffins'}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many apples.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 2 groups of 10. 20 in all.', tool={'k': 'equalgroups', 'groups': 2, 'each': 10, 'total': '?', 'answer': 20, 'item': 'apples'}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2 frames. 20 in total.', tool={'k': 'equalgroups', 'groups': 2, 'each': 10, 'total': '?', 'answer': 20, 'item': 'counters'}),
        dict(mode='say', prompt='Say the numbers.', frame='30, 40, ___', correct_when='Says it (or points while the adult says it): 30, 40, 50', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
        dict(mode='say', prompt='Say the answer.', frame='50, 30, ___', correct_when='Says it (or points while the adult says it): 50, 30, 10', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
        dict(mode='tap', card='number', prompt='Point to the number that comes next.', choices=[40, 50, 60], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'hundred', 'window': [1, 50], 'shade': [20, 30, 40]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: does Tariq have enough?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 10, 20, 30, 40, 50. Tariq has 50.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dawood right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Each frame is 10: 30 counters.', tool={'k': 'equalgroups', 'groups': 3, 'each': 10, 'total': '?', 'answer': 30, 'item': 'counters'}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the answer.', frame='30, ___', correct_when='Says it (or points while the adult says it): 30, 20', tool={'k': 'hundred', 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: will Saad say 26?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 6, 16, 26, 36, 46: the ones digit stays 6.', tool={'k': 'hundred', 'window': [1, 50], 'shade': [6, 16, 26, 36, 46]}),
    ],
})

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="Fill the track. Count in 10s.", work='',
                    svg=trk([10, None, None, 40, 50], cell=70, h=60, fs=30),
                    a="20, 30", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;hundred&quot;, &quot;window&quot;: [1, 50], &quot;shade&quot;: [10, 20, 30, 40, 50]}]"></div><h4>Introduce</h4><p>In this problem we count in 10s.</p><h4>Teaching point</h4><p>Count in 10s on a track. Each box is 1 more ten.</p><h4>ELL access</h4><p>Read the question aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud; allow ten frames.</p><h4>Watch for</h4><p>Writing 11 and 12. Note it; do not correct during the exit ticket.</p><h4>This shows</h4><p>20, 30. Students who write 11, 12 need tomorrow\'s pre-teach.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 5, &quot;ones&quot;: 0}, {&quot;k&quot;: &quot;hundred&quot;, &quot;window&quot;: [1, 50], &quot;shade&quot;: [10, 20, 30, 40, 50]}]"></div><h5>Concrete (hands-on)</h5><ol><li>Put 1 ten rod down: 10.</li><li>Add 1 rod each step.</li><li>Say the ten for each box: 10, 20, 30, 40, 50.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 5, &quot;ones&quot;: 0}]"></div><h5>Visual</h5><ol><li>Point to the track on the slide: 10, 40, 50.</li><li>Point down the tens column of a hundred square from 10.</li><li>Write a ten in each empty box.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;hundred&quot;, &quot;window&quot;: [1, 50], &quot;shade&quot;: [10, 40, 50]}]"></div><h5>Teacher words</h5><p>“Count in 10s: 10, 20, 30, 40, 50. The last digit stays 0.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;hundred&quot;, &quot;window&quot;: [1, 50], &quot;shade&quot;: [10, 20, 30, 40, 50]}, {&quot;k&quot;: &quot;countingstick&quot;, &quot;step&quot;: 10, &quot;from&quot;: 0, &quot;ask&quot;: [2]}, {&quot;k&quot;: &quot;numberline&quot;, &quot;from&quot;: 0, &quot;to&quot;: 50, &quot;step&quot;: 10, &quot;labels&quot;: &quot;all&quot;, &quot;jumps&quot;: [[0, 10, &quot;+10&quot;], [10, 20, &quot;+10&quot;], [20, 30, &quot;+10&quot;], [30, 40, &quot;+10&quot;], [40, 50, &quot;+10&quot;]]}]"></div><div class="gnopencil" data-np="{&quot;mode&quot;: &quot;say&quot;, &quot;prompt&quot;: &quot;Say the answer.&quot;, &quot;frame&quot;: &quot;20, ___&quot;, &quot;correct_when&quot;: &quot;Says it (or points while the adult says it): 20, 30&quot;, &quot;tool&quot;: {&quot;k&quot;: &quot;hundred&quot;, &quot;window&quot;: [1, 50], &quot;shade&quot;: [10, 20, 30, 40, 50]}, &quot;key&quot;: &quot;exit-0&quot;}"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("50, 40, 30, 20, 10. Shows: counts back in 10s.", "10, 20, 30, 40, 50. Shows: counts in 10s.")
