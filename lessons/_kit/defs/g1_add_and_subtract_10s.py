"""G1 · Add and subtract 10s.
Sources: WRM Y2 Autumn Block 2 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: packs of 10, base 10 in a
Tens / Ones chart (only the tens change), and number lines with jumps of 10."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, ns, eq, fit, jumps


def _col(a, op, b, fs=56):
    """a column sum: a on top, the sign and b below, a line, then a landscape answer box wide enough for 2 digits."""
    cw = fs * 0.62
    xr = 66 + cw * 2.2
    y1, y2 = fs + 6, 2 * fs + 22
    ly = y2 + 18
    bw, bh = fs * 1.6, fs * 1.1
    t = lambda v, y: f'<text x="{xr:.0f}" y="{y}" {_F} font-size="{fs}" font-weight="700" text-anchor="end">{v}</text>'
    body = t(a, y1) + t(b, y2) + f'<text x="10" y="{y2}" {_F} font-size="{fs}" font-weight="700">{op}</text>'
    body += f'<line x1="6" y1="{ly}" x2="{xr + 10:.0f}" y2="{ly}" stroke="#222" stroke-width="4" stroke-linecap="round"/>'
    body += f'<rect x="{xr - bw + 8:.0f}" y="{ly + 10}" width="{bw:.0f}" height="{bh:.0f}" rx="6" fill="white" stroke="#222" stroke-width="2.6"/>'
    return svg._svg(round(xr + 18), round(ly + 16 + bh), body)


def cols(*sums, gap=70):
    """column sums side by side, to write the answers in (the CCSS test format: 60 − 40 in a column)."""
    return svg.side_by_side(*[_col(*t) for t in sums], gap=gap).replace('<svg ', '<svg data-write="1" ', 1)


_F = 'font-family="Andika, sans-serif"'


def shape_key():
    """triangle = 30, circle = 10, square = 40"""
    body = (f'<polygon points="30,8 54,50 6,50" fill="#fde2a8" stroke="#222" stroke-width="3"/>'
            f'<text x="64" y="40" {_F} font-size="26">= 30</text>'
            f'<circle cx="174" cy="30" r="22" fill="#cfe3f7" stroke="#222" stroke-width="3"/>'
            f'<text x="204" y="40" {_F} font-size="26">= 10</text>'
            f'<rect x="292" y="8" width="44" height="44" fill="#cdeac0" stroke="#222" stroke-width="3"/>'
            f'<text x="346" y="40" {_F} font-size="26">= 40</text>')
    return svg._svg(420, 58, body)


def track_w(cells):
    return svg.track(cells, w=54, h=48).replace('<svg ', '<svg data-write="1" ', 1)


L = dict(
    id="G1_Add_and_subtract_10s", warm_h=30, check_h=46,
    tools=["rod", "cube", "pvchart", "numberline", "hundred"],
    grade="Grade 1",
    title="Add and subtract 10s",
    ican="I can add and subtract 10s. The ones stay the same.",
    ccss="1.NBT.C.4, 1.NBT.C.6",
    wrm="WRM Year 2 · Autumn Block 2 · Step 14",
    warm_domains=["Data", "Add", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'Class vote. How many ✗? {SBOX}<p class="big">✗ ✓ ✗ ✓ ✗ ✓ ✓ ✗</p>', a="4", slide="Class vote. How many ✗? ✗ ✓ ✗ ✓ ✗ ✓ ✓ ✗"),
             high=dict(q=f'Which has fewer votes, ✓ or ✗? {SBOX}<p class="big">✓ ✗ ✓ ✓ ✗ ✓ ✓ ✗ ✗</p>', a="✗ (4 ✗, 5 ✓)", slide="Which has fewer votes, ✓ or ✗? ✓ ✗ ✓ ✓ ✗ ✓ ✓ ✗ ✗")),
        dict(low=dict(q=f'<p class="big">9 + 2 = {SBOX}</p>', a="11", slide="9 + 2 = ___"),
             high=dict(q=f'<p class="big">7 + 8 = {SBOX}</p>', a="15", slide="7 + 8 = ___")),
        dict(low=dict(q=f'Which is <b>longer</b>?{choices(["a bus", "a bike"])}', a="a bus", slide="Which is longer: a bus or a bike?"),
             high=dict(q=f'Omar is shorter than Mona. Mona is shorter than Ali. Who is the <b>shortest</b>?{choices(["Omar", "Mona", "Ali"])}', a="Omar", slide="Omar is shorter than Mona. Mona is shorter than Ali. Who is the shortest?")),
        dict(low=dict(q=f'<div class="vis">{svg.triangle()}</div> A triangle has {SBOX} corners.', a="3", slide="A triangle has ___ corners."),
             high=dict(q=f'A hexagon has {SBOX} corners.', a="6", slide="A hexagon has ___ corners.")),
    ],
    prereq=[
        dict(q=f'Circle the answer.<p class="big">6 − 3</p>{choices([2, 3, 9])}', a="3", slide="6 − 3: circle 2, 3 or 9."),
        dict(q=f'Write the number. <div class="vis">{svg.packs(5, 0)}</div> {SBOX}', a="50", slide="Write the number. (5 packs of 10)"),
        dict(q=f'Circle 10 less than 76.{choices([66, 75, 86])}', a="66", slide="10 less than 76: circle 66, 75 or 86."),
    ],
    intro=dict(
        vocab=[("add 20", "add 2 tens"), ("subtract 30", "take away 3 tens"), ("stays the same", "does not change")],
        svg=jumps(42, 2, 10, unit=70),
        rule="To add 20, add 2 tens. To subtract 30, take away 3 tens. The ones stay the same.",
        stem="To add ___, I add ___ tens. The ones stay the same.",
    ),
    ido=[
        dict(prompt="Alex has 4 packs of 10 balloons. Alex buys 2 more packs. Then Alex uses 3 packs. 1. Find how many now. 2. Find how many are left.", svg=svg.packs(4, 0, per_row=2),
             work=True, a="40 + 20 = 60 · 60 − 30 = 30",
             notes="SAY: '4 packs is 40. Alex buys 2 more packs: 4 tens + 2 tens = 6 tens, 60.' 'Alex uses 3 packs: 6 tens − 3 tens = 3 tens, 30.' ASK: 'What do you notice?' Write 4 + 2 = 6 and 6 − 3 = 3 beside them: 'The same facts, but with tens.'"),
        dict(prompt="Use base 10. Find 20 more than 42.", svg=fit(to_chart([(4, 2), (2, 0)], s=14, cs=22), 330),
             work=eq("42 + 20 = {B}"), a="6 tens and 2 ones · 42 + 20 = 62",
             notes="SAY: 'Ron says: I need to add 2 tens.' Add 2 rods. '6 tens and 2 ones. 62.' ASK: 'What happened to the tens? What happened to the ones?' (the tens went up by 2, the ones stayed the same)."),
        dict(prompt="Use base 10. Find 20 less than 42.", svg=fit(to_chart([(4, 2)], cross=[(2, 0)], s=14, cs=22), 330),
             work=eq("42 − 20 = {B}"), a="take away 2 tens · 42 − 20 = 22",
             notes="THINK ALOUD: 'To subtract 20, I take away 2 tens.' Cross out 2 rods. '2 tens and 2 ones is 22. The 2 ones did not change.' Watch for 42 − 20 = 40 (took 2 ones)."),
    ],
    wedo=[
        dict(prompt="Find both answers. Explain why they are the same.", svg=fit(to_chart([(9, 3)], cross=[(3, 0)], s=14, cs=22), 330),
             work=eq("93 − 30 = {B}") + eq("13 + 50 = {B}"), a="63 · 63. Both end with 6 tens and 3 ones.",
             notes="ASK: 'How many tens at the end? How many ones?' Both are 6 tens and 3 ones. SAY: 'The ones never changed: 3. Only the tens moved.'"),
        dict(prompt="Jump in 10s. Find 50 more than 23.", svg=jumps(23, 5, 10, labels=False), work=ns("+", 23, 50), a="33, 43, 53, 63, 73 · 23 + 50 = 73",
             notes="SAY: '50 is 5 tens, so 5 jumps of 10.' Count the jumps together: 33, 43, 53, 63, 73. ASK: 'What stayed the same?' (the 3 ones). Show it on a hundred square too: 5 rows down."),
        dict(prompt="Subtract. Write the answer under the line.", svg=cols((60, "−", 40), (80, "−", 30)),
             a="60 − 40 = 20 · 80 − 30 = 50",
             notes="SAY: 'Tens under tens, ones under ones. Start with the ones: 0 − 0 = 0. Then the tens: 6 tens − 4 tens = 2 tens. Write 20.' Partners do 80 − 30: 0 ones, 8 − 3 = 5 tens: 50. ASK: 'Why is the ones answer 0?' (no ones to start with, none taken away)."),
        dict(prompt="Jump back in 10s. What is 87 − 30?", svg=jumps(87, 3, -10, labels=False), work=ns("−", 87, 30), a="77, 67, 57 · 87 − 30 = 57",
             notes="SAY: '30 is 3 tens, so 3 jumps back of 10.' Partners count back together: 77, 67, 57."),
    ],
    youdo=[
        dict(stars=1, prompt="Kim has 4 boxes of 10 marbles. Kim buys 3 more boxes. Write how many now.", svg=svg.packs(4, 0, "ball"),
             work=eq("40 + 30 = {B}") + eq("Kim has {B} marbles."), a="70 · 70"),
        dict(stars=1, prompt="Tom has 7 boxes of 10 marbles. Tom gives 5 boxes to Sam. How many now?", svg=svg.packs(7, 0, "ball"),
             work=eq("Tom has {B}") + eq("70 − 50 = {B}"), a="70 · 20"),
        dict(stars=1, prompt="What addition is shown?", svg=to_chart([(2, 5), (1, 0)], s=14, cs=22), work=eq("{B} + {B} = {B}"), a="25 + 10 = 35"),
        dict(stars=2, prompt="What subtraction is shown? Circle it.", svg=to_chart([(3, 4)], cross=[(1, 0)], s=14, cs=22), work=choices(["34 − 1", "34 − 10", "24 − 10"]), a="34 − 10 (= 24)"),
        dict(stars=2, prompt="Add. Write the answer under the line.", svg=cols((31, "+", 20), (17, "+", 50)), a="31 + 20 = 51 · 17 + 50 = 67"),
        dict(stars=2, prompt="Subtract. Write the answer under the line.", svg=cols((90, "−", 60), (75, "−", 30)), a="90 − 60 = 30 · 75 − 30 = 45"),
        dict(stars=3, prompt="Max has 6 stickers. Max gets 10 more every day for 8 days. How many does Max have?", svg=svg.stack(track_w(["6", "", "", "", ""]), track_w(["", "", "", ""]), gap=10).replace("<svg ", '<svg data-write="1" ', 1),
             work=eq("Max has {B} stickers."), a="16, 26, 36, 46, 56, 66, 76, 86 · 86 stickers"),
        dict(stars=3, prompt="Use the shapes. Complete.", svg=shape_key(),
             work=eq("triangle + square = {B}") + eq("triangle − circle = {B}") + eq("square − triangle = {B}"), a="70 · 20 · 10"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Add and subtract the tens.", svg=to_chart([(2, 4)], s=14, cs=22, write=True),
             work=eq("24 + 20 = {B}") + eq("57 − 20 = {B}"), a="44 · 37"),
        dict(wide=True, prompt="Circle True or False. 77 − 20 = 37 + 20", work=choices(["True", "False"]) + eq("77 − 20 = {B}") + eq("37 + 20 = {B}"),
             a="True: both are 57"),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 14 · Add and subtract 10s"
L["guide_url"] = "https://drive.google.com/file/d/1CpmjNafNR79MO3hje0zZyge2OvMiHurb/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Adding or subtracting a multiple of 10 changes only the tens: add or take away that many rods, and the ones stay the same: “To add 20, I add 2 tens. To subtract 30, I take away 3 tens.”</p>
<div class="dnm"><b>Do not miss:</b> +20 = add 2 tens, not 2 ones. The ones never change in this step.</div>
<h4>Key model</h4><p>Base 10 in a Tens / Ones chart (add or remove whole rods), then a number line or hundred square in jumps of 10.</p>
<h4>Avoid</h4><p>Crossing a 10 or exchanging. The ones never change here.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add (fluency), place value, tens and ones, subtract within 20.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Known fact: 6 − 3 = 3.</li><li>Count packs of 10: 50.</li><li>10 less than 76 is 66.</li></ul>
<div class="dnm"><b>Gate:</b> if 10 more / 10 less is not secure, teach that first. This step repeats that move several times: start by adding one rod, then two.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>add 20</b> = add 2 tens</li><li><b>subtract 30</b> = take away 3 tens</li><li><b>stays the same</b> = does not change</li></ul>
<h4>Teacher words</h4><ul><li>“Add 20 means add 2 tens.”</li><li>“Subtract 30 means take away 3 tens.”</li><li>“You know 4 + 2, so what is 40 + 20?”</li><li>“What stayed the same? What changed?”</li></ul>
<h4>Routine</h4><p>See it, touch it (move the rods), say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Recall a known fact: 4 + 2, 6 − 3.</li><li>Build a 2-digit number in base 10.</li><li>Add or remove whole rods: +20 = 2 rods.</li><li>Say what stayed the same: the ones.</li><li>Then jumps of 10 on a number line or hundred square.</li></ol>
<h4>Watch for</h4><ul><li><b>42 + 20 = 44:</b> “Add 2 ten rods, not 2 ones. 20 is 2 tens.”</li><li><b>Changes the ones:</b> point to the ones column. “Did the ones change?”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A moves the rods, partner B says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Wrong number of jumps:</b> “50 is 5 tens: 5 jumps.”</li><li><b>Jumps to the next 10 first (17 + 50 → 20…):</b> “Add 5 tens: 6 tens and 7 ones = 67.”</li></ul>
<h4>If stuck</h4><p>Add one rod at a time, saying the new number each time.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add or remove rods, ones stay the same. Leave the ★★★ packs story and shape problems until the tens are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>24 + 20 = 44 and 57 − 20 = 37. Shows: adds and subtracts multiples of 10.</li><li>77 − 20 = 37 + 20: true, both 57. Shows: reasons with tens on both sides.</li></ul>
<h4>Show call</h4><p>Show 36 in base 10. “Add 20: how many rods? Now subtract 30. Which digit never changed?” (56, then 26; the ones, 6)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“To add 20 I add 2 tens. The ones stay the same.” “4 + 2 = 6, so 40 + 20 = 60.”</p><h4>Support</h4><p>Base 10, a number line and a hundred square on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.", steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."], point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.", tier2="Read every box aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Known facts within 10.", say="“6 − 3? So what is 6 tens − 3 tens?”",
        ell="Point to “−” and say “take away”. Frame: “6 take away 3 is ___.”",
        tier2="Give 6 cubes; students take 3 away and count what is left.",
        watch="Adding (9) instead of subtracting. Response: “Point to the sign. Take away means fewer.”"),
    _gd(point="Count packs of 10 in tens.", say="“Count the packs in tens: 10, 20…”",
        ell="Pre-teach “pack of 10”. Frame: “There are ___ packs. That is ___.”",
        tier2="Students touch each pack as the class counts “10, 20, 30, 40, 50”.",
        watch="Saying 5 (counting packs as ones). Response: “Each pack is ten. Count in tens.”"),
    _gd(point="10 less: one ten fewer, the ones stay.", say="“10 less than 76? Take away 1 ten.”",
        ell="Teach “10 more” with a hand moving up, “10 less” with a hand moving down. Frame: “10 less than 76 is ___.”",
        tier2="Use a hundred square: one row up from 76. Or build 76 and take away one rod.",
        watch="Circling 86 (added 10) or 75 (took 1). Response: “10 less: take away 1 ten. The ones stay 6.”",
        stuck="Gate: if 10 more / 10 less is not secure, teach that first with one rod at a time."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Adding or subtracting tens changes only the tens. The ones stay the same.",
                       ell="Pre-teach 3 phrases only: add 20 = add 2 tens; subtract 30 = take away 3 tens; stays the same. Point to the rods you add or remove, then to the ones.",
                       student="“To add 20 I add 2 tens. The ones stay the same.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: add or remove whole rods on a Tens / Ones chart before any writing.")
for p, g in zip(L["ido"], [
    _gd(point="Use a known fact, scaled by ten.", say="“You know 4 + 2. So what is 40 + 20?”", student="“4 + 2 = 6, so 40 + 20 = 60.”",
        ell="Act it out: hold up 4 packs, add 2, take away 3. Students echo “buys 2 more” and “uses 3”.",
        tier2="Hold up the packs as you add and take away.",
        watch="Writing 4 + 2 = 6 as the answer. Response: “Each pack is 10. 4 tens and 2 tens is 6 tens: 60.”"),
    _gd(point="+20 = add 2 ten rods.", say="“Add 20 means add 2 tens. How many rods?”", student="“To add 20 I add 2 tens. 62.”",
        ell="Point to the Tens column and the Ones column; students say “tens” and “ones” as you point.",
        tier2="Students add 2 real rods to 42 on their own chart, then count the tens.",
        watch="42 + 20 = 44 (added 2 ones). Response: “20 is 2 tens. Add 2 rods, not 2 cubes.”"),
    _gd(point="−20 = take away 2 ten rods; the ones stay.", say="“To subtract 20, how many tens do I take away?”", student="“The tens change; the ones stay the same.”",
        ell="Gesture “take away” by lifting rods off. Frame: “To subtract 20, I take away ___ tens.”",
        tier2="Students build 42, physically remove 2 rods, then cover the ones with a hand to show they did not move.",
        watch="42 − 20 = 40 (took 2 ones). Response: “Point to the ones. Did we take any cubes?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Different calculations can land on the same number.", say="“How many tens at the end? How many ones?”",
        ell="Partners: one builds 93 − 30, one builds 13 + 50; compare. Frame: “Both are ___ tens and ___ ones.”",
        tier2="Build both with rods side by side so students can see 6 rods and 3 cubes in each.",
        watch="Thinking different sums must have different answers. Response: “Count the rods and cubes in each. Same?”",
        reveals="Uses tens to reason instead of counting in ones."),
    _gd(point="Jumps of 10 on a number line.", say="“50 is how many tens? How many jumps?”",
        ell="Teach “jump” with a hand hop. Students count the jumps aloud: “33, 43, 53, 63, 73”.",
        tier2="Point to each jump as the class counts.",
        watch="Making 50 jumps of 1 or 4 jumps. Response: “50 is 5 tens. Hold up 5 fingers, one per jump.”"),
    _gd(point="Column subtraction of tens: tens under tens, ones under ones. 6 tens take away 4 tens is 2 tens, so 60 − 40 = 20, the same as 6 − 4 = 2 with tens.",
        say="“Ones first: 0 − 0 = 0. Tens: 6 tens − 4 tens = 2 tens.”", student="“6 tens take away 4 tens is 2 tens. 60 − 40 = 20.”",
        ell="Pre-teach “column” and “line”: point down the tens column, then the ones column. Frame: “___ tens take away ___ tens is ___ tens.”",
        tier2="Build 60 with 6 rods; take 4 rods away; then write the column. Cover the ones column with a card for the tens step.",
        watch="Writing 2 (forgets the 0 ones) or 02. Response: “The 2 is in the tens. Write 0 in the ones: 20.”"),
    _gd(point="Jump back in 10s to subtract tens.", say="“30 is 3 tens. 3 jumps back.”",
        ell="Teach “jump back” with a hand hop to the left. Partners count back together: “77, 67, 57.”",
        tier2="Use a hundred square: move up 3 rows from 87, saying each number.",
        watch="Jumping forwards (117). Response: “Subtract means back. Which way is back on the line?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Packs of 10: add 3 tens.",
        steps="1. Count the packs in tens: “10, 20, 30, 40.” 2. Add 3 more packs: “50, 60, 70.” 3. Write the total.",
        tell="“Each box has 10. Count in tens, not ones.”",
        ell="Point to “buys” and say “gets more”. Frame: “Kim has ___. 40 + 30 = ___.”",
        tier2="Count the packs in tens, then 3 more.",
        watch="Writing 7 (counting boxes as ones). Response: “Each box is 10. 7 boxes is 7 tens: 70.”"),
    _gd(point="Packs of 10: take away 5 tens.",
        steps="1. Count the packs in tens: 70. 2. Cross out 5 packs. 3. Count the packs left in tens: 20.",
        tell="“Gives means take away. Take away whole boxes of 10.”",
        ell="Act out “gives” by handing something away. Frame: “Tom has ___. 70 − 50 = ___.”",
        tier2="Students cross out 5 packs on the picture, then count the rest in tens.",
        watch="Taking away 5 marbles (65). Response: “Tom gives 5 boxes. 5 boxes is 5 tens.”"),
    _gd(point="Read the addition from base 10.",
        steps="1. Read the first number: 2 tens 5 ones, 25. 2. Read what is added: 1 ten, 10. 3. Count the total: 35.",
        tell="“Look at what is added. Is it a rod or cubes?”",
        ell="Point to the two parts. Frame: “___ add ___ equals ___.”",
        tier2="Cover the added rod first, read 25, then uncover and say “add 10”.",
        watch="Writing 25 + 1 instead of 25 + 10. Response: “A rod is worth 10, so we add 10.”"),
    _gd(point="★★ Read the subtraction from the crossed-out rod.",
        steps="1. Read the whole number: 34. 2. Look at what is crossed out: 1 ten, so 10. 3. Circle 34 − 10. Count what is left: 24.",
        tell="“The crossed-out rod is what we take away. It is worth 10.”",
        ell="Teach “crossed out” by drawing a line through a rod. Frame: “___ take away ___ equals ___.”",
        tier2="Build 34 with real rods and cubes and remove one rod.",
        watch="Circling 34 − 1. Response: “Is that a cube or a rod? A rod is 10.”"),
    _gd(point="★★ Column addition of tens: 0 ones are added, so the ones digit stays; only the tens digit grows.",
        steps="1. Ones first: 1 + 0 = 1 and 7 + 0 = 7. 2. Tens: 3 + 2 = 5 and 1 + 5 = 6. 3. Read the answers: 51 and 67.",
        tell="“Start with the ones. Tens under tens, ones under ones.”",
        ell="Frame: “To add 50, I add ___ tens. The ones stay the same.”",
        tier2="Build 31 with rods and cubes; add 2 rods; then write the digits in the columns.",
        watch="17 + 50 = 22 (added the 5 to the ones). Response: “50 is 5 tens. It goes in the tens column: 67.”"),
    _gd(point="★★ Column subtraction of tens: the ones column does not change because 0 ones are taken away.",
        steps="1. Ones first: 0 − 0 = 0 and 5 − 0 = 5. 2. Tens: 9 − 6 = 3 and 7 − 3 = 4. 3. Read the answers: 30 and 45.",
        tell="“Start with the ones. Write each digit under its own column.”",
        ell="Frame: “___ tens take away ___ tens is ___ tens.” Partners say it before they write.",
        tier2="Build each top number with rods and cubes; take away the rods; then write the digits in the column.",
        watch="75 − 30 = 5 (took the 3 from the ones too). Response: “30 is 3 tens. The ones stay 5. 4 tens and 5 ones.”"),
    _gd(point="★★★ Count on in 10s from 6.",
        steps="1. Start at 6. 2. Add 10 each day: 16, 26, 36… 3. Count 8 jumps and write the last number.",
        tell="“Count the days. Make sure you add 10 eight times.”",
        ell="Pre-teach “every day”. Frame: “After 8 days, Max has ___ stickers.”",
        tier2="Use the number line tool in jumps of 10. Tick a finger for each day.",
        watch="Stopping after 5 days (the first track only). Response: “There are 8 days. Fill both tracks.”",
        reveals="Counts in tens from a number that is not a multiple of 10. Skip if overloaded."),
    _gd(point="★★★ Use values to add and subtract tens.",
        steps="1. Write the value under each shape. 2. Use the known fact: 3 + 4 = 7, so 30 + 40 = 70. 3. Write the answer.",
        tell="“Each shape is a number. Find its value in the key first.”",
        ell="Point and name each shape: “triangle, circle, square”. Frame: “The triangle is ___.”",
        tier2="Students write 30, 10 or 40 on top of each shape name before they calculate.",
        watch="Adding the shapes as 1 each (2). Response: “Look at the key. What is a triangle worth?”",
        reveals="Uses known facts with tens (3 + 4 = 7, so 30 + 40 = 70). Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add and subtract a multiple of 10.",
        ell="Read the numbers aloud first. Frame: “To add 20, I add ___ tens.”",
        tier2="Base 10 on the table; one calculation at a time.",
        watch="26 or 55 (changed the ones). Response: “20 is 2 tens. Which column changes?”",
        reveals="44 and 37. Students who write 26 or 55 changed the ones."),
    _gd(point="Reason with tens on both sides.",
        ell="Pre-teach “true” and “false” with thumbs up and down. Frame: “It is ___ because both are ___.”",
        tier2="Work out each side on its own first, then compare the two answers.",
        watch="Saying false because the numbers look different. Response: “Work out each side. Are the answers the same?”",
        reveals="True: 77 − 20 = 57 and 37 + 20 = 57."),
]): p["guide"] = g


# ---------- 24 Nov design upgrade (year batch yb29): spaced warm-up, student lines, tools, the WHY in the notes ----------
from defs._yb02 import upall, W, calc as _calc, picks as _picks
from defs._yb01 import w4 as _w4
from lessons import coins_svg
L["student_intro"] = "In this lesson we will add and subtract 10s. Only the tens change. The ones stay the same."
L["warm4"], L["warm"] = _w4([
    W(_calc("7 + 3"), "10", "7 + 3 = ___", "Add", "fluency", calc=True),
    W(f'Circle the <b>greater</b> number.{_picks(47, 74)}', "74", "Circle the greater number: 47 or 74.", "Place value", "last month"),
    W(f'Count the tens and ones.{svg.base10(1, 6, s=8)}<p class="frame">{BOX}</p>', "16", "Count the tens and ones: 1 ten and 6 ones.", "Place value", "last term"),   # off-grade audit 27 Nov: was a money box (money is 2.MD.C.8)
    W(_calc("15 − 6"), "9", "15 − 6 = ___", "Subtract", "last week", calc=True),
])
# yb29: fewer, bigger problems so the sheet keeps 5 pages (the CCSS column problems stay on the sheet).
_alex = L["ido"][0]
_alex["stars"] = 3
_alex["guide"] = _gd(point="★★★ Two steps with tens: 4 + 2 = 6, so 40 + 20 = 60; 6 − 3 = 3, so 60 − 30 = 30. Tens act just like ones.",
    steps="1. 4 packs is 40. 2. Buys 2 packs: 40 + 20 = 60. 3. Uses 3 packs: 60 − 30 = 30. 4. Write both on the grid.",
    tell="“Two steps. First buys (add), then uses (take away).”",
    ell="Act it out: hold up 4 packs, add 2, take away 3. Frame: “Alex has ___ now. ___ are left.”",
    tier2="Give 4 real bundles of 10; do one step at a time.",
    watch="Writing 4 + 2 = 6 as the answer. Response: “Each pack is 10. 6 packs is 60.”",
    reveals="Uses known facts with tens in a 2-step story. Skip if overloaded.")
L["ido"] = L["ido"][1:]
L["wedo"] = [L["wedo"][0], L["wedo"][2], L["wedo"][1]]
_y = L["youdo"]
_y[5]["stars"] = 1
L["youdo"] = [_y[5], _y[0], _y[4], _alex, _y[7]]
PV = lambda n: {"k": "pvchart", "cols": ["T", "O"], "digits": n}
NL = lambda a, n, s: {"k": "numberline", "from": min(a, a + n * s), "to": max(a, a + n * s), "step": 10, "labels": "all",
                      "jumps": [[a + i * s, a + (i + 1) * s, ("+10" if s > 0 else "−10")] for i in range(n)]}
COL = lambda a, b, op="-": {"k": "column", "op": op, "a": a, "b": b}
upall(L, {
    "prereq": [
        dict(intro="In this problem we take 3 from 6.", tools=[{"k": "counters", "n": 6}], steps=["Show 6.", "Take away 3.", "Count what is left: 3.", "Circle 3."]),
        dict(intro="In this problem we count packs of 10.", tools=[{"k": "bundles", "tens": 5, "ones": 0}], steps=["Touch each pack.", "Count in tens: 10, 20, 30, 40, 50."]),
        dict(intro="In this problem we find the number that is 10 less than 76.", tools=[{"k": "hundred", "shade": [66, 76]}], steps=["Find 76.", "Go up 1 row: 10 less.", "Write 66."]),
    ],
    "ido": [
        dict(intro="In this problem we find 20 more than 42.", tools=[PV(42), {"k": "bundles", "tens": 4, "ones": 2}],
             steps=["Build 42.", "20 is 2 tens: add 2 rods.", "6 tens and 2 ones: 62."],
             point="+20 adds 2 ten rods. No ones are added, so the ones digit stays 2."),
        dict(intro="In this problem we find 20 less than 42.", tools=[PV(42), {"k": "bundles", "tens": 4, "ones": 2}],
             steps=["Build 42.", "20 is 2 tens: take 2 rods.", "2 tens and 2 ones: 22."],
             point="−20 takes away 2 ten rods. No ones are taken, so the ones digit stays 2."),
    ],
    "wedo": [
        dict(intro="In this problem we compare 2 calculations.", tools=[PV(93)], steps=["93 − 30: take 3 rods: 63.", "13 + 50: add 5 rods: 63.", "Both are 6 tens and 3 ones."]),
        dict(intro="In this problem we subtract tens in columns.", tools=[COL(60, 40), COL(80, 30)],
             steps=["Tens under tens, ones under ones.", "Ones: 0 − 0 = 0.", "Tens: 6 − 4 = 2.", "Write 20. Then 80 − 30 = 50."]),
        dict(intro="In this problem we jump in 10s.", tools=[NL(23, 5, 10)], steps=["50 is 5 tens.", "Make 5 jumps of 10 from 23.", "33, 43, 53, 63, 73."]),
    ],
    "youdo": [
        dict(intro="In this problem we subtract tens in columns.", tools=[COL(90, 60), COL(75, 30)]),
        dict(intro="In this problem Kim buys more boxes.", tools=[{"k": "bundles", "tens": 4, "ones": 0}]),
        dict(intro="In this problem we add tens in columns.", tools=[COL(31, 20, "+"), COL(17, 50, "+")]),
        dict(intro="In this problem Alex buys packs, then uses packs.", tools=[{"k": "bundles", "tens": 4, "ones": 0}]),
        dict(intro="In this problem each shape is a number.", tools=[{"k": "bundles", "tens": 7, "ones": 0}]),
    ],
    "exit": [
        dict(intro="In this problem we add and subtract tens.", steps=["24 + 20: add 2 tens: 44.", "57 − 20: take 2 tens: 37."]),
        dict(intro="In this problem we decide: true or false?", steps=["77 − 20 = 57.", "37 + 20 = 57.", "Both are 57: true."]),
    ],
})


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
import re as _re  # noqa: E402


def _settools(p, tools):
    """replace the problem's Tools row with tools pre-loaded with its own numbers."""
    import json as _j, html as _h
    new = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>'
    g = p.get("guide", "")
    p["guide"] = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', lambda m: new, g, 1) if g.startswith('<div class="gtools"') else new + g


