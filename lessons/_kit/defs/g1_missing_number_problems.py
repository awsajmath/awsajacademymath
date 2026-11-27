"""G1 · Missing number problems (support block).
Sources: WRM Y2 Autumn Block 2 Step 21 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum
Hub). Pictures are redrawn for SPED/ELL: the two sides of = as ten frames side by side (make both sides look the
same), part-whole models to partition one number, and speech bubbles for Kim and Tiny."""
import svg
from lessons import yes_no, coins_svg, _gd
from defs._yb02 import say, eq, calc, picks, W, guides, tf, sides, BLUE, GRN

PW = lambda whole, part: svg.part_whole(whole, [part, None], r=32, gap=34)


def frames(a, b, c):
    """a + b on the left (red + yellow), c on the right (blue): the right side needs the missing part."""
    return sides(tf(a, add=b, cell=32), tf(c, cell=32, col=BLUE, frames=2), fs=48)


L = dict(
    id="G1_Missing_number_problems", warm_h=30, check_h=46,
    tools=["tenframe", "partwhole", "counters", "barmodel"],
    grade="Grade 1",
    title="Missing number problems",
    ican="I can find a missing number so both sides of = are equal.",
    ccss="1.OA.D.8",
    wrm="WRM Year 2 · Autumn Block 2 · Step 21",
    warm_domains=["Add", "Place value", "Place value", "Money"],
    warm=[],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{svg.part_whole(7, [3, None])}</div>', a="4", slide="7 is the whole. 3 is a part. What is the other part?"),
        dict(q=calc("14 − 7"), a="7", slide="14 − 7 = ___", calc=True),
        dict(q=f'Is 10 + 6 <b>equal to</b> 12 + 4?{yes_no()}', a="Yes (16 = 16)", slide="Is 10 + 6 equal to 12 + 4?"),
    ],
    intro=dict(
        vocab=[("equal to", "= the same on both sides"), ("partition", "split a number into parts"), ("missing number", "the number we find")],
        svg=sides(tf(10, add=6, cell=30), tf(12, add=4, cell=30, col=BLUE, col2=GRN), fs=48),
        rule="Both sides of = are equal. Match the parts to find the missing number.",
        stem="___ is ___ more than ___, so the missing number is ___ less.",
    ),
    ido=[
        dict(prompt="Find the missing number. Make both sides the same.", svg=frames(10, 6, 12),
             work=eq("10 + 6 = 12 + {B}"), a="4",
             notes="DO: Read it: '10 plus 6 is equal to 12 plus something.' Point: the left side has 16. The right side has 12. SAY: 'How many more to make 16? 4.' Then the stem: '12 is 2 more than 10, so the missing number is 2 less than 6.'"),
        dict(prompt="Partition 7 to find the missing number.", svg=PW(7, 3),
             work=eq("10 + 7 = 13 + {B}"), a="4",
             notes="THINK ALOUD: '13 is 10 and 3. I partition 7 into 3 and 4. 10 + 3 + 4 is the same as 13 + 4.' Write 4. Check: 17 = 17."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(8, 4),
             work=eq("10 + 8 = 14 + {B}"), a="4 (8 = 4 + 4)",
             notes="ASK: '14 is 10 and how many more?' (4.) 'Partition 8 into 4 and ...?' Partners say the stem."),
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(6, 3),
             work=eq("20 + 6 = 23 + {B}"), a="3",
             notes="ASK: '23 is 20 and 3. What is left of the 6?' Choral: '23 is 3 more than 20, so the missing number is 3 less than 6.'"),
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(7, 4),
             work=eq("34 − 7 = 30 − {B}"), a="3",
             notes="SAY: '34 is 4 more than 30. 30 has 4 fewer, so we take away 4 less: 7 − 4 = 3.' Check: 27 = 27."),
        dict(prompt="Kim finds the missing number. Use Kim's way.",
             svg=say("Kim", "42 is 1 less than 43,|so the missing number|is 1 more than 5.", fs=20),
             work=eq("43 + 5 = 42 + {B}"), a="6",
             notes="Read Kim's words together. ASK: 'Why 1 more?' (The other part is 1 less, so this part must be 1 more.) Check: 48 = 48."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the missing number. Make both sides the same.", svg=frames(10, 4, 12),
             work=eq("10 + 4 = 12 + {B}"), a="2"),
        dict(stars=1, prompt="Complete the part-whole model. Then find the missing number.", svg=PW(9, 5),
             work=eq("10 + 9 = 15 + {B}"), a="4"),
        dict(stars=1, prompt="Find the missing number.", work=eq("12 + {B} = 10 + 5"), a="3"),
        dict(stars=2, prompt="Find the missing number.", work=eq("17 − {B} = 10 + 2"), a="5"),
        dict(stars=2, prompt="Complete the part-whole model. Then find the missing number.", svg=PW(9, 6),
             work=eq("56 − 9 = 50 − {B}"), a="3"),
        dict(stars=2, prompt="Find the missing number.", work=eq("28 − 6 = 25 − {B}"), a="3"),
        dict(stars=3, prompt="Tiny says the missing number is 20. Is Tiny right? Circle Yes or No.",
             svg=say("Tiny", "35 is 3 more than 32,|so I add 3 more: 20.", fs=20),
             work=yes_no() + eq("32 + 17 = 35 + {B}"), a="No. 14 (35 is 3 more than 32, so add 3 less than 17)"),
        dict(stars=3, multistep=True, prompt="An apple (28 dh) and a pineapple (43 dh) cost the same as an orange (41 dh) and a banana. Find the cost of the banana.",
             work=eq("28 + 43 = 41 + {B}") + eq("The banana costs {B} dirhams."), a="30 dirhams"),
    ],
    exit=[
        dict(wide=True, prompt="Find the missing number.", work=eq("20 + 9 = 25 + {B}"), a="4"),
        dict(wide=True, prompt="Find the missing number.", work=eq("53 − 9 = 50 − {B}"), a="6"),
    ],
)
for _k in ("ido", "wedo", "youdo"):
    for _p in L[_k]:
        _p["wide"] = not ("part-whole" in _p["prompt"] or "Partition" in _p["prompt"])   # part-whole problems fit half a row
