"""G2 · Estimate answers.
Sources: WRM Y3 Autumn Block 2 Step 20 teaching slides, worksheet, TA pre-teach and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: a number line from one hundred to the next with the halfway
mark in red and an arrow at the number, so students see which hundred it is closer to (defs/_w07_g2.nl100). Exact
answers use the column method (defs/_w07_g2.colm).
Year build yb23 (24 Nov): spaced 4-box warm-up, Qatari money (dirhams), shorter one-line estimates, estimate-then-exact
problems flagged multi-step so the exact answer is worked on grid paper, student line, intro and tools on every problem."""
import svg
from lessons import BOX, SBOX, choices, lines
from defs._yb18 import gd as _gd   # notes remember their fields (the yb23 upgrade adds intro and tools)
from defs._w07_g2 import nl100, colm, side, speech, frame, eqn, eq, pick

L = dict(
    id="G2_Estimate_answers", warm_h=30, check_h=48,
    tools=["numberline", "hundred", "pvchart", "pv100", "pv10"],
    grade="Grade 2",
    title="Estimate answers",
    ican="I can estimate an answer by using numbers close to the real ones, then check my exact answer.",
    ccss="2.NBT.B.7, 3.NBT.A.1",
    wrm="WRM Year 3 · Autumn Block 2 · Step 20",
    warm_domains=["Time", "Money", "Shapes", "Data"],
    warm=[
        dict(low=dict(q=f'How many minutes are in 1 hour? {SBOX}', a="60 minutes", slide="How many minutes are in 1 hour?"),
             high=dict(q=f'A quarter of an hour = {SBOX} minutes', a="15 minutes", slide="A quarter of an hour = ___ minutes")),
        dict(low=dict(q=f'25 dh and 5 dh = {SBOX} dirhams', a="30", slide="25 dh and 5 dh = ___ dirhams"),
             high=dict(q=f'25 dh, 25 dh, 10 dh and 1 dh = {SBOX} dirhams', a="61", slide="25 dh, 25 dh, 10 dh and 1 dh = ___ dirhams")),
        dict(low=dict(q=f'Which shape can roll?{choices(["cube", "sphere"])}', a="sphere", slide="Which shape can roll: a cube or a sphere?"),
             high=dict(q=f'How many flat faces does a cone have? {SBOX}', a="1", slide="How many flat faces does a cone have?")),
        dict(low=dict(q=f'Juice: 7 children. Milk: 4 children. Water: 9 children. How many children in all? {SBOX}', a="20",
                      slide="Juice: 7 children. Milk: 4 children. Water: 9 children. How many children in all?"),
             high=dict(q=f'In a pictogram, each circle stands for 2 children. Football has 4 circles. How many children chose football? {SBOX}', a="8",
                       slide="Each circle stands for 2 children. Football has 4 circles. How many children chose football?")),
    ],
    prereq=[
        dict(q=f'<p class="big">300 + 500 = {SBOX}</p>', a="800", slide="300 + 500 = ___"),
        dict(q=f'Is 599 closer to 500 or 600?{choices(["500", "600"])}', a="600", slide="Is 599 closer to 500 or 600?"),
        dict(q=f'<p class="big">700 − 200 = {SBOX}</p>', a="500", slide="700 − 200 = ___"),
    ],
    intro=dict(
        vocab=[("estimate", "a number close to the answer"), ("closer to", "nearer on the number line"), ("about", "close to, not exact")],
        svg=nl100(400, 500, 486),
        rule="Change each number to a close, easy number (a ten or a hundred). Work out the easy calculation. Use it to check the exact answer.",
        stem="___ is close to ___, so the answer is about ___.",
    ),
    ido=[
        dict(prompt="Estimate 119 + 486. Then work it out exactly.", svg=svg.stack(side(nl100(100, 200, 119, Wd=420), nl100(400, 500, 486, Wd=420)), colm("119", "486", carry={0: "1", 1: "1"}), gap=12),
             work=eq("Estimate: {S} + {S} = {S}") + eqn("Exact: 119 + 486 = {B}"),
             a="119 is close to 100, 486 is close to 500 · 100 + 500 = 600 · Exact: 605 · 605 is close to 600, so it is sensible",
             notes="SAY: '119. Is it closer to 100 or 200?' Point to the red halfway mark. '100.' '486 is past halfway: 500.' '100 + 500 = 600. The answer is about 600.' Then column: 15 ones, exchange; 10 tens, exchange; 6 hundreds. 605. ASK: 'Is 605 close to 600? So is it sensible?'"),
        dict(prompt="Tiny says 547 − 22 = 327. Use an estimate to check.", svg=speech("Tiny", "547 − 22 = 327", 260),
             work=eq("Estimate: {S} − {S} = {S}") + frame("Is 327 sensible? " + pick("Yes", "No")) + eqn("Exact: 547 − 22 = {B}"),
             a="550 − 20 = 530 · 327 is far from 530, so it is not sensible · Tiny took away 220 · Exact: 525",
             notes="SAY: '547 is close to 550. 22 is close to 20. 550 − 20 = 530.' '327 is a long way from 530. Something is wrong.' ASK: 'What did Tiny do?' (wrote 22 under the hundreds and tens). Column: 7 − 2 = 5, 4 − 2 = 2, 5: 525. 'Close to 530: sensible.'"),
    ],
    wedo=[
        dict(prompt="Estimate 604 + 38.", work=eq("604 is close to {S}. 38 is close to {S}.") + eq("Estimate: {S} + {S} = {S}"),
             a="600 and 40 · 600 + 40 = 640 (exact 642)",
             notes="Partners: A rounds 604, B rounds 38. ASK: 'Is 38 closer to 30 or 40?' (40). 'Is 604 closer to 600 or 700?' (600). 600 + 40 = 640. Both say the stem."),
        dict(prompt="Estimate 307 − 93.", work=eq("307 is close to {S}. 93 is close to {S}.") + eq("Estimate: {S} − {S} = {S}"),
             a="300 and 100 · 300 − 100 = 200 (exact 214)",
             notes="ASK: 'Is 93 closer to 0 or 100?' (100). 'Is 307 closer to 300 or 400?' (300). 300 − 100 = 200. SAY: 'The answer is about 200.' Thumbs up if you agree."),
        dict(prompt="Estimate 296 + 48. Then work it out exactly.", svg=colm("296", "48"),
             work=eq("Estimate: {S} + {S} = {S}") + eqn("Exact: 296 + 48 = {B}"),
             a="300 + 50 = 350 · Exact: 344 · close to 350, so sensible",
             notes="Choral: '296 is close to 300. 48 is close to 50. About 350.' Column: 14 ones, exchange; 14 tens, exchange; 3 hundreds. 344. ASK: 'Is 344 close to 350?'"),
        dict(prompt="Class 2A has 32 children. Class 2B has 31 children. A bus has 60 seats. Can both classes go on the bus?",
             work=eq("Estimate: {S} + {S} = {S}") + eqn("Exact: 32 + 31 = {B}") + frame(pick("Yes", "No")),
             a="30 + 30 = 60, about 60 · Exact: 63 · No, 63 is more than 60",
             notes="SAY: 'About 30 + 30 = 60. So it fits?' Pause. 'The estimate is very close to 60. Work it out exactly.' 32 + 31 = 63. 'No: 3 children have no seat.' ASK: 'When is an estimate not enough?' (when it is close to the limit)."),
    ],
    youdo=[
        dict(stars=1, prompt="Estimate 195 + 308.", svg=side(nl100(100, 200, 195, Wd=400), nl100(300, 400, 308, Wd=400)), work=eq("195 is close to {B}. 308 is close to {B}.") + eq("Estimate: {B} + {B} = {B}"), a="200 + 300 = 500"),
        dict(stars=1, prompt="Estimate 412 + 279. Then work it out exactly.", work=eq("Estimate: {S} + {S} = {S}") + eqn("Exact: 412 + 279 = {B}"),
             a="400 + 300 = 700 · Exact: 691"),
        dict(stars=1, prompt="Which hundred is each number closer to? Circle it.",
             work=frame("486: " + pick("400", "500")) + frame("219: " + pick("200", "300")) + frame("651: " + pick("600", "700")),
             a="500 · 200 · 700"),
        dict(stars=2, prompt="Estimate 705 − 194. Then work it out exactly.", work=eq("Estimate: {S} − {S} = {S}") + eqn("Exact: 705 − 194 = {B}"),
             a="700 − 200 = 500 · Exact: 511"),
        dict(stars=2, prompt="A school has 511 children. 97 children are on a trip. About how many children are at school? Then work it out.",
             work=eq("Estimate: {S} − {S} = {S}") + eqn("Exact: 511 − 97 = {B}"), a="About 500 − 100 = 400 · Exact: 414"),
        dict(stars=2, prompt="Yousef says 195 + 412 = 5107. Use an estimate to show it is not sensible.",
             work=eq("Estimate: {S} + {S} = {S}") + eqn("Exact: 195 + 412 = {B}"), a="200 + 400 = 600 · 5107 is far too big · Exact: 607"),
        dict(stars=3, prompt="A jug holds 813 ml of juice. Aisha pours out 495 ml. Is there enough juice left to fill a 300 ml cup?",
             work=eq("Estimate: {S} − {S} = {S}") + eqn("Exact: 813 − 495 = {B} ml") + frame(pick("Yes", "No")),
             a="800 − 500 = 300: too close to tell · Exact: 318 ml · Yes, 318 is more than 300"),
        dict(stars=3, prompt="Sara has 200 dirhams. Sara wants a toy for 135 dirhams and a book for 78 dirhams. Does Sara have enough money?",
             work="", a="see the yb23 block below"),
    ],
    exit=[
        dict(wide=True, prompt="Estimate 806 − 291.", work=eq("806 is close to {B}. 291 is close to {B}.") + eq("Estimate: {B} − {B} = {B}"), a="800 − 300 = 500"),
        dict(wide=True, prompt="Estimate 492 + 39. Change 492 to a close hundred. Change 39 to a close ten. Then work it out exactly.",
             work=eq("Estimate: {B} + {B} = {B}") + eqn("Exact: 492 + 39 = {B}"), a="500 + 40 = 540 (490 + 40 = 530 is also fine) · Exact: 531, close to the estimate"),
    ],
)

