"""G1 · Count in 2s, 5s and 10s.
Sources: WRM Y2 Autumn Block 1 Step 15 teaching slides, worksheet, answers and its Guide D teaching guide
(Curriculum Hub). Pictures are redrawn for SPED/ELL: cube towers that grow by 2, plates of 2 or 5 counters, rods
of 10, a jump line with the +2 jumps drawn, big number tracks with empty boxes and a hundred square to color."""
import svg  # off-grade audit: base10 pictures for the warm-up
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
        dict(prompt="Count the cubes in 2s. Keep counting.", svg=cube_towers(2, 5, s=34, nums=False).replace('<svg ', '<svg style="min-height:42mm" ', 1), work=f'<div class="vis">{trk([2, 4, 6, 8, 10, None, None], **T)}</div>',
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
        dict(stars=3, prompt="Mariam counts in 5s from 0. Does Mariam say 32? Circle Yes or No. Then write why.", work=yes_no() + lines(1),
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, shape, compare, tens and ones.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 5s: 20.</li><li>Count on in 1s: 88, 89.</li><li>Equal groups: 2 on each plate.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot count on in 1s past a ten, practice on a 100 square first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count in 2s</b> = add 2 each time</li><li><b>count in 5s</b> = add 5 each time</li><li><b>count back</b> = take away each time</li></ul>
<h4>Teacher words</h4><ul><li>“What do we add each time?”</li><li>“What do you notice about the ones digits?”</li><li>“Counting back: do the numbers get greater or smaller?”</li></ul>
<h4>Routine</h4><p>Touch the groups, say the count, find the pattern, then fill the track. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Cube towers: 2 more each time.</li><li>Plates of 5: count in 5s to 30.</li><li>Rods: count in 10s to 50.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts every cube in 1s:</b> “Each tower grows by 2. Say only the totals.”</li><li><b>Loses the count:</b> “Touch each group as you say it.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partners take turns: A says one number, B says the next. Swap for the next track.</p>
<h4>Watch for</h4><ul><li><b>Says 15 when counting back in 2s from 18:</b> “Take away 2 from 16.”</li><li><b>Colors 15 then 25 but misses 20:</b> “Count in 5s aloud as you color.”</li></ul>
<p>We Do 1 is partly worked: the towers are counted to 10. Students count the last tower and write 12.</p>
<h4>If stuck</h4><p>Use the hundred square and jump with a finger.</p>""",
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
    tier2="Read every box aloud. Allow a 100 square, cubes and rods.")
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
        ell="Whisper the odd numbers, say the 2s loud.", tier2="Jump on a hundred square.",
        watch="Writing 7. Response: “Add 2 to 6.”"),
    _gd(intro="In this problem we count in 5s from 5 to 45.", point="Count in 5s to 45.", say="“The ones go 5, 0, 5, 0.”", student="“15, 20, 25, 30, 35, 40.”",
        ell="Hold up a hand for each 5.", tier2="Use the hundred square.",
        watch="Writing 21. Response: “Add 5 to 20? Check the ones: 5 or 0.”"),
    _gd(intro="In this problem we count back in 2s from 18.", point="Count back in 2s.", say="“Take away 2 each time.”", student="“14, 12, 10, 8, 6, 4.”",
        ell="Point down for “back”.", tier2="Jump back on a number line.",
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
        tell="“Check: the next box must fit.”", ell="Say the count aloud.", tier2="Jump on a hundred square.",
        watch="Writing 3, 4. Response: “Add 2, not 1.”"),
    _gd(intro="In this problem we fill the gaps. We count in 5s.", point="Fill gaps counting in 5s.", steps="1. Read 20, 25. 2. Add 5: 30. 3. Add 5: 35. 4. After 40 comes 45.",
        tell="“The ones go 0, 5, 0, 5.”", ell="Hold up a hand for each 5.", tier2="Use the hundred square.",
        watch="Writing 26. Response: “Check the ones: 5 or 0.”"),
    _gd(intro="In this problem we fill the gaps. We count in 10s.", point="★★ Count in 10s from 30.", steps="1. Read 30, 40. 2. Add 10: 50, 60. 3. 70 is given. 4. Fill 80 before 90.",
        tell="“The ones digit stays 0.”", ell="Choral: “fifty, sixty.”", tier2="Use rods.",
        watch="Writing 41. Response: “Add 10, not 1.”"),
    _gd(intro="In this problem we count back in 5s from 55.", point="★★ Count back in 5s.", steps="1. Read 55, 50. 2. Take away 5: 45. 3. Then 40. 4. After 35 comes 30.",
        tell="“Back means smaller.”", ell="Point down for “back”.", tier2="Jump back on a hundred square.",
        watch="Writing 60. Response: “Back: take away 5.”"),
    _gd(intro="In this problem we find the number that does not belong.", point="★★ Spot the number that does not fit.", steps="1. Say the 2s: 2, 4, 6, 8. 2. 9 does not fit. 3. Say the 5s from 15. 4. 26 does not fit.",
        tell="“Say the count aloud and listen.”", ell="Frame: “___ does not belong.”", tier2="Check each on a hundred square.",
        watch="Circling 10. Response: “Is 10 in the 2s count?”"),
    _gd(intro="In this problem we count in 10s from 37.", point="★★★ Count in 10s from any number.", steps="1. 37 add 10 is 47. 2. Then 57, 67. 3. 37 take away 10 is 27. 4. Then 17, 7.",
        tell="“The ones digit stays 7.”", ell="Frame: “10 more than ___ is ___.”", tier2="Use a hundred square: down for 10 more, up for 10 less.",
        watch="Writing 38, 39. Response: “Add 10, not 1.”", reveals="Counts in 10s off the decade. Skip if overloaded."),
    _gd(intro="In this problem we decide if Mariam says 32.", point="★★★ Reason about the 5s pattern.", steps="1. Count in 5s: 25, 30, 35. 2. 32 is not said. 3. The 5s end in 5 or 0. 4. No.",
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
    dict(q=f'Count the tens and ones.{svg.base10(3, 5)}<p class="frame">{BOX}</p>', a="35", slide="Count the tens and ones: 3 tens and 5 ones.",
         strand="Place value", when="last month", calc=False),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
]
L["student_intro"] = "In this lesson we will count in 2s, 5s and 10s. We will count forwards and backwards."

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """the notes here are plain html strings: put the problem's tools on top and the support card at the end."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = _gd0(tools=s["tools"]) + p["guide"] + _gd0(support=s)


def NL(a, b, step, start, n, back=False):
    """number line a..b with n jumps of `step` from `start` (back: going down)."""
    d = -step if back else step
    js = [[start + i * d, start + (i + 1) * d, ("−" if back else "+") + str(step)] for i in range(n)]
    return {"k": "numberline", "from": a, "to": b, "step": 1 if step < 5 else step if step == 10 else 5, "marks": [start], "jumps": js}


H = lambda m, **k: dict({"k": "hundred", "multiples": m}, **k)
add_support(L, {
    "prereq": [
        S(["Make 4 plates of 5 counters.", "Touch each plate: 5, 10, 15, 20."], ["Draw 4 hands.", "Write 5, 10, 15, 20 under them."],
          "“Each hand is 5. Add 5 each time.”", [{"k": "equalgroups", "groups": 4, "each": 5, "total": 20}, NL(0, 20, 5, 0, 4)]),
        S(["Put a counter on 86 on a 100 square.", "Move it 1 square: 87, 88, 89."], ["Draw a number track 86 to 89.", "Draw a jump between each box."],
          "“1 more each time: 88, 89.”", [{"k": "numbertrack", "from": 84, "to": 92, "hide": [88, 89], "marker": 86}]),
        S(["Put 2 counters on each of 3 plates.", "Count one plate: 2."], ["Draw 3 circles with 2 dots each.", "Ring one plate and count."],
          "“Each plate has 2 counters.”", [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "counters"}]),
    ],
    "ido": [
        S(["Build towers of 2, 4, 6, 8, 10 cubes.", "Each tower has 2 more cubes.", "Build the next 2: 12, 14."], ["Draw the towers as bars.", "Write 2 more on each new bar."],
          "“Each tower grows by 2. 10, then 12, then 14.”", [NL(0, 16, 2, 0, 7), {"k": "rekenrek", "beads": 20, "show": 10}]),
        S(["Put 5 counters on each of 6 plates.", "Touch each plate and count in 5s."], ["Draw 6 hands.", "Write 5, 10, 15 ... 30 under them."],
          "“Each plate is 5. 5, 10, 15, 20, 25, 30.”", [{"k": "equalgroups", "groups": 6, "each": 5, "total": 30}, NL(0, 30, 5, 0, 6)]),
        S(["Lay 5 ten rods in a row.", "Touch each rod: 10, 20, 30, 40, 50."], ["Draw 5 long sticks.", "Write 10, 20 ... 50 on them."],
          "“Each rod is 10. The ones digit stays 0.”", [{"k": "bundles", "tens": 5, "ones": 0}, NL(0, 50, 10, 0, 5)]),
    ],
    "wedo": [
        S(["Put a counter on 4 on a 100 square.", "Jump 2 squares each time.", "Stop at 20."], ["Draw a number line 4 to 20.", "Draw jumps of 2."],
          "“Add 2 each time: 6, 8, 10 ... 20.”", [NL(0, 20, 2, 4, 8), H(2, window=[1, 20])]),
        S(["Make plates of 5 counters.", "Add a plate each time and count in 5s to 45."], ["Draw jumps of 5 on a number line.", "Write the numbers on top."],
          "“The ones digits go 5, 0, 5, 0.”", [NL(0, 45, 5, 5, 8), H(5, window=[1, 50])]),
        S(["Make 9 pairs of cubes (18).", "Take away 1 pair each time.", "Say how many are left."], ["Draw a number line 0 to 20.", "Draw jumps of 2 going back from 18."],
          "“Take away 2 each time. The numbers get smaller.”", [NL(0, 20, 2, 18, 8, back=True)]),
        S(["Put a counter on 5 on a 100 square.", "Move it 5 squares each time.", "Leave a counter on each 5s number."], ["Color the 5s.", "See 2 columns: the 5 column and the 10 column."],
          "“The 5s make 2 columns.”", [H(5, window=[1, 50])]),
    ],
    "youdo": [
        S(["Put 2 counters on each of 7 plates.", "Touch each plate: 2, 4, 6 ... 14."], ["Draw 7 pairs of dots.", "Write the count under each pair."],
          "“Each plate is 2 more. 14.”", [{"k": "equalgroups", "groups": 7, "each": 2, "total": 14}, NL(0, 14, 2, 0, 7)]),
        S(["Put counters on 0, 2, 8 and 12 on a number track.", "Jump in 2s to find the gaps."], ["Draw jumps of 2 from 0 to 12.", "Write the missing numbers."],
          "“2 more than 2 is 4. 2 more than 8 is 10.”", [NL(0, 12, 2, 0, 6), {"k": "numbertrack", "from": 0, "to": 12, "hide": [4, 6, 10]}]),
        S(["Make plates of 5 counters to 45.", "Count in 5s from 20."], ["Draw jumps of 5 from 20 to 45.", "Write the missing numbers."],
          "“After 25 comes 30, then 35.”", [NL(20, 45, 5, 20, 5), H(5, window=[11, 50])]),
        S(["Lay 3 rods, then add 1 rod at a time.", "Count in 10s to 90."], ["Draw jumps of 10 from 30 to 90.", "Write 50, 60, 80."],
          "“1 more rod is 10 more: 50, 60.”", [NL(30, 90, 10, 30, 6), {"k": "bundles", "tens": 3, "ones": 0}]),
        S(["Start with 11 plates of 5 (55).", "Take away 1 plate each time."], ["Draw jumps of 5 back from 55.", "Write 45, 40, 30."],
          "“Back means take away 5: 50, 45, 40.”", [NL(30, 55, 5, 55, 5, back=True)]),
        S(["Put counters on the 2s on a 100 square.", "Is there a counter on 9? On 26?"], ["Color the 2s and the 5s.", "Circle the numbers not colored."],
          "“9 is not in the 2s. 26 is not in the 5s.”", [H(2, window=[1, 10]), H(5, window=[11, 40])]),
        S(["Build 37 with 3 rods and 7 cubes.", "Add a rod each time: 47, 57, 67.", "Build 37 again. Take a rod away each time: 27, 17, 7."], ["On a 100 square, move down 1 row for 10 more.", "Move up 1 row for 10 less."],
          "“10 more: 1 more ten. The ones stay 7.”", [{"k": "hundred", "shade": [7, 17, 27, 37, 47, 57, 67]}, {"k": "bundles", "tens": 3, "ones": 7}]),
        S(["Count in 5s with counters on a 100 square: 25, 30, 35.", "Look for a counter on 32."], ["Color the 5s to 40.", "Is 32 colored?"],
          "“5s end in 5 or 0. 32 ends in 2, so Mariam does not say it.”", [H(5, window=[21, 40])]),
    ],
    "exit": [
        S(["Make plates of 5 counters.", "Count in 5s from 60."], ["Draw jumps of 5 from 60 to 85."], "“70, 75, 80, 85.”", [NL(60, 85, 5, 60, 5)]),
        S(["Build 82 with 8 rods and 2 cubes.", "Take 1 rod away each time."], ["On a 100 square, move up 1 row each time."],
          "“10 less: 1 ten less. The ones stay 2.”", [{"k": "hundred", "shade": [52, 62, 72, 82]}, {"k": "bundles", "tens": 8, "ones": 2}]),
    ],
})

L["warm4_guides"] = [
    _gd0(intro="In this box we take 7 from 10.", steps=["Show 10 in a ten frame.", "Take away 7.", "Count what is left: 3."],
         point="7 and 3 make 10, so 10 take away 7 leaves 3.", ell="Frame: “10 − 7 = 3.”", tier2="Give a ten frame and 10 counters.",
         watch="Writing 17. Response: “Take away makes it smaller.”", tools=[{"k": "tenframe", "count": 10}],
         support=S(["Put 10 counters in a ten frame.", "Take 7 out.", "Count the counters left: 3."], ["Draw 10 dots.", "Cross out 7."],
                   "“7 and 3 make 10. 10 − 7 = 3.”", [{"k": "tenframe", "count": 10}])),
    _gd0(intro="In this box we find the shape with 6 sides.", steps=["Count the sides of each shape.", "Find 6.", "Circle the hexagon."],
         point="A hexagon has 6 straight sides; we count each side once.", ell="Frame: “The hexagon has 6 sides.”", tier2="Give paper shapes to touch.",
         watch="Circling the square. Response: “Count the sides.”", tools=[{"k": "shapes2d", "shapes": ["square", "hexagon", "triangle"], "show": ["sides"]}],
         support=S(["Make each shape with straws.", "Count the straws: 4, 6, 3."], ["Number the sides of each shape."],
                   "“1, 2, 3, 4, 5, 6 sides: hexagon.”", [{"k": "shapes2d", "shapes": ["square", "hexagon", "triangle"], "show": ["sides"]}])),
    _gd0(intro="In this box we compare 46 and 64.", steps=["Look at the tens.", "46 has 4 tens, 64 has 6 tens.", "Circle 64."],
         point="Tens are worth more than ones, so the number with more tens is greater.", ell="Frame: “64 is greater than 46.”", tier2="Build both with rods and cubes.",
         watch="Circling 46 because 6 ones. Response: “Compare the tens first.”", tools=[{"k": "compare", "a": 46, "b": 64}],
         support=S(["Build 46 and 64 with rods and cubes.", "Line up the rods.", "64 has 2 more rods."], ["Draw both as tens and ones."],
                   "“6 tens is more than 4 tens.”", [{"k": "bundles", "tens": 6, "ones": 4}, {"k": "compare", "a": 46, "b": 64}])),
    _gd0(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10, 20, 30.", "Count on the ones to 35.", "Write 35."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “3 tens and 5 ones is 35.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10, 20.”",
        tools=[{"k": "bundles", "tens": 3, "ones": 5}]),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[10, 3, "−7"]]}, {"k": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}],
        [{"k": "shapes2d", "shapes": ["square", "hexagon", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "hexagon", "triangle"]}],
        [{"k": "compare", "a": 46, "b": 64}, {"k": "bundles", "tens": 6, "ones": 4}, {"k": "base10", "a": 46, "b": 64, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 5}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 35}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 5, "marks": [0], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}],
        [{"k": "numberline", "from": 84, "to": 92, "marks": [86, 88, 89]}, {"k": "numbertrack", "from": 84, "to": 92, "hide": [88, 89], "marker": 86}],
        [{"k": "equalgroups", "groups": 3, "each": 2, "total": 6, "item": "counters"}, {"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "array", "rows": 3, "cols": 2}],
    ],
    "ido": [
        [{"k": "numberline", "from": 0, "to": 16, "step": 1, "marks": [0], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"]]}, {"k": "rekenrek", "beads": 20, "show": 10}, {"k": "numbertrack", "from": 0, "to": 16, "marker": 0}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 5, "marks": [0], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [0], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}, {"k": "hundred", "end": 100, "shade": [0]}, {"k": "countingstick", "step": 10, "from": 0}],
    ],
    "wedo": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [4], "jumps": [[4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}, {"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "countingstick", "step": 2, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 45, "step": 5, "marks": [5], "jumps": [[5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 50]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [18], "jumps": [[18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"], [10, 8, "−2"], [8, 6, "−2"], [6, 4, "−2"], [4, 2, "−2"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 18}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}, {"k": "hundred", "multiples": 5, "window": [1, 50]}, {"k": "countingstick", "step": 5, "from": 0}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 14, "step": 1, "marks": [0], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"]]}, {"k": "equalgroups", "groups": 7, "each": 2, "total": 14}, {"k": "numbertrack", "from": 0, "to": 14, "marker": 0}],
        [{"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [0], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}, {"k": "numbertrack", "from": 0, "to": 12, "hide": [4, 6, 10]}],
        [{"k": "numberline", "from": 20, "to": 45, "step": 5, "marks": [20], "jumps": [[20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [11, 50]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "numberline", "from": 30, "to": 90, "step": 10, "marks": [30], "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"]]}, {"k": "hundred", "end": 100, "shade": [30]}, {"k": "countingstick", "step": 10, "from": 0}],
        [{"k": "numberline", "from": 30, "to": 55, "step": 5, "marks": [55], "jumps": [[55, 50, "−5"], [50, 45, "−5"], [45, 40, "−5"], [40, 35, "−5"], [35, 30, "−5"]]}, {"k": "hundred", "end": 100, "shade": [55]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "numberline", "from": 0, "to": 10, "step": 1, "labels": "ends"}, {"k": "hundred", "multiples": 2, "window": [1, 10]}, {"k": "countingstick", "step": 2, "from": 0}],
        [{"k": "hundred", "shade": [7, 17, 27, 37, 47, 57, 67]}, {"k": "bundles", "tens": 3, "ones": 7}, {"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}],
        [{"k": "numberline", "from": 20, "to": 40, "step": 1, "labels": "ends"}, {"k": "hundred", "multiples": 5, "window": [21, 40]}, {"k": "countingstick", "step": 5, "from": 0}],
    ],
    "exit": [
        [{"k": "numberline", "from": 60, "to": 85, "step": 5, "marks": [60], "jumps": [[60, 65, "+5"], [65, 70, "+5"], [70, 75, "+5"], [75, 80, "+5"], [80, 85, "+5"]]}, {"k": "hundred", "end": 100, "shade": [60]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "hundred", "shade": [52, 62, 72, 82]}, {"k": "bundles", "tens": 8, "ones": 2}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "dotcards", "n": 10, "layout": "frame"}),
        ({"k": "shapes2d", "shapes": ["square", "hexagon", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "base10", "a": 46, "b": 64, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 4}),
        None,
    ],
    "prereq": [
        ({"k": "sharemat", "total": 20, "groups": 4, "mode": "share"}, {"k": "equalgroups", "groups": 4, "each": 5, "total": 20}),
        ({"k": "numbertrack", "from": 84, "to": 92, "hide": [88, 89], "marker": 86}, {"k": "numberline", "from": 84, "to": 92, "marks": [86, 88, 89]}),
        ({"k": "sharemat", "total": 6, "groups": 3, "mode": "share"}, {"k": "counters", "n": 6, "rows": 5}),
    ],
    "ido": [
        ({"k": "numberline", "from": 0, "to": 16, "step": 1, "marks": [0], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"]]}, {"k": "rekenrek", "beads": 20, "show": 10}),
        ({"k": "sharemat", "total": 30, "groups": 6, "mode": "share"}, {"k": "equalgroups", "groups": 6, "each": 5, "total": 30}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "marks": [0], "jumps": [[0, 10, "+10"], [10, 20, "+10"], [20, 30, "+10"], [30, 40, "+10"], [40, 50, "+10"]]}),
    ],
    "wedo": [
        ({"k": "hundred", "multiples": 2, "window": [1, 20]}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [4], "jumps": [[4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"], [12, 14, "+2"], [14, 16, "+2"], [16, 18, "+2"], [18, 20, "+2"]]}),
        ({"k": "numberline", "from": 0, "to": 45, "step": 5, "marks": [5], "jumps": [[5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"]]}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}),
        ({"k": "numberline", "from": 0, "to": 20, "step": 1, "marks": [18], "jumps": [[18, 16, "−2"], [16, 14, "−2"], [14, 12, "−2"], [12, 10, "−2"], [10, 8, "−2"], [8, 6, "−2"], [6, 4, "−2"], [4, 2, "−2"]]}, {"k": "numbertrack", "from": 0, "to": 20, "marker": 18}),
        ({"k": "hundred", "multiples": 5, "window": [1, 50]}, {"k": "countingstick", "step": 5, "from": 0}),
    ],
    "youdo": [
        ({"k": "sharemat", "total": 14, "groups": 7, "mode": "share"}, {"k": "counters", "n": 14, "rows": 5}),
        ({"k": "numbertrack", "from": 0, "to": 12, "hide": [4, 6, 10]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "marks": [0], "jumps": [[0, 2, "+2"], [2, 4, "+2"], [4, 6, "+2"], [6, 8, "+2"], [8, 10, "+2"], [10, 12, "+2"]]}),
        ({"k": "numberline", "from": 20, "to": 45, "step": 5, "marks": [20], "jumps": [[20, 25, "+5"], [25, 30, "+5"], [30, 35, "+5"], [35, 40, "+5"], [40, 45, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [11, 50]}),
        ({"k": "numberline", "from": 30, "to": 90, "step": 10, "marks": [30], "jumps": [[30, 40, "+10"], [40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"], [70, 80, "+10"], [80, 90, "+10"]]}, {"k": "bundles", "tens": 3, "ones": 0}),
        ({"k": "numberline", "from": 30, "to": 55, "step": 5, "marks": [55], "jumps": [[55, 50, "−5"], [50, 45, "−5"], [45, 40, "−5"], [40, 35, "−5"], [35, 30, "−5"]]}, {"k": "countingstick", "step": 5, "from": 0}),
        ({"k": "hundred", "multiples": 2, "window": [1, 10]}, {"k": "hundred", "multiples": 5, "window": [11, 40]}),
        ({"k": "base10", "a": 37, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [7, 17, 27, 37, 47, 57, 67]}),
        ({"k": "hundred", "multiples": 5, "window": [21, 40]}, {"k": "countingstick", "step": 5, "from": 0}),
    ],
    "exit": [
        ({"k": "numberline", "from": 60, "to": 85, "step": 5, "marks": [60], "jumps": [[60, 65, "+5"], [65, 70, "+5"], [70, 75, "+5"], [75, 80, "+5"], [80, 85, "+5"]]}, {"k": "countingstick", "step": 5, "from": 0}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "shade": [52, 62, 72, 82]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 10 − 7 on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='point', prompt='Point to the shape with 6 sides.', at='middle', correct_when='Points to the hexagon (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'hexagon', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[46, 64], answer=64, correct_when='Points to or taps 64: 64', tool={'k': 'compare', 'a': 46, 'b': 64}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[34, 35, 36], answer=35, correct_when='Shows 35 (the number cards): 35', tool={'k': 'bundles', 'tens': 3, 'ones': 5}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[15, 20, 25], answer=20, correct_when='Shows 20 (the number cards): 20', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 5, 'marks': [0], 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [87, 88, 89], 'answer': 88, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [88, 89, 90], 'answer': 89, 'card': 'number'}], correct_when='Says 88 and 89 (or holds up the cards): 88, 89', tool={'k': 'numberline', 'from': 84, 'to': 92, 'marks': [86, 88, 89]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many counters on each plate on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'equalgroups', 'groups': 3, 'each': 2, 'total': 6, 'item': 'counters'}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 12 and 14 (or holds up the cards): 12, 14', tool={'k': 'numberline', 'from': 0, 'to': 16, 'step': 1, 'marks': [0], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 15, 20, 25 and 30 (or holds up the cards): 15, 20, 25, 30', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'marks': [0], 'jumps': [[0, 5, '+5'], [5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 30, 40 and 50 (or holds up the cards): 30, 40, 50', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'marks': [0], 'jumps': [[0, 10, '+10'], [10, 20, '+10'], [20, 30, '+10'], [30, 40, '+10'], [40, 50, '+10']]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [15, 16, 17], 'answer': 16, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [17, 18, 19], 'answer': 18, 'card': 'number'}], correct_when='Says 8, 10, 12, 14, 16, 18 (or holds up the cards): 8, 10, 12, 14, 16, 18', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'marks': [4], 'jumps': [[4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2'], [14, 16, '+2'], [16, 18, '+2'], [18, 20, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [14, 15, 16], 'answer': 15, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}], correct_when='Says 15, 20, 25, 30, 35, 40 (or holds up the cards): 15, 20, 25, 30, 35, 40', tool={'k': 'numberline', 'from': 0, 'to': 45, 'step': 5, 'marks': [5], 'jumps': [[5, 10, '+5'], [10, 15, '+5'], [15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 5th missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 6th missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}], correct_when='Says 14, 12, 10, 8, 6, 4 (or holds up the cards): 14, 12, 10, 8, 6, 4', tool={'k': 'numberline', 'from': 0, 'to': 20, 'step': 1, 'marks': [18], 'jumps': [[18, 16, '−2'], [16, 14, '−2'], [14, 12, '−2'], [12, 10, '−2'], [10, 8, '−2'], [8, 6, '−2'], [6, 4, '−2'], [4, 2, '−2']]}),
        dict(mode='build', prompt='Use a counter on the number line to show the numbers you say when you count in 5s.', correct_when='Builds it: 5, 10, 15, 20, 25, 30, 35, 40, 45, 50', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'ends'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}, {'prompt': 'Show the 4th missing number.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}], correct_when='Says 6, 8, 10, 12 and 14 (or holds up the cards): 6, 8, 10, 12, 14', tool={'k': 'numberline', 'from': 0, 'to': 14, 'step': 1, 'marks': [0], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2'], [12, 14, '+2']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': 'Show the 3rd missing number.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 4, 6 and 10 (or holds up the cards): 4, 6, 10', tool={'k': 'numberline', 'from': 0, 'to': 12, 'step': 1, 'marks': [0], 'jumps': [[0, 2, '+2'], [2, 4, '+2'], [4, 6, '+2'], [6, 8, '+2'], [8, 10, '+2'], [10, 12, '+2']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}], correct_when='Says 30, 35 and 45 (or holds up the cards): 30, 35, 45', tool={'k': 'numberline', 'from': 20, 'to': 45, 'step': 5, 'marks': [20], 'jumps': [[20, 25, '+5'], [25, 30, '+5'], [30, 35, '+5'], [35, 40, '+5'], [40, 45, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 50, 60 and 80 (or holds up the cards): 50, 60, 80', tool={'k': 'numberline', 'from': 30, 'to': 90, 'step': 10, 'marks': [30], 'jumps': [[30, 40, '+10'], [40, 50, '+10'], [50, 60, '+10'], [60, 70, '+10'], [70, 80, '+10'], [80, 90, '+10']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 45, 40 and 30 (or holds up the cards): 45, 40, 30', tool={'k': 'numberline', 'from': 30, 'to': 55, 'step': 5, 'marks': [55], 'jumps': [[55, 50, '−5'], [50, 45, '−5'], [45, 40, '−5'], [40, 35, '−5'], [35, 30, '−5']]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}, {'prompt': 'Show the 2nd missing number.', 'choices': [25, 26, 27], 'answer': 26, 'card': 'number'}], correct_when='Says 9 and 26 (or holds up the cards): 9 · 26', tool={'k': 'numberline', 'from': 0, 'to': 10, 'step': 1, 'labels': 'ends'}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [46, 47, 48], 'answer': 47, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [66, 67, 68], 'answer': 67, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [26, 27, 28], 'answer': 27, 'card': 'number'}, {'prompt': 'Show the 5th missing number.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}, {'prompt': 'Show the 6th missing number.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 47, 57, 67 · 27, 17, 7 (or holds up the cards): 47, 57, 67 · 27, 17, 7', tool={'k': 'hundred', 'shade': [7, 17, 27, 37, 47, 57, 67]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no.', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Counting in 5s from 0, every number ends in 5 or 0. 32 ends in 2.', tool={'k': 'numberline', 'from': 20, 'to': 40, 'step': 1, 'labels': 'ends'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [74, 75, 76], 'answer': 75, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}], correct_when='Says 75 and 80 (or holds up the cards): 75, 80', tool={'k': 'numberline', 'from': 60, 'to': 85, 'step': 5, 'marks': [60], 'jumps': [[60, 65, '+5'], [65, 70, '+5'], [70, 75, '+5'], [75, 80, '+5'], [80, 85, '+5']]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [71, 72, 73], 'answer': 72, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [61, 62, 63], 'answer': 62, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [51, 52, 53], 'answer': 52, 'card': 'number'}], correct_when='Says 72, 62 and 52 (or holds up the cards): 72, 62, 52', tool={'k': 'hundred', 'shade': [52, 62, 72, 82]}),
    ],
})


# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/REPORT.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402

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



def _cnt(step, n, total=None):
    """count n groups of step: best tools, support tools and No writing way (the last count is the answer)."""
    total = total or step * n
    nlt = NL(0, total, step, 0, n)
    return dict(best=[nlt, {"k": "equalgroups", "groups": n, "each": step, "total": total}, {"k": "countingstick", "step": step, "from": 0}],
                tools=({"k": "equalgroups", "groups": n, "each": step, "total": total}, nlt),
                nopencil=dict(mode='hold_up', card='number', prompt='Show the last number with your number cards.', choices=[total - 1, total, total + step],
                              answer=total, correct_when=f'Shows {total} (the number cards): {total}', tool=nlt))


# decision 7: a partly worked We Do 1 (the I Do 1 type): the towers are counted in 2s to 10; students count the last tower
add_problem(L, "wedo", dict(prompt="Count the cubes in 2s.", svg=_over(cube_towers(2, 6, s=20, nums=False), trk([2, 4, 6, 8, 10, None], **T)), a="12",
                            notes="Partly worked: the first 5 towers are counted (2, 4, 6, 8, 10). Students count the last tower and write 12."),
            dict(intro="In this problem we finish the last step.", point="The first 5 towers are counted in 2s: 2, 4, 6, 8, 10. The last tower has 2 more: 12.",
                 steps=["Read the done numbers together, a finger on each tower: 2, 4, 6, 8, 10.", "Touch the last tower: 2 more.", "Students write 12."],
                 say="“The towers are counted to 10. Touch the last tower. 2 more than 10 is ___?”", student="“2, 4, 6, 8, 10, 12.”",
                 ell="Clap on each number.", tier2="Build the towers with real cubes.", watch="Writing 11. Response: “Each tower has 2 more. Add 2, not 1.”",
                 stuck="Reteach the prerequisite: count in 2s with pairs. Put out pairs of cubes and say only the totals: 2, 4, 6.",
                 tools=[NL(0, 12, 2, 0, 6), {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}]),
            S(["Build towers of 2, 4, 6, 8, 10 and 12 cubes.", "Say the count for the first 5 towers.", "The last tower has 2 more: 12."],
              ["Draw the towers as bars.", "Write 2, 4, 6, 8, 10 under them. Write the last one."], "“10, then 2 more is 12.”",
              [NL(0, 12, 2, 0, 6), {"k": "rekenrek", "beads": 20, "show": 12}]),
            at=0, **_cnt(2, 6))
# decision 7: 3 ★ "Count the ... in 2s / 5s / 10s." picture problems in a row (the I Do type); the tracks follow
for _pr, _sv, _tr, _a, _st, _n, _at, _what in (
        ("Count the counters in 5s.", groups(4, 5), [5, 10, None, None], "15, 20", 5, 4, 1, "plate"),
        ("Count the rods in 10s.", b10(60), [10, 20, None, None, None, None], "30, 40, 50, 60", 10, 6, 2, "rod")):
    _cs = ", ".join(str(_st * (i + 1)) for i in range(_n))
    add_problem(L, "youdo", dict(stars=1, prompt=_pr, svg=_sv, work=f'<div class="vis">{trk(_tr, **T)}</div>', a=_a),
                dict(intro=f"In this problem we count the {_what}s in {_st}s.", point=f"★ Each {_what} is {_st}. Count in {_st}s: {_cs}.",
                     steps=[f"Each {_what} is {_st}.", f"Touch each {_what} and count in {_st}s: {_cs}.", f"Write {_a}."],
                     tell=f"“Add {_st} each time.”", ell=f"Frame: “I count in {_st}s.”", tier2=f"Touch each {_what} as you count.",
                     watch=f"Counting each one in 1s. Response: “Say only the {_what} totals.”",
                     stuck=f"Reteach the prerequisite: count in {_st}s with objects. " + ("Hold up a hand of 5 for each plate: 5, 10, 15." if _st == 5 else "Lay rods one at a time: 10, 20, 30."),
                     tools=[NL(0, _st * _n, _st, 0, _n)]),
                S([f"Put out {_n} {_what}s of {_st}." if _st == 5 else f"Lay {_n} ten rods in a row.", f"Touch each one and count in {_st}s: {_cs}."],
                  [f"Draw jumps of {_st} on a number line.", "Write the numbers on top."], f"“Each {_what} is {_st}. {_cs}.”",
                  [{"k": "equalgroups", "groups": _n, "each": _st, "total": _st * _n}, NL(0, _st * _n, _st, 0, _n)]),
                at=_at, **_cnt(_st, _n))
_2 = "Reteach the prerequisite: count in 2s with pairs of cubes. Say only the totals: 2, 4, 6."
_5 = "Reteach the prerequisite: count in 5s with hands. Hold up a hand for each 5: 5, 10, 15."
_10 = "Reteach the prerequisite: count in 10s with rods: 10, 20, 30."
_B = "Reteach the prerequisite: count back in 1s on a number track, then jump back in the same jumps."
fill_teacher(L, {
    "prereq": [(None, _5), (None, None), (None, "Reteach the prerequisite: equal groups. Put 2 counters on each plate and count one plate.")],
    "ido": [(None, _2), (None, _5), (None, _10)],
    "wedo": [(None, None), (None, _2), (None, _5), (None, _B), (None, _5)],
    "youdo": [(None, _2), (None, None), (None, None), (None, _2), (None, _5), (None, _10), (None, _B), (None, "Reteach the prerequisite: say the 2s and the 5s on a hundred square and listen for the odd one."),
              (None, "Reteach the prerequisite: 10 more and 10 less on a hundred square: down 1 row, up 1 row."), (None, _5)],
    "exit": [("“Read it yourself. Add 5 each time.”", _5), ("“Read it yourself. Take away 10 each time.”", "Reteach the prerequisite: 10 less on a hundred square: up 1 row.")],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ counting pictures (2s, 5s, 10s)
for _p in L["wedo"][2:]: _p["extra"] = True        # taught on the slides; on the Extra Practice sheet, so the ★ block fits
