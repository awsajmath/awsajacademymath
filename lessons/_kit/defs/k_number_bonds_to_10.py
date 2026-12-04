"""Kindergarten · Number bonds to 10.
Sources: WRM Y1 Autumn Block 2 Step 7 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two-color ten frames, cube towers,
part-whole and bar models, big and uncluttered for SPED/ELL Kindergarten students."""
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd


# ---------- warm-up pictures for Kindergarten shape and length review (other K lessons import these) ----------
_ST = 'fill="none" stroke="#222" stroke-width="4"'


def _wshape(kind, x):
    if kind == "circle":
        return f'<circle cx="{x+30}" cy="40" r="28" {_ST}/>', 60
    if kind == "circle_s":
        return f'<circle cx="{x+18}" cy="40" r="17" {_ST}/>', 36
    if kind == "square":
        return f'<rect x="{x}" y="12" width="56" height="56" {_ST}/>', 56
    if kind == "square_s":
        return f'<rect x="{x}" y="23" width="34" height="34" {_ST}/>', 34
    if kind == "rect":
        return f'<rect x="{x}" y="20" width="100" height="40" {_ST}/>', 100
    if kind == "tri":
        return f'<polygon points="{x+32},12 {x+64},68 {x},68" {_ST}/>', 64
    if kind == "tri_down":
        return f'<polygon points="{x},12 {x+64},12 {x+32},68" {_ST}/>', 64
    if kind == "tri_thin":
        return f'<polygon points="{x+6},8 {x+44},72 {x},72" {_ST}/>', 44
    if kind == "tri_s":
        return f'<polygon points="{x+19},36 {x+38},68 {x},68" {_ST}/>', 38
    if kind == "rect_tall":
        return f'<rect x="{x}" y="6" width="38" height="68" {_ST}/>', 38
    raise ValueError(kind)


def wshapes(*kinds, gap=34):
    """A row of plain 2D shapes, left to right, for 'Circle the ...' warm-ups."""
    body, x = "", 8
    for k in kinds:
        s, w = _wshape(k, x)
        body += s
        x += w + gap
    return svg._svg(x - gap + 8, 80, body)


def wlines(*lens):
    """Lines stacked top to bottom, all starting at the same place, to compare length."""
    body = "".join(f'<line x1="10" y1="{14+i*26}" x2="{10+n}" y2="{14+i*26}" stroke="#222" stroke-width="7" '
                   f'stroke-linecap="round"/>' for i, n in enumerate(lens))
    return svg._svg(max(lens) + 20, 28 + (len(lens) - 1) * 26, body)


def wpencils(*lens):
    """Pencils stacked top to bottom, all starting at the same place, to compare length (lens in px, tip included)."""
    body = ""
    for i, n in enumerate(lens):
        y = 5 + i * 24
        body += (f'<rect x="8" y="{y}" width="{n-18}" height="14" fill="#f2c300" stroke="#222" stroke-width="1.5"/>'
                 f'<polygon points="{8+n-18},{y} {8+n},{y+7} {8+n-18},{y+14}" fill="#f4d9a6" stroke="#222" stroke-width="1.5"/>')
    return svg._svg(max(lens) + 16, 24 + (len(lens) - 1) * 24, body)


def wtowers(*hs, s=15, gap=30):
    """Cube towers on one base line, left to right, to compare height."""
    H, body = max(hs) * s, ""
    for i, h in enumerate(hs):
        x = 8 + i * (s + gap)
        for j in range(h):
            body += (f'<rect x="{x}" y="{4 + H - (j+1)*s}" width="{s}" height="{s}" fill="#9ecbe8" '
                     f'stroke="#222" stroke-width="1.5"/>')
    return svg._svg(16 + len(hs) * s + (len(hs) - 1) * gap, H + 8, body)

RED, YEL, GRN = "#d62828", "#f2c300", "#3f9b3a"
_F = 'font-family="Andika, sans-serif"'


def tf2(a, b=0, cell=40, write=False):
    """two-color ten frame: a red counters, then b yellow counters, the rest empty."""
    body = ""
    for i in range(10):
        c, r = i % 5, i // 5
        x, y = 4 + c * cell, 4 + r * cell
        body += f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if i < a + b:
            col = RED if i < a else YEL
            body += f'<circle cx="{x+cell/2}" cy="{y+cell/2}" r="{cell*0.37}" fill="{col}" stroke="#222" stroke-width="1.5"/>'
    s = svg._svg(8 + 5 * cell, 8 + 2 * cell, body)
    return s.replace('<svg ', '<svg data-write="1" ', 1) if write else s


def tower(a, b, s=30):
    """a tower of 10 cubes lying flat: a red cubes, then b green cubes."""
    body = ""
    for i in range(a + b):
        col = RED if i < a else GRN
        body += f'<rect x="{4+i*s}" y="4" width="{s}" height="{s}" fill="{col}" stroke="#222" stroke-width="2"/>'
    return svg._svg(8 + (a + b) * s, s + 8, body)


def cubes_rod(n, s=40):
    """n loose red cubes above a ten rod (10 joined yellow cubes), lined up on the left: how many more cubes make 10?
    (the test's cubes + ___ = ten rod format)."""
    body = ""
    for i in range(n):
        body += f'<rect x="{4+i*s}" y="4" width="{s}" height="{s}" fill="{RED}" stroke="#222" stroke-width="2"/>'
    for i in range(10):
        body += f'<rect x="{4+i*s}" y="{s+30}" width="{s}" height="{s}" fill="{YEL}" stroke="#222" stroke-width="1.5"/>'
    body += f'<rect x="4" y="{s+30}" width="{10*s}" height="{s}" fill="none" stroke="#222" stroke-width="3"/>'
    return svg._svg(10 * s + 8, 2 * s + 38, body)


