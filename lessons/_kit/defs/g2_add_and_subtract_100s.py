"""G2 · Add and subtract 100s.
Sources: WRM Y3 Autumn Block 2 Step 4 teaching slides, worksheet and answers, and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: base 10 and place value counters in a compact Hundreds / Tens /
Ones chart (hundreds added sit in a dashed blue ring, hundreds taken away are crossed out), part-whole models for
partitioning, base 10 to cross out. A mental step: no column method, never crosses 1,000."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd, coins_svg
from defs._yb15 import fh, plus_flats, roomy, fr, frs, big, vis, w4, pvs, groups, poly, PV

PW = lambda whole, parts: {"k": "partwhole", "whole": whole, "parts": parts}
HUND = lambda a, b: {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [a, b]}

W4, WARM = w4([
    dict(q=big("13 − 5 = {B}"), a="8", slide="13 − 5 = ___", strand="Subtract facts", when="fluency", calc=True),
    dict(q=f'Count the sides.{vis(poly(5))}{big("{B} sides")}', a="5 sides", slide="How many sides does this shape have?", strand="Shapes", when="last term"),
    dict(q=f'Count the money.{vis(coins_svg([25, 10, 10], grade="Grade 2"))}<p class="frame">{BOX} dirhams</p>', a="45 dirhams",
         slide="Count the money: 25 dh, 10 dh, 10 dh. ___ dirhams", strand="Money", when="last month"),
    dict(q=f'How many counters?{vis(groups(5, 3, r=8))}<p class="frame">5 × 3 = {BOX}</p>', a="15",
         slide="5 groups of 3. 5 × 3 = ___", strand="Multiply", when="last week"),
])

L = dict(
    id="G2_Add_and_subtract_100s", warm_h=30, check_h=46,
    tools=["pvchart", "flat", "partwhole", "numberline", "pv100"],
    grade="Grade 2",
    title="Add and subtract 100s",
    ican="I can add and subtract 100s. I know only the hundreds digit changes.",
    ccss="2.NBT.B.7, 2.NBT.B.8",
    wrm="WRM Year 3 · Autumn Block 2 · Step 4",
    warm_domains=["Subtract facts", "Shapes", "Money", "Multiply"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=big("8 − 5 = {B}"), a="3", slide="8 − 5 = ___", calc=True),
        dict(q=f'How many hundreds?{vis(svg.base10_hto(4, 6, 1, s=5))}{big("461 has {B} hundreds")}', a="4", slide="461 has ___ hundreds"),
        dict(q=f'Write the number.{vis(pvs(5, 2, 0))}{big("{B}")}', a="520", slide="5 hundreds and 2 tens. Write the number."),
    ],
    intro=dict(
        vocab=[("hundreds", "100 is 1 hundred: 1 flat"), ("place", "hundreds, tens or ones"), ("inverse", "add undoes subtract: 921 − 200 = 721, 721 + 200 = 921")],
        svg=pvs(4, 3, 4, kind="b", add=(2, 0, 0)),
        rule="Add or subtract 100s: only the hundreds digit changes. I know 4 + 2 = 6, so 4 hundreds + 2 hundreds = 6 hundreds.",
        stem="___ hundreds plus ___ hundreds is ___ hundreds.",
    ),
    ido=[
        dict(prompt="Use base 10. Work out 434 + 200.", svg=roomy(pvs(4, 3, 4, kind="b", add=(2, 0, 0))), work=fr("= {B}"),
             a="4 hundreds plus 2 hundreds is 6 hundreds · 434 + 200 = 634",
             notes="DO: Build 434. SAY: “200 is 2 hundreds.” Put 2 flats in the hundreds. SAY: “I know 4 + 2 = 6, so 4 hundreds plus 2 hundreds is 6 hundreds. 434 + 200 = 634.” ASK: “Which places stayed the same?” (tens and ones)."),
        dict(prompt="Use base 10. Work out 634 − 400.", svg=roomy(pvs(6, 3, 4, kind="b", cross=(4, 0, 0))), work=fr("= {B}"),
             a="6 hundreds minus 4 hundreds is 2 hundreds · 634 − 400 = 234",
             notes="THINK ALOUD: “400 is 4 hundreds. I cross out 4 flats.” “I know 6 − 4 = 2, so 6 hundreds minus 4 hundreds is 2 hundreds. 634 − 400 = 234.” Point: the 3 tens and 4 ones did not move."),
    ],
    wedo=[
        dict(prompt="Partition 523. 1. Work out 500 + 200. 2. Work out 523 + 200.", svg=svg.part_whole(523, [500, 20, 3], r=34),
             work=fr("1. {B}") + fr("2. {B}"), a="700 · 723",
             notes="SAY: “523 is 500, 20 and 3.” ASK: “Add 200 to which part?” (the 500). “500 + 200 = 700. Put the parts back: 700, 20 and 3 is 723.” Partners say the stem."),
        dict(prompt="Complete the part-whole model.", svg=svg.part_whole(412, [300, None], r=46), work="", a="112 · 412 − 300 = 112",
             notes="ASK: “The whole is 412. One part is 300. What is the other part?” SAY: “4 hundreds minus 3 hundreds is 1 hundred. The tens and ones stay: 112.” Check: 300 + 112 = 412."),
        dict(prompt="Ahmed says 547 − 400 = 507. 1. Circle True or False. 2. Work out 547 − 400.", svg=roomy(pvs(5, 4, 7)),
             work=choices(["True", "False"]) + fr("= {B}"), a="False · 147",
             notes="ASK: “400 is how many hundreds?” (4). “Which place has the hundreds?” Take 4 hundred counters. SAY: “1 hundred, 4 tens, 7 ones: 147. Ahmed took 4 tens.”"),
        dict(prompt="Sara subtracts 200 from a number. Sara gets 721. Find the number Sara started with.", svg=roomy(pvs(7, 2, 1)), work=fr("Start: {B}"),
             a="921 (721 + 200 = 921)",
             notes="SAY: “Subtract 200 took us to 721. Go back: add 200.” “7 hundreds plus 2 hundreds is 9 hundreds: 921.” Check: 921 − 200 = 721. Name it: “Add is the inverse of subtract.”"),
    ],
    youdo=[
        dict(stars=1, prompt="Omar has 351 stickers. Omar gets 300 more. Work out 351 + 300.", svg=roomy(pvs(3, 5, 1, add=(3, 0, 0))), work=fr("= {B}"), a="651 stickers"),
        dict(stars=1, prompt="Cross out 4 hundreds. Work out 726 − 400.", svg=svg.base10_hto(7, 2, 6, s=5), work=fr("= {B}"), a="326"),
        dict(stars=1, prompt="Use the counters. Work out 400 + 300.", svg=roomy(pvs(4, 0, 0, add=(3, 0, 0))), work=fr("= {B}"), a="700"),
        dict(stars=2, prompt="Complete the part-whole model.", svg=svg.part_whole(872, [572, None], r=46), work="", a="300"),
        dict(stars=2, wide=True, prompt="Find the missing numbers.", work=frs("148 + {B} = 648", "397 − {B} = 197"), a="500 · 200"),
        dict(stars=2, prompt="Amal says 736 − 700 = 036. 1. Is Amal correct? 2. Write the answer.", svg=roomy(pvs(7, 3, 6, cross=(7, 0, 0))), work=yes_no() + fr("= {B}"), a="No · 36 (0 hundreds: we do not write the 0 in front)"),
        dict(stars=3, wide=True, prompt="Eman starts with 731. Eman subtracts 300. Tamim starts with 231. Tamim adds some hundreds. They finish with the same number. How many did Tamim add?",
             work=fr("1. 731 − 300 = {B}") + fr("2. 231 + {B} = {B}"), a="431 · 231 + 200 = 431 · Tamim added 200"),
        dict(stars=3, wide=True, prompt="A shop has 295 cakes. It bakes 400 more cakes. Then it sells 100 cakes. How many cakes now?",
             work=fr("1. 295 + 400 = {B}") + fr("2. {B} − 100 = {B} cakes"), a="695 · 695 − 100 = 595 cakes"),
    ],
    exit=[
        dict(wide=True, prompt="Complete.", work=frs("462 + 300 = {B}", "845 − 800 = {B}"), a="762 · 45"),
        dict(wide=True, prompt="I know 9 − 5 = 4. 1. Complete. 2. Circle the place that changed.", work=fr("963 − 500 = {B}") + choices(["hundreds", "tens", "ones"]),
             a="463 · hundreds"),
    ],
)
L["student_intro"] = "In this lesson we will add and subtract 100s. We will see that only the hundreds digit changes."

# ---------- Guide D (Y3 Aut B2 Step 4), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 2 · Step 4 · Add and subtract 100s"
L["guide_url"] = "https://drive.google.com/file/d/1WDxaC6vsRcGcD0axXYK92EdF6fI_04jK/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding or subtracting 100s changes only the hundreds digit; the tens and ones stay the same: “I know 8 − 5 = 3, so 8 hundreds minus 5 hundreds is 3 hundreds.”</p>
<div class="dnm"><b>Do not miss:</b> say the amount as hundreds (“200 is 2 hundreds”) and use the fact you know. No 0 in front: 736 − 700 = 36, not 036.</div>
<h4>Key model</h4><p>Hundred flats (or 100 counters) on a Hundreds / Tens / Ones chart; part-whole models to partition.</p>
<h4>Avoid</h4><p>The column method, crossing 1,000, and “just add a zero”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract facts, shapes, money, multiply.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Facts within 10: 8 − 5.</li><li>The hundreds digit of 461.</li><li>Read place value counters: 520.</li></ul>
<div class="dnm"><b>Gate:</b> if facts within 10 are not automatic, the step falls apart. Practice the facts aloud first; run the instructional assistant pre-teach (100 more and 100 less with base 10).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>hundreds</b> = 100 is 1 hundred, 1 flat</li><li><b>place</b> = hundreds, tens or ones</li><li><b>inverse</b> = add undoes subtract</li></ul>
<h4>Teacher words</h4><ul><li>“How many hundreds are you adding or subtracting?”</li><li>“Which place changed? Which stayed the same?”</li><li>“If you know 8 − 5 = 3, what is 800 − 500?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build the number with flats on the chart.</li><li>“How many hundreds am I adding or taking away?”</li><li>Add or take away flats in the hundreds only.</li><li>“Which place changed? Which stayed the same?”</li><li>Link to the fact: “I know 4 + 2 = 6, so 6 hundreds.”</li></ol>
<h4>Watch for</h4><ul><li><b>Counts flats one by one:</b> “You know 4 + 2. So 4 hundreds plus 2 hundreds is?”</li><li><b>Says “6” not “6 hundreds”:</b> name the place every time.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the fact (“5 + 2 = 7”), partner B says the hundreds (“500 + 200 = 700”). Swap.</p>
<h4>Watch for</h4><ul><li><b>Wrong place (547 − 400 = 507):</b> “Which place has the 4 hundreds? Take counters from there.”</li><li><b>Inverse the wrong way (721 − 200):</b> “Go back. Undo subtract with add.”</li></ul>
<h4>If stuck</h4><p>Drop to the fact: “What is 3 + 2?”, then “so 3 hundreds + 2 hundreds”.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep flats, 100 counters and a place value chart on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add and subtract 100s on the chart and the fact link. Leave the ★★★ Eman and Tamim and cakes problems until flats are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>462 + 300 = 762 and 845 − 800 = 45. Shows: adds and subtracts 100s; no 0 in front.</li><li>963 − 500 = 463; the hundreds changed. Shows: uses the fact and names the place.</li></ul>
<h4>Show call</h4><p>Show “547 − 400 = 507. True or false?” “Which place changed? Prove it with counters.” (False, 147.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ hundreds plus ___ hundreds is ___ hundreds.” “I know ___, so I know ___ hundreds.” “The hundreds digit changed.”</p><h4>Support</h4><p>Base 10 flats, 100 counters and a place value chart on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Help: count back from 13 on fingers; touch each side; count coins from the biggest; counters for 5 groups of 3.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: hundreds, place, inverse.",
    point="200 is 2 hundreds. Adding 2 hundreds puts 2 more flats in the hundreds, so only the hundreds digit changes.",
    say="“I know 4 + 2 = 6. So what is 400 + 200? Why?”",
    ell="Pre-teach 3 words only. Hold up a flat: “1 hundred”. Point to each place on the chart. Gesture “inverse” as a U-turn.",
    student="“___ hundreds plus ___ hundreds is ___ hundreds.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: build 434 with flats and add 2 flats before writing. Keep the chart on the board all lesson.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we find 8 − 5.", steps=["Start at 8.", "Count back 5.", "Write 3."],
        tools=[{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 3, "−5"]]}],
        point="Facts within 10: the key to 100s.", say="“8 take away 5?”",
        ell="Frame: “8 − 5 = ___.” Show 8 fingers, fold down 5.", tier2="Use a ten frame with 8 counters.",
        watch="Writing 13 (adds). Response: “Minus means take away.”",
        stuck="Gate: practice facts within 10 aloud before the lesson."),
    _gd(intro="In this problem we find the hundreds in 461.", steps=["Point to the flats.", "Count them: 4.", "Write 4."],
        tools=[PV(461)],
        point="The hundreds digit tells how many flats.", say="“Which digit tells the hundreds?”",
        ell="Frame: “461 has ___ hundreds.”", tier2="Cover the rods and cubes. Count only the flats.",
        watch="Writing 6 or 1. Response: “That is the tens (or ones). Find the flats.”"),
    _gd(intro="In this problem we read place value counters.", steps=["Count the 100s: 500.", "Count on the 10s: 510, 520.", "Write 520."],
        tools=[PV(520)],
        point="Read counters: hundreds first, then tens, then ones.", say="“How many hundreds? Tens? Ones?”",
        ell="Frame: “There are ___ hundreds, ___ tens and ___ ones.”", tier2="Sort the counters into the chart first.",
        watch="Writing 52 or 7 (counts counters). Response: “A green counter is 100.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we add 200 to 434 with base 10.",
        steps=["Build 434.", "Say: “200 is 2 hundreds.”", "Put 2 flats in the hundreds.", "Say: “4 hundreds plus 2 hundreds is 6 hundreds.”", "Write 634."],
        tools=[PV(434), HUND(434, 634)],
        point="Adding 100s changes only the hundreds; the fact 4 + 2 = 6 gives 6 hundreds.", say="“How many hundreds are you adding? Which places stayed the same?”",
        student="“I know 4 + 2 = 6, so 434 + 200 = 634.”",
        ell="Point to the hundreds place, count the flats, then say the stem. Frame: “The tens and ones stay the same.”",
        tier2="Students move real flats onto the chart. Cover the tens and ones.",
        watch="Writing 454 or 436 (wrong place). Response: “200 is 2 hundreds. Put 2 flats, not 2 rods.”"),
    _gd(intro="In this problem we subtract 400 from 634 with base 10.",
        steps=["Build 634.", "Say: “400 is 4 hundreds.”", "Cross out 4 flats.", "Say: “6 hundreds minus 4 hundreds is 2 hundreds.”", "Write 234."],
        tools=[PV(634)],
        point="Subtracting 100s changes only the hundreds: 6 − 4 = 2, so 2 hundreds.", say="“Will the hundreds increase or decrease? By how much?”",
        student="“I know 6 − 4 = 2, so 634 − 400 = 234.”",
        ell="Gesture hand down for take away. Frame: “6 hundreds minus 4 hundreds is ___ hundreds.”",
        tier2="Students cross out 4 flats, then count the flats left.",
        watch="Writing 594 or 630 (wrong place). Response: “Which place has the hundreds? Take flats.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we partition 523 and add 200.",
        steps=["Partition: 523 is 500, 20 and 3.", "Add 200 to the 500: 700.", "Put it back together: 700, 20 and 3.", "Write 723."],
        tools=[PW(523, [500, 20, 3]), PV(523)],
        point="Partition to see the hundreds; add 100s to the hundreds part only.", say="“Which part do we add 200 to? Why?”",
        student="“500 + 200 = 700, so 523 + 200 = 723.”",
        ell="Point to each circle: “part, part, part, whole”. Frame: “I add 200 to ___.”",
        tier2="Build 523 with flats, rods and cubes in 3 piles, one for each part.",
        watch="Adding 200 to the 20 (543). Response: “200 is hundreds. Which part is hundreds?”"),
    _gd(intro="In this problem we find a missing part. The whole is 412.",
        steps=["The whole is 412. One part is 300.", "4 hundreds minus 3 hundreds is 1 hundred.", "The tens and ones stay: 112.", "Check: 300 + 112 = 412."],
        tools=[PW(412, [300, "?"]), PV(412)],
        point="Whole minus a part gives the other part; only the hundreds change.", say="“The whole is 412. What is the other part?”",
        student="“412 − 300 = 112.”",
        ell="Frame: “The whole is ___. One part is ___. The other part is ___.”",
        tier2="Build 412, take 3 flats away, read what is left.",
        watch="Writing 412 − 300 = 1 (only the hundreds). Response: “The tens and ones are still there: 112.”"),
    _gd(intro="In this problem we check Ahmed's answer to 547 − 400.",
        steps=["400 is 4 hundreds.", "Take 4 hundreds from 5 hundreds: 1 hundred.", "Tens and ones stay: 4 and 7.", "Write 147. Circle False."],
        tools=[PV(547)],
        point="Take the hundreds from the hundreds place, not the tens.", say="“Which place changed? Prove it with counters.”",
        student="“False. 547 − 400 = 147.”",
        ell="Frame: “Ahmed is wrong because ___.” Point to the hundreds place.",
        tier2="Take 4 green counters from the chart and read the number left.",
        watch="Circling True. Response: “Ahmed took 4 tens. 400 is 4 hundreds.”",
        reveals="Whether the student matches 400 to the hundreds place."),
    _gd(intro="In this problem we find the start number. We use the inverse.",
        steps=["Sara subtracted 200 and got 721.", "Go back: add 200.", "7 hundreds plus 2 hundreds is 9 hundreds: 921.", "Check: 921 − 200 = 721."],
        tools=[{"k": "numberline", "from": 600, "to": 1000, "step": 100, "labels": "all", "jumps": [[921, 721, "−200"]]}, PV(721)],
        point="Add is the inverse of subtract: undo − 200 with + 200.", say="“How do we go back to the start?”",
        student="“721 + 200 = 921. Sara started with 921.”",
        ell="Gesture a U-turn for “inverse”. Frame: “I undo subtract with ___.”",
        tier2="Forced choice: “Is the start number 521 or 921?” Then check both.",
        watch="Writing 521 (subtracts again). Response: “Check it: 521 − 200 is 321, not 721.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we add 300 stickers to 351.",
        steps=["Count the new 100 counters: 3, so 300.", "3 hundreds plus 3 hundreds is 6 hundreds.", "Write 651."],
        tools=[PV(351)],
        point="Add 100s: only the hundreds digit changes.", tell="“Each green counter is 100. Only the hundreds change.”",
        ell="Pre-teach “gets more” (add). Frame: “3 hundreds plus 3 hundreds is ___ hundreds.”", tier2="Build 351 and add 3 real 100 counters.",
        watch="Writing 354 or 381. Response: “300 is 3 hundreds, not 3 ones or 3 tens.”"),
    _gd(intro="In this problem we cross out 4 hundreds from 726.",
        steps=["Cross out 4 flats.", "7 hundreds minus 4 hundreds is 3 hundreds.", "The tens and ones stay: 2 and 6. Write 326."],
        tools=[PV(726)],
        point="Cross out flats: the hundreds decrease, the rest stays.", tell="“Cross out flats only. Do not touch the rods or cubes.”",
        ell="Frame: “7 hundreds minus 4 hundreds is ___ hundreds.”", tier2="Use a pencil to cross out one flat at a time while counting.",
        watch="Crossing rods (686). Response: “400 is 4 hundreds. Cross flats.”"),
    _gd(intro="In this problem we add 3 hundreds to 4 hundreds.",
        steps=["Count the 100 counters: 4 hundreds and 3 hundreds.", "I know 4 + 3 = 7.", "So 400 + 300 = 700."],
        tools=[HUND(400, 700), PV(400)],
        point="Use the fact: 4 + 3 = 7, so 4 hundreds plus 3 hundreds is 7 hundreds.", tell="“Find the fact first. Then say hundreds.”",
        ell="Frame: “I know ___, so I know ___ hundreds.”", tier2="Lay out 4 flats, then 3 more flats.",
        watch="Writing 7 for 400 + 300. Response: “7 what? 7 hundreds is 700.”"),
    _gd(intro="In this problem we find a missing part. The whole is 872.",
        steps=["The whole is 872. One part is 572.", "Compare: 8 hundreds and 5 hundreds.", "The tens and ones match, so the part is hundreds only.", "Write 300."],
        tools=[PW(872, [572, "?"]), PV(872)],
        point="★★ Parts differ only in the hundreds: 8 − 5 = 3, so 300.", tell="“Look at each place. Which places are the same?”",
        ell="Frame: “572 + ___ = 872.”", tier2="Count on in hundreds from 572: 672, 772, 872. That is 3 hundreds.",
        watch="Writing 3. Response: “3 hundreds. Write 300.”",
        reveals="Sees that the tens and ones match."),
    _gd(intro="In this problem we find the missing numbers.",
        steps=["148 + ___ = 648: the hundreds went from 1 to 6. 500.", "397 − ___ = 197: the hundreds went from 3 to 1. 200.", "Check each one."],
        tools=[PV(148), PV(397)],
        point="★★ Compare the hundreds digits to find the missing amount.", tell="“Look at the hundreds digits. How much did they change?”",
        ell="Frame: “The hundreds went from ___ to ___.”", tier2="Build the number you know and add or take flats.",
        watch="Writing 5 or 600. Response: “5 hundreds. Write 500. Check: 148 + 500.”",
        reveals="Uses the size of the hundreds change."),
    _gd(intro="In this problem we check Amal's answer to 736 − 700.",
        steps=["7 hundreds minus 7 hundreds is 0 hundreds.", "3 tens and 6 ones are left: 36.", "We do not write a 0 in front.", "Circle No. Write 36."],
        tools=[PV(736)],
        point="★★ 0 hundreds: we do not write a 0 in front of a number.", tell="“Numbers do not start with 0.”",
        ell="Frame: “There are 0 hundreds, so the number is ___.”", tier2="Build 736, take 7 flats, read the rods and cubes.",
        watch="Agreeing with 036. Response: “Do we say zero hundred thirty-six? We say thirty-six.”",
        reveals="Knows when a 0 is not needed."),
    _gd(intro="In this problem we compare Eman's and Tamim's numbers.",
        steps=["Eman: 731 − 300 = 431.", "Tamim finishes at 431 too.", "231 to 431: the hundreds went from 2 to 4.", "Tamim added 200."],
        tools=[PV(731), {"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "all", "jumps": [[731, 431, "−300"], [231, 431, "+200"]]}],
        point="★★★ Find Eman's number first, then the missing hundreds.", tell="“Do step 1 first. Tamim's answer is the same as Eman's.”",
        ell="Pre-teach “the same number”. Frame: “Tamim added ___.”", tier2="Two charts side by side: one for Eman, one for Tamim.",
        watch="Writing 500 (731 − 231). Response: “Find where Eman finished first.”",
        reveals="Uses the inverse in 2 steps. Skip if overloaded."),
    _gd(intro="In this problem we solve a cakes story in 2 steps.",
        steps=["Step 1: bakes 400 more. 295 + 400 = 695.", "Step 2: sells 100. 695 − 100 = 595.", "Write 595 cakes."],
        tools=[PV(295)],
        point="★★★ Add 100s, then subtract 100s; only the hundreds change.", tell="“Baked: put together, add. Sold: take away, subtract.”",
        ell="Pre-teach “bakes” and “sells” with a picture. Frame: “The shop has ___ cakes.”", tier2="Act it out with flats on the chart.",
        watch="295 + 400 = 299 (adds 4 ones). Response: “400 is 4 hundreds.”",
        reveals="Applies 100s in a 2-step story. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we add 300 and subtract 800.",
        steps=["462 + 300: 4 hundreds plus 3 hundreds is 7 hundreds. 762.", "845 − 800: 0 hundreds are left. 45."],
        tools=[PV(462), PV(845)],
        point="Add and subtract 100s; no 0 in front.", ell="Read both aloud. Frame: “___ hundreds plus ___ hundreds.”",
        tier2="Allow base 10 or the place value chart.", watch="845 − 800 = 045. Response: “Numbers do not start with 0.”",
        reveals="Adds and subtracts 100s; no leading zero."),
    _gd(intro="In this problem we use 9 − 5 = 4 to find 963 − 500.",
        steps=["9 hundreds minus 5 hundreds is 4 hundreds.", "Tens and ones stay: 6 and 3.", "Write 463. Circle hundreds."],
        tools=[PV(963)],
        point="Use the fact and name the place.", ell="Point to each place and say its name.",
        tier2="Allow flats.", watch="Writing 913. Response: “500 is 5 hundreds, not 5 tens.”",
        reveals="Scales the fact; names the place that changed."),
]): p["guide"] = g

# ---------- 26 Nov: Visual / concrete support card on every problem; warm-up wording and tools ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    s = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: s["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=s)

def _hto(n, more):
    return f"Build {n} with flats, rods and cubes on the chart. {more}"

for p, s in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    # check
    (["Put 8 counters on a ten frame.", "Take away 5 counters.", "Count what is left: 3."],
     ["Draw a number line 0 to 10.", "Start at 8. Jump back 5 ones.", "You land on 3."],
     "“8 take away 5 leaves 3.”", [{"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 3, "−5"]]}]),
    (["Build 461: 4 flats, 6 rods, 1 cube.", "Touch each flat: 1, 2, 3, 4 hundreds."],
     ["Draw a place value chart.", "Write 4 in Hundreds, 6 in Tens, 1 in Ones."],
     "“Each flat is 100. 4 flats is 4 hundreds.”", [PV(461, "number")]),
    (["Put 5 hundred counters and 2 ten counters on the chart.", "Count: 100, 200, 300, 400, 500, 510, 520."],
     ["Draw the chart: 5 in Hundreds, 2 in Tens, 0 in Ones.", "Read it: 520."],
     "“5 hundreds and 2 tens is 520. No ones, so we write 0.”", [PV(520)]),
    # I Do
    (["Build 434 with flats, rods and cubes.", "Add 2 flats to the hundreds.", "Count the flats: 6 hundreds. Read 634."],
     ["Draw 434 on a place value chart.", "Draw 2 more squares in Hundreds.", "Change only the hundreds digit: 634."],
     "“200 is 2 hundreds. 4 hundreds plus 2 hundreds is 6 hundreds.”", [PV(434), HUND(434, 634)]),
    (["Build 634.", "Take away 4 flats.", "Count the flats left: 2 hundreds. Read 234."],
     ["Draw 634 on the chart.", "Cross out 4 hundreds.", "Write what is left: 234."],
     "“6 hundreds minus 4 hundreds is 2 hundreds. Tens and ones stay.”", [PV(634), HUND(634, 234)]),
    # We Do
    (["Build 523: 5 flats, 2 rods, 3 cubes in 3 piles.", "Add 2 flats to the flat pile: 7 flats.", "Push the piles together: 723."],
     ["Draw the part-whole model 500, 20, 3.", "Change 500 to 700.", "Put the parts back: 700, 20 and 3 is 723."],
     "“200 joins the hundreds part. 523 + 200 = 723.”", [PW(523, [500, 20, 3]), PV(523)]),
    (["Build 412.", "Take away 3 flats (the part 300).", "What is left is the other part: 112."],
     ["Draw a bar of 412: 300 and ?.", "4 hundreds minus 3 hundreds is 1 hundred.", "The other part is 112."],
     "“Whole minus a part is the other part.”", [PW(412, [300, "?"]), {"k": "barmodel", "mode": "partwhole", "whole": 412, "parts": [300, "?"], "answer": 112}]),
    (["Build 547 with counters.", "Take away 4 hundred counters (not 4 ten counters).", "Read what is left: 147."],
     ["Draw the chart with 547.", "Cross out 4 hundreds.", "Compare 147 with Ahmed's 507."],
     "“400 is 4 hundreds. Take them from the hundreds.”", [PV(547), HUND(547, 147)]),
    (["Build 721.", "Add back the 2 flats Sara took away.", "Read the start number: 921."],
     ["Draw a number line 600 to 1,000.", "Jump forward 200 from 721.", "Land on 921. Check: 921 − 200 = 721."],
     "“Add undoes subtract. We go back with + 200.”", [{"k": "numberline", "from": 600, "to": 1000, "step": 100, "labels": "all", "marks": [721], "jumps": [[721, 921, "+200"]]}, PV(721)]),
    # You Do
    (["Build 351 with counters.", "Add 3 hundred counters.", "Count the hundreds: 6. Read 651."],
     ["Draw 351 on the chart.", "Draw 3 more circles in Hundreds.", "Write 651."],
     "“3 hundreds plus 3 hundreds is 6 hundreds.”", [PV(351), HUND(351, 651)]),
    (["Build 726 with flats, rods and cubes.", "Take away 4 flats.", "Read 326."],
     ["Cross out 4 flats in the picture.", "Count the flats left: 3.", "Write 326."],
     "“7 hundreds minus 4 hundreds is 3 hundreds.”", [PV(726), HUND(726, 326)]),
    (["Put 4 flats on the table. Add 3 flats.", "Count the flats: 7 hundreds."],
     ["Draw 4 squares and 3 squares.", "7 squares is 7 hundreds: 700."],
     "“4 + 3 = 7, so 4 hundreds plus 3 hundreds is 7 hundreds.”", [{"k": "counters", "n": 7, "color": "red"}, HUND(400, 700)]),
    (["Build 872.", "Take away 572: 5 flats, 7 rods, 2 cubes.", "Only 3 flats are left: 300."],
     ["Draw a bar of 872: 572 and ?.", "Tens and ones match.", "8 hundreds minus 5 hundreds: 300."],
     "“The parts differ only in the hundreds.”", [PW(872, [572, "?"]), {"k": "barmodel", "mode": "partwhole", "whole": 872, "parts": [572, "?"], "answer": 300}]),
    (["Build 148. Add flats until you have 648.", "Count the flats you added: 5, so 500.", "Build 397. Take away flats to 197: 2, so 200."],
     ["Number line: jump 148 to 648 in hundreds.", "Count the jumps: 5 jumps is 500.", "Jump back 397 to 197: 2 jumps is 200."],
     "“Count the hundreds that changed.”", [{"k": "numberline", "from": 100, "to": 700, "step": 100, "labels": "all", "marks": [148, 648]}, PV(148), PV(397)]),
    (["Build 736.", "Take away all 7 flats.", "Read the rods and cubes: 36."],
     ["Draw the chart. Cross out 7 hundreds.", "Hundreds is empty. Write 36."],
     "“0 hundreds: we do not write a 0 in front.”", [PV(736), HUND(736, 36)]),
    (["Build 731. Take away 3 flats: 431.", "Build 231. Add flats until it is 431.", "Count the flats added: 2, so 200."],
     ["Number line 200 to 800.", "Jump back 300 from 731 to 431.", "Jump from 231 to 431: 2 jumps of 100."],
     "“Find Eman's number first. Then Tamim goes to the same number.”", [{"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "all", "jumps": [[731, 431, "−300"], [231, 431, "+200"]]}, PV(731), PV(231)]),
    (["Build 295. Add 4 flats: 695.", "Take away 1 flat: 595."],
     ["Number line 200 to 700.", "Jump +400 from 295 to 695.", "Jump −100 to 595."],
     "“Bakes is add. Sells is subtract. Only the hundreds change.”", [{"k": "numberline", "from": 200, "to": 700, "step": 100, "labels": "all", "jumps": [[295, 695, "+400"], [695, 595, "−100"]]}, PV(295)]),
    # exit
    (["Build 462. Add 3 flats: 762.", "Build 845. Take away 8 flats: 45."],
     ["Draw each number on a chart.", "Change only the hundreds digit.", "845 − 800: Hundreds is empty, write 45."],
     "“Only the hundreds change.”", [PV(462), PV(845)]),
    (["Build 963.", "Take away 5 flats.", "Read 463. The hundreds changed."],
     ["Draw 963 on the chart.", "Cross out 5 hundreds.", "Circle the hundreds place."],
     "“9 − 5 = 4, so 9 hundreds minus 5 hundreds is 4 hundreds.”", [PV(963), HUND(963, 463)]),
]):
    _sup(p, *s)

L["warm4_guides"] = [
    _gd(intro="In this box we find 13 − 5.", steps=["Start at 13.", "Count back 5.", "Write 8."],
        point="Count back 3 to get to 10, then 2 more: 13 − 5 = 8.", ell="Frame: “13 − 5 = ___.”",
        tier2="Use 13 counters in two ten frames.", watch="Writing 18 (adds). Response: “Minus means take away.”",
        tools=[{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[13, 8, "−5"]]}],
        support=dict(concrete=["Put 13 counters on two ten frames.", "Take away 3, then 2 more.", "Count what is left: 8."],
                     visual=["Number line 0 to 15.", "Jump back 3 to 10, then 2 to 8."],
                     say="“13 take away 5 is 8.”", tools=[{"k": "tenframe", "count": 10, "count2": 3}])),
    _gd(intro="In this box we count the sides of a shape.", steps=["Put a finger on one side.", "Count each side once.", "Write 5."],
        point="A side is a straight line. This shape has 5 sides, so it is a pentagon.", ell="Frame: “It has ___ sides.”",
        tier2="Mark each side with a dot as you count.", watch="Counting a side twice. Response: “Start at the dot. Stop when you get back.”",
        tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}],
        support=dict(concrete=["Make the shape on a geoboard.", "Count the bands: 5 sides."],
                     visual=["Number each side 1 to 5 on the picture."],
                     say="“Count each side once: 5 sides.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coin: 25.", "Count on 10: 35.", "Count on 10: 45. Write 45."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 3 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [25, 10, 10], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out a 25 dh coin and two 10 dh coins.", "Count on: 25, 35, 45."],
                     visual=["Number line 0 to 50.", "Jump 25, then 10, then 10."],
                     say="“25, 35, 45 dirhams.”", tools=[{"k": "coins", "coins": [25, 10, 10], "grade": "Grade 2"}])),
    _gd(intro="In this box we find 5 groups of 3.", steps=["Count the groups: 5.", "Each group has 3.", "Count in 3s or 5s: 15. Write 15."],
        point="5 groups of 3 is 5 × 3. 3 rows of 5 is the same, so count in 5s: 5, 10, 15.", ell="Frame: “5 groups of 3 is ___.”",
        tier2="Count the counters one by one, then in 5s.", watch="Writing 8 (adds 5 + 3). Response: “5 groups, 3 in each. Count them.”",
        tools=[{"k": "equalgroups", "groups": 5, "each": 3, "total": 15}],
        support=dict(concrete=["Make 5 plates with 3 counters each.", "Count all: 15."],
                     visual=["Draw 5 circles with 3 dots in each.", "Count in 5s across: 5, 10, 15."],
                     say="“5 groups of 3 is 15.”", tools=[{"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 3, "cols": 5}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Base-ten flats first (only the hundreds change), then the place value chart, then jumps of 100.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[13, 8, "−5"]]}, {"k": "partwhole", "whole": 13, "parts": [5, "?"], "answer": 8}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 45, "step": 5, "labels": [25, 35, 45], "jumps": [[25, 35, "+10"], [35, 45, "+10"]]}],
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 3, "cols": 5}, {"k": "numberline", "from": 0, "to": 15, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 3, "−5"]]}, {"k": "partwhole", "whole": 8, "parts": [5, "?"], "answer": 3}, {"k": "tenframe", "count": 8}],
        [{"k": "base10", "a": 461, "op": "show"}, {"k": "pvchart", "digits": 461, "show": "hidden"}],
        [{"k": "base10", "a": 520, "op": "show"}, {"k": "pvchart", "digits": 520, "show": "hidden"}],
    ],
    "ido": [
        [{"k": "base10", "a": 434, "b": 200, "op": "+"}, {"k": "pvchart", "digits": 434, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [434, 634]}],
        [{"k": "base10", "a": 634, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 634, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [634, 234]}],
    ],
    "wedo": [
        [{"k": "base10", "a": 523, "op": "show"}, {"k": "pvchart", "digits": 523, "show": "hidden"}, {"k": "partwhole", "whole": 523, "parts": [500, 20, 3]}],
        [{"k": "partwhole", "whole": 412, "parts": [300, "?"]}, {"k": "base10", "a": 412, "op": "show"}, {"k": "pvchart", "digits": 412, "show": "hidden"}],
        [{"k": "base10", "a": 547, "op": "show"}, {"k": "pvchart", "digits": 547, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [547, 147]}],
        [{"k": "base10", "a": 921, "b": 200, "op": "-"}, {"k": "pvchart", "digits": 721, "show": "hidden"}, {"k": "numberline", "from": 600, "to": 1000, "step": 100, "labels": "all", "jumps": [[921, 721, "−200"]]}],
    ],
    "youdo": [
        [{"k": "base10", "a": 351, "b": 300, "op": "+"}, {"k": "pvchart", "digits": 351, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [351, 651]}],
        [{"k": "base10", "a": 726, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 726, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [726, 326]}],
        [{"k": "pvchart", "digits": 400, "show": "hidden"}, {"k": "base10", "a": 400, "b": 300, "op": "+"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [400, 700]}],
        [{"k": "partwhole", "whole": 872, "parts": [572, "?"]}, {"k": "base10", "a": 872, "op": "show"}, {"k": "pvchart", "digits": 872, "show": "hidden"}],
        [{"k": "base10", "a": 148, "op": "show"}, {"k": "pvchart", "digits": 148, "show": "hidden"}, {"k": "numberline", "from": 100, "to": 700, "step": 100, "labels": "all", "marks": [148, 648]}],
        [{"k": "base10", "a": 736, "b": 700, "op": "-"}, {"k": "pvchart", "digits": 736, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [736, 36]}],
        [{"k": "base10", "a": 731, "op": "show"}, {"k": "pvchart", "digits": 731, "show": "hidden"}, {"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "all", "jumps": [[731, 431, "−300"], [231, 431, "+200"]]}],
        [{"k": "base10", "a": 295, "op": "show"}, {"k": "pvchart", "digits": 295, "show": "hidden"}, {"k": "numberline", "from": 200, "to": 700, "step": 100, "labels": "all", "jumps": [[295, 695, "+400"], [695, 595, "−100"]]}],
    ],
    "exit": [
        [{"k": "base10", "a": 462, "op": "show"}, {"k": "pvchart", "digits": 462, "show": "hidden"}],
        [{"k": "base10", "a": 963, "op": "show"}, {"k": "pvchart", "digits": 963, "show": "hidden"}, {"k": "numberline", "from": 0, "to": 1000, "step": 100, "labels": "all", "marks": [963, 463]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 3}, {"k": "numberline", "from": 0, "to": 15, "step": 1, "labels": "all", "jumps": [[13, 8, "−5"]]}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}),
        ({"k": "coins", "coins": [25, 10, 10], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 45, "step": 5, "labels": [25, 35, 45], "jumps": [[25, 35, "+10"], [35, 45, "+10"]]}),
        ({"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "array", "rows": 3, "cols": 5}),
    ],
    "prereq": [
        ({"k": "tenframe", "count": 8}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "all", "jumps": [[8, 3, "−5"]]}),
        ([{"k": "base10", "a": 461, "op": "show"}, {"k": "pvchart", "digits": 461}], {"k": "pvchart", "digits": 461, "show": "hidden"}),
        ({"k": "pvchart", "digits": 520, "show": "hidden"}, [{"k": "base10", "a": 520, "op": "show"}, {"k": "pvchart", "digits": 520, "show": "hidden"}]),
    ],
    "ido": [
        ([{"k": "base10", "a": 434, "b": 200, "op": "+"}, {"k": "pvchart", "digits": 434}], {"k": "pvchart", "digits": 434, "show": "hidden"}),
        ([{"k": "base10", "a": 634, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 634}], {"k": "pvchart", "digits": 634, "show": "hidden"}),
    ],
    "wedo": [
        ([{"k": "base10", "a": 523, "op": "show"}, {"k": "pvchart", "digits": 523}], {"k": "partwhole", "whole": 523, "parts": [500, 20, 3]}),
        ([{"k": "base10", "a": 412, "op": "show"}, {"k": "pvchart", "digits": 412}], {"k": "barmodel", "mode": "partwhole", "whole": 412, "parts": [300, "?"], "answer": 112}),
        ([{"k": "base10", "a": 547, "op": "show"}, {"k": "pvchart", "digits": 547}], {"k": "pvchart", "digits": 547, "show": "hidden"}),
        ([{"k": "base10", "a": 921, "b": 200, "op": "-"}, {"k": "pvchart", "digits": 921}], {"k": "numberline", "from": 600, "to": 1000, "step": 100, "labels": "all", "jumps": [[921, 721, "−200"]]}),
    ],
    "youdo": [
        ([{"k": "base10", "a": 351, "b": 300, "op": "+"}, {"k": "pvchart", "digits": 351}], {"k": "pvchart", "digits": 351, "show": "hidden"}),
        ([{"k": "base10", "a": 726, "b": 400, "op": "-"}, {"k": "pvchart", "digits": 726}], {"k": "pvchart", "digits": 726, "show": "hidden"}),
        ([{"k": "base10", "a": 400, "b": 300, "op": "+"}, {"k": "pvchart", "digits": 400}], {"k": "counters", "n": 7, "color": "red"}),
        ([{"k": "base10", "a": 872, "op": "show"}, {"k": "pvchart", "digits": 872}], {"k": "barmodel", "mode": "partwhole", "whole": 872, "parts": [572, "?"], "answer": 300}),
        ([{"k": "base10", "a": 148, "op": "show"}, {"k": "pvchart", "digits": 148}], {"k": "numberline", "from": 100, "to": 700, "step": 100, "labels": "all", "marks": [148, 648]}),
        ([{"k": "base10", "a": 736, "b": 700, "op": "-"}, {"k": "pvchart", "digits": 736}], {"k": "pvchart", "digits": 736, "show": "hidden"}),
        ([{"k": "base10", "a": 731, "op": "show"}, {"k": "pvchart", "digits": 731}], {"k": "numberline", "from": 200, "to": 800, "step": 100, "labels": "all", "jumps": [[731, 431, "−300"], [231, 431, "+200"]]}),
        ([{"k": "base10", "a": 295, "op": "show"}, {"k": "pvchart", "digits": 295}], {"k": "numberline", "from": 200, "to": 700, "step": 100, "labels": "all", "jumps": [[295, 695, "+400"], [695, 595, "−100"]]}),
    ],
    "exit": [
        ([{"k": "base10", "a": 462, "op": "show"}, {"k": "pvchart", "digits": 462}], {"k": "pvchart", "digits": 462, "show": "hidden"}),
        ([{"k": "base10", "a": 963, "op": "show"}, {"k": "pvchart", "digits": 963}], {"k": "partwhole", "whole": 9, "parts": [5, "?"], "answer": 4}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 13 − 5 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['35 dirhams', '45 dirhams', '55 dirhams'], answer='45 dirhams', correct_when='Points to or taps 45 dirhams: 45 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 5 × 3 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': 15}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 8 − 5 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'all', 'jumps': [[8, 3, '−5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'base10', 'a': 461, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[510, 520, 530], answer=520, correct_when='Shows 520 (number cards, arrow cards or base ten): 520', tool={'k': 'base10', 'a': 520, 'op': 'show'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 434 + 200 with your number cards.', choices=[633, 634, 635], answer=634, correct_when='Shows 634 (number cards, arrow cards or base ten): 4 hundreds plus 2 hundreds is 6 hundreds · 434 + 200 = 634', tool={'k': 'base10', 'a': 434, 'b': 200, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 634 − 400 with your number cards.', choices=[233, 234, 235], answer=234, correct_when='Shows 234 (number cards, arrow cards or base ten): 6 hundreds minus 4 hundreds is 2 hundreds · 634 − 400 = 234', tool={'k': 'base10', 'a': 634, 'b': 400, 'op': '-'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 523 + 200 with your number cards.', choices=[722, 723, 724], answer=723, correct_when='Shows 723 (number cards, arrow cards or base ten): 700 · 723', tool={'k': 'base10', 'a': 523, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[111, 112, 113], answer=112, correct_when='Shows 112 (number cards, arrow cards or base ten): 112 · 412 − 300 = 112', tool={'k': 'partwhole', 'whole': 412, 'parts': [300, '?']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False · 147', tool={'k': 'base10', 'a': 547, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[920, 921, 922], answer=921, correct_when='Shows 921 (number cards, arrow cards or base ten): 921 (721 + 200 = 921)', tool={'k': 'base10', 'a': 921, 'b': 200, 'op': '-'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 351 + 300 with your number cards.', choices=[650, 651, 652], answer=651, correct_when='Shows 651 (number cards, arrow cards or base ten): 651 stickers', tool={'k': 'base10', 'a': 351, 'b': 300, 'op': '+'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 726 − 400 with your number cards.', choices=[325, 326, 327], answer=326, correct_when='Shows 326 (number cards, arrow cards or base ten): 326', tool={'k': 'base10', 'a': 726, 'b': 400, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 400 + 300 with your number cards.', choices=[600, 700, 800], answer=700, correct_when='Shows 700 (number cards, arrow cards or base ten): 700', tool={'k': 'pvchart', 'digits': 400, 'show': 'hidden'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[200, 300, 400], answer=300, correct_when='Shows 300 (number cards, arrow cards or base ten): 300', tool={'k': 'partwhole', 'whole': 872, 'parts': [572, '?']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '___ and ....', 'choices': [499, 500, 501], 'answer': 500, 'card': 'number'}, {'prompt': '500 and ___.', 'choices': [199, 200, 201], 'answer': 200, 'card': 'number'}], correct_when='Says them (or holds up the number cards): 500 · 200', tool={'k': 'base10', 'a': 148, 'op': 'show'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amal correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No · 36 (0 hundreds: we do not write the 0 in front)', tool={'k': 'base10', 'a': 736, 'b': 700, 'op': '-'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 731 − 300 with your number cards.', choices=[430, 431, 432], answer=431, correct_when='Shows 431 (number cards, arrow cards or base ten): 431 · 231 + 200 = 431 · Tamim added 200', tool={'k': 'base10', 'a': 731, 'op': 'show'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 295 + 400 with your number cards.', choices=[694, 695, 696], answer=695, correct_when='Shows 695 (number cards, arrow cards or base ten): 695 · 695 − 100 = 595 cakes', tool={'k': 'base10', 'a': 295, 'op': 'show'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 462 + 300 with your number cards.', choices=[761, 762, 763], answer=762, correct_when='Shows 762 (number cards, arrow cards or base ten): 762 · 45', tool={'k': 'base10', 'a': 462, 'op': 'show'}),
        dict(mode='tap', card='number', prompt='Point to the answer.', choices=[462, 463, 464], answer=463, correct_when='Points to or taps 463: 463 · hundreds', tool={'k': 'base10', 'a': 963, 'op': 'show'}),
    ],
})
