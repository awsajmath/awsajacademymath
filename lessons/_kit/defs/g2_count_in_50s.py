"""G2 · Count in 50s.
Sources: WRM Y3 Autumn Block 1 Step 14 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false, answers,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: big number tracks with +50 and -50
jumps, boxes and packs of 50, 50 dh coins (Qatari money in place of the WRM coins), a 5s track lined up
over a 50s track, and number lines marked in 50s. Key idea: 2 fifties make 100, so every second number is a whole hundred."""
import svg
from lessons import BOX, SBOX, choices, yes_no, _gd, COIN_FILL, coins_svg
from defs._g2_numberline import nl, hops

F = 'font-family="Andika, sans-serif"'
INK, GREEN, RED, BLUE = "#222", "#2e8b3a", "#d12f2f", "#2f6fd6"
HUND = "#e6f4ea"      # whole hundreds: light green cell


def fmt(v):
    return f"{v:,}" if isinstance(v, int) else str(v)


def _w(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def t50(vals, cell=64, h=56, fs=25, arcs=None, hund=False, write=None):
    """A big number track. vals: numbers, or None for an empty box to write in.
    arcs: "+50" or "−50" draws a jump arrow between every pair of boxes. hund: whole hundreds on light green."""
    top = 44 if arcs else 4
    body = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        fill = HUND if (hund and isinstance(v, int) and v % 100 == 0) else "white"
        body += f'<rect x="{x}" y="{top}" width="{cell}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
        if v is not None:
            t = fmt(v)
            f = min(fs, cell * 0.92 / (0.56 * len(t)))
            body += f'<text x="{x + cell / 2}" y="{top + h / 2 + f * 0.36:.1f}" {F} font-size="{f:.1f}" text-anchor="middle">{t}</text>'
    if arcs:
        col = GREEN if arcs.startswith("+") else RED
        for i in range(len(vals) - 1):
            x1, x2 = 4 + i * cell + cell / 2 + 4, 4 + (i + 1) * cell + cell / 2 - 4
            mx = (x1 + x2) / 2
            body += f'<path d="M{x1:.1f},{top - 3} Q{mx:.1f},{top - 40} {x2:.1f},{top - 3}" fill="none" stroke="{col}" stroke-width="2.6"/>'
            body += f'<polygon points="{x2:.1f},{top - 2} {x2 - 9:.1f},{top - 11} {x2 - 1:.1f},{top - 14}" fill="{col}"/>'
            body += f'<text x="{mx:.1f}" y="{top - 24}" {F} font-weight="700" font-size="15" fill="{col}" text-anchor="middle">{arcs}</text>'
    out = svg._svg(8 + len(vals) * cell, top + h + 4, body)
    wr = (None in vals) if write is None else write
    return _w(out) if wr else out


def boxes50(n, write=True, s=58, gap=12, label="50", bh=1.9, wh=70):
    """n closed boxes, each marked 50 (50 pencils). write=True puts an empty box under each one for the running count."""
    body = ""
    bhh = s * bh
    for i in range(n):
        x = 4 + i * (s + gap)
        body += (f'<rect x="{x}" y="10" width="{s}" height="{bhh:.0f}" rx="6" fill="#ffe8b3" stroke="{INK}" stroke-width="2.2"/>'
                 f'<rect x="{x - 3}" y="4" width="{s + 6}" height="14" rx="4" fill="#f5c76a" stroke="{INK}" stroke-width="2"/>'
                 f'<text x="{x + s / 2}" y="{14 + bhh / 2 + 9:.0f}" {F} font-weight="700" font-size="25" text-anchor="middle">{label}</text>')
        if write:
            body += f'<rect x="{x}" y="{bhh + 22:.0f}" width="{s}" height="{wh}" rx="4" fill="white" stroke="#555" stroke-width="1.8"/>'
    H = bhh + 22 + (wh + 4 if write else 0)
    out = svg._svg(8 + n * s + (n - 1) * gap, round(H), body)
    return _w(out) if write else out


def packs(n, w=62, h=78, gap=22):
    """n packs of cards, each pack marked 50 (a stack of cards seen from the front)."""
    body = ""
    for i in range(n):
        x = 10 + i * (w + gap)
        for k in (2, 1):
            body += f'<rect x="{x + 4 * k}" y="{6 - 2 * k + 6}" width="{w}" height="{h}" rx="6" fill="#cfe3f7" stroke="{INK}" stroke-width="1.6"/>'
        body += (f'<rect x="{x}" y="12" width="{w}" height="{h}" rx="6" fill="#9cc7ee" stroke="{INK}" stroke-width="2.2"/>'
                 f'<circle cx="{x + w / 2}" cy="{12 + h / 2}" r="{w * 0.36:.0f}" fill="white" stroke="{INK}" stroke-width="1.6"/>'
                 f'<text x="{x + w / 2}" y="{12 + h / 2 + 8}" {F} font-weight="700" font-size="22" text-anchor="middle">50</text>')
    return svg._svg(20 + n * w + (n - 1) * gap + 8, h + 20, body)


def coins50(n, per_row=6, r=36, gap=14):
    """n plain 50 dh coins in rows (generic Qatari dirham coins: gray circles with the value only)."""
    body = ""
    for i in range(n):
        cx = 4 + r + (i % per_row) * (2 * r + gap)
        cy = 4 + r + (i // per_row) * (2 * r + gap)
        body += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{COIN_FILL}" stroke="#333" stroke-width="2"/>'
                 f'<text x="{cx}" y="{cy + 6}" {F} font-size="20" font-weight="700" text-anchor="middle">50 dh</text>')
    cols, rows = min(n, per_row), (n + per_row - 1) // per_row
    return svg._svg(8 + cols * 2 * r + (cols - 1) * gap, 8 + rows * 2 * r + (rows - 1) * gap, body)


def link_tracks(n=6, cell=78, h=52, ring=(3, 5)):
    """the 5s track (top) lined up over the 50s track (bottom): each 50s number is ten times the 5s number above it.
    ring: positions (1-based) joined by a blue arrow; their 50s boxes are left empty to write in."""
    lab = 58
    body = ""
    for row, step, fill in ((0, 5, "#fdeebd"), (1, 50, HUND)):
        y = 4 + row * (h + 40)
        body += f'<text x="{lab / 2}" y="{y + h / 2 + 8}" {F} font-weight="700" font-size="22" text-anchor="middle">{step}s</text>'
        for i in range(n):
            x = lab + i * cell
            empty = row == 1 and (i + 1) in ring
            body += f'<rect x="{x}" y="{y}" width="{cell}" height="{h}" fill="{"white" if empty else fill}" stroke="{INK}" stroke-width="2"/>'
            if not empty:
                body += f'<text x="{x + cell / 2}" y="{y + h / 2 + 9}" {F} font-size="25" text-anchor="middle">{step * (i + 1)}</text>'
    for p in ring:
        x = lab + (p - 1) * cell + cell / 2
        y1, y2 = 4 + h, 4 + h + 40
        body += (f'<line x1="{x}" y1="{y1 + 4}" x2="{x}" y2="{y2 - 9}" stroke="{BLUE}" stroke-width="3"/>'
                 f'<polygon points="{x - 7},{y2 - 11} {x + 7},{y2 - 11} {x},{y2 - 1}" fill="{BLUE}"/>')
    return _w(svg._svg(lab + n * cell + 4, 8 + 2 * h + 40, body))


def vis(pic):
    return f'<div class="vis">{pic}</div>'


def frame(t):
    return f'<p class="frame">{t}</p>'


SP = "&nbsp;" * 6
ARROWS = dict(W=680, fs=28, abw=86)

# ---------- Spaced warm-up: 4 boxes, easy to hard, never today's skill ----------
WARM4 = [
    dict(q='<p class="big">6 + 9 =</p>', a="15", slide="6 + 9 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Circle the time.{vis(svg.clock(4, 30, r=70))}{choices(["4 o’clock", "half past 4"])}', a="half past 4",
         slide="Circle the time: 4 o’clock or half past 4?", strand="Time", when="last term", calc=False),
    dict(q=f'Write the number.{vis(svg.base10_hto(3, 0, 7, s=8))}{frame(BOX)}', a="307",
         slide="3 hundreds, 0 tens, 7 ones. Write the number.", strand="Place value", when="last month", calc=False),
    dict(q=f'Complete.{f'<p class="big">10 more than 295</p>' + frame(f"is {BOX}")}', a="305",
         slide="10 more than 295 is ___", strand="10 more, 100 more", when="last week", calc=False),
]

L = dict(
    id="G2_Count_in_50s", warm_h=30, check_h=46,
    tools=["numberline", "coins", "multchart", "pvchart"],
    grade="Grade 2",
    title="Count in 50s",
    ican="I can count forwards and backwards in 50s.",
    ccss="2.NBT.A.2",
    wrm="WRM Year 3 · Autumn Block 1 · Step 14",
    warm_domains=["Add", "Time", "Place value", "More and less"],
    warm=[dict(low={k: it[k] for k in ("q", "a", "slide")}, high={k: it[k] for k in ("q", "a", "slide")}) for it in WARM4],
    prereq=[
        dict(q=f'<div>Count in 5s.</div><div>What comes after <b>20</b>?</div><p class="big">{SBOX}</p>', a="25", slide="Count in 5s. What comes after 20?"),
        dict(q='<p class="big">50 + 50 =</p>', a="100", slide="50 + 50 = ___", calc=True),
        dict(q=f'<div>Count in 100s.</div><div>What comes after <b>400</b>?</div><p class="big">{SBOX}</p>', a="500", slide="Count in 100s. What comes after 400?"),
    ],
    intro=dict(
        vocab=[("count in 50s", "add 50 each time"), ("multiple of 50", "a number we say in the 50s count"),
               ("50 more / 50 less", "the next number / the one before")],
        svg=nl(0, 500, 10, labels="all", major=2, jumps=hops(0, [50] * 10), W=720),
        rule="2 fifties make 100. So every second number is a whole hundred.",
        stem="50 more than ___ is ___. 50 less than ___ is ___.",
    ),
    ido=[
        dict(prompt="Each box has 50 pencils. Count in 50s. How many pencils?", wide=True, svg=boxes50(7),
             work=frame(f'There are {BOX} pencils.'), a="50, 100, 150, 200, 250, 300, 350. There are 350 pencils.",
             notes="DO: Touch each box and count in 50s. Write each number under its box. SAY: '2 boxes make 100. 4 boxes make 200.' "
                   "ASK: 'What comes after 100?' (150, not 200)."),
        dict(prompt="Count in 5s. Then count in 50s. What do you see?", wide=True, svg=link_tracks(),
             work=frame(f'Under 15 is {BOX}.{SP}Under 25 is {BOX}.'), a="Under 15 is 150. Under 25 is 250.",
             notes="DO: Read the 5s row, then the 50s row. Point down each column: '5 and 50. 10 and 100.' SAY: 'Each 50s number is "
                   "ten times the 5s number above it.' ASK: 'What is under 15?' (150)."),
    ],
    wedo=[
        dict(prompt="Count in 50s. Fill in the track.", wide=True, svg=t50([0, 50, None, 150, None, None, 300, None], arcs="+50"),
             work="", a="100, 200, 250, 350",
             notes="Count together, finger on each box. ASK: 'What comes after 150? How do you know?' (2 more fifties make 200)."),
        dict(prompt="How much money?", svg=coins50(6, per_row=6), work=frame(f'{BOX} dirhams'), a="300 dirhams",
             notes="Count the coins in 50s together: 50, 100, 150, 200, 250, 300. ASK: 'How many 50 dh coins make 100 dirhams?' (2)."),
        dict(prompt="Count back in 50s. Fill in the track.", wide=True, svg=t50([900, 850, None, 750, None, None, 600], arcs="−50"),
             work="", a="800, 700, 650",
             notes="Partners: A points, B says the number. ASK: 'What is 50 less than 750?' (700). Watch for 850, 800, 850."),
        dict(prompt="Write the numbers the arrows point to.", wide=True,
             svg=nl(200, 700, 10, labels=[200, 250, 700], arrows=[(400, None), (550, None)], **ARROWS),
             work="", a="400 · 550",
             notes="ASK: 'How much is each step on the line?' (50: 200, then 250). Count in 50s from 200 to each arrow, touching every mark."),
    ],
    youdo=[
        dict(stars=1, prompt="Each pack has 50 cards. How many cards?", svg=packs(4), work=frame(f'{BOX} cards'), a="200 cards"),
        dict(stars=1, prompt="Count in 50s. Fill in the track.", wide=True, svg=t50([200, 250, 300, None, None, None, None, 550]),
             work="", a="350, 400, 450, 500"),
        dict(stars=1, prompt="Complete.", wide=True,
             work=f'<p class="big">50 more than 150</p>' + frame(f'is {BOX}') + f'<p class="big">50 more than 350</p>' + frame(f'is {BOX}') + f'<p class="big">50 less than 600</p>' + frame(f'is {BOX}'),
             a="200 · 400 · 550"),
        dict(stars=2, prompt="Count back in 50s. Fill in the track.", wide=True, svg=t50([None, 600, 550, None, 450, None, None, 300]),
             work="", a="650, 500, 400, 350"),
        dict(stars=2, prompt="We count in 50s from 0. Circle the numbers we say.", work=choices([505, 750, 75, 350, 240, 800, 950]),
             a="750, 350, 800, 950"),
        dict(stars=2, prompt="Write the numbers the arrows point to.", wide=True,
             svg=nl(500, 1000, 10, labels=[500, 550, 1000], arrows=[(700, None), (850, None)], **ARROWS),
             work="", a="700 · 850"),
        dict(stars=3, prompt="How much money?", svg=coins50(11, per_row=6), work=frame(f'{BOX} dirhams'), a="550 dirhams"),
        dict(stars=3, prompt="Tiny counts in 50s: “850, 900, 950, 100.” Is Tiny correct?", svg=t50([850, 900, 950, None], arcs="+50"),
             work=yes_no() + frame(f'After 950 comes {BOX}.'), a="No. After 950 comes 1,000."),
    ],
    exit=[
        dict(wide=True, prompt="Count in 50s. Fill in the track.", work=vis(t50([50, None, 150, 200, None, None, 350, None, 450], cell=70)),
             a="100, 250, 300, 400"),
        dict(wide=True, prompt="Complete.",
             work=f'<p class="big">50 less than 200</p>' + frame(f'is {BOX}') + f'<p class="big">50 more than 950</p>' + frame(f'is {BOX}'), a="150 · 1,000"),
    ],
)

# ---------- Guide D (Y3 Aut B1 Step 14), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Autumn · Block 1 · Step 14 · Count in 50s"
L["guide_url"] = "https://drive.google.com/file/d/1YU6dNNpcq74FpY2moX-JBS7oumwU27yQ/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Counting in 50s adds 50 each time; 2 fifties make 100, so every second number is a whole hundred: “50 more than ___ is ___. 50 less than ___ is ___.”</p>
<div class="dnm"><b>Do not miss:</b> each step is +50 (or −50 back). After 100 comes 150, then 200. After 950 comes 1,000. Link to the 5s: 5, 10, 15 and 50, 100, 150.</div>
<h4>Key model</h4><p>A number track or number line marked in 50s with +50 and −50 jumps. 50 dh coins and boxes of 50.</p>
<h4>Avoid</h4><p>A written × 50 method. Counting past 1,000. Sliding back into 5s (100, 105).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add facts, time, place value, 10 more.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 5s.</li><li>Count in 100s.</li><li>50 + 50 = 100.</li></ul>
<div class="dnm"><b>Gate:</b> if counting in 5s is shaky, stay there first (TA pre-teach: 5s on fingers and a 5s track). Counting in 50s is the 5s pattern ten times bigger.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>count in 50s</b> = add 50 each time</li><li><b>multiple of 50</b> = a number we say in the 50s count</li><li><b>50 more / 50 less</b> = the next number / the one before</li></ul>
<h4>Teacher words</h4><ul><li>“Add another 50. What do we say next?”</li><li>“How many fifties make 100?”</li><li>“50 more than 250 is …? 50 less than 300 is …?”</li></ul>
<h4>Routine</h4><p>Point to the box, jump +50, say it, write it. Choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Count boxes of 50 from 0: 2 boxes make 100.</li><li>Line up the 5s and the 50s: 15 and 150, 25 and 250.</li><li>Then count back together: −50 each jump.</li><li>Cross each hundred slowly: 150, 200, 250.</li></ol>
<h4>Watch for</h4><ul><li><b>50, 100, 200</b> (skips 150): “One more 50 after 100 is 150, then 200.”</li><li><b>50, 100, 105</b> (back to 5s): “We add 50, not 5. Say fifty each jump.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to a box, partner B says “50 more than ___ is ___.” Swap.</p>
<h4>Watch for</h4><ul><li><b>Counting back turns round</b> (250, 200, 250): red −50 arrows, “Keep going down: 200, 150.”</li><li><b>Each mark is 1 or 10:</b> “Read 2 labels. 200, then 250. Each step is 50.”</li></ul>
<h4>If stuck</h4><p>Forced choice: “Is it 150 or 105?” Then drop to the 5s (15) and back to the 50s (150).</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep a track marked in 50s on the board.</p>
<h4>Skip if overloaded</h4><p>Protect: count forwards and backwards in 50s on a track. Leave the ★★★ money and Tiny problems until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>50, 100, 150, 200, 250, 300, 350, 400, 450. Shows: counts forwards in 50s and crosses each hundred.</li><li>150 and 1,000. Shows: counts back, and counts past 950.</li></ul>
<h4>Show call</h4><p>Show 9 boxes of 50 pencils. “How many pencils? How did you count?” (450: 2 boxes make 100, so 8 boxes make 400, and 50 more.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“50 more than ___ is ___.” “50 less than ___ is ___.” “2 fifties make 100.”</p><h4>Support</h4><p>A number line marked in 50s to 1,000 and play 50 dh coins on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have a clock, base ten blocks and a number line to 1,000 on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: count in 50s, multiple of 50, 50 more and 50 less.",
    point="Each jump adds 50. 2 jumps of 50 make 100, so every second number is a whole hundred.",
    say="“How many fifties make 100? So what comes after 100?”",
    ell="Pre-teach 3 words only. Say each word, students repeat, point to the jumps on the line. Read 50s as “fifty, one hundred fifty”.",
    student="“50 more than ___ is ___.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: jump a finger along the line marked in 50s. Keep it on the board all lesson.")

NL50 = lambda a, b, **k: dict({"k": "numberline", "from": a, "to": b, "step": 50, "labels": "all"}, **k)
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count in 5s.",
        steps=["Count in 5s: 5, 10, 15, 20.", "Add 5 to 20.", "Write 25."],
        tools=[{"k": "numberline", "from": 0, "to": 30, "step": 5, "labels": [15, 20], "marks": [{"at": 25, "show": "?"}], "answer": 25}, {"k": "multchart", "col": 5}],
        point="Count in 5s: the pattern we will make ten times bigger.", say="“20 and 5 more is…?”",
        ell="Count with hands: show 5 fingers for each number. Frame: “After 20 comes ___.”",
        tier2="Count 5 fingers at a time with a partner's hands.",
        watch="21 (adding 1). Response: “We count in 5s. 20 and 5 more.”",
        stuck="Gate: if counting in 5s is shaky, run the TA pre-teach (5s on fingers and a track) first."),
    _gd(intro="In this problem we add 50 and 50.",
        steps=["Show 50 dh and 50 dh.", "2 fifties make 100.", "Write 100."],
        tools=[{"k": "coins", "coins": [50, 50], "total": False}, NL50(0, 100, jumps=[[0, 50, "+50"], [50, 100, "+50"]])],
        point="2 fifties make 100: the key fact for counting in 50s.", say="“How many fifties make 100?”",
        ell="Frame: “50 and 50 make ___.” Hold up two 50 dh coins.",
        tier2="Use 5 + 5 = 10 first: “5 tens and 5 tens make 10 tens.”",
        watch="1,000 or 55. Response: “50 is 5 tens. 5 tens and 5 tens make 10 tens: 100.”"),
    _gd(intro="In this problem we count in 100s.",
        steps=["Find 400.", "Add 1 hundred.", "Write 500."],
        tools=[NL50(0, 500, labels=[300, 400], marks=[{"at": 500, "show": "?"}], answer=500), {"k": "pvchart", "digits": 500, "show": "hidden"}],
        point="Count in 100s: the whole hundreds we land on when we count in 50s.", say="“4 hundreds and 1 more hundred is…?”",
        ell="Frame: “After 400 comes ___.” Say “five hundred” together.",
        tier2="Show hundred flats: add one flat each time.",
        watch="401 (adding 1). Response: “We count in hundreds. Add 1 hundred.”"),
]): p["guide"] = g

