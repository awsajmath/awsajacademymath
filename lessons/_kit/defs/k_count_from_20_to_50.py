"""Kindergarten · Count from 20 to 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 1 teaching slides, worksheet, answers, true or false,
instructional assistant pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a 21 to 50 hundred-square
window, base 10 that grows by one cube, and big number tracks forwards, backwards and with both ends missing."""
import svg
from lessons import SBOX, choices, yes_no
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, towers
from defs._yb01 import group, two_rows
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, hwin, b10
from defs._w07_k import objs, pencils, trains, fr, frs, pick

T = dict(cell=62, h=56, fs=27)
T2 = dict(cell=56, h=54, fs=25)

L = dict(
    id="K_Count_from_20_to_50", warm_h=30, check_h=46,
    tools=["hundred", "numberline", "rod", "cube"],
    grade="Kindergarten",
    title="Count from 20 to 50",
    ican="I can count from 20 to 50, forwards and backwards.",
    ccss="K.CC.A.1, 1.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 3 · Step 1",
    warm_domains=["Count", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'How many balls?<div class="vis">{objs("ball", 7, s=38)}</div><p class="big">{SBOX}</p>', a="7", slide="How many balls?"),
             high=dict(q=f'How many counters?<div class="vis">{tfn(17, cell=22)}</div><p class="big">{SBOX}</p>', a="17", slide="How many counters?")),
        dict(low=dict(q=f'Which is <b>more</b>, 7 or 5? Circle it.{choices([7, 5])}', a="7", slide="Which is more, 7 or 5? Circle it."),
             high=dict(q=f'Circle the <b>greatest</b> number.{choices([3, 8, 5])}', a="8", slide="Which is greatest: 3, 8 or 5?")),
        dict(low=dict(q=f'Put an X on the <b>triangle</b>.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the triangle (3rd shape)", slide="Put an X on the triangle."),
             high=dict(q=f'Circle the <b>2</b> shapes that are the same.<div class="vis">{wshapes("tri", "circle", "rect", "circle")}</div>', a="the 2nd and 4th shapes (the 2 circles)", slide="Circle the 2 shapes that are the same.")),
        dict(low=dict(q=f'Which cube train is <b>shorter</b>? Circle it.<div class="vis">{trains(8, 5)}</div>', a="the bottom train", slide="Which cube train is shorter? Circle it."),
             high=dict(q=f'Circle the <b>2</b> pencils that are the same length.<div class="vis">{pencils(120, 190, 190)}</div>', a="the 2nd and 3rd pencils", slide="Circle the 2 pencils that are the same length.")),
    ],
    prereq=[
        dict(q=f'Count on.<div class="vis">{trk([15, 16, 17, None], cell=50, h=48, fs=24)}</div>', a="18", slide="Count on: 15, 16, 17, ___"),
        dict(q=f'What comes <b>after</b> 19?<p class="big">{SBOX}</p>', a="20", slide="What comes after 19?"),
        dict(q=f'Circle <b>fourteen</b>.{choices([41, 14])}', a="14", slide="Which number is fourteen: 41 or 14?"),
    ],
    intro=dict(
        vocab=[("after", "the next number: 1 more"), ("before", "the number just under: 1 less"), ("forwards · backwards", "count on · count back")],
        svg=hwin(21, rows=3, cols=10, cell=56, fs=24, shade=(30, 40, 50)),
        rule="The count keeps going past 20 in the same pattern. After 29 comes 30. After 39 comes 40.",
        stem="The number after ___ is ___. The number before ___ is ___.",
    ),
    ido=[
        dict(prompt="Count forwards. 1 more each time. Complete the number track.", svg=trk([18, 19, 20, None, None, None], **T),
             work=fr("After 20: {B}"), a="21, 22, 23. The number after 20 is 21.",
             notes="DO: Show 18 in base 10. Add one cube: '19.' Add one more: 'ten ones make a second ten: 20.' SAY: '1 more than 20 is 21.' Fill 21, 22, 23."),
        dict(prompt="Count backwards. Complete the number track.", svg=trk([32, 31, None, None, None, None], **T),
             work=fr("Before 30: {B}"), a="30, 29, 28, 27. The number before 30 is 29.",
             notes="SAY: 'Backwards: each step is 1 less.' Point down. '32, 31, THIR-TY, twenty-nine.' Keep going the same way past 30."),
    ],
    wedo=[
        dict(prompt="Complete the number track. Start from the numbers you know.", svg=trk([None, None, None, None, 19, 20, 21, None, None, None], cell=54, h=54, fs=25),
             a="15, 16, 17, 18 · 22, 23, 24",
             notes="ASK: 'Which numbers do we know?' (19, 20, 21). Count back from 19 to fill the left: 18, 17, 16, 15. Count on from 21 to fill the right."),
        dict(prompt="Dawood counts up from 24 to 40. Circle the numbers Dawood says.", work=choices([49, 29, 19, 39]), a="29, 39",
             notes="ASK: 'Is 49 between 24 and 40?' (no, it is after 40). 'Is 19?' (no, before 24). Partners check each card on the hundred square."),
        dict(prompt="Rami counts back from 43: “43, 42, 41, 40, 41, 42.” What mistake does Rami make?", svg=trk([43, 42, 41, 40, 41, 42], **T),
             work=fr("Counting back, after 40 comes {B}"), a="Rami turns around at 40 and counts forwards. Counting back, 40 then 39.",
             notes="ASK: 'Forwards or backwards?' Point down. 'After 40, keep going down: 39, 38.' Rami changes direction at the ten."),
        dict(prompt="Which number is <b>forty-one</b>? Circle it.", work=choices([14, 41, 40]), a="41",
             notes="Say both slowly: 'four-TEEN, for-TY-one.' ASK: 'Forty-one: 4 tens and 1 more.' Point to 41 on the hundred square."),
    ],
    youdo=[
        dict(stars=1, prompt="Count forwards. Complete the number track.", svg=trk([26, 27, None, None, None, None], **T), a="28, 29, 30, 31"),
        dict(stars=1, prompt="Count forwards. Complete the number track.", svg=trk([45, 46, None, None, None, 50], **T), a="47, 48, 49"),
        dict(stars=1, prompt="Count backwards. Complete the number track.", svg=trk([28, 27, None, None, None, None], **T), a="26, 25, 24, 23"),
        dict(stars=2, prompt="Complete the number track.", svg=trk([None, 41, 42, 43, None, None], **T), a="40 · 44, 45"),
        dict(stars=2, prompt="Count backwards. Complete the number track.", svg=trk([None, 36, 35, 34, None, None], **T), a="37 · 33, 32"),
        dict(stars=2, prompt="Fill in the numbers.", work=frs("Before 31: {S}", "After 47: {S}", "After 39: {S}"),
             a="30 · 48 · 40"),
        dict(stars=3, prompt="This track counts backwards. Complete it.", svg=trk([None, None, None, 24, 23, None, None, None], **T2), a="27, 26, 25 · 22, 21, 20"),
        dict(stars=3, prompt="Mariam counts forwards from 21 to 36. Yousef counts backwards from 36 to 21. Do they both say 29?",
             work=fr("Mariam says 29: " + pick("Yes", "No")) + fr("Yousef says 29: " + pick("Yes", "No")), a="Yes and yes. 29 is between 21 and 36, so both say it."),
    ],
    exit=[
        dict(wide=True, prompt="Count forwards. Complete the number track.", svg=trk([38, 39, None, None, 42], **T), work="", a="40, 41"),
        dict(wide=True, prompt="Write the number before 44 and the number after 32.", work=frs("Before 44: {B}", "After 32: {B}"), a="43 · 33"),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 1), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 1 · Count from 20 to 50"
