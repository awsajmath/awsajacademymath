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
    warm_domains=["Number", "Add", "Times", "Measure"],
    warm=[
        dict(low=dict(q=f'Count in 2s.<p class="big">6, 8, 10, {SBOX}</p>', a="12", slide="Count in 2s: 6, 8, 10, ___"),
             high=dict(q=f'Count in 50s.<p class="big">50, 100, 150, {SBOX}</p>', a="200", slide="Count in 50s: 50, 100, 150, ___")),
        dict(low=dict(q=f'<p class="big">8 + 4 = {SBOX}</p>', a="12", slide="8 + 4 = ___"),
             high=dict(q=f'<p class="big">46 + 30 = {SBOX}</p>', a="76", slide="46 + 30 = ___")),
        dict(low=dict(q=f'<p class="big">3 × 5 = {SBOX}</p>', a="15", slide="3 × 5 = ___"),
             high=dict(q=f'<p class="big">3 × 7 = {SBOX}</p>', a="21", slide="3 × 7 = ___")),
        dict(low=dict(q=f'Circle the <b>heavier</b> one.{choices(["1 g", "1 kg"])}', a="1 kg", slide="Which is heavier: 1 g or 1 kg?"),
             high=dict(q=f'<p class="big">100 cm = {SBOX} m</p>', a="1", slide="100 cm = ___ m")),
    ],
    prereq=[
        dict(q=f'Count in 4s.<p class="big">4, 8, 12, {SBOX}</p>', a="16", slide="Count in 4s: 4, 8, 12, ___"),
        dict(q=f'<p class="big">6 × 2 = {SBOX}</p>', a="12", slide="6 × 2 = ___"),
        dict(q=f'How many?<div class="vis">{array(3, 4, r=10, gap=27)}</div><p class="big">{SBOX}</p>', a="12", slide="3 rows of 4 counters. How many?"),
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
        dict(prompt="7 bags. 4 apples in each bag. How many apples?", svg=groups(7, color=RED), work=mult(),
             a="7 × 4 = 28",
             notes="ASK: 'How many groups? How many in each group?' Count in 4s together, touching each bag. Partners say: '7 groups of 4 = 28. 7 × 4 = 28.'"),
        dict(prompt="Here is an array. Write 4 facts.", svg=array(4, 6, color=BLUE), work=facts4(),
             a="4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4",
             notes="Partner A points to a row, partner B says the fact. Swap for the columns. ASK: 'What two division facts can we see?' (24 ÷ 4 = 6, 24 ÷ 6 = 4)."),
        dict(prompt="Use doubling.",
             work=f'<p class="frame">11 × 2 = {BOX}</p><p class="frame">Double it: 11 × 4 = {BOX}</p>',
             a="11 × 2 = 22, so 11 × 4 = 44",
             notes="Cold call: '11 × 2? Now double it.' SAY: '4 is double 2, so 11 × 4 is double 22.' Check: double 22 is 44. Count on from 40 in the 4s: 44."),
    ],
    youdo=[
        dict(stars=1, prompt="How many? Complete.", svg=groups(3, color=YEL),
             work=f'<p class="frame">{BOX} groups of 4 = {BOX}</p><p class="frame">{BOX} × 4 = {BOX}</p>', a="3 groups of 4 = 12. 3 × 4 = 12"),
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
        dict(stars=3, prompt="Teddy says 3 × 4 = 6. Is Teddy correct?", svg=svg.speech("Teddy", "3 × 2 = 6, so 3 × 4 = 6.", 250),
             work=yes_no() + f'<p class="frame">3 × 4 = {BOX}</p>', a="No. Double 6 again: 3 × 4 = 12"),
    ],
    exit=[
        dict(wide=True, prompt="Here is an array: 4 rows of 7. Write 4 facts.", svg=array(4, 7, r=11, gap=29), work=facts4(pair=False),
             a="4 × 7 = 28, 7 × 4 = 28, 28 ÷ 4 = 7, 28 ÷ 7 = 4"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, times, measure.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count on in 4s: 4, 8, 12, 16.</li><li>Recall the 2 times-table: 6 × 2 = 12.</li><li>Read an array: 3 rows of 4 = 12.</li></ul>
<div class="dnm"><b>Gate:</b> the doubling strategy fails without the 2 times-table. If the 2s are not secure, run the TA pre-teach first: build towers of 4 cubes and count on in 4s.</div>""",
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
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 × 7 array: 4 × 7 = 28, 7 × 4 = 28, 28 ÷ 4 = 7, 28 ÷ 7 = 4. Shows: array to turnaround and inverse.</li><li>8 × 2 = 16, double it: 8 × 4 = 32. Shows: double-double from the 2s.</li></ul>
<h4>Show call</h4><p>Show a 4 × 7 array. “Give me four facts. Now use your 2s to check 7 × 4 by doubling.”</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“___ groups of 4 = ___.” “___ × 4 = ___.” “4 is double 2, so ___ × 4 is double ___ × 2.”</p><h4>Support</h4><p>Keep counters and cubes on the tables to build groups of 4 and arrays.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Count in 2s together on fingers.")
for p, g in zip(L["prereq"], [
    _gd(point="Count on in 4s from 4.", say="“4, 8, 12… keep going.”", tier2="Count along a number track, or say the numbers quietly and the 4s loudly: 1, 2, 3, <b>4</b>.", watch="Adding 2 or 3 instead of 4 (uneven steps).",
        stuck="Gate: if counting in 4s is not secure, run the TA pre-teach: build towers of 4 cubes and count the towers in 4s."),
    _gd(point="Recall a 2 times-table fact.", say="“6 × 2? How do you know?”", tier2="Count in 2s on fingers: 2, 4, 6, 8, 10, 12.",
        stuck="Gate: the 4s build on the 2s. If the 2s are not secure, practise the 2s first."),
    _gd(point="Read an array: rows times the number in each row.", say="“How many rows? How many in each row?”", ell="Point: “row” (across), then count. Students point and repeat.",
        watch="Counting every counter one by one: count each row in 4s."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="The 4 times-table counts equal groups of 4. 4 is double 2, so × 4 is double × 2.",
                       ell="Pre-teach 3 words only: equal groups, array, double. Say each word, students repeat, point to the picture.",
                       student="“___ groups of 4 = ___. ___ × 4 = ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: build groups of 4 with counters before writing. Keep the counters and the 4s track visible.")
for p, g in zip(L["ido"], [
    _gd(point="One array shows four facts: × 4, its turnaround, and two ÷ facts.", say="“Where do you see 4: the rows or the columns? What four facts can you write?”",
        student="“4 rows of 8 is 32. 8 columns of 4 is 32. 4 × 8 = 32, 8 × 4 = 32, 32 ÷ 4 = 8, 32 ÷ 8 = 4.”",
        ell="Point to a row, then a column, then say the fact. Keep “4 lots of 8” and “8 lots of 4” linked to the picture.",
        watch="Writing only one fact: “Turn it: same array, three more facts.”"),
    _gd(point="× 4 is double × 2. Line up the 2s track and the 4s track.", say="“4 is double 2. So how can 6 × 2 help you find 6 × 4?”",
        student="“6 × 4 is double 6 × 2, so it is 24.”", tier2="Keep the two tracks on the board all lesson.",
        watch="Doubling once and stopping (6 × 4 = 12): “Double 6 is 12. That is 6 × 2. Now double again.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Count in 4s: add 4 each time.", say="“What comes after 12? How do you know?”", tier2="Students hop a finger along the track, saying each number.",
        watch="Steps of 2 or 5 (writing 14 or 15 after 12)."),
    _gd(point="Equal groups to a × 4 fact.", say="“How many groups? How many in each group?”", student="“There are 7 groups of 4. 7 × 4 = 28.”",
        ell="Partners say the stem together, then one alone.", watch="Writing 4 × 4 (counting the counters in one bag twice). Point: “How many bags?”"),
    _gd(point="Array to four facts.", say="“Point to a row. Say the fact. Now a column.”", student="“4 × 6 = 24, 6 × 4 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4.”",
        tier2="Cover the array with paper and reveal one row at a time, counting in 6s, then one column at a time in 4s.",
        watch="Division facts the wrong way round (4 ÷ 24): “Start with the total, 24.”"),
    _gd(point="Double the 2s fact to get the 4s fact.", say="“11 × 2? Now double it.”", student="“11 × 4 is double 11 × 2, so it is 44.”",
        stuck="Forced choice: “Is 11 × 4 nearer 22 or 44?” Then explain with doubling."),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Equal groups of 4 to a × fact.", tier2="Build 3 groups of 4 with counters first."),
    _gd(point="Count in 4s from 0 on a track.", watch="Losing the step after 16: count on from 16 with fingers."),
    _gd(point="Key 4s facts: × 2, × 5, × 10.", watch="10 × 4 = 14 (adding, not multiplying).", tier2="Count in 4s on fingers, or use the 4s track."),
    _gd(point="★★ Array to four facts.", watch="Only one or two facts written.", reveals="Whether the student sees the turnaround and the inverse in one array."),
    _gd(point="★★ Double the 2s fact: 9 × 2 = 18, double it.", watch="Stopping at 18.", reveals="Double-double is secure."),
    _gd(point="★★ Missing numbers and ÷ 4.", watch="4 × ___ = 48 answered 44 (subtracting).", tier2="Count in 4s on the track until 48 and count the jumps."),
    _gd(point="★★★ Compare without working out: more 4s means more.", say="“Which has more 4s, 15 or 17?”", watch="Working out 15 × 4 and 17 × 4 in full.",
        reveals="Reasoning with groups. Skip if overloaded."),
    _gd(point="★★★ Teddy doubles once and stops.", student="“Teddy is wrong. 3 × 2 = 6. Double it again: 3 × 4 = 12.”",
        reveals="Whether the student knows × 4 is double, then double again."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Write four facts for a 4 × 7 array.", reveals="Array to turnaround and inverse: 4 × 7, 7 × 4, 28 ÷ 4, 28 ÷ 7."),
    _gd(point="Find 8 × 4 by doubling 8 × 2.", reveals="Double-double from the 2s. Students who write 16 doubled once only and need more practice with the two tracks."),
]): p["guide"] = g
