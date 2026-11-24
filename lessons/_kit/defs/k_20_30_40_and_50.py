"""Kindergarten · 20, 30, 40 and 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 2 teaching slides, worksheet, answers, true or false,
TA pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a loose pile of counters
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

STEM = "There are {S} tens in {B}."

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
        dict(q=f'How many tens? How many ones?<div class="vis">{tfn(12, cell=20)}</div>' + fr("{S} ten and {S} ones"), a="1 ten and 2 ones", slide="12: how many tens? How many ones?"),
        dict(q=f'<div class="vis">{rods(2, s=14)}</div><p class="big">2 tens = {SBOX}</p>', a="20", slide="2 tens is equal to ___"),
    ],
    intro=dict(
        vocab=[("ones", "single things"), ("ten", "10 ones together"), ("tens", "how many full groups of 10")],
        svg=tfn(30, cell=34, per=3),
        rule="Group the ones into tens. Count the tens: 10, 20, 30. 3 tens make 30.",
        stem="There are ___ ones in ___. There are ___ tens in ___.",
    ),
    ido=[
        dict(prompt="Are these counters easy to count? We put them in ten frames.", svg=svg.stack(scatter(30, w=400, h=140), tfn(30, cell=26, per=3), gap=22),
             work=fr("{S} ten frames are full, so I have made {B}."), a="3 ten frames are full, so I have made 30.",
             notes="ASK: 'Easy to count?' (no: they move about). DO: Fill ten frames one at a time. SAY: '3 ten frames are full. 10, 20, 30. I have made 30.'"),
        dict(prompt="How many straws? Count the bundles in tens.", svg=bundles(5, s=1.1), work=frs("There are {B} straws.", "There are {S} tens."),
             a="50 straws. 5 tens.",
             notes="DO: Touch each bundle: '10, 20, 30, 40, 50.' SAY: 'There are 50 ones in 50. There are 5 tens in 50.' Stress the plural: tens."),
        dict(prompt="How many tens? What number?", svg=rods(4, s=22, gap=10), work=fr(STEM), a="There are 4 tens in 40.",
             notes="SAY: 'Each rod is 1 ten.' Touch each rod: '1 ten, 2 tens, 3 tens, 4 tens.' Then count in tens: '10, 20, 30, 40.'"),
    ],
    wedo=[
        dict(prompt="Which pictures show 30? Circle the letters.",
             svg=options([("A", tfn(30, cell=21, per=3)), ("B", bundles(2, loose=1, s=1.0)), ("C", trays(3, "apple", s=20, per=3)), ("D", tfn(29, cell=21, per=3))]),
             a="A and C. B is 21. D is 29.",
             notes="ASK: 'Are all the tens full? Any left over?' Partners check each picture: count the tens, then any ones. Only exactly 3 full tens is 30."),
        dict(prompt="Complete the table.", svg=tens_tab([(2, True, False), (3, False, True), (5, False, False)], s=9, cw=(190, 110, 160)),
             a="2 tens · 30 · 50 and 5 tens",
             notes="Partners: A touches each rod and counts in tens, B fills the box. ASK: 'How many tens in 50?' (5)."),
        dict(prompt="Mo scores 10 points for each bean bag in the hoop. Mo scores 50 points. How many bean bags are in the hoop?",
             svg=_w(hoop_throw(0, 0, s=44)), work=fr("10, 20, 30, 40, 50.") + fr("Mo has {B} bean bags in the hoop."), a="5 bean bags",
             notes="DO: Draw a bean bag in the hoop for each 10 as you count: '10, 20, 30, 40, 50.' ASK: 'How many bean bags?' (5)."),
        dict(prompt="Tiny says: “19 is greater than 20, because 9 is greater than 0.” Is Tiny right?", svg=named([("19", 19), ("20", 20)], cell=22),
             work=yes_no() + fr("20 is " + pick("greater", "less") + " than 19."), a="No. 20 is 2 full tens. 19 is 1 ten and 9 ones. 20 is greater.",
             notes="ASK: 'How many full tens in 20? In 19?' Build both on ten frames. SAY: '2 full tens is more than 1 ten and 9.'"),
    ],
    youdo=[
        dict(stars=1, prompt="How many straws?", svg=bundles(3, s=1.1), work=fr("There are {B} straws."), a="30 straws"),
        dict(stars=1, prompt="Complete the sentences.", svg=tfn(20, cell=26, per=2), work=frs("There are {B} ones in 20.", "There are {S} tens in 20."), a="20 ones · 2 tens"),
        dict(stars=1, prompt="How many tens? What number?", svg=rods(5, s=20, gap=8), work=fr(STEM), a="There are 5 tens in 50."),
        dict(stars=2, prompt="Count in tens. Complete the track.", svg=trk([10, None, 30, None, 50], cell=66, h=56, fs=27), a="20, 40"),
        dict(stars=2, prompt="Which pictures show 40? Circle the letters.",
             svg=options([("A", rods(4, s=16, gap=7)), ("B", loose(4, s=26)), ("C", tfn(40, cell=19, per=2)), ("D", bundles(3, loose=9, s=0.9))]),
             a="A and C. B is 4. D is 39."),
        dict(stars=2, prompt="Ali has 2 tens. Noor has 1 more ten than Ali. What is Noor's number?", svg=rods(2, s=20, gap=8),
             work=frs("Noor has {S} tens.", "Noor's number is {B}."), a="3 tens. 30."),
        dict(stars=3, prompt="Each bag has 10 dates. How many dates are there?", svg=packs10(5, s=44), work=fr("There are {B} dates."), a="50 dates"),
        dict(stars=3, prompt="Tiny says: “5 tens is equal to 5.” Is Tiny right?", svg=tfn(50, cell=19, per=5),
             work=yes_no() + fr("5 tens = {B}"), a="No. 5 tens is equal to 50."),
    ],
    exit=[
        dict(wide=True, prompt="4 full ten frames. There are ___ tens in ___.", svg=tfn(40, cell=26, per=4), work=fr(STEM), a="There are 4 tens in 40."),
        dict(wide=True, prompt="Ron has 4 tens. Sam has 1 more ten than Ron. What is Sam's number?", work=fr("Sam's number is {B}."), a="50"),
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
<div class="dnm"><b>Gate:</b> if a full ten frame is still counted one by one, stay here. Run the TA pre-teach: 10 counters into a frame, “10 ones is equal to 1 ten.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ones</b> = single things</li><li><b>ten</b> = 10 ones together</li><li><b>tens</b> = how many full groups of 10</li></ul>
<h4>Teacher words</h4><ul><li>“Are these easy to count? What could we do?”</li><li>“How many full tens?”</li><li>“3 ten frames are full, so I have made ...?”</li></ul>
<h4>Routine</h4><p>Group it, count the tens, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show a loose pile: hard to count.</li><li>Fill ten frames: 3 full frames.</li><li>Count the tens: 10, 20, 30.</li><li>Say both sentences: 30 ones, 3 tens.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “3” for 3 tens:</b> “3 tens means 3 full tens: 10, 20, 30.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each ten and counts in tens. B writes the number. Swap.</p>
<h4>Watch for</h4><ul><li><b>Accepts 21 or 29 as 30:</b> “Are all the tens full? Any left over?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and tens rods on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: group into tens, count the tens, name 20, 30, 40 and 50. Leave the picture sort (★★) and the dates and Tiny problems (★★★) until counting tens is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 tens in 40: counts the tens and names the number.</li><li>1 more ten than 4 tens is 50.</li></ul>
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
        watch="Writing 2. Response: “2 tens means 2 groups of 10: 10, 20.”", stuck="Gate: if this breaks, run the TA pre-teach first."),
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
    _gd(point="Count in tens to solve a problem.", say="“Each bean bag is 10 points.”", student="“Mo has 5 bean bags in the hoop.”", ell="Act it out: throw a bean bag and say “10”.",
        tier2="Use real bean bags or cubes, one for each 10.", watch="Writing 50. Response: “50 is the points. How many bean bags?”"),
    _gd(point="Compare the tens first: 20 is greater than 19.", say="“How many full tens in each?”", student="“20 is greater than 19.”", ell="Frame: “20 has 2 tens. 19 has 1 ten.”",
        tier2="Build both on ten frames.", watch="Agreeing with Tiny. Response: “Which has more full tens?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count bundles of 10 straws.", ell="Say “ten” as you touch each bundle.", tier2="Use real bundles of straws.",
        steps="1. Touch each bundle. 2. Count in tens: 10, 20, 30. 3. Write 30.", tell="“Each bundle is 10.”", watch="Writing 3. Response: “Count in tens, not ones.”"),
    _gd(point="Ones and tens in 20.", ell="Read both sentences aloud first.", tier2="Fill 2 real ten frames.",
        steps="1. 2 full frames is 20 ones. 2. Write 20. 3. 2 full frames is 2 tens. 4. Write 2.", tell="“Ones are the counters. Tens are the full frames.”",
        watch="Writing 2 ones. Response: “How many counters altogether?”"),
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
        watch="Agreeing with Tiny. Response: “How many counters in one full frame?”", reveals="Sees a ten as 10 ones. Skip if overloaded."),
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
        dict(intro="In this problem we count tens rods.", steps=["Count the rods: 4 tens.", "Count in tens: 10, 20, 30, 40.", "Write 4 and 40."], tools=[BU(4), H10(10, 20, 30, 40)]),
    ],
    "wedo": [
        dict(intro="In this problem we find the pictures that show 30.", steps=["Count the tens in each picture.", "Look for ones left over.", "Exactly 3 full tens is 30.", "Circle A and C."], tools=[TF(30), BU(2, 1)]),
        dict(intro="In this problem we complete a tens table.", steps=["Count the rods in each row.", "Count in tens to find the number.", "Write the tens and the number."], tools=[BU(3)]),
        dict(intro="In this problem Mo scores 10 points for each bean bag.", steps=["Count in tens: 10, 20, 30, 40, 50.", "Draw 1 bean bag for each 10.", "Count the bean bags: 5."],
             tools=[{"k": "numberline", "from": 0, "to": 50, "step": 10, "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}]),
        dict(intro="In this problem we check Tiny's idea about 19 and 20.", steps=["20 has 2 full tens.", "19 has 1 ten and 9 ones.", "More tens is greater.", "Circle no and greater."], tools=[TF(19), TF(20)]),
    ],
    "youdo": [
        dict(intro="In this problem we count bundles of straws.", tools=[BU(3)]),
        dict(intro="In this problem we find the ones and tens in 20.", tools=[TF(20)]),
        dict(intro="In this problem we count tens rods.", tools=[BU(5)]),
        dict(intro="In this problem we count in tens on a track.", tools=[H10(10, 20, 30, 40, 50)]),
        dict(intro="In this problem we find the pictures that show 40.", tools=[BU(4), TF(40)]),
        dict(intro="In this problem Noor has 1 more ten than Ali.", tools=[BU(3)]),
        dict(intro="In this problem each bag has 10 dates.", tools=[BU(5)]),
        dict(intro="In this problem we check Tiny's idea about 5 tens.", tools=[TF(50)]),
    ],
    "exit": [
        dict(intro="In this problem we count 4 full ten frames.", steps=["Count the frames in tens: 10, 20, 30, 40.", "Write 4 and 40."]),
        dict(intro="In this problem Sam has 1 more ten than Ron.", steps=["Ron has 4 tens: 40.", "1 more ten: 5 tens.", "Write 50."]),
    ],
}, WARM4, "In this lesson we will make 20, 30, 40 and 50 with tens. We will count the tens: 10, 20, 30.",
   "Say the dice number without counting, then check; lay real ribbons side by side; count back on fingers; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: ones, ten, tens.",
              point="10 ones make 1 ten. Counting in tens is faster: 3 tens is 30 ones, so we say 10, 20, 30."))