for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count boxes of 50 pencils.",
        steps=["Touch the first box: 50.", "Touch the next box: 100.", "Keep adding 50: 150, 200, 250, 300, 350.", "Write 350."],
        tools=[NL50(0, 350, jumps=hops(0, [50] * 7)), {"k": "coins", "coins": [50] * 7}],
        point="Count in 50s from 0. 2 boxes make 100, 4 boxes make 200, 6 boxes make 300.",
        say="“2 boxes make 100. So what do 4 boxes make?”", student="“There are 350 pencils.”",
        ell="Point to each box as the class counts. Gesture a jump for each 50. Frame: “There are ___ pencils.”",
        tier2="Pair the boxes: circle 2 boxes at a time and say “100, 200, 300”, then 50 more.",
        watch="50, 100, 200 (skipping 150). Response: “One more box after 100 is 150.”"),
    _gd(intro="In this problem we count in 5s and in 50s. We look for the pattern.",
        steps=["Read the 5s row: 5, 10, 15, 20.", "Read the 50s row: 50, 100.", "Point down: 5 and 50, 10 and 100.", "Write 150 under 15 and 250 under 25."],
        tools=[{"k": "multchart", "col": 5}, NL50(0, 300)],
        point="The 50s pattern is the 5s pattern ten times bigger: 5 and 50, 15 and 150.",
        say="“What is the same about 15 and 150?”", student="“Under 15 is 150.”",
        ell="Point to the column, then say both numbers. Frame: “Under ___ is ___.”",
        tier2="Cover all but one column. Say the 5s number, then the 50s number.",
        watch="Writing 105 under 15 or 155. Response: “Read 15 as 15 fives. 15 fifties is one hundred fifty.”"),
]): p["guide"] = g

