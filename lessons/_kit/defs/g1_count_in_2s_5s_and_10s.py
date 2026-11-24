"""G1 · Count in 2s, 5s and 10s.
Sources: WRM Y2 Autumn Block 1 Step 15 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: cube towers that grow by 2, plates of 2 or 5 counters, rods
of 10, a jump line with the +2 jumps drawn, big number tracks with empty boxes and a hundred square to color."""
import re
from lessons import BOX, SBOX, coins_svg, lines, yes_no, choices, _gd as _gd0
from defs._w07_g1 import eq, eqs, b10, trk, groups, hsq, cube_towers, kids, dot_mix, shape_row, RED, YEL
from defs._g2_mult import jumps

def _gd(**k):
    """steps written as one "1. ... 2. ..." string become a list (one step per line in the guide)."""
    st = k.get("steps")
    if isinstance(st, str) and st.startswith("1. "):
        parts, rest, n = [], st[3:], 2
        while True:
            m = re.search(rf"\s{n}\.\s+(?!\d\.\s)(?=\S)", rest)
            if not m: break
            parts.append(rest[:m.start()].strip()); rest = rest[m.end():]; n += 1
        k["steps"] = parts + [rest.strip()]
    return _gd0(**k)

T = dict(cell=58, h=54, fs=24)
BALLS = [RED, RED, YEL, RED, RED, YEL, RED, RED, YEL]

