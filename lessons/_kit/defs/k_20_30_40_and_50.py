"""Kindergarten · 20, 30, 40 and 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 2 teaching slides, worksheet, answers, true or false,
instructional assistant pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a loose pile of counters
then full ten frames, bundles of 10 straws, base 10 tens, a Base 10 | Number | How many tens? table, labeled
picture choices, a bean-bag hoop and bags of 10 dates."""
import svg
from lessons import SBOX, choices, yes_no
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn, trk, rods, bundles, tens_tab, trays
from defs._k_w10 import hoop_throw
from defs._g1_w10 import packs10
from defs._w07_k import scatter, options, loose, named, ribbons, fr, frs, pick, _w
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, dice
_tfn, _rods, _bundles = tfn, rods, bundles
tfn = lambda *a, **k: _tfn(*a, **k) if k.get("write") else nc(_tfn(*a, **k))
rods = lambda *a, **k: nc(_rods(*a, **k))
bundles = lambda *a, **k: nc(_bundles(*a, **k))

STEM = "{S} tens = {B}"

L = dict(
    id="K_20_30_40_and_50", warm_h=30, check_h=46,
    tools=["tenframe", "rod", "counters", "cube"],
    grade="Kindergarten",
    title="20, 30, 40 and 50",
    ican="I can make 20, 30, 40 and 50 with tens.",
    ccss="K.CC.A.1, 1.NBT.B.2",
    wrm="WRM Year 1 · Spring Block 3 · Step 2",
    warm_domains=["More/less", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Here are 8 counters. Add <b>1 more</b>. How many now?<div class="vis">{tfn(8, cell=26)}</div><p class="big">{SBOX}</p>', a="9", slide="Here are 8 counters. Add 1 more. How many now?"),
             high=dict(q=f'There are 17 cubes. Add <b>1 more</b> cube. How many now?<p class="big">{SBOX}</p>', a="18", slide="There are 17 cubes. Add 1 more cube. How many now?")),
        dict(low=dict(q=f'Which is <b>less</b>, 10 or 7? Circle it.{choices([10, 7])}', a="7", slide="Which is less, 10 or 7? Circle it."),
             high=dict(q=f'Which number is the <b>smallest</b>? Circle it.{choices([9, 5, 7])}', a="5", slide="Which number is the smallest? Circle it: 9, 5 or 7.")),
        dict(low=dict(q=f'Which shape is a <b>square</b>? Circle it.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square (2nd shape)", slide="Which shape is a square? Circle it."),
             high=dict(q=f'How many <b>circles</b>?<div class="vis">{wshapes("circle", "square", "circle_s", "tri", "circle")}</div><p class="big">{SBOX}</p>', a="3", slide="How many circles?")),
        dict(low=dict(q=f'Circle the <b>shorter</b> ribbon.<div class="vis">{ribbons(130, 220)}</div>', a="the top ribbon", slide="Circle the shorter ribbon."),
             high=dict(q=f'Circle the <b>longest</b> ribbon.<div class="vis">{ribbons(170, 120, 230)}</div>', a="the bottom ribbon", slide="Circle the longest ribbon.")),
    ],
    prereq=[
        dict(q=f'How many?<div class="vis">{tfn(10, cell=28)}</div><p class="big">{SBOX}</p>', a="10", slide="A full ten frame. How many counters?"),
        dict(q=f'12 counters. How many full tens?<div class="vis">{tfn(12, cell=20)}</div><p class="big">{SBOX}</p>', a="1 (1 ten and 2 ones)", slide="12 counters: how many full tens?"),
        dict(q=f'<div class="vis">{rods(2, s=14)}</div><p class="big">2 tens = {SBOX}</p>', a="20", slide="2 tens is equal to ___"),
    ],
    intro=dict(
        vocab=[("ones", "single things"), ("ten", "10 ones together"), ("tens", "how many full groups of 10")],
        svg=tfn(30, cell=34, per=3),
        rule="Group the ones into tens. Count the tens: 10, 20, 30. 3 tens make 30.",
        stem="There are ___ ones in ___. There are ___ tens in ___.",
    ),
    ido=[
        dict(prompt="We put the counters in ten frames. How many tens? What number?", svg=svg.stack(scatter(30, w=400, h=140), tfn(30, cell=26, per=3), gap=22),
             work=fr("{S} tens = {B}"), a="3 ten frames are full, so I have made 30.",
             notes="ASK: 'Easy to count?' (no: they move about). DO: Fill ten frames one at a time. SAY: '3 ten frames are full. 10, 20, 30. I have made 30.'"),
        dict(prompt="How many straws? Count the bundles in tens.", svg=bundles(5, s=1.1), work=frs("{B} straws", "{S} tens"),
             a="50 straws. 5 tens.",
             notes="DO: Touch each bundle: '10, 20, 30, 40, 50.' SAY: 'There are 50 ones in 50. There are 5 tens in 50.' Stress the plural: tens."),
    ],
    wedo=[
        dict(prompt="Which pictures show 30? Circle the letters.",
             svg=options([("A", tfn(30, cell=21, per=3)), ("B", bundles(2, loose=1, s=1.0)), ("C", trays(3, "apple", s=20, per=3)), ("D", tfn(29, cell=21, per=3))]),
             a="A and C. B is 21. D is 29.",
             notes="ASK: 'Are all the tens full? Any left over?' Partners check each picture: count the tens, then any ones. Only exactly 3 full tens is 30."),
        dict(prompt="Complete the table.", svg=tens_tab([(2, True, False), (3, False, True), (5, False, False)], s=9, cw=(190, 110, 160)),
             a="2 tens · 30 · 50 and 5 tens",
             notes="Partners: A touches each rod and counts in tens, B fills the box. ASK: 'How many tens in 50?' (5)."),
        dict(prompt="Mona gets 10 points for each bean bag in the hoop. Mona has 50 points. Draw her bean bags in the hoop. How many bean bags?",
             svg=_w(hoop_throw(0, 0, s=64)), work=fr("10, 20, 30, 40, 50.") + fr("{B} bean bags"), a="5 bean bags",
             notes="DO: Draw a bean bag in the hoop for each 10 as you count: '10, 20, 30, 40, 50.' ASK: 'How many bean bags?' (5)."),
        dict(prompt="Hamad says: “19 is greater than 20, because 9 is greater than 0.” Is Hamad right?", svg=named([("19", 19), ("20", 20)], cell=22),
             work=yes_no() + fr("20 is " + pick("greater", "less") + " than 19."), a="No. 20 is 2 full tens. 19 is 1 ten and 9 ones. 20 is greater.",
             notes="ASK: 'How many full tens in 20? In 19?' Build both on ten frames. SAY: '2 full tens is more than 1 ten and 9.'"),
    ],
    youdo=[
        dict(stars=1, prompt="How many straws?", svg=bundles(3, s=1.1), work=fr("{B} straws"), a="30 straws"),
        dict(stars=1, prompt="Complete the sentences.", svg=tfn(20, cell=26, per=2), work=frs("{B} ones", "{S} tens"), a="20 ones · 2 tens"),
        dict(stars=1, prompt="How many tens? What number?", svg=rods(5, s=20, gap=8), work=fr(STEM), a="There are 5 tens in 50."),
        dict(stars=2, prompt="Count in tens. Complete the track.", svg=trk([10, None, 30, None, 50], cell=66, h=56, fs=27), a="20, 40"),
        dict(stars=2, prompt="Which pictures show 40? Circle the letters.",
             svg=options([("A", rods(4, s=16, gap=7)), ("B", loose(4, s=26)), ("C", tfn(40, cell=19, per=2)), ("D", bundles(3, loose=9, s=0.9))]),
             a="A and C. B is 4. D is 39."),
        dict(stars=2, prompt="Ali has 2 tens. Noor has 1 more ten than Ali. What is Noor's number?", svg=rods(2, s=20, gap=8),
             work=fr("Noor: {B}"), a="3 tens. 30."),
        dict(stars=3, prompt="Each bag has 10 dates. How many dates are there?", svg=packs10(5, s=44), work=fr("{B} dates"), a="50 dates"),
        dict(stars=3, prompt="Rania says: “5 tens is equal to 5.” Is Rania right?", svg=tfn(50, cell=19, per=5),
             work=yes_no() + fr("5 tens = {B}"), a="No. 5 tens is equal to 50."),
    ],
    exit=[
        dict(wide=True, prompt="How many tens? What number?", svg=tfn(40, cell=26, per=4), work=fr(STEM), a="There are 4 tens in 40."),
        dict(wide=True, prompt="Omar has 4 tens. Khalid has 1 more ten than Omar. What is Khalid's number?", work=fr("Khalid: {B}"), a="50"),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 2 · 20, 30, 40 and 50"
L["guide_url"] = "https://drive.google.com/file/d/1URyLnNQofaqipyNUjwu6Zl6--VZtGBGv/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>20, 30, 40 and 50 are made of whole groups of ten, so grouping ones into tens makes them easy to count: “There are ___ ones in ___. There are ___ tens in ___.”</p>
<div class="dnm"><b>Do not miss:</b> group into full tens, then count the tens: 10, 20, 30. 3 tens make 30, not 3.</div>
<h4>Key model</h4><p>Full ten frames and bundles of 10 straws, then base 10 tens.</p>
<h4>Avoid</h4><p>Numbers between the tens (34, 47): this step is only 20, 30, 40 and 50. Counting a full ten frame one by one.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: 1 more, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A full ten frame is 10.</li><li>12 is 1 ten and 2 ones.</li><li>2 tens is equal to 20.</li></ul>
<div class="dnm"><b>Gate:</b> if a full ten frame is still counted one by one, stay here. Run the instructional assistant pre-teach: 10 counters into a frame, “10 ones is equal to 1 ten.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ones</b> = single things</li><li><b>ten</b> = 10 ones together</li><li><b>tens</b> = how many full groups of 10</li></ul>
<h4>Teacher words</h4><ul><li>“Are these easy to count? What could we do?”</li><li>“How many full tens?”</li><li>“3 ten frames are full, so I have made ...?”</li></ul>
<h4>Routine</h4><p>Group it, count the tens, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show a loose pile: hard to count.</li><li>Fill ten frames: 3 full frames.</li><li>Count the tens: 10, 20, 30.</li><li>Say both sentences: 30 ones, 3 tens.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “3” for 3 tens:</b> “3 tens means 3 full tens: 10, 20, 30.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each ten and counts in tens. B writes the number. Swap.</p>
<h4>Watch for</h4><ul><li><b>Accepts 21 or 29 as 30:</b> “Are all the tens full? Any left over?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and tens rods on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: group into tens, count the tens, name 20, 30, 40 and 50. Leave the picture sort (★★) and the dates and find-the-mistake problems (★★★) until counting tens is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 tens in 40: counts the tens and names the number.</li></ul>
<h4>Show call</h4><p>Show 2 bundles of 10 straws and 7 loose straws next to 3 bundles. “Which shows 30? How do you know?” (3 bundles: 3 full tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ ones in ___.” “There are ___ tens in ___.” “10 ones is equal to 1 ten.”</p><h4>Support</h4><p>Ten frames, counters and tens rods on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: draw the new counter in the next empty box and count again; for 17 cubes, say 17 and count on 1 with a real cube; find the numbers on the number track to compare; trace each shape with a finger; lay real ribbons or paper strips side by side.")
for p, g in zip(L["prereq"], [
    _gd(point="A full ten frame is 10.", say="“Don't count. A full frame is ...?”", ell="Frame: “It is full. It is 10.”", tier2="Count the 10 counters once, then say “one ten”.",
        watch="Counting one by one every time. Response: “Is every box full? A full frame is 10.”"),
    _gd(point="Tens and ones to 20.", say="“How many full tens? How many more?”", ell="Frame: “1 ten and 2 ones.”", tier2="Fill a frame and 2 more counters with real counters.",
        watch="Writing 12 tens. Response: “How many full frames? Just 1.”"),
    _gd(point="2 tens is 20.", say="“Count the tens: 10, 20.”", ell="Choral count in tens with a clap.", tier2="Lay 2 rods next to 2 full ten frames.",
        watch="Writing 2. Response: “2 tens means 2 groups of 10: 10, 20.”", stuck="Gate: if this breaks, run the instructional assistant pre-teach first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Group ones into tens, then count the tens.", ell="Pre-teach 3 words: ones, ten, tens. One finger for one, ten fingers for a ten.",
                       student="“There are ___ ones in ___. There are ___ tens in ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: students fill real ten frames before naming the number.")
for p, g in zip(L["ido"], [
    _gd(point="Loose ones are hard to count; group them in tens.", say="“3 ten frames are full, so I have made 30.”", student="“I have made 30.”", ell="Point to each full frame and say “ten”.",
        tier2="Move real counters into frames, one frame at a time.", watch="Counting the empty spaces. Response: “Are all the frames full? Count the full frames.”"),
    _gd(point="Count bundles in tens.", say="“10, 20, 30, 40, 50.”", student="“There are 5 tens in 50.”", ell="Stress the plural: one ten, five tens.",
        tier2="Hold up a real bundle of 10 straws for each count.", watch="Saying 5 straws. Response: “Each bundle is 10 straws. Count in tens.”"),
    _gd(point="Each rod is 1 ten.", say="“1 ten, 2 tens, 3 tens, 4 tens.”", student="“There are 4 tens in 40.”", ell="Frame: “4 tens make 40.”",
        tier2="Lay 10 cubes along one rod to show it is 10.", watch="Writing 4 in both boxes. Response: “4 tens. Now count them in tens: 10, 20 ...”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="30 is exactly 3 full tens.", say="“Are all the tens full? Any left over?”", student="“A shows 30. It has 3 full tens.”", ell="Frame: “___ shows 30.”",
        tier2="Check one picture at a time; cover the others.", watch="Circling D (29). Response: “Is the last frame full?”"),
    _gd(point="Link base 10, the number and the tens.", say="“How many tens in 50?”", student="“There are 5 tens in 50.”", ell="Read each column heading aloud.",
        tier2="Build each row with real rods.", watch="Writing 3 in the number box. Response: “3 rods: count in tens.”"),
    _gd(point="Count in tens to solve a problem.", say="“Each bean bag is 10 points.”", student="“Mona has 5 bean bags in the hoop.”", ell="Act it out: throw a bean bag and say “10”.",
        tier2="Use real bean bags or cubes, one for each 10.", watch="Writing 50. Response: “50 is the points. How many bean bags?”"),
    _gd(point="Compare the tens first: 20 is greater than 19.", say="“How many full tens in each?”", student="“20 is greater than 19.”", ell="Frame: “20 has 2 tens. 19 has 1 ten.”",
        tier2="Build both on ten frames.", watch="Agreeing with Hamad. Response: “Which has more full tens?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count bundles of 10 straws.", ell="Say “ten” as you touch each bundle.", tier2="Use real bundles of straws.",
        steps="1. Touch each bundle. 2. Count in tens: 10, 20, 30. 3. Write 30.", tell="“Each bundle is 10.”", watch="Writing 3. Response: “Count in tens, not ones.”"),
    _gd(point="Ones and tens in 20.", ell="Read both sentences aloud first.", tier2="Fill 2 real ten frames.",
        steps="1. 2 full frames is 20 ones. 2. Write 20. 3. 2 full frames is 2 tens. 4. Write 2.", tell="“Ones are the counters. Tens are the full frames.”",
        watch="Writing 2 ones. Response: “How many counters in all?”"),
    _gd(point="Count rods in tens.", ell="Frame: “There are 5 tens in 50.”", tier2="Lay real rods next to the picture.",
        steps="1. Count the rods: 5 tens. 2. Count in tens: 10, 20, 30, 40, 50. 3. Write 5 and 50.", tell="“Each rod is 10.”", watch="Writing 5 in both boxes. Response: “5 tens. Count them in tens.”"),
    _gd(point="★★ Count in tens on a track.", ell="Choral count in tens first.", tier2="Put a rod on each box.",
        steps="1. 10, then 20. 2. 30, then 40. 3. 50.", tell="“Each box is 10 more.”", watch="Writing 11 or 31. Response: “Count in tens, not ones.”"),
    _gd(point="★★ Exactly 4 full tens is 40.", ell="Frame: “___ shows 40.”", tier2="Check one picture at a time.",
        steps="1. Count the tens in each picture. 2. Any ones left over? 3. Circle the ones with 4 full tens.", tell="“4 cubes is not 4 tens.”",
        watch="Circling B (4 single cubes). Response: “Is each one a ten?”"),
    _gd(point="★★ 1 more ten.", ell="Frame: “Noor has 3 tens.”", tier2="Give 2 rods; add 1 more rod.",
        steps="1. Ali has 2 tens. 2. Add 1 more ten: 3 tens. 3. Count: 10, 20, 30.", tell="“1 more ten, not 1 more one.”",
        watch="Writing 21. Response: “1 more ten. Add a whole rod.”"),
    _gd(point="★★★ Count bags of 10 in tens.", ell="Teach “bag” and “dates”; point to the 10 on each bag.", tier2="Use cups with 10 counters in each.",
        steps="1. Each bag is 10. 2. Count the bags in tens: 10, 20, 30, 40, 50. 3. Write 50.", tell="“Count the bags in tens.”",
        watch="Writing 5. Response: “5 bags, but each has 10 dates.”", reveals="Uses tens in a real context. Skip if overloaded."),
    _gd(point="★★★ 5 tens is 50, not 5.", ell="Frame: “No. 5 tens is 50.”", tier2="Count the full frames in tens.",
        steps="1. Count the full frames: 5. 2. Count in tens: 10 ... 50. 3. Circle No. 4. Write 50.", tell="“Tens are worth 10 each.”",
        watch="Agreeing with Rania. Response: “How many counters in one full frame?”", reveals="Sees a ten as 10 ones. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count the tens and name the number.", reveals="4 tens in 40.", ell="Read the sentence aloud.",
        tier2="Read aloud; let them touch each frame.", watch="Writing 4 in both boxes. Note it; do not correct during the exit ticket."),
    _gd(point="1 more ten.", reveals="50. Students who write 41 added 1 one, not 1 ten.", ell="Read “1 more ten” aloud with a rod.",
        tier2="Read aloud; allow rods.", watch="Writing 41. Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("How many dots?", dice(5), "{B}"), "5", "How many dots?", "Counting", "fluency"),
    Wm(wq("Circle the <b>longer</b> ribbon.", ribbons(120, 220)), "the bottom ribbon", "Circle the longer ribbon.", "Length", "last term"),
    Wm(wq("Count back. Write the number.", trk([10, 9, 8, None], cell=62, h=58, fs=27)), "7", "Count back: 10, 9, 8, ___", "Count back", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=17, lo=10, hi=20, unit=42, fs=26), "{B}"), "17", "What number is the arrow on?", "Number line", "last week"),
]
TF = lambda n: {"k": "tenframe", "count": n, "frames": max(1, (n + 9) // 10)}
BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
H10 = lambda *s: {"k": "hundred", "end": 50, "window": [1, 50], "shade": list(s)}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we look at a full ten frame.", steps=["Look: every box is full.", "A full frame is 10.", "Write 10."], tools=[TF(10)]),
        dict(intro="In this problem we find the tens and ones in 12.", steps=["Count the full frame: 1 ten.", "Count the rest: 2 ones.", "Write 1 and 2."], tools=[TF(12), BU(1, 2)]),
        dict(intro="In this problem we count 2 tens.", steps=["Touch each rod: 10, 20.", "Write 20."], tools=[BU(2)]),
    ],
    "ido": [
        dict(intro="In this problem we put 30 counters into ten frames.", steps=["Loose counters are hard to count.", "Fill one frame at a time.", "Count the full frames: 10, 20, 30.", "Say: “I have made 30.”"],
             tools=[TF(30), {"k": "counters", "n": 30}], point="Groups of 10 are quicker to count than ones: 3 full tens is 30 ones."),
        dict(intro="In this problem we count bundles of 10 straws.", steps=["Touch each bundle.", "Count in tens: 10, 20, 30, 40, 50.", "Write 50 straws and 5 tens."], tools=[BU(5)]),
    ],
    "wedo": [
        dict(intro="In this problem we find the pictures that show 30.", steps=["Count the tens in each picture.", "Look for ones left over.", "Exactly 3 full tens is 30.", "Circle A and C."], tools=[TF(30), BU(2, 1)]),
        dict(intro="In this problem we complete a tens table.", steps=["Count the rods in each row.", "Count in tens to find the number.", "Write the tens and the number."], tools=[BU(3)]),
        dict(intro="In this problem Mona gets 10 points for each bean bag.", steps=["Count in tens: 10, 20, 30, 40, 50.", "Draw 1 bean bag for each 10.", "Count the bean bags: 5."],
             tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}]),
        dict(intro="In this problem we check Hamad's idea about 19 and 20.", steps=["20 has 2 full tens.", "19 has 1 ten and 9 ones.", "More tens is greater.", "Circle no and greater."], tools=[TF(19), TF(20)]),
    ],
    "youdo": [
        dict(intro="In this problem we count bundles of straws.", tools=[BU(3)]),
        dict(intro="In this problem we find the ones and tens in 20.", tools=[TF(20)]),
        dict(intro="In this problem we count tens rods.", tools=[BU(5)]),
        dict(intro="In this problem we count in tens on a track.", tools=[H10(10, 20, 30, 40, 50)]),
        dict(intro="In this problem we find the pictures that show 40.", tools=[BU(4), TF(40)]),
        dict(intro="In this problem Noor has 1 more ten than Ali.", tools=[BU(3)]),
        dict(intro="In this problem each bag has 10 dates.", tools=[BU(5)]),
        dict(intro="In this problem we check Rania's idea about 5 tens.", tools=[TF(50)]),
    ],
    "exit": [
        dict(intro="In this problem we count 4 full ten frames.", steps=["Count the frames in tens: 10, 20, 30, 40.", "Write 4 and 40."]),
        dict(intro="In this problem Khalid has 1 more ten than Omar.", steps=["Omar has 4 tens: 40.", "1 more ten: 5 tens.", "Write 50."]),
    ],
}, WARM4, "In this lesson we will make 20, 30, 40 and 50 with tens. We will count the tens: 10, 20, 30.",
   "Say the dice number without counting, then check; lay real ribbons side by side; count back on fingers; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: ones, ten, tens.",
              point="10 ones make 1 ten. Counting in tens is faster: 3 tens is 30 ones, so we say 10, 20, 30."))
# sheet order (yb18): the half-width problems first, so the kept problems pair up on the 4-page sheet
L["wedo"][2]["multistep"] = False
L["youdo"] = [L["youdo"][i] for i in (0, 1, 2, 5, 3, 4, 6, 7)]

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd as _gd0


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p["guide"]
            kw = getattr(g, "kw", None)
            p["guide"] = _gd(**{**kw, "support": s}) if kw else str(g) + _gd0(support=s)


NL10 = lambda to=50, marks=(): {"k": "numberline", "from": 0, "to": to, "step": 10, "labels": "all", "marks": list(marks)}
L["exit"][0]["guide"] = _gd(**{**L["exit"][0]["guide"].kw, "tools": [TF(40), BU(4)]})
L["exit"][1]["guide"] = _gd(**{**L["exit"][1]["guide"].kw, "tools": [BU(5), NL10(50, (40, 50))]})
add_support(L, {
    "prereq": [
        S(["Put 1 counter in each box of a ten frame.", "Stop when every box is full.", "Say: “A full frame is 10.”"],
          ["Draw a ten frame: 2 rows of 5 boxes.", "Draw a dot in every box. No box is empty: 10."],
          "“Every box is full, so it is 10. We do not need to count again.”", [TF(10)]),
        S(["Fill a ten frame with 10 counters.", "Put 2 more counters beside it.", "Count the full frames: 1 ten. Count the rest: 2 ones."],
          ["Draw a full ten frame and 2 dots beside it.", "Ring the full frame: 1 ten."],
          "“12 is 1 full ten and 2 more ones. Only full frames are tens.”", [TF(12), BU(1, 2)]),
        S(["Make 2 bundles of 10 straws.", "Touch each bundle: 10, 20."], ["Draw 2 rods.", "Write 10 under the first rod and 20 under the second."],
          "“Each rod is 10. 2 tens: 10, 20.”", [BU(2), NL10(20, (10, 20))]),
    ],
    "ido": [
        S(["Tip 30 counters on the table: hard to count.", "Fill ten frames one at a time.", "Count the full frames: 10, 20, 30."],
          ["Draw 3 ten frames, all full.", "Write 10, 20, 30 under them."],
          "“Groups of 10 are easy to count: 3 full tens is 30.”", [TF(30), {"k": "counters", "n": 30, "rows": 10}]),
        S(["Bundle straws in tens with a band: 5 bundles.", "Touch each bundle: 10, 20, 30, 40, 50."],
          ["Draw 5 bundles.", "Write 10, 20, 30, 40, 50 under them."],
          "“Each bundle is 10 straws. 5 bundles is 5 tens: 50 straws.”", [BU(5), NL10(50, (10, 20, 30, 40, 50))]),
    ],
    "wedo": [
        S(["Build each picture with ten frames and counters.", "Check: are all the frames full? Any ones left over?", "Keep only exactly 3 full tens: 30."],
          ["Ring each full ten in each picture.", "Cross out any picture with a ten that is not full or ones left over."],
          "“30 is exactly 3 full tens. 21 and 29 are not 30.”", [TF(30), BU(2, 1), TF(29)]),
        S(["Build each row with tens rods: 2 rods, 3 rods, 5 rods.", "Count the rods in tens: 10, 20 ..."],
          ["Draw the rods for each row.", "Count in tens under the rods. Write the number."],
          "“The number of rods is the number of tens. Count them in tens to get the number.”", [BU(2), BU(3), BU(5)]),
        S(["Put a hoop on the floor.", "Drop 1 bean bag in for each 10 points: 10, 20, 30, 40, 50.", "Count the bean bags: 5."],
          ["Draw a hoop. Draw 1 bag and write 10, then 20 ...", "Stop at 50. Count the bags: 5."],
          "“Each bag is 10 points. 50 points is 5 tens, so 5 bags.”", [NL10(50, (10, 20, 30, 40, 50)), BU(5)]),
        S(["Build 19 on 2 ten frames: 1 full, 9 in the next.", "Build 20: 2 full frames.", "Compare the full frames."],
          ["Draw 19 and 20 on ten frames.", "Ring the full tens: 1 and 2."],
          "“20 has 2 full tens. 19 has only 1. More tens means greater.”", [TF(19), TF(20), {"k": "compare", "a": 20, "b": 19}]),
    ],
    "youdo": [
        S(["Make 3 bundles of 10 straws.", "Touch each bundle: 10, 20, 30."], ["Draw 3 bundles.", "Write 10, 20, 30 under them."],
          "“3 bundles of 10 is 30 straws.”", [BU(3)]),
        S(["Fill 2 ten frames with counters.", "Count all the counters: 20 ones.", "Count the full frames: 2 tens."],
          ["Draw 2 full ten frames.", "Ring each frame: 1 ten, 2 tens."], "“20 ones fill 2 frames, so 20 is 2 tens.”", [TF(20)]),
        S(["Lay 5 tens rods in a row.", "Touch each rod: 10, 20, 30, 40, 50."], ["Draw 5 rods.", "Write 10, 20, 30, 40, 50 under them."],
          "“5 rods is 5 tens. 5 tens is 50.”", [BU(5), NL10(50, (50,))]),
        S(["Give Ali 2 rods.", "Add 1 more rod for Noor: 3 rods.", "Count: 10, 20, 30."], ["Draw 2 rods for Ali.", "Draw 3 rods for Noor. Count in tens."],
          "“1 more ten is a whole rod, so Noor has 3 tens: 30.”", [BU(3), NL10(30, (20, 30))]),
        S(["Put a rod on each box of the track.", "Count the rods in tens as you go: 10, 20, 30, 40, 50."],
          ["Draw the track 10, ___, 30, ___, 50.", "Draw a +10 jump between each box."], "“Each box is 1 more ten: 10 more.”",
          [{"k": "numbertrack", "from": 10, "to": 50, "hide": [20, 40]}, NL10(50, (10, 30, 50))]),
        S(["Build each picture with rods, cubes or ten frames.", "Count the tens. Look for ones left over.", "Keep only exactly 4 full tens."],
          ["Ring each full ten.", "Cross out 4 loose cubes and 39."], "“40 is exactly 4 full tens. 4 cubes is only 4.”", [BU(4), TF(40), BU(3, 9)]),
        S(["Put 10 counters in each of 5 cups.", "Touch each cup: 10, 20, 30, 40, 50."], ["Draw 5 bags. Write 10 on each.", "Count in tens: 10, 20, 30, 40, 50."],
          "“Each bag has 10 dates. 5 bags is 5 tens: 50 dates.”", [BU(5), TF(50)]),
        S(["Fill 5 ten frames.", "Count all the counters in tens: 10, 20, 30, 40, 50."], ["Draw 5 full frames.", "Write 10, 20, 30, 40, 50 under them."],
          "“5 tens means 5 groups of 10. That is 50, not 5.”", [TF(50), BU(5)]),
    ],
    "exit": [
        S(["Fill 4 ten frames.", "Count the full frames in tens: 10, 20, 30, 40."], ["Draw 4 full frames.", "Write 10, 20, 30, 40 under them."],
          "“4 full tens is 40.”", [TF(40), BU(4)]),
        S(["Give Omar 4 rods.", "Add 1 more rod for Khalid: 5 rods.", "Count in tens: 50."], ["Draw 4 rods, then 1 more rod.", "Count: 10, 20, 30, 40, 50."],
          "“1 more ten is a whole rod: 40, then 50.”", [BU(5), NL10(50, (40, 50))]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count the dots on a die.", steps=["Look at the dots.", "Say how many without counting.", "Count to check. Write 5."],
        point="The 5 pattern is 4 corners and 1 in the middle. We can see 5 at once.", ell="Frame: “There are 5 dots.”",
        tier2="Touch each dot as you count.", watch="Counting the middle dot twice. Response: “Touch each dot once.”",
        tools=[{"k": "dotcards", "n": 5, "layout": "dice"}],
        support=S(["Put 5 counters in the dice pattern.", "Touch and count: 1, 2, 3, 4, 5."], ["Draw the 5 dots.", "Check off each dot as you count."],
                  "“4 corners and 1 in the middle make 5.”", [{"k": "dice", "n": 1, "value": 5}, {"k": "tenframe", "count": 5}])),
    _gd(intro="In this box we compare 2 ribbons.", steps=["Look at the left ends: they line up.", "Look at the right ends.", "Circle the ribbon that goes further: the bottom one."],
        point="When the ends line up, the longer ribbon goes further at the other end.", ell="Frame: “The bottom ribbon is longer.”",
        tier2="Lay 2 real ribbons side by side.", watch="Circling the top ribbon. Response: “Which goes further?”",
        tools=[{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}],
        support=S(["Lay 2 paper strips with the left ends lined up.", "Run a finger to the right ends. Which goes further?"],
                  ["Draw 2 lines that start at the same place.", "Ring the one that goes further."],
                  "“Line up the ends. The one that goes further is longer.”",
                  [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}], "units": True}])),
    _gd(intro="In this box we count back from 10.", steps=["Say 10, 9, 8.", "Say the next number back: 7.", "Write 7."],
        point="Counting back, each number is 1 less: 10, 9, 8, 7.", ell="Frame: “10, 9, 8, 7.”",
        tier2="Hold up 10 fingers. Put 1 down each time.", watch="Writing 9. Response: “Count back past 8.”",
        tools=[{"k": "numbertrack", "from": 10, "to": 7, "hide": [7]}],
        support=S(["Build cube towers of 10, 9 and 8.", "Lift 1 cube off 8: 7."], ["Draw the track 10, 9, 8, ___.", "Jump back 1 box: 7."],
                  "“Back 1 is 1 less: 7.”", [{"k": "numbertrack", "from": 10, "to": 7, "hide": [7]}, {"k": "fingers", "n": 7, "hide": True}])),
    _gd(intro="In this box we read a number line.", steps=["Find 10 at the start.", "Count on along the tick marks: 11, 12 ... 17.", "Write 17."],
        point="Each tick mark is 1 more. We count the tick marks from 10 to the arrow.", ell="Frame: “The arrow is on 17.”",
        tier2="Put a finger on 10 and jump along the tick marks.", watch="Writing 16 or 18. Response: “Count each tick mark once.”",
        tools=[{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 17, "show": "?"}], "answer": 17}],
        support=S(["Make a floor line 10 to 20 with tape.", "Start on 10. Jump and count: 11, 12 ... 17."],
                  ["Draw a line 10 to 20 with tick marks.", "Jump from 10 to the arrow, counting each tick mark."],
                  "“Each tick mark is 1 more. 7 jumps after 10 is 17.”",
                  [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 17, "show": "?"}], "answer": 17},
                   {"k": "tenframe", "count": 17, "frames": 2}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 5, "layout": "dice"}, {"k": "flashdots", "n": 5, "style": "dice", "seconds": 2}, {"k": "tenframe", "count": 5}],
        [{"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}, {"k": "cube", "towers": [5, 9]}],
        [{"k": "numbertrack", "from": 10, "to": 7, "hide": [7]}, {"k": "numberline", "from": 7, "to": 10, "labels": "all", "marks": [{"at": 7, "show": "?", "answer": 7}]}, {"k": "cube", "towers": [7, 8, 9, 10]}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 17, "show": "?"}], "answer": 17}, {"k": "numbertrack", "from": 10, "to": 20}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 10, "frames": 1}, {"k": "dotcards", "n": 10, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "tenframe", "count": 12, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 12}, {"k": "cube", "n": 12}],
        [{"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 20, "frames": 2}],
    ],
    "ido": [
        [{"k": "tenframe", "count": 30, "frames": 3}, {"k": "bundles", "tens": 3, "ones": 0}, {"k": "cube", "n": 30}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
    ],
    "wedo": [
        [{"k": "tenframe", "count": 30, "frames": 3}, {"k": "bundles", "tens": 3, "ones": 0}, {"k": "cube", "n": 30}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 30, "frames": 3}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "hundred", "window": [1, 50]}],
        [{"k": "cube", "towers": [19, 20, 9]}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [19, 20, 9]}, {"k": "tenframe", "count": 19, "frames": 2}],
    ],
    "youdo": [
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 30, "frames": 3}],
        [{"k": "tenframe", "count": 20, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 20}, {"k": "cube", "n": 20}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 30, "frames": 3}],
        [{"k": "hundred", "end": 50, "window": [1, 50], "shade": [10, 20, 30, 40, 50]}, {"k": "numberline", "from": 0, "to": 50, "labels": "all", "step": 10, "marks": [10, 20, 30, 40, 50]}, {"k": "bundles", "tens": 1, "ones": 0}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 40, "frames": 4}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
        [{"k": "tenframe", "count": 50, "frames": 5}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "cube", "n": 50}],
    ],
    "exit": [
        [{"k": "tenframe", "count": 40, "frames": 4}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "cube", "n": 40}],
        [{"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "tenframe", "count": 50, "frames": 5}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "dotcards", "n": 5, "layout": "dice"}, {"k": "dotcards", "n": 5, "layout": "line"}),
        ({"k": "unitmeasure", "items": [{"name": "top", "len": 5, "color": "red"}, {"name": "bottom", "len": 9, "color": "blue"}]}, {"k": "matchline", "a": 5, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "lengths"}),
        ({"k": "cube", "towers": [10, 9, 8]}, {"k": "numbertrack", "from": 8, "to": 10}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 10}, {"k": "numbertrack", "from": 10, "to": 20}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 1}, {"k": "tenframe", "count": 2}),
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 2}),
        ({"k": "bundles", "tens": 2, "ones": 0}, {"k": "base10", "a": 20, "op": "show", "cols": ["T", "O"]}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 30, "frames": 3}, {"k": "tenframe", "count": 3}),
        ({"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides", "vertices"]}, {"k": "bundles", "tens": 5, "ones": 0}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 3}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}),
        ({"k": "countmat", "n": 1, "kind": "counter", "layout": "scatter"}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
        ({"k": "tenframe", "count": 19, "frames": 2}, {"k": "cube", "towers": [19, 20, 9]}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 20}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}),
        ({"k": "bundles", "tens": 1, "ones": 0}, {"k": "numbertrack", "from": 10, "to": 50}),
        ({"k": "tenframe", "count": 4}, {"k": "cube", "n": 4}),
        ({"k": "jug", "scale": False, "jugs": [0.8, 0.3]}, {"k": "equalgroups", "groups": 5, "each": 10, "total": "?", "answer": 50}),
        ({"k": "tenframe", "count": 50, "frames": 5}, {"k": "bundles", "tens": 5, "ones": 0}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 40, "frames": 4}, {"k": "bundles", "tens": 4, "ones": 0}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'dotcards', 'n': 5, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the longer ribbon.', at='bottom', correct_when='Points to the bottom ribbon', tool={'k': 'unitmeasure', 'items': [{'name': 'top', 'len': 5, 'color': 'red'}, {'name': 'bottom', 'len': 9, 'color': 'blue'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'numbertrack', 'from': 10, 'to': 7, 'hide': [7]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[16, 17, 18], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [{'at': 17, 'show': '?'}], 'answer': 17}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[0, 1, 2], answer=1, correct_when='Shows 1 (fingers or the 1 card): 1 (1 ten and 2 ones)', tool={'k': 'tenframe', 'count': 12, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'bundles', 'tens': 2, 'ones': 0}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me: what number?', frame='3 ten frames are full, so I have made ___.', correct_when='Says it (or points while the adult says it): 3 ten frames are full, so I have made 30.', tool={'k': 'tenframe', 'count': 30, 'frames': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many straws.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 50 straws. 5 tens.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the pictures that show 30.', correct_when='Points to A and C. B is 21. D is 29.', tool={'k': 'tenframe', 'count': 30, 'frames': 3}),
        dict(mode='say', prompt='Say the answer.', frame='2 tens · 30 · 50 and ___ tens', correct_when='Says it (or points while the adult says it): 2 tens · 30 · 50 and 5 tens', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='fingers', prompt='Show how many bean with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 bean bags', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Hamad right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 20 is 2 full tens. 19 is 1 ten and 9 ones. 20 is greater.', tool={'k': 'cube', 'towers': [19, 20, 9]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many straws.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30 straws', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='say', prompt='Say the number sentence.', frame='20 ones · ___ tens', correct_when='Says it (or points while the adult says it): 20 ones · 2 tens', tool={'k': 'tenframe', 'count': 20, 'frames': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show how many tens with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): There are 5 tens in 50.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 3 tens. 30.', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='say', prompt='Say the answer.', frame='20, ___', correct_when='Says it (or points while the adult says it): 20, 40', tool={'k': 'hundred', 'end': 50, 'window': [1, 50], 'shade': [10, 20, 30, 40, 50]}),
        dict(mode='point', prompt='Point to the pictures that show 40.', correct_when='Points to A and C. B is 4. D is 39.', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many dates.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 50 dates', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rania right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 5 tens is equal to 50.', tool={'k': 'tenframe', 'count': 50, 'frames': 5}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many tens with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): There are 4 tens in 40.', tool={'k': 'tenframe', 'count': 40, 'frames': 4}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 50', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _frames(t, stars=None, done=False):
    """the I Do 1 type: t full ten frames; how many tens, what number. done: the tens are counted (written) already."""
    work = (fr(f"{t} full ten frames.") + fr(f"{t} tens = {{B}}")) if done else fr(STEM)
    p = dict(prompt="How many tens? What number?", svg=tfn(10 * t, cell=26, per=min(t, 3)), work=work, a=f"There are {t} tens in {10 * t}.")
    if stars: p["stars"] = stars
    sup = S([f"Fill {t} ten frames with counters.", f"Count the full frames in tens: {', '.join(str(10 * i) for i in range(1, t + 1))}."],
            [f"Draw {t} full ten frames.", f"Write {', '.join(str(10 * i) for i in range(1, t + 1))} under them."],
            f"“{t} full frames is {t} tens: {10 * t}.”", [TF(10 * t), BU(t)])
    best = [TF(10 * t), BU(t), NL10(50, tuple(10 * i for i in range(1, t + 1)))]
    tools = (TF(10 * t), BU(t))
    np = dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10 * t - 1, 10 * t, 10 * t + 1], answer=10 * t,
              correct_when=f'Shows the {10 * t} card: There are {t} tens in {10 * t}.', tool=TF(10 * t))
    return p, sup, best, tools, np