for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we count in 50s from 0 to fill the track.",
        steps=["Put your finger on 0.", "Jump +50 for each box.", "Write 100, 200, 250 and 350.", "Check: 300 is in the track."],
        tools=[NL50(0, 350, labels=[0, 50, 150, 300], marks=[{"at": v, "show": "?"} for v in (100, 200, 250, 350)])],
        point="Count on in 50s from 0. The whole hundreds come every second box.",
        say="“What comes after 150? How do you know?”", student="“50 more than 150 is 200.”",
        ell="Count aloud together, pointing to each box. Frame: “50 more than ___ is ___.”",
        tier2="Give the line marked in 50s to jump on with a finger.",
        watch="50, 100, 105 (back to 5s). Response: “We add 50, not 5. Say fifty each jump.”"),
    _gd(intro="In this problem we count 50 dh coins.",
        steps=["Touch each coin.", "Count in 50s: 50, 100, 150, 200, 250, 300.", "Write 300 dirhams."],
        tools=[{"k": "coins", "coins": [50] * 6}, NL50(0, 300, jumps=hops(0, [50] * 6))],
        point="Each coin is 50 dirhams. 2 coins make 100 dirhams.",
        say="“How many coins make 100 dirhams?”", student="“There are 300 dirhams.”",
        ell="Pre-teach “coin” and “dirhams”. Frame: “There are ___ dirhams.”",
        tier2="Put the coins in pairs: each pair is 100. Count 100, 200, 300.",
        watch="Writing 6 (the number of coins). Response: “6 coins. Each coin is 50 dirhams. Count in 50s.”"),
    _gd(intro="In this problem we count back in 50s from 900.",
        steps=["Start at 900, then 850.", "Take away 50: 800.", "750 is next. Then 700, 650.", "Check: 600 is at the end."],
        tools=[NL50(600, 900, labels=[900, 850, 750, 600], marks=[{"at": v, "show": "?"} for v in (800, 700, 650)])],
        point="Count back in 50s across the hundreds: 800, then 750, then 700.",
        say="“What is 50 less than 750?”", student="“50 less than 750 is 700.”",
        ell="Frame: “50 less than ___ is ___.” Gesture back with each jump.",
        tier2="Reveal one box at a time. Forced choice: “Is it 700 or 650?”",
        watch="Counting forward by mistake (850, 900). Response: “The numbers go down. Take away 50.”"),
    _gd(intro="In this problem we read a number line marked in 50s.",
        steps=["Read 200 and 250: each step is 50.", "Count in 50s from 200 to the first arrow.", "Write 400.", "Count on to the next arrow: 550."],
        tools=[NL50(200, 700, labels=[200, 250, 650, 700], marks=[{"at": 400, "show": "?"}, {"at": 550, "show": "?"}])],
        point="Find the size of each step first: 200 to 250 is 50.",
        say="“How much is each step? How do you know?”", student="“Each step is 50. The arrow points to 400.”",
        ell="Pre-teach “arrow” and “point to”. Frame: “The arrow points to ___.”",
        tier2="Write 300, 350 above the marks with a finger before reading the arrow.",
        watch="Counting each mark as 1 (203). Response: “Read 2 labels. 200, then 250. Each step is 50.”"),
]): p["guide"] = g

