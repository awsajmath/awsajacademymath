"""Content for the two sample customized lessons.
Sources: WRM Y2 Aut B1 Step 3 (Recognise tens and ones) and WRM Y5 Aut B3 Step 1 (Multiples),
their Guide D teaching guides, TA worksheets and teaching slides."""
import svg

BOX = '<span class="box"></span>'
SBOX = '<span class="box sm"></span>'

def lines(n=1):
    return '<div class="wline"></div>' * n

def tens_sentence(short=False):
    if short:
        return f'<p class="frame">{BOX} tens {BOX} ones = {BOX}</p>'
    return (f'<p class="frame">There are {BOX} tens and {BOX} ones.</p>'
            f'<p class="frame">The number is {BOX}</p>')

def yes_no():
    return '<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>'

def choices(nums):
    return '<p class="choices">' + "".join(f'<span class="ch">{n}</span>' for n in nums) + '</p>'

def track_html(cells):
    return f'<div class="vis">{svg.track(cells)}</div>'

# ---------------------------------------------------------------- LESSON 1
G1 = dict(
    id="G1_Recognise_tens_and_ones", warm_h=26, check_h=44, tools=["rod", "cube", "tenframe", "counters", "hundred"],
    grade="Grade 1",
    title="Recognise tens and ones",
    ican="I can count tens and ones and write the number.",
    ccss="1.NBT.B.2",
    wrm="WRM Year 2 · Autumn Block 1 · Step 3",
    warm_domains=["Time", "Add", "Length", "Shapes"],
    warm=[
        dict(low=dict(q=f'What day comes after <b>Sunday</b>?{choices(["Monday", "Saturday"])}', a="Monday", slide="What day comes after Sunday? Monday or Saturday?"),
             high=dict(q=f'Yesterday was <b>Tuesday</b>. What day is today?{choices(["Monday", "Wednesday"])}', a="Wednesday", slide="Yesterday was Tuesday. What day is today? Monday or Wednesday?")),
        dict(low=dict(q=f'<p class="big">6 + 3 = {SBOX}</p>', a="9", slide="6 + 3 = ___"),
             high=dict(q=f'<p class="big">8 + 5 = {SBOX}</p>', a="13", slide="8 + 5 = ___")),
        dict(low=dict(q=f'Circle the <b>longer</b> line. <div class="vis">{svg.two_lines(False)}</div>', a="the bottom line", slide="Circle the longer line."),
             high=dict(q=f'How many cubes long? <div class="vis">{svg.pencil_cubes(4)}</div> {SBOX} cubes', a="4 cubes", slide="How many cubes long is the pencil?")),
        dict(low=dict(q=f'Circle the <b>circle</b>. <div class="vis">{svg.shapes_row()}</div>', a="the first shape", slide="Circle the circle."),
             high=dict(q=f'<div class="vis">{svg.triangle()}</div> A triangle has {SBOX} sides.', a="3", slide="A triangle has ___ sides.")),
    ],
    prereq=[
        dict(q=f'How many? <div class="vis">{svg.ten_frame(10)}</div> {BOX}', a="10 (one ten)", slide="How many? Is it one ten?"),
        dict(q=f'Count in tens. <p class="big">10, 20, 30, {SBOX}, {SBOX}</p>', a="40, 50", slide="10, 20, 30, ___, ___"),
        dict(q=f'Draw a line to match.<div class="match"><div>{svg.rod()}</div><div>{svg.cube()}</div><div class="mt">1</div><div class="mt">10</div></div>',
             a="rod → 10, cube → 1", slide="Match: rod → ?   cube → ?"),
    ],
    intro=dict(
        vocab=[("ten", "10 ones together"), ("ones", "single ones"), ("represent", "stands for, is worth")],
        img="g1_s8_frame_rod.png",
        rule="Count the tens first. Then count the ones.",
        stem="There are ___ tens and ___ ones. The number is ___.",
    ),
    ido=[
        dict(prompt="What number is shown?", img="g1_s6_frames32.png", work=tens_sentence(), a="3 tens, 2 ones = 32",
             notes="DO: Point to each full ten frame. SAY: 'A full ten frame is one ten. 10, 20, 30.' Then count the ones: 1, 2. SAY the stem: 'There are 3 tens and 2 ones. The number is 32.' ASK: 'Which digit shows the tens?'"),
        dict(prompt="What number is shown?", img="g1_s7_base47.png", work=tens_sentence(), a="4 tens, 7 ones = 47",
             notes="DO: Touch each rod: 10, 20, 30, 40. Then the cubes: 41... 47. SAY: 'Tens first, then ones.' Write 47, tens digit first. Watch for 74."),
    ],
    wedo=[
        dict(prompt="Complete the sentences.", img="g1_q1_counters.png", work=tens_sentence(), a="3 tens, 7 ones = 37",
             notes="ASK: 'How many full ten frames?' Choral: 10, 20, 30. Then the ones. Partners say the stem together."),
        dict(prompt="Complete the sentences.", img="g1_q2_base10.png", work=tens_sentence(), a="4 tens, 8 ones = 48",
             notes="ASK: 'Where can you see a ten?' Students point to a rod. Count rods in tens, then cubes in ones."),
        dict(prompt="How many pencils?", img="g1_s11_pencils36.png", work=tens_sentence(), a="3 tens, 6 ones = 36",
             notes="SAY: 'The box says 10. There are ten pencils inside. We do not open it.' Count 10, 20, 30, then 31... 36. Misconception: counting each box as 1."),
        dict(prompt="How many candles?", img="g1_q4_candles.png", work=tens_sentence(), a="5 tens, 2 ones = 52",
             notes="ASK: 'Do we count each candle? Or count in tens?' Cold call one student to say the stem."),
    ],
    youdo=[
        dict(stars=1, prompt="How many crayons?", img="g1_q3a_crayons.png", work=tens_sentence(True), a="6 tens 0 ones = 60"),
        dict(stars=1, prompt="How many bricks?", img="g1_q5_bricks.png", work=tens_sentence(True), a="7 tens 2 ones = 72"),
        dict(stars=1, prompt="How many?", svg=svg.base10(3, 4), work=tens_sentence(True), a="3 tens 4 ones = 34"),
        dict(stars=2, prompt="How many balloons?", img="g1_q6_balloons.png", work=tens_sentence(True), a="8 tens 3 ones = 83"),
        dict(stars=2, prompt="How many sweets?", img="g1_q7_sweets.png", work=tens_sentence(True), a="9 tens 4 ones = 94"),
        dict(stars=2, wide=True, prompt="Draw tens and ones to show 42.", work='<div class="drawbox"></div>', a="4 rods and 2 cubes"),
        dict(stars=3, wide=True, prompt="Tiny says they have 70 balloons. Is Tiny right?", img="g1_q8_tiny.png", h=34,
             work=yes_no() + f'<p class="frame">There are {BOX} tens and {BOX} ones. Tiny has {BOX} balloons.</p>',
             a="No. 2 tens and 5 ones = 25 balloons"),
        dict(stars=3, wide=True, prompt="Jo needs 68 candles. Jo has 4 boxes of 10 candles. How many more candles does Jo need?",
             svg=svg.packs(4, 0, "stick"), h=26,
             work=f'<p class="frame">Jo needs {BOX} more tens and {BOX} more ones.</p><p class="frame">Jo needs {BOX} more candles.</p>',
             a="2 more tens and 8 more ones = 28 candles"),
    ],
    exit=[
        dict(prompt="How many?", img="g1_s13_notes45.png", h=16, work=tens_sentence(True), a="4 tens 5 ones = 45"),
        dict(prompt="Tiny says the number is 14. What is the number?", img="g1_s15_tiny86.png", h=40,
             work=f'<p class="frame">The number is {BOX}</p>', a="86 (8 tens and 6 ones)"),
    ],
    support_p2=f'<div class="support"><b>Count in tens:</b> {svg.count_strip([10,20,30,40,50,60,70,80,90,100])}</div>',
    support_p3=f'<div class="support"><b>Count in tens:</b> {svg.count_strip([10,20,30,40,50,60,70,80,90,100])}</div>',
    ido_slide_frame="There are ___ tens and ___ ones.  The number is ___.",
)