# part-whole items sit 2 to a row (they fit half width); keeps the sheet within the 5-page cap
for _p in [L["ido"][1]] + L["wedo"][:3] + [L["youdo"][1], L["youdo"][4]]:
    _p["wide"] = False

L["student_intro"] = "In this lesson we will find a missing number. Both sides of = must be equal."

L["warm4"] = [
    W(calc("6 + 6"), "12", "6 + 6 = ___", "Add", "fluency", calc=True),
    W(f'Circle the <b>smaller</b> number.{picks(53, 35)}', "35", "Circle the smaller number: 53 or 35.", "Place value", "last month"),
    W(calc("62 − 10"), "52", "Find 10 less: 62 − 10 = ___", "Place value", "last week", calc=True),
    W(f'Count the money.{coins_svg([10, 5, 1], grade="Grade 1")}' + eq("{B} dirhams"), "16 dirhams",
      "10 dh + 5 dh + 1 dh = ___ dirhams", "Money", "last term"),
]

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 21 · Missing number problems"
L["guide_url"] = "https://drive.google.com/file/d/15vzfHtRa7gL-DSHEDrhhiCganYbfvfL1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Both sides of = must be equal, so we find a missing number by matching the parts: “13 is 3 more than 10, so the missing number is 3 less than 6.”</p>
<div class="dnm"><b>Do not miss:</b> the direction. If one part is more, the other part must be less to stay equal (for addition).</div>
<h4>Key model</h4><p>Ten frames for both sides; a part-whole model to partition one number.</p>
<h4>Avoid</h4><p>Reading = as “makes” or “the answer is”. Column methods. A letter for the unknown.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, 10 less, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a missing part: 7 is 3 and 4.</li><li>Subtract within 20: 14 − 7 = 7.</li><li>= means the same on both sides: 10 + 6 = 12 + 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find a missing part of a part-whole model within 20, rebuild that first with cubes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal to</b> = the same on both sides</li><li><b>partition</b> = split a number into parts</li><li><b>missing number</b> = the number we find</li></ul>
<h4>Teacher words</h4><ul><li>“Read it: ___ plus ___ is equal to ___ plus something.”</li><li>“What do you know? Show it.”</li><li>“How can you make both sides the same?”</li></ul>
<h4>Routine</h4><p>Read it, show what you know, match the parts, say the stem, check both sides.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ten frames: make both sides look the same.</li><li>Partition one number to match the other side.</li></ol>
<h4>Watch for</h4><ul><li><b>“12 is 2 more, so add 2 more”:</b> “This side grew by 2, so the other part must shrink by 2.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the line with “is equal to”, B partitions; both say the stem; check both sides.</p>
<h4>Watch for</h4><ul><li><b>Subtraction direction:</b> “30 is 4 less than 34, so take away 4 less.”</li><li><b>Reads = as the answer:</b> “Read it: is equal to.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames, counters and part-whole mats on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read it, represent, match the part (addition within 20). Leave subtraction and the ★★★ problems until addition is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>20 + 9 = 25 + 4. Shows: “25 is 5 more, so add 5 less.”</li><li>53 − 9 = 50 − 6. Shows: balance with subtraction.</li></ul>
<h4>Show call</h4><p>Show 10 + 5 = 11 + ___. “What do you know? Do you need to work out both sides?” (4: 11 is 1 more, so 1 less than 5.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is ___ more than ___, so the missing number is ___ less.”</p><h4>Support</h4><p>Ten frames, counters and part-whole mats.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, a ten frame and real coins.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal to, partition, missing number.",
    point="= means both sides have the same value, like a balance. 10 + 6 and 12 + 4 are both 16.",
    ell="Pre-teach 3 words. Show a balance with hands level for “equal to”.",
    student="“___ is ___ more than ___, so the missing number is ___ less.” Rehearse: choral, partner, on your own.",
    tier2="Build both sides with cubes on a balance. Add cubes until it is level.")

