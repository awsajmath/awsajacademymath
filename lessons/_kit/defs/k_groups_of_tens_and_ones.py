"""Kindergarten · Groups of tens and ones.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 4 teaching slides, worksheet, TA pre-teach, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: numbers to 50.
Pictures are our own: full ten frames and loose counters, packs of 10 pencils, tens rods and ones cubes, and drawing
boxes for base 10. Year build yb01."""
import svg
from lessons import _gd
from defs._k_w09 import tfn, trk, rods
from defs._k_w10 import draw_box
from defs._yb01 import (w4, wpics, wshape, wcmp, tens_ones, pencil_packs, group, vis, big, fr, frs, beside)

T = dict(cell=62, h=58, fs=27)
TO = fr("There are {B} tens and {B} ones.")
TOT = fr("The number is {B}.")
DRAW = draw_box(440, 170)

W4, WARM = w4([
    wpics("ball", 6, "balls"),
    wshape("circle", ("square", "tri", "circle"), "the circle (on the right)"),
    wcmp("bigger", [18, 13], 18),
    dict(q=f'Find the whole.{vis(svg.part_whole(None, [3, 2], r=30))}', a="5", slide="The parts are 3 and 2. Find the whole.", strand="Part-whole", when="last week"),
])

L = dict(
    id="K_Groups_of_tens_and_ones", warm_h=30, check_h=48,
    tools=["bundles", "rod", "cube", "tenframe", "pvchart"],
    grade="Kindergarten",
    title="Groups of tens and ones",
    ican="I can count groups of tens and ones and say the number.",
    ccss="K.NBT.A.1, 1.NBT.B.2",
    wrm="WRM Year 1 · Spring Block 3 · Step 4",
    warm_domains=["Counting", "Shape", "Compare", "Part-whole"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Count the counters.{vis(tfn(14, cell=22))}{big("{B}")}', a="14", slide="Count the counters."),
        dict(q=f'Count forwards.{vis(trk([37, 38, 39, None], **T))}', a="40", slide="Count forwards: 37, 38, 39, ___"),
        dict(q=f'Count in 10s.{vis(rods(5, s=14, gap=6))}{big("{B}")}', a="50", slide="5 tens. Count in 10s."),
    ],
    intro=dict(
        vocab=[("tens", "groups of 10"), ("ones", "single ones, not in a 10"), ("total", "how many altogether")],
        svg=tens_ones(3, 5, s=24),
        rule="Count the tens first: 10, 20, 30. Then count on the ones: 31, 32 … 35.",
        stem="There are ___ tens and ___ ones. There are ___ in total.",
    ),
    ido=[
        dict(prompt="Count the counters. Complete the sentences.", svg=tfn(46, cell=24),
             work=TO + TOT, a="4 tens and 6 ones. The number is 46.",
             notes="A full ten frame is 1 ten. Count the tens: 10, 20, 30, 40. Count on the ones: 41 … 46."),
        dict(prompt="Count the pencils. Complete the sentences.", svg=pencil_packs(2, 8),
             work=TO + TOT, a="2 tens and 8 ones. The number is 28.",
             notes="Each pack says 10. Count the packs: 10, 20. Count on: 21 … 28."),
        dict(prompt="Count the tens and ones. Complete the sentences.", svg=tens_ones(4, 7),
             work=TO + TOT, a="4 tens and 7 ones. The number is 47.",
             notes="A rod is 1 ten. Count the rods: 10, 20, 30, 40. Count on the cubes: 41 … 47."),
    ],
    wedo=[
        dict(prompt="Count the counters. Complete the sentences.", svg=tfn(35, cell=24),
             work=TO + TOT, a="3 tens and 5 ones. The number is 35.",
             notes="Count the full frames in 10s: 10, 20, 30. Count on: 31 … 35."),
        dict(prompt="Kim has these tens. Ron has these ones. Find the number they make.",
             svg=svg.side_by_side(tfn(20, cell=24), group("counter", 3, s=40, per=3), gap=50),
             work=TOT, a="23 (2 tens and 3 ones)",
             notes="Kim: 2 tens, 20. Ron: 3 ones. 20 and 3 make 23."),
        dict(prompt="Count the tens and ones. Write how many.", svg=tens_ones(1, 8),
             work=fr("{B} ten {B} ones") + TOT, a="1 ten 8 ones. The number is 18.",
             notes="1 rod is 1 ten. Count the cubes: 8 ones. 1 ten is 10. Count on 8 ones: 11 … 18."),
        dict(prompt="Draw tens and ones to show 23.", svg=DRAW,
             work=TO, a="2 tens (rods) and 3 ones (cubes). 2 tens and 3 ones.",
             notes="23: 2 tens and 3 ones. Draw 2 long rods, then 3 small squares."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tens and ones. Complete the sentences.", svg=tens_ones(2, 5),
             work=TO + TOT, a="2 tens and 5 ones. The number is 25."),
        dict(stars=1, prompt="Count the counters. Complete the sentences.", svg=tfn(34, cell=24),
             work=TO + TOT, a="3 tens and 4 ones. The number is 34."),
        dict(stars=1, prompt="Count the pencils. Complete the sentences.", svg=pencil_packs(1, 6),
             work=TO + TOT, a="1 ten and 6 ones. The number is 16."),
        dict(stars=2, prompt="Complete. The ones come first.", work=fr("3 ones and 4 tens = {B}"),
             a="43"),
        dict(stars=2, prompt="Complete.", work=fr("{B} = 3 tens and 9 ones"),
             a="39"),
        dict(stars=2, prompt="Draw tens and ones to show 41.", svg=DRAW,
             work=TO, a="4 tens (rods) and 1 one (cube)."),
        dict(stars=3, prompt="Complete. Use the picture to help.", svg=tens_ones(2, 10),
             work=fr("2 tens and 10 ones = {B}"), a="30. 10 ones make 1 more ten: 3 tens."),
        dict(stars=3, prompt="Fay has these tens. Ben has 9 ones. Find the number they make.", svg=rods(2, s=18, gap=8),
             work=TOT, a="29 (2 tens and 9 ones)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete. The ones come first.", work=fr("4 ones and 2 tens = {B}"), a="24"),
        dict(wide=True, prompt="Draw tens and ones to show 32.", svg=DRAW, work=TO, a="3 tens (rods) and 2 ones (cubes)."),
    ],
)
L["student_intro"] = "In this lesson we will count groups of tens and ones. We count the tens first, then the ones."

