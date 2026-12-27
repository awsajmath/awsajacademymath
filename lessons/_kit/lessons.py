"""Content for the two sample customized lessons.
Sources: WRM Y2 Aut B1 Step 3 (Recognise tens and ones) and WRM Y5 Aut B3 Step 1 (Multiples),
their Guide D teaching guides, TA worksheets and teaching slides."""
import svg

def _tj(o):
    """tool data as JSON for a data-* attribute: a story or label typed with an entity ("45&nbsp;cm", "&lt;") is plain
    text in the tool, so its strings are unescaped first; the attribute escape then happens once (no "&amp;nbsp;")."""
    import json as _j2, html as _h2
    def un(x):
        if isinstance(x, str): return _h2.unescape(x).replace("\u00a0", " ")
        if isinstance(x, list): return [un(v) for v in x]
        if isinstance(x, tuple): return [un(v) for v in x]
        if isinstance(x, dict): return {k: un(v) for k, v in x.items()}
        return x
    return _j2.dumps(un(o))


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

# Qatari money (Tim, 24 Nov, Q7 and Q8): generic riyal (QR) notes and dirham coins (1, 5, 10, 25, 50 dh; 100 dh = QR 1),
# plain circles and notes, no real designs. No $, ¢, cents, dollars or US coin names anywhere.
# Amounts: up to Grade 3 write whole units with no decimal point ("120 dirhams"; G3 "QR 1 and 20 dh"; coins "25 dh"); from
# Grade 4 write riyal decimals ("QR 1.20", "QR 0.75"; coins show "0.25"). Decimal notation for money is CCSS 4.MD.A.2 / 4.NF.C.6:
# Tim, 27 Nov: "decimals need to start ... where they do in the CCSS" (this replaces the 24 Nov rule that started them in G3).
# One neutral color scheme on purpose (Tim): plain light-gray circles and plain light-gray rectangles with only the value,
# never the real Qatari coin or note colors, portraits, emblems or patterns. Bigger coins for bigger values, nothing else.
_COIN = {1: 25, 5: 27, 10: 28, 25: 30, 50: 32}
QR_NOTES = (1, 5, 10, 50, 100, 200, 500)
COIN_FILL, NOTE_FILL = '#efefef', '#f4f4f4'


def _gnum(grade):
    """'Grade 3' / 'G3' / 'PK4' / 'Kindergarten' / 3 -> 0 to 5 (PK4 and K are 0)."""
    if isinstance(grade, int): return grade
    g = str(grade or '')
    d = [c for c in g if c.isdigit()]
    if g.upper().startswith('PK') or g.upper().startswith('K'): return 0
    return int(d[0]) if d else 5


def money(amount_dirhams, grade, short=False):
    """The written form of an amount in dirhams for a grade.
    money(25, 'Grade 1') -> '25 dirhams'; money(120, 'Grade 2') -> '120 dirhams'; money(120, 'Grade 3') -> 'QR 1 and 20 dh';
    money(500, 'Grade 3') -> 'QR 5'; money(75, 'Grade 3') -> '75 dh'; money(120, 'Grade 4') -> 'QR 1.20'; money(2000, 'Grade 5') -> 'QR 20';
    money(1, 'K') -> '1 dirham'. short=True writes 'dh' ('25 dh') up to Grade 2.
    No decimal point before Grade 4 (CCSS: decimals start in 4.NF.C, money with decimals in 4.MD.A.2; Tim, 27 Nov)."""
    n = int(round(amount_dirhams))
    g = _gnum(grade)
    r, d = divmod(n, 100)
    if g >= 4:                                  # from Grade 4 coins read as riyal decimals, so amounts are in QR (QR 0.75)
        return f'QR {r:,}' if d == 0 else f'QR {r:,}.{d:02d}'
    if g == 3:                                  # Grade 3: riyals and dirhams, never a decimal point
        if r and d: return f'QR {r:,} and {d} dh'
        return f'QR {r:,}' if r else f'{d} dh'
    if short: return f'{n:,} dh'
    return f'{n:,} dirham' + ('' if n == 1 else 's')


# dirham coins (Ana 13 Dec, "improved coins", same as the printables library): copper 1, 5, 10 dh; silver 25, 50 dh; an inner
# ring; the value big with "dh" under it (Grade 4 and up: the riyal decimal "0.25"). Plain value coins, not copies of real coins.
COIN_C = {1: '#eab98a', 5: '#eab98a', 10: '#eab98a', 25: '#dfe3e8', 50: '#dfe3e8'}


def _coin(cx, cy, r, v, label):
    f = COIN_C.get(v, '#e6e6e6')
    t = lambda yy, s, sz, b=True: (f'<text x="{cx}" y="{yy:.1f}" font-size="{sz:.1f}" font-family="Andika" font-weight="{700 if b else 400}" '
                                     f'text-anchor="middle" fill="#1b1b1b">{s}</text>')
    out = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}" stroke="#1b1b1b" stroke-width="{max(1.2, r * 0.06):.1f}"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{r * 0.82:.1f}" fill="#ffffff" fill-opacity=".45" stroke="#1b1b1b" stroke-width="{max(0.6, r * 0.025):.2f}"/>')
    if str(label).endswith(' dh'):
        n = str(label)[:-3]
        return out + t(cy + r * 0.2, n, r * (0.78 if len(n) < 2 else 0.66)) + t(cy + r * 0.58, 'dh', r * 0.36, False)
    return out + t(cy + r * 0.19, label, r * 0.55)


def coin_label(v, grade=None):
    """The text on a coin: K to G3 whole dirhams ("25 dh"); from Grade 4 riyal decimals ("0.25") (Tim, 24 and 27 Nov)."""
    return f'{v / 100:.2f}' if grade is not None and _gnum(grade) >= 4 else f'{v} dh'