def bar10(a, s=36, h=46):
    """bar model drawn on 10 equal squares: whole 10 on top, a red counters in the first part, the other part empty."""
    W = 10 * s
    body = (f'<rect x="4" y="4" width="{W}" height="{h}" fill="#dbe7f5" stroke="#222" stroke-width="2.5"/>'
            f'<text x="{4+W/2}" y="{4+h/2+10}" {_F} font-size="28" text-anchor="middle">10</text>')
    y = 4 + h
    for i in range(10):
        fill = "#fde2e2" if i < a else "#fff6cc"
        body += f'<rect x="{4+i*s}" y="{y}" width="{s}" height="{s}" fill="{fill}" stroke="#999" stroke-width="1"/>'
        if i < a:
            body += f'<circle cx="{4+i*s+s/2}" cy="{y+s/2}" r="{s*0.36}" fill="{RED}" stroke="#222" stroke-width="1.5"/>'
    body += (f'<rect x="4" y="{y}" width="{a*s}" height="{s}" fill="none" stroke="#222" stroke-width="2.5"/>'
             f'<rect x="{4+a*s}" y="{y}" width="{(10-a)*s}" height="{s}" fill="none" stroke="#222" stroke-width="2.5"/>')
    return svg._svg(W + 8, h + s + 8, body).replace('<svg ', '<svg data-write="1" ', 1)