L = dict(
    id="G1_Count_in_2s_5s_and_10s", warm_h=30, check_h=46,
    tools=["hundred", "numberline", "cube", "counters", "rod"],
    grade="Grade 1",
    title="Count in 2s, 5s and 10s",
    ican="I can count forwards and backwards in 2s, 5s and 10s.",
    ccss="1.NBT.A.1, 2.NBT.A.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 15",
    warm_domains=["Subtract", "Height", "Data", "Shapes"],
    warm=[
        dict(low=dict(q=f'<p class="big">10 − 7 = {SBOX}</p>', a="3", slide="10 − 7 = ___"),
             high=dict(q=f'<p class="big">17 − 9 = {SBOX}</p>', a="8", slide="17 − 9 = ___")),
        dict(low=dict(q=f'Who is <b>shorter</b>? <div class="vis">{kids([110, 90], ["Ali", "Sara"])}</div>{choices(["Ali", "Sara"])}', a="Sara", slide="Who is shorter: Ali or Sara?"),
             high=dict(q=f'Who is the <b>tallest</b>? <div class="vis">{kids([100, 120, 85], ["Omar", "Lina", "Yusuf"])}</div>{choices(["Omar", "Lina", "Yusuf"])}', a="Lina",
                       slide="Who is the tallest: Omar, Lina or Yusuf?")),
        dict(low=dict(q=f'How many <b>yellow</b> balls?<div class="vis">{dot_mix(BALLS)}</div> {SBOX}', a="3", slide="How many yellow balls?"),
             high=dict(q=f'How many <b>more</b> red balls than yellow balls?<div class="vis">{dot_mix(BALLS)}</div> {SBOX}', a="3", slide="How many more red balls than yellow balls?")),
        dict(low=dict(q=f'Which shape can <b>roll</b>?{choices(["cube", "cylinder"])}', a="cylinder", slide="Which shape can roll: cube or cylinder?"),
             high=dict(q=f'Which shape has a <b>point</b> at the top?{choices(["cone", "cylinder"])}', a="cone", slide="Which shape has a point at the top: cone or cylinder?")),
    ],
    prereq=[
        dict(q=f'Count in 5s.<p class="frame">5, 10, 15, {BOX}</p>', a="20", slide="5, 10, 15, ___"),
        dict(q=f'Count on.<div class="vis">{trk([86, 87, None, None], cell=52, h=50, fs=23)}</div>', a="88, 89", slide="86, 87, ___, ___"),
        dict(q=f'How many counters on each plate?<div class="vis">{groups(3, 2)}</div><p class="frame">{BOX} on each plate</p>', a="2", slide="3 plates. How many counters on each plate?"),
    ],
    intro=dict(
        vocab=[("count in 2s", "add 2 each time"), ("count in 5s", "add 5 each time"), ("count back", "take away each time")],
        svg=jumps(2, 8),
        rule="Count in 2s: add 2 each time. Count in 5s: add 5. Count in 10s: add 10. Count back: take away the same each time.",
        stem="I count in ___s. ___, ___, ___.",
    ),
    ido=[
        dict(prompt="Count the cubes in 2s. Keep counting.", svg=cube_towers(2, 5, s=34), work=f'<div class="vis">{trk([2, 4, 6, 8, 10, None, None], **T)}</div>',
             a="12, 14",
             notes="THINK ALOUD: 'Each tower has 2 more cubes. I count 2, 4, 6, 8, 10.' Clap on each number. SAY: 'Add 2 each time: 12, 14.' Students echo the count."),
        dict(prompt="Count the counters in 5s.", svg=groups(6, 5), work=f'<div class="vis">{trk([5, 10, None, None, None, None], **T)}</div>',
             a="15, 20, 25, 30",
             notes="Touch each plate: 'Each plate has 5.' Count with a hand up for each 5: '5, 10, 15, 20, 25, 30.' SAY: 'In 5s the numbers end in 5 or 0.'"),
        dict(prompt="Count the rods in 10s.", svg=b10(50), work=f'<div class="vis">{trk([10, 20, None, None, None], **T)}</div>',
             a="30, 40, 50",
             notes="Touch each rod: '10, 20, 30, 40, 50.' SAY: 'Each rod is 10. In 10s the ones digit stays 0.' ASK: 'How many rods? How many cubes?'"),
    ],
    wedo=[
        dict(prompt="Count in 2s.", work=f'<div class="vis">{trk([4, 6, None, None, None, None, None, None, 20], cell=54, h=52, fs=23)}</div>', a="8, 10, 12, 14, 16, 18",
             notes="ASK: 'What do we add each time?' (2). Choral count with a whisper on the odd numbers. Partners check the last box is 20."),
        dict(prompt="Count in 5s.", work=f'<div class="vis">{trk([5, 10, None, None, None, None, None, None, 45], cell=54, h=52, fs=23)}</div>', a="15, 20, 25, 30, 35, 40",
             notes="Partners take turns saying the next number. ASK: 'What do you notice about the ones digits?' (5, 0, 5, 0)."),
        dict(prompt="Count back in 2s.", work=f'<div class="vis">{trk([18, 16, None, None, None, None, None, None, 2], cell=54, h=52, fs=23)}</div>', a="14, 12, 10, 8, 6, 4",
             notes="SAY: 'Counting back, the numbers get smaller. Take away 2 each time.' Choral count back. Watch for 15: 'Is 15 in the 2s pattern?'"),
        dict(prompt="Color the numbers you say when you count in 5s.", svg=hsq(50, write=True), a="5, 10, 15, 20, 25, 30, 35, 40, 45, 50",
             notes="Count in 5s together and color each one. ASK: 'What pattern do you see?' (two columns: the 5s and the 10s)."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the counters in 2s.", svg=groups(7, 2), work=f'<div class="vis">{trk([2, 4, None, None, None, None, None], **T)}</div>', a="6, 8, 10, 12, 14"),
        dict(stars=1, prompt="Count in 2s. Fill in the missing numbers.", work=f'<div class="vis">{trk([0, 2, None, None, 8, None, 12], **T)}</div>', a="4, 6, 10"),
        dict(stars=1, prompt="Count in 5s. Fill in the missing numbers.", work=f'<div class="vis">{trk([20, 25, None, None, 40, None], **T)}</div>', a="30, 35, 45"),
        dict(stars=2, prompt="Count in 10s. Fill in the missing numbers.", work=f'<div class="vis">{trk([30, 40, None, None, 70, None, 90], **T)}</div>', a="50, 60, 80"),
        dict(stars=2, prompt="Count back in 5s. Fill in the missing numbers.", work=f'<div class="vis">{trk([55, 50, None, None, 35, None], **T)}</div>', a="45, 40, 30"),
        dict(stars=2, prompt="Circle the number that does not belong.",
             work=f'<p class="frame">Count in 2s:</p>{choices([2, 4, 6, 9, 10])}<p class="frame">Count in 5s:</p>{choices([15, 20, 26, 30, 35])}', a="9 · 26"),
        dict(stars=3, prompt="Count in 10s from 37, forwards and backwards.", work=eqs("37, {S}, {S}, {S}", "37, {S}, {S}, {S}"), a="47, 57, 67 · 27, 17, 7"),
        dict(stars=3, prompt="Eva counts in 5s from 0. Will Eva say 32? How do you know?", work=yes_no() + lines(1),
             a="No. Counting in 5s from 0, every number ends in 5 or 0. 32 ends in 2."),
    ],
    exit=[
        dict(wide=True, prompt="Count in 5s. Fill in the missing numbers.", work=eq("60, 65, 70, {S}, {S}, 85"), a="75, 80"),
        dict(wide=True, prompt="Count back in 10s from 82.", work=eq("82, {S}, {S}, {S}"), a="72, 62, 52"),
    ],
)

# ---------- Guide D (Y2 Aut B1 Step 15), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 15 · Count in 2s, 5s and 10s"
L["guide_url"] = "https://drive.google.com/file/d/1r-ww2QY2UJcXfFSn5sAdsBySO2QjLLIL/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 2s, 5s or 10s means adding the same amount each time; counting back means taking it away: “I count in 5s: 5, 10, 15.”</p>
<div class="dnm"><b>Do not miss:</b> spot the pattern in the ones digit: 2s from 0 end in 0, 2, 4, 6, 8; 5s end in 5 or 0; 10s end in 0.</div>
<h4>Key model</h4><p>Equal groups (towers of 2, plates of 5, rods of 10) first, then a number track and a hundred square.</p>
<h4>Avoid</h4><p>Chanting with no objects. Counting in 1s between the jumps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, shape, compare, money.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 5s: 20.</li><li>Count on in 1s: 88, 89.</li><li>Equal groups: 2 on each plate.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count on in 1s past a ten, practice on a 100 square first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count in 2s</b> = add 2 each time</li><li><b>count in 5s</b> = add 5 each time</li><li><b>count back</b> = take away each time</li></ul>
<h4>Teacher words</h4><ul><li>“What do we add each time?”</li><li>“What do you notice about the ones digits?”</li><li>“Counting back: do the numbers get greater or smaller?”</li></ul>
<h4>Routine</h4><p>Touch the groups, say the count, find the pattern, then fill the track. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cube towers: 2 more each time.</li><li>Plates of 5: count in 5s to 30.</li><li>Rods: count in 10s to 50.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every cube in 1s:</b> “Each tower grows by 2. Say only the totals.”</li><li><b>Loses the count:</b> “Touch each group as you say it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners take turns: A says one number, B says the next. Swap for the next track.</p>
<h4>Watch for</h4><ul><li><b>Says 15 when counting back in 2s from 18:</b> “Take away 2 from 16.”</li><li><b>Colors 15 then 25 but misses 20:</b> “Count in 5s aloud as you color.”</li></ul>
<h4>If stuck</h4><p>Use the hundred square and hop with a finger.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a hundred square, counters and rods on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: count forward in 2s, 5s and 10s from 0. Leave counting back (★★) and the reasoning (★★★) until forward counts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>75, 80. Shows: counts in 5s from a multiple of 5.</li><li>72, 62, 52. Shows: counts back in 10s from any number.</li></ul>
<h4>Show call</h4><p>Show “10, 20, 30, 35, 40, 50”. “Which number does not belong? Why?” (35: counting in 10s, the ones digit stays the same.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“I count in ___s.” “I add ___ each time.”</p><h4>Support</h4><p>A hundred square, counters on plates and rods on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow a 100 square, cubes and coins.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count in 2s, count in 5s, count back.", point="Counting in 2s, 5s or 10s adds the same amount each time.",
                       ell="Pre-teach 3 words only: count in 2s, count in 5s, count back. Clap on each number you say.",
                       student="“I count in 2s: 2, 4, 6.” Rehearse: choral, partner, on your own.",
                       tier2="Use real groups (pairs of shoes, hands of 5) before the track.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 5s from 5.", point="Count in 5s from 5.", say="“Add 5 each time.”", ell="Hold up a hand for each 5.",
        tier2="Use 5-counter plates.", watch="Writing 16. Response: “Count in 5s, not 1s.”"),
    _gd(intro="In this problem we count on from 86.", point="Count on in 1s.", say="“What comes after 87?”", ell="Choral count: 86, 87, 88.",
        tier2="Point on a hundred square.", watch="Writing 98. Response: “Add 1. 87, then 88.”",
        stuck="Gate: if students cannot count on past a ten, practice on a 100 square first."),
    _gd(intro="In this problem we count the counters on each plate.", point="Equal groups.", say="“Count the counters on one plate.”", ell="Frame: “Each plate has ___.”",
        tier2="Touch the counters on one plate.", watch="Writing 6 (all counters). Response: “On each plate, not in all.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the cubes in 2s.", point="Count in 2s with cube towers.", say="“Each tower has 2 more.”", student="“2, 4, 6, 8, 10, 12, 14.”",
        ell="Clap on each number.", tier2="Build the towers with real cubes.",
        watch="Writing 11. Response: “Add 2, not 1.”"),
    _gd(intro="In this problem we count the counters in 5s.", point="Count in 5s with plates.", say="“Each plate has 5.”", student="“5, 10, 15, 20, 25, 30.”",
        ell="Hold up a hand for each plate.", tier2="Touch each plate as you count.",
        watch="Counting each counter. Response: “Say only the plate totals.”"),
    _gd(intro="In this problem we count the rods in 10s.", point="Count in 10s with rods.", say="“Each rod is 10.”", student="“10, 20, 30, 40, 50.”",
        ell="Choral: “ten, twenty, thirty.”", tier2="Touch each rod.",
        watch="Writing 21 after 20. Response: “Add a whole rod: 10 more.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count in 2s from 4 to 20.", point="Count in 2s from 4.", say="“What do we add each time?”", student="“8, 10, 12, 14, 16, 18.”",
        ell="Whisper the odd numbers, say the 2s loud.", tier2="Hop on a hundred square.",
        watch="Writing 7. Response: “Add 2 to 6.”"),
    _gd(intro="In this problem we count in 5s from 5 to 45.", point="Count in 5s to 45.", say="“The ones go 5, 0, 5, 0.”", student="“15, 20, 25, 30, 35, 40.”",
        ell="Hold up a hand for each 5.", tier2="Use the hundred square.",
        watch="Writing 21. Response: “Add 5 to 20? Check the ones: 5 or 0.”"),
    _gd(intro="In this problem we count back in 2s from 18.", point="Count back in 2s.", say="“Take away 2 each time.”", student="“14, 12, 10, 8, 6, 4.”",
        ell="Point down for “back”.", tier2="Hop back on a number line.",
        watch="Writing 15. Response: “Is 15 in the 2s pattern?”"),
    _gd(intro="In this problem we color the 5s on a hundred square.", point="See the 5s pattern on a hundred square.", say="“Color as we count in 5s.”", student="“The 5s make two columns.”",
        ell="Frame: “I see ___.”", tier2="Count aloud with the teacher as you color.",
        watch="Coloring every number to 5. Response: “Only the numbers we say in 5s.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the counters in 2s.", point="Count pairs in 2s.", steps="1. Each plate has 2. 2. Touch each plate. 3. Say 2, 4, 6. 4. Keep going to 14.",
        tell="“Add 2 each time.”", ell="Frame: “I count in 2s.”", tier2="Use real counters.",
        watch="Counting every counter in 1s. Response: “Say only the plate totals.”"),
    _gd(intro="In this problem we fill the gaps. We count in 2s.", point="Fill gaps counting in 2s.", steps="1. Read 0, 2. 2. Add 2: 4. 3. Add 2: 6. 4. Fill 10 before 12.",
        tell="“Check: the next box must fit.”", ell="Say the count aloud.", tier2="Hop on a hundred square.",
        watch="Writing 3, 4. Response: “Add 2, not 1.”"),
    _gd(intro="In this problem we fill the gaps. We count in 5s.", point="Fill gaps counting in 5s.", steps="1. Read 20, 25. 2. Add 5: 30. 3. Add 5: 35. 4. After 40 comes 45.",
        tell="“The ones go 0, 5, 0, 5.”", ell="Hold up a hand for each 5.", tier2="Use the hundred square.",
        watch="Writing 26. Response: “Check the ones: 5 or 0.”"),
    _gd(intro="In this problem we fill the gaps. We count in 10s.", point="★★ Count in 10s from 30.", steps="1. Read 30, 40. 2. Add 10: 50, 60. 3. 70 is given. 4. Fill 80 before 90.",
        tell="“The ones digit stays 0.”", ell="Choral: “fifty, sixty.”", tier2="Use rods.",
        watch="Writing 41. Response: “Add 10, not 1.”"),
    _gd(intro="In this problem we count back in 5s from 55.", point="★★ Count back in 5s.", steps="1. Read 55, 50. 2. Take away 5: 45. 3. Then 40. 4. After 35 comes 30.",
        tell="“Back means smaller.”", ell="Point down for “back”.", tier2="Hop back on a hundred square.",
        watch="Writing 60. Response: “Back: take away 5.”"),
    _gd(intro="In this problem we find the number that does not belong.", point="★★ Spot the number that does not fit.", steps="1. Say the 2s: 2, 4, 6, 8. 2. 9 does not fit. 3. Say the 5s from 15. 4. 26 does not fit.",
        tell="“Say the count aloud and listen.”", ell="Frame: “___ does not belong.”", tier2="Check each on a hundred square.",
        watch="Circling 10. Response: “Is 10 in the 2s count?”"),
    _gd(intro="In this problem we count in 10s from 37.", point="★★★ Count in 10s from any number.", steps="1. 37 add 10 is 47. 2. Then 57, 67. 3. 37 take away 10 is 27. 4. Then 17, 7.",
        tell="“The ones digit stays 7.”", ell="Frame: “10 more than ___ is ___.”", tier2="Use a hundred square: down for 10 more, up for 10 less.",
        watch="Writing 38, 39. Response: “Add 10, not 1.”", reveals="Counts in 10s off the decade. Skip if overloaded."),
    _gd(intro="In this problem we decide if Eva will say 32.", point="★★★ Reason about the 5s pattern.", steps="1. Count in 5s: 25, 30, 35. 2. 32 is not said. 3. The 5s end in 5 or 0. 4. No.",
        tell="“Look at the ones digit.”", ell="Frame: “No, because ___.”", tier2="Color the 5s on a hundred square.",
        watch="Saying yes because 32 is near 30. Response: “Is 32 colored?”", reveals="Uses the ones pattern. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count in 5s from 60.", point="Count in 5s from a multiple of 5.", reveals="75, 80.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 71, 72. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we count back in 10s from 82.", point="Count back in 10s from any number.", reveals="72, 62, 52.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 70, 60, 50. Note it for the warm-up tomorrow."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
L["warm4"] = [
    dict(q='<p class="big">10 − 7 =</p>', a="3", slide="10 − 7 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Circle the shape with 6 sides.<div class="vis">{shape_row(["square", "hexagon", "triangle"], s=70)}</div>', a="the hexagon (in the middle)",
         slide="Circle the shape with 6 sides.", strand="Shape", when="last term", calc=False),
    dict(q=f'Circle the <b>greater</b> number.{choices([46, 64])}', a="64", slide="Circle the greater number: 46 or 64.", strand="Compare", when="last week", calc=False),
    dict(q=f'How much money?{coins_svg([10, 10, 10, 5], grade="Grade 1")}<p class="frame">{BOX} dh</p>', a="35 dh", slide="How much money? 10 dh, 10 dh, 10 dh, 5 dh.",
         strand="Money", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will count in 2s, 5s and 10s. We will count forwards and backwards."
