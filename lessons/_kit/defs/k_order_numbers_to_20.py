"""Kindergarten · Order numbers to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 12 teaching slides, worksheet, answers, true or false,
TA pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: named ten-frame panels,
cube towers, a 0 to 20 number line with ringed numbers, number and word cards, tile rows and ten frames to fill."""
import svg
from lessons import SBOX, choices, yes_no
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, dice, group, slots, vis
SL = vis(slots())
from defs._w07_k import (frames20, named, line20, cmpc, cards, word_cards, tiles, ctowers, objs, ribbons,
                         fr, frs, pick)
from defs.k_number_bonds_to_10 import wshapes
from defs._k_w09 import tfn

ROW = None  # yb18: the order is written in 3 boxes drawn as a picture (slots), so the cell can stay half width

L = dict(
    id="K_Order_numbers_to_20", warm_h=30, check_h=46,
    tools=["numberline", "tenframe", "cube", "counters"],
    grade="Kindergarten",
    title="Order numbers to 20",
    ican="I can put numbers to 20 in order, smallest first or greatest first.",
    ccss="K.CC.C.7, 1.NBT.B.3",
    wrm="WRM Year 1 · Spring Block 1 · Step 12",
    warm_domains=["Words", "Count", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Write the number.<p class="big"><b>eight</b> = {SBOX}</p>', a="8", slide="Write the number: eight = ___"),
             high=dict(q=f'Write the number.<p class="big"><b>seventeen</b> = {SBOX}</p>', a="17", slide="Write the number: seventeen = ___")),
        dict(low=dict(q=f'How many stars?<div class="vis">{objs("star", 8, s=38)}</div><p class="big">{SBOX}</p>', a="8", slide="How many stars?"),
             high=dict(q=f'How many apples?<div class="vis">{objs("apple", 13, s=34)}</div><p class="big">{SBOX}</p>', a="13", slide="How many apples?")),
        dict(low=dict(q=f'Which shape is a <b>circle</b>? Circle it.<div class="vis">{wshapes("tri", "square", "circle_s")}</div>', a="the circle (3rd shape)", slide="Which shape is a circle? Circle it."),
             high=dict(q=f'Circle <b>all</b> the squares.<div class="vis">{wshapes("square", "rect", "tri", "square_s")}</div>', a="the 1st and 4th shapes (2 squares)", slide="Circle all the squares.")),
        dict(low=dict(q=f'Circle the <b>longer</b> ribbon.<div class="vis">{ribbons(200, 120)}</div>', a="the top ribbon", slide="Circle the longer ribbon."),
             high=dict(q=f'Circle the <b>2</b> ribbons that are the same length.<div class="vis">{ribbons(150, 210, 150)}</div>', a="the top and bottom ribbons", slide="Circle the 2 ribbons that are the same length.")),
    ],
    prereq=[
        dict(q=f'Circle the <b>greater</b> number.{choices([14, 16])}', a="16", slide="Circle the greater number: 14 or 16."),
        dict(q=f'What number?<div class="vis">{nc(frames20(19, cell=20))}</div><p class="big">{SBOX}</p>', a="19", slide="What number is on the ten frames?"),
        dict(q=f'Circle the tower with the <b>fewest</b> cubes.<div class="vis">{ctowers([5, 2, 7], s=16, gap=34)}</div>', a="the 2nd tower (2 cubes)", slide="Which tower has the fewest cubes?"),
    ],
    intro=dict(
        vocab=[("greatest", "the most"), ("smallest", "the least"), ("order", "put in a line by size")],
        svg=line20(ring=(13, 15, 18), write=False, unit=36, fs=22),
        rule="Find each number on the line. The one furthest along is the greatest. Say “smallest first” or “greatest first”, then write them.",
        stem="___ is the greatest. ___ is the smallest. In order: ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Write the numbers in order. Start with the smallest.", svg=nc(named([("Mo", 19), ("Max", 8), ("Kim", 11)], cell=24)),
             work=SL, a="8, 11, 19",
             notes="ASK: 'Do all the numbers have a ten?' Max's 8 has no ten, so it is the smallest. 19 has the most ones after the ten: greatest. Then order: 8, 11, 19."),
        dict(prompt="Circle 13, 18 and 15. Write them greatest first. Then smallest first.", svg=line20(lo=10, hi=20, unit=44, fs=28),
             work=SL + SL, a="18, 15, 13 · 13, 15, 18. 15 stays in the middle.",
             notes="DO: Circle each number. SAY: '18 is furthest along: greatest.' Read back from the right, then from the left. ASK: 'What do you notice?' The middle number stays the same; the ends swap."),
    ],
    wedo=[
        dict(prompt="Write the numbers in order. Start with the smallest.", svg=word_cards(["nineteen", "zero", "fifteen"]),
             work=SL, a="0, 15, 19",
             notes="Partners write the number under each word first. ASK: 'Zero is nothing at all. Is it the smallest?' Yes. Then 15, then 19."),
        dict(prompt="Do all the numbers have a ten? Write them in order, smallest first.", svg=nc(named([("8", 8), ("17", 17), ("14", 14)], cell=22)),
             work=SL, a="8, 14, 17",
             notes="ASK: 'Which number has no ten?' 8: it is the smallest. 'Now 17 and 14: both have a ten. Compare the ones.' 14, then 17."),
        dict(prompt="Tiny writes numbers from greatest to smallest. What could the missing number be?", svg=cards([17, None, 13]),
             work=big("{B}"), a="14, 15 or 16 (any one)",
             notes="ASK: 'Less than 17 and greater than 13: which numbers?' Point to them on the line. 'Can it be 17?' No: it must be smaller than 17."),
        dict(prompt="True or false? If I order 3, 15 and 10 either way, 10 is in the middle.", svg=cards([3, 15, 10]),
             work=f'<p class="frame">{pick("True", "False")}</p>', a="True. 3, 10, 15 and 15, 10, 3: 10 is in the middle.",
             notes="Partners order them smallest first, then greatest first. ASK: 'What stays the same?' 10 is in the middle both ways."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the <b>greatest</b> number.", work=choices([12, 7, 15]), a="15"),
        dict(stars=1, prompt="Write the numbers in order. Start with the smallest.", svg=cards([12, 8, 15]),
             work=SL, a="8, 12, 15"),
        dict(stars=1, prompt="Write the numbers in order. Start with the smallest.", svg=cards([20, 13, 9]),
             work=SL, a="9, 13, 20"),
        dict(stars=2, prompt="Count the tiles in each row. Write the numbers, greatest first.", svg=tiles([9, 17, 14]),
             work=SL, a="17, 14, 9"),
        dict(stars=2, prompt="Write the numbers in order. Start with the greatest.", svg=cards([16, 7, 13]),
             work=SL, a="16, 13, 7"),
        dict(stars=2, prompt="Write the numbers in order. Start with the smallest.", svg=word_cards(["eleven", "19", "eighteen"]),
             work=SL, a="11, 18, 19"),
        dict(stars=3, prompt="The numbers go smallest to greatest. Draw counters in the middle frames. How many could there be?",
             svg=svg.side_by_side(frames20(9, cell=18), frames20(0, cell=18, nf=2).replace('<svg ', '<svg data-write="1" ', 1), frames20(17, cell=18), gap=26),
             work=fr("I drew {B} counters."), a="Any number from 10 to 16 (more than 9, fewer than 17)."),
        dict(stars=3, prompt="Tiny writes greatest first: 9, 15, 12. Is Tiny right?", svg=cards([9, 15, 12]),
             work=yes_no() + SL, a="No. 15, 12, 9. 9 has no ten, so it is the smallest."),
    ],
    exit=[
        dict(wide=True, prompt="Write in order, smallest first: 16, 18, 17.", svg=cards([16, 18, 17]), work=SL, a="16, 17, 18"),
        dict(wide=True, prompt="Write in order, greatest first: 9, 20, 19.", svg=cards([9, 20, 19]), work=SL, a="20, 19, 9"),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 12), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 12 · Order numbers to 20"
L["guide_url"] = "https://drive.google.com/file/d/14g8Ckp-Uv7j9TFs1poYX1502znbBwsXo/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Three numbers to 20 can go in order, smallest first or greatest first: “___ is the greatest. ___ is the smallest. In order: ___, ___, ___.”</p>
<div class="dnm"><b>Do not miss:</b> check the tens first. If only one number has no ten, it is the smallest. Order both ways: the ends swap, the middle stays.</div>
<h4>Key model</h4><p>The 0 to 20 number line as an ordering track (further along is greater), with ten frames to make “more” visible.</p>
<h4>Avoid</h4><p>Judging by the ones digit alone (“9 is greater than 15”). Ordering only one way.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: number words, count, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Compare two numbers: 14 &lt; 16.</li><li>Read a teen number on ten frames: 19.</li><li>Fewest: the tower of 2.</li></ul>
<div class="dnm"><b>Gate:</b> if comparing two numbers is not secure, ordering three will not be. Run the TA pre-teach first: build cube towers, say “___ has the most. ___ has the fewest.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greatest</b> = the most</li><li><b>smallest</b> = the least</li><li><b>order</b> = put in a line by size</li></ul>
<h4>Teacher words</h4><ul><li>“Which is the greatest? How do you know?”</li><li>“Do all the numbers have tens?”</li><li>“Are we starting with the smallest or the greatest?”</li></ul>
<h4>Routine</h4><p>Find each number on the line, find the greatest and the smallest, say the direction word, write the order.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the three numbers.</li><li>Check the tens: a number with no ten is the smallest.</li><li>Find the greatest, then the smallest.</li><li>Say “smallest first” or “greatest first”, then write.</li><li>Order the other way: the ends swap.</li></ol>
<h4>Watch for</h4><ul><li><b>Orders one way only:</b> “Now start with the greatest. Read it backwards.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A finds the greatest and the smallest, B writes the order. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says 0 is not a number:</b> “Zero is none at all. It is the smallest.”</li><li><b>Picks 17 for the missing number:</b> “It must be smaller than 17.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 20 number line and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: find the greatest and the smallest, then order 3 numbers both ways. Leave the word cards and the missing-counters problem (★★★) until ordering is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>16, 17, 18: orders smallest first.</li><li>20, 19, 9: orders greatest first.</li></ul>
<h4>Show call</h4><p>Ring 4, 11 and 7 on the 0 to 20 line. “Which is greatest? Which is smallest? Order them, greatest first.” (11, 7, 4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is the greatest.” “___ is the smallest.” “In order: ___, ___, ___.”</p><h4>Support</h4><p>A 0 to 20 number line, ten frames and cubes on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: say the word slowly and show it with counters before writing the number; touch and count each picture once; trace each shape with a finger; lay real ribbons or strips side by side.")
for p, g in zip(L["prereq"], [
    _gd(point="Compare two numbers with &lt; or &gt;.", say="“Is 14 greater or less than 16?”", ell="Frame: “14 is less than 16.”", tier2="Find both on the 0 to 20 line.",
        watch="Writing &gt;. Response: “Say the words first. The open side faces the greater number.”"),
    _gd(point="Read a teen number on ten frames.", say="“One full ten and how many more?”", ell="Frame: “1 ten and 9 ones is 19.”", tier2="Count on from 10 along the second frame.",
        watch="Writing 9 (forgets the ten). Response: “The full frame is 10. Count on: 11, 12 ...”"),
    _gd(point="Fewest means the least.", say="“Which tower has the fewest cubes?”", ell="Teach “fewest” with a small pinch gesture.", tier2="Build the three towers with real cubes.",
        watch="Pointing to the tallest. Response: “Fewest is the least. Which is shortest?”", stuck="Gate: if this breaks, run the TA pre-teach towers first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Ordering is comparing three numbers: find the greatest and the smallest.", ell="Pre-teach 3 words: greatest, smallest, order. Hands high for greatest, low for smallest.",
                       student="“___ is the greatest. ___ is the smallest. In order: ___, ___, ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: ring each number on the number line; further along is greater.")
for p, g in zip(L["ido"], [
    _gd(point="Check the tens first, then find greatest and smallest.", say="“Do all the numbers have a ten?”", student="“8 is the smallest. 19 is the greatest. 8, 11, 19.”",
        ell="Point to each panel and say its number first.", tier2="Build all three on real ten frames.", watch="Saying 8 is greatest (8 is more than 1 in 11). Response: “Does 8 have a ten?”"),
    _gd(point="Order both ways; the middle stays.", say="“What do you notice?”", student="“15 is in the middle both ways.”", ell="Frame: “In order: 13, 15, 18.”",
        tier2="Put counters on 13, 15 and 18 and read left to right, then right to left.", watch="Changing the middle number. Response: “Read the line backwards. Which is in the middle?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Order numbers written as words; zero is the smallest.", say="“What number is zero?”", student="“Zero is the smallest.”", ell="Match each word card to a number card.",
        tier2="Write the number under each word first.", watch="Putting zero last. Response: “Zero is none. Is none more or less than 15?”"),
    _gd(point="A number with no ten is the smallest.", say="“Which number has no ten?”", student="“8 has no ten, so 8 is the smallest.”", ell="Frame: “8 has 0 tens. 14 has 1 ten.”",
        tier2="Cover the second frames; count only the full tens.", watch="Writing 14, 17, 8 (ones only). Response: “Does 8 have a ten?”"),
    _gd(point="Find a number between two numbers.", say="“Smaller than 17 and greater than 13?”", student="“It could be 15.”", ell="Teach “between” with two hands.",
        tier2="Point to 13 and 17 on the line; read the numbers between.", watch="Writing 17 or 13. Response: “Can it be the same as 17?”"),
    _gd(point="The middle number stays when you reverse the order.", say="“What stays the same?”", student="“10 is in the middle.”", ell="Frame: “True, because ___.”",
        tier2="Order the cards on the table, then turn the row around.", watch="Saying false. Response: “Order them. Then read backwards.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Find the greatest: it is furthest along the number line.", ell="Frame: “15 is the greatest.”", tier2="Build 12, 7 and 15 with cubes; stand the towers side by side.",
        steps="1. Read the 3 numbers. 2. 7 has no ten: not the greatest. 3. 12 and 15: compare the ones. 4. Circle 15.", tell="“Smallest is the least. Greatest is the most.”",
        watch="Circling 7 (7 is more than 2 in 12). Response: “Does 7 have a ten?”"),
    _gd(point="Order smallest first.", ell="Say “smallest first” before writing.", tier2="Find each number on the 0 to 20 line.",
        steps="1. Find the smallest: 8. 2. Then the next. 3. The greatest is last.", tell="“Smallest first means start with the least.”",
        watch="Writing 12, 8, 15 (copying the cards). Response: “Which is the smallest? Start there.”"),
    _gd(point="Order smallest first with a 20.", ell="Read “twenty” and “nine” aloud.", tier2="Ring each number on the line.",
        steps="1. 9 has no ten: smallest. 2. 13 has 1 ten. 3. 20 has 2 tens: greatest.", tell="“Check the tens first.”",
        watch="Putting 20 first (2 is less than 3). Response: “How many tens in 20?”"),
    _gd(point="★★ Count rows of tiles, then order greatest first.", ell="Frame: “Row B has 17 tiles.”", tier2="Count in fives: the tiles are in groups of 5.",
        steps="1. Count row A, B, C. 2. Write each number. 3. Greatest first.", tell="“Count each row once. Touch each tile.”",
        watch="Miscounting row B. Response: “Count the groups of 5: 5, 10, 15, then 16, 17.”"),
    _gd(point="★★ Order greatest first.", ell="Say “greatest first” before writing.", tier2="Ring 16, 7 and 13 on the line.",
        steps="1. Greatest: 16. 2. Then 13. 3. Smallest last: 7.", tell="“Start with the greatest.”",
        watch="Writing 7, 13, 16. Response: “Are we starting with the greatest or the smallest?”"),
    _gd(point="★★ Order numbers and number words.", ell="Read each card; write the number under each word.", tier2="Match word cards to number cards.",
        steps="1. eleven is 11. 2. eighteen is 18. 3. Smallest first: 11, 18, 19.", tell="“Change words to numbers first.”",
        watch="Mixing up eighteen and eighty. Response: “eigh-TEEN is 18.”"),
    _gd(point="★★★ A number between 9 and 17.", ell="Frame: “I drew 12 counters.”", tier2="Give real counters and an empty ten-frame pair.",
        steps="1. The middle number is more than 9. 2. It is fewer than 17. 3. Draw that many counters.", tell="“Many answers can be right.”",
        watch="Drawing 9 or 17. Response: “It must be more than 9 and fewer than 17.”", reveals="Reasons about a number between two numbers. Skip if overloaded."),
    _gd(point="★★★ Spot the ones-only mistake.", ell="Frame: “9 has no ten, so it is the smallest.”", tier2="Build 9, 15 and 12 on frames.",
        steps="1. Check the tens. 2. 9 has no ten. 3. Greatest first: 15, 12, 9.", tell="“Look at the tens first.”",
        watch="Agreeing with Tiny. Response: “Which is furthest along the line?”", reveals="Orders by tens, then ones. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Order 3 numbers smallest first.", reveals="16, 17, 18.", ell="Read the question aloud.",
        tier2="Read aloud; allow the number line.", watch="Writing them as given. Note it; do not correct during the exit ticket."),
    _gd(point="Order 3 numbers greatest first.", reveals="20, 19, 9. Students who put 9 first are comparing the ones only.", ell="Read “greatest first” aloud.",
        tier2="Read aloud; point to the line.", watch="Writing 9, 19, 20. Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("How many dots?", dice(6), "{B}"), "6", "How many dots?", "Counting", "fluency"),
    Wm(wq("Circle the <b>triangle</b>.", wshapes("circle", "tri", "square")), "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
    Wm(wq("5 birds. <b>1 more</b> bird comes. How many now?", group("bird", 5, s=44), "{B}"), "6", "5 birds. 1 more bird comes. How many now?", "1 more", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=18, lo=10, hi=20, unit=42, fs=26), "{B}"), "18", "What number is the arrow on?", "Number line", "last week"),
]
NL = lambda *m: {"k": "numberline", "from": 0, "to": 20, "marks": list(m)}
TF = lambda n: {"k": "tenframe", "count": n, "frames": 2}
NC = lambda a, b: {"k": "numcards", "from": a, "to": b}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we find the greater number.", steps=["Find 14 and 16 on the line.", "16 is further along.", "Circle 16."], tools=[{"k": "compare", "a": 14, "b": 16}]),
        dict(intro="In this problem we read a number on 2 ten frames.", steps=["The full frame is 10.", "Count on: 11 ... 19.", "Write 19."], tools=[TF(19)]),
        dict(intro="In this problem we find the tower with the fewest cubes.", steps=["Count each tower: 5, 2, 7.", "2 is the fewest.", "Circle that tower."], tools=[{"k": "counters", "n": 14}]),
    ],
    "ido": [
        dict(intro="In this problem Mo, Max and Kim made numbers. We order them.", steps=["Do all the numbers have a ten? 8 does not.", "8 is the smallest.", "19 and 11: compare the ones. 11 is next.", "Write 8, 11, 19."],
             tools=[TF(19), TF(8), TF(11)], point="A number with no ten is less than a number with a ten, so 8 is smallest; 11 and 19 both have a ten, so we compare the ones."),
        dict(intro="In this problem we order 13, 18 and 15 both ways.", steps=["Circle 13, 15 and 18.", "Greatest first: read from the right: 18, 15, 13.", "Smallest first: read from the left: 13, 15, 18.", "15 stays in the middle."],
             tools=[NL(13, 15, 18)], point="On the line numbers get greater to the right, so reading right to left gives greatest first; the middle number stays in the middle."),
    ],
    "wedo": [
        dict(intro="In this problem we order number words.", steps=["Write the number for each word.", "zero is 0, fifteen is 15, nineteen is 19.", "Smallest first: 0, 15, 19."], tools=[NC(0, 20)]),
        dict(intro="In this problem we check the tens first.", steps=["8 has no ten: smallest.", "14 and 17 have a ten: compare the ones.", "Write 8, 14, 17."], tools=[TF(8), TF(14), TF(17)]),
        dict(intro="In this problem we find a missing number.", steps=["Greatest first: 17, ___, 13.", "The number is less than 17 and greater than 13.", "Write 14, 15 or 16."], tools=[NL(13, 17)]),
        dict(intro="In this problem we test an idea about 3, 15 and 10.", steps=["Order smallest first: 3, 10, 15.", "Order greatest first: 15, 10, 3.", "10 is in the middle both times: True."], tools=[NL(3, 10, 15)]),
    ],
    "youdo": [
        dict(intro="In this problem we find the smallest and greatest.", tools=[NL(7, 12, 15)]),
        dict(intro="In this problem we order 12, 8 and 15.", tools=[NL(8, 12, 15)]),
        dict(intro="In this problem we order 20, 13 and 9.", tools=[NL(9, 13, 20)]),
        dict(intro="In this problem we count tiles and order the numbers.", tools=[NL(9, 14, 17)]),
        dict(intro="In this problem we order greatest first.", tools=[NL(7, 13, 16)]),
        dict(intro="In this problem we order words and numbers.", tools=[NC(10, 20)]),
        dict(intro="In this problem we find a number between 9 and 17.", tools=[TF(9), TF(17)]),
        dict(intro="In this problem we check Tiny's order.", tools=[NL(9, 12, 15)]),
    ],
    "exit": [
        dict(intro="In this problem we order 16, 18 and 17.", steps=["Find the smallest: 16.", "Then 17.", "Then 18."]),
        dict(intro="In this problem we order 9, 20 and 19.", steps=["Greatest: 20.", "Then 19.", "9 has no ten: last."]),
    ],
}, WARM4, "In this lesson we will put numbers to 20 in order. We will start with the smallest or the greatest.",
   "Say the dice number, then check by counting; trace the triangle with a finger; add 1 real bird or counter and count again; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: greatest, smallest, order.",
              point="On the number line numbers get greater to the right. Order means put them in a line by size, so the place on the line gives the order."))