_FT = "Reteach the prerequisite: a full ten frame is 10. Fill a frame with real counters and say “1 ten”."
_C10 = "Reteach the prerequisite: count in tens to 50. Clap and count: 10, 20, 30, 40, 50."
# decision 7: a partly worked We Do 1 (the I Do 1 type): the counters are in 5 full frames and the tens are written; students write 50
p, sup, best, tools, np = _frames(5, done=True)
p["notes"] = "Partly worked: the counters are already in 5 full ten frames and the first line says 5 tens. Students count in tens and write 50."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="The counters are already in ten frames: 5 full frames. 5 tens is 50.",
                 steps=["Read the first line together: 5 full ten frames.", "Touch each frame: 10, 20, 30, 40, 50.", "Students write 50 in the box."],
                 say="“5 ten frames are full. Count them in tens: 10, 20 ...”", student="“5 tens = 50. I have made 50.”",
                 ell="Point to each full frame and say “ten”.", tier2="Fill 5 real ten frames, one frame at a time.",
                 watch="Writing 5. Response: “5 tens means 5 full frames: 10, 20, 30, 40, 50.”", stuck=_C10, tools=[TF(50), BU(5)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (how many tens, what number): new ten frames 20 and 30, then the 5 rods (50)
from defs._cpvfix import move  # noqa: E402
move(L, "youdo", 2, 0)                                # 5 rods: “How many tens? What number?”
for t, at in ((2, 0), (3, 1)):
    p, sup, best, tools, np = _frames(t, stars=1)
    add_problem(L, "youdo", p,
                dict(intro=f"In this problem we count {t} full ten frames.", point=f"★ {t} full frames is {t} tens: {10 * t}.",
                     steps=[f"Count the full frames: {t} tens.", f"Count in tens: {', '.join(str(10 * i) for i in range(1, t + 1))}.", f"Write {t} and {10 * t}."],
                     tell="“Each full frame is 10.”", ell=f"Frame: “There are {t} tens in {10 * t}.”", tier2="Fill real ten frames.",
                     watch=f"Writing {t} in both boxes. Response: “{t} tens. Now count them in tens.”", stuck=_FT, tools=[TF(10 * t), BU(t)]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: 1 to 1 counting to 10. Put 1 counter in each box and count."), (None, _FT), (None, None)],
    "ido": [(None, _FT), (None, _C10)],
    "wedo": [(None, None), (None, _FT), (None, _C10), (None, _C10), (None, _FT)],
    "youdo": [(None, None), (None, None), (None, "Reteach the prerequisite: a rod is 10. Lay 10 cubes along a rod: the same."), (None, _C10),
              (None, "Reteach the prerequisite: a full ten frame is 10 ones. Fill 2 frames and count all the counters."),
              (None, "Reteach the prerequisite: 1 more ten. Add 1 rod to 2 rods and count in tens."), (None, _C10),
              (None, "Reteach the prerequisite: a ten is 10 ones, not 1. Lay 10 cubes along 1 rod."), (None, _C10),
              (None, "Reteach the prerequisite: a ten is 10 ones. Count the counters in one full frame: 10.")],
    "exit": [("“Read it yourself. Count the tens.”", _FT), ("“Read it yourself. 1 more ten.”", "Reteach the prerequisite: 1 more ten. Add 1 rod to 4 rods and count in tens.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “How many tens? What number?” problems
