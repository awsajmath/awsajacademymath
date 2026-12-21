"""G2 · Apply number bonds within 10.
Sources: WRM Y3 Autumn Block 2 Step 1 teaching slides, worksheet, TA pre-teach, answers, true or false and its
Guide D teaching guide (Curriculum Hub). Pictures redrawn for SPED/ELL: place value counters (ones, tens, hundreds),
part-whole models and bar models. Upgraded 24 Nov (yb11): spaced 4-box warm-up, student lines, full notes, dirhams."""
import svg
from lessons import BOX, SBOX, choices, yes_no, _gd, coins_svg
from defs._g2_w09 import bm, cmp, plus, frame, eqn, vis, WR
from defs._yb11_g2 import frac_bar, pairs, join, pv as pv_yb

pv = pv_yb
PW = svg.part_whole

L = dict(
    id="G2_Apply_number_bonds_within_10", warm_h=30, check_h=46,
    tools=["tenframe", "pv1", "pv10", "pv100", "counters"],
    grade="Grade 2",
    title="Apply number bonds within 10",
    ican="I can use a number bond I know to add and subtract tens and hundreds.",
    ccss="2.OA.B.2",
    wrm="WRM Year 3 · Autumn Block 2 · Step 1",
    warm_domains=["Multiply", "Money", "Fractions", "Odd and even"],
    warm=[
        dict(low=dict(q='<p class="big">3 × 5 =</p>', a="15", slide="3 × 5 = ___"),
             high=dict(q='<p class="big">3 × 5 =</p>', a="15", slide="3 × 5 = ___")),
        dict(low=dict(q='Count the money.', a="26 dirhams", slide="Count the money."),
             high=dict(q='Count the money.', a="26 dirhams", slide="Count the money.")),
        dict(low=dict(q='Circle the fraction.', a="1/4", slide="Circle the fraction."),
             high=dict(q='Circle the fraction.', a="1/4", slide="Circle the fraction.")),
        dict(low=dict(q='Odd or even?', a="odd", slide="Odd or even?"),
             high=dict(q='Odd or even?', a="odd", slide="Odd or even?")),
    ],
    prereq=[
        dict(q='<p class="big">10 − 7 =</p>', a="3", slide="10 − 7 = ___", calc=True),
        dict(q=f'Complete the part-whole model.<div class="vis">{PW(8, [5, None], r=30)}</div>', a="3",
             slide="The whole is 8. One part is 5. Find the other part."),
        dict(q=f'Count the tens.<div class="vis">{pv(0, 4, 0, r=17)}</div><p class="frame">4 tens = {BOX}</p>', a="40", slide="Count the tens. 4 tens = ___"),
    ],
    intro=dict(
        vocab=[("number bond", "2 parts that make a whole: 6 + 2 = 8"), ("tens", "groups of 10"), ("hundreds", "groups of 100")],
        svg=svg.stack(join(pv(0, 0, 6, r=15), pv(0, 0, 2, r=15)), join(pv(0, 6, 0, r=15), pv(0, 2, 0, r=15)), gap=16),
        rule="Use a fact you know. 6 + 2 = 8. So 6 tens + 2 tens = 8 tens. 60 + 20 = 80.",
        stem="I know ___ + ___ = ___, so ___ + ___ = ___.",
    ),
    ido=[
        dict(prompt="5 ones + 2 ones = 7 ones. Now count the tens.", svg=svg.side_by_side(join(pv(0, 0, 5, r=16), pv(0, 0, 2, r=16)), join(pv(0, 5, 0, r=16), pv(0, 2, 0, r=16)), gap=44),
             work=eqn("5 tens + 2 tens = {B} tens = {B}"),
             a="7 tens = 70",
             notes="DO: Count 5 ones and 2 ones: 7 ones. Point to the tens row. SAY: 'Same picture. Now each counter is a ten. 5 tens + 2 tens = 7 tens. 7 tens is 70.' ASK: 'What changed? The digits or the unit?' (the unit)."),
        dict(prompt="Use the fact you know. Write the wholes.", wide=True,
             svg=WR(svg.side_by_side(PW(6, [2, 4], r=34), PW(None, [20, 40], r=34), PW(None, [200, 400], r=34), gap=30)),
             work=eqn("I know 2 + 4 = 6, so 20 + 40 = {B}"),
             a="60 · 600 · 20 + 40 = 60",
             notes="SAY: 'I know 2 + 4 = 6.' Point to the tens model: '2 tens + 4 tens = 6 tens: 60.' Write 60 in the whole. Then hundreds: '2 hundreds + 4 hundreds = 6 hundreds: 600.' Chorus the stem."),
    ],
    wedo=[
        dict(prompt="Use 3 + 1 = 4.", work=eqn("300 + 100 = {B}"), a="400", calc=True,
             notes="Partners say: 'I know 3 + 1 = 4, so 30 + 10 = 40, so 300 + 100 = 400.' Show hundreds counters if needed."),
        dict(prompt="Cross out 2 in each group. Complete.", svg=svg.stack(pv(0, 0, 9, r=14), pv(0, 9, 0, r=14), gap=12),
             work=eqn("9 − 2 = {B}") + eqn("90 − 20 = {B}"), a="7 · 70",
             notes="Cross out 2 ones, then 2 tens. SAY: '9 − 2 = 7, so 9 tens − 2 tens = 7 tens: 70.' ASK: 'What will 900 − 200 be? How do you know?'"),
        dict(prompt="Khadija has 400 pencils. Khadija buys 500 more. Find how many pencils now.", svg=bm("?", [400, 500], W=360),
             work=frame(f'Khadija has {BOX} pencils.'), a="900 pencils (4 + 5 = 9, so 400 + 500 = 900)",
             notes="ASK: 'Which fact helps?' (4 + 5 = 9.) SAY: '4 hundreds + 5 hundreds = 9 hundreds: 900.' Point to the ? on the whole."),
        dict(prompt="Complete the part-whole model.", svg=WR(PW(100, [70, None], r=36)), work="", a="30",
             notes="ASK: 'What goes with 7 to make 10?' (3.) 'So what goes with 70 to make 100?' (30.) SAY: '7 tens and 3 tens make 10 tens: 100.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the tens. Complete.", svg=join(pv(0, 4, 0, r=16), pv(0, 3, 0, r=16)),
             work=eqn("40 + 30 = {B}"), a="70 (4 tens + 3 tens = 7 tens)"),
        dict(stars=1, prompt="Count the hundreds. Find 200 + 500.", svg=join(pv(2, 0, 0, r=16), pv(5, 0, 0, r=16)),
             work=frame(BOX), a="700 (2 hundreds + 5 hundreds = 7 hundreds)"),
        dict(stars=1, prompt="Use 8 − 5 = 3.", work=eqn("80 − 50 = {B}") + eqn("800 − 500 = {B}"), a="30 · 300", calc=True),
        dict(stars=2, prompt="Complete the part-whole models.", svg=WR(svg.side_by_side(PW(100, [60, None], r=34), PW(90, [20, None], r=34), gap=40)),
             work="", a="40 · 70"),
        dict(stars=2, prompt="Write one addition and one subtraction.", wide=True, svg=bm(60, [20, 40], W=360),
             work=eqn("{B} + {B} = 60") + eqn("60 − {B} = {B}"),
             a="20 + 40 = 60 (or 40 + 20) · 60 − 20 = 40 (or 60 − 40 = 20)"),
        dict(stars=2, prompt="Complete.", wide=True, work=eqn("{B} + 300 = 700") + eqn("900 − {B} = 600"), a="400 · 300"),
        dict(stars=3, prompt="Majid adds two tens numbers. The total is 70. Write 3 different additions.",
             work=eqn("{B} + {B} = 70") + eqn("{B} + {B} = 70") + eqn("{B} + {B} = 70"),
             a="Any 3, e.g. 10 + 60, 20 + 50, 30 + 40 (from bonds to 7)"),
        dict(stars=3, prompt="There are 400 girls. There are 100 more boys than girls. Find how many children altogether.",
             wide=True, svg=cmp("Girls", 400, "Boys", "?", diff="100", wa=400, wb=500, W=380),
             work=eqn("Boys: 400 + 100 = {B}") + eqn("Altogether: 400 + {B} = {B}"), a="Boys 500. Altogether 400 + 500 = 900"),
    ],
    exit=[
        dict(prompt="Use 7 + 2 = 9.", work=eqn("700 + 200 = {B}"), a="900", calc=True),
        dict(prompt="Ahmed says 30 + 5 = 80. Is Ahmed right? Circle. Then fix it.",
             work=yes_no() + eqn("30 + {B} = 80"), a="No. 3 + 5 = 8, so 30 + 50 = 80"),
    ],
)

