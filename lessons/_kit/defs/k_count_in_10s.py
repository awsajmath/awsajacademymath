"""Kindergarten · Count in 10s.
Sources: WRM Y1 Summer Block 1 (Multiplication and division) Step 2 teaching slides, worksheet, TA pre-teach,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a bead string in tens,
full ten frames, trays of 10, rows of 10 bread rolls, bags of 10 and big 10s number tracks."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._k_w09 import tfn, trk, trays, beads, hwin, fr, frs, TF
from defs._g1_w10 import rows10, packs10

GRP = "There are {B} groups of 10. There are {B} altogether."
STEM = "There are {S} groups of 10. There are {S} altogether."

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
        vocab=[("ten frame", "holds 10"), ("groups of 10", "10 in each group"), ("altogether", "the whole amount")],
        svg=tfn(30, cell=40, per=3),
        rule="Each full ten frame is 10. Count in 10s: 10, 20, 30. 3 groups of 10 are equal to 30.",
        stem="There are ___ groups of 10. There are ___ altogether.",
    ),
    ido=[
        dict(prompt="Use the bead string. Count in 10s.", svg=beads(5, s=22, per=2), work=fr("10, 20, {B}, {B}, {B}"), a="10, 20, 30, 40, 50",
             notes="DO: Touch each color block. SAY: 'Each color is 10 beads. I count the tens: 10, 20, 30, 40, 50.' Do not count the beads in 1s."),
        dict(prompt="How many counters?", svg=tfn(40, cell=30, per=2), work=frs("I have {B} full ten frames.", "I have {B} in total."), a="4 full ten frames. 40 in total.",
             notes="DO: Touch each full frame. SAY: '10, 20, 30, 40. I have 4 full ten frames. I have 40 in total.' ASK: 'Is it 4 or 40?' (4 frames, 40 counters)."),
        dict(prompt="How many bread rolls?", svg=rows10(3, s=30), work=fr(GRP), a="3 groups of 10. 30 altogether.",
             notes="DO: Point to each row. SAY: 'Each row has 10. 10, 20, 30. There are 3 groups of 10. There are 30 altogether.'"),
    ],
    wedo=[
        dict(prompt="Complete the number track.", svg=trk([0, 10, None, None, 40, 50], cell=64, h=58, fs=28), a="20, 30",
             notes="Choral: '0, 10, 20 ...' Partners: A points to each box, B says the ten. ASK: 'Each step is 1 more ten.'"),
        dict(prompt="Count back in 10s.", svg=trk([40, 30, None, None, 0], cell=64, h=58, fs=28), a="20, 10",
             notes="ASK: 'Forwards or backwards?' (back). Take 1 ten away each time: 40, 30, 20, 10, 0. Zero is the end."),
        dict(prompt="Tiny counts back in 10s from 50. Which numbers will Tiny say? Circle them.", work=choices([12, 40, 30, 28, 20, 45, 10, 0]),
             a="40, 30, 20, 10, 0",
             notes="SAY together: '50, 40, 30, 20, 10, 0.' Tick each one you say. ASK: 'Did we say 45? No. Counting in 10s, the ones digit stays 0.'"),
        dict(prompt="Kim counts in 10s from 10. Which numbers does Kim say?", svg=hwin(1, rows=5, cols=10, shade=(10, 20, 30, 40, 50), cell=40, fs=18),
             work=fr("10, 20, {S}, {S}, {S}"), a="10, 20, 30, 40, 50",
             notes="Point down the yellow column. SAY: 'Each step down is 10 more.' ASK: 'What stays the same?' (the 0 at the end)."),
    ],
    youdo=[
        dict(stars=1, prompt="How many muffins?", svg=trays(3, "muffin", s=30, per=2), work=fr("There are {B} trays of 10.") + fr("There are {B} muffins."), a="3 trays. 30 muffins."),
        dict(stars=1, prompt="How many apples?", svg=trays(2, "apple", s=30), work=fr(GRP), a="2 groups of 10. 20 altogether."),
        dict(stars=1, prompt="How many counters?", svg=tfn(20, cell=30, per=2), work=frs("I have {B} full ten frames.", "I have {B} in total."), a="2 frames. 20 in total."),
        dict(stars=2, prompt="Complete the number track.", svg=trk([10, 20, None, None, None], cell=66, h=58, fs=28), a="30, 40, 50"),
        dict(stars=2, prompt="Count back in 10s. Complete the track.", svg=trk([None, 40, None, 20, None, 0], cell=66, h=58, fs=28), a="50, 30, 10"),
        dict(stars=2, prompt="How many?", svg=tfn(50, cell=24, per=3), work=fr("5 groups of 10 are equal to {B}."), a="50"),
        dict(stars=3, prompt="Tom has these bags of balloons. Tom needs 40 balloons. Does Tom have enough?", svg=packs10(5, s=44),
             work=yes_no() + fr("Tom has {B} balloons."), a="Yes. 10, 20, 30, 40, 50. Tom has 50."),
        dict(stars=3, prompt="Tiny says: “There are 3 full ten frames, so there are 3 counters.” Is Tiny right?", svg=tfn(30, cell=26, per=2),
             work=yes_no() + fr("There are {B} counters."), a="No. Each frame is 10: 30 counters."),
    ],
    exit=[
        dict(wide=True, prompt="Fill the track. Count back in 10s.", svg=trk([50, 40, None, None, 10], cell=70, h=60, fs=30), a="30, 20"),
        dict(wide=True, prompt="Sam starts at 6 and counts in 10s. Will Sam say 26?", svg=trk([6, 16, None, None, None], cell=70, h=60, fs=30),
             work=yes_no(), a="Yes. 6, 16, 26, 36, 46: the ones digit stays 6."),
    ],
)

# ---------- Guide D (Y1 Sum B1 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 1 · Step 2 · Count in 10s"
L["guide_url"] = "https://drive.google.com/file/d/1Ma62qQccr5sZwUjOFDzx5bS0uIvIkWf_/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 10s adds one full ten each time: “There are ___ groups of 10. There are ___ altogether.”</p>
<div class="dnm"><b>Do not miss:</b> one full ten frame (or group) is 10. Each step on the track is a whole ten, forwards or back. Count the tens, not the frames: 4 frames is 40, not 4.</div>
<h4>Key model</h4><p>Full ten frames and groups of 10, then a 0 to 50 tens track.</p>
<h4>Avoid</h4><p>The × sign (later). Counting the objects in 1s.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: 1 more and 1 less, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A full ten frame is 10.</li><li>“ty” and “teen”: fifty is 50.</li><li>Say 10, 20, 30, 40.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say 10, 20, 30, 40, 50 unaided, stop. Run the TA pre-teach: fill 5 ten frames from bags of 10 counters.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten frame</b> = holds 10</li><li><b>groups of 10</b> = 10 in each group</li><li><b>altogether</b> = the whole amount</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups of 10 are there? What number is this?”</li><li>“When you count in 10s, what comes after ___? Before ___?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Chant 10 to 50 and back: choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fill a ten frame: one full frame is 10.</li><li>Add frames or groups one at a time: 10, 20, 30.</li><li>Say “___ groups of 10 are equal to ___.”</li><li>Move to the track, then count back.</li></ol>
<h4>Watch for</h4><ul><li><b>Says 4, not 40:</b> “Each frame is 10. 10, 20, 30, 40.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to each box or frame, B says the ten. Swap and count back.</p>
<h4>Watch for</h4><ul><li><b>Picks 45 or 28 for Tiny:</b> “Counting in 10s, the ones digit stays the same.”</li><li><b>13 for 30:</b> stretch the ending: “thir-TY.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and a tens track on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: full frames and groups, then the tracks. Leave Tom's balloons and Tiny until counting to 50 is fluent.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50, 40, 30, 20, 10. Shows: counts back in 10s.</li><li>Sam: 6, 16, 26, 36, 46. Yes, Sam says 26. Shows: sees the pattern, not just reciting.</li></ul>
<h4>Show call</h4><p>“4 groups of 10 is equal to 40. True or false?” (True: 10, 20, 30, 40.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ groups of 10. There are ___ altogether.” “I have ___ full ten frames. I have ___ in total.”</p><h4>Support</h4><p>Ten frames, bags of 10 counters and a 0 to 50 track on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: step one place on the number track for 1 more or 1 less; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="A full ten frame is 10.", say="“Is it full? How many?”", ell="Teach “full”: hands show a full box. Frame: “It is full. It is 10.”",
        tier2="Touch each counter once.", watch="Counting a counter twice. Response: “Touch each one and slide your finger.”"),
    _gd(point="“ty” is not “teen”: fifty is 50.", say="“Fif-TEEN. Fif-TY. Which is 50?”", ell="Say both, stretching the ending; students echo.",
        tier2="Show 5 full ten frames for 50, and 1 full frame and 5 more for 15.", watch="Circling 15. Response: “Fifty ends in TY: 5 tens.”"),
    _gd(point="Count in 10s to 50.", say="“10, 20, 30, what comes next?”", ell="Stretch the ending: “for-TY.”", tier2="Put a full ten frame on each box as you count.",
        watch="Saying 31 (counting on 1). Response: “1 more ten: 40.”", stuck="Gate: if 10 to 50 is not fluent, run the TA pre-teach first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each full frame or group is 10; count the groups in 10s.", ell="Pre-teach 3 words: ten frame, groups of 10, altogether. Sweep both hands round all the frames for “altogether”.",
                       student="“There are ___ groups of 10. There are ___ altogether.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill real ten frames from bags of 10, touch each frame as you say the ten.")
for p, g in zip(L["ido"], [
    _gd(point="A bead string shows tens in color blocks.", say="“Each color is 10 beads.”", student="“10, 20, 30, 40, 50.”",
        ell="Touch each block as students chant.", tier2="Students use a real bead string or 5 tens rods.",
        watch="Counting every bead. Response: “Count the color blocks. Each one is 10.”"),
    _gd(point="4 full ten frames is 40, not 4.", say="“I have 4 full ten frames. I have 40 in total.”", student="“I have 4 full ten frames. I have 40 in total.”",
        ell="Point and say “frames” for 4, “counters” for 40.", tier2="Forced choice: “Is it 4 or 40?”",
        watch="Writing 4 in both boxes. Response: “4 frames. Each is 10. 10, 20, 30, 40.”"),
    _gd(point="Groups of 10 in real objects.", say="“Each row has 10.”", student="“There are 3 groups of 10. There are 30 altogether.”",
        ell="Teach “row”: run your finger along it.", tier2="Cover all but the first row, then show one row at a time.",
        watch="Counting rolls in 1s. Response: “Each row is 10. Count the rows in 10s.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="A tens track: each step is 1 more ten.", say="“0, 10, what comes next?”", student="“After 10 comes 20.”",
        ell="Choral first, then partners.", tier2="Put a full ten frame on each box.", watch="Writing 11 and 12. Response: “We count in 10s, not 1s.”"),
    _gd(point="Count back in 10s: take 1 ten away.", say="“Forwards or backwards?”", student="“40, 30, 20, 10, 0.”",
        ell="Point down or left for “backwards”.", tier2="Take away 1 full frame each time.", watch="Writing 29 (back 1). Response: “Take away a whole ten.”"),
    _gd(point="Counting in 10s from 50, the ones digit stays 0.", say="“Did we say 45?”", student="“Tiny says 40, 30, 20, 10, 0.”",
        ell="Teach “circle” with a finger loop.", tier2="Say the count first, then look for each number.", watch="Circling 45 or 28. Response: “Say the count. Did you say it?”"),
    _gd(point="On the grid, 10 more is 1 step down.", say="“What stays the same?”", student="“Each number ends in 0.”",
        ell="Teach “column”: run your finger down.", tier2="Cover the grid except the yellow column.", watch="Moving right (11, 12). Response: “Go down, not across.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Trays of 10: count the trays in 10s.", ell="Frame: “There are 3 trays of 10.”", tier2="Touch each tray as you say the ten.",
        steps="1. Each tray has 10. 2. Count the trays: 3. 3. Count in 10s: 10, 20, 30.", tell="“Do not count every muffin. Each tray is 10.”",
        watch="Writing 3 for muffins. Response: “3 trays. How many muffins?”"),
    _gd(point="Groups of 10 apples.", ell="Point to each tray: “group.”", tier2="Count one tray in 1s to check it is 10, then count in 10s.",
        steps="1. Count the groups: 2. 2. Count in 10s: 10, 20. 3. Write 2 and 20.", tell="“Groups first, then altogether.”",
        watch="Writing 2 in both boxes. Response: “2 groups. How many apples altogether?”"),
    _gd(point="Full frames: count in 10s.", ell="Frame: “I have 2 full ten frames. I have 20 in total.”", tier2="Forced choice: “2 or 20?”",
        steps="1. Count the frames: 2. 2. Touch each: 10, 20.", tell="“Look: are all the frames full?”", watch="Writing 2 in total. Response: “Each frame is 10.”"),
    _gd(point="★★ Tens track forwards.", ell="Say the count aloud before writing.", tier2="Give a tens track with ten frames to copy.",
        steps="1. Read 10, 20. 2. Say the next ten: 30. 3. Keep going: 40, 50.", tell="“Each box is 1 more ten. The last digit is 0.”",
        watch="Writing 21, 22. Response: “Count in 10s, not 1s.”"),
    _gd(point="★★ Tens track backwards, to 0.", ell="Point left: “backwards.”", tier2="Take away 1 full frame each time.",
        steps="1. Read 40, then 20: the numbers get smaller. 2. Before 40: 50. 3. Between 40 and 20: 30. 4. After 20: 10, then 0.",
        tell="“Each box is 1 ten less. The track ends at 0.”", watch="Writing 30 in the first box. Response: “What comes just before 40 when we count back? 50.”"),
    _gd(point="★★ 5 groups of 10 are equal to 50.", ell="Read the stem chorally: “5 groups of 10 are equal to ___.”", tier2="Count each frame with a finger.",
        steps="1. Count the frames: 5. 2. Count in 10s: 10, 20, 30, 40, 50. 3. Write 50.", tell="“Each full frame is 10.”",
        watch="Writing 5. Response: “5 groups. How many counters?”"),
    _gd(point="★★★ Count in 10s to answer a question.", ell="Teach “enough”: “as many as you need, or more.”", tier2="Use 5 real bags of 10.",
        steps="1. Count the bags in 10s: 10, 20, 30, 40, 50. 2. Tom has 50. 3. 50 is more than 40, so yes.", tell="“Count first, then compare with 40.”",
        watch="Saying no (5 bags is less than 40). Response: “Each bag is 10. Count in 10s.”", reveals="Uses counting in 10s to compare. Skip if overloaded."),
    _gd(point="★★★ Spot the mistake: frames are tens.", ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. There are 30.”",
        tier2="Count one frame in 1s to show it is 10.", steps="1. Count the frames: 3. 2. Each frame is 10. 3. 10, 20, 30. 4. Circle No, write 30.",
        tell="“Tiny counted the frames, not the counters.”", watch="Agreeing with Tiny. Response: “How many counters in one frame?”", reveals="Unitizes a ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count back in 10s on a track.", reveals="30, 20. Students who write 49, 48 need tomorrow's pre-teach.", ell="Read the question aloud.",
        tier2="Read aloud; allow ten frames.", watch="Writing 39 and 38. Note it; do not correct during the exit ticket."),
    _gd(point="Counting in 10s, the ones digit stays the same.", reveals="Yes: 6, 16, 26. Sees the pattern, not just reciting.",
        ell="Read aloud. Teach “will Sam say” as “does Sam say”.", tier2="Read aloud; let them fill the track first.",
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
L["youdo"][5] = dict(stars=2, prompt="Count in 10s. What comes next? Circle.", svg=trk([10, 20, 30, None], cell=66, h=58, fs=28),
                     work=choices([31, 40, 50]), a="40",
                     guide=_gd(point="★★ Each step in 10s adds one whole ten: 30, then 40.",
                               steps="1. Say the track: 10, 20, 30. 2. One more ten. 3. Circle 40.",
                               tell="“Counting in 10s, the last digit stays 0.”",
                               ell="Read the 3 choices aloud. Frame: “After 30 comes ___.”",
                               tier2="Add a full ten frame for each number on the track; count the frames in 10s.",
                               watch="Circling 31 (counted on 1). Response: “Are we counting in 1s or in 10s? Add a whole ten.”"))
add_intros(L,
    prereq=["In this problem we count a full ten frame.", "In this problem we find fifty.", "In this problem we count in 10s."],
    ido=["In this problem we count the bead string in 10s.", "In this problem we count full ten frames.", "In this problem we count rows of 10."],
    wedo=["In this problem we count in 10s on a track.", "In this problem we count back in 10s.",
          "In this problem we circle the numbers Tiny says.", "In this problem we count in 10s on the hundred square."],
    youdo=["In this problem we count trays of 10 muffins.", "In this problem we count groups of 10 apples.", "In this problem we count full ten frames.",
           "In this problem we count in 10s on a track.", "In this problem we count back in 10s.", "In this problem we choose what comes next.",
           "In this problem we check if Tom has enough balloons.", "In this problem we check Tiny's idea."],
    exit=["In this problem we count back in 10s.", "In this problem we count in 10s from 6."])
TF = lambda n: {"k": "tenframe", "count": 10, "frames": n}
HS = lambda sh: {"k": "hundred", "window": [1, 50], "shade": sh}
NT = lambda a, b, hide=(): {"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}
add_tools(L, "prereq", [[{"k": "tenframe", "count": 10}], [HS([15, 50])], [HS([10, 20, 30, 40])]])
add_tools(L, "ido", [[{"k": "rekenrek", "beads": 100, "show": 50}], [{"k": "counters", "n": 40, "rows": 10}], [{"k": "counters", "n": 30, "rows": 10}]])
add_tools(L, "wedo", [[HS([0, 10, 20, 30, 40, 50][1:])], [HS([10, 20, 30, 40])], [HS([10, 20, 30, 40, 50])], [HS([10, 20, 30, 40, 50])]])
add_tools(L, "youdo", [[{"k": "counters", "n": 30, "rows": 10}], [{"k": "counters", "n": 20, "rows": 10}], [{"k": "counters", "n": 20, "rows": 10}],
                       [HS([10, 20, 30, 40, 50])], [HS([10, 20, 30, 40, 50])], [HS([10, 20, 30, 40])], [{"k": "bundles", "tens": 5, "ones": 0}],
                       [{"k": "counters", "n": 30, "rows": 10}]])
add_tools(L, "exit", [[HS([10, 20, 30, 40, 50])], [HS([6, 16, 26, 36, 46])]])
big_boxes(L)
# layout: short frames (big digits beside the boxes), smaller pictures in the check row
G2 = frs("{B} groups of 10", "{B} altogether")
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
