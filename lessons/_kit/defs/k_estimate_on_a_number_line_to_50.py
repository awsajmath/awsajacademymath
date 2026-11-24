"""Kindergarten · Estimate on a number line to 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 7 teaching slides, worksheet, answers, true or false,
TA pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a 0 to 10 line next to a
20 to 30 line, number lines with a red halfway mark, room above the line to draw arrows, and lettered arrows."""
import svg
from lessons import SBOX, choices, _gd
from defs._k_w09 import trk  # noqa: F401
from defs._g2_numberline import nl
from defs._w07_k import objs, two_groups, trains, fr, frs, pick
from defs.k_number_bonds_to_10 import wshapes

W = 600

L = dict(
    id="K_Estimate_on_a_number_line_to_50", warm_h=30, check_h=46,
    tools=["numberline", "hundred", "counters", "rod"],
    grade="Kindergarten",
    title="Estimate on a number line to 50",
    ican="I can estimate where a number goes on a number line to 50.",
    ccss="K.CC.A.2, 1.NBT.A.1",
    wrm="WRM Year 1 · Spring Block 3 · Step 7",
    warm_domains=["Count", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'How many birds?<div class="vis">{objs("bird", 9, s=38)}</div><p class="big">{SBOX}</p>', a="9", slide="How many birds?"),
             high=dict(q=f'How many balloons?<div class="vis">{objs("balloon", 15, s=34)}</div><p class="big">{SBOX}</p>', a="15", slide="How many balloons?")),
        dict(low=dict(q=f'Circle the group with <b>more</b>.<div class="vis">{two_groups("apple", 4, 7, s=32)}</div>', a="the 2nd group (7 apples)", slide="Which group has more apples?"),
             high=dict(q=f'Circle the group with <b>fewer</b>.<div class="vis">{two_groups("ball", 9, 8, s=30)}</div>', a="the 2nd group (8 balls)", slide="Which group has fewer balls?")),
        dict(low=dict(q=f'Which shape is a <b>triangle</b>? Circle it.<div class="vis">{wshapes("rect", "circle_s", "tri")}</div>', a="the triangle (3rd shape)", slide="Which shape is a triangle? Circle it."),
             high=dict(q=f'How many <b>rectangles</b>?<div class="vis">{wshapes("rect", "tri", "rect_tall", "circle")}</div><p class="big">{SBOX}</p>', a="2", slide="How many rectangles?")),
        dict(low=dict(q=f'Circle the <b>longer</b> cube train.<div class="vis">{trains(7, 4)}</div>', a="the top train", slide="Circle the longer cube train."),
             high=dict(q=f'Circle the <b>shortest</b> cube train.<div class="vis">{trains(6, 9, 4)}</div>', a="the bottom train", slide="Circle the shortest cube train.")),
    ],
    prereq=[
        dict(q=f'What number is missing?<div class="vis">{nl(41, 46, 5, labels=[41, 42, 43, 45, 46], boxes=(44,), W=360, fs=22)}</div>', a="44", slide="41, 42, 43, ___, 45, 46"),
        dict(q=f'What number is <b>halfway</b>?<div class="vis">{nl(0, 10, 10, labels=[0, 10], boxes=(5,), W=380, fs=22)}</div>', a="5", slide="What number is halfway between 0 and 10?"),
        dict(q=f'Is 7 to the left or right of 5?<div class="vis">{nl(0, 10, 10, labels="all", red=[5], W=380, fs=20)}</div><p class="frame">{pick("left", "right")}</p>', a="right", slide="Is 7 to the left or right of 5?"),
    ],
    intro=dict(
        vocab=[("estimate", "a good guess"), ("halfway", "the middle of the line"), ("closer to", "nearer to")],
        svg=nl(30, 40, 2, labels=[30, 35, 40], red=[35], W=700, fs=28),
        rule="Read both ends. Find halfway first. Is the number left or right of halfway? Which end is it closer to?",
        stem="Halfway is ___. ___ is closer to ___, so it goes here.",
    ),
    ido=[
        dict(prompt="4 and 9 are on the 0 to 10 line. Use it to estimate where 24 and 29 go on the 20 to 30 line.",
             svg=svg.stack(nl(0, 10, 10, labels=[0, 5, 10], red=[5], arrows=[(4, "4"), (9, "9")], W=W, fs=24),
                           nl(20, 30, 2, labels=[20, 25, 30], red=[25], room=70, draw=True, W=W, fs=24), gap=18),
             a="24 is a little to the left of 25, like 4 near 5. 29 is very close to 30, like 9 near 10.",
             notes="SAY: '4 is just before halfway. 24 sits in the same place on 20 to 30.' Draw the arrow. '9 is close to 10, so 29 is close to 30.'"),
        dict(prompt="Draw an arrow to 32.", svg=nl(30, 40, 2, labels=[30, 40], red=[35], room=70, draw=True, W=W, fs=26),
             work=frs("Halfway is {S}.", f"32 is to the {pick('left', 'right')} of halfway."), a="Halfway is 35. 32 is to the left of halfway.",
             notes="THINK ALOUD: 'The ends are 30 and 40. Halfway is 35. 32 is less than 35, so it goes left of halfway, a bit past 30.'"),
        dict(prompt="Draw an arrow to 28.", svg=nl(20, 30, 2, labels=[20, 30], red=[25], room=70, draw=True, W=W, fs=26),
             work=frs("Halfway is {S}.", f"28 is to the {pick('left', 'right')} of halfway."), a="Halfway is 25. 28 is to the right of halfway.",
             notes="ASK: 'What are the ends? What is halfway?' (25). '28 is greater than 25: right of halfway, closer to 30.'"),
    ],
    wedo=[
        dict(prompt="21, 24 and 28 are on the line. Which arrow shows each number?", svg=nl(20, 30, 2, labels=[20, 30], arrows=[(28, "A"), (21, "B"), (24, "C")], W=W, fs=26),
             work=frs("21 is at {S}", "24 is at {S}", "28 is at {S}"), a="21 at B, 24 at C, 28 at A",
             notes="Partners: A finds halfway (25). B sorts: less than 25 or more? 21 is close to 20; 24 is just before 25; 28 is close to 30."),
        dict(prompt="Ann draws an arrow. What could Ann's number be?", svg=nl(30, 50, 4, labels=[30, 40, 50], arrows=[(43, "")], W=W, fs=26),
             work=fr("Ann's number could be {B}."), a="41, 42, 43 or 44 (between 40 and 45)",
             notes="ASK: 'The marks are 30, 35, 40, 45, 50. The arrow is between 40 and 45.' Accept 41 to 44. 'Can it be 48?' (no)."),
        dict(prompt="The arrow is close to 40. What number could it be?", svg=nl(30, 40, 2, labels=[30, 40], arrows=[(39, "")], W=W, fs=26),
             work=fr("It is closer to 40, so it could be {B}."), a="about 39 (accept 38 or 39)",
             notes="ASK: 'What are the ends? Which end is it closer to?' (40). SAY: 'Just a little less than 40: about 39.' Accept 38 or 39."),
        dict(prompt="Tiny puts 28 here. How do you know Tiny is wrong?", svg=nl(20, 30, 2, labels=[20, 25, 30], red=[25], arrows=[(23, "28")], W=W, fs=26),
             work=fr(f"28 is {pick('greater', 'less')} than 25, so it goes on the {pick('left', 'right')}."), a="28 is greater than 25, so it goes on the right of halfway.",
             notes="ASK: 'Halfway is 25. Is 28 more or less than 25?' SAY: 'More than halfway goes right.' Draw the better arrow near 30."),
    ],
    youdo=[
        dict(stars=1, prompt="Write the number at halfway.", svg=svg.stack(nl(0, 10, 2, labels=[0, 10], boxes=(5,), W=W, fs=26), nl(30, 40, 2, labels=[30, 40], boxes=(35,), W=W, fs=26), gap=16),
             a="5 · 35"),
        dict(stars=1, prompt="Write a number between 30 and 35. Write a number between 35 and 40.", svg=nl(30, 40, 2, labels=[30, 35, 40], red=[35], W=W, fs=26),
             work=frs("Between 30 and 35: {S}", "Between 35 and 40: {S}"), a="31, 32, 33 or 34 · 36, 37, 38 or 39"),
        dict(stars=1, prompt="Left or right of halfway?", svg=nl(40, 50, 2, labels=[40, 45, 50], red=[45], W=W, fs=26),
             work=frs(f"43 is to the {pick('left', 'right')} of halfway.", f"48 is to the {pick('left', 'right')} of halfway."), a="43: left · 48: right"),
        dict(stars=2, prompt="Draw arrows to show where 22 and 27 go.", svg=nl(20, 30, 2, labels=[20, 25, 30], red=[25], room=70, draw=True, W=W, fs=26),
             a="22 a little left of halfway (between 20 and 25) · 27 a little right of halfway (between 25 and 30)"),
        dict(stars=2, prompt="Estimate the numbers at the arrows.", svg=nl(30, 40, 2, labels=[30, 40], arrows=[(31, None), (37, None)], W=W, fs=26),
             a="about 31 (accept 31 or 32) · about 37 (accept 36, 37 or 38)"),
        dict(stars=2, prompt="Which arrow shows 46? Circle it.", svg=nl(40, 50, 2, labels=[40, 50], arrows=[(42, "A"), (46, "B"), (49, "C")], W=W, fs=26),
             work=choices(["A", "B", "C"]), a="B"),
        dict(stars=3, prompt="Tiny puts 31 here. What mistake did Tiny make?", svg=nl(20, 40, 2, labels=[20, 40], arrows=[(21, "31")], W=W, fs=26),
             work=fr("31 goes " + pick("near 20", "just past halfway", "near 40") + "."), a="Tiny read the line as 30 to 40. Halfway is 30, so 31 goes just past halfway."),
        dict(stars=3, prompt="What number could each arrow show?", svg=nl(30, 50, 2, labels=[30, 50], arrows=[(34, "A"), (40, "B"), (47, "C")], W=W, fs=26),
             work=frs("A is about {S}.", "B is about {S}.", "C is about {S}."), a="A about 34 (accept 33, 34 or 35) · B 40 (halfway) · C about 47 (accept 46, 47 or 48)"),
    ],
    exit=[
        dict(wide=True, prompt="On a 30 to 40 line, what number is halfway? Is 38 left or right of halfway?", svg=nl(30, 40, 2, labels=[30, 40], red=[35], W=W, fs=26),
             work=frs("Halfway is {S}.", "38 is to the " + pick("left", "right") + " of halfway."), a="Halfway is 35. 38 is to the right."),
        dict(wide=True, prompt="An arrow on a 40 to 50 line is close to 40. Estimate the number. Which end is it closer to?", svg=nl(40, 50, 2, labels=[40, 50], arrows=[(41, "")], W=W, fs=26),
             work=fr("It is about {B}.") + fr("It is closer to " + pick("40", "50") + "."), a="about 41 (accept 41 or 42). It is closer to 40."),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 7 · Estimate on a number line to 50"
L["guide_url"] = "https://drive.google.com/file/d/1ruLwE4nQFjU3JWZkKq5zmBSz1n9DyoS4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To estimate where a number goes, read both ends, find halfway first, then decide which end it is closer to: “Halfway is ___. ___ is closer to ___, so it goes here.”</p>
<div class="dnm"><b>Do not miss:</b> an estimate is a good guess, not exact. Two answers that are close can both be right. Read both end numbers before placing.</div>
<h4>Key model</h4><p>A number line with the ends labelled and halfway marked (25, 35, 45), and a 0 to 10 line to compare with.</p>
<h4>Avoid</h4><p>Insisting on one exact answer. Snapping every number onto a ten.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: count, compare groups, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a number line to 50: 44.</li><li>Halfway between 0 and 10 is 5.</li><li>7 is to the right of 5.</li></ul>
<div class="dnm"><b>Gate:</b> if halfway is not secure, stay here. Run the TA pre-teach: mark 5 as halfway on 0 to 10; 1 to 4 are left of halfway, 6 to 9 are right.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>estimate</b> = a good guess</li><li><b>halfway</b> = the middle of the line</li><li><b>closer to</b> = nearer to</li></ul>
<h4>Teacher words</h4><ul><li>“What are the two end numbers?”</li><li>“Where is halfway?”</li><li>“Is it less than or more than halfway? Which end is it closer to?”</li></ul>
<h4>Routine</h4><p>Read the ends, mark halfway, say it, place it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Read the two end numbers.</li><li>Find and mark halfway.</li><li>Left or right of halfway?</li><li>Which end is it closer to? Place it and say why.</li></ol>
<h4>Watch for</h4><ul><li><b>Puts 32 on 30 exactly:</b> “Is it exactly 30? It is between 30 and 35.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A finds halfway. B says left or right and places the number. Swap.</p>
<h4>Watch for</h4><ul><li><b>Says a partner is wrong for 42 when they said 43:</b> “Both are close. It is an estimate.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a 0 to 50 number line on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: find halfway, decide left or right, place and say why. Leave Tiny's 20 to 40 line and the three arrows (★★★) until placing with halfway is secure.</p>
<h4>Accept close estimates</h4><p>Each answer gives the range to accept (for example, about 37: accept 36, 37 or 38).</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Halfway is 35; 38 is to the right: uses halfway.</li><li>About 41, closer to 40: estimates an arrow and says why (accept 41 or 42).</li></ul>
<h4>Show call</h4><p>Show a 20 to 30 line with an arrow a little left of halfway. “Tiny says the arrow could be 26. True or false?” (False: halfway is 25 and the arrow is left of it, so it is less than 25.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Halfway is ___.” “___ is to the left / right of halfway.” “___ is closer to ___, so it goes here.”</p><h4>Support</h4><p>A 0 to 10 line, a 0 to 50 line and number cards on the tables. Accept close estimates.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: touch and count each picture once, in rows; match the two groups one to one; trace each shape with a finger; build the trains with real cubes.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a number line to 50.", say="“Count on from 43.”", ell="Touch each mark and say it together.", tier2="Put a counter on each mark from 41.",
        watch="Writing 45 (skipping a mark). Response: “Touch every mark.”"),
    _gd(point="Halfway between 0 and 10 is 5.", say="“Where is the middle?”", ell="Teach “halfway” with two hands meeting in the middle.", tier2="Fold a 0 to 10 paper strip in half.",
        watch="Writing 10 or 1. Response: “Fold it in half. Which number is in the middle?”", stuck="Gate: if this breaks, run the TA pre-teach midpoint game first."),
    _gd(point="Left or right of a point.", say="“Is 7 more or less than 5?”", ell="Teach left and right with hands.", tier2="Forced choice: point left or point right.",
        watch="Saying left. Response: “Bigger numbers are to the right.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Find halfway first, then decide which end the number is closer to.", ell="Pre-teach 3 words: estimate, halfway, closer to. Use two hands for halfway.",
                       student="“Halfway is ___. ___ is closer to ___, so it goes here.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: a 0 to 10 line with 5 marked, then the same places on 20 to 30.")
for p, g in zip(L["ido"], [
    _gd(point="Use a 0 to 10 line to estimate on 20 to 30.", say="“24 sits like 4. 29 sits like 9.”", student="“29 is close to 30.”", ell="Point to 4, then to 24; say “same place”.",
        tier2="Lay the 0 to 10 strip under the 20 to 30 line.", watch="Putting 24 at the far right. Response: “Where is 4 on the top line?”"),
    _gd(point="Halfway first, then left or right.", say="“Halfway is 35. 32 is less, so left.”", student="“32 is to the left of halfway.”", ell="Frame: “Halfway is ___.”",
        tier2="Forced choice: left or right of halfway?", watch="Putting 32 on 30 exactly. Response: “Is it exactly 30? A bit more.”"),
    _gd(point="More than halfway goes right.", say="“28 is greater than 25: right.”", student="“28 is to the right of halfway.”", ell="Point right for “greater”.",
        tier2="Count on from 25 with fingers: 26, 27, 28.", watch="Placing 28 left of halfway. Response: “Is 28 more or less than 25?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Sort numbers by halfway, then match.", say="“Less than 25 or more?”", student="“21 is close to 20.”", ell="Frame: “21 is at ___.”",
        tier2="Mark 25 first with your finger.", watch="Matching 21 to C. Response: “Is 21 close to 20 or close to 25?”"),
    _gd(point="An estimate can be a range.", say="“Between which two marks is the arrow?”", student="“It could be 42.”", ell="Teach “between” with two hands.",
        tier2="Count the marks: 30, 35, 40, 45, 50.", watch="Writing 45 or 48. Response: “Is the arrow past the 45 mark?”"),
    _gd(point="Closer to an end: estimate near that end.", say="“Which end is it closer to?”", student="“It is closer to 40, so it could be 39.”", ell="Teach “closer to” with a hand near the other hand.",
        tier2="Forced choice: near 30 or near 40?", watch="Writing 40 or 31. Response: “It is not on 40. Just a little less. Accept 38 or 39.”"),
    _gd(point="Spot a halfway mistake.", say="“Is 28 more or less than 25?”", student="“28 is greater than 25, so it goes right.”", ell="Frame: “Tiny is wrong because ___.”",
        tier2="Count on from 25 to 28 along the line.", watch="Agreeing with Tiny. Response: “Which side of 25 are bigger numbers?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Find halfway on two lines.", ell="Frame: “Halfway is 5.”", tier2="Fold paper strips 0 to 10 and 30 to 40.",
        steps="1. Read the ends: 0 and 10. 2. The middle is 5. 3. Read 30 and 40. 4. The middle is 35.", tell="“Halfway is the middle.”",
        watch="Writing 50 for 30 to 40. Response: “Halfway between 30 and 40: 35.”"),
    _gd(point="Numbers between 30 and 35, and 35 and 40.", ell="Teach “between” with two hands.", tier2="Use a 30 to 40 line with every mark.",
        steps="1. Between 30 and 35: 31, 32, 33 or 34. 2. Between 35 and 40: 36, 37, 38 or 39. 3. Write one of each.", tell="“Many answers can be right.”",
        watch="Writing 35 or 40. Response: “Between means not the end numbers.”"),
    _gd(point="Left or right of halfway.", ell="Point left for less, right for more.", tier2="Forced choice for each number.",
        steps="1. Halfway is 45. 2. 43 is less: left. 3. 48 is more: right.", tell="“Less goes left. More goes right.”",
        watch="Circling right for 43. Response: “Is 43 more or less than 45?”"),
    _gd(point="★★ Draw arrows using halfway.", ell="Frame: “22 is to the left of halfway.”", tier2="Put a finger on 25 first.",
        steps="1. Halfway is 25. 2. 22 is less: draw left of 25. 3. 27 is more: draw right of 25.", tell="“Find halfway first.”",
        watch="Drawing 22 on 20 exactly. Response: “22 is a little more than 20.”"),
    _gd(point="★★ Estimate numbers at arrows.", ell="Frame: “It is about ___.”", tier2="Fold the line in half to find 35.",
        steps="1. Halfway is 35. 2. The first arrow is close to 30: about 31. 3. The second is past halfway: about 37.", tell="“Close answers are right: 31 or 32, and 36 to 38.”",
        watch="Writing 30 and 40. Response: “Is the arrow exactly on 30?”"),
    _gd(point="★★ Choose the arrow for 46.", ell="Read A, B, C aloud.", tier2="Find halfway (45) first.",
        steps="1. Halfway is 45. 2. 46 is just past halfway. 3. Circle B.", tell="“46 is just a bit more than 45.”",
        watch="Circling C. Response: “Is 46 close to 50?”"),
    _gd(point="★★★ Read both ends before placing.", ell="Frame: “31 goes just past halfway.”", tier2="Cover the arrow; find halfway (30) first.",
        steps="1. The ends are 20 and 40. 2. Halfway is 30. 3. 31 is just past halfway.", tell="“Read both ends first.”",
        watch="Choosing near 20. Response: “What is the first number? Is 31 close to 20?”", reveals="Reads the ends before estimating. Skip if overloaded."),
    _gd(point="★★★ Estimate three arrows on 30 to 50.", ell="Frame: “A is about 34.”", tier2="Mark halfway (40) first.",
        steps="1. Halfway is 40. 2. A is left of halfway: about 34. 3. B is on halfway: 40. 4. C is close to 50: about 47.", tell="“Close answers are right: 33 to 35 for A, 46 to 48 for C.”",
        watch="Writing 35 for B. Response: “Halfway between 30 and 50 is 40.”", reveals="Uses halfway on a longer line. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find halfway and decide left or right.", reveals="35; right.", ell="Read the question aloud.",
        tier2="Read aloud; allow a 30 to 40 line.", watch="Writing 30 or 40 for halfway. Note it; do not correct during the exit ticket."),
    _gd(point="Estimate an arrow and say which end it is closer to.", reveals="About 41 (accept 41 or 42); closer to 40.", ell="Read “closer to” aloud.",
        tier2="Read aloud; point to the ends.", watch="Writing 40 or 45. Note it for tomorrow."),
]): p["guide"] = g