# ---------- Guide D (Y3 Aut B2 Step 20), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 20 · Estimate answers"
L["guide_url"] = "https://drive.google.com/file/d/1lVOCsJVcPV_OaxXP-FKb1m_2i7ztHT94/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Change each number to a close ten or hundred, work out the easy calculation, and use it to check if an exact answer is sensible: “___ is close to ___, so the answer is about ___.”</p>
<div class="dnm"><b>Do not miss:</b> an estimate tells you if an answer is sensible. When the estimate is very close to a limit, work it out exactly.</div>
<h4>Key model</h4><p>A number line from one hundred to the next with the halfway mark, beside the column method.</p>
<h4>Avoid</h4><p>Teaching rounding rules to learn by heart: use the number line. Changing a 2-digit number to 0.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, money, shapes, data.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Add hundreds: 300 + 500 = 800.</li><li>599 is closer to 600.</li><li>Subtract hundreds: 700 − 200 = 500.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say which hundred a number is closer to, practice on a number line first. Every estimate uses it. TA pre-teach: 119 + 486 on two number lines.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>estimate</b> = a number close to the answer</li><li><b>closer to</b> = nearer on the number line</li><li><b>about</b> = close to, not exact</li></ul>
<h4>Teacher words</h4><ul><li>“Which hundred is it closer to?”</li><li>“What is your estimate?”</li><li>“Is your answer close to your estimate? Is it sensible?”</li></ul>
<h4>Routine</h4><p>Find the close number for each, work out the estimate, work out the exact answer, compare the two.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>119 + 486: two number lines, estimate 600, exact 605.</li><li>Tiny's answer 327: the estimate 530 shows it is not sensible.</li></ol>
<h4>Watch for</h4><ul><li><b>Rounding by the first digit only (486 to 400):</b> “Look at the line. Is 486 past halfway?”</li><li><b>Changing 22 to 0:</b> “22 is close to 20. Keep the tens.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A gives the close number for the first number, B for the second, both say the estimate; swap.</p>
<h4>Watch for</h4><ul><li><b>38 to 0 in 604 + 38:</b> “38 is close to 40. Keep the tens.”</li><li><b>Bus problem: “Yes, 60 fits”:</b> “The estimate is right at the limit. Work it out exactly.”</li></ul>
<h4>If stuck</h4><p>Draw a number line for each number with the hundreds at the ends and the halfway mark in red.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep number lines on the tables. Exact calculations have grid paper.</p>
<h4>Skip if overloaded</h4><p>Protect: find the close hundred, estimate, compare. Leave the ★★★ juice and money problems until estimates are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>806 − 291: about 500. Shows: finds the close hundreds.</li><li>492 + 39: 500 + 40 = 540 (accept 490 + 40 = 530); exact 531. Shows: keeps the 2-digit number (39 is close to 40, not 0), then checks.</li></ul>
<h4>Show call</h4><p>Show a student's 286 + 315 = 501. “Estimate: 300 + 300 = 600. Is 501 sensible?” (No; exact 601: the last exchange was lost.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ is close to ___, so the answer is about ___.” “My answer is / is not close to my estimate, so it is / is not sensible.”</p><h4>Support</h4><p>Number lines with hundreds marked, a hundred square and place value charts.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have coins, 3D shapes and a clock on the table.")
L["learn_guide"] = _gd(point="An estimate is a close, easy answer. Use it to check if the exact answer is sensible.",
                       ell="Pre-teach 3 words only: estimate, closer to, about. Show “about” with a hand wobble.",
                       student="“___ is close to ___, so the answer is about ___.” Choral, partner, alone.",
                       tier2="Model before procedure: put the number on a line between two hundreds and point to the halfway mark.")