L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 1 · Apply number bonds within 10"
L["guide_url"] = "https://drive.google.com/file/d/1bkWNulLMPBgObq3HppD3jWngu-FYoR33/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A bond within 10 works for tens and hundreds too, because only the unit changes: “I know 2 + 4 = 6, so 20 + 40 = 60, so 200 + 400 = 600.”</p>
<div class="dnm"><b>Do not miss:</b> change EVERY number to tens. 30 + 5 = 80 is wrong: 30 + 50 = 80.</div>
<h4>Key model</h4><p>Place value counters (same picture, bigger unit), part-whole and bar models.</p>
<h4>Avoid</h4><p>Column methods and exchanging. This is mental, related facts only. Avoid the trick “just add a zero”: say “6 tens is 60”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: multiply (fluency), money (last term), fractions (last month), odd and even (last week).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Bonds to 10 (10 − 7).</li><li>Missing part in a part-whole model.</li><li>4 tens = 40.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds to 10 are not recalled, stay here. Run the instructional assistant pre-teach (ten frame, all bonds to 10) before using tens.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>number bond</b> = 2 parts that make a whole</li><li><b>tens</b> = groups of 10</li><li><b>hundreds</b> = groups of 100</li></ul>
<h4>Teacher words</h4><ul><li>“What fact do you already know?”</li><li>“The digits are the same. What has changed?”</li><li>“If you know 4 + 2 = 6, what is 40 + 20? How do you know?”</li></ul>
<h4>Routine</h4><p>Know it, build it in ones, change the unit, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recall the bond in ones.</li><li>Change to tens counters: same picture, each counter is 10.</li><li>Then hundreds.</li><li>Say the “so” stem.</li></ol>
<h4>Watch for</h4><ul><li><b>Only one number grows (60 + 2):</b> “Every part becomes tens: 60 + 20.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the fact in ones, B says it in tens; swap for hundreds.</p>
<h4>Watch for</h4><ul><li><b>Counts on fingers:</b> go back to the ten frame and rehearse the bond.</li><li><b>Subtraction starts with a part:</b> “The whole comes first.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters out.</p>
<h4>Skip if overloaded</h4><p>Protect: recall the bond, change it to tens, say the stem. Leave the ★★★ problems and the hundreds rows until tens are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 + 2 = 9, so 90 and 900. Shows: uses the bond for tens and hundreds.</li><li>Ahmed is wrong: 30 + 50 = 80. Shows: reasons about the unit error.</li></ul>
<h4>Show call</h4><p>Show “1 + 8 = 9”. “So what is 10 + 80? 100 + 800? How do you know?”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“I know ___ + ___ = ___, so ___ + ___ = ___.” “The whole is ___. The parts are ___ and ___.”</p><h4>Support</h4><p>Place value counters (1, 10, 100) and ten frames.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each picture as you read. Frames: “I see ___.” “It is odd because ___.”",
    tier2="Read every box aloud. Have play dirham coins (1, 5, 10, 25, 50 dh), counters for pairs and a fraction strip on the table.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 10 − 7. We use a bond to 10.",
        steps=["Show 10 on a ten frame.", "Take away 7.", "Count what is left: 3."],
        tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}],
        point="Recall a bond to 10: 7 and 3 make 10, so 10 − 7 = 3.", say="“7 and what make 10? So 10 − 7 = ?”",
        ell="Frame: “7 and ___ make 10.”",
        tier2="Fill a ten frame with 10 counters. Take 7 off. Count the ones left.",
        watch="Answering 17 (adding). Response: “Minus means take away. Show 10. Take 7 away.”",
        stuck="Gate: if bonds to 10 are not recalled, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find a missing part. The whole is 8.",
        steps=["Point to the whole: 8.", "Point to the part: 5.", "5 and what make 8? Write 3."],
        tools=[{"k": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "counters", "n": 8}],
        point="The parts make the whole, so the missing part is 8 − 5 = 3.", say="“The whole is 8. One part is 5. What is the other part?”",
        ell="Point: “whole” at the top, “part” at the bottom. Frame: “The other part is ___.”",
        tier2="Give 8 counters: put 5 in one circle, the rest in the other.",
        watch="Writing 13 (adding). Response: “The parts make the whole. 5 and what make 8?”"),
    _gd(intro="In this problem we count tens counters.",
        steps=["Touch each counter.", "Count in tens: 10, 20, 30, 40.", "Write 40."],
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 40}, {"k": "bundles", "tens": 4, "ones": 0}],
        point="Each counter is 10, so 4 tens is 40.", say="“Count in tens.”",
        ell="Frame: “4 tens is ___.”",
        tier2="Touch each counter: 10, 20, 30, 40.",
        watch="Writing 4. Response: “Each counter is 10. Count in tens.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: number bond, tens, hundreds.",
                       point="Same digits, bigger unit: ones, tens, hundreds. 6 + 2 = 8 works for tens because 6 tens and 2 tens is 8 tens.",
                       ell="Pre-teach 3 words: number bond, tens, hundreds. Say the unit every time: “6 tens + 2 tens = 8 tens.”",
                       student="“I know ___ + ___ = ___, so ___ + ___ = ___.” Choral, partner, alone.",
                       tier2="Lay the bond in ones counters, then swap each one for a ten counter in the same place.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add ones, then tens.",
        steps=["Add the ones: 5 + 2 = 7 ones.", "Swap to tens: same picture.", "Say “5 tens + 2 tens = 7 tens.”", "Write 70."],
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 7}, {"k": "pvchart", "cols": ["T", "O"], "digits": 70}],
        point="5 ones + 2 ones = 7 ones, so 5 tens + 2 tens = 7 tens. The fact stays the same because only the unit changes.", say="“Same picture. Now each counter is a ten.”",
        student="“5 tens + 2 tens = 7 tens. 7 tens is 70.”",
        ell="Say the unit every time: ones, tens. Gesture small for ones, big for tens.",
        tier2="Swap each ones counter for a tens counter, one at a time.",
        watch="Writing 7 for 50 + 20. Response: “7 what? 7 tens is 70.”"),
    _gd(intro="In this problem we use 2 + 4 = 6 to find 20 + 40 and 200 + 400.",
        steps=["Say: “I know 2 + 4 = 6.”", "2 tens + 4 tens = 6 tens. Write 60.", "2 hundreds + 4 hundreds = 6 hundreds. Write 600.", "Say the stem."],
        tools=[{"k": "partwhole", "whole": "?", "parts": [20, 40], "answer": 60}, {"k": "partwhole", "whole": "?", "parts": [200, 400], "answer": 600}],
        point="One fact gives the tens and hundreds facts, because 2 tens and 4 tens is 6 tens.", say="“I know 2 + 4 = 6, so …”",
        student="“I know 2 + 4 = 6, so 20 + 40 = 60.”",
        ell="Teach “so” as “that means”. Chorus the stem.",
        tier2="Cover the hundreds model until tens are secure. Build 20 + 40 with tens counters.",
        watch="20 + 40 = 600. Response: “2 tens + 4 tens = 6 tens. 60.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we use 3 + 1 = 4 to find 300 + 100.",
        steps=["Say 3 + 1 = 4.", "Say it in tens: 30 + 10 = 40.", "Say it in hundreds: 300 + 100 = 400.", "Write 400."],
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 400}, {"k": "partwhole", "whole": "?", "parts": [300, 100], "answer": 400}],
        point="Ones, tens, hundreds: same digits, because 3 hundreds and 1 hundred is 4 hundreds.", say="“Say it in ones, then tens, then hundreds.”",
        ell="Partners say the stem in turn.",
        tier2="Show 3 + 1 with counters, then tens counters.",
        watch="300 + 100 = 4000. Response: “3 hundreds + 1 hundred = 4 hundreds.”"),
    _gd(intro="In this problem we subtract. 9 − 2 helps with 90 − 20.",
        steps=["Cross out 2 ones: 7 left.", "Cross out 2 tens: 7 tens left.", "Write 70."],
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 90}, {"k": "barmodel", "mode": "partwhole", "whole": 90, "parts": [20, "?"], "answer": 70}],
        point="Subtraction works the same way: 9 tens − 2 tens = 7 tens.", say="“9 − 2 = 7, so 90 − 20 = ?”",
        ell="Frame: “I know 9 − 2 = 7, so 90 − 20 = ___.”",
        tier2="Cross out 2 counters in each row.",
        watch="90 − 20 = 7. Response: “7 what? 7 tens.”"),
    _gd(intro="In this problem we find how many pencils Khadija has now.",
        steps=["Find the fact: 4 + 5 = 9.", "4 hundreds + 5 hundreds = 9 hundreds.", "Write 900."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900, "unit": "pencils"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 900}],
        point="Use a bond in a story. Khadija gets more, so we add the parts to find the whole.", say="“What fact helps? 4 + 5.”",
        student="“I know 4 + 5 = 9, so 400 + 500 = 900.”",
        ell="Pre-teach “buys more” means add. Frame: “Khadija has ___ pencils.”",
        tier2="Give hundreds counters: 4 and 5.",
        watch="Answering 9. Response: “9 hundreds. Write 900.”"),
    _gd(intro="In this problem we find the missing part. The whole is 100.",
        steps=["Point to the whole: 100. Point to the part: 70.", "Say the bond: 7 and 3 make 10.", "So 7 tens and 3 tens make 10 tens.", "Write 30."],
        tools=[{"k": "partwhole", "whole": 100, "parts": [70, "?"], "answer": 30}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}],
        point="A bond to 10 gives a bond to 100, because 10 tens is 100: 70 and 30 make 100.", say="“What goes with 7 to make 10? So what goes with 70 to make 100?”",
        student="“The whole is 100. The parts are 70 and 30.”",
        ell="Point to the whole, then each part, before speaking. Frame: “The other part is ___.”",
        tier2="Ten frame with 7 tens counters: count the empty squares in tens.",
        watch="Writing 3. Response: “3 what? 3 tens is 30.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add tens: 4 tens + 3 tens.",
        steps=["Count the tens in each group.", "Say: “4 tens + 3 tens = 7 tens.”", "Write 70."],
        tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 70}],
        point="4 + 3 = 7, so 4 tens + 3 tens = 7 tens = 70.",
        tell="“The digits stay the same. Only the unit changes.”",
        ell="Frame: “4 tens + 3 tens = ___ tens.”",
        tier2="Use tens counters to build it.",
        watch="40 + 30 = 7. Response: “7 tens is 70.”"),
    _gd(intro="In this problem we add hundreds: 2 hundreds + 5 hundreds.",
        steps=["Count the hundreds in each group.", "Say: “2 hundreds + 5 hundreds = 7 hundreds.”", "Write 700."],
        tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}],
        point="2 + 5 = 7, so 2 hundreds + 5 hundreds = 7 hundreds = 700.",
        tell="“Each counter is 100. Count in hundreds.”",
        ell="Frame: “2 hundreds and 5 hundreds is ___ hundreds.”",
        tier2="Give hundreds counters to count.",
        watch="Writing 7 for 200 + 500. Response: “7 hundreds: 700.”"),
    _gd(intro="In this problem we use 8 − 5 = 3 to find 80 − 50 and 800 − 500.",
        steps=["Say: “8 − 5 = 3.”", "Say it in tens: 8 tens − 5 tens = 3 tens. Write 30.", "Say it in hundreds: 8 hundreds − 5 hundreds = 3 hundreds. Write 300."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 800, "parts": [500, "?"], "answer": 300}],
        point="8 − 5 = 3, so 800 − 500 = 300, because 8 hundreds − 5 hundreds = 3 hundreds.",
        tell="“Use 8 − 5 for both. Say the unit: tens, then hundreds.”",
        ell="Frame: “I know 8 − 5 = 3, so ___.”",
        tier2="Cross out 5 of 8 hundreds counters.",
        watch="800 − 500 = 3. Response: “3 hundreds: 300.”"),
    _gd(intro="In this problem we find the missing parts.",
        steps=["Read the whole.", "Say the bond in ones: 6 + 4 = 10.", "Write the tens part: 40.", "Do the same for 90 and 20."],
        tools=[{"k": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}, {"k": "partwhole", "whole": 90, "parts": [20, "?"], "answer": 70}],
        point="Bonds to 10 give bonds to 100, because 6 tens and 4 tens make 10 tens.",
        tell="“6 and 4 make 10, so 60 and 40 make 100.”",
        ell="Frame: “The other part is ___.”",
        tier2="Ten frame with tens counters: fill 6, count the gaps.",
        watch="Writing 4. Response: “4 tens: 40.”"),
    _gd(intro="In this problem we write an addition and a subtraction from one bar.",
        steps=["Find the whole: 60.", "Add the parts: 20 + 40 = 60.", "Subtract: whole first. 60 − 20 = 40."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [20, 40]}],
        point="★★ One bar gives addition and subtraction facts, because the parts make the whole.",
        tell="“Subtraction starts with the whole: 60.”",
        ell="Frame: “60 − ___ = ___.”",
        tier2="Cover a part with a sticky note for each subtraction.",
        watch="Writing 20 − 60. Response: “Start with the whole.”"),
    _gd(intro="In this problem we find the missing numbers.",
        steps=["Find the ones fact: 4 + 3 = 7.", "Say it in hundreds: 400 + 300 = 700.", "Do the same for 900 − 300 = 600."],
        tools=[{"k": "partwhole", "whole": 700, "parts": ["?", 300], "answer": 400}, {"k": "partwhole", "whole": 900, "parts": [600, "?"], "answer": 300}],
        point="★★ Missing numbers: the bond in ones tells us the hundreds.",
        tell="“Ask: what goes with 3 to make 7?”",
        ell="Frame: “___ hundreds and 3 hundreds make 7 hundreds.”",
        tier2="Hundreds counters to build each one.",
        watch="Writing 4 for ___ + 300 = 700. Response: “4 hundreds: 400.”"),
    _gd(intro="In this problem we find 3 ways to make 70 with tens.",
        steps=["Think of bonds to 7: 1 + 6, 2 + 5, 3 + 4.", "Make them tens.", "Write three."],
        tools=[{"k": "partwhole", "whole": 70, "parts": ["?", "?"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 70}],
        point="★★★ Bonds to 7 give tens to 70, because 7 tens can split in many ways.",
        tell="“1 + 6 = 7, so 10 + 60 = 70.”",
        ell="Frame: “___ tens + ___ tens = 7 tens.”",
        tier2="Give 7 tens counters to split two ways.",
        watch="Writing 35 + 35 (not tens). Response: “Use tens numbers that end in 0.”",
        reveals="Uses bonds to make many tens facts. Skip if overloaded."),
    _gd(intro="In this problem we find the boys, then all the children.",
        steps=["Boys: 400 + 100 = 500.", "Add girls and boys: 400 + 500.", "Use 4 + 5 = 9: 900."],
        tools=[{"k": "barmodel", "mode": "compare", "bars": [{"label": "girls", "value": 400}, {"label": "boys", "value": 500}], "diff": 100}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}],
        point="★★★ Two steps: find the boys, then add.", student="“There are 900 children altogether.”",
        tell="“400 + 100 is the boys, not the total.”",
        ell="Pre-teach “more than” and “altogether”.",
        tier2="Draw two bars: girls 400, boys 400 and 100.",
        watch="Answering 500. Response: “That is the boys. Now add the girls.”",
        reveals="Whether the student can plan two steps. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we use 7 + 2 = 9 for tens and hundreds.",
        steps=["7 tens + 2 tens = 9 tens: 90.", "7 hundreds + 2 hundreds = 9 hundreds: 900."],
        point="Use the bond for tens and hundreds.",
        ell="Read aloud. Frame: “I know 7 + 2 = 9, so ___.”",
        tier2="Allow tens and hundreds counters.",
        watch="Writing 9. Response: “9 tens.”",
        reveals="Uses one bond for tens and hundreds."),
    _gd(intro="In this problem we check Ahmed's work and fix it.",
        steps=["Is 5 a ten? No.", "3 + 5 = 8, so 3 tens + 5 tens = 8 tens.", "Write 50."],
        point="Spot the unit error: both numbers must be tens.",
        ell="Frame: “Ahmed is wrong because ___.”",
        tier2="Build 30 and 5 with counters: is it 80?",
        watch="Circling Yes. Response: “Is 5 a ten? 3 + 5 = 8, so 30 + 50.”",
        reveals="Reasons about the unit."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q='<p class="big">3 × 5 =</p>', a="15", slide="3 × 5 = ___", strand="Multiply", when="fluency", calc=True),
    dict(q=f'Count the money.<div class="vis">{coins_svg([10, 10, 5, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="26 dirhams",
         slide="Count the money: 10 dh, 10 dh, 5 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q=f'The bar is split into equal parts. Circle their name.<div class="vis">{frac_bar(4, 1, h=50)}</div>{choices(["halves", "thirds", "fourths"])}', a="fourths",   # off-grade audit 27 Nov: words, not 1/4 (3.NF.A.1)
         slide="The bar is split into equal parts: halves, thirds or fourths?", strand="Fractions", when="last month", calc=False),
    dict(q=f'Is 7 odd or even? Circle.<div class="vis">{pairs(7)}</div>{choices(["odd", "even"])}', a="odd (1 dot has no pair)",
         slide="Is 7 odd or even?", strand="Odd and even", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will use a number bond we know. We will add and subtract tens and hundreds."


# ---------------- 26 Nov: visual / concrete support card on every problem, warm-up teacher wording + tools (def-only)
from lessons import _gd as _gd_s


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p.get("guide") or ""
            ng = type(g)(g + _gd_s(support=s))
            if hasattr(g, "kw"): ng.kw = {**g.kw, "support": s}
            p["guide"] = ng


def WG(intro, steps, point, ell, tier2, watch, tools, support):
    return _gd_s(intro=intro, steps=steps, point=point, ell=ell, tier2=tier2, watch=watch, tools=tools, support=support)


PV = lambda n, cols=("H", "T", "O"): {"k": "pvchart", "cols": list(cols), "digits": n}
PWT = lambda whole, parts, ans=None: dict({"k": "partwhole", "whole": whole, "parts": parts}, **({"answer": ans} if ans is not None else {}))


def _unit(a, b, op, unit, n):
    """support: the ones bond, then the same picture in tens or hundreds counters."""
    r = a + b if op == "+" else a - b
    act = "Put" if op == "+" else "Take away"
    big = lambda x: x * n
    return S([f"Make {a} {op} {b} with 1 counters: {r}.", f"Swap every counter for a {n} counter. Same picture.",
              f"Count in {unit}: {r} {unit} is {big(r)}."],
             [f"Draw {a} circles and label each “{n}”.", f"{act} {b} more circles." if op == "+" else f"Cross out {b} circles.",
              f"Write {big(a)} {op} {big(b)} = {big(r)}."],
             f"“{a} {op} {b} = {r}. Only the unit changed, so {big(a)} {op} {big(b)} = {big(r)}.”",
             [PV(big(r)) if op == "+" else PV(big(a)), PWT(big(r) if op == "+" else big(a), [big(a), big(b)] if op == "+" else [big(b), "?"], None if op == "+" else big(r))])


_add_support(L, {
    "prereq": [S(["Fill a ten frame with 10 counters.", "Take 7 away.", "Count the counters left: 3."], ["Draw a ten frame. Cross out 7.", "Count the squares with no cross: 3."],
                 "“7 and 3 make 10, so 10 − 7 = 3.”", [{"k": "tenframe", "count": 10}]),
               S(["Take 8 counters.", "Put 5 in one part circle.", "Put the rest in the other part: 3."], ["Draw 8 dots. Ring 5.", "Count the dots not ringed: 3."],
                 "“The parts make the whole. 5 and 3 make 8.”", [PWT(8, [5, "?"], 3)]),
               S(["Take 4 bundles of 10 straws.", "Count them in tens: 10, 20, 30, 40."], ["Draw 4 sticks for 4 tens.", "Write 40 under them."],
                 "“Each bundle is 10. 4 tens is 40.”", [{"k": "bundles", "tens": 4, "ones": 0}])],
    "ido": [_unit(5, 2, "+", "tens", 10),
            S(["Build 2 + 4 with 1 counters: 6.", "Swap for tens counters: 20 + 40 = 60.", "Swap for hundreds counters: 200 + 400 = 600."],
              ["Draw 3 part-whole models.", "Write 6, 60 and 600 in the wholes."], "“2 + 4 = 6 is inside all three. Only the unit changes.”",
              [PWT("?", [20, 40], 60), PWT("?", [200, 400], 600)])],
    "wedo": [_unit(3, 1, "+", "hundreds", 100), _unit(9, 2, "-", "tens", 10),
             S(["Take 4 hundreds counters and 5 hundreds counters.", "Push them together.", "Count in hundreds: 900."],
               ["Bar model: 400 and 500 make the whole.", "Write 900 in the whole."], "“Khadija gets more, so we find the whole. 4 + 5 = 9, so 9 hundreds.”",
               [{"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900, "unit": "pencils"}]),
             S(["Put 7 tens counters in a ten frame (each square is 10).", "Count the empty squares: 3.", "3 tens is 30."],
               ["Draw a ten frame. Shade 7 squares. Label each 10.", "Count the empty squares in tens: 30."], "“7 and 3 make 10, so 70 and 30 make 100.”",
               [PWT(100, [70, "?"], 30), {"k": "tenframe", "count": 7}])],
    "youdo": [_unit(4, 3, "+", "tens", 10), _unit(2, 5, "+", "hundreds", 100), _unit(8, 5, "-", "hundreds", 100),
              S(["Ten frame of tens counters: fill 6. Count the gaps in tens: 40.", "Take 9 tens counters. Move 2 aside. Count the rest: 70."],
                ["Draw 10 sticks. Ring 6. Count the rest: 4 tens.", "Draw 9 sticks. Ring 2. Count the rest: 7 tens."], "“6 and 4 make 10, so 60 and 40 make 100.”",
                [PWT(100, [60, "?"], 40), PWT(90, [20, "?"], 70)]),
              S(["Take 2 tens counters and 4 tens counters: 60.", "Cover the 2 tens: 4 tens are left."], ["Draw the bar: 20 and 40 under 60.", "Write 20 + 40 = 60 and 60 − 20 = 40."],
                "“The parts make the whole. Take a part away and the other part is left.”", [{"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [20, 40]}]),
              S(["Take 7 hundreds counters. Move 3 aside. Count the rest: 400.", "Take 9 hundreds counters. Leave 6. How many did you take? 300."],
                ["Part-whole: 700 with 300 and ?.", "Part-whole: 900 with 600 and ?."], "“4 and 3 make 7, so 400 and 300 make 700.”",
                [PWT(700, ["?", 300], 400), PWT(900, [600, "?"], 300)]),
              S(["Take 7 tens counters.", "Split them into 2 groups. Count each group in tens.", "Split again a new way."],
                ["Draw 7 sticks. Draw a line to split them.", "Write each split: 10 + 60, 20 + 50, 30 + 40."], "“Every bond to 7 gives a way to make 70.”",
                [PWT(70, ["?", "?"]), PV(70)]),
              S(["Make 4 hundreds counters for the girls.", "Make 4 hundreds and 1 more hundred for the boys: 500.", "Put all together: 900."],
                ["Draw 2 bars: girls 400, boys 400 and 100.", "Add the bars: 400 + 500 = 900."], "“First find the boys. Then add both groups.”",
                [{"k": "barmodel", "mode": "compare", "bars": [{"label": "girls", "value": 400}, {"label": "boys", "value": 500}], "diff": 100},
                 {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}])],
    "exit": [_unit(7, 2, "+", "hundreds", 100),
             S(["Build 30 with 3 tens counters and 5 with 5 ones counters.", "Count: 35, not 80.", "Swap the 5 ones for 5 tens: 80."],
               ["Draw 3 sticks and 5 dots: 35.", "Draw 3 sticks and 5 sticks: 80."], "“To make 8 tens, both numbers must be tens: 30 + 50.”",
               [PV(35, ("T", "O")), PV(80, ("T", "O"))])],
})

L["warm4_guides"] = [
    _gd_s(intro="In this box we multiply: 3 groups of 5.", steps=["Make 3 groups of 5.", "Count in 5s: 5, 10, 15.", "Write 15."],
          point="3 × 5 means 3 equal groups of 5, so we count in 5s three times.", ell="Frame: “3 groups of 5 is ___.”", tier2="Show 5 fingers 3 times.",
          watch="Writing 8 (adding). Response: “× means groups of. 3 groups of 5.”", tools=[{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}],
          support=S(["Make 3 cups with 5 counters in each.", "Count in 5s: 5, 10, 15."], ["Draw 3 rings of 5 dots.", "Write 5, 10, 15 under them."],
                    "“3 equal groups of 5 is 15.”", [{"k": "array", "rows": 3, "cols": 5}])),
    _gd_s(intro="In this box we count money.", steps=["Start with the 10 dh coins: 10, 20.", "Count on 5: 25.", "Count on 1: 26."],
          point="Start with the biggest coins so the counting is short.", ell="Frame: “There are ___ dirhams.”", tier2="Use real or picture coins.",
          watch="Writing 4 (the coins). Response: “Count what each coin is worth.”", tools=[{"k": "coins", "coins": [10, 10, 5, 1]}],
          support=S(["Lay out 10 dh, 10 dh, 5 dh and 1 dh coins.", "Touch and count on: 10, 20, 25, 26."], ["Number line from 0: jump 10, 10, 5, 1."],
                    "“We count the value of each coin.”", [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 25, 26, 30], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}])),
    _gd_s(intro="In this box we name the equal parts of a bar.", steps=["Count the equal parts: 4.", "4 equal parts are fourths (quarters).", "Circle fourths."],
          point="The bar is split into 4 equal parts: fourths. 1 part is a fourth (a quarter).", ell="Frame: “The bar is split into fourths.”", tier2="Fold a paper strip into 4.",
          watch="Circling halves. Response: “How many equal parts? 4.”", tools=[{"k": "fractionbar", "den": 4, "shaded": 1}],
          support=S(["Fold a paper strip in half, then in half again: 4 equal parts.", "Color 1 part."], ["Draw a bar with 4 equal parts. Shade 1."],
                    "“4 equal parts are quarters. 1 is shaded: 1 quarter.”", [{"k": "fractionbar", "den": 4, "shaded": 1}])),
    _gd_s(intro="In this box we find if 7 is odd or even.", steps=["Make pairs with the dots.", "1 dot has no pair.", "Circle odd."],
          point="Even numbers make pairs with none left over. 7 has 1 left over, so it is odd.", ell="Frame: “7 is odd because 1 is left over.”", tier2="Pair 7 cubes.",
          watch="Circling even. Response: “Does every dot have a partner?”", tools=[{"k": "counters", "n": 7, "rows": 2}],
          support=S(["Take 7 cubes. Make pairs.", "1 cube has no partner: odd."], ["Draw 7 dots in 2 rows.", "Ring the pairs. 1 is left."],
                    "“If one is left over, the number is odd.”", [{"k": "counters", "n": 7, "rows": 2}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The part-whole model first, then base-ten blocks (3 + 4 = 7, so 3 tens + 4 tens = 7 tens), then the place value chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"]]}],
        [{"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 25, 26, 30], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}, {"k": "hundred", "shade": [10, 20, 25, 26], "window": [1, 30]}],
        [{"k": "fractionbar", "den": 4, "shaded": 1}, {"k": "partition", "shape": "rectangle", "parts": 4, "shade": 1}, {"k": "fractioncircles", "den": 4, "shaded": 1}],
        [{"k": "counters", "n": 7, "rows": 2}, {"k": "tenframe", "count": 7}, {"k": "cube", "towers": [4, 3]}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 10, "parts": [7, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, "?"]}, {"k": "tenframe", "count": 10}],
        [{"k": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 8, "parts": [5, "?"]}, {"k": "tenframe", "count": 8}],
        [{"k": "base10", "a": 40, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}, {"k": "bundles", "tens": 4, "ones": 0}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 70, "parts": [50, 20]}, {"k": "base10", "a": 7, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 7}],
        [{"k": "partwhole", "whole": "?", "parts": [20, 40], "answer": 60}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 40], "answer": 60}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": "?", "parts": [300, 100], "answer": 400}, {"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 400}],
        [{"k": "partwhole", "whole": 90, "parts": [20, "?"], "answer": 70}, {"k": "base10", "a": 90, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 90}],
        [{"k": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}, {"k": "base10", "a": 900, "op": "show"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 900}],
        [{"k": "partwhole", "whole": 100, "parts": [70, "?"], "answer": 30}, {"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 70, "parts": [40, 30]}, {"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 70}],
        [{"k": "partwhole", "whole": 700, "parts": [200, 500]}, {"k": "base10", "a": 200, "b": 500, "op": "+"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}],
        [{"k": "partwhole", "whole": 800, "parts": [500, "?"], "answer": 300}, {"k": "base10", "a": 800, "op": "show"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 800}],
        [{"k": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}],
        [{"k": "partwhole", "whole": 60, "parts": [20, 40]}, {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [20, 40]}],
        [{"k": "partwhole", "whole": 700, "parts": ["?", 300], "answer": 400}, {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": ["?", 300], "answer": 400}],
        [{"k": "partwhole", "whole": 70, "parts": ["?", "?"]}, {"k": "base10", "a": 70, "op": "show"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 70}],
        [{"k": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}, {"k": "barmodel", "mode": "compare", "bars": [{"label": "girls", "value": 400}, {"label": "boys", "value": 500}], "diff": 100}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 900, "parts": [700, 200]}, {"k": "base10", "a": 900, "op": "show"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 900}],
        [{"k": "base10", "a": 30, "b": 5, "op": "+"}, {"k": "pvchart", "cols": ["T", "O"], "digits": 35}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 3, "each": 5, "total": 15}, {"k": "array", "rows": 3, "cols": 5}),
        ({"k": "coins", "coins": [10, 10, 5, 1]}, {"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": [0, 10, 20, 25, 26, 30], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 25, "+5"], [25, 26, "+1"]]}),
        ([{"k": "paperfold", "shape": "strip", "parts": 4, "shade": 1, "line": True}, {"k": "fractioncircles", "den": 4, "shaded": 1}], {"k": "fractionbar", "den": 4, "shaded": 1}),
        ({"k": "cube", "towers": [4, 3]}, {"k": "counters", "n": 7, "rows": 2}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, "?"]}),
        ({"k": "counters", "n": 8}, {"k": "partwhole", "whole": 8, "parts": [5, "?"], "answer": 3}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "pvchart", "cols": ["T", "O"], "digits": 40}),
    ],
    "ido": [
        ([{"k": "base10", "a": 7, "op": "show"}, {"k": "bundles", "tens": 0, "ones": 7}], {"k": "partwhole", "whole": 70, "parts": [50, 20]}),
        ({"k": "partwhole", "whole": "?", "parts": [20, 40], "answer": 60}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [20, 40], "answer": 60}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 400, "op": "show"}, {"k": "pvchart", "digits": 400}], {"k": "partwhole", "whole": "?", "parts": [300, 100], "answer": 400}),
        ([{"k": "base10", "a": 90, "op": "show"}, {"k": "bundles", "tens": 9, "ones": 0}], {"k": "partwhole", "whole": 90, "parts": [20, "?"], "answer": 70}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 900}, {"k": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}),
        ({"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 100, "parts": [70, "?"], "answer": 30}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 70, "op": "show"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "partwhole", "whole": 70, "parts": [40, 30]}),
        ([{"k": "base10", "a": 200, "b": 500, "op": "+"}, {"k": "pvchart", "digits": 200}], {"k": "partwhole", "whole": 700, "parts": [200, 500]}),
        ([{"k": "base10", "a": 800, "op": "show"}, {"k": "pvchart", "digits": 800}], {"k": "partwhole", "whole": 800, "parts": [500, "?"], "answer": 300}),
        ({"k": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}, {"k": "barmodel", "mode": "partwhole", "whole": 100, "parts": [60, "?"], "answer": 40}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [20, 40]}, {"k": "partwhole", "whole": 60, "parts": [20, 40]}),
        ({"k": "partwhole", "whole": 700, "parts": ["?", 300], "answer": 400}, {"k": "barmodel", "mode": "partwhole", "whole": 700, "parts": ["?", 300], "answer": 400}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 70}, {"k": "partwhole", "whole": 70, "parts": ["?", "?"]}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "girls", "value": 400}, {"label": "boys", "value": 500}], "diff": 100}, {"k": "partwhole", "whole": "?", "parts": [400, 500], "answer": 900}),
    ],
    "exit": [
        ([{"k": "base10", "a": 900, "op": "show"}, {"k": "pvchart", "digits": 900}], {"k": "partwhole", "whole": 900, "parts": [700, 200]}),
        ([{"k": "base10", "a": 30, "b": 5, "op": "+"}, {"k": "bundles", "tens": 3, "ones": 0}], {"k": "pvchart", "cols": ["T", "O"], "digits": 35}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 3 × 5 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 3, 'each': 5, 'total': 15}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['16 dirhams', '26 dirhams', '36 dirhams'], answer='26 dirhams', correct_when='Points to or taps 26 dirhams: 26 dirhams', tool={'k': 'coins', 'coins': [10, 10, 5, 1]}),
        dict(mode='hold_up', card='word', prompt='Show the card: halves, thirds or fourths?', choices=['halves', 'thirds', 'fourths'], answer='fourths', correct_when='Shows fourths: fourths', tool={'k': 'fractionbar', 'den': 4, 'shaded': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: odd or even?', choices=['odd', 'even'], answer='odd', correct_when='Shows odd: odd (1 dot has no pair)', tool={'k': 'counters', 'n': 7, 'rows': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 7 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 10, 'parts': [7, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 8, 'parts': [5, '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[30, 40, 50], answer=40, correct_when='Shows 40 (the number cards): 40', tool={'k': 'base10', 'a': 40, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 tens (fingers or the 7 card): 7 tens = 70', tool={'k': 'partwhole', 'whole': 70, 'parts': [50, 20]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 20 + 40 with your number cards.', choices=[50, 60, 70], answer=60, correct_when='Shows 60 (the number cards): 60 · 600 · 20 + 40 = 60', tool={'k': 'partwhole', 'whole': '?', 'parts': [20, 40], 'answer': 60}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 100 with your number cards.', choices=[300, 400, 500], answer=400, correct_when='Shows 400 (number cards, arrow cards or base ten): 400', tool={'k': 'partwhole', 'whole': '?', 'parts': [300, 100], 'answer': 400}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 2 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 · 70', tool={'k': 'partwhole', 'whole': 90, 'parts': [20, '?'], 'answer': 70}),
        dict(mode='hold_up', card='number', prompt='Khadija has 400 pencils and buys 500 more, so show how many pencils now.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 pencils (number cards, arrow cards or base ten): 900 pencils (4 + 5 = 9, so 400 + 500 = 900)', tool={'k': 'partwhole', 'whole': '?', 'parts': [400, 500], 'answer': 900}),
        dict(mode='hold_up', card='number', prompt='Show the missing part: 100 is 70 and ___.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'partwhole', 'whole': 100, 'parts': [70, '?'], 'answer': 30}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[60, 70, 80], answer=70, correct_when='Shows 70 (the number cards): 70 (4 tens + 3 tens = 7 tens)', tool={'k': 'partwhole', 'whole': 70, 'parts': [40, 30]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 200 + 500 with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700 (2 hundreds + 5 hundreds = 7 hundreds)', tool={'k': 'partwhole', 'whole': 700, 'parts': [200, 500]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 800 − 500 with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 30 · 300', tool={'k': 'partwhole', 'whole': 800, 'parts': [500, '?'], 'answer': 300}),
        dict(mode='hold_up', card='number', prompt='Show the missing part of each part-whole model, one at a time.', steps=[{'prompt': 'The whole is 100 and one part is 60: the other part is ___.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'The whole is 90 and one part is 20: the other part is ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 40 · 70', tool={'k': 'partwhole', 'whole': 100, 'parts': [60, '?'], 'answer': 40}),
        dict(mode='hold_up', card='number', prompt='The bar shows 60 = 20 + 40, so show each missing number, one at a time.', steps=[{'prompt': '___ + 40 = 60', 'choices': [10, 20, 30], 'answer': 20, 'card': 'number'}, {'prompt': '60 − 20 = ___', 'choices': [30, 40, 50], 'answer': 40, 'card': 'number'}], correct_when='Shows 20, then 40: 20 + 40 = 60 (or 40 + 20) · 60 − 20 = 40 (or 60 − 40 = 20)', tool={'k': 'partwhole', 'whole': 60, 'parts': [20, 40]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [399, 400, 401], 'answer': 400, 'card': 'number'}, {'prompt': '400 and ___.', 'choices': [299, 300, 301], 'answer': 300, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 400 · 300', tool={'k': 'partwhole', 'whole': 700, 'parts': ['?', 300], 'answer': 400}),
        dict(mode='say', prompt='Majid adds two tens numbers to make 70, so tell me one addition.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): Any 3, e.g. 10 + 60, 20 + 50, 30 + 40 (from bonds to 7)', tool={'k': 'partwhole', 'whole': 70, 'parts': ['?', '?']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 400 + 100 with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): Boys 500. Altogether 400 + 500 = 900', tool={'k': 'partwhole', 'whole': '?', 'parts': [400, 500], 'answer': 900}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 700 + 200 with your number cards.', choices=[800, 900, 1000], answer=900, correct_when='Shows 900 (number cards, arrow cards or base ten): 900', tool={'k': 'partwhole', 'whole': 900, 'parts': [700, 200]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Ahmed right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 3 + 5 = 8, so 30 + 50 = 80', tool={'k': 'base10', 'a': 30, 'b': 5, 'op': '+'}),
    ],
})
