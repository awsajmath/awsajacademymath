"""Kindergarten · Estimate on a number line to 50.
Sources: WRM Y1 Spring Block 3 (Place value within 50) Step 7 teaching slides, worksheet, answers, true or false,
instructional assistant pre-teach, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: a 0 to 10 line next to a
20 to 30 line, number lines with a red halfway mark, room above the line to draw arrows, and lettered arrows."""
import svg
from lessons import SBOX, choices, _gd
from defs._k_w09 import trk  # noqa: F401
from defs._g2_numberline import nl
from defs._w07_k import objs, two_groups, trains, fr, frs, pick
from defs.k_number_bonds_to_10 import wshapes
from defs._yb09 import add_intros, add_tools, labels_only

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
        dict(q=f'What number is missing?<div class="vis">{nl(41, 46, 5, labels=[41, 42, 43, 45, 46], boxes=(44,), W=360, fs=40)}</div>', a="44", slide="41, 42, 43, ___, 45, 46"),
        dict(q=f'What number is <b>halfway</b>?<div class="vis">{nl(0, 10, 10, labels=[0, 10], boxes=(5,), W=380, fs=40)}</div>', a="5", slide="What number is halfway between 0 and 10?"),
        dict(q=f'Is 7 to the left or right of 5?<div class="vis">{nl(0, 10, 10, labels=[0, 5, 7, 10], red=[5], W=380, fs=36)}</div><p class="frame">{pick("left", "right")}</p>', a="right", slide="Is 7 to the left or right of 5?"),
    ],
    intro=dict(
        vocab=[("estimate", "a good guess"), ("halfway", "the middle of the line"), ("closer to", "nearer to")],
        svg=nl(30, 40, 2, labels=[30, 35, 40], red=[35], W=700, fs=28),
        rule="Read both ends. Find halfway first. Is the number left or right of halfway? Which end is it closer to?",
        stem="Halfway is ___. ___ is closer to ___, so it goes here.",
    ),
    ido=[
        dict(wide=True, prompt="4 and 9 are on the 0 to 10 line. Use it to estimate where 24 and 29 go on the 20 to 30 line.",
             svg=labels_only(svg.stack(nl(0, 10, 10, labels=[0, 5, 10], red=[5], arrows=[(4, "4"), (9, "9")], W=W, fs=24),
                           nl(20, 30, 2, labels=[20, 25, 30], red=[25], room=44, draw=True, W=W, fs=24), gap=18)),
             a="24 is a little to the left of 25, like 4 near 5. 29 is very close to 30, like 9 near 10.",
             notes="SAY: '4 is just before halfway. 24 sits in the same place on 20 to 30.' Draw the arrow. '9 is close to 10, so 29 is close to 30.'"),
        dict(wide=True, prompt="Draw an arrow to 32.", svg=nl(30, 40, 2, labels=[30, 40], red=[35], room=44, draw=True, W=W, fs=26),
             work=fr("Halfway is {B}."), a="Halfway is 35. 32 goes left of halfway, near 30.",
             notes="THINK ALOUD: 'The ends are 30 and 40. Halfway is 35. 32 is less than 35, so it goes left of halfway, a bit past 30.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Which arrow shows 24? Circle.", svg=labels_only(nl(20, 30, 2, labels=[20, 30], arrows=[(28, "A"), (21, "B"), (24, "C")], W=W, fs=26)),
             work=choices(["A", "B", "C"]), a="C (21 is B, 28 is A)",
             notes="Partners: A finds halfway (25). B sorts: less than 25 or more? 21 is close to 20; 24 is just before 25; 28 is close to 30."),
        dict(wide=True, prompt="Mariam draws an arrow. What could Mariam's number be?", svg=nl(30, 50, 4, labels=[30, 40, 50], arrows=[(43, "")], W=W, fs=26),
             work=fr("It could be {B}."), a="41, 42, 43 or 44 (between 40 and 45)",
             notes="ASK: 'The marks are 30, 35, 40, 45, 50. The arrow is between 40 and 45.' Accept 41 to 44. 'Can it be 48?' (no)."),
        dict(wide=True, prompt="The arrow is close to 40. What number could it be?", svg=nl(30, 40, 2, labels=[30, 40], arrows=[(39, "")], W=W, fs=26),
             work=fr("It could be {B}."), a="about 39 (accept 38 or 39)",
             notes="ASK: 'What are the ends? Which end is it closer to?' (40). SAY: 'Just a little less than 40: about 39.' Accept 38 or 39."),
        dict(wide=True, prompt="Tiny puts 28 here. Tiny is wrong. Where does 28 go? Circle.", svg=labels_only(nl(20, 30, 2, labels=[20, 25, 30], red=[25], arrows=[(23, "28")], W=W, fs=26)),
             work=choices(["left of 25", "right of 25"]), a="right of 25 (28 is greater than 25)",
             notes="ASK: 'Halfway is 25. Is 28 more or less than 25?' SAY: 'More than halfway goes right.' Draw the better arrow near 30."),
    ],
    youdo=[
        dict(wide=True, stars=1, prompt="Write the number at halfway.", svg=nl(20, 40, 2, labels=[20, 40], boxes=(30,), W=W, fs=26),
             a="30"),
        dict(wide=True, stars=1, prompt="Write a number between 30 and 35.", svg=nl(30, 40, 2, labels=[30, 35, 40], red=[35], W=W, fs=26),
             work=fr("{B}"), a="31, 32, 33 or 34"),
        dict(wide=True, stars=1, prompt="Where does 43 go? Circle.", svg=nl(40, 50, 2, labels=[40, 45, 50], red=[45], W=W, fs=26),
             work=choices(["left of 45", "right of 45"]), a="left of 45"),
        dict(wide=True, stars=2, prompt="Draw arrows to show where 22 and 27 go.", svg=nl(20, 30, 2, labels=[20, 25, 30], red=[25], room=44, draw=True, W=W, fs=26),
             a="22 a little left of halfway (between 20 and 25) · 27 a little right of halfway (between 25 and 30)"),
        dict(wide=True, stars=2, prompt="Estimate the numbers at the arrows.", svg=nl(30, 40, 2, labels=[30, 40], arrows=[(31, None), (37, None)], W=W, fs=26),
             a="about 31 (accept 31 or 32) · about 37 (accept 36, 37 or 38)"),
        dict(wide=True, stars=2, prompt="Which arrow shows 46? Circle it.", svg=labels_only(nl(40, 50, 2, labels=[40, 50], arrows=[(42, "A"), (46, "B"), (49, "C")], W=W, fs=26)),
             work=choices(["A", "B", "C"]), a="B"),
        dict(wide=True, stars=3, prompt="Tiny puts 31 here. Tiny is wrong. Where does 31 go? Circle.", svg=labels_only(nl(20, 40, 2, labels=[20, 40], arrows=[(21, "31")], W=W, fs=26)),
             work=choices(["near 20", "just past 30", "near 40"]), a="just past 30. Tiny read the line as 30 to 40. Halfway is 30, so 31 goes just past halfway."),
        dict(wide=True, stars=3, prompt="What number could each arrow show?", svg=labels_only(nl(30, 50, 2, labels=[30, 50], arrows=[(34, "A"), (40, "B"), (47, "C")], W=W, fs=26)),
             work=frs("A is about {S}.", "B is about {S}.", "C is about {S}."), a="A about 34 (accept 33, 34 or 35) · B 40 (halfway) · C about 47 (accept 46, 47 or 48)"),
    ],
    exit=[
        dict(wide=True, prompt="Where does 38 go? Circle.", svg=nl(30, 40, 2, labels=[30, 35, 40], red=[35], W=W, fs=26),
             work=choices(["left of 35", "right of 35"]), a="right of 35"),
        dict(wide=True, prompt="Estimate the number at the arrow.", svg=nl(40, 50, 2, labels=[40, 50], arrows=[(41, "")], W=W, fs=26),
             work=fr("It is about {B}."), a="about 41 (accept 41 or 42). It is closer to 40."),
    ],
)

