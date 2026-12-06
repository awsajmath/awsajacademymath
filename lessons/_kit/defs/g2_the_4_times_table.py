"""G2 · The 4 times-table.
Sources: WRM Y3 Autumn Block 3 Step 11 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: equal groups of 4 as plates of
4 counters, arrays of counters in clear rows, and a 2s track over a 4s track to show that x 4 is double x 2."""
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd

_F = 'font-family="Andika, sans-serif"'
RED, BLUE, YEL = "#e04a3a", "#2f86d6", "#f2c300"


def groups(n, per=4, r=10, color=BLUE, per_row=7):
    """n plates (circles), each holding `per` counters in a 2 x 2 square: equal groups of 4."""
    R = 2.6 * r + 6
    gap = 14
    body = ""
    for g in range(n):
        cx = 4 + R + (g % per_row) * (2 * R + gap)
        cy = 4 + R + (g // per_row) * (2 * R + gap)
        body += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff8e1" stroke="#222" stroke-width="2"/>'
        d = 1.25 * r
        for i in range(per):
            dx = -d if i % 2 == 0 else d
            dy = -d if i // 2 == 0 else d
            body += f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.4"/>'
    cols = min(n, per_row)
    rows = (n + per_row - 1) // per_row
    return svg._svg(8 + cols * 2 * R + (cols - 1) * gap, 8 + rows * 2 * R + (rows - 1) * gap, body)


def array(rows, cols, r=12, gap=32, color=RED):
    """an array of counters: `rows` rows and `cols` columns, evenly spaced."""
    body = ""
    for i in range(rows):
        for j in range(cols):
            body += f'<circle cx="{6+r+j*gap}" cy="{6+r+i*gap}" r="{r}" fill="{color}" stroke="#222" stroke-width="1.4"/>'
    return svg._svg(12 + 2 * r + (cols - 1) * gap, 12 + 2 * r + (rows - 1) * gap, body)


def two_tracks(n=8, ring=None, w=44, h=38):
    """count in 2s (top) and in 4s (bottom), lined up so each 4s number sits under the 2s number it doubles.
    ring = position (1-based) to circle in both tracks, joined by an arrow."""
    lab = 44
    body = ""
    for row, step, fill in ((0, 2, "#fdeebd"), (1, 4, "#d6ecd0")):
        y = 4 + row * (h + 40)
        body += f'<text x="{lab/2}" y="{y+h/2+6}" {_F} font-weight="700" font-size="18" text-anchor="middle">{step}s</text>'
        for i in range(n):
            x = lab + i * w
            body += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#222" stroke-width="1.6"/>'
                     f'<text x="{x+w/2}" y="{y+h/2+6}" {_F} font-size="19" text-anchor="middle">{step*(i+1)}</text>')
    if ring:
        x = lab + (ring - 1) * w + w / 2
        y1, y2 = 4 + h / 2, 4 + h + 40 + h / 2
        body += (f'<circle cx="{x}" cy="{y1}" r="{h/2+1}" fill="none" stroke="{RED}" stroke-width="3"/>'
                 f'<circle cx="{x}" cy="{y2}" r="{h/2+1}" fill="none" stroke="{RED}" stroke-width="3"/>'
                 f'<line x1="{x}" y1="{y1+h/2+3}" x2="{x}" y2="{y2-h/2-9}" stroke="{RED}" stroke-width="2.5"/>'
                 f'<polygon points="{x-6},{y2-h/2-10} {x+6},{y2-h/2-10} {x},{y2-h/2-2}" fill="{RED}"/>'
                 f'<text x="{x+8}" y="{4+h+26}" {_F} font-size="14" fill="{RED}">double</text>')
    return svg._svg(lab + n * w + 4, 8 + 2 * h + 40, body)


