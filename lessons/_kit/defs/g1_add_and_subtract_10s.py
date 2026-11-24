"""G1 · Add and subtract 10s.
Sources: WRM Y2 Autumn Block 2 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: packs of 10, base 10 in a
Tens / Ones chart (only the tens change), and number lines with jumps of 10."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, ns, eq, fit, jumps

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
    warm_domains=["Number", "Add", "Measure", "Shapes"],
    warm=[
        dict(low=dict(q=f'Count in 10s.<p class="big">10, 20, 30, {SBOX}</p>', a="40", slide="Count in 10s: 10, 20, 30, ___"),
             high=dict(q=f'What number? <div class="vis">{svg.base10(5, 3)}</div> {SBOX}', a="53", slide="What number is shown?")),
        dict(low=dict(q=f'<p class="big">5 + 3 = {SBOX}</p>', a="8", slide="5 + 3 = ___"),
             high=dict(q=f'<p class="big">12 + 5 = {SBOX}</p>', a="17", slide="12 + 5 = ___")),
        dict(low=dict(q=f'Circle the <b>longer</b> line. <div class="vis">{svg.two_lines(False)}</div>', a="the bottom line", slide="Circle the longer line."),
             high=dict(q=f'How many cubes long? <div class="vis">{svg.pencil_cubes(3)}</div> {SBOX} cubes', a="3 cubes", slide="How many cubes long is the pencil?")),
        dict(low=dict(q=f'<div class="vis">{svg.triangle()}</div> A triangle has {SBOX} corners.', a="3", slide="A triangle has ___ corners."),
             high=dict(q=f'A square has {SBOX} sides.', a="4", slide="A square has ___ sides.")),
    ],
    prereq=[
        dict(q=f'<p class="big">6 − 3 = {SBOX}</p>', a="3", slide="6 − 3 = ___"),
        dict(q=f'What number? <div class="vis">{svg.packs(5, 0)}</div> {SBOX}', a="50", slide="What number is shown? (5 packs of 10)"),
        dict(q=f'<p class="big">10 more than {SBOX} is 76</p>', a="66", slide="10 more than ___ is 76"),
    ],
    intro=dict(
        vocab=[("add 20", "add 2 tens"), ("subtract 30", "take away 3 tens"), ("stays the same", "does not change")],
        svg=jumps(42, 2, 10, unit=70),
        rule="To add 20, add 2 tens. To subtract 30, take away 3 tens. The ones stay the same.",
        stem="To add ___, I add ___ tens. The ones stay the same.",
    ),
    ido=[
        dict(prompt="Alex has 4 packs of 10 balloons. She buys 2 more packs. Then she uses 3 packs.", svg=svg.packs(4, 0),
             work=eq("40 + 20 = {B}") + eq("60 − 30 = {B}"), a="40 + 20 = 60 · 60 − 30 = 30",
             notes="SAY: '4 packs is 40. She buys 2 more packs: 4 tens + 2 tens = 6 tens, 60.' 'She uses 3 packs: 6 tens − 3 tens = 3 tens, 30.' ASK: 'What do you notice?' Write 4 + 2 = 6 and 6 − 3 = 3 beside them: 'The same facts, but with tens.'"),
        dict(prompt="Use base 10. Find 20 more than 42.", svg=fit(to_chart([(4, 2), (2, 0)], s=14, cs=22), 330),
             work=eq("4 tens + 2 tens = {S} tens") + ns("+", 42, 20), a="6 tens · 42 + 20 = 62",
             notes="SAY: 'Ron says: I need to add 2 tens.' Add 2 rods. '6 tens and 2 ones. 62.' ASK: 'What happened to the tens? What happened to the ones?' (the tens went up by 2, the ones stayed the same)."),
        dict(prompt="Use base 10. Find 20 less than 42.", svg=fit(to_chart([(4, 2)], cross=[(2, 0)], s=14, cs=22), 330),
             work=eq("To subtract 20, take away {S} tens.") + ns("−", 42, 20), a="2 tens · 42 − 20 = 22",
             notes="THINK ALOUD: 'To subtract 20, I take away 2 tens.' Cross out 2 rods. '2 tens and 2 ones is 22. The 2 ones did not change.' Watch for 42 − 20 = 40 (took 2 ones)."),
    ],
    wedo=[
        dict(prompt="Work out both. Why are the answers the same?", svg=fit(to_chart([(9, 3)], cross=[(3, 0)], s=14, cs=22), 330),
             work=eq("93 − 30 = {B}") + eq("13 + 50 = {B}"), a="63 · 63. Both end with 6 tens and 3 ones.",
             notes="ASK: 'How many tens at the end? How many ones?' Both are 6 tens and 3 ones. SAY: 'The ones never changed: 3. Only the tens moved.'"),
        dict(prompt="Jump in 10s. What is 50 more than 23?", svg=jumps(23, 5, 10, labels=False), work=ns("+", 23, 50), a="33, 43, 53, 63, 73 · 23 + 50 = 73",
             notes="SAY: '50 is 5 tens, so 5 jumps of 10.' Count the jumps together: 33, 43, 53, 63, 73. ASK: 'What stayed the same?' (the 3 ones). Show it on a hundred square too: 5 rows down."),
        dict(prompt="Complete the calculations. What pattern do you see?", work=eq("23 + 10 = {B}") + eq("23 + 20 = {B}") + eq("23 + 30 = {B}") + eq("23 + 40 = {B}"),
             a="33 · 43 · 53 · 63. The tens go up by 1 each time; the ones stay 3.",
             notes="ASK: 'How did you find the totals?' Cold call: 'What changes? What stays the same?' (tens go up 1 each time, ones stay 3)."),
        dict(prompt="Jump back in 10s. What is 87 − 30?", svg=jumps(87, 3, -10, labels=False), work=ns("−", 87, 30), a="77, 67, 57 · 87 − 30 = 57",
             notes="SAY: '30 is 3 tens, so 3 jumps back of 10.' Partners count back together: 77, 67, 57."),
    ],
    youdo=[
        dict(stars=1, prompt="Kim has 4 boxes of 10 marbles. She buys 3 more boxes. How many now?", svg=svg.packs(4, 0, "ball"),
             work=eq("Kim has {B}") + eq("40 + 30 = {B}"), a="40 · 70"),
        dict(stars=1, prompt="Tom has 7 boxes of 10 marbles. He gives 5 boxes to Sam. How many now?", svg=svg.packs(7, 0, "ball"),
             work=eq("Tom has {B}") + eq("70 − 50 = {B}"), a="70 · 20"),
        dict(stars=1, prompt="What addition is shown?", svg=to_chart([(2, 5), (1, 0)], s=14, cs=22), work=eq("{B} + {B} = {B}"), a="25 + 10 = 35"),
        dict(stars=2, prompt="What subtraction is shown?", svg=to_chart([(3, 4)], cross=[(1, 0)], s=14, cs=22), work=eq("{B} − {B} = {B}"), a="34 − 10 = 24"),
        dict(stars=2, prompt="Use base 10. Add the tens.", work=eq("31 + 20 = {B}") + eq("17 + 50 = {B}") + eq("40 + 16 = {B}"), a="51 · 67 · 56"),
        dict(stars=2, prompt="Use base 10. Take away the tens.", work=eq("34 − 20 = {B}") + eq("68 − 30 = {B}") + eq("46 − 40 = {B}") + eq("82 − 50 = {B}"), a="14 · 38 · 6 · 32"),
        dict(stars=3, prompt="Max has 6 stickers. He gets 10 more every day for 8 days. How many does he have?", svg=svg.stack(track_w(["6", "", "", "", ""]), track_w(["", "", "", ""]), gap=10).replace("<svg ", '<svg data-write="1" ', 1),
             work=eq("Max has {B} stickers."), a="16, 26, 36, 46, 56, 66, 76, 86 · 86 stickers"),
        dict(stars=3, prompt="Use the shapes. Complete.", svg=shape_key(),
             work=eq("triangle + square = {B}") + eq("triangle − circle = {B}") + eq("square − triangle = {B}"), a="70 · 20 · 10"),
    ],
    exit=[
        dict(wide=True, prompt="Use base 10. Add and subtract the tens.", svg=to_chart([(2, 4)], s=14, cs=22, write=True),
             work=eq("24 + 20 = {B}") + eq("57 − 20 = {B}"), a="44 · 37"),
        dict(wide=True, prompt="True or false? 77 − 20 = 37 + 20", work=choices(["True", "False"]) + eq("77 − 20 = {B}") + eq("37 + 20 = {B}"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, measure, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Known fact: 6 − 3 = 3.</li><li>Count packs of 10: 50.</li><li>10 more than 66 is 76.</li></ul>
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
<h4>Skip if overloaded</h4><p>Protect: add or remove rods, ones stay the same. Leave the ★★★ sticker track and shape problems until the tens are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>24 + 20 = 44 and 57 − 20 = 37. Shows: adds and subtracts multiples of 10.</li><li>77 − 20 = 37 + 20: true, both 57. Shows: reasons with tens on both sides.</li></ul>
<h4>Show call</h4><p>Show 42 in base 10. “Add 20: how many rods? Now subtract 30. Which digit never changed?” (the ones, 2)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“To add 20 I add 2 tens. The ones stay the same.” “4 + 2 = 6, so 40 + 20 = 60.”</p><h4>Support</h4><p>Base 10, a number line and a hundred square on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Known facts within 10.", say="“6 − 3? So what is 6 tens − 3 tens?”", tier2="Use fingers or cubes."),
    _gd(point="Count packs of 10 in tens.", say="“Count the packs in tens: 10, 20…”", watch="Saying 5 (counting packs as ones)."),
    _gd(point="10 more and 10 less.", say="“10 more than what is 76? Count back 10.”", tier2="Use a hundred square: one row up.",
        stuck="Gate: if 10 more / 10 less is not secure, teach that first with one rod at a time."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Adding or subtracting tens changes only the tens. The ones stay the same.",
                       ell="Pre-teach 3 phrases only: add 20 = add 2 tens; subtract 30 = take away 3 tens; stays the same. Point to the rods you add or remove, then to the ones.",
                       student="“To add 20 I add 2 tens. The ones stay the same.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: add or remove whole rods on a Tens / Ones chart before any writing.")
for p, g in zip(L["ido"], [
    _gd(point="Use a known fact, scaled by ten.", say="“You know 4 + 2. So what is 40 + 20?”", student="“4 + 2 = 6, so 40 + 20 = 60.”", tier2="Hold up the packs as you add and take away."),
    _gd(point="+20 = add 2 ten rods.", say="“Add 20 means add 2 tens. How many rods?”", student="“To add 20 I add 2 tens. 62.”", watch="42 + 20 = 44 (added 2 ones)."),
    _gd(point="−20 = take away 2 ten rods; the ones stay.", say="“To subtract 20, how many tens do I take away?”", student="“The tens change; the ones stay the same.”", watch="42 − 20 = 40 (took 2 ones)."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Different calculations can land on the same number.", say="“How many tens at the end? How many ones?”", ell="Partners: one builds 93 − 30, one builds 13 + 50; compare.", reveals="Uses tens to reason instead of counting in ones."),
    _gd(point="Jumps of 10 on a number line.", say="“50 is how many tens? How many jumps?”", tier2="Point to each jump as the class counts.", watch="Making 50 jumps of 1 or 4 jumps."),
    _gd(point="Pattern: the tens go up 1 each time.", say="“What changes? What stays the same?”", student="“The tens change; the ones stay the same.”"),
    _gd(point="Jump back in 10s to subtract tens.", say="“30 is 3 tens. 3 jumps back.”", watch="Jumping forwards."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Packs of 10: add 3 tens.", tier2="Count the packs in tens, then 3 more."),
    _gd(point="Packs of 10: take away 5 tens.", watch="Taking away 5 marbles (65)."),
    _gd(point="Read the addition from base 10.", watch="Writing 25 + 1 instead of 25 + 10."),
    _gd(point="★★ Read the subtraction from the crossed-out rod.", watch="Writing 34 − 1."),
    _gd(point="★★ Add tens; 40 + 16 is the same as 16 + 40.", watch="17 + 50: jumping to 20 first. “Add 5 tens: 67.”"),
    _gd(point="★★ Take away tens; the ones stay.", watch="46 − 40 = 42 or 60: “Take 4 tens. 0 tens and 6 ones.”"),
    _gd(point="★★★ Count on in 10s from 6.", tier2="Use the number line tool in jumps of 10.", reveals="Counts in tens from a number that is not a multiple of 10. Skip if overloaded."),
    _gd(point="★★★ Use values to add and subtract tens.", reveals="Uses known facts with tens (3 + 4 = 7, so 30 + 40 = 70). Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Add and subtract a multiple of 10.", reveals="44 and 37. Students who write 26 or 55 changed the ones."),
    _gd(point="Reason with tens on both sides.", reveals="True: 77 − 20 = 57 and 37 + 20 = 57."),
]): p["guide"] = g