# ---------------------------------------------------------------- LESSON 2
G4 = dict(
    id="G4_Multiples", warm_h=37, check_h=62, tools=["multchart", "hundred", "numberline", "counters"],
    grade="Grade 4",
    title="Multiples",
    ican="I can find multiples of a number.",
    ccss="4.OA.B.4",
    wrm="WRM Year 5 · Autumn Block 3 · Step 1",
    warm_domains=["Add and subtract", "Place value", "Fractions", "Time"],
    warm=[
        dict(low=dict(q=f'<p class="big">367 + 245 = {SBOX}</p>', a="612", slide="367 + 245 = ___"),
             high=dict(q=f'<p class="big">6,358 + 2,794 = {SBOX}</p>', a="9,152", slide="6,358 + 2,794 = ___")),
        dict(low=dict(q=f'Round 4,372 to the nearest hundred.<p class="big">{SBOX}</p>', a="4,400", slide="Round 4,372 to the nearest hundred. ___"),
             high=dict(q=f'Round 386,519 to the nearest 10,000.<p class="big">{SBOX}</p>', a="390,000", slide="Round 386,519 to the nearest 10,000. ___")),
        dict(low=dict(q=f'Circle the greater fraction.{choices(["1/4", "1/6"])}', a="1/4", slide="Which is greater: 1/4 or 1/6?"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">3/4 ◯ 3/8</p>', a="3/4 > 3/8", slide="Write <, > or =: 3/4 ○ 3/8")),
        dict(low=dict(q=f'How long is it from 8:10 to 8:45?<p class="big">{SBOX} minutes</p>', a="35", slide="How long is it from 8:10 to 8:45? ___ minutes"),
             high=dict(q=f'How long is it from 9:50 to 10:35?<p class="big">{SBOX} minutes</p>', a="45", slide="How long is it from 9:50 to 10:35? ___ minutes")),
    ],
    prereq=[
        dict(q=f'Count in 5s.<p class="big">0, 5, 10, {SBOX}, {SBOX}, {SBOX}</p>', a="15, 20, 25", slide="0, 5, 10, ___, ___, ___"),
        dict(q=f'<p class="big">5 × 6 = {SBOX}</p>', a="30", slide="5 × 6 = ___"),
        dict(q=f'Is 30 in the 5 times table?{yes_no()}', a="Yes", slide="Is 30 in the 5 times table?"),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the times table"), ("times table", "counting up in equal steps"), ("skip count", "count on by the same number")],
        img="g4_s6_arrays.png",
        rule="A multiple of 3 is in the 3 times table: 3, 6, 9, 12 ...",
        stem="___ is a multiple of ___ because ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Write the first 3 multiples of 3.", img="g4_s6_dots.png", h=26,
             work=f'<p class="frame">{BOX}, {BOX}, {BOX}</p><p class="frame">6 is a multiple of 3 because 3 × {SBOX} = 6.</p>',
             a="3, 6, 9. 3 × 2 = 6",
             notes="DO: Build each row of 3. SAY: 'The 1st multiple of 3 is 3, because 3 × 1 = 3.' Stress: the number itself is the first multiple. Model the stem for 6."),
        dict(wide=True, prompt="Circle the numbers in the 7 times table.", big="35   84   5   70   15   43   79",
             work=choices([35, 84, 5, 70, 15, 43, 79]), a="35, 70, 84",
             notes="THINK ALOUD: 'Is 35 in the 7 times table? 7 × 5 = 35. Yes.' Show 5 is not (7 is the first multiple). For 84 count on from 70: 77, 84."),
    ],
    wedo=[
        dict(wide=True, prompt="What numbers are shown? Complete the sentence.", img="g4_q1_counters.png", h=34,
             work=f'<p class="frame">{BOX} {BOX} {BOX} {BOX}</p><p class="frame">These numbers are all multiples of {SBOX}</p>',
             a="5, 10, 15, 20. Multiples of 5",
             notes="ASK: 'How many in each row?' Count in 5s together. Use the word 'multiple' in the stem."),
        dict(wide=True, prompt="Complete the number track.", svg=svg.track(["0", "9", "", "", "", "45", "", "", "", "81", ""]),
             work="", a="0, 9, 18, 27, 36, 45, 54, 63, 72, 81, 90",
             notes="ASK: 'What is the step?' (+9). Find the step first, then count on in equal jumps."),
        dict(wide=True, prompt="List the multiples of 2 up to 20.", work=lines(2), a="2, 4, 6, 8, 10, 12, 14, 16, 18, 20",
             notes="Choral skip count. Check that 2 is included as the first multiple."),
        dict(wide=True, prompt="Circle the multiples of 3.", big="23   6   13   18   21   32",
             work=choices([23, 6, 13, 18, 21, 32]), a="6, 18, 21",
             notes="Partners test each number: 'Is it in the 3 times table? 3 × __ = __.' Use the stem."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="List the multiples of 4 up to 20.", work=lines(2), a="4, 8, 12, 16, 20"),
        dict(stars=1, wide=True, prompt="Count in 7s. Complete the number track.", svg=svg.track(["7", "14", "21", "", "", "42", "49", "", "", "70"]),
             work="", a="28, 35, 56, 63"),
        dict(stars=1, wide=True, prompt="Count in 8s. Complete the number track.", svg=svg.track(["", "8", "16", "", "", "40", "", "", "", "", ""]),
             work="", a="0, 24, 32, 48, 56, 64, 72, 80"),
        dict(stars=2, wide=True, prompt="Circle the multiples of 5.", work=choices([12, 25, 40, 53, 70, 85]), a="25, 40, 70, 85"),
        dict(stars=2, wide=True, prompt="Is 47 a multiple of 4? How do you know?", work=yes_no() + '<p class="frame">I know because ...</p>' + lines(2),
             a="No. Multiples of 4 are even. 47 is odd."),
        dict(stars=2, wide=True, prompt="Which number is <b>not</b> a multiple of 8? Circle it.", work=choices([8, 56, 6, 16]), a="6"),
        dict(stars=3, wide=True, prompt="Write all the multiples of 15 between 100 and 160.", work=f'<p class="frame">{BOX}, {BOX}, {BOX}, {BOX}</p>',
             a="105, 120, 135, 150"),
        dict(stars=3, wide=True, prompt="Rosie and Jack are each thinking of a number. Could it be the same number?", img="g4_q8_rosie_jack.png", h=30,
             work=yes_no() + f'<p class="frame">They could both be thinking of {BOX}</p>', a="Yes, 30 (or 60, 90 ...)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the first five multiples of 6.", work=f'<p class="frame">{BOX}, {BOX}, {BOX}, {BOX}, {BOX}</p>', a="6, 12, 18, 24, 30"),
        dict(wide=True, prompt="Is 57 a multiple of 6? How do you know?", work=yes_no() + '<p class="frame">I know because ...</p>' + lines(1),
             a="No. Multiples of 6 are even. 57 is odd."),
    ],
    support_p2=f'<div class="support"><b>Number line:</b> {svg.number_line(0, 60, 1, 5, 9.6)}</div>',
    support_p3=f'<div class="support"><div style="width:38mm"><b>Hundred square</b><br>Shade the multiples or count on.<br><br><b>Say it:</b><br>“___ is a multiple of ___ because ___ × ___ = ___.”</div>{svg.hundred_square(31)}</div>',
)

LESSONS = [G1, G4]


# ---------- fully redrawn version: every WRM picture replaced ----------
def _packs_fit(tens, ones, loose="stick", per_row=5):
    """Like svg.packs, but all loose ones sit in ONE row beside the last row of packs, so 6 to 9 ones are never cut off."""
    W, H, g = 40, 46, 10
    rows = (tens + per_row - 1) // per_row if tens else 1
    body = ""
    for t in range(tens):
        x, y = 4 + (t % per_row) * (W + g), 4 + (t // per_row) * (H + g)
        body += (f'<rect x="{x}" y="{y}" width="{W}" height="{H}" rx="4" fill="white" stroke="#222" stroke-width="2"/>'
                 f'<text x="{x+W/2}" y="{y+H/2+8}" font-family="Andika, sans-serif" font-weight="700" font-size="21" text-anchor="middle">10</text>')
    lx = 4 + min(tens, per_row) * (W + g) + 6 if tens else 4
    ly = 4 + (rows - 1) * (H + g)
    step = 16 if loose == "stick" else 18
    for o in range(ones):
        x = lx + o * step
        if loose == "stick":
            body += f'<rect x="{x}" y="{ly+4}" width="7" height="38" rx="2" fill="white" stroke="#222" stroke-width="1.8"/>'
        else:
            body += f'<circle cx="{x+6}" cy="{ly+26}" r="6.5" fill="white" stroke="#222" stroke-width="1.8"/>'
    w = max(lx + ones * step + 4, 4 + min(tens, per_row) * (W + g))
    return svg._svg(w, rows * (H + g) + 2, body)

FRESH = {
    "g1_s6_frames32": svg.frames(3, 2),
    "g1_s7_base47": svg.base10(4, 7),
    "g1_s8_frame_rod": svg.side_by_side(svg.frames(1, 0, 30), svg.rod(10, 15), gap=80),
    "g1_q1_counters": svg.frames(3, 7),
    "g1_q2_base10": svg.base10(4, 8),
    "g1_s11_pencils36": _packs_fit(3, 6, "stick"),
    "g1_q4_candles": svg.packs(5, 2, "stick"),
    "g1_q3a_crayons": svg.packs(6, 0),
    "g1_q5_bricks": svg.packs(7, 2, "block"),
    "g1_q6_balloons": svg.packs(8, 3, "dot"),
    "g1_q7_sweets": svg.packs(9, 4, "dot"),
    "g1_q8_tiny": svg.side_by_side(svg.packs(2, 5, "dot"), svg.speech("Tiny", "I have 70 balloons.", 190)),
    "g1_s13_notes45": svg.packs(4, 5, "dot"),
    "g1_s15_tiny86": svg.stack(_packs_fit(8, 6, "dot", per_row=4), svg.speech("Tiny", "I think the number is 14.", 220)),
    "g4_s6_arrays": svg.dot_rows([1, 2, 3]),
    "g4_s6_dots": svg.dot_rows([1, 2, 3]),
    "g4_q1_counters": svg.stack(svg.frames_h(5), svg.frames_h(10), svg.frames_h(15), svg.frames_h(20)),
    "g4_q8_rosie_jack": svg.side_by_side(svg.speech("Rosie", "My number is a|multiple of 3 and 5.", 190),
                                         svg.speech("Jack", "My number is a|multiple of 2 and 10.", 190)),
}


# ---------- Guide D notes for the lesson player (📘 Guide D panel), one entry per slide section ----------
# Written from each step's Guide D teaching guide (Curriculum Hub). Plain HTML: <h4>, <ul>, <p>, <div class="dnm">.
G1["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 3 · Recognise tens and ones"
G1["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A “ten” can be one labelled unit worth ten ones, so a two-digit number is some tens and some ones: “There are ___ tens and ___ ones. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> a box, pack or rod labelled “10” is worth 10. Do not count it as one.</div>
<h4>Key model</h4><p>Base-10 rods and cubes; boxes or packs labelled 10 with loose ones.</p>
<h4>Avoid</h4><p>Place value counters and the T | O chart. They come in Step 4.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, add, length, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A full ten frame is one ten: “How many? How do you know it is ten?”</li><li>Count in tens: “Count the tens with me.” Touch each rod.</li><li>Match a rod to 10 and a cube to 1: “Point to a ten. Point to a one.”</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot see a full ten frame or a rod as one ten, stop. Compare a ten frame (counters lift out) with a rod (cannot be split) so “ten” becomes one unit.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = ten ones together</li><li><b>ones</b> = single loose objects</li><li><b>represent</b> = stands for, is worth</li></ul>
<h4>Teacher words</h4><ul><li>“What does this box or rod represent?”</li><li>“Where can you see the ten?”</li><li>“Do you need to count each one? Or count in tens?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it: group the tens, then count the ones. Rehearse: choral, partner, then on your own.</p>""",
    "I Do": """<h4>Teaching points</h4><ul><li>Count tens first (10, 20, 30…), then count on the ones.</li><li>4 rods and 7 cubes: “4 tens 7 ones = 47.”</li><li>Write the tens digit first, then the ones digit: 47, not 74.</li></ul>
<h4>Watch for</h4><ul><li>Writing the digits reversed (74 for 47): “Tens digit first. How many tens? Write that.”</li><li>Saying 20 for two tens: “How many tens? Just 2.”</li></ul>""",
    "We Do": """<h4>Boxes and packs labelled 10</h4><p>“The box says 10. Ten in here, we do not open it.” Count 10, 20, 30, then the loose ones.</p>
<h4>Watch for</h4><ul><li><b>Counts each box as 1:</b> “The label says 10. That is ten inside. Count in tens.”</li><li><b>Counts every object one by one:</b> “Each box is a ten. 10, 20, 30… then the ones.”</li></ul>
<h4>If stuck</h4><p>Open a real box labelled 10 once to prove it holds ten, close it, then count in tens. Cover the ones and count the tens first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a base-10 or boxes-of-ten picture and say “___ tens ___ ones, the number is ___”. Leave the fully abstract labels, the Tiny question and Jo's candles (★★★) until unitising is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 packs of 10 and 5 loose ones: 4 tens, 5 ones, 45. Shows: counts value, writes in order.</li><li>Tiny says 14 for 8 tens and 6 ones: wrong, it is 86. Shows: value, not object count.</li></ul>
<h4>Show call</h4><p>5 boxes of 10 and 3 loose ones: “How many? Did you count in tens or in ones?” (53)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>The count-in-tens strip is on the page. Keep base-10 on the tables.</p>""",
}

G4["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 1 · Multiples"
G4["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiple of a number is any number in its times table, the number times a whole number: “___ is a multiple of ___ because ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> the first multiple of a number is the number itself (3 × 1 = 3).</div>
<h4>Key model</h4><p>Counter arrays beside the fact list n, 2n, 3n…, then a number line of multiples.</p>
<h4>Avoid</h4><p>Factors, common multiples and LCM. They are later steps. Rosie and Jack (★★★) is reasoning only: do not teach the term.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: add and subtract, place value, fractions, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Recall a times table: “Count in 5s. What is 5 × 6?”</li><li>Skip count from 0: “0, 5, 10… keep going.”</li><li>Meaning of times table: “Is 30 in the 5 times table?”</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say one times table reliably, “multiple” has nothing to attach to. Run the TA pre-teach first: recall the 5 times table with a counting stick, then shade the multiples of 5 on a hundred square.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = a number in the times table</li><li><b>times table</b> = counting up in equal steps</li><li><b>skip count</b> = count on by the same number</li></ul>
<h4>Teacher words</h4><ul><li>“A multiple is any number in the times table.”</li><li>“What is the first multiple? The next? The next?”</li><li>“Can we ever list the last multiple? Why not?”</li></ul>
<h4>Routine</h4><p>Read it, model it (skip count), say the structure, solve it, justify it.</p>""",
    "I Do": """<h4>Teaching points</h4><ul><li>List multiples in order: n, 2n, 3n… The 1st multiple is n.</li><li>A number has infinitely many multiples: keep counting on.</li><li>Test a number against the times table, with a reason.</li></ul>
<h4>Watch for</h4><ul><li><b>Leaves out the number itself</b> (lists 8, 12, 16 for the 4s): start every list at n × 1.</li><li><b>Confuses multiple with factor:</b> “A multiple is in the times table.”</li></ul>""",
    "We Do": """<h4>Partner checks</h4><p>“Is it in the 3 times table? 3 × ___ = ___.” Use the stem every time.</p>
<h4>Watch for</h4><ul><li><b>Uneven steps in a track:</b> find the step size first, then count on in equal jumps.</li><li><b>Circles 13 or 23 because they have a 3:</b> “Is it in the 3 times table? 3 × what?”</li></ul>
<h4>If stuck</h4><p>Use a smaller table (2s or 5s) first. Forced choice: “Is 20 in the 5 times table, yes or no?” before “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square and hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: list and recognise multiples. Leave the multiples of 15 and Rosie and Jack (★★★) until listing is secure.</p>
<h4>Avoid</h4><p>Do not accept “it ends in 5” as a test for multiples of 5 without checking: 20 and 110 are multiples of 5 with no digit 5.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>First five multiples of 6: 6, 12, 18, 24, 30. Shows: skip counts and lists.</li><li>Is 57 a multiple of 6? No: multiples of 6 are even, 57 is odd. Shows: tests with a reason.</li></ul>
<h4>Show call</h4><p>7, 17, 37, 77: “Which are multiples of 7? How do you know?” (7 and 77: a 7 in the number is not a test.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ is a multiple of ___ because ___ × ___ = ___.”</p><h4>Support</h4><p>The number line and hundred square are on the pages.</p>""",
}


# ---------- Guide D notes for each problem (shown first in the Guide D panel on that problem's slide) ----------
# Each note draws on the whole guide: teaching point, teacher / student words, ELL language access, Tier 2 learning
# access, the misconception to watch, and the caution, as fits the problem.
def _gd(**k):
    """One problem's teacher note. intro: one sentence that introduces the problem. steps: a list of short steps (or one
    string). tools: the digital tools for this problem, each a dict {"k": tool key, ...its setup}, so the tool opens already
    loaded with this problem's numbers (lessons/README.md "Teacher notes and tools")."""
    import json as _j, html as _h
    order = [('intro', 'Introduce'), ('point', 'Teaching point'), ('steps', 'How to do it'), ('say', 'Teacher words'), ('student', 'Students say'),
             ('tell', 'Tell students'), ('ell', 'ELL access'), ('tier2', 'Tier 2 access'), ('watch', 'Watch for'),
             ('stuck', 'If stuck'), ('reveals', 'This shows')]
    def body(x):
        v = k[x]
        if isinstance(v, (list, tuple)): return '<ol>' + ''.join(f'<li>{i}</li>' for i in v) + '</ol>'
        return f'<p>{v}</p>'
    tools = k.get('tools')
    top = f'<div class="gtools" data-tools="{_h.escape(_j.dumps(tools))}"></div>' if tools else ''
    return top + ''.join(f'<h4>{t}</h4>{body(x)}' for x, t in order if k.get(x))

G1["guide_url"] = "https://drive.google.com/file/d/1jux8bvrBt2vrl4-GgAJuokyju-T1PfZC/view"
G1["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read each ★ question aloud for students who need it. Let them point to the answer before writing.")
for p, g in zip(G1["prereq"], [
    _gd(point="A full ten frame is one ten.", say="“How many? How do you know it is ten?”", ell="Model the answer frame: “It is ten. It is full.”", tier2="Let students touch and count the 10 counters once, then say “one ten”.",
        watch="Counting the empty squares or recounting from 1 every time. Response: “Is every square full? A full frame is ten.”"),
    _gd(point="Count in tens from 10.", say="“Count the tens with me: 10, 20, 30…”",
        ell="Choral count with a clap on each ten, then partners. Frame: “After 30 comes ___.”",
        tier2="Count along the count-in-tens strip with a finger.",
        watch="Saying “40, 41” (switching to ones). Response: “We are counting tens. 30, then 40, then…”"),
    _gd(point="A rod is 10 and a cube is 1.", say="“Point to a ten. Point to a one.”", ell="Use the gesture: long hand for a ten, one finger for a one.", tier2="Lay a real rod next to 10 cubes to show they are the same.",
        watch="Matching the rod to 1 because it is one thing. Response: “Count the cubes in the rod. How many?”",
        stuck="Gate: if a student cannot see a rod or full frame as one ten, stop and compare a ten frame (counters lift out) with a rod (cannot be split)."),
]): p["guide"] = g
G1["learn_guide"] = _gd(point="A ten is one unit worth ten ones. Count the tens first, then the ones.", ell="Pre-teach three words only: ten, ones, represent (“stands for, is worth”). Say each word, students repeat, point to the picture.", student="“There are ___ tens and ___ ones. The number is ___.” Rehearse: choral, partner, on your own.", tier2="Give base-10 rods and cubes and group the tens physically before any picture. Keep them visible all lesson.")
for p, g in zip(G1["ido"], [
    _gd(point="A full ten frame is one ten: 10, 20, 30, then the ones.", say="“A full ten frame is one ten. 10, 20, 30. Then the ones: 31, 32.”", student="“There are 3 tens and 2 ones. The number is 32.”", ell="Point to each frame as you say “ten”; students echo the stem twice.",
        tier2="Students cover the part-filled frame with a hand, count the full frames in tens, then uncover.",
        watch="Counting every counter one by one: model that a full frame is “ten” in one word."),
    _gd(point="Rods are tens, cubes are ones. Tens digit first.", say="“Tens first, then ones. 10, 20, 30, 40… 41, 42… 47.”", student="“There are 4 tens and 7 ones. The number is 47.”",
        ell="Gesture: long hand for each rod, one finger for each cube, as the class counts.",
        tier2="Cover the cubes with your hand, count the rods, then uncover and count on.", watch="Writing 74 for 47: “Tens digit first. How many tens? Write that.”"),
]): p["guide"] = g
for p, g in zip(G1["wedo"], [
    _gd(point="Full ten frames are tens; the part-filled frame shows the ones.", say="“How many full ten frames? Count them in tens.”", ell="Partners say the stem together, then one partner says it alone.",
        tier2="Give real ten frames and counters to copy the picture.",
        watch="Counting the last frame as a ten. Response: “Is it full? Only full frames are tens.”"),
    _gd(point="Find the tens (rods) before the ones (cubes).", say="“Where can you see a ten?” Students point to a rod.", student="“There are 4 tens and 8 ones. The number is 48.”",
        ell="Students point and say “ten” for each rod and “one” for each cube.",
        tier2="Students lay real rods and cubes on top of the picture.", watch="Saying 40 for four tens in the sentence: “How many tens? Just 4.”"),
    _gd(point="Unitise: a box labelled 10 is worth 10. We do not open it.", say="“The box says 10. Ten pencils inside. We count 10, 20, 30, then 31… 36.”", ell="Teach “represent”: “The box represents ten, it stands for ten.”",
        tier2="Replace each box with a rod on the table, then count rods and cubes.",
        watch="Counting each box as 1 (the big error in this lesson). Response: “The label says 10. That is ten inside.”", stuck="Open a real box labelled 10 once to prove it holds ten, close it, then count in tens."),
    _gd(point="Count in tens, not in ones.", say="“Do we count each candle? Or count in tens?” Cold call one student for the stem.",
        ell="Frame: “There are ___ boxes of ten and ___ more candles.” Partners rehearse, then one student says it.",
        tier2="Forced choice first: “Is it 5 or 52?” then “How do you know?”", watch="Losing count of the boxes: touch each box as you say the ten."),
]): p["guide"] = g
for p, g in zip(G1["youdo"], [
    _gd(point="Packs of 10 with no ones: 6 tens and 0 ones.",
        steps="1. Count the packs in tens: “10, 20… 60.” 2. Look for single crayons: none. 3. Write 6 tens 0 ones = 60.",
        tell="“Look out: there are no single crayons. The ones are 0.”",
        ell="Frame: “There are ___ tens and 0 ones. The number is ___.”",
        tier2="Give 6 rods to match the packs and count them in tens.",
        watch="Writing 6 or 600. Ask: “How many ones are left over? So the ones digit is…”"),
    _gd(point="Bricks in tens plus loose bricks.",
        steps="1. Count the tens in tens. 2. Count on the loose bricks in ones. 3. Write tens, ones and the number.",
        tell="“Find the tens first, then the single bricks.”",
        ell="Point and say “ten” for each group and “one” for each loose brick.",
        tier2="Cover the loose bricks, count the tens, uncover and count on.",
        watch="Counting every brick from 1. Response: “Each group is ten. Count in tens: 10, 20…”"),
    _gd(point="Base-10 drawing: rods then cubes.",
        steps="1. Count the rods: 10, 20, 30. 2. Count the cubes: 4 ones. 3. Write 3 tens 4 ones = 34.",
        tell="“A rod is 10. A cube is 1.”",
        ell="Frame: “3 tens and 4 ones is ___.”",
        tier2="Real rods and cubes on the table to build it first.",
        watch="Writing 7 (counting the pieces). Response: “Is a rod worth 1 or 10?”"),
    _gd(point="★★ Bigger numbers: count in tens past 50.",
        steps="1. Count the tens: 10, 20… 80. 2. Count on the single balloons: 81, 82, 83. 3. Write 8 tens 3 ones = 83.",
        tell="“Keep counting in tens past 50. Touch each ten as you count.”",
        ell="Choral count in tens to 100 first. Frame: “There are ___ tens and ___ ones.”",
        tier2="Tick each ten as you count it; use the count-in-tens strip.",
        watch="Losing the count past 50. Response: “Touch each ten on the strip: 50, 60, 70, 80.”"),
    _gd(point="★★ 9 tens is 90, then the ones.",
        steps="1. Count the tens: 90. 2. Count on the ones: 91, 92, 93, 94. 3. Tens digit first: 94.",
        tell="“Look out: write the tens digit first.”",
        ell="Frame: “9 tens and 4 ones is ___.”",
        tier2="Build it with 9 rods and 4 cubes, then write the number.",
        watch="Writing 9 and 4 the wrong way round (49). Response: “How many tens? That digit goes first.”"),
    _gd(point="★★ Show 42: draw 4 rods and 2 cubes.",
        steps="1. 42 is 4 tens and 2 ones. 2. Draw 4 long rods. 3. Draw 2 small squares for the ones.",
        tell="“Draw a line for each ten and a square for each one.”",
        ell="Students say what they drew: “I drew 4 tens and 2 ones.”",
        tier2="Build 42 with real base 10 first, then copy it into the box.",
        watch="Drawing 42 single cubes. Response: “Draw a rod for each ten. How many tens in 42?”"),
    _gd(point="★★★ Count value, not objects.",
        steps="1. Look at what each object is worth. 2. Count the tens, then the ones. 3. Compare with Tiny's 70.",
        tell="“Look out: a box of 10 is worth 10. Count what it is worth.”",
        ell="Pre-teach “right” and “wrong” with thumbs. Frame: “Tiny is wrong. There are ___ balloons.”",
        tier2="Swap each pack for a rod and each balloon for a cube, then count.",
        watch="Agreeing with Tiny by counting every object. Response: “What is one pack worth? Count in tens.”", reveals="Whether the student counts value (25) or objects."),
    _gd(point="★★★ Find the missing tens and ones: 68 is 6 tens 8 ones; Jo has 4 tens.",
        steps="1. Say 68 as “6 tens and 8 ones”. 2. Jo has 4 tens: 6 tens − 4 tens = 2 more tens. 3. Jo has no ones: 8 more ones. 4. 2 tens 8 ones = 28.",
        tell="“Look out: Jo has tens but no single candles.”",
        ell="Pre-teach “needs” and “more”. Frame: “Jo needs ___ more tens and ___ more ones.”",
        tier2="Build 68 with 6 rods and 8 cubes, cover the 4 rods Jo has, count what is left.",
        watch="Writing 64 or 72 (adding the numbers). Response: “Jo has 40. Count on from 40 to 68: how many tens? How many ones?”",
        reveals="Whether the student sees 68 as tens and ones, not just a counting number."),
]): p["guide"] = g
for p, g in zip(G1["exit"], [
    _gd(point="Count tens then ones and write the number.",
        ell="Frame on the board: “___ tens ___ ones = ___.”",
        tier2="Allow rods and cubes to build it.",
        watch="Writing 54 (ones first). Response: “Tens digit first.”",
        reveals="Counts value, writes the digits in order (45)."),
    _gd(point="Tiny counts objects (14); the number is 8 tens 6 ones = 86.",
        ell="Read Tiny's words aloud. Frame: “The number is ___ because there are ___ tens.”",
        tier2="Point to one ten and ask “What is this worth?” before they count.",
        watch="Writing 14 like Tiny. Response: “Is each ten worth 1 or 10?”",
        reveals="Value versus object count. Students who write 14 need tomorrow's pre-teach."),
]): p["guide"] = g

G4["guide_url"] = "https://drive.google.com/file/d/13XCDNSQ2-8hbDvCvnoXB3C3zMIYL6c5z/view"
G4["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Have a place value chart and a clock ready.")
for p, g in zip(G4["prereq"], [
    _gd(point="Skip count from 0 in equal steps.", say="“0, 5, 10… keep going.”",
        ell="Choral count in 5s with a clap on each step. Frame: “After 10 comes ___.”",
        tier2="Count on fingers or along a number line.",
        watch="Uneven steps. Response: “Each jump is 5. Jump 5 from 10.”"),
    _gd(point="Recall a times table fact.", say="“Count in 5s. What is 5 × 6?”",
        ell="Read “×” as “times” and “lots of”. Frame: “5 times 6 is ___.”",
        tier2="Provide a times table square.",
        watch="Adding (11). Response: “Times means lots of. 6 lots of 5: count in 5s six times.”",
        stuck="Gate: if a student cannot say one times table reliably, run the TA pre-teach (counting stick, shade the 5s on a hundred square) before the main lesson."),
    _gd(point="Meaning of “times table”.", say="“Is 30 in the 5 times table? How do you know?”", ell="Forced choice first: “Yes or no?” then the reason.",
        tier2="Count in 5s on a number line and stop when you reach 30.",
        watch="Saying yes without a fact. Response: “Prove it: 5 × ___ = 30.”"),
]): p["guide"] = g
G4["learn_guide"] = _gd(point="A multiple is any number in the times table: the number times a whole number.", ell="Pre-teach three words only: multiple, times table, skip count. Say each, students repeat, point to the arrays.", student="“___ is a multiple of ___ because ___ × ___ = ___.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: counter arrays beside the fact list 3, 6, 9, then a number line of multiples. Keep both visible.")
for p, g in zip(G4["ido"], [
    _gd(point="The 1st multiple of 3 is 3 (3 × 1). Then 6, 9.", say="“The first multiple of 3 is 3, because 3 × 1 = 3.”", student="“6 is a multiple of 3 because 3 × 2 = 6.”",
        ell="Pre-teach “first, second, third” with fingers. Students echo the stem for 6 and 9.",
        tier2="Build each row of 3 with counters.", watch="Leaving out the number itself (starting at 6). Start every list at n × 1."),
    _gd(point="Test each number against the times table, with a reason.", say="Think aloud: “Is 35 in the 7 times table? 7 × 5 = 35. Yes.” For 84, count on from 70: 77, 84.", ell="Use the stem for one number aloud, students repeat it.",
        tier2="Give a list of the 7 times table to tick against; test one number at a time.",
        watch="Thinking 5 is a multiple of 7 because it is in 35: 7 is the first multiple."),
]): p["guide"] = g
for p, g in zip(G4["wedo"], [
    _gd(point="Equal rows show the multiples: 5, 10, 15, 20.", say="“How many in each row? Count in 5s together.”", student="“These numbers are all multiples of 5.”",
        ell="Point to “multiple” and say it together. Frame: “These numbers are all multiples of ___.”",
        tier2="Point to each row as the class counts.",
        watch="Writing 1, 2, 3, 4 (counting rows). Response: “How many counters altogether so far?”"),
    _gd(point="Find the step first (+9), then count on in equal jumps.", say="“What is the step?”",
        ell="Pre-teach “step” as “how much it jumps each time”. Frame: “The step is ___.”",
        tier2="Use the multiplication chart: read down the 9s column.",
        watch="Miscounting steps in a track (unequal skip counting). Response: “Check: does 45 land in the right box?”"),
    _gd(point="List multiples of 2 starting with 2.", say="Choral skip count.",
        ell="Choral count in 2s, then partners take turns saying the next one.",
        tier2="Use a hundred square and shade every second number.",
        watch="Starting at 0 or 4: 2 itself is the first multiple."),
    _gd(point="Test each number with the stem.", say="Partners: “Is it in the 3 times table? 3 × ___ = ___.”", ell="Partner A asks, partner B answers with the stem, then swap.",
        tier2="Give the 3 times table list to check each number.",
        watch="Circling 13 or 23 because they have a 3 in them. Response: “Is it in the 3 times table? 3 × what?”",
        stuck="Use a smaller table first (2s or 5s), then return to 3s."),
]): p["guide"] = g
for p, g in zip(G4["youdo"], [
    _gd(point="List multiples of 4 from 4.",
        steps="1. Start at 4 (4 × 1). 2. Add 4 each time. 3. Stop at 20.",
        tell="“Start with 4 itself. Stop when you reach 20.”",
        ell="Frame: “The multiples of 4 are ___.”",
        tier2="Build rows of 4 counters, or jump in 4s on a number line.",
        watch="Leaving out 4 (lists 8, 12, 16). Response: “What is 4 × 1?”"),
    _gd(point="Count in 7s; find the step first.",
        steps="1. Find the step: 14 − 7 = 7. 2. Add 7 to fill each gap. 3. Check you land on 42 and 70.",
        tell="“Check your count with the numbers already in the track.”",
        ell="Choral count in 7s before writing. Frame: “After 21 comes ___.”",
        tier2="Times table square or the times chart tool.",
        watch="Adding 10 instead of 7. Response: “The step is 7. What is 21 + 7?”"),
    _gd(point="Count in 8s; the track starts at 0.",
        steps="1. Find the step: 16 − 8 = 8. 2. Fill the first box: 8 − 8 = 0. 3. Add 8 to fill each gap.",
        tell="“Look out: the first box comes before 8.”",
        ell="Frame: “The step is 8. Before 8 comes ___.”",
        tier2="Use the number line tool to jump in 8s.",
        watch="Unequal jumps. Response: “Check that 40 lands in its box.”"),
    _gd(point="★★ Multiples of 5 end in 5 or 0.",
        steps="1. Look at the last digit of each number. 2. 5 or 0? It is a multiple of 5. 3. Circle it.",
        tell="“Look at the ones digit. It must be 5 or 0.”",
        ell="Frame: “___ is a multiple of 5 because it ends in ___.”",
        tier2="Count in 5s on a number line and circle the numbers you land on.",
        watch="Circling 53 because it has a 5. Response: “Look at the ones digit. Is it 5 or 0?” (20 and 110 have no 5 but are multiples.)"),
    _gd(point="★★ Multiples of an even number are even.", student="“47 is not a multiple of 4 because multiples of 4 are even and 47 is odd.”",
        steps="1. Multiples of 4: 4, 8, 12… all even. 2. Is 47 even or odd? 3. Write the reason with “because”.",
        tell="“Think: are the multiples of 4 odd or even?”",
        ell="Pre-teach “even” and “odd”. Give the stem above to copy.",
        tier2="Count in 4s past 40 on a number line: 44, 48. Is 47 there?",
        watch="Answering yes or no with no reason. Response: “Finish the sentence: I know because…”"),
    _gd(point="★★ Test each number against the 8 times table.",
        steps="1. Test each number: 8 × ___ = ? 2. Find the one with no fact. 3. Circle it.",
        tell="“Look out: you circle the one that is not a multiple.”",
        ell="Pre-teach “not”. Frame: “___ is not a multiple of 8.”",
        tier2="Give the 8 times table list to tick against.",
        watch="Choosing 56 because it is big. Response: “Check: 8 × 7 = 56. So 56 is a multiple.”"),
    _gd(point="★★★ Anchor on a fact you know, then step in 15s.",
        steps="1. Anchor: 15 × 10 = 150 (10 lots of 15). 2. Count back in 15s: 135, 120, 105. 3. Stop: 90 is less than 100.",
        tell="“Start from a fact you know. Then jump 15 each time.”",
        ell="Pre-teach “between” with two hands apart: 100 here, 160 here. Frame: “The multiples of 15 between 100 and 160 are ___.”",
        tier2="Card with 15, 30, 45, 60, 75, 90; count on in 15s from 90 on a number line.",
        watch="Writing 100 or 160, or missing 105. Response: “Is 100 in the 15 times table? Check each jump is 15.”",
        reveals="Whether students can step on from a known multiple. Skip if overloaded."),
    _gd(point="★★★ Reason: a number can be a multiple of several numbers.",
        steps="1. List multiples of 10. 2. Test each for 3 and 5 (Rosie). 3. Find one that works for both: 30.",
        tell="“The number must work for Rosie and for Jack.”",
        ell="Read each speech bubble aloud. Frame: “They could both be thinking of ___.”",
        tier2="Give lists of multiples of 3 and 10 to compare.",
        watch="Choosing 15 (not a multiple of 2 or 10). Response: “Check Jack's clue too.”",
        reveals="Whether students can reason systematically (30, 60, 90…). Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(G4["exit"], [
    _gd(point="List the first five multiples of 6.",
        ell="Frame on the board: “The first five multiples of 6 are ___.”",
        tier2="Allow the number line on page 2.",
        watch="Starting at 0 or 12. Response: “What is 6 × 1?”",
        reveals="Can skip count and list, starting at 6."),
    _gd(point="Multiples of 6 are even. 57 is odd, so it is not a multiple of 6.",
        ell="Frame: “57 is not a multiple of 6 because multiples of 6 are ___ and 57 is ___.”",
        tier2="Count in 6s on the number line on page 2: 54, 60. Is 57 there?",
        watch="Yes or no with no reason. Response: “Finish the sentence: I know because…”",
        reveals="Tests membership with a reason."),
]): p["guide"] = g


# ---------- more lessons: one file per lesson in defs/ (each defines L, and FRESH if it has redrawn pictures) ----------
def _load_defs():
    import importlib, os as _os
    d = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'defs')
    for f in sorted(_os.listdir(d)):
        if f.endswith('.py') and not f.startswith('_'):
            try:                                  # a lesson file being edited must not stop every other build
                m = importlib.import_module('defs.' + f[:-3])
            except Exception as e:
                import sys as _s; print(f'  skipped defs/{f}: {type(e).__name__}: {e}', file=_s.stderr); continue
            LESSONS.append(m.L); FRESH.update(getattr(m, 'FRESH', {}))
_load_defs()