def track4(cells, w=50, h=44, per_row=None):
    """a number track to write in (bigger cells than svg.track so students have room). per_row wraps it into rows,
    reading left to right, then the next row, like a hundred square."""
    per_row = per_row or len(cells)
    body = ""
    for i, c in enumerate(cells):
        x, y = 2 + (i % per_row) * w, 2 + (i // per_row) * (h + 10)
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width="2"/>'
        if c:
            body += f'<text x="{x+w/2}" y="{y+h/2+7}" {_F} font-size="20" text-anchor="middle">{c}</text>'
    nrows = (len(cells) + per_row - 1) // per_row
    return svg._svg(4 + per_row * w, nrows * (h + 10) - 6, body).replace('<svg ', '<svg data-write="1" ', 1)


def facts4(pair=True):
    """two multiplication and two division sentences for an array. The sheet always shows 4 lines. With pair=True
    the slide joins each pair onto one line, so all 4 facts fit under the picture."""
    f = [f'{BOX} {o} {BOX} = {BOX}' for o in ("×", "×", "÷", "÷")]
    if not pair:
        return "".join(f'<p class="frame">{x}</p>' for x in f)
    ln = '<span style="display:block;margin:0.8mm 0">'
    sp = "&nbsp;" * 6
    return "".join(f'<p class="frame">{ln}{f[i]}{sp}</span>{ln}{f[i+1]}</span></p>' for i in (0, 2))


def mult():
    return f'<p class="frame">{BOX} × {BOX} = {BOX}</p>'


L = dict(
    id="G2_The_4_times_table", warm_h=30, check_h=48,
    tools=["counters", "numberline", "hundred", "multchart", "dots"],
    grade="Grade 2",
    title="The 4 times-table",
    ican="I can count in 4s and use the 4 times-table.",
    ccss="2.OA.C.4, 3.OA.C.7",
    wrm="WRM Year 3 · Autumn Block 3 · Step 11",
    warm_domains=["Number", "Add", "Shapes", "Mass"],
    warm=[
        dict(low=dict(q=f'<p class="big">7 tens and 4 ones = {SBOX}</p>', a="74", slide="7 tens and 4 ones = ___"),
             high=dict(q=f'<p class="big">1 more than 399 = {SBOX}</p>', a="400", slide="1 more than 399 = ___")),
        dict(low=dict(q=f'<p class="big">8 + 4 = {SBOX}</p>', a="12", slide="8 + 4 = ___"),
             high=dict(q=f'<p class="big">46 + 30 = {SBOX}</p>', a="76", slide="46 + 30 = ___")),
        dict(low=dict(q=f'A rectangle has {SBOX} vertices.', a="4", slide="A rectangle has ___ vertices."),
             high=dict(q=f'A triangle-based pyramid has {SBOX} edges.', a="6", slide="A triangle-based pyramid has ___ edges.")),
        dict(low=dict(q=f'A spoon is about 30 {SBOX}. g or kg?', a="g", slide="A spoon is about 30 ___. g or kg?"),
             high=dict(q=f'Which is the <b>lightest</b>?{choices(["2 kg", "20 g", "200 g"])}', a="20 g", slide="Which is the lightest: 2 kg, 20 g or 200 g?")),
    ],
    prereq=[
        dict(q=f'Count in 4s.<p class="big">4, 8, 12, {SBOX}</p>', a="16", slide="Count in 4s: 4, 8, 12, ___"),
        dict(q=f'<p class="big">6 × 2 = {SBOX}</p>', a="12", slide="6 × 2 = ___"),
        dict(q=f'Count the counters.<div class="vis">{array(3, 4, r=10, gap=27)}</div><p class="big">{SBOX}</p>', a="12", slide="3 rows of 4 counters. How many?"),
    ],
    intro=dict(
        vocab=[("equal groups", "groups with the same number in each"), ("array", "rows and columns"), ("double", "2 times as many")],
        svg=svg.stack(groups(3), track4(["4", "8", "12"], w=60, h=46).replace(' data-write="1"', ''), gap=16),
        rule="Count in 4s: 4, 8, 12, 16, 20. 4 is double 2, so × 4 is double × 2.",
        stem="___ groups of 4 = ___.  ___ × 4 = ___",
    ),
    ido=[
        dict(prompt="Here is an array. Write 4 facts.", svg=array(4, 8), work=facts4(),
             a="4 × 8 = 32, 8 × 4 = 32, 32 ÷ 4 = 8, 32 ÷ 8 = 4",
             notes="DO: Point along each row: '4 rows of 8.' Then down each column: '8 columns of 4.' Count the columns in 4s: 4, 8, ... 32. Write 4 × 8 = 32 and 8 × 4 = 32. SAY: '32 split into 4 equal rows: 8 in each. 32 ÷ 4 = 8.' Then 32 ÷ 8 = 4. SAY: 'One array, four facts.'"),
        dict(prompt="Use the 2s to find the 4s.", svg=two_tracks(8, ring=6),
             work=f'<p class="frame">6 × 2 = {BOX}</p><p class="frame">Double it: 6 × 4 = {BOX}</p>',
             a="6 × 2 = 12, so 6 × 4 = 24",
             notes="DO: Count the 2s track together, then the 4s track. Point to 12 in the 2s and 24 under it. SAY: '6 × 2 = 12. 4 is double 2, so 6 × 4 is double 12. 6 × 4 = 24.' ASK: 'What is under 16?' (32: 8 × 4 is double 8 × 2)."),
    ],
    wedo=[
        dict(prompt="Count in 4s. Fill in the missing numbers.",
             svg=track4(["4", "8", "12", "", "", "24", "", "32", "", "40", "", "48"], per_row=6),
             work="", a="16, 20, 28, 36, 44",
             notes="Count in 4s together, finger on each box. ASK: 'What comes after 12? How do you know?' (add 4). Students write, then show."),
        dict(prompt="7 plates. 4 apples on each plate. Find how many apples.", svg=groups(7, color=RED), work=mult(),
             a="7 × 4 = 28",
             notes="ASK: 'How many groups? How many in each group?' Count in 4s together, touching each plate. Partners say: '7 groups of 4 = 28. 7 × 4 = 28.'"),
        dict(prompt="Here is an array. Write 4 facts.", svg=array(4, 6, color=BLUE), work=facts4(),
             a="4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4",
             notes="Partner A points to a row, partner B says the fact. Swap for the columns. ASK: 'What two division facts can we see?' (24 ÷ 4 = 6, 24 ÷ 6 = 4)."),
        dict(prompt="Use doubling.",
             work=f'<p class="frame">11 × 2 = {BOX}</p><p class="frame">Double it: 11 × 4 = {BOX}</p>',
             a="11 × 2 = 22, so 11 × 4 = 44",
             notes="Cold call: '11 × 2? Now double it.' SAY: '4 is double 2, so 11 × 4 is double 22.' Check: double 22 is 44. Count on from 40 in the 4s: 44."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the groups. Complete.", svg=groups(5, color=YEL),
             work=f'<p class="frame">{BOX} groups of 4 = {BOX}</p><p class="frame">{BOX} × 4 = {BOX}</p>', a="5 groups of 4 = 20. 5 × 4 = 20"),
        dict(stars=1, prompt="Count in 4s. Fill in the missing numbers.", svg=track4(["0", "4", "8", "", "16", "", "24", ""], per_row=4),
             work="", a="12, 20, 28"),
        dict(stars=1, prompt="Complete.", work=f'<p class="frame">2 × 4 = {BOX}</p><p class="frame">5 × 4 = {BOX}</p><p class="frame">10 × 4 = {BOX}</p>',
             a="8 · 20 · 40"),
        dict(stars=2, prompt="Here is an array. Write 4 facts.", svg=array(4, 5, color=RED), work=facts4(),
             a="4 × 5 = 20, 5 × 4 = 20, 20 ÷ 4 = 5, 20 ÷ 5 = 4"),
        dict(stars=2, prompt="Use doubling.", work=f'<p class="frame">9 × 2 = {BOX}</p><p class="frame">Double it: 9 × 4 = {BOX}</p>',
             a="9 × 2 = 18, so 9 × 4 = 36"),
        dict(stars=2, prompt="Find the missing numbers.",
             work=f'<p class="frame">{BOX} × 4 = 28</p><p class="frame">4 × {BOX} = 48</p><p class="frame">24 ÷ 4 = {BOX}</p>',
             a="7 · 12 · 6"),
        dict(stars=3, prompt="Write &lt;, &gt; or =.",
             work=f'<p class="frame">4 × 5 {SBOX} 5 × 4</p><p class="frame">15 × 4 {SBOX} 17 × 4</p><p class="frame">3 × 4 {SBOX} 10</p>',
             a="= · < · >"),
        dict(stars=3, prompt="Teddy says 3 × 4 = 6. Is Teddy correct? Circle Yes or No.", svg=svg.speech("Teddy", "3 × 2 = 6, so 3 × 4 = 6.", 250),
             work=yes_no() + f'<p class="frame">3 × 4 = {BOX}</p>', a="No. Double 6 again: 3 × 4 = 12"),
    ],
    exit=[
        dict(wide=True, prompt="Here is an array: 4 rows of 7. Write a × fact and a ÷ fact.", svg=array(4, 7, r=11, gap=29),
             work=f'<p class="frame">{BOX} × {BOX} = {BOX}</p><p class="frame">{BOX} ÷ {BOX} = {BOX}</p>',
             a="4 × 7 = 28 (or 7 × 4 = 28) · 28 ÷ 4 = 7 (or 28 ÷ 7 = 4)"),
        dict(wide=True, prompt="Use doubling to find 8 × 4.", work=f'<p class="frame">8 × 2 = {BOX}</p><p class="frame">Double it: 8 × 4 = {BOX}</p>',
             a="8 × 2 = 16, so 8 × 4 = 32"),
    ],
)

# ---------- Guide D (Y3 Aut B3 Step 11), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 3 · Step 11 · The 4 times-table"
L["guide_url"] = "https://drive.google.com/file/d/1nj6fcQd5rZvut-e1suZw0BD1kfyXV83F/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The 4 times-table counts equal groups of 4. An array shows × 4 both ways and two ÷ facts, and × 4 is double × 2: “___ × 4 = ___” · “4 is double 2, so ___ × 4 is double ___ × 2.”</p>
<div class="dnm"><b>Do not miss:</b> one array shows four facts (× 4, its turnaround, and two ÷ facts). × 4 is double, then double again.</div>
<h4>Key model</h4><p>Equal groups of 4, an array of 4 rows, and the 2s track above the 4s track.</p>
<h4>Avoid</h4><p>Rote chanting only. Counting in 4s from 0 as the only method. The 8 times-table and written methods are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, shapes, mass.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 4s: 4, 8, 12, 16.</li><li>Recall the 2 times-table: 6 × 2 = 12.</li><li>Read an array: 3 rows of 4 = 12.</li></ul>
<div class="dnm"><b>Gate:</b> the doubling strategy fails without the 2 times-table. If the 2s are not secure, run the instructional assistant pre-teach first: build towers of 4 cubes and count on in 4s.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>equal groups</b> = groups with the same number in each</li><li><b>array</b> = rows and columns</li><li><b>double</b> = 2 times as many</li></ul>
<h4>Teacher words</h4><ul><li>“How many groups? How many in each group?”</li><li>“Where do you see 4 in this array: the rows or the columns?”</li><li>“4 is double 2. How can 6 × 2 help you find 6 × 4?”</li></ul>
<h4>Routine</h4><p>Read it, model it, say the structure, solve it, justify it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>On the Learn picture, count the groups of 4 in 4s: 4, 8, 12. 3 × 4 = 12.</li><li>Build an array of 4s. Read it as × 4 and its turnaround.</li><li>Read the same array as ÷ 4 and ÷ 8: four facts.</li><li>Line up the 2s and 4s tracks: 4 is double 2.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes only one fact from the array:</b> “Turn it: same array, three more facts.”</li><li><b>Counts in 4s from 0 every time:</b> show double-double from a known 2s fact.</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a row or a group, partner B says the fact; swap.</p>
<h4>Watch for</h4><ul><li><b>Doubles once, not twice</b> (gives 6 × 2 as 6 × 4): line up the tracks. “Double, then double again.”</li><li><b>Mixes up × and ÷ words:</b> point on the array while chorusing each fact.</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is 6 × 4 nearer 12 or 24?” Then explain with doubling.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep counters and the 2s and 4s tracks visible.</p>
<h4>Skip if overloaded</h4><p>Protect: array to four facts, and double from the 2s. Leave the ★★★ compare and Teddy problems until the core facts are secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 × 7 array: 4 × 7 = 28 and 28 ÷ 4 = 7 (or the turnarounds). Shows: array to × and inverse ÷.</li><li>8 × 2 = 16, double it: 8 × 4 = 32. Shows: double-double from the 2s.</li></ul>
<h4>Show call</h4><p>Show a 4 × 9 array. “Give me four facts. How do you know?” (4 × 9 = 36, 9 × 4 = 36, 36 ÷ 4 = 9, 36 ÷ 9 = 4.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of 4 = ___.” “___ × 4 = ___.” “4 is double 2, so ___ × 4 is double ___ × 2.”</p><h4>Support</h4><p>Keep counters and cubes on the tables to build groups of 4 and arrays.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have base ten, a pyramid shape and a 1 kg bag on the table.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 4s from 4.", say="“4, 8, 12… keep going.”",
        ell="Point to each number as the class says it. Frame: “After 12 comes ___.”",
        tier2="Count along a number track, or say the numbers quietly and the 4s loudly: 1, 2, 3, <b>4</b>.",
        watch="Adding 2 or 3 instead of 4 (uneven steps). Response: “12 and 4 more. Count on 4 fingers.”",
        stuck="Gate: if counting in 4s is not secure, run the instructional assistant pre-teach: build towers of 4 cubes and count the towers in 4s."),
    _gd(point="Recall a 2 times-table fact.", say="“6 × 2? How do you know?”",
        ell="Read “6 times 2” as “6 groups of 2”. Frame: “6 groups of 2 is ___.”",
        tier2="Count in 2s on fingers: 2, 4, 6, 8, 10, 12.",
        watch="Writing 8 (6 + 2). Response: “Times means groups. 6 groups of 2. Count in 2s.”",
        stuck="Gate: the 4s build on the 2s. If the 2s are not secure, practice the 2s first."),
    _gd(point="Read an array: rows times the number in each row.", say="“How many rows? How many in each row?”",
        ell="Point: “row” (across), then count. Students point and repeat.",
        tier2="Cover all but one row with paper; reveal one row at a time and count on in 4s.",
        watch="Counting every counter one by one. Response: “Each row is 4. Count the rows in 4s: 4, 8, 12.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The 4 times-table counts equal groups of 4. 4 is double 2, so × 4 is double × 2.",
                       ell="Pre-teach 3 words only: equal groups, array, double. Say each word, students repeat, point to the picture.",
                       student="“___ groups of 4 = ___. ___ × 4 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 4 with counters before writing. Keep the counters and the 4s track visible.")
for p, g in zip(L["ido"], [
    _gd(point="One array shows four facts: × 4, its turnaround, and two ÷ facts.", say="“Where do you see 4: the rows or the columns? What four facts can you write?”",
        student="“4 rows of 8 is 32. 8 columns of 4 is 32. 4 × 8 = 32, 8 × 4 = 32, 32 ÷ 4 = 8, 32 ÷ 8 = 4.”",
        ell="Point to a row, then a column, then say the fact. Keep “4 groups of 8” and “8 groups of 4” linked to the picture.",
        tier2="Give a fact family triangle with 32, 4, 8. Cover one number for each fact.",
        watch="Writing only one fact. Response: “Turn it: same array, three more facts.”"),
    _gd(point="× 4 is double × 2. Line up the 2s track and the 4s track.", say="“4 is double 2. So how can 6 × 2 help you find 6 × 4?”",
        student="“6 × 4 is double 6 × 2, so it is 24.”",
        ell="Gesture “double” with two hands. Point from the 2s track down to the 4s track.",
        tier2="Keep the two tracks on the board all lesson.",
        watch="Doubling once and stopping (6 × 4 = 12). Response: “Double 6 is 12. That is 6 × 2. Now double again.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count in 4s: add 4 each time.", say="“What comes after 12? How do you know?”",
        ell="Count aloud together, pointing to each box. Frame: “___ and 4 more is ___.”",
        tier2="Students jump a finger along the track, saying each number.",
        watch="Steps of 2 or 5 (writing 14 or 15 after 12). Response: “Check with 24: is it 4 more each time?”"),
    _gd(point="Equal groups to a × 4 fact.", say="“How many groups? How many in each group?”", student="“There are 7 groups of 4. 7 × 4 = 28.”",
        ell="Partners say the stem together, then one alone.",
        tier2="Touch each plate and count on in 4s; use double, double (7, 14, 28) to check.",
        watch="Writing 4 × 4 (counting the counters on one plate twice). Response: “How many plates?”"),
    _gd(point="Array to four facts.", say="“Point to a row. Say the fact. Now a column.”", student="“4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4.”",
        ell="Read “÷” as “shared into groups of”. Partners take turns saying one fact each.",
        tier2="Cover the array with paper and reveal one row at a time, counting in 6s, then one column at a time in 4s.",
        watch="Division facts the wrong way round (4 ÷ 24). Response: “Start with the total, 24.”"),
    _gd(point="Double the 2s fact to get the 4s fact.", say="“11 × 2? Now double it.”", student="“11 × 4 is double 11 × 2, so it is 44.”",
        ell="Frame: “11 × 2 is ___. Double ___ is ___.”",
        tier2="Partition: double 10 is 20, double 1 is 2, so 22. Then double 22 the same way.",
        watch="Writing 33 (adding 11 again). Response: “Double means the same again: 22 and 22.”",
        stuck="Forced choice: “Is 11 × 4 nearer 22 or 44?” Then explain with doubling."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Equal groups of 4 to a × fact.",
        steps="1. Count the groups. 2. Count in one group. 3. Count in 4s: “4, 8, 12, 16, 20.” 4. Write “groups × 4”.",
        tell="“The first box is the groups. The total is all the counters.”",
        ell="Students read the stem aloud with a partner: “5 groups of 4 = ___.”",
        tier2="Build 5 groups of 4 with counters first.",
        watch="Writing 5 or 4 as the total. Response: “Count all the counters in 4s.”"),
    _gd(point="Count in 4s from 0 on a track.",
        steps="1. Read the numbers given. 2. Add 4 each time. 3. Check with 16 and 24.",
        tell="“Every step is 4. Use the numbers that are there to check.”",
        ell="Count aloud: “0, 4, 8, ___.” Point to each box.",
        tier2="Give the 4s track to copy from, or a number line to jump on.",
        watch="Losing the step after 16. Response: “Count on from 16 with fingers: 17, 18, 19, 20.”"),
    _gd(point="Key 4s facts: × 2, × 5, × 10.",
        steps="1. Read 2 × 4 as “2 groups of 4”. 2. Count in 4s, or double the 2s fact. 3. Do the same for 5 and 10.",
        tell="“Times means groups. Do not add the two numbers.”",
        ell="Frame: “___ groups of 4 is ___.” Say each one before writing.",
        tier2="Count in 4s on fingers, or use the 4s track.",
        watch="10 × 4 = 14 (adding, not multiplying). Response: “10 groups of 4. Count in 4s, or 10, 20, 30, 40.”"),
    _gd(point="★★ Array to four facts.",
        steps="1. Count rows and how many in each row. 2. Write × both ways. 3. Start with the total for ÷: 20 ÷ 4 and 20 ÷ 5.",
        tell="“All four facts use 4, 5 and 20. ÷ facts start with 20.”",
        ell="Point to rows and columns. Frame: “20 shared into groups of 4 is ___.”",
        tier2="Give a fact family triangle with 20, 4, 5. Cover one number at a time.",
        watch="Only one or two facts written. Response: “Turn it round. Now start with 20.”",
        reveals="Whether the student sees the turnaround and the inverse in one array."),
    _gd(point="★★ Double the 2s fact: 9 × 2 = 18, double it.",
        steps="1. Find 9 × 2. 2. Double the answer. 3. Write 9 × 4.",
        tell="“Two steps. Do not stop at 9 × 2.”",
        ell="Frame: “9 × 2 is ___. Double ___ is ___.”",
        tier2="Build 18 and 18 on ten frames, or partition: double 10 is 20, double 8 is 16.",
        watch="Stopping at 18. Response: “18 is 9 × 2. Double it for 9 × 4.”",
        reveals="Double-double is secure."),
    _gd(point="★★ Missing numbers and ÷ 4.",
        steps="1. Count in 4s to the total. 2. Count how many 4s you said. 3. That is the missing number.",
        tell="“Look for how many 4s make the total. The answer is how many groups.”",
        ell="Frame: “___ groups of 4 make 28.” Read “24 ÷ 4” as “24 shared into groups of 4”.",
        tier2="Count in 4s on the track until 48 and count the jumps.",
        watch="4 × ___ = 48 answered 44 (subtracting). Response: “4 groups of 44 is much more than 48. How many 4s make 48?”"),
    _gd(point="★★★ Compare without working out: more 4s means more.", say="“Which has more 4s, 15 or 17?”",
        steps="1. Look at both sides. 2. Same numbers? Write =. 3. More groups of 4? That side is bigger. 4. Work out 3 × 4 to compare with 10.",
        tell="“Look before you work it out. Can you see which has more 4s?”",
        ell="Pre-teach the signs with arms: “less than”, “greater than”, “equal to”. Frame: “___ is greater than ___.”",
        tier2="Forced choice for each one: “< or >?” Use 3 × 4 = 12 on the 4s track.",
        watch="Working out 15 × 4 and 17 × 4 in full. Response: “Same 4s. Who has more groups?”",
        reveals="Reasoning with groups. Skip if overloaded."),
    _gd(point="★★★ Teddy doubles once and stops.", student="“Teddy is wrong. 3 × 2 = 6. Double it again: 3 × 4 = 12.”",
        steps="1. Check 3 × 2. 2. Double it to get 3 × 4. 3. Is Teddy correct? Write the right answer.",
        tell="“Look at what Teddy did. How many times did Teddy double?”",
        ell="Pre-teach “correct” = right. Frame: “Teddy is not correct because ___.”",
        tier2="Build 3 groups of 4 with counters and count them.",
        watch="Agreeing with Teddy because 3 × 2 = 6 is right. Response: “That is 3 × 2. Is it 3 × 4?”",
        reveals="Whether the student knows × 4 is double, then double again."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Write a × fact and a ÷ fact for a 4 × 7 array.",
        ell="Read the prompt aloud and point to a row. Frame: “4 rows of 7 is ___.”",
        tier2="Allow a fact family triangle with 28, 4, 7.",
        watch="Writing 4 ÷ 28. Response: “Start with the total.”",
        reveals="Array to × and inverse ÷: 4 × 7 = 28 and 28 ÷ 4 = 7 (or the turnarounds)."),
    _gd(point="Find 8 × 4 by doubling 8 × 2.",
        ell="Point to “Double it”. Frame: “Double 16 is ___.”",
        tier2="Allow the 2s and 4s tracks.",
        watch="Writing 16 for 8 × 4. Response: “16 is 8 × 2. Double again.”",
        reveals="Double-double from the 2s. Students who write 16 doubled once only and need more practice with the two tracks."),
]): p["guide"] = g

# ---------- Upgrade (year build yb07, 24 Nov rules): 4 spaced warm-up boxes, student lines, intro on every note ----------
from lessons import coins_svg as _coins
from defs._cc_b1 import outline as _outline, PENT as _PENT
from defs._yb07 import (w4 as _w4, big as _big, vis as _vis, add_intros as _add_intros, warm_guide as _warm_guide,
                        upgrade_notes as _upgrade_notes)
L["warm4"], L["warm"] = _w4([
    dict(q=_big("8 + 9 = {B}"), a="17", slide="8 + 9 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the sides.{_vis(_outline(_PENT, 110, "orange"))}<p class="big">{SBOX} sides</p>', a="5 sides",
         slide="How many sides does this shape have?", strand="Shapes", when="last term"),
    dict(q=f'Count the money.{_vis(_coins([25, 10, 10, 5], grade="Grade 2"))}<p class="big">{SBOX} dirhams</p>', a="50 dirhams",
         slide="25 dh, 10 dh, 10 dh and 5 dh. How many dirhams?", strand="Money", when="last term"),
    dict(q=_big("92 − 45 = {B}"), a="47", slide="92 − 45 = ___", strand="Subtract", when="last month", calc=True),
])
L["warm_domains"] = ["Add facts", "Shapes", "Money", "Subtract"]
L["guide"]["Warm-up"] = """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, shapes, money, subtract.</p>"""
L["guide"]["Sheet"] = L["guide"]["Sheet"].replace("warm-up (one side)", "warm-up (4 boxes)")
L["warm_guide"] = _warm_guide("Read every box aloud. Help: make 10 (8 + 2 + 7); touch each side as you count; count the coins from the biggest; subtract 40, then 5.")
L["student_intro"] = "In this lesson we will count in 4s and use the 4 times-table to multiply and divide."
_add_intros(L, {
    "prereq": ["In this problem we count in 4s.", "In this problem we find 6 × 2.", "In this problem we count an array: 3 rows of 4."],
    "ido": ["In this problem we write 4 facts from an array.", "In this problem we use the 2s to find the 4s."],
    "wedo": ["In this problem we count in 4s on a track.", "In this problem 7 plates have 4 apples each.", "In this problem we write 4 facts from an array.",
             "In this problem we double to find 11 × 4."],
    "youdo": ["In this problem we count groups of 4.", "In this problem we count in 4s on a track.", "In this problem we complete 4 times-table facts.",
              "In this problem we write 4 facts from an array.", "In this problem we double to find 9 × 4.", "In this problem we find missing numbers.",
              "In this problem we compare facts with <, > or =.", "In this problem we check if Teddy is correct."],
    "exit": ["In this problem we write a × fact and a ÷ fact from an array.", "In this problem we double to find 8 × 4."],
}, learn="In this part we learn 3 words: equal groups, array and double.")
for _sec, _i in (("ido", 0), ("wedo", 2), ("youdo", 3)):
    L[_sec][_i]["wide"] = True          # 4 facts from an array need the full width
_upgrade_notes(L)


# ---------- 26 Nov: problem tools (pre-loaded), Visual / concrete support card on every problem; warm-up wording ----------
AR = lambda r, c: {"k": "array", "rows": r, "cols": c, "showTotal": True}
EG4 = lambda g: {"k": "equalgroups", "groups": g, "each": 4, "total": 4 * g}
MC4 = {"k": "multchart", "col": 4, "upTo": 12}
NL4 = lambda n: {"k": "numberline", "from": 0, "to": 4 * n, "step": 1, "labels": [4 * i for i in range(n + 1)], "jumps": [[4 * i, 4 * i + 4, "+4"] for i in range(n)]}
DBL = lambda n: [{"k": "array", "rows": 2, "cols": n, "label": f"{n} × 2"}, {"k": "array", "rows": 4, "cols": n, "label": f"{n} × 4: double it"}]
def _add(p, tools, concrete, visual, say, stools):
    g = str(p.get("guide", ""))
    if "data-tools" not in g: g = _gd(tools=tools) + g
    p["guide"] = g + _gd(support=dict(concrete=concrete, visual=visual, say=say, tools=stools))
CUPS4 = lambda g: [f"Put out {g} cups.", "Put 4 cubes in each cup.", f"Count in 4s: {', '.join(str(4 * i) for i in range(1, g + 1))}."]
TWO = lambda n: [f"Make {n} towers of 2 cubes: {2 * n}.", f"Make {n} more towers of 2 next to them: each pair is now 4.", f"Count all: {4 * n}. It is double."]
for p, a in zip(L["prereq"] + L["ido"] + L["wedo"] + L["youdo"] + L["exit"], [
    ([NL4(4)], ["Make towers of 4 cubes.", "Add one tower at a time: 4, 8, 12, 16."], ["Number line 0 to 16.", "Jump in 4s."], "“Each jump adds 4.”", [NL4(4)]),
    ([{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}], ["Make 6 pairs of socks (or cubes).", "Count in 2s: 12."], ["Draw 6 groups of 2 dots.", "Count in 2s."], "“6 twos is 12.”", [{"k": "equalgroups", "groups": 6, "each": 2, "total": 12}]),
    ([AR(3, 4)], ["Build 3 rows of 4 counters.", "Count in 4s: 4, 8, 12."], ["Draw a loop round each row.", "Write 4, 8, 12 at the ends."], "“3 rows of 4 is 12.”", [AR(3, 4)]),
    ([AR(4, 8), MC4], ["Build 4 rows of 8 counters.", "Count the columns in 4s: 32.", "Share the 32 back into 4 rows: 8 each."], ["Draw the array.", "Loop the rows (4 × 8), then the columns (8 × 4)."], "“One array, 4 facts.”", [AR(4, 8), AR(8, 4)]),
    ([{"k": "numberline", "from": 0, "to": 32, "step": 2, "labels": "all", "marks": [12, 24]}, MC4], TWO(6), ["Draw the 2s track over the 4s track.", "Ring 12 in the 2s and 24 under it."], "“4 is double 2, so 6 × 4 is double 6 × 2.”", DBL(6)),
    ([NL4(12)], ["Make towers of 4 cubes up to 48.", "Count the towers in 4s, finger on each."], ["Number line 0 to 48.", "Jump in 4s. Write each landing."], "“Add 4 each time.”", [NL4(12), {"k": "hundred", "multiples": 4, "window": [1, 50]}]),
    ([EG4(7), NL4(7)], CUPS4(7), ["Draw 7 plates of 4 dots.", "Count in 4s: 28."], "“7 groups of 4 is 28.”", [EG4(7)]),
    ([AR(4, 6), MC4], ["Build 4 rows of 6 counters: 24.", "Share them into 4 rows: 6 each. Into 6 columns: 4 each."], ["Draw the array.", "Loop rows, then columns."], "“4 × 6 = 24 and 24 ÷ 4 = 6.”", [AR(4, 6), AR(6, 4)]),
    ([MC4, {"k": "array", "rows": 4, "cols": 11}], TWO(11), ["Draw 11 × 2 as 2 rows of 11.", "Draw 2 more rows: 4 rows of 11 = 44."], "“Double 22 is 44.”", DBL(11)),
    ([EG4(5)], CUPS4(5), ["Draw 5 circles of 4 dots.", "Count in 4s: 20."], "“5 groups of 4 is 20.”", [EG4(5)]),
    ([NL4(7)], ["Make towers of 4 cubes.", "Count on in 4s to find 12, 20, 28."], ["Number line 0 to 28.", "Jump in 4s; write the missing ones."], "“Add 4 each time.”", [NL4(7)]),
    ([MC4], ["Make 2, 5 and 10 cups of 4 cubes.", "Count each in 4s: 8, 20, 40."], ["Multiplication chart: read down the 4 column.", "Stop at 2, 5 and 10."], "“10 × 4 is 10 groups of 4: 40.”", [MC4, EG4(10)]),
    ([AR(4, 5), MC4], ["Build 4 rows of 5 counters: 20.", "Share into 4 rows: 5 each. Into 5 columns: 4 each."], ["Draw the array.", "Loop the rows, then the columns."], "“One array, 4 facts.”", [AR(4, 5), AR(5, 4)]),
    ([MC4], TWO(9), ["Draw 2 rows of 9: 18.", "Draw 2 more rows: 36."], "“Double 18 is 36.”", DBL(9)),
    ([MC4, NL4(12)], ["Make towers of 4 until you have 28: count the towers (7).", "Make 48 with towers of 4: count the towers (12).", "Share 24 into 4 cups: 6 each."], ["Read down the 4 column of the multiplication chart.", "Find 28, 48 and 24."], "“Multiply and divide are inverses.”", [EG4(7), EG4(12), MC4]),
    ([AR(4, 5), AR(4, 15), MC4], ["Build 4 × 5 and turn it: 5 × 4.", "15 groups of 4 and 17 groups of 4: 17 has 2 more groups.", "Build 3 groups of 4: 12, more than 10."], ["Draw each pair as arrays.", "Same factor 4? Compare the other number."], "“Swapped: equal. More groups of 4: more.”", [AR(4, 5), AR(5, 4), EG4(3)]),
    ([EG4(3), MC4], ["Make 3 cups of 2 cubes: 6.", "Make 3 cups of 4 cubes: 12.", "4 is double 2, so double 6: 12."], ["Draw 3 groups of 2 and 3 groups of 4.", "Count both."], "“Teddy did not double. 3 × 4 = 12.”", DBL(3)),
    ([AR(4, 7), MC4], ["Build 4 rows of 7 counters: 28.", "Share them into 4 rows: 7 each."], ["Draw the array.", "Write 4 × 7 = 28 and 28 ÷ 4 = 7."], "“4 rows of 7 is 28, so 28 ÷ 4 = 7.”", [AR(4, 7)]),
    ([MC4], TWO(8), ["Draw 2 rows of 8: 16.", "Draw 2 more rows: 32."], "“Double 16 is 32.”", DBL(8)),
]):
    _add(p, *a)

L["warm4_guides"] = [
    _gd(intro="In this box we find 8 + 9.", steps=["Make 10: 8 + 2 = 10.", "7 more: 17.", "Write 17."],
        point="Split 9 into 2 and 7 so 8 makes 10 first: 10 and 7 is 17.", ell="Frame: “8 + 9 = ___.”",
        tier2="Use 2 ten frames.", watch="Writing 16. Response: “Make 10 first, then count on.”",
        tools=[{"k": "tenframe", "count": 8, "count2": 9}],
        support=dict(concrete=["Put 8 and 9 counters on 2 ten frames.", "Move 2 to fill the first frame: 10 and 7."], visual=["Number line 0 to 20.", "Jump 2 from 8 to 10, then 7 to 17."],
                     say="“8 and 2 make 10. 10 and 7 is 17.”", tools=[{"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[8, 10, "+2"], [10, 17, "+7"]]}])),
    _gd(intro="In this box we count the sides of a shape.", steps=["Put a finger on one side.", "Count each side once.", "Write 5."],
        point="A side is a straight line. This shape has 5 sides, so it is a pentagon.", ell="Frame: “It has ___ sides.”",
        tier2="Mark each side with a dot as you count.", watch="Counting a side twice. Response: “Start at the dot. Stop when you get back.”",
        tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}],
        support=dict(concrete=["Make the shape on a geoboard.", "Count the bands: 5 sides."], visual=["Number each side 1 to 5 on the picture."],
                     say="“Count each side once: 5 sides.”", tools=[{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}])),
    _gd(intro="In this box we count the money.", steps=["Start with the biggest coin: 25.", "Count on 10, 10: 35, 45.", "Count on 5: 50 dirhams."],
        point="Start with the biggest coin and count on, so we count less.", ell="Frame: “There are ___ dirhams.”",
        tier2="Touch each coin as you count on.", watch="Writing 4 (counts coins). Response: “Count the dirhams, not the coins.”",
        tools=[{"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}],
        support=dict(concrete=["Lay out play coins: 25, 10, 10, 5 dh.", "Count on: 25, 35, 45, 50."], visual=["Number line 0 to 50.", "Jump 25, 10, 10, 5."],
                     say="“50 dirhams.”", tools=[{"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}])),
    _gd(intro="In this box we find 92 − 45.", steps=["Subtract 40: 92 − 40 = 52.", "Subtract 5: 52 − 2 = 50, 50 − 3 = 47.", "Write 47."],
        point="Take the tens, then the ones; crossing the ten in 2 small jumps keeps it easy.", ell="Frame: “92 − 45 = ___.”",
        tier2="Build 92 with base 10; exchange a ten for 10 ones.", watch="Writing 53 (5 − 2). Response: “2 take away 5? Exchange a ten.”",
        tools=[{"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[92, 52, "−40"], [52, 50, "−2"], [50, 47, "−3"]]}, {"k": "column", "op": "-", "a": 92, "b": 45}],
        support=dict(concrete=["Build 92: 9 rods, 2 cubes.", "Take away 4 rods. Exchange 1 rod for 10 cubes.", "Take away 5 cubes: 4 rods and 7 cubes."], visual=["Open number line.", "Jump back 40 to 52, 2 to 50, 3 to 47."],
                     say="“92 take away 45 is 47.”", tools=[{"k": "bundles", "tens": 9, "ones": 2}])),
]

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The array first, then equal groups of 4, then the multiplication chart.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8, "count2": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[8, 10, "+2"], [10, 17, "+7"]]}, {"k": "partwhole", "whole": "?", "parts": [8, 9], "answer": 17}],
        [{"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}],
        [{"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": [25, 35, 45, 50], "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 50, "+5"]]}],
        [{"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[92, 52, "−40"], [52, 50, "−2"], [50, 47, "−3"]]}, {"k": "column", "op": "-", "a": 92, "b": 45}, {"k": "bundles", "tens": 9, "ones": 2}],
    ],
    "prereq": [
        [{"k": "array", "rows": 4, "cols": 4}, {"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}, {"k": "countingstick", "step": 4, "ask": [4]}],
        [{"k": "array", "rows": 6, "cols": 2}, {"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "countingstick", "step": 2, "ask": [6]}],
        [{"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}, {"k": "countingstick", "step": 4, "ask": [3]}],
    ],
    "ido": [
        [{"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 8, "total": "?", "answer": 32}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 2, "cols": 6, "label": "6 × 2"}, {"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}, {"k": "multchart", "col": 4, "upTo": 12}],
    ],
    "wedo": [
        [{"k": "array", "rows": 12, "cols": 4}, {"k": "equalgroups", "groups": 12, "each": 4, "total": "?", "answer": 48}, {"k": "countingstick", "step": 4, "ask": [12]}],
        [{"k": "array", "rows": 7, "cols": 4}, {"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "countingstick", "step": 4, "ask": [7]}],
        [{"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 4, "cols": 11}, {"k": "equalgroups", "groups": 4, "each": 11, "total": "?", "answer": 44}, {"k": "multchart", "col": 4, "upTo": 12}],
    ],
    "youdo": [
        [{"k": "array", "rows": 5, "cols": 4}, {"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "countingstick", "step": 4, "ask": [5]}],
        [{"k": "array", "rows": 7, "cols": 4}, {"k": "equalgroups", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "countingstick", "step": 4, "ask": [7]}],
        [{"k": "array", "rows": 10, "cols": 4}, {"k": "equalgroups", "groups": 10, "each": 4, "total": 40}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 2, "cols": 9, "label": "9 × 2"}, {"k": "equalgroups", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 12, "cols": 4}, {"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 2, "cols": 3, "label": "3 × 2"}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "multchart", "col": 4, "upTo": 12}],
    ],
    "exit": [
        [{"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 7, "total": "?", "answer": 28}, {"k": "multchart", "col": 4, "upTo": 12}],
        [{"k": "array", "rows": 2, "cols": 8, "label": "8 × 2"}, {"k": "equalgroups", "groups": 2, "each": 8, "total": "?", "answer": 16}, {"k": "multchart", "col": 4, "upTo": 12}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8, "count2": 9}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": "all", "jumps": [[8, 10, "+2"], [10, 17, "+7"]]}),
        ([{"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 3], [1, 3], [0, 1]]], "show": ["sides"]}, {"k": "dots"}], {"k": "shapes2d", "shape": "pentagon", "show": ["sides"]}),
        ({"k": "coins", "coins": [25, 10, 10, 5], "grade": "Grade 2"}, {"k": "numberline", "from": 25, "to": 50, "step": 5, "labels": [25, 35, 45, 50], "jumps": [[25, 35, "+10"], [35, 45, "+10"], [45, 50, "+5"]]}),
        ([{"k": "base10", "a": 92, "b": 45, "op": "-"}, {"k": "bundles", "tens": 9, "ones": 2}], {"k": "numberline", "from": 40, "to": 100, "step": 10, "labels": "all", "open": True, "jumps": [[92, 52, "−40"], [52, 50, "−2"], [50, 47, "−3"]]}),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 4, "total": "?", "answer": 16}, {"k": "numberline", "from": 0, "to": 16, "step": 1, "labels": [0, 4, 8, 12, 16], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"]]}),
        ({"k": "equalgroups", "groups": 6, "each": 2, "total": 12}, {"k": "array", "rows": 6, "cols": 2}),
        ({"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": "?", "answer": 12}),
    ],
    "ido": [
        ({"k": "array", "rows": 4, "cols": 8, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 8, "total": "?", "answer": 32}),
        ({"k": "equalgroups", "groups": 2, "each": 6, "total": "?", "answer": 12}, {"k": "numberline", "from": 0, "to": 32, "step": 2, "labels": "all", "marks": [12, 24]}),
    ],
    "wedo": [
        ({"k": "equalgroups", "groups": 12, "each": 4, "total": "?", "answer": 48}, {"k": "numberline", "from": 0, "to": 48, "step": 1, "labels": [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"], [32, 36, "+4"], [36, 40, "+4"], [40, 44, "+4"], [44, 48, "+4"]]}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "array", "rows": 7, "cols": 4}),
        ({"k": "array", "rows": 4, "cols": 6, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 6, "total": "?", "answer": 24}),
        ({"k": "equalgroups", "groups": 4, "each": 11, "total": "?", "answer": 44}, {"k": "array", "rows": 4, "cols": 11}),
    ],
    "youdo": [
        ({"k": "equalgroups", "groups": 5, "each": 4, "total": 20}, {"k": "array", "rows": 5, "cols": 4}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": "?", "answer": 28}, {"k": "numberline", "from": 0, "to": 28, "step": 1, "labels": [0, 4, 8, 12, 16, 20, 24, 28], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"]]}),
        ({"k": "equalgroups", "groups": 10, "each": 4, "total": 40}, {"k": "multchart", "col": 4, "upTo": 12}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 5, "total": "?", "answer": 20}),
        ({"k": "equalgroups", "groups": 2, "each": 9, "total": "?", "answer": 18}, {"k": "array", "rows": 2, "cols": 9, "label": "9 × 2"}),
        ({"k": "equalgroups", "groups": 7, "each": 4, "total": 28}, {"k": "multchart", "col": 4, "upTo": 12}),
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 3, "each": 4, "total": 12}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 2, "cols": 3, "label": "3 × 2"}),
    ],
    "exit": [
        ({"k": "array", "rows": 4, "cols": 7, "showTotal": True}, {"k": "equalgroups", "groups": 4, "each": 7, "total": "?", "answer": 28}),
        ({"k": "equalgroups", "groups": 2, "each": 8, "total": "?", "answer": 16}, {"k": "array", "rows": 2, "cols": 8, "label": "8 × 2"}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 + 9 with your number cards.', choices=[16, 17, 18], answer=17, correct_when='Shows 17 (the number cards): 17', tool={'k': 'tenframe', 'count': 8, 'count2': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show how many sides on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 sides (fingers or the 5 card): 5 sides', tool={'k': 'shapes2d', 'shape': 'pentagon', 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the right amount.', choices=['40 dirhams', '50 dirhams', '60 dirhams'], answer='50 dirhams', correct_when='Points to or taps 50 dirhams: 50 dirhams', tool={'k': 'coins', 'coins': [25, 10, 10, 5], 'grade': 'Grade 2'}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 92 − 45 with your number cards.', choices=[46, 47, 48], answer=47, correct_when='Shows 47 (the number cards): 47', tool={'k': 'numberline', 'from': 40, 'to': 100, 'step': 10, 'labels': 'all', 'open': True, 'jumps': [[92, 52, '−40'], [52, 50, '−2'], [50, 47, '−3']]}),
    ],
    "prereq": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 16', tool={'k': 'array', 'rows': 4, 'cols': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'array', 'rows': 6, 'cols': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many How many with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'array', 'rows': 3, 'cols': 4, 'showTotal': True}),
    ],
    "ido": [
        dict(mode='say', prompt='Tell me your answer.', frame='My answer is ___.', correct_when='Says it (or points while the adult says it): 4 × 8 = 32, 8 × 4 = 32, 32 ÷ 4 = 8, 32 ÷ 8 = 4', tool={'k': 'array', 'rows': 4, 'cols': 8, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 6 × 2 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 6 × 2 = 12, so 6 × 4 = 24', tool={'k': 'array', 'rows': 2, 'cols': 6, 'label': '6 × 2'}),
    ],
    "wedo": [
        dict(mode='say', prompt='Tell me the missing numbers.', frame='The missing numbers are ___, ___, ___, ___.', correct_when='Says them (or points while the adult says them): 16, 20, 28, 36, 44', tool={'k': 'array', 'rows': 12, 'cols': 4}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 7 × 4 = 28', tool={'k': 'array', 'rows': 7, 'cols': 4}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = ___.', correct_when='Says it (or points while the adult says it): 4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4', tool={'k': 'array', 'rows': 4, 'cols': 6, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 11 × 2 with your number cards.', choices=[21, 22, 23], answer=22, correct_when='Shows 22 (the number cards): 11 × 2 = 22, so 11 × 4 = 44', tool={'k': 'array', 'rows': 4, 'cols': 11}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[10, 20, 30], answer=20, correct_when='Shows 20 after the steps: 5 groups of 4 = 20. 5 × 4 = 20', tool={'k': 'array', 'rows': 5, 'cols': 4}),
        dict(mode='hold_up', card='number', prompt='Show each answer with number cards, one at a time.', steps=[{'prompt': 'The missing numbers are ___.', 'choices': [11, 12, 13], 'answer': 12, 'card': 'number'}, {'prompt': 'Show the 2nd missing number.', 'choices': [19, 20, 21], 'answer': 20, 'card': 'number'}, {'prompt': 'Show the 3rd missing number.', 'choices': [27, 28, 29], 'answer': 28, 'card': 'number'}], correct_when='Says them (or points while the adult says them): 12, 20, 28', tool={'k': 'array', 'rows': 7, 'cols': 4}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 2 × 4 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 · 20 · 40', tool={'k': 'array', 'rows': 10, 'cols': 4}),
        dict(mode='say', prompt='Tell me your answer.', frame='4 × 5 = 20, 5 × 4 = 20, 20 ÷ 4 = 5, 20 ÷ 5 = ___.', correct_when='Says it (or points while the adult says it): 4 × 5 = 20, 5 × 4 = 20, 20 ÷ 4 = 5, 20 ÷ 5 = 4', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 9 × 2 with your number cards.', choices=[17, 18, 19], answer=18, correct_when='Shows 18 (the number cards): 9 × 2 = 18, so 9 × 4 = 36', tool={'k': 'array', 'rows': 2, 'cols': 9, 'label': '9 × 2'}),
        dict(mode='hold_up', card='fingers', prompt='Show the missing number on your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 · 12 · 6', tool={'k': 'array', 'rows': 12, 'cols': 4}),
        dict(mode='hold_up', card='word', prompt='Show the card: <, > or =?', choices=['<', '>', '='], answer='=', correct_when='Shows =: = ·', tool={'k': 'array', 'rows': 4, 'cols': 5, 'showTotal': True}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Teddy correct?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Double 6 again: 3 × 4 = 12', tool={'k': 'array', 'rows': 2, 'cols': 3, 'label': '3 × 2'}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[27, 28, 29], answer=28, correct_when='Shows 28 (the number cards): 4 × 7 = 28 (or 7 × 4 = 28) · 28 ÷ 4 = 7 (or 28 ÷ 7 = 4)', tool={'k': 'array', 'rows': 4, 'cols': 7, 'showTotal': True}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 8 × 2 with your number cards.', choices=[15, 16, 17], answer=16, correct_when='Shows 16 (the number cards): 8 × 2 = 16, so 8 × 4 = 32', tool={'k': 'array', 'rows': 2, 'cols': 8, 'label': '8 × 2'}),
    ],
})
