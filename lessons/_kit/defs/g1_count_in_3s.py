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
        dict(q=f'Count in 2s.<div class="vis">{trk([2, 4, 6, None], cell=52, h=50, fs=23)}</div>', a="8", slide="2, 4, 6, ___"),
        dict(q='<p class="big">6 + 3 =</p>', a="9", slide="6 + 3 = ___", calc=True),
        dict(q=f'How many plates? How many counters on each plate?<div class="vis">{groups(4, 3)}</div><p class="big">{SBOX} plates of {SBOX}</p>', a="4 plates of 3",
             slide="How many plates? How many counters on each plate?"),
    ],
    intro=dict(
        vocab=[("count in 3s", "add 3 each time"), ("pattern", "the same jump again and again"), ("count back", "take away 3 each time")],
        svg=jumps(3, 5),
        rule="Count in 3s: add 3 each time. Count back in 3s: take away 3 each time.",
        stem="I count in 3s: ___, ___, ___. I add 3 each time.",
    ),
    ido=[
        dict(prompt="Count the cubes in 3s. Keep counting.", svg=cube_towers(3, 5, s=14), work=f'<div class="vis">{trk([3, 6, 9, 12, 15, None, None], **T)}</div>',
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
        dict(prompt="Tiny colored the numbers you say when you count in 3s. Which number did Tiny miss?", svg=hsq(30, shade=[3, 6, 9, 12, 15, 21, 24, 27, 30]),
             work=eq("Tiny missed {S}."), a="18",
             notes="Count in 3s together and point to each colored number. ASK: 'After 15, what comes next?' (18). 'Is it colored?'"),
        dict(prompt="Ron counts in 3s. Which number is wrong?", work=f'{choices([22, 25, 28, 30, 34, 37])}' + eq("It should be {S}."), a="30 is wrong. It should be 31.",
             notes="Partners count on from 22 in 3s. ASK: 'What is 28 add 3?' (31). 'Check: 31 add 3 is 34.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Count the counters in 3s.", svg=groups(5, 3), work=f'<div class="vis">{trk([3, None, None, None, None], **T)}</div>', a="6, 9, 12, 15"),
        dict(stars=1, prompt="Count in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([0, 3, None, None, 12, None, None, 21], **T)}</div>', a="6, 9, 15, 18"),
        dict(stars=1, prompt="Circle the numbers you say when you count in 3s from 0.", svg=nl(0, 16, 16, labels="all", draw=True, W=660, fs=21), a="3, 6, 9, 12, 15"),
        dict(stars=2, prompt="Count back in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([60, 57, None, None, None, 45], **T)}</div>', a="54, 51, 48"),
        dict(stars=2, prompt="Count in 3s. Fill in the missing numbers.", work=f'<div class="vis">{trk([18, 21, None, None, None, None], **T)}</div>', a="24, 27, 30, 33"),
        dict(stars=2, prompt="Count in 3s from 0. Do you say these numbers?", work=f'<p class="frame">9: {YN}</p><p class="frame">11: {YN}</p>', a="9: Yes · 11: No"),
        dict(stars=3, prompt="Kim has 12 stickers. Kim gets 3 more stickers each day for 4 days. How many stickers does Kim have now?",
             work=eq("12, {S}, {S}, {S}, {S}") + eq("Kim has {S} stickers."), a="15, 18, 21, 24. Kim has 24 stickers."),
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
<h4>If stuck</h4><p>Hop on a hundred square, 3 squares each time.</p>""",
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
        tier2="Hop on a hundred square.", watch="Writing 7. Response: “Add 2, not 1.”",
        stuck="Gate: if students cannot count in 2s, practice with pairs of cubes first."),
    _gd(point="Add 3 to a number.", say="“Start at 6, count on 3.”", ell="Count on with 3 fingers.",
        tier2="Use a number line.", watch="Writing 8. Response: “Count on 3: 7, 8, 9.”"),
    _gd(point="Equal groups of 3.", say="“Count the plates. Count the counters on one plate.”", ell="Frame: “___ plates of ___.”",
        tier2="Touch each plate.", watch="Writing 12 for the plates. Response: “How many plates, not counters.”"),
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
        ell="Clap 3 times between numbers.", tier2="Hop on a hundred square.",
        watch="Writing 14. Response: “12 add 3. Count on 3 fingers.”"),
    _gd(point="Count back in 3s.", say="“Take away 3 each time.”", student="“33, 30, 27, 24, 21, 18.”",
        ell="Point down for “back”.", tier2="Hop back on a hundred square.",
        watch="Writing 34. Response: “Take away 3, not 2.”"),
    _gd(point="Find a missing 3 on a hundred square.", say="“Count in 3s and touch each one.”", student="“Tiny missed 18.”",
        ell="Frame: “Tiny missed ___.”", tier2="Count aloud with a finger on each square.",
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
        tell="“Check: the next given number must fit.”", ell="Say the count aloud.", tier2="Hop on a hundred square.",
        watch="Writing 5, 7. Response: “Add 3, not 2.”"),
    _gd(point="Find the 3s on a number line.", steps="1. Start at 0. 2. Jump 3: circle 3. 3. Jump 3 again: circle 6. 4. Keep going to 15.",
        tell="“Count 3 marks each jump.”", ell="Frame: “I circle ___.”", tier2="Draw the jumps first.",
        watch="Circling 2, 4, 6. Response: “Jump 3, not 2.”"),
    _gd(point="★★ Count back in 3s.", steps="1. Read 60, 57. 2. Take away 3: 54. 3. Then 51, 48. 4. Check: 48 take away 3 is 45.",
        tell="“Back means smaller.”", ell="Point down for “back”.", tier2="Hop back on a hundred square.",
        watch="Writing 55. Response: “Take away 3, not 2.”"),
    _gd(point="★★ Count in 3s past 30.", steps="1. Read 18, 21. 2. Add 3: 24. 3. Then 27, 30. 4. Then 33.",
        tell="“Count on 3 fingers each time.”", ell="Frame: “___ add 3 is ___.”", tier2="Use a hundred square.",
        watch="Writing 31 after 27. Response: “27 add 3 is?”"),
    _gd(point="★★ Is the number in the 3s count?", steps="1. Count in 3s: 3, 6, 9, 12. 2. 9 is said: Yes. 3. 11 is between 9 and 12. 4. Not said: No.",
        tell="“Say the count and listen for it.”", ell="Frame: “Yes, I say ___.”", tier2="Use the hundred square.",
        watch="Saying yes to 11. Response: “9, then 12. Is 11 there?”"),
    _gd(point="★★★ Count in 3s in a story.", steps="1. Start at 12. 2. Day 1: 15. 3. Day 2: 18, day 3: 21. 4. Day 4: 24.",
        tell="“Count one jump for each day.”", ell="Frame: “Kim has ___ stickers.”", tier2="Draw 4 jumps on a line.",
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
    W(f'Count the tens and ones.<div class="vis">{_svg.base10(2, 7)}</div>' + _eq("{B} tens {B} ones"), "2 tens 7 ones (27)",
      "Count the tens and ones. ___ tens ___ ones", "Place value", "last month"),
    W(f'Circle the shape with 3 sides.<div class="vis">{_svg.shapes_row()}</div>', "the triangle", "Circle the shape with 3 sides.", "Shapes", "last term"),
    W(_calc("46 + 30"), "76", "46 + 30 = ___", "Add", "last week", calc=True),
]
NT = lambda a, b, hide=(): {"k": "numbertrack", "from": a, "to": b, "hide": list(hide), "marker": a}
H3 = lambda end, hide=(): {"k": "hundred", "end": end, "multiples": 3, "hide": list(hide)}
J3 = lambda a, n, back=False: {"k": "numberline", "from": min(a, a - 3 * n if back else a), "to": max(a, a + 3 * n if not back else a),
                               "jumps": [[a + (-3 if back else 3) * i, a + (-3 if back else 3) * (i + 1), "−3" if back else "+3"] for i in range(n)]}
upall(L, {
    "prereq": [
        dict(intro="In this problem we count in 2s.", tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"]]}]),
        dict(intro="In this problem we add 3 to 6.", tools=[{"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 9, "+3"]]}], steps=["Start at 6.", "Count on 3: 7, 8, 9.", "Write 9."]),
        dict(intro="In this problem we count plates and counters.", tools=[{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}], steps=["Count the plates: 4.", "Count one plate: 3."]),
    ],
    "ido": [
        dict(intro="In this problem we count cube towers in 3s.", tools=[{"k": "cube"}, H3(30, (18, 21))],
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
        dict(intro="In this problem we find the number Tiny missed.", tools=[H3(30)],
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
        dict(intro="In this problem we find numbers in both counts.", tools=[{"k": "hundred", "end": 20}]),
    ],
    "exit": [
        dict(intro="In this problem we count in 3s past 69.", steps=["Read 63, 66, 69.", "Add 3: 72, 75.", "Check: 75 add 3 is 78."]),
        dict(intro="In this problem we count back in 3s from 90.", steps=["Start at 90.", "Take away 3: 87, 84, 81."]),
    ],
})