for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count packs of 50 cards.",
        steps=["Touch each pack.", "Count in 50s: 50, 100, 150, 200.", "Write 200 cards."],
        tools=[NL50(0, 200, jumps=hops(0, [50] * 4)), {"k": "coins", "coins": [50] * 4}],
        point="Count equal packs of 50: 2 packs make 100.",
        tell="“Each pack is 50 cards. Count in 50s, not in 1s.”",
        ell="Students read the frame with a partner: “___ cards.” Point to each pack.",
        tier2="Pair the packs: each pair is 100.",
        watch="Writing 4 (the packs). Response: “4 packs of 50. How many cards?”"),
    _gd(intro="In this problem we count on in 50s from 200.",
        steps=["Read 200, 250, 300.", "Add 50: 350.", "Keep adding 50: 400, 450, 500.", "Check: 50 more than 500 is 550."],
        tools=[NL50(200, 550, labels=[200, 250, 300, 550], marks=[{"at": v, "show": "?"} for v in (350, 400, 450, 500)])],
        point="Count on in 50s from a multiple of 50.",
        tell="“Every box is 50 more. Use 550 at the end to check.”",
        ell="Count aloud with a finger on each box: “300, ___.”",
        tier2="Give a line marked in 50s to copy from.",
        watch="350, 360 (adding 10). Response: “Add 50. 300 and 50 more is 350, then 400.”"),
    _gd(intro="In this problem we find 50 more and 50 less.",
        steps=["Read “50 more than 150”.", "Jump +50 on the line: 200.", "Do the same for 350.", "50 less: jump back 50 from 600: 550."],
        tools=[NL50(100, 650, labels="all")],
        point="50 more is the next number. 50 less is the number before.",
        tell="“More means jump forward. Less means jump back.”",
        ell="Gesture forward for “more”, back for “less”. Frame: “50 more than ___ is ___.”",
        tier2="Put a counter on 150 on the line and jump it.",
        watch="50 less than 600 answered 650. Response: “Less means back. Jump back 50.”"),
    _gd(intro="In this problem we count back in 50s from 650.",
        steps=["Read 600, 550: the numbers go down.", "The first box is 50 more than 600: 650.", "Take away 50 each box: 500, then 450.", "Then 400, 350, and 300 at the end."],
        tools=[NL50(300, 650, labels=[600, 550, 450, 300], marks=[{"at": v, "show": "?"} for v in (650, 500, 400, 350)])],
        point="★★ Count back in 50s, and find the box before 600.",
        tell="“The numbers go down. The first box is 50 more than 600.”",
        ell="Frame: “50 less than ___ is ___.” Count back together.",
        tier2="Do the boxes after 600 first. Do the first box last.",
        watch="First box 550 or 500. Response: “Go back to the start. What comes before 600?”",
        reveals="Whether the student counts in both directions on one track."),
    _gd(intro="In this problem we circle the numbers we say when we count in 50s.",
        steps=["Count in 50s from 0: 0, 50, 100, 150.", "Look at the last 2 digits.", "Multiples of 50 end in 50 or 00.", "Circle 750, 350, 800 and 950."],
        tools=[NL50(0, 1000, labels=[0, 500, 1000])],
        point="★★ Every multiple of 50 ends in 50 or 00.",
        tell="“Look at the end of the number: 50 or 00?”",
        ell="Frame: “We say ___ because it ends in ___.”",
        tier2="Give a line marked in 50s to 1,000. Find each number on it.",
        watch="Circling 505 or 75 (they have a 5). Response: “Does it end in 50 or 00? Find it on the line.”",
        reveals="Whether the student knows the pattern of multiples of 50."),
    _gd(intro="In this problem we read a number line from 500 to 1,000.",
        steps=["Read 500 and 550: each step is 50.", "Count in 50s from 500 to the first arrow: 700.", "Count on to the next arrow: 850."],
        tools=[NL50(500, 1000, labels=[500, 550, 950, 1000], marks=[{"at": 700, "show": "?"}, {"at": 850, "show": "?"}])],
        point="★★ Find the step size, then count in 50s to the arrow.",
        tell="“Read 2 labels first. How much is each step?”",
        ell="Frame: “The arrow points to ___.”",
        tier2="Write the numbers above the marks first, then read the arrows.",
        watch="Writing 504 (each mark is 1). Response: “Each step is 50. 500, 550, 600.”"),
    _gd(intro="In this problem we count 11 coins of 50 dh.",
        steps=["Count in 50s down the rows.", "Or: 2 coins make 100. 10 coins make 500.", "1 more coin is 550.", "Write 550 dirhams."],
        tools=[{"k": "coins", "coins": [50] * 11}, NL50(0, 550, jumps=hops(0, [50] * 11))],
        point="★★★ Use 2 coins make 100 to count faster: 10 coins make 500.",
        tell="“Count in pairs: every 2 coins make 100 dirhams.”",
        ell="Frame: “There are ___ dirhams.” Say “five hundred fifty dirhams”.",
        tier2="Cross out coins in pairs as you count 100, 200, 300.",
        watch="Writing 11 or losing count at the end of a row. Response: “Touch each coin. Cross it out as you count.”",
        reveals="Uses 2 fifties make 100. Skip if overloaded."),
    _gd(intro="In this problem we check Tiny's count past 950.",
        steps=["Read Tiny's count: 850, 900, 950.", "50 more than 950 is a whole thousand.", "Circle No.", "Write 1,000."],
        tools=[NL50(800, 1000, labels=[850, 900, 950], marks=[{"at": 1000, "show": "?"}], jumps=[[850, 900, "+50"], [900, 950, "+50"], [950, 1000, "+50"]])],
        point="★★★ After 950 comes 1,000: 2 fifties after 900 make 1,000.",
        say="“900 and 2 fifties is…?”", tell="“Is 100 more than 950? Check before you choose.”",
        ell="Frame: “Tiny is not correct. After 950 comes ___.”",
        tier2="Use the line to 1,000. Jump from 950.",
        watch="Writing 960 or 1,050. Response: “50 more than 950. 900 and 100 is 1,000.”",
        reveals="Whether the student can count past 950. Skip if overloaded."),
]): p["guide"] = g

