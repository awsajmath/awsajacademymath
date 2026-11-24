"""G1 · Related facts.
Sources: WRM Y2 Autumn Block 2 (Addition and subtraction) Step 3 teaching slides, worksheet, TA pre-teach, TA
worksheet, answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: ones cubes
beside tens rods (3 + 5 and 30 + 50), part-whole models in ones and in tens. CCSS test format added (1.OA.B.4):
“___ + 7 = 13 and 13 − 7 = ___”."""
import svg
from lessons import SBOX, BOX, choices, yes_no, _gd
from defs._g1_w10 import eq, eqs
from defs._g1_w09 import tens2
from defs._yb26 import finish, W, big, frame, ones2, coins_row, mc, tf_rows, nowrite

M = "−"
BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
PW = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}


def pair(a, b):
    """ones above, tens below: a + b and a tens + b tens."""
    return svg.stack(ones2(a, b, s=24), nowrite(tens2(a, b, s=12)), gap=16)


L = dict(
    id="G1_Related_facts", warm_h=30, check_h=46,
    tools=["bundles", "partwhole", "tenframe", "rekenrek", "hundred"],
    grade="Grade 1",
    title="Related facts",
    ican="I can use a fact I know to find a related fact with tens.",
    ccss="1.OA.B.4, 1.NBT.C.4, 1.NBT.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 3",
    warm_domains=["Add", "Money", "Place value", "Add tens"],
    warm=[],
    prereq=[
        dict(q=f'<p class="big">3 + 5 = {SBOX}</p>', a="8", slide="3 + 5 = ___"),
        dict(q=f'How many?<div class="vis">{svg.base10(4, 0)}</div><p class="big">{SBOX}</p>', a="40", slide="4 tens rods. How many?"),
        dict(q=f'<p class="big">8 {M} 3 = {SBOX}</p>', a="5", slide=f"8 {M} 3 = ___"),
    ],
    intro=dict(
        vocab=[("related facts", "facts that use the same pattern"), ("tens", "groups of 10"), ("fact family", "the facts for the same 3 numbers")],
        svg=pair(3, 5),
        rule="3 + 5 = 8, so 3 tens + 5 tens = 8 tens. 30 + 50 = 80. The ones fact tells us the tens fact.",
        stem="If ___ + ___ = ___, then ___ + ___ = ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 3 + 5. Then find 30 + 50.", svg=pair(3, 5), work=eqs("3 + 5 = {B}", "30 + 50 = {B}"), a="8 · 80",
             notes="DO: Point to the cubes: '3 ones and 5 ones make 8 ones.' Point to the rods: '3 tens and 5 tens make 8 tens. 8 tens is 80.' SAY: 'If 3 + 5 = 8, then 30 + 50 = 80.'"),
        dict(wide=True, prompt=f"Find 7 {M} 1. Then find 70 {M} 10.", svg=svg.stack(svg.part_whole(7, [1, None], r=30), svg.part_whole(70, [10, None], r=30), gap=12)
             if False else svg.side_by_side(svg.part_whole(7, [1, None], r=30), svg.part_whole(70, [10, None], r=30), gap=40),
             work=eqs(f"7 {M} 1 = {{B}}", f"70 {M} 10 = {{B}}"), a="6 · 60",
             notes="SAY: '7 take away 1 is 6. 7 tens take away 1 ten is 6 tens: 60.' Write 6 and 60 in the empty parts. It works for subtraction too."),
    ],
    wedo=[
        dict(prompt="Find the wholes.", svg=svg.side_by_side(svg.part_whole(None, [1, 7], r=26), svg.part_whole(None, [10, 70], r=26), gap=24),
             a="8 · 80", notes="Partner A says the ones fact: '1 + 7 = 8.' Partner B says the tens fact: '10 + 70 = 80.'"),
        dict(prompt="Find the missing numbers.", work=eqs("1 + 8 = {B}", "{B} + 10 = 90"), a="9 · 80",
             notes="ASK: '1 + 8 = 9. What is the tens fact?' (10 + 80 = 90.) 'Which number is missing?' Point to the ones fact for help."),
        dict(prompt="Complete. Use the same 3 numbers.", work=eqs("{B} + 7 = 13", f"13 {M} 7 = {{B}}"), a="6 · 6",
             notes=f"SAY: 'What goes with 7 to make 13? Count on: 8, 9, 10, 11, 12, 13. 6.' Then '13 {M} 7: the same 3 numbers, so 6.' Tests ask it this way."),
        dict(prompt="Mo says: “If 3 + 1 = 4, then 30 + 10 = 400 because there are 2 zeros.” Is Mo right?", work=yes_no() + eq("30 + 10 = {B}"),
             a="No. 3 tens + 1 ten = 4 tens = 40.",
             notes="ASK: 'How many tens? 3 tens and 1 ten. That is 4 tens: 40.' Build it with rods. 400 is far too big."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 4 + 2. Then find 40 + 20.", svg=pair(4, 2), work=eqs("4 + 2 = {B}", "40 + 20 = {B}"), a="6 · 60"),
        dict(stars=1, prompt="Use the first fact.", work=eqs(f"5 {M} 3 = 2", f"50 {M} 30 = {{B}}"), a="20"),
        dict(stars=1, prompt="Find the wholes.", svg=svg.side_by_side(svg.part_whole(None, [6, 2], r=26), svg.part_whole(None, [60, 20], r=26), gap=24), a="8 · 80"),
        dict(stars=2, prompt="Find the missing numbers.", work=eqs("{S} + 8 = 15", f"15 {M} 8 = {{S}}", "{S} + 9 = 12", f"12 {M} 9 = {{S}}"), a="7 · 7 · 3 · 3"),
        dict(stars=2, prompt="Find the missing numbers.", work=eqs(f"10 {M} 6 = {{S}}", f"{{S}} {M} 60 = 40", f"8 {M} 7 = {{S}}", f"80 {M} {{S}} = 10"), a="4 · 100 · 1 · 70"),
        dict(stars=2, prompt="Which fact is related to 4 + 5 = 9? Circle it.", work=mc(["40 + 50 = 90", "40 + 5 = 90", "4 + 50 = 90"]), a="a) 40 + 50 = 90"),
        dict(stars=3, prompt="True or false? Circle.", work=tf_rows("20 + 70 = 90", f"60 {M} 20 = 4", f"80 {M} 30 = 50"), a="True · False (60 − 20 = 40) · True"),
        dict(stars=3, work=True, multistep=True, prompt="Sara has 30 dates. Ali gives her 50 more. Then Sara eats 10. How many dates now?", a="70. 30 + 50 = 80, 80 − 10 = 70."),
    ],
    exit=[
        dict(wide=True, prompt="Find 6 + 3. Then find 60 + 30.", work=eqs("6 + 3 = {B}", "60 + 30 = {B}"), a="9 · 90"),
        dict(wide=True, prompt="Complete. Use the same 3 numbers.", work=eqs("{B} + 4 = 11", f"11 {M} 4 = {{B}}"), a="7 · 7"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 3 · Related facts"
L["guide_url"] = "https://drive.google.com/file/d/1bBAJrzmEptjUq9fT9smLlDxuIOsM1owk/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A fact with ones gives a related fact with tens: “If 3 + 5 = 8, then 30 + 50 = 80.”</p>
<div class="dnm"><b>Do not miss:</b> 3 tens + 5 tens = 8 tens = 80. Never “add zeros”: 30 + 10 is 40, not 400. The same 3 numbers make the add and subtract facts (___ + 7 = 13, so 13 − 7 = ___).</div>
<h4>Key model</h4><p>Cubes for ones beside tens rods for tens; part-whole models in ones and in tens.</p>
<h4>Avoid</h4><p>“Just add a zero” as a rule. Numbers past 100.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>3 + 5 = 8.</li><li>4 tens rods are 40.</li><li>8 − 3 = 5.</li></ul>
<div class="dnm"><b>Gate:</b> if students do not see 4 rods as 40, stay there. Run the TA pre-teach: build 3 + 5 with cubes, then with rods, and say both.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>related facts</b> = facts that use the same pattern</li><li><b>tens</b> = groups of 10</li><li><b>fact family</b> = the facts for the same 3 numbers</li></ul>
<h4>Teacher words</h4><ul><li>“What is the same? What is different?”</li><li>“How many tens? So what number?”</li><li>“If ___, then ___.”</li></ul>
<h4>Routine</h4><p>Ones fact, then tens fact. Say both with the stem.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>3 + 5 = 8 with cubes.</li><li>Swap each cube for a ten: 3 tens + 5 tens = 8 tens = 80.</li><li>Same for take away: 7 − 1 = 6, 70 − 10 = 60.</li></ol>
<h4>Watch for</h4><ul><li><b>30 + 50 = 8:</b> “8 what? 8 tens. 8 tens is 80.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the ones fact, B says the tens fact. Swap.</p>
<h4>Watch for</h4><ul><li><b>30 + 10 = 400:</b> “Count the tens: 3 and 1 make 4 tens. 4 tens is 40.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep tens rods and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: ones fact then tens fact, and the ___ + 7 = 13 pairs. Leave the dates story until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>6 + 3 = 9, 60 + 30 = 90. Shows: uses the ones fact for tens.</li><li>7 + 4 = 11, 11 − 4 = 7. Shows: links add and subtract.</li></ul>
<h4>Show call</h4><p>“If 2 + 6 = 8, what is 80 − 60? How do you know?” (20: 8 tens take away 6 tens is 2 tens.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“If ___ + ___ = ___, then ___ + ___ = ___.”</p><h4>Support</h4><p>Tens rods, cubes and a part-whole mat.</p>""",
}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we add 3 + 5.", steps=["Start at 5.", "Count on 3: 6, 7, 8."], tools=[{"k": "tenframe", "count": 3, "count2": 5}],
        point="Number bonds within 10.", say="“3 and 5 make ___.”", ell="Frame: “3 + 5 = ___.”", tier2="Count cubes.", watch="Writing 9. Response: “Count on from 5.”"),
    _gd(intro="In this problem we count tens rods.", steps=["Each rod is 10.", "Count in 10s: 10, 20, 30, 40."], tools=[BU(4)],
        point="Rods are tens: 4 tens is 40.", say="“Count in tens.”", ell="Frame: “4 tens is ___.”", tier2="Touch each rod.",
        watch="Writing 4. Response: “4 rods. Each is 10.”", stuck="Gate: if 4 rods is not 40, run the TA pre-teach first."),
    _gd(intro=f"In this problem we take away: 8 {M} 3.", steps=["Start at 8.", "Count back 3: 7, 6, 5."], tools=[{"k": "tenframe", "count": 8}],
        point="Subtraction within 10.", say="“8 take away 3.”", ell=f"Frame: “8 {M} 3 = ___.”", tier2="8 counters; take 3 away.", watch="Writing 11. Response: “Take away makes it smaller.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: related facts, tens and fact family.", point="A ones fact gives a tens fact because tens act like ones: 3 tens + 5 tens = 8 tens.",
                       ell="Pre-teach related facts, tens, fact family. Hold up a rod: “1 ten.”",
                       student="“If ___ + ___ = ___, then ___ + ___ = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build 3 + 5 with cubes, swap each cube for a rod, count in tens.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 3 + 5. Then we find 30 + 50.", steps=["Cubes: 3 + 5 = 8.", "Rods: 3 tens + 5 tens.", "8 tens = 80.", "If 3 + 5 = 8, then 30 + 50 = 80."],
        tools=[BU(3), BU(5)], point="3 tens + 5 tens = 8 tens, like 3 ones + 5 ones = 8 ones.", say="“What is the same? What is different?”",
        student="“If 3 + 5 = 8, then 30 + 50 = 80.”", ell="Point: “ones” for cubes, “tens” for rods.", tier2="Students swap each cube for a rod.",
        watch="Writing 8 for 30 + 50. Response: “8 tens. What number is 8 tens?”"),
    _gd(intro=f"In this problem we find 7 {M} 1. Then we find 70 {M} 10.", steps=[f"7 {M} 1 = 6.", "7 tens take away 1 ten.", "6 tens = 60."],
        tools=[PW(7, 1, "?"), PW(70, 10, "?")], point="Related facts work for take away too.", say="“7 tens take away 1 ten.”",
        student=f"“If 7 {M} 1 = 6, then 70 {M} 10 = 60.”", ell="Frame: “___ tens take away ___ ten is ___ tens.”", tier2="7 rods: take 1 away.",
        watch="Writing 69. Response: “Take away a whole ten.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the wholes. Ones, then tens.", steps=["1 + 7 = 8.", "10 + 70 = 80."], tools=[PW("?", 1, 7), PW("?", 10, 70)],
        point="The tens whole is 10 times the ones whole: 8 tens.", say="“Ones first. Then tens.”", student="“1 + 7 = 8, so 10 + 70 = 80.”",
        ell="Partners say the stem.", tier2="Rods on a part-whole mat.", watch="Writing 17 or 710. Response: “1 ten and 7 tens: 8 tens.”"),
    _gd(intro="In this problem we find the missing numbers.", steps=["1 + 8 = 9.", "Tens fact: 10 + 80 = 90.", "The missing number is 80."], tools=[BU(1), BU(8)],
        point="Use the ones fact to find the tens fact.", say="“What is the tens fact?”", student="“10 + 80 = 90.”", ell="Read with the stem.",
        tier2="Build 9 tens with rods.", watch="Writing 8. Response: “8 tens is 80.”"),
    _gd(intro="In this problem we find the same number twice: ___ + 7 = 13 and 13 − 7 = ___.", steps=["Count on from 7 to 13: 6.", "Same 3 numbers: 13, 7, 6.", f"13 {M} 7 = 6."],
        tools=[{"k": "tenframe", "count": 7, "count2": 6}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[7, 13, "+6"]]}],
        point="Subtraction is an unknown addend: 13 − 7 asks “7 + what = 13?”.", say="“What goes with 7 to make 13?”", student="“6 + 7 = 13, so 13 − 7 = 6.”",
        ell="Point to the same 3 numbers in both facts.", tier2="2 ten frames: 7 red, add yellow to 13.", watch="Writing 20 (adding 13 + 7). Response: “The whole is 13.”"),
    _gd(intro="In this problem we check Mo. Is 30 + 10 = 400?", steps=["3 tens + 1 ten = 4 tens.", "4 tens = 40.", "Circle No."], tools=[BU(3), BU(1)],
        point="Count tens, do not “add zeros”.", say="“How many tens?”", student="“Mo is wrong. 30 + 10 = 40.”", ell="Frame: “Mo is wrong because ___.”",
        tier2="Build with rods.", watch="Agreeing with Mo. Response: “Is 400 rods 4 tens?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find 4 + 2. Then 40 + 20.", steps=["Cubes: 4 + 2 = 6.", "Rods: 4 tens + 2 tens = 6 tens.", "6 tens = 60."], tools=[BU(4), BU(2)],
        point="★ Ones fact, then tens fact.", ell="Frame: “If 4 + 2 = 6, then 40 + 20 = ___.”", tier2="Rods on the table.",
        tell="“Count the tens.”", watch="Writing 6. Response: “6 tens is 60.”"),
    _gd(intro=f"In this problem we use 5 {M} 3 = 2.", steps=[f"5 {M} 3 = 2.", "5 tens take away 3 tens = 2 tens.", "2 tens = 20."], tools=[BU(5)],
        point="★ Take away tens.", ell="Frame: “5 tens take away 3 tens is ___ tens.”", tier2="5 rods: take 3 away.",
        tell="“Use the first fact.”", watch="Writing 2. Response: “2 tens is 20.”"),
    _gd(intro="In this problem we find 2 wholes.", steps=["6 + 2 = 8.", "60 + 20 = 80."], tools=[PW("?", 6, 2), PW("?", 60, 20)],
        point="★ Part-whole in ones and tens.", ell="Point: part, part, whole.", tier2="Rods on a part-whole mat.",
        tell="“Find the ones whole first.”", watch="Writing 620. Response: “6 tens and 2 tens.”"),
    _gd(intro="In this problem we find the same number twice. Tests ask it this way.", steps=["Count on from 8 to 15: 7.", "15 − 8 = 7.", "Count on from 9 to 12: 3.", "12 − 9 = 3."],
        tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 15}], point="★★ ___ + 8 = 15 and 15 − 8 = ___ use the same 3 numbers.",
        ell="Frame: “___ and 8 make 15.”", tier2="2 ten frames and counters.", tell="“The 2 boxes in a pair have the same answer.”",
        watch="Writing 23 (15 + 8). Response: “15 is the whole.”"),
    _gd(intro="In this problem we find missing numbers in take away facts.", steps=[f"10 {M} 6 = 4.", f"100 {M} 60 = 40.", f"8 {M} 7 = 1.", f"80 {M} 70 = 10."],
        tools=[BU(10)], point="★★ Related take away facts in tens.", ell="Read each fact aloud.", tier2="Cover a fact; use rods.",
        tell="“Look for the ones fact that helps.”", watch="Writing 46 for ___ − 60 = 40. Response: “40 + 60 = ?”"),
    _gd(intro="In this problem we choose the related fact. Tests ask it this way.", steps=["4 + 5 = 9.", "4 tens + 5 tens = 9 tens.", "Circle a) 40 + 50 = 90."],
        tools=[BU(4), BU(5)], point="★★ Both numbers become tens.", ell="Read each choice aloud.", tier2="Build each choice with rods.",
        tell="“Both numbers must be tens.”", watch="Choosing b) 40 + 5. Response: “Is 5 a ten?”"),
    _gd(intro="In this problem we decide true or false.", steps=["Cover the 0s: 2 + 7, 6 − 2, 8 − 3.", "Is the tens fact right?", "60 − 20 = 40, not 4."],
        tools=[BU(6)], point="★★★ Check tens facts.", ell="Teach “true” and “false”: thumbs up, thumbs down.", tier2="Build each with rods.",
        tell="“Read the answer as tens.”", watch="True for 60 − 20 = 4. Response: “4 tens is 40.”", reveals="Checks facts with tens. Skip if overloaded."),
    _gd(intro="In this problem we solve a story in 2 steps.", steps=["Step 1: 30 + 50 = 80.", "Step 2: 80 − 10 = 70.", "Write: Sara has 70 dates."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 80, "parts": [30, 50]}, BU(8)], point="★★★ 2 steps: add, then take away. Use the tens facts.",
        ell="Teach “gives” (add) and “eats” (take away). Act it out.", tier2="Rods: 3 and 5, then take 1 away.",
        tell="“2 steps. Write each step on the grid.”", watch="Stopping at 80. Response: “Then Sara eats 10.”", reveals="Two-step problem with tens. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find 6 + 3. Then 60 + 30.", steps=["6 + 3 = 9.", "60 + 30 = 90."], tools=[BU(6), BU(3)],
        point="Ones fact gives tens fact.", reveals="9 and 90. Students who write 9 twice need tomorrow's pre-teach.", ell="Read aloud.",
        tier2="Read aloud; allow rods.", watch="Writing 9 for 60 + 30. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we find the same number twice.", steps=["Count on from 4 to 11: 7.", "11 − 4 = 7."], tools=[{"k": "tenframe", "count": 4, "count2": 7}],
        point="Unknown addend and subtraction.", reveals="7 and 7. Links add and subtract.", ell="Read aloud.", tier2="Read aloud; allow counters.",
        watch="Writing 15. Note it for tomorrow."),
]): p["guide"] = g

finish(L, "In this lesson we will use a fact we know to find related facts with tens.",
       [W(big("9 + 1 ="), "10", "9 + 1 = ___", "Add", "fluency", calc=True),
        W(f'How much money?<div class="vis">{coins_row(4, 5, r=26)}</div><p class="big">{BOX} dirhams</p>', "20 dirhams", "How much money? 4 coins of 5 dh.", "Money", "last term"),
        W(f'Circle the <b>greater</b> number.{choices([39, 93])}', "93", "Circle the greater number: 39 or 93.", "Compare", "last month"),
        W(big("16 + 4 ="), "20", "16 + 4 = ___", "Add to the next 10", "last week", calc=True)],
       "add, money, compare, add to the next 10",
       "Read every box aloud. Let students point first. Help: a ten frame for 9 + 1; count the coins in 5s; compare the tens first; fill the ten for 16 + 4.",
       {})

L["youdo"][6], L["youdo"][7] = L["youdo"][7], L["youdo"][6]    # the 2-step story stays on the sheet (first ★★★), with its grid
# Extra Practice cap (2 pages): drop the second take-away list
del L["youdo"][4]