# ---------- Guide D (Y1 Spr B3 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 4 · Groups of tens and ones"
L["guide_url"] = "https://drive.google.com/file/d/1w1J1mGVj94bGKK_yyuPdbTAGAX3acBju/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A number is made of tens and ones: count the tens first, then count on the ones: “There are ___ tens and ___ ones. There are ___ in total.”</p>
<div class="dnm"><b>Do not miss:</b> a full ten frame, a pack of 10 or a rod is 1 ten: say “10” for it, do not count by ones. When the ones are written first (4 ones and 2 tens), the tens still go first in the number: 24.</div>
<h4>Key model</h4><p>Full ten frames, packs of 10, base 10 rods and cubes.</p>
<h4>Avoid</h4><p>Partitioning with a part-whole model (next step). Numbers above 50.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: counting (fluency), shape (last term), compare (last month), part-whole (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count 14 counters on 2 ten frames.</li><li>Count on past a ten: 37, 38, 39, 40.</li><li>Count in 10s: 5 tens is 50.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 10s to 50 is not secure, practice it with rods first (TA pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = groups of 10</li><li><b>ones</b> = single ones, not in a 10</li><li><b>total</b> = how many altogether</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens? Count them in 10s.”</li><li>“How many ones? Count on.”</li><li>“How many in total?”</li></ul>
<h4>Routine</h4><p>Count the tens, count on the ones, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show full ten frames: each is 1 ten.</li><li>Count the tens in 10s.</li><li>Count on the ones.</li><li>Say the stem and the total.</li><li>Same with packs of 10 and rods.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every counter in 1s:</b> “A full frame is 10. Say 10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A makes a number with rods and cubes. Partner B says “There are ___ tens and ___ ones. There are ___ in total.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Writes the digits in the order given (4 ones and 2 tens = 42):</b> “Tens first: 2 tens is 20, then 4 ones: 24.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods, cubes and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count tens, count on ones, write the number. Leave 10 ones exchanged for a ten and the Fay problem until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 ones and 2 tens = 24. Shows: counts tens first even when the ones are written first.</li><li>Draw 32: 3 rods and 2 cubes. Shows: builds tens and ones from a number.</li></ul>
<h4>Show call</h4><p>“Jo says 3 tens and 6 ones is 63. Do you agree?” (No: 3 tens is 30, and 6 more is 36.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens and ___ ones. There are ___ in total.”</p><h4>Support</h4><p>Rods and cubes, ten frames and bundles of 10 straws.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is bigger.”",
    tier2="Touch each ball once; trace each shape; find both numbers on a number track; put 3 and 2 counters together.")
BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the counters on 2 ten frames.", steps=["The full frame is 10.", "Count on: 11, 12, 13, 14.", "Write 14."], tools=[{"k": "tenframe", "count": 10, "count2": 4}],
        point="A full ten frame is 10: count on from 10.", ell="Frame: “There are 14 counters.”", tier2="Touch each counter on the second frame.",
        watch="Counting all from 1 and losing count. Response: “The full frame is 10. Count on.”"),
    _gd(intro="In this problem we count forwards past 39.", steps=["Read 37, 38, 39.", "The number after 39 is 40.", "Write 40."], tools=[{"k": "numbertrack", "from": 37, "to": 40, "hide": [40]}],
        point="After 39 comes a new ten: 40.", ell="Frame: “After 39 comes 40.”", tier2="Use a hundred square.",
        watch="Writing 310. Response: “After 39 comes forty.”"),
    _gd(intro="In this problem we count 5 tens in 10s.", steps=["Touch each rod.", "Say 10, 20, 30, 40, 50.", "Write 50."], tools=[BU(5, 0)],
        point="Count tens in 10s: each rod is 10.", ell="Choral count in 10s.", tier2="Slide a finger along each rod: “10.”",
        watch="Writing 5. Response: “Each rod is 10. Count in 10s.”",
        stuck="Gate: if counting in 10s is not secure, practice with rods first."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: tens, ones, total.",
                       point="A ten is 10 ones in one group, so we count it as 10. Tens first, then ones, gives the total fast.",
                       ell="Pre-teach 3 words with rods and cubes: hold a rod, “ten”; hold a cube, “one”.",
                       student="“There are ___ tens and ___ ones. There are ___ in total.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: bundle 10 straws with a band, then count bundles and loose straws.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem 4 full ten frames and 6 more.",
        steps=["Each full frame is 1 ten.", "Count the tens: 10, 20, 30, 40.", "Count on the ones: 41 … 46.", "Write 4, 6 and 46."],
        tools=[BU(4, 6), PV(46)],
        point="A full ten frame is a ten: 4 tens is 40, and 6 ones more is 46.", say="“How many full frames? Count them in 10s.”", student="“There are 4 tens and 6 ones. There are 46 in total.”",
        ell="Point to each frame: “ten”; each loose counter: “one”.", tier2="Cover the ones; count the tens; uncover.",
        watch="Counting every counter by 1s. Response: “A full frame is 10. Say 10.”"),
    _gd(intro="In this problem packs of 10 pencils and some single pencils.",
        steps=["Each pack has 10.", "Count the packs: 10, 20.", "Count on the single pencils: 21 … 28.", "Write 2, 8 and 28."],
        tools=[BU(2, 8), PV(28)],
        point="The pack holds 10, so we do not open it: we count it as 10.", say="“The pack says 10. Count the packs in 10s.”", student="“There are 2 tens and 8 ones. There are 28 in total.”",
        ell="Teach “pack”: a group of 10 with a band.", tier2="Bundle real pencils or straws in 10s.",
        watch="Counting a pack as 1. Response: “The label says 10.”"),
    _gd(intro="In this problem rods and cubes: 4 tens and 7 ones.",
        steps=["Each rod is 1 ten.", "Count the rods: 10, 20, 30, 40.", "Count on the cubes: 41 … 47.", "Write 4, 7 and 47."],
        tools=[BU(4, 7), PV(47)],
        point="A rod is 10 cubes joined: 1 ten.", say="“Tens first, then ones.”", student="“There are 4 tens and 7 ones. There are 47 in total.”",
        ell="Long hand for a rod, 1 finger for a cube.", tier2="Lay real rods and cubes on the picture.",
        watch="Writing 74. Response: “Tens first: 4 tens is 40.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 3 full ten frames and 5 more.",
        steps=["Count the full frames in 10s: 10, 20, 30.", "Count on: 31 … 35.", "Write 3, 5 and 35."],
        tools=[BU(3, 5), PV(35)],
        point="Tens first, then ones.", say="“How many tens? How many ones?”",
        ell="Partners say the stem together.", tier2="Real ten frames and counters.",
        watch="Writing 8 (3 + 5). Response: “Each frame is 10, not 1.”"),
    _gd(intro="In this problem Kim has 2 tens. Ron has 3 ones.",
        steps=["Kim's tens: 2 full frames, 20.", "Ron's ones: 3.", "20 and 3 make 23.", "Write 23."],
        tools=[BU(2, 3), PV(23)],
        point="Tens and ones together make one number.", say="“What do Kim's tens make? Add Ron's ones.”",
        ell="Frame: “The number is 23.”", tier2="Put 2 rods and 3 cubes together.",
        watch="Writing 5. Response: “Kim has 2 tens: 20, not 2.”"),
    _gd(intro="In this problem we see 1 ten rod and 8 cubes. This is a test question.",
        steps=["Point to the rod. Count its cubes: 10. It is 1 ten.", "Write 1 in the ten box.",
               "Count the loose cubes: 8. Write 8 in the ones box.", "1 ten is 10. Count on 8: 11 … 18. Write 18."],
        tools=[BU(1, 8), PV(18)],
        point="A teen number is 1 ten and some ones. The rod is 10 cubes stuck together, so it counts as 1 ten.",
        say="“How many tens? How many ones? How do you know the rod is 10?”",
        student="“1 ten 8 ones. The number is 18.”",
        ell="Long arm for “ten”, one finger for “one”. Frame: “___ ten ___ ones.”",
        tier2="Build 1 rod of 10 cubes and 8 loose cubes. Count the rod cube by cube once, then say “1 ten”.",
        watch="Writing 9 (the rod as 1). Response: “Count the cubes in the rod. It is 1 ten, and 1 ten is 10.”"),
    _gd(intro="In this problem we draw 23 with tens and ones.",
        steps=["23 is 2 tens and 3 ones.", "Draw 2 long rods.", "Draw 3 small squares.", "Write 2 and 3."],
        tools=[BU(2, 3), PV(23)],
        point="Draw a rod for each ten and a square for each one.", say="“How many tens in 23? How many ones?”",
        ell="Frame: “23 is 2 tens and 3 ones.”", tier2="Build it with rods and cubes first, then draw.",
        watch="Drawing 23 squares. Response: “Draw a rod for each 10.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem 2 rods and 5 cubes.", point="Count tens, then ones.",
        steps=["Count the rods: 10, 20.", "Count on the cubes: 21 … 25.", "Write 2, 5 and 25."], tools=[BU(2, 5), PV(25)],
        tell="“A rod is 10. Say 10.”", ell="Frame: “There are 2 tens and 5 ones.”", tier2="Real rods and cubes.",
        watch="Writing 7. Response: “Each rod is 10.”"),
    _gd(intro="In this problem 3 full ten frames and 4 more.", point="Full frames are tens.",
        steps=["Count the full frames: 10, 20, 30.", "Count on: 31 … 34.", "Write 3, 4 and 34."], tools=[BU(3, 4), PV(34)],
        tell="“Only full frames are tens.”", ell="Frame: “The number is 34.”", tier2="Cover the ones; count the tens.",
        watch="Counting the last frame as a ten. Response: “Is it full?”"),
    _gd(intro="In this problem 1 pack of 10 and 6 pencils.", point="1 pack is 1 ten.",
        steps=["The pack is 10.", "Count on 6: 11 … 16.", "Write 1, 6 and 16."], tools=[BU(1, 6), PV(16)],
        tell="“Do not open the pack. It is 10.”", ell="Frame: “1 ten and 6 ones.”", tier2="Bundle 10 straws; add 6.",
        watch="Writing 7. Response: “The pack is 10, not 1.”"),
    _gd(intro="In this problem the ones come first: 3 ones and 4 tens.", point="★★ Tens still go first in the number: 4 tens is 40, and 3 more.",
        steps=["Find the tens: 4 tens, 40.", "Find the ones: 3.", "40 and 3 make 43.", "Write 43."], tools=[BU(4, 3), PV(43)],
        tell="“Look for the tens first, even if they are written last.”", ell="Underline the word “tens”.", tier2="Build 4 rods and 3 cubes.",
        watch="Writing 34. Response: “How many tens? Write the tens first.”"),
    _gd(intro="In this problem ___ = 3 tens and 9 ones.", point="★★ The box can come first: it is still the number.",
        steps=["3 tens is 30.", "Count on 9: 31 … 39.", "Write 39."], tools=[BU(3, 9), PV(39)],
        tell="“= means is equal to. The box is the number.”", ell="Read: “___ is equal to 3 tens and 9 ones.”", tier2="3 rods and 9 cubes.",
        watch="Writing 12. Response: “3 tens is 30.”"),
    _gd(intro="In this problem we draw 41.", point="★★ 41 is 4 tens and 1 one.",
        steps=["41 is 4 tens and 1 one.", "Draw 4 rods.", "Draw 1 square.", "Write 4 and 1."], tools=[BU(4, 1), PV(41)],
        tell="“Draw a rod for each ten.”", ell="Frame: “41 is 4 tens and 1 one.”", tier2="Build it first, then draw.",
        watch="Drawing 1 rod and 4 squares. Response: “Which digit tells the tens?”"),
    _gd(intro="In this problem 2 tens and 10 ones.", point="★★★ 10 ones make another ten: 3 tens, 30.", reveals="Sees 10 ones as a ten. Skip if overloaded.",
        steps=["Count the rods: 10, 20.", "10 cubes make 1 more ten: 30.", "Write 30."], tools=[BU(2, 10), PV(30)],
        tell="“Can you make another ten from the ones?”", ell="Frame: “10 ones make 1 ten.”", tier2="Line up 10 cubes next to a rod.",
        watch="Writing 210. Response: “10 ones is another ten. Count in 10s.”"),
    _gd(intro="In this problem Fay has 2 tens and Ben has 9 ones.", point="★★★ Join tens and ones into one number.", reveals="Combines tens and ones. Skip if overloaded.",
        steps=["Fay's tens: 2 rods, 20.", "Ben's ones: 9.", "20 and 9 make 29.", "Write 29."], tools=[BU(2, 9), PV(29)],
        tell="“Count Fay's tens first. Then count on Ben's ones.”", ell="Frame: “The number is 29.”", tier2="2 rods and 9 cubes.",
        watch="Writing 11. Response: “Fay has 2 tens: 20.”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem 4 ones and 2 tens.", steps=["Find the tens: 2 tens, 20.", "Find the ones: 4.", "Write 24."], tools=[BU(2, 4)],
        point="Tens first, even when the ones are written first.", reveals="24. Students who write 42 follow the written order.", ell="Read the question aloud.",
        tier2="Read aloud; allow rods and cubes.", watch="Writing 42. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we draw 32.", steps=["32 is 3 tens and 2 ones.", "Draw 3 rods and 2 squares.", "Write 3 and 2."], tools=[BU(3, 2)],
        point="Build tens and ones from a number.", reveals="3 rods and 2 cubes. Students who draw 2 rods and 3 cubes swap the places.",
        ell="Read aloud: “Draw 32.”", tier2="Read aloud; allow real rods and cubes.", watch="Drawing 32 squares. Note it for tomorrow."),
]): p["guide"] = g
# yb01: beside(L) left out: it drops the picture from the I Do / We Do / You Do slides

# ---------- CCSS test gap (K NBT test Q1): ten rod + cubes, "___ ten ___ ones" (branch tgaps) ----------
_p = dict(stars=1, prompt="Count the tens and ones. Write how many.", svg=tens_ones(1, 6),
          work=fr("{B} ten {B} ones") + TOT, a="1 ten 6 ones. The number is 16.",
          guide=_gd(intro="In this problem we see 1 ten rod and 6 cubes.",
              point="The rod is 10 cubes joined, so it is 1 ten. The loose cubes are ones. 1 ten and 6 ones is 16.",
              steps=["Count the rods: 1 ten.", "Count the loose cubes: 6 ones.", "Write 1 and 6.", "Count on from 10: 11 … 16. Write 16."],
              tools=[BU(1, 6), PV(16)], tell="“Tens first, then ones.”",
              ell="Frame: “1 ten 6 ones. The number is 16.”", tier2="Real rod and 6 cubes. Touch each cube as you count on.",
              watch="Writing 7. Response: “The rod is 10, not 1. Count on from 10.”"))
L["youdo"].insert(1, _p)
