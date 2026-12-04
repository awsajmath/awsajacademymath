"""G1 · Count sides on 2D shapes.
Sources: WRM Y2 Autumn Block 3 Step 2 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn as clean svg for SPED/ELL: big flat shapes with
thick outlines, regular and irregular, in different orientations. Shapes students mark as they count carry data-write."""
import math
import svg
from lessons import BOX, SBOX, lines, yes_no, choices, _gd

_F = 'font-family="Andika, sans-serif"'
ORANGE = "#f77f00"
FILLS = dict(blue="#cfe3f7", green="#cdeac0", yellow="#fff0a8", pink="#f9cfe0", purple="#ddd0f0", orange="#ffd9b0", grey="#e2e2e2")


# ---------- shape geometry ----------
def reg(n, r=1.0, rot=0):
    """regular polygon, first vertex at the top (rot in degrees, clockwise)."""
    return [(r * math.cos(math.radians(-90 + rot + 360 * i / n)), r * math.sin(math.radians(-90 + rot + 360 * i / n))) for i in range(n)]


def turn(pts, deg):
    a = math.radians(deg)
    return [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]


def star(n=6, r1=1.0, r2=0.55):
    return [((r1 if i % 2 == 0 else r2) * math.cos(math.radians(-90 + 180 * i / n)),
             (r1 if i % 2 == 0 else r2) * math.sin(math.radians(-90 + 180 * i / n))) for i in range(2 * n)]


SQUARE = reg(4, rot=45)
TRI = reg(3)
PENT = reg(5)
HEX = reg(6, rot=30)
OCT = reg(8, rot=22.5)
RECT = [(0, 0), (2.4, 0), (2.4, 1.2), (0, 1.2)]
THIN = [(0, 0), (0.5, 0), (0.5, 2.4), (0, 2.4)]
L_SHAPE = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)]
ARROW = [(1, 0), (2, 2.4), (1, 1.7), (0, 2.4)]                       # 4 sides: looks like a triangle
SCALENE = [(0, 2), (1.5, 0.15), (2.6, 0.7)]
TRI_R = [(0, 0), (2, 0.9), (0.5, 2)]                                  # triangle in a new orientation
HOUSE = [(1, 0), (2, 0.9), (2, 2.3), (0, 2.3), (0, 0.9)]              # 5 sides
C_HEX = [(0, 0), (1.5, 0), (0.6, 0.9), (0.6, 1.6), (1.5, 2.3), (0, 2.3)]  # 6 sides
NOTCH8 = [(0, 0), (1, 0), (1, 1), (0.65, 1), (0.65, 1.6), (1, 1.6), (1, 2.6), (0, 2.6)]  # 8 sides
CHEVRON = [(0, 1), (1, 0), (2, 1), (1.6, 1.4), (1, 0.8), (0.4, 1.4)]   # Eva's shape, 6 sides
BOW = [(0, 0), (2.4, 0), (2.0, 0.6), (2.4, 1.2), (0, 1.2), (0.4, 0.6)]  # 6 sides
PLUS = [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)]  # 12 sides
TINY6 = [(0, 0.45), (0.75, 0), (0.8, 0.45), (2.6, 0.45), (2.1, 1.8), (0.5, 1.8)]  # 6 sides, one short side easy to miss
KIM5 = [(0, 0.35), (0.35, 0), (2, 0), (2, 2), (0, 2)]                 # looks like a square, 5 sides
KIM5B = [(0, 0), (2, 0), (2, 1.65), (1.65, 2), (0, 2)]
KIM6 = [(0.35, 0), (2, 0), (2, 1.65), (1.65, 2), (0, 2), (0, 0.35)]  # looks like a square, 6 sides (2 corners cut)
PENT_IRR = [(0.2, 0), (2.2, 0.3), (2.6, 1.6), (1.0, 2.2), (0, 1.3)]  # irregular pentagon