for p, g in zip(L["prereq"], [
    _gd(point="3 hundreds and 5 hundreds are 8 hundreds, because hundreds add like ones: 800.", say="“3 hundreds and 5 hundreds.”",
        ell="Frame: “3 hundreds and 5 hundreds is ___ hundreds.”",
        tier2="Hundred flats.",
        watch="Writing 8. Response: “8 hundreds is 800.”"),
    _gd(point="599 is only 1 away from 600 but 99 away from 500, so it is closer to 600.", say="“599 is 1 away from 600.”",
        ell="Frame: “599 is closer to ___.”",
        tier2="A number line from 500 to 600.",
        watch="Choosing 500 (first digit is 5). Response: “Look at the line. Where is 599?”",
        stuck="Gate: if this is not secure, practice on number lines before the lesson."),
    _gd(point="7 hundreds take away 2 hundreds leaves 5 hundreds, because hundreds subtract like ones: 500.", say="“7 hundreds take away 2 hundreds.”",
        ell="Frame: “7 hundreds take away 2 hundreds is ___ hundreds.”",
        tier2="Hundred flats.",
        watch="Writing 900 (adding). Response: “Take away. Start at 7 hundreds.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Estimate with close hundreds, then check the exact answer.", say="“119 is close to 100. 486 is close to 500.”",
        student="“119 is close to 100 and 486 is close to 500, so the answer is about 600.”",
        ell="Point on the number line; students echo “closer to”.",
        tier2="Students put a finger on 119 and 486 on printed lines.",
        watch="Estimating 400 + 100 = 500 (first digits). Response: “Is 486 past halfway? Which hundred is nearer?”"),
    _gd(point="Use an estimate to spot a mistake.", say="“About 530. Tiny said 327. Far away.”",
        student="“327 is not close to 530, so it is not sensible.”",
        ell="Frame: “___ is / is not close to my estimate.”",
        tier2="Mark 327 and 530 on a 300 to 600 line.",
        watch="“327 is fine.” Response: “How far is 327 from 530?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Estimate with a 3-digit and a 2-digit number.", say="“604 is close to 600. 38 is close to 40.”",
        student="“604 is close to 600 and 38 is close to 40, so the answer is about 640.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Two number lines: 600 to 700 and 30 to 40.",
        watch="600 + 0 = 600 (38 to 0). Response: “38 is close to 40. Keep the tens.”"),
    _gd(point="Estimate a subtraction.", say="“93 is close to 100.”",
        student="“The answer is about 200.”",
        ell="Frame: “93 is close to ___.”",
        tier2="A number line from 0 to 100 for 93.",
        watch="300 − 0 = 300. Response: “93 is nearly 100. Take about 100.”"),
    _gd(point="Estimate, then calculate, then compare.", say="“About 350. Now exactly.”",
        student="“344 is close to 350, so it is sensible.”",
        ell="Frame: “My answer is close to my estimate.”",
        tier2="Base 10 for the exact answer.",
        watch="Exact 334 (forgets an exchange). Response: “Check each column. Count the small 1s.”"),
    _gd(point="When an estimate is not enough.", say="“About 60. The bus has 60 seats. Too close to tell!”",
        student="“32 + 31 = 63. 63 is more than 60, so no.”",
        ell="Pre-teach “seats” and “enough” with chairs.",
        tier2="Two cube towers: 32 and 31; compare with 60.",
        watch="“Yes” from the estimate. Response: “The estimate is right at 60. Work it out exactly.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Estimate with close hundreds.",
        steps="1. 195 is closer to 200. 2. 308 is closer to 300. 3. 200 + 300 = 500.",
        tell="“Use the number line if you are not sure.”",
        ell="Say the stem after: “The answer is about ___.”",
        tier2="Printed lines 100 to 200 and 300 to 400.",
        watch="100 + 300 = 400 (195 to 100). Response: “Is 195 past halfway?”"),
    _gd(point="Estimate, then the exact answer on grid paper.",
        steps="1. 412 is close to 400; 279 is close to 300. 2. About 700. 3. Column: 11 ones, exchange; 9 tens; 6 hundreds: 691. 4. 691 is close to 700.",
        tell="“Estimate first. Then compare.”",
        ell="Frame: “My answer is close to my estimate, so it is sensible.”",
        tier2="Base 10 beside the grid.",
        watch="681 (forgets the exchanged ten). Response: “Add the small 1.”"),
    _gd(point="Which hundred is closer?",
        steps="1. Find the two hundreds each side. 2. Find the halfway mark (450, 250, 650). 3. Past halfway: the bigger hundred.",
        tell="“Find the halfway mark. Is the number past it?”",
        ell="Frame: “___ is closer to ___.”",
        tier2="Three printed number lines.",
        watch="651 to 600 (first digit). Response: “650 is halfway. 651 is past it.”"),
    _gd(point="Estimate a subtraction, then check the exact answer.",
        steps="1. 705 is close to 700; 194 is close to 200. 2. About 500. 3. Column: 5 − 4 = 1; 0 − 9: exchange, 10 − 9 = 1; 6 − 1 = 5. 4. 511 is close to 500.",
        tell="“The 0 tens needs an exchange.”",
        ell="Frame: “The answer is about ___.”",
        tier2="Base 10 for 705.",
        watch="691 (smaller from bigger in the tens). Response: “0 − 9? Exchange a hundred.”"),
    _gd(point="Estimate in a word problem.",
        steps="1. 511 is close to 500; 97 is close to 100. 2. About 400 at school. 3. Exact: 511 − 97 = 414.",
        tell="“Estimate first, then work it out.”",
        ell="Pre-teach “on a trip” and “at school”.",
        tier2="Draw a bar: 511 split into 97 and ?.",
        watch="Estimating 500 − 0. Response: “97 is nearly 100.”"),
    _gd(point="Use an estimate to show an answer is not sensible.",
        steps="1. 195 is close to 200; 412 is close to 400. 2. About 600. 3. 5107 is far too big. 4. Exact: 607.",
        tell="“Compare Yousef's answer with your estimate.”",
        ell="Frame: “5107 is not close to ___, so it is not sensible.”",
        tier2="Base 10 for the exact answer.",
        watch="Agreeing with 5107. Response: “Can two numbers under 500 make more than 5000?”",
        reveals="Uses an estimate as a check."),
    _gd(point="When the estimate is too close to tell, work it out exactly.",
        steps="1. 813 is close to 800; 495 is close to 500. 2. About 300: right at the cup size. 3. Exact: 813 − 495 = 318. 4. 318 is more than 300: yes.",
        tell="“Your estimate is right at 300. Work it out exactly.”",
        ell="Pre-teach “jug”, “pours” and “left”.",
        tier2="Base 10 for 813.",
        watch="Answering from the estimate only. Response: “Is about 300 enough to fill 300 ml for sure?”",
        reveals="Knows when an estimate is not enough. Skip if overloaded."),
    _gd(point="Estimate with close tens to decide.",
        steps="1. 135 is close to 140; 78 is close to 80. 2. About 220: more than 200. 3. Exact: 213 dirhams. 4. No, not enough.",
        tell="“Use close tens here. Hundreds would give 100 + 100 = 200: too rough.”",
        ell="Frame: “Sara has / does not have enough because ___.”",
        tier2="Play dirham coins and riyal notes, or base 10.",
        watch="Using 100 + 100 = 200 and saying yes. Response: “Close tens give a better estimate here.”",
        reveals="Chooses a sensible estimate. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Close hundreds are easy to subtract, so 800 − 300 = 500 tells us about how big 806 − 291 is.",
        ell="Read the task aloud once.",
        tier2="Number lines on the desk; no adult prompting.",
        watch="800 − 200 = 600 (291 to 200). Note it for tomorrow.",
        reveals="Finds the close hundreds."),
    _gd(point="The estimate (500 + 40) shows about how big the answer is, so we can see if the exact answer 531 is sensible.",
        ell="Read the task aloud once.",
        tier2="No adult prompting.",
        watch="Estimate 500 (39 to 0). Note who drops the 2-digit number.",
        reveals="Estimates and checks."),
]): p["guide"] = g

