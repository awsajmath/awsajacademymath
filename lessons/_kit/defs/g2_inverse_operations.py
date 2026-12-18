"""G2 · Inverse operations.
Sources: WRM Y3 Autumn Block 2 Step 21 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Simplified to 2-digit numbers for SPED/ELL; pictures redrawn as part-whole
models, bar models, arrow chains and number lines.
Year build yb23 (24 Nov): spaced 4-box warm-up (no US coins), fact families written as big number sentences beside a
bar model, shorter checks, the 2-step book problem flagged multi-step, student line, intro and tools on every problem."""
import svg
from lessons import BOX, SBOX, yes_no
from defs._yb18 import gd as _gd   # notes remember their fields (the yb23 upgrade adds intro and tools)
from defs._g2_mult import chain
from defs._g2_w09 import fam_grid, bm, nl, cards, frame, eqn, vis, pick, WR
YN = lambda t='Correct?': frame(t + ' ' + pick('Yes', 'No'))

PW = svg.part_whole
SP = " &nbsp;&nbsp;&nbsp; "


def fam(w):
    """four fact-family lines, all boxes, 2 per line."""
    return vis(fam_grid(rows=(("+",), ("+",), ("−",), ("−",))))


L = dict(
    id="G2_Inverse_operations", warm_h=30, check_h=46,
    tools=["numberline", "pv10", "counters", "hundred"],
    grade="Grade 2",
    title="Inverse operations",
    ican="I can use the inverse to check addition and subtraction.",
    ccss="2.NBT.B.7, 3.NBT.A.2",
    wrm="WRM Year 3 · Autumn Block 2 · Step 21",
    warm_domains=["Time", "Shapes", "Multiply", "Money"],
    warm=[
        dict(low=dict(q=f'Half past 4 is 4:{SBOX}', a="30", slide="Half past 4 is 4:___"),
             high=dict(q=f'Quarter to 6 is 5:{SBOX}', a="45", slide="Quarter to 6 is 5:___")),
        dict(low=dict(q=f'A hexagon has {SBOX} sides.', a="6", slide="A hexagon has ___ sides."),
             high=dict(q=f'A cube has {SBOX} vertices.', a="8", slide="A cube has ___ vertices.")),
        dict(low=dict(q=f'<p class="big">2 × 7 = {SBOX}</p>', a="14", slide="2 × 7 = ___"),
             high=dict(q=f'<p class="big">{SBOX} × 5 = 35</p>', a="7", slide="___ × 5 = 35")),
        dict(low=dict(q=f'<p class="big">4 coins of 10 dh = {SBOX} dirhams</p>', a="40", slide="4 coins of 10 dh = ___ dirhams"),
             high=dict(q=f'<p class="big">25 dh + 25 dh + 10 dh + 10 dh = {SBOX} dirhams</p>', a="70", slide="25 + 25 + 10 + 10 = ___ dirhams")),
    ],
    prereq=[
        dict(q=f'Find the whole.<div class="vis">{PW(None, [50, 3], r=28)}</div>', a="53", slide="The parts are 50 and 3. What is the whole?"),
        dict(q=f'<p class="big">5 + 8 = 13</p><p class="big">13 − 8 = {SBOX}</p>', a="5", slide="5 + 8 = 13, so 13 − 8 = ___"),
        dict(q=f'<p class="big">45 + 10 = 55</p><p class="big">55 − 10 = {SBOX}</p>', a="45", slide="45 + 10 = 55, so 55 − 10 = ___"),
    ],
    intro=dict(
        vocab=[("inverse", "the opposite: it undoes"), ("whole", "all of it"), ("part", "a piece of the whole")],
        svg=svg.side_by_side(bm(13, [5, 8], W=300), chain([45, 55, 45], ["+10", "−10"]), gap=40),
        rule="Subtraction undoes addition. Check an addition with a subtraction: whole − part = the other part.",
        stem="___ is the whole. ___ and ___ are the parts. The inverse of add is subtract.",
    ),
    ido=[
        dict(prompt="Write the fact family.", svg=WR(svg.side_by_side(bm(13, [5, 8], W=150), fam_grid(rows=(("+",), ("+",), ("−",), ("−",))), gap=22)),
             work="", a="5 + 8 = 13 · 8 + 5 = 13 · 13 − 5 = 8 · 13 − 8 = 5",
             notes="SAY: '13 is the whole. 5 and 8 are the parts.' Two additions: part + part = whole, either order. Two subtractions: whole − part = the other part. ASK: 'Where does the whole go in a subtraction?' (first)."),
        dict(prompt="39 + 43 = 82. Check it with subtraction.", svg=bm(82, [39, 43], W=340),
             work=eqn("82 − 39 = {B}") + eqn("82 − 43 = {B}") + frame(f'Is 39 + 43 = 82 correct? {BOX}'),
             a="43 · 39 · Yes, correct",
             notes="SAY: 'Do not do the same sum again. Use the inverse.' Take a part from the whole: 82 − 39. If we get 43, the addition was right. ASK: 'Is there another subtraction that checks it?' (82 − 43 = 39)."),
    ],
    wedo=[
        dict(prompt="Find the missing number. Use the inverse.", svg=bm(58, ["?", 25], W=320),
             work=eqn("{B} + 25 = 58") + eqn("58 − 25 = {B}"), a="33 + 25 = 58 · 58 − 25 = 33",
             notes="ASK: 'What do we know? The whole, 58, and a part, 25.' SAY: 'To find a part, take the other part from the whole: 58 − 25 = 33.' Check: 33 + 25 = 58."),
        dict(prompt="Ali says 64 − 21 = 33. Check with addition.", svg=PW(64, [21, None], r=32),
             work=frame("33 + 21 = " + BOX) + frame('Is Ali correct?' + " " + pick("Yes", "No")) + eqn("64 − 21 = {B}"),
             a="33 + 21 = 54, not 64. No. 64 − 21 = 43",
             notes="ASK: 'If 33 is right, what is 33 + 21?' (54.) 'Is that the whole?' (No.) SAY: 'So Ali made a mistake.' Work out 64 − 21 = 43. Check: 43 + 21 = 64."),
        dict(prompt="Check 50 − 15 = 35 on the number line.", svg=nl(30, 50, 4, labels=[30, 35, 40, 45, 50], jumps=[(35, 50, "+15")], W=430),
             work=frame("35 + 15 = " + BOX) + frame('Correct?' + " " + pick("Yes", "No")), a="35 + 15 = 50. Yes",
             notes="Start at 35. Jump on 15: 40, 45, 50. SAY: 'We landed on the whole, 50. So 50 − 15 = 35 is correct.'"),
        dict(prompt="Talal says 75 + 35 = 100. Check with subtraction.", svg=bm(100, [75, 35], W=340),
             work=frame("100 − 75 = " + BOX) + frame("Is Talal correct?" + " " + pick("Yes", "No")) + eqn("75 + 35 = {B}"),
             a="100 − 75 = 25, not 35. No. 75 + 35 = 110",
             notes="SAY: 'If Talal is right, 100 − 75 should be 35.' It is 25. ASK: 'Why does doing 75 + 35 again not help?' (The same mistake could happen again.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Write the fact family.", svg=WR(svg.side_by_side(bm(17, [9, 8], W=150), fam_grid(rows=(("+",), ("+",), ("−",), ("−",))), gap=22)),
             work="", a="9 + 8 = 17 · 8 + 9 = 17 · 17 − 9 = 8 · 17 − 8 = 9"),
        dict(stars=1, prompt="30 + 40 = 70. Write the two subtractions.", svg=bm(70, [30, 40], W=300),
             work=eqn("70 − {B} = {B}") + eqn("70 − {B} = {B}"), a="70 − 30 = 40 · 70 − 40 = 30"),
        dict(stars=1, prompt="Use the inverse.", svg="",
             work=eqn("26 + 10 = 36, so 36 − 10 = {B}") + eqn("48 − 20 = 28, so 28 + 20 = {B}"), a="26 · 48"),
        dict(stars=2, prompt="56 − 23 = 33. Check with addition.", svg=bm("?", [23, 33], W=300),
             work=frame("33 + 23 = " + BOX) + frame('Correct?' + " " + pick("Yes", "No")), a="56. Yes, correct"),
        dict(stars=2, prompt="Saad says 85 − 32 = 63. Check it. Fix it.", svg=PW(85, [32, None], r=32),
             work=frame("63 + 32 = " + BOX) + frame('Correct?' + " " + pick("Yes", "No")) + eqn("85 − 32 = {B}"), a="63 + 32 = 95, so No. 85 − 32 = 53"),
        dict(stars=2, prompt="Use the 3 numbers. Write the fact family.", svg=WR(svg.side_by_side(cards([24, 51, 75], w=64, h=50, per_row=1), fam_grid(rows=(("+",), ("+",), ("−",), ("−",))), gap=22)),
             work="", a="24 + 51 = 75 · 51 + 24 = 75 · 75 − 24 = 51 · 75 − 51 = 24"),
        dict(stars=3, prompt="Talal says 46 + 38 = 74. Check with subtraction. Fix it.", svg="",
             work=frame("74 − 46 = " + BOX) + frame('Correct?' + " " + pick("Yes", "No")) + eqn("46 + 38 = {B}"), a="74 − 46 = 28, not 38. No. 46 + 38 = 84"),
        dict(stars=3, prompt="Khadija's book has 90 pages. Khadija reads 35 pages, then 25 pages. How many pages are left? Check your answer.", svg="",
             work=eqn("90 − 35 = {B}") + eqn("{B} − 25 = {B}") + eqn("Check: {B} + 25 + 35 = 90"), a="55 · 30 pages left · 30 + 25 + 35 = 90"),
    ],
    exit=[
        dict(wide=True, prompt="Write the fact family.",
             work=vis(WR(svg.side_by_side(bm(45, [32, 13], W=150), fam_grid(rows=(("+",), ("+",), ("−",), ("−",))), gap=22))), a="32 + 13 = 45 · 13 + 32 = 45 · 45 − 32 = 13 · 45 − 13 = 32"),
        dict(wide=True, prompt="Laith says 50 − 28 = 22. Write an addition to check.",
             work=eqn("{B} + {B} = {B}") + frame("Is Laith correct?" + " " + pick("Yes", "No")), a="22 + 28 = 50. Yes"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 21 · Inverse operations"
L["guide_url"] = "https://drive.google.com/file/d/1_bdxlarrXWPIYQ2KA-mOeo6HAnDhR8JI/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Addition and subtraction undo each other, so we check one with the other: “The inverse of add is subtract.”</p>
<div class="dnm"><b>Do not miss:</b> a check uses the INVERSE, not the same sum again. Always take a part from the whole.</div>
<h4>Key model</h4><p>Part-whole and bar models: whole on top, parts below; the fact family.</p>
<h4>Avoid</h4><p>Subtracting a part from a part. Redoing the same calculation as a “check”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, shapes, multiply, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a whole from parts.</li><li>A related fact (5 + 8 = 13, so 13 − 8).</li><li>+10 then −10.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot find a missing part or whole, run the instructional assistant pre-teach (50 and 3, then missing parts) before fact families.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inverse</b> = the opposite, it undoes</li><li><b>whole</b> = all of it</li><li><b>part</b> = a piece of the whole</li></ul>
<h4>Teacher words</h4><ul><li>“What are the parts? What is the whole?”</li><li>“What is the inverse of add?”</li><li>“How can you check without doing the same sum again?”</li></ul>
<h4>Routine</h4><p>Read it, label the bar, say the parts and whole, write the facts, check.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>+10 then −10: back to the start.</li><li>Name the whole and parts.</li><li>Write 2 additions and 2 subtractions.</li><li>Check an addition with a subtraction.</li></ol>
<h4>Watch for</h4><ul><li><b>Mixes whole and part:</b> “Point to the whole. Now the two parts.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A points to the whole, B to the parts; both say “whole − part = other part”.</p>
<h4>Watch for</h4><ul><li><b>Checks by redoing the sum:</b> “Repeating can repeat the mistake. Use the inverse.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep bar model strips and counters out.</p>
<h4>Skip if overloaded</h4><p>Protect: fact family from one model, check an addition with a subtraction. Leave the ★★★ problems until the check is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Fact family for 32, 13, 45. Shows: all four facts from one model.</li><li>22 + 28 = 50. Shows: checks with the inverse.</li></ul>
<h4>Show call</h4><p>Show a wrong subtraction. “How can we check it? Which addition?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“If ___ is the whole and ___ is a part, then ___ is the other part.” “The inverse of add is subtract.”</p><h4>Support</h4><p>Bar model strips, part-whole mats and base 10.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning.", tier2="Read the questions aloud.")
L["learn_guide"] = _gd(point="Add and subtract undo each other.",
                       ell="Pre-teach: inverse, whole, part. Gesture: walk forward (add), walk back (subtract).",
                       student="“The inverse of add is subtract.” Choral, partner, alone.",
                       tier2="Keep one bar model visible all lesson: whole on top, parts below.")
for p, g in zip(L["prereq"], [
    _gd(point="Parts make the whole.", say="“50 and 3. What is the whole?”",
        ell="Frame: “The whole is ___.”",
        tier2="Build 5 tens and 3 ones.",
        watch="Writing 8 (5 + 3). Response: “50 is 5 tens. 50 and 3 is 53.”",
        stuck="Gate: if parts and wholes are not secure, run the instructional assistant pre-teach first."),
    _gd(point="One fact gives a related fact.", say="“5 + 8 = 13. So 13 − 8 = ?”",
        ell="Frame: “13 take away 8 is ___.”",
        tier2="13 counters: 5 red, 8 blue. Take the blue away.",
        watch="Writing 21 (adding). Response: “It is take away. Start at 13.”"),
    _gd(point="− 10 undoes + 10.", say="“We added 10. Now take 10 away.”",
        ell="Frame: “We are back at ___.”",
        tier2="Jump on a hundred square: down 1 row, up 1 row.",
        watch="Writing 65. Response: “Take away 10. Go back.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="One model, four facts.", say="“Two additions. Two subtractions. Whole first.”",
        student="“13 is the whole. 5 and 8 are the parts.”",
        ell="Point to the whole, then each part, then speak.",
        tier2="Cover a part to show each subtraction.",
        steps="1. Name the whole. 2. Write part + part both ways. 3. Write whole − part both ways.",
        watch="Writing 8 − 5 = 3. Response: “Subtract from the whole, not a part.”"),
    _gd(point="Check with the inverse, not the same sum.", say="“Take a part from the whole. Do we get the other part?”",
        student="“82 − 39 = 43, so 39 + 43 = 82 is correct.”",
        ell="Frame: “It is correct because ___.”",
        tier2="Use base 10 for 82 − 39.",
        watch="Doing 39 + 43 again. Response: “That could repeat a mistake. Use a subtraction.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Find a missing part with the inverse.", say="“We know the whole and a part. Whole − part.”",
        student="“58 − 25 = 33, so the missing part is 33.”",
        ell="Frame: “The missing part is ___.” Point to the ? first.",
        tier2="Build 58 with base 10; take 25 away.",
        watch="Adding 58 + 25 = 83. Response: “58 is the whole. A part is smaller. Subtract.”"),
    _gd(point="An addition shows a subtraction is wrong.", say="“If 33 is right, 33 + 21 must be 64.”",
        student="“33 + 21 = 54, not 64. So it is wrong.”",
        ell="Frame: “Ali is not correct because ___.”",
        tier2="Build 33 and 21 with base 10 and count.",
        watch="Saying correct because 33 looks close. Response: “Check: is 33 + 21 the whole?”"),
    _gd(point="Jump on to check a subtraction.", say="“Start at 35. Jump 15. Where do we land?”",
        ell="Frame: “We land on ___.”",
        tier2="Jump in 5s with a finger: 40, 45, 50.",
        watch="Starting at 30. Response: “Put your finger on 35 first.”"),
    _gd(point="Spot a wrong addition with subtraction.", say="“100 − 75 should be 35. Is it?”",
        student="“100 − 75 = 25, so Talal is wrong.”",
        ell="Frame: “Talal is wrong. The answer is ___.”",
        tier2="Count on from 75 to 100 on a number line.",
        watch="Redoing 75 + 35 and getting 100. Response: “Use the inverse: 100 − 75.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Fact family from a part-whole model.",
        steps="1. Find the whole: 17. 2. Write 2 additions. 3. Write 2 subtractions, 17 first.",
        tell="“Every subtraction starts with 17.”",
        ell="Frame: “17 − ___ = ___.”",
        tier2="17 counters on a part-whole mat.",
        watch="Writing 9 − 8 = 1. Response: “Start with the whole.”"),
    _gd(point="Two subtractions check one addition.",
        steps="1. Start with the whole: 70. 2. Take away 30. 3. Then take away 40.",
        tell="“Both subtractions start with 70.”",
        ell="Frame: “70 is the whole.”",
        tier2="Cover a part with your finger for each subtraction.",
        watch="Writing 40 − 30 = 10. Response: “Subtract from 70.”"),
    _gd(point="The inverse gets you back to the start.",
        steps="1. Read the first fact. 2. Undo it. 3. Write the start number.",
        tell="“The answer is a number you can already see.”",
        ell="Frame: “It undoes, so it is ___.”",
        tier2="Jump on a hundred square.",
        watch="Writing 46 for 36 − 10. Response: “Take away. Go back 10.”"),
    _gd(point="Check a subtraction with addition.",
        steps="1. Add the two parts. 2. Is it the whole? 3. Circle Yes or No.",
        tell="“Add the answer and the part you took away.”",
        ell="Frame: “It is correct because ___ + ___ = 56.”",
        tier2="Base 10 for 33 + 23.",
        watch="Adding 56 + 23. Response: “Add the two parts, not the whole.”"),
    _gd(point="Find and fix a mistake.",
        steps="1. Add 63 + 32. 2. Is it 85? 3. If not, work out 85 − 32.",
        tell="“If the parts do not make 85, the answer is wrong.”",
        ell="Frame: “Saad is not correct. 85 − 32 = ___.”",
        tier2="Build 85 and take away 32 with base 10.",
        watch="Fixing to 63 again. Response: “Take 3 tens and 2 ones from 85.”"),
    _gd(point="Find the whole from 3 numbers.",
        steps="1. Circle the biggest: the whole. 2. Write 2 additions. 3. Write 2 subtractions.",
        tell="“The biggest number is the whole.”",
        ell="Frame: “75 is the whole because it is the biggest.”",
        tier2="Draw a bar first and label it.",
        watch="Writing 24 + 75. Response: “Which number is the whole?”"),
    _gd(point="Check an addition with a subtraction; fix it.",
        steps="1. 74 − 46. 2. Is it 38? 3. If not, add 46 + 38 again carefully.",
        tell="“Use the whole and a part: 74 − 46.”",
        ell="Frame: “Talal is wrong. 46 + 38 = ___.”",
        tier2="Base 10 to add 46 + 38.",
        watch="Writing 74 − 38 − 46. Response: “One subtraction: whole − part.”",
        reveals="Whether the inverse can find an error."),
    _gd(point="Two subtractions, then an addition check.",
        steps="1. 90 − 35. 2. Then − 25. 3. Check: add the 3 parts back to 90.",
        tell="“Read the question: how many are LEFT?”",
        ell="Pre-teach “pages left”. Frame: “There are ___ pages left.”",
        tier2="Draw a bar of 90 split into 35, 25 and ?.",
        watch="Adding 35 + 25 = 60 and stopping. Response: “That is pages read. How many left?”",
        reveals="Plans steps and checks with the inverse."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Four facts from one model.",
        ell="Frame: “45 is the whole.”",
        tier2="Allow a part-whole mat and counters.",
        watch="Writing 32 − 13. Response: “Start with the whole.”",
        reveals="Builds all four facts from one model."),
    _gd(point="Check with the inverse.",
        ell="Frame: “22 + 28 = ___, so Laith is ___.”",
        tier2="Give the forced choice: “22 + 28 or 50 − 28 again?”",
        watch="Writing 50 − 28 = 22 again. Response: “Use an addition: part + part.”",
        reveals="Checks with the inverse, not a redo."),
]): p["guide"] = g

# ---------- Year build yb23 (24 Nov): compact problems (page cap 5), spaced warm-up, intro / tools ----------
from defs._yb18 import upgrade as _up, calc as _calc, Wm as _Wm, wq as _wq, big as _big
from lessons import coins_svg as _coins

FAM = eqn("{B} + {B} = {B}") + eqn("{B} + {B} = {B}") + eqn("{B} − {B} = {B}") + eqn("{B} − {B} = {B}")
L["ido"][1].update(work=eqn("82 − 39 = {B}") + frame("Is 39 + 43 = 82 correct? " + pick("Yes", "No")), a="43, so Yes, correct (82 − 43 = 39 also checks it)")
L["wedo"][1].update(work=frame("33 + 21 = " + BOX) + frame("Is Ali correct? " + pick("Yes", "No")), a="33 + 21 = 54, not 64. No. (64 − 21 = 43)")
L["wedo"][3].update(work=frame("100 − 75 = " + BOX) + frame("Is Talal correct? " + pick("Yes", "No")), a="100 − 75 = 25, not 35. No. (75 + 35 = 110)")
L["youdo"][0].update(svg=bm(17, [9, 8], W=300), work=FAM)
L["youdo"][5].update(svg=cards([24, 51, 75], w=80, h=60), work=FAM)
L["youdo"][6].update(work=frame("74 − 46 = " + BOX) + frame("Is Talal correct? " + pick("Yes", "No")), a="74 − 46 = 28, not 38. No. (46 + 38 = 84)")
L["youdo"][7].update(multistep=True, work=eqn("{B} pages left"), a="90 − 35 = 55 · 55 − 25 = 30 pages left · Check: 30 + 25 + 35 = 90")
L["exit"][0].update(svg=bm(45, [32, 13], W=300), work=FAM)

WARM4 = [
    _calc("14 − 6 =", "8", "Subtraction", "fluency"),
    _Wm(_big("100 − {B} = 64"), "36", "100 − ___ = 64", "Complements to 100", "last week"),
    _Wm(_big("4 hundreds and 7 ones = {B}"), "407", "4 hundreds and 7 ones = ___", "Place value", "last month"),
    _Wm(_wq("How many dirhams?", _coins([25, 25, 10], grade="Grade 2"), "{B} dirhams"), "60", "25 dh, 25 dh and 10 dh. How many dirhams?", "Money", "last term"),
]
BMT = lambda w, a, b: {"k": "barmodel", "mode": "partwhole", "whole": w, "parts": [a, b]}
PWT = lambda w, a, b: {"k": "partwhole", "whole": w, "parts": [a, b]}
_up(L, {
    "prereq": [dict(intro="In this problem we find the whole from 2 parts.", tools=[PWT(53, 50, 3)]),
               dict(intro="In this problem we use a fact we know.", tools=[BMT(13, 5, 8)]),
               dict(intro="In this problem we undo + 10.", tools=[{"k": "numberline", "from": 40, "to": 60, "jumps": [[45, 55, "+10"], [55, 45, "−10"]]}])],
    "ido": [dict(intro="In this problem we write a fact family.", tools=[BMT(13, 5, 8)]),
            dict(intro="In this problem we check an addition with a subtraction.", steps=["The whole is 82.", "Take a part away: 82 − 39 = 43.", "43 is the other part: correct."], tools=[BMT(82, 39, 43)])],
    "wedo": [dict(intro="In this problem a part is missing.", tools=[BMT(58, 33, 25)]),
             dict(intro="In this problem we check Ali's subtraction.", steps=["Add the parts: 33 + 21 = 54.", "54 is not the whole 64.", "Ali is not correct."], tools=[PWT(64, 21, 43)]),
             dict(intro="In this problem we check on a number line.", tools=[{"k": "numberline", "from": 30, "to": 50, "jumps": [[35, 50, "+15"]]}]),
             dict(intro="In this problem we check Talal's addition.", steps=["Take a part from the whole: 100 − 75 = 25.", "Talal's other part is 35, not 25.", "Talal is not correct."], tools=[BMT(110, 75, 35)])],
    "youdo": [dict(intro="In this problem we write a fact family for 9, 8 and 17.", tools=[BMT(17, 9, 8)]),
              dict(intro="In this problem we write 2 subtractions.", tools=[BMT(70, 30, 40)]),
              dict(intro="In this problem we use the inverse.", tools=[{"k": "numberline", "from": 20, "to": 40, "jumps": [[26, 36, "+10"], [36, 26, "−10"]]}]),
              dict(intro="In this problem we check a subtraction.", tools=[BMT(56, 23, 33)]),
              dict(intro="In this problem we check and fix Saad's answer.", tools=[PWT(85, 32, 53)]),
              dict(intro="In this problem we use 3 numbers.", tools=[BMT(75, 24, 51)]),
              dict(intro="In this problem we check and fix Talal's answer.", tools=[BMT(84, 46, 38)]),
              dict(intro="In this problem Khadija reads a book.", tools=[{"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, 25, 30]}])],
    "exit": [dict(intro="In this problem we write a fact family.", steps=["2 additions: 32 + 13, 13 + 32.", "2 subtractions: 45 − 32, 45 − 13."], tools=[BMT(45, 32, 13)]),
             dict(intro="In this problem we check Laith's subtraction.", steps=["Add: 22 + 28 = 50.", "50 is the whole: Yes."], tools=[BMT(50, 22, 28)])],
}, WARM4, "In this lesson we will check addition with subtraction, and subtraction with addition. They undo each other.",
   "Count back from 14 on a number line; jump to 70 then to 100; build 407 with base 10; count the coins in 25s, then 10s.",
   learn=dict(intro="In this part we learn 3 words: inverse, whole, part.",
              point="Addition puts the parts together to make the whole; subtraction takes a part away from the whole. Each one undoes the other, so one can check the other."))
L["ido"][0].update(svg=bm(13, [5, 8], W=300), work=FAM)
L["wedo"].pop(2)        # yb23: the number-line check moves out to keep the sheet at 5 pages (the same idea is in We Do 2 and 4)
L["exit"][0].update(prompt="Write 2 subtractions for the bar.", work=eqn("{B} − {B} = {B}") + eqn("{B} − {B} = {B}"), a="45 − 32 = 13 · 45 − 13 = 32")
L["youdo"][2]["stars"] = 2
L["wedo"].pop(1)        # yb23: Ali's check moves out (Saad's check in You Do practices the same) to keep the sheet at 5 pages
L["youdo"][6]["multistep"] = False
L["youdo"].pop(1)       # yb23: "30 + 40 = 70, write the 2 subtractions" is the exit ticket's skill; moved out for the 5-page cap
L["youdo"][5].update(work=frame("Check: 74 − 46 = " + BOX) + frame("Is Talal correct? " + pick("Yes", "No")), calc=False)
L["youdo"][1].update(prompt="26 + 10 = 36. Use the inverse.", work=eqn("36 − 10 = {B}"), a="26")
_p = L["youdo"].pop(2); _p["stars"] = 3; L["youdo"].insert(4, _p)   # yb23: the 56 − 23 check as the first ★★★ (page cap)
L["guide"]["Exit"] = L["guide"]["Exit"].replace("Fact family for 32, 13, 45. Shows: all four facts from one model.",
                                                "45 − 32 = 13 and 45 − 13 = 32. Shows: whole − part = the other part.")
L["ido"][0]["wide"] = True
L["ido"][1]["wide"] = True
L["youdo"][0]["wide"] = True
L["youdo"][3]["wide"] = True


# ---------------------------------------------------------------- 26 Nov: support cards, warm-up guides (def-only)
from lessons import _gd as _gd_s


class _Gs(str):
    pass


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _G(**kw):
    g = _Gs(_gd_s(**kw)); g.kw = kw
    return g


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide")
            kw = dict(getattr(g, "kw", None) or {})
            if kw:
                kw["support"] = s
                p["guide"] = _G(**kw)
            else:                                   # an older note string: add the card after it
                assert g, (L["id"], sec, "no guide")
                p["guide"] = str(g) + _gd_s(support=s)


def _pw(w, a, b, say, extra=None, steps=None):
    """support card: one part-whole fact with cubes and a bar."""
    return _S(steps or [f"Build the whole, {w}, with rods and cubes.", f"Split it into {a} and {b}.", f"Put them back together: {w} again."],
              [f"Draw a bar: {w} on top, {a} and {b} below.", f"Cover {a}: the rest is {b}."], say, [BMT(w, a, b), PWT(w, a, b)], extra)


L["warm4_guides"] = [
    _G(intro="In this box we take 6 from 14.", steps=["Take 4 to get to 10.", "Take 2 more: 8.", "Write 8."],
       point="We take 6 in 2 parts so we stop at 10 first: 14 − 4 = 10, 10 − 2 = 8.", ell="Frame: “14 − 6 = ___.”", tier2="2 ten frames with 14 counters.",
       watch="Writing 12 (14 − 2). Response: “Take away 6 in all.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}],
       support=_S(["Put 14 counters on 2 ten frames.", "Take 4 from the second frame.", "Take 2 from the first: 8 left."], ["Draw a line 8 to 14.", "Jump −4 to 10, then −2 to 8."],
                  "“Back to 10 first.”", [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}])),
    _G(intro="In this box we find the missing number.", steps=["Count on from 64 to 70: 6.", "Count on from 70 to 100: 30.", "6 + 30 = 36."],
       point="100 − ___ = 64 means 64 and the missing part make 100.", ell="Frame: “100 − ___ = 64.”", tier2="A hundred square or number line.",
       watch="Writing 46. Response: “Check: 64 + 46 is 110.”", tools=[{"k": "numberline", "from": 60, "to": 100, "step": 10, "jumps": [[64, 70, "+6"], [70, 100, "+30"]]}],
       support=_S(["Build 64 with rods and cubes.", "Add cubes to make 70: 6.", "Add rods to make 100: 3 rods.", "6 cubes and 3 rods: 36."],
                  ["Draw a bar: 100 split into 64 and ?.", "Count on from 64 to 100."], "“64 and 36 make 100.”",
                  [{"k": "hundred", "shade": list(range(1, 65))}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [64, "?"]}])),
    _G(intro="In this box we write 4 hundreds and 7 ones.", steps=["4 hundreds: write 4.", "0 tens: write 0.", "7 ones: write 7. 407."],
       point="There are no tens, so the tens digit is 0 to keep the 4 in the hundreds place.", ell="Frame: “4 hundreds and 7 ones is ___.”", tier2="Place value chart.",
       watch="Writing 47. Response: “Where are the hundreds? Hold the tens place with 0.”", tools=[{"k": "pvchart", "digits": 407}],
       support=_S(["Put 4 flats and 7 cubes on a chart.", "The tens column is empty: write 0."], ["Draw H | T | O. Write 4, 0, 7."], "“0 holds the tens place.”",
                  [{"k": "pvchart", "digits": 407}])),
    _G(intro="In this box we count the coins.", steps=["25 and 25 is 50.", "50 and 10 is 60.", "Write 60."],
       point="2 coins of 25 dh make 50, then 10 more.", ell="Frame: “There are ___ dirhams.”", tier2="Coin circles.",
       watch="Writing 3. Response: “Count the dirhams on the coins.”", tools=[{"k": "coins", "coins": [25, 25, 10]}],
       support=_S(["Lay the 3 coin circles.", "Count: 25, 50, 60."], ["Draw a line 0 to 60. Jump +25, +25, +10."], "“Count the dirhams.”", [{"k": "coins", "coins": [25, 25, 10]}])),
]

_add_support(L, {
    "prereq": [_pw(53, 50, 3, "“5 tens and 3 ones make 53.”", steps=["Put 5 rods and 3 cubes.", "Push them together: 53."]),
               _pw(13, 5, 8, "“5 and 8 make 13, so 13 take away 8 is 5.”", steps=["Make 13: 5 red and 8 blue cubes.", "Take the 8 blue away.", "5 red are left."]),
               _S(["Show 45 with rods and cubes.", "Add 1 rod: 55.", "Take the rod away again: 45."], ["Draw a line 40 to 60.", "Jump +10 to 55, then −10 back to 45."],
                  "“Taking 10 away undoes adding 10.”", [{"k": "numberline", "from": 40, "to": 60, "jumps": [[45, 55, "+10"], [55, 45, "−10"]]}, {"k": "bundles", "tens": 4, "ones": 5}])],
    "ido": [_pw(13, 5, 8, "“1 whole, 2 parts, 4 facts.”", steps=["Make 13: 5 red and 8 blue cubes.", "Join them: 5 + 8 and 8 + 5.", "Take red away: 8. Take blue away: 5."]),
            _pw(82, 39, 43, "“Take a part from the whole. If the other part is left, the addition is right.”",
                steps=["Build 82 with rods and cubes.", "Take away 39 (swap a rod for 10 cubes).", "Count what is left: 43. It matches."])],
    "wedo": [_pw(58, 33, 25, "“We know the whole and a part. Whole take away part.”", steps=["Build 58.", "Take away 25.", "Count what is left: 33."]),
             _S(["Build 100: 10 rods.", "Take away 75: 7 rods and 5 cubes (swap a rod).", "25 is left, not 35."], ["Draw a bar: 100 split into 75 and ?.", "Count on from 75 to 100: 25."],
                "“If 75 + 35 were 100, then 100 − 75 would be 35. It is 25.”", [BMT(100, 75, "?"), {"k": "numberline", "from": 70, "to": 110, "step": 5, "jumps": [[75, 100, "+25"]]}])],
    "youdo": [_pw(17, 9, 8, "“17 is the whole. Every subtraction starts with 17.”", steps=["Make 17: 9 red and 8 blue cubes.", "Join them both ways.", "Take each color away."]),
              _S(["Build 26. Add 1 rod: 36.", "Take the rod away: back to 26."], ["Draw a line 20 to 40.", "Jump +10, then −10 back."], "“Subtracting 10 undoes adding 10.”",
                 [{"k": "numberline", "from": 20, "to": 40, "jumps": [[26, 36, "+10"], [36, 26, "−10"]]}, {"k": "bundles", "tens": 2, "ones": 6}]),
              _pw(85, 32, 53, "“63 and 32 make 95, not 85, so 63 is wrong.”", steps=["Build 63 and 32. Join them: 95.", "95 is not 85: wrong.", "Build 85. Take away 32: 53."]),
              _pw(75, 24, 51, "“The biggest number is the whole.”", steps=["Write 24, 51, 75 on cards.", "Put the biggest card on top: the whole.", "Make 2 + facts and 2 − facts with the cards."]),
              _pw(56, 23, 33, "“The 2 parts must make the whole.”", steps=["Build 33 and 23.", "Join them and count: 56.", "56 is the whole: correct."]),
              _pw(84, 46, 38, "“Whole − part should give the other part.”", steps=["Build 74. Take away 46: 28.", "28 is not 38: wrong.", "Build 46 and 38. Join: 84."]),
              _S(["Make 90 with 9 rods.", "Take away 35, then 25.", "Count what is left: 30."], ["Draw a bar of 90: 35, 25 and ?.", "35 + 25 = 60 read. 90 − 60 = 30."],
                 "“Pages left: take away both amounts. Check by adding back.”", [{"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, 25, "?"]}])],
    "exit": [_pw(45, 32, 13, "“Whole take away a part gives the other part.”", steps=["Build 45.", "Take away 32: 13. Put it back.", "Take away 13: 32."]),
             _pw(50, 22, 28, "“22 and 28 make 50, so Laith is right.”", steps=["Build 22 and 28.", "Join them: 50.", "50 is the whole: correct."])],
})

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The part-whole model (fact family) first, then the bar model, then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}],
        [{"k": "numberline", "from": 60, "to": 100, "step": 10, "jumps": [[64, 70, "+6"], [70, 100, "+30"]]}, {"k": "hundred", "shade": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64]}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [64, "?"]}],
        [{"k": "pvchart", "digits": 407}, {"k": "base10", "a": 407, "op": "show"}, {"k": "arrowcards", "n": 407, "split": True}],
        [{"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 53, "parts": [50, 3]}, {"k": "barmodel", "mode": "partwhole", "whole": 53, "parts": [50, 3]}, {"k": "factfamily", "whole": 53, "parts": [50, 3]}],
        [{"k": "partwhole", "whole": 13, "parts": [5, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [5, 8]}, {"k": "factfamily", "whole": 13, "parts": [5, 8]}],
        [{"k": "numberline", "from": 40, "to": 60, "jumps": [[45, 55, "+10"], [55, 45, "−10"]]}, {"k": "bundles", "tens": 4, "ones": 5}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 13, "parts": [5, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [5, 8]}, {"k": "factfamily", "whole": 13, "parts": [5, 8]}],
        [{"k": "partwhole", "whole": 82, "parts": [39, 43]}, {"k": "barmodel", "mode": "partwhole", "whole": 82, "parts": [39, 43]}, {"k": "factfamily", "whole": 82, "parts": [39, 43]}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 58, "parts": [33, 25]}, {"k": "barmodel", "mode": "partwhole", "whole": 58, "parts": [33, 25]}, {"k": "factfamily", "whole": 58, "parts": [33, 25]}],
        [{"k": "partwhole", "whole": 110, "parts": [75, 35]}, {"k": "barmodel", "mode": "partwhole", "whole": 110, "parts": [75, 35]}, {"k": "numberline", "from": 70, "to": 110, "step": 5, "jumps": [[75, 100, "+25"]]}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 17, "parts": [9, 8]}, {"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [9, 8]}, {"k": "factfamily", "whole": 17, "parts": [9, 8]}],
        [{"k": "numberline", "from": 20, "to": 40, "jumps": [[26, 36, "+10"], [36, 26, "−10"]]}, {"k": "bundles", "tens": 2, "ones": 6}],
        [{"k": "partwhole", "whole": 85, "parts": [32, 53]}, {"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [32, 53]}, {"k": "factfamily", "whole": 85, "parts": [32, 53]}],
        [{"k": "partwhole", "whole": 75, "parts": [24, 51]}, {"k": "barmodel", "mode": "partwhole", "whole": 75, "parts": [24, 51]}, {"k": "factfamily", "whole": 75, "parts": [24, 51]}],
        [{"k": "partwhole", "whole": 56, "parts": [23, 33]}, {"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [23, 33]}, {"k": "factfamily", "whole": 56, "parts": [23, 33]}],
        [{"k": "partwhole", "whole": 84, "parts": [46, 38]}, {"k": "barmodel", "mode": "partwhole", "whole": 84, "parts": [46, 38]}, {"k": "factfamily", "whole": 84, "parts": [46, 38]}],
        [{"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, 25, 30]}, {"k": "barbuilder", "story": "Khadija's book has 90 pages. Khadija reads 35 pages, then 25 pages. How many pages are left? Check your answer.", "target": {"mode": "partwhole", "whole": 90, "parts": [35, 25, 30]}}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 45, "parts": [32, 13]}, {"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [32, 13]}, {"k": "factfamily", "whole": 45, "parts": [32, 13]}],
        [{"k": "partwhole", "whole": 50, "parts": [22, 28]}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [22, 28]}, {"k": "factfamily", "whole": 50, "parts": [22, 28]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 6, "to": 14, "step": 1, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ([{"k": "base10", "a": 64, "b": 36, "op": "+"}, {"k": "bundles", "tens": 6, "ones": 4}], {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [64, "?"]}),
        ([{"k": "base10", "a": 407, "op": "show"}, {"k": "pvchart", "digits": 407}], {"k": "pvchart", "digits": 407}),
        ({"k": "coins", "coins": [25, 25, 10]}, {"k": "numberline", "from": 25, "to": 60, "step": 5, "labels": [25, 50, 60], "jumps": [[25, 50, "+25"], [50, 60, "+10"]]}),
    ],
    "prereq": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 53, "parts": [50, 3]}, {"k": "partwhole", "whole": 53, "parts": [50, 3]}),
        ([{"k": "partmat", "whole": 13, "parts": [5, 8], "start": "whole"}, {"k": "partwhole", "whole": 13, "parts": [5, 8]}], {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [5, 8]}),
        ({"k": "bundles", "tens": 4, "ones": 5}, {"k": "numberline", "from": 40, "to": 60, "jumps": [[45, 55, "+10"], [55, 45, "−10"]]}),
    ],
    "ido": [
        ([{"k": "partmat", "whole": 13, "parts": [5, 8], "start": "whole"}, {"k": "partwhole", "whole": 13, "parts": [5, 8]}], {"k": "barmodel", "mode": "partwhole", "whole": 13, "parts": [5, 8]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 82, "parts": [39, 43]}, {"k": "partwhole", "whole": 82, "parts": [39, 43]}),
    ],
    "wedo": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 58, "parts": [33, 25]}, {"k": "partwhole", "whole": 58, "parts": [33, 25]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [75, "?"]}, {"k": "numberline", "from": 70, "to": 110, "step": 5, "jumps": [[75, 100, "+25"]]}),
    ],
    "youdo": [
        ([{"k": "partmat", "whole": 17, "parts": [9, 8], "start": "whole"}, {"k": "partwhole", "whole": 17, "parts": [9, 8]}], {"k": "barmodel", "mode": "partwhole", "whole": 17, "parts": [9, 8]}),
        ({"k": "bundles", "tens": 2, "ones": 6}, {"k": "numberline", "from": 20, "to": 40, "jumps": [[26, 36, "+10"], [36, 26, "−10"]]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 85, "parts": [32, 53]}, {"k": "partwhole", "whole": 85, "parts": [32, 53]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 75, "parts": [24, 51]}, {"k": "partwhole", "whole": 75, "parts": [24, 51]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 56, "parts": [23, 33]}, {"k": "partwhole", "whole": 56, "parts": [23, 33]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 84, "parts": [46, 38]}, {"k": "partwhole", "whole": 84, "parts": [46, 38]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, 25, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [35, 25, "?"]}),
    ],
    "exit": [
        ({"k": "barmodel", "mode": "partwhole", "whole": 45, "parts": [32, 13]}, {"k": "partwhole", "whole": 45, "parts": [32, 13]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [22, 28]}, {"k": "partwhole", "whole": 50, "parts": [22, 28]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 10, 'jumps': [[64, 70, '+6'], [70, 100, '+30']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[406, 407, 408], answer=407, correct_when='Shows 407 (number cards, arrow cards or base ten): 407', tool={'k': 'pvchart', 'digits': 407}),
        dict(mode='hold_up', card='number', prompt='Show how many dirhams with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60', tool={'k': 'coins', 'coins': [25, 25, 10]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'partwhole', 'whole': 53, 'parts': [50, 3]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 8 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'partwhole', 'whole': 13, 'parts': [5, 8]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 55 − 10 with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 (the number cards): 45', tool={'k': 'numberline', 'from': 40, 'to': 60, 'jumps': [[45, 55, '+10'], [55, 45, '−10']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 after the steps: 5 + 8 = 13 · 8 + 5 = 13 · 13 − 5 = 8 · 13 − 8 = 5', tool={'k': 'partwhole', 'whole': 13, 'parts': [5, 8]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 39 + 43 with your number cards.', choices=[81, 82, 83], answer=82, correct_when='Shows 82 (the number cards): 43, so Yes, correct (82 − 43 = 39 also checks it)', tool={'k': 'partwhole', 'whole': 82, 'parts': [39, 43]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[32, 33, 34], answer=33, correct_when='Shows 33 (the number cards): 33 + 25 = 58 · 58 − 25 = 33', tool={'k': 'partwhole', 'whole': 58, 'parts': [33, 25]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 100 − 75 with your number cards.', choices=[24, 25, 26], answer=25, correct_when='Shows 25 (the number cards): 100 − 75 = 25, not 35. No. (75 + 35 = 110)', tool={'k': 'partwhole', 'whole': 110, 'parts': [75, 35]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 after the steps: 9 + 8 = 17 · 8 + 9 = 17 · 17 − 9 = 8 · 17 − 8 = 9', tool={'k': 'partwhole', 'whole': 17, 'parts': [9, 8]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 36 − 10 with your number cards.', choices=[25, 26, 27], answer=26, correct_when='Shows 26 (the number cards): 26', tool={'k': 'numberline', 'from': 20, 'to': 40, 'jumps': [[26, 36, '+10'], [36, 26, '−10']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 85 − 32 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 63 + 32 = 95, so No. 85 − 32 = 53', tool={'k': 'partwhole', 'whole': 85, 'parts': [32, 53]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 after the steps: 24 + 51 = 75 · 51 + 24 = 75 · 75 − 24 = 51 · 75 − 51 = 24', tool={'k': 'partwhole', 'whole': 75, 'parts': [24, 51]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 33 + 23 with your number cards.', choices=[55, 56, 57], answer=56, correct_when='Shows 56 (the number cards): 56. Yes, correct', tool={'k': 'partwhole', 'whole': 56, 'parts': [23, 33]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 74 − 46 with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 74 − 46 = 28, not 38. No. (46 + 38 = 84)', tool={'k': 'partwhole', 'whole': 84, 'parts': [46, 38]}),
        dict(mode='hold_up', card='number', prompt='Show how many pages with your number cards.', choices=[80, 90, 100], answer=90, correct_when='Shows 90 after the steps: 90 − 35 = 55 · 55 − 25 = 30 pages left · Check: 30 + 25 + 35 = 90', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 90, 'parts': [35, 25, 30]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[31, 32, 33], answer=32, correct_when='Shows 32 after the steps: 45 − 32 = 13 · 45 − 13 = 32', tool={'k': 'partwhole', 'whole': 45, 'parts': [32, 13]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 50 − 28 with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 (the number cards): 22 + 28 = 50. Yes', tool={'k': 'partwhole', 'whole': 50, 'parts': [22, 28]}),
    ],
})
