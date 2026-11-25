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
<h4>Watch for</h4><ul><li><b>93 to 90 in 307 − 93, then 300 − 90:</b> fine. “Both are good estimates. Which is easier?”</li><li><b>Bus problem: “Yes, 60 fits”:</b> “The estimate is right at the limit. Work it out exactly.”</li></ul>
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
    _gd(point="Add hundreds.", say="“3 hundreds and 5 hundreds.”",
        ell="Frame: “3 hundreds and 5 hundreds is ___ hundreds.”",
        tier2="Hundred flats.",
        watch="Writing 8. Response: “8 hundreds is 800.”"),
    _gd(point="Which hundred is a number closer to?", say="“599 is 1 away from 600.”",
        ell="Frame: “599 is closer to ___.”",
        tier2="A number line from 500 to 600.",
        watch="Choosing 500 (first digit is 5). Response: “Look at the line. Where is 599?”",
        stuck="Gate: if this is not secure, practice on number lines before the lesson."),
    _gd(point="Subtract hundreds.", say="“7 hundreds take away 2 hundreds.”",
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
    _gd(point="Estimate a subtraction.",
        ell="Read the task aloud once.",
        tier2="Number lines on the desk; no adult prompting.",
        watch="800 − 200 = 600 (291 to 200). Note it for tomorrow.",
        reveals="Finds the close hundreds."),
    _gd(point="Estimate, then the exact answer.",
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
    "exit": [dict(intro="In this problem we estimate 806 − 291.", steps=["806 is close to 800.", "291 is close to 300.", "800 − 300 = 500."]),
             dict(intro="In this problem we estimate, then work out 492 + 39.", steps=["Estimate: 500 + 40 = 540.", "Exact: 531.", "531 is close to 540."])],
}, WARM4, "In this lesson we will estimate. We change numbers to close tens or hundreds. Then we check if an answer is sensible.",
   "Count on from 8 with fingers; jump to 70, then to 100 on a number line; build each number with base 10; count in 5s on the hundred square.",
   learn=dict(intro="In this part we learn 3 words: estimate, closer to, about.",
              point="An estimate uses close, easy numbers. It is not exact, but it shows about how big the answer is, so we can spot an answer that is far away."))
