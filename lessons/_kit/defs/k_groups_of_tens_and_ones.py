"""Kindergarten · Groups of tens and ones.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 4 teaching slides, worksheet, instructional assistant pre-teach, true or false,
answers and its Guide D teaching guide (Curriculum Hub). Kindergarten support-block lesson: numbers to 50.
Pictures are our own: full ten frames and loose counters, packs of 10 pencils, tens rods and ones cubes, and drawing
boxes for base 10. Year build yb01."""
import svg
from lessons import _gd
from defs._k_w09 import tfn, trk, rods, b10
from defs._k_w10 import draw_box
from defs._yb01 import (w4, wpics, wshape, wcmp, tens_ones, pencil_packs, group, vis, big, fr, frs, beside)

T = dict(cell=62, h=58, fs=27)
TO = fr("{B} tens and {B} ones")
TOT = fr("The number is {B}.")
TOS = fr("{B} tens and {B} ones is {B}.")     # QA g6: one line (K cap 4 pages)
TO1 = fr("{B} ten and {B} ones")          # the test frame for a teen number (K.NBT.A.1)


def BG(text):
    """a number sentence in big type (digits at least half the box height), QA g6."""
    return big(text).replace('class="big"', 'class="big" style="font-size:40pt"', 1)
DRAW = draw_box(440, 170)

