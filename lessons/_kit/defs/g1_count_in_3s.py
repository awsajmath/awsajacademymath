"""G1 · Count in 3s.
Sources: WRM Y2 Autumn Block 1 Step 16 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: cube towers that grow by 3, plates of 3 counters, a jump
line with the +3 jumps drawn, big number tracks with empty boxes and a hundred square with the 3s colored."""
from lessons import SBOX, lines, choices, _gd
from defs._w07_g1 import nl, eq, eqs, trk, groups, hsq, cube_towers, shape_mix
from defs._g2_mult import jumps

T = dict(cell=58, h=54, fs=24)
SHAPES = ["circle", "triangle", "circle", "square", "triangle", "circle", "square", "triangle", "circle"]
YN = '<span class="pick">Yes</span> <span class="pick">No</span>'

L = dict(
    id="G1_Count_in_3s", warm_h=30, check_h=46,
    tools=["hundred", "numberline", "cube", "counters"],
    grade="Grade 1",
    title="Count in 3s",
    ican="I can count on and count back in 3s.",
    ccss="1.NBT.A.1",
    wrm="WRM Year 2 · Autumn Block 1 · Step 16",
    warm_domains=["Add", "Time", "Data", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">4 + 6 = {SBOX}</p>', a="10", slide="4 + 6 = ___"),
             high=dict(q=f'<p class="big">9 + 8 = {SBOX}</p>', a="17", slide="9 + 8 = ___")),
        dict(low=dict(q=f'Which month comes <b>after</b> June?{choices(["May", "July"])}', a="July", slide="Which month comes after June: May or July?"),
             high=dict(q=f'Which month comes <b>before</b> January?{choices(["December", "February"])}', a="December", slide="Which month comes before January: December or February?")),
        dict(low=dict(q=f'How many <b>triangles</b>?<div class="vis">{shape_mix(SHAPES)}</div> {SBOX}', a="3", slide="How many triangles?"),
             high=dict(q=f'How many shapes are <b>not</b> circles?<div class="vis">{shape_mix(SHAPES)}</div> {SBOX}', a="5", slide="How many shapes are not circles?")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["a pencil", "a bus"])}', a="a bus", slide="Which is longer: a pencil or a bus?"),
             high=dict(q=f'Which is <b>shortest</b>?{choices(["a door", "a book", "a desk"])}', a="a book", slide="Which is shortest: a door, a book or a desk?")),
    ],
    prereq=[
        dict(q='Count in 2s.' + eq("2, 4, 6, {S}"), a="8", slide="2, 4, 6, ___"),
        dict(q='<p class="big">6 + 3 =</p>', a="9", slide="6 + 3 = ___", calc=True),
        dict(q=f'How many on each plate?<div class="vis">{groups(4, 3)}</div>{choices([2, 3, 4])}', a="3",
             slide="4 plates. How many counters on each plate?"),
    ],
    intro=dict(
        vocab=[("count in 3s", "add 3 each time"), ("pattern", "the same jump again and again"), ("count back", "take away 3 each time")],
        svg=jumps(3, 5),
        rule="Count in 3s: add 3 each time. Count back in 3s: take away 3 each time.",
        stem="I count in 3s: ___, ___, ___. I add 3 each time.",
    ),
    ido=[
        dict(prompt="Count the cubes in 3s. Keep counting.", svg=cube_towers(3, 5, s=14, nums=False).replace('<svg ', '<svg style="min-height:42mm" ', 1), work=f'<div class="vis">{trk([3, 6, 9, 12, 15, None, None], **T)}</div>',
             a="18, 21",
             notes="THINK ALOUD: 'Each tower has 3 more cubes.' Clap on each number: '3, 6, 9, 12, 15.' SAY: 'Add 3 each time: 18, 21.' Students echo."),
        dict(prompt="Count in 3s on the number line.", svg=jumps(3, 5, blanks=(3, 4, 5)), a="9, 12, 15",
             notes="SAY: 'Each jump is +3.' Trace the jumps: '0, 3, 6.' THINK ALOUD: 'Next jump: 6 add 3 is 9.' Fill 9, 12, 15 aloud."),
        dict(prompt="Count in 3s.", work=eq("30, 33, 36, {S}, {S}, {S}"), a="39, 42, 45",
             notes="SAY: 'We can count in 3s from any number in the pattern.' Count on 3 fingers: '36: 37, 38, 39.' Then 42, 45."),
    ],
    wedo=[
        dict(prompt="Count in 3s.", work=f'<div class="vis">{trk([3, 6, None, None, None, None, None, None, 27], cell=54, h=52, fs=23)}</div>', a="9, 12, 15, 18, 21, 24",
             notes="Choral count with claps. Partners check the last box is 27. ASK: 'How do you know 24 comes before 27?'"),
        dict(prompt="Count back in 3s.", work=f'<div class="vis">{trk([39, 36, None, None, None, None, None, None, 15], cell=54, h=52, fs=23)}</div>', a="33, 30, 27, 24, 21, 18",
             notes="SAY: 'Back means take away 3.' Partners take turns. Watch for 34: 'Take away 3 from 36, not 2.'"),
        dict(prompt="Dalal colors the numbers in the 3s count. Dalal misses one number. Which number does Dalal miss?", svg=hsq(30, shade=[3, 6, 9, 12, 15, 21, 24, 27, 30]),
             work=eq("Dalal misses {S}."), a="18",
             notes="Count in 3s together and point to each colored number. ASK: 'After 15, what comes next?' (18). 'Is it colored?'"),
        dict(prompt="Rami counts in 3s. Which number is wrong?", work=f'{choices([22, 25, 28, 30, 34, 37])}' + eq("It should be {S}."), a="30 is wrong. It should be 31.",
             notes="Partners count on from 22 in 3s. ASK: 'What is 28 add 3?' (31). 'Check: 31 add 3 is 34.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the counters in 3s.", svg=groups(5, 3), work=f'<div class="vis">{trk([3, None, None, None, None], **T)}</div>', a="6, 9, 12, 15"),
        dict(stars=1, prompt="Count in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([0, 3, None, None, 12, None, None, 21], **T)}</div>', a="6, 9, 15, 18"),
        dict(stars=1, wide=True, prompt="Circle the numbers you say when you count in 3s from 0.", svg=nl(0, 16, 16, labels="all", draw=True, W=660, fs=21), a="3, 6, 9, 12, 15 (0 is right too)"),
        dict(stars=2, prompt="Count back in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([60, 57, None, None, None, 45], **T)}</div>', a="54, 51, 48"),
        dict(stars=2, prompt="Count in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([18, 21, None, None, None, None], **T)}</div>', a="24, 27, 30, 33"),
        dict(stars=2, prompt="Count in 3s from 0. Do you say these numbers?", work=f'<p class="frame">9: {YN}</p><p class="frame">11: {YN}</p>', a="9: Yes · 11: No"),
        dict(stars=3, prompt="Khalid has 12 stickers. Each day Khalid gets 3 more stickers. Khalid gets stickers for 4 days. How many stickers does Khalid have now?",
             work=eq("12, {S}, {S}, {S}, {S}") + eq("Khalid has {S} stickers."), a="15, 18, 21, 24. Khalid has 24 stickers."),
        dict(stars=3, prompt="Count in 2s from 2 to 20. Count in 3s from 3 to 18. Which numbers are in both counts?", work=eq("{S}, {S}, {S}") + lines(1), a="6, 12, 18"),
    ],
    exit=[
        dict(wide=True, prompt="Count in 3s. Fill in the missing numbers.", work=eq("63, 66, 69, {S}, {S}, 78"), a="72, 75"),
        dict(wide=True, prompt="Count back in 3s from 90.", work=eq("90, {S}, {S}, {S}"), a="87, 84, 81"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 16), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 16 · Count in 3s"
L["guide_url"] = "https://drive.google.com/file/d/1AiJnchl3_ljwNXObyD-KviQguA8cvd2c/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 3s means adding 3 each time; counting back in 3s means taking away 3: “I count in 3s: 3, 6, 9, 12.”</p>
<div class="dnm"><b>Do not miss:</b> the 3s have no simple ones pattern like the 5s and 10s, so students must add 3 each time. Count on 3 fingers to check.</div>
<h4>Key model</h4><p>Plates of 3 and cube towers first, then a jump line, a number track and a hundred square.</p>
<h4>Avoid</h4><p>Chanting with no check. Adding 2 or 4 by mistake and not noticing.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract (fluency), place value, shapes, add 10s.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 2s: 8.</li><li>6 + 3 = 9.</li><li>Equal groups: 4 plates of 3.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot add 3 to a number, practice counting on 3 with fingers first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count in 3s</b> = add 3 each time</li><li><b>pattern</b> = the same jump again and again</li><li><b>count back</b> = take away each time</li></ul>
<h4>Teacher words</h4><ul><li>“What do we add each time?”</li><li>“Check it: count on 3 with your fingers.”</li><li>“Is this number in the 3s pattern?”</li></ul>
<h4>Routine</h4><p>Touch the groups, say the count, check with 3 fingers, then fill the track. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cube towers: 3 more each time.</li><li>Jumps of +3 on a line.</li><li>Count in 3s from 30.</li></ol>
<h4>Watch for</h4><ul><li><b>Adds 2 by habit:</b> “Count on 3 fingers.”</li><li><b>Counts every cube in 1s:</b> “Say only the totals.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners take turns: A says one number, B checks with 3 fingers and says the next.</p>
<h4>Watch for</h4><ul><li><b>Says 34 counting back from 36:</b> “Take away 3, not 2.”</li><li><b>Agrees that 30 fits:</b> “What is 28 add 3?”</li></ul>
<p>We Do 1 is partly worked: the towers are counted to 15. Students count the last tower and write 18.</p>
<h4>If stuck</h4><p>Jump on a hundred square, 3 squares each time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a hundred square, counters and plates on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count forward in 3s from 0. Leave counting back and from other numbers (★★) and the reasoning (★★★) until the forward count is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>72, 75. Shows: counts in 3s from a larger number.</li><li>87, 84, 81. Shows: counts back in 3s.</li></ul>
<h4>Show call</h4><p>Show “0, 3, 6, 10, 12”. “Which number is wrong? What should it be?” (10 should be 9.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I count in 3s.” “I add 3 each time.”</p><h4>Support</h4><p>A hundred square, plates of 3 counters and cubes on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point before they write.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count in 3s, pattern, count back.",
                       point="Each plate holds 3, so each new plate adds 3 to the total: counting in 3s is adding 3 each time. Counting back takes 3 away.",
                       ell="Pre-teach 3 words only: count in 3s, pattern, count back. Clap 3 times between numbers.",
                       student="“I count in 3s: 3, 6, 9.” Rehearse: choral, partner, on your own.",
                       tier2="Use real plates of 3 counters before the track.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 2s.", say="“Add 2 each time.”", ell="Clap on each number.",
        tier2="Jump on a hundred square.", watch="Writing 7. Response: “Add 2, not 1.”",
        stuck="Gate: if students cannot count in 2s, practice with pairs of cubes first."),
    _gd(point="Add 3 to a number.", say="“Start at 6, count on 3.”", ell="Count on with 3 fingers.",
        tier2="Use a number line.", watch="Writing 8. Response: “Count on 3: 7, 8, 9.”"),
    _gd(point="Equal groups of 3.", say="“Count the plates. Count the counters on one plate.”", ell="Frame: “___ plates of ___.”",
        tier2="Touch each plate.", watch="Writing 12. Response: “Count one plate only.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(point="Count in 3s with cube towers.", say="“Each tower has 3 more.”", student="“3, 6, 9, 12, 15, 18, 21.”",
        ell="Clap on each number.", tier2="Build the towers with real cubes.",
        watch="Writing 17. Response: “Count on 3 fingers from 15.”"),
    _gd(point="Count in 3s on a jump line.", say="“Each jump is +3.”", student="“6 add 3 is 9.”",
        ell="Frame: “___ add 3 is ___.”", tier2="Trace each jump with a finger.",
        watch="Writing 8. Response: “Count on 3 fingers from 6.”"),
    _gd(point="Count in 3s from a larger number.", say="“36: 37, 38, 39.”", student="“39, 42, 45.”",
        ell="Count on with 3 fingers.", tier2="Use a hundred square.",
        watch="Writing 38. Response: “Add 3, not 2.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count in 3s to 27.", say="“What do we add each time?”", student="“9, 12, 15, 18, 21, 24.”",
        ell="Clap 3 times between numbers.", tier2="Jump on a hundred square.",
        watch="Writing 14. Response: “12 add 3. Count on 3 fingers.”"),
    _gd(point="Count back in 3s.", say="“Take away 3 each time.”", student="“33, 30, 27, 24, 21, 18.”",
        ell="Point down for “back”.", tier2="Jump back on a hundred square.",
        watch="Writing 34. Response: “Take away 3, not 2.”"),
    _gd(point="Find a missing 3 on a hundred square.", say="“Count in 3s and touch each one.”", student="“Dalal misses 18.”",
        ell="Frame: “Dalal misses ___.”", tier2="Count aloud with a finger on each square.",
        watch="Saying 16 or 17. Response: “15 add 3 is?”"),
    _gd(point="Spot the error in a count.", say="“Check each jump: add 3.”", student="“30 is wrong. It should be 31.”",
        ell="Frame: “___ is wrong. It should be ___.”", tier2="Check each pair with 3 fingers.",
        watch="Saying 34 is wrong. Response: “Start from 22 and check each jump.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count plates of 3.", steps="1. Each plate has 3. 2. Touch each plate. 3. Say 3, 6, 9. 4. Keep going to 15.",
        tell="“Add 3 each time.”", ell="Frame: “I count in 3s.”", tier2="Use real counters on plates.",
        watch="Counting every counter in 1s. Response: “Say only the plate totals.”"),
    _gd(point="Fill gaps counting in 3s.", steps="1. Read 0, 3. 2. Add 3: 6, then 9. 3. 12 is given. 4. Add 3: 15, 18.",
        tell="“Check: the next given number must fit.”", ell="Say the count aloud.", tier2="Jump on a hundred square.",
        watch="Writing 5, 7. Response: “Add 3, not 2.”"),
    _gd(point="Find the 3s on a number line.", steps="1. Start at 0. 2. Jump 3: circle 3. 3. Jump 3 again: circle 6. 4. Keep going to 15.",
        tell="“Count 3 marks each jump.”", ell="Frame: “I circle ___.”", tier2="Draw the jumps first.",
        watch="Circling 2, 4, 6. Response: “Jump 3, not 2.”"),
    _gd(point="★★ Count back in 3s.", steps="1. Read 60, 57. 2. Take away 3: 54. 3. Then 51, 48. 4. Check: 48 take away 3 is 45.",
        tell="“Back means smaller.”", ell="Point down for “back”.", tier2="Jump back on a hundred square.",
        watch="Writing 55. Response: “Take away 3, not 2.”"),
    _gd(point="★★ Count in 3s past 30.", steps="1. Read 18, 21. 2. Add 3: 24. 3. Then 27, 30. 4. Then 33.",
        tell="“Count on 3 fingers each time.”", ell="Frame: “___ add 3 is ___.”", tier2="Use a hundred square.",
        watch="Writing 31 after 27. Response: “27 add 3 is?”"),
    _gd(point="★★ Is the number in the 3s count?", steps="1. Count in 3s: 3, 6, 9, 12. 2. 9 is said: Yes. 3. 11 is between 9 and 12. 4. Not said: No.",
        tell="“Say the count and listen for it.”", ell="Frame: “Yes, I say ___.”", tier2="Use the hundred square.",
        watch="Saying yes to 11. Response: “9, then 12. Is 11 there?”"),
    _gd(point="★★★ Count in 3s in a story.", steps="1. Start at 12. 2. Day 1: 15. 3. Day 2: 18, day 3: 21. 4. Day 4: 24.",
        tell="“Count one jump for each day.”", ell="Frame: “Khalid has ___ stickers.”", tier2="Draw 4 jumps on a line.",
        watch="Writing 16 (adds 4). Response: “3 more each day.”", reveals="Applies a count to a story. Skip if overloaded."),
    _gd(point="★★★ Numbers in both the 2s and the 3s.", steps="1. Count in 2s to 20. 2. Count in 3s to 18. 3. Find the same numbers. 4. 6, 12, 18.",
        tell="“Circle the 2s, then the 3s. Which have both?”", ell="Frame: “I say ___ in both.”", tier2="Color 2s and 3s on a hundred square.",
        watch="Writing 3 or 4. Response: “Is 3 in the 2s count?”", reveals="Compares two counts. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count in 3s from a larger number.", reveals="72, 75.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 71, 73. Note it; do not correct during the exit ticket."),
    _gd(point="Count back in 3s.", reveals="87, 84, 81.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 80, 70. Note it for the warm-up tomorrow."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb02): spaced warm-up, student lines, tools, the WHY in the notes ----------
import svg as _svg
from defs._yb02 import upall, W, calc as _calc, eq as _eq, picks as _picks
L["student_intro"] = "In this lesson we will count on in 3s and count back in 3s."
L["warm4"] = [
    W(_calc("9 − 4"), "5", "9 − 4 = ___", "Subtract", "fluency", calc=True),
    W(f'Circle 2 tens and 7 ones.{_picks(72, 27, 207)}', "27", "Circle 2 tens and 7 ones: 72, 27, 207.", "Place value", "last month"),
    W(f'Circle the shape with 3 sides.<div class="vis">{_svg.shapes_row()}</div>', "the triangle", "Circle the shape with 3 sides.", "Shapes", "last term"),
    W(_calc("30 + 40"), "70", "30 + 40 = ___", "Add", "last week", calc=True),
]
NT = lambda a, b, hide=(): {"k": "numbertrack", "from": a, "to": b, "hide": list(hide), "marker": a}
H3 = lambda end, hide=(): {"k": "hundred", "window": [1, end], "multiples": 3, "hide": list(hide)}
J3 = lambda a, n, back=False: {"k": "numberline", "from": min(a, a - 3 * n if back else a), "to": max(a, a + 3 * n if not back else a),
                               "jumps": [[a + (-3 if back else 3) * i, a + (-3 if back else 3) * (i + 1), "−3" if back else "+3"] for i in range(n)]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we count in 2s.", tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}]),
        dict(intro="In this problem we add 3 to 6.", tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}], steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."]),
        dict(intro="In this problem we count the counters on one plate.", tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], steps=["There are 4 plates.", "Count one plate: 3.", "Circle 3."]),
    ],
    "ido": [
        dict(intro="In this problem we count cube towers in 3s.", tools=[{"k": "counters", "n": 21, "rows": 3}, H3(30, (18, 21))],
             steps=["Each tower has 3 more cubes.", "Say only the tower totals: 3, 6, 9, 12, 15.", "Add 3: 18. Add 3: 21."],
             point="Each tower has 3 more cubes, so the count goes up by 3 each time."),
        dict(intro="In this problem we jump in 3s on a number line.", tools=[J3(0, 5)],
             steps=["Each jump is +3.", "0, 3, 6.", "6 add 3 is 9.", "Then 12, 15."], point="Equal jumps of 3 on the line: each landing number is 3 more."),
        dict(intro="In this problem we count in 3s from 30.", tools=[H3(50, (39, 42, 45))],
             steps=["Start at 36.", "Count on 3 fingers: 37, 38, 39.", "Then 42, 45."], point="We can count in 3s from any number in the pattern: add 3 each time."),
    ],
    "wedo": [
        dict(intro="In this problem we count in 3s to 27.", tools=[NT(3, 27, (9, 12, 15, 18, 21, 24))],
             steps=["Read 3, 6.", "Add 3 each time.", "Check: 24 add 3 is 27."], point="The last number, 27, checks the count: 24 + 3 = 27."),
        dict(intro="In this problem we count back in 3s from 39.", tools=[{"k": "numbertrack", "from": 15, "to": 39, "hide": [33, 30, 27, 24, 21, 18], "marker": 39}],
             steps=["Read 39, 36.", "Take away 3 each time.", "Check: 18 take away 3 is 15."], point="Counting back undoes counting on: take away 3 each time."),
        dict(intro="In this problem we find the number Dalal misses.", tools=[H3(30)],
             steps=["Count in 3s and touch each colored number.", "After 15 comes 18.", "18 is not colored."], point="Every count in 3s must land on each multiple: 18 is missing."),
        dict(intro="In this problem we find the wrong number in a count.", tools=[J3(22, 5)],
             steps=["Start at 22.", "Add 3: 25, 28.", "28 add 3 is 31, not 30."], point="Check each jump: every step must be +3."),
    ],
    "youdo": [
        dict(intro="In this problem we count plates of 3.", tools=[{"k": "equalgroups", "groups": 5, "each": 3, "total": 15}],
             point="Each plate adds 3 more, so we count in 3s."),
        dict(intro="In this problem we fill gaps counting in 3s.", tools=[NT(0, 21, (6, 9, 15, 18))]),
        dict(intro="In this problem we circle the 3s on a number line.", tools=[J3(0, 5)]),
        dict(intro="In this problem we count back in 3s from 60.", tools=[{"k": "numbertrack", "from": 45, "to": 60, "hide": [54, 51, 48], "marker": 60}]),
        dict(intro="In this problem we count in 3s past 30.", tools=[NT(18, 33, (24, 27, 30, 33))]),
        dict(intro="In this problem we check if we say a number.", tools=[H3(30)]),
        dict(intro="In this problem we count stickers in 3s.", tools=[J3(12, 4)]),
        dict(intro="In this problem we find numbers in both counts.", tools=[{"k": "hundred", "window": [1, 20], "multiples": 2, "shade": [3, 6, 9, 12, 15, 18]}]),
    ],
    "exit": [
        dict(intro="In this problem we count in 3s past 69.", steps=["Read 63, 66, 69.", "Add 3: 72, 75.", "Check: 75 add 3 is 78."]),
        dict(intro="In this problem we count back in 3s from 90.", steps=["Start at 90.", "Take away 3: 87, 84, 81."]),
    ],
})

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """notes here are html strings: add the support card at the end (and the tools on top where a note has none)."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            g = p["guide"]
            if 'class="gtools"' not in g: g = _gd(tools=s["tools"]) + g
            p["guide"] = g + _gd(support=s)


PL = lambda g, e=3: {"k": "equalgroups", "groups": g, "each": e, "total": g * e}
add_support(L, {
    "prereq": [
        S(["Make 4 pairs of cubes.", "Touch each pair: 2, 4, 6, 8."], ["Draw jumps of 2 on a number line.", "Write 2, 4, 6, 8."], "“Add 2 each time. After 6 comes 8.”",
          [{"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}]),
        S(["Put 6 counters in a ten frame.", "Add 3 more.", "Count: 9."], ["Draw 6 dots and 3 dots.", "Count on from 6: 7, 8, 9."], "“6 and 3 more is 9.”",
          [{"k": "tenframe", "count": 6}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}]),
        S(["Put 3 counters on each of 4 plates.", "Count one plate: 3."], ["Draw 4 circles with 3 dots in each.", "Ring one plate."], "“Each plate has 3.”", [PL(4)]),
    ],
    "ido": [
        S(["Build towers of 3, 6, 9, 12, 15 cubes.", "Add 3 cubes to make each new tower.", "Build 2 more: 18, 21."], ["Draw the towers as bars.", "Write the totals under them."],
          "“Each tower is 3 more. 15, 18, 21.”", [{"k": "counters", "n": 21, "rows": 3}]),
        S(["Put a counter on 0 on a number track.", "Jump 3 squares each time.", "Say where it lands."], ["Draw a number line 0 to 15.", "Draw jumps of 3."],
          "“Each jump is 3. 6 add 3 is 9.”", [J3(0, 5)]),
        S(["Put a counter on 36 on a 100 square.", "Jump 3 squares: 39, 42, 45."], ["Draw jumps of 3 from 30 to 45.", "Write the landing numbers."],
          "“36 and 3 more is 39. Add 3 again: 42.”", [J3(30, 5)]),
    ],
    "wedo": [
        S(["Put 3 counters on each plate.", "Add a plate each time and count to 27."], ["Draw jumps of 3 from 3 to 27.", "Write each landing number."],
          "“3, 6, 9 ... 27. Add 3 each time.”", [J3(3, 8), PL(9)]),
        S(["Make 13 plates of 3 (39).", "Take away 1 plate each time.", "Say how many are left."], ["Draw jumps of 3 back from 39 to 15."],
          "“Take away 3 each time: 36, 33, 30.”", [J3(39, 8, back=True)]),
        S(["Put counters on the 3s on a 100 square.", "Count in 3s and touch each counter.", "Which 3s number has no color?"], ["Color the 3s from 3 to 30.", "Find the gap after 15."],
          "“15 and 3 more is 18. 18 is missing.”", [H3(30)]),
        S(["Put counters on 22, 25, 28 on a 100 square.", "Jump 3 from 28.", "It lands on 31, not 30."], ["Draw jumps of 3 from 22.", "Write 25, 28, 31, 34, 37."],
          "“28 add 3 is 31. 30 is wrong.”", [J3(22, 5)]),
    ],
    "youdo": [
        S(["Put 3 counters on each of 5 plates.", "Touch each plate: 3, 6, 9, 12, 15."], ["Draw 5 plates of 3 dots.", "Write the count under each."], "“Each plate adds 3. 15.”", [PL(5)]),
        S(["Jump a counter in 3s on a number track from 0 to 21."], ["Draw jumps of 3 from 0 to 21.", "Write 6, 9, 15, 18."], "“3 more than 3 is 6. 3 more than 12 is 15.”", [J3(0, 7)]),
        S(["Put a counter on 0 on a number track.", "Jump 3 each time to 15.", "Put a cube on each landing number."], ["Draw jumps of 3 on the line.", "Circle the landing numbers."],
          "“3, 6, 9, 12, 15. Each jump is 3.”", [J3(0, 5)]),
        S(["Make 20 plates of 3 (60).", "Take away 1 plate each time."], ["Draw jumps of 3 back from 60 to 45."], "“60 take away 3 is 57. Then 54, 51, 48.”", [J3(60, 5, back=True)]),
        S(["Put a counter on 18 on a 100 square.", "Jump 3 squares each time."], ["Draw jumps of 3 from 18 to 33."], "“21, then 24, 27, 30, 33.”", [J3(18, 5)]),
        S(["Jump in 3s on a 100 square from 0.", "Does the counter land on 9? On 11?"], ["Color the 3s to 15.", "Is 11 colored?"], "“9 is in the 3s. 11 is between 9 and 12.”", [H3(30)]),
        S(["Put 12 counters for Khalid's stickers.", "Add 3 counters for each day, 4 times.", "Count: 24."], ["Draw a number line from 12.", "Draw 4 jumps of 3."],
          "“12, then 15, 18, 21, 24. One jump for each day.”", [J3(12, 4)]),
        S(["On a 100 square, put red counters on the 2s to 20.", "Put yellow counters on the 3s to 18.", "Find squares with both colors."], ["Color the 2s and ring the 3s.", "List the numbers with both: 6, 12, 18."],
          "“6, 12 and 18 are in both counts.”", [{"k": "hundred", "window": [1, 20], "multiples": 2, "shade": [3, 6, 9, 12, 15, 18]}]),
    ],
    "exit": [
        S(["Jump in 3s on a 100 square from 63."], ["Draw jumps of 3 from 63 to 78."], "“69 add 3 is 72. Then 75, 78.”", [J3(63, 5)]),
        S(["Jump back in 3s on a 100 square from 90."], ["Draw jumps of 3 back from 90."], "“90 take away 3 is 87. Then 84, 81.”", [J3(90, 3, back=True)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take 4 from 9.", steps=["Show 9 counters.", "Take away 4.", "Count what is left: 5."],
        point="9 is 5 and 4, so taking away the 4 leaves 5.", ell="Frame: “9 − 4 = 5.”", tier2="Give a ten frame and counters.",
        watch="Writing 13. Response: “Take away makes it smaller.”", tools=[{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 5, "−4"]]}],
        support=S(["Put 9 counters in a ten frame.", "Take 4 out.", "Count the rest: 5."], ["Draw 9 dots.", "Cross out 4."], "“9 take away 4 leaves 5.”", [{"k": "tenframe", "count": 9}])),
    _gd(intro="In this box we find 2 tens and 7 ones.", steps=["2 tens is 20.", "7 ones is 7.", "Circle 27."],
        point="The tens digit says how many tens, so 2 tens and 7 ones is 27, not 72.", ell="Frame: “2 tens and 7 ones is 27.”", tier2="Build it with rods and cubes.",
        watch="Circling 72. Response: “Which digit tells the tens?”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 27}],
        support=S(["Put 2 ten rods and 7 cubes on the table.", "Count: 10, 20, 21 ... 27."], ["Draw 2 sticks and 7 dots.", "Write 2 in the tens, 7 in the ones."],
                  "“2 tens, 7 ones: 27.”", [{"k": "bundles", "tens": 2, "ones": 7}])),
    _gd(intro="In this box we find the shape with 3 sides.", steps=["Count the sides of each shape.", "Find 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides; we count each side once.", ell="Frame: “A triangle has 3 sides.”", tier2="Give paper shapes to touch.",
        watch="Circling a shape with more sides. Response: “Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square", "rectangle"], "show": ["sides"]}],
        support=S(["Make a triangle with 3 straws.", "Count the straws: 3."], ["Number the sides of each shape."], "“1, 2, 3 sides: a triangle.”",
                  [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
    _gd(intro="In this box we add tens: 30 + 40.", steps=["Show 3 tens.", "Add 4 tens.", "7 tens is 70."],
        point="3 tens and 4 tens make 7 tens, like 3 + 4 = 7, so 30 + 40 = 70.", ell="Frame: “3 tens and 4 tens make 7 tens.”", tier2="Give 7 ten rods.",
        watch="Writing 7 or 34. Response: “How many tens? 7 tens is 70.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[30, 70, "+40"]]}],
        support=S(["Put out 3 ten rods.", "Add 4 ten rods.", "Count in tens: 10, 20 ... 70."], ["Draw 3 sticks and 4 sticks.", "Count in tens."],
                  "“3 tens and 4 tens make 7 tens: 70.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 9}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[9, 5, "−4"]]}, {"k": "partwhole", "whole": 9, "parts": [4, "?"], "answer": 5}],
        [{"k": "pvchart", "cols": ["T", "O"], "digits": 27}, {"k": "bundles", "tens": 2, "ones": 7}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square", "rectangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 0], [4, 0], [4, 2], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "jumps": [[30, 70, "+40"]]}, {"k": "base10", "a": 30, "b": 40, "op": "+", "cols": ["T", "O"], "answer": 70}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0}, {"k": "numbertrack", "from": 0, "to": 10}],
        [{"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}, {"k": "counters", "n": 6, "rows": 5}, {"k": "tenframe", "count": 6}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "counters", "n": 12, "rows": 5}, {"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "ends", "marks": [18, 21]}, {"k": "hundred", "window": [1, 30], "multiples": 3, "hide": [18, 21]}, {"k": "countingstick", "step": 3, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}, {"k": "numbertrack", "from": 0, "to": 15}],
        [{"k": "numberline", "from": 30, "to": 45, "jumps": [[30, 33, "+3"], [33, 36, "+3"], [36, 39, "+3"], [39, 42, "+3"], [42, 45, "+3"]]}, {"k": "hundred", "window": [1, 50], "multiples": 3, "hide": [39, 42, 45]}, {"k": "countingstick", "step": 3, "from": 0}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 3, "to": 27, "jumps": [[3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"]]}, {"k": "equalgroups", "groups": 9, "each": 3, "total": 27}, {"k": "counters", "n": 27, "rows": 5}],
        [{"k": "numberline", "from": 15, "to": 39, "jumps": [[39, 36, "−3"], [36, 33, "−3"], [33, 30, "−3"], [30, 27, "−3"], [27, 24, "−3"], [24, 21, "−3"], [21, 18, "−3"], [18, 15, "−3"]]}, {"k": "numbertrack", "from": 15, "to": 39, "hide": [33, 30, 27, 24, 21, 18], "marker": 39}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "ends"}, {"k": "hundred", "window": [1, 30], "multiples": 3, "hide": []}, {"k": "countingstick", "step": 3, "from": 0}],
        [{"k": "numberline", "from": 22, "to": 37, "jumps": [[22, 25, "+3"], [25, 28, "+3"], [28, 31, "+3"], [31, 34, "+3"], [34, 37, "+3"]]}, {"k": "numbertrack", "from": 22, "to": 37}],
    ],
    "youdo": [
        [{"k": "equalgroups", "groups": 5, "each": 3, "total": 15}, {"k": "counters", "n": 15, "rows": 5}, {"k": "sharemat", "total": 15, "groups": 5, "mode": "share"}],
        [{"k": "numberline", "from": 0, "to": 21, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}, {"k": "numbertrack", "from": 0, "to": 21, "hide": [6, 9, 15, 18], "marker": 0}],
        [{"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}, {"k": "numbertrack", "from": 0, "to": 15}],
        [{"k": "numberline", "from": 45, "to": 60, "jumps": [[60, 57, "−3"], [57, 54, "−3"], [54, 51, "−3"], [51, 48, "−3"], [48, 45, "−3"]]}, {"k": "numbertrack", "from": 45, "to": 60, "hide": [54, 51, 48], "marker": 60}],
        [{"k": "numberline", "from": 18, "to": 33, "jumps": [[18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"], [27, 30, "+3"], [30, 33, "+3"]]}, {"k": "numbertrack", "from": 18, "to": 33, "hide": [24, 27, 30, 33], "marker": 18}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 1, "labels": "ends"}, {"k": "hundred", "window": [1, 30], "multiples": 3, "hide": []}, {"k": "countingstick", "step": 3, "from": 0}],
        [{"k": "numberline", "from": 12, "to": 24, "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}, {"k": "numbertrack", "from": 12, "to": 24}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "ends", "marks": [3, 6, 9, 12, 15, 18]}, {"k": "hundred", "window": [1, 20], "multiples": 2, "shade": [3, 6, 9, 12, 15, 18]}, {"k": "countingstick", "step": 2, "from": 0}],
    ],
    "exit": [
        [{"k": "numberline", "from": 63, "to": 78, "jumps": [[63, 66, "+3"], [66, 69, "+3"], [69, 72, "+3"], [72, 75, "+3"], [75, 78, "+3"]]}, {"k": "numbertrack", "from": 63, "to": 78}],
        [{"k": "numberline", "from": 81, "to": 90, "jumps": [[90, 87, "−3"], [87, 84, "−3"], [84, 81, "−3"]]}, {"k": "numbertrack", "from": 81, "to": 90}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 9}, {"k": "dotcards", "n": 9, "layout": "frame"}),
        ({"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 7}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["sides"]}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square", "rectangle"], "show": ["sides"]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "bundles", "tens": 3, "ones": 0}),
    ],
    "prereq": [
        ({"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}, {"k": "countingstick", "step": 2, "from": 0}),
        ({"k": "tenframe", "count": 6}, {"k": "dotcards", "n": 6, "layout": "frame"}),
        ({"k": "sharemat", "total": 12, "groups": 4, "mode": "share"}, {"k": "counters", "n": 12, "rows": 5}),
    ],
    "ido": [
        ({"k": "counters", "n": 21, "rows": 3}, {"k": "hundred", "window": [1, 30], "multiples": 3, "hide": [18, 21]}),
        ({"k": "numbertrack", "from": 0, "to": 15}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}),
        ({"k": "hundred", "window": [1, 50], "multiples": 3, "hide": [39, 42, 45]}, {"k": "numberline", "from": 30, "to": 45, "jumps": [[30, 33, "+3"], [33, 36, "+3"], [36, 39, "+3"], [39, 42, "+3"], [42, 45, "+3"]]}),
    ],
    "wedo": [
        ({"k": "sharemat", "total": 27, "groups": 9, "mode": "share"}, {"k": "numberline", "from": 3, "to": 27, "jumps": [[3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"]]}),
        ({"k": "numberline", "from": 15, "to": 39, "jumps": [[39, 36, "−3"], [36, 33, "−3"], [33, 30, "−3"], [30, 27, "−3"], [27, 24, "−3"], [24, 21, "−3"], [21, 18, "−3"], [18, 15, "−3"]]}, {"k": "numbertrack", "from": 15, "to": 39, "hide": [33, 30, 27, 24, 21, 18], "marker": 39}),
        ({"k": "hundred", "window": [1, 30], "multiples": 3, "hide": []}, {"k": "countingstick", "step": 3, "from": 0}),
        ({"k": "numberline", "from": 22, "to": 37, "jumps": [[22, 25, "+3"], [25, 28, "+3"], [28, 31, "+3"], [31, 34, "+3"], [34, 37, "+3"]]}, {"k": "numbertrack", "from": 22, "to": 37}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 15, "groups": 5, "mode": "share"}, {"k": "equalgroups", "groups": 5, "each": 3, "total": 15}),
        ({"k": "numbertrack", "from": 0, "to": 21, "hide": [6, 9, 15, 18], "marker": 0}, {"k": "numberline", "from": 0, "to": 21, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"]]}),
        ({"k": "numbertrack", "from": 0, "to": 15}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"], [12, 15, "+3"]]}),
        ({"k": "numberline", "from": 45, "to": 60, "jumps": [[60, 57, "−3"], [57, 54, "−3"], [54, 51, "−3"], [51, 48, "−3"], [48, 45, "−3"]]}, {"k": "numbertrack", "from": 45, "to": 60, "hide": [54, 51, 48], "marker": 60}),
        ({"k": "numberline", "from": 18, "to": 33, "jumps": [[18, 21, "+3"], [21, 24, "+3"], [24, 27, "+3"], [27, 30, "+3"], [30, 33, "+3"]]}, {"k": "numbertrack", "from": 18, "to": 33, "hide": [24, 27, 30, 33], "marker": 18}),
        ({"k": "hundred", "window": [1, 30], "multiples": 3, "hide": []}, {"k": "countingstick", "step": 3, "from": 0}),
        ({"k": "numberline", "from": 12, "to": 24, "jumps": [[12, 15, "+3"], [15, 18, "+3"], [18, 21, "+3"], [21, 24, "+3"]]}, {"k": "numbertrack", "from": 12, "to": 24}),
        ({"k": "hundred", "window": [1, 20], "multiples": 2, "shade": [3, 6, 9, 12, 15, 18]}, {"k": "countingstick", "step": 2, "from": 0}),
    ],
    "exit": [
        ({"k": "numberline", "from": 63, "to": 78, "jumps": [[63, 66, "+3"], [66, 69, "+3"], [69, 72, "+3"], [72, 75, "+3"], [75, 78, "+3"]]}, {"k": "numbertrack", "from": 63, "to": 78}),
        ({"k": "numberline", "from": 81, "to": 90, "jumps": [[90, 87, "−3"], [87, 84, "−3"], [84, 81, "−3"]]}, {"k": "numbertrack", "from": 81, "to": 90}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 9 − 4 on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 9}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[72, 27, 207], answer=27, correct_when='Points to or taps 27: 27', tool={'k': 'pvchart', 'cols': ['T', 'O'], 'digits': 27}),
        dict(mode='point', prompt='Point to the shape with 3 sides.', correct_when='Points to the triangle', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square', 'rectangle'], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 40 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the next number on your fingers or a card.', choices=[6, 8, 10], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 6 + 3 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'numberline', 'from': 0, 'to': 10, 'jumps': [[6, 9, '+3']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}], correct_when='Says 18 and 21 (or holds up the cards): 18, 21', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 1, 'labels': 'ends', 'marks': [18, 21]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 9, 12 and 15 (or holds up the cards): 9, 12, 15', tool={'k': 'numberline', 'from': 0, 'to': 15, 'jumps': [[0, 3, '+3'], [3, 6, '+3'], [6, 9, '+3'], [9, 12, '+3'], [12, 15, '+3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [41, 42, 43], 'answer': 42, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}], correct_when='Says 39, 42 and 45 (or holds up the cards): 39, 42, 45', tool={'k': 'numberline', 'from': 30, 'to': 45, 'jumps': [[30, 33, '+3'], [33, 36, '+3'], [36, 39, '+3'], [39, 42, '+3'], [42, 45, '+3']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says 9, 12, 15, 18, 21, 24 (or holds up the cards): 9, 12, 15, 18, 21, 24', tool={'k': 'numberline', 'from': 3, 'to': 27, 'jumps': [[3, 6, '+3'], [6, 9, '+3'], [9, 12, '+3'], [12, 15, '+3'], [15, 18, '+3'], [18, 21, '+3'], [21, 24, '+3'], [24, 27, '+3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 33, 30, 27, 24, 21, 18 (or holds up the cards): 33, 30, 27, 24, 21, 18', tool={'k': 'numberline', 'from': 15, 'to': 39, 'jumps': [[39, 36, '−3'], [36, 33, '−3'], [33, 30, '−3'], [30, 27, '−3'], [27, 24, '−3'], [24, 21, '−3'], [21, 18, '−3'], [18, 15, '−3']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[15, 18, 21], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 1, 'labels': 'ends'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[30, 31, 32], answer=31, correct_when='Points to or taps 31: 30 is wrong. It should be 31.', tool={'k': 'numberline', 'from': 22, 'to': 37, 'jumps': [[22, 25, '+3'], [25, 28, '+3'], [28, 31, '+3'], [31, 34, '+3'], [34, 37, '+3']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}], correct_when='Says 6, 9, 12 and 15 (or holds up the cards): 6, 9, 12, 15', tool={'k': 'equalgroups', 'groups': 5, 'each': 3, 'total': 15}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 6, 9, 15 and 18 (or holds up the cards): 6, 9, 15, 18', tool={'k': 'numberline', 'from': 0, 'to': 21, 'jumps': [[0, 3, '+3'], [3, 6, '+3'], [6, 9, '+3'], [9, 12, '+3'], [12, 15, '+3'], [15, 18, '+3'], [18, 21, '+3']]}),
        dict(mode='point', prompt='Point to the numbers you say when you count in 3s from 0.', correct_when='Points to 3, 6, 9, 12, 15 (0 is right too)', tool={'k': 'numberline', 'from': 0, 'to': 15, 'jumps': [[0, 3, '+3'], [3, 6, '+3'], [6, 9, '+3'], [9, 12, '+3'], [12, 15, '+3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [53, 54, 55], 'answer': 54, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [50, 51, 52], 'answer': 51, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}], correct_when='Says 54, 51 and 48 (or holds up the cards): 54, 51, 48', tool={'k': 'numberline', 'from': 45, 'to': 60, 'jumps': [[60, 57, '−3'], [57, 54, '−3'], [54, 51, '−3'], [51, 48, '−3'], [48, 45, '−3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}], correct_when='Says 24, 27, 30 and 33 (or holds up the cards): 24, 27, 30, 33', tool={'k': 'numberline', 'from': 18, 'to': 33, 'jumps': [[18, 21, '+3'], [21, 24, '+3'], [24, 27, '+3'], [27, 30, '+3'], [30, 33, '+3']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___: Yes.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': '___: No.', 'choices': [10, 11, 12], 'answer': 11, 'card': 'number'}], correct_when='Says 9 and 11 (or holds up the cards): 9: Yes · 11: No', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 1, 'labels': 'ends'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [20, 21, 22], 'answer': 21, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}, {'prompt': 'Khalid has ___ stickers.', 'choices': [23, 24, 25], 'answer': 24, 'card': 'number'}], correct_when='Says 15, 18, 21, 24 and 24 (or holds up the cards): 15, 18, 21, 24. Khalid has 24 stickers.', tool={'k': 'numberline', 'from': 12, 'to': 24, 'jumps': [[12, 15, '+3'], [15, 18, '+3'], [18, 21, '+3'], [21, 24, '+3']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 6, 12 and 18 (or holds up the cards): 6, 12, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'labels': 'ends', 'marks': [3, 6, 9, 12, 15, 18]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [74, 75, 76], 'answer': 75, 'card': 'number'}], correct_when='Says 72 and 75 (or holds up the cards): 72, 75', tool={'k': 'numberline', 'from': 63, 'to': 78, 'jumps': [[63, 66, '+3'], [66, 69, '+3'], [69, 72, '+3'], [72, 75, '+3'], [75, 78, '+3']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [86, 87, 88], 'answer': 87, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [83, 84, 85], 'answer': 84, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [80, 81, 82], 'answer': 81, 'card': 'number'}], correct_when='Says 87, 84 and 81 (or holds up the cards): 87, 84, 81', tool={'k': 'numberline', 'from': 81, 'to': 90, 'jumps': [[90, 87, '−3'], [87, 84, '−3'], [84, 81, '−3']]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher  # noqa: E402

def _over(top, bottom, gap=14):
    """the picture centered over its number track, as one write-in picture (the slide shows the done counts too)."""
    import re as _r
    import svg as _s
    def wh(x): return float(_r.search(r'width="([\d.]+)"', x).group(1)), float(_r.search(r'height="([\d.]+)"', x).group(1))
    (w1, h1), (w2, h2) = wh(top), wh(bottom)
    W = max(w1, w2)
    def place(x, w, y, h):
        vb = _r.search(r'viewBox="([^"]+)"', x).group(1)
        inner = _r.sub(r"^<svg[^>]*>|</svg>$", "", x)
        return f'<svg x="{(W - w) / 2}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
    return _s._svg(W, h1 + gap + h2, place(top, w1, 0, h1) + place(bottom, w2, h1 + gap, h2)).replace('<svg ', '<svg data-write="1" ', 1)



def _cnt3(n):
    """count n groups of 3: best tools, support tools and No writing way (the last count is the answer)."""
    t = 3 * n
    return dict(best=[PL(n), J3(0, n), H3(max(30, t))], tools=(PL(n), J3(0, n)),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the last number with your number cards.', choices=[t - 1, t, t + 1],
                              answer=t, correct_when=f'Shows {t} (the number cards): {t}', tool=J3(0, n)))


# decision 7: a partly worked We Do 1 (the I Do 1 type): the towers are counted in 3s to 15; students count the last tower
add_problem(L, "wedo", dict(prompt="Count the cubes in 3s.", svg=_over(cube_towers(3, 6, s=13, nums=False), trk([3, 6, 9, 12, 15, None], **T)), a="18",
                            notes="Partly worked: the first 5 towers are counted (3, 6, 9, 12, 15). Students count the last tower and write 18."),
            dict(intro="In this problem we finish the last step.", point="The first 5 towers are counted in 3s: 3, 6, 9, 12, 15. The last tower has 3 more: 18.",
                 steps=["Read the done numbers together, a finger on each tower: 3, 6, 9, 12, 15.", "Touch the last tower: 3 more.", "Count on 3 fingers from 15: 16, 17, 18.", "Students write 18."],
                 say="“The towers are counted to 15. Touch the last tower. 3 more than 15 is ___?”", student="“3, 6, 9, 12, 15, 18.”",
                 ell="Clap 3 times between numbers.", tier2="Build the towers with real cubes.", watch="Writing 17 (added 2). Response: “Count on 3 fingers from 15.”",
                 stuck="Reteach the prerequisite: add 3 by counting on. Start at 15, put up 3 fingers: 16, 17, 18.",
                 tools=[J3(0, 6), PL(6)]),
            S(["Build towers of 3, 6, 9, 12, 15 and 18 cubes.", "Say the count for the first 5 towers.", "The last tower has 3 more: 18."],
              ["Draw the towers as bars.", "Write 3, 6, 9, 12, 15 under them. Write the last one."], "“15, then 3 more is 18.”", [PL(6), J3(0, 6)]),
            at=0, **_cnt3(6))
# decision 7: 3 ★ "Count the ... in 3s." picture problems in a row (the I Do type); the track and the number line follow
for _pr, _sv, _tr, _a, _n, _at, _what in (
        ("Count the cubes in 3s.", cube_towers(3, 4, s=14, nums=False), [3, None, None, None], "6, 9, 12", 4, 1, "tower"),
        ("Count the counters in 3s.", groups(6, 3), [3, 6, None, None, None, None], "9, 12, 15, 18", 6, 2, "plate")):
    _cs = ", ".join(str(3 * (i + 1)) for i in range(_n))
    add_problem(L, "youdo", dict(stars=1, prompt=_pr, svg=_sv, work=f'<div class="vis">{trk(_tr, **T)}</div>', a=_a),
                dict(intro=f"In this problem we count the {_what}s in 3s.", point=f"★ Each {_what} adds 3 more. Count in 3s: {_cs}.",
                     steps=[f"Each {_what} is 3 more.", f"Touch each {_what} and count in 3s: {_cs}.", f"Write {_a}."],
                     tell="“Add 3 each time.”", ell="Frame: “I count in 3s.”", tier2=f"Touch each {_what} as you count.",
                     watch=f"Counting each one in 1s. Response: “Say only the {_what} totals.”",
                     stuck="Reteach the prerequisite: add 3 by counting on. Put up 3 fingers: 3, then 4, 5, 6.",
                     tools=[PL(_n), J3(0, _n)]),
                S([f"Put 3 counters on each of {_n} plates." if _what == "plate" else f"Build {_n} towers of 3, 6, 9 ... cubes.", f"Touch each one and count in 3s: {_cs}."],
                  ["Draw jumps of 3 on a number line.", "Write the numbers on top."], f"“Add 3 each time. {_cs}.”", [PL(_n), J3(0, _n)]),
                at=_at, **_cnt3(_n))
_3 = "Reteach the prerequisite: add 3 by counting on. Put up 3 fingers: 6, then 7, 8, 9."
_B = "Reteach the prerequisite: take away 3 by counting back. Put up 3 fingers: 36, then 35, 34, 33."
_P = "Reteach the prerequisite: equal groups of 3. Put 3 counters on each plate and say only the totals."
fill_teacher(L, {
    "prereq": [(None, None), (None, _3), (None, _P)],
    "ido": [(None, _P), (None, _3), (None, _3)],
    "wedo": [(None, None), (None, _3), (None, _B), (None, _3), (None, _3)],
    "youdo": [(None, _P), (None, None), (None, None), (None, _3), (None, _3), (None, _B), (None, _3), (None, "Reteach the prerequisite: say the 3s on a hundred square and listen for the number."),
              (None, _3), (None, "Reteach the prerequisite: color the 2s on a hundred square, then the 3s. Look for the squares with both.")],
    "exit": [("“Read it yourself. Add 3 each time.”", _3), ("“Read it yourself. Take away 3 each time.”", _B)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ counting pictures in 3s
for _p in L["wedo"][1:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