# ---------- Year build yb23 (24 Nov): compact problems (page cap 5), spaced warm-up, money in dirhams ----------
from defs._yb18 import upgrade as _up, calc as _calc, Wm as _Wm, wq as _wq, big as _big
from defs._yb18 import cards as _cards, choices as _ch2, slots as _slots
from defs._k_w09 import trk as _trk

ES = lambda op: eq("Estimate: {S} " + op + " {S} = {S}")
EX = ""   # the exact answer is worked and written on the grid


def _set(sec, i, **kw):
    p = L[sec][i]
    for k in ("svg", "work", "multistep"):
        if k in kw:
            p[k] = kw.pop(k)
    p.update(kw)


L["prereq"][0].update(q=f'<p class="big">300 + 500</p><p class="big">= {SBOX}</p>', calc=False, multistep=False)
L["prereq"][2].update(q=f'<p class="big">700 − 200</p><p class="big">= {SBOX}</p>', calc=False, multistep=False)
L["youdo"][2].update(work=frame("486 is closer to") + _ch2(["400", "500"]) + frame("219 is closer to") + _ch2(["200", "300"]) + frame("651 is closer to") + _ch2(["600", "700"]))
L["youdo"][2]["a"] = "500 · 200 · 700"
L["ido"][1]["svg"] = ""   # the claim is in the question (a small speech box left the cell empty)
_set("ido", 0, prompt="Estimate 119 + 486.", svg=side(nl100(100, 200, 119, Wd=420), nl100(400, 500, 486, Wd=420)), work=ES("+"),
     a="119 is close to 100, 486 is close to 500 · 100 + 500 = 600 · (exact 605: close to 600, so sensible)")
_set("ido", 1, work=ES("−") + frame("Is 327 sensible? " + pick("Yes", "No")),
     a="550 − 20 = 530 · 327 is far from 530, so it is not sensible · Tiny took away 220 · Exact: 525")
_set("wedo", 0, work=ES("+"), a="600 + 40 = 640 (exact 642)")
_set("wedo", 1, work=ES("−"), a="300 − 100 = 200 (exact 214)")
_set("wedo", 2, svg="", multistep=True, work=ES("+") + EX, a="300 + 50 = 350 · Exact: 344 · close to 350, so sensible")
_set("wedo", 3, multistep=True, work=ES("+") + frame(pick("Yes", "No")), a="30 + 30 = 60, too close to tell · Exact: 63 · No, 63 is more than 60")
_set("youdo", 0, work=ES("+"), a="200 + 300 = 500")
_set("youdo", 1, multistep=True, work=ES("+") + EX, a="400 + 300 = 700 · Exact: 691")
_set("youdo", 3, multistep=True, work=ES("−") + EX, a="700 − 200 = 500 · Exact: 511")
_set("youdo", 4, multistep=True, work=ES("−") + EX, a="About 500 − 100 = 400 · Exact: 414")
_set("youdo", 5, prompt="Yousef says 195 + 412 = 5107. Is it sensible? Explain why.", work=ES("+") + frame(pick("Yes", "No")),
     a="200 + 400 = 600 · No: 5107 is far too big · Exact: 607")
_set("youdo", 6, multistep=True, work=ES("−") + frame(pick("Yes", "No")), a="800 − 500 = 300: too close to tell · Exact: 318 ml · Yes, 318 is more than 300")
_set("youdo", 7, prompt="Sara has 200 dirhams. A toy costs 135 dirhams. A book costs 78 dirhams. Does Sara have enough for both?", multistep=True,
     work=ES("+") + frame(pick("Yes", "No")), a="140 + 80 = 220 · Exact: 213 dirhams · No, 213 is more than 200")
_set("exit", 0, work=ES("−"), a="800 − 300 = 500")
_set("exit", 1, prompt="Estimate 492 + 39. Then work it out exactly.", multistep=True, work=ES("+") + EX,
     a="500 + 40 = 540 (490 + 40 = 530 is also fine) · Exact: 531, close to the estimate")
L["ido"][0]["notes"] = ("SAY: '119. Is it closer to 100 or 200?' Point to the red halfway mark. '100.' '486 is past halfway: 500.' "
                        "'100 + 500 = 600. The answer is about 600.' Then work it out on the board: 605. ASK: 'Is 605 close to 600? So is it sensible?'")