L["guide_url"] = "https://drive.google.com/file/d/1V7yzkURAV8hY1NzO4pyVKWhDiawjE4kA/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Past 20 the count keeps the same 1 more, 1 less pattern, so we count forwards and backwards from 20 to 50: “The number after ___ is ___. The number before ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> keep going the same way through 30 and 40 (39, 40, 41). Thir-TEEN is not thir-TY; 14 is not 41.</div>
<h4>Key model</h4><p>A number track and the 21 to 50 hundred square; base 10 shows the number growing by 1 cube.</p>
<h4>Avoid</h4><p>Turning this into tens and ones (place value comes later). Turning around at a ten (40, 41 when counting back).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: count, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on to 20: 15, 16, 17, 18.</li><li>The number after 19 is 20.</li><li>Fourteen is 14, not 41.</li></ul>
<div class="dnm"><b>Gate:</b> if counting on and back to 20 is not fluent, stay here. Run the instructional assistant pre-teach: chant 0 to 20 and back, order shuffled 1 to 20 cards, find the hidden card.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>after</b> = the next number (1 more)</li><li><b>before</b> = the number just under (1 less)</li><li><b>forwards · backwards</b> = count on · count back (point up, point down)</li></ul>
<h4>Teacher words</h4><ul><li>“What number comes after ___?”</li><li>“Are we counting forwards or backwards?”</li><li>“After 29 comes ... keep going the same way.”</li></ul>
<h4>Routine</h4><p>Point to it, say it, move one box, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build 18 to 23 with base 10: one more cube each time.</li><li>Count on in 1s from 40 to 50.</li><li>Count back in 1s from 32.</li><li>Slow down at each ten.</li></ol>
<h4>Watch for</h4><ul><li><b>Back to 20 after 29:</b> “After 29 is 30. The count keeps growing.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to a box and says forwards or backwards. B says the next number. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says Dawood says 49:</b> “Dawood stops at 40. Is 49 before 40?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 1 to 50 grid on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count on and back from 20 to 50, and say the number before and after. Leave the both-ends track and Mariam and Yousef (★★★) until one-ended tracks are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>40, 41: counts on across 40.</li><li>43 and 33: before and after past 20.</li></ul>
<h4>Show call</h4><p>Show the track 36, 37, 38, 39, 14, 41, 42. “True or false? Which number is wrong?” (False: 14 should be 40.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The number after ___ is ___.” “The number before ___ is ___.” “I am counting forwards / backwards.”</p><h4>Support</h4><p>A 1 to 50 grid and a counter to move on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: touch and count each ball once, and count on from 10 in the second frame; find both numbers on a number track; trace each shape with a finger; build the trains with real cubes and lay real pencils side by side.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on to 20.", say="“Count on from 15.”", ell="Choral count with a finger on each box.", tier2="Use a 0 to 20 number line; hop one mark at a time.",
        watch="Starting again from 1. Response: “Start at 15. Say the next one.”"),
    _gd(point="After 19 comes 20.", say="“What comes after 19?”", ell="Frame: “After 19 comes 20.”", tier2="Fill two ten frames: 19, then one more makes 20.",
        watch="Saying 10 or 110. Response: “19, then two full tens: twenty.”", stuck="Gate: if this breaks, run the instructional assistant pre-teach chant to 20 and back first."),
    _gd(point="Teen numbers: say and write them the right way round.", say="“Four-TEEN. Which card?”", ell="Say “fourteen” and “forty-one” slowly side by side.", tier2="Build 14 with 1 ten and 4 ones.",
        watch="Circling 41. Response: “Fourteen is 1 ten and 4. Which card starts with 1?”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Each step forwards is 1 more; each step back is 1 less, right through 30 and 40.", ell="Pre-teach 3 words: after, before, forwards and backwards. Point up for forwards, down for backwards.",
                       student="“The number after ___ is ___. The number before ___ is ___.” Rehearse: choral, partner, on your own.",
                       tier2="Keep the 21 to 50 grid in front of students. Move a counter one box at a time.")
