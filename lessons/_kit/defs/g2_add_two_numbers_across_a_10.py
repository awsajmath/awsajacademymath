"""G2 · Add two numbers (across a 10).
Sources: WRM Y3 Autumn Block 2 Step 13 teaching slides, worksheet and its Guide D teaching guide (Curriculum Hub).
Pictures are redrawn for SPED/ELL: base 10 or place value counters in a Hundreds / Tens / Ones chart beside the
written column method, with a total row where the 10 ones to exchange sit in a dashed ring; bar models for word
problems. Plain calculations are option A grid cells. Helpers: defs/g2_add_two_numbers_no_exchange.py."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g2_mult import cards
from defs._w07_g2 import frame, eqn, eq, vis, pick, yn_line
from defs.g2_add_two_numbers_no_exchange import model, cm, cv, col_tool, bar2, GR, slide_pics

L = dict(
    id="G2_Add_two_numbers_across_a_10", warm_h=30, check_h=46,
    tools=["pvchart", "column", "pv100", "pv10", "pv1"],
    grade=GR,
    title="Add two numbers (across a 10)",
    ican="I can add two numbers in columns. I exchange 10 ones for 1 ten.",
    ccss="2.NBT.B.7",
    wrm="WRM Year 3 · Autumn Block 2 · Step 13",
    warm_domains=["Add", "Time", "Place value", "Add 10s"],
    warm=[
        dict(low=dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___"),
             high=dict(q='<p class="big">395 + 10 =</p>', a="405", slide="395 + 10 = ___")),
        dict(low=dict(q=f'<p class="big">half an hour = {BOX} minutes</p>', a="30", slide="Half an hour = ___ minutes"),
             high=dict(q=f'Compare. Write &lt;, &gt; or =.<p class="frame">452 {BOX} 425</p>', a="&gt;", slide="Compare: 452 ___ 425")),
    ],
    prereq=[
        dict(q='<p class="big">7 + 6 =</p>', a="13", slide="7 + 6 = ___", calc=True),
        dict(q=f'Complete.<div class="vis">{svg.part_whole(14, [10, None], r=28)}</div>', a="4", slide="14 = 10 + ___"),
        dict(q='<p class="big">23 + 14 =</p>', a="37", slide="23 + 14 = ___", calc=True),
    ],
    intro=dict(
        vocab=[("exchange", "swap 10 ones for 1 ten"), ("ten", "10 ones together"), ("column method", "line up ones under ones, then add")],
        svg=model([(1, 3, 8), (1, 2, 4), (2, 5, 12)], "138", "124", kind="b", ring=[(2, 2)], signs=["", "+", "="], carry={1: "1"}, ans="262"),
        rule="Add the ones first. 10 ones or more? Exchange 10 ones for 1 ten. Write the 1 under the tens. Add it with the tens.",
        stem="10 ones is the same as 1 ten, so I exchange.",
    ),
    ido=[
        dict(prompt="Ali earns 138 riyals on Sunday. Ali earns 124 riyals on Monday. Find the total.", wide=True,
             work=vis(model([(1, 3, 8), (1, 2, 4), (2, 5, 12)], "138", "124", kind="b", ring=[(2, 2)], signs=["", "+", "="])) + eq("138 + 124 = {B} riyals"),
             a="Ones: 8 + 4 = 12: exchange 10 ones for 1 ten · Tens: 3 + 2 + 1 = 6 · Hundreds: 1 + 1 = 2 · 262 riyals",
             notes="Ones first: 8 + 4 = 12 ones. ASK: 'Can 12 go in one box?' (No.) Ring 10 cubes, swap them for 1 rod. Write 2 in the ones, a small 1 under the tens. Tens: 3 + 2 + 1 = 6. Hundreds: 2. 262 riyals."),
        dict(prompt="Use place value counters. Work out 243 + 108.", wide=True,
             work=vis(model([(2, 4, 3), (1, 0, 8), (3, 4, 11)], "243", "108", ring=[(2, 2)], signs=["", "+", "="])) + eq("243 + 108 = {B}"),
             a="Ones: 3 + 8 = 11: exchange · Tens: 4 + 0 + 1 = 5 · Hundreds: 2 + 1 = 3 · 351",
             notes="Same steps with counters. 11 ones: ring 10, swap for one 10 counter in the tens. Write 1 in the ones, a small 1 under the tens. 4 + 0 + 1 = 5 tens. 351."),
    ],
    wedo=[
        dict(prompt="Nasser says 256 + 128 = 374. Is Nasser correct?", svg=cm("256", "128", ans="374"), work=yes_no(),
             a="No. 6 + 8 = 14 ones: exchange. Tens: 5 + 2 + 1 = 8. 256 + 128 = 384",
             notes="ASK: 'How many ones?' (14.) 'Nasser wrote 4 ones. Where did the ten go?' SAY: 'Nasser did not add the exchanged ten.' 5 + 2 + 1 = 8 tens. 384."),
        dict(prompt="Work out 225 + 147.", svg=cm("225", "147"), work="",
             a="Ones: 5 + 7 = 12: exchange · Tens: 2 + 4 + 1 = 7 · Hundreds: 3 · 372",
             notes="Partner A says the ones: '5 + 7 = 12. Exchange.' Partner B writes 2 and the small 1. Swap for the tens: 2 + 4 + 1 = 7."),
        dict(prompt="Work out 456 + 134. What is in the ones?", svg=cm("456", "134"), work="",
             a="Ones: 6 + 4 = 10: exchange, 0 ones · Tens: 5 + 3 + 1 = 9 · Hundreds: 5 · 590",
             notes="ASK: '6 + 4 = 10. Is that 10 or more?' (Yes.) SAY: '10 ones is 1 ten and 0 ones. Write 0.' 590."),
        dict(prompt="Find the missing digits.", svg=cm("?26", "53?", ans="7?2"), work="",
             a="Ones: 6 + 6 = 12 · Tens: 2 + 3 + 1 = 6 · Hundreds: 2 + 5 = 7 · 226 + 536 = 762",
             notes="ASK: '6 + what makes a number ending in 2?' (6: 12.) 'So there is an exchange.' Tens: 2 + 3 + 1 = 6. Hundreds: ? + 5 = 7, so 2."),
    ],
    youdo=[
        dict(stars=1, prompt="Work out. Ones first.", work=eqn("46 + 37 = {B}") + eqn("517 + 234 = {B}"), a="83 · 751"),
        dict(stars=1, prompt="Rice: 526 g. Dates: 239 g. Find the total mass.",
             svg=svg.bar_model([526, 239], whole="?", unit=0.42, h=50, fs=24), work=frame(f"Total: {BOX} g"), a="765 g (526 + 239)"),
        dict(stars=1, prompt="Complete the column addition.", svg=cm("235", "157"), work="", a="392"),
        dict(stars=2, prompt="Look at the ones. Circle the additions that need an exchange.",
             svg=cards(["238 + 141", "427 + 268", "308 + 154", "562 + 135"], w=200, h=60, gap=16, per_row=1), work="",
             a="427 + 268 (7 + 8 = 15) and 308 + 154 (8 + 4 = 12). Not 238 + 141 (9) or 562 + 135 (7)"),
        dict(stars=2, prompt="Asma says 348 + 127 = 465. Is Asma correct?", svg=cm("348", "127", ans="465"), work=yes_no(),
             a="No. Asma did not add the exchanged ten. 348 + 127 = 475"),
        dict(stars=2, prompt="Complete the column addition.", svg=cm("349", "135"), work="", a="484"),
        dict(stars=3, prompt="Find the missing digits. Then write the addition.", svg=cm("4?6", "23?", ans="672"),
             work=eqn("{B} + {B} = 672"), a="3 · 6 · 436 + 236 = 672"),
        dict(stars=3, prompt="Circle the additions with a total that ends in 0.",
             svg=cards(["317 + 203", "134 + 754", "425 + 165", "340 + 147"], w=200, h=60, gap=16, per_row=1), work="",
             a="317 + 203 = 520 and 425 + 165 = 590 (the ones make exactly 10). Not 134 + 754 = 888 or 340 + 147 = 487"),
    ],
    exit=[
        dict(wide=True, prompt="Work out 136 + 457.", work=eqn("136 + 457 = {B}"), a="593"),
        dict(wide=True, prompt="Work out 28 + 43. Do you need to exchange?",
             work=eqn("28 + 43 = {B}") + frame("Exchange? " + pick("Yes", "No")), a="71 · Yes: 8 + 3 = 11 ones"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 13 · Add two numbers (across a 10)"
L["guide_url"] = "https://drive.google.com/file/d/1MQTnx0xgp95N67HHsNdfeEHRXH_NQ7kj/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>When the ones make 10 or more, we exchange 10 ones for 1 ten, write the 1 under the tens and add it: “10 ones is the same as 1 ten, so I exchange.”</p>
<div class="dnm"><b>Do not miss:</b> start with the ones; only one digit goes in each box; the small 1 is worth 1 ten, so add it with the tens.</div>
<h4>Key model</h4><p>Base 10 or place value counters in a Hundreds / Tens / Ones chart, with a total row: ring 10 ones and swap them for 1 ten.</p>
<h4>Avoid</h4><p>“Carry the 1” or “borrow”: say “exchange 10 ones for 1 ten”. Teaching the column steps with no chart. Exchanges in the tens (across a 100 is a later step).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Fluency (bonds through 10), time, compare, add 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>7 + 6 = 13 (a bond through 10).</li><li>14 = 1 ten and 4 ones.</li><li>Column addition, no exchange: 23 + 14.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 20 are not fluent, exchanging is guesswork. instructional assistant pre-teach: 6 ones + 9 ones with base 10, then 34 + 27.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>exchange</b> = swap 10 ones for 1 ten</li><li><b>ten</b> = 10 ones together</li><li><b>column method</b> = line up ones under ones, then add</li></ul>
<h4>Teacher words</h4><ul><li>“Start with the ones. How many ones altogether?”</li><li>“10 or more? Then we exchange 10 ones for 1 ten.”</li><li>“Where does the new ten go? Did you add it?”</li></ul>
<h4>Routine</h4><p>Build it, add the ones, ring 10, swap for 1 ten, write the small 1 under the tens, add the tens with it, read it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build both numbers in the chart.</li><li>Push the ones together: 12 ones.</li><li>Ring 10 ones, swap them for 1 ten. 2 ones stay.</li><li>Write 2 in the ones, a small 1 under the tens.</li><li>Add the tens with the new ten, then the hundreds.</li><li>Repeat with counters (243 + 108).</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 12 in the ones box:</b> “Only one digit in a box. 12 ones is 1 ten and 2 ones.”</li><li><b>Forgets the new ten:</b> “You made a ten. Did you add it?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A adds the ones and says “exchange” or “no exchange”; partner B writes the digit and the small 1. Swap for the tens.</p>
<h4>Watch for</h4><ul><li><b>Exchanges when the ones are 9 or less:</b> “Only exchange when the ones make 10 or more.”</li><li><b>6 + 4 = 10: leaves the ones empty:</b> “10 ones is 1 ten and 0 ones. Write 0.”</li></ul>
<h4>If stuck</h4><p>Use a 2-digit addition first (28 + 43) with base 10, then go back.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a chart on the tables. Plain additions are on grid paper: one digit in each square, the small 1 under the tens.</p>
<h4>Skip if overloaded</h4><p>Protect: one exchange in the ones, built then written, and Asma's mistake. Leave the ★★★ missing digits and the two-step problem until the exchange is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>136 + 457 = 593. Shows: exchanges 13 ones and adds the new ten.</li><li>28 + 43 = 71, yes. Shows: knows the ones make 11, so we exchange.</li></ul>
<h4>Show call</h4><p>Show Nasser's 239 + 145 = 374. “What did Nasser forget? What is the answer?” (the exchanged ten: 384.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“10 ones is the same as 1 ten, so I exchange.” “I write the 1 under the tens and add it.”</p><h4>Support</h4><p>Base 10, place value counters and a place value chart.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, base 10 and a ten frame on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: exchange, ten, column method.",
    point="10 ones make 1 ten, so 12 ones cannot stay in the ones: we exchange and the ten joins the tens.",
    ell="Pre-teach 3 words only: exchange, ten, column method. Act out “exchange”: give 10 cubes, get 1 rod back.",
    student="“10 ones is the same as 1 ten, so I exchange.” Choral, partner, on your own.",
    tier2="Model before procedure: swap 10 cubes for a rod in the chart before writing digits.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 7 and 6.",
        steps=["Start at 7.", "Make 10: 7 + 3.", "3 more: 13."],
        tools=[{"k": "tenframe", "count": 7, "count2": 6}],
        point="Bonds through 10 tell us when the ones make 10 or more.", say="“7 and 3 make 10. How many more?”",
        ell="Frame: “7 + 6 is ___.”",
        tier2="Fill a ten frame with 7, then 6 more into a second frame.",
        watch="Writing 12 (counting on from 7 including 7). Response: “Start counting after 7: 8, 9, 10…”"),
    _gd(intro="In this problem we split 14 into tens and ones.",
        steps=["Make 14 with cubes.", "Make a ten with 10 cubes.", "4 ones are left."],
        tools=[cv(14), {"k": "tenframe", "count": 10, "count2": 4}],
        point="14 is 1 ten and 4 ones: this is what an exchange makes.", say="“How many tens? How many ones?”",
        ell="Frame: “14 is 1 ten and ___ ones.”",
        tier2="Swap 10 cubes for 1 rod, count what is left.",
        watch="Writing 14 ones. Response: “Make a ten first. How many ones are left?”"),
    _gd(intro="In this problem we add 23 and 14.",
        steps=["Ones: 3 + 4 = 7.", "Tens: 2 + 1 = 3.", "Write 37."],
        tools=[col_tool(23, 14), cv(23)],
        point="Column addition with no exchange: today adds one more step.", say="“Ones first. 3 ones plus 4 ones?”",
        ell="Frame: “3 ones plus 4 ones is equal to ___ ones.”",
        tier2="Build 23 and 14 with base 10.",
        watch="Starting with the tens. Response: “Ones first, every time.”",
        stuck="Gate: if bonds within 20 are not secure, run the instructional assistant pre-teach first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add Ali's riyals: 138 + 124.",
        steps=["Ones: 8 + 4 = 12.", "Ring 10 ones. Exchange them for 1 ten.", "Write 2 ones. Write a small 1 under the tens.", "Tens: 3 + 2 + 1 = 6. Hundreds: 1 + 1 = 2."],
        tools=[cv(138), col_tool(138, 124), {"k": "coins", "price": "138 riyals"}],
        point="12 ones is 1 ten and 2 ones, so the ten moves to the tens column.", say="“12 ones. Can 12 go in one box? 10 ones is the same as 1 ten.”",
        student="“10 ones is the same as 1 ten, so I exchange.”",
        ell="Point to the 10 ringed cubes, then the rod. Students echo “exchange”.",
        tier2="Students swap 10 real cubes for a rod beside the picture.",
        watch="Writing 2512 (12 in the ones). Response: “Only one digit in a box. 12 ones is 1 ten and 2 ones.”"),
    _gd(intro="In this problem we add 243 and 108 with counters.",
        steps=["Ones: 3 + 8 = 11.", "Exchange 10 ones for one 10 counter.", "Write 1 one and a small 1 under the tens.", "Tens: 4 + 0 + 1 = 5. Hundreds: 3."],
        tools=[cv(243), col_tool(243, 108)],
        point="The counters show the same exchange: ten 1s become one 10.", say="“11 ones. 10 or more? Then exchange.”",
        student="“I write the 1 under the tens and add it.”",
        ell="Frame: “___ ones is 1 ten and ___ ones.”",
        tier2="Move 10 one-counters out and put a 10 counter in the tens.",
        watch="Writing 341 (forgot the new ten). Response: “4 + 0 + 1. Add the ten you made.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Nasser's work: 256 + 128.",
        steps=["Ones: 6 + 8 = 14. Exchange.", "Tens: 5 + 2 + 1 = 8.", "Hundreds: 2 + 1 = 3.", "The answer is 384, not 374."],
        tools=[col_tool(256, 128), cv(256)],
        point="The exchanged ten is real: if we do not add it, the total is 10 too small.", say="“How many ones? Where did the ten go?”",
        student="“Nasser is not correct. Nasser did not add the exchanged ten.”",
        ell="Frame: “Nasser is not correct because ___.”",
        tier2="Build 256 + 128 with counters and count the tens.",
        watch="Agreeing with Nasser. Response: “6 + 8 is 14. Is that 10 or more?”"),
    _gd(intro="In this problem we add 225 and 147 with a partner.",
        steps=["Ones: 5 + 7 = 12. Exchange.", "Write 2. Write a small 1 under the tens.", "Tens: 2 + 4 + 1 = 7.", "Hundreds: 2 + 1 = 3. Read 372."],
        tools=[col_tool(225, 147), cv(225)],
        point="One exchange in the ones, then add it with the tens.", say="“Ones: 10 or more? Tens: did you add the new ten?”",
        student="“5 ones plus 7 ones is 12 ones. I exchange.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Partner A moves the counters while partner B writes.",
        watch="Writing 362 (forgot the ten). Response: “2 + 4 + 1.”"),
    _gd(intro="In this problem we add 456 and 134. Look at the ones.",
        steps=["Ones: 6 + 4 = 10. Exchange.", "10 ones is 1 ten and 0 ones. Write 0.", "Tens: 5 + 3 + 1 = 9.", "Hundreds: 4 + 1 = 5. Read 590."],
        tools=[col_tool(456, 134), cv(456)],
        point="Exactly 10 ones is an exchange too: 1 ten and 0 ones.", say="“6 + 4 = 10. What goes in the ones box?”",
        student="“10 ones is 1 ten and 0 ones.”",
        ell="Frame: “10 ones is ___ ten and ___ ones.”",
        tier2="Fill a ten frame with 6 and 4: it is full, so it is 1 ten.",
        watch="Writing 10 in the ones box. Response: “One digit only. 10 ones is 1 ten and 0 ones.”"),
    _gd(intro="In this problem we find the missing digits.",
        steps=["Ones: 6 + ? ends in 2. 6 + 6 = 12.", "Exchange: write a small 1 under the tens.", "Tens: 2 + 3 + 1 = 6.", "Hundreds: ? + 5 = 7, so 2."],
        tools=[col_tool(226, 536)],
        point="An ones digit of 2 from 6 + ? means 12 ones, so there was an exchange.", say="“6 plus what ends in 2?”",
        student="“6 + 6 = 12, so I exchange.”",
        ell="Frame: “6 + ___ = 12.”",
        tier2="A number line 0 to 20 to count on from 6.",
        watch="Writing 5 in the tens (forgot the new ten). Response: “There was an exchange. Add the ten.”",
        stuck="Start with the hundreds: ? + 5 = 7."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 46 + 37 and 517 + 234 on grid paper.",
        steps=["Write the numbers in columns, ones under ones.", "Ones: 10 or more? Exchange. Write the small 1 under the tens.", "Add the tens with the new ten.", "Add the hundreds."],
        tools=[col_tool(46, 37), col_tool(517, 234)],
        point="★ Each has one exchange in the ones: 13 ones and 11 ones.",
        tell="“One digit in each square. The small 1 goes under the tens.”",
        ell="Frame: “6 ones plus 7 ones is 13 ones. I exchange.”",
        tier2="Base 10 on the desk for 46 + 37.",
        watch="46 + 37 = 713 (13 written in the ones). Response: “13 ones is 1 ten and 3 ones.”"),
    _gd(intro="In this problem we find the total mass of rice and dates.",
        steps=["Put together: 526 + 239.", "Ones: 6 + 9 = 15. Exchange.", "Tens: 2 + 3 + 1 = 6.", "Hundreds: 5 + 2 = 7. Write 765 g."],
        tools=[col_tool(526, 239), bar2("?", [526, 239], 765)],
        point="★ The bar shows two parts; the total is both parts, so we add.",
        tell="“Find the 2 masses. The ? is the whole: add. Write g.”",
        ell="Pre-teach “mass” (how heavy) with a real bag. Frame: “The total mass is ___ g.”",
        tier2="Point to each part of the bar, then the ? over the whole bar.",
        watch="755 g (forgot the new ten). Response: “6 + 9 = 15. Did you add the ten?”"),
    _gd(intro="In this problem we add 235 and 157 in columns.",
        steps=["Ones: 5 + 7 = 12. Exchange.", "Write 2 and a small 1 under the tens.", "Tens: 3 + 5 + 1 = 9.", "Hundreds: 2 + 1 = 3. Read 392."],
        tools=[col_tool(235, 157), cv(235)],
        point="★ One exchange: 12 ones is 1 ten and 2 ones.",
        tell="“Ones first. 10 or more? Exchange.”",
        ell="Say the stem before writing: “10 ones is the same as 1 ten.”",
        tier2="Base 10 and a chart on the desk.",
        watch="Writing 3812. Response: “One digit in each box.”"),
    _gd(intro="In this problem we decide if we need to exchange. We look at the ones.",
        steps=["Add the ones only.", "10 or more? Circle it.", "9 or less? Do not circle it."],
        tools=[{"k": "tenframe", "count": 7, "count2": 8}, col_tool(427, 268)],
        point="★★ Only the ones decide an exchange today: 10 ones make a ten.",
        tell="“Do not work out the whole addition. Add the ones only.”",
        ell="Frame: “8 + 1 is 9, so no exchange.” “7 + 8 is 15, so I exchange.”",
        tier2="Cover the tens and hundreds with a card.",
        watch="Looking at the hundreds or tens. Response: “Only the ones decide.”"),
    _gd(intro="In this problem we check Asma's work: 348 + 127.",
        steps=["Ones: 8 + 7 = 15. Exchange.", "Tens: 4 + 2 + 1 = 7.", "Hundreds: 3 + 1 = 4.", "The answer is 475, not 465."],
        tools=[col_tool(348, 127), cv(348)],
        point="★★ The exchanged ten must be added, or the total is 10 too small.",
        tell="“Add the ones. Did Asma add the ten?”",
        ell="Frame: “Asma is not correct because ___.”",
        tier2="Build 348 + 127 with counters.",
        watch="Circling Yes. Response: “8 + 7 is 15. Where is that ten in Asma's answer?”",
        reveals="Whether the student knows the small 1 is a ten."),
    _gd(intro="In this problem we add 349 and 135 in columns.",
        steps=["Ones: 9 + 5 = 14. Exchange.", "Write 4 and a small 1 under the tens.", "Tens: 4 + 3 + 1 = 8.", "Hundreds: 3 + 1 = 4. Read 484."],
        tools=[col_tool(349, 135), cv(349)],
        point="★★ One exchange: 14 ones is 1 ten and 4 ones.",
        tell="“The small 1 is 1 ten. Add it with the tens.”",
        ell="Frame: “14 ones is 1 ten and ___ ones.”",
        tier2="Counters on a chart.",
        watch="474 (forgot the ten). Response: “4 + 3 + 1.”"),
    _gd(intro="In this problem we find the missing digits. Then we write the addition.",
        steps=["Ones: 6 + ? ends in 2: 6 + 6 = 12.", "Exchange: 1 ten.", "Tens: ? + 3 + 1 = 7, so 3.", "Write 436 + 236 = 672."],
        tools=[col_tool(436, 236)],
        point="★★★ Work back: the ones digit 2 tells us there was an exchange.",
        tell="“Start with the ones. Remember the exchanged ten in the tens.”",
        ell="Frame: “___ + 3 + 1 = 7, so the digit is ___.”",
        tier2="Give counters to test each digit.",
        watch="Writing 4 in the tens (forgot the new ten). Response: “There was an exchange. 4 + 3 + 1 is 8.”",
        reveals="Reasons about the exchange. Skip if overloaded."),
    _gd(intro="In this problem we find the totals that end in 0.",
        steps=["Add the ones only.", "Ones make exactly 10? The ones digit is 0. Circle it.", "317 + 203: 7 + 3 = 10. 425 + 165: 5 + 5 = 10."],
        tools=[{"k": "tenframe", "count": 7, "count2": 3}, col_tool(317, 203)],
        point="★★★ When the ones make exactly 10, we exchange them all: 1 ten and 0 ones.",
        tell="“Look at the ones. Which pairs make exactly 10?”",
        ell="Frame: “7 + 3 = 10, so the total ends in 0.”",
        tier2="Give a ten frame to test each pair of ones.",
        watch="Circling 340 + 147 (sees a 0 in 340). Response: “Add the ones: 0 + 7. Is that 10?”",
        reveals="Reasons about the exchange without working it all out. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add 136 and 457 on our own.",
        steps=["Ones: 6 + 7 = 13. Exchange.", "Tens: 3 + 5 + 1 = 9.", "Hundreds: 1 + 4 = 5."],
        tools=[col_tool(136, 457)],
        point="One exchange in the ones.",
        ell="Read the task aloud once.",
        tier2="Base 10 on the desk; no adult prompting.",
        watch="583 (forgot the new ten). Note it for tomorrow.",
        reveals="Exchanges 13 ones and adds the new ten."),
    _gd(intro="In this problem we add 28 and 43 and decide about an exchange.",
        steps=["Ones: 8 + 3 = 11. Exchange.", "Tens: 2 + 4 + 1 = 7.", "Circle Yes."],
        tools=[col_tool(28, 43)],
        point="The ones make 11, so we exchange.",
        ell="Read the question aloud. Students circle Yes or No.",
        tier2="No adult prompting.",
        watch="Circling No. Note who cannot say when to exchange.",
        reveals="Knows when to exchange."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">8 + 5 =</p>', a="13", slide="8 + 5 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'<p class="big">half an hour = {BOX} minutes</p>', a="30",
         slide="Half an hour = ___ minutes", strand="Time", when="last term", calc=False),
    dict(q=f'Compare. Write &lt;, &gt; or =.<p class="frame">452 {BOX} 425</p>', a="&gt; (452 is greater than 425)",
         slide="Compare: 452 ___ 425. Write <, > or =.", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">395 + 10 =</p>', a="405", slide="395 + 10 = ___", strand="Add 10s", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will add two numbers in columns. When the ones make 10 or more, we exchange 10 ones for 1 ten."
slide_pics(L)


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, PV, COL, TF, CLK, NLJ, BAR_PW, CONV  # noqa: E402

close_gaps(L, {
    "prereq": [
        S(["Put 7 counters in one ten frame and 6 in another.", "Move 3 over to fill the frame: 10 and 3."], ["Draw 2 ten frames. Move 3 dots."],
          "“7 and 3 make 10. 10 and 3 is 13.”", [TF(7, 6)]),
        S(["Count out 14 cubes. Snap 10 into a rod.", "4 cubes are left."], ["Draw 1 stick and 4 dots."], "“14 is 1 ten and 4 ones.”", [PV(14), TF(10, 4)]),
        S(["Build 23 and 14 with base 10.", "Push the ones together: 7. The tens: 3."], ["Draw sticks and dots in a T O chart.", "Count the ones, then the tens."],
          "“Ones with ones, tens with tens.”", [COL("+", 23, 14), PV(23)]),
    ],
    "ido": [
        S(["Use counters: 138 and 124 on a place value chart.", "12 ones: swap 10 ones for 1 ten.", "Count: 2 hundreds, 6 tens, 2 ones: 262."], ["Draw the counters in H T O.", "Ring 10 ones. Draw an arrow to the tens."],
          "“10 ones make 1 ten.”", [PV(138), COL("+", 138, 124)]),
        S(["Build 243 and 108 with counters.", "11 ones: swap 10 for 1 ten.", "3 hundreds, 5 tens, 1 one: 351."], ["Draw the chart. Ring 10 ones and move them."],
          "“11 ones is 1 ten and 1 one.”", [PV(243), COL("+", 243, 108)]),
    ],
    "wedo": [
        S(["Build 256 and 128 with counters.", "14 ones: swap 10 for 1 ten. Now 8 tens.", "384, not 374."], ["Draw Nasser's column. Ring the missing small 1."],
          "“Where did the exchanged ten go?”", [COL("+", 256, 128), PV(256)]),
        S(["Build 225 and 147 with counters.", "12 ones: swap 10 for 1 ten.", "3 hundreds, 7 tens, 2 ones."], ["Draw the chart. Ring 10 ones."],
          "“12 ones: write 2, exchange 1 ten.”", [COL("+", 225, 147), PV(225)]),
        S(["Build 456 and 134 with counters.", "10 ones: swap all 10 for 1 ten. 0 ones left."], ["Draw the chart. Ring all 10 ones. Write 0."],
          "“10 ones is exactly 1 ten, 0 ones.”", [COL("+", 456, 134), PV(456)]),
        S(["Build 226 with counters.", "Add counters until the chart shows 762. Count what you added: 536."], ["Draw the column. Fill one column at a time, ones first."],
          "“Ones first. Did the ones make 10 or more?”", [COL("+", 226, 536), PV(226)]),
    ],
    "youdo": [
        S(["Build 46 and 37. 13 ones: swap 10 for 1 ten: 83.", "Build 517 and 234. 11 ones: swap: 751."], ["Draw each in a chart. Ring 10 ones."],
          "“10 or more ones? Exchange.”", [COL("+", 46, 37), COL("+", 517, 234)]),
        S(["Put a 526 g bag and a 239 g bag on a scale together.", "Build both with counters: 15 ones, exchange: 765."], ["Draw a bar model: 526 and 239, ? on top."],
          "“The ? is the whole: add.”", [BAR_PW("?", [526, 239], "g"), COL("+", 526, 239)]),
        S(["Build 235 and 157 with counters.", "12 ones: swap 10 for 1 ten: 392."], ["Draw the chart. Ring 10 ones."],
          "“Write 2, exchange 1 ten.”", [COL("+", 235, 157), PV(235)]),
        S(["Put the ones of each sum in 2 ten frames.", "Fills a frame (10 or more)? Exchange."], ["Draw 2 ten frames for 7 + 8. Then 8 + 4, 8 + 1, 2 + 5."],
          "“Only the ones decide.”", [TF(7, 8), TF(8, 4)]),
        S(["Build 348 and 127. 15 ones: swap 10 for 1 ten.", "Now 7 tens, not 6: 475."], ["Draw Asma's column. Write the small 1 under the tens."],
          "“Add the exchanged ten.”", [COL("+", 348, 127), PV(348)]),
        S(["Build 349 and 135. 14 ones: swap 10 for 1 ten: 484."], ["Draw the chart. Ring 10 ones."],
          "“14 ones is 1 ten and 4 ones.”", [COL("+", 349, 135), PV(349)]),
        S(["Build 436 with counters.", "Add counters until you have 672. Count what you added: 236."], ["Fill the column one place at a time, ones first."],
          "“What do I add to 6 ones to make 12 ones?”", [COL("+", 436, 236), PV(436)]),
        S(["Put the ones of each sum in ten frames.", "Exactly 10 ones: the total ends in 0."], ["Draw ten frames for 7 + 3 and 5 + 5. Both full."],
          "“Ones make exactly 10: 0 ones left.”", [TF(7, 3), COL("+", 317, 203)]),
    ],
    "exit": [
        S(["Build 136 and 457. 13 ones: exchange: 593."], ["Draw the chart. Ring 10 ones."], "“Ones first.”", [COL("+", 136, 457), PV(136)]),
        S(["Build 28 and 43. 11 ones: exchange: 71."], ["Draw 2 ten frames: 8 and 3. 1 frame full."], "“10 or more ones: exchange.”", [COL("+", 28, 43), TF(8, 3)]),
    ],
}, [
    dict(intro="In this box we add 8 + 5.", steps=["Take 2 from 5 to make 10 with 8.", "10 + 3 = 13."],
         point="Make 10 first: 8 + 2 = 10, then 3 more.", ell="Frame: “8 + 5 = ___.”", tier2="Use 2 ten frames.",
         watch="Writing 12. Response: “Count on from 8: 9, 10, 11, 12, 13.”", tools=[TF(8, 5)],
         support=S(["Put 8 and 5 counters in 2 ten frames.", "Move 2 over: 10 and 3."], ["Draw 2 ten frames. Move 2 dots."], "“8 and 2 make 10.”", [TF(8, 5)])),
    dict(intro="In this box we say how many minutes in half an hour.", steps=["1 hour is 60 minutes.", "Half of 60 is 30.", "Write 30."],
         point="The long hand goes half way round in half an hour: 30 minutes.", ell="Frame: “Half an hour is ___ minutes.”", tier2="Count in 5s from 12 to 6 on a clock.",
         watch="Writing 50 or 15. Response: “Count in 5s to the 6.”", tools=[CLK("3:00", "3:30")],
         support=S(["Set a clock to 3:00. Move the long hand to 6.", "Count in 5s: 30."], ["Draw a clock. Shade from 12 to 6: half."],
                   "“Half way round is 30 minutes.”", [CLK("3:00", "3:30")])),
    dict(intro="In this box we compare 452 and 425.", steps=["Hundreds: 4 and 4, the same.", "Tens: 5 and 2. 5 is more.", "452 > 425."],
         point="Same hundreds, so compare the tens.", ell="Frame: “452 is greater than 425.”", tier2="Build both with base 10.",
         watch="Writing < because 5 ones is more than 2. Response: “Compare the tens first.”", tools=[PV(452), PV(425)],
         support=S(["Build 452 and 425 with base 10.", "Same flats. Count the rods: 5 and 2."], ["Draw both on a chart. Ring the tens."],
                   "“More tens: greater.”", [PV(452), PV(425)])),
    dict(intro="In this box we add 10 to 395.", steps=["9 tens and 1 ten is 10 tens.", "10 tens is 1 hundred.", "395 + 10 = 405."],
         point="10 tens make 1 hundred, so 395 goes to 405.", ell="Frame: “10 more than 395 is ___.”", tier2="Build 395 and add 1 rod.",
         watch="Writing 3105 or 305. Response: “10 tens: swap for 1 hundred.”", tools=[PV(395), NLJ(390, 410, 1, [[395, 405, "+10"]], labels=[390, 395, 400, 405, 410])],
         support=S(["Build 395. Add 1 rod: 10 rods.", "Swap 10 rods for 1 flat: 405."], ["Draw a line 390 to 410. Jump 10 from 395."],
                   "“10 tens make 1 hundred.”", [PV(395)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten blocks exchange (10 ones make 1 ten) first, then the column method, then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}, {"k": "rekenrek", "beads": 20, "show": 13}],
        [{"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "timeline", "start": "3:00", "end": "3:30", "ticks": 5}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "pvchart", "digits": 452}, {"k": "base10", "a": 452, "op": "show"}, {"k": "arrowcards", "n": 452, "split": True}],
        [{"k": "pvchart", "digits": 395}, {"k": "numberline", "from": 390, "to": 410, "step": 1, "labels": [390, 395, 400, 405, 410], "jumps": [[395, 405, "+10"]]}, {"k": "base10", "a": 395, "b": 10, "op": "+"}],
    ],
    "prereq": [
        [{"k": "tenframe", "count": 7, "count2": 6}, {"k": "partwhole", "whole": "?", "parts": [7, 6], "answer": 13}],
        [{"k": "base10", "a": 14, "op": "show"}, {"k": "pvchart", "digits": 14}, {"k": "tenframe", "count": 10, "count2": 4}],
        [{"k": "base10", "a": 23, "b": 14, "op": "+"}, {"k": "column", "op": "+", "a": 23, "b": 14}, {"k": "pvchart", "digits": 23}],
    ],
    "ido": [
        [{"k": "base10", "a": 138, "b": 124, "op": "+"}, {"k": "column", "op": "+", "a": 138, "b": 124}, {"k": "pvchart", "digits": 138}],
        [{"k": "pvchart", "digits": 243}, {"k": "base10", "a": 243, "b": 108, "op": "+"}, {"k": "column", "op": "+", "a": 243, "b": 108}],
    ],
    "wedo": [
        [{"k": "base10", "a": 256, "b": 128, "op": "+"}, {"k": "column", "op": "+", "a": 256, "b": 128}, {"k": "pvchart", "digits": 256}],
        [{"k": "base10", "a": 225, "b": 147, "op": "+"}, {"k": "column", "op": "+", "a": 225, "b": 147}, {"k": "pvchart", "digits": 225}],
        [{"k": "base10", "a": 456, "b": 134, "op": "+"}, {"k": "column", "op": "+", "a": 456, "b": 134}, {"k": "pvchart", "digits": 456}],
        [{"k": "base10", "a": 226, "b": 536, "op": "+"}, {"k": "column", "op": "+", "a": 226, "b": 536}, {"k": "pvchart", "digits": 226}],
    ],
    "youdo": [
        [{"k": "base10", "a": 46, "b": 37, "op": "+"}, {"k": "column", "op": "+", "a": 46, "b": 37}, {"k": "pvchart", "digits": 46}],
        [{"k": "base10", "a": 526, "b": 239, "op": "+"}, {"k": "column", "op": "+", "a": 526, "b": 239}, {"k": "pvchart", "digits": 526}],
        [{"k": "column", "op": "+", "a": 235, "b": 157}, {"k": "base10", "a": 235, "b": 157, "op": "+"}, {"k": "pvchart", "digits": 235}],
        [{"k": "base10", "a": 427, "b": 268, "op": "+"}, {"k": "column", "op": "+", "a": 427, "b": 268}, {"k": "pvchart", "digits": 427}],
        [{"k": "base10", "a": 348, "b": 127, "op": "+"}, {"k": "column", "op": "+", "a": 348, "b": 127}, {"k": "pvchart", "digits": 348}],
        [{"k": "column", "op": "+", "a": 349, "b": 135}, {"k": "base10", "a": 349, "b": 135, "op": "+"}, {"k": "pvchart", "digits": 349}],
        [{"k": "base10", "a": 436, "b": 236, "op": "+"}, {"k": "column", "op": "+", "a": 436, "b": 236}, {"k": "pvchart", "digits": 436}],
        [{"k": "base10", "a": 317, "b": 203, "op": "+"}, {"k": "column", "op": "+", "a": 317, "b": 203}, {"k": "pvchart", "digits": 317}],
    ],
    "exit": [
        [{"k": "base10", "a": 136, "b": 457, "op": "+"}, {"k": "column", "op": "+", "a": 136, "b": 457}, {"k": "pvchart", "digits": 136}],
        [{"k": "base10", "a": 28, "b": 43, "op": "+"}, {"k": "column", "op": "+", "a": 28, "b": 43}, {"k": "pvchart", "digits": 28}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 5, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 5], "answer": 13}),
        ({"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}),
        ([{"k": "base10", "a": 452, "op": "show"}, {"k": "pvchart", "digits": 452}], {"k": "pvchart", "digits": 452}),
        ([{"k": "base10", "a": 395, "b": 10, "op": "+"}, {"k": "pvchart", "digits": 395}], {"k": "numberline", "from": 390, "to": 410, "step": 1, "labels": [390, 395, 400, 405, 410], "jumps": [[395, 405, "+10"]]}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 7, "count2": 6}, {"k": "tenframe", "count": 7, "count2": 6}),
        ([{"k": "base10", "a": 14, "op": "show"}, {"k": "bundles", "tens": 1, "ones": 4}], {"k": "pvchart", "digits": 14}),
        ([{"k": "base10", "a": 23, "b": 14, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 3}], {"k": "pvchart", "digits": 23}),
    ],
    "ido": [
        ({"k": "pvchart", "digits": 138}, {"k": "column", "op": "+", "a": 138, "b": 124}),
        ([{"k": "base10", "a": 243, "b": 108, "op": "+"}, {"k": "pvchart", "digits": 243}], {"k": "pvchart", "digits": 243}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 256, "b": 128, "op": "+"}, {"k": "pvchart", "digits": 256}], {"k": "column", "op": "+", "a": 256, "b": 128}),
        ([{"k": "base10", "a": 225, "b": 147, "op": "+"}, {"k": "pvchart", "digits": 225}], {"k": "pvchart", "digits": 225}),
        ([{"k": "base10", "a": 456, "b": 134, "op": "+"}, {"k": "pvchart", "digits": 456}], {"k": "pvchart", "digits": 456}),
        ({"k": "pvchart", "digits": 226}, {"k": "column", "op": "+", "a": 226, "b": 536}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 46, "b": 37, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "pvchart", "digits": 46}),
        ([{"k": "base10", "a": 526, "b": 239, "op": "+"}, {"k": "pvchart", "digits": 526}], {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [526, 239], "answer": 765}),
        ([{"k": "base10", "a": 235, "b": 157, "op": "+"}, {"k": "pvchart", "digits": 235}], {"k": "pvchart", "digits": 235}),
        ([{"k": "base10", "a": 427, "b": 268, "op": "+"}, {"k": "pvchart", "digits": 427}], {"k": "tenframe", "count": 7, "count2": 8}),
        ([{"k": "base10", "a": 348, "b": 127, "op": "+"}, {"k": "pvchart", "digits": 348}], {"k": "column", "op": "+", "a": 348, "b": 127}),
        ([{"k": "base10", "a": 349, "b": 135, "op": "+"}, {"k": "pvchart", "digits": 349}], {"k": "pvchart", "digits": 349}),
        ([{"k": "base10", "a": 436, "b": 236, "op": "+"}, {"k": "pvchart", "digits": 436}], {"k": "column", "op": "+", "a": 436, "b": 236}),
        ({"k": "tenframe", "count": 7, "count2": 3}, {"k": "column", "op": "+", "a": 317, "b": 203, "mode": "steps"}),
    ],
    "exit": [
        ([{"k": "base10", "a": 136, "b": 457, "op": "+"}, {"k": "pvchart", "digits": 136}], {"k": "pvchart", "digits": 136}),
        ([{"k": "base10", "a": 28, "b": 43, "op": "+"}, {"k": "bundles", "tens": 2, "ones": 8}], {"k": "tenframe", "count": 8, "count2": 3, "frames": 2}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 5 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 8, 'count2': 5, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '3:00', 'to': '3:30'}),
        dict(mode='hold_up', card='word', prompt='Show the sign: greater than, less than or equal to.', choices=['<', '=', '>'], answer='>', correct_when='Shows > (greater than): > (452 is greater than 425)', tool={'k': 'pvchart', 'digits': 452}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 395 + 10 with your number cards.', choices=[404, 405, 406], answer=405, correct_when='Shows 405 (number cards, arrow cards or base ten): 405', tool={'k': 'pvchart', 'digits': 395}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 7 + 6 with your number cards.', choices=[12, 13, 14], answer=13, correct_when='Shows 13 (the number cards): 13', tool={'k': 'tenframe', 'count': 7, 'count2': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'base10', 'a': 14, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 23 + 14 with your number cards.', choices=[36, 37, 38], answer=37, correct_when='Shows 37 (the number cards): 37', tool={'k': 'base10', 'a': 23, 'b': 14, 'op': '+'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 138 + 124 with your number cards.', choices=[261, 262, 263], answer=262, correct_when='Shows 262 (number cards, arrow cards or base ten): Ones: 8 + 4 = 12: exchange 10 ones for 1 ten · Tens: 3 + 2 + 1 = 6 · Hundreds: 1 + 1 = 2 ...', tool={'k': 'base10', 'a': 138, 'b': 124, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 243 + 108 with your number cards.', choices=[350, 351, 352], answer=351, correct_when='Shows 351 (number cards, arrow cards or base ten): Ones: 3 + 8 = 11: exchange · Tens: 4 + 0 + 1 = 5 · Hundreds: 2 + 1 = 3 · 351', tool={'k': 'pvchart', 'digits': 243}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Nasser correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 + 8 = 14 ones: exchange. Tens: 5 + 2 + 1 = 8. 256 + 128 = 384', tool={'k': 'base10', 'a': 256, 'b': 128, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 225 + 147 with your number cards.', choices=[371, 372, 373], answer=372, correct_when='Shows 372 (number cards, arrow cards or base ten): Ones: 5 + 7 = 12: exchange · Tens: 2 + 4 + 1 = 7 · Hundreds: 3 · 372', tool={'k': 'base10', 'a': 225, 'b': 147, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 456 + 134 with your number cards.', choices=[580, 590, 600], answer=590, correct_when='Shows 590 (number cards, arrow cards or base ten): Ones: 6 + 4 = 10: exchange, 0 ones · Tens: 5 + 3 + 1 = 9 · Hundreds: 5 · 590', tool={'k': 'base10', 'a': 456, 'b': 134, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): Ones: 6 + 6 = 12 · Tens: 2 + 3 + 1 = 6 · Hundreds: 2 + 5 = 7 · 226 + 536 = 762', tool={'k': 'base10', 'a': 226, 'b': 536, 'op': '+'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 37 with your number cards.', choices=[82, 83, 84], answer=83, correct_when='Shows 83 (the number cards): 83 · 751', tool={'k': 'base10', 'a': 46, 'b': 37, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[764, 765, 766], answer=765, correct_when='Shows 765 g (number cards, arrow cards or base ten): 765 g (526 + 239)', tool={'k': 'base10', 'a': 526, 'b': 239, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[391, 392, 393], answer=392, correct_when='Shows 392 (number cards, arrow cards or base ten): 392', tool={'k': 'base10', 'a': 235, 'b': 157, 'op': '+'}),
        dict(mode='point', prompt='Point to the additions that need an exchange.', correct_when='Points to 427 + 268 (7 + 8 = 15) and 308 + 154 (8 + 4 = 12). Not 238 + 141 (9) or 562 + 135 (7)', tool={'k': 'base10', 'a': 427, 'b': 268, 'op': '+'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Asma correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Asma did not add the exchanged ten. 348 + 127 = 475', tool={'k': 'base10', 'a': 348, 'b': 127, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[483, 484, 485], answer=484, correct_when='Shows 484 (number cards, arrow cards or base ten): 484', tool={'k': 'base10', 'a': 349, 'b': 135, 'op': '+'}),
        dict(mode='say', prompt='Tell me the missing digits.', frame='The missing digits are ___ and ___.', correct_when='Says them (or holds up the digit cards): 3 · 6 · 436 + 236 = 672', tool={'k': 'base10', 'a': 436, 'b': 236, 'op': '+'}),
        dict(mode='point', prompt='Point to the additions with a total that ends in 0.', correct_when='Points to 317 + 203 = 520 and 425 + 165 = 590 (the ones make exactly 10). Not 134 + 754 = 888 or ...', tool={'k': 'base10', 'a': 317, 'b': 203, 'op': '+'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 136 + 457 with your number cards.', choices=[592, 593, 594], answer=593, correct_when='Shows 593 (number cards, arrow cards or base ten): 593', tool={'k': 'base10', 'a': 136, 'b': 457, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 28 + 43 with your number cards.', choices=[70, 71, 72], answer=71, correct_when='Shows 71 (the number cards): 71 · Yes: 8 + 3 = 11 ones', tool={'k': 'base10', 'a': 28, 'b': 43, 'op': '+'}),
    ],
})
