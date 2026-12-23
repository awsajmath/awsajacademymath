"""Kindergarten · Order numbers to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 12 teaching slides, worksheet, answers, true or false,
instructional assistant pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: named ten-frame panels,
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
        dict(prompt="Write the numbers in order. Start with the smallest.", svg=nc(named([("Mona", 19), ("Amir", 8), ("Noor", 11)], cell=24)),
             work=SL, a="8, 11, 19",
             notes="ASK: 'Do all the numbers have a ten?' Amir's 8 has no ten, so it is the smallest. 19 has the most ones after the ten: greatest. Then order: 8, 11, 19."),
        dict(prompt="Circle 13, 18 and 15. Write them greatest first. Then smallest first.", svg=line20(lo=10, hi=20, unit=44, fs=28),
             work=SL + SL, a="18, 15, 13 · 13, 15, 18. 15 stays in the middle.",
             notes="DO: Circle each number. SAY: '18 is furthest along: greatest.' Read back from the right, then from the left. ASK: 'What do you notice?' The middle number stays the same; the ends swap."),
    ],
    wedo=[
        dict(prompt="Write the numbers in order. Start with the smallest.", svg=word_cards(["nineteen", "zero", "fifteen"]),
             work=SL, a="0, 15, 19",
             notes="Partners write the number under each word first. ASK: 'Zero is nothing at all. Is it the smallest?' Yes. Then 15, then 19."),
        dict(prompt="Do all the numbers have a ten? Write them in order, smallest first.", svg=nc(named([("8", 8), ("17", 17), ("14", 14)], cell=22)),
             work=SL, a="No, 8 has no ten. 8, 14, 17",
             notes="ASK: 'Which number has no ten?' 8: it is the smallest. 'Now 17 and 14: both have a ten. Compare the ones.' 14, then 17."),
        dict(prompt="Fatima writes numbers from greatest to smallest. What could the missing number be?", svg=cards([17, None, 13]),
             work=big("{B}"), a="14, 15 or 16 (any one)",
             notes="ASK: 'Less than 17 and greater than 13: which numbers?' Point to them on the line. 'Can it be 17?' No: it must be smaller than 17."),
        dict(prompt="Order 3, 15 and 10 both ways. 10 is in the middle both times. True or false?", svg=cards([3, 15, 10]),
             work=f'<p class="frame">{pick("True", "False")}</p>', a="True. 3, 10, 15 and 15, 10, 3: 10 is in the middle.",
             notes="Partners order them smallest first, then greatest first. ASK: 'What stays the same?' 10 is in the middle both ways."),
    ],
    youdo=[
        dict(stars=1, prompt="Circle the <b>greatest</b> number.", work=choices([12, 7, 15]), a="15"),
        dict(stars=1, prompt="Write the numbers in order. Start with the smallest.", svg=cards([12, 8, 15]),
             work=SL, a="8, 12, 15"),
        dict(stars=1, prompt="Write the numbers in order. Start with the smallest.", svg=cards([20, 13, 9]),
             work=SL, a="9, 13, 20"),
        dict(stars=2, wide=True, prompt="Count the tiles in each row. Write the numbers, greatest first.", svg=tiles([9, 17, 14], s=34),
             work=SL, a="17, 14, 9"),
        dict(stars=2, prompt="Write the numbers in order. Start with the greatest.", svg=cards([16, 7, 13]),
             work=SL, a="16, 13, 7"),
        dict(stars=2, prompt="Write the numbers in order. Start with the smallest.", svg=word_cards(["eleven", "19", "eighteen"]),
             work=SL, a="11, 18, 19"),
        dict(stars=3, prompt="The numbers go smallest to greatest. Draw counters in the middle frames. How many could there be?",
             svg=svg.side_by_side(frames20(9, cell=18), frames20(0, cell=18, nf=2).replace('<svg ', '<svg data-write="1" ', 1), frames20(17, cell=18), gap=26),
             work=fr("I drew {B} counters."), a="Any number from 10 to 16 (more than 9, fewer than 17)."),
        dict(stars=3, prompt="Majid writes greatest first: 9, 15, 12. Is Majid right?", svg=cards([9, 15, 12]),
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
<div class="dnm"><b>Gate:</b> if comparing two numbers is not secure, ordering three will not be. Run the instructional assistant pre-teach first: build cube towers, say “___ has the most. ___ has the fewest.”</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greatest</b> = the most</li><li><b>smallest</b> = the least</li><li><b>order</b> = put in a line by size</li></ul>
<h4>Teacher words</h4><ul><li>“Which is the greatest? How do you know?”</li><li>“Do all the numbers have tens?”</li><li>“Are we starting with the smallest or the greatest?”</li></ul>
<h4>Routine</h4><p>Find each number on the line, find the greatest and the smallest, say the direction word, write the order.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the three numbers.</li><li>Check the tens: a number with no ten is the smallest.</li><li>Find the greatest, then the smallest.</li><li>Say “smallest first” or “greatest first”, then write.</li><li>Order the other way: the ends swap.</li><li>We Do 1, partly worked: 7 has no ten and is written first; students write 12 and 16.</li></ol>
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
    _gd(point="Compare two numbers: the greater number comes later when we count, further along the line.", say="“Is 14 greater or less than 16?”", ell="Frame: “16 is greater than 14.”", tier2="Find both on the 0 to 20 line.",
        watch="Circling 14. Response: “Which one is further along the line?”"),
    _gd(point="Read a teen number on ten frames.", say="“One full ten and how many more?”", ell="Frame: “1 ten and 9 ones is 19.”", tier2="Count on from 10 along the second frame.",
        watch="Writing 9 (forgets the ten). Response: “The full frame is 10. Count on: 11, 12 ...”"),
    _gd(point="Fewest means the least.", say="“Which tower has the fewest cubes?”", ell="Teach “fewest” with a small pinch gesture.", tier2="Build the three towers with real cubes.",
        watch="Pointing to the tallest. Response: “Fewest is the least. Which is shortest?”", stuck="Gate: if this breaks, run the instructional assistant pre-teach towers first."),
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
        steps=["Read the 3 numbers.", "7 has no ten: not the greatest.", "12 and 15: compare the ones.", "Circle 15."], tell="“Smallest is the least. Greatest is the most.”",
        watch="Circling 7 (7 is more than 2 in 12). Response: “Does 7 have a ten?”"),
    _gd(point="Order smallest first.", ell="Say “smallest first” before writing.", tier2="Find each number on the 0 to 20 line.",
        steps=["Find the smallest: 8.", "Then the next.", "The greatest is last."], tell="“Smallest first means start with the least.”",
        watch="Writing 12, 8, 15 (copying the cards). Response: “Which is the smallest? Start there.”"),
    _gd(point="Order smallest first with a 20.", ell="Read “twenty” and “nine” aloud.", tier2="Ring each number on the line.",
        steps=["9 has no ten: smallest.", "13 has 1 ten.", "20 has 2 tens: greatest."], tell="“Check the tens first.”",
        watch="Putting 20 first (2 is less than 3). Response: “How many tens in 20?”"),
    _gd(point="★★ Count rows of tiles, then order greatest first.", ell="Frame: “Row B has 17 tiles.”", tier2="Count in fives: the tiles are in groups of 5.",
        steps=["Count row A, B, C.", "Write each number.", "Greatest first."], tell="“Count each row once. Touch each tile.”",
        watch="Miscounting row B. Response: “Count the groups of 5: 5, 10, 15, then 16, 17.”"),
    _gd(point="★★ Order greatest first.", ell="Say “greatest first” before writing.", tier2="Ring 16, 7 and 13 on the line.",
        steps=["Greatest: 16.", "Then 13.", "Smallest last: 7."], tell="“Start with the greatest.”",
        watch="Writing 7, 13, 16. Response: “Are we starting with the greatest or the smallest?”"),
    _gd(point="★★ Order numbers and number words.", ell="Read each card; write the number under each word.", tier2="Match word cards to number cards.",
        steps=["eleven is 11.", "eighteen is 18.", "Smallest first: 11, 18, 19."], tell="“Change words to numbers first.”",
        watch="Mixing up eighteen and eighty. Response: “eigh-TEEN is 18.”"),
    _gd(point="★★★ A number between 9 and 17.", ell="Frame: “I drew 12 counters.”", tier2="Give real counters and an empty ten-frame pair.",
        steps=["The middle number is more than 9.", "It is fewer than 17.", "Draw that many counters."], tell="“Many answers can be right.”",
        watch="Drawing 9 or 17. Response: “It must be more than 9 and fewer than 17.”", reveals="Reasons about a number between two numbers. Skip if overloaded."),
    _gd(point="★★★ Spot the ones-only mistake.", ell="Frame: “9 has no ten, so it is the smallest.”", tier2="Build 9, 15 and 12 on frames.",
        steps=["Check the tens.", "9 has no ten.", "Greatest first: 15, 12, 9."], tell="“Look at the tens first.”",
        watch="Agreeing with Majid. Response: “Which is furthest along the line?”", reveals="Orders by tens, then ones. Skip if overloaded."),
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
        dict(intro="In this problem we find the tower with the fewest cubes.", steps=["Count each tower: 5, 2, 7.", "2 is the fewest.", "Circle that tower."], tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 5}, {"name": "B", "len": 2}, {"name": "C", "len": 7}], "unit": "cubes", "units": True}]),
    ],
    "ido": [
        dict(intro="In this problem Mona, Amir and Noor make numbers. We order them.", steps=["Do all the numbers have a ten? 8 does not.", "8 is the smallest.", "19 and 11: compare the ones. 11 is next.", "Write 8, 11, 19."],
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
        dict(intro="In this problem we find the greatest number.", tools=[NL(7, 12, 15)]),
        dict(intro="In this problem we order 12, 8 and 15.", tools=[NL(8, 12, 15)]),
        dict(intro="In this problem we order 20, 13 and 9.", tools=[NL(9, 13, 20)]),
        dict(intro="In this problem we count tiles and order the numbers.", tools=[NL(9, 14, 17)]),
        dict(intro="In this problem we order greatest first.", tools=[NL(7, 13, 16)]),
        dict(intro="In this problem we order words and numbers.", tools=[NC(10, 20)]),
        dict(intro="In this problem we find a number between 9 and 17.", tools=[TF(9), TF(17)]),
        dict(intro="In this problem we check Majid's order.", tools=[NL(9, 12, 15)]),
    ],
    "exit": [
        dict(intro="In this problem we order 16, 18 and 17.", steps=["Find the smallest: 16.", "Then 17.", "Then 18."]),
        dict(intro="In this problem we order 9, 20 and 19.", steps=["Greatest: 20.", "Then 19.", "9 has no ten: last."]),
    ],
}, WARM4, "In this lesson we will put numbers to 20 in order. We will start with the smallest or the greatest.",
   "Say the dice number, then check by counting; trace the triangle with a finger; add 1 real bird or counter and count again; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: greatest, smallest, order.",
              point="On the number line numbers get greater to the right. Order means put them in a line by size, so the place on the line gives the order."))


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
from lessons import _gd as _gd0


def _ord(nums, first="smallest"):
    """support: order 3 numbers with ten frames and the 0 to 20 line."""
    up = sorted(nums)
    o = up if first == "smallest" else up[::-1]
    ten = [n for n in nums if n < 10]
    con = ["Build each number with ten frames: a full frame is 1 ten.", "Stand the builds in a row: no ten, then fewer ones, then more ones." if ten else
           "All have 1 ten: compare the loose counters.", f"Put them in order, {first} first: " + ", ".join(map(str, o)) + "."]
    vis = ["Draw a 0 to 20 line.", "Ring " + ", ".join(map(str, nums)) + ".", ("Read left to right: smallest first." if first == "smallest" else "Read right to left: greatest first.")]
    say = f"“{up[-1]} is the greatest. {up[0]} is the smallest. In order: " + ", ".join(map(str, o)) + ".”"
    return dict(concrete=con, visual=vis, say=say, ideas="Children hold the number cards and line up, smallest at the door.",
                tools=[NL(*nums), {"k": "numcards", "from": min(nums), "to": max(nums)}])


_SUP = {
    "prereq": [dict(concrete=["Make 14 and 16 with a full ten frame and loose counters.", "Both have 1 ten. Compare the ones: 4 and 6.", "16 has more: it is greater."],
                    visual=["Ring 14 and 16 on a 0 to 20 line.", "16 is further along: circle 16."], say="“16 is greater than 14.”", tools=[{"k": "compare", "a": 14, "b": 16}, NL(14, 16)]),
               dict(concrete=["Fill a ten frame: 10.", "Put 9 on a second frame.", "Count on from 10: 11 ... 19."], visual=["Write 10 on the full frame.", "Count on the dots: 19."],
                    say="“1 ten and 9 ones is 19.”", tools=[TF(19), {"k": "bundles", "tens": 1, "ones": 9}]),
               dict(concrete=["Build towers of 5, 2 and 7 cubes.", "Stand them side by side.", "The shortest tower has the fewest: 2."],
                    visual=["Write the number under each tower: 5, 2, 7.", "Ring the smallest number: 2."], say="“2 is the fewest. It is the shortest tower.”",
                    tools=[{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 5}, {"name": "B", "len": 2}, {"name": "C", "len": 7}], "unit": "cubes", "units": True}])],
    "ido": [_ord([19, 8, 11]), dict(_ord([13, 18, 15], "greatest"), say="“Greatest first: 18, 15, 13. Smallest first: 13, 15, 18. 15 stays in the middle.”")],
    "wedo": [dict(_ord([19, 0, 15]), concrete=["Match each word card to a number card: zero 0, fifteen 15, nineteen 19.", "Zero is none: it is the smallest.", "Order: 0, 15, 19."]),
             _ord([8, 17, 14]),
             dict(concrete=["Lay number cards 13 to 17.", "Take away 13 and 17.", "Any card left can go in the gap: 14, 15 or 16."],
                  visual=["Ring 13 and 17 on a line.", "The numbers between them fit."], say="“Less than 17 and greater than 13: 14, 15 or 16.”",
                  tools=[NL(13, 17), {"k": "numcards", "from": 13, "to": 17}]),
             dict(_ord([3, 15, 10]), say="“3, 10, 15. Then 15, 10, 3. 10 stays in the middle: True.”")],
    "youdo": [dict(_ord([12, 7, 15], "greatest"), say="“15 is the greatest. It is furthest along the line.”"), _ord([12, 8, 15]), _ord([20, 13, 9]),
              dict(_ord([9, 17, 14], "greatest"), concrete=["Make each row with cubes: 9, 17 and 14.", "Count in 5s: 5, 10, 15, then on.", "Order the rows: 17, 14, 9."]),
              _ord([16, 7, 13], "greatest"),
              dict(_ord([11, 19, 18]), concrete=["Match eleven to 11 and eighteen to 18 with cards.", "All 3 have 1 ten: compare the ones.", "Order: 11, 18, 19."]),
              dict(concrete=["Put 9 counters on 2 frames and 17 on 2 frames.", "Fill the middle frames with more than 9 and fewer than 17.", "Count: any number 10 to 16."],
                   visual=["Draw the middle frames.", "Draw dots: more than 9, fewer than 17."], say="“The middle number is between 9 and 17. 12 works. 14 works.”",
                   tools=[TF(9), TF(17), NL(9, 17)]),
              dict(_ord([9, 15, 12], "greatest"), say="“9 has no ten, so it is the smallest. Greatest first: 15, 12, 9. Majid is not right.”")],
    "exit": [_ord([16, 18, 17]), _ord([9, 20, 19], "greatest")],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd0(support=_s)

L["warm4_guides"] = [
    _gd0(intro="In this box we count the dots on a dice.", steps=["Look at the 2 rows of 3.", "Say 3, then 6.", "Write 6."], point="The dice pattern shows 6 as 3 and 3.",
         ell="Frame: “There are 6 dots.”", tier2="Touch each dot as you count.", watch="Counting a dot twice. Response: “Touch each one once.”",
         tools=[{"k": "dice", "n": 1, "value": 6}],
         support=dict(concrete=["Put a counter on each dot.", "Move them to a ten frame: 6."], visual=["Cross each dot as you count."], say="“3 and 3 make 6.”",
                      tools=[{"k": "dotcards", "n": 6, "layout": "dice"}])),
    _gd0(intro="In this box we find the triangle.", steps=["Look at each shape.", "Count the sides of the middle shape: 3.", "Circle the triangle."],
         point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle.”", tier2="Trace real shapes.",
         watch="Circling the square. Response: “Count its sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "hideNames": True}],
         support=dict(concrete=["Give a circle, triangle and square block.", "Count the sides.", "3 sides: the triangle."], visual=["Dot each side: 3 dots."],
                      say="“A triangle has 3 sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}])),
    _gd0(intro="In this box 1 more bird comes.", steps=["Count the birds: 5.", "1 more comes.", "Say the next number: 6."], point="1 more is the next number: 5, then 6.",
         ell="Frame: “1 more than 5 is 6.”", tier2="5 counters, add 1.", watch="Writing 5. Response: “Count the new bird too.”", tools=[{"k": "tenframe", "count": 5}],
         support=dict(concrete=["Put 5 counters on a ten frame.", "Add 1 counter.", "Count on: 5 ... 6."], visual=["Draw 5 dots. Draw 1 more.", "Write 6."],
                      say="“5 and 1 more is 6.”", tools=[{"k": "tenframe", "count": 5}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}])),
    _gd0(intro="In this box we read the number line.", steps=["Read the numbers under the line.", "Find the arrow.", "Write 18."], point="The arrow points to a number on the line: 18.",
         ell="Frame: “The arrow is on 18.”", tier2="Put a finger on 10 and count on to the arrow.", watch="Writing 17 or 19. Response: “Look straight down from the arrow.”",
         tools=[{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [{"at": 18, "show": "?"}]}],
         support=dict(concrete=["Lay number cards 10 to 20 on the floor.", "Stand on the card the arrow shows."], visual=["Draw a line down from the arrow to the number.", "Write 18."],
                      say="“The arrow is on 18.”", tools=[{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [18]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Ordering to 20: the 0 to 20 number line with the numbers marked (the lesson's model: smallest is furthest left) first;
# the numbers built on double ten frames (a full frame is 1 ten, then compare the ones) second; cube towers of the
# numbers side by side (a staircase: the order you can see) third.
from lessons import set_best, set_support_tools  # noqa: E402
NL = lambda *ns: {"k": "numberline", "from": 0, "to": 20, "marks": list(ns)}
TF = lambda n: {"k": "tenframe", "count": n, "frames": 2}
TW = lambda *ns: {"k": "cube", "towers": list(ns)}
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "dice", "n": 1, "value": 6}, {"k": "flashdots", "n": 6, "style": "dice", "seconds": 2}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "storymat", "scene": "tree", "item": "bird", "start": 5, "change": 1, "action": "join", "answer": 6}, {"k": "tenframe", "count": 5, "count2": 1}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5, "hide": [6]}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [{"at": 18, "show": "?", "answer": 18}]}, {"k": "numcards", "from": 10, "to": 20}, TF(18)],
    ],
    "prereq": [
        [{"k": "compare", "a": 14, "b": 16}, NL(14, 16), TW(14, 16)],
        [TF(19), {"k": "bundles", "tens": 1, "ones": 9}, {"k": "rekenrek", "beads": 20, "show": 19}],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 5}, {"name": "B", "len": 2}, {"name": "C", "len": 7}], "unit": "cubes", "units": True}, TW(5, 2, 7), NL(5, 2, 7)],
    ],
    "ido": [[NL(19, 8, 11), TF(19), TW(19, 8, 11)], [NL(13, 18, 15), TW(13, 18, 15), {"k": "numcards", "from": 13, "to": 18}]],
    "wedo": [
        [NL(19, 0, 15), {"k": "numcards", "from": 0, "to": 20, "order": "shuffle"}, TW(19, 0, 15)],
        [NL(8, 17, 14), TF(14), TW(8, 17, 14)],
        [NL(13, {"at": 15, "show": "?", "answer": "14, 15 or 16"}, 17), {"k": "numcards", "from": 13, "to": 17}, TW(17, 15, 13)],
        [NL(3, 15, 10), TW(3, 15, 10), {"k": "numcards", "from": 3, "to": 15}],
    ],
    "youdo": [
        [NL(12, 7, 15), TW(12, 7, 15), {"k": "compare", "a": 12, "b": 15}],
        [NL(12, 8, 15), TW(12, 8, 15), TF(12)],
        [NL(20, 13, 9), TW(20, 13, 9), TF(13)],
        [NL(9, 17, 14), TW(9, 17, 14), {"k": "rekenrek", "beads": 20, "show": 17}],
        [NL(16, 7, 13), TW(16, 7, 13), TF(16)],
        [NL(11, 19, 18), TW(11, 19, 18), {"k": "numcards", "from": 11, "to": 19, "order": "shuffle"}],
        [TF(9), TF(17), NL(9, {"at": 13, "show": "?", "answer": "10 to 16"}, 17)],
        [NL(9, 15, 12), TW(9, 15, 12), {"k": "compare", "a": 9, "b": 15}],
    ],
    "exit": [[NL(16, 18, 17), TW(16, 18, 17), {"k": "numcards", "from": 16, "to": 18, "order": "shuffle"}],
             [NL(9, 20, 19), TW(9, 20, 19), TF(19)]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "dice"}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}),
        ({"k": "tenframe", "count": 5, "count2": 1}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 5}),
        ({"k": "numcards", "from": 10, "to": 20}, {"k": "numberline", "from": 10, "to": 20, "labels": "all", "marks": [18]}),
    ],
    "prereq": [(TF(16), NL(14, 16)), (TF(19), {"k": "bundles", "tens": 1, "ones": 9}), (TW(5, 2, 7), {"k": "unitmeasure", "mode": "height", "items": [{"name": "A", "len": 5}, {"name": "B", "len": 2}, {"name": "C", "len": 7}], "unit": "cubes", "units": True})],
    "ido": [([TF(19), TW(8, 11, 19)], NL(19, 8, 11)), ([TF(18), TW(18, 15, 13)], NL(13, 18, 15))],
    "wedo": [({"k": "numcards", "from": 0, "to": 19}, NL(19, 0, 15)), ([TF(17), TW(8, 14, 17)], NL(8, 17, 14)),
             ({"k": "numcards", "from": 13, "to": 17}, NL(13, 17)), ([TF(15), TW(3, 10, 15)], NL(3, 15, 10))],
    "youdo": [([TF(15), TW(15, 12, 7)], NL(12, 7, 15)), ([TF(15), TW(8, 12, 15)], NL(12, 8, 15)), ([TF(20), TW(9, 13, 20)], NL(20, 13, 9)),
              (TW(17, 14, 9), NL(9, 17, 14)), ([TF(16), TW(16, 13, 7)], NL(16, 7, 13)), ({"k": "numcards", "from": 11, "to": 19}, NL(11, 19, 18)),
              ([TF(9), TF(17)], [TF(13), NL(9, 17)]), ([TF(15), TW(15, 12, 9)], NL(9, 15, 12))],
    "exit": [([TF(18), TW(16, 17, 18)], NL(16, 18, 17)), ([TF(20), TW(20, 19, 9)], NL(9, 20, 19))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 5, 'count2': 1}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[17, 18, 19], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'all', 'marks': [{'at': 18, 'show': '?', 'answer': 18}]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[14, 16], answer=16, correct_when='Points to or taps 16: 16', tool={'k': 'compare', 'a': 14, 'b': 16}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'tenframe', 'count': 19, 'frames': 2}),
        dict(mode='point', prompt='Point to the tower with the fewest cubes.', at=2, correct_when='Points to the 2nd tower (2 cubes)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'A', 'len': 5}, {'name': 'B', 'len': 2}, {'name': 'C', 'len': 7}], 'unit': 'cubes', 'units': True}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 8, 11, 19', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [19, 8, 11]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 18, 15, 13 · 13, 15, 18. 15 stays in the middle.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [13, 18, 15]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 0, 15, 19', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [19, 0, 15]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 8, 14, 17', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [8, 17, 14]}),
        dict(mode='say', prompt='Tell me: what could the missing number be?', frame='14, 15 or ___', correct_when='Says it (or points while the adult says it): 14, 15 or 16 (any one)', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [13, {'at': 15, 'show': '?', 'answer': '14, 15 or 16'}, 17]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 3, 10, 15 and 15, 10, 3: 10 is in the middle.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [3, 15, 10]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[14, 15, 16], answer=15, correct_when='Shows the 15 card: 15', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [12, 7, 15]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 8, 12, 15', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [12, 8, 15]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 9, 13, 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [20, 13, 9]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 17, 14, 9', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [9, 17, 14]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 16, 13, 7', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [16, 7, 13]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 11, 18, 19', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [11, 19, 18]}),
        dict(mode='say', prompt='Tell me how many could there be.', frame='Any number from 10 to ___.', correct_when='Says it (or points while the adult says it): Any number from 10 to 16 (more than 9, fewer than 17).', tool={'k': 'tenframe', 'count': 9, 'frames': 2}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Majid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 15, 12, 9. 9 has no ten, so it is the smallest.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [9, 15, 12]}),
    ],
    "exit": [
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 16, 17, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [16, 18, 17]}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 20, 19, 9', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [9, 20, 19]}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
from defs._yb18 import F as _F, INK as _INK, W as _W  # noqa: E402


def slots_part(vals, w=64, h=52, gap=26, fs=34):
    """slots() with the first numbers already written (a partly worked order); None = an empty box to write in."""
    b = ""
    for i, v in enumerate(vals):
        x = 4 + i * (w + gap)
        b += f'<rect x="{x}" y="4" width="{w}" height="{h}" fill="white" stroke="{_INK}" stroke-width="2.4" data-cell="{0 if v is not None else 1}"/>'
        if v is not None:
            b += f'<text x="{x + w / 2}" y="{4 + h / 2 + fs * 0.36}" {_F} font-size="{fs}" font-weight="700" fill="#1F5FA8" text-anchor="middle">{v}</text>'
        if i < len(vals) - 1:
            b += f'<text x="{x + w + gap / 2}" y="{4 + h}" {_F} font-size="{fs}" text-anchor="middle">,</text>'
    return _W(svg._svg(8 + len(vals) * w + (len(vals) - 1) * gap, h + 8, b))


# decision 7: a partly worked We Do 1 (the I Do 1 type): 7 has no ten, so it is written first; students write 12 and 16
add_problem(L, "wedo", dict(prompt="Write the numbers in order. Start with the smallest.", svg=nc(named([("Omar", 16), ("Salma", 7), ("Hamad", 12)], cell=24)),
                            work=fr("7 has no ten. 7 is the smallest.") + vis(slots_part([7, None, None])), a="7, 12, 16",
                            notes="Partly worked: 7 has no ten, so it is the smallest and is written first. Students write 12 and 16."),
            dict(intro="In this problem we finish the last step.", point="7 has no ten, so it is the smallest. 12 and 16 both have a ten: compare the ones. 12, then 16.",
                 steps=["Read the first line: 7 has no ten. 7 is the smallest.", "12 and 16 both have a ten. 2 ones is less than 6 ones.", "Students write 12, then 16."],
                 say="“7 is done. 12 and 16 both have a ten. Which is smaller?”", student="“7, 12, 16.”",
                 ell="Point to each panel and say its number first.", tier2="Build 12 and 16 on real ten frames.", watch="Writing 16, 12. Response: “Smallest first. Which has fewer ones?”",
                 stuck="Reteach the prerequisite: compare 2 teen numbers. Build 12 and 16 on ten frames: the full frames match, so compare the loose counters.", tools=[TF(16), TF(7), TF(12)]),
            _ord([16, 7, 12]), best=[NL(16, 7, 12), TF(16), TW(16, 7, 12)], tools=([TF(16), TW(7, 12, 16)], NL(16, 7, 12)),
            nopencil=dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 7, 12, 16', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [16, 7, 12]}), at=0)
# decision 7: 3 ★ problems of one type in a row (write in order, smallest first: the I Do 1 type): 12, 8, 15 and 20, 13, 9, and a new 14, 6, 11.
move(L, "youdo", 0, 2)          # "Circle the greatest number" follows as the 4th ★
add_problem(L, "youdo", dict(stars=1, prompt="Write the numbers in order. Start with the smallest.", svg=cards([14, 6, 11]), work=SL, a="6, 11, 14"),
            dict(intro="In this problem we order 14, 6 and 11.", point="★ 6 has no ten: smallest. 11 and 14 have a ten: compare the ones. 6, 11, 14.",
                 steps=["6 has no ten: smallest.", "11 and 14: compare the ones.", "Write 6, 11, 14."], tell="“Check the tens first.”",
                 ell="Say “smallest first” before writing.", tier2="Find each number on the 0 to 20 line.", watch="Writing 14, 6, 11 (copying the cards). Response: “Which is the smallest? Start there.”",
                 stuck="Reteach the prerequisite: a number with no ten is less than a teen number. Build 6 and 11 on ten frames.", tools=[NL(6, 11, 14)]),
            _ord([14, 6, 11]), best=[NL(14, 6, 11), TW(14, 6, 11), TF(11)], tools=([TF(14), TW(6, 11, 14)], NL(14, 6, 11)),
            nopencil=dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: 6, 11, 14', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [14, 6, 11]}), at=2)
_T = "Reteach the prerequisite: a number with no ten is less than a teen number. Build both on ten frames: one has a full frame."
_C = "Reteach the prerequisite: compare 2 numbers on the 0 to 20 line. Ring both: the one further along is greater."
_W2 = "Reteach the prerequisite: number words to 20. Match each word card to a number card."
fill_teacher(L, {
    "prereq": [(None, "Reteach the prerequisite: count to 20 on a line. Point to 14, then count on to 16."),
               (None, "Reteach the prerequisite: a full ten frame is 10. Fill one frame and count on: 11, 12."), (None, None)],
    "ido": [(None, _T), (None, _C)],
    "wedo": [(None, None), (None, _W2), (None, _T), (None, "Reteach the prerequisite: between. Lay cards 13 to 17 and cover the ends."), (None, _C)],
    "youdo": [(None, _T), (None, _T), (None, None), (None, _C), (None, "Reteach the prerequisite: count in 5s to 20. Count each row of tiles in groups of 5."),
              (None, _C), (None, _W2), (None, "Reteach the prerequisite: between. Ring 9 and 17 on the line and point to the numbers between."), (None, _T)],
    "exit": [("“Read it yourself. Smallest first.”", _C), ("“Read it yourself. Greatest first.”", _T)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Write the numbers in order. Start with the smallest." problems