for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count in 50s and fill the track.",
        steps=["Read 50, then 150, 200.", "The box after 50 is 100.", "Jump +50 to fill each box.", "Check: the track ends at 450."],
        tools=[NL50(0, 450, labels=[50, 150, 200, 350, 450], marks=[{"at": v, "show": "?"} for v in (100, 250, 300, 400)])],
        point="Count forwards in 50s and cross each hundred.",
        ell="Read the prompt aloud. Point to the first box.",
        tier2="Allow the line marked in 50s.",
        watch="50, 100, 150, 200, 210. Response: “Add 50, not 10.”",
        reveals="Counts forwards in 50s. Students who skip 150 or 250 need the 2 fifties make 100 track again."),
    _gd(intro="In this problem we find 50 less and 50 more.",
        steps=["50 less than 200: jump back 50: 150.", "50 more than 950: jump forward 50.", "Write 1,000."],
        tools=[NL50(0, 1000, labels=[0, 500, 1000])],
        point="Count back and count past 950.",
        ell="Gesture back for “less”, forward for “more”.",
        tier2="Allow the line marked in 50s to 1,000.",
        watch="50 more than 950 is 100 or 960. Response: “900 and 2 fifties is 1,000.”",
        reveals="Counts back in 50s, and counts past 950. Students who write 960 added 10."),
]): p["guide"] = g

L["warm4"] = WARM4
L["student_intro"] = "In this lesson we will count forwards and backwards in 50s. 2 fifties make 100."