# ---------- Guide D (Y1 Spr B3 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 3 · Step 7 · Estimate on a number line to 50"
L["guide_url"] = "https://drive.google.com/file/d/1ruLwE4nQFjU3JWZkKq5zmBSz1n9DyoS4/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To estimate where a number goes, read both ends, find halfway first, then decide which end it is closer to: “Halfway is ___. ___ is closer to ___, so it goes here.”</p>
<div class="dnm"><b>Do not miss:</b> an estimate is a good guess, not exact. Two answers that are close can both be right. Read both end numbers before placing.</div>
<h4>Key model</h4><p>A number line with the ends labeled and halfway marked (25, 35, 45), and a 0 to 10 line to compare with.</p>
<h4>Avoid</h4><p>Insisting on one exact answer. Snapping every number onto a ten.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count (fluency), shape (last term), add together (last week), 1 more (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a number line to 50: 44.</li><li>Halfway between 0 and 10 is 5.</li><li>7 is to the right of 5.</li></ul>
<div class="dnm"><b>Gate:</b> if halfway is not secure, stay here. Run the instructional assistant pre-teach: mark 5 as halfway on 0 to 10; 1 to 4 are left of halfway, 6 to 9 are right.</div>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>38 goes right of 35: uses halfway.</li><li>About 41, closer to 40: estimates an arrow and says why (accept 41 or 42).</li></ul>
<h4>Show call</h4><p>Show a 20 to 30 line with an arrow a little left of halfway. “Tiny says the arrow could be 26. True or false?” (False: halfway is 25 and the arrow is left of it, so it is less than 25.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“Halfway is ___.” “___ is to the left / right of halfway.” “___ is closer to ___, so it goes here.”</p><h4>Support</h4><p>A 0 to 10 line, a 0 to 50 line and number cards on the tables. Accept close estimates.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch and count each picture once; trace each shape with a finger; count all the apples; count forwards from 19 on a number track.")
for p, g in zip(L["prereq"], [
    _gd(point="Read a number line to 50.", say="“Count on from 43.”", ell="Touch each mark and say it together.", tier2="Put a counter on each mark from 41.",
        watch="Writing 45 (skipping a mark). Response: “Touch every mark.”"),
    _gd(point="Halfway between 0 and 10 is 5.", say="“Where is the middle?”", ell="Teach “halfway” with two hands meeting in the middle.", tier2="Fold a 0 to 10 paper strip in half.",
        watch="Writing 10 or 1. Response: “Fold it in half. Which number is in the middle?”", stuck="Gate: if this breaks, run the instructional assistant pre-teach midpoint game first."),
    _gd(point="Left or right of a point.", say="“Is 7 more or less than 5?”", ell="Teach left and right with hands.", tier2="Forced choice: point left or point right.",
        watch="Saying left. Response: “Bigger numbers are to the right.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: estimate, halfway and closer to.", point="Find halfway first, then decide which end the number is closer to.", ell="Pre-teach 3 words: estimate, halfway, closer to. Use two hands for halfway.",
                       student="“Halfway is ___. ___ is closer to ___, so it goes here.” Rehearse: choral, partner, on your own.",
                       tier2="Model first: a 0 to 10 line with 5 marked, then the same places on 20 to 30.")
for p, g in zip(L["ido"], [
    _gd(point="Use a 0 to 10 line to estimate on 20 to 30.", say="“24 sits like 4. 29 sits like 9.”", student="“29 is close to 30.”", ell="Point to 4, then to 24; say “same place”.",
        tier2="Lay the 0 to 10 strip under the 20 to 30 line.", watch="Putting 24 at the far right. Response: “Where is 4 on the top line?”"),
    _gd(point="Halfway first, then left or right.", say="“Halfway is 35. 32 is less, so left.”", student="“32 is to the left of halfway.”", ell="Frame: “Halfway is ___.”",
        tier2="Forced choice: left or right of halfway?", watch="Putting 32 on 30 exactly. Response: “Is it exactly 30? A bit more.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Use halfway to choose an arrow.", say="“Halfway is 25. Is 24 less or more? Just less.”", student="“24 is just before halfway, so it is C.”", ell="Frame: “24 is at ___.”",
        tier2="Mark 25 first with your finger.", watch="Circling A (28). Response: “Is 24 more than 25? It is just less: left of halfway.”"),
    _gd(point="An estimate can be a range.", say="“Between which two marks is the arrow?”", student="“It could be 42.”", ell="Teach “between” with two hands.",
        tier2="Count the marks: 30, 35, 40, 45, 50.", watch="Writing 45 or 48. Response: “Is the arrow past the 45 mark?”"),
    _gd(point="Closer to an end: estimate near that end.", say="“Which end is it closer to?”", student="“It is closer to 40, so it could be 39.”", ell="Teach “closer to” with a hand near the other hand.",
        tier2="Forced choice: near 30 or near 40?", watch="Writing 40 or 31. Response: “It is not on 40. Just a little less. Accept 38 or 39.”"),
    _gd(point="Spot a halfway mistake.", say="“Is 28 more or less than 25?”", student="“28 is greater than 25, so it goes right.”", ell="Frame: “Tiny is wrong because ___.”",
        tier2="Count on from 25 to 28 along the line.", watch="Agreeing with Tiny. Response: “Which side of 25 are bigger numbers?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Find halfway between 20 and 40.", ell="Frame: “Halfway is 30.”", tier2="Fold a 20 to 40 paper strip in half.",
        steps=["Read the ends: 20 and 40.", "Count the jumps to the middle mark.", "The middle is 30."], tell="“Halfway is the middle.”",
        watch="Writing 25 (halfway on a 20 to 30 line). Response: “Read both ends: 20 and 40. The middle is 30.”"),
    _gd(point="A number between 30 and 35.", ell="Teach “between” with two hands.", tier2="Use a 30 to 40 line with every mark.",
        steps=["Find 30 and 35.", "Count the marks between: 31, 32, 33, 34.", "Write one of them."], tell="“Many answers can be right.”",
        watch="Writing 35 or 30. Response: “Between means not the end numbers.”"),
    _gd(point="Left or right of halfway.", ell="Point left for less, right for more.", tier2="Forced choice for each number.",
        steps=["Halfway is 45.", "Is 43 less or more than 45? Less.", "Less goes left: circle left of 45."], tell="“Less goes left. More goes right.”",
        watch="Circling right of 45. Response: “Is 43 more or less than 45?”"),
    _gd(point="★★ Draw arrows using halfway.", ell="Frame: “22 is to the left of halfway.”", tier2="Put a finger on 25 first.",
        steps=["Halfway is 25.", "22 is less: draw left of 25.", "27 is more: draw right of 25."], tell="“Find halfway first.”",
        watch="Drawing 22 on 20 exactly. Response: “22 is a little more than 20.”"),
    _gd(point="★★ Estimate numbers at arrows.", ell="Frame: “It is about ___.”", tier2="Fold the line in half to find 35.",
        steps=["Halfway is 35.", "The first arrow is close to 30: about 31.", "The second is past halfway: about 37."], tell="“Close answers are right: 31 or 32, and 36 to 38.”",
        watch="Writing 30 and 40. Response: “Is the arrow exactly on 30?”"),
    _gd(point="★★ Choose the arrow for 46.", ell="Read A, B, C aloud.", tier2="Find halfway (45) first.",
        steps=["Halfway is 45.", "46 is just past halfway.", "Circle B."], tell="“46 is just a bit more than 45.”",
        watch="Circling C. Response: “Is 46 close to 50?”"),
    _gd(point="★★★ Read both ends before placing.", ell="Frame: “31 goes just past halfway.”", tier2="Cover the arrow; find halfway (30) first.",
        steps=["The ends are 20 and 40.", "Halfway is 30.", "31 is just past 30: circle it."], tell="“Read both ends first.”",
        watch="Choosing near 20. Response: “What is the first number? Is 31 close to 20?”", reveals="Reads the ends before estimating. Skip if overloaded."),
    _gd(point="★★★ Estimate three arrows on 30 to 50.", ell="Frame: “A is about 34.”", tier2="Mark halfway (40) first.",
        steps=["Halfway is 40.", "A is left of halfway: about 34.", "B is on halfway: 40.", "C is close to 50: about 47."], tell="“Close answers are right: 33 to 35 for A, 46 to 48 for C.”",
        watch="Writing 35 for B. Response: “Halfway between 30 and 50 is 40.”", reveals="Uses halfway on a longer line. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Decide left or right of halfway.", reveals="Right of 35: uses halfway to place a number.", ell="Read the question aloud.",
        tier2="Read aloud; allow a 30 to 40 line.", watch="Circling left. Note it; do not correct during the exit ticket."),
    _gd(point="Estimate an arrow from the end it is closer to.", reveals="About 41 (accept 41 or 42): it is closer to 40.", ell="Read “closer to” aloud.",
        tier2="Read aloud; point to the ends.", watch="Writing 40 or 45. Note it for tomorrow."),
]): p["guide"] = g


# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
def NL(a, b, marks=(), **k):
    return dict(k="numberline", **{"from": a, "to": b}, step=1, labels=[a, (a + b) // 2, b], marks=list(marks), **k)
add_intros(L,
    prereq=["In this problem we find the missing number.", "In this problem we find halfway between 0 and 10.", "In this problem we find where 7 is."],
    ido=["In this problem we use 4 and 9 to place 24 and 29.", "In this problem we draw an arrow to 32."],
    wedo=["In this problem we find the arrow for 24.", "In this problem we find Mariam's number.",
          "In this problem the arrow is close to 40. We estimate.", "In this problem we check Tiny. Where does 28 go?"],
    youdo=["In this problem we write the number at halfway: 20 to 40.", "In this problem we write a number between 30 and 35.",
           "In this problem we find where 43 goes.", "In this problem we draw arrows to 22 and 27.",
           "In this problem we estimate the numbers at 2 arrows.", "In this problem we find the arrow for 46.",
           "In this problem we check Tiny. Where does 31 go?", "In this problem we estimate the numbers at 3 arrows."],
    exit=["In this problem we find where 38 goes.", "In this problem we estimate the number at the arrow."])
add_tools(L, "prereq", [[{"k": "numberline", "from": 41, "to": 46, "labels": [41, 42, 43, 45, 46], "marks": [{"at": 44, "show": "?"}]}],
                        [{"k": "numberline", "from": 0, "to": 10, "labels": "ends", "marks": [{"at": 5, "show": "?"}]}],
                        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5, 7]}]])
add_tools(L, "ido", [[NL(0, 10, [4, 9]), NL(20, 30, [24, 29])], [NL(30, 40, [32])]])
add_tools(L, "wedo", [[NL(20, 30, [21, 24, 28])], [{"k": "numberline", "from": 30, "to": 50, "step": 5, "labels": [30, 40, 50], "marks": [43]}],
                      [NL(30, 40, [39])], [NL(20, 30, [28])]])
add_tools(L, "youdo", [[NL(20, 40, [30])], [NL(30, 40, [32])], [NL(40, 50, [43])], [NL(20, 30, [22, 27])],
                       [NL(30, 40, [31, 37])], [NL(40, 50, [46])], [NL(20, 40, [31])], [NL(30, 50, [34, 40, 47])]])
add_tools(L, "exit", [[NL(30, 40, [38])], [NL(40, 50, [41])]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many stars?<div class="vis">{objs("star", 8, per=4, s=40)}</div><p class="big">{SBOX}</p>', a="8", slide="How many stars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the circle.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the circle (3rd shape)", slide="Circle the circle.", strand="Shape", when="last term", calc=False),
    dict(q=f'How many apples altogether?<div class="vis">{two_groups("apple", 4, 3, s=34)}</div><p class="big">{SBOX}</p>', a="7", slide="4 apples and 3 apples. How many apples altogether?", strand="Add together", when="last week", calc=False),
    dict(q=f'<b>1 more</b> than 19 is<p class="big">{SBOX}</p>', a="20", slide="1 more than 19 is ___", strand="1 more", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will estimate where numbers go on a number line. We find halfway first."


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _half(a, b, n=None, side=None):
    """support: place / judge n on an a to b line using halfway."""
    h = (a + b) // 2
    con = [f"Lay number cards {a} to {b} in a row on the floor.", f"Fold the row in half: the middle card is {h}."]
    vis = [f"Draw a line. Write {a} and {b} at the ends.", f"Fold the paper strip in half. Mark {h} at the fold."]
    if n is not None:
        rel = "less" if n < h else ("more" if n > h else "the same")
        end = a if n - a < b - n else b
        con.append(f"Stand on {h}. Is {n} {rel} than {h}? Walk {'left' if n < h else 'right'} to {n}." if n != h else f"{n} is halfway.")
        vis.append(f"{n} is {'left' if n < h else 'right'} of {h}, closer to {end}. Draw the arrow there." if n != h else f"Write {h} at the fold.")
        say = f"“Halfway is {h}. {n} is {rel} than {h}, so it goes {'left' if n < h else 'right'}, near {end}.”" if n != h else f"“Halfway between {a} and {b} is {h}.”"
        marks = [n]
    else:
        con.append("Point to the place of the arrow on your card row. Read the card there.")
        vis.append("Is the arrow left or right of halfway? Which end is it near?")
        say = f"“Halfway is {h}. Which end is the arrow closer to? It is about ___.”"
        marks = []
    return dict(concrete=con, visual=vis, say=say, ideas="Use a long skipping rope as the line; children stand at the ends and halfway.",
                tools=[{"k": "numberline", "from": a, "to": b, "step": 1, "labels": [a, h, b], "marks": marks}, {"k": "numbertrack", "from": a, "to": b}])


def _arrow(a, b, at, ans):
    d = _half(a, b)
    h = (a + b) // 2
    d["visual"] = [f"Write {a}, {h} and {b} under the line.", f"The arrow is {'left' if at < h else ('right' if at > h else 'on')} of {h}, near {a if at - a < b - at else b}.",
                   f"Count on along the marks: about {ans}."]
    d["say"] = f"“The arrow is near {a if at - a < b - at else b}. It is about {ans}. Close answers are right.”"
    d["tools"] = [{"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": [at]}]
    return d


_SUP = {
    "prereq": [
        dict(concrete=["Lay number cards 41 to 46; turn 44 face down.", "Count along: 41, 42, 43 ...", "The hidden card is 44."],
             visual=["Touch each mark and say its number.", "The empty box comes after 43: write 44."], say="“43, 44, 45. 44 is missing.”",
             tools=[{"k": "numbertrack", "from": 41, "to": 46, "hide": [44]}]),
        dict(concrete=["Make a 0 to 10 paper strip.", "Fold it in half.", "The fold is on 5."], visual=["Draw 0 and 10 at the ends.", "Count 5 marks from each end: they meet at 5."],
             say="“Halfway between 0 and 10 is 5: 5 steps from each end.”", tools=[{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5]}]),
        dict(concrete=["Stand on 5 on a floor number line.", "Walk to 7. Which way did you go?", "Right: bigger numbers are to the right."],
             visual=["Ring 5 and 7 on a line.", "7 is after 5: it is on the right."], say="“7 is more than 5, so 7 is to the right of 5.”",
             tools=[{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5, 7]}]),
    ],
    "ido": [dict(concrete=["Lay a 0 to 10 strip above a 20 to 30 strip.", "Put a counter on 4 and on 9.", "Put counters straight below: 24 and 29."],
                 visual=["Draw both lines, one under the other.", "Draw lines straight down from 4 and 9.", "Label 24 and 29."],
                 say="“24 is in the same place as 4. 29 is in the same place as 9: close to the end.”",
                 tools=[{"k": "numberline", "from": 0, "to": 10, "labels": [0, 5, 10], "marks": [4, 9]}, {"k": "numberline", "from": 20, "to": 30, "labels": [20, 25, 30], "marks": [24, 29]}]),
            _half(30, 40, 32)],
    "wedo": [_half(20, 30, 24), _arrow(30, 50, 43, "42 or 43"), _arrow(30, 40, 39, 39), _half(20, 30, 28)],
    "youdo": [_half(20, 40, 30), dict(_half(30, 40, 32), say="“Between 30 and 35: 31, 32, 33 or 34.”"), _half(40, 50, 43), _half(20, 30, 22),
              _arrow(30, 40, 31, "31 and 37"), _half(40, 50, 46), _half(20, 40, 31), _arrow(30, 50, 40, "34, 40 and 47")],
    "exit": [_half(30, 40, 38), _arrow(40, 50, 41, 41)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star once.", "Say 1 number for each.", "Write 8."], point="The last number we say is how many: 8.",
        ell="Frame: “There are 8 stars.”", tier2="Put a counter on each star.", watch="Counting a star twice. Response: “Touch each one once.”",
        tools=[{"k": "objects", "kind": "star", "n": 8}],
        support=dict(concrete=["Put a counter on each star.", "Move the counters to a ten frame.", "Count: 8."], visual=["Cross each star as you count.", "4 and 4: 8."],
                     say="“4 on top, 4 below: 8.”", tools=[{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find the circle.", steps=["Look at each shape.", "Find the round one.", "Circle it."], point="A circle is round, with no corners.",
        ell="Frame: “This is a circle.”", tier2="Trace real shapes.", watch="Circling the square. Response: “Does it have corners?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
        support=dict(concrete=["Give a square, triangle and circle block.", "Feel for corners.", "No corners: circle."], visual=["Dot each corner.", "The shape with no dots is the circle."],
                     say="“A circle is round. It has no corners.”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["vertices"]}])),
    _gd(intro="In this box we put 4 apples and 3 apples together.", steps=["Count the first group: 4.", "Count on the second group: 5, 6, 7.", "Write 7."],
        point="Altogether means both groups: 4 and 3 make 7.", ell="Frame: “4 and 3 make 7 altogether.”", tier2="Use 4 red and 3 yellow counters.",
        watch="Writing 4 or 3. Response: “Count both groups.”", tools=[{"k": "partwhole", "whole": 7, "parts": [4, 3]}],
        support=dict(concrete=["Put 4 red and 3 yellow counters on a ten frame.", "Count on from 4: 5, 6, 7."], visual=["Draw 4 dots and 3 dots.", "Count them all: 7."],
                     say="“4 and 3 more make 7.”", tools=[{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}])),
    _gd(intro="In this box we find 1 more than 19.", steps=["Say 19.", "Say the next number.", "Write 20."], point="1 more is the next number: 19 and 1 more make 2 full tens: 20.",
        ell="Frame: “1 more than 19 is 20.”", tier2="Count along a number track from 15.", watch="Writing 110 or 10. Response: “Say it: nineteen, twenty.”",
        tools=[{"k": "numbertrack", "from": 16, "to": 21, "marker": 19}],
        support=dict(concrete=["Show 1 full ten frame and 9 counters: 19.", "Add 1 counter.", "Now 2 full frames: 20."], visual=["Ring 19 on a track.", "Hop 1 box right: 20."],
                     say="“19 and 1 more make 2 tens: 20.”", tools=[{"k": "tenframe", "count": 10, "count2": 9, "frames": 2}, {"k": "numbertrack", "from": 16, "to": 21, "marker": 19}])),
]

# ---------- best tools (27 Nov, handoff/team/BESTTOOLS.md, PK/K wave): the lesson's own model first (pre-loaded with ----------
# this problem's numbers), then the concrete or picture bridge, then another view. Planned keys show as "coming soon".
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "objects", "kind": "star", "n": 8}, {"k": "countmat", "n": 8, "kind": "star", "layout": "scatter"}, {"k": "tenframe", "count": 8}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}],
        [{"k": "partwhole", "whole": 7, "parts": [4, 3]}, {"k": "partmat", "whole": 7, "parts": [4, 3], "start": "whole"}, {"k": "tenframe", "count": 4, "count2": 3}],
        [{"k": "numbertrack", "from": 16, "to": 20, "hide": [20], "marker": 19}, {"k": "tenframe", "count": 19, "frames": 2}, {"k": "numberline", "from": 16, "to": 21, "labels": "all", "marks": [19]}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 41, "to": 46, "labels": [41, 42, 43, 45, 46], "marks": [{"at": 44, "show": "?"}]}, {"k": "estimateline", "from": 41, "to": 46, "half": True, "ticks": "none", "n": 44}, {"k": "rekenrek", "beads": 100, "show": 44}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "ends", "marks": [{"at": 5, "show": "?"}]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5, 7]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 7}, {"k": "rekenrek", "beads": 20, "show": 7}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 5, 10], "marks": [4, 9]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 10}, {"k": "rekenrek", "beads": 20, "show": 10}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 32}, {"k": "rekenrek", "beads": 100, "show": 32}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [21, 24, 28]}, {"k": "estimateline", "from": 20, "to": 30, "half": True, "ticks": "none", "n": 24}, {"k": "rekenrek", "beads": 100, "show": 24}],
        [{"k": "numberline", "from": 30, "to": 50, "step": 5, "labels": [30, 40, 50], "marks": [43]}, {"k": "estimateline", "from": 30, "to": 50, "half": True, "ticks": "none", "n": "?", "at": 41}, {"k": "rekenrek", "beads": 100, "show": 41}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [39]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": "?", "at": 40}, {"k": "rekenrek", "beads": 100, "show": 40}],
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [28]}, {"k": "estimateline", "from": 20, "to": 30, "half": True, "ticks": "none", "n": 28}, {"k": "rekenrek", "beads": 100, "show": 28}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": [20, 30, 40], "marks": [30]}, {"k": "estimateline", "from": 20, "to": 40, "half": True, "ticks": "none", "n": 30}, {"k": "rekenrek", "beads": 100, "show": 30}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 31}, {"k": "numbertrack", "from": 30, "to": 40}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [43]}, {"k": "estimateline", "from": 40, "to": 50, "half": True, "ticks": "none", "n": 43}, {"k": "rekenrek", "beads": 100, "show": 43}],
        [{"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [22, 27]}, {"k": "estimateline", "from": 20, "to": 30, "half": True, "ticks": "none", "n": 22}, {"k": "rekenrek", "beads": 100, "show": 22}],
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [31, 37]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": "?", "at": 31}, {"k": "rekenrek", "beads": 100, "show": 31}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [46]}, {"k": "estimateline", "from": 40, "to": 50, "half": True, "ticks": "none", "n": 46}, {"k": "rekenrek", "beads": 100, "show": 46}],
        [{"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": [20, 30, 40], "marks": [31]}, {"k": "estimateline", "from": 20, "to": 40, "half": True, "ticks": "none", "n": 31}, {"k": "rekenrek", "beads": 100, "show": 31}],
        [{"k": "numberline", "from": 30, "to": 50, "step": 1, "labels": [30, 40, 50], "marks": [34, 40, 47]}, {"k": "estimateline", "from": 30, "to": 50, "half": True, "ticks": "none", "n": "?", "at": 34}, {"k": "rekenrek", "beads": 100, "show": 34}],
    ],
    "exit": [
        [{"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [38]}, {"k": "estimateline", "from": 30, "to": 40, "half": True, "ticks": "none", "n": 38}, {"k": "rekenrek", "beads": 100, "show": 38}],
        [{"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [41]}, {"k": "estimateline", "from": 40, "to": 50, "half": True, "ticks": "none", "n": "?", "at": 41}, {"k": "rekenrek", "beads": 100, "show": 41}],
    ],
})
# support card: (concrete_tool = the virtual twin of the hands-on materials, visual_tool = the picture way)
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "objects", "kind": "star", "n": 8}),
        ({"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}, {"k": "sorter", "items": ["square", "triangle", "circle"], "groups": ["curved", "straight sides"]}),
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "dotcards", "n": 4, "layout": "line", "parts": [4, 3]}),
        ({"k": "tenframe", "count": 10}, {"k": "numbertrack", "from": 16, "to": 20, "hide": [20], "marker": 19}),
    ],
    "prereq": [
        ({"k": "turns", "start": "up", "turn": "quarter", "dir": "clockwise"}, {"k": "numberline", "from": 41, "to": 46, "labels": [41, 42, 43, 45, 46], "marks": [{"at": 44, "show": "?"}]}),
        ({"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 5}, {"k": "numberline", "from": 0, "to": 10, "labels": "ends", "marks": [{"at": 5, "show": "?"}]}),
        ({"k": "numberline", "from": 0, "to": 10, "labels": "all", "marks": [5, 7]}, {"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 7}),
    ],
    "ido": [
        ({"k": "estimateline", "from": 0, "to": 10, "half": True, "ticks": "none", "n": 10}, {"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": [0, 5, 10], "marks": [4, 9]}),
        ({"k": "numcards", "from": 29, "to": 41}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}),
    ],
    "wedo": [
        ({"k": "numcards", "from": 19, "to": 31}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [21, 24, 28]}),
        ({"k": "numcards", "from": 29, "to": 51}, {"k": "numberline", "from": 30, "to": 50, "step": 5, "labels": [30, 40, 50], "marks": [43]}),
        ({"k": "numcards", "from": 29, "to": 41}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [39]}),
        ({"k": "numcards", "from": 19, "to": 31}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [28]}),
    ],
    "youdo": [
        ({"k": "numcards", "from": 19, "to": 41}, {"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": [20, 30, 40], "marks": [30]}),
        ({"k": "numcards", "from": 29, "to": 41}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [32]}),
        ({"k": "numcards", "from": 39, "to": 51}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [43]}),
        ({"k": "numcards", "from": 19, "to": 31}, {"k": "numberline", "from": 20, "to": 30, "step": 1, "labels": [20, 25, 30], "marks": [22, 27]}),
        ({"k": "numcards", "from": 29, "to": 41}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [31, 37]}),
        ({"k": "numcards", "from": 39, "to": 51}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [46]}),
        ({"k": "numcards", "from": 19, "to": 41}, {"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": [20, 30, 40], "marks": [31]}),
        ({"k": "numcards", "from": 29, "to": 51}, {"k": "numberline", "from": 30, "to": 50, "step": 1, "labels": [30, 40, 50], "marks": [34, 40, 47]}),
    ],
    "exit": [
        ({"k": "numcards", "from": 29, "to": 41}, {"k": "numberline", "from": 30, "to": 40, "step": 1, "labels": [30, 35, 40], "marks": [38]}),
        ({"k": "numcards", "from": 39, "to": 51}, {"k": "numberline", "from": 40, "to": 50, "step": 1, "labels": [40, 45, 50], "marks": [41]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'objects', 'kind': 'star', 'n': 8}),
        dict(mode='point', prompt='Point to the circle.', at=3, correct_when='Points to the circle (3rd shape)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show how many apples with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, 3]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[19, 20, 21], answer=20, correct_when='Shows the 20 card: 20', tool={'k': 'numbertrack', 'from': 16, 'to': 20, 'hide': [20], 'marker': 19}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[43, 44, 45], answer=44, correct_when='Shows the 44 card: 44', tool={'k': 'numberline', 'from': 41, 'to': 46, 'labels': [41, 42, 43, 45, 46], 'marks': [{'at': 44, 'show': '?'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'ends', 'marks': [{'at': 5, 'show': '?'}]}),
        dict(mode='hold_up', card='word', prompt='Show the left card or the right card.', choices=['left', 'right'], answer='right', correct_when='Shows right: right', tool={'k': 'numberline', 'from': 0, 'to': 10, 'labels': 'all', 'marks': [5, 7]}),
    ],
    "ido": [
        dict(mode='point', prompt='Point to where 24 and 29 go on the line.', correct_when='Points to 24 a little left of 25 and 29 very close to 30', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': [0, 5, 10], 'marks': [4, 9]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[31, 32, 33], answer=32, correct_when='Points to or taps 32: Halfway is 35. 32 goes left of halfway, near 30.', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 35, 40], 'marks': [32]}),
    ],
    "wedo": [
        dict(mode='point', prompt='Point to the arrow that shows 24.', at=3, correct_when='Points to C (21 is B, 28 is A)', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': [20, 25, 30], 'marks': [21, 24, 28]}),
        dict(mode='say', prompt="Tell me: what could Mariam's number be?", frame='41, 42, 43 or ___', correct_when='Says it (or points while the adult says it): 41, 42, 43 or 44 (between 40 and 45)', tool={'k': 'numberline', 'from': 30, 'to': 50, 'step': 5, 'labels': [30, 40, 50], 'marks': [43]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[38, 39, 40], answer=39, correct_when='Shows the 39 card: about 39 (accept 38 or 39)', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 35, 40], 'marks': [39]}),
        dict(mode='say', prompt='Tell me: where does 28 go?', frame='___ of 25', correct_when='Says it (or points while the adult says it): right of 25 (28 is greater than 25)', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': [20, 25, 30], 'marks': [28]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'numberline', 'from': 20, 'to': 40, 'step': 1, 'labels': [20, 30, 40], 'marks': [30]}),
        dict(mode='say', prompt='Say the numbers.', frame='31, 32, 33 or ___', correct_when='Says it (or points while the adult says it): 31, 32, 33 or 34', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 35, 40], 'marks': [32]}),
        dict(mode='say', prompt='Tell me: where does 43 go?', frame='___ of 45', correct_when='Says it (or points while the adult says it): left of 45', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': [40, 45, 50], 'marks': [43]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[21, 22, 23], answer=22, correct_when='Points to or taps 22: 22 a little left of halfway (between 20 and 25) · 27 a little right of halfway (between ...', tool={'k': 'numberline', 'from': 20, 'to': 30, 'step': 1, 'labels': [20, 25, 30], 'marks': [22, 27]}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[30, 31, 32], answer=31, correct_when='Shows the 31 card: about 31 (accept 31 or 32) · about 37 (accept 36, 37 or 38)', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 35, 40], 'marks': [31, 37]}),
        dict(mode='point', prompt='Point to the arrow that shows 46.', at=2, correct_when='Points to B', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': [40, 45, 50], 'marks': [46]}),
        dict(mode='say', prompt='Tell me: where does 31 go?', frame='just past ___.', correct_when='Says it (or points while the adult says it): just past 30. Tiny read the line as 30 to 40. Halfway is 30, so 31 goes just past halfway.', tool={'k': 'numberline', 'from': 20, 'to': 40, 'step': 1, 'labels': [20, 30, 40], 'marks': [31]}),
        dict(mode='say', prompt='Tell me: what number could each arrow show?', frame='A about 34 · B 40 · C about ___', correct_when='Says it (or points while the adult says it): A about 34 (accept 33, 34 or 35) · B 40 (halfway) · C about 47 (accept 46, 47 or 48)', tool={'k': 'numberline', 'from': 30, 'to': 50, 'step': 1, 'labels': [30, 40, 50], 'marks': [34, 40, 47]}),
    ],
    "exit": [
        dict(mode='say', prompt='Tell me: where does 38 go?', frame='___ of 35', correct_when='Says it (or points while the adult says it): right of 35', tool={'k': 'numberline', 'from': 30, 'to': 40, 'step': 1, 'labels': [30, 35, 40], 'marks': [38]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[40, 41, 42], answer=41, correct_when='Points to or taps 41: about 41 (accept 41 or 42). It is closer to 40.', tool={'k': 'numberline', 'from': 40, 'to': 50, 'step': 1, 'labels': [40, 45, 50], 'marks': [41]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
_EL = lambda a, b, n: {"k": "estimateline", "from": a, "to": b, "half": True, "ticks": "none", "n": n}
_NLm = lambda a, b, *m: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": [a, (a + b) // 2, b], "marks": list(m)}
# decision 7: a partly worked We Do 1 (the I Do 2 type): halfway (45) is found and 47 is "more, so right"; students draw the arrow
add_problem(L, "wedo", dict(wide=True, prompt="Draw an arrow to 47.", svg=nl(40, 50, 2, labels=[40, 50], red=[45], room=44, draw=True, W=W, fs=26),
                            work=fr("Halfway is 45.") + fr("47 is more than 45, so it goes right."), a="right of halfway, between 45 and 50",
                            notes="Partly worked: halfway (45) is found, and 47 goes right of halfway. Students draw the arrow between 45 and 50."),
            dict(intro="In this problem we finish the last step.", point="Halfway is 45. 47 is more than 45, so the arrow goes right of halfway, between 45 and 50.",
                 steps=["Read the first line: halfway is 45.", "Read the second line: 47 goes right.", "Students draw the arrow between 45 and 50."],
                 say="“Halfway is 45. 47 is more, so it goes right. Draw your arrow.”", student="“47 is to the right of halfway.”",
                 ell="Frame: “___ is to the right of halfway.”", tier2="Put a finger on the red halfway mark, then move right a little.",
                 watch="Drawing the arrow on 50. Response: “Is 47 exactly 50? A bit less.”",
                 stuck="Reteach the prerequisite: halfway on 0 to 10. Fold a 0 to 10 strip in half: the fold is 5.", tools=[_NLm(40, 50, 47)]),
            _half(40, 50, 47),
            best=[_NLm(40, 50, 47), _EL(40, 50, 47), {"k": "rekenrek", "beads": 100, "show": 47}],
            tools=({"k": "numcards", "from": 39, "to": 51}, _NLm(40, 50, 47)),
            nopencil=dict(mode='point', prompt='Point to where 47 goes on the line.', correct_when='Points right of 45, between 45 and 50', tool=_NLm(40, 50, 47)),
            at=0)


def _where(a, b, n):
    """a ★ You Do: "Where does n go? Circle." left or right of halfway (the youdo 3 type)."""
    h = (a + b) // 2
    side = "left" if n < h else "right"
    return (dict(wide=True, stars=1, prompt=f"Where does {n} go? Circle.", svg=nl(a, b, 2, labels=[a, h, b], red=[h], W=W, fs=26),
                 work=choices([f"left of {h}", f"right of {h}"]), a=f"{side} of {h}"),
            dict(intro=f"In this problem we place {n} with halfway.", point=f"★ Left or right of halfway: {n} is {'less' if n < h else 'more'} than {h}.",
                 steps=[f"Halfway is {h}.", f"Is {n} less or more than {h}? {'Less' if n < h else 'More'}.", f"{'Less goes left' if n < h else 'More goes right'}: circle {side} of {h}."],
                 tell="“Less goes left. More goes right.”", ell="Point left for less, right for more.", tier2="Forced choice for each number.",
                 watch=f"Circling {'right' if n < h else 'left'} of {h}. Response: “Is {n} more or less than {h}?”",
                 stuck="Reteach the prerequisite: left and right on 0 to 10. Stand on 5 on a floor number line, walk to 7: right is bigger.", tools=[_NLm(a, b, n)]),
            _half(a, b, n),
            dict(best=[_NLm(a, b, n), _EL(a, b, n), {"k": "rekenrek", "beads": 100, "show": n}], tools=({"k": "numcards", "from": a - 1, "to": b + 1}, _NLm(a, b, n)),
                 nopencil=dict(mode='say', prompt=f'Tell me: where does {n} go?', frame=f'___ of {h}', correct_when=f'Says it (or points while the adult says it): {side} of {h}', tool=_NLm(a, b, n))))


# decision 7: 3 ★ of one type in a row ("Where does ___ go? Circle."): 43, and 2 new (23, 48); the halfway and between problems follow
move(L, "youdo", 2, 0)
for _i, (_a, _b, _n) in enumerate(((20, 30, 23), (40, 50, 48))):
    _pr, _nt, _sp, _kw = _where(_a, _b, _n)
    add_problem(L, "youdo", _pr, _nt, _sp, at=_i + 1, **_kw)
_H = "Reteach the prerequisite: halfway on 0 to 10. Fold a 0 to 10 strip in half: the fold is 5."
_R = "Reteach the prerequisite: left and right on 0 to 10. Stand on 5 on a floor number line, walk to 7: right is bigger."
_O = "Reteach the prerequisite: count along a 30 to 40 number track, finger on each box."
fill_teacher(L, {
    "prereq": [("“Count along: 41, 42, 43 ...”", "Reteach the prerequisite: count 1 to 20 on a number track, finger on each box."), ("“Where do the 2 halves meet?”", None),
               ("“Is 7 more or less than 5?”", "Reteach the prerequisite: count 0 to 10 on a track. The numbers get bigger as we go right.")],
    "ido": [(None, _H), (None, _R)],
    "wedo": [(None, None), (None, _R), (None, _O), (None, _H), (None, _R)],
    "youdo": [(None, _R), (None, None), (None, None), (None, _H), (None, _O), (None, _R), (None, _O), (None, _R), (None, _H), (None, _H)],
    "exit": [("“Read it yourself. Find halfway first.”", _R), ("“Read it yourself. Which end is it near?”", _O)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "Where does ___ go? Circle." problems