TF = lambda a, b: {"k": "tenframe", "count": a, "count2": b}
PWT = lambda w, p: {"k": "partwhole", "whole": w, "parts": [p, "?"]}
guides(L, "prereq", [
    _gd(intro="In this problem we find the missing part of 7.", steps=["7 is the whole.", "3 is a part.", "3 and 4 make 7. Write 4."],
        tools=[PWT(7, 3)], point="Find a missing part.", say="“3 and what make 7?”", ell="Frame: “3 and ___ make 7.”",
        tier2="Count on from 3 with cubes.", watch="Writing 10. Response: “7 is the whole. The parts are smaller.”",
        stuck="Gate: if this is not secure, rebuild part-whole with cubes first."),
    _gd(intro="In this problem we take 7 away from 14.", steps=["14 − 4 = 10.", "10 − 3 = 7.", "Write 7."],
        tools=[{"k": "tenframe", "count": 14}], point="Subtract within 20.", say="“Take 4 to make 10, then 3 more.”",
        ell="Frame: “14 take away 7 is ___.”", tier2="Use two ten frames.", watch="Writing 6 or 8. Response: “Count back on the ten frame.”"),
    _gd(intro="In this problem we check if both sides are equal.", steps=["10 + 6 = 16.", "12 + 4 = 16.", "Same: circle Yes."],
        tools=[TF(16, 16)], point="= means the same value on both sides.", say="“Is each side 16?”", ell="Hands level for “equal”.",
        tier2="Build both with cubes.", watch="Circling No because the numbers are different. Response: “Work out each side.”"),
])
guides(L, "ido", [
    _gd(intro="In this problem we make both sides the same.",
        steps=["Read: 10 plus 6 is equal to 12 plus something.", "The left side shows 16.", "The right side shows 12.", "12 and 4 make 16. Write 4."],
        tools=[TF(16, 12)],
        point="Both sides must have the same value. 12 is 2 more than 10, so the other part is 2 less than 6.",
        say="“Both frames must show the same.”", student="“12 is 2 more than 10, so the missing number is 2 less than 6.”",
        ell="Point to each side of = as you read it.", tier2="Put counters on the right frame until both match.",
        watch="Writing 8 (2 more than 6). Response: “The right side already has 2 more. So add 2 less.”"),
    _gd(intro="In this problem we partition 7 to match 13.",
        steps=["13 is 10 and 3.", "Partition 7 into 3 and 4.", "10 + 3 + 4 is the same as 13 + 4.", "Write 4."],
        tools=[PWT(7, 3)], point="Partition the number so one part matches the other side.", say="“Which part is already on the other side?”",
        student="“7 can be partitioned into 3 and 4.”", ell="Frame: “___ can be partitioned into ___ and ___.”", tier2="Split 7 cubes into 3 and 4.",
        watch="Working out 17 then 17 − 13 slowly. Response: “That works too. Now try matching the parts.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we partition 8 to match 14.", steps=["14 is 10 and 4.", "Partition 8 into 4 and 4.", "Write 4."],
        tools=[PWT(8, 4)], point="Match the part that is already on the other side.", say="“14 is 10 and how many more?”",
        student="“14 is 4 more than 10, so the missing number is 4 less than 8.”", ell="Choral read the line.", tier2="Use cubes in a part-whole mat.",
        watch="Writing 12. Response: “Read it again: 14 plus something is equal to 18.”"),
    _gd(intro="In this problem we partition 6 to match 23.", steps=["23 is 20 and 3.", "Partition 6 into 3 and 3.", "Write 3."],
        tools=[PWT(6, 3)], point="Same idea with tens: 23 is 3 more than 20.", say="“What is left of the 6?”",
        student="“23 is 3 more than 20, so the missing number is 3 less than 6.”", ell="Frame: “___ is ___ more than ___.”", tier2="Use base 10.",
        watch="Writing 9. Response: “The right side is already 3 more. Add 3 less.”"),
    _gd(intro="In this problem we find a missing number in subtraction.", steps=["34 is 4 more than 30.", "Partition 7 into 4 and 3.", "Take away 3 from 30.", "Check: 27 = 27."],
        tools=[PWT(7, 4), {"k": "numberline", "from": 25, "to": 35}], point="Start with 4 less, so take away 4 less.",
        say="“30 has 4 fewer. Take away 4 less.”", student="“30 is 4 less than 34, so take away 4 less than 7.”", ell="Point down for “less”.",
        tier2="Check both sides on a number line.", watch="Writing 11. Response: “Check: 30 − 11 is 19, not 27.”"),
    _gd(intro="In this problem we use Kim's way.", steps=["42 is 1 less than 43.", "So the other part is 1 more than 5.", "Write 6.", "Check: 48 = 48."],
        tools=[{"k": "balance"}], point="One part is 1 less, so the other part is 1 more.", say="“Why 1 more?”",
        student="“42 is 1 less than 43, so the missing number is 1 more than 5.”", ell="Read Kim's words together.", tier2="Check by working out both sides.",
        watch="Writing 4. Response: “The left side is 48. 42 + 4 is 46.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we make both sides the same.", steps=["1. The left side shows 14.", "2. The right side shows 12.", "3. How many more to make 14?", "4. Write it."],
        tools=[TF(14, 12)], point="= means both sides have the same value, so 12 + ? must make 14, like 10 + 4.", tell="“Count the empty boxes you need.”",
        ell="Frame: “12 and ___ make 14.”", tier2="Put counters on the right frame.", watch="Writing 4. Response: “12 + 4 is 16. Is that 14?”"),
    _gd(intro="In this problem we partition 9 to match 15.", steps=["1. 15 is 10 and 5.", "2. Partition 9 into 5 and ___.", "3. Write the missing number."],
        tools=[PWT(9, 5)], point="15 is 10 and 5 more, so partition 9 into 5 and 4: the missing number is 4.", tell="“Find the part that is already on the other side.”",
        ell="Frame: “9 can be partitioned into 5 and ___.”", tier2="Use 9 cubes.", watch="Writing 5. Response: “5 is the part we match. What is the other part?”"),
    _gd(intro="In this problem the missing number is on the left.", steps=["1. 10 + 5 = 15.", "2. 12 and what make 15?", "3. Write it."],
        tools=[TF(12, 15)], point="The missing number can be on either side.", tell="“Read the whole line first.”",
        ell="Choral: “12 plus something is equal to 10 plus 5.”", tier2="Work out 10 + 5 first.", watch="Writing 15. Response: “Read it again. Both sides must be 15.”"),
    _gd(intro="In this problem we find a missing number to take away.", steps=["1. 10 + 2 = 12.", "2. 17 take away what is 12?", "3. Write it."],
        tools=[{"k": "numberline", "from": 10, "to": 17}], point="★★ 17 take away the missing number must leave 12, the value of the other side.", tell="“Work out the side you know first.”",
        ell="Frame: “17 take away ___ is 12.”", tier2="Count back on a number line.", watch="Writing 12. Response: “17 − 12 is 5, not 12.”"),
    _gd(intro="In this problem we partition 9 in subtraction.", steps=["1. 56 is 6 more than 50.", "2. Partition 9 into 6 and 3.", "3. Take away 3 from 50."],
        tools=[PWT(9, 6)], point="★★ Start with 6 less, so take away 6 less.", tell="“Take away less when you start with less.”",
        ell="Frame: “50 is 6 less than 56.”", tier2="Check: 47 = 47.", watch="Writing 15. Response: “Check both sides.”"),
    _gd(intro="In this problem we find the missing number in subtraction.", steps=["1. 25 is 3 less than 28.", "2. Take away 3 less than 6.", "3. Write 3.", "4. Check: 22 = 22."],
        tools=[{"k": "numberline", "from": 20, "to": 28}], point="★★ Start with 3 less, take away 3 less.", tell="“Check both sides at the end.”",
        ell="Frame: “25 is 3 less than 28.”", tier2="Work out 28 − 6 = 22 first.", watch="Writing 9. Response: “25 − 9 is 16. Is that 22?”"),
    _gd(intro="In this problem we check what Tiny says.", steps=["1. 35 is 3 more than 32.", "2. So add 3 less than 17.", "3. 17 − 3 = 14.", "4. Tiny is wrong."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 49, "parts": [35, "?"]}], point="★★★ With addition, more on one part means less on the other.",
        tell="“More here means less there.”", ell="Frame: “Tiny is wrong because ___.”", tier2="Work out 32 + 17 = 49 first.",
        watch="Agreeing with Tiny. Response: “Check: 35 + 20 is 55. Is that 49?”", reveals="Knows the direction. Skip if overloaded."),
    _gd(intro="In this problem we find the cost of a banana.", steps=["1. Read: 28 + 43 = 41 + something.", "2. 41 is 13 more than 28.", "3. So 13 less than 43: 30.", "4. Write 30 dirhams."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 71, "parts": [41, "?"]}], point="★★★ Matching parts in a money story.",
        tell="“The two totals are equal.”", ell="Point to each fruit and its price.", tier2="Work out 28 + 43 = 71, then 71 − 41.",
        watch="Writing 2 (43 − 41). Response: “Match 28 and 41 too.”", reveals="Uses balance in context. Skip if overloaded."),
])
guides(L, "exit", [
    _gd(intro="In this problem we find a missing number to add.", steps=["25 is 5 more than 20.", "5 less than 9 is 4."],
        point="25 is 5 more than 20, so the missing number is 5 less than 9: 4.", reveals="4. Students who write 14 are adding 5 more.", ell="Read aloud.", tier2="Read aloud.",
        watch="Writing 14. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we find a missing number to take away.", steps=["50 is 3 less than 53.", "3 less than 9 is 6."],
        point="50 is 3 less than 53, so we take away 3 less: 9 − 3 = 6.", reveals="6. Shows: the subtraction direction.", ell="Read aloud.", tier2="Read aloud.",
        watch="Writing 12. Note it for tomorrow."),
])

# Page cap (G1 5 pages, Extra Practice 2 pages, nothing left out): 28 − 6 = 25 − ___ is the same type as ★★ 56 − 9 = 50 − ___,
# 12 + ___ = 10 + 5 the same as ★ 10 + 4 = 12 + ___, and the ★ part-whole 10 + 9 = 15 + ___ the same as We Do 1 and 2
del L["youdo"][5]
del L["youdo"][2]
del L["youdo"][1]