W4, WARM = w4([
    wpics("ball", 6, "balls"),
    wshape("circle", ("square", "tri", "circle"), "the circle (on the right)"),
    wcmp("bigger", [7, 4], 7),   # qw7: compare within 10 (K.CC.C.7), was 18 and 13
    dict(q=f'Find the whole.{big("3 + 2 = {B}")}', a="5", slide="3 + 2 = ___", strand="Part-whole", when="last week"),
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
        dict(q=f'What comes after 39?{big("{B}")}', a="40", slide="What comes after 39?"),
        dict(q=f'Count in 10s.{vis(rods(5, s=10, gap=5))}{big("{B}")}', a="50", slide="5 tens. Count in 10s."),
    ],
    intro=dict(
        vocab=[("tens", "groups of 10"), ("ones", "single ones, not in a 10"), ("total", "how many in all")],
        svg=tens_ones(3, 5, s=24),
        rule="Count the tens: 10, 20, 30. Then count on the ones.",
        stem="There are ___ tens and ___ ones. There are ___ in total.",
    ),
    ido=[
        dict(prompt="Count the counters. Complete.", svg=tfn(46, cell=24),
             work=TO, a="4 tens and 6 ones (46)",
             notes="A full ten frame is 1 ten. Count the tens: 10, 20, 30, 40. Count on the ones: 41 … 46."),
        dict(prompt="Count the pencils. Complete.", svg=pencil_packs(2, 8),
             work=TO, a="2 tens and 8 ones (28)",
             notes="Each pack says 10. Count the packs: 10, 20. Count on: 21 … 28."),
        dict(prompt="Count the tens and ones. Complete.", svg=b10(47, s=28, flat=True),
             work=TO, a="4 tens and 7 ones (47)",
             notes="A rod is 1 ten. Count the rods: 10, 20, 30, 40. Count on the cubes: 41 … 47."),
    ],
    wedo=[
        dict(prompt="Count the counters. Complete.", svg=tfn(35, cell=24, per=2),
             work=TO, a="3 tens and 5 ones (35)",
             notes="Count the full frames in 10s: 10, 20, 30. Count on: 31 … 35."),
        dict(prompt="Aisha has these tens. Amir has these ones. What number do they make?",
             svg=svg.side_by_side(tfn(20, cell=24, per=1), group("counter", 3, s=40, per=3), gap=40),
             work=TOT, a="23 (2 tens and 3 ones)",
             notes="Aisha: 2 tens, 20. Amir: 3 ones. 20 and 3 make 23."),
        dict(prompt="Count the tens and ones. Write how many.", svg=tens_ones(1, 8),
             work=TO1, a="1 ten and 8 ones (18)",
             notes="1 rod is 1 ten. Count the cubes: 8 ones. 1 ten is 10. Count on 8 ones: 11 … 18."),
        dict(prompt="Draw tens and ones to show 23.", svg=DRAW,
             work=TO, a="2 tens (rods) and 3 ones (cubes). 2 tens and 3 ones.",
             notes="23: 2 tens and 3 ones. Draw 2 long rods, then 3 small squares."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tens and ones. Complete.", svg=tens_ones(2, 5),
             work=TO, a="2 tens and 5 ones (25)"),
        dict(stars=1, prompt="Count the counters. Complete the sentences.", svg=tfn(34, cell=24),
             work=TOS, a="3 tens and 4 ones. The number is 34."),
        dict(stars=1, prompt="Count the tens. Count the ones. Complete.", svg=tens_ones(1, 6),
             work=TO1, a="1 ten and 6 ones (16)"),
        dict(stars=2, prompt="Complete. The ones come first.", wide=True, work=BG("3 ones and 4 tens = {B}"),
             a="43"),
        dict(stars=2, prompt="Complete.", wide=True, work=BG("{B} = 3 tens and 9 ones"),
             a="39"),
        dict(stars=2, prompt="Draw tens and ones to show 41.", svg=DRAW,
             work=TO, a="4 tens (rods) and 1 one (cube)."),
        dict(stars=3, prompt="Complete. Use the picture to help.", svg=tens_ones(2, 10),
             work=BG("2 tens and 10 ones = {B}"), a="30. 10 ones make 1 more ten: 3 tens."),
        dict(stars=3, prompt="Fatima has these tens. Rami has 9 ones. What number do they make?", svg=rods(2, s=18, gap=8),
             work=TOT, a="29 (2 tens and 9 ones)"),
    ],
    exit=[
        dict(wide=True, prompt="Complete. The ones come first.", work=BG("4 ones and 2 tens = {B}"), a="24"),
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
<div class="dnm"><b>Gate:</b> if counting in 10s to 50 is not secure, practice it with rods first (instructional assistant pre-teach).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>tens</b> = groups of 10</li><li><b>ones</b> = single ones, not in a 10</li><li><b>total</b> = how many in all</li></ul>
<h4>Teacher words</h4><ul><li>“How many tens? Count them in 10s.”</li><li>“How many ones? Count on.”</li><li>“How many in total?”</li></ul>
<h4>Routine</h4><p>Count the tens, count on the ones, say the stem, write the number.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show full ten frames: each is 1 ten.</li><li>Count the tens in 10s.</li><li>Count on the ones.</li><li>Say the stem and the total.</li><li>Same with packs of 10 and rods.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every counter in 1s:</b> “A full frame is 10. Say 10.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A makes a number with rods and cubes. Partner B says “There are ___ tens and ___ ones. There are ___ in total.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Writes the digits in the order given (4 ones and 2 tens = 42):</b> “Tens first: 2 tens is 20, then 4 ones: 24.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods, cubes and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count tens, count on ones, write the number. Leave 10 ones exchanged for a ten and the Fatima problem until the stem is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 ones and 2 tens = 24. Shows: counts tens first even when the ones are written first.</li><li>Draw 32: 3 rods and 2 cubes. Shows: builds tens and ones from a number.</li></ul>
<h4>Show call</h4><p>“Noor says 3 tens and 6 ones is 63. Do you agree?” (No: 3 tens is 30, and 6 more is 36.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens and ___ ones. There are ___ in total.”</p><h4>Support</h4><p>Rods and cubes, ten frames and bundles of 10 straws.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “There are ___.” “___ is bigger.”",
    tier2="Touch each ball once; trace each shape; find both numbers on a number track; put 3 and 2 counters together and count them all.")
BU = lambda t, o: {"k": "bundles", "tens": t, "ones": o}
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the counters on 2 ten frames.", steps=["The full frame is 10.", "Count on: 11, 12, 13, 14.", "Write 14."], tools=[{"k": "tenframe", "count": 10, "count2": 4}],
        point="A full ten frame is 10: count on from 10.", ell="Frame: “There are 14 counters.”", tier2="Touch each counter on the second frame.",
        watch="Counting all from 1 and losing count. Response: “The full frame is 10. Count on.”"),
    _gd(intro="In this problem we count forwards past 39.", steps=["Read 38, 39.", "The number after 39 is 40.", "Write 40."], tools=[{"k": "numbertrack", "from": 37, "to": 40, "hide": [40]}],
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
        steps=["Each full frame is 1 ten.", "Count the tens: 10, 20, 30, 40.", "Count on the ones: 41 … 46.", "Write 4 and 6. Say: “46 in total.”"],
        tools=[BU(4, 6), PV(46)],
        point="A full ten frame is a ten: 4 tens is 40, and 6 ones more is 46.", say="“How many full frames? Count them in 10s.”", student="“There are 4 tens and 6 ones. There are 46 in total.”",
        ell="Point to each frame: “ten”; each loose counter: “one”.", tier2="Cover the ones; count the tens; uncover.",
        watch="Counting every counter by 1s. Response: “A full frame is 10. Say 10.”"),
    _gd(intro="In this problem packs of 10 pencils and some single pencils.",
        steps=["Each pack has 10.", "Count the packs: 10, 20.", "Count on the single pencils: 21 … 28.", "Write 2 and 8. Say: “28 in total.”"],
        tools=[BU(2, 8), PV(28)],
        point="The pack holds 10, so we do not open it: we count it as 10.", say="“The pack says 10. Count the packs in 10s.”", student="“There are 2 tens and 8 ones. There are 28 in total.”",
        ell="Teach “pack”: a group of 10 with a band.", tier2="Bundle real pencils or straws in 10s.",
        watch="Counting a pack as 1. Response: “The label says 10.”"),
    _gd(intro="In this problem rods and cubes: 4 tens and 7 ones.",
        steps=["Each rod is 1 ten.", "Count the rods: 10, 20, 30, 40.", "Count on the cubes: 41 … 47.", "Write 4 and 7. Say: “47 in total.”"],
        tools=[BU(4, 7), PV(47)],
        point="A rod is 10 cubes joined: 1 ten. We count the rods in 10s first because each rod is worth 10, then count on the cubes.", say="“Tens first, then ones.”", student="“There are 4 tens and 7 ones. There are 47 in total.”",
        ell="Long hand for a rod, 1 finger for a cube.", tier2="Lay real rods and cubes on the picture.",
        watch="Writing 74. Response: “Tens first: 4 tens is 40.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem 3 full ten frames and 5 more.",
        steps=["Count the full frames in 10s: 10, 20, 30.", "Count on: 31 … 35.", "Write 3 and 5. Say: “35 in total.”"],
        tools=[BU(3, 5), PV(35)],
        point="Tens first, then ones: each full frame is 10, so 3 frames are 30, and the 5 extra counters make 35.", say="“How many tens? How many ones?”",
        ell="Partners say the stem together.", tier2="Real ten frames and counters.",
        watch="Writing 8 (3 + 5). Response: “Each frame is 10, not 1.”"),
    _gd(intro="In this problem Aisha has 2 tens. Amir has 3 ones.",
        steps=["Aisha's tens: 2 full frames, 20.", "Amir's ones: 3.", "20 and 3 make 23.", "Write 23."],
        tools=[BU(2, 3), PV(23)],
        point="Tens and ones together make one number: 2 tens are 20, and 3 ones more make 23.", say="“What do Aisha's tens make? Add Amir's ones.”",
        ell="Frame: “The number is 23.”", tier2="Put 2 rods and 3 cubes together.",
        watch="Writing 5. Response: “Aisha has 2 tens: 20, not 2.”"),
    _gd(intro="In this problem we see 1 ten rod and 8 cubes. This is an assessment question.",
        steps=["Count the rods: 1 ten.", "Count the cubes: 8 ones.", "Write 1 and 8.", "Say: “1 ten and 8 ones is 18.”"],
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
    _gd(intro="In this problem 1 rod and 6 cubes.", point="1 rod is 10 cubes joined, so it is 1 ten; the 6 loose cubes are ones. A teen number is 1 ten and some ones.",
        steps=["Count the rods: 1 ten.", "Count the cubes: 6 ones.", "Write 1 and 6."], tools=[BU(1, 6), PV(16)],
        tell="“The rod is 1 ten. Each cube is 1 one.”", ell="Frame: “1 ten and 6 ones.”", tier2="Lay a real rod and 6 cubes on the picture.",
        watch="Writing 7 tens. Response: “The rod is 1 ten, not 1 one. Count only the cubes as ones.”"),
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
    _gd(intro="In this problem Fatima has 2 tens and Rami has 9 ones.", point="★★★ Join tens and ones into one number.", reveals="Combines tens and ones. Skip if overloaded.",
        steps=["Fatima's tens: 2 rods, 20.", "Rami's ones: 9.", "20 and 9 make 29.", "Write 29."], tools=[BU(2, 9), PV(29)],
        tell="“Count Fatima's tens first. Then count on Rami's ones.”", ell="Frame: “The number is 29.”", tier2="2 rods and 9 cubes.",
        watch="Writing 11. Response: “Fatima has 2 tens: 20.”"),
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

# QA (g6): K cap 4 pages. I Do 1 (4 full ten frames and 6) is the same model as We Do 1 (3 full ten frames and 5): the
# We Do keeps the ten-frame model, the I Do starts with the pencil packs.
del L["ido"][0]

from defs._yb01 import wide3 as _wide3
_wide3(L, n=2)

# K page cap (24 Nov): pictures above a number sentence are pictures only (the answer goes in the box)
from defs._kcap import pics_only as _pics_only, remove as _remove, wide_sents as _wide_sents
_pics_only(L)
_remove(L, "youdo", [1, 5])       # K cap: 34 on ten frames (as We Do 1) and draw 41 (as We Do 4) left out so Extra Practice keeps every other problem


# ---- 26 Nov (qw7): Visual / concrete support card on every problem, warm-up teacher wording and tools
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


def TOC(t, o):
    """bundles of 10 straws: the hands-on way for t tens and o ones."""
    n = 10 * t + o
    tens = ", ".join(str(10 * i) for i in range(1, t + 1))
    return S([f"Make {t} bundle{'s' if t != 1 else ''} of 10 straws and {o} single straw{'s' if o != 1 else ''}.", f"Count the bundles in 10s: {tens}.",
              f"Count on the single straws to {n}."],
             [f"Draw {t} long rod{'s' if t != 1 else ''} and {o} small square{'s' if o != 1 else ''}.", f"Write {t} under the rods and {o} under the squares."],
             f"“A bundle is 10 ones in one group, so we say 10. {t} ten{'s' if t != 1 else ''} and {o} one{'s' if o != 1 else ''} is {n}.”", [BU(t, o), PV(n)])


add_support(L, {
    "prereq": [
        S(["Fill a ten frame with 10 counters.", "Put 4 counters on a second frame.", "Say 10. Count on: 11, 12, 13, 14."], ["Draw a full ten frame and 4 dots.", "Write 10, then 11, 12, 13, 14."],
          "“A full frame is 10. We count on from 10.”", [{"k": "tenframe", "count": 10, "count2": 4}, BU(1, 4)]),
        S(["Make 3 bundles of 10 straws and 9 single straws: 39.", "Add 1 more straw: 10 singles.", "Band them: 4 bundles, 40."], ["Point along the hundred square: 38, 39.", "Go to the next row: 40."],
          "“10 ones make a new ten. After 39 comes 40.”", [BU(3, 9), {"k": "hundred", "shade": [39, 40], "window": [31, 50]}]),
        S(["Lay out 5 rods of 10 cubes.", "Touch each rod and say 10, 20, 30, 40, 50."], ["Draw 5 rods.", "Write 10, 20, 30, 40, 50 under them."],
          "“Each rod is 10, so we count in 10s: 50.”", [BU(5, 0), {"k": "hundred", "shade": [10, 20, 30, 40, 50], "window": [1, 50]}]),
    ],
    "ido": [TOC(2, 8), TOC(4, 7)],
    "wedo": [
        TOC(3, 5), TOC(2, 3), TOC(1, 8),
        S(["Build 23 with 2 rods and 3 cubes.", "Put each rod and cube on your drawing box.", "Draw round them."], ["Draw 2 long rods.", "Draw 3 small squares."],
          "“23 is 2 tens and 3 ones. A rod for each ten, a square for each one.”", [BU(2, 3), PV(23)]),
    ],
    "youdo": [
        TOC(2, 5), TOC(1, 6), TOC(4, 3), TOC(3, 9),
        S(["Make 2 bundles of 10 straws and 10 single straws.", "Band the 10 singles: a new bundle.", "Count the bundles: 10, 20, 30."],
          ["Draw 2 rods and 10 squares.", "Ring the 10 squares: 1 more ten.", "Count in 10s: 30."], "“10 ones make 1 ten. 3 tens is 30.”", [BU(2, 10), PV(30)]),
        TOC(2, 9),
    ],
    "exit": [
        TOC(2, 4),
        S(["Build 32 with 3 rods and 2 cubes.", "Put each one on your drawing box.", "Draw round them."], ["Draw 3 long rods.", "Draw 2 small squares."],
          "“32 is 3 tens and 2 ones.”", [BU(3, 2), PV(32)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count balls.", steps=["Touch each ball once.", "Say one number for each ball.", "Write the last number: 6."],
        point="The last number we say tells how many: 6.", ell="Frame: “There are 6 balls.”", tier2="Put a counter on each ball as you count.",
        watch="Counting a ball twice. Response: “Touch each ball once.”", tools=[{"k": "objects", "kind": "ball", "n": 6}],
        support=S(["Put 6 real balls or counters in a line.", "Move each one as you count: 1 to 6."], ["Draw 6 dots.", "Tick each dot as you count."],
                  "“The last number tells how many: 6.”", [{"k": "objects", "kind": "ball", "n": 6}, {"k": "tenframe", "count": 6}])),
    _gd(intro="In this box we find the circle.", steps=["Look at the 3 shapes.", "Find the shape that is round, with no corners.", "Circle the circle."],
        point="A circle is round. It has no straight sides and no corners.", ell="Frame: “This is a circle. It is round.”",
        tier2="Trace each shape with a finger. Feel for corners.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
        support=S(["Hold a square, a triangle and a circle block.", "Roll each one. Only the circle rolls."], ["Draw a circle.", "Run a finger round it: no corners."],
                  "“Round, no corners: a circle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we find the bigger number.", steps=["Read 7 and 4.", "Find them on a number track.", "7 comes later: circle 7."],
        point="On a number track the bigger number comes later. 7 is more than 4.", ell="Frame: “7 is bigger than 4.”", tier2="Build towers of 7 and 4. Which is taller?",
        watch="Circling 4. Response: “Bigger means more. Which tower is taller?”", tools=[{"k": "compare", "a": 7, "b": 4}],
        support=S(["Build a tower of 7 cubes and a tower of 4.", "Stand them side by side.", "The taller tower is 7: bigger."], ["Draw a track 0 to 10.", "Ring 4 and 7. 7 comes later."],
                  "“The bigger number has more: 7.”", [{"k": "compare", "a": 7, "b": 4}, {"k": "numbertrack", "from": 0, "to": 10}])),
    _gd(intro="In this box we find the whole: 3 + 2.", steps=["3 is a part. 2 is a part.", "Put them together.", "Count all: 5. Write 5."],
        point="The 2 parts together make the whole: 3 and 2 make 5.", ell="Frame: “3 plus 2 is equal to 5.”", tier2="Put 3 and 2 counters on a part-whole mat. Push them together.",
        watch="Writing 1 (takes away). Response: “Plus means put together.”", tools=[{"k": "partwhole", "whole": 5, "parts": [3, 2]}],
        support=S(["Put 3 counters and 2 counters on a part-whole mat.", "Push them into the whole.", "Count all: 5."], ["Draw 3 dots and 2 dots.", "Count all: 5."],
                  "“The parts make the whole: 5.”", [{"k": "partwhole", "whole": 5, "parts": [3, 2]}, {"k": "fingers", "n": 5}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "ball", "n": 6}, {"k": "countmat", "n": 6, "kind": "ball", "layout": "scatter"}, {"k": "tenframe", "count": 6}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}],
        [{"k": "cube", "towers": [7, 4, 7]}, {"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [7, 4, 7]}, {"k": "compare", "a": 7, "b": 4}],
        [{"k": "partwhole", "whole": 5, "parts": [3, 2]}, {"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole"}, {"k": "tenframe", "count": 3, "count2": 2}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "rekenrek", "beads": 20, "show": 14}, {"k": "cube", "towers": [10, 4]}],
        [{"k": "numbertrack", "from": 37, "to": 40, "hide": [40]}, {"k": "numberline", "from": 37, "to": 40, "labels": "all", "marks": [{"at": 40, "show": "?", "answer": 40}]}, {"k": "numcards", "from": 37, "to": 40, "hide": [40]}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
    ],
    "ido": [
        [{"k": "bundles", "tens": 2, "ones": 8}, {"k": "base10", "a": 28, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 28, "frames": 3}],
        [{"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 47, "frames": 5}],
    ],
    "wedo": [
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 35, "frames": 4}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 23, "frames": 3}],
        [{"k": "bundles", "tens": 1, "ones": 8}, {"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 18, "frames": 2}],
        [{"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 23, "frames": 3}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 25, "frames": 3}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 16, "frames": 2}],
        [{"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 43, "frames": 5}],
        [{"k": "bundles", "tens": 3, "ones": 9}, {"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 39, "frames": 4}],
        [{"k": "bundles", "tens": 2, "ones": 10}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 30, "frames": 3}],
        [{"k": "bundles", "tens": 2, "ones": 9}, {"k": "base10", "a": 29, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 29, "frames": 3}],
    ],
    "exit": [
        [{"k": "bundles", "tens": 2, "ones": 4}, {"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 24, "frames": 3}],
        [{"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 32, "frames": 4}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "countmat", "n": 6, "kind": "ball", "layout": "line"}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}),
        ({"k": "cube", "n": 7}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 4}),
        ({"k": "partmat", "whole": 5, "parts": [3, 2], "start": "whole"}, {"k": "dotcards", "n": 3, "layout": "line", "parts": [3, 2]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 4}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "hundred", "shade": [39, 40], "window": [31, 50]}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "bundles", "tens": 2, "ones": 8}, {"k": "base10", "a": 28, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 4, "ones": 7}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}),
    ],
    "wedo": [
        ({"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 1, "ones": 8}, {"k": "base10", "a": 18, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 2, "ones": 3}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 2, "ones": 5}, {"k": "base10", "a": 25, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 4, "ones": 3}, {"k": "base10", "a": 43, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 3, "ones": 9}, {"k": "base10", "a": 39, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 2, "ones": 10}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 2, "ones": 9}, {"k": "base10", "a": 29, "op": "show", "cols": ["T", "O"]}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 2, "ones": 4}, {"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 3, "ones": 2}, {"k": "base10", "a": 32, "op": "show", "cols": ["T", "O"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many balls with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'objects', 'kind': 'ball', 'n': 6}),
        dict(mode='point', prompt='Point to the circle.', at='right', correct_when='Points to the circle (on the right)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[7, 4], answer=7, correct_when='Points to or taps 7: 7', tool={'k': 'cube', 'towers': [7, 4, 7]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 5, 'parts': [3, 2]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many counters.', choices=[13, 14, 15], answer=14, correct_when='Shows the 14 card: 14', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[39, 40, 41], answer=40, correct_when='Points to or taps 40: 40', tool={'k': 'numbertrack', 'from': 37, 'to': 40, 'hide': [40]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[40, 50, 60], answer=50, correct_when='Shows the 50 card: 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the answer.', frame='2 tens and ___ ones', correct_when='Says it (or points while the adult says it): 2 tens and 8 ones (28)', tool={'k': 'bundles', 'tens': 2, 'ones': 8}),
        dict(mode='say', prompt='Say the answer.', frame='4 tens and ___ ones', correct_when='Says it (or points while the adult says it): 4 tens and 7 ones (47)', tool={'k': 'bundles', 'tens': 4, 'ones': 7}),
    ],
    "wedo": [
        dict(mode='say', prompt='Say the answer.', frame='3 tens and ___ ones', correct_when='Says it (or points while the adult says it): 3 tens and 5 ones (35)', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[22, 23, 24], answer=23, correct_when='Shows the 23 card: 23 (2 tens and 3 ones)', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
        dict(mode='say', prompt='Say the answer.', frame='1 ten and ___ ones', correct_when='Says it (or points while the adult says it): 1 ten and 8 ones (18)', tool={'k': 'bundles', 'tens': 1, 'ones': 8}),
        dict(mode='build', prompt='Use straw bundles to show 23.', correct_when='Builds it: 2 tens (rods) and 3 ones (cubes). 2 tens and 3 ones.', tool={'k': 'bundles', 'tens': 2, 'ones': 3}),
    ],
    "youdo": [
        dict(mode='say', prompt='Say the answer.', frame='2 tens and ___ ones', correct_when='Says it (or points while the adult says it): 2 tens and 5 ones (25)', tool={'k': 'bundles', 'tens': 2, 'ones': 5}),
        dict(mode='say', prompt='Say the answer.', frame='1 ten and ___ ones', correct_when='Says it (or points while the adult says it): 1 ten and 6 ones (16)', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[42, 43, 44], answer=43, correct_when='Shows the 43 card: 43', tool={'k': 'bundles', 'tens': 4, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[38, 39, 40], answer=39, correct_when='Shows the 39 card: 39', tool={'k': 'bundles', 'tens': 3, 'ones': 9}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30. 10 ones make 1 more ten: 3 tens.', tool={'k': 'bundles', 'tens': 2, 'ones': 10}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[28, 29, 30], answer=29, correct_when='Shows the 29 card: 29 (2 tens and 9 ones)', tool={'k': 'bundles', 'tens': 2, 'ones': 9}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[23, 24, 25], answer=24, correct_when='Shows the 24 card: 24', tool={'k': 'bundles', 'tens': 2, 'ones': 4}),
        dict(mode='build', prompt='Use straw bundles to show 32.', correct_when='Builds it: 3 tens (rods) and 2 ones (cubes).', tool={'k': 'bundles', 'tens': 3, 'ones': 2}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402
from defs._kcap import nocell as _nocell  # noqa: E402
_B3 = lambda t, o: [{"k": "bundles", "tens": t, "ones": o}, {"k": "base10", "a": 10 * t + o, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 10 * t + o, "frames": t + 1}]
_ST = lambda t, o: ({"k": "bundles", "tens": t, "ones": o}, {"k": "base10", "a": 10 * t + o, "op": "show", "cols": ["T", "O"]})
# decision 7: a partly worked We Do 1 (the I Do 1 type, packs of 10 pencils): the tens are counted (3 tens); students count the ones
add_problem(L, "wedo", dict(prompt="Count the pencils. Complete.", svg=_nocell(pencil_packs(3, 7)), work=fr("10, 20, 30: 3 tens.") + fr("3 tens and {B} ones"),
                            a="3 tens and 7 ones (37)",
                            notes="Partly worked: the packs are counted in 10s (3 tens). Students count the single pencils: 7 ones."),
            dict(intro="In this problem we finish the last step.", point="The packs are counted: 10, 20, 30, so 3 tens. Now we count the single pencils: 7 ones. 37 in total.",
                 steps=["Read the first line: 10, 20, 30: 3 tens.", "Count the single pencils: 1 to 7.", "Write 7.", "Say: “3 tens and 7 ones. 37 in total.”"],
                 say="“The tens are done. How many single pencils? Count them.”", student="“There are 3 tens and 7 ones. There are 37 in total.”",
                 ell="Frame: “There are ___ tens and ___ ones.”", tier2="Bundle real pencils or straws in 10s and lay them on the picture.",
                 watch="Writing 37 in the ones box. Response: “How many single pencils? Count only those.”",
                 stuck="Reteach the prerequisite: count in 10s. Touch each pack and say 10, 20, 30, then count the single ones from 1.", tools=[BU(3, 7), PV(37)]),
            TOC(3, 7), best=_B3(3, 7), tools=_ST(3, 7),
            nopencil=dict(mode='say', prompt='Say the answer.', frame='3 tens and ___ ones', correct_when='Says it (or points while the adult says it): 3 tens and 7 ones (37)',
                          tool={'k': 'bundles', 'tens': 3, 'ones': 7}),
            at=0)
# decision 7: 3 ★ of one type in a row ("Count the tens and ones. Complete."): 25, a new 36, then 16
add_problem(L, "youdo", dict(stars=1, prompt="Count the tens and ones. Complete.", svg=_nocell(tens_ones(3, 6)), work=TO, a="3 tens and 6 ones (36)"),
            dict(intro="In this problem 3 rods and 6 cubes.", point="★ Count tens, then ones.", steps=["Count the rods: 10, 20, 30.", "Count on the cubes: 31 … 36.", "Write 3 and 6."],
                 tell="“A rod is 10. Say 10.”", ell="Frame: “There are 3 tens and 6 ones.”", tier2="Real rods and cubes.",
                 watch="Writing 9 (3 + 6). Response: “Each rod is 10.”",
                 stuck="Reteach the prerequisite: count in 10s. Touch each rod and say 10, 20, 30.", tools=[BU(3, 6), PV(36)]),
            TOC(3, 6), best=_B3(3, 6), tools=_ST(3, 6),
            nopencil=dict(mode='say', prompt='Say the answer.', frame='3 tens and ___ ones', correct_when='Says it (or points while the adult says it): 3 tens and 6 ones (36)',
                          tool={'k': 'bundles', 'tens': 3, 'ones': 6}),
            at=1)
_T = "Reteach the prerequisite: count in 10s. Touch each rod or pack and say 10, 20, 30."
_N = "Reteach the prerequisite: count on from 10. Say 10 for a full frame, then 11, 12, 13."
_P = "Reteach the prerequisite: tens first. Build the number with rods and cubes, then write the rods' number first."
fill_teacher(L, {
    "prereq": [("“The full frame is 10. Count on.”", _N), ("“38, 39. What comes next?”", "Reteach the prerequisite: count 30 to 40 on a hundred square."),
               ("“Each rod is 10. Count in 10s.”", None)],
    "ido": [(None, _T), (None, _T)],
    "wedo": [(None, None), (None, _T), (None, _T), (None, _N), (None, _P)],
    "youdo": [(None, _T), (None, None), (None, _N), (None, _P), (None, _T), (None, _T), (None, _T)],
    "exit": [("“Read it yourself. Find the tens first.”", _P), ("“Read it yourself. A rod for each ten.”", _P)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Count the tens and ones. Complete." problems

# ---- exit ticket 1 checks what the lesson teaches (23 Dec, Intervention audit) ----
L["exit"][0] = dict(wide=True, prompt="Count the tens and ones. Complete.", work='<p class="big" style="font-size:40pt">2 tens and 4 ones = <span class="box"></span></p>',
                    svg=b10(24, s=28, flat=True),
                    a="24", guide='<div class="gtools" data-tools="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 2, &quot;ones&quot;: 4}]"></div><h4>Introduce</h4><p>In this problem 2 tens and 4 ones.</p><h4>Teaching point</h4><p>Count the tens first, then count on the ones.</p><h4>How to do it</h4><ol><li>Count the rods in 10s: 10, 20.</li><li>Count on the cubes: 21, 22, 23, 24.</li><li>Write 24.</li></ol><h4>Teacher words</h4><p>“Read it yourself. Count the tens first.”</p><h4>ELL access</h4><p>Read the question aloud.</p><h4>Tier 2-3 access</h4><p>Read aloud; allow rods and cubes.</p><h4>Watch for</h4><p>Writing 6 (2 + 4) or 42. Note it; do not correct during the exit ticket.</p><h4>If stuck</h4><p>Reteach the prerequisite: tens first. Build the number with rods and cubes, then write the rods\' number first.</p><h4>This shows</h4><p>24. Students who write 6 count each rod as 1.</p><details class="gsupport"><summary>Concrete/visual access</summary><div class="gtools" data-tools="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 2, &quot;ones&quot;: 4}, {&quot;k&quot;: &quot;pvchart&quot;, &quot;cols&quot;: [&quot;T&quot;, &quot;O&quot;], &quot;digits&quot;: 24}]"></div><h5>Concrete (hands-on)</h5><ol><li>Make 2 bundles of 10 straws and 4 single straws.</li><li>Count the bundles in 10s: 10, 20.</li><li>Count on the single straws to 24.</li></ol><div class="gstool" data-role="concrete" data-best="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 2, &quot;ones&quot;: 4}]"></div><h5>Visual</h5><ol><li>Draw 2 long rods and 4 small squares.</li><li>Write 2 under the rods and 4 under the squares.</li></ol><div class="gstool" data-role="visual" data-best="[{&quot;k&quot;: &quot;base10&quot;, &quot;a&quot;: 24, &quot;op&quot;: &quot;show&quot;, &quot;cols&quot;: [&quot;T&quot;, &quot;O&quot;]}]"></div><h5>Teacher words</h5><p>“A bundle is 10 ones in one group, so we say 10. 2 tens and 4 ones is 24.”</p></details><div class="gbest" data-src="best" data-best="[{&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 2, &quot;ones&quot;: 4}, {&quot;k&quot;: &quot;base10&quot;, &quot;a&quot;: 24, &quot;op&quot;: &quot;show&quot;, &quot;cols&quot;: [&quot;T&quot;, &quot;O&quot;]}, {&quot;k&quot;: &quot;tenframe&quot;, &quot;count&quot;: 24, &quot;frames&quot;: 3}]"></div><div class="gnopencil" data-np="{&quot;mode&quot;: &quot;hold_up&quot;, &quot;card&quot;: &quot;number&quot;, &quot;prompt&quot;: &quot;Hold up the number card for your answer.&quot;, &quot;choices&quot;: [23, 24, 25], &quot;answer&quot;: 24, &quot;correct_when&quot;: &quot;Shows the 24 card: 24&quot;, &quot;tool&quot;: {&quot;k&quot;: &quot;bundles&quot;, &quot;tens&quot;: 2, &quot;ones&quot;: 4}, &quot;key&quot;: &quot;exit-0&quot;}"></div>')
L["guide"]["Exit"] = L["guide"]["Exit"].replace("4 ones and 2 tens = 24. Shows: counts tens first even when the ones are written first.", "2 tens and 4 ones = 24. Shows: counts the tens in 10s, then counts on the ones.")