for p, g in zip(L["ido"], [
    _gd(point="1 more cube each step; ten ones make a new ten.", say="“1 more than 20 is 21.”", student="“The number after 20 is 21.”", ell="Chorus each number as a cube is added.",
        tier2="Add real cubes to a base 10 model.", watch="Writing 30 after 20. Response: “Add just 1 cube. 20, then 21.”"),
    _gd(point="Count backwards in 1s past 30.", say="“Keep going the same way: 30, 29.”", student="“The number before 30 is 29.”", ell="Point down while counting back.",
        tier2="Move a counter left one box each time on the 21 to 50 grid.", watch="Writing 31 after 30 (turns around). Response: “Backwards. 1 less than 30?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Work outwards from the numbers you know.", say="“Which numbers do we know?”", student="“The number before 19 is 18.”", ell="Frame: “Before ___ is ___.”",
        tier2="Cover the right half while filling the left.", watch="Starting at 1 and counting up. Response: “Start at 19. Step one box left.”"),
    _gd(point="Use the start and end of a count.", say="“Is 49 between 24 and 40?”", student="“Dawood says 29.”", ell="Teach “between” with two hands.",
        tier2="Find 24 and 40 on the grid; slide a finger from one to the other.", watch="Circling 49 or 19. Response: “Where does Dawood start? Where does Dawood stop?”"),
    _gd(point="Keep the same direction past a ten.", say="“Forwards or backwards?”", student="“Counting back, 39 comes after 40.”", ell="Point down for backwards.",
        tier2="Move a counter back on the grid: 43, 42, 41, 40, 39.", watch="Writing 41. Response: “Backwards means smaller. 1 less than 40?”"),
    _gd(point="Forty-one is 41, not 14.", say="“for-TY-one.”", student="“Forty-one is 41.”", ell="Stretch the endings: four-TEEN, for-TY.",
        tier2="Build 41 with base 10: 4 tens and 1.", watch="Circling 14. Response: “Forty: 4 tens. Which card starts with 4?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count forwards past 30.", ell="Say each number aloud as you write.", tier2="Use the 21 to 50 grid.", steps=["Start at 27.", "Count on: 28, 29.", "Slow down: 30, 31."],
        tell="“After 29 comes 30.”", watch="Writing 210 after 29. Response: “After 29 comes a new ten: thirty.”"),
    _gd(point="Count forwards to 50.", ell="Read the last box: fifty.", tier2="Cover all but the next box.", steps=["Start at 46.", "Count on: 47, 48, 49.", "Check: 50 is next."],
        tell="“Your last number must come before 50.”", watch="Writing 410. Response: “After 49 comes 50.”"),
    _gd(point="Count backwards.", ell="Point down: backwards.", tier2="Move a counter back on the grid.", steps=["Start at 27.", "1 less each box: 26, 25, 24, 23."],
        tell="“Backwards: the numbers get smaller.”", watch="Writing 28, 29 (turns around). Response: “Are we counting forwards or backwards?”"),
    _gd(point="★★ Fill both sides of a forwards track.", ell="Frame: “Before 41 is 40.”", tier2="Fill the right side first, then the left.", steps=["Before 41: 40.", "After 43: 44, 45."],
        tell="“Start from a number you know.”", watch="Writing 39 in the first box. Response: “Just 1 before 41.”"),
    _gd(point="★★ Fill both sides of a backwards track.", ell="Point down for backwards.", tier2="Read the track aloud first: 36, 35, 34.", steps=["The track counts back.", "The box left of 36 is 1 more: 37.", "Then 1 less each box: 33, 32."],
        tell="“Check which way the track goes.”", watch="Writing 35 in the first box. Response: “This track goes down. What is 1 more than 36?”"),
    _gd(point="★★ Before and after past 20.", ell="Frames: “Before 31 is ___.”", tier2="Use the grid: one box left, one box right.", steps=["Before 31: 30.", "After 47: 48.", "After 39: 40."],
        tell="“Before is 1 less. After is 1 more.”", watch="Writing 32 for before 31. Response: “Before means 1 less.”"),
    _gd(point="★★★ A backwards track with both ends missing.", ell="Say the track aloud, going down.", tier2="Cover all but one empty box at a time.", steps=["The track goes down: 24, 23.", "Left side: 25, 26, 27.", "Right side: 22, 21, 20."],
        tell="“Find 24 and step out both ways.”", watch="Writing 21, 22, 23 on the left. Response: “Which way does this track go?”", reveals="Works outwards in both directions. Skip if overloaded."),
    _gd(point="★★★ Direction does not change the numbers you say.", ell="Frame: “Yes, because 29 is between 21 and 36.”", tier2="Count both ways on the grid with a finger.", steps=["Is 29 between 21 and 36?", "Yes.", "Both say 29."],
        tell="“Forwards or backwards, you pass the same numbers.”", watch="Saying Yousef does not say 29. Response: “Count back from 36. Do you pass 29?”", reveals="Sees that counting back says the same numbers. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count on across 40.", reveals="40, 41. Students who write 14 or 310 need tomorrow's pre-teach.", ell="Read the numbers aloud.",
        tier2="Read aloud; allow the grid.", watch="Writing 14 for 40. Note it; do not correct during the exit ticket."),
    _gd(point="Say the number before and after.", reveals="43 and 33.", ell="Read “before” and “after” aloud with the gesture.",
        tier2="Read aloud; let them point on the grid.", watch="Swapping before and after (45, 31). Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("Count the apples.", group("apple", 9, s=44), "{B}"), "9", "Count the apples.", "Counting", "fluency"),
    Wm(wq("Circle the <b>taller</b> tower.", towers(6, 3)), "the 1st tower (6 cubes)", "Circle the taller tower.", "Height", "last term"),
    Wm(wq("Circle the row with <b>fewer</b>.", nc(two_rows(6, 4, r=16, gap=40))), "the bottom row (4)", "Circle the row with fewer counters.", "Compare groups", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=11, lo=10, hi=20, unit=42, fs=26), "{B}"), "11", "What number is the arrow on?", "Number line", "last week"),
]
HW = lambda *sh: {"k": "hundred", "window": [21, 50], "shade": list(sh)}
NT = lambda a, b, *hide: {"k": "numbertrack", "from": a, "to": b, "hide": list(hide)}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we count on from 15.", steps=["Say 15, 16, 17.", "Say the next number: 18.", "Write 18."], tools=[NT(15, 18, 18)]),
        dict(intro="In this problem we say the number after 19.", steps=["Say 19.", "Count on 1: 20.", "Write 20."], tools=[{"k": "tenframe", "count": 19, "frames": 2}]),
        dict(intro="In this problem we find fourteen.", steps=["Say four-TEEN slowly.", "Fourteen is 1 ten and 4 ones: 14.", "Circle 14."], tools=[{"k": "bundles", "tens": 1, "ones": 4}]),
    ],
    "ido": [
        dict(intro="In this problem we add 1 cube each time and count past 20.", steps=["Show 18. Add 1 cube: 19.", "Add 1 more: 2 tens, 20.", "Keep counting on: 21, 22, 23.", "Write 21, 22, 23."],
             tools=[{"k": "bundles", "tens": 2, "ones": 0}, NT(18, 23, 21, 22, 23)],
             point="Each cube is 1 more. 10 ones make a new ten, so after 19 comes 20, then the ones start again: 21, 22, 23."),
        dict(intro="In this problem we count backwards past 30.", steps=["Start at 32. Point down.", "Say 1 less each box: 31, 30.", "Keep going: 29, 28, 27.", "Write them."],
             tools=[NT(32, 27, 30, 29, 28, 27), HW(32, 31, 30, 29, 28, 27)], point="Counting backwards is 1 less each time. After 30 we keep going the same way: 29, because 30 is 3 tens and 29 is 2 tens and 9."),
    ],
    "wedo": [
        dict(intro="In this problem we start from the numbers we know.", steps=["Find 19, 20, 21.", "Count back from 19: 18, 17, 16, 15.", "Count on from 21: 22, 23, 24."], tools=[NT(15, 24, 15, 16, 17, 18, 22, 23, 24)]),
        dict(intro="In this problem Dawood counts from 24 to 40.", steps=["Find 24 and 40.", "Is each number between them?", "Circle 29 and 39."], tools=[HW(24, 29, 39, 40)]),
        dict(intro="In this problem Rami counts back from 43.", steps=["Point down: backwards.", "43, 42, 41, 40.", "Then 39, not 41.", "Write 39."], tools=[NT(43, 37)]),
        dict(intro="In this problem we find forty-one.", steps=["Say for-TY-one slowly.", "Forty-one is 4 tens and 1 one.", "Circle 41."], tools=[{"k": "bundles", "tens": 4, "ones": 1}]),
    ],
    "youdo": [
        dict(intro="In this problem we count forwards from 26.", tools=[NT(26, 31, 28, 29, 30, 31)]),
        dict(intro="In this problem we count forwards to 50.", tools=[NT(45, 50, 47, 48, 49)]),
        dict(intro="In this problem we count backwards from 28.", tools=[NT(28, 23, 26, 25, 24, 23)]),
        dict(intro="In this problem we fill both ends of a track.", tools=[NT(40, 45, 40, 44, 45)]),
        dict(intro="In this problem we fill a backwards track.", tools=[NT(37, 32, 37, 33, 32)]),
        dict(intro="In this problem we say the number before or after.", tools=[HW(30, 31, 47, 48, 39, 40)]),
        dict(intro="In this problem a backwards track has both ends missing.", tools=[NT(27, 20, 27, 26, 25, 22, 21, 20)]),
        dict(intro="In this problem Mariam and Yousef count different ways.", tools=[HW(21, 29, 36)]),
    ],
    "exit": [
        dict(intro="In this problem we count forwards across 40.", steps=["Say 38, 39.", "Next: 40, 41.", "Check: 42 comes next."], tools=[NT(38, 42, 40, 41)]),
        dict(intro="In this problem we say the number before and after.", steps=["Before 44: 1 less, 43.", "After 32: 1 more, 33."], tools=[HW(43, 44, 32, 33)]),
    ],
}, WARM4, "In this lesson we will count from 20 to 50. We will count forwards and backwards.",
   "Touch each apple once; stand 2 real towers side by side; match the counters in pairs; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: after, before, forwards and backwards.",
              point="After 20 the count keeps the same pattern: the ones go 1 to 9, then a new ten starts (29, 30)."))