def sweets_grid(s=44):
    """10 wrapped sweets in 2 rows of 5."""
    body = ""
    for i in range(10):
        cx, cy = 14 + (i % 5) * (s + 30) + s / 2, 8 + (i // 5) * (s + 10) + s / 2
        body += (f'<polygon points="{cx-s/2+4},{cy} {cx-s/2-8},{cy-12} {cx-s/2-8},{cy+12}" fill="#e85d9a" stroke="#222" stroke-width="1.5"/>'
                 f'<polygon points="{cx+s/2-4},{cy} {cx+s/2+8},{cy-12} {cx+s/2+8},{cy+12}" fill="#e85d9a" stroke="#222" stroke-width="1.5"/>'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="{s/2-2}" ry="{s/2-8}" fill="#e85d9a" stroke="#222" stroke-width="1.5"/>')
    return svg._svg(28 + 5 * (s + 30) - 30, 16 + 2 * s + 10, body).replace('<svg ', '<svg data-write="1" ', 1)


def pw(whole, parts, r=40, gap=24, fs=34):
    """big part-whole model (whole on top, 2 parts below). None = empty circle to write in."""
    W = 2 * 2 * r + gap + 8
    wx, wy, py = W / 2, 4 + r, 4 + r + 2.6 * r
    xs = [4 + r, 4 + 3 * r + gap]
    body = "".join(f'<line x1="{wx}" y1="{wy}" x2="{x}" y2="{py}" stroke="#222" stroke-width="2.5"/>' for x in xs)
    def circ(cx, cy, v, fill):
        t = f'<text x="{cx}" y="{cy+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>' if v is not None else ""
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#222" stroke-width="2.5"/>' + t
    body += circ(wx, wy, whole, "#fff8e1") + "".join(circ(x, py, v, "white") for x, v in zip(xs, parts))
    return svg._svg(W, py + r + 4, body).replace('<svg ', '<svg data-write="1" ', 1)


def square():
    return svg._svg(90, 80, '<rect x="9" y="6" width="68" height="68" fill="none" stroke="#222" stroke-width="4"/>')


def bond(a=None, b=None):
    """___ + ___ = 10 (given numbers shown)."""
    x = str(a) if a is not None else BOX
    y = str(b) if b is not None else BOX
    return f'<p class="frame">{x} + {y} = 10</p>'


STEM = f'<p class="frame">{SBOX} and {SBOX} make 10.</p>'



def _trk(vals, cell=60, h=56, fs=28):
    """a big number track: None = an empty box to write in (local, so this file needs no other K helper file)."""
    body = ""
    for i, v in enumerate(vals):
        x = 4 + i * cell
        body += f'<rect x="{x}" y="4" width="{cell}" height="{h}" fill="white" stroke="#222" stroke-width="2.5"/>'
        if v is not None:
            body += f'<text x="{x+cell/2}" y="{4+h/2+fs*0.36}" {_F} font-size="{fs}" text-anchor="middle">{v}</text>'
    out = svg._svg(8 + len(vals) * cell, h + 8, body)
    return out.replace('<svg ', '<svg data-write="1" ', 1) if None in vals else out


TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
TFR = lambda a, b=0: {"k": "tenframe", "count": a + b}
PW = lambda a, b="?", ans=None: dict({"k": "partwhole", "whole": 10, "parts": [a, b]}, **({"answer": ans} if ans is not None else {}))
BAR = lambda a, ans: {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [a, "?"], "answer": ans}
CTR = lambda a, b=0: {"k": "counters", "n": a + b, "color": "red", "rows": 5}


def _tf(a, b=0, cell=30, write=False):
    """tf2 for this lesson's sheet: the squares hold counters, they are not boxes to write in, so they are drawn
    off-white (the sheet builder sizes white boxes as write-in cells and would force every ten frame to full width)."""
    return tf2(a, b, cell=cell, write=write).replace('fill="white"', 'fill="#fffffe"')

L = dict(
    id="K_Number_bonds_to_10", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "partwhole", "barmodel"],
    grade="Kindergarten",
    title="Number bonds to 10",
    ican="I can find two parts that make 10.",
    ccss="K.OA.A.4",
    wrm="WRM Year 1 · Autumn Block 2 · Step 7",
    warm_domains=["Number", "Compare", "1 more", "Part-whole"],
    prereq=[
        dict(q=f'How many?<div class="vis">{_tf(10, cell=28)}</div><p class="big">{SBOX}</p>', a="10", slide="Count the ten frame. How many?"),
        dict(q=f'How many <b>altogether</b>?<div class="vis">{_tf(3, 2, cell=28)}</div><p class="big">{SBOX}</p>', a="5", slide="3 red and 2 yellow. How many altogether?"),
        dict(q=f'Find the part.<div class="vis">{svg.part_whole(8, [6, None], r=22)}</div>', a="2", slide="The whole is 8. One part is 6. Find the other part."),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("number bond to 10", "2 parts that make 10")],
        svg=svg.side_by_side(_tf(6, 4, cell=72), pw(10, [6, 4]), gap=40),
        rule="The 2 colors are 2 parts. The 2 parts make 10.",
        stem="___ and ___ are a number bond to 10.",
    ),
    ido=[
        dict(wide=True, prompt="Count the red. Count the green. Write the bond.", svg=tower(4, 6, s=30),
             work=bond(),
             a="4 and 6 make 10. 4 + 6 = 10",
             notes="DO: Build a tower of 10 cubes: 4 red, 6 green. Touch and count the red, then the green. SAY: '4 red. 6 green. 10 altogether. 4 and 6 are a number bond to 10.' Write 4 + 6 = 10."),
        dict(wide=True, prompt="Write 2 facts.", svg=_tf(7, 3, write=True), work=bond() + bond(), a="7 + 3 = 10 and 3 + 7 = 10",
             notes="THINK ALOUD: '7 red and 3 yellow: 7 + 3 = 10.' Turn the frame round. 'Now 3 yellow first: 3 + 7 = 10. Same 2 parts. Same bond.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Find the bond to 10.", svg=_tf(1, 9, write=True), work=bond(), a="1 + 9 = 10",
             notes="ASK: 'How many red? How many yellow? How many altogether?' Partners say: '1 and 9 are a number bond to 10.'"),
        dict(wide=True, prompt="2 are red. How many more to make 10?", svg=_tf(2, cell=40),
             work=bond(2), a="8. 2 + 8 = 10",
             notes="ASK: 'The whole is 10. One part is 2. How many empty squares?' Count the empty squares: 8. Write 2 + 8 = 10."),
        dict(wide=True, prompt="10 red. 0 yellow. Is it a bond to 10?", svg=_tf(10, 0, write=True), work=yes_no() + bond(), a="Yes. 10 + 0 = 10",
             notes="ASK: 'Is the frame full? Yes. 10 red and 0 yellow. 10 and 0 are a number bond to 10.' Zero is a part too."),
        dict(wide=True, prompt="10 swings. 5 children sit on them. How many swings are empty?", svg=bar10(5, s=30, h=40),
             work=f'<p class="frame">{BOX} swings are empty.</p>', a="5 swings. 5 + 5 = 10",
             notes="Act it out: 10 chairs as swings, 5 students sit. ASK: 'How many swings are empty?' Count the empty squares: 5."),
    ],
    youdo=[
        dict(stars=1, wide=True, prompt="Find the bond to 10.", svg=_tf(9, 1, write=True), work=bond(), a="9 + 1 = 10"),
        dict(stars=1, wide=True, prompt="Find the bond to 10.", svg=_tf(0, 10, write=True), work=bond(), a="0 + 10 = 10"),
        dict(stars=1, wide=True, prompt="Find the missing part.", svg=svg.side_by_side(_tf(5, 0, cell=60), pw(10, [5, None], r=34), gap=30),
             work=bond(5), a="5. 5 + 5 = 10"),
        dict(stars=2, wide=True, prompt="Complete the bar model.", svg=bar10(7, s=30, h=40), work=bond(7), a="3. 7 + 3 = 10"),
        dict(stars=2, wide=True, prompt="How many more cubes make 10?", svg=cubes_rod(6), work=f'<p class="frame">6 + {BOX} = 10</p>', a="4. 6 + 4 = 10"),
        dict(stars=2, wide=True, prompt="10 candies. Sam has 4. Mo has the rest. How many candies does Mo have?", svg=sweets_grid(),
             work=f'<p class="frame">Mo has {BOX} sweets.</p>', a="6 candies. 4 + 6 = 10"),
        dict(stars=3, wide=True, prompt="Tiny says 5 + 4 = 10. Is Tiny right?", svg=_tf(5, 4, write=True),
             work=yes_no() + bond(5), a="No. The frame is not full. 5 + 5 = 10"),
        dict(stars=3, wide=True, prompt="Color 2 ways to make 10.", svg=svg.stack(_tf(0), _tf(0), gap=16).replace('<svg ', '<svg data-write="1" ', 1),
             work=bond() + bond(), a="Any 2 bonds, for example 3 + 7 = 10 and 5 + 5 = 10"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 10. One part is 3. Find the other part.", svg=pw(10, [3, None], r=34),
             work=bond(3), a="7. 3 + 7 = 10"),
        dict(wide=True, prompt="8 and 2 are a bond to 10. True or false?", svg=_tf(8, 2, cell=34),
             work=TF, a="True. 8 + 2 = 10, the frame is full"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 7 · Number bonds to 10"
L["guide_url"] = "https://drive.google.com/file/d/1h9XIKmQslrVqxCARgSexEf0fL1mQP8bT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two parts that fill a ten frame make 10: “___ and ___ are a number bond to 10” and “___ + ___ = 10.”</p>
<div class="dnm"><b>Do not miss:</b> the whole is always 10. The parts can swap (7 + 3 and 3 + 7 are the same bond). Zero is a part too: 10 + 0 = 10.</div>
<h4>Key model</h4><p>Ten frame filled to 10 with two colors, then the part-whole model (whole 10), then the bar model.</p>
<h4>Avoid</h4><p>Chanting the bonds without the ten frame. Bonds within 20 and subtraction facts are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: number (dots), compare, 1 more, shape.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count to 10: a full ten frame is 10.</li><li>Altogether: 3 red and 2 yellow is 5.</li><li>Bonds within 10: the whole is 8, one part is 6, the other part is 2.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are not secure, stay there. Run the instructional assistant pre-teach first: shake 6 two-color counters, name the 2 parts, fill a part-whole model.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>number bond to 10</b> = 2 parts that make 10</li></ul>
<h4>Teacher words</h4><ul><li>“What bond to 10 can you see?”</li><li>“How many red? How many yellow? How many altogether?”</li><li>“The whole is 10. What is the missing part?”</li><li>“If 7 and 3 make 10, what else do we know?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Build a tower of 10 with two colors.</li><li>Count each color.</li><li>Say “___ and ___ are a number bond to 10.”</li><li>Write ___ + ___ = 10, then swap the parts on a ten frame.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 4 + 6 with no “= 10”:</b> “Say the whole. 4 + 6 = 10.”</li><li><b>“7 + 3 and 3 + 7 are different”:</b> turn the frame round. “Same 2 parts. Same bond.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the red, then the yellow. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Cannot find the missing part:</b> “10 in the frame. 2 are red. Count the empty squares.”</li><li><b>Misses 10 + 0:</b> “Is the frame full? Then it is a bond to 10.”</li></ul>
<h4>If stuck</h4><p>Use 5 and 5 first, then come back to the other bonds.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and two-color counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: fill the frame, name the 2 parts, say the stem. Leave the story problem and the ★★★ questions (Extra Practice) until one bond is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The whole is 10, one part is 3: 3 + 7 = 10. Shows: finds the missing part to 10.</li><li>8 and 2 are a bond to 10: True, the frame is full. Shows: recognizes a bond.</li></ul>
<h4>Show call</h4><p>Show a ten frame with 2 red and 8 yellow: “What bond to 10 can you see? What else do we know?” (2 + 8 = 10 and 8 + 2 = 10)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (4 boxes) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More We Do and You Do are on the Extra Practice sheet.</p>
<h4>Sentence stem</h4><p>“___ and ___ are a number bond to 10.” “___ + ___ = 10.”</p><h4>Support</h4><p>Ten frames, two-color counters and cubes on the tables. Students can put counters on the printed ten frames.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    tools=[{"k": "dotcards", "n": 6}, {"k": "numbertrack", "from": 44, "to": 47, "hide": [47], "marker": 46}, {"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    ell="Point to each box as you read it. Frames: “There are ___ dots.” “1 more than 46 is ___.”",
    tier2="Read every box aloud. Let students point first. Help: touch each dot once; find 12 and 17 on a number track; say the next number on the track; count both parts with counters.",
    watch="Box 4: circling the square. Response: “Count the sides: a triangle has 3.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count a full ten frame.",
        steps=["Touch each counter once.", "Count to 10.", "Say: “It is full. It is 10.”"], tools=[TFR(10), CTR(10)],
        point="A full ten frame is 10: every square has a counter.", say="“Touch and count. Is it full? How many?”", tier2="Touch each square as you count.",
        watch="Counting a square twice. Response: “Touch each square once. Is it full?”",
        ell="Teach “full”: hands show a full box. Frame: “It is full. It is 10.” Choral, then partner."),
    _gd(intro="In this problem we count 2 colors altogether.",
        steps=["Count the red: 3.", "Keep counting the yellow: 4, 5.", "Write 5."], tools=[TFR(3, 2), {"k": "partwhole", "whole": 5, "parts": [3, 2]}],
        point="Altogether means both parts counted together.", say="“How many red? How many yellow? How many altogether?”",
        ell="Gesture “altogether”: sweep both hands round both colors.", watch="Saying only one color (3). Response: “Count the red, then keep counting the yellow.”",
        tier2="Give real red and yellow counters to copy the frame and count all of them."),
    _gd(intro="In this problem we find a missing part. The whole is 8.",
        steps=["The whole is 8.", "One part is 6.", "Count on from 6 to 8: 2.", "Write 2."], tools=[{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}, CTR(8)],
        point="Find a missing part within 10.", say="“The whole is 8. One part is 6. What is the other part?”", tier2="Build 8 with counters, cover 6.",
        ell="Point: top circle “whole”, bottom circles “parts”. Frame: “The other part is ___.”", watch="Writing 14 (adding 8 and 6). Response: “8 is all of it. 6 is one part. How many are left?”",
        stuck="Gate: if this is not secure, run the instructional assistant pre-teach (shake 6 two-color counters, name the 2 parts) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: part, whole and number bond to 10.",
                       steps=["Point to the full ten frame: “The whole is 10.”", "Point to the red: “6 is a part.” Then the yellow: “4 is a part.”", "Show the part-whole model: 10 on top, 6 and 4 below.", "Say: “6 and 4 are a number bond to 10.”"],
                       tools=[TFR(6, 4), PW(6, 4)],
                       point="Two parts that make a whole of 10 are a number bond to 10. The full frame shows why: every square is used, so the 2 parts are 10.",
                       ell="Pre-teach 3 words only: part, whole, number bond to 10. Say each word, students repeat, point to the picture.",
                       student="“___ and ___ are a number bond to 10.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a real ten frame with two-color counters before any number sentence. Keep it on the desk.",
                       watch="Calling 6 the whole. Response: “The whole is all of it: the full frame, 10.”")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the 2 colors in a tower of 10.",
        steps=["Count the red: 4.", "Count the green: 6.", "Say: “4 and 6 make 10.”", "Write 4 + 6 = 10."], tools=[CTR(4, 6), PW(4, 6)],
        point="A tower of 10 cubes in 2 colors shows 2 parts of 10.", say="“4 red. 6 green. 10 altogether. The tower is still 10 long, so 4 and 6 make 10.”",
        student="“4 and 6 are a number bond to 10.”",
        ell="Point to each color before you say the number; students echo.", tier2="Students build the same tower with real cubes.",
        watch="Counting the whole tower and saying only 10. Response: “Yes, 10 is the whole. Now tell me the 2 parts.”"),
    _gd(intro="In this problem we write 2 facts for one ten frame.",
        steps=["Count the red: 7. Count the yellow: 3.", "Write 7 + 3 = 10.", "Turn the frame round: yellow first.", "Write 3 + 7 = 10."], tools=[TFR(7, 3), PW(7, 3)],
        point="The parts can swap. It is the same bond.", say="“If 7 + 3 = 10, what else do we know? Same 2 parts, same whole.”", student="“7 + 3 = 10, and 3 + 7 = 10.”",
        watch="Thinking 3 + 7 is a new bond. Response: turn the frame round. “Same 2 parts. Same bond.”", ell="Teach “swap”: cross your arms. Students swap and say “3 + 7 = 10.”",
        tier2="Students turn their own real ten frame round and read it again."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we find the bond to 10 on a ten frame.",
        steps=["Count the red: 1.", "Count the yellow: 9.", "The frame is full: 10.", "Write 1 + 9 = 10."], tools=[TFR(1, 9), PW(1, 9)],
        point="Read the bond off the ten frame.", say="“How many red? How many yellow? How many altogether?”", ell="Partners say the stem together, then one alone.",
        watch="Counting 9 yellow as 8. Response: “Touch each counter once as you count.”",
        tier2="Use the full frame: “One red. The rest is yellow.” Touch and count the yellow to check."),
    _gd(intro="In this problem we find the missing part of 10.",
        steps=["The whole is 10. One part is 2.", "Count the empty squares: 8.", "Write 2 + 8 = 10."], tools=[TFR(2), PW(2, "?", 8)],
        point="Find the missing part: the empty squares are the other part.", say="“The whole is 10. One part is 2. How many more to make 10?”", tier2="Cover the red counters so only the empty squares show.",
        watch="Writing 10 as the part. Response: “Which is the whole? Which are the parts?”", ell="Teach “empty” (point to a gap). Frame: “2 and ___ make 10.”"),
    _gd(intro="In this problem we check 10 red and 0 yellow.",
        steps=["Count the red: 10.", "Count the yellow: 0.", "The frame is full. Circle yes.", "Write 10 + 0 = 10."], tools=[TFR(10), PW(10, 0)],
        point="Zero is a part: 10 + 0 = 10.", say="“10 red, 0 yellow. Is the frame full?”", student="“10 and 0 are a number bond to 10.”",
        watch="Saying no because there is no yellow. Response: “Is the frame full? 0 yellow is still a part.”",
        ell="Show an empty hand: “zero, none.” Frame: “10 and 0 make 10.”", tier2="Forced choice: “Is the frame full? Yes or no?” Then “How many yellow? 0.”"),
    _gd(intro="In this problem we find the empty swings.",
        steps=["There are 10 swings: the whole.", "5 children sit: one part.", "Count the empty squares: 5.", "Write 5."], tools=[BAR(5, 5), TFR(5)],
        point="Use a bond to 10 to solve a story.", say="“10 swings. 5 children. How many swings are empty?”", tier2="Act it out with 10 chairs.",
        ell="Point to the bar and say “swings”, students repeat.",
        stuck="Fill the ten frame with 5 counters and count the empty squares.", watch="Answering 10 or 15. Response: “There are 10 swings. 5 are used. How many are empty?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we find the bond to 10.", tools=[TFR(9, 1), PW(9, 1)],
        point="Read the bond off the ten frame.", tier2="Put real counters on the printed frame.", steps=["Count the red: 9.", "Count the yellow: 1.", "The frame is full: 10.", "Write 9 + 1 = 10."],
        tell="“Count each color. The frame is full, so the whole is 10.”", ell="Point to red, then yellow. Frame: “9 and 1 are a number bond to 10.”",
        watch="Writing 9 + 1 = 9. Response: “Is the frame full? The whole is always 10 today.”"),
    _gd(intro="In this problem we find the bond to 10 with 0 red.", tools=[TFR(10), PW(0, 10)],
        point="Zero is a part: 0 red and 10 yellow.", watch="Writing 10 + 10, or “no bond”. Response: “How many red? 0. How many yellow? 10.”",
        steps=["Count the red: 0.", "Count the yellow: 10.", "Write 0 + 10 = 10."],
        tell="“No red is 0. Write 0 first.”", ell="Show an empty hand: “zero, none.” Frame: “0 and 10 make 10.”", tier2="Point to the red counters: “How many? None. That is 0.”"),
    _gd(intro="In this problem we find the missing part of 10.", tools=[TFR(5), PW(5, "?", 5)],
        point="Part-whole: find the missing part.", watch="Writing 10 in the part circle. Response: “10 is the whole. Count the empty squares.”",
        steps=["The whole is 10.", "One part is 5: the red row.", "Count the empty squares: 5.", "Write 5 + 5 = 10."],
        tell="“Count the empty squares. That is the missing part.”", ell="Point to the empty squares and say “empty”. Frame: “5 and ___ make 10.”",
        tier2="Put counters in the empty squares one at a time and count them."),
    _gd(intro="In this problem we complete a bar model. The whole is 10.", tools=[BAR(7, 3), TFR(7)],
        point="★★ Bar model: the whole is on top, the parts are below.", watch="Writing 17 (adding 10 and 7). Response: “10 is the whole. Count only the empty squares.”",
        tier2="Put a finger on each empty square and count.",
        steps=["The bar has 10 squares.", "7 are filled.", "Count the empty squares: 3.", "Write 7 + 3 = 10."], tell="“The bar is 10 long. Count the empty part.”",
        ell="Run your finger along the whole bar: “whole, 10.” Then the filled part: “part, 7.”"),
    _gd(intro="In this problem 6 cubes and a ten rod. How many more cubes make 10?", tools=[{"k": "bundles", "tens": 1, "ones": 6}, TFR(6), PW(6, "?", 4)],
        point="★★ A ten rod is 10 cubes. 6 cubes and 4 more make a ten rod (the assessment's cubes + ___ = ten rod format).", watch="Writing 10 or 16. Response: “How many more cubes to make the rod?”",
        steps=["Count the cubes: 6.", "The rod is 10.", "Count on from 6 to 10: 7, 8, 9, 10.", "Write 4."],
        tell="“Line the cubes up next to the rod. Count the gap.”", ell="Frame: “6 and 4 make 10.” Hold up 6 fingers, then show the last 4.", tier2="Put 6 real cubes beside a ten rod; add cubes one at a time."),
    _gd(intro="In this problem we share 10 candies. Sam has 4.", tools=[{"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}, CTR(10)],
        point="★★ Story: Sam has 4, Mo has the rest.", ell="Read the story aloud twice. Point to Sam's part, then Mo's part.", tier2="Share 10 real cubes: 4 to Sam, the rest to Mo.",
        reveals="Can use a bond to 10 in a story.",
        steps=["There are 10 candies: the whole.", "Cross out 4 for Sam.", "Count the rest: 6.", "Write 6."], tell="“The rest means all the others. Cross out Sam's candies first.”",
        watch="Writing 4 (Sam's part) or 14. Response: “4 are Sam's. Count the candies left for Mo.”"),
    _gd(intro="In this problem we check Tiny. Tiny says 5 + 4 = 10.", tools=[TFR(5, 4), PW(5, "?", 5)],
        point="★★★ Check the parts make 10: a bond to 10 fills the frame.", student="“Tiny is wrong. The frame is not full. 5 + 5 = 10.”", reveals="Checks against the whole. Skip if overloaded.",
        steps=["Count the red: 5.", "Count the yellow: 4.", "Is the frame full? No, 1 is empty.", "Circle no. Write 5 + 5 = 10."], tell="“Look for empty squares. A bond to 10 fills the frame.”",
        ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The frame is not full.”", tier2="Put real counters on: is there a gap?",
        watch="Agreeing with Tiny without checking the gap. Response: “Point to the empty square. Is it 10?”"),
    _gd(intro="In this problem we make 2 bonds to 10 of our own.", tools=[TFR(0), CTR(10)],
        point="★★★ Make your own bonds to 10.", tier2="Use two-color counters on the frames, then color.", reveals="Can make more than one bond. Skip if overloaded.",
        steps=["Color some squares red.", "Color the rest yellow. The frame is full.", "Write your bond.", "Make a different bond on frame 2."],
        tell="“Fill every square. Make your 2 frames different.”", ell="Partners say their bonds: “___ and ___ make 10.”",
        watch="Leaving an empty square, or making the same bond twice. Response: “Is it full? Can you make a different one?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we find the other part. The whole is 10.", steps=["The whole is 10.", "One part is 3.", "Find the other part: 7.", "Write 3 + 7 = 10."],
        tools=[PW(3, "?", 7), TFR(3)],
        point="The whole is 10, one part is 3: find the other part.", reveals="Finds the missing part to 10 (7). Students who write 13 or 10 need tomorrow's pre-teach.",
        ell="Read the question aloud and point to the whole and the part.", tier2="Read aloud; allow a ten frame and counters.",
        watch="Writing 13 (adding) or 10. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check: are 8 and 2 a bond to 10?", steps=["Count the red: 8.", "Count the yellow: 2.", "Is the frame full? Yes.", "Circle true."],
        tools=[TFR(8, 2), PW(8, 2)],
        point="Recognize a bond to 10: the frame is full.", reveals="Recognizes and justifies a bond: True, 8 + 2 = 10.",
        ell="Teach “true” (thumbs up) and “false” (thumbs down) before they start. Read the question aloud.", tier2="Read aloud; let them touch-count the frame.",
        watch="Circling False. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
# when: last week / last month / last term (or an earlier grade) / fluency. K W12: last week W11 (part-whole, bonds within 10),
# last month W08 (1 more, 1 less), last term W07 (compare numbers to 20).
L["warm_domains"] = ["Number", "Compare", "1 more", "Shape"]
L["warm4"] = [
    dict(q=f'How many dots?<div class="vis">{svg.dots(6, per_row=3, r=16, gap=44)}</div>', a="6", slide="How many dots?", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the <b>greater</b> number.{choices([12, 17])}', a="17", slide="Circle the greater number: 12 or 17.", strand="Compare", when="last term", calc=False),
    dict(q=f'Write <b>1 more</b> than 46.<div class="vis">{_trk([44, 45, 46, None])}</div>', a="47", slide="Write 1 more than 46.", strand="1 more", when="last month", calc=False),
    dict(q=f'Circle the <b>triangle</b>.<div class="vis">{wshapes("circle", "tri", "square")}</div>', a="the triangle (2nd shape)", slide="Circle the triangle.", strand="Shape", when="last term", calc=False),
]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]          # old 4-row form, for the PowerPoint builder
L["student_intro"] = "In this lesson we will find 2 parts that make 10. We will write number bonds to 10."

# ---------- Visual / concrete support cards + warm-up wording and tools (QA qw1, 26 Nov additions) ----------
# The notes are plain _gd strings, so each card (_gd(support=...) alone) is added at the end of its note.
def _S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def _B(a, find=None, ideas=None):
    """support card for the bond a + (10 - a) = 10; find = 'part' when the other part is unknown."""
    b = 10 - a
    conc = [f"Put {a} red counters on a ten frame.", f"Fill the empty squares with yellow: {b}.", f"The frame is full: {a} and {b} make 10."]
    if find:
        conc = [f"Put {a} red counters on a ten frame.", f"Count the empty squares: {b}.", f"Fill them with yellow to check: the frame is full."]
    vis = [f"Draw a ten frame. Color {a} squares red.", f"Color the empty squares yellow and count them: {b}.", f"Write {a} + {b} = 10."]
    return _S(conc, vis, f"“{a} and {b} are a number bond to 10.”", [TFR(a, b) if not find else TFR(a), PW(a, "?", b)], ideas)


_cards = {
    "prereq": [_S(["Put 1 counter in each square of a ten frame.", "Count as you place them: 1 to 10."], ["Cross off each counter as you count."],
                  "“A full ten frame is 10.”", [TFR(10)]),
               _S(["Put 3 red and 2 yellow counters on a ten frame.", "Count them all: 5."], ["Draw 3 red dots and 2 yellow dots.", "Count all the dots: 5."],
                  "“3 and 2 make 5 altogether.”", [TFR(3, 2), {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}]),
               _S(["Put 8 counters on the whole circle of a part-whole mat.", "Move 6 to one part, the rest to the other part.", "Count the other part: 2."],
                  ["Draw 6 dots. Count on to 8, drawing 2 more.", "The 2 new dots are the other part."], "“6 and 2 make 8.”",
                  [{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}, {"k": "tenframe", "count": 6}])],
    "ido": [_S(["Build a tower of 10 cubes: 4 red, 6 green.", "Count the red: 4. Count the green: 6.", "The tower is 10."], ["Draw the tower: 4 red squares, 6 green.", "Write 4 + 6 = 10."],
               "“4 and 6 are a number bond to 10.”", [{"k": "counters", "n": 10, "rows": 5}, PW(4, 6)]),
            _B(7, ideas="Turn the ten frame round: 3 yellow first, then 7 red. 3 + 7 = 10. Same bond.")],
    "wedo": [_B(1), _B(2, "part"),
             _S(["Fill a ten frame with 10 red counters.", "How many yellow? None: 0.", "10 and 0 make 10."], ["Draw a full red ten frame.", "Write 10 + 0 = 10."],
                "“Zero is a part too: 10 and 0 make 10.”", [TFR(10), PW(10, 0)]),
             _S(["Put 10 chairs in a row as swings.", "5 students sit down.", "Count the empty chairs: 5."], ["Color 5 squares of the bar.", "Count the empty squares: 5."],
                "“5 and 5 make 10.”", [BAR(5, 5), TFR(5)])],
    "youdo": [_B(9), _S(["Fill a ten frame with 10 yellow counters.", "How many red? None: 0."], ["Write 0 for red and 10 for yellow.", "Write 0 + 10 = 10."],
                        "“0 and 10 make 10.”", [TFR(0, 10), PW(0, 10)]),
              _B(5, "part"), _B(7, "part", ideas="Run a finger along the bar: 7 filled, then count the empty part."),
              _S(["Put 6 cubes beside a ten rod.", "Add cubes one at a time until they are as long as the rod: 7, 8, 9, 10.", "You added 4."],
                 ["Draw 6 cubes and a rod of 10.", "Draw more cubes until they match the rod. Count the new ones: 4."], "“6 and 4 make 10.”",
                 [{"k": "bundles", "tens": 1, "ones": 6}, PW(6, "?", 4)]),
              _S(["Put 10 counters for the candies.", "Give Sam 4. Give Mo the rest.", "Count Mo's: 6."], ["Cross out 4 candies for Sam.", "Count the candies left: 6."],
                 "“4 and 6 make 10. Mo has 6.”", [{"k": "partwhole", "whole": 10, "parts": [4, "?"], "answer": 6}, CTR(10)]),
              _S(["Put 5 red and 4 yellow counters on a ten frame.", "Is the frame full? No: 1 square is empty.", "5 + 4 = 9, not 10. 5 + 5 = 10."],
                 ["Count the empty squares in the picture: 1.", "Write 5 + 5 = 10."], "“A bond to 10 fills the frame.”", [TFR(5, 4), PW(5, "?", 5)]),
              _S(["Fill a ten frame with red and yellow counters.", "Count each color and say the bond.", "Change 1 counter and say a new bond."],
                 ["Color one frame 3 red, 7 yellow.", "Color the other 5 red, 5 yellow.", "Write the 2 bonds."], "“Any 2 parts that fill the frame make 10.”",
                 [TFR(3, 7), TFR(5, 5)])],
    "exit": [_B(3, "part"), _S(["Put 8 red and 2 yellow counters on a ten frame.", "Is it full? Yes: True."], ["Count the empty squares: 0.", "8 + 2 = 10."],
                               "“8 and 2 are a bond to 10.”", [TFR(8, 2), PW(8, 2)])],
}
for _sec, _lst in _cards.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _c in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_c)

L["warm4_guides"] = [
    _gd(intro="How many dots?", steps=["Look at the 2 rows of 3.", "Touch each dot once.", "Write 6."], point="The last number we say tells how many. 3 and 3 is 6.",
        ell="Frame: “There are 6 dots.”", tier2="Put a counter on each dot.", watch="Counting a dot twice. Response: “Touch each one once.”",
        tools=[{"k": "dotcards", "n": 6, "layout": "dice"}],
        support=_S(["Put 6 counters in 2 rows of 3.", "Move each one as you count it."], ["Cross off each dot as you count it."], "“3 and 3 more: 6.”",
                   [{"k": "counters", "n": 6, "rows": 3}])),
    _gd(intro="Which number is greater: 12 or 17?", steps=["Find 12 and 17 on a number track.", "17 comes later.", "Circle 17."],
        point="The number that comes later when we count is greater.", ell="Frame: “17 is greater than 12.”", tier2="Build both with cube towers.",
        watch="Circling 12. Response: “Which comes later when we count?”", tools=[{"k": "compare", "a": 12, "b": 17}, {"k": "numbertrack", "from": 10, "to": 20}],
        support=_S(["Build towers of 12 and 17 cubes.", "Stand them side by side: 17 is taller."], ["Find 12 and 17 on a number track.", "17 is further along."],
                   "“17 comes after 12, so 17 is greater.”", [{"k": "compare", "a": 12, "b": 17}])),
    _gd(intro="What is 1 more than 46?", steps=["Find 46 on the track.", "Step to the next number.", "Write 47."], point="1 more is the next number when we count.",
        ell="Frame: “1 more than 46 is 47.”", tier2="Point along a hundred square.", watch="Writing 45. Response: “More: go forwards.”",
        tools=[{"k": "numbertrack", "from": 44, "to": 47, "hide": [47], "marker": 46}],
        support=_S(["Lay 4 bundles of 10 straws and 6 straws: 46.", "Add 1 straw: 47."], ["On a hundred square, go to 46 and step 1 forwards: 47."],
                   "“1 more than 46 is 47.”", [{"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "window": [41, 50]}])),
    _gd(intro="Find the triangle.", steps=["Look at each shape.", "Count the sides: 3.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Hold a real triangle block.", watch="Circling the square. Response: “Count the sides.”",
        tools=[{"k": "shapes2d", "shapes": ["circle", "triangle", "square"]}],
        support=_S(["Feel a triangle, a circle and a square block.", "Count the sides of each."], ["Trace the triangle. Number its sides 1, 2, 3."],
                   "“A triangle has 3 sides.”", [{"k": "shapes2d", "shape": "triangle", "show": ["sides"]}])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Bonds to 10: the ten frame in two colours (the lesson's model: a full frame is 10; the empty squares are the missing
# part) first; the part-whole model of 10 second; then fingers (10 fingers, a up) or the rekenrek (a beads across, the
# rest still to come) as the third view. Missing part: the frame shows only the known part.
from lessons import set_best, set_support_tools  # noqa: E402
TF = lambda a, b=None: dict({"k": "tenframe", "count": a, "frames": 1}, **({"count2": b} if b else {}))
PW = lambda a, b: {"k": "partwhole", "whole": 10, "parts": [a, b]}
PQ = lambda a, ans: {"k": "partwhole", "whole": 10, "parts": [a, "?"], "answer": ans}
FG = lambda a: {"k": "fingers", "n": a}
RK = lambda a: {"k": "rekenrek", "beads": 20, "show": a}
PM = lambda a, b, **k: dict({"k": "partmat", "whole": 10, "parts": [a, b], "start": "whole"}, **k)
set_best(L, {
    "warm": [
        [{"k": "dotcards", "n": 6, "layout": "dice"}, {"k": "flashdots", "n": 6, "style": "dice", "seconds": 2}, {"k": "counters", "n": 6, "rows": 3}],
        [{"k": "compare", "a": 12, "b": 17}, {"k": "cube", "towers": [12, 17]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 17}],
        [{"k": "numbertrack", "from": 44, "to": 48, "hide": [47], "marker": 46}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "window": [41, 50], "shade": [46]}],
        [{"k": "shapes2d", "shapes": ["circle", "triangle", "square"], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
    ],
    "prereq": [
        [TF(10), {"k": "countmat", "n": 10, "kind": "cube", "layout": "array"}, FG(10)],
        [TF(3, 2), {"k": "partwhole", "whole": "?", "parts": [3, 2], "answer": 5}, {"k": "dotcards", "n": 5, "layout": "dice", "parts": [3, 2]}],
        [{"k": "partwhole", "whole": 8, "parts": [6, "?"], "answer": 2}, {"k": "partmat", "whole": 8, "parts": [6, 2], "start": "whole", "hide": "part"}, TF(6)],
    ],
    "ido": [
        [{"k": "cube", "towers": [4, 6]}, TF(4, 6), PW(4, 6)],
        [TF(7, 3), PW(7, 3), FG(10)],
    ],
    "wedo": [
        [TF(1, 9), PW(1, 9), FG(10)],
        [TF(2), PQ(2, 8), RK(2)],
        [TF(10), PW(10, 0), FG(10)],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, "?"], "answer": 5}, TF(5), {"k": "storymat", "scene": "park", "item": "child", "start": 10, "change": 5, "action": "leave", "show": "sentence", "answer": 5}],
    ],
    "youdo": [
        [TF(9, 1), PW(9, 1), FG(10)],
        [TF(10), PW(0, 10), FG(10)],
        [TF(5), PQ(5, 5), FG(5)],
        [{"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [7, "?"], "answer": 3}, TF(7), PQ(7, 3)],
        [{"k": "cube", "towers": [10, 6]}, TF(6), PQ(6, 4)],
        [PQ(4, 6), PM(4, 6, hide="part"), TF(4)],
        [TF(5, 4), PQ(5, 5), {"k": "equationbalance", "left": "5 + 4", "right": "10", "show": "cubes"}],
        [TF(3, 7), TF(5, 5), PW(3, 7)],
    ],
    "exit": [
        [PQ(3, 7), TF(3), FG(3)],
        [TF(8, 2), PW(8, 2), RK(8)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 6, "rows": 3}, {"k": "dotcards", "n": 6, "layout": "dice"}),
        ({"k": "cube", "towers": [12, 17]}, {"k": "numbertrack", "from": 10, "to": 20, "marker": 12}),
        ({"k": "bundles", "tens": 4, "ones": 6}, {"k": "hundred", "window": [41, 50], "shade": [46, 47]}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
    ],
    "prereq": [(TF(10), {"k": "counters", "n": 10, "rows": 5}),
               (TF(3, 2), {"k": "dotcards", "n": 5, "layout": "line", "parts": [3, 2]}),
               ({"k": "partmat", "whole": 8, "parts": [6, 2], "start": "whole"}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[6, 7, ""], [7, 8, ""]]})],
    "ido": [({"k": "cube", "towers": [4, 6]}, PW(4, 6)), (TF(7, 3), TF(7, 3))],
    "wedo": [(TF(1, 9), TF(1, 9)), (TF(2), TF(2, 8)), (TF(10), TF(10)),
             ({"k": "storymat", "scene": "park", "item": "child", "start": 10, "change": 5, "action": "leave"}, {"k": "barmodel", "mode": "partwhole", "whole": 10, "parts": [5, 5]})],
    "youdo": [(TF(9), TF(9, 1)), (TF(10), PW(0, 10)), (TF(5), TF(5, 5)), (TF(7), TF(7, 3)),
              ({"k": "cube", "towers": [10, 6]}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "ten rod", "len": 10, "color": "blue"}, {"name": "cubes", "len": 6, "color": "red"}], "unit": "cubes", "units": True}),
              (PM(4, 6), PW(4, 6)), (TF(5, 4), TF(5, 5)), (TF(3, 7), [TF(3, 7), TF(5, 5)])],
    "exit": [(TF(3), TF(3, 7)), (TF(8, 2), TF(8, 2))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many dots with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'dotcards', 'n': 6, 'layout': 'dice'}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[12, 17], answer=17, correct_when='Points to or taps 17: 17', tool={'k': 'compare', 'a': 12, 'b': 17}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[46, 47, 48], answer=47, correct_when='Shows the 47 card: 47', tool={'k': 'numbertrack', 'from': 44, 'to': 48, 'hide': [47], 'marker': 46}),
        dict(mode='point', prompt='Point to the triangle.', at=2, correct_when='Points to the triangle (2nd shape)', tool={'k': 'shapes2d', 'shapes': ['circle', 'triangle', 'square'], 'show': ['sides']}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'tenframe', 'count': 3, 'frames': 1, 'count2': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'partwhole', 'whole': 8, 'parts': [6, '?'], 'answer': 2}),
    ],
    "ido": [
        dict(mode='say', prompt='Say the answer.', frame='4 and 6 make ___.', correct_when='Says it (or points while the adult says it): 4 and 6 make 10. 4 + 6 = 10', tool={'k': 'cube', 'towers': [4, 6]}),
        dict(mode='say', prompt='Say the number sentence.', frame='7 + 3 = 10 and 3 + 7 = ___', correct_when='Says it (or points while the adult says it): 7 + 3 = 10 and 3 + 7 = 10', tool={'k': 'tenframe', 'count': 7, 'frames': 1, 'count2': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 1 + 9 = 10', tool={'k': 'tenframe', 'count': 1, 'frames': 1, 'count2': 9}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8. 2 + 8 = 10', tool={'k': 'tenframe', 'count': 2, 'frames': 1}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it a bond to 10?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): Yes. 10 + 0 = 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show how many swings with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5 swings. 5 + 5 = 10', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [5, '?'], 'answer': 5}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 9 + 1 = 10', tool={'k': 'tenframe', 'count': 9, 'frames': 1, 'count2': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 0 + 10 = 10', tool={'k': 'tenframe', 'count': 10, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5. 5 + 5 = 10', tool={'k': 'tenframe', 'count': 5, 'frames': 1}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. 7 + 3 = 10', tool={'k': 'barmodel', 'mode': 'partwhole', 'whole': 10, 'parts': [7, '?'], 'answer': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. 6 + 4 = 10', tool={'k': 'cube', 'towers': [10, 6]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many candies with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 candies. 4 + 6 = 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [4, '?'], 'answer': 6}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Tiny right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The frame is not full. 5 + 5 = 10', tool={'k': 'tenframe', 'count': 5, 'frames': 1, 'count2': 4}),
        dict(mode='build', prompt='Use counters on the ten frame to show 2 ways to make 10.', correct_when='Builds it: Any 2 bonds, for example 3 + 7 = 10 and 5 + 5 = 10', tool={'k': 'tenframe', 'count': 3, 'frames': 1, 'count2': 7}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7. 3 + 7 = 10', tool={'k': 'partwhole', 'whole': 10, 'parts': [3, '?'], 'answer': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True. 8 + 2 = 10, the frame is full', tool={'k': 'tenframe', 'count': 8, 'frames': 1, 'count2': 2}),
    ],
})