WARM4 = [
    _calc("8 + 7 =", "15", "Addition", "fluency"),
    _Wm(_big("100 − {B} = 64"), "36", "100 − ___ = 64", "Complements to 100", "last week"),
    _Wm(_wq("Write in order. Smallest first.", _cards([325, 352, 235], w=96, h=60, fs=30)) + f'<div class="vis">{_slots(3, w=70)}</div>', "235, 325, 352", "Order 325, 352, 235. Smallest first.", "Place value", "last month"),
    _Wm(_wq("Count in 5s.", _trk([35, 40, 45, None], cell=64, h=56, fs=28)), "50", "35, 40, 45, ___", "Counting", "last term"),
]
NL = lambda lo, hi, v: {"k": "numberline", "from": lo, "to": hi, "step": 10, "labels": [lo, (lo + hi) // 2, hi], "marks": [v]}
COL = lambda op, a, b: {"k": "column", "op": op, "a": a, "b": b}
_up(L, {
    "prereq": [dict(intro="In this problem we add hundreds.", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}]),
               dict(intro="In this problem we find the closer hundred.", tools=[NL(500, 600, 599)]),
               dict(intro="In this problem we subtract hundreds.", tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}])],
    "ido": [dict(intro="In this problem we estimate 119 + 486.", steps=["119 is closer to 100.", "486 is closer to 500.", "100 + 500 = 600.", "The answer is about 600."],
                 tools=[NL(100, 200, 119), NL(400, 500, 486), COL("+", 119, 486)]),
            dict(intro="In this problem we check Tiny's answer.", steps=["547 is close to 550. 22 is close to 20.", "550 − 20 = 530.", "327 is far from 530: not sensible.", "Exact: 525."],
                 tools=[COL("-", 547, 22)])],
    "wedo": [dict(intro="In this problem we estimate 604 + 38.", steps=["604 is close to 600.", "38 is close to 40.", "600 + 40 = 640."], tools=[NL(30, 40, 38)]),
             dict(intro="In this problem we estimate 307 − 93.", steps=["307 is close to 300.", "93 is close to 100.", "300 − 100 = 200."], tools=[NL(0, 100, 93)]),
             dict(intro="In this problem we estimate, then work it out.", steps=["Estimate: 300 + 50 = 350.", "Exact on the grid: 344.", "344 is close to 350: sensible."], tools=[COL("+", 296, 48)]),
             dict(intro="In this problem 2 classes want to go on 1 bus.", steps=["Estimate: 30 + 30 = 60.", "Too close to 60 to tell.", "Exact: 32 + 31 = 63.", "63 is more than 60: No."], tools=[COL("+", 32, 31)])],
    "youdo": [dict(intro="In this problem we estimate 195 + 308.", tools=[NL(100, 200, 195), NL(300, 400, 308)]),
              dict(intro="In this problem we estimate, then work out 412 + 279.", tools=[COL("+", 412, 279)]),
              dict(intro="In this problem we find the closer hundred.", tools=[NL(400, 500, 486)]),
              dict(intro="In this problem we estimate, then work out 705 − 194.", tools=[COL("-", 705, 194)]),
              dict(intro="In this problem some children go on a trip.", tools=[COL("-", 511, 97)]),
              dict(intro="In this problem we check Yousef's answer.", tools=[COL("+", 195, 412)]),
              dict(intro="In this problem juice is poured out of a jug.", tools=[{"k": "jug", "value": 318}, COL("-", 813, 495)]),
              dict(intro="In this problem Sara wants to buy 2 things.", tools=[{"k": "coins", "bills": [100, 100], "price": "213 dirhams", "grade": "G2"}, COL("+", 135, 78)])],
    "exit": [dict(intro="In this problem we estimate 806 − 291.", steps=["806 is close to 800.", "291 is close to 300.", "800 − 300 = 500."], tools=[NL(800, 900, 806), NL(200, 300, 291)]),
             dict(intro="In this problem we estimate, then work out 492 + 39.", steps=["Estimate: 500 + 40 = 540.", "Exact: 531.", "531 is close to 540."], tools=[NL(400, 500, 492), COL("+", 492, 39)])],
}, WARM4, "In this lesson we will estimate. We change numbers to close tens or hundreds. Then we check if an answer is sensible.",
   "Count on from 8 with fingers; jump to 70, then to 100 on a number line; build each number with base 10; count in 5s on the hundred square.",
   learn=dict(intro="In this part we learn 3 words: estimate, closer to, about.",
              point="An estimate uses close, easy numbers. It is not exact, but it shows about how big the answer is, so we can spot an answer that is far away."))

# ---------------------------------------------------------------- qw3 (27 Nov): page cap without dropping problems from paper
# The renderer left 4 problems on the slides only (We Do 3 and 4, You Do 3 and 6: the Extra Practice PDF was full).
# Taken out instead: We Do 307 − 93 (the same estimate-only type as We Do 604 + 38), You Do ★ 412 + 279 (the same type
# as 195 + 308 and 705 − 194) and You Do ★★ school trip 511 − 97 (the same skill as 705 − 194), and the
# ★★ Yousef check (the same type as I Do Tiny). The bus problem's exact
# sum (32 + 31) is a box, no grid.
L["wedo"][3].update(multistep=False, work=ES("+") + eqn("Exact: 32 + 31 = {S}") + frame(pick("Yes", "No")))
L["youdo"].pop(5)   # Yousef 195 + 412 = 5107: the same "is it sensible?" type as I Do Tiny 547 − 22
L["youdo"].pop(4)
L["youdo"].pop(1)
L["wedo"].pop(1)

# ---------------------------------------------------------------- 26 Nov: support card on every problem + warm-up guides
from lessons import _gd as _gd0


def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _add_support(L, sup):
    for sec, lst in sup.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd0(support=s)


def _near(n, lo, hi, step=10):
    return _S([f"Make {n} with base 10.", f"Put it on a floor number line from {lo} to {hi}.", f"Stand on {n}. Walk to {lo} and to {hi}: which walk is shorter?"],
              [f"Draw a line from {lo} to {hi}. Mark the halfway point {(lo + hi) // 2} in red.", f"Mark {n}.", "Past halfway: the bigger one. Before: the smaller one."],
              f"“Which is {n} closer to: {lo} or {hi}?”", [NL(lo, hi, n)])