# sheet order (yb18): half-width problems first so the kept ones pair up
L["wedo"] = [L["wedo"][i] for i in (1, 3, 0, 2)]

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw1)
from lessons import _gd


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)

B10 = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
add_support(L, {
    "prereq": [
        S(["Build 15 with a ten frame and 5.", "Add 1 counter: 16, 17, 18."], ["Draw the track 15 to 18.", "Hop 1 box each time."], "“Each step is 1 more.”", [NT(15, 18, 18)]),
        S(["Fill 2 ten frames to 19.", "Add 1 counter: 2 full frames, 20."], ["Draw 19 dots on 2 ten frames.", "Draw 1 more dot: 20."], "“1 more than 19 fills the second ten: 20.”", [{"k": "tenframe", "count": 19, "frames": 2}]),
        S(["Build 14: 1 ten rod and 4 cubes.", "Build 41: 4 rods and 1 cube. Compare."], ["Draw 1 long line and 4 dots for 14.", "Draw 4 long lines and 1 dot for 41."], "“Four-TEEN is 1 ten and 4. For-TY-one is 4 tens and 1.”", [B10(1, 4)]),
    ],
    "ido": [
        S(["Build 18 with rods and cubes.", "Add 1 cube at a time: 19, 20, 21, 22, 23.", "At 20, swap 10 cubes for a rod."], ["Draw the track 18 to 23.", "Hop 1 box each time. Say the number."],
          "“1 more cube each time. 10 ones make a new ten, then the ones start again: 21.”", [B10(1, 8), NT(18, 23, 21, 22, 23)]),
        S(["Build 32 with rods and cubes.", "Take 1 cube away each time: 31, 30, 29.", "At 30, swap a rod for 10 cubes."], ["Draw the track 32 down to 27.", "Hop back 1 box each time."],
          "“1 less each time. After 30 we keep going down: 29.”", [B10(3, 2), NT(32, 27, 30, 29, 28, 27)]),
    ],
    "wedo": [
        S(["Put a counter on 24 and one on 40 on a 21 to 50 grid.", "Slide a finger from 24 to 40.", "Put a cube on each card number you pass."], ["Shade 24 to 40 on the grid.", "Ring the card numbers inside the shading: 29, 39."],
          "“Dawood says only the numbers between 24 and 40.”", [{"k": "hundred", "window": [21, 50], "shade": list(range(24, 41))}]),
        S(["Build 41: 4 rods and 1 cube.", "Build 14: 1 rod and 4 cubes. Compare."], ["Draw 4 long lines and 1 dot.", "Write 41 under it."], "“Forty means 4 tens. Forty-one is 4 tens and 1.”", [B10(4, 1)]),
        S(["Lay number cards 15 to 24 face down; turn 19, 20, 21 up.", "Turn the cards one at a time, going out both ways."], ["Draw the track.", "Write 18 left of 19, 22 right of 21. Keep going."],
          "“Start from the numbers you know. Left is 1 less, right is 1 more.”", [{"k": "numcards", "from": 15, "to": 24, "hide": [15, 16, 17, 18, 22, 23, 24]}, NT(15, 24, 15, 16, 17, 18, 22, 23, 24)]),
        S(["Move a counter back on a 1 to 50 grid: 43, 42, 41, 40.", "Keep moving back: 39."], ["Draw the track 43 down to 38.", "Draw arrows going back each box."],
          "“Backwards means smaller each time. After 40 comes 39.”", [NT(43, 37)]),
    ],
    "youdo": [
        S(["Build 27 with rods and cubes.", "Add 1 cube each time: 28, 29.", "At 30, make a new rod: 30, 31."], ["Draw the track.", "Hop 1 box each time and write the number."], "“After 29 comes a new ten: 30.”", [B10(2, 7), NT(26, 31, 28, 29, 30, 31)]),
        S(["Put a counter on 46 on a grid.", "Move 1 box each time: 47, 48, 49, 50."], ["Draw the track 46 to 50.", "Hop 1 box each time."], "“Your last number is 1 less than 50: 49.”", [NT(45, 50, 47, 48, 49)]),
        S(["Build 28 with rods and cubes.", "Take 1 cube away each time: 27, 26, 25, 24, 23."], ["Draw the track going down.", "Hop back 1 box each time."], "“Backwards: 1 less each box.”", [B10(2, 8), NT(28, 23, 26, 25, 24, 23)]),
        S(["Lay number cards 41, 42, 43.", "Put the card that is 1 less at the start: 40.", "Put 44, 45 after 43."], ["Draw the track.", "Hop back from 41 and on from 43."], "“Before 41 is 40. After 43 is 44, 45.”", [NT(40, 45, 40, 44, 45)]),
        S(["Lay number cards 36, 35, 34 going down.", "The box before 36 is 1 more: 37.", "Then 33, 32."], ["Draw an arrow going down over the track.", "Write the numbers 1 less each box."], "“This track goes down. Look which way first.”", [NT(37, 32, 37, 33, 32)]),
        S(["Put a counter on 31 on a grid. Move 1 box back: 30.", "Put it on 47. Move 1 on: 48. On 39: 40."], ["Draw each number in a box.", "Draw a box before or after it with the answer."], "“Before is 1 less. After is 1 more.”", [{"k": "hundred", "window": [21, 50], "shade": [30, 31, 47, 48, 39, 40]}]),
        S(["Lay cards 24, 23 going down.", "Step back to the left: 25, 26, 27.", "Step on to the right: 22, 21, 20."], ["Draw a down arrow over the track.", "Fill left, then right."], "“Find 24 and step out both ways.”", [NT(27, 20, 27, 26, 25, 22, 21, 20)]),
        S(["Put counters on 21 and 36 on a grid.", "Slide a finger up, then back down. Stop on 29 both times."], ["Shade 21 to 36 on the grid.", "Ring 29: it is inside."], "“Forwards or backwards, you pass the same numbers.”", [{"k": "hundred", "window": [21, 50], "shade": list(range(21, 37))}]),
    ],
    "exit": [
        S(["Build 39 with rods and cubes.", "Add 1 cube: 4 rods, 40. Add 1 more: 41."], ["Draw the track 38 to 42.", "Hop 1 box each time."], "“After 39 comes a new ten: 40, then 41.”", [B10(3, 9), NT(38, 42, 40, 41)]),
        S(["Put a counter on 44. Move back 1: 43.", "Put it on 32. Move on 1: 33."], ["Draw 44 with a box before it.", "Draw 32 with a box after it."], "“Before is 1 less. After is 1 more.”", [{"k": "hundred", "window": [21, 50], "shade": [43, 44, 32, 33]}]),
    ],
})

