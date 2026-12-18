"""G1 · 10 more, 10 less.
Sources: WRM Y2 Autumn Block 2 Step 13 teaching slides and its Guide D teaching guide (Curriculum Hub; the guide lists
the worksheet questions: balloons, tables, hundred square, sentences, true or false). Pictures are redrawn for SPED/ELL:
a 10 less | Number | 10 more chart with base 10, number tables, big hundred-square windows and rows of 10 rolls."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd
from defs._g1_add_sub import to_chart, fit
from defs._g1_w10 import ml_chart, ml_table, hwin, rows10, eq, eqs
from defs._yb20 import vcol  # noqa: E402

BLU_HI, RED_HI, YEL_HI = "#cfe2fb", "#f8cfca", "#fdeebd"


def fruit_prices(items, s=64, gap=34):
    """fruit in a row with the old price on a tag under each one."""
    from defs._k_w13 import pic
    body = ""
    for i, (k, p) in enumerate(items):
        cx = 4 + s / 2 + i * (s + gap)
        body += pic(k, cx, 4 + s / 2, s * 0.92, None)
        body += (f'<rect x="{cx-30}" y="{s+12}" width="60" height="34" rx="6" fill="#fff8e1" stroke="#222" stroke-width="1.8"/>'
                 f'<text x="{cx}" y="{s+36}" font-family="Andika, sans-serif" font-size="22" text-anchor="middle">{p} dh</text>')
    return svg._svg(8 + len(items) * (s + gap) - gap, s + 52, body)


def mlc(n, show=(False, True, False), s=11, cw=None):
    """10 less | Number | 10 more chart like _g1_w10.ml_chart, but with no small write-in boxes: students draw base 10 in
    the empty columns and write the numbers in the sentence below (so the chart is not read as a number track)."""
    from defs._g1_w10 import _b10, HEAD, _F as F
    vals = (n - 10, n, n + 10)
    maxt = max(v // 10 for v in vals)
    cw = cw or max(150, maxt * (s + 4) + 2 * (s + 3) + 30)
    hh, bh, nh = 34, 10 * s + 24, 46
    body = ""
    for i, (lab, v, sh) in enumerate(zip(("10 less", "Number", "10 more"), vals, show)):
        x = 4 + i * cw
        body += (f'<rect x="{x}" y="4" width="{cw}" height="{hh}" fill="{HEAD}" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+cw/2}" y="{4+hh/2+8}" {F} font-size="21" font-weight="700" text-anchor="middle">{lab}</text>'
                 f'<rect x="{x}" y="{4+hh}" width="{cw}" height="{bh + (nh if not sh else 0)}" fill="#fdfdfd" stroke="#222" stroke-width="2"/>')
        if sh:
            body += _b10(x + 12, 4 + hh + 12, v // 10, v % 10, s)
            body += (f'<rect x="{x}" y="{4+hh+bh}" width="{cw}" height="{nh}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
                     f'<text x="{x+cw/2}" y="{4+hh+bh+nh/2+11}" {F} font-size="30" text-anchor="middle">{v}</text>')
    return svg._svg(8 + 3 * cw, 8 + hh + bh + nh, body).replace('<svg ', '<svg data-write="1" ', 1)


def pencils_ab(a=150, b=230):
    """two pencils, A on top and B below, starting at the same place (compare length)."""
    body = ""
    for i, (lab, n) in enumerate((("A", a), ("B", b))):
        y = 10 + i * 46
        body += (f'<text x="6" y="{y+22}" font-family="Andika, sans-serif" font-size="26" font-weight="700">{lab}</text>'
                 f'<rect x="40" y="{y}" width="{n-26}" height="28" fill="#f2c300" stroke="#222" stroke-width="2"/>'
                 f'<polygon points="{40+n-26},{y} {40+n},{y+14} {40+n-26},{y+28}" fill="#f4d9a6" stroke="#222" stroke-width="2"/>')
    return svg._svg(max(a, b) + 50, 104, body)

L = dict(
    id="G1_10_more_10_less", warm_h=30, check_h=46,
    tools=["rod", "cube", "hundred", "pvchart", "numberline"],
    grade="Grade 1",
    title="10 more, 10 less",
    ican="I can find 10 more and 10 less than a number.",
    ccss="1.NBT.C.5",
    wrm="WRM Year 2 · Autumn Block 2 · Step 13",
    warm_domains=["Count", "Subtract", "Data", "Shapes"],
    warm=[
        dict(low=dict(q=f'Count in 3s.<p class="big">3, 6, 9, {SBOX}</p>', a="12", slide="Count in 3s: 3, 6, 9, ___"),
             high=dict(q=f'<p class="big">34 + 52 = {SBOX}</p>', a="86", slide="34 + 52 = ___")),
        dict(low=dict(q=f'<p class="big">8 − 3 = {SBOX}</p>', a="5", slide="8 − 3 = ___"),
             high=dict(q=f'<p class="big">14 − 6 = {SBOX}</p>', a="8", slide="14 − 6 = ___")),
        dict(low=dict(q=f'Fruit vote: apple 3, date 5, banana 2. Which has the <b>most</b> votes?{choices(["apple", "date", "banana"])}', a="date (5 votes)", slide="Fruit vote: apple 3, date 5, banana 2. Which has the most votes?"),
             high=dict(q=f'Which kind has the <b>most</b>? {SBOX}<p class="big">● ▲ ● ■ ▲ ● ● ■ ▲ ●</p>', a="● (5 ●, 3 ▲, 2 ■)", slide="Which kind has the most? ● ▲ ● ■ ▲ ● ● ■ ▲ ●")),
        dict(low=dict(q=f'Circle the <b>square</b>. <div class="vis">{svg.shapes_row()}</div>', a="the square", slide="Circle the square."),
             high=dict(q=f'A circle has {SBOX} corners.', a="0", slide="A circle has ___ corners.")),
    ],
    prereq=[
        dict(q=f'Count in 10s.<p class="big">20, {SBOX}, 40</p>', a="30", slide="Count in 10s: 20, ___, 40"),
        dict(q=f'<div class="vis">{svg.base10(5, 6)}</div><p class="frame">{SBOX} tens {SBOX} ones</p>', a="5 tens 6 ones", slide="56 = ___ tens and ___ ones"),
        dict(q=f'<p class="big">1 less than 17 is {SBOX}</p>', a="16", slide="1 less than 17 is ___"),
    ],
    intro=dict(
        vocab=[("10 more", "1 more ten"), ("10 less", "1 less ten"), ("stays the same", "does not change")],
        svg=mlc(56, show=(True, True, True), s=13),
        rule="10 more: add 1 ten. 10 less: take away 1 ten. The ones stay the same.",
        stem="10 more than ___ is ___. 10 less than ___ is ___.",
    ),
    ido=[
        dict(wide=True, prompt="Find 10 less and 10 more than 32.", svg=mlc(32, show=(True, True, True), s=13),
             work=eqs("10 less than 32 is {B}", "10 more than 32 is {B}"), a="22 · 42",
             notes="DO: Build 32. Take away 1 rod: 22. Put it back and add 1 rod: 42. ASK: 'What do you notice about the tens? About the ones?' (tens change by 1, ones stay 2)."),
        dict(prompt="Find 10 less and 10 more than 68.", svg=hwin(51, rows=3, cols=10, hi={68: YEL_HI, 58: BLU_HI, 78: RED_HI}, cell=46),
             work=eq("10 less: {B} &nbsp; 10 more: {B}"), a="58 · 78",
             notes="Point to 68. 'Go up one row: 58. That is 10 less. Go down one row: 78. That is 10 more.' Eman says: 'When I add or subtract 10, the ones digit stays the same.' ASK: 'Where are the numbers on the square?' (straight above and below)."),
    ],
    wedo=[
        dict(wide=True, prompt="Use base 10. Find 10 less and 10 more than 29.", svg=mlc(29, show=(False, True, False), s=14, cw=150),
             work=eq("10 less: {B} &nbsp; 10 more: {B}"), a="19 · 39",
             notes="Partners: A draws 29 with 1 rod fewer, B draws 29 with 1 rod more. ASK: 'Which digit changed? Which stayed the same?'"),
        dict(prompt="Dana says: “10 more than 33 is 34. 10 less than 33 is 32.” Circle Yes or No.", svg=hwin(21, rows=3, cols=10, hi={33: YEL_HI, 32: RED_HI, 34: RED_HI}, cell=46),
             work=yes_no() + eq("10 more: {B} &nbsp; 10 less: {B}"), a="No. Dana found 1 more and 1 less. 10 more is 43, 10 less is 23.",
             notes="ASK: 'Dana moved left and right. Is that 10?' Point down a row: 43. Up a row: 23. SAY: 'Down a row is 10 more. Up a row is 10 less.'"),
        dict(prompt="Complete the sentences.", work=eqs("10 more than 23 is {B}", "10 less than 23 is {B}", "10 more than {B} is 43", "10 less than {B} is 73"), a="33 · 13 · 33 · 83",
             notes="ASK: 'In the last two the start number is missing. 10 more than what is 43? Think: 10 less than 43.' (33). '10 less than what is 73?' (83)."),
        dict(prompt="Each fruit costs 10 dh less. Write the new prices.",
             svg=fruit_prices([("apple", 15), ("pear", 22), ("banana", 35), ("orange", 86)]),
             work=eqs("15 dh → {S} dh &nbsp; 22 dh → {S} dh", "35 dh → {S} dh &nbsp; 86 dh → {S} dh"), a="5 dh · 12 dh · 25 dh · 76 dh",
             notes="SAY: 'The price is 10 dirhams less. 10 less: take away 1 ten.' ASK: 'What is 10 less than 15?' (5). Partners do the rest."),
    ],
    youdo=[
        dict(stars=1, prompt="Complete the table.", svg=ml_table([(None, 24, None), (None, 61, None)]),
             work="", a="14, 34 · 51, 71"),
        dict(stars=1, wide=True, prompt="Find 10 less and 10 more than 45.", svg=mlc(45, show=(False, True, False), s=14, cw=150),
             work=eqs("10 less: {B} &nbsp; 10 more: {B}"), a="35 · 55"),
        dict(stars=1, prompt="Write 10 less and 10 more than 47.", svg=hwin(31, rows=3, cols=10, blanks=(37, 57), hi={47: YEL_HI, 37: BLU_HI, 57: RED_HI}, cell=40),
             work=eq("10 less: {B} &nbsp; 10 more: {B}"), a="37 · 57"),
        dict(stars=2, prompt="Write the answers under the line.", svg=svg.side_by_side(vcol("15", "10", "+", heads="TO"), vcol("72", "10", "−", heads="TO"), gap=50).replace('<svg ', '<svg data-write="1" ', 1),
             work="", a="25 · 62"),
        dict(stars=2, prompt="Complete the column. Look at the ones digit.", svg=hwin(16, rows=5, cols=1, blanks=(26, 46), cell=52),
             work=eq("The ones digit is always {S}."), a="26 · 46 · the ones digit is always 6"),
        dict(stars=2, prompt="Complete the table.", svg=ml_table([(38, None, None), (None, None, 90)]),
             work="", a="38, 48, 58 · 70, 80, 90"),
        dict(stars=3, prompt="Mo has QR 27. Khadija has QR 10 more than Mo. Joud has QR 10 less than Mo. Write how much Khadija and Joud have.",
             work=eqs("Khadija has QR {B}", "Joud has QR {B}"), a="Khadija QR 37 · Joud QR 17"),
        dict(stars=3, prompt="Talal says: “10 more than 36 is 40.” Circle Yes or No.", svg=fit(to_chart([(3, 6)], s=12, cs=19), 260),
             work=yes_no() + eq("10 more than 36 is {B}"), a="No. 40 is only 4 more. 10 more than 36 is 46."),
    ],
    exit=[
        dict(wide=True, prompt="Complete the sentences.", work=eqs("10 more than 13 is {B}", "10 less than 81 is {B}"), a="23 · 71"),
        dict(wide=True, prompt="Circle True or False: “For 10 more or 10 less, the ones digit stays the same.”",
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
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, count in 3s, length, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s: 10, 20, 30, 40, 50.</li><li>Tens and ones: 56 is 5 tens and 6 ones.</li><li>1 less than 17 is 16.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say how many tens are in a 2-digit number, stop. Build 2 or 3 numbers with base 10 first.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>10 more</b> = one more ten</li><li><b>10 less</b> = one less ten</li><li><b>stays the same</b> = does not change</li></ul>
<h4>Teacher words</h4><ul><li>“10 more means one more ten. Add a ten rod.”</li><li>“10 less means one less ten. Take a ten rod away.”</li><li>“What stayed the same? What changed?”</li><li>“On the hundred square, go down a row for 10 more.”</li></ul>
<h4>Routine</h4><p>See it, move the rod, say it, write it. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count in 10s: one more ten is 10 more.</li><li>Build 32 with base 10; add a rod, take a rod.</li><li>Name what stayed the same: the ones.</li><li>Hundred square: down a row is +10, up a row is −10.</li></ol>
<h4>Watch for</h4><ul><li><b>Changes the ones (56 to 57):</b> “Add a ten rod, not a one. Which column changed?”</li><li><b>Jumps to the next ten (36 to 40):</b> “40 is only 4 more.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A says the 10 more sentence, partner B the 10 less sentence. Swap.</p>
<h4>Watch for</h4><ul><li><b>Dana: 10 more than 33 is 34:</b> “Down a row is 10. Right one square is 1.”</li><li><b>Says “one more” for 10 more:</b> chorus “ten more, ten less” holding a rod.</li></ul>
<h4>If stuck</h4><p>Go back to the hundred square and move one row down or up, then back to base 10.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and a hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: add or take 1 rod, say 10 more / 10 less, the ones stay the same. Leave the missing-start sentences and the ★★★ problems until the base 10 move is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>10 more than 13 is 23; 10 less than 81 is 71. Shows: finds 10 more and 10 less.</li><li>True: the ones digit does not change. Shows: justifies why.</li></ul>
<h4>Show call</h4><p>Show 56 in base 10: “Show me 10 more, then 10 less. Which digit never changed?” (the 6)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“10 more than ___ is ___. 10 less than ___ is ___.” “The ones stay the same.”</p><h4>Support</h4><p>Base 10 and hundred squares on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 0, "to": 12, "hide": [12], "marker": 9}, {"k": "unitmeasure"}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud. Frames: “12 − 5 = ___.” “Pencil ___ is longer.”",
    tier2="Read every box aloud. Allow cubes, a number track and base 10. Help: count back 5 from 12; count in 3s on the track; line up two real pencils; make 10 for 8 + 7.",
    watch="Box 3: circling the pencil that looks bigger at one end. Response: “Both start at the same place. Which one goes further?”")
_HS = lambda first, last, **k: dict({"k": "hundred", "end": 100, "window": [first, last]}, **k)
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 10s.",
        steps=["Say 10, 20.", "Count on 1 ten: 30.", "Write 30."],
        tools=[_HS(1, 50, multiples=10, hide=[30]), {"k": "bundles", "tens": 4, "ones": 0}],
        point="Count in 10s: each count is 1 more ten.", say="“10, 20 ... keep going.”", ell="Count in 10s chorally, a finger for each ten.",
        tier2="Lay down ten rods one at a time while counting.", watch="Saying 21 after 20. Response: “We count in tens: 10, 20, 30.”"),
    _gd(intro="In this problem we count the tens and ones in 56.",
        steps=["Count the rods: 5 tens.", "Count the cubes: 6 ones.", "Write 5 tens 6 ones."],
        tools=[{"k": "bundles", "tens": 5, "ones": 6}, {"k": "pvchart", "cols": ["T", "O"], "digits": 56}],
        point="Tens and ones in a 2-digit number.", say="“How many tens? How many ones?”", ell="Point to a rod: “ten”, a cube: “one”. Frame: “___ tens ___ ones.”",
        tier2="Touch-count the rods, then the cubes.", watch="Writing 6 tens 5 ones. Response: “Rods are tens. Count the rods.”",
        stuck="Gate: if tens and ones are not secure, build 2 or 3 numbers with base 10 before the lesson."),
    _gd(intro="In this problem we find 1 less than 17.",
        steps=["Find 17 on the track.", "Step back 1.", "Write 16."],
        tools=[{"k": "numbertrack", "from": 14, "to": 18, "hide": [16], "marker": 17}],
        point="1 less: the number just before.", say="“1 less than 17?”", ell="Frame: “1 less than 17 is ___.”",
        tier2="Use a number track and step one square.", watch="Writing 18 for 1 less. Response: “Less goes back.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: 10 more, 10 less, stays the same.",
                       steps=["Build 56 with base 10.", "Add 1 rod: 66. Say “10 more”.", "Take 1 rod from 56: 46. Say “10 less”.", "Point to the ones: “They stay the same.”"],
                       tools=[{"k": "bundles", "tens": 5, "ones": 6}, _HS(41, 70, shade=[46, 56, 66])],
                       point="10 more is one more ten; 10 less is one less ten. The ones stay the same, because we only move a ten rod, never a one.",
                       ell="Pre-teach 3 words only: 10 more, 10 less, stays the same. Hold up a rod when you say “ten”. Arabic: أكثر بعشرة (akthar bi-'ashara), أقل بعشرة (aqall bi-'ashara).",
                       student="“10 more than 56 is 66. 10 less than 56 is 46. The ones stay the same.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: add and remove a real rod on the chart before writing.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we find 10 less and 10 more than 32.",
        steps=["Build 32: 3 rods, 2 cubes.", "Take 1 rod: 22.", "Put it back. Add 1 rod: 42.", "Say both sentences."],
        tools=[{"k": "bundles", "tens": 3, "ones": 2}, {"k": "numberline", "from": 20, "to": 44, "labels": [22, 32, 42], "jumps": [[32, 42, "+10"], [32, 22, "−10"]]}],
        point="Add or take 1 rod: the tens change by 1, the ones stay. 32 has 2 ones before and after.", say="“What do you notice about the tens? The ones?”", student="“The tens change by 1. The ones stay 2.”",
        ell="Point to the Tens, then the Ones heading as you speak.", tier2="Students move a real rod on their own chart.",
        watch="Writing 33 or 31. Response: “We moved a ten rod, not a one.”"),
    _gd(intro="In this problem we use the hundred square to find 10 less and 10 more than 68.",
        steps=["Find 68.", "Go up 1 row: 58. That is 10 less.", "Go down 1 row: 78. That is 10 more."],
        tools=[_HS(51, 80, shade=[58, 68, 78])],
        point="Hundred square: up a row is 10 less, down a row is 10 more, because each row holds 10 numbers.", say="“Go down one row. What number?”", student="“10 more than 68 is 78.”",
        ell="Gesture up and down with your hand. Frame: “Down is 10 more.”", tier2="Put a finger on 68 and slide straight down.",
        watch="Moving right to 69. Response: “Right is 1 more. Down is 10 more.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we draw base 10 to find 10 less and 10 more than 29.",
        steps=["Build 29: 2 rods, 9 cubes.", "10 less: take 1 rod. Draw 19.", "10 more: add 1 rod. Draw 39.", "Write 19 and 39."],
        tools=[{"k": "bundles", "tens": 2, "ones": 9}, {"k": "pvchart", "cols": ["T", "O"], "digits": 29}],
        point="Draw 1 rod fewer and 1 rod more. The 9 ones do not change.", say="“Which digit changed? Which stayed the same?”", ell="Partners say one sentence each.",
        tier2="Build with real base 10 and draw what you build.", watch="Drawing a cube instead of a rod, or writing 30 for 10 more. Response: “10 more needs a ten rod. Keep the 9 ones.”"),
    _gd(intro="In this problem we check Dana's answers on the hundred square.",
        steps=["Find 33.", "Dana moved left and right: that is 1.", "Go down 1 row: 43. Go up 1 row: 23.", "Circle No. Write 43 and 23."],
        tools=[_HS(21, 50, shade=[23, 33, 43])],
        point="Left and right is 1; up and down is 10.", say="“Dana moved left and right. Is that 10?”", student="“I disagree. 10 more than 33 is 43.”",
        ell="Teach “agree” (thumbs up) and “disagree” (thumbs down).", tier2="Compare: finger right one square, then down one row.",
        watch="Agreeing with Dana. Response: “Count the squares from 33 to 43.”"),
    _gd(intro="In this problem we complete 4 sentences.",
        steps=["Read the sentence.", "10 more: tens go up 1. 10 less: tens go down 1.", "Missing start: 10 more than what is 43? Think 10 less than 43.", "Write the number."],
        tools=[_HS(1, 90, shade=[13, 23, 33, 43, 73, 83]), {"k": "bundles", "tens": 2, "ones": 3}],
        point="Use 10 more and 10 less when the start is missing: undo it with the inverse.", say="“10 more than what is 43?”", ell="Read each sentence aloud before writing.",
        tier2="Use the hundred square: find 43, go up a row.", watch="Writing 53 for “10 more than ___ is 43”. Response: “Your number plus 10 must be 43.”",
        stuck="Do the first two first; they have the start number."),
    _gd(intro="In this problem each fruit costs 10 dh less.",
        steps=["Read the old price.", "10 dh less: take 1 ten.", "Write the new price."],
        tools=[{"k": "coins", "coins": [10, 5]}, _HS(1, 90, shade=[15, 22, 35, 86])],
        point="10 dh less is 10 less: only the tens change.", say="“The price is 10 dirhams less.”", ell="Teach “price” and “dh” (dirhams). Frame: “10 less than 15 is ___.”",
        tier2="Use 10 dh and 1 dh coins: take one 10 dh coin away.", watch="Writing 14 dh (1 less). Response: “10 dh less. Take away a ten.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we complete a 10 less and 10 more table.",
        point="Fill a 10 less / 10 more table.", steps=["Read the number.", "Left: 1 ten less.", "Right: 1 ten more.", "Check the ones are the same."],
        tools=[_HS(11, 80, shade=[14, 24, 34, 51, 61, 71])],
        tell="“Left is 10 less. Right is 10 more.”", ell="Point to each heading and read it aloud.", tier2="Cover one side of the table at a time.",
        watch="Swapping the columns. Response: “Which column says 10 less?”"),
    _gd(intro="In this problem we find 10 less and 10 more than 45.",
        point="Take away 1 rod, add 1 rod.", steps=["45 is 4 tens 5 ones.", "10 less: 3 tens 5 ones, 35.", "10 more: 5 tens 5 ones, 55."],
        tools=[{"k": "bundles", "tens": 4, "ones": 5}, {"k": "pvchart", "cols": ["T", "O"], "digits": 45}],
        tell="“Only the rods change. Keep the 5 ones.”", ell="Frame: “10 less than 45 is ___.”", tier2="Build 45 with real base 10.",
        watch="Writing 44 or 46. Response: “That is 1 less. Take a ten rod.”"),
    _gd(intro="In this problem we use the hundred square around 47.",
        point="Hundred square: up and down.", steps=["Find 47.", "Up one row: 37.", "Down one row: 57."],
        tools=[_HS(31, 60, hide=[37, 57], shade=[47])],
        tell="“Straight up and straight down. Not left or right.”", ell="Gesture up and down. Frame: “Up is 10 less.”",
        tier2="Slide a finger straight up and down.", watch="Writing 46 and 48. Response: “That is left and right: 1 less, 1 more.”"),
    _gd(intro="In this problem we add 10 and subtract 10 in columns.",
        point="★★ In a column the tens sit under the tens. + 10 adds 1 ten, − 10 takes 1 ten; the ones digit stays the same.", steps=["Start with the ones: 5 + 0 = 5. Write 5.", "Tens: 1 + 1 = 2. Write 2: 25.", "Ones: 2 − 0 = 2. Tens: 7 − 1 = 6: 62."],
        tools=[{"k": "column", "op": "+", "a": 15, "b": 10}, {"k": "column", "op": "-", "a": 72, "b": 10}, {"k": "bundles", "tens": 1, "ones": 5}],
        tell="“Ones first. Then the tens. Only the tens change.”", ell="Frame: “15 + 10 = ___. 72 − 10 = ___.”", tier2="Build 15 with base 10 and add 1 rod; build 72 and take 1 rod.",
        watch="Adding 1 to the ones (16) or writing 11 in the tens. Response: “The 1 in 10 is in the tens. Add it to the tens.”"),
    _gd(intro="In this problem we complete a column of the hundred square.",
        point="★★ Down a column each number is 10 more; the ones digit stays 6.", steps=["Go down 10 each time: 16, 26, 36, 46, 56.", "Look at the ones digit."],
        tools=[_HS(11, 60, hide=[26, 46], shade=[16, 36, 56])],
        tell="“Each box is 10 more than the one above.”", ell="Frame: “The ones digit is always ___.”", tier2="Count in 10s from 16 on fingers.",
        watch="Writing 17 under 16. Response: “Down a row is 10 more.”", reveals="Sees the ones stay. Skip if overloaded."),
    _gd(intro="In this problem we complete a table with the middle number missing.",
        point="★★ Find the number from 10 less or 10 more.", steps=["Row 1: 38 is 10 less, so the number is 48.", "10 more than 48 is 58.", "Row 2: 90 is 10 more, so the number is 80.", "10 less than 80 is 70."],
        tools=[_HS(31, 90, shade=[38, 48, 58, 70, 80, 90])],
        tell="“Find the middle number first.”", ell="Read each row aloud with a partner.", tier2="Use a hundred square to move a row at a time.",
        watch="Writing 28 in the middle. Response: “The middle is 10 more than 38.”"),
    _gd(intro="In this problem Khadija has QR 10 more than Mo, and Joud has QR 10 less.",
        point="★★★ Story: QR 10 more and QR 10 less.", steps=["Mo has QR 27.", "Khadija: 10 more than 27 is 37.", "Joud: 10 less than 27 is 17."],
        tools=[{"k": "coins", "bills": [10, 10, 5, 1, 1], "coins": []}, {"k": "bundles", "tens": 2, "ones": 7}],
        tell="“More is up a ten. Less is down a ten.”", ell="Read the story twice. Teach “more than” and “less than”.",
        tier2="Use QR 10 and QR 1 notes.", watch="QR 28 and QR 26 (1 more, 1 less). Response: “QR 10, not QR 1.”", reveals="Uses 10 more and 10 less in a story. Skip if overloaded."),
    _gd(intro="In this problem we check Talal's answer for 10 more than 36.",
        point="★★★ 10 more is not the next ten: add 1 rod and keep the 6 ones.", steps=["36 is 3 tens 6 ones.", "Add 1 rod: 4 tens 6 ones.", "46, not 40. Circle No."],
        tools=[{"k": "bundles", "tens": 3, "ones": 6}, {"k": "numberline", "from": 30, "to": 50, "labels": [30, 36, 40, 46, 50], "jumps": [[36, 46, "+10"]]}],
        tell="“Keep the 6 ones.”", ell="Frame: “Talal is not right because ___.”", tier2="Add a real rod to 36.",
        watch="Agreeing (40). Response: “40 is only 4 more than 36.”", reveals="Avoids jumping to the next ten. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find 10 more than 13 and 10 less than 81.",
        steps=["10 more: add 1 ten.", "10 less: take 1 ten.", "Write each number."],
        tools=[_HS(1, 90, shade=[13, 81])],
        point="Find 10 more and 10 less.", reveals="Finds 23 and 71.", ell="Read the sentences aloud.", tier2="Read aloud; allow base 10.",
        watch="14 or 80 (1 more, 1 less). Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we decide if the ones digit stays the same.",
        steps=["Test a number: 56.", "10 more is 66. 10 less is 46.", "The ones stay 6. Circle True."],
        tools=[{"k": "bundles", "tens": 5, "ones": 6}],
        point="Explain why the ones stay the same.", reveals="Says True: only the tens change.", ell="Teach “true” and “false” before they start.",
        tier2="Read aloud; let them test one number with base 10.", watch="Circling False. Note it for tomorrow's 10s lesson."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
from defs._k_w09 import trk as _trk
L["warm4"] = [
    dict(q='<p class="big">12 − 5 =</p>', a="7", slide="12 − 5 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Count in 3s.<div class="vis">{_trk([3, 6, 9, None], cell=62, h=58, fs=27)}</div>', a="12",
         slide="Count in 3s: 3, 6, 9, ___", strand="Count", when="last month", calc=False),
    dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{pencils_ab(150, 230)}</div>{choices(["A", "B"])}', a="B",
         slide="Circle the longer pencil: A or B.", strand="Length", when="last term", calc=False),
    dict(q='<p class="big">8 + 7 =</p>', a="15", slide="8 + 7 = ___", strand="Add", when="fluency", calc=True),
]
L["student_intro"] = "In this lesson we will find 10 more and 10 less than a number. We will see that the ones stay the same."


# ---------- 26 Nov (Tim, HANDOFF 1, 2, 3): visual / concrete support card on every problem, warm-up guides ----------
def _sup(p, concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    p["guide"] = p.get("guide", "") + _gd(support=d)


def _b(n): return {"k": "bundles", "tens": n // 10, "ones": n % 10}


def _ml(n):
    """support card for one 10 less / 10 more problem around n."""
    return dict(concrete=[f"Build {n} with rods and cubes.", f"Take 1 rod away. Count: {n - 10}.", f"Put it back. Add 1 rod. Count: {n + 10}."],
                visual=[f"Find {n} on the hundred square.", f"Move up 1 row: {n - 10}.", f"Move down 1 row: {n + 10}."],
                say=f"“We move 1 ten. The {n % 10} ones stay the same.”",
                tools=[_b(n), _HS(max(1, (n - 10) // 10 * 10 - 9), min(100, (n + 10) // 10 * 10 + 10), shade=[n - 10, n, n + 10])])


for p, s in zip(L["prereq"], [
    dict(concrete=["Lay down 2 rods: 10, 20.", "Lay down 1 more rod. Count: 30.", "Lay down 1 more rod: 40."],
         visual=["Draw 4 rods in a row.", "Count in 10s under each: 10, 20, 30, 40."],
         say="“Each rod is 1 ten. 20, then 1 more ten is 30.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}, _HS(1, 50, multiples=10, hide=[30])]),
    dict(concrete=["Build 56 with 5 rods and 6 cubes.", "Count the rods in 10s: 50.", "Count the cubes: 6."],
         visual=["Sketch 5 sticks and 6 dots.", "Write T over the sticks, O over the dots."],
         say="“5 rods are 5 tens. 6 cubes are 6 ones.”", tools=[_b(56), {"k": "pvchart", "cols": ["T", "O"], "digits": 56}]),
    dict(concrete=["Make a tower of 17 cubes.", "Take 1 cube off.", "Count what is left: 16."],
         visual=["Draw a number track 14 to 18.", "Put a finger on 17. Step back 1 box."],
         say="“1 less is the number just before.”", tools=[{"k": "numbertrack", "from": 14, "to": 18, "hide": [16], "marker": 17}, {"k": "tenframe", "count": 10, "count2": 7}]),
]): _sup(p, **s)
for p, n in zip(L["ido"], [32, 68]): _sup(p, **_ml(n))
_sup(L["wedo"][0], **_ml(29))
_sup(L["wedo"][1], concrete=["Build 33 with rods and cubes.", "Add 1 cube: 34. That is 1 more.", "Take the cube away. Add 1 rod: 43. That is 10 more."],
     visual=["On the hundred square, find 33.", "Right 1 square is 34: 1 more.", "Down 1 row is 43: 10 more."],
     say="“A cube is 1. A rod is 10. Dana moved 1, not 10.”", tools=[_b(33), _HS(21, 50, shade=[23, 33, 43])])
_sup(L["wedo"][2], concrete=["Build 23. Add 1 rod: 33. Take 1 rod from 23: 13.", "Build 43. Take 1 rod: 33. So 10 more than 33 is 43.", "Build 73. Add 1 rod: 83."],
     visual=["Draw a jump of +10 on a number line from 33 to 43.", "Read the jump backwards to find the start."],
     say="“The start is missing. We undo the 10.”", tools=[_b(43), {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "all", "jumps": [[33, 43, "+10"], [83, 73, "−10"]]}])
_sup(L["wedo"][3], concrete=["Make 15 dh with a 10 dh coin and 5 dh coins.", "Take the 10 dh coin away: 5 dh left.", "Do the same for 22, 35 and 86."],
     visual=["Draw each price as tens sticks and ones dots.", "Cross out 1 stick for each price."],
     say="“10 dh less: take away 1 ten. The ones stay.”", tools=[{"k": "coins", "coins": [10, 5], "price": "15 dh"}, _HS(1, 90, shade=[5, 15, 12, 22, 25, 35, 76, 86])])
_sup(L["youdo"][0], concrete=["Build 24. Take 1 rod: 14. Add 1 rod to 24: 34.", "Build 61. Take 1 rod: 51. Add 1 rod to 61: 71."],
     visual=["Find 24 and 61 on the hundred square.", "Up 1 row for 10 less, down 1 row for 10 more."],
     say="“Left is 10 less. Right is 10 more. The ones stay.”", tools=[_b(24), _HS(11, 80, shade=[14, 24, 34, 51, 61, 71])])
_sup(L["youdo"][1], **_ml(45))
_sup(L["youdo"][2], **_ml(47))
_sup(L["youdo"][3], concrete=["Build 15 on a tens and ones mat.", "Add 1 rod to the tens side: 25.", "Build 72. Take 1 rod from the tens side: 62."],
     visual=["Sketch the column: tens sticks over tens, ones dots over ones.", "Cross out or add 1 stick in the tens column."],
     say="“The 10 is 1 ten and 0 ones. Only the tens digit changes.”", tools=[{"k": "pvchart", "cols": ["T", "O"], "digits": 15}, {"k": "column", "op": "-", "a": 72, "b": 10}])
_sup(L["youdo"][4], concrete=["Build 16 with 1 rod and 6 cubes.", "Add 1 rod each time: 26, 36, 46, 56.", "The 6 cubes never move."],
     visual=["Shade the 16 column on a hundred square.", "Read down: 16, 26, 36, 46, 56."],
     say="“Each step down is 1 more ten. The 6 ones stay.”", tools=[_b(16), _HS(11, 60, hide=[26, 46], shade=[16, 36, 56])])
_sup(L["youdo"][5], concrete=["Row 1: build 38. Add 1 rod: 48. Add 1 more rod: 58.", "Row 2: build 90. Take 1 rod: 80. Take 1 more rod: 70."],
     visual=["Mark 38, 48, 58 on a 10s number line.", "Mark 90, 80, 70 with jumps back."],
     say="“Find the middle number first. Then 1 more ten.”", tools=[_b(38), {"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": "all", "jumps": [[38, 48, "+10"], [48, 58, "+10"], [90, 80, "−10"], [80, 70, "−10"]]}])
_sup(L["youdo"][6], concrete=["Make Mo's QR 27: two QR 10 notes, 7 ones.", "Khadija: add one QR 10 note: QR 37.", "Joud: take one QR 10 note away: QR 17."],
     visual=["Draw 3 bars: Khadija, Mo, Joud.", "Khadija's bar is 1 ten longer. Joud's bar is 1 ten shorter."],
     say="“More is 1 more ten. Less is 1 less ten.”", tools=[{"k": "coins", "bills": [10, 10, 5, 1, 1], "coins": [], "price": "QR 27"}, _b(27)])
_sup(L["youdo"][7], concrete=["Build 36: 3 rods, 6 cubes.", "Add 1 rod. Count: 46.", "Count from 36 to 40: only 4."],
     visual=["Draw a number line 30 to 50.", "Jump +10 from 36: land on 46, not 40."],
     say="“Add 1 rod. Keep the 6 ones.”", tools=[_b(36), {"k": "numberline", "from": 30, "to": 50, "labels": [30, 36, 40, 46, 50], "jumps": [[36, 46, "+10"]]}])
_sup(L["exit"][0], concrete=["Build 13. Add 1 rod: 23.", "Build 81. Take 1 rod: 71."],
     visual=["Find 13 on the hundred square. Down 1 row: 23.", "Find 81. Up 1 row: 71."],
     say="“10 more: 1 more ten. 10 less: 1 less ten.”", tools=[_b(13), _HS(1, 90, shade=[13, 23, 71, 81])])
_sup(L["exit"][1], concrete=["Build 56. Add 1 rod: 66. Take 2 rods: 46.", "Look at the cubes: always 6."],
     visual=["Write 46, 56, 66 in a column.", "Circle the ones digit in each: 6, 6, 6."],
     say="“We move only rods, so the ones digit stays the same.”", tools=[_b(56), _HS(41, 70, shade=[46, 56, 66])])

L["warm4_guides"] = [
    _gd(intro="In this box we subtract 5 from 12.", steps=["Show 12: a full ten frame and 2.", "Take away the 2. Then take away 3 more.", "Write 7."],
        point="12 − 5: take 2 to get to 10, then 3 more. 5 is 2 and 3.", ell="Frame: “12 − 5 = ___.”", tier2="Use 12 counters on two ten frames.",
        watch="Counting 12 as the first number back (answer 8). Response: “Take away 1 counter for each count.”",
        tools=[{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}],
        support=dict(concrete=["Put 12 counters on two ten frames.", "Take 2 off the small frame.", "Take 3 off the full frame. Count: 7."],
                     visual=["Draw a number line 0 to 12.", "Jump back 2 to 10, then 3 to 7."],
                     say="“5 is 2 and 3. Back to 10, then 3 more.”", tools=[{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}])),
    _gd(intro="In this box we count in 3s.", steps=["Point to 3, 6, 9.", "Count on 3 more: 10, 11, 12.", "Write 12."],
        point="Each step is 3 more, so we count on 3 from 9.", ell="Count aloud together: “3, 6, 9, ___.”", tier2="Use cubes in towers of 3.",
        watch="Writing 10 (1 more). Response: “We count in 3s. 9, then 3 more.”",
        tools=[{"k": "numbertrack", "from": 0, "to": 12, "hide": [12], "marker": 9}],
        support=dict(concrete=["Make 4 towers of 3 cubes.", "Count the towers: 3, 6, 9, 12."],
                     visual=["Draw a number track 0 to 12.", "Jump 3 boxes each time from 0."],
                     say="“Count in 3s: each jump is 3.”", tools=[{"k": "numbertrack", "from": 0, "to": 12, "hide": [12], "marker": 9}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}])),
    _gd(intro="In this box we compare the length of 2 pencils.", steps=["Look: both pencils start at the same place.", "Find the end that goes further.", "Circle B."],
        point="Line up the starts. The one that goes further is longer.", ell="Frame: “Pencil ___ is longer.”", tier2="Line up 2 real pencils at one end.",
        watch="Looking only at the tips. Response: “Both start at the same line. Which one goes further?”",
        tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 9, "color": "yellow"}], "unit": "cubes"}],
        support=dict(concrete=["Line up 2 real pencils on a desk edge.", "Point to the end that sticks out.", "Count cubes along each one."],
                     visual=["Draw a start line.", "Draw A 6 cubes long, B 9 cubes long."],
                     say="“Same start. B goes further, so B is longer.”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 9, "color": "yellow"}], "unit": "cubes", "units": True}])),
    _gd(intro="In this box we add 8 and 7.", steps=["Show 8 on a ten frame.", "Move 2 from the 7 to make 10.", "10 and 5 is 15. Write 15."],
        point="Make 10 first: 8 + 2 = 10, then 5 more. 7 is 2 and 5.", ell="Frame: “8 + 7 = ___.”", tier2="Use two ten frames and counters.",
        watch="Answer 14 or 16 (counting on wrong). Response: “Fill the frame first. How many left over?”",
        tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}],
        support=dict(concrete=["Put 8 red counters and 7 yellow on two ten frames.", "Move 2 yellow to fill the first frame.", "Count: 10 and 5 is 15."],
                     visual=["Draw a number line 0 to 20.", "Jump from 8 to 10, then 5 more to 15."],
                     say="“Make 10 first. 10 and 5 is 15.”", tools=[{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}, {"k": "partwhole", "whole": 12, "parts": [5, "?"], "answer": 7}],
        [{"k": "numbertrack", "from": 0, "to": 12, "hide": [12], "marker": 9}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "numberline", "from": 0, "to": 12, "marks": [9, 12]}],
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 9, "color": "yellow"}], "unit": "cubes"}, {"k": "numrods", "rods": [6, 9]}, {"k": "cube", "towers": [6, 9]}],
        [{"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 7], "answer": 15}],
    ],
    "prereq": [
        [{"k": "hundred", "end": 100, "window": [1, 50], "multiples": 10, "hide": [30]}, {"k": "base10", "a": 30, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 0}],
        [{"k": "hundred", "end": 100, "shade": [56]}, {"k": "base10", "a": 56, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}],
        [{"k": "numberline", "from": 14, "to": 18, "marks": [17, 16]}, {"k": "numbertrack", "from": 14, "to": 18, "hide": [16], "marker": 17}, {"k": "tenframe", "count": 10, "count2": 7}],
    ],
    "ido": [
        [{"k": "hundred", "end": 100, "window": [11, 50], "shade": [22, 32, 42]}, {"k": "base10", "a": 22, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 2}],
        [{"k": "hundred", "end": 100, "window": [51, 80], "shade": [58, 68, 78]}, {"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 6, "ones": 8}],
    ],
    "wedo": [
        [{"k": "base10", "a": 19, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [1, 40], "shade": [19, 29, 39]}, {"k": "bundles", "tens": 2, "ones": 9}],
        [{"k": "hundred", "end": 100, "window": [21, 50], "shade": [23, 33, 43]}, {"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 3}],
        [{"k": "hundred", "end": 100, "window": [1, 90], "shade": [13, 23, 33, 43, 73, 83]}, {"k": "base10", "a": 13, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 3}],
        [{"k": "hundred", "end": 100, "window": [1, 90], "shade": [15, 22, 35, 86]}, {"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}],
    ],
    "youdo": [
        [{"k": "hundred", "end": 100, "window": [11, 80], "shade": [14, 24, 34, 51, 61, 71]}, {"k": "base10", "a": 14, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 4}],
        [{"k": "hundred", "end": 100, "window": [21, 60], "shade": [35, 45, 55]}, {"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 5}],
        [{"k": "hundred", "end": 100, "window": [31, 60], "hide": [37, 57], "shade": [47]}, {"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 4, "ones": 7}],
        [{"k": "hundred", "end": 100, "shade": [15]}, {"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}],
        [{"k": "hundred", "end": 100, "window": [11, 60], "hide": [26, 46], "shade": [16, 36, 56]}, {"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 6}],
        [{"k": "hundred", "end": 100, "window": [31, 90], "shade": [38, 48, 58, 70, 80, 90]}, {"k": "base10", "a": 38, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 8}],
        [{"k": "hundred", "end": 100, "shade": [27]}, {"k": "base10", "a": 27, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 2, "ones": 7}],
        [{"k": "hundred", "end": 100, "shade": [36]}, {"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 3, "ones": 6}],
    ],
    "exit": [
        [{"k": "hundred", "end": 100, "window": [1, 90], "shade": [13, 81]}, {"k": "base10", "a": 13, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 3}],
        [{"k": "hundred", "end": 100, "window": [41, 70], "shade": [46, 56, 66]}, {"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 2}, {"k": "numberline", "from": 0, "to": 12, "jumps": [[12, 10, "−2"], [10, 7, "−3"]]}),
        ({"k": "numbertrack", "from": 0, "to": 12, "hide": [12], "marker": 9}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 12}),
        ({"k": "cube", "towers": [6, 9]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": 6, "color": "yellow"}, {"name": "B", "len": 9, "color": "yellow"}], "unit": "cubes", "units": True}),
        ({"k": "tenframe", "count": 8, "count2": 7}, {"k": "numberline", "from": 0, "to": 20, "jumps": [[8, 10, "+2"], [10, 15, "+5"]]}),
    ],
    "prereq": [
        ({"k": "bundles", "tens": 4, "ones": 0}, {"k": "hundred", "end": 100, "window": [1, 50], "multiples": 10, "hide": [30]}),
        ({"k": "base10", "a": 56, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}),
        ({"k": "numbertrack", "from": 14, "to": 18, "hide": [16], "marker": 17}, {"k": "tenframe", "count": 10, "count2": 7}),
    ],
    "ido": [
        ({"k": "base10", "a": 22, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [11, 50], "shade": [22, 32, 42]}),
        ({"k": "base10", "a": 58, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [41, 80], "shade": [58, 68, 78]}),
    ],
    "wedo": [
        ({"k": "base10", "a": 19, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [1, 40], "shade": [19, 29, 39]}),
        ({"k": "base10", "a": 23, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [21, 50], "shade": [23, 33, 43]}),
        ({"k": "bundles", "tens": 4, "ones": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 10, "labels": "all", "jumps": [[33, 43, "+10"], [83, 73, "−10"]]}),
        ({"k": "coins", "coins": [10, 5], "price": "15 dh"}, {"k": "bundles", "tens": 1, "ones": 5}),
    ],
    "youdo": [
        ({"k": "bundles", "tens": 2, "ones": 4}, {"k": "hundred", "end": 100, "window": [11, 80], "shade": [14, 24, 34, 51, 61, 71]}),
        ({"k": "base10", "a": 35, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [21, 60], "shade": [35, 45, 55]}),
        ({"k": "base10", "a": 47, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [21, 60], "shade": [37, 47, 57]}),
        ({"k": "base10", "a": 15, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 1, "ones": 5}),
        ({"k": "base10", "a": 16, "op": "show", "cols": ["T", "O"]}, {"k": "hundred", "end": 100, "window": [11, 60], "hide": [26, 46], "shade": [16, 36, 56]}),
        ({"k": "bundles", "tens": 3, "ones": 8}, {"k": "numberline", "from": 30, "to": 90, "step": 10, "labels": "all", "jumps": [[38, 48, "+10"], [48, 58, "+10"], [90, 80, "−10"], [80, 70, "−10"]]}),
        ({"k": "coins", "bills": [10, 10, 5, 1, 1], "coins": [], "price": "QR 27"}, {"k": "bundles", "tens": 2, "ones": 7}),
        ({"k": "base10", "a": 36, "op": "show", "cols": ["T", "O"]}, {"k": "numberline", "from": 30, "to": 50, "labels": [30, 36, 40, 46, 50], "jumps": [[36, 46, "+10"]]}),
    ],
    "exit": [
        ({"k": "bundles", "tens": 1, "ones": 3}, {"k": "hundred", "end": 100, "window": [1, 90], "shade": [13, 23, 71, 81]}),
        ({"k": "base10", "a": 46, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 6}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 12 − 5 on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 10, 'count2': 2}),
        dict(mode='hold_up', card='number', prompt='Count in 3s: 3, 6, 9, ___: show the next number with your number cards.', choices=[9, 12, 15], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'numbertrack', 'from': 0, 'to': 12, 'hide': [12], 'marker': 9}),
        dict(mode='point', prompt='Point to the longer pencil.', at=2, correct_when='Points to B', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 6, 'color': 'yellow'}, {'name': 'B', 'len': 9, 'color': 'yellow'}], 'unit': 'cubes'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 7 with your number cards.', choices=[14, 15, 16], answer=15, correct_when='Shows 15 (the number cards): 15', tool={'k': 'tenframe', 'count': 8, 'count2': 7}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Count in 10s: 20, ___, 40: show the missing number with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'hundred', 'end': 100, 'window': [1, 50], 'multiples': 10, 'hide': [30]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ tens ... ones.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '5 tens ___ ones.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 5 and 6 (or holds up the cards): 5 tens 6 ones', tool={'k': 'hundred', 'end': 100, 'shade': [56]}),
        dict(mode='hold_up', card='number', prompt='1 less than 17 is ___: show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'numberline', 'from': 14, 'to': 18, 'marks': [17, 16]}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 less than 32 is ___.', 'choices': [21, 22, 23], 'answer': 22, 'card': 'number'}, {'prompt': '10 more than 32 is ___.', 'choices': [41, 42, 43], 'answer': 42, 'card': 'number'}], correct_when='Says 22 and 42 (or holds up the cards): 22 · 42', tool={'k': 'hundred', 'end': 100, 'window': [11, 50], 'shade': [22, 32, 42]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 less: ___ 10 more: ...', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}, {'prompt': '10 less: 58 10 more: ___.', 'choices': [77, 78, 79], 'answer': 78, 'card': 'number'}], correct_when='Says 58 and 78 (or holds up the cards): 58 · 78', tool={'k': 'hundred', 'end': 100, 'window': [51, 80], 'shade': [58, 68, 78]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 less: ___ 10 more: ...', 'choices': [18, 19, 20], 'answer': 19, 'card': 'number'}, {'prompt': '10 less: 19 10 more: ___.', 'choices': [38, 39, 40], 'answer': 39, 'card': 'number'}], correct_when='Says 19 and 39 (or holds up the cards): 19 · 39', tool={'k': 'base10', 'a': 19, 'op': 'show', 'cols': ['T', 'O']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Dana found 1 more and 1 less. 10 more is 43, 10 less is 23.', tool={'k': 'hundred', 'end': 100, 'window': [21, 50], 'shade': [23, 33, 43]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 more than 23 is ___.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': '10 less than 23 is ___.', 'choices': [12, 13, 14], 'answer': 13, 'card': 'number'}, {'prompt': '10 more than ___ is 43.', 'choices': [32, 33, 34], 'answer': 33, 'card': 'number'}, {'prompt': '10 less than ___ is 73.', 'choices': [82, 83, 84], 'answer': 83, 'card': 'number'}], correct_when='Says 33, 13, 33 and 83 (or holds up the cards): 33 · 13 · 33 · 83', tool={'k': 'hundred', 'end': 100, 'window': [1, 90], 'shade': [13, 23, 33, 43, 73, 83]}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '15 dh → ___ dh 22 dh → ... dh.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': '15 dh → 5 dh 22 dh → ___ dh.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': '35 dh → ___ dh 86 dh → ... dh.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': '35 dh → 25 dh 86 dh → ___ dh.', 'choices': [75, 76, 77], 'answer': 76, 'card': 'number'}], correct_when='Says 5, 12, 25 and 76 (or holds up the cards): 5 dh · 12 dh · 25 dh · 76 dh', tool={'k': 'hundred', 'end': 100, 'window': [1, 90], 'shade': [15, 22, 35, 86]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [13, 14, 15], 'answer': 14, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [33, 34, 35], 'answer': 34, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [50, 51, 52], 'answer': 51, 'card': 'number'}, {'prompt': 'Show the 4th missing number.', 'choices': [70, 71, 72], 'answer': 71, 'card': 'number'}], correct_when='Says 14, 34, 51 and 71 (or holds up the cards): 14, 34 · 51, 71', tool={'k': 'hundred', 'end': 100, 'window': [11, 80], 'shade': [14, 24, 34, 51, 61, 71]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 less: ___ 10 more: ...', 'choices': [34, 35, 36], 'answer': 35, 'card': 'number'}, {'prompt': '10 less: 35 10 more: ___.', 'choices': [54, 55, 56], 'answer': 55, 'card': 'number'}], correct_when='Says 35 and 55 (or holds up the cards): 35 · 55', tool={'k': 'hundred', 'end': 100, 'window': [21, 60], 'shade': [35, 45, 55]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 less: ___ 10 more: ...', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}, {'prompt': '10 less: 37 10 more: ___.', 'choices': [56, 57, 58], 'answer': 57, 'card': 'number'}], correct_when='Says 37 and 57 (or holds up the cards): 37 · 57', tool={'k': 'hundred', 'end': 100, 'window': [31, 60], 'hide': [37, 57], 'shade': [47]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [24, 25, 26], 'answer': 25, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [61, 62, 63], 'answer': 62, 'card': 'number'}], correct_when='Says 25 and 62 (or holds up the cards): 25 · 62', tool={'k': 'hundred', 'end': 100, 'shade': [15]}),
        dict(mode='hold_up', card='number', prompt='Complete the column 16, ___, 36, ___, 56: show each answer with number cards, one at a time.', steps=[{'prompt': '16, ___, 36', 'choices': [17, 26, 27], 'answer': 26, 'card': 'number'}, {'prompt': '36, ___, 56', 'choices': [37, 46, 47], 'answer': 46, 'card': 'number'}, {'prompt': 'The ones digit is always ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Shows 6 (fingers or the 6 card): 26 · 46 · the ones digit is always 6', tool={'k': 'hundred', 'end': 100, 'window': [11, 60], 'hide': [26, 46], 'shade': [16, 36, 56]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 more than 38 is ___.', 'choices': [47, 48, 49], 'answer': 48, 'card': 'number'}, {'prompt': '10 more than 48 is ___.', 'choices': [57, 58, 59], 'answer': 58, 'card': 'number'}, {'prompt': '10 less than 90 is ___.', 'choices': [79, 80, 81], 'answer': 80, 'card': 'number'}, {'prompt': '10 less than 80 is ___.', 'choices': [69, 70, 71], 'answer': 70, 'card': 'number'}], correct_when='Says 48, 58 and 80, 70 (or holds up the cards): 38, 48, 58 · 70, 80, 90', tool={'k': 'hundred', 'end': 100, 'window': [31, 90], 'shade': [38, 48, 58, 70, 80, 90]}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'Khadija has QR ___.', 'choices': [36, 37, 38], 'answer': 37, 'card': 'number'}, {'prompt': 'Joud has QR ___.', 'choices': [16, 17, 18], 'answer': 17, 'card': 'number'}], correct_when='Says 37 and 17 (or holds up the cards): Khadija QR 37 · Joud QR 17', tool={'k': 'hundred', 'end': 100, 'shade': [27]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Talal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 40 is only 4 more. 10 more than 36 is 46.', tool={'k': 'hundred', 'end': 100, 'shade': [36]}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': '10 more than 13 is ___.', 'choices': [22, 23, 24], 'answer': 23, 'card': 'number'}, {'prompt': '10 less than 81 is ___.', 'choices': [70, 71, 72], 'answer': 71, 'card': 'number'}], correct_when='Says 23 and 71 (or holds up the cards): 23 · 71', tool={'k': 'hundred', 'end': 100, 'window': [1, 90], 'shade': [13, 81]}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='true', correct_when='Shows true: True. Only the tens change, by 1.', tool={'k': 'hundred', 'end': 100, 'window': [41, 70], 'shade': [46, 56, 66]}),
    ],
})