def _fit(pts, size):
    """scale and move points so the shape fits a size x size box (keeps proportions). Returns pts, w, h."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w, h = max(xs) - min(xs), max(ys) - min(ys)
    k = size / max(w, h)
    return [((x - min(xs)) * k, (y - min(ys)) * k) for x, y in pts], w * k, h * k


def _shape_body(pts, ox, oy, fill, marks=(), nums=False, hi=None, sw=4):
    """polygon at offset; marks = side indexes with an orange tick; nums = number each marked side; hi = side to show red."""
    P = [(x + ox, y + oy) for x, y in pts]
    cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
    body = f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in P)}" fill="{fill}" stroke="#222" stroke-width="{sw}" stroke-linejoin="round"/>'
    if hi is not None:
        (x1, y1), (x2, y2) = P[hi], P[(hi + 1) % len(P)]
        body += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#d62828" stroke-width="{sw+4}" stroke-linecap="round"/>'
    for c, i in enumerate(marks, 1):
        (x1, y1), (x2, y2) = P[i], P[(i + 1) % len(P)]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        body += f'<line x1="{mx-nx*14:.1f}" y1="{my-ny*14:.1f}" x2="{mx+nx*14:.1f}" y2="{my+ny*14:.1f}" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>'
        if nums:
            # put the number on the outside of the side
            s = 1 if (mx + nx - cx) ** 2 + (my + ny - cy) ** 2 > (mx - cx) ** 2 + (my - cy) ** 2 else -1
            body += f'<text x="{mx+s*nx*30:.1f}" y="{my+s*ny*30+8:.1f}" {_F} font-size="24" font-weight="700" fill="{ORANGE}" text-anchor="middle">{c}</text>'
    return body


def shape(pts, size=200, fill="blue", marks=(), nums=False, hi=None, write=True):
    """one big shape. marks='all' ticks every side."""
    q, w, h = _fit(pts, size)
    if marks == "all":
        marks = range(len(pts))
    pad = 40 if nums else 18
    s = svg._svg(round(w + 2 * pad), round(h + 2 * pad), _shape_body(q, pad, pad, FILLS.get(fill, fill), marks, nums, hi))
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def shape_row(items, size=120, per=3, labels=True, box=True, gap=34):
    """several shapes in a grid, each with a letter (A, B, …) and an empty box under it to tick or write in.
    items: list of (pts, fill)."""
    cw, lab, bx = size + gap, 30 if labels else 0, 46 if box else 0
    ch = size + lab + bx + 22
    rows = (len(items) + per - 1) // per
    body = ""
    for k, (pts, fill) in enumerate(items):
        c, r = k % per, k // per
        x0, y0 = c * cw + gap / 2, r * ch + 8
        q, w, h = _fit(pts, size)
        body += _shape_body(q, x0 + (size - w) / 2, y0 + lab + (size - h) / 2, FILLS.get(fill, fill), sw=3.5)
        if labels:
            body += f'<text x="{x0+size/2:.1f}" y="{y0+22:.1f}" {_F} font-size="24" font-weight="700" text-anchor="middle">{chr(65+k)}</text>'
        if box:
            body += f'<rect x="{x0+size/2-21:.1f}" y="{y0+lab+size+12:.1f}" width="42" height="42" rx="5" fill="white" stroke="#222" stroke-width="2.2"/>'
    s = svg._svg(round(min(per, len(items)) * cw), round(rows * ch + 8), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def tick_grid(items, size=150, per=6, gap=34, box=True):
    """big shapes for wide tick problems: letter and tick box side by side under each shape.
    box=False: only a big letter under each shape (students circle the shape)."""
    cw, ch = size + gap, size + 64
    rows = (len(items) + per - 1) // per
    body = ""
    for k, (pts, fill) in enumerate(items):
        c, r = k % per, k // per
        x0, y0 = c * cw + gap / 2, r * ch + 6
        q, w, h = _fit(pts, size)
        body += _shape_body(q, x0 + (size - w) / 2, y0 + (size - h) / 2, FILLS.get(fill, fill), sw=4)
        if box:
            body += (f'<text x="{x0+size/2-14:.1f}" y="{y0+size+44:.1f}" {_F} font-size="28" font-weight="700" text-anchor="end">{chr(65+k)}</text>'
                     f'<rect x="{x0+size/2-4:.1f}" y="{y0+size+14:.1f}" width="40" height="40" rx="5" fill="white" stroke="#222" stroke-width="2.4"/>')
        else:
            body += f'<text x="{x0+size/2:.1f}" y="{y0+size+44:.1f}" {_F} font-size="30" font-weight="700" text-anchor="middle">{chr(65+k)}</text>'
    s = svg._svg(round(min(per, len(items)) * cw), round(rows * ch + 6), body)
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def sticks(n=15, w=14, h=120, gap=10):
    body = ""
    for i in range(n):
        x = 8 + i * (w + gap)
        body += f'<rect x="{x}" y="8" width="{w}" height="{h}" rx="{w/2}" fill="#e8c48e" stroke="#9a6b2f" stroke-width="2"/>'
    return svg._svg(16 + n * (w + gap) - gap, h + 16, body)


def two_lines_ab():
    body = (f'<text x="10" y="58" {_F} font-size="26" font-weight="700">A</text>'
            '<path d="M44,50 Q90,0 136,50 T228,50" fill="none" stroke="#222" stroke-width="6" stroke-linecap="round"/>'
            f'<text x="10" y="128" {_F} font-size="26" font-weight="700">B</text>'
            '<line x1="44" y1="120" x2="228" y2="120" stroke="#222" stroke-width="6" stroke-linecap="round"/>')
    return svg._svg(240, 140, body)


def circle_pic():
    return svg._svg(120, 120, f'<circle cx="60" cy="60" r="52" fill="{FILLS["blue"]}" stroke="#222" stroke-width="4"/>')


YN_SIDES = yes_no() + f'<p class="frame">It has {BOX} sides.</p>'
NAME = f'<p class="frame">It has {BOX} sides. It is a <span style="display:inline-block;min-width:24mm;border-bottom:1.5px solid #222"></span></p>'


def sides(name=None):
    """sentence frame: A ___ has ___ sides."""
    nm = name if name else '<span class="gapfill wl" style="display:inline-block;min-width:34mm;border-bottom:1.5px solid #222"></span>'
    return f'<p class="frame">A {nm} has {BOX} sides.</p>'


L = dict(
    id="G1_Count_sides_on_2D_shapes", warm_h=30, check_h=46,
    tools=["dots", "grid", "counters", "timer"],
    grade="Grade 1",
    title="Count sides on 2D shapes",
    ican="I can count the sides of a 2D shape and use them to name the shape.",
    ccss="1.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 2",
    warm_domains=["Number", "Add", "Time", "Length"],
    warm=[
        dict(low=dict(q=f'<p class="big">4 tens 6 ones = {SBOX}</p>', a="46", slide="4 tens 6 ones = ___"),
             high=dict(q=f'What comes next?<p class="big">108, 109, {SBOX}</p>', a="110", slide="What comes next? 108, 109, ___")),
        dict(low=dict(q=f'<p class="big">4 + 3 = {SBOX}</p>', a="7", slide="4 + 3 = ___"),
             high=dict(q=f'<p class="big">23 + 10 = {SBOX}</p>', a="33", slide="23 + 10 = ___")),
        dict(low=dict(q=f'What day comes after <b>Wednesday</b>?{choices(["Thursday", "Tuesday"])}', a="Thursday", slide="What day comes after Wednesday? Thursday or Tuesday?"),
             high=dict(q=f'3 hours after 9 o’clock is<p class="big">{SBOX} o’clock</p>', a="12 o’clock", slide="3 hours after 9 o’clock is ___ o’clock")),
        dict(low=dict(q=f'Which is <b>taller</b>?{choices(["a palm tree", "a chair"])}', a="a palm tree", slide="Which is taller: a palm tree or a chair?"),
             high=dict(q=f'Ribbon 11 cubes, rope 9 cubes, string 13 cubes. Which is the <b>shortest</b>?{choices(["ribbon", "rope", "string"])}', a="the rope (9 cubes)", slide="Ribbon 11 cubes, rope 9 cubes, string 13 cubes. Which is the shortest?")),
    ],
    prereq=[
        dict(q=f'Circle the name of this shape. <div class="vis">{circle_pic()}</div>{choices(["circle", "square", "triangle"])}', a="circle", slide="Circle the name of this shape: circle, square or triangle."),
        dict(q=f'Circle the <b>curved</b> line. <div class="vis">{two_lines_ab()}</div>{choices(["A", "B"])}', a="A", slide="Circle the curved line: A or B."),
        dict(q=f'Count the sticks. <div class="vis">{sticks(9, w=12, h=90, gap=12)}</div><p class="frame">{BOX} sticks</p>', a="9", slide="Count the sticks."),
    ],
    intro=dict(
        vocab=[("side", "a straight line on the edge of a shape"), ("straight", "not curved, not bent"), ("2D shape", "a flat shape")],
        svg=shape(SQUARE, 170, "green", [3, 0, 1, 2], nums=True, write=False),
        rule="Start at a corner. Mark each side as you count. Stop at the start.",
        stem="A ___ has ___ straight sides.",
    ),
    ido=[
        dict(prompt="Trace each side. Count the sides.", svg=shape_row([(SQUARE, "blue"), (PENT, "blue"), (TRI, "blue"), (HEX, "blue")], size=120, per=4, labels=False, gap=30),
             work=sides(), a="square 4 · pentagon 5 · triangle 3 · hexagon 6. A hexagon has 6 sides.",
             notes="DO: Put your finger on one corner of the square. SAY: 'This straight line is one side.' Trace and count 1, 2, 3, 4, back to the start. Write 4 in the box. Do the same for the pentagon (5) and the triangle (3). ASK: 'How did you count the sides? Where did you start?' Then the hexagon: mark and count 6. SAY: 'A shape with 6 sides is a hexagon. A hexagon has 6 sides.' Students repeat the stem."),
        dict(prompt="Mark each side. Count the sides.", svg=shape(CHEVRON, 230, "orange"), work=f'<p class="frame">This shape has {BOX} sides.</p>',
             a="6 sides",
             notes="SAY: 'Eva says: this looks tricky. I will mark each side as I count it.' Draw a small dash on each side as you count: 1 to 6. ASK: 'Why is marking each side helpful?' (You do not count a side twice. You do not miss a side.)"),
    ],
    wedo=[
        dict(prompt="Mark each side. Count the sides.", svg=shape(BOW, 230, "yellow"), work=f'<p class="frame">This shape has {BOX} sides.</p>', a="6 sides",
             notes="ASK: 'Where will you start? Put a dot there.' Partners mark and count together. Check: the two short sides at each end are separate sides, so 6 in all."),
        dict(prompt="Mark each side. Count the sides.", svg=shape(turn(PLUS, 45), 230, "purple"), work=f'<p class="frame">This shape has {BOX} sides.</p>', a="12 sides",
             notes="SAY: 'Lots of sides! Marking really helps here.' Count slowly with the class, one mark per side, back to the start mark. ASK: 'How do you know you have counted all the sides?' (Every side has a mark.)"),
        dict(prompt="Tiny says it is a pentagon. Circle Yes or No.",
             svg=shape(TINY6, 230, "green", marks=[0, 2, 3, 4, 5]),
             work=YN_SIDES, a="No. Tiny missed a side. It has 6 sides.",
             notes="ASK: 'Look at Tiny's marks. Is every side marked?' Point to the short side at the top with no mark. SAY: 'Tiny missed this side. It has 6 sides, not 5.' Cold call: 'Do you agree with Tiny? Why not?'"),
        dict(prompt="Kim says it is a square. Circle Yes or No.",
             svg=shape(KIM5, 190, "grey"),
             work=yes_no() + NAME, a="No. It has 5 sides. It is a pentagon.",
             notes="ASK: 'What do we do before we name a shape?' (count the sides). Mark and count together: 5. SAY: 'It looks like a square, but it has 5 sides. It is a pentagon.' Do not name by look."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Count the sides of each shape.", svg=svg.side_by_side(shape(turn(PENT, 36), 150, "orange"), shape(turn(TRI, 90), 150, "blue"), gap=40).replace('<svg ', '<svg data-write="1" ', 1),
             work=sides("pentagon") + sides("triangle"), a="A pentagon has 5 sides. A triangle has 3 sides."),
        dict(stars=1, prompt="Count the sides. Write the name.", svg=shape(turn(SQUARE, 45), 160, "green"), work=sides(), a="A square has 4 sides."),
        dict(stars=1, prompt="Count the sides. Write the name.", svg=shape(turn(HEX, 30), 170, "pink"), work=sides(), a="A hexagon has 6 sides."),
        dict(stars=2, prompt="Tiny says it is a triangle. Circle Yes or No.",
             svg=shape(ARROW, 180, "pink"),
             work=YN_SIDES, a="No. It has 4 sides. A triangle has 3 sides."),
        dict(stars=2, wide=True, prompt="Circle the shapes with 4 sides.",
             svg=tick_grid([(SCALENE, "pink"), (THIN, "orange"), (ARROW, "purple"), (L_SHAPE, "green"), (TRI_R, "yellow"), (SQUARE, "pink")], box=False),
             a="B, C and F"),
        dict(stars=2, wide=True, prompt="Circle the shapes with 6 sides.",
             svg=tick_grid([(HEX, "orange"), (HOUSE, "purple"), (C_HEX, "pink"), (L_SHAPE, "blue"), (star(6), "green"), (NOTCH8, "yellow")], box=False),
             a="A, C and D"),
        dict(stars=3, prompt="Count the sides. Order the letters: fewest sides first.",
             svg=shape_row([(L_SHAPE, "blue"), (PENT, "green"), (OCT, "grey"), (TRI, "yellow")], size=100, per=4, gap=26),
             work=f'<p class="frame">{SBOX} , {SBOX} , {SBOX} , {SBOX}</p>', a="A 6 · B 5 · C 8 · D 3. Order: D, B, A, C"),
        dict(stars=3, prompt="Draw 3 shapes. Use all 15 sticks.", svg=sticks(15),
             work='<div class="drawbox"></div>' + f'<p class="frame">{SBOX} + {SBOX} + {SBOX} = 15</p>',
             a="e.g. 5 + 5 + 5 (3 pentagons), 3 + 4 + 8, 4 + 5 + 6 or 3 + 6 + 6"),
    ],
    exit=[
        dict(wide=True, prompt="Mark each side. Count the sides. Write the name.", svg=shape(PENT_IRR, 170, "blue"), work=NAME, a="It has 5 sides. It is a pentagon."),
        dict(wide=True, prompt="Kim says it is a square. Circle Yes or No.", svg=shape(KIM6, 170, "grey"),
             work=yes_no() + NAME, a="No. It has 6 sides. It is a hexagon."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 2 · Count sides on 2-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1_VCcCRUxkBypgD1vYi9fMbPjgQ9_xJBC/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>The sides of a 2D shape are the straight lines on its edge. Count them to name the shape: “A ___ has ___ straight sides. I know this shape is a ___ because it has ___ sides.”</p>
<div class="dnm"><b>Do not miss:</b> pick a start, mark each side once as you count, stop at the start. Name the shape by its number of sides, never by how it looks.</div>
<h4>Key model</h4><p>A real shape tile: trace each side with a finger and mark it once while counting.</p>
<h4>Avoid</h4><p>Counting vertices (corners). That is the next step. Keep the words side and corner apart. A curved edge is not a side.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: subtract, count in 5s, compare, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a common 2D shape: circle.</li><li>Straight or curved: A is curved.</li><li>Count reliably to about 12: 9 sticks.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot tell straight from curved, or does not know a 2D shape is flat, stay here. The WR instructional assistant pre-teach is essential: give each child a tile, trace and count each side together.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>side</b> = a straight line on the edge</li><li><b>straight</b> = not curved, not bent</li><li><b>2D shape</b> = a flat shape</li></ul>
<h4>Teacher words</h4><ul><li>“Point to one side. Trace it. Is it straight?”</li><li>“Where will you start? Mark each side as you count.”</li><li>“How many straight sides? So what is it called?”</li><li>“Do not guess from the look. Count to be sure.”</li></ul>
<h4>Routine</h4><p>Feel it, trace it, mark it, count it, name it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show a side: trace one straight edge.</li><li>Pick a start point (a corner).</li><li>Trace round, counting each side once.</li><li>Mark each side as you count (Eva).</li><li>Say the stem: “A ___ has ___ straight sides.”</li><li>Use the count to name the shape, even on wonky shapes.</li></ol>
<h4>Names</h4><p>3 triangle · 4 square or rectangle · 5 pentagon · 6 hexagon · 8 octagon.</p>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A traces and marks, partner B counts aloud and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Misses a side or loses the start (Tiny):</b> “Mark each side. Stop when you reach your first mark.”</li><li><b>Names by look (Kim):</b> “Count the sides. 5 sides means pentagon.”</li></ul>
<h4>If stuck</h4><p>Place a counter on each side as it is counted, then count the counters. Go back to a triangle or square, then return.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep shape tiles and a pencil for marking on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: trace, mark, count, name. Leave the ★★★ sticks problem and the 12-sided shapes until counting on regular shapes is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Mark and count an irregular pentagon: 5 sides. Shows: counts and names with the stem.</li><li>Kim says it is a square but it has 6 sides (a hexagon). Shows: count over look.</li></ul>
<h4>Show call</h4><p>Draw a long, thin shape with 7 sides. “Mo says it has 6 sides. Is Mo right? Prove it by marking each side.” (No: it has 7 sides.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ straight sides.” “I know this shape is a ___ because it has ___ sides.”</p><h4>Support</h4><p>Shape tiles, counters to place on sides, and a pencil to mark each side.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "numbertrack", "from": 5, "to": 30, "hide": [30], "marker": 15}, {"k": "bundles", "tens": 4, "ones": 0}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Read each box aloud. Frames: “14 − 6 = ___.” “___ is greater than ___.”",
    tier2="Read every box aloud. Allow cubes and a number track. Help: count back from 14 on the track; count in 5s on fingers; build 35 and 53 with rods and cubes and compare the tens first.",
    watch="Box 3: circling 35 because 5 is a big digit. Response: “Look at the tens first. 5 tens is more than 3 tens.”")
_SH = lambda *names, show=("sides",): {"k": "shapes2d", "shapes": list(names), "show": list(show)}
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we name a flat shape.",
        steps=["Look at the shape.", "Read the 3 names.", "Circle the name."],
        tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        point="Name common 2D shapes.", say="“What is this shape called?”",
        ell="Forced choice: point to each word as you read it. Frame: “It is a ___.”",
        tier2="Hold up real circle, square and triangle tiles; students pick the match.",
        watch="Saying “ball” or “round”. Response: “A flat round shape is a circle. Say “circle”.”",
        stuck="Sort and name triangle, square and circle tiles first."),
    _gd(intro="In this problem we find the curved line.",
        steps=["Run a finger along line A.", "Run a finger along line B.", "Circle the line that bends."],
        tools=[_SH("circle", "square")],
        point="Tell straight from curved: a side is always straight.", say="“Is this line straight or curved? Run your finger along it.”",
        ell="Gesture: flat hand slide for “straight”, a wavy hand for “curved”. Frame: “Line ___ is curved.”",
        tier2="Trace a ruler edge (straight) and a plate edge (curved).",
        watch="Choosing B because it is longer. Response: “Run your finger on it. Does it bend?”",
        stuck="Gate: if straight versus curved is not secure, run the instructional assistant pre-teach (trace and count each side of a tile) before the main lesson."),
    _gd(intro="In this problem we count 9 sticks.",
        steps=["Touch the first stick.", "Say one number for each stick.", "Write the last number."],
        tools=[{"k": "counters", "n": 9, "rows": 9}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [9]}],
        point="Count reliably, one number for each object.", say="“Touch and count each one.”",
        ell="Count aloud together, one number per touch. Frame: “There are ___ sticks.”",
        tier2="Move each stick as it is counted.",
        watch="Counting a stick twice or skipping one: the same error as counting sides. Response: “Touch each stick once and say one number.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: side, straight, 2D shape.",
                       steps=["Hold up a flat shape tile: “a 2D shape”.", "Trace one edge: “a straight side”.", "Count the sides of a square together: 4.", "Say the stem together."],
                       tools=[_SH("square", "triangle", "circle")],
                       point="A side is a straight line on the edge of a 2D shape. We count the sides to name the shape, because the number of sides tells us the shape, not how it looks.",
                       ell="Pre-teach 3 words only: side, straight, 2D shape. Say each word, students repeat, trace a side on a tile. Arabic: ضلع (dil') for side.",
                       student="“A ___ has ___ straight sides.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: every student holds a real tile and finger-traces each side before any writing. Feel it, trace it, mark it, count it, name it.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the sides of 4 shapes.",
        steps=["Put a finger on a corner.", "Trace each straight side and count.", "Stop at the start. Write the number.", "Say: “A hexagon has 6 sides.”"],
        tools=[_SH("square", "pentagon", "triangle", "hexagon")],
        point="Count the sides one at a time: square 4, pentagon 5, triangle 3, hexagon 6. The number of sides names the shape.", say="“Point to one side. Trace it. Is it straight? Now count each side. How many straight sides? So what is it called?”", student="“A hexagon has 6 sides.”",
        ell="Point and trace before explaining; students echo each count.", tier2="Hold a real tile of each shape while counting.", watch="Counting corners instead of sides. Response: “Trace the line, not the point.” Losing the start: “Put a dot at the start corner.”"),
    _gd(intro="In this problem we mark each side of a tricky shape.",
        steps=["Put a dot at one corner.", "Draw a small mark on each side as you count.", "Stop at the dot.", "Write 6."],
        tools=[_SH({"name": "hexagon", "regular": False}), {"k": "counters", "n": 6, "rows": 6}],
        point="Mark each side as you count it. The mark shows the side is counted, so we never count it twice or miss it.", say="“Mark it so you do not count it twice.”", student="“I mark each side so I only count it once.”",
        ell="Pre-teach “mark”. Students make a small dash in the air as you mark each side.",
        tier2="Give a paper copy of the shape to mark with a colored pencil.",
        watch="Double-counting or skipping on a wonky shape. Response: “Mark each side once. Stop at your first mark.”", stuck="Place a counter on each side, then count the counters."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we mark and count the sides of a bow shape.",
        steps=["Put a dot at one corner.", "Mark each side as you count.", "Check the short sides at each end.", "Write 6."],
        tools=[_SH({"name": "hexagon", "regular": False}), {"k": "counters", "n": 6, "rows": 6}],
        point="Odd shapes still have sides you can count. Each time the line turns, a new side starts.", say="“Where will you start? Mark each side.”",
        ell="Partner A marks, partner B counts aloud.",
        tier2="Put a dot at the start corner, then place a counter on each side.",
        watch="Counting each notched end as one side (it is 2). Response: “Trace it. Does the line turn? Then it is a new side.”"),
    _gd(intro="In this problem we count a shape with many sides.",
        steps=["Put a dot at one corner.", "Mark each side as you count.", "Stop at the dot.", "Write 12."],
        tools=[{"k": "counters", "n": 12, "rows": 6}, {"k": "numbertrack", "from": 1, "to": 12, "hide": [12]}],
        point="With many sides, marking stops you missing one.", say="“How do you know you have counted all the sides?”", student="“Every side has a mark.”",
        ell="Count aloud slowly together, one number per mark. Frame: “This shape has ___ sides.”",
        tier2="Mark with a colored pencil; count the marks.",
        watch="Losing the start and counting round twice. Response: “Put a dot at the start. Stop when you get back to it.”",
        stuck="Go back to a 6-sided shape first, then return."),
    _gd(intro="In this problem we check Tiny's marks.",
        steps=["Look at Tiny's orange marks.", "Find the side with no mark.", "Count all the sides: 6.", "Circle No."],
        tools=[_SH({"name": "hexagon", "regular": False}, "pentagon")],
        point="Check that every side has a mark. A missed side gives the wrong name.", say="“Look at Tiny's marks. Is every side marked?”", student="“Tiny is wrong. Tiny missed a side. It has 6 sides.”",
        ell="Pre-teach “agree” with a nod and “missed” with a pointing finger. Frame: “I do not agree. Tiny missed ___.”",
        tier2="Trace each side with a finger and say “marked” or “not marked”.",
        watch="Agreeing with Tiny. Response: point to the short top side: “Is this side marked?”", reveals="Whether students check their own counting."),
    _gd(intro="In this problem we check Kim's name for a shape.",
        steps=["Mark and count the sides: 5.", "A square has 4 sides.", "Circle No.", "Write 5 and pentagon."],
        tools=[_SH({"name": "pentagon", "regular": False}, "square")],
        point="Count, do not guess by look. 5 sides makes a pentagon, even when it looks like a square.", say="“Do not guess from the look. Count to be sure.”", student="“I know this shape is a pentagon because it has 5 sides.”",
        ell="Forced choice first: “Is it 4 sides or 5 sides?”",
        tier2="Give the names card (3 triangle, 4 square, 5 pentagon, 6 hexagon) to match the count.",
        watch="Naming by look: “It looks like a square.” Response: “Count the sides. 5 sides means pentagon.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the sides of 2 shapes.",
        point="Count the sides of a pentagon and a triangle.",
        steps=["Put a dot on one corner.", "Mark each side as you count.", "Stop at the dot. Write the number."],
        tools=[_SH({"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90})],
        tell="“Start at a corner. Mark each side once.”",
        ell="Frame: “A pentagon has ___ sides. A triangle has ___ sides.”",
        tier2="Trace a tile of the same shape first.",
        watch="Counting the corners and sides together. Response: “Only the straight lines. Trace them.”"),
    _gd(intro="In this problem we count the sides and write the name.",
        point="A square has 4 sides. Turned, it is still a square.",
        steps=["Mark and count the sides.", "Use the number to find the name.", "Write the name and the number."],
        tools=[_SH({"name": "square", "rotate": 45})],
        tell="“Write two things: the name and the number.”",
        ell="Word bank on the board: triangle, square, pentagon, hexagon. Frame: “A ___ has ___ sides.”",
        tier2="Give a square tile to trace and a names card to match.",
        watch="Calling it a diamond because it is turned. Response: “Count the sides. Turn the tile. It is still a square.”"),
    _gd(intro="In this problem we count the sides and write the name.",
        point="Name and count: a hexagon has 6 sides.",
        steps=["Put a dot at the start.", "Mark and count each side.", "6 sides is a hexagon. Write it."],
        tools=[_SH("hexagon")],
        tell="“Look out: 6 sides has a special name.”",
        ell="Word bank on the board: triangle, square, pentagon, hexagon, octagon.",
        tier2="Place a counter on each side, then count the counters.",
        watch="Calling it a pentagon. Response: “Count again with marks. 6 sides is a hexagon.”"),
    _gd(intro="In this problem we check if Tiny is right.",
        point="★★ An arrow shape is not a triangle: it has 4 sides.", student="“Tiny is wrong. It has 4 sides. A triangle has 3 sides.”",
        steps=["Mark and count the sides.", "A triangle has 3 sides.", "Compare. Circle Yes or No.", "Write the number of sides."],
        tools=[_SH("kite", "triangle")],
        tell="“It looks a bit like a triangle. Count to be sure.”",
        ell="Frame: “Tiny is wrong. It has ___ sides. A triangle has 3 sides.”",
        tier2="Forced choice: “3 sides or 4 sides?” after marking.",
        watch="Agreeing because of the pointy look. Response: “Count the sides. How many does a triangle have?”",
        reveals="Count over look."),
    _gd(intro="In this problem we find every shape with 4 sides.",
        point="★★ Sort by number of sides, whatever the shape looks like.",
        steps=["Mark and count the sides of each shape.", "Write the number inside it.", "Circle every shape with 4."],
        tools=[_SH("triangle", "rectangle", "kite", "square", {"name": "triangle", "regular": False})],
        tell="“Look out: some shapes with 4 sides do not look like squares.”",
        ell="Frame: “Shape ___ has 4 sides.”",
        tier2="Do 2 shapes at a time; cover the rest with a card.",
        watch="Missing the thin rectangle (B) or the arrow (C): both have 4 sides. Response: “Count every shape. Do not pick by look.”",
        reveals="Counts every shape instead of picking by look."),
    _gd(intro="In this problem we find every shape with 6 sides.",
        point="★★ Wonky shapes with 6 sides count too: they are all hexagons.",
        steps=["Mark and count the sides of each shape.", "Write the number inside it.", "Circle every shape with 6."],
        tools=[_SH("hexagon", {"name": "hexagon", "regular": False}, "pentagon", "octagon")],
        tell="“A hexagon can look wonky. Count the sides.”",
        ell="Frame: “Shape ___ has 6 sides, so it is a hexagon.”",
        tier2="Mark the sides of each shape first, then circle.",
        watch="Circling only the regular hexagon. Response: “Count the L shape. How many sides?”"),
    _gd(intro="In this problem we count the sides and put the shapes in order.",
        point="★★★ Use the side count to compare and order.",
        steps=["Count the sides of each shape.", "Write each number in its box.", "Find the fewest.", "Order the letters from fewest to most."],
        tools=[_SH("hexagon", "pentagon", "octagon", "triangle"), {"k": "numbertrack", "from": 1, "to": 10}],
        tell="“Order by the number of sides, not by size.”",
        ell="Pre-teach “fewest” and “order”. Frame: “___ has the fewest sides.”",
        tier2="Write each count on a sticky note and move the notes into order.",
        watch="Ordering by size, not by number of sides. Response: “Look at your numbers. Which is smallest?”",
        reveals="Uses the count to compare. Skip if overloaded."),
    _gd(intro="In this problem we use 15 sticks to make 3 shapes.",
        point="★★★ One stick is one side. Each shape needs at least 3 sticks, and all 15 must be used.",
        steps=["Each stick is one side.", "Choose 3 shapes.", "Draw them.", "Add their sides: they must make 15."],
        tools=[{"k": "counters", "n": 15, "rows": 5}, _SH("triangle", "square", "pentagon", "hexagon")],
        tell="“One stick is one side. Use all 15 sticks.”",
        ell="Frame: “I made a ___ with ___ sticks.”",
        tier2="Give real craft sticks to build before drawing.",
        watch="Making a shape with 2 sticks or not using all 15. Response: “Can 2 sticks make a shape? Count your sticks.”",
        reveals="Links number of sides to number of sticks. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we mark, count and name a shape on our own.",
        steps=["Mark each side.", "Count the sides.", "Write the number and the name."],
        tools=[_SH({"name": "pentagon", "regular": False})],
        point="Mark and count an irregular pentagon.",
        ell="Word bank and frame: “It has ___ sides. It is a ___.”",
        tier2="Allow a counter on each side; read the frame aloud.",
        watch="Naming it by look or missing a side. Note it; do not correct during the exit ticket.",
        reveals="Counts and names with the stem: a pentagon has 5 sides."),
    _gd(intro="In this problem we check Kim's name for a shape.",
        steps=["Mark and count the sides: 6.", "A square has 4 sides.", "Circle No. Write 6 and hexagon."],
        tools=[_SH({"name": "hexagon", "regular": False}, "square")],
        point="Kim names by look; the shape has 6 sides.",
        ell="Frame: “Kim is wrong. It has ___ sides. It is a ___.”",
        tier2="Read the question aloud; allow counters on the sides.",
        watch="Saying yes because it looks square. Note it for tomorrow.",
        reveals="Count over look. Students who say yes need the trace and mark routine again tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
from defs._k_w09 import trk as _trk
L["warm4"] = [
    dict(q='<p class="big">14 − 6 =</p>', a="8", slide="14 − 6 = ___", strand="Subtract", when="fluency", calc=True),
    dict(q=f'Count in 5s.<div class="vis">{_trk([15, 20, 25, None], cell=62, h=58, fs=27)}</div>', a="30",
         slide="Count in 5s: 15, 20, 25, ___", strand="Count", when="last month", calc=False),
    dict(q=f'Circle the <b>greater</b> number.<div class="vis">{svg.side_by_side(svg.base10(3, 5, s=17), svg.base10(5, 3, s=17), gap=50)}</div>{choices([35, 53])}',
         a="53", slide="Circle the greater number: 35 or 53.", strand="Compare", when="last term", calc=False),
    dict(q='<p class="big">40 + 30 =</p>', a="70", slide="40 + 30 = ___", strand="Add tens", when="last week", calc=True),
]
L["student_intro"] = "In this lesson we will count the sides of 2D shapes. We will use the number of sides to name the shape."

# ---- 26 Nov: visual / concrete support card on every problem, warm-up guides, tools pre-loaded (def-only) ----
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, sups):
    """notes here are html strings (they already carry their tools): add the support card at the end."""
    for sec, lst in sups.items():
        assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = p["guide"] + _gd(support=s)


def SD(n, name, tool, what="shape"):
    """support card: count n sides of this shape with straws and marks."""
    return S([f"Make the {what} with straws, one straw for each side.", "Put a counter on each straw as you count.", f"Count the counters: {n}."],
             ["Draw the shape. Put a dot at the start corner.", "Mark and number each side.", f"Stop at the dot: {n}."],
             f"“Each straight side is 1. {n} sides{', so it is a ' + name if name else ''}.”", [tool, {"k": "counters", "n": n, "rows": n}])


IRR = lambda nm: _SH({"name": nm, "regular": False})
add_support(L, {
    "prereq": [
        S(["Hold a circle, a square and a triangle tile.", "Run a finger round the edge.", "The circle has no straight sides."], ["Draw the 3 shapes.", "Match each to its name card."],
          "“A flat round shape is a circle.”", [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}]),
        S(["Run a finger along a ruler: straight.", "Run a finger round a plate: curved.", "Do the same on lines A and B."], ["Draw a straight line and a curved line.", "Label them."],
          "“A curved line bends. A side is always straight.”", [_SH("circle", "square")]),
        S(["Line up 9 craft sticks.", "Move each stick as you count it.", "The last number is 9."], ["Draw 9 sticks.", "Cross each one out as you count."], "“One number for each stick: 9.”",
          [{"k": "counters", "n": 9, "rows": 9}]),
    ],
    "ido": [
        S(["Make a square, a pentagon, a triangle and a hexagon with straws.", "Count the straws in each.", "6 straws make a hexagon."], ["Draw each shape.", "Number the sides."],
          "“Square 4, pentagon 5, triangle 3, hexagon 6.”", [_SH("square", "pentagon", "triangle", "hexagon"), {"k": "counters", "n": 6, "rows": 6}]),
        SD(6, None, IRR("hexagon"), "tricky shape"),
    ],
    "wedo": [
        SD(6, None, IRR("hexagon"), "bow shape"),
        S(["Make the plus shape from 5 squares of paper.", "Put a counter on each outside edge.", "Count the counters: 12."], ["Draw the shape on grid paper.", "Number each side round the edge."],
          "“Every side has a mark. 12 sides.”", [{"k": "counters", "n": 12, "rows": 6}, {"k": "grid", "cols": 6, "rows": 6}]),
        S(["Make Tiny's shape with 6 straws.", "Put a counter on each straw Tiny marked: 5.", "1 straw has no counter."], ["Draw the shape.", "Color the side Tiny missed."],
          "“6 sides, not 5. It is not a pentagon.”", [IRR("hexagon"), {"k": "counters", "n": 6, "rows": 6}]),
        S(["Make a square with 4 straws.", "Make Kim's shape with 5 straws.", "Compare: 4 and 5."], ["Draw both shapes.", "Number the sides of each."],
          "“5 sides makes a pentagon, even when it looks like a square.”", [IRR("pentagon"), _SH("square")]),
    ],
    "youdo": [
        S(["Make a pentagon with 5 straws and a triangle with 3.", "Count the straws in each."], ["Draw both shapes.", "Number the sides."], "“A pentagon has 5 sides. A triangle has 3.”",
          [_SH({"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90})]),
        SD(4, "square", _SH({"name": "square", "rotate": 45})),
        SD(6, "hexagon", _SH("hexagon")),
        S(["Make the arrow shape with 4 straws.", "Make a triangle with 3 straws.", "Compare the straws: 4 and 3."], ["Draw both.", "Number the sides."], "“4 sides is not a triangle.”",
          [_SH("kite", "triangle"), {"k": "counters", "n": 4, "rows": 4}]),
        S(["Give each shape a counter on every side.", "Put shapes with 4 counters in a hoop."], ["Write the number of sides inside each shape.", "Circle each 4."],
          "“B, C and F have 4 sides.”", [_SH("triangle", "rectangle", "kite", "square")]),
        S(["Give each shape a counter on every side.", "Put shapes with 6 counters in a hoop."], ["Write the number of sides inside each shape.", "Circle each 6."],
          "“A, C and D have 6 sides. All are hexagons.”", [_SH("hexagon", {"name": "hexagon", "regular": False}, "pentagon", "octagon")]),
        S(["Make each shape with straws.", "Make a cube tower for each: 1 cube for 1 side.", "Line up the towers: shortest first."], ["Write the number in each shape.", "Order the numbers: 3, 5, 6, 8."],
          "“D has the fewest sides. C has the most.”", [{"k": "numbertrack", "from": 1, "to": 10}, {"k": "counters", "n": 22, "rows": 8}]),
        S(["Use 15 craft sticks.", "Make a shape, then another, then a third.", "Check: no sticks left."], ["Draw the 3 shapes.", "Write the sides of each: they add to 15."],
          "“1 stick is 1 side. 5 + 5 + 5 = 15.”", [{"k": "counters", "n": 15, "rows": 5}, {"k": "partwhole", "whole": 15, "parts": [5, 5, 5]}]),
    ],
    "exit": [
        SD(5, "pentagon", IRR("pentagon")),
        S(["Make a square with 4 straws.", "Make Kim's shape with 6 straws.", "Compare: 4 and 6."], ["Draw Kim's shape.", "Number the sides: 6."], "“6 sides: a hexagon, not a square.”",
          [IRR("hexagon"), _SH("square")]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we take 6 from 14.", steps=["Start at 14.", "Take away 4 to get to 10.", "Take away 2 more: 8."],
        point="We split 6 into 4 and 2 so we stop at 10 on the way: 14 − 4 = 10, 10 − 2 = 8.", ell="Frame: “14 − 6 = 8.”", tier2="Give 2 ten frames.",
        watch="Writing 12. Response: “Take away 6, not 2.”", tools=[{"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}],
        support=S(["Show 14 in 2 ten frames: 10 and 4.", "Take away the 4, then 2 more.", "Count what is left: 8."], ["Draw 14 dots.", "Cross out 6."], "“14 take away 4 is 10. 10 take away 2 is 8.”",
                  [{"k": "tenframe", "count": 10, "count2": 4}])),
    _gd(intro="In this box we count in 5s.", steps=["Read 15, 20, 25.", "Add 5: 30."],
        point="Counting in 5s adds 5 each time; 25 and 5 more is 30.", ell="Hold up a hand for each 5.", tier2="Use a number track.",
        watch="Writing 26. Response: “Add 5, not 1.”", tools=[{"k": "numberline", "from": 0, "to": 30, "step": 5, "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}],
        support=S(["Put out 6 hands of 5 cubes.", "Count in 5s to 30."], ["Draw jumps of 5 from 15 to 30."], "“25 and 5 more is 30.”", [{"k": "hundred", "multiples": 5, "window": [1, 30]}])),
    _gd(intro="In this box we compare 35 and 53.", steps=["Count the tens: 3 and 5.", "5 tens is more.", "Circle 53."],
        point="Tens are worth more than ones, so the number with more tens is greater.", ell="Frame: “53 is greater than 35.”", tier2="Build both with rods and cubes.",
        watch="Circling 35. Response: “Look at the tens first.”", tools=[{"k": "compare", "a": 35, "b": 53}],
        support=S(["Build 35 and 53 with rods and cubes.", "Line up the rods: 3 and 5.", "53 has more tens."], ["Draw both as sticks and dots."], "“5 tens is more than 3 tens.”",
                  [{"k": "bundles", "tens": 5, "ones": 3}, {"k": "compare", "a": 35, "b": 53}])),
    _gd(intro="In this box we add tens: 40 + 30.", steps=["Show 4 tens.", "Add 3 tens.", "7 tens is 70."],
        point="4 tens and 3 tens make 7 tens, like 4 + 3 = 7, so 40 + 30 = 70.", ell="Frame: “4 tens and 3 tens make 7 tens.”", tier2="Give 7 ten rods.",
        watch="Writing 7 or 43. Response: “How many tens? 7 tens is 70.”", tools=[{"k": "bundles", "tens": 4, "ones": 0}],
        support=S(["Put out 4 ten rods, then 3 more.", "Count in tens: 70."], ["Draw 4 sticks and 3 sticks."], "“7 tens is 70.”", [{"k": "bundles", "tens": 7, "ones": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}, {"k": "partwhole", "whole": 14, "parts": [6, "?"], "answer": 8}],
        [{"k": "numberline", "from": 0, "to": 30, "step": 5, "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}, {"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "countingstick", "step": 5, "from": 0}],
        [{"k": "compare", "a": 35, "b": 53}, {"k": "bundles", "tens": 5, "ones": 3}, {"k": "base10", "a": 35, "b": 53, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 4, "ones": 0}, {"k": "base10", "a": 40, "b": 30, "op": "+", "cols": ["T", "O"], "answer": 70}, {"k": "numberline", "from": 40, "to": 70, "step": 10, "labels": "all", "jumps": [[40, 70, "+30"]]}],
    ],
    "prereq": [
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "shapes2d", "shapes": ["circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "counters", "n": 9, "rows": 9}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [9]}, {"k": "tenframe", "count": 9}],
    ],
    "ido": [
        [{"k": "shapes2d", "shapes": ["square", "pentagon", "triangle", "hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square", "triangle", "hexagon"]}],
        [{"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
    ],
    "wedo": [
        [{"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "geoboard", "size": 5, "shapes": [[[1, 0], [2, 0], [2, 1], [3, 1], [3, 2], [2, 2], [2, 3], [1, 3], [1, 2], [0, 2], [0, 1], [1, 1]]], "show": ["sides"]}, {"k": "counters", "n": 12, "rows": 6}, {"k": "numbertrack", "from": 1, "to": 12, "hide": [12]}],
        [{"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}, "pentagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}, "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
    ],
    "youdo": [
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["square"]}],
        [{"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "shapes2d", "shapes": ["kite", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [3, 1], [2, 4], [1, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "rectangle", "kite", "square", {"name": "triangle", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [4, 0], [4, 2], [0, 2]], [[2, 0], [3, 1], [2, 4], [1, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square", "triangle"]}],
        [{"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "regular": False}, "pentagon", "octagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon", "hexagon"]}],
        [{"k": "shapes2d", "shapes": ["hexagon", "pentagon", "octagon", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon", "triangle"]}],
        [{"k": "shapes2d", "shapes": ["triangle", "square", "pentagon", "hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square", "hexagon"]}],
    ],
    "exit": [
        [{"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}, {"k": "counters", "n": 5, "rows": 5}],
        [{"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}, "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon", "square"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 10, "count2": 4}, {"k": "numberline", "from": 0, "to": 15, "jumps": [[14, 10, "−4"], [10, 8, "−2"]]}),
        ({"k": "hundred", "multiples": 5, "window": [1, 30]}, {"k": "numberline", "from": 0, "to": 30, "step": 5, "jumps": [[15, 20, "+5"], [20, 25, "+5"], [25, 30, "+5"]]}),
        ({"k": "base10", "a": 35, "b": 53, "op": "show", "cols": ["T", "O"]}, {"k": "bundles", "tens": 5, "ones": 3}),
        ({"k": "bundles", "tens": 7, "ones": 0}, {"k": "bundles", "tens": 4, "ones": 0}),
    ],
    "prereq": [
        ({"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["circle", "square"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}),
        ({"k": "counters", "n": 9, "rows": 9}, {"k": "numbertrack", "from": 1, "to": 10, "hide": [9]}),
    ],
    "ido": [
        ({"k": "shapes2d", "shapes": ["square", "pentagon", "triangle", "hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
    ],
    "wedo": [
        ({"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "counters", "n": 12, "rows": 6}, {"k": "grid", "cols": 6, "rows": 6}),
        ({"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}, "pentagon"], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
    "youdo": [
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "rotate": 36}, {"name": "triangle", "rotate": 90}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": [{"name": "square", "rotate": 45}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 0], [3, 0], [3, 3], [0, 3]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["kite", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [3, 1], [2, 4], [1, 1]], [[0, 4], [4, 4], [2, 0]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "rectangle", "kite", "square"], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["triangle", "rectangle", "kite", "square", {"name": "triangle", "regular": False}], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", {"name": "hexagon", "regular": False}, "pentagon", "octagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["hexagon", "pentagon", "octagon", "triangle"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]], [[1, 0], [3, 0], [4, 1], [4, 3], [3, 4], [1, 4], [0, 3], [0, 1]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": ["triangle", "square", "pentagon", "hexagon"], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]], [[0, 0], [3, 0], [3, 3], [0, 3]], [[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}),
    ],
    "exit": [
        ({"k": "shapes2d", "shapes": [{"name": "pentagon", "regular": False}], "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[2, 0], [4, 1], [3, 4], [1, 4], [0, 1]]], "show": ["sides"]}),
        ({"k": "shapes2d", "shapes": [{"name": "hexagon", "regular": False}], "show": ["sides"]}, {"k": "shapes2d", "shapes": ["square"], "show": ["sides"]}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 14 − 6 on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 10, 'count2': 4}),
        dict(mode='hold_up', card='number', prompt='Show the next number with your number cards.', choices=[25, 30, 35], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 30, 'step': 5, 'jumps': [[15, 20, '+5'], [20, 25, '+5'], [25, 30, '+5']]}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[35, 53], answer=53, correct_when='Points to or taps 53: 53', tool={'k': 'compare', 'a': 35, 'b': 53}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 40 + 30 with your number cards.', choices=[69, 70, 71], answer=70, correct_when='Shows 70 (the number cards): 70', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='tap', card='word', prompt='Point to the right one.', choices=['circle', 'square', 'triangle'], answer='circle', correct_when='Points to or taps circle: circle', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'hideNames': True}),
        dict(mode='point', prompt='Point to the curved line.', at=1, correct_when='Points to A', tool={'k': 'shapes2d', 'shapes': ['circle', 'square'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9', tool={'k': 'counters', 'n': 9, 'rows': 9}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): square 4 · pentagon 5 · triangle 3 · hexagon 6. A hexagon has 6 sides.', tool={'k': 'shapes2d', 'shapes': ['square', 'pentagon', 'triangle', 'hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shapes': [{'name': 'hexagon', 'regular': False}], 'show': ['sides']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shapes': [{'name': 'hexagon', 'regular': False}], 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12 sides', tool={'k': 'geoboard', 'size': 5, 'shapes': [[[1, 0], [2, 0], [2, 1], [3, 1], [3, 2], [2, 2], [2, 3], [1, 3], [1, 2], [0, 2], [0, 1], [1, 1]]], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Tiny missed a side. It has 6 sides.', tool={'k': 'shapes2d', 'shapes': [{'name': 'hexagon', 'regular': False}, 'pentagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Kim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It has 5 sides. It is a pentagon.', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'regular': False}, 'square'], 'show': ['sides']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'A pentagon has ___ sides.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}, {'prompt': 'A triangle has ___ sides.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 5 and 3 (or holds up the cards): A pentagon has 5 sides. A triangle has 3 sides.', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'rotate': 36}, {'name': 'triangle', 'rotate': 90}], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A square has 4 sides.', tool={'k': 'shapes2d', 'shapes': [{'name': 'square', 'rotate': 45}], 'show': ['sides']}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): A hexagon has 6 sides.', tool={'k': 'shapes2d', 'shapes': ['hexagon'], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It has 4 sides. A triangle has 3 sides.', tool={'k': 'shapes2d', 'shapes': ['kite', 'triangle'], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the shapes with 4 sides.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['B', 'C', 'F'], correct_when='Points to B, C and F', tool={'k': 'shapes2d', 'shapes': ['triangle', 'rectangle', 'kite', 'square', {'name': 'triangle', 'regular': False}], 'show': ['sides']}),
        dict(mode='tap', card='word', prompt='Point to the shapes with 6 sides.', choices=['A', 'B', 'C', 'D', 'E', 'F'], answers=['A', 'C', 'D'], correct_when='Points to A, C and D', tool={'k': 'shapes2d', 'shapes': ['hexagon', {'name': 'hexagon', 'regular': False}, 'pentagon', 'octagon'], 'show': ['sides']}),
        dict(mode='point', prompt='Point to them in order.', correct_when='Points to them in order: A 6 · B 5 · C 8 · D 3. Order: D, B, A, C', tool={'k': 'shapes2d', 'shapes': ['hexagon', 'pentagon', 'octagon', 'triangle'], 'show': ['sides']}),
        dict(mode='say', prompt='Tell me the answers, then show each number with your cards.', frame='___ + ___ + ___ = 15', correct_when='Says e.g. 5 + 5 + 5 (3 pentagons), 3 + 4 + 8, 4 + 5 + 6 or 3 + 6 + 6 (or holds up the cards): e.g. 5 + 5 + 5 ...', tool={'k': 'shapes2d', 'shapes': ['triangle', 'square', 'pentagon', 'hexagon'], 'show': ['sides']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): It has 5 sides. It is a pentagon.', tool={'k': 'shapes2d', 'shapes': [{'name': 'pentagon', 'regular': False}], 'show': ['sides']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Kim right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. It has 6 sides. It is a hexagon.', tool={'k': 'shapes2d', 'shapes': [{'name': 'hexagon', 'regular': False}, 'square'], 'show': ['sides']}),
    ],
})