L["warm4_guides"] = [
    WG("In this box we count the apples.", ["Touch each apple.", "Say one number for each apple.", "Write 9."], "The last number we say is how many: 9.",
       "Frame: “There are 9 apples.”", "Put a counter on each apple as you count.", "Counting an apple twice. Response: “Touch each apple once.”",
       [{"k": "objects", "kind": "apple", "n": 9}],
       S(["Put 9 counters in a line.", "Move each one as you count."], ["Draw 9 dots on a ten frame.", "Count: 9. 1 box is empty."], "“The last number tells how many.”", [{"k": "tenframe", "count": 9}])),
    WG("In this box we find the taller tower.", ["Both towers stand on the line.", "Look at the tops.", "Circle the higher one."], "Same base line, so the tower that goes higher is taller.",
       "Frame: “This tower is taller.”", "Build towers of 6 and 3 cubes.", "Circling the short tower. Response: “Which top is higher?”",
       [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "green"}, {"name": "B", "len": 3, "color": "yellow"}]}],
       S(["Build towers of 6 and 3 cubes on the table.", "Put a hand flat on each top."], ["Draw a line across each top.", "Ring the higher line."], "“Same floor. The higher top is taller.”",
         [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6}, {"name": "B", "len": 3}], "units": True}])),
    WG("In this box we find the row with fewer.", ["Match the counters in pairs.", "Find the row with counters left over.", "Circle the other row."], "Matching shows which row has fewer: 4 is fewer than 6.",
       "Frame: “The blue row has fewer.”", "Line up real counters 1 to 1.", "Circling the longer row. Response: “Fewer means not as many.”",
       [{"k": "compare", "a": 6, "b": 4}],
       S(["Make rows of 6 red and 4 blue counters.", "Match them 1 to 1.", "2 red have no partner."], ["Draw lines between pairs.", "Ring the row with no extra."], "“4 is fewer than 6.”", [{"k": "counters", "n": 6, "rows": 6}, {"k": "compare", "a": 6, "b": 4}])),
    WG("In this box we read a number line.", ["Find 10.", "Count on to the arrow: 11.", "Write 11."], "Each mark is 1 more than the mark before it.",
       "Frame: “The arrow is on 11.”", "Put a finger on 10 and hop 1 mark.", "Writing 10. Response: “Is the arrow on 10 or after it?”",
       [{"k": "numberline", "from": 10, "to": 20, "marks": [{"at": 11, "show": "?"}], "answer": 11}],
       S(["Lay a ten rod and 1 cube.", "Count: 10, 11."], ["Draw the line 10 to 20.", "Hop 1 mark from 10. Write 11."], "“1 mark after 10 is 11.”", [{"k": "numberline", "from": 10, "to": 20, "jumps": [[10, 11, "+1"]]}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "apple", "n": 9}, {"k": "countmat", "n": 9, "kind": "apple", "layout": "scatter"}, {"k": "tenframe", "count": 9}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "green"}, {"name": "B", "len": 3, "color": "yellow"}]}, {"k": "matchline", "a": 6, "b": 3, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [6, 3]}],
        [{"k": "compare", "a": 6, "b": 4}, {"k": "matchline", "a": 6, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [6, 4]}],
        [{"k": "numberline", "from": 10, "to": 20, "marks": [{"at": 11, "show": "?"}], "answer": 11}, {"k": "numbertrack", "from": 10, "to": 20}],
    ],
    "prereq": [
        [{"k": "numbertrack", "from": 15, "to": 18, "hide": [18]}, {"k": "numberline", "from": 15, "to": 18, "labels": "all", "marks": [{"at": 18, "show": "?", "answer": 18}]}, {"k": "numcards", "from": 15, "to": 18, "hide": [18]}],
        [{"k": "tenframe", "count": 19, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 19}, {"k": "cube", "n": 19}],
        [{"k": "bundles", "tens": 1, "ones": 4}, {"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 14, "frames": 2}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 20, "frames": 2}],
        [{"k": "numbertrack", "from": 32, "to": 27, "hide": [30, 29, 28, 27]}, {"k": "numberline", "from": 27, "to": 32, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}, {"at": 29, "show": "?", "answer": 29}, {"at": 28, "show": "?", "answer": 28}, {"at": 27, "show": "?", "answer": 27}]}, {"k": "numcards", "from": 27, "to": 32, "hide": [30, 29, 28, 27]}],
    ],
    "wedo": [
        [{"k": "hundred", "window": [21, 50], "shade": [24, 29, 39, 40]}, {"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [24, 29, 39, 40]}, {"k": "bundles", "tens": 2, "ones": 4}],
        [{"k": "bundles", "tens": 4, "ones": 1}, {"k": "base10", "a": 41, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 41, "frames": 5}],
        [{"k": "numbertrack", "from": 15, "to": 24, "hide": [15, 16, 17, 18, 22, 23, 24]}, {"k": "numberline", "from": 15, "to": 24, "labels": "all", "marks": [{"at": 15, "show": "?", "answer": 15}, {"at": 16, "show": "?", "answer": 16}, {"at": 17, "show": "?", "answer": 17}, {"at": 18, "show": "?", "answer": 18}, {"at": 22, "show": "?", "answer": 22}, {"at": 23, "show": "?", "answer": 23}, {"at": 24, "show": "?", "answer": 24}]}, {"k": "numcards", "from": 15, "to": 24, "hide": [15, 16, 17, 18, 22, 23, 24]}],
        [{"k": "numbertrack", "from": 43, "to": 37, "hide": []}, {"k": "numberline", "from": 37, "to": 43, "labels": "all"}, {"k": "numcards", "from": 37, "to": 43}],
    ],
    "youdo": [
        [{"k": "numbertrack", "from": 26, "to": 31, "hide": [28, 29, 30, 31]}, {"k": "numberline", "from": 26, "to": 31, "labels": "all", "marks": [{"at": 28, "show": "?", "answer": 28}, {"at": 29, "show": "?", "answer": 29}, {"at": 30, "show": "?", "answer": 30}, {"at": 31, "show": "?", "answer": 31}]}, {"k": "numcards", "from": 26, "to": 31, "hide": [28, 29, 30, 31]}],
        [{"k": "numbertrack", "from": 45, "to": 50, "hide": [47, 48, 49]}, {"k": "numberline", "from": 45, "to": 50, "labels": "all", "marks": [{"at": 47, "show": "?", "answer": 47}, {"at": 48, "show": "?", "answer": 48}, {"at": 49, "show": "?", "answer": 49}]}, {"k": "numcards", "from": 45, "to": 50, "hide": [47, 48, 49]}],
        [{"k": "numbertrack", "from": 28, "to": 23, "hide": [26, 25, 24, 23]}, {"k": "numberline", "from": 23, "to": 28, "labels": "all", "marks": [{"at": 26, "show": "?", "answer": 26}, {"at": 25, "show": "?", "answer": 25}, {"at": 24, "show": "?", "answer": 24}, {"at": 23, "show": "?", "answer": 23}]}, {"k": "numcards", "from": 23, "to": 28, "hide": [26, 25, 24, 23]}],
        [{"k": "numbertrack", "from": 40, "to": 45, "hide": [40, 44, 45]}, {"k": "numberline", "from": 40, "to": 45, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}, {"at": 44, "show": "?", "answer": 44}, {"at": 45, "show": "?", "answer": 45}]}, {"k": "numcards", "from": 40, "to": 45, "hide": [40, 44, 45]}],
        [{"k": "numbertrack", "from": 37, "to": 32, "hide": [37, 33, 32]}, {"k": "numberline", "from": 32, "to": 37, "labels": "all", "marks": [{"at": 37, "show": "?", "answer": 37}, {"at": 33, "show": "?", "answer": 33}, {"at": 32, "show": "?", "answer": 32}]}, {"k": "numcards", "from": 32, "to": 37, "hide": [37, 33, 32]}],
        [{"k": "hundred", "window": [21, 50], "shade": [30, 31, 47, 48, 39, 40]}, {"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [30, 31, 47, 48, 39, 40]}, {"k": "bundles", "tens": 3, "ones": 0}],
        [{"k": "numbertrack", "from": 27, "to": 20, "hide": [27, 26, 25, 22, 21, 20]}, {"k": "numberline", "from": 20, "to": 27, "labels": "all", "marks": [{"at": 27, "show": "?", "answer": 27}, {"at": 26, "show": "?", "answer": 26}, {"at": 25, "show": "?", "answer": 25}, {"at": 22, "show": "?", "answer": 22}, {"at": 21, "show": "?", "answer": 21}, {"at": 20, "show": "?", "answer": 20}]}, {"k": "numcards", "from": 20, "to": 27, "hide": [27, 26, 25, 22, 21, 20]}],
        [{"k": "hundred", "window": [21, 50], "shade": [21, 29, 36]}, {"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [21, 29, 36]}, {"k": "bundles", "tens": 2, "ones": 1}],
    ],
    "exit": [
        [{"k": "numbertrack", "from": 38, "to": 42, "hide": [40, 41]}, {"k": "numberline", "from": 38, "to": 42, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}, {"at": 41, "show": "?", "answer": 41}]}, {"k": "numcards", "from": 38, "to": 42, "hide": [40, 41]}],
        [{"k": "hundred", "window": [21, 50], "shade": [43, 44, 32, 33]}, {"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [43, 44, 32, 33]}, {"k": "bundles", "tens": 4, "ones": 3}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 9, "kind": "counter", "layout": "line"}, {"k": "tenframe", "count": 9}),
        ({"k": "cube", "towers": [6, 3]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 6, "color": "green"}, {"name": "B", "len": 3, "color": "yellow"}]}),
        ({"k": "compare", "a": 6, "b": 4}, {"k": "matchline", "a": 6, "b": 4, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}),
        ({"k": "bundles", "tens": 0, "ones": 1}, {"k": "numbertrack", "from": 10, "to": 20}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 15, "frames": 2}, {"k": "numbertrack", "from": 15, "to": 18}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "tenframe", "count": 19, "frames": 2}),
        ({"k": "bundles", "tens": 1, "ones": 4}, {"k": "dotcards", "n": 1, "layout": "line"}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 2, "ones": 0}, {"k": "numbertrack", "from": 18, "to": 23}),
        ({"k": "bundles", "tens": 3, "ones": 2}, {"k": "numbertrack", "from": 27, "to": 32}),
    ],
    "wedo": [
        ({"k": "numcards", "from": 20, "to": 51}, {"k": "numcards", "from": 23, "to": 41}),
        ({"k": "bundles", "tens": 4, "ones": 1}, {"k": "dotcards", "n": 4, "layout": "line"}),
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numbertrack", "from": 15, "to": 24, "hide": [15, 16, 17, 18, 22, 23, 24]}),
        ({"k": "numbertrack", "from": 43, "to": 37, "hide": []}, {"k": "numbertrack", "from": 38, "to": 43}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 2, "ones": 7}, {"k": "numbertrack", "from": 26, "to": 31, "hide": [28, 29, 30, 31]}),
        ({"k": "numbertrack", "from": 45, "to": 50, "hide": [47, 48, 49]}, {"k": "numbertrack", "from": 46, "to": 50}),
        ({"k": "bundles", "tens": 2, "ones": 8}, {"k": "numbertrack", "from": 28, "to": 23, "hide": [26, 25, 24, 23]}),
        ({"k": "numcards", "from": 40, "to": 45, "hide": [40, 44, 45]}, {"k": "numbertrack", "from": 40, "to": 45, "hide": [40, 44, 45]}),
        ({"k": "numcards", "from": 32, "to": 37, "hide": [37, 33, 32]}, {"k": "numbertrack", "from": 37, "to": 32, "hide": [37, 33, 32]}),
        ({"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [30, 31, 47, 48, 39, 40]}, {"k": "hundred", "window": [21, 50], "shade": [30, 31, 47, 48, 39, 40]}),
        ({"k": "numbertrack", "from": 27, "to": 20, "hide": [27, 26, 25, 22, 21, 20]}, {"k": "numberline", "from": 20, "to": 27, "labels": "all", "marks": [{"at": 27, "show": "?", "answer": 27}, {"at": 26, "show": "?", "answer": 26}, {"at": 25, "show": "?", "answer": 25}, {"at": 22, "show": "?", "answer": 22}, {"at": 21, "show": "?", "answer": 21}, {"at": 20, "show": "?", "answer": 20}]}),
        ({"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [21, 29, 36]}, {"k": "hundred", "window": [21, 50], "shade": [21, 29, 36]}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "numbertrack", "from": 38, "to": 42}),
        ({"k": "numberline", "from": 20, "to": 50, "labels": "all", "step": 1, "marks": [43, 44, 32, 33]}, {"k": "hundred", "window": [21, 50], "shade": [43, 44, 32, 33]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'objects', 'kind': 'apple', 'n': 9}),
        dict(mode='point', prompt='Point to the taller tower.', at=1, correct_when='Points to the 1st tower (6 cubes)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 6, 'color': 'green'}, {'name': 'B', 'len': 3, 'color': 'yellow'}]}),
        dict(mode='point', prompt='Point to the row with fewer.', at='bottom', correct_when='Points to the bottom row (4)', tool={'k': 'compare', 'a': 6, 'b': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[10, 11, 12], answer=11, correct_when='Points to or taps 11: 11', tool={'k': 'numberline', 'from': 10, 'to': 20, 'marks': [{'at': 11, 'show': '?'}], 'answer': 11}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[17, 18, 19], answer=18, correct_when='Shows the 18 card: 18', tool={'k': 'numbertrack', 'from': 15, 'to': 18, 'hide': [18]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[19, 20, 21], answer=20, correct_when='Points to or taps 20: 20', tool={'k': 'tenframe', 'count': 19, 'frames': 2}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[41, 14], answer=14, correct_when='Points to or taps 14: 14', tool={'k': 'bundles', 'tens': 1, 'ones': 4}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the numbers.', frame='21, 22, ___.', correct_when='Says it (or points while the adult says it): 21, 22, 23. The number after 20 is 21.', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
        dict(mode='say', prompt='Say the numbers.', frame='30, 29, 28, ___.', correct_when='Says it (or points while the adult says it): 30, 29, 28, 27. The number before 30 is 29.', tool={'k': 'numbertrack', 'from': 32, 'to': 27, 'hide': [30, 29, 28, 27]}),
    ],
    "wedo": [
        dict(mode='tap', card='number', prompt='Point to the numbers Dawood says.', choices=[49, 29, 19, 39], answers=[29, 39], correct_when='Points to 29, 39', tool={'k': 'hundred', 'window': [21, 50], 'shade': [24, 29, 39, 40]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[40, 41, 42], answer=41, correct_when='Points to or taps 41: 41', tool={'k': 'bundles', 'tens': 4, 'ones': 1}),
        dict(mode='say', prompt='Say the numbers.', frame='15, 16, 17, 18 · 22, 23, ___', correct_when='Says it (or points while the adult says it): 15, 16, 17, 18 · 22, 23, 24', tool={'k': 'numbertrack', 'from': 15, 'to': 24, 'hide': [15, 16, 17, 18, 22, 23, 24]}),
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Rami turns around at 40 and counts forwards. Counting back, 40 then 39.', tool={'k': 'numbertrack', 'from': 43, 'to': 37, 'hide': []}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the numbers.', frame='28, 29, 30, ___', correct_when='Says it (or points while the adult says it): 28, 29, 30, 31', tool={'k': 'numbertrack', 'from': 26, 'to': 31, 'hide': [28, 29, 30, 31]}),
        dict(mode='say', prompt='Say the numbers.', frame='47, 48, ___', correct_when='Says it (or points while the adult says it): 47, 48, 49', tool={'k': 'numbertrack', 'from': 45, 'to': 50, 'hide': [47, 48, 49]}),
        dict(mode='say', prompt='Say the numbers.', frame='26, 25, 24, ___', correct_when='Says it (or points while the adult says it): 26, 25, 24, 23', tool={'k': 'numbertrack', 'from': 28, 'to': 23, 'hide': [26, 25, 24, 23]}),
        dict(mode='say', prompt='Say the numbers.', frame='40 · 44, ___', correct_when='Says it (or points while the adult says it): 40 · 44, 45', tool={'k': 'numbertrack', 'from': 40, 'to': 45, 'hide': [40, 44, 45]}),
        dict(mode='say', prompt='Say the numbers.', frame='37 · 33, ___', correct_when='Says it (or points while the adult says it): 37 · 33, 32', tool={'k': 'numbertrack', 'from': 37, 'to': 32, 'hide': [37, 33, 32]}),
        dict(mode='say', prompt='Say the numbers.', frame='30 · 48 · ___', correct_when='Says it (or points while the adult says it): 30 · 48 · 40', tool={'k': 'hundred', 'window': [21, 50], 'shade': [30, 31, 47, 48, 39, 40]}),
        dict(mode='say', prompt='Say the answer.', frame='27, 26, 25 · 22, 21, ___', correct_when='Says it (or points while the adult says it): 27, 26, 25 · 22, 21, 20', tool={'k': 'numbertrack', 'from': 27, 'to': 20, 'hide': [27, 26, 25, 22, 21, 20]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: will they both say 29?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes and yes. 29 is between 21 and 36, so both say it.', tool={'k': 'hundred', 'window': [21, 50], 'shade': [21, 29, 36]}),
    ],
    "exit": [
        dict(mode='say', prompt='Say the numbers.', frame='40, ___', correct_when='Says it (or points while the adult says it): 40, 41', tool={'k': 'numbertrack', 'from': 38, 'to': 42, 'hide': [40, 41]}),
        dict(mode='say', prompt='Say the numbers.', frame='43 · ___', correct_when='Says it (or points while the adult says it): 43 · 33', tool={'k': 'hundred', 'window': [21, 50], 'shade': [43, 44, 32, 33]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
_ON = "Reteach the prerequisite: count on to 20. Chant 10 to 20 along a track, pointing to each box."
_TN = "Reteach the prerequisite: a new ten. Build 29 with rods and cubes, add 1 cube: 10 cubes make a rod, 30."
_BK = "Reteach the prerequisite: count back from 20. Chant 20 to 10 along a track, pointing to each box."
# decision 7: a partly worked We Do 1 (the I Do 1 type): count forwards 38, 39, 40, 41 are done across the ten; students write 42
add_problem(L, "wedo", dict(prompt="Count forwards. Complete the number track.", svg=trk([38, 39, 40, 41, None], **T), a="42",
                            notes="Partly worked: 38, 39, 40, 41 are written, across the ten. Students write the last number, 42."),
            dict(intro="In this problem we finish the last step.", point="1 more each time: 38, 39, then a new ten, 40, 41. The next number is 42.",
                 steps=["Read the track together: 38, 39, 40, 41.", "Point to the empty box: 1 more than 41.", "Students write 42."],
                 say="“38, 39, 40, 41. What comes next?”", student="“The number after 41 is 42.”", ell="Frame: “The number after 41 is ___.”",
                 tier2="Build 41 with 4 rods and 1 cube. Add 1 cube.", watch="Writing 50 or 32. Response: “1 more. Say it: 41, 42.”",
                 stuck=_ON, tools=[NT(38, 42, 42), HW(38, 39, 40, 41, 42)]),
            S(["Build 41 with 4 rods and 1 cube.", "Add 1 cube: 42."], ["Draw the track 38 to 42.", "Hop 1 box: write 42."], "“After 41 comes 42.”", [B10(4, 1), NT(38, 42, 42)]),
            best=[{"k": "numbertrack", "from": 38, "to": 42, "hide": [42]}, {"k": "hundred", "window": [21, 50], "shade": [38, 39, 40, 41]}, B10(4, 1)],
            tools=(B10(4, 1), {"k": "numbertrack", "from": 38, "to": 42, "hide": [42]}),
            nopencil=dict(mode='say', prompt='Say the number.', frame='___', correct_when='Says it (or points while the adult says it): 42', tool={'k': 'numbertrack', 'from': 38, 'to': 42, 'hide': [42]}),
            at=0)
# decision 7: 3 ★ problems of one type in a row (count forwards, complete the track): 26 and 45, and a new 33 to 38
add_problem(L, "youdo", dict(stars=1, prompt="Count forwards. Complete the number track.", svg=trk([33, 34, None, None, None, None], **T), a="35, 36, 37, 38"),
            dict(intro="In this problem we count forwards from 33.", point="★ 1 more each time: 35, 36, 37, 38.", steps=["Say 33, 34.", "Count on 1 each box.", "Write 35, 36, 37, 38."],
                 tell="“1 more each time.”", ell="Frame: “The number after 34 is 35.”", tier2="Build 34 with rods and cubes; add 1 cube each time.",
                 watch="Writing 44 (10 more). Response: “1 more, not 10 more.”", stuck=_ON, tools=[NT(33, 38, 35, 36, 37, 38)]),
            S(["Build 34 with 3 rods and 4 cubes.", "Add 1 cube each time: 35, 36, 37, 38."], ["Draw the track.", "Hop 1 box each time and write the number."], "“1 more each time: 35, 36, 37, 38.”",
              [B10(3, 4), NT(33, 38, 35, 36, 37, 38)]),
            best=[{"k": "numbertrack", "from": 33, "to": 38, "hide": [35, 36, 37, 38]}, {"k": "hundred", "window": [21, 50], "shade": [33, 34]}, B10(3, 4)],
            tools=(B10(3, 4), {"k": "numbertrack", "from": 33, "to": 38, "hide": [35, 36, 37, 38]}),
            nopencil=dict(mode='say', prompt='Say the numbers.', frame='35, 36, 37, ___', correct_when='Says it (or points while the adult says it): 35, 36, 37, 38',
                          tool={'k': 'numbertrack', 'from': 33, 'to': 38, 'hide': [35, 36, 37, 38]}),
            at=2)
fill_teacher(L, {
    "prereq": [(None, _ON), (None, None), (None, "Reteach the prerequisite: teen numbers. Say four-TEEN and match it to 14 on a track.")],
    "ido": [(None, _TN), (None, _BK)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: between. Find 24 and 40 on the hundred square; point to the numbers between."),
             (None, "Reteach the prerequisite: 4 tens and 1 more. Build 41 with 4 rods and 1 cube."), (None, _ON), (None, _BK)],
    "youdo": [(None, _TN), (None, _ON), (None, None), (None, _BK), (None, _ON), (None, _BK), (None, _TN), (None, _BK),
              (None, "Reteach the prerequisite: between. Point to 21 and 36 on the hundred square; is 29 between?")],
    "exit": [("“Read it yourself. 1 more each time.”", _TN), ("“Read it yourself. Before, then after.”", _BK)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “count forwards” tracks
