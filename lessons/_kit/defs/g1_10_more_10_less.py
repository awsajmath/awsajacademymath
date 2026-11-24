"""G1 · 10 more, 10 less.
Sources: WRM Y2 Autumn Block 2 Step 13 teaching slides and its Guide D teaching guide (Curriculum Hub; the guide lists
the worksheet questions: balloons, tables, hundred square, sentences, true or false). Pictures are redrawn for SPED/ELL:
a 10 less | Number | 10 more chart with base 10, number tables, big hundred-square windows and rows of 10 rolls."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, fit
from defs._g1_w10 import ml_chart, ml_table, hwin, rows10, eq, eqs

BLU_HI, RED_HI, YEL_HI = "#cfe2fb", "#f8cfca", "#fdeebd"


def fruit_prices(items, s=64, gap=34):
    """fruit in a row with the old price on a tag under each one."""
    from defs._k_w13 import pic
    body = ""
    for i, (k, p) in enumerate(items):
        cx = 4 + s / 2 + i * (s + gap)
        body += pic(k, cx, 4 + s / 2, s * 0.92, None)
        body += (f'<rect x="{cx-30}" y="{s+12}" width="60" height="34" rx="6" fill="#fff8e1" stroke="#222" stroke-width="1.8"/>'
                 f'<text x="{cx}" y="{s+36}" font-family="Andika, sans-serif" font-size="22" text-anchor="middle">{p}¢</text>')
    return svg._svg(8 + len(items) * (s + gap) - gap, s + 52, body)

L = dict(
    id="G1_10_more_10_less", warm_h=30, check_h=46,
    tools=["rod", "cube", "hundred", "pvchart", "numberline"],
    grade="Grade 1",
    title="10 more, 10 less",
    ican="I can find 10 more and 10 less than a number.",
    ccss="1.NBT.C.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 13",
    warm_domains=["Money", "Subtract", "Data", "Shapes"],
    warm=[
        dict(low=dict(q=f'A quarter is worth<p class="big">{SBOX} cents</p>', a="25", slide="A quarter is worth ___ cents."),
             high=dict(q=f'Which is more money?{choices(["1 quarter", "4 nickels"])}', a="1 quarter (25 cents)", slide="Which is more money: 1 quarter or 4 nickels?")),
        dict(low=dict(q=f'<p class="big">8 − 3 = {SBOX}</p>', a="5", slide="8 − 3 = ___"),
             high=dict(q=f'<p class="big">14 − 6 = {SBOX}</p>', a="8", slide="14 − 6 = ___")),
        dict(low=dict(q=f'Fruit vote: apple 3, date 5, banana 2. Which has the <b>most</b> votes?{choices(["apple", "date", "banana"])}', a="date (5 votes)", slide="Fruit vote: apple 3, date 5, banana 2. Which has the most votes?"),
             high=dict(q=f'Which kind has the <b>most</b>? {SBOX}<p class="big">● ▲ ● ■ ▲ ● ● ■ ▲ ●</p>', a="● (5 ●, 3 ▲, 2 ■)", slide="Which kind has the most? ● ▲ ● ■ ▲ ● ● ■ ▲ ●")),
        dict(low=dict(q=f'Circle the <b>square</b>. <div class="vis">{svg.shapes_row()}</div>', a="the square", slide="Circle the square."),
             high=dict(q=f'A circle has {SBOX} corners.', a="0", slide="A circle has ___ corners.")),
    ],
    prereq=[
        dict(q=f'Count in 10s.<p class="big">20, {SBOX}, 40</p>', a="30", slide="20, ___, 40"),
        dict(q=f'<div class="vis">{svg.base10(5, 6)}</div><p class="frame">{SBOX} tens {SBOX} ones</p>', a="5 tens 6 ones", slide="56 = ___ tens and ___ ones"),
        dict(q=f'<p class="big">1 less than 17 is {SBOX}</p>', a="16", slide="1 less than 17 is ___"),
    ],
    intro=dict(
        vocab=[("10 more", "1 more ten"), ("10 less", "1 less ten"), ("stays the same", "does not change")],
        svg=ml_chart(56, show=(True, True, True), s=13),
        rule="10 more: add 1 ten. 10 less: take away 1 ten. The ones stay the same.",
        stem="10 more than ___ is ___. 10 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="Ron finds 10 less and 10 more than 32.", svg=ml_chart(32, show=(True, True, True), s=13),
             work=eqs("10 less than 32 is {B}", "10 more than 32 is {B}"), a="22 · 42",
             notes="DO: Build 32. Take away 1 rod: 22. Put it back and add 1 rod: 42. ASK: 'What do you notice about the tens? About the ones?' (tens change by 1, ones stay 2)."),
        dict(prompt="Eva finds 10 less and 10 more than 68.", svg=hwin(51, rows=4, cols=10, hi={68: YEL_HI, 58: BLU_HI, 78: RED_HI}, cell=44),
             work=eqs("10 less than 68 is {B}", "10 more than 68 is {B}"), a="58 · 78",
             notes="Point to 68. 'Go up one row: 58. That is 10 less. Go down one row: 78. That is 10 more.' Eva says: 'When I add or subtract 10, the ones digit stays the same.' ASK: 'Where are the numbers on the square?' (straight above and below)."),
    ],
    wedo=[
        dict(prompt="Use base 10. Find 10 less and 10 more than 29.", svg=ml_chart(29, show=(False, True, False), s=13),
             work=eqs("10 less than 29 is {B}", "10 more than 29 is {B}"), a="19 · 39",
             notes="Partners: A draws 56 with 1 rod fewer, B draws 56 with 1 rod more. ASK: 'Which digit changed? Which stayed the same?'"),
        dict(prompt="Tiny says: “10 more than 33 is 34. 10 less than 33 is 32.” Do you agree?", svg=hwin(21, rows=3, cols=10, hi={33: YEL_HI, 32: RED_HI, 34: RED_HI}, cell=44),
             work=yes_no() + eqs("10 more than 33 is {B}", "10 less than 33 is {B}"), a="No. Tiny found 1 more and 1 less. 10 more is 43, 10 less is 23.",
             notes="ASK: 'Tiny moved left and right. Is that 10?' Point down a row: 43. Up a row: 23. SAY: 'Down a row is 10 more. Up a row is 10 less.'"),
        dict(prompt="Complete the sentences.", work=eqs("10 more than 23 is {B}", "10 less than 23 is {B}", "10 more than {B} is 43", "10 less than {B} is 73"), a="33 · 13 · 33 · 83",
             notes="ASK: 'In the last two the start number is missing. 10 more than what is 43? Think: 10 less than 43.' (33). '10 less than what is 73?' (83)."),
        dict(prompt="Each fruit is 10¢ cheaper. What are the new prices?",
             svg=fruit_prices([("apple", 15), ("pear", 22), ("banana", 35), ("orange", 86)]),
             work=eqs("15¢ → {S}¢ &nbsp; 22¢ → {S}¢", "35¢ → {S}¢ &nbsp; 86¢ → {S}¢"), a="5¢ · 12¢ · 25¢ · 76¢",
             notes="SAY: 'Cheaper means less money. 10¢ cheaper is 10 less.' ASK: 'What is 10 less than 15?' (5). Partners do the rest."),
    ],
    youdo=[
        dict(stars=1, prompt="Find 10 less and 10 more than 45.", svg=ml_chart(45, show=(False, True, False), s=12),
             work=eqs("10 less: {B} &nbsp; 10 more: {B}"), a="35 · 55"),
        dict(stars=1, prompt="Complete the table.", svg=ml_table([(None, 24, None), (None, 61, None)]),
             work=eq("The ones stay the {S}."), a="14, 34 · 51, 71 · the same"),
        dict(stars=1, prompt="Write 10 less and 10 more than 47.", svg=hwin(31, rows=3, cols=10, blanks=(37, 57), hi={47: YEL_HI, 37: BLU_HI, 57: RED_HI}, cell=40),
             work=eq("10 less: {B} &nbsp; 10 more: {B}"), a="37 · 57"),
        dict(stars=2, prompt="Complete the table.", svg=ml_table([(38, None, None), (None, None, 90)]),
             work="", a="38, 48, 58 · 70, 80, 90"),
        dict(stars=2, prompt="Complete the sentences.", work=eqs("10 more than 59 is {B}", "10 less than 15 is {B}", "10 more than {B} is 84", "10 less than {B} is 20"), a="69 · 5 · 74 · 30"),
        dict(stars=2, prompt="Fill in the column. What do you notice?", svg=hwin(16, rows=5, cols=1, blanks=(26, 46), cell=52),
             work=eq("The ones digit is always {S}."), a="26 · 46 · the ones digit is always 6"),
        dict(stars=3, prompt="Tiny says: “10 more than 36 is 40.” Is Tiny correct?", svg=fit(to_chart([(3, 6)], s=12, cs=19), 260),
             work=yes_no() + eq("10 more than 36 is {B}"), a="No. 40 is only 4 more. 10 more than 36 is 46."),
        dict(stars=3, prompt="Mo has 27¢. Kim has 10¢ more than Mo. Jo has 10¢ less than Mo. How much do they have?",
             work=eqs("Kim has {B}¢", "Jo has {B}¢"), a="Kim 37¢ · Jo 17¢"),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", work=eqs("10 more than 13 is {B}", "10 less than 81 is {B}"), a="23 · 71"),
        dict(wide=True, prompt="True or false? “When you find 10 more or 10 less, the ones digit does not change.”",
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>' + lines(1), a="True. Only the tens change, by 1."),
    ],
)

# ---------- Guide D (Y2 Aut B2 Step 13), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 2 · Step 13 · 10 more, 10 less"
L["guide_url"] = "https://drive.google.com/file/d/1KobKAvapaNrc3b-DI1Ncc8RNddTGY4tl/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>10 more or 10 less changes only the tens digit by 1; the ones digit stays the same: “10 more than ___ is ___. 10 less than ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> 10 more is one more ten, not one more. On the hundred square, go down a row for 10 more, up a row for 10 less.</div>
<h4>Key model</h4><p>Base 10 on a 10 less | Number | 10 more chart (add or take 1 rod), then the hundred square.</p>
<h4>Avoid</h4><p>Other multiples of 10 (20, 30 more is Step 14). Moving left or right on the hundred square.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: money, subtract, data, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 10, 20, 30, 40, 50.</li><li>Tens and ones: 56 is 5 tens and 6 ones.</li><li>1 less than 17 is 16.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say how many tens are in a 2-digit number, stop. Build 2 or 3 numbers with base 10 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>10 more</b> = one more ten</li><li><b>10 less</b> = one less ten</li><li><b>stays the same</b> = does not change</li></ul>
<h4>Teacher words</h4><ul><li>“10 more means one more ten. Add a ten rod.”</li><li>“10 less means one less ten. Take a ten rod away.”</li><li>“What stayed the same? What changed?”</li><li>“On the hundred square, go down a row for 10 more.”</li></ul>
<h4>Routine</h4><p>See it, move the rod, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count in 10s: one more ten is 10 more.</li><li>Build 32 with base 10; add a rod, take a rod.</li><li>Name what stayed the same: the ones.</li><li>Hundred square: down a row is +10, up a row is −10.</li></ol>
<h4>Watch for</h4><ul><li><b>Changes the ones (56 to 57):</b> “Add a ten rod, not a one. Which column changed?”</li><li><b>Jumps to the next ten (36 to 40):</b> “40 is only 4 more.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the 10 more sentence, partner B the 10 less sentence. Swap.</p>
<h4>Watch for</h4><ul><li><b>Tiny: 10 more than 33 is 34:</b> “Down a row is 10. Right one square is 1.”</li><li><b>Says “one more” for 10 more:</b> chorus “ten more, ten less” holding a rod.</li></ul>
<h4>If stuck</h4><p>Go back to the hundred square and move one row down or up, then back to base 10.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add or take 1 rod, say 10 more / 10 less, the ones stay the same. Leave the missing-start sentences and the ★★★ problems until the base 10 move is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>10 more than 13 is 23; 10 less than 81 is 71. Shows: finds 10 more and 10 less.</li><li>True: the ones digit does not change. Shows: justifies why.</li></ul>
<h4>Show call</h4><p>Show 56 in base 10: “Show me 10 more, then 10 less. Which digit never changed?” (the 6)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“10 more than ___ is ___. 10 less than ___ is ___.” “The ones stay the same.”</p><h4>Support</h4><p>Base 10 and hundred squares on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 10s.", say="“10, 20 ... keep going.”", ell="Count in 10s chorally, a finger for each ten.",
        tier2="Lay down ten rods one at a time while counting.", watch="Saying 21 after 20. Response: “We count in tens: 10, 20, 30.”"),
    _gd(point="Tens and ones in a 2-digit number.", say="“How many tens? How many ones?”", ell="Point to a rod: “ten”, a cube: “one”. Frame: “___ tens ___ ones.”",
        tier2="Touch-count the rods, then the cubes.", watch="Writing 6 tens 5 ones. Response: “Rods are tens. Count the rods.”",
        stuck="Gate: if tens and ones are not secure, build 2 or 3 numbers with base 10 before the lesson."),
    _gd(point="1 less.", say="“1 less than 17?”", ell="Frame: “1 less than 17 is ___.”",
        tier2="Use a number track and step one square.", watch="Writing 18 for 1 less. Response: “Less goes back.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="10 more is one more ten; 10 less is one less ten; the ones stay the same.",
                       ell="Pre-teach 3 words only: 10 more, 10 less, stays the same. Hold up a rod when you say “ten”.",
                       student="“10 more than 56 is 66. 10 less than 56 is 46. The ones stay the same.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: add and remove a real rod on the chart before writing.")
for p, g in zip(L["ido"], [
    _gd(point="Add or take 1 rod: the tens change, the ones stay.", say="“What do you notice about the tens? The ones?”", student="“The tens change by 1. The ones stay 2.”",
        steps="1. Build 32. 2. Take 1 rod: 22. 3. Put it back, add 1 rod: 42. 4. Say both sentences.",
        ell="Point to the Tens, then the Ones heading as you speak.", tier2="Students move a real rod on their own chart.",
        watch="Writing 33 or 31. Response: “We moved a ten rod, not a one.”"),
    _gd(point="Hundred square: up a row is 10 less, down a row is 10 more.", say="“Go down one row. What number?”", student="“10 more than 68 is 78.”",
        ell="Gesture up and down with your hand. Frame: “Down is 10 more.”", tier2="Put a finger on 68 and slide straight down.",
        watch="Moving right to 69. Response: “Right is 1 more. Down is 10 more.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Draw 1 rod fewer and 1 rod more.", say="“Which digit changed? Which stayed the same?”", ell="Partners say one sentence each.",
        tier2="Build with real base 10 and draw what you build.", watch="Drawing a cube instead of a rod. Response: “10 more needs a ten rod.”"),
    _gd(point="Left and right is 1; up and down is 10.", say="“Tiny moved left and right. Is that 10?”", student="“I disagree. 10 more than 33 is 43.”",
        ell="Teach “agree” (thumbs up) and “disagree” (thumbs down).", tier2="Compare: finger right one square, then down one row.",
        watch="Agreeing with Tiny. Response: “Count the squares from 33 to 43.”"),
    _gd(point="Use 10 more and 10 less when the start is missing.", say="“10 more than what is 43?”", ell="Read each sentence aloud before writing.",
        tier2="Use the hundred square: find 43, go up a row.", watch="Writing 53 for “10 more than ___ is 43”. Response: “Your number plus 10 must be 43.”",
        stuck="Do the first two first; they have the start number."),
    _gd(point="10¢ cheaper is 10 less.", say="“Cheaper means less money.”", ell="Teach “cheaper” and “price”. Frame: “10 less than 15 is ___.”",
        tier2="Use 10¢ and 1¢ coins: take one 10¢ away.", watch="Writing 14¢ (1 less). Response: “10¢ cheaper. Take away a ten.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Take away 1 rod, add 1 rod.", steps="1. 45 is 4 tens 5 ones. 2. 10 less: 3 tens 5 ones, 35. 3. 10 more: 5 tens 5 ones, 55.",
        tell="“Only the rods change. Keep the 5 ones.”", ell="Frame: “10 less than 45 is ___.”", tier2="Build 45 with real base 10.",
        watch="Writing 44 or 46. Response: “That is 1 less. Take a ten rod.”"),
    _gd(point="Fill a 10 less / 10 more table.", steps="1. Read the number. 2. Left: 1 ten less. 3. Right: 1 ten more. 4. Check the ones are the same.",
        tell="“Left is 10 less. Right is 10 more.”", ell="Point to each heading and read it aloud.", tier2="Cover one side of the table at a time.",
        watch="Swapping the columns. Response: “Which column says 10 less?”"),
    _gd(point="Hundred square: up and down.", steps="1. Find 47. 2. Up one row: 37. 3. Down one row: 57.",
        tell="“Straight up and straight down. Not left or right.”", ell="Gesture up and down. Frame: “Up is 10 less.”",
        tier2="Slide a finger straight up and down.", watch="Writing 46 and 48. Response: “That is left and right: 1 less, 1 more.”"),
    _gd(point="★★ Find the number from 10 less or 10 more.", steps="1. Row 1: 38 is 10 less, so the number is 48. 2. 10 more is 58. 3. Row 2: 90 is 10 more, so the number is 80, 10 less is 70.",
        tell="“Find the middle number first.”", ell="Read each row aloud with a partner.", tier2="Use a hundred square to move a row at a time.",
        watch="Writing 28 in the middle. Response: “The middle is 10 more than 38.”"),
    _gd(point="★★ Sentences, some with the start missing.", steps="1. Read the sentence. 2. 10 more: tens go up 1. 10 less: tens go down 1. 3. Missing start: do the opposite.",
        tell="“For a missing start, work backwards.”", ell="Frame: “10 more than ___ is ___.”", tier2="Use base 10 for each one.",
        watch="10 less than 15 is 14. Response: “Take a ten, not a one: 5.”"),
    _gd(point="★★ A column of the hundred square.", steps="1. Go down 10 each time: 16, 26, 36, 46, 56. 2. Look at the ones.",
        tell="“Each box is 10 more than the one above.”", ell="Frame: “The ones digit is always ___.”", tier2="Count in 10s from 16 on fingers.",
        watch="Writing 17 under 16. Response: “Down a row is 10 more.”", reveals="Sees the ones stay. Skip if overloaded."),
    _gd(point="★★★ 10 more is not the next ten.", steps="1. 36 is 3 tens 6 ones. 2. Add 1 rod: 4 tens 6 ones. 3. 46, not 40.",
        tell="“Keep the 6 ones.”", ell="Frame: “Tiny is not correct because ___.”", tier2="Add a real rod to 36.",
        watch="Agreeing (40). Response: “40 is only 4 more than 36.”", reveals="Avoids jumping to the next ten. Skip if overloaded."),
    _gd(point="★★★ Story: 10¢ more and 10¢ less.", steps="1. Kim: 10 more than 27 is 37. 2. Jo: 10 less than 27 is 17.",
        tell="“More is up a ten. Less is down a ten.”", ell="Read the story twice. Teach “more than” and “less than”.",
        tier2="Use 10¢ and 1¢ coins.", watch="28¢ and 26¢ (1 more, 1 less). Response: “10¢, not 1¢.”", reveals="Uses ±10 in a story. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Find 10 more and 10 less.", reveals="Finds 23 and 71.", ell="Read the sentences aloud.", tier2="Read aloud; allow base 10.",
        watch="14 or 80 (1 more, 1 less). Note it; do not correct during the exit ticket."),
    _gd(point="Explain why the ones stay the same.", reveals="Says True: only the tens change.", ell="Teach “true” and “false” before they start.",
        tier2="Read aloud; let them test one number with base 10.", watch="Circling False. Note it for tomorrow's 10s lesson."),
]): p["guide"] = g