PV = lambda n: {"k": "pvchart", "cols": ["H", "T", "O"], "digits": n}
_add_support(L, {
    "prereq": [
        _S(["Put out 3 hundreds flats.", "Add 5 more flats.", "Count the flats: 8 hundreds. 800."], ["Draw a number line 0 to 1,000 in hundreds.", "Start at 300. Jump 500: 800."],
           "“3 hundreds and 5 hundreds make 8 hundreds.”", [PV(300), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[300, 800, "+500"]]}]),
        _near(599, 500, 600),
        _S(["Put out 7 hundreds flats.", "Take away 2 flats.", "Count: 5 hundreds. 500."], ["Draw a number line 0 to 1,000.", "Start at 700. Jump back 200: 500."],
           "“7 hundreds take away 2 hundreds is 5 hundreds.”", [PV(700), {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[700, 500, "−200"]]}]),
    ],
    "ido": [
        _S(["Make 119 and 486 with base 10.", "119 is 1 flat and a bit: about 1 flat (100).", "486 is nearly 5 flats (500).", "Count the flats: 6. About 600."],
           ["Draw 2 lines: 100 to 200 and 400 to 500.", "Mark 119 and 486 and the red halfway marks.", "100 + 500 = 600."],
           "“Use the closer hundreds. 100 + 500 is easy.”", [NL(100, 200, 119), NL(400, 500, 486), COL("+", 119, 486)]),
        _S(["Make 547 with base 10.", "Take away 2 tens and 2 ones.", "Still about 5 flats: about 530, not 327."], ["Draw a line 300 to 600.", "Mark 530 (estimate) and 327 (Tiny).", "They are far apart: not sensible."],
           "“Taking away 22 is a small change. The answer stays near 550.”", [{"k": "numberline", "from": 300, "to": 600, "step": 10, "labels": [300, 400, 500, 600], "marks": [327, 525, 530]}, COL("-", 547, 22)]),
    ],
    "wedo": [
        _S(["Make 604 with base 10: 6 flats, 4 ones.", "Make 38: 3 rods, 8 ones: nearly 4 rods.", "6 flats and 4 rods: about 640."],
           ["Draw a line 30 to 40. Mark 38 and the halfway 35.", "38 is closer to 40.", "600 + 40 = 640."], "“604 is nearly 600. 38 is nearly 40.”", [NL(600, 700, 604), NL(30, 40, 38)]),
        _S(["Make 296: nearly 3 flats.", "Make 48: nearly 5 rods.", "About 350.", "Now add exactly with base 10: 344."],
           ["Draw lines 200 to 300 and 40 to 50.", "Mark 296 and 48.", "300 + 50 = 350. Compare with 344."], "“Estimate first. Then check the exact answer is close.”",
           [NL(200, 300, 296), NL(40, 50, 48), COL("+", 296, 48)]),
        _S(["Make towers: 32 cubes and 31 cubes.", "Put them next to a tower of 60.", "32 + 31 is taller than 60: 63."],
           ["Draw a bar of 60 seats.", "Draw a bar of 32 + 31 under it.", "It is 3 longer: no."], "“The estimate is 60, right at the limit. Work it out exactly.”",
           [{"k": "barmodel", "mode": "compare", "bars": [{"label": "children", "value": 63}, {"label": "seats", "value": 60}], "diff": "?", "answer": 3}, COL("+", 32, 31)]),
    ],
    "youdo": [
        _S(["Make 195: nearly 2 flats.", "Make 308: just over 3 flats.", "2 flats + 3 flats = 5 flats: about 500."],
           ["Draw lines 100 to 200 and 300 to 400.", "Mark 195 and 308 and the halfway marks.", "200 + 300 = 500."], "“195 is nearly 200. 308 is nearly 300.”",
           [NL(100, 200, 195), NL(300, 400, 308)]),
        _S(["Put each number on a floor number line between its hundreds.", "Find the halfway: 450, 250, 650.", "Past halfway: the bigger hundred."],
           ["Draw 3 lines: 400 to 500, 200 to 300, 600 to 700.", "Mark 486, 219, 651 and the halfway marks."], "“Is it past halfway?”",
           [NL(400, 500, 486), NL(200, 300, 219), NL(600, 700, 651)]),
        _S(["Make 705: 7 flats, 5 ones.", "194 is nearly 2 flats: take away 2 flats. About 500.", "Now take away 194 exactly: exchange a flat for 10 rods. 511."],
           ["Draw lines 700 to 800 and 100 to 200.", "Mark 705 and 194.", "700 − 200 = 500. 511 is close."], "“Estimate first. Is 511 close to 500?”",
           [NL(700, 800, 705), NL(100, 200, 194), COL("-", 705, 194)]),
        _S(["Fill a jug to 813 ml (or make 813 with base 10).", "Pour out about 500: about 300 left.", "Too close to 300 to be sure: subtract exactly, 318."],
           ["Draw a bar: 813 split into 495 and ?.", "Estimate 800 − 500 = 300.", "Exact: 318. 318 is more than 300: yes."], "“Close to the limit? Work it out exactly.”",
           [{"k": "jug", "value": 813, "max": 1000, "step": 100}, {"k": "barmodel", "mode": "partwhole", "whole": 813, "parts": [495, "?"], "unit": "ml", "answer": 318}, COL("-", 813, 495)]),
        _S(["Use play notes: 2 notes of 100 dh (200 dh).", "Price tags: 135 dh and 78 dh: about 140 + 80 = 220.", "220 is more than 200: not enough."],
           ["Draw a bar of 200 dh.", "Draw 135 + 78 under it.", "It is longer: no."], "“Close tens give a better estimate here.”",
           [{"k": "coins", "bills": [100, 100], "price": "213 dirhams", "grade": "G2"}, COL("+", 135, 78)]),
    ],
    "exit": [
        _S(["Make 806 and 291 with base 10.", "806 is about 8 flats. 291 is about 3 flats.", "8 − 3 = 5 flats: about 500."], ["Draw lines 800 to 900 and 200 to 300.", "Mark 806 and 291.", "800 − 300 = 500."],
           "“806 is nearly 800. 291 is nearly 300.”", [NL(800, 900, 806), NL(200, 300, 291)]),
        _S(["Make 492: nearly 5 flats.", "Make 39: nearly 4 rods.", "About 540. Add exactly: 531."], ["Draw lines 400 to 500 and 30 to 40.", "Mark 492 and 39.", "500 + 40 = 540."],
           "“Estimate, then check: 531 is close to 540.”", [NL(400, 500, 492), NL(30, 40, 39), COL("+", 492, 39)]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="Box 1: we add 8 and 7.", steps=["Start at 8.", "Add 2 to make 10.", "5 more: 15."], point="Making 10 first is easier: 8 + 2 = 10, then 10 + 5 = 15.",
         ell="Frame: “8 + 7 = ___.”", tier2="Use a double ten frame.", watch="Writing 14. Response: “Count on 7 from 8.”",
         tools=[{"k": "tenframe", "count": 8, "count2": 7, "frames": 2}],
         support=_S(["Put 8 counters in a ten frame.", "Add 7: 2 fill the frame, 5 go in the next.", "10 and 5: 15."], ["Number line 0 to 20: jump 8 to 10, then 10 to 15."],
                    "“Make 10 first.”", [{"k": "tenframe", "count": 8, "count2": 7, "frames": 2}])),
    _gd0(intro="Box 2: we find the missing part of 100.", steps=["Start at 64.", "Jump to 70: 6.", "Jump to 100: 30.", "6 + 30 = 36."], point="64 and the missing part make 100, so we count on from 64 to 100.",
         ell="Frame: “64 and ___ make 100.”", tier2="Use a hundred square.", watch="Writing 46. Response: “Count on from 64 to 100.”",
         tools=[{"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[64, 70, "+6"], [70, 100, "+30"]]}],
         support=_S(["Make 64 with 6 rods and 4 cubes.", "Add cubes to make 70: 6.", "Add rods to make 100: 3 rods.", "Added: 36."], ["Hundred square: start on 64, count on to 100."],
                    "“How much more to make 100?”", [{"k": "hundred", "shade": [64]}])),
    _gd0(intro="Box 3: we order 3 numbers.", steps=["All have 3 hundreds or 2 hundreds: 235 is smallest.", "325 and 352: look at the tens.", "2 tens &lt; 5 tens: 325 next."], point="We compare the biggest place first: hundreds, then tens.",
         ell="Frame: “___ is the smallest.”", tier2="Build each with base 10.", watch="Ordering by the last digit. Response: “Look at the hundreds first.”",
         tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 235}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 325}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 352}],
         support=_S(["Build 325, 352 and 235 with base 10.", "Count the flats: 235 has the fewest.", "Same flats? Count the rods."], ["Draw a number line 200 to 400.", "Mark the 3 numbers. Read left to right."],
                    "“Hundreds first, then tens.”", [{"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": [200, 250, 300, 350, 400], "marks": [235, 325, 352]}])),
    _gd0(intro="Box 4: we count in 5s.", steps=["35, 40, 45.", "5 more: 50."], point="Each number is 5 more than the one before.", ell="Frame: “After 45 comes ___.”",
         tier2="Use a hundred square with the 5s shaded.", watch="Writing 46. Response: “Count in 5s, not 1s.”",
         tools=[{"k": "hundred", "multiples": 5, "window": [31, 60]}],
         support=_S(["Count 5 cubes at a time onto towers: 35, 40, 45, 50."], ["Number line 30 to 60: jump 5 each time."], "“Add 5 each time.”",
                    [{"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The number line to the nearest 10 or 100 first, then the exact column method, then the estimate line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}, {"k": "rekenrek", "beads": 20, "show": 15}],
        [{"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[64, 70, "+6"], [70, 100, "+30"]]}, {"k": "hundred", "shade": [64]}],
        [{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 235}, {"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": [200, 250, 300, 350, 400], "marks": [235, 325, 352]}, {"k": "base10", "a": 235, "op": "show"}],
        [{"k": "hundred", "multiples": 5, "window": [31, 60]}, {"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[300, 800, "+500"]]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}],
        [{"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [599]}, {"k": "estimateline", "from": 500, "to": 600, "n": 599, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[700, 500, "−200"]]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}],
    ],
    "ido": [
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [119]}, {"k": "column", "op": "+", "a": 119, "b": 486}, {"k": "estimateline", "from": 100, "to": 200, "n": 119, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 300, "to": 600, "step": 10, "labels": [300, 400, 500, 600], "marks": [327, 525, 530]}, {"k": "column", "op": "-", "a": 547, "b": 22}, {"k": "estimateline", "from": 300, "to": 600, "n": 327, "half": True, "ticks": "none"}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 10, "labels": [30, 35, 40], "marks": [38]}, {"k": "estimateline", "from": 30, "to": 40, "n": 38, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [296]}, {"k": "column", "op": "+", "a": 296, "b": 48}, {"k": "estimateline", "from": 200, "to": 300, "n": 296, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 30, "to": 70, "step": 10, "labels": [30, 32, 62, 63, 70], "jumps": [[32, 62, "+30"], [62, 63, "+1"]]}, {"k": "column", "op": "+", "a": 32, "b": 31}, {"k": "pvchart", "digits": 32}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [195]}, {"k": "estimateline", "from": 100, "to": 200, "n": 195, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [486]}, {"k": "estimateline", "from": 400, "to": 500, "n": 486, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [705]}, {"k": "column", "op": "-", "a": 705, "b": 194}, {"k": "estimateline", "from": 700, "to": 800, "n": 705, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 300, "to": 900, "step": 100, "labels": [300, 318, 413, 813, 900], "jumps": [[813, 413, "−400"], [413, 318, "−95"]]}, {"k": "column", "op": "-", "a": 813, "b": 495}, {"k": "pvchart", "digits": 813}],
        [{"k": "numberline", "from": 0, "to": 200, "step": 1, "labels": [0, 100, 200], "jumps": [[0, 100, "+100"], [100, 200, "+100"]], "label": "riyals (QR)"}, {"k": "column", "op": "+", "a": 135, "b": 78}, {"k": "pvchart", "digits": 135}],
    ],
    "exit": [
        [{"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": [800, 850, 900], "marks": [806]}, {"k": "estimateline", "from": 800, "to": 900, "n": 806, "half": True, "ticks": "none"}],
        [{"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [492]}, {"k": "column", "op": "+", "a": 492, "b": 39}, {"k": "estimateline", "from": 400, "to": 500, "n": 492, "half": True, "ticks": "none"}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 7, "frames": 2}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}),
        ({"k": "hundred", "shade": [64]}, {"k": "numberline", "from": 60, "to": 100, "step": 5, "labels": "all", "jumps": [[64, 70, "+6"], [70, 100, "+30"]]}),
        ([{"k": "base10", "a": 235, "op": "show"}, {"k": "pvchart", "digits": 235}], {"k": "numberline", "from": 200, "to": 400, "step": 10, "labels": [200, 250, 300, 350, 400], "marks": [235, 325, 352]}),
        ({"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "jumps": [[35, 40, "+5"], [40, 45, "+5"], [45, 50, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [31, 60]}),
    ],
    "prereq": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 300}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[300, 800, "+500"]]}),
        ({"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [599]}, [{"k": "estimateline", "from": 500, "to": 600, "n": 599, "half": True, "ticks": "none"}, {"k": "numberline", "from": 500, "to": 600, "step": 10, "labels": [500, 550, 600], "marks": [599]}]),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 700}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "jumps": [[700, 500, "−200"]]}),
    ],
    "ido": [
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [119]}, {"k": "column", "op": "+", "a": 119, "b": 486}),
        ({"k": "numberline", "from": 300, "to": 600, "step": 10, "labels": [300, 400, 500, 600], "marks": [327, 525, 530]}, [{"k": "estimateline", "from": 300, "to": 600, "n": 327, "half": True, "ticks": "none"}, {"k": "column", "op": "-", "a": 547, "b": 22}]),
    ],
    "wedo": [
        ({"k": "numberline", "from": 600, "to": 700, "step": 10, "labels": [600, 650, 700], "marks": [604]}, [{"k": "estimateline", "from": 30, "to": 40, "n": 38, "half": True, "ticks": "none"}, {"k": "numberline", "from": 30, "to": 40, "step": 10, "labels": [30, 35, 40], "marks": [38]}]),
        ({"k": "numberline", "from": 200, "to": 300, "step": 10, "labels": [200, 250, 300], "marks": [296]}, {"k": "column", "op": "+", "a": 296, "b": 48}),
        ({"k": "barmodel", "mode": "compare", "bars": [{"label": "children", "value": 63}, {"label": "seats", "value": 60}], "diff": "?", "answer": 3}, {"k": "column", "op": "+", "a": 32, "b": 31}),
    ],
    "youdo": [
        ({"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [195]}, [{"k": "estimateline", "from": 100, "to": 200, "n": 195, "half": True, "ticks": "none"}, {"k": "numberline", "from": 100, "to": 200, "step": 10, "labels": [100, 150, 200], "marks": [195]}]),
        ({"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [486]}, [{"k": "estimateline", "from": 400, "to": 500, "n": 486, "half": True, "ticks": "none"}, {"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [486]}]),
        ({"k": "pvchart", "digits": 705}, {"k": "numberline", "from": 700, "to": 800, "step": 10, "labels": [700, 750, 800], "marks": [705]}),
        ({"k": "jug", "value": 318}, {"k": "barmodel", "mode": "partwhole", "whole": 813, "parts": [495, "?"], "unit": "ml", "answer": 318}),
        ({"k": "coins", "bills": [100, 100], "price": "213 dirhams", "grade": "G2"}, {"k": "barmodel", "mode": "partwhole", "whole": "?", "parts": [135, 78], "answer": 213}),
    ],
    "exit": [
        ({"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": [800, 850, 900], "marks": [806]}, [{"k": "estimateline", "from": 800, "to": 900, "n": 806, "half": True, "ticks": "none"}, {"k": "numberline", "from": 800, "to": 900, "step": 10, "labels": [800, 850, 900], "marks": [806]}]),
        ({"k": "numberline", "from": 400, "to": 500, "step": 10, "labels": [400, 450, 500], "marks": [492]}, {"k": "column", "op": "+", "a": 492, "b": 39}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7, 'frames': 2}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[35, 36, 37], answer=36, correct_when='Shows 36 (the number cards): 36', tool={'k': 'numberline', 'from': 60, 'to': 100, 'step': 5, 'labels': 'all', 'jumps': [[64, 70, '+6'], [70, 100, '+30']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [234, 235, 236], 'answer': 235, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [324, 325, 326], 'answer': 325, 'card': 'number'}, {'prompt': 'then ___.', 'choices': [351, 352, 353], 'answer': 352, 'card': 'number'}], correct_when='Says it (or points while the adult says it): 235, 325, 352', tool={'k': 'pvchart', 'cols': ['H', 'T', 'O'], 'digits': 235}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[40, 50, 60], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'hundred', 'multiples': 5, 'window': [31, 60]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 300 + 500 with your number cards.', choices=[700, 800, 900], answer=800, correct_when='Shows 800 (number cards, arrow cards or base ten): 800', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all', 'jumps': [[300, 800, '+500']]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 599 closer to 500 or 600?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: 600', tool={'k': 'numberline', 'from': 500, 'to': 600, 'step': 10, 'labels': [500, 550, 600], 'marks': [599]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 700 − 200 with your number cards.', choices=[400, 500, 600], answer=500, correct_when='Shows 500 (number cards, arrow cards or base ten): 500', tool={'k': 'numberline', 'from': 0, 'to': 1000, 'step': 100, 'labels': 'all', 'jumps': [[700, 500, '−200']]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 119 + 486 with your number cards.', choices=[604, 605, 606], answer=605, correct_when='Shows 605 (number cards, arrow cards or base ten): 119 is close to 100, 486 is close to 500 · 100 + 500 = 600 · (exact 605: close to 600, so ...', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10, 'labels': [100, 150, 200], 'marks': [119]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 547 − 22 with your number cards.', choices=[524, 525, 526], answer=525, correct_when='Shows 525 (number cards, arrow cards or base ten): 550 − 20 = 530 · 327 is far from 530, so it is not sensible · Tiny took away 220 · Exact ...', tool={'k': 'numberline', 'from': 300, 'to': 600, 'step': 10, 'labels': [300, 400, 500, 600], 'marks': [327, 525, 530]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 604 + 38 with your number cards.', choices=[641, 642, 643], answer=642, correct_when='Shows 642 (number cards, arrow cards or base ten): 600 + 40 = 640 (exact 642)', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 10, 'labels': [30, 35, 40], 'marks': [38]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 296 + 48 with your number cards.', choices=[343, 344, 345], answer=344, correct_when='Shows 344 (number cards, arrow cards or base ten): 300 + 50 = 350 · Exact: 344 · close to 350, so sensible', tool={'k': 'numberline', 'from': 200, 'to': 300, 'step': 10, 'labels': [200, 250, 300], 'marks': [296]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 32 + 31 with your number cards.', choices=[62, 63, 64], answer=63, correct_when='Shows 63 (the number cards): 30 + 30 = 60, too close to tell · Exact: 63 · No, 63 is more than 60', tool={'k': 'numberline', 'from': 30, 'to': 70, 'step': 10, 'labels': [30, 32, 62, 63, 70], 'jumps': [[32, 62, '+30'], [62, 63, '+1']]}),
    ],
    "youdo": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[490, 500, 510], answer=500, correct_when='Points to or taps 500: 200 + 300 = 500', tool={'k': 'numberline', 'from': 100, 'to': 200, 'step': 10, 'labels': [100, 150, 200], 'marks': [195]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ and ... and ....', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': '500 and ___ and ....', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}, {'prompt': '500 and 200 and ___.', 'choices': [699, 700, 701], 'answer': 700, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 500 · 200 · 700', tool={'k': 'numberline', 'from': 400, 'to': 500, 'step': 10, 'labels': [400, 450, 500], 'marks': [486]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 705 − 194 with your number cards.', choices=[510, 511, 512], answer=511, correct_when='Shows 511 (number cards, arrow cards or base ten): 700 − 200 = 500 · Exact: 511', tool={'k': 'numberline', 'from': 700, 'to': 800, 'step': 10, 'labels': [700, 750, 800], 'marks': [705]}),
        dict(mode='say', prompt='Tell me your answer.', frame='800 − 500 = ___: too close to tell.', correct_when='Says it (or points while the adult says it): 800 − 500 = 300: too close to tell · Exact: 318 ml · Yes, 318 is more than 300', tool={'k': 'numberline', 'from': 300, 'to': 900, 'step': 100, 'labels': [300, 318, 413, 813, 900], 'jumps': [[813, 413, '−400'], [413, 318, '−95']]}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[210, 220, 230], answer=220, correct_when='Shows 220 (number cards, arrow cards or base ten): 140 + 80 = 220 · Exact: 213 dirhams · No, 213 is more than 200', tool={'k': 'numberline', 'from': 0, 'to': 200, 'step': 1, 'labels': [0, 100, 200], 'jumps': [[0, 100, '+100'], [100, 200, '+100']], 'label': 'riyals (QR)'}),
    ],
    "exit": [
        dict(mode='tap', card='number', prompt='Point to the missing number.', choices=[490, 500, 510], answer=500, correct_when='Points to or taps 500: 800 − 300 = 500', tool={'k': 'numberline', 'from': 800, 'to': 900, 'step': 10, 'labels': [800, 850, 900], 'marks': [806]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 492 + 39 with your number cards.', choices=[530, 531, 532], answer=531, correct_when='Shows 531 (number cards, arrow cards or base ten): 500 + 40 = 540 (490 + 40 = 530 is also fine) · Exact: 531, close to the estimate', tool={'k': 'numberline', 'from': 400, 'to': 500, 'step': 10, 'labels': [400, 450, 500], 'marks': [492]}),
    ],
})
