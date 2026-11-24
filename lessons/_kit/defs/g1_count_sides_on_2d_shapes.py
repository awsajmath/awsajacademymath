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


def tick_grid(items, size=150, per=6, gap=34):
    """big shapes for wide tick problems: letter and tick box side by side under each shape."""
    cw, ch = size + gap, size + 64
    rows = (len(items) + per - 1) // per
    body = ""
    for k, (pts, fill) in enumerate(items):
        c, r = k % per, k // per
        x0, y0 = c * cw + gap / 2, r * ch + 6
        q, w, h = _fit(pts, size)
        body += _shape_body(q, x0 + (size - w) / 2, y0 + (size - h) / 2, FILLS.get(fill, fill), sw=4)
        body += (f'<text x="{x0+size/2-14:.1f}" y="{y0+size+44:.1f}" {_F} font-size="28" font-weight="700" text-anchor="end">{chr(65+k)}</text>'
                 f'<rect x="{x0+size/2-4:.1f}" y="{y0+size+14:.1f}" width="40" height="40" rx="5" fill="white" stroke="#222" stroke-width="2.4"/>')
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
        dict(q=f'What is this shape called? <div class="vis">{circle_pic()}</div>{choices(["circle", "square", "triangle"])}', a="circle", slide="What is this shape called? circle, square or triangle?"),
        dict(q=f'Which line is <b>curved</b>? <div class="vis">{two_lines_ab()}</div>{choices(["A", "B"])}', a="A", slide="Which line is curved: A or B?"),
        dict(q=f'Count the sticks. <div class="vis">{sticks(9, w=12, h=90, gap=12)}</div> {SBOX}', a="9", slide="Count the sticks."),
    ],
    intro=dict(
        vocab=[("side", "a straight line on the edge of a shape"), ("straight", "not curved, not bent"), ("2D shape", "a flat shape")],
        svg=shape(SQUARE, 170, "green", [3, 0, 1, 2], nums=True, write=False),
        rule="Start at a corner. Mark each side as you count. Stop at the start.",
        stem="A ___ has ___ straight sides.",
    ),
    ido=[
        dict(prompt="Trace each side and count.", svg=shape_row([(SQUARE, "blue"), (PENT, "blue"), (TRI, "blue"), (HEX, "blue")], size=120, per=4, labels=False, gap=30),
             work=sides(), a="square 4 · pentagon 5 · triangle 3 · hexagon 6. A hexagon has 6 sides.",
             notes="DO: Put your finger on one corner of the square. SAY: 'This straight line is one side.' Trace and count 1, 2, 3, 4, back to the start. Write 4 in the box. Do the same for the pentagon (5) and the triangle (3). ASK: 'How did you count the sides? Where did you start?' Then the hexagon: mark and count 6. SAY: 'A shape with 6 sides is a hexagon. A hexagon has 6 sides.' Students repeat the stem."),
        dict(prompt="Tricky shape! Mark each side.", svg=shape(CHEVRON, 230, "orange"), work=f'<p class="frame">This shape has {BOX} sides.</p>',
             a="6 sides",
             notes="SAY: 'Eva says: this looks tricky. I will mark each side as I count it.' Draw a small dash on each side as you count: 1 to 6. ASK: 'Why is marking each side helpful?' (You do not count a side twice. You do not miss a side.)"),
    ],
    wedo=[
        dict(prompt="Mark each side. How many sides?", svg=shape(BOW, 230, "yellow"), work=f'<p class="frame">This shape has {BOX} sides.</p>', a="6 sides",
             notes="ASK: 'Where will you start? Put a dot there.' Partners mark and count together. Check: the two short sides at each end are separate sides, so 6 in all."),
        dict(prompt="Mark each side. How many sides?", svg=shape(turn(PLUS, 45), 230, "purple"), work=f'<p class="frame">This shape has {BOX} sides.</p>', a="12 sides",
             notes="SAY: 'Lots of sides! Marking really helps here.' Count slowly with the class, one mark per side, back to the start mark. ASK: 'How do you know you have counted all the sides?' (Every side has a mark.)"),
        dict(prompt="Tiny says it is a pentagon. Agree?",
             svg=shape(TINY6, 230, "green", marks=[0, 2, 3, 4, 5]),
             work=YN_SIDES, a="No. Tiny missed a side. It has 6 sides.",
             notes="ASK: 'Look at Tiny's marks. Is every side marked?' Point to the short side at the top with no mark. SAY: 'Tiny missed this side. It has 6 sides, not 5.' Cold call: 'Do you agree with Tiny? Why not?'"),
        dict(prompt="Kim says it is a square. Right?",
             svg=shape(KIM5, 190, "grey"),
             work=yes_no() + NAME, a="No. It has 5 sides. It is a pentagon.",
             notes="ASK: 'What do we do before we name a shape?' (count the sides). Mark and count together: 5. SAY: 'It looks like a square, but it has 5 sides. It is a pentagon.' Do not name by look."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the sides of each shape.", svg=svg.side_by_side(shape(turn(PENT, 36), 150, "orange"), shape(turn(TRI, 90), 150, "blue"), gap=40).replace('<svg ', '<svg data-write="1" ', 1),
             work=sides() + sides(), a="A pentagon has 5 sides. A triangle has 3 sides."),
        dict(stars=1, prompt="Count the sides. Name it.", svg=shape(turn(SQUARE, 45), 160, "green"), work=sides(), a="A square has 4 sides."),
        dict(stars=1, prompt="Count the sides. Name the shape.", svg=shape(turn(HEX, 30), 170, "pink"), work=sides(), a="A hexagon has 6 sides."),
        dict(stars=2, prompt="Tiny says it is a triangle. Right?",
             svg=shape(ARROW, 180, "pink"),
             work=YN_SIDES, a="No. It has 4 sides. A triangle has 3 sides."),
        dict(stars=2, wide=True, prompt="Tick the shapes with 4 sides.",
             svg=tick_grid([(SCALENE, "pink"), (THIN, "orange"), (ARROW, "purple"), (L_SHAPE, "green"), (TRI_R, "yellow"), (SQUARE, "pink")]),
             a="B, C and F"),
        dict(stars=2, wide=True, prompt="Tick the shapes with 6 sides.",
             svg=tick_grid([(HEX, "orange"), (HOUSE, "purple"), (C_HEX, "pink"), (L_SHAPE, "blue"), (star(6), "green"), (NOTCH8, "yellow")]),
             a="A, C and D"),
        dict(stars=3, prompt="Count. Order: fewest sides first.",
             svg=shape_row([(L_SHAPE, "blue"), (PENT, "green"), (OCT, "grey"), (TRI, "yellow")], size=100, per=4, gap=26),
             work=f'<p class="frame">{SBOX} , {SBOX} , {SBOX} , {SBOX}</p>', a="A 6 · B 5 · C 8 · D 3. Order: D, B, A, C"),
        dict(stars=3, prompt="Make 3 shapes. Use all 15 sticks.", svg=sticks(15),
             work='<div class="drawbox"></div>' + f'<p class="frame">{SBOX} + {SBOX} + {SBOX} = 15</p>',
             a="e.g. 5 + 5 + 5 (3 pentagons), 3 + 4 + 8, 4 + 5 + 6 or 3 + 6 + 6"),
    ],
    exit=[
        dict(wide=True, prompt="Mark each side. Count. Name it.", svg=shape(PENT_IRR, 170, "blue"), work=NAME, a="It has 5 sides. It is a pentagon."),
        dict(wide=True, prompt="Kim says it is a square. Right?", svg=shape(KIM6, 170, "grey"),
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
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Rotate: number, add, time, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Name a common 2D shape: circle.</li><li>Straight or curved: A is curved.</li><li>Count reliably to about 12: 9 sticks.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot tell straight from curved, or does not know a 2D shape is flat, stay here. The WR TA pre-teach is essential: give each child a tile, trace and count each side together.</div>""",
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
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“A ___ has ___ straight sides.” “I know this shape is a ___ because it has ___ sides.”</p><h4>Support</h4><p>Shape tiles, counters to place on sides, and a pencil to mark each side.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read the ★ questions aloud. Let students point before they write.")
for p, g in zip(L["prereq"], [
    _gd(point="Name common 2D shapes.", say="“What is this shape called?”",
        ell="Forced choice: point to each word as you read it. Frame: “It is a ___.”",
        tier2="Hold up real circle, square and triangle tiles; students pick the match.",
        watch="Saying “ball” or “round”. Response: “A flat round shape is a circle. Say “circle”.”",
        stuck="Sort and name triangle, square and circle tiles first."),
    _gd(point="Tell straight from curved.", say="“Is this line straight or curved? Run your finger along it.”",
        ell="Gesture: flat hand slide for “straight”, a wavy hand for “curved”. Frame: “Line ___ is curved.”",
        tier2="Trace a ruler edge (straight) and a plate edge (curved).",
        watch="Choosing B because it is longer. Response: “Run your finger on it. Does it bend?”",
        stuck="Gate: if straight versus curved is not secure, run the TA pre-teach (trace and count each side of a tile) before the main lesson."),
    _gd(point="Count reliably, one number for each object.", say="“Touch and count each one.”",
        ell="Count aloud together, one number per touch. Frame: “There are ___ sticks.”",
        tier2="Move each stick as it is counted.",
        watch="Counting a stick twice or skipping one: the same error as counting sides. Response: “Touch each stick once and say one number.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A side is a straight line on the edge of a 2D shape. Count the sides to name the shape.",
                       ell="Pre-teach 3 words only: side, straight, 2D shape. Say each word, students repeat, trace a side on a tile.",
                       student="“A ___ has ___ straight sides.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: every student holds a real tile and finger-traces each side before any writing. Feel it, trace it, mark it, count it, name it.")
for p, g in zip(L["ido"], [
    _gd(point="Count the sides one at a time: square 4, pentagon 5, triangle 3, hexagon 6. The number of sides names the shape.", say="“Point to one side. Trace it. Is it straight? Now count each side. How many straight sides? So what is it called?”", student="“A hexagon has 6 sides.”",
        ell="Point and trace before explaining; students echo each count.", tier2="Hold a real tile of each shape while counting.", watch="Counting corners instead of sides: trace the line, not the point. Losing the start point: put a dot at the start corner."),
    _gd(point="Mark each side as you count it (Eva's strategy).", say="“Mark it so you do not count it twice.”", student="“I mark each side so I only count it once.”",
        ell="Pre-teach “mark” and “tricky”. Students make a small dash in the air as you mark each side.",
        tier2="Give a paper copy of the shape to mark with a coloured pencil.",
        watch="Double-counting or skipping on a wonky shape. Response: “Mark each side once. Stop at your first mark.”", stuck="Place a counter on each side, then count the counters."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Odd shapes still have sides you can count.", say="“Where will you start? Mark each side.”",
        ell="Partner A marks, partner B counts aloud.",
        tier2="Put a dot at the start corner, then place a counter on each side.",
        watch="Counting each notched end as one side (it is 2). Response: “Trace it. Does the line turn? Then it is a new side.”"),
    _gd(point="With many sides, marking stops you missing one.", say="“How do you know you have counted all the sides?”", student="“Every side has a mark.”",
        ell="Count aloud slowly together, one number per mark. Frame: “This shape has ___ sides.”",
        tier2="Mark with a coloured pencil; count the marks.",
        watch="Losing the start and counting round twice. Response: “Put a dot at the start. Stop when you get back to it.”",
        stuck="Go back to a 6-sided shape first, then return."),
    _gd(point="Check that every side has a mark.", say="“Look at Tiny's marks. Is every side marked?”", student="“Tiny is wrong. Tiny missed a side. It has 6 sides.”",
        ell="Pre-teach “agree” with a nod and “missed” with a pointing finger. Frame: “I do not agree. Tiny missed ___.”",
        tier2="Trace each side with a finger and say “marked” or “not marked”.",
        watch="Agreeing with Tiny: point to the short top side with no mark.", reveals="Whether students check their own counting."),
    _gd(point="Count, do not guess by look.", say="“Do not guess from the look. Count to be sure.”", student="“I know this shape is a pentagon because it has 5 sides.”",
        ell="Forced choice first: “Is it 4 sides or 5 sides?”",
        tier2="Give the names card (3 triangle, 4 square, 5 pentagon, 6 hexagon) to match the count.",
        watch="Naming by look: “It looks like a square.” Response: “Count the sides. 5 sides means pentagon.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Count the sides of a pentagon and a triangle.",
        steps="1. Put a dot on one corner. 2. Mark each side as you count. 3. Stop at the dot. Write the number.",
        tell="“Start at a corner. Mark each side once.”",
        ell="Frame: “A pentagon has ___ sides. A triangle has ___ sides.”",
        tier2="Trace a tile of the same shape first.",
        watch="Counting the corners and sides together. Response: “Only the straight lines. Trace them.”"),
    _gd(point="Name and count: a square has 4 sides.",
        steps="1. Mark and count the sides. 2. Use the number to find the name. 3. Write the name and the number.",
        tell="“Write two things: the number and the name.”",
        ell="Word bank on the board: triangle, square, pentagon, hexagon. Frame: “A ___ has ___ sides.”",
        tier2="Give a square tile to trace and a names card to match.",
        watch="Writing the name with no count, or the count with no name. Response: “Read the stem. Fill both boxes.”"),
    _gd(point="Name and count: a hexagon has 6 sides.",
        steps="1. Put a dot at the start. 2. Mark and count each side. 3. 6 sides is a hexagon. Write it.",
        tell="“Look out: 6 sides has a special name.”",
        ell="Word bank on the board: triangle, square, pentagon, hexagon, octagon.",
        tier2="Place a counter on each side, then count the counters.",
        watch="Calling it a pentagon. Response: “Count again with marks. 6 sides is a hexagon.”"),
    _gd(point="★★ An arrow shape is not a triangle: it has 4 sides.", student="“Tiny is wrong. It has 4 sides. A triangle has 3 sides.”",
        steps="1. Mark and count the sides. 2. A triangle has 3 sides. 3. Compare and circle yes or no.",
        tell="“It looks a bit like a triangle. Count to be sure.”",
        ell="Frame: “Tiny is wrong. It has ___ sides. A triangle has 3 sides.”",
        tier2="Forced choice: “3 sides or 4 sides?” after marking.",
        watch="Agreeing because of the pointy look. Response: “Count the sides. How many does a triangle have?”",
        reveals="Count over look."),
    _gd(point="★★ Sort by number of sides, whatever the shape looks like.",
        steps="1. Mark and count the sides of each shape. 2. Write the number inside it. 3. Tick every shape with 4.",
        tell="“Look out: some shapes with 4 sides do not look like squares.”",
        ell="Pre-teach “tick” with a gesture. Frame: “Shape ___ has 4 sides.”",
        tier2="Do 2 shapes at a time; cover the rest with a card.",
        watch="Missing the thin rectangle or the arrow shape (both have 4 sides). Response: “Count every shape. Do not pick by look.”",
        reveals="Counts every shape instead of picking by look."),
    _gd(point="★★ Wonky shapes with 6 sides count too.",
        steps="1. Mark and count the sides of each shape. 2. Write the number inside it. 3. Tick every shape with 6.",
        tell="“A hexagon can look wonky. Count the sides.”",
        ell="Frame: “Shape ___ has 6 sides, so it is a hexagon.”",
        tier2="Mark the sides of each shape first, then tick.",
        watch="Ticking only the regular hexagon. Response: “Count the L shape. How many sides?”"),
    _gd(point="★★★ Use the side count to compare and order.",
        steps="1. Count the sides of each shape and write the number. 2. Find the fewest. 3. Order the letters from fewest to most.",
        tell="“Order by the number of sides, not by size.”",
        ell="Pre-teach “fewest” and “order”. Frame: “___ has the fewest sides.”",
        tier2="Write each count on a sticky note and move the notes into order.",
        watch="Ordering by size, not by number of sides. Response: “Look at your numbers. Which is smallest?”",
        reveals="Uses the count to compare. Skip if overloaded."),
    _gd(point="★★★ Each shape needs at least 3 sticks, and all 15 must be used.",
        steps="1. Each stick is one side. 2. Choose 3 shapes. 3. Add their sides: they must make 15.",
        tell="“One stick is one side. Use all 15 sticks.”",
        ell="Frame: “I made a ___ with ___ sticks.”",
        tier2="Give real lolly sticks to build before drawing.",
        watch="Making a shape with 2 sticks or not using all 15. Response: “Can 2 sticks make a shape? Count your sticks.”",
        reveals="Links number of sides to number of sticks. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Mark and count an irregular pentagon.",
        ell="Word bank and frame: “It has ___ sides. It is a ___.”",
        tier2="Allow a counter on each side; read the stem aloud.",
        watch="Naming it by look or missing a side. Response: “Mark each side. Stop at your start.”",
        reveals="Counts and names with the stem: a pentagon has 5 sides."),
    _gd(point="Kim names by look; the shape has 6 sides.",
        ell="Frame: “Kim is wrong. It has ___ sides. It is a ___.”",
        tier2="Read the question aloud; allow counters on the sides.",
        watch="Saying yes because it looks square. Response: “Count the sides. A square has 4.”",
        reveals="Count over look. Students who say yes need the trace and mark routine again tomorrow."),
]): p["guide"] = g