def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


B10 = lambda n: {"k": "bundles", "tens": n // 10, "ones": n % 10}


def _tens(a, op, b):
    """support card for a ± (multiple of 10)."""
    t = b // 10; r = a + b if op == "+" else a - b
    verb = "Add" if op == "+" else "Take away"
    return dict(concrete=[f"Build {a} with {a // 10} rods and {a % 10} cubes.", f"{verb} {t} rods. Do not touch the cubes.", f"Count the rods in 10s, then the cubes: {r}."],
                visual=[f"Draw {a} as tens sticks and ones dots.", f"{'Draw' if op == '+' else 'Cross out'} {t} sticks.", f"Or jump {t} tens on a number line: {r}."],
                say=f"“{b} is {t} tens. Only the tens change. The {a % 10} ones stay the same.”",
                tools=[B10(a), NL(a, t, 10 if op == "+" else -10)])


_sup(L["prereq"][0], concrete=["Make a tower of 6 cubes.", "Take 3 cubes off.", "Count what is left: 3."], visual=["Draw 6 dots.", "Cross out 3. Count the rest."],
     say="“Take away means fewer. 6 take away 3 is 3.”", tools=[{"k": "counters", "n": 6}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[6, 3, "−3"]]}])
_sup(L["prereq"][1], concrete=["Lay down 5 bundles of 10 straws.", "Touch each one and count in 10s: 50."], visual=["Draw 5 sticks.", "Write 10, 20, 30, 40, 50 under them."],
     say="“Each pack is 10. Count in tens.”", tools=[{"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}])
_sup(L["prereq"][2], concrete=["Build 76: 7 rods, 6 cubes.", "Take away 1 rod.", "Count: 66."], visual=["Find 76 on the hundred square.", "Go up 1 row: 66."],
     say="“10 less is 1 ten less. The 6 ones stay.”", tools=[B10(76), {"k": "hundred", "window": [61, 80], "shade": [66, 76]}])
_sup(L["ido"][0], **_tens(42, "+", 20))
_sup(L["ido"][1], **_tens(42, "−", 20))
_sup(L["wedo"][0], concrete=["Build 93. Take away 3 rods: 63.", "Build 13. Add 5 rods: 63.", "Put them side by side: 6 rods and 3 cubes each."],
     visual=["Draw both as sticks and dots.", "Count the sticks and dots in each picture."],
     say="“Both end with 6 tens and 3 ones, so both are 63.”", tools=[B10(93), B10(13), {"k": "hundred", "window": [1, 100], "shade": [13, 63, 93]}])
_sup(L["wedo"][1], concrete=["Build 60 with 6 rods. Take away 4 rods: 20.", "Build 80 with 8 rods. Take away 3 rods: 50."],
     visual=["Write the column with T and O heads.", "Draw sticks under T: 6, cross out 4. Ones: 0."],
     say="“6 tens take away 4 tens is 2 tens. 0 ones stay 0.”", tools=[COL(60, 40), COL(80, 30), {"k": "bundles", "tens": 6, "ones": 0}])
_sup(L["wedo"][2], **_tens(23, "+", 50))
_sup(L["youdo"][0], concrete=["Build 90. Take away 6 rods: 30.", "Build 75. Take away 3 rods: 45."],
     visual=["Write T and O over the columns.", "Ones first: no ones taken. Then the tens."],
     say="“We take away only tens, so the ones stay.”", tools=[COL(90, 60), COL(75, 30), B10(75)])
_settools(L["youdo"][1], [{"k": "bundles", "tens": 4, "ones": 0}, NL(40, 3, 10)])
_sup(L["youdo"][1], concrete=["Lay down 4 bundles of 10.", "Add 3 more bundles.", "Count in 10s: 70."], visual=["Draw 4 boxes and 3 more boxes.", "Count in 10s along them: 70."],
     say="“4 tens and 3 tens is 7 tens: 70. 4 + 3 = 7, so 40 + 30 = 70.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, NL(40, 3, 10)])
_sup(L["youdo"][2], concrete=["Build 31. Add 2 rods: 51.", "Build 17. Add 5 rods: 67."], visual=["Write T and O over the columns.", "Add the ones (+ 0), then the tens."],
     say="“We add only tens, so the ones digit stays.”", tools=[COL(31, 20, "+"), COL(17, 50, "+"), B10(17)])
_settools(L["youdo"][3], [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "barmodel", "mode": "partwhole", "whole": 60, "parts": [30, "?"], "unit": "balloons"}])
_sup(L["youdo"][3], concrete=["Lay down 4 bundles of 10: 40.", "Add 2 bundles: 60.", "Take away 3 bundles: 30."],
     visual=["Draw a number line in 10s.", "Jump +20 from 40 to 60, then −30 back to 30."],
     say="“4 + 2 = 6, so 40 + 20 = 60. 6 − 3 = 3, so 60 − 30 = 30.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 60, "+20"], [60, 30, "−30"]]}])
_settools(L["youdo"][4], [{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[30, 70, "+40"], [30, 20, "−10"], [40, 10, "−30"]]}])
_sup(L["youdo"][4], concrete=["Put 3 rods on a triangle card, 1 rod on a circle, 4 rods on a square.", "Triangle + square: 3 + 4 = 7 rods: 70.", "Triangle − circle: 3 − 1 = 2 rods: 20. Square − triangle: 1 rod: 10."],
     visual=["Write 30, 10 or 40 under each shape name.", "Use the known fact: 3 + 4 = 7, so 30 + 40 = 70."],
     say="“Each shape stands for a number of tens.”", tools=[{"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[30, 70, "+40"], [30, 20, "−10"], [40, 10, "−30"]]}])
_settools(L["exit"][0], [B10(24), NL(24, 2, 10), NL(57, 2, -10)])
_sup(L["exit"][0], concrete=["Build 24. Add 2 rods: 44.", "Build 57. Take away 2 rods: 37."], visual=["Jump 2 tens on a number line from 24: 34, 44.", "Jump back 2 tens from 57: 47, 37."],
     say="“20 is 2 tens. Only the tens change.”", tools=[B10(24), NL(24, 2, 10), NL(57, 2, -10)])
_settools(L["exit"][1], [B10(77), B10(37)])
_sup(L["exit"][1], concrete=["Build 77. Take away 2 rods: 57.", "Build 37. Add 2 rods: 57.", "Both are 5 rods and 7 cubes."], visual=["Draw both sides as sticks and dots.", "Write the answer under each side: 57 and 57."],
     say="“Both sides are 57, so it is true.”", tools=[B10(77), B10(37), {"k": "compare", "a": 57, "b": 57}])

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Show 7 on a ten frame.", "Add 3: the frame is full.", "Write 10."], point="7 and 3 is a bond to 10.",
        ell="Frame: “7 + 3 = ___.”", tier2="Use a ten frame and counters.", watch="Writing 11. Response: “Is the frame full? Full is 10.”",
        tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 7 counters on a ten frame.", "Add 3 more.", "The frame is full: 10."], visual=["Draw a ten frame with 7 dots.", "Draw 3 more dots."],
                     say="“7 and 3 fill the frame: 10.”", tools=[{"k": "tenframe", "count": 10}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}])),
    _gd(intro="In this box we compare 47 and 74.", steps=["47 is 4 tens. 74 is 7 tens.", "7 tens is more.", "Circle 74."], point="Compare the tens first: more tens is greater.",
        ell="Frame: “___ is greater than ___.”", tier2="Build both with base 10.", watch="Circling 47 (same digits). Response: “Count the tens in each.”",
        tools=[{"k": "compare", "a": 47, "b": 74}],
        support=dict(concrete=["Build 47 and 74 with rods and cubes.", "Count the rods in each: 4 and 7."], visual=["Mark 47 and 74 on a number line 0 to 100.", "The one further along is greater."],
                     say="“74 has more tens, so 74 is greater.”", tools=[B10(47), B10(74), {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [47, 74]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in 10s: 10.", "Count on the ones to 16.", "Write 16."],
        point="A rod is 1 ten. Count the tens first, then count on the ones.", ell="Frame: “1 ten and 6 ones is 16.”",
        tier2="Lay real rods and cubes on the picture.", watch="Counting every cube in a rod as 1. Response: “A rod is 1 ten. Say 10.”",
        tools=[{"k": "bundles", "tens": 1, "ones": 6}],
        support=dict(concrete=["Take 1 ten rod and 6 cubes.", "Count the rods in 10s, then count on the cubes."], visual=["Draw 1 stick and 6 dots.", "Count 10, then the dots."],
                     say="“1 ten and 6 ones is 16.”", tools=[{"k": "bundles", "tens": 1, "ones": 6}])),
    _gd(intro="In this box we subtract 6 from 15.", steps=["Show 15: a full ten frame and 5.", "Take away the 5. Then 1 more.", "Write 9."], point="15 − 6: take 5 to get to 10, then 1 more. 6 is 5 and 1.",
        ell="Frame: “15 − 6 = ___.”", tier2="Use two ten frames.", watch="Writing 11 or 8. Response: “Take 5 to get to 10. How many more?”",
        tools=[{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}],
        support=dict(concrete=["Put 15 counters on two ten frames.", "Take 5 off the small frame.", "Take 1 off the full frame: 9."], visual=["Draw a number line 0 to 15.", "Jump back 5 to 10, then 1 to 9."],
                     say="“6 is 5 and 1. Back to 10, then 1 more.”", tools=[{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 10, "parts": [7, 3]}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 10, "+3"]]}],
        [{"k": "compare", "a": 47, "b": 74}, {"k": "bundles", "tens": 4, "ones": 7}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [47, 74]}],
        [{"k": "bundles", "tens": 1, "ones": 6}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 16}],
        [{"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}, {"k": "partwhole", "whole": 15, "parts": [6, "?"], "answer": 9}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 6, "jumps": [[6, 3, "−3"]]}, {"k": "counters", "n": 6}, {"k": "numbertrack", "from": 0, "to": 6}],
        [{"k": "base10", "a": 50, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 0}, {"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "ends"}],
        [{"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 6}, {"k": "numberline", "from": 60, "to": 80, "step": 1, "labels": "ends", "marks": [66, 76]}],
    ],
    "ido": [
        [{"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}, {"k": "numberline", "from": 42, "to": 62, "step": 10, "labels": "all", "jumps": [[42, 52, "+10"], [52, 62, "+10"]]}],
        [{"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}, {"k": "numberline", "from": 22, "to": 42, "step": 10, "labels": "all", "jumps": [[42, 32, "−10"], [32, 22, "−10"]]}],
    ],
    "wedo": [
        [{"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 3}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "ends", "marks": [13, 63, 93]}],
        [{"k": "base10", "a": 60, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 0}, {"k": "hundred", "end": 100, "shade": [60]}],
        [{"k": "numberline", "from": 23, "to": 73, "step": 10, "labels": "all", "jumps": [[23, 33, "+10"], [33, 43, "+10"], [43, 53, "+10"], [53, 63, "+10"], [63, 73, "+10"]]}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 3}],
    ],
    "youdo": [
        [{"k": "base10", "a": 75, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 5}, {"k": "hundred", "end": 100, "shade": [75]}],
        [{"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}],
        [{"k": "base10", "a": 17, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 7}, {"k": "hundred", "end": 100, "shade": [17]}],
        [{"k": "base10", "a": 40, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 60, "+20"], [60, 30, "−30"]]}],
        [{"k": "base10", "a": 70, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[30, 70, "+40"], [30, 20, "−10"], [40, 10, "−30"]]}],
    ],
    "exit": [
        [{"k": "base10", "a": 24, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 4}, {"k": "numberline", "from": 24, "to": 44, "step": 10, "labels": "all", "jumps": [[24, 34, "+10"], [34, 44, "+10"]]}],
        [{"k": "base10", "a": 77, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 57}, {"k": "bundles", "tens": 7, "ones": 7}, {"k": "numberline", "from": 50, "to": 80, "step": 10, "labels": "all", "jumps": [[77, 57, "−20"]]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 7}),
        ({"k": "base10", "a": 47, "b": 74, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "marks": [47, 74]}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 6}),
        ({"k": "tenframe", "count": 10, "count2": 5}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[15, 10, "−5"], [10, 9, "−1"]]}),
    ],
    "prereq": [
        ({"k": "counters", "n": 6}, {"k": "dotcards", "n": 6, "layout": "scatter"}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "hundred", "multiples": 10, "window": [1, 50]}),
        ({"k": "base10", "a": 76, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "window": [61, 80], "shade": [66, 76]}),
    ],
    "ido": [
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}),
        ({"k": "base10", "a": 42, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 2}),
    ],
    "wedo": [
        ({"k": "base10", "a": 93, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 9, "ones": 3}),
        ({"k": "column", "op": "-", "a": 60, "b": 40}, {"k": "column", "op": "-", "a": 80, "b": 30}),
        ({"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 3}),
    ],
    "youdo": [
        ({"k": "column", "op": "-", "a": 90, "b": 60}, {"k": "column", "op": "-", "a": 75, "b": 30}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 50, "+10"], [50, 60, "+10"], [60, 70, "+10"]]}),
        ({"k": "column", "op": "+", "a": 31, "b": 20}, {"k": "column", "op": "+", "a": 17, "b": 50}),
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "numberline", "from": 0, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 60, "+20"], [60, 30, "−30"]]}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "numberline", "from": 0, "to": 80, "step": 10, "labels": "all", "jumps": [[30, 70, "+40"], [30, 20, "−10"], [40, 10, "−30"]]}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 2, "ones": 4}, {"k": "numberline", "from": 24, "to": 44, "step": 10, "labels": "all", "jumps": [[24, 34, "+10"], [34, 44, "+10"]]}),
        ({"k": "base10", "a": 77, "b": 20, "op": "-", "cols": ["T", "O"], "answer": 57}, {"k": "bundles", "tens": 7, "ones": 7}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[47, 74], answer=74, correct_when='Points to or taps 74: 74', tool={'k': 'compare', 'a': 47, 'b': 74}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'bundles', 'tens': 1, 'ones': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 15 − 6 on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'tenframe', 'count': 10, 'count2': 5}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[2, 3, 4], answer=3, correct_when='Points to or taps 3: 3', tool={'k': 'numberline', 'from': 0, 'to': 6, 'jumps': [[6, 3, '−3']]}),
        dict(mode='hold_up', card='number', prompt='Show the number with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'base10', 'a': 50, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[66, 75, 86], answer=66, correct_when='Points to or taps 66: 66', tool={'k': 'base10', 'a': 76, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='42 + 20 = ___', correct_when='Says 6, 2, 42, 20 and 62 (or holds up the cards): 6 tens and 2 ones · 42 + 20 = 62', tool={'k': 'base10', 'a': 42, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='42 − 20 = ___', correct_when='Says 2, 42, 20 and 22 (or holds up the cards): take away 2 tens · 42 − 20 = 22', tool={'k': 'base10', 'a': 42, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='93 − 30 = ___, 13 + 50 = ___', correct_when='Says 63, 63, 6 and 3 (or holds up the cards): 63 · 63. Both end with 6 tens and 3 ones.', tool={'k': 'base10', 'a': 93, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '60 − ___ = ...', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '60 − 40 = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': '80 − ___ = ...', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '80 − 30 = ___.', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}], correct_when='Says 60 − 40 = 20 · 80 − 30 = 50 (or holds up the cards): 60 − 40 = 20 · 80 − 30 = 50', tool={'k': 'base10', 'a': 60, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='23 + 50 = ___', correct_when='Says 33, 43, 53, 63, 73 · 23 + 50 = 73 (or holds up the cards): 33, 43, 53, 63, 73 · 23 + 50 = 73', tool={'k': 'numberline', 'from': 23, 'to': 73, 'step': 10, 'labels': 'all', 'jumps': [[23, 33, '+10'], [33, 43, '+10'], [43, 53, '+10'], [53, 63, '+10'], [63, 73, '+10']]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [89, 90, 91], 'answer': 90, 'card': 'number'}, {'prompt': '90 − ___ = ...', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '90 − 60 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [74, 75, 76], 'answer': 75, 'card': 'number'}, {'prompt': '75 − ___ = ...', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '75 − 30 = ___.', 'choices': [44, 45, 46], 'answer': 45, 'card': 'number'}], correct_when='Says 90 − 60 = 30 · 75 − 30 = 45 (or holds up the cards): 90 − 60 = 30 · 75 − 30 = 45', tool={'k': 'base10', 'a': 75, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '40 + 30 = ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'Kim has ___ marbles.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says 70 and 70 (or holds up the cards): 70 · 70', tool={'k': 'base10', 'a': 40, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [30, 31, 32], 'answer': 31, 'card': 'number'}, {'prompt': '31 + ___ = ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '31 + 20 = ___.', 'choices': [50, 51, 52], 'answer': 51, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}, {'prompt': '17 + ___ = ...', 'choices': [49, 50, 51], 'answer': 50, 'card': 'number'}, {'prompt': '17 + 50 = ___.', 'choices': [66, 67, 68], 'answer': 67, 'card': 'number'}], correct_when='Says 31 + 20 = 51 · 17 + 50 = 67 (or holds up the cards): 31 + 20 = 51 · 17 + 50 = 67', tool={'k': 'base10', 'a': 17, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [39, 40, 41], 'answer': 40, 'card': 'number'}, {'prompt': '40 + ___ = ...', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': '40 + 20 = ___.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [59, 60, 61], 'answer': 60, 'card': 'number'}, {'prompt': '60 − ___ = ...', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}, {'prompt': '60 − 30 = ___.', 'choices': [29, 30, 31], 'answer': 30, 'card': 'number'}], correct_when='Says 40 + 20 = 60 · 60 − 30 = 30 (or holds up the cards): 40 + 20 = 60 · 60 − 30 = 30', tool={'k': 'base10', 'a': 40, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'triangle + square = ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}, {'prompt': 'triangle − circle = ___.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'square − triangle = ___.', 'choices': [9, 10, 11], 'answer': 10, 'card': 'fingers'}], correct_when='Says 70, 20 and 10 (or holds up the cards): 70 · 20 · 10', tool={'k': 'base10', 'a': 70, 'op': 'show', 'cols': ['T', 'O']}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '24 + 20 = ___.', 'choices': [43, 44, 45], 'answer': 44, 'card': 'number'}, {'prompt': '57 − 20 = ___.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}], correct_when='Says 44 and 37 (or holds up the cards): 44 · 37', tool={'k': 'base10', 'a': 24, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True: both are 57', tool={'k': 'base10', 'a': 77, 'b': 20, 'op': '-', 'cols': ['T', 'O'], 'answer': 57}),
    ],
})
