"""G1 · Missing number problems (support block).
Sources: WRM Y2 Autumn Block 2 Step 21 worksheet, answers, TA pre-teach and its Guide D teaching guide (Curriculum
Hub). Pictures are redrawn for SPED/ELL: the two sides of = as ten frames side by side (make both sides look the
same), part-whole models to break apart one number, and speech bubbles for Khadija and Amna."""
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
    warm_domains=["Add", "Place value", "Subtract", "Place value"],
    warm=[],
    prereq=[
        dict(q=f'Complete the part-whole model.<div class="vis">{svg.part_whole(7, [3, None])}</div>', a="4", slide="7 is the whole. 3 is a part. Write the other part."),
        dict(q=calc("14 − 7"), a="7", slide="14 − 7 = ___", calc=True),
        dict(q='Circle Yes or No. Are the two sides <b>equal</b>?' + eq("10 + 6 = 12 + 4") + yes_no(), a="Yes (16 = 16)", slide="Circle Yes or No. Is 10 + 6 equal to 12 + 4?"),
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
        dict(prompt="Break apart 7 to find the missing number.", svg=PW(7, 3),
             work=eq("10 + 7 = 13 + {B}"), a="4",
             notes="THINK ALOUD: '13 is 10 and 3. I break apart 7 into 3 and 4. 10 + 3 + 4 is the same as 13 + 4.' Write 4. Check: 17 = 17."),
    ],
    wedo=[
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(8, 4),
             work=eq("10 + 8 = 14 + {B}"), a="4 (8 = 4 + 4)",
             notes="ASK: '14 is 10 and how many more?' (4.) 'Break apart 8 into 4 and ...?' Partners say the stem."),
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(6, 3),
             work=eq("20 + 6 = 23 + {B}"), a="3",
             notes="ASK: '23 is 20 and 3. What is left of the 6?' Choral: '23 is 3 more than 20, so the missing number is 3 less than 6.'"),
        dict(prompt="Complete the part-whole model. Then find the missing number.", svg=PW(7, 4),
             work=eq("34 − 7 = 30 − {B}"), a="3",
             notes="SAY: '34 is 4 more than 30. 30 has 4 fewer, so we take away 4 less: 7 − 4 = 3.' Check: 27 = 27."),
        dict(prompt="Find the missing number. Use Khadija's way.",
             svg=say("Khadija", "42 is 1 less than 43,|so the missing number|is 1 more than 5.", fs=20),
             work=eq("43 + 5 = 42 + {B}"), a="6",
             notes="Read Khadija's words together. ASK: 'Why 1 more?' (The other part is 1 less, so this part must be 1 more.) Check: 48 = 48."),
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
        dict(stars=3, prompt="Amna says the missing number is 20. Circle Yes or No. Then find the missing number.",
             svg=say("Amna", "35 is 3 more than 32,|so I add 3 more: 20.", fs=20),
             work=yes_no() + eq("32 + 17 = 35 + {B}"), a="No. 14 (35 is 3 more than 32, so add 3 less than 17)"),
        dict(stars=3, multistep=True, prompt="An apple (QR 28) and a pineapple (QR 43) cost the same as an orange (QR 41) and a banana. Find the cost of the banana.",
             work=eq("28 + 43 = 41 + {B}") + eq("The banana costs {B} riyals."), a="30 riyals"),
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
    W(calc("70 − 20"), "50", "70 − 20 = ___", "Subtract", "last week", calc=True),
    W(f'Count the tens and ones.{svg.base10(1, 6)}' + eq("{B}"), "16",
      "Count the tens and ones: 1 ten and 6 ones.", "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]

L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 21 · Missing number problems"
L["guide_url"] = "https://drive.google.com/file/d/15vzfHtRa7gL-DSHEDrhhiCganYbfvfL1/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Both sides of = must be equal, so we find a missing number by matching the parts: “13 is 3 more than 10, so the missing number is 3 less than 6.”</p>
<div class="dnm"><b>Do not miss:</b> the direction. If one part is more, the other part must be less to stay equal (for addition).</div>
<h4>Key model</h4><p>Ten frames for both sides; a part-whole model to break apart one number.</p>
<h4>Avoid</h4><p>Reading = as “makes” or “the answer is”. Column methods. A letter for the unknown.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, subtract tens, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Find a missing part: 7 is 3 and 4.</li><li>Subtract within 20: 14 − 7 = 7.</li><li>= means the same on both sides: 10 + 6 = 12 + 4.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot find a missing part of a part-whole model within 20, rebuild that first with cubes.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal to</b> = the same on both sides</li><li><b>break apart</b> = split a number into parts</li><li><b>missing number</b> = the number we find</li></ul>
<h4>Teacher words</h4><ul><li>“Read it: ___ plus ___ is equal to ___ plus something.”</li><li>“What do you know? Show it.”</li><li>“How can you make both sides the same?”</li></ul>
<h4>Routine</h4><p>Read it, show what you know, match the parts, say the stem, check both sides.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Ten frames: make both sides look the same.</li><li>Break apart one number to match the other side.</li></ol>
<h4>Watch for</h4><ul><li><b>“12 is 2 more, so add 2 more”:</b> “This side grew by 2, so the other part must shrink by 2.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A reads the line with “is equal to”, B breaks apart; both say the stem; check both sides.</p>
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
    tier2="Read every box aloud. Allow cubes, a ten frame and rods.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: equal to, break apart, missing number.",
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
    _gd(intro="In this problem we break apart 7 to match 13.",
        steps=["13 is 10 and 3.", "Break apart 7 into 3 and 4.", "10 + 3 + 4 is the same as 13 + 4.", "Write 4."],
        tools=[PWT(7, 3)], point="Break apart the number so one part matches the other side.", say="“Which part is already on the other side?”",
        student="“7 can be broken apart into 3 and 4.”", ell="Frame: “___ can be broken apart into ___ and ___.”", tier2="Split 7 cubes into 3 and 4.",
        watch="Working out 17 then 17 − 13 slowly. Response: “That works too. Now try matching the parts.”"),
])
guides(L, "wedo", [
    _gd(intro="In this problem we break apart 8 to match 14.", steps=["14 is 10 and 4.", "Break apart 8 into 4 and 4.", "Write 4."],
        tools=[PWT(8, 4)], point="Match the part that is already on the other side.", say="“14 is 10 and how many more?”",
        student="“14 is 4 more than 10, so the missing number is 4 less than 8.”", ell="Choral read the line.", tier2="Use cubes in a part-whole mat.",
        watch="Writing 12. Response: “Read it again: 14 plus something is equal to 18.”"),
    _gd(intro="In this problem we break apart 6 to match 23.", steps=["23 is 20 and 3.", "Break apart 6 into 3 and 3.", "Write 3."],
        tools=[PWT(6, 3)], point="Same idea with tens: 23 is 3 more than 20.", say="“What is left of the 6?”",
        student="“23 is 3 more than 20, so the missing number is 3 less than 6.”", ell="Frame: “___ is ___ more than ___.”", tier2="Use base 10.",
        watch="Writing 9. Response: “The right side is already 3 more. Add 3 less.”"),
    _gd(intro="In this problem we find a missing number in subtraction.", steps=["34 is 4 more than 30.", "Break apart 7 into 4 and 3.", "Take away 3 from 30.", "Check: 27 = 27."],
        tools=[PWT(7, 4), {"k": "numberline", "from": 25, "to": 35}], point="Start with 4 less, so take away 4 less.",
        say="“30 has 4 fewer. Take away 4 less.”", student="“30 is 4 less than 34, so take away 4 less than 7.”", ell="Point down for “less”.",
        tier2="Check both sides on a number line.", watch="Writing 11. Response: “Check: 30 − 11 is 19, not 27.”"),
    _gd(intro="In this problem we use Khadija's way.", steps=["42 is 1 less than 43.", "So the other part is 1 more than 5.", "Write 6.", "Check: 48 = 48."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [42, "?"]}, {"k": "numberline", "from": 40, "to": 50, "marks": [42, 43], "jumps": [[43, 48, "+5"], [42, 48, "+6"]]}], point="One part is 1 less, so the other part is 1 more.", say="“Why 1 more?”",
        student="“42 is 1 less than 43, so the missing number is 1 more than 5.”", ell="Read Khadija's words together.", tier2="Check by working out both sides.",
        watch="Writing 4. Response: “The left side is 48. 42 + 4 is 46.”"),
])
guides(L, "youdo", [
    _gd(intro="In this problem we make both sides the same.", steps=["1. The left side shows 14.", "2. The right side shows 12.", "3. How many more to make 14?", "4. Write it."],
        tools=[TF(14, 12)], point="= means both sides have the same value, so 12 + ? must make 14, like 10 + 4.", tell="“Count the empty boxes you need.”",
        ell="Frame: “12 and ___ make 14.”", tier2="Put counters on the right frame.", watch="Writing 4. Response: “12 + 4 is 16. Is that 14?”"),
    _gd(intro="In this problem we break apart 9 to match 15.", steps=["1. 15 is 10 and 5.", "2. Break apart 9 into 5 and ___.", "3. Write the missing number."],
        tools=[PWT(9, 5)], point="15 is 10 and 5 more, so break apart 9 into 5 and 4: the missing number is 4.", tell="“Find the part that is already on the other side.”",
        ell="Frame: “9 can be broken apart into 5 and ___.”", tier2="Use 9 cubes.", watch="Writing 5. Response: “5 is the part we match. What is the other part?”"),
    _gd(intro="In this problem the missing number is on the left.", steps=["1. 10 + 5 = 15.", "2. 12 and what make 15?", "3. Write it."],
        tools=[TF(12, 15)], point="The missing number can be on either side.", tell="“Read the whole line first.”",
        ell="Choral: “12 plus something is equal to 10 plus 5.”", tier2="Work out 10 + 5 first.", watch="Writing 15. Response: “Read it again. Both sides must be 15.”"),
    _gd(intro="In this problem we find a missing number to take away.", steps=["1. 10 + 2 = 12.", "2. 17 take away what is 12?", "3. Write it."],
        tools=[{"k": "numberline", "from": 10, "to": 17}], point="★★ 17 take away the missing number must leave 12, the value of the other side.", tell="“Work out the side you know first.”",
        ell="Frame: “17 take away ___ is 12.”", tier2="Count back on a number line.", watch="Writing 12. Response: “17 − 12 is 5, not 12.”"),
    _gd(intro="In this problem we break apart 9 in subtraction.", steps=["1. 56 is 6 more than 50.", "2. Break apart 9 into 6 and 3.", "3. Take away 3 from 50."],
        tools=[PWT(9, 6)], point="★★ Start with 6 less, so take away 6 less.", tell="“Take away less when you start with less.”",
        ell="Frame: “50 is 6 less than 56.”", tier2="Check: 47 = 47.", watch="Writing 15. Response: “Check both sides.”"),
    _gd(intro="In this problem we find the missing number in subtraction.", steps=["1. 25 is 3 less than 28.", "2. Take away 3 less than 6.", "3. Write 3.", "4. Check: 22 = 22."],
        tools=[{"k": "numberline", "from": 20, "to": 28}], point="★★ Start with 3 less, take away 3 less.", tell="“Check both sides at the end.”",
        ell="Frame: “25 is 3 less than 28.”", tier2="Work out 28 − 6 = 22 first.", watch="Writing 9. Response: “25 − 9 is 16. Is that 22?”"),
    _gd(intro="In this problem we check what Amna says.", steps=["1. 35 is 3 more than 32.", "2. So add 3 less than 17.", "3. 17 − 3 = 14.", "4. Amna is wrong."],
        tools=[{"k": "barmodel", "mode": "partwhole", "whole": 49, "parts": [35, "?"]}], point="★★★ With addition, more on one part means less on the other.",
        tell="“More here means less there.”", ell="Frame: “Amna is wrong because ___.”", tier2="Work out 32 + 17 = 49 first.",
        watch="Agreeing with Amna. Response: “Check: 35 + 20 is 55. Is that 49?”", reveals="Knows the direction. Skip if overloaded."),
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


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): support card on every problem, pre-loaded tools, warm-up guides ----------
import re as _re  # noqa: E402


def _settools(p, tools):
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


NL = lambda a, b, **k: {"k": "numberline", "from": a, "to": b, **k}


def _bal(l1, l2, r1, r2=0, op="+"):
    """support for l1 op l2 = r1 op ?: build both sides with cubes and match the parts."""
    tot = l1 + l2 if op == "+" else l1 - l2
    miss = tot - r1 if op == "+" else r1 - tot
    sign = "add" if op == "+" else "take away"
    return dict(concrete=[f"Build {l1} {op} {l2} with rods and cubes on the left: {tot}.", f"Build {r1} on the right.",
                          f"{sign.capitalize()} cubes on the right until both sides show {tot}: {miss}."],
                visual=([f"Draw a bar for each side, both {tot} long.", f"Mark {r1} on the right bar.", f"The gap is the missing number: {miss}."] if op == "+" else
                        [f"Draw a number line. Mark {tot} and {r1}.", f"Jump back from {r1} to {tot}.", f"The jump is the missing number: {miss}."]),
                say=f"“Both sides must show {tot}. {r1} {op} {miss} is {tot}.”",
                tools=[{"k": "barmodel", "mode": "partwhole", "whole": max(tot, r1), "parts": [min(tot, r1), "?"]},
                       NL(min(tot, r1) - 2, max(tot, r1) + 2, marks=[tot, r1], jumps=[[r1, tot, f"{'+' if op == '+' else '−'}{miss}"]])])


_sup(L["prereq"][0], concrete=["Take 7 cubes.", "Put 3 on one side.", "Count the rest: 4."], visual=["Draw the part-whole model.", "Draw 3 dots in one part.", "Draw dots to make 7 in all: 4."],
     say="“3 and 4 make 7. The parts make the whole.”", tools=[{"k": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "counters", "n": 7}])
_sup(L["prereq"][1], concrete=["Put 14 counters on two ten frames.", "Take 4 from the second frame: 10 left.", "Take 3 more: 7."],
     visual=["Draw a number line 0 to 15.", "Jump back 4 from 14 to 10.", "Jump back 3 to 7."], say="“Take 4 to make 10, then 3 more.”",
     tools=[{"k": "tenframe", "count": 14}, NL(0, 15, jumps=[[14, 10, "−4"], [10, 7, "−3"]])])
_sup(L["prereq"][2], concrete=["Make a tower of 10 + 6 cubes.", "Make a tower of 12 + 4 cubes.", "Stand them side by side: the same height."],
     visual=["Draw two ten frames for each side.", "Count each side: 16 and 16."], say="“Same height, same value. That is what = means.”",
     tools=[{"k": "compare", "a": 16, "b": 16}, {"k": "tenframe", "count": 16, "count2": 16}])
_sup(L["ido"][0], concrete=["Left: 10 red and 6 yellow counters.", "Right: 12 blue counters.", "Add blue counters until both sides show 16: 4."],
     visual=["Draw both ten frames.", "Draw dots on the right until it matches the left.", "Count the new dots: 4."],
     say="“The right side already has 2 more than 10, so it needs 2 less than 6.”", tools=[{"k": "tenframe", "count": 16, "count2": 12}, {"k": "counters", "n": 16}])
_sup(L["ido"][1], concrete=["Take 7 cubes. Split them into 3 and 4.", "Put the 3 with 10: 13.", "The 4 is left: 13 + 4."],
     visual=["Draw a part-whole model: 7 is 3 and 4.", "Write 10 + 3 + 4 = 13 + 4."], say="“10 and 3 make 13. The other part of 7 is 4.”",
     tools=[{"k": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "bundles", "tens": 1, "ones": 7}])
_sup(L["wedo"][0], concrete=["Take 8 cubes. Split them into 4 and 4.", "Put 4 with 10: 14.", "4 is left over."],
     visual=["Draw a part-whole model: 8 is 4 and 4.", "Write 10 + 4 + 4 = 14 + 4."], say="“14 is 10 and 4. The other 4 is the missing number.”",
     tools=[{"k": "partwhole", "whole": 8, "parts": [4, "?"]}, {"k": "bundles", "tens": 1, "ones": 8}])
_sup(L["wedo"][1], concrete=["Build 20 + 6 with 2 rods and 6 cubes.", "Move 3 cubes next to the rods: 23.", "3 cubes are left."],
     visual=["Draw a part-whole model: 6 is 3 and 3.", "Write 20 + 3 + 3 = 23 + 3."], say="“23 is 20 and 3. 3 of the 6 is left.”",
     tools=[{"k": "partwhole", "whole": 6, "parts": [3, "?"]}, {"k": "bundles", "tens": 2, "ones": 6}])
_sup(L["wedo"][2], **_bal(34, 7, 30, 0, "−") | dict(concrete=["Build 34 with 3 rods and 4 cubes. Take away 7: 27 left.", "Build 30 with 3 rods.", "Take away cubes from 30 until 27 is left: 3."],
     say="“30 is 4 less than 34, so we take away 4 less than 7: 3.”"))
_settools(L["wedo"][2], [{"k": "partwhole", "whole": 7, "parts": [4, "?"]}, NL(25, 35, marks=[27, 30, 34], jumps=[[34, 27, "−7"], [30, 27, "−3"]])])
_sup(L["wedo"][3], **_bal(43, 5, 42))
_sup(L["youdo"][0], **_bal(10, 4, 12) | dict(concrete=["Left: 10 red and 4 yellow counters: 14.", "Right: 12 blue counters.", "Add blue until both show 14: 2."]))
_settools(L["youdo"][1], [NL(10, 18, marks=[12, 17], jumps=[[17, 12, "−5"]]), {"k": "tenframe", "count": 17}])
_sup(L["youdo"][1], concrete=["Put 17 counters on two ten frames.", "The other side is 10 + 2 = 12.", "Take away counters until 12 are left: 5."],
     visual=["Draw a number line 10 to 18.", "Jump back from 17 to 12.", "Count the jumps: 5."], say="“17 take away something must leave 12.”",
     tools=[{"k": "tenframe", "count": 17}, NL(10, 18, marks=[12, 17], jumps=[[17, 12, "−5"]])])
_sup(L["youdo"][2], **_bal(56, 9, 50, 0, "−") | dict(concrete=["Build 56 with 5 rods and 6 cubes. Take away 9: 47.", "Build 50 with 5 rods.", "Take away cubes from 50 until 47 is left: 3."],
     say="“50 is 6 less than 56, so we take away 6 less than 9: 3.”"))
_settools(L["youdo"][2], [{"k": "partwhole", "whole": 9, "parts": [6, "?"]}, NL(45, 57, marks=[47, 50, 56], jumps=[[56, 47, "−9"], [50, 47, "−3"]])])
_sup(L["youdo"][3], **_bal(32, 17, 35) | dict(say="“35 is 3 more than 32, so the other part is 3 less than 17: 14, not 20.”"))
_sup(L["youdo"][4], **_bal(28, 43, 41) | dict(concrete=["Build QR 28 and QR 43 with QR 10 and QR 1 notes: QR 71.", "Build QR 41.", "Add notes to QR 41 until it is QR 71: QR 30."],
     say="“Both pairs cost QR 71. QR 41 and QR 30 make QR 71.”"))
_settools(L["exit"][0], [{"k": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "bundles", "tens": 2, "ones": 9}])
_sup(L["exit"][0], **_bal(20, 9, 25) | dict(concrete=["Take 9 cubes. Split them into 5 and 4.", "Put 5 with 20: 25.", "4 is left."]))
_settools(L["exit"][1], [{"k": "partwhole", "whole": 9, "parts": [3, "?"]}, NL(40, 55, marks=[44, 50, 53], jumps=[[53, 44, "−9"], [50, 44, "−6"]])])
_sup(L["exit"][1], **_bal(53, 9, 50, 0, "−") | dict(concrete=["Build 53 with 5 rods and 3 cubes. Take away 9: 44.", "Build 50 with 5 rods.", "Take away cubes from 50 until 44 is left: 6."],
     say="“50 is 3 less than 53, so we take away 3 less than 9: 6.”"))

L["warm4_guides"] = [
    _gd(intro="In this box we add the double 6 + 6.", steps=["Show 6 and 6.", "Fill a ten frame: 6 + 4.", "2 more: 12."], point="Double 6: 6 + 4 makes 10, and 2 more is 12.",
        ell="Frame: “6 + 6 = ___.”", tier2="Use two ten frames.", watch="Writing 66 or 11. Response: “6 and 6 more. Fill the frame first.”",
        tools=[{"k": "tenframe", "count": 6, "count2": 6}],
        support=dict(concrete=["Put 6 counters on each ten frame.", "Move 4 to fill the first frame.", "10 and 2 is 12."], visual=["Draw 2 ten frames with 6 dots.", "Ring 10. Count 2 more."],
                     say="“Double 6 is 12.”", tools=[{"k": "tenframe", "count": 6, "count2": 6}, NL(0, 12, jumps=[[6, 10, "+4"], [10, 12, "+2"]])])),
    _gd(intro="In this box we find the smaller number.", steps=["Look at the tens.", "53 has 5 tens. 35 has 3 tens.", "3 tens is less: circle 35."], point="Compare the tens first: 3 tens is less than 5 tens.",
        ell="Frame: “___ is smaller than ___.”", tier2="Build both with rods.", watch="Circling 53 (sees the 3). Response: “Which has fewer tens?”",
        tools=[{"k": "compare", "a": 35, "b": 53}],
        support=dict(concrete=["Build 53: 5 rods, 3 cubes.", "Build 35: 3 rods, 5 cubes.", "Fewer rods: 35 is smaller."], visual=["Find 35 and 53 on a number line.", "35 is further left: smaller."],
                     say="“The tens tell us first.”", tools=[{"k": "bundles", "tens": 5, "ones": 3}, {"k": "bundles", "tens": 3, "ones": 5}, NL(30, 60, step=5, labels="all", marks=[35, 53])])),
    _gd(intro="In this box we take away tens.", steps=["70 is 7 tens.", "Take away 2 tens.", "5 tens is 50."], point="7 − 2 = 5, so 7 tens − 2 tens = 5 tens.",
        ell="Frame: “70 − 20 = ___.”", tier2="Use 7 rods.", watch="Writing 5 or 68. Response: “We take away tens. 5 tens is 50.”",
        tools=[{"k": "bundles", "tens": 7, "ones": 0}],
        support=dict(concrete=["Lay down 7 rods.", "Take away 2 rods.", "Count in 10s: 50."], visual=["Draw a number line 0 to 80 in 10s.", "Jump back 2 tens from 70: 50."],
                     say="“7 tens take away 2 tens is 5 tens.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, NL(0, 80, step=10, labels="all", jumps=[[70, 60, "−10"], [60, 50, "−10"]])])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10.", "Count on the ones to 16.", "Write 16."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “1 ten and 6 ones is 16.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10.”",
        tools=[{"k": "bundles", "tens": 1, "ones": 6}],
        support=dict(concrete=["Take 1 ten rod and 6 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 1 stick and 6 dots.", "Count 10, then the dots."],
                     say="“1 ten and 6 ones is 16.”", tools=[{"k": "bundles", "tens": 1, "ones": 6}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 6, "count2": 6}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[6, 10, "+4"], [10, 12, "+2"]]}, {"k": "partwhole", "whole": "?", "parts": [6, 6], "answer": 12}],
        [{"k": "compare", "a": 35, "b": 53}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "marks": [35, 53]}],
        [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"]]}, {"k": "base10", "a": 70, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 50}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 16}],
    ],
    "prereq": [
        [{"k": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "tenframe", "count": 3, "count2": 4}, {"k": "partmat", "whole": 7, "parts": [3, 4], "start": "whole", "hide": "part"}],
        [{"k": "partwhole", "whole": 14, "parts": [7, "?"], "answer": 7}, {"k": "tenframe", "count": 14}, {"k": "partmat", "whole": 14, "parts": [7, 7], "start": "whole"}],
        [{"k": "partwhole", "whole": "?", "parts": [10, 6], "answer": 16}, {"k": "tenframe", "count": 16, "count2": 16}, {"k": "partmat", "whole": 16, "parts": [10, 6], "start": "parts"}],
    ],
    "ido": [
        [{"k": "partwhole", "whole": 28, "parts": [16, 12]}, {"k": "tenframe", "count": 16, "count2": 12}, {"k": "partmat", "whole": 28, "parts": [16, 12], "start": "parts"}],
        [{"k": "partwhole", "whole": 7, "parts": [3, "?"]}, {"k": "tenframe", "count": 3, "count2": 4}, {"k": "partmat", "whole": 7, "parts": [3, 4], "start": "whole", "hide": "part"}],
    ],
    "wedo": [
        [{"k": "partwhole", "whole": 8, "parts": [4, "?"]}, {"k": "tenframe", "count": 4, "count2": 4}, {"k": "partmat", "whole": 8, "parts": [4, 4], "start": "whole", "hide": "part"}],
        [{"k": "partwhole", "whole": 6, "parts": [3, "?"]}, {"k": "tenframe", "count": 3, "count2": 3}, {"k": "partmat", "whole": 6, "parts": [3, 3], "start": "whole", "hide": "part"}],
        [{"k": "partwhole", "whole": 7, "parts": [4, "?"]}, {"k": "tenframe", "count": 4, "count2": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 30, "parts": [27, "?"]}],
        [{"k": "partwhole", "whole": 48, "parts": [42, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [42, "?"]}, {"k": "numberline", "from": 40, "to": 50, "marks": [42, 43], "jumps": [[43, 48, "+5"], [42, 48, "+6"]]}],
    ],
    "youdo": [
        [{"k": "partwhole", "whole": 26, "parts": [14, 12]}, {"k": "tenframe", "count": 14, "count2": 12}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [12, "?"]}],
        [{"k": "tenframe", "count": 17}, {"k": "numberline", "from": 10, "to": 18, "marks": [12, 17], "jumps": [[17, 12, "−5"]]}, {"k": "counters", "n": 17, "rows": 5}],
        [{"k": "partwhole", "whole": 9, "parts": [6, "?"]}, {"k": "tenframe", "count": 6, "count2": 3}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [47, "?"]}],
        [{"k": "partwhole", "whole": 49, "parts": [35, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 49, "parts": [35, "?"]}, {"k": "numberline", "from": 33, "to": 51, "marks": [49, 35], "jumps": [[35, 49, "+14"]]}],
        [{"k": "partwhole", "whole": 71, "parts": [41, "?"]}, {"k": "barmodel", "mode": "partwhole", "whole": 71, "parts": [41, "?"]}, {"k": "numberline", "from": 39, "to": 73, "marks": [71, 41], "jumps": [[41, 71, "+30"]]}],
    ],
    "exit": [
        [{"k": "partwhole", "whole": 9, "parts": [5, "?"]}, {"k": "tenframe", "count": 5, "count2": 4}, {"k": "barmodel", "mode": "partwhole", "whole": 29, "parts": [25, "?"]}],
        [{"k": "partwhole", "whole": 9, "parts": [3, "?"]}, {"k": "tenframe", "count": 3, "count2": 6}, {"k": "barmodel", "mode": "partwhole", "whole": 50, "parts": [44, "?"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 6, "count2": 6}, {"k": "tenframe", "count": 6, "count2": 6, "frames": 2}),
        ({"k": "base10", "a": 35, "b": 53, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 60, "step": 5, "labels": "all", "marks": [35, 53]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[70, 60, "−10"], [60, 50, "−10"]]}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 6}),
    ],
    "prereq": [
        ({"k": "cube", "towers": [3, 4]}, {"k": "partwhole", "whole": 7, "parts": [3, "?"]}),
        ({"k": "tenframe", "count": 14}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 7, "−3"]]}),
        ({"k": "cube", "towers": [16, 16]}, {"k": "tenframe", "count": 16, "count2": 16}),
    ],
    "ido": [
        ({"k": "counters", "n": 16}, {"k": "tenframe", "count": 16, "count2": 12}),
        ({"k": "cube", "towers": [3, 4]}, {"k": "partwhole", "whole": 7, "parts": [3, "?"]}),
    ],
    "wedo": [
        ({"k": "cube", "towers": [4, 4]}, {"k": "partwhole", "whole": 8, "parts": [4, "?"]}),
        ({"k": "base10", "a": 26, "op": "show", "cols": ["T", "O"]}, {"k": "partwhole", "whole": 6, "parts": [3, "?"]}),
        ({"k": "base10", "a": 34, "b": 7, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 25, "to": 32, "marks": [27, 30], "jumps": [[30, 27, "−3"]]}),
        ({"k": "base10", "a": 43, "b": 5, "op": "+", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 48, "parts": [42, "?"]}),
    ],
    "youdo": [
        ({"k": "tenframe", "count": 14, "count2": 12}, {"k": "barmodel", "mode": "partwhole", "whole": 14, "parts": [12, "?"]}),
        ({"k": "tenframe", "count": 17}, {"k": "numberline", "from": 10, "to": 18, "marks": [12, 17], "jumps": [[17, 12, "−5"]]}),
        ({"k": "base10", "a": 56, "b": 9, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 45, "to": 52, "marks": [47, 50], "jumps": [[50, 47, "−3"]]}),
        ({"k": "base10", "a": 35, "b": 14, "op": "+", "cols": ["T", "O"]}, {"k": "barmodel", "mode": "partwhole", "whole": 49, "parts": [35, "?"]}),
        ({"k": "barmodel", "mode": "partwhole", "whole": 71, "parts": [41, "?"]}, {"k": "numberline", "from": 39, "to": 73, "marks": [71, 41], "jumps": [[41, 71, "+30"]]}),
    ],
    "exit": [
        ({"k": "cube", "towers": [5, 4]}, {"k": "barmodel", "mode": "partwhole", "whole": 29, "parts": [25, "?"]}),
        ({"k": "base10", "a": 53, "b": 9, "op": "-", "cols": ["T", "O"]}, {"k": "numberline", "from": 42, "to": 52, "marks": [44, 50], "jumps": [[50, 44, "−6"]]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 + 6 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'tenframe', 'count': 6, 'count2': 6}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[53, 35], answer=35, correct_when='Points to or taps 35: 35', tool={'k': 'compare', 'a': 35, 'b': 53}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 70 − 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 7, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 7, 'parts': [3, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 7 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'partwhole', 'whole': 14, 'parts': [7, '?'], 'answer': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: are the two sides equal?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes (16 = 16)', tool={'k': 'partwhole', 'whole': '?', 'parts': [10, 6], 'answer': 16}),
    ],
    "ido": [
        dict(mode='build', prompt='Make both sides the same, using counters on the part-whole model.', correct_when='Builds it: 4', tool={'k': 'partwhole', 'whole': 28, 'parts': [16, 12]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 7, 'parts': [3, '?']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 (8 = 4 + 4)', tool={'k': 'partwhole', 'whole': 8, 'parts': [4, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 6, 'parts': [3, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 7, 'parts': [4, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': 48, 'parts': [42, '?']}),
    ],
    "youdo": [
        dict(mode='build', prompt='Make both sides the same, using counters on the part-whole model.', correct_when='Builds it: 2', tool={'k': 'partwhole', 'whole': 26, 'parts': [14, 12]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 17}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'partwhole', 'whole': 9, 'parts': [6, '?']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 14 (35 is 3 more than 32, so add 3 less than 17)', tool={'k': 'partwhole', 'whole': 49, 'parts': [35, '?']}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['QR 20', 'QR 30', 'QR 40'], answer='QR 30', correct_when='Points to or taps QR 30: 30 riyals', tool={'k': 'partwhole', 'whole': 71, 'parts': [41, '?']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'partwhole', 'whole': 9, 'parts': [5, '?']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'partwhole', 'whole': 9, 'parts': [3, '?']}),
    ],
})
