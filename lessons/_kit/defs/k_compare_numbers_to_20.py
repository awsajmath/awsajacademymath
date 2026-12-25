"""Kindergarten · Compare numbers to 20.
Sources: WRM Y1 Spring Block 1 (Place value within 20) Step 11 teaching slides, worksheet, answers, true or false,
instructional assistant pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: named ten-frame panels to 20,
a 0 to 20 number line with ringed numbers, big write-in comparison circles and jars of candies."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wtowers
from lessons import SBOX, choices, yes_no
from defs._yb18 import gd as _gd, upgrade, nc, big, wq, Wm, nl20, pattern
from defs._yb01 import take_row
from defs._k_w09 import tfn
from defs._k_w09 import trk
from defs._w07_k import frames20, named, line20, cmpc, jars, pencils, objs, fr, frs, pick, PHRASES

LR = lambda a, b: f'<b>{a} · {b}</b>'

L = dict(
    id="K_Compare_numbers_to_20", warm_h=30, check_h=46,
    tools=["tenframe", "numberline", "cube", "counters"],
    grade="Kindergarten",
    title="Compare numbers to 20",
    ican="I can say which number is greater or less, to 20.",
    ccss="K.CC.C.7, 1.NBT.B.3",
    wrm="WRM Year 1 · Spring Block 1 · Step 11",
    warm_domains=["Order", "More/less", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'Count on.<div class="vis">{trk([9, 10, 11, None], cell=50, h=48, fs=24)}</div>', a="12", slide="Count on: 9, 10, 11, ___"),
             high=dict(q=f'Count back.<div class="vis">{trk([18, 17, 16, None], cell=50, h=48, fs=24)}</div>', a="15", slide="Count back: 18, 17, 16, ___")),
        dict(low=dict(q=f'6 frogs. <b>1 more</b> frog jumps in. How many frogs now?<div class="vis">{objs("frog", 6, s=40)}</div><p class="big">{SBOX}</p>', a="7", slide="6 frogs. 1 more frog jumps in. How many frogs now?"),
             high=dict(q=f'Which number is <b>1 less</b> than 13? Circle it.{choices([14, 12, 3])}', a="12", slide="Which number is 1 less than 13? Circle it: 14, 12 or 3.")),
        dict(low=dict(q=f'Put an X on the <b>square</b>.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square (2nd shape)", slide="Put an X on the square."),
             high=dict(q=f'How many <b>triangles</b>?<div class="vis">{wshapes("tri", "circle", "tri_down", "square", "tri_thin")}</div><p class="big">{SBOX}</p>', a="3", slide="How many triangles?")),
        dict(low=dict(q=f'Which pencil is <b>longer</b>? Circle it.<div class="vis">{pencils(130, 210)}</div>', a="the bottom pencil", slide="Which pencil is longer? Circle it."),
             high=dict(q=f'Circle the <b>shortest</b> pencil.<div class="vis">{pencils(170, 230, 110)}</div>', a="the bottom pencil", slide="Circle the shortest pencil.")),
    ],
    prereq=[
        dict(q=f'What number?<div class="vis">{nc(frames20(16, cell=20))}</div><p class="big">{SBOX}</p>', a="16", slide="What number is on the ten frames?"),
        dict(q=f'Circle the tower with <b>more</b> cubes.<div class="vis">{wtowers(3, 8)}</div>', a="the 2nd tower (8 cubes)", slide="Which tower has more cubes?"),
        dict(q=f'Circle the <b>bigger</b> number.{choices([6, 9])}', a="9", slide="Which is bigger: 6 or 9?"),
    ],
    intro=dict(
        vocab=[("greater than", "more than"), ("less than", "smaller than"), ("equal to", "the same as")],
        svg=line20(ring=(11, 15), write=False, unit=36, fs=22),
        rule="Find both numbers on the line. The number further along is greater. 15 is greater than 11: 15 > 11.",
        stem="___ is greater than ___. ___ is less than ___.",
    ),
    ido=[
        dict(prompt="Who made the greater number? Circle the name.", svg=nc(named([("Omar", 17), ("Hamad", 13)], cell=28)),
             work=fr(pick("Omar", "Hamad")), a="Omar 17, Hamad 13. 17 is greater than 13. Omar.",
             notes="SAY: 'One full ten and 7 more: 17. One full ten and 3 more: 13.' Both have a ten, so look at the ones: 7 is more than 3. '17 is greater than 13.'"),
        dict(prompt="Circle 13 and 19 on the line. Write &lt;, &gt; or =.", calc=False, svg=line20(lo=10, hi=20, ring=(), unit=44, fs=28),
             work=big("13 {B} 19"),
             a="13 &lt; 19. 13 is less than 19.",
             notes="DO: Circle 13, then 19. ASK: 'Which is further along?' (19). SAY: 'Further along is greater. 19 is greater than 13. 13 is less than 19.'"),
    ],
    wedo=[
        dict(prompt="Circle the words that fit.", svg=nc(named([("18", 18), ("10", 10)], cell=24)),
             work=fr("18 is " + pick("greater than", "less than") + " 10."), a="18 is greater than 10.",
             notes="ASK: 'How many tens in 18? In 10?' Both have 1 ten. 18 has 8 more ones. Partners say: '18 is greater than 10.'"),
        dict(prompt="Circle the words that fit.", work=fr("Twenty is " + pick("equal to", "greater than") + " 20."), a="Twenty is equal to 20.",
             notes="ASK: 'What number is twenty?' Write 20 under the word. SAY: 'They are the same number. Twenty is equal to 20.'"),
        dict(prompt="Write &lt; or &gt;.", work=big("19 {B} 20"), a="19 &lt; 20",
             notes="Partners: A says the sentence ('19 is less than 20'), B writes the symbol. Use the number line: 20 is further along."),
        dict(prompt="Jar B has more candies than jar A. Jar B has fewer candies than jar C. How many candies are in jar B? Write 1 number.",
             svg=jars([12, "?", 17]), work=fr("Jar B has {B} candies."), a="13, 14, 15 or 16 (any one)",
             notes="ASK: 'More than 12 and fewer than 17: what numbers are between?' Find 12 and 17 on the line. Point to 13, 14, 15, 16. Any one is right."),
    ],
    youdo=[
        dict(stars=1, prompt="Who made the greater number? Circle the name.", svg=nc(named([("Ali", 11), ("Noor", 18)], cell=20)),
             work=fr(pick("Ali", "Noor")), a="Ali 11, Noor 18. Noor made the greater number."),
        dict(stars=1, prompt="Circle the <b>greater</b> number. Use the number line.", svg=line20(lo=10, hi=20, write=False, unit=44, fs=28),
             work=choices([12, 19]), a="19"),
        dict(stars=1, prompt="Circle the <b>smaller</b> number.", svg=nc(named([("16", 16), ("8", 8)], cell=22)),
             work=choices([16, 8]), a="8"),
        dict(stars=2, prompt="Circle the words that fit.", 
             work=fr("1 ten and 3 ones is " + pick("greater than", "less than") + " 14."), a="1 ten and 3 ones (13) is less than 14."),
        dict(stars=2, prompt="Write &lt; or &gt;.", work=big("9 {B} 11"), a="9 &lt; 11"),
        dict(stars=2, prompt="Circle the <b>greatest</b> number.", work=choices(["fifteen", "9", "twenty", "10"]), a="twenty (20)"),
        dict(stars=3, prompt="Write a number that makes each one true.", work=frs("17 is greater than {B}.", "{B} is less than 13."),
             a="Any number less than 17, e.g. 15. Any number less than 13, e.g. 10."),
        dict(stars=3, prompt="Nasser says: “8 is greater than 14, because 8 is greater than 4.” Is Nasser right?", svg=nc(named([("8", 8), ("14", 14)], cell=22)),
             work=yes_no() + fr(f"14 is {LR('greater', 'less')} than 8."), a="No. 14 has a ten and 8 has no ten. 14 is greater than 8."),
    ],
    exit=[
        dict(wide=True, prompt="Write &lt; or &gt;.", work=big("15 {B} 13"), a="15 > 13"),
        dict(wide=True, prompt="Circle the words that fit.", work=fr("12 is " + pick("greater than", "less than") + " 15."), a="12 is less than 15."),
    ],
)

# ---------- Guide D (Y1 Spr B1 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 1 · Step 11 · Compare numbers to 20"
L["guide_url"] = "https://drive.google.com/file/d/11UOczGfYQHtYnL1YQTCku-p-Yi2msSex/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Compare two numbers to 20: the one further along the number line is greater. Say it in words, then match the symbol: “15 is greater than 11.” 15 &gt; 11 · 11 &lt; 15 · 20 = 20.</p>
<div class="dnm"><b>Do not miss:</b> compare the tens, then the ones. A number with a ten is greater than a number with no ten (14 is greater than 8).</div>
<h4>Key model</h4><p>Two ten frames to 20 for each number, then a 0 to 20 number line.</p>
<h4>Avoid</h4><p>Writing the symbol before saying the words. Comparing the ones only (“8 is greater than 14”).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: count on and back, 1 more and 1 less, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a teen number on ten frames: 16.</li><li>More cubes: the tower of 8.</li><li>Bigger number to 10: 9.</li></ul>
<div class="dnm"><b>Gate:</b> if “more” and “bigger” are not secure, run the instructional assistant pre-teach first: a tower of 8 cubes and a tower of 3. “8 is greater than 3.” Then make 15 and 11 on ten frames.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>greater than</b> = more than</li><li><b>less than</b> = smaller than</li><li><b>equal to</b> = the same as</li></ul>
<h4>Teacher words</h4><ul><li>“What number is shown? How many tens? How many ones?”</li><li>“Which is further along the number line?”</li><li>“Say the words first, then write the symbol.”</li></ul>
<h4>Routine</h4><p>Build it, compare the tens then the ones, say “greater than” or “less than”, then write the symbol.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build both numbers on ten frames.</li><li>Same ten? Compare the ones.</li><li>Check on the number line: further along is greater.</li><li>Say the words, then write &lt; &gt; =.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes up &lt; and &gt;:</b> “The open side faces the greater number.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the sentence, B writes the symbol. Swap.</p>
<h4>Watch for</h4><ul><li><b>Takes 17 for jar B:</b> “Fewer than 17 means not 17. What comes before 17?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep two ten frames and a 0 to 20 number line on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: read the numbers, compare, say greater than or less than, write &lt; or &gt;. Leave the word forms (★★) and the open sentences (★★★) until digit comparison is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>15 &gt; 13: chooses the right symbol.</li><li>12 is less than 15: uses the comparison words.</li></ul>
<h4>Show call</h4><p>“Seven is less than 17. True or false? How do you know?” (True: 7 comes before 17 on the number line.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is greater than ___.” “___ is less than ___.” “___ is equal to ___.”</p><h4>Support</h4><p>Two ten frames, counters and a 0 to 20 number line on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: touch each box on the track and say the numbers; count the frogs, then count on 1 more; find 13 on a number track and step back 1; trace each shape with a finger; lay real pencils side by side.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a teen number on two ten frames.", say="“One full ten and how many more?”", ell="Frame: “1 ten and 6 ones is 16.”", tier2="Count on from 10: touch each counter in the second frame.",
        watch="Counting every counter from 1 and losing track. Response: “The full frame is 10. Start at 10: 11, 12 ...”"),
    _gd(point="Compare two towers: more cubes.", say="“Which tower has more cubes?”", ell="Teach “more” with arms wide apart.", tier2="Build the two towers with real cubes and stand them side by side.",
        watch="Pointing to the shorter tower. Response: “Count each tower. Which number is more?”",
        stuck="Gate: if this breaks, run the instructional assistant pre-teach (towers of 8 and 3) before the lesson."),
    _gd(point="Compare two numbers to 10.", say="“Which is bigger, 6 or 9?”", ell="Frame: “9 is bigger than 6.”", tier2="Find both on a 0 to 10 number line. Which is further along?",
        watch="Circling 6. Response: “Count to 9. Did you say 6 first? 9 comes later, so it is bigger.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Further along the line is greater. Compare the tens, then the ones.", ell="Pre-teach 3 words: greater than, less than, equal to. Hands high for greater, low for less, flat for equal.",
                       student="“___ is greater than ___.” “___ is less than ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: two ten frames for each number, then the number line. Keep both in view while writing.")
for p, g in zip(L["ido"], [
    _gd(point="Read each number as 1 ten and some ones, then compare the ones.", say="“Same ten. 7 ones is more than 3 ones.”", student="“17 is greater than 13.”",
        ell="Point to the greater frames, then say the sentence.", tier2="Build 17 and 13 with counters on real ten frames.",
        watch="Saying 13 because the frames look the same. Response: “Count the second frame: 7 or 3?”"),
    _gd(point="Further along the number line is greater.", say="“Which is further along?”", student="“19 is greater than 13.”", ell="Gesture: walk your fingers along the line.",
        tier2="Put a counter on 13 and on 19, then slide a finger from 0.", watch="Circling the wrong numbers. Response: “Count along: 11, 12, 13. Stop.”"),
    _gd(point="Say the words, then match the symbol.", say="“15 is greater than 11. The open side faces 15.”", student="“15 is greater than 11.”", ell="Read each symbol aloud: greater than, less than, equal to.",
        tier2="Hold up hands as the symbol: open side to the greater number.", watch="Writing 15 < 11. Response: “Say it in words first. Which is greater?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Pick the phrase that fits.", say="“Is 18 more or less than 10?”", student="“18 is greater than 10.”", ell="Read the three phrases together before choosing.",
        tier2="Forced choice: “Greater or less?” first.", watch="Circling less than. Response: “Count the counters. Which has more?”"),
    _gd(point="A word and a number can be equal.", say="“What number is twenty?”", student="“Twenty is equal to 20.”", ell="Match the word card twenty to the number card 20.",
        tier2="Write 20 under the word.", watch="Circling greater than because it is a long word. Response: “Twenty means 20. Same number?”"),
    _gd(point="Write &lt; or &gt; after saying the words.", say="“Say it, then write it.”", student="“19 is less than 20.”", ell="Partner A says, partner B writes.",
        tier2="Use the 0 to 20 line for each pair.", watch="Writing 19 &gt; 20 (looks at the 9). Response: “Which is further along the line?”"),
    _gd(point="Find numbers between two numbers.", say="“More than 12 and fewer than 17. What numbers are between?”", student="“Jar B has 14 candies.”", ell="Teach “between” with two hands and a counter in the middle.",
        tier2="Cover 12 and 17 on the line; read the numbers in between.", watch="Writing 12 or 17. Response: “Is 17 fewer than 17?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read two numbers on frames and choose the greater.", ell="Frame: “Noor has 18. 18 is greater than 11.”", tier2="Count on from 10 in each second frame.",
        steps="1. Count Ali's frames. 2. Count Noor's frames. 3. Same ten: look at the ones. 4. Circle the name.",
        tell="“The full frame is 10. Count on.”", watch="Circling Ali (first name). Response: “Which has more counters?”"),
    _gd(point="Use the line: further along is greater.", ell="Say “greater” and point further along.", tier2="Put a counter on 12 and on 19.",
        steps="1. Find 12. 2. Find 19. 3. Which is further along? 4. Circle it.", tell="“Further along is greater.”",
        watch="Circling 12. Response: “Walk along the line. Which comes later?”"),
    _gd(point="A number with no ten is smaller than a teen.", ell="Frame: “8 is less than 16.”", tier2="Build 8 and 16 on frames.",
        steps="1. Does 16 have a ten? 2. Does 8 have a ten? 3. No ten is smaller. 4. Circle 8.", tell="“Look at the tens first.”",
        watch="Circling 16 (6 is less than 8). Response: “16 has a full ten. Does 8?”"),
    _gd(point="★★ Compare a tens-and-ones form with a number.", ell="Read “1 ten and 3 ones” and say “13”.", tier2="Count the frames first: 13.",
        steps="1. 1 ten and 3 ones is 13. 2. Compare 13 and 14. 3. Circle less than.", tell="“Change it to a number first.”",
        watch="Circling greater than. Response: “What number is 1 ten and 3 ones? Now compare.”"),
    _gd(point="★★ Write &lt; or &gt;.", ell="Say each sentence aloud before writing.", tier2="Use the 0 to 20 line.",
        steps="1. Say: 9 is less than 11. 2. Write &lt;. 3. Say: 12 is greater than 5. 4. Write &gt;.", tell="“The open side faces the greater number.”",
        watch="Writing 9 &gt; 11 (9 is more than 1). Response: “11 has a ten. Which is greater?”"),
    _gd(point="★★ Compare numbers and number words.", ell="Read each card aloud; match words to numbers.", tier2="Write the number under each word first.",
        steps="1. fifteen is 15. 2. twenty is 20. 3. Find the one furthest along. 4. Circle twenty.", tell="“Change words to numbers.”",
        watch="Circling fifteen (longest word). Response: “Is a long word a big number? Write the numbers.”"),
    _gd(point="★★★ Make a true sentence (many answers).", ell="Frame: “17 is greater than ___.”", tier2="Use the line: point to 17, choose any number before it.",
        steps="1. Find 17. 2. Pick a number before 17. 3. Find 13. 4. Pick a number before 13.", tell="“Many answers can be right.”",
        watch="Writing 18 or 13. Response: “Is 18 less than 17? Check on the line.”", reveals="Reasons about numbers less than a given number. Skip if overloaded."),
    _gd(point="★★★ Spot the ones-only mistake.", ell="Frame: “14 is greater than 8.”", tier2="Build 8 and 14 on frames.",
        steps="1. 14 has a ten. 2. 8 has no ten. 3. Nasser is wrong. 4. Circle No and greater.", tell="“Look at the tens first.”",
        watch="Agreeing with Nasser. Response: “Which is further along the line?”", reveals="Compares tens before ones. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Choose the right symbol.", reveals="15 &gt; 13. Students who write &lt; need the open-side reminder tomorrow.", ell="Read the question aloud.",
        tier2="Read aloud; allow the number line.", watch="Writing &lt;. Note it; do not correct during the exit ticket."),
    _gd(point="Use the comparison words.", reveals="Less than.", ell="Read the three phrases aloud.",
        tier2="Read aloud; point to 12 and 15 on the line.", watch="Circling greater than. Note it for tomorrow."),
]): p["guide"] = g


# ---------- Year build yb18 (24 Nov): spaced 4-box warm-up, student line, intro / steps / tools on every note ----------
WARM4 = [
    Wm(wq("How many counters?", nc(tfn(8, cell=40)), "{B}"), "8", "How many counters?", "Counting", "fluency"),
    Wm(wq("What comes next? Draw it.", pattern(["circle", "square", "circle", "square"])), "a circle",
       "What comes next in the pattern? Draw it.", "Pattern", "last term"),
    Wm(wq("9 counters. Take 1 away. How many now?", take_row(9, 1, s=34, gap=8, per=5), "{B}"), "8",
       "9 counters. Take 1 away. How many now?", "1 less", "last month"),
    Wm(wq("What number is the arrow on?", nl20(arrow=16, lo=10, hi=20, unit=42, fs=26), "{B}"), "16", "What number is the arrow on?",
       "Number line", "last week"),
]
TF20 = lambda a, b=None: {"k": "tenframe", "count": a, "frames": 2} if b is None else {"k": "tenframe", "count": a, "frames": 2, "count2": b}
NL = lambda *m: {"k": "numberline", "from": 0, "to": 20, "marks": list(m)}
CMP = lambda a, b: {"k": "compare", "a": a, "b": b}
upgrade(L, {
    "prereq": [
        dict(intro="In this problem we read a number on 2 ten frames.", steps=["The full frame is 10.", "Count on: 11, 12 ... 16.", "Write 16."], tools=[TF20(16)]),
        dict(intro="In this problem we find the tower with more cubes.", steps=["Count each tower: 3 and 8.", "8 is more.", "Circle the 8 tower."], tools=[CMP(3, 8)]),
        dict(intro="In this problem we find the bigger number.", steps=["Find 6 and 9 on a number track.", "9 comes later.", "Circle 9."],
             tools=[{"k": "numbertrack", "from": 0, "to": 10}]),
    ],
    "ido": [
        dict(intro="In this problem Omar and Hamad make numbers on ten frames.", steps=["Count Omar's frames: 10 and 7 more is 17.", "Count Hamad's frames: 13.",
             "Same ten. Compare the ones: 7 is more than 3.", "Say: “17 is greater than 13.”"], tools=[TF20(17), TF20(13)],
             point="Both numbers have 1 ten, so we compare the ones: 7 ones is more than 3 ones, so 17 is greater."),
        dict(intro="In this problem we find 13 and 19 on the number line.", steps=["Circle 13.", "Circle 19.", "19 is further along.", "Say: “13 is less than 19.” Write &lt;."],
             tools=[NL(13, 19)], point="On a number line the numbers get greater as we go along, so the number further along is greater."),
    ],
    "wedo": [
        dict(intro="In this problem we compare 18 and 10.", steps=["Count each: 18 and 10.", "Both have 1 ten. 18 has 8 more ones.", "Circle greater than."], tools=[TF20(18), CMP(18, 10)]),
        dict(intro="In this problem we compare a word and a number.", steps=["Read twenty: 20.", "20 and 20 are the same.", "Circle equal to."], tools=[{"k": "numcards", "from": 10, "to": 20}]),
        dict(intro="In this problem we write &lt; or &gt; for 19 and 20.", steps=["Find 19 and 20 on the line.", "20 is further along.", "Say: “19 is less than 20.” Write &lt;."], tools=[CMP(19, 20)]),
        dict(intro="In this problem we find a number between 12 and 17.", steps=["Find 12 and 17 on the line.", "Read the numbers between: 13, 14, 15, 16.", "Write one of them."],
             tools=[NL(12, 17)], point="Jar B has more than 12 and fewer than 17, so its number is between 12 and 17 on the line."),
    ],
    "youdo": [
        dict(intro="In this problem Ali and Noor make numbers.", tools=[TF20(11), TF20(18)]),
        dict(intro="In this problem we find the greater number on the line.", tools=[NL(12, 19)]),
        dict(intro="In this problem we find the smaller number.", tools=[TF20(16), TF20(8)]),
        dict(intro="In this problem we compare 1 ten and 3 ones with 14.", tools=[TF20(13), CMP(13, 14)]),
        dict(intro="In this problem we write &lt; or &gt; for 9 and 11.", steps=["Say: “9 is less than 11.”", "Write &lt;."], tools=[CMP(9, 11)]),
        dict(intro="In this problem we find the greatest number.", tools=[{"k": "numberline", "from": 0, "to": 20, "marks": [15, 9, 20, 10]}]),
        dict(intro="In this problem we write numbers that make it true.", tools=[NL(17, 13)]),
        dict(intro="In this problem we check Nasser's idea about 8 and 14.", tools=[TF20(8), TF20(14)]),
    ],
    "exit": [
        dict(intro="In this problem we compare 15 and 13.", steps=["Say: “15 is greater than 13.”", "Write &gt;."]),
        dict(intro="In this problem we compare 12 and 15.", steps=["Find 12 and 15.", "12 comes first.", "Circle less than."]),
    ],
}, WARM4, "In this lesson we will compare numbers to 20. We will say greater than, less than or equal to, then write &lt;, &gt; or =.",
   "Touch each counter as you count; say the pattern aloud, “circle, square”; cover 1 counter and count again; count on from 10 along the line.",
   learn=dict(intro="In this part we learn 3 words: greater than, less than, equal to.",
              point="Further along the line is greater. Compare the tens first, then the ones: a number with more tens is greater."))

# ---- 26 Nov (qw7 b08): Visual / concrete support card on every problem, warm-up teacher wording and tools


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = _gd(**{**p["guide"].kw, "support": s})


BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}


def C20(a, b, word):
    """compare a and b to 20 with ten frames and the number line"""
    return S([f"Build {a} and {b} on 2 ten frames each.", "Compare the full tens first, then the ones.", f"Say: “{a} is {word} {b}.”"],
             [f"Draw a line 0 to 20. Ring {a} and {b}.", "The number further along is greater."],
             f"“{a} is {word} {b}. Further along the line is greater.”", [TF20(a), TF20(b), NL(a, b)])


L["exit"][0]["guide"] = _gd(**{**L["exit"][0]["guide"].kw, "tools": [CMP(15, 13), NL(15, 13)]})
L["exit"][1]["guide"] = _gd(**{**L["exit"][1]["guide"].kw, "tools": [NL(12, 15), TF20(12), TF20(15)]})
add_support(L, {
    "prereq": [
        S(["Fill 1 ten frame. Put 6 counters on the next.", "Say 10, then count on: 11 to 16."], ["Draw a full frame and 6 dots.", "Write 10 under the full frame. Count on."],
          "“1 full ten and 6 more is 16.”", [TF20(16), BU(1, 6)]),
        S(["Build towers of 3 and 8 cubes.", "Stand them side by side. Match the cubes: 5 left over."], ["Draw 3 squares and 8 squares side by side.", "Ring the taller tower."],
          "“8 cubes is more than 3 cubes.”", [CMP(3, 8)]),
        S(["Build towers of 6 and 9 cubes.", "Stand them side by side."], ["Draw a track 0 to 10.", "Ring 6 and 9. 9 is further along."], "“9 comes later when we count, so 9 is bigger.”",
          [CMP(6, 9), {"k": "numbertrack", "from": 0, "to": 10}]),
    ],
    "ido": [
        C20(17, 13, "greater than"),
        S(["Make a floor number line 10 to 20.", "Stand on 13. Walk on to 19."], ["Draw a line 10 to 20.", "Ring 13 and 19. 19 is further along."],
          "“19 is further along, so 19 is greater. 13 is less than 19: 13 &lt; 19.”", [NL(13, 19), CMP(13, 19)]),
    ],
    "wedo": [
        C20(18, 10, "greater than"),
        S(["Match the word card twenty to the number card 20.", "Build 20 twice on ten frames: same."], ["Write 20 under the word twenty.", "Draw 2 full frames for each."],
          "“twenty is 20. Same number: equal to.”", [TF20(20, 20), CMP(20, 20)]),
        S(["Build 19 and 20 on ten frames.", "20 fills both frames. 19 has 1 empty box."], ["Draw a line 10 to 20. Ring 19 and 20.", "20 is further along."],
          "“19 is less than 20: 19 &lt; 20. The open side faces 20.”", [TF20(19), TF20(20), CMP(19, 20)]),
        S(["Make a floor line 10 to 20.", "Put a cone on 12 and on 17.", "Stand on a number between them."], ["Draw a line 10 to 20. Ring 12 and 17.", "Color the numbers between: 13, 14, 15, 16."],
          "“More than 12 and fewer than 17 is a number between them.”", [NL(12, 17)]),
    ],
    "youdo": [
        C20(18, 11, "greater than"),
        S(["Put a counter on 12 and on 19 on a floor line.", "Walk from 10 to each counter."], ["Draw a line 10 to 20.", "Ring 12 and 19. 19 is further along."],
          "“Further along is greater: 19.”", [NL(12, 19), CMP(12, 19)]),
        C20(8, 16, "less than"),
        S(["Build 1 ten and 3 ones with a rod and cubes: 13.", "Build 14 next to it.", "Compare the ones: 3 and 4."], ["Write 13 for 1 ten and 3 ones.", "Draw a line. Ring 13 and 14."],
          "“1 ten and 3 ones is 13. 13 is less than 14.”", [BU(1, 3), CMP(13, 14)]),
        C20(9, 11, "less than"),
        S(["Match the cards fifteen, 9, twenty, 10 to number cards.", "Put them on a floor line 0 to 20."], ["Write 15 and 20 under the words.", "Ring them on a line. Find the one furthest along."],
          "“twenty is 20. 20 is the greatest.”", [{"k": "numberline", "from": 0, "to": 20, "marks": [15, 9, 20, 10]}]),
        S(["Put a counter on 17 on a line.", "Choose any number before it.", "Do the same for 13."], ["Draw a line 0 to 20. Ring 17 and 13.", "Color a number before each."],
          "“Any number before 17 is less than 17. There are many right answers.”", [NL(17, 13)]),
        S(["Build 8 on 1 ten frame: no full ten.", "Build 14: 1 full ten and 4."], ["Draw 8 dots and 14 dots on ten frames.", "Ring the full ten in 14."],
          "“14 has a full ten. 8 has no ten. 14 is greater. Nasser looked only at the ones.”", [TF20(8), TF20(14), CMP(8, 14)]),
    ],
    "exit": [
        C20(15, 13, "greater than"),
        C20(12, 15, "less than"),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count 8 counters.", steps=["Touch each counter once.", "Say one number for each.", "Write the last number: 8."],
        point="The last number we say tells how many. 8 is 5 and 3 more on the ten frame.", ell="Frame: “There are 8 counters.”",
        tier2="Count the row of 5, then count on: 6, 7, 8.", watch="Counting a counter twice. Response: “Touch each one once.”",
        tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters on a ten frame.", "Count the top row: 5. Count on: 6, 7, 8."], ["Draw 8 dots on a ten frame.", "Check off each dot as you count."],
                  "“A full row is 5. 5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find what comes next in a pattern.", steps=["Say the pattern: circle, square, circle, square.", "Say what comes next: circle.", "Draw a circle."],
        point="A pattern repeats. The unit is circle, square, so a circle comes next.", ell="Frame: “Next is a circle.”",
        tier2="Build the pattern with real shapes and say it aloud.", watch="Drawing a square. Response: “Say the pattern again. What comes after square?”",
        tools=[{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}],
        support=S(["Lay circle, square, circle, square blocks.", "Say it aloud and clap each one.", "Put the next block: circle."], ["Draw the pattern.", "Ring each circle, square unit."],
                  "“Circle, square repeats. After square comes circle.”", [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}])),
    _gd(intro="In this box we take away 1 from 9.", steps=["Count the counters: 9.", "1 is taken away.", "Count what is left: 8."],
        point="Taking away 1 leaves 1 less: 8.", ell="Frame: “9 take away 1 is 8.”",
        tier2="Use 9 real counters. Take 1 off.", watch="Writing 10. Response: “Take away makes fewer.”",
        tools=[{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 9, "hide": [8]}],
        support=S(["Put 9 counters on a ten frame.", "Take 1 off. Count what is left: 8."], ["Draw 9 dots.", "Cross out 1. Count the rest: 8."], "“9 take away 1 leaves 8.”",
                  [{"k": "tenframe", "count": 9}, {"k": "numbertrack", "from": 5, "to": 10, "marker": 9, "hide": [8]}])),
    _gd(intro="In this box we read a number line.", steps=["Find 10 at the start.", "Count the tick marks: 11 to 16.", "Write 16."],
        point="Each tick mark is 1 more. We count on from 10 to the arrow.", ell="Frame: “The arrow is on 16.”",
        tier2="Put a finger on 10 and jump along the tick marks.", watch="Writing 15 or 17. Response: “Count each tick mark once.”",
        tools=[{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 16, "show": "?"}], "answer": 16}],
        support=S(["Make a floor line 10 to 20 with tape.", "Stand on 10. Jump and count: 11 to 16."], ["Draw a line 10 to 20 with tick marks.", "Jump from 10 to the arrow, counting each tick mark."],
                  "“6 jumps after 10 is 16.”", [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 16, "show": "?"}], "answer": 16}, TF20(16)])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 8}],
        [{"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}, {"k": "rekenrek", "beads": 20, "show": 9}],
        [{"k": "numberline", "from": 10, "to": 20, "labels": "ends", "marks": [{"at": 16, "show": "?"}], "answer": 16}, {"k": "numbertrack", "from": 10, "to": 20}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 16}, {"k": "cube", "n": 16}],
        [{"k": "compare", "a": 3, "b": 8}, {"k": "matchline", "a": 3, "b": 8, "kind_a": "apple", "kind_b": "apple", "mode": "towers"}, {"k": "cube", "towers": [3, 8]}],
        [{"k": "compare", "a": 6, "b": 9}, {"k": "matchline", "a": 6, "b": 9, "kind_a": "apple", "kind_b": "apple", "mode": "objects"}, {"k": "cube", "towers": [6, 9]}],
    ],
    "ido": [
        [{"k": "compare", "a": 17, "b": 13}, {"k": "tenframe", "count": 17, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [17, 13]}],
        [{"k": "compare", "a": 13, "b": 19}, {"k": "tenframe", "count": 13, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [13, 19]}],
    ],
    "wedo": [
        [{"k": "compare", "a": 18, "b": 10}, {"k": "tenframe", "count": 18, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [18, 10]}],
        [{"k": "numcards", "from": 10, "to": 20}, {"k": "numbertrack", "from": 10, "to": 20}, {"k": "numberline", "from": 10, "to": 20, "labels": "all"}],
        [{"k": "compare", "a": 19, "b": 20}, {"k": "tenframe", "count": 19, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [19, 20]}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [12, 17]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
    ],
    "youdo": [
        [{"k": "tenframe", "count": 11, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 11}, {"k": "cube", "n": 11}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [12, 19]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 12}, {"k": "rekenrek", "beads": 20, "show": 12}],
        [{"k": "tenframe", "count": 16, "frames": 2}, {"k": "rekenrek", "beads": 20, "show": 16}, {"k": "cube", "n": 16}],
        [{"k": "compare", "a": 13, "b": 14}, {"k": "tenframe", "count": 13, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [13, 14]}],
        [{"k": "compare", "a": 9, "b": 11}, {"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [9, 11]}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [15, 9, 20, 10]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "numberline", "from": 0, "to": 20, "marks": [17, 13]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 17}, {"k": "rekenrek", "beads": 20, "show": 17}],
        [{"k": "compare", "a": 14, "b": 8}, {"k": "tenframe", "count": 14, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [14, 8]}],
    ],
    "exit": [
        [{"k": "compare", "a": 15, "b": 13}, {"k": "tenframe", "count": 15, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [15, 13]}],
        [{"k": "compare", "a": 12, "b": 15}, {"k": "tenframe", "count": 12, "frames": 2}, {"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [12, 15]}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "dotcards", "n": 8, "layout": "frame"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "patternmaker", "pattern": "AB", "repeats": 2, "blanks": 1, "items": "shapes"}),
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "line"}),
        ({"k": "numbertrack", "from": 10, "to": 20, "marker": 10}, {"k": "numbertrack", "from": 10, "to": 20}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 1}, {"k": "dotcards", "n": 6, "layout": "line"}),
        ({"k": "cube", "towers": [3, 8]}, {"k": "cube", "n": 3}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "numbertrack", "from": 0, "to": 10, "marker": 6}),
    ],
    "ido": [
        ({"k": "tenframe", "count": 17, "frames": 2}, {"k": "compare", "a": 17, "b": 13}),
        ({"k": "numberline", "from": 0, "to": 20, "labels": "all", "marks": [13, 19]}, {"k": "compare", "a": 13, "b": 19}),
    ],
    "wedo": [
        ({"k": "tenframe", "count": 18, "frames": 2}, {"k": "compare", "a": 18, "b": 10}),
        ({"k": "tenframe", "count": 20, "frames": 2}, {"k": "numcards", "from": 10, "to": 20}),
        ({"k": "tenframe", "count": 19, "frames": 2}, {"k": "compare", "a": 19, "b": 20}),
        ({"k": "numbertrack", "from": 0, "to": 20, "marker": 12}, {"k": "numberline", "from": 0, "to": 20, "marks": [12, 17]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 18, "frames": 2}, {"k": "tenframe", "count": 11, "frames": 2}),
        ({"k": "countmat", "n": 12, "kind": "counter", "layout": "line"}, {"k": "numberline", "from": 0, "to": 20, "marks": [12, 19]}),
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 16, "frames": 2}),
        ({"k": "bundles", "tens": 1, "ones": 3}, {"k": "compare", "a": 13, "b": 14}),
        ({"k": "tenframe", "count": 9}, {"k": "compare", "a": 9, "b": 11}),
        ({"k": "numcards", "from": 0, "to": 21}, {"k": "numberline", "from": 0, "to": 20, "marks": [15, 9, 20, 10]}),
        ({"k": "countmat", "n": 17, "kind": "counter", "layout": "line"}, {"k": "numberline", "from": 0, "to": 20, "marks": [17, 13]}),
        ({"k": "tenframe", "count": 8}, {"k": "compare", "a": 14, "b": 8}),
    ],
    "exit": [
        ({"k": "tenframe", "count": 15, "frames": 2}, {"k": "compare", "a": 15, "b": 13}),
        ({"k": "tenframe", "count": 12, "frames": 2}, {"k": "compare", "a": 12, "b": 15}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the shape that comes next.', correct_when='Points to or says a circle', tool={'k': 'patternmaker', 'pattern': 'AB', 'repeats': 2, 'blanks': 1, 'items': 'shapes'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 16, 17], answer=16, correct_when='Points to or taps 16: 16', tool={'k': 'numberline', 'from': 10, 'to': 20, 'labels': 'ends', 'marks': [{'at': 16, 'show': '?'}], 'answer': 16}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='point', prompt='Point to the tower with more cubes.', at=2, correct_when='Points to the 2nd tower (8 cubes)', tool={'k': 'compare', 'a': 3, 'b': 8}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[6, 9], answer=9, correct_when='Points to or taps 9: 9', tool={'k': 'compare', 'a': 6, 'b': 9}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Omar 17, Hamad 13. 17 is greater than 13. Omar.', tool={'k': 'compare', 'a': 17, 'b': 13}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='13 is ___ 19.', correct_when='Says it: 13 < 19. 13 is less than 19. (13 is less than 19)', tool={'k': 'compare', 'a': 13, 'b': 19}),
    ],
    "wedo": [
        dict(mode='hold_up', card='word', prompt='Show the greater card or the smaller card.', choices=['greater', 'smaller'], answer='greater', correct_when='Shows greater: 18 is greater than 10.', tool={'k': 'compare', 'a': 18, 'b': 10}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='Twenty is ___ 20.', correct_when='Says it: Twenty is equal to 20.', tool={'k': 'numcards', 'from': 10, 'to': 20}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='19 is ___ 20.', correct_when='Says it: 19 < 20 (19 is less than 20)', tool={'k': 'compare', 'a': 19, 'b': 20}),
        dict(mode='say', prompt='Tell me how many candies are in jar B.', frame='13, 14, 15 or ___', correct_when='Says it (or points while the adult says it): 13, 14, 15 or 16 (any one)', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [12, 17]}),
    ],
    "youdo": [
        dict(mode='point', prompt='Point to the answer.', correct_when='Points to Ali 11, Noor 18. Noor made the greater number.', tool={'k': 'tenframe', 'count': 11, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[18, 19, 20], answer=19, correct_when='Shows the 19 card: 19', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [12, 19]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 16, 'frames': 2}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: 1 ten and 3 ones (13) is less than 14.', tool={'k': 'compare', 'a': 13, 'b': 14}),
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='9 is ___ 11.', correct_when='Says it: 9 < 11 (9 is less than 11)', tool={'k': 'compare', 'a': 9, 'b': 11}),
        dict(mode='point', prompt='Point to the greatest number.', correct_when='Points to twenty (20)', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [15, 9, 20, 10]}),
        dict(mode='say', prompt='Say the numbers.', frame='Any number ___ than 17, e.g.', correct_when='Says it (or points while the adult says it): Any number less than 17, e.g. 15. Any number less than 13, e.g. 10.', tool={'k': 'numberline', 'from': 0, 'to': 20, 'marks': [17, 13]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nasser right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 14 has a ten and 8 has no ten. 14 is greater than 8.', tool={'k': 'compare', 'a': 14, 'b': 8}),
    ],
    "exit": [
        dict(mode='say', prompt='Say greater than, less than or equal to.', frame='15 is ___ 13.', correct_when='Says it: 15 > 13 (15 is greater than 13)', tool={'k': 'compare', 'a': 15, 'b': 13}),
        dict(mode='hold_up', card='word', prompt='Show the more card or the less card.', choices=['more', 'less'], answer='less', correct_when='Shows less: 12 is less than 15.', tool={'k': 'compare', 'a': 12, 'b': 15}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402


def _who(n1, a, n2, b, stars=None, done=False):
    """the I Do 1 type: 2 children make numbers on ten frames; circle the name of the greater number. done: both numbers are written."""
    big_n, big_a, small_a = (n1, a, b) if a > b else (n2, b, a)
    work = (fr(f"{n1}: {a}. {n2}: {b}.") if done else "") + fr(pick(n1, n2))
    p = dict(prompt="Who made the greater number? Circle the name.", svg=nc(named([(n1, a), (n2, b)], cell=24 if done else 20)), work=work,
             a=f"{n1} {a}, {n2} {b}. {big_n} made the greater number.")
    if stars: p["stars"] = stars
    best = [TF20(a), TF20(b), CMP(a, b)]
    tools = (TF20(a), TF20(b))
    np = dict(mode='point', prompt='Point to the answer.', correct_when=f'Points to {big_n}: {big_a} is greater than {small_a}.', tool=CMP(a, b))
    return p, C20(big_a, small_a, "greater than"), best, tools, np, big_n, big_a, small_a


_TO = "Reteach the prerequisite: 1 ten and some ones. Fill 1 ten frame, then count on the ones: 11, 12, 13."
_GT = "Reteach the prerequisite: greater and less within 10. Build 2 towers side by side: which is taller?"
_NLX = "Reteach the prerequisite: order on a 0 to 20 line. Walk along a floor line: further along is greater."
# decision 7: a partly worked We Do 1 (the I Do 1 type): Aisha 15 and Khalid 20; both numbers are written, students circle the name
p, sup, best, tools, np, *_ = _who("Aisha", 15, "Khalid", 20, done=True)
p["notes"] = "Partly worked: both numbers are counted and written (Aisha 15, Khalid 20). Students compare and circle Khalid."
add_problem(L, "wedo", p,
            dict(intro="In this problem we finish the last step.", point="Aisha has 15: 1 ten and 5 ones. Khalid has 20: 2 tens. 2 tens is more, so 20 is greater.",
                 steps=["Read the first line together: Aisha 15, Khalid 20.", "Compare the tens: 1 ten and 2 tens.", "Students circle Khalid."],
                 say="“Aisha has 15. Khalid has 20. Who made the greater number?”", student="“20 is greater than 15. Khalid.”",
                 ell="Frame: “___ is greater than ___.”", tier2="Build 15 and 20 on real ten frames.",
                 watch="Circling Aisha (5 ones looks like more). Response: “Count the full frames first.”", stuck=_TO, tools=[TF20(15), TF20(20)]),
            sup, best=best, tools=tools, nopencil=np, at=0)
# decision 7: 3 ★ problems of one type in a row (who made the greater number?): Ali and Noor, and new Mona and Rami, Salma and Yousef
for args, at in ((("Mona", 14, "Rami", 19), 1), (("Salma", 16, "Yousef", 12), 2)):
    p, sup, best, tools, np, big_n, big_a, small_a = _who(*args, stars=1)
    add_problem(L, "youdo", p,
                dict(intro=f"In this problem {args[0]} and {args[2]} make numbers.", point=f"★ Same ten. Compare the ones: {big_a} is greater than {small_a}.",
                     steps=[f"Count {args[0]}'s frames.", f"Count {args[2]}'s frames.", "Same ten: look at the ones.", "Circle the name."],
                     tell="“Count the full frame first. Then the ones.”", ell=f"Frame: “{big_n} has {big_a}. {big_a} is greater than {small_a}.”", tier2="Count on from 10 in each second frame.",
                     watch="Circling the other name. Response: “Count again: which has more ones?”", stuck=_TO, tools=[TF20(args[1]), TF20(args[3])]),
                sup, best=best, tools=tools, nopencil=np, at=at)
fill_teacher(L, {
    "prereq": [(None, _TO), (None, "Reteach the prerequisite: more. Build 2 real towers and match the cubes."), (None, _GT)],
    "ido": [(None, _TO), (None, _NLX)],
    "wedo": [(None, None), (None, _TO), (None, "Reteach the prerequisite: number words to 20. Match word cards to number cards."), (None, _NLX),
             (None, "Reteach the prerequisite: numbers between. Find 12 and 17 on a track and point to the numbers between.")],
    "youdo": [(None, _TO), (None, None), (None, None), (None, _NLX), (None, "Reteach the prerequisite: a number with a ten is greater. Build 16 and 8 on ten frames."),
              (None, _TO), (None, _NLX), (None, "Reteach the prerequisite: number words to 20. Match word cards to number cards."), (None, _NLX), (None, _TO)],
    "exit": [("“Read it yourself. Say it, then write the sign.”", _NLX), ("“Read it yourself. Circle the words.”", _NLX)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ “Who made the greater number?” problems