def coins_svg(groups, gap=14, sep=34, grade=None):
    """Plain dirham coins: one neutral gray, only the value ("25 dh"), no real designs or colors. groups: a list of dirham values, or a list
    of such lists (groups drawn apart, e.g. to circle one). A value of 100 or more is drawn as a plain QR note.
    grade: K to G3 (or None) label "25 dh"; Grade 4 and up label the riyal decimal "0.25"."""
    if groups and not isinstance(groups[0], (list, tuple)): groups = [groups]
    x, parts, H = 6, [], 70
    for gi, g in enumerate(groups):
        for v in g:
            if v >= 100 and v % 100 == 0:
                w, h = 92, 50
                parts.append(_note(x, (H - h) / 2, v // 100, w, h)); x += w + gap; continue
            r = _COIN.get(v, 30)
            parts.append(_coin(x + r, H / 2, r, v, coin_label(v, grade)))
            x += 2 * r + gap
        x += sep - gap if gi < len(groups) - 1 else -gap
    W = x + 6
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="min-height:14mm">{"".join(parts)}</svg>'


# riyal notes (Ana 13 Dec, "improved riyal notes", same as the printables library): a color for each value (never blue,
# blue is for answers), a light inner frame, a big "QR 5", the word "5 riyals" and corner numbers. Plain value cards.
NOTE_C = {1: '#e3d3b0', 5: '#f3bf98', 10: '#b5dcaa', 50: '#f4b3ac', 100: '#cfbfea', 200: '#acdcd5', 500: '#f2da82'}


def _note(x, y, riyals, w=110, h=58):
    k, v = h / 40, riyals
    try: n = int(str(v).replace(',', ''))
    except ValueError: n = None
    big = h * (0.36 if len(str(v)) > 2 else 0.42)          # as big as the old plain note
    t = lambda xx, yy, s, sz, b=True: (f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{sz:.1f}" font-family="Andika" font-weight="{700 if b else 400}" '
                                         f'text-anchor="middle" fill="#1b1b1b">{s}</text>')
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{2.5 * k:.1f}" fill="{NOTE_C.get(n, "#e6e6e6")}" stroke="#1b1b1b" stroke-width="{0.7 * k:.2f}"/>'
            f'<rect x="{x + 3 * k:.1f}" y="{y + 3 * k:.1f}" width="{w - 6 * k:.1f}" height="{h - 6 * k:.1f}" rx="{1.6 * k:.1f}" fill="#ffffff" fill-opacity=".55" stroke="#1b1b1b" stroke-width="{0.3 * k:.2f}"/>'
            + t(x + w / 2, y + h * 0.58, f'QR {v}', big) + t(x + w / 2, y + h * 0.86, '1 riyal' if n == 1 else f'{v} riyals', 5.6 * k, False)
            + (t(x + 9 * k, y + 10.5 * k, v, 5.6 * k) + t(x + w - 9 * k, y + h - 5.5 * k, v, 5.6 * k) if 0.6 * big * len(f'QR {v}') <= w - 2 * (9 * k + 2.4 * k * len(str(v))) else ''))   # corner numbers only where the value leaves room


def notes_svg(groups, gap=14, sep=34, w=110, h=58):
    """Plain riyal notes: neutral gray rectangles with only the value ("QR 5"), no real designs or colors. groups: a list of riyal values, or a list of lists."""
    if groups and not isinstance(groups[0], (list, tuple)): groups = [groups]
    x, parts, H = 6, [], h + 8
    for gi, g in enumerate(groups):
        for v in g:
            parts.append(_note(x, 4, v, w, h)); x += w + gap
        x += sep - gap if gi < len(groups) - 1 else -gap
    W = x + 6
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="min-height:14mm">{"".join(parts)}</svg>'


def money_svg(notes=(), coins=(), gap=14, grade=None):
    """Notes then coins in one row: money_svg([1], [25, 10]) draws a QR 1 note, a 25 dh coin and a 10 dh coin."""
    return coins_svg([*(v * 100 for v in notes), *coins], gap=gap, grade=grade)


def track_html(cells):
    return f'<div class="vis">{svg.track(cells)}</div>'

# ---------------------------------------------------------------- LESSON 1
G1 = dict(
    id="G1_Recognise_tens_and_ones", warm_h=26, check_h=44, tools=["rod", "cube", "tenframe", "counters", "hundred"],
    grade="Grade 1",
    title="Recognize tens and ones",
    slug="g1-recognise-tens-and-ones",  # keep live URL after US spelling title change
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
        dict(stars=2, prompt="How many candies?", img="g1_q7_sweets.png", work=tens_sentence(True), a="9 tens 4 ones = 94"),
        dict(stars=2, wide=True, prompt="Draw tens and ones to show 42.", work='<div class="drawbox"></div>', a="4 rods and 2 cubes"),
        dict(stars=3, wide=True, prompt="Majid says he has 70 balloons. Is Majid right?", img="g1_q8_tiny.png", h=34,
             work=yes_no() + f'<p class="frame">There are {BOX} tens and {BOX} ones. Majid has {BOX} balloons.</p>',
             a="No. 2 tens and 5 ones = 25 balloons"),
        dict(stars=3, wide=True, prompt="Jo needs 68 candles. Jo has 4 boxes of 10 candles. How many more candles does Jo need?",
             svg=svg.packs(4, 0, "stick"), h=26,
             work=f'<p class="frame">Jo needs {BOX} more tens and {BOX} more ones.</p><p class="frame">Jo needs {BOX} more candles.</p>',
             a="2 more tens and 8 more ones = 28 candles"),
    ],
    exit=[
        dict(prompt="How many?", img="g1_s13_notes45.png", h=16, work=tens_sentence(True), a="4 tens 5 ones = 45"),
        dict(prompt="Dana says the number is 14. What is the number?", img="g1_s15_tiny86.png", h=40,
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
             high=dict(q=f'<p class="big">458 + 276 = {SBOX}</p>', a="734", slide="458 + 276 = ___")),
        dict(low=dict(q=f'Round 372 to the nearest hundred.<p class="big">{SBOX}</p>', a="400", slide="Round 372 to the nearest hundred. ___"),
             high=dict(q=f'Round 386 to the nearest ten.<p class="big">{SBOX}</p>', a="390", slide="Round 386 to the nearest ten. ___")),
        dict(low=dict(q=f'Circle the greater fraction.{choices(["1/4", "1/6"])}', a="1/4", slide="Which is greater: 1/4 or 1/6?"),
             high=dict(q=f'Write &lt;, &gt; or =.<p class="big">3/4 ◯ 3/8</p>', a="3/4 > 3/8", slide="Write <, > or =: 3/4 ○ 3/8")),
        dict(low=dict(q=f'How long is it from 8:10 to 8:45?<p class="big">{SBOX} minutes</p>', a="35", slide="How long is it from 8:10 to 8:45? ___ minutes"),
             high=dict(q=f'How long is it from 9:50 to 10:35?<p class="big">{SBOX} minutes</p>', a="45", slide="How long is it from 9:50 to 10:35? ___ minutes")),
    ],
    prereq=[
        dict(q=f'Count in 5s.<p class="frame">0, 5, 10, {BOX}, {BOX}</p>', a="15, 20", slide="Count in 5s. 0, 5, 10, ___, ___"),
        dict(q=f'<p class="big">5 × 6 = {SBOX}</p>', a="30", slide="5 × 6 = ___"),
        dict(q=f'Is 30 in the 5 times table? Circle Yes or No.{yes_no()}', a="Yes", slide="Is 30 in the 5 times table? Circle Yes or No."),
    ],
    intro=dict(
        vocab=[("multiple", "a number in the times table"), ("times table", "counting up in equal steps"), ("skip count", "count on by the same number")],
        img="g4_s6_arrays.png",
        rule="A multiple of 3 is in the 3 times table: 3, 6, 9, 12 ...",
        stem="___ is a multiple of ___ because ___ × ___ = ___.",
    ),
    ido=[
        dict(prompt="Write the first 3 multiples of 3.", img="g4_s6_dots.png", h=26,
             work=f'<p class="frame">{BOX}, {BOX}, {BOX}</p><p>6 is a multiple of 3 because</p><p class="frame">3 × {SBOX} = 6</p>',
             a="3, 6, 9. 3 × 2 = 6",
             notes="DO: Build each row of 3. SAY: 'The 1st multiple of 3 is 3, because 3 × 1 = 3.' Stress: the number itself is the first multiple. Model the stem for 6."),
        dict(wide=True, prompt="Circle the numbers in the 7 times table.", big="35   84   5   70   15   43   79",
             work=choices([35, 84, 5, 70, 15, 43, 79]), a="35, 70, 84",
             notes="THINK ALOUD: 'Is 35 in the 7 times table? 7 × 5 = 35. Yes.' Show 5 is not (7 is the first multiple). For 84 count on from 70: 77, 84."),
    ],
    wedo=[
        dict(wide=True, prompt="Write the numbers shown. Complete the sentence.",
             svg=svg.stack(svg.frames_h(5, cell=36), svg.frames_h(10, cell=36), svg.frames_h(15, cell=36), svg.frames_h(20, cell=36), gap=14),
             work=f'<p class="frame">{BOX} {BOX} {BOX} {BOX}</p><p class="frame">These numbers are all multiples of {SBOX}</p>',
             a="5, 10, 15, 20. Multiples of 5",
             notes="ASK: 'How many in each row?' Count in 5s together. Use the word 'multiple' in the stem."),
        dict(wide=True, prompt="Complete the number track.", svg=svg.track(["0", "9", "", "", "", "45", "", "", "", "81", ""]),
             work="", a="0, 9, 18, 27, 36, 45, 54, 63, 72, 81, 90",
             notes="ASK: 'What is the step?' (+9). Find the step first, then count on in equal jumps."),
        dict(wide=True, prompt="Write the multiples of 2 up to 20.", work=lines(2), a="2, 4, 6, 8, 10, 12, 14, 16, 18, 20",
             notes="Choral skip count. Check that 2 is included as the first multiple."),
        dict(wide=True, prompt="Circle the multiples of 3.", big="23   6   13   18   21   32",
             work=choices([23, 6, 13, 18, 21, 32]), a="6, 18, 21",
             notes="Partners test each number: 'Is it in the 3 times table? 3 × __ = __.' Use the stem."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Write the multiples of 4 up to 20.", work=lines(2), a="4, 8, 12, 16, 20"),
        dict(stars=1, wide=True, prompt="Count in 7s. Complete the number track.", svg=svg.track(["7", "14", "21", "", "", "42", "49", "", "", "70"]),
             work="", a="28, 35, 56, 63"),
        dict(stars=1, wide=True, prompt="Count in 8s. Complete the number track.", svg=svg.track(["", "8", "16", "", "", "40", "", "", "", "", ""]),
             work="", a="0, 24, 32, 48, 56, 64, 72, 80"),
        dict(stars=2, wide=True, prompt="Circle the multiples of 5.", work=choices([12, 25, 40, 53, 70, 85]), a="25, 40, 70, 85"),
        dict(stars=2, wide=True, prompt="Is 47 a multiple of 4? Circle Yes or No. Explain how you know.", work=yes_no() + '<p class="frame">I know because ...</p>' + lines(2),
             a="No. Multiples of 4 are even. 47 is odd."),
        dict(stars=2, wide=True, prompt="Circle the number that is <b>not</b> a multiple of 8.", work=choices([8, 56, 6, 16]), a="6"),
        dict(stars=3, wide=True, prompt="Write all the multiples of 15 between 100 and 160.", work=f'<p class="frame">{BOX}, {BOX}, {BOX}, {BOX}</p>',
             a="105, 120, 135, 150"),
        dict(stars=3, wide=True, prompt="Reem and Jassim each think of a number. Could it be the same number? Circle Yes or No. Write a number.", img="g4_q8_rosie_jack.png", h=30,
             work=yes_no() + f'<p class="frame">They could both be thinking of {BOX}</p>', a="Yes, 30 (or 60, 90 ...)"),
    ],
    exit=[
        dict(wide=True, prompt="Write the first 5 multiples of 6.", work=f'<p class="frame">{BOX}, {BOX}, {BOX}, {BOX}, {BOX}</p>', a="6, 12, 18, 24, 30"),
        dict(wide=True, prompt="Is 57 a multiple of 6? Circle Yes or No. Explain how you know.", work=yes_no() + '<p class="frame">I know because ...</p>' + lines(1),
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
    "g1_q8_tiny": svg.side_by_side(svg.packs(2, 5, "dot"), svg.speech("Majid", "I have 70 balloons.", 190)),
    "g1_s13_notes45": svg.packs(4, 5, "dot"),
    "g1_s15_tiny86": svg.stack(_packs_fit(8, 6, "dot", per_row=4), svg.speech("Dana", "I think the number is 14.", 220)),
    "g4_s6_arrays": svg.dot_rows([1, 2, 3]),
    "g4_s6_dots": svg.dot_rows([1, 2, 3]),
    "g4_q1_counters": svg.stack(svg.frames_h(5), svg.frames_h(10), svg.frames_h(15), svg.frames_h(20)),
    "g4_q8_rosie_jack": svg.side_by_side(svg.speech("Reem", "My number is a|multiple of 3 and 5.", 190),
                                         svg.speech("Jack", "My number is a|multiple of 2 and 10.", 190)),
}


# ---------- Guide D notes for the lesson player (📘 Guide D panel), one entry per slide section ----------
# Written from each step's Guide D teaching guide (Curriculum Hub). Plain HTML: <h4>, <ul>, <p>, <div class="dnm">.
G1["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 1 · Step 3 · Recognize tens and ones"
G1["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A “ten” can be one labeled unit worth ten ones, so a two-digit number is some tens and some ones: “There are ___ tens and ___ ones. The number is ___.”</p>
<div class="dnm"><b>Do not miss:</b> a box, pack or rod labeled “10” is worth 10. Do not count it as one.</div>
<h4>Key model</h4><p>Base-10 rods and cubes; boxes or packs labeled 10 with loose ones.</p>
<h4>Avoid</h4><p>Place value counters and the T | O chart. They come in Step 4.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: time, add, length, shapes.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>A full ten frame is one ten: “How many? How do you know it is ten?”</li><li>Count in tens: “Count the tens with me.” Touch each rod.</li><li>Match a rod to 10 and a cube to 1: “Point to a ten. Point to a one.”</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot see a full ten frame or a rod as one ten, stop. Compare a ten frame (counters lift out) with a rod (cannot be split) so “ten” becomes one unit.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = ten ones together</li><li><b>ones</b> = single loose objects</li><li><b>represent</b> = stands for, is worth</li></ul>
<h4>Teacher words</h4><ul><li>“What does this box or rod represent?”</li><li>“Where can you see the ten?”</li><li>“Do you need to count each one? Or count in tens?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it: group the tens, then count the ones. Rehearse: choral, partner, then on your own.</p>""",
    "I Do": """<h4>Teaching points</h4><ul><li>Count tens first (10, 20, 30…), then count on the ones.</li><li>4 rods and 7 cubes: “4 tens 7 ones = 47.”</li><li>Write the tens digit first, then the ones digit: 47, not 74.</li></ul>
<h4>Watch for</h4><ul><li>Writing the digits reversed (74 for 47): “Tens digit first. How many tens? Write that.”</li><li>Saying 20 for two tens: “How many tens? Just 2.”</li></ul>""",
    "We Do": """<h4>Boxes and packs labeled 10</h4><p>“The box says 10. Ten in here, we do not open it.” Count 10, 20, 30, then the loose ones.</p>
<h4>Watch for</h4><ul><li><b>Counts each box as 1:</b> “The label says 10. That is ten inside. Count in tens.”</li><li><b>Counts every object one by one:</b> “Each box is a ten. 10, 20, 30… then the ones.”</li></ul>
<h4>If stuck</h4><p>Open a real box labeled 10 once to prove it holds ten, close it, then count in tens. Cover the ones and count the tens first.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rods and cubes on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: read a base-10 or boxes-of-ten picture and say “___ tens ___ ones, the number is ___”. Leave the fully abstract labels, the find-the-mistake question and Jo's candles (★★★) until unitizing is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>4 packs of 10 and 5 loose ones: 4 tens, 5 ones, 45. Shows: counts value, writes in order.</li><li>Dana says 14 for 8 tens and 6 ones: wrong, it is 86. Shows: value, not object count.</li></ul>
<h4>Show call</h4><p>5 boxes of 10 and 3 loose ones: “How many? Did you count in tens or in ones?” (53)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“There are ___ tens and ___ ones. The number is ___.”</p><h4>Support</h4><p>The count-in-tens strip is on the page. Keep base-10 on the tables.</p>""",
}

G4["guide_src"] = "Guide D · WRM Y5 · Autumn · Block 3 · Step 1 · Multiples"
G4["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A multiple of a number is any number in its times table, the number times a whole number: “___ is a multiple of ___ because ___ × ___ = ___.”</p>
<div class="dnm"><b>Do not miss:</b> the first multiple of a number is the number itself (3 × 1 = 3).</div>
<h4>Key model</h4><p>Counter arrays beside the fact list n, 2n, 3n…, then a number line of multiples.</p>
<h4>Avoid</h4><p>Factors, common multiples and LCM. They are later steps. Reem and Jassim (★★★) is reasoning only: do not teach the term.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: rounding, subtract, divide, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Recall a times table: “Count in 5s. What is 5 × 6?”</li><li>Skip count from 0: “0, 5, 10… keep going.”</li><li>Meaning of times table: “Is 30 in the 5 times table?”</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot say one times table reliably, “multiple” has nothing to attach to. Run the instructional assistant pre-teach first: recall the 5 times table with a counting stick, then shade the multiples of 5 on a hundred square.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>multiple</b> = a number in the times table</li><li><b>times table</b> = counting up in equal steps</li><li><b>skip count</b> = count on by the same number</li></ul>
<h4>Teacher words</h4><ul><li>“A multiple is any number in the times table.”</li><li>“What is the first multiple? The next? The next?”</li><li>“Can we ever list the last multiple? Why not?”</li></ul>
<h4>Routine</h4><p>Read it, model it (skip count), say the structure, solve it, justify it.</p>""",
    "I Do": """<h4>Teaching points</h4><ul><li>List multiples in order: n, 2n, 3n… The 1st multiple is n.</li><li>A number has infinitely many multiples: keep counting on.</li><li>Test a number against the times table, with a reason.</li></ul>
<h4>Watch for</h4><ul><li><b>Leaves out the number itself</b> (lists 8, 12, 16 for the 4s): start every list at n × 1.</li><li><b>Confuses multiple with factor:</b> “A multiple is in the times table.”</li></ul>""",
    "We Do": """<h4>Partner checks</h4><p>“Is it in the 3 times table? 3 × ___ = ___.” Use the stem every time.</p>
<h4>Watch for</h4><ul><li><b>Uneven steps in a track:</b> find the step size first, then count on in equal jumps.</li><li><b>Circles 13 or 23 because they have a 3:</b> “Is it in the 3 times table? 3 × what?”</li></ul>
<h4>If stuck</h4><p>Use a smaller table (2s or 5s) first. Forced choice: “Is 20 in the 5 times table, yes or no?” before “How do you know?”</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Times table square and hundred square on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: list and recognize multiples. Leave the multiples of 15 and Reem and Jassim (★★★) until listing is secure.</p>
<h4>Avoid</h4><p>Do not accept “it ends in 5” as a test for multiples of 5 without checking: 20 and 110 are multiples of 5 with no digit 5.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>First 5 multiples of 6: 6, 12, 18, 24, 30. Shows: skip counts and lists.</li><li>Is 57 a multiple of 6? No: multiples of 6 are even, 57 is odd. Shows: tests with a reason.</li></ul>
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
    loaded with this problem's numbers (lessons/README.md "Teacher notes and tools").
    best: the problem's 2-3 BEST tools, ranked best first, same dicts as tools (planned tool keys allowed: they show as
    "coming soon"); every key must be in tools_catalog.py (unknown key = ValueError). Shown as the "Best tools" row at
    the top of the guide. Without best the player uses the first 3 tools. Brief: handoff/team/BESTTOOLS.md.
    support: the "Visual / concrete support" card, opened only if needed: a dict with concrete (hands-on way), visual
    (picture way), say (teacher words), ideas, tools (pre-loaded like tools). Each value a string or list of steps.
    concrete_tool / visual_tool (in support): the tool that matches the concrete way and the visual way (one setup or a
    list of up to 2; planned keys allowed), shown right under that part of the card. Or add them later with
    set_support_tools(L, ...)."""
    import json as _j, html as _h
    order = [('intro', 'Introduce'), ('point', 'Teaching point'), ('steps', 'How to do it'), ('say', 'Teacher words'), ('student', 'Students say'),
             ('tell', 'Tell students'), ('ell', 'ELL access'), ('tier2', 'Tier 2-3 access'), ('watch', 'Watch for'),
             ('stuck', 'If stuck'), ('reveals', 'This shows')]
    def body(x):
        v = k[x]
        if isinstance(v, (list, tuple)): return '<ol>' + ''.join(f'<li>{i}</li>' for i in v) + '</ol>'
        return f'<p>{v}</p>'
    def body2(v):
        if isinstance(v, (list, tuple)): return '<ol>' + ''.join(f'<li>{i}</li>' for i in v) + '</ol>'
        return f'<p>{v}</p>'
    tools = k.get('tools')
    top = f'<div class="gtools" data-tools="{_h.escape(_tj(tools))}"></div>' if tools else ''
    # best: the problem's 2-3 best tools, ranked best first (same dicts as tools; planned keys allowed; keys checked
    # against tools_catalog.py). The player shows them as the "Best tools" row at the TOP of the guide
    # (handoff/team/BESTTOOLS.md). The div goes LAST in the note so defs that read a note's leading gtools div still work.
    # No best: nothing is written; the player and the audit fall back to the note's first 3 tools.
    import tools_catalog as _tc
    best, tail = k.get('best'), ''
    if best is not None:
        best = _tc.validate_best(best)
        bm = {t['k']: _tc.meta(t['k']) for t in best if _tc.is_planned(t['k'])}
        tail = (f'<div class="gbest" data-src="best" data-best="{_h.escape(_tj(best))}"'
                + (f' data-meta="{_h.escape(_tj(bm))}"' if bm else '') + '></div>')
    sup = k.get('support')                        # Visual / concrete support card (opened only if needed)
    card = ''
    if sup:
        if not isinstance(sup, dict): sup = {'concrete': sup}
        parts = [('concrete', 'Concrete (hands-on)'), ('visual', 'Visual'), ('say', 'Teacher words'), ('ideas', 'More ideas')]
        stools = sup.get('tools')
        st = f'<div class="gtools" data-tools="{_h.escape(_tj(stools))}"></div>' if stools else ''
        # concrete_tool / visual_tool: the tool that matches the hands-on way and the picture way (a virtual twin of
        # the materials, pre-loaded; planned keys show as "coming soon"), right under that part of the card
        inner = ''.join(f'<h5>{t}</h5>{body2(sup[x])}' + (support_tool_div(x, sup[x + "_tool"]) if sup.get(x + '_tool') else '')
                        for x, t in parts if sup.get(x))
        card = f'<details class="gsupport"><summary>Concrete/visual access</summary>{st}{inner}</details>'
    return top + ''.join(f'<h4>{t}</h4>{body(x)}' for x, t in order if k.get(x)) + card + tail


def set_best(L, best):
    """Give each problem its best tools AFTER the def has built (and maybe trimmed or post-processed) its notes; the same
    as _gd(best=...) on each note. best = {"warm": [4 lists, one per warm-up box], "prereq": [...], "ido": [...],
    "wedo": [...], "youdo": [...], "exit": [...]}: one list (ranked tool setups) per problem in the def's FINAL order;
    None leaves that problem as it is. A best row already in a note is replaced. Call it last in the def."""
    import re as _re
    def put(g, b, where):
        div = _gd(best=b)                                  # validates the keys (tools_catalog.py)
        g0 = g or ''
        ng = _re.sub(r'<div class="gbest"[^>]*></div>', '', str(g0)) + div
        if hasattr(g0, 'kw'):                             # notes that remember their fields (defs/_yb18.G)
            n2 = type(g0)(ng); n2.kw = dict(g0.kw, best=b); return n2
        return ng
    for sec, lists in best.items():
        if sec == 'warm':
            W = L.get('warm4') or []
            wg = list(L.get('warm4_guides') or [])
            assert len(lists) == len(W), (L['id'], 'warm', len(lists), len(W))
            wg += [''] * (len(W) - len(wg))
            for i, b in enumerate(lists):
                if b is None: continue
                if isinstance(W[i], dict) and W[i].get('guide'):         # a box's own guide wins (render_site.py)
                    W[i]['guide'] = put(W[i]['guide'], b, f'warm[{i}]')
                    if wg[i]: wg[i] = W[i]['guide']
                else: wg[i] = put(wg[i] or L.get('warm_guide', ''), b, f'warm[{i}]')
            L['warm4_guides'] = wg
            continue
        items = L[sec]
        assert len(lists) == len(items), (L['id'], sec, len(lists), len(items))
        for i, (p, b) in enumerate(zip(items, lists)):
            if b is not None: p['guide'] = put(p.get('guide', ''), b, f'{sec}[{i}]')
    return L


NOPENCIL_MODES = ('point', 'tap', 'hold_up', 'build', 'sort', 'match', 'say')
NOPENCIL_CARDS = ('number', 'fingers', 'yesno', 'samediff', 'morefewer', 'word', 'picture')


def nopencil_check(e, where=''):
    """Check one No-pencil way entry (handoff/team/NOPENCIL.md) and return it cleaned. mode: point | tap | hold_up | build |
    sort | match | say; prompt: one short child-facing sentence; choices + answer (point / tap / hold_up; answer is one of the
    choices); card (hold_up / tap: number, fingers, yesno, samediff, morefewer, picture); at (point: where the answer is on the
    picture: left, middle, right, top, bottom or its place 1, 2, 3 ... in the row; a list of places when 2 or more are
    right, with answers the same list; a point with no choices and no at is teacher-observed, with no key); pairs (match: [[thing, its match], ...]);
    groups (sort: {group: [things]}); frame (say: a sentence frame with ___); correct_when: one line for the adult; tool:
    an optional built tool setup (tools_catalog.py), pre-loaded with the problem's numbers."""
    import re as _re, tools_catalog as _tc
    e = dict(e)
    m = e.get('mode')
    assert m in NOPENCIL_MODES, f'{where}: no-pencil mode {m!r}'
    for k in ('prompt', 'correct_when'):
        v = str(e.get(k) or '').strip()
        assert v, f'{where}: no-pencil {k} is empty'
        assert '—' not in v and not _re.search(r'\bTA\b', v), f'{where}: no-pencil {k}: no em dashes, say instructional assistant'
        e[k] = v
    assert not _re.search(r'[.!?]\s+[A-Z]', e['prompt'].replace('...', '')), f'{where}: no-pencil prompt must be one sentence: {e["prompt"]}'
    if e.get('steps') is not None:                   # several blanks, one at a time (G1, 29 Nov)
        st = []
        for j, t in enumerate(e['steps']):
            t = dict(t)
            assert str(t.get('prompt') or '').strip() and t.get('choices') and t.get('answer') in t['choices'], f'{where}: no-pencil step {j}: prompt, choices and an answer in them'
            t.setdefault('card', e.get('card') or 'number'); assert t['card'] in NOPENCIL_CARDS, f'{where}: no-pencil step {j} card {t["card"]!r}'
            assert '—' not in t['prompt'], f'{where}: no-pencil step {j}: no em dashes'
            st.append(t)
        assert len(st) >= 2 and m in ('tap', 'hold_up'), f'{where}: no-pencil steps: 2 or more, mode tap or hold_up'
        e['steps'] = st; e['card'] = st[0]['card']; e['choices'] = st[0]['choices']; e['answer'] = st[0]['answer']
    if e.get('answers') is not None:                 # several right tiles, all to find (G1, 29 Nov)
        assert len(e['answers']) >= 2 and e.get('choices') and all(a in e['choices'] for a in e['answers']), f'{where}: no-pencil answers must be 2+ of the choices'
        e['answer'] = e['answers'][0]
    if isinstance(e.get('at'), list):                # 2 or more right places on the picture (audit F3, Dec)
        assert m == 'point' and e.get('answers') == e['at'], f'{where}: no-pencil at list needs mode point and answers = at'
    if m in ('point', 'tap', 'hold_up') and e.get('choices') is not None:
        assert e.get('answer') in e['choices'] or isinstance(e.get('answer'), int) and m == 'point', f'{where}: no-pencil answer {e.get("answer")!r} not in {e["choices"]}'
    if m in ('tap', 'hold_up'):
        assert e.get('choices') and e.get('card') in NOPENCIL_CARDS, f'{where}: no-pencil {m} needs choices and a card'
    if m == 'match': assert len(e.get('pairs') or []) >= 2, f'{where}: no-pencil match needs 2+ pairs'
    if m == 'sort': assert len(e.get('groups') or {}) >= 2, f'{where}: no-pencil sort needs 2+ groups'
    if m == 'say': assert '___' in str(e.get('frame') or ''), f'{where}: no-pencil say needs a frame with ___'
    if e.get('tool') is not None:
        t = _tc.validate_tools([e['tool']], f'{where} no-pencil tool', maxn=1)[0]
        assert not _tc.is_planned(t['k']), f'{where}: no-pencil tool must be built: {t["k"]}'
        e['tool'] = t
    return e


def _np_pics(e):
    """the PK picture (defs/_pk_a.pkpic, assets/pictures) for each picture choice, match item and sort item that has one:
    e["pics"] = {name: svg}. The board's tap cards and cards.pdf draw them; names with no picture show as words."""
    names = []
    if e.get('card') in ('picture', 'word'): names += [str(x) for x in e.get('choices') or []]
    for t in e.get('steps') or []:
        if t.get('card') in ('picture', 'word'): names += [str(x) for x in t['choices']]
    for x, y in e.get('pairs') or []: names += [str(x), str(y)]
    for items in (e.get('groups') or {}).values(): names += [str(x) for x in items]
    pics = dict(e.get('pics') or {})                  # a def may give its own picture for a name (picture fixes, 4 Dec): it wins
    if e.get('card') in ('word', 'picture'):           # G2: clocks, fraction bars, coins, check / cross (nopencil_pics.py)
        import nopencil_pics as _npp
        for w in [str(x) for x in e.get('choices') or []] + [str(x) for t in e.get('steps') or [] for x in t['choices']]:
            if w in pics: continue
            svg = _npp.pic(w)
            if svg: pics[w] = svg
        names = [w for w in names if w not in pics]
    try:
        from defs._pk_a import pkpic
    except Exception:
        if pics: e['pics'] = pics
        return e
    if e.get('card') == 'word':                       # Tim (K-G2): word cards get a small picture beside the word
        import wordpics
        for w in names:
            if w in pics: continue
            p = wordpics.wordpic(w)
            if p: pics[w] = f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{p}</svg>'
    for w in names:                                   # picture fixes (4 Dec): a cube card is a 3D cube, never a flat square
        if w in pics or str(w).strip().lower() not in ('cube', 'cuboid'): continue
        try:
            from defs._g1_shapes import solid as _solid
            pics[w] = _solid(str(w).strip().lower(), size=84, color='red', hidden=False)
        except Exception:
            pass
    # picture fixes (4 Dec): "3 dots" / "2 fish" draw that many (dots in dice patterns), and "brown leaf" / "red leaf"
    # draw the leaf in that color; before, every such card showed ONE picture in its own color.
    import re as _re
    _COL = {'red': '#e5484d', 'brown': '#9a6a3a', 'green': '#3f9b3a', 'yellow': '#f2c300', 'blue': '#2f6fd1',
            'orange': '#f08a24', 'purple': '#7b4bb7', 'pink': '#e85d9a', 'white': '#ffffff', 'black': '#222222', 'gray': '#9aa0a6'}
    _DICE = {1: [(50, 50)], 2: [(27, 27), (73, 73)], 3: [(24, 24), (50, 50), (76, 76)], 4: [(28, 28), (72, 28), (28, 72), (72, 72)],
             5: [(24, 24), (76, 24), (50, 50), (24, 76), (76, 76)], 6: [(28, 20), (72, 20), (28, 50), (72, 50), (28, 80), (72, 80)]}

    def _grid(n):
        rows = {2: [1, 1], 3: [2, 1], 4: [2, 2], 5: [3, 2], 6: [3, 3], 7: [4, 3], 8: [4, 4], 9: [5, 4], 10: [5, 5]}[n]
        out, cols, dy = [], max(rows), 100 / len(rows)
        for r, m in enumerate(rows):
            x0 = (100 - m * 100 / cols) / 2
            out += [(x0 + (c + 0.5) * 100 / cols, dy * (r + 0.5)) for c in range(m)]
        return out, 0.88 * 100 / max(cols, len(rows))
    for w in names:
        if w in pics or not str(w).strip(): continue
        words = str(w).split()
        n, col = 1, None
        if len(words) > 1 and _re.fullmatch(r'\d+', words[0]) and 2 <= int(words[0]) <= 10:
            n, words = int(words[0]), words[1:]
        if len(words) > 1 and words[0].lower() in _COL:
            col, words = _COL[words[0].lower()], words[1:]
        w2 = ' '.join(words)
        sz = 0.5 if set(w2.lower().split()) & {'small', 'little', 'tiny'} else 1.0   # "small bear" drawn smaller than "big bear"
        for k in (w2.split()[-1], w2.split()[-1].rstrip('s'), w2.replace(' ', '')):
            try:
                y1, s1 = 50 + (84 - 84 * sz) / 2, 84 * sz
                svg = pkpic(k, 50, y1, s1, col) if col else pkpic(k, 50, y1, s1)
            except Exception:
                continue
            if svg and n > 1:
                if k == 'dot' and n <= 6:
                    pos, s = _DICE[n], 32
                else:
                    pos, s = _grid(n)
                svg = ''.join((pkpic(k, x, y, s, col) if col else pkpic(k, x, y, s)) for x, y in pos)
            if svg: pics[w] = f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{svg}</svg>'; break
    for w in names:                                   # a 3D shape name with no picture yet: the solid (picture fixes, 4 Dec)
        if w in pics or str(w).strip().lower() not in ('sphere', 'cylinder', 'cone', 'pyramid', 'square pyramid'): continue
        try:
            from defs._g1_shapes import solid as _solid
            pics[w] = _solid(str(w).strip().lower(), size=84, color='blue', hidden=False)
        except Exception:
            pass
    if pics: e['pics'] = pics
    return e


def set_nopencil(L, ways):
    """Give every problem its No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov: PK-2 lessons can be taught to children
    who cannot write yet; the papers stay, but every problem can also be answered by pointing, tapping, holding up a card
    or fingers, building, sorting, matching or saying). ways = {"warm": [4 entries], "prereq": [...], "ido": [...],
    "wedo": [...], "youdo": [...], "exit": [...]}: one entry per problem in the def's FINAL order (see nopencil_check);
    None leaves a problem without one. Writes <div class="gnopencil" data-np="..."> at the end of each problem's note
    (the player draws the guide strip and the board's ✋ from it) and L["nopencil"] (render_site.py builds cards.pdf from
    it). Call it last in the def (after set_best / set_support_tools)."""
    import re as _re, json as _j, html as _h
    out = {}
    def put(g, e):
        g0 = g or ''
        ng = _re.sub(r'<div class="gnopencil"[^>]*></div>', '', str(g0)) + f'<div class="gnopencil" data-np="{_h.escape(_tj(e))}"></div>'
        if hasattr(g0, 'kw'):
            n2 = type(g0)(ng); n2.kw = dict(g0.kw); return n2
        return ng
    for sec, lists in ways.items():
        if sec == 'warm':
            W = L.get('warm4') or []; wg = list(L.get('warm4_guides') or []); wg += [''] * (len(W) - len(wg))
            assert len(lists) == len(W), (L['id'], 'warm', len(lists), len(W))
            for i, e in enumerate(lists):
                if e is None: continue
                e = _np_pics(nopencil_check(e, f'{L["id"]} warm[{i}]')); e['key'] = f'warm-{i}'
                if isinstance(W[i], dict) and W[i].get('guide'):
                    W[i]['guide'] = put(W[i]['guide'], e)
                    if wg[i]: wg[i] = W[i]['guide']
                else: wg[i] = put(wg[i] or L.get('warm_guide', ''), e)
                out.setdefault(sec, [None] * len(W))[i] = e
            L['warm4_guides'] = wg
            continue
        items = L[sec]
        assert len(lists) == len(items), (L['id'], sec, len(lists), len(items))
        for i, (p, e) in enumerate(zip(items, lists)):
            if e is None: continue
            e = _np_pics(nopencil_check(e, f'{L["id"]} {sec}[{i}]')); e['key'] = f'{"pre" if sec == "prereq" else sec}-{i}'
            p['guide'] = put(p.get('guide', ''), e)
            out.setdefault(sec, [None] * len(items))[i] = e
    L['nopencil'] = out
    return L


def support_tool_div(role, tools):
    """The support card's tool row for role "concrete" or "visual": one setup or a list of up to 2 (checked against
    tools_catalog.py). Planned tools carry their name and purpose for the player's "coming soon" chip."""
    import json as _j, html as _h, tools_catalog as _tc
    tl = _tc.validate_tools(tools, f'support {role}_tool')
    bm = {t['k']: _tc.meta(t['k']) for t in tl if _tc.is_planned(t['k'])}
    return (f'<div class="gstool" data-role="{role}" data-best="{_h.escape(_tj(tl))}"'
            + (f' data-meta="{_h.escape(_tj(bm))}"' if bm else '') + '></div>')


def set_support_tools(L, tools):
    """Give each problem's Visual / concrete support card its matching tools AFTER the def has built its notes (the same
    as _gd(support=dict(concrete_tool=..., visual_tool=...))). tools = {"warm": [...], "prereq": [...], ...}: per
    problem in the def's final order a pair (concrete_tool, visual_tool), each one setup, a list of up to 2, or None
    (keep). The row goes right after that part's steps in the card; a row already there is replaced. Notes with no
    support card are left alone (assert: give the problem a card first). Call it last in the def (after set_best is fine)."""
    import re as _re
    heads = {'concrete': 'Concrete (hands-on)', 'visual': 'Visual'}
    def put(g, pair, where):
        g0 = g or ''; s = str(g0)
        assert '<details class="gsupport">' in s, f'{L["id"]} {where}: no Visual / concrete support card in this note'
        for role, tl in zip(('concrete', 'visual'), pair):
            if tl is None: continue
            s = _re.sub(r'<div class="gstool" data-role="' + role + r'"[^>]*></div>', '', s)
            m = _re.search(r'<h5>' + _re.escape(heads[role]) + r'</h5>(<ol>.*?</ol>|<p>.*?</p>)', s, _re.S)
            assert m, f'{L["id"]} {where}: the support card has no {heads[role]} part for {role}_tool'
            s = s[:m.end()] + support_tool_div(role, tl) + s[m.end():]
        if hasattr(g0, 'kw'):                             # notes that remember their fields (defs/_yb18.G)
            n2 = type(g0)(s); n2.kw = dict(g0.kw); return n2
        return s
    for sec, lists in tools.items():
        if sec == 'warm':
            W = L.get('warm4') or []; wg = list(L.get('warm4_guides') or []); wg += [''] * (len(W) - len(wg))
            assert len(lists) == len(W), (L['id'], 'warm', len(lists), len(W))
            for i, pair in enumerate(lists):
                if pair is None: continue
                if isinstance(W[i], dict) and W[i].get('guide'):
                    W[i]['guide'] = put(W[i]['guide'], pair, f'warm[{i}]')
                    if wg[i]: wg[i] = W[i]['guide']
                else: wg[i] = put(wg[i], pair, f'warm[{i}]')
            L['warm4_guides'] = wg
            continue
        items = L[sec]
        assert len(lists) == len(items), (L['id'], sec, len(lists), len(items))
        for i, (p, pair) in enumerate(zip(items, lists)):
            if pair is not None: p['guide'] = put(p.get('guide', ''), pair, f'{sec}[{i}]')
    return L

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
    _gd(point="Unitize: a box labeled 10 is worth 10. We do not open it.", say="“The box says 10. Ten pencils inside. We count 10, 20, 30, then 31… 36.”", ell="Teach “represent”: “The box represents ten, it stands for ten.”",
        tier2="Replace each box with a rod on the table, then count rods and cubes.",
        watch="Counting each box as 1 (the big error in this lesson). Response: “The label says 10. That is ten inside.”", stuck="Open a real box labeled 10 once to prove it holds ten, close it, then count in tens."),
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
        tier2="Check off each ten as you count it; use the count-in-tens strip.",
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
        steps="1. Look at what each object is worth. 2. Count the tens, then the ones. 3. Compare with Majid's 70.",
        tell="“Look out: a box of 10 is worth 10. Count what it is worth.”",
        ell="Pre-teach “right” and “wrong” with thumbs. Frame: “Majid is wrong. There are ___ balloons.”",
        tier2="Swap each pack for a rod and each balloon for a cube, then count.",
        watch="Agreeing with Majid by counting every object. Response: “What is one pack worth? Count in tens.”", reveals="Whether the student counts value (25) or objects."),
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
    _gd(point="Dana counts objects (14); the number is 8 tens 6 ones = 86.",
        ell="Read Dana's words aloud. Frame: “The number is ___ because there are ___ tens.”",
        tier2="Point to one ten and ask “What is this worth?” before they count.",
        watch="Writing 14 like Dana. Response: “Is each ten worth 1 or 10?”",
        reveals="Value versus object count. Students who write 14 need tomorrow's pre-teach."),
]): p["guide"] = g

G4["guide_url"] = "https://drive.google.com/file/d/13XCDNSQ2-8hbDvCvnoXB3C3zMIYL6c5z/view"
G4["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud once. Point to the key word: round, minutes.",
    tier2="Read the boxes aloud. Have a number line, a place value chart and a clock ready.",
    watch="Students who stop at box 1. Response: “Do box 2 next. Then try box 3.”")
for p, g in zip(G4["prereq"], [
    _gd(intro="In this problem we skip count in 5s from 0.",
        support=dict(concrete=["Make towers of 5 cubes.", "Put down 1 tower at a time. Count in 5s: 5, 10.", "Put down 2 more towers: 15, 20."],
            visual=["Draw a number line from 0 to 25.", "Draw jumps of 5 from 0.", "Write 15 and 20 where the jumps land."],
            say="“Each tower is 5 more. 10 and 5 more is 15.”", ideas="Show 5 fingers for each count.",
            tools=[{"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": [0, 5, 10], "jumps": [[x, x + 5, "+5"] for x in range(0, 20, 5)]}]),
        steps=["Read 0, 5, 10.", "Add 5 each time.", "Write 15, 20."],
        tools=[{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": [0, 5, 10]}, {"k": "multchart", "col": 5}],
        point="Each jump adds the same amount, 5, so the numbers grow in equal steps: 5, 10, 15 are 1, 2, 3 groups of 5.", say="“0, 5, 10… keep going.”",
        ell="Choral count in 5s with a clap on each step. Frame: “After 10 comes ___.”",
        tier2="Count on fingers or along a number line.",
        watch="Uneven steps. Response: “Each jump is 5. Jump 5 from 10.”"),
    _gd(intro="In this problem we find 5 × 6. It is 6 groups of 5.",
        support=dict(concrete=["Make 6 groups of 5 counters.", "Count the groups in 5s: 5, 10, 15, 20, 25, 30.", "Say: 6 groups of 5 is 30."],
            visual=["Draw an array: 6 rows of 5 dots.", "Count down the rows in 5s.", "Write 5 × 6 = 30."],
            say="“5 × 6 means 6 groups of 5. Count the groups in 5s.”",
            tools=[{"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}]),
        steps=["Read 5 × 6 as 6 groups of 5.", "Skip count in 5s six times.", "Write 30."],
        tools=[{"k": "multchart", "col": 5, "hit": [6, 5]}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}],
        point="5 × 6 is 6 groups of 5, so counting in 5s six times lands on 30.", say="“Count in 5s. What is 5 × 6?”",
        ell="Read “×” as “times” and “groups of”. Frame: “5 times 6 is ___.”",
        tier2="Provide a times table square.",
        watch="Adding (11). Response: “Times means groups of. 6 groups of 5: count in 5s six times.”",
        stuck="Gate: if a student cannot say one times table reliably, run the instructional assistant pre-teach (counting stick, shade the 5s on a hundred square) before the main lesson."),
    _gd(intro="In this problem we check if 30 is in the 5 times table.",
        support=dict(concrete=["Count out 30 cubes.", "Make towers of 5 cubes.", "You make 6 towers. No cubes are left over.", "So 30 is in the 5 times table."],
            visual=["Look at the 5s shaded on a hundred square.", "Find 30. It is shaded.", "Write 5 × 6 = 30."],
            say="“No cubes left over means whole groups of 5.”",
            tools=[{"k": "equalgroups", "groups": 6, "each": 5, "total": 30, "item": "cubes"}, {"k": "hundred", "end": 100, "multiples": 5, "window": [1, 40]}]),
        steps=["Skip count in 5s from 0.", "Stop at 30.", "Prove it: 5 × 6 = 30. Circle Yes."],
        tools=[{"k": "multchart", "col": 5, "hit": [6, 5]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": "all"}],
        point="30 is in the 5 times table because 6 equal groups of 5 make exactly 30 (5 × 6 = 30).", say="“Is 30 in the 5 times table? How do you know?”", ell="Forced choice first: “Yes or no?” then the reason.",
        tier2="Count in 5s on a number line and stop when you reach 30.",
        watch="Saying yes without a fact. Response: “Prove it: 5 × ___ = 30.”"),
]): p["guide"] = g
G4["learn_guide"] = _gd(intro="In this part we learn 3 words: multiple, times table, skip count.", point="A multiple is any number in the times table: the number times a whole number.", ell="Pre-teach three words only: multiple, times table, skip count. Say each, students repeat, point to the arrays.", student="“___ is a multiple of ___ because ___ × ___ = ___.” Rehearse: choral, partner, on your own.", tier2="Model before procedure: counter arrays beside the fact list 3, 6, 9, then a number line of multiples. Keep both visible.", watch="Starting the list at 0 or at 2 × 3. Response: “What is 3 × 1? The number itself is the first multiple.”")
for p, g in zip(G4["ido"], [
    _gd(intro="In this problem we write the first 3 multiples of 3.",
        support=dict(concrete=["Build 1 row of 3 counters: 3.", "Add 1 more row: 2 rows of 3 is 6.", "Add 1 more row: 3 rows of 3 is 9."],
            visual=["Draw 3 dots in a row. Write 3.", "Draw a second row. Write 6.", "Draw a third row. Write 9."],
            say="“Each new row is 1 more group of 3. The first multiple is 3 itself.”",
            tools=[{"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": [0, 3, 6, 9, 12], "jumps": [[x, x + 3, "+3"] for x in range(0, 9, 3)]}]),
        steps=["Build 1 row of 3: 3 × 1 = 3.", "Build 2 rows of 3: 3 × 2 = 6.", "Build 3 rows of 3: 3 × 3 = 9.", "Say: “6 is a multiple of 3 because 3 × 2 = 6.”"],
        tools=[{"k": "counters", "n": 9, "color": "red", "rows": 3}, {"k": "multchart", "col": 3}],
        point="The 1st multiple of 3 is 3 (3 × 1). Then 6, 9.", say="“The first multiple of 3 is 3, because 3 × 1 = 3.”", student="“6 is a multiple of 3 because 3 × 2 = 6.”",
        ell="Pre-teach “first, second, third” with fingers. Students echo the stem for 6 and 9.",
        tier2="Build each row of 3 with counters.", watch="Leaving out the number itself (starting at 6). Start every list at n × 1."),
    _gd(intro="In this problem we find the numbers in the 7 times table.",
        support=dict(concrete=["Make groups of 7 cubes.", "5 groups is 35. 10 groups is 70.", "2 more groups after 70: 77, 84.", "5 cubes is less than 1 group of 7."],
            visual=["Look at the multiples of 7 on a hundred square.", "Find each number. Is it shaded?", "Circle the shaded ones: 35, 70, 84."],
            say="“Can we make whole groups of 7 with none left over?”",
            tools=[{"k": "hundred", "end": 100, "multiples": 7}, {"k": "equalgroups", "groups": 12, "each": 7, "total": 84, "item": "cubes"}]),
        steps=["Read down the 7s column.", "Test each number: 7 × ___ = ?", "Find 35 (7 × 5), 70 (7 × 10) and 84 (7 × 12).", "Circle 35, 70 and 84."],
        tools=[{"k": "multchart", "col": 7}, {"k": "numberline", "from": 0, "to": 84, "step": 7, "labels": "all"}],
        point="Test each number against the times table, with a reason.", say="Think aloud: “Is 35 in the 7 times table? 7 × 5 = 35. Yes.” For 84, count on from 70: 77, 84.", ell="Use the stem for one number aloud, students repeat it.",
        tier2="Give a list of the 7 times table to check mark against; test one number at a time.",
        watch="Thinking 5 is a multiple of 7 because it is in 35: 7 is the first multiple."),
]): p["guide"] = g
for p, g in zip(G4["wedo"], [
    _gd(intro="In this problem we count equal rows of 5.",
        support=dict(concrete=["Make 4 rows of 5 counters.", "Count the rows in 5s: 5, 10, 15, 20."],
            visual=["Draw a number line from 0 to 20.", "Draw jumps of 5 from 0.", "Write where each jump lands: 5, 10, 15, 20."],
            say="“Each row is 1 more group of 5.”",
            tools=[{"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[x, x + 5, "+5"] for x in range(0, 20, 5)]}]),
        steps=["Count the counters in each row: 5.", "Skip count in 5s: 5, 10, 15, 20.", "Say: “These numbers are all multiples of 5.”"],
        tools=[{"k": "counters", "n": 20, "color": "red", "rows": 5}, {"k": "multchart", "col": 5}],
        point="Each new row adds 1 more group of 5, so the totals 5, 10, 15, 20 are the multiples of 5.", say="“How many in each row? Count in 5s together.”", student="“These numbers are all multiples of 5.”",
        ell="Point to “multiple” and say it together. Frame: “These numbers are all multiples of ___.”",
        tier2="Point to each row as the class counts.",
        watch="Writing 1, 2, 3, 4 (counting rows). Response: “How many counters altogether so far?”"),
    _gd(intro="In this problem we find the step, then fill the track.",
        support=dict(concrete=["Make towers of 9 cubes.", "Put down 1 tower at a time: 9, 18, 27, 36, 45.", "Keep going: 54, 63, 72, 81, 90."],
            visual=["Look at the 9s shaded on a hundred square.", "Read them in order: 9, 18, 27 ...", "Check: 45 and 81 are shaded."],
            say="“The step is 9. Every box is 9 more.”",
            tools=[{"k": "hundred", "end": 100, "multiples": 9}, {"k": "numberline", "from": 0, "to": 90, "step": 9, "labels": [0, 9, 45, 81], "jumps": [[x, x + 9, "+9"] for x in range(0, 90, 9)]}]),
        steps=["Find the step: 9 − 0 = 9.", "Add 9 to fill each gap.", "Check: 45 and 81 land in their boxes."],
        tools=[{"k": "multchart", "col": 9}, {"k": "numberline", "from": 0, "to": 90, "step": 9, "labels": [0, 9, 45, 81]}],
        point="Find the step first (+9), then count on in equal jumps.", say="“What is the step?”",
        ell="Pre-teach “step” as “how much it jumps each time”. Frame: “The step is ___.”",
        tier2="Use the multiplication chart: read down the 9s column.",
        watch="Miscounting steps in a track (unequal skip counting). Response: “Check: does 45 land in the right box?”"),
    _gd(intro="In this problem we list the multiples of 2 up to 20.",
        support=dict(concrete=["Make pairs of counters: 2 in each pair.", "Put down 1 pair at a time. Count: 2, 4, 6 ...", "Stop at 10 pairs: 20."],
            visual=["Look at the 2s shaded on a hundred square.", "Read the shaded numbers up to 20."],
            say="“Each pair is 2 more. The first multiple is 2.”",
            tools=[{"k": "equalgroups", "groups": 10, "each": 2, "total": 20}, {"k": "hundred", "end": 100, "multiples": 2, "window": [1, 20]}]),
        steps=["Start at 2: 2 × 1 = 2.", "Skip count in 2s.", "Stop at 20."],
        tools=[{"k": "multchart", "col": 2}, {"k": "hundred", "end": 100, "window": [1, 20]}],
        point="Each multiple is 1 more group of 2, so the list starts at 2 × 1 = 2 and grows by 2.", say="Choral skip count.",
        ell="Choral count in 2s, then partners take turns saying the next one.",
        tier2="Use a hundred square and shade every second number.",
        watch="Starting at 0 or 4: 2 itself is the first multiple."),
    _gd(intro="In this problem we find the multiples of 3.",
        support=dict(concrete=["Count out cubes for a number, like 18.", "Make groups of 3.", "None left over: 18 is a multiple of 3.", "13 cubes: 1 is left over, so 13 is not."],
            visual=["Look at the 3s shaded on a hundred square.", "Find each number.", "Circle the shaded ones: 6, 18, 21."],
            say="“A 3 in the number does not count. Can we make groups of 3 with none left?”",
            tools=[{"k": "hundred", "end": 100, "multiples": 3, "window": [1, 40]}, {"k": "equalgroups", "groups": 4, "each": 3, "total": 13, "remainder": 1, "item": "cubes"}]),
        steps=["Read down the 3s column.", "Test each number: 3 × ___ = ?", "Circle 6, 18 and 21."],
        tools=[{"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 33, "step": 3, "labels": "all"}],
        point="A number is a multiple of 3 only when it makes equal groups of 3 with none left (3 × ___ = it). A digit 3 in the number does not count.", say="Partners: “Is it in the 3 times table? 3 × ___ = ___.”", ell="Partner A asks, partner B answers with the stem, then swap.",
        tier2="Give the 3 times table list to check each number.",
        watch="Circling 13 or 23 because they have a 3 in them. Response: “Is it in the 3 times table? 3 × what?”",
        stuck="Use a smaller table first (2s or 5s), then return to 3s."),
]): p["guide"] = g
for p, g in zip(G4["youdo"], [
    _gd(intro="In this problem we list the multiples of 4 up to 20.",
        support=dict(concrete=["Make 1 row of 4 counters: 4.", "Add 1 row at a time: 8, 12, 16, 20.", "Stop at 5 rows: 20."],
            visual=["Draw a number line from 0 to 20.", "Draw jumps of 4 from 0.", "Write where each jump lands."],
            say="“Each row is 1 more group of 4.”",
            tools=[{"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 4, 8, 12, 16, 20], "jumps": [[x, x + 4, "+4"] for x in range(0, 20, 4)]}]),
        steps=["Start at 4: 4 × 1 = 4.", "Add 4 each time.", "Stop at 20."],
        tools=[{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0]}, {"k": "multchart", "col": 4}, {"k": "counters", "n": 20, "color": "red", "rows": 4}],
        point="★ The multiples of 4 are 1 group of 4, 2 groups of 4 ..., so the list starts at 4 and goes up in 4s.",
        tell="“Start with 4 itself. Stop when you reach 20.”",
        ell="Frame: “The multiples of 4 are ___.”",
        tier2="Build rows of 4 counters, or jump in 4s on a number line.",
        watch="Leaving out 4 (lists 8, 12, 16). Response: “What is 4 × 1?”"),
    _gd(intro="In this problem we skip count in 7s to fill the track.",
        support=dict(concrete=["Make towers of 7 cubes.", "Put down 1 tower at a time: 7, 14, 21, 28 ...", "Stop at 10 towers: 70."],
            visual=["Look at the 7s shaded on a hundred square.", "Read them in order to 70.", "Write the missing ones: 28, 35, 56, 63."],
            say="“The step is 7. What is 21 and 7 more?”",
            tools=[{"k": "hundred", "end": 100, "multiples": 7, "window": [1, 70]}, {"k": "numberline", "from": 0, "to": 70, "step": 7, "labels": [7, 14, 21, 42, 49, 70], "jumps": [[x, x + 7, "+7"] for x in range(0, 70, 7)]}]),
        steps=["Find the step: 14 − 7 = 7.", "Add 7 to fill each gap.", "Check: 42 and 70 land in their boxes."],
        tools=[{"k": "numberline", "from": 0, "to": 70, "step": 7, "labels": [7, 14, 21, 42, 49, 70]}, {"k": "multchart", "col": 7}],
        point="★ Each box is 1 more group of 7, so the step between boxes is always 7.",
        tell="“Check your count with the numbers already in the track.”",
        ell="Choral count in 7s before writing. Frame: “After 21 comes ___.”",
        tier2="Times table square or the times chart tool.",
        watch="Adding 10 instead of 7. Response: “The step is 7. What is 21 + 7?”"),
    _gd(intro="In this problem we skip count in 8s. The track starts before 8.",
        support=dict(concrete=["Make towers of 8 cubes.", "No towers is 0. 1 tower is 8.", "Put down 1 tower at a time: 16, 24, 32 ... 80."],
            visual=["Draw a number line from 0 to 80.", "Draw jumps of 8 from 0.", "Write where each jump lands."],
            say="“0 groups of 8 is 0. So the box before 8 is 0.”",
            tools=[{"k": "equalgroups", "groups": 10, "each": 8, "total": 80, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": [8, 16, 40], "jumps": [[x, x + 8, "+8"] for x in range(0, 80, 8)]}]),
        steps=["Find the step: 16 − 8 = 8.", "Fill the first box: 8 − 8 = 0.", "Add 8 to fill each gap.", "Check: 40 lands in its box."],
        tools=[{"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": [8, 16, 40]}, {"k": "multchart", "col": 8}],
        point="★ Each box is 1 more group of 8; the box before 8 is 0 groups of 8, so it is 0.",
        tell="“Look out: the first box comes before 8.”",
        ell="Frame: “The step is 8. Before 8 comes ___.”",
        tier2="Use the number line tool to jump in 8s.",
        watch="Unequal jumps. Response: “Check that 40 lands in its box.”"),
    _gd(intro="In this problem we find the multiples of 5.",
        support=dict(concrete=["Make groups of 5 cubes. 2 groups make a ten.", "Try 53: 10 groups of 5 is 50. 3 are left over.", "So 53 is not a multiple of 5."],
            visual=["Look at the 5s shaded on a hundred square.", "They are in 2 columns: ones digit 5 or 0.", "Circle 25, 40, 70, 85."],
            say="“2 fives make a ten, so the 5s land on 5 or 0 in the ones.”",
            tools=[{"k": "hundred", "end": 100, "multiples": 5}, {"k": "equalgroups", "groups": 10, "each": 5, "total": 53, "remainder": 3, "item": "cubes"}]),
        steps=["Look at the ones digit of each number.", "5 or 0: it is a multiple of 5.", "Circle 25, 40, 70 and 85."],
        tools=[{"k": "hundred", "end": 100, "multiples": 5}, {"k": "multchart", "col": 5}],
        point="★★ Counting in 5s always lands on a ones digit of 5 or 0, because 2 groups of 5 make a ten.",
        tell="“Look at the ones digit. It must be 5 or 0.”",
        ell="Frame: “___ is a multiple of 5 because it ends in ___.”",
        tier2="Count in 5s on a number line and circle the numbers you land on.",
        watch="Circling 53 because it has a 5. Response: “Look at the ones digit. Is it 5 or 0?” (20 and 110 have no 5 but are multiples.)"),
    _gd(intro="In this problem we check if 47 is a multiple of 4.",
        support=dict(concrete=["Count out 47 counters.", "Make groups of 4.", "You make 11 groups. 3 are left over.", "Left over means 47 is not a multiple of 4."],
            visual=["Draw a number line from 36 to 48.", "Jump in 4s: 40, 44, 48.", "47 is not on a jump."],
            say="“Groups of 4 are always pairs of 2, so they make even numbers.”",
            tools=[{"k": "equalgroups", "groups": 11, "each": 4, "total": 47, "remainder": 3}, {"k": "numberline", "from": 36, "to": 48, "step": 1, "labels": [36, 40, 44, 47, 48], "marks": [47], "jumps": [[x, x + 4, "+4"] for x in range(36, 48, 4)]}]),
        steps=["Skip count in 4s: 40, 44, 48.", "47 is not in the 4 times table.", "Multiples of 4 are even. 47 is odd.", "Circle No. Write the reason."],
        tools=[{"k": "numberline", "from": 40, "to": 48, "step": 1, "labels": "all", "marks": [40, 44, 48], "jumps": [[40, 44, "+4"], [44, 48, "+4"]]}, {"k": "multchart", "col": 4}],
        point="★★ Multiples of 4 are groups of 4, and 4 is 2 groups of 2, so every multiple of 4 is even. 47 is odd.", student="“47 is not a multiple of 4 because multiples of 4 are even and 47 is odd.”",
        tell="“Think: are the multiples of 4 odd or even?”",
        ell="Pre-teach “even” and “odd”. Give the stem above to copy.",
        tier2="Count in 4s past 40 on a number line: 44, 48. Is 47 there?",
        watch="Answering yes or no with no reason. Response: “Finish the sentence: I know because…”"),
    _gd(intro="In this problem we find the number that is not a multiple of 8.",
        support=dict(concrete=["Make towers of 8 cubes.", "16 is 2 towers. 56 is 7 towers.", "6 cubes cannot make even 1 tower."],
            visual=["Draw a number line from 0 to 56.", "Draw jumps of 8 from 0.", "6 is before the first jump. Circle 6."],
            say="“A multiple of 8 is whole groups of 8.”",
            tools=[{"k": "equalgroups", "groups": 7, "each": 8, "total": 56, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 56, "step": 8, "labels": "all", "marks": [6], "jumps": [[x, x + 8, "+8"] for x in range(0, 56, 8)]}]),
        steps=["Read down the 8s column.", "Test each number: 8 × ___ = ?", "6 has no fact. Circle 6."],
        tools=[{"k": "multchart", "col": 8}, {"k": "numberline", "from": 0, "to": 64, "step": 8, "labels": "all"}],
        point="★★ A multiple of 8 is made of whole groups of 8. 6 is less than 1 group of 8, so it is not a multiple of 8.",
        tell="“Look out: you circle the one that is not a multiple.”",
        ell="Pre-teach “not”. Frame: “___ is not a multiple of 8.”",
        tier2="Give the 8 times table list to check mark against.",
        watch="Choosing 56 because it is big. Response: “Check: 8 × 7 = 56. So 56 is a multiple.”"),
    _gd(intro="In this problem we find the multiples of 15 between 100 and 160.",
        support=dict(concrete=["Build 15 with 1 ten rod and 5 cubes.", "10 groups of 15 is 150 (10 tens and 10 fives).", "Take away 1 group at a time: 135, 120, 105.", "1 more group is 165: more than 160. Stop."],
            visual=["Draw a number line from 90 to 165.", "Mark 100 and 160.", "Jump in 15s from 90: 105, 120, 135, 150.", "Write the jumps between the marks."],
            say="“Each jump is 15. Which jumps land between 100 and 160?”",
            tools=[{"k": "numberline", "from": 90, "to": 165, "step": 15, "labels": "all", "marks": [100, 160], "jumps": [[x, x + 15, "+15"] for x in range(90, 165, 15)]}, {"k": "bundles", "tens": 10, "ones": 5}]),
        steps=["Start from a fact: 15 × 10 = 150.", "Count back in 15s: 135, 120, 105.", "90 is less than 100. Stop.", "Write 105, 120, 135, 150."],
        tools=[{"k": "numberline", "from": 90, "to": 165, "step": 15, "labels": [90, 150], "marks": [100, 160]}],
        point="★★★ The multiples of 15 go up in equal steps of 15, so from a fact we know (15 × 10 = 150) we can step back 15 at a time.",
        tell="“Start from a fact you know. Then jump 15 each time.”",
        ell="Pre-teach “between” with two hands apart: 100 here, 160 here. Frame: “The multiples of 15 between 100 and 160 are ___.”",
        tier2="Card with 15, 30, 45, 60, 75, 90; count on in 15s from 90 on a number line.",
        watch="Writing 100 or 160, or missing 105. Response: “Is 100 in the 15 times table? Check each jump is 15.”",
        reveals="Whether students can step on from a known multiple. Skip if overloaded."),
    _gd(intro="In this problem we check if Reem and Jassim can think of the same number.",
        support=dict(concrete=["Put a red counter on 15, 30, 45, 60, 75, 90 (multiples of 3 and 5).", "Put a yellow counter on 10, 20, 30 ... 90 (multiples of 2 and 10).", "Find a square with both colors: 30."],
            visual=["Write 2 lists: 15, 30, 45, 60 and 10, 20, 30, 40.", "Circle a number in both lists: 30."],
            say="“The number must be on both lists.”",
            tools=[{"k": "hundred", "end": 100, "shade": [15, 30, 45, 60, 75, 90], "label": "Multiples of 3 and 5"}, {"k": "hundred", "end": 100, "multiples": 10, "label": "Multiples of 10"}]),
        steps=["List the multiples of 10: 10, 20, 30 ...", "Test each one: is it a multiple of 3 and 5?", "30 works for Reem and Jassim.", "Circle Yes. Write 30."],
        tools=[{"k": "hundred", "end": 100, "multiples": 10}, {"k": "multchart", "col": 3}, {"k": "multchart", "col": 5}],
        point="★★★ A number can be in two times tables at once: 30 is 15 groups of 2, 10 groups of 3, 6 groups of 5 and 3 groups of 10.",
        tell="“The number must work for Reem and for Jassim.”",
        ell="Read each speech bubble aloud. Frame: “They could both be thinking of ___.”",
        tier2="Give lists of multiples of 3 and 10 to compare.",
        watch="Choosing 15 (not a multiple of 2 or 10). Response: “Check Jassim's clue too.”",
        reveals="Whether students can reason systematically (30, 60, 90…). Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(G4["exit"], [
    _gd(intro="In this problem we write the first 5 multiples of 6.",
        support=dict(concrete=["Make 1 row of 6 counters: 6.", "Add 1 row at a time: 12, 18, 24, 30.", "Stop at 5 rows."],
            visual=["Draw a number line from 0 to 30.", "Draw 5 jumps of 6 from 0.", "Write where each jump lands."],
            say="“Each row is 1 more group of 6.”",
            tools=[{"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "numberline", "from": 0, "to": 30, "step": 6, "labels": "all", "jumps": [[x, x + 6, "+6"] for x in range(0, 30, 6)]}]),
        steps=["Start at 6: 6 × 1 = 6.", "Add 6 each time.", "Write 6, 12, 18, 24, 30."],
        tools=[{"k": "multchart", "col": 6}, {"k": "numberline", "from": 0, "to": 30, "step": 6, "labels": [0]}],
        point="The first 5 multiples of 6 are 1, 2, 3, 4 and 5 groups of 6.",
        ell="Frame on the board: “The first 5 multiples of 6 are ___.”",
        tier2="Allow the number line on page 2.",
        watch="Starting at 0 or 12. Response: “What is 6 × 1?”",
        reveals="Can skip count and list, starting at 6."),
    _gd(intro="In this problem we check if 57 is a multiple of 6.",
        support=dict(concrete=["Count out 57 counters.", "Make groups of 6.", "You make 9 groups. 3 are left over.", "Left over means 57 is not a multiple of 6."],
            visual=["Draw a number line from 48 to 60.", "Jump in 6s: 54, 60.", "57 is not on a jump."],
            say="“Groups of 6 are pairs of 3, so they make even numbers.”",
            tools=[{"k": "equalgroups", "groups": 9, "each": 6, "total": 57, "remainder": 3}, {"k": "numberline", "from": 48, "to": 60, "step": 1, "labels": [48, 54, 57, 60], "marks": [57], "jumps": [[x, x + 6, "+6"] for x in range(48, 60, 6)]}]),
        steps=["Skip count in 6s: 48, 54, 60.", "57 is not in the 6 times table.", "Multiples of 6 are even. 57 is odd.", "Circle No. Write the reason."],
        tools=[{"k": "numberline", "from": 48, "to": 60, "step": 1, "labels": "all", "marks": [48, 54, 60], "jumps": [[48, 54, "+6"], [54, 60, "+6"]]}, {"k": "multchart", "col": 6}],
        point="Multiples of 6 are even. 57 is odd, so it is not a multiple of 6.",
        ell="Frame: “57 is not a multiple of 6 because multiples of 6 are ___ and 57 is ___.”",
        tier2="Count in 6s on the number line on page 2: 54, 60. Is 57 there?",
        watch="Yes or no with no reason. Response: “Finish the sentence: I know because…”",
        reveals="Tests membership with a reason."),
]): p["guide"] = g


# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. calc=True: a bare calculation, written on grid paper.
G4["warm4"] = [
    dict(q=f'Round 372 to the nearest 100.<div class="vis">{svg.round_line(300, 400, 372)}</div><p class="frame">{BOX}</p>', a="400",
         slide="Round 372 to the nearest 100.", strand="Place value", when="last month", calc=False),
    dict(q='<p class="big">506 − 248 =</p>', a="258", slide="506 − 248 = ___", strand="Add and subtract", when="fluency", calc=True),
    dict(q='<p class="big">36 ÷ 4 =</p>', a="9", slide="36 ÷ 4 = ___", strand="Divide", when="last week", calc=True),
    dict(q=f'Find how long from 8:10 to 8:45.<div class="vis">{svg.side_by_side(svg.clock(8, 10, label=True), svg.clock(8, 45, label=True), gap=40)}</div><p class="frame">{BOX} minutes</p>',
         a="35 minutes", slide="How long is it from 8:10 to 8:45? ___ minutes", strand="Time", when="last term", calc=False),
]
G4["student_intro"] = "In this lesson we will find multiples of a number."
G4["warm4_guides"] = [
    _gd(intro="In this box we round 372 to the nearest 100.",
        steps=["Find the hundreds before and after: 300 and 400.", "Find the halfway number: 350.", "372 is more than 350.", "So 372 rounds to 400."],
        tools=[{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [372]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}],
        point="372 is between 300 and 400. It is past the halfway number 350, so it is closer to 400.",
        ell="Pre-teach “nearest” (closest). Frame: “372 is closer to ___.”",
        tier2="Use the number line on the box. Point to 300, 350 and 400 first.",
        watch="Writing 300 because the hundreds digit is 3. Response: “Is 372 closer to 300 or to 400? Look at the line.”",
        support=dict(concrete=["Build 372: 3 hundreds, 7 tens, 2 ones.", "5 tens is half of a hundred.", "7 tens is more than 5 tens, so 372 is closer to 400."],
                     visual=["Draw a line from 300 to 400. Mark 350 in the middle.", "Mark 372. It is past 350.", "Write 400."],
                     say="“Past the halfway number means closer to the next hundred.”",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [372]}])),
    _gd(intro="In this box we find 506 − 248.",
        steps=["Write 506 above 248. Line up the places.", "Ones: 6 − 8. Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "16 − 8 = 8, 9 − 4 = 5, 4 − 2 = 2.", "Write 258. Check: 258 + 248 = 506."],
        tools=[{"k": "column", "op": "-", "a": 506, "b": 248}, {"k": "numberline", "from": 248, "to": 506, "open": True, "jumps": [[248, 250, "+2"], [250, 500, "+250"], [500, 506, "+6"]]}],
        point="There are 0 tens in 506, so we exchange 1 hundred for 10 tens first. The value stays 506.",
        ell="Say “exchange” with a gesture: one hundred out, ten tens in. Frame: “506 − 248 = ___.”",
        tier2="Use place value counters or the place value chart tool for the exchange.",
        watch="Writing 342 (taking the smaller digit from the bigger). Response: “The top number is 506. Can we take 8 ones from 6 ones?”",
        support=dict(concrete=["Build 506 with place value counters: 5 hundreds, 6 ones.", "Exchange 1 hundred for 10 tens, then 1 ten for 10 ones.", "Take away 2 hundreds, 4 tens, 8 ones.", "258 are left."],
                     visual=["Draw an open number line. Start at 248.", "Jump +2 to 250, +250 to 500, +6 to 506.", "Add the jumps: 2 + 250 + 6 = 258."],
                     say="“Exchanging does not change the number. 506 is still 506.”",
                     tools=[{"k": "pvchart", "cols": ["H", "T", "O"], "digits": 506}, {"k": "numberline", "from": 248, "to": 506, "open": True, "jumps": [[248, 250, "+2"], [250, 500, "+250"], [500, 506, "+6"]]}])),
    _gd(intro="In this box we find 36 ÷ 4.",
        steps=["Read 36 ÷ 4: how many groups of 4 make 36?", "Count in 4s: 4, 8, 12 ... 36.", "That is 9 groups.", "Write 9. Check: 4 × 9 = 36."],
        tools=[{"k": "multchart", "col": 4, "hit": [9, 4]}, {"k": "equalgroups", "groups": "?", "each": 4, "total": 36, "answer": 9}],
        point="Division and multiplication are inverses: 4 × 9 = 36, so 36 ÷ 4 = 9.",
        ell="Read “÷” as “divided by” and “how many groups of”. Frame: “36 divided by 4 is ___.”",
        tier2="Give a 4 times table list or the times chart.",
        watch="Subtracting (32). Response: “How many groups of 4 make 36?”",
        support=dict(concrete=["Count out 36 counters.", "Make groups of 4.", "Count the groups: 9."],
                     visual=["Draw a number line from 0 to 36.", "Jump in 4s from 0 to 36.", "Count the jumps: 9."],
                     say="“How many 4s are in 36?”",
                     tools=[{"k": "equalgroups", "groups": "?", "each": 4, "total": 36, "answer": 9}, {"k": "numberline", "from": 0, "to": 36, "step": 4, "labels": "all", "jumps": [[x, x + 4, "+4"] for x in range(0, 36, 4)]}])),
    _gd(intro="In this box we find how long it is from 8:10 to 8:45.",
        steps=["Start at 8:10.", "Count on in 5 minutes to 8:45.", "That is 7 jumps of 5.", "Write 35 minutes."],
        tools=[{"k": "clock", "time": "8:10", "to": "8:45"}, {"k": "numberline", "from": 10, "to": 45, "step": 5, "labels": "all", "jumps": [[10, 40, "+30"], [40, 45, "+5"]], "label": "Time line: minutes after 8"}],
        point="Count on from the start time to the end time. The jumps added together are the time it takes.",
        ell="Pre-teach “how long” (the time between). Frame: “It is ___ minutes.”",
        tier2="Use the clocks on the box. Move a finger round in 5s from 2 to 9.",
        watch="Writing 45 (reading the end time). Response: “Start at 8:10. How many minutes to 8:45?”",
        support=dict(concrete=["Set a clock to 8:10.", "Move the minute hand on in 5s to 8:45.", "Count the 5s: 7 fives is 35."],
                     visual=["Draw a time line from 8:10 to 8:45.", "Jump +30 to 8:40, then +5 to 8:45.", "30 + 5 = 35 minutes."],
                     say="“Count on from the start time.”",
                     tools=[{"k": "clock", "time": "8:10", "to": "8:45"}, {"k": "numberline", "from": 10, "to": 45, "step": 5, "labels": "all", "jumps": [[10, 40, "+30"], [40, 45, "+5"]], "label": "Time line: minutes after 8"}])),
]

# ---- best tools (BESTTOOLS.md, Tim 27 Nov): 2-3 ranked tools per problem, pre-loaded; support card concrete/visual tools ----
set_best(G4, {
    "warm": [
        [{"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [372]}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}],
        [{"k": "column", "op": "-", "a": 506, "b": 248}, {"k": "base10", "a": 506, "b": 248, "op": "-"}, {"k": "pvchart", "cols": ["H", "T", "O"], "digits": 506}],
        [{"k": "multchart", "col": 4, "hit": [9, 4]}, {"k": "array", "rows": 9, "cols": 4, "showTotal": True}, {"k": "equalgroups", "groups": "?", "each": 4, "total": 36, "answer": 9}],
        [{"k": "clock", "time": "8:10", "to": "8:45"}, {"k": "timeline", "start": "8:10", "end": "8:45", "ticks": 5}, {"k": "numberline", "from": 10, "to": 45, "step": 5, "labels": "all", "jumps": [[10, 40, "+30"], [40, 45, "+5"]], "label": "Time line: minutes after 8"}],
    ],
    "prereq": [
        [{"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": [0, 5, 10]}, {"k": "multchart", "col": 5}, {"k": "hundred", "end": 100, "shade": [0, 5, 10, 15, 20], "window": [1, 20]}],
        [{"k": "multchart", "col": 5, "hit": [6, 5]}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}, {"k": "countingstick", "step": 5}],
        [{"k": "multchart", "col": 5, "hit": [6, 5]}, {"k": "hundred", "end": 100, "multiples": 5, "window": [1, 40]}, {"k": "array", "rows": 6, "cols": 5, "showTotal": True}],
    ],
    "ido": [
        [{"k": "counters", "n": 9, "color": "red", "rows": 3}, {"k": "multchart", "col": 3}, {"k": "hundred", "end": 100, "shade": [0, 3, 6, 9], "window": [1, 10]}],
        [{"k": "multchart", "col": 7}, {"k": "hundred", "end": 100, "multiples": 7}, {"k": "array", "rows": 12, "cols": 7, "showTotal": True}],
    ],
    "wedo": [
        [{"k": "counters", "n": 20, "color": "red", "rows": 5}, {"k": "multchart", "col": 5}, {"k": "hundred", "end": 100, "shade": [0, 5, 10, 15, 20], "window": [1, 20]}],
        [{"k": "multchart", "col": 9}, {"k": "hundred", "end": 100, "multiples": 9}, {"k": "numberline", "from": 0, "to": 90, "step": 9, "labels": [0, 9, 45, 81]}],
        [{"k": "multchart", "col": 2}, {"k": "hundred", "end": 100, "window": [1, 20]}, {"k": "array", "rows": 10, "cols": 2, "showTotal": True}],
        [{"k": "multchart", "col": 3}, {"k": "hundred", "end": 100, "multiples": 3, "window": [1, 40]}, {"k": "numberline", "from": 0, "to": 33, "step": 3, "labels": "all"}],
    ],
    "youdo": [
        [{"k": "numberline", "from": 0, "to": 20, "step": 4, "labels": [0]}, {"k": "multchart", "col": 4}, {"k": "hundred", "end": 100, "shade": [0, 4, 8, 12, 16, 20], "window": [1, 20]}],
        [{"k": "numberline", "from": 0, "to": 70, "step": 7, "labels": [7, 14, 21, 42, 49, 70]}, {"k": "multchart", "col": 7}, {"k": "hundred", "end": 100, "multiples": 7, "window": [1, 70]}],
        [{"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": [8, 16, 40]}, {"k": "multchart", "col": 8}, {"k": "hundred", "end": 100, "shade": [0, 8, 16, 24, 32, 40, 48, 56, 64, 72, 80], "window": [1, 80]}],
        [{"k": "hundred", "end": 100, "multiples": 5}, {"k": "multchart", "col": 5}, {"k": "countingstick", "step": 5}],
        [{"k": "numberline", "from": 40, "to": 48, "step": 1, "labels": "all", "marks": [40, 44, 48], "jumps": [[40, 44, "+4"], [44, 48, "+4"]]}, {"k": "multchart", "col": 4}, {"k": "hundred", "end": 100, "shade": [40, 44, 48], "window": [1, 50]}],
        [{"k": "multchart", "col": 8}, {"k": "hundred", "end": 100, "shade": [0, 8, 16, 24, 32, 40, 48, 56], "window": [1, 60]}, {"k": "array", "rows": 7, "cols": 8, "showTotal": True}],
        [{"k": "numberline", "from": 90, "to": 165, "step": 15, "labels": [90, 150], "marks": [100, 160]}, {"k": "countingstick", "step": 15, "from": 90}, {"k": "ruletable", "rule": "+ 15", "inputs": [90, 105, 120, 135, 150], "outputs": [105, 120, 135, 150, 165]}],
        [{"k": "hundred", "end": 100, "multiples": 10}, {"k": "multchart", "col": 3}, {"k": "numberline", "from": 0, "to": 90, "step": 1, "labels": [0, 15, 30, 45, 60, 75, 90], "jumps": [[15, 30, "+15"], [30, 45, "+15"], [45, 60, "+15"], [60, 75, "+15"], [75, 90, "+15"]]}],
    ],
    "exit": [
        [{"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "shade": [0, 6, 12, 18, 24, 30], "window": [1, 30]}, {"k": "array", "rows": 5, "cols": 6, "showTotal": True}],
        [{"k": "numberline", "from": 48, "to": 60, "step": 1, "labels": "all", "marks": [48, 54, 60], "jumps": [[48, 54, "+6"], [54, 60, "+6"]]}, {"k": "multchart", "col": 6}, {"k": "hundred", "end": 100, "shade": [48, 54, 60], "window": [1, 60]}],
    ],
})
set_support_tools(G4, {
    "warm": [
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 372}, {"k": "numberline", "from": 300, "to": 400, "step": 10, "labels": [300, 350, 400], "marks": [372]}),
        ({"k": "pvchart", "cols": ["H", "T", "O"], "digits": 506}, {"k": "numberline", "from": 248, "to": 506, "open": True, "jumps": [[248, 250, "+2"], [250, 500, "+250"], [500, 506, "+6"]]}),
        ([{"k": "sharemat", "total": 36, "groups": 4, "mode": "share", "answer": 9}, {"k": "equalgroups", "groups": "?", "each": 4, "total": 36, "answer": 9}], {"k": "numberline", "from": 0, "to": 36, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"], [20, 24, "+4"], [24, 28, "+4"], [28, 32, "+4"], [32, 36, "+4"]]}),
        ({"k": "clock", "time": "8:10", "to": "8:45"}, [{"k": "timeline", "start": "8:10", "end": "8:45", "ticks": 5}, {"k": "clock", "time": "8:10", "to": "8:45"}]),
    ],
    "prereq": [
        ({"k": "equalgroups", "groups": 4, "each": 5, "total": 20, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 25, "step": 5, "labels": [0, 5, 10], "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}),
        ([{"k": "sharemat", "total": 30, "groups": 6, "mode": "share", "answer": 5}, {"k": "equalgroups", "groups": 6, "each": 5, "total": "?", "answer": 30}], {"k": "array", "rows": 6, "cols": 5, "showTotal": True}),
        ({"k": "equalgroups", "groups": 6, "each": 5, "total": 30, "item": "cubes"}, {"k": "hundred", "end": 100, "multiples": 5, "window": [1, 40]}),
    ],
    "ido": [
        ({"k": "array", "rows": 3, "cols": 3, "showTotal": True}, {"k": "array", "rows": 3, "cols": 3, "showTotal": True}),
        ({"k": "equalgroups", "groups": 12, "each": 7, "total": 84, "item": "cubes"}, {"k": "hundred", "end": 100, "multiples": 7}),
    ],
    "wedo": [
        ({"k": "array", "rows": 4, "cols": 5, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 5, "labels": "all", "jumps": [[0, 5, "+5"], [5, 10, "+5"], [10, 15, "+5"], [15, 20, "+5"]]}),
        ({"k": "hundred", "end": 100, "multiples": 9}, {"k": "hundred", "end": 100, "multiples": 9}),
        ({"k": "equalgroups", "groups": 10, "each": 2, "total": 20}, {"k": "hundred", "end": 100, "multiples": 2, "window": [1, 20]}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 13, "remainder": 1, "item": "cubes"}, {"k": "hundred", "end": 100, "multiples": 3, "window": [1, 40]}),
    ],
    "youdo": [
        ({"k": "array", "rows": 5, "cols": 4, "showTotal": True}, {"k": "numberline", "from": 0, "to": 20, "step": 1, "labels": [0, 4, 8, 12, 16, 20], "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"], [12, 16, "+4"], [16, 20, "+4"]]}),
        ({"k": "hundred", "end": 100, "multiples": 7, "window": [1, 70]}, {"k": "hundred", "end": 100, "multiples": 7, "window": [1, 70]}),
        ({"k": "equalgroups", "groups": 10, "each": 8, "total": 80, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 80, "step": 8, "labels": [8, 16, 40], "jumps": [[0, 8, "+8"], [8, 16, "+8"], [16, 24, "+8"], [24, 32, "+8"], [32, 40, "+8"], [40, 48, "+8"], [48, 56, "+8"], [56, 64, "+8"], [64, 72, "+8"], [72, 80, "+8"]]}),
        ({"k": "equalgroups", "groups": 10, "each": 5, "total": 53, "remainder": 3, "item": "cubes"}, {"k": "hundred", "end": 100, "multiples": 5}),
        ([{"k": "sharemat", "total": 47, "groups": 11, "mode": "share", "answer": 4}, {"k": "equalgroups", "groups": 11, "each": 4, "total": 47, "remainder": 3}], {"k": "numberline", "from": 36, "to": 48, "step": 1, "labels": [36, 40, 44, 47, 48], "marks": [47], "jumps": [[36, 40, "+4"], [40, 44, "+4"], [44, 48, "+4"]]}),
        ({"k": "equalgroups", "groups": 7, "each": 8, "total": 56, "item": "cubes"}, {"k": "numberline", "from": 0, "to": 56, "step": 8, "labels": "all", "marks": [6], "jumps": [[0, 8, "+8"], [8, 16, "+8"], [16, 24, "+8"], [24, 32, "+8"], [32, 40, "+8"], [40, 48, "+8"], [48, 56, "+8"]]}),
        ({"k": "numberline", "from": 90, "to": 165, "step": 15, "labels": "all", "marks": [100, 160], "jumps": [[90, 105, "+15"], [105, 120, "+15"], [120, 135, "+15"], [135, 150, "+15"], [150, 165, "+15"]]}, {"k": "numberline", "from": 90, "to": 165, "step": 15, "labels": "all", "marks": [100, 160], "jumps": [[90, 105, "+15"], [105, 120, "+15"], [120, 135, "+15"], [135, 150, "+15"], [150, 165, "+15"]]}),
        ({"k": "hundred", "end": 100, "shade": [15, 30, 45, 60, 75, 90], "label": "Multiples of 3 and 5"}, {"k": "hundred", "end": 100, "multiples": 10, "label": "Multiples of 10"}),
    ],
    "exit": [
        ({"k": "array", "rows": 5, "cols": 6, "showTotal": True}, {"k": "numberline", "from": 0, "to": 30, "step": 6, "labels": "all", "jumps": [[0, 6, "+6"], [6, 12, "+6"], [12, 18, "+6"], [18, 24, "+6"], [24, 30, "+6"]]}),
        ([{"k": "sharemat", "total": 57, "groups": 9, "mode": "share", "answer": 6}, {"k": "equalgroups", "groups": 9, "each": 6, "total": 57, "remainder": 3}], {"k": "numberline", "from": 48, "to": 60, "step": 1, "labels": [48, 54, 57, 60], "marks": [57], "jumps": [[48, 54, "+6"], [54, 60, "+6"]]}),
    ],
})
# ---- end best tools ----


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


# The US words (24 Dec, us_words.py) changed the titles of these lessons, not their folders. A lesson's folder is made from its
# title (render_site.slug), so every step after that looked for a folder that is not there and left the lesson out: its answer
# key and its challenge problems stayed old (26 Dec). A title may change; the folder (the live address) stays.
FOLDERS = {
    'k-break-apart-into-tens-and-ones': 'k-partition-into-tens-and-ones',
    'k-count-backward-within-10': 'k-count-backwards-within-10',
    'k-describe-position-forward-and-backward': 'k-describe-position-forwards-and-backwards',
    'k-unitizing': 'k-unitising',
    'g1-break-apart-numbers-to-100': 'g1-partition-numbers-to-100',
    'g1-break-apart-numbers-to-100-in-different-ways': 'g1-flexibly-partition-numbers-to-100',
    'g2-break-apart-numbers-to-100': 'g2-partition-numbers-to-100',
    'g2-break-apart-numbers-to-1000': 'g2-partition-numbers-to-1000',
    'g2-break-apart-numbers-to-1000-in-different-ways': 'g2-flexible-partitioning-of-numbers-to-1000',
    'g2-break-apart-the-whole': 'g2-partition-the-whole',
    'g2-divide-a-2-digit-number-by-a-1-digit-number-breaking-apart-in-different-ways': 'g2-divide-a-2-digit-number-by-a-1-digit-number-flexible-partitioning',
    'g3-break-apart-a-mixed-number': 'g3-partition-a-mixed-number',
    'g3-break-apart-decimals': 'g3-partition-decimals',
    'g3-break-apart-decimals-in-different-ways': 'g3-flexibly-partition-decimals',
    'g3-break-apart-numbers-to-1000': 'g3-partition-numbers-to-1000',
    'g3-break-apart-numbers-to-10000': 'g3-partition-numbers-to-10000',
    'g3-break-apart-numbers-to-10000-in-different-ways': 'g3-flexible-partitioning-of-numbers-to-10000',
    'g3-calculate-with-money-riyals-and-dirhams': 'g3-calculate-with-money-us-dollars-cents',
    'g3-convert-between-riyals-and-dirhams': 'g3-convert-between-pounds-and-pence',
    'g3-estimate-with-money-riyals-and-dirhams': 'g3-estimate-with-money-us-dollars-cents',
    'g3-riyals-tens-ones-and-dirhams': 'g3-pounds-tens-ones-and-pence-us-dollars-cents',
    'g3-solve-problems-with-money-riyals-and-dirhams': 'g3-solve-problems-with-money-us-dollars-cents',
    'g4-break-apart-numbers-to-1000000': 'g4-partition-numbers-to-1000000',
    'g4-calculate-with-schedules': 'g4-calculate-with-timetables',
    'g4-convert-between-metric-and-customary-units': 'g4-convert-between-metric-and-imperial-units',
    'g4-read-and-interpret-schedules': 'g4-read-and-interpret-timetables',
    'g5-area-of-a-right-triangle': 'g5-area-of-a-right-angled-triangle',
    'g5-customary-measures': 'g5-imperial-measures',
    'g5-vertical-angles': 'g5-vertically-opposite-angles',
}


def _pin_folders():
    from render_site import slug
    for L in LESSONS:
        L['slug'] = FOLDERS.get(slug(L), slug(L))


_pin_folders()
# a new Extra Practice problem for every We Do problem that Extra Practice used to repeat (extra_new.py, Tim, 23 Dec)
import extra_new as _XN; _XN.add_items(LESSONS, globals())
# practice that matches the exit ticket: new numbers for repeated exits, You Do problems on the exit skill (exit_match.py, Tim, 24 Dec)
import exit_match as _EM; _EM.change(LESSONS, globals())
# the I Do shows what the Exit ticket asks (ido_exit.py), then We Do 1 is a Talk first question (talk_first.py) (Tim, 25 Dec)
import ido_exit as _IE, talk_first as _TF; _IE.change(LESSONS, globals())
# the Exit asks the whole goal and the I Do shows all of it: second pass (goal_match.py, Tim, 26 Dec)
import goal_match as _GM; _GM.change(LESSONS, globals()); _TF.change(LESSONS)
# a challenge problem in every lesson, one in You Do and one in Extra Practice (lesson_challenge/build.py, Tim, 25 Dec)
def _lesson_challenge():
    import importlib.util, os
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lesson_challenge', 'build.py')
    m = importlib.util.spec_from_file_location('lesson_challenge_build', f); mod = importlib.util.module_from_spec(m); m.loader.exec_module(mod); mod.change(LESSONS)
_lesson_challenge()


# ---------- arrowheads (check_arrows.py): every head drawn as a small triangle sits with its tip on the end of its line
# and points along the line there (Tim, Nov 2026: "make sure the arrows are fully on the front of the numberlines").
# A head that is turned, set off the line or floating is redrawn the same size in the right place.
# Then nothing in a picture is cut off at its edge (unclip.py): a picture whose content reaches past its view box gets a
# view box that holds it (same width and height on the page, drawn a little smaller).
# Mixed numbers keep a clear space between the whole number and its fraction (mixed_gap.py).
def _fix_pictures():
    if __import__('os').environ.get('NO_PICFIX'):          # to compare with the pictures as the helpers draw them
        return
    try:
        import check_arrows as _ca, unclip as _uc, mixed_gap as _mg
        for _L in LESSONS:
            _ca.fix_strings(_L); _uc.fix_strings(_L); _mg.fix_strings(_L)
        for _k in list(FRESH):
            if isinstance(FRESH[_k], str) and '<svg' in FRESH[_k]:
                FRESH[_k] = _uc.fit_svg(_ca.fix_svg(FRESH[_k]))
    except Exception as _e:                      # never stop a build over this
        import sys as _s; print(f'  picture fix skipped: {type(_e).__name__}: {_e}', file=_s.stderr)
_fix_pictures()


# ---------- word problems G1 and G3 (L3, Tim 11 Dec): the same rewrite as G2 ----------
# Read, Circle, Draw, Write, Solve on every one-step story the routine can write (defs/_wordprob.auto; lessons that
# set it by hand keep theirs), and the house words "groups of" (not "lots of") and "jump" (not "hop") in every text.
# The multiply and divide by 10 and 100 lessons keep "hops": that is the name of their digit pictures (DESIGN_RULES 4).
def _wordprob_g1_g3():
    import re as _re
    try:
        import defs._wordprob as _WP
    except Exception as _e:
        import sys as _s; print(f'  word problems skipped: {type(_e).__name__}: {_e}', file=_s.stderr); return
    for _L in LESSONS:
        g = {'Grade 1': 'g1', 'Grade 3': 'g3'}.get(_L.get('grade'))
        if not g:
            continue
        _WP.auto(_L, g)
        keep = g == 'g3' and _re.search(r'(?i)\b(multiply|divide)\b.*\bby 10', _L.get('title', ''))
        _WP.house(_L, hops=not keep)
_wordprob_g1_g3()


# ---------- spaced warm-ups (spaced.py, SPACED.md): rows from last week, last month, last term and a fluency fact.
# The hand-made warm-up stays in L['warm_hand']. SPACED=1 turns it on (off by default until the samples are checked).
SPACED = __import__('os').environ.get('SPACED', '0') == '1'   # OFF until checked: run with SPACED=1
if SPACED:
    try:
        import spaced as _spaced
        _spaced.apply(LESSONS)
    except Exception as _e:                      # a problem here must never stop a build: keep the hand-made warm-ups
        import sys as _s; print(f'  spaced warm-ups skipped: {type(_e).__name__}: {_e}', file=_s.stderr)
