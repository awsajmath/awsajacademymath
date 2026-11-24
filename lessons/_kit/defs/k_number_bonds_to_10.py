"""Kindergarten · Number bonds to 10.
Sources: WRM Y1 Autumn Block 2 Step 7 teaching slides, worksheet, TA pre-teach and TA worksheet, true or false,
and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: two-colour ten frames, cube towers,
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
    """two-colour ten frame: a red counters, then b yellow counters, the rest empty."""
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

L = dict(
    id="K_Number_bonds_to_10", warm_h=30, check_h=48,
    tools=["tenframe", "counters", "cube", "dots"],
    grade="Kindergarten",
    title="Number bonds to 10",
    ican="I can find two parts that make 10.",
    ccss="K.OA.A.4",
    wrm="WRM Year 1 · Autumn Block 2 · Step 7",
    warm_domains=["Order", "Compare", "Shape", "Length"],
    warm=[
        dict(low=dict(q=f'What comes next?<p class="big">1, 2, 3, {SBOX}</p>', a="4", slide="1, 2, 3, ___"),
             high=dict(q=f'Count back.<p class="big">12, 11, 10, {SBOX}</p>', a="9", slide="12, 11, 10, ___")),
        dict(low=dict(q=f'Circle the <b>bigger</b> number.{choices([3, 7])}', a="7", slide="Which is bigger: 3 or 7?"),
             high=dict(q=f'Circle the <b>smallest</b> number.{choices([9, 4, 6])}', a="4", slide="Which is smallest: 9, 4 or 6?")),
        dict(low=dict(q=f'Circle the <b>circle</b>.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the circle (2nd shape)", slide="Circle the circle."),
             high=dict(q=f'Circle the <b>2</b> triangles.<div class="vis">{wshapes("tri_down", "circle", "tri")}</div>', a="the 1st and 3rd shapes", slide="Circle the 2 triangles.")),
        dict(low=dict(q=f'Circle the <b>shorter</b> pencil.<div class="vis">{wpencils(190, 110)}</div>', a="the bottom pencil", slide="Circle the shorter pencil."),
             high=dict(q=f'Circle the <b>2</b> lines that are the same length.<div class="vis">{wlines(150, 150, 210)}</div>', a="the top and middle lines", slide="Circle the 2 lines that are the same length.")),
    ],
    prereq=[
        dict(q=f'How many?<div class="vis">{tf2(10)}</div><p class="big">{SBOX}</p>', a="10", slide="Fill the ten frame. How many?"),
        dict(q=f'How many <b>altogether</b>?<div class="vis">{tf2(3, 2)}</div><p class="big">{SBOX}</p>', a="5", slide="3 red and 2 yellow. How many altogether?"),
        dict(q=f'Find the part.<div class="vis">{svg.part_whole(8, [6, None], r=26)}</div>', a="2", slide="The whole is 8. One part is 6. What is the other part?"),
    ],
    intro=dict(
        vocab=[("part", "some of it"), ("whole", "all of it"), ("number bond to 10", "2 parts that make 10")],
        svg=svg.side_by_side(tf2(6, 4, cell=72), pw(10, [6, 4]), gap=40),
        rule="Fill the ten frame. The 2 colours are the 2 parts. The 2 parts make 10.",
        stem="___ and ___ are a number bond to 10.",
    ),
    ido=[
        dict(prompt="Build a tower of 10.", svg=tower(4, 6),
             work=f'<p class="frame">{SBOX} red. {SBOX} green.</p>' + STEM,
             a="4 red, 6 green. 4 and 6 make 10.",
             notes="DO: Build a tower of 10 cubes: 4 red, 6 green. Touch and count the red, then the green. SAY: '4 red. 6 green. 10 altogether. 4 and 6 are a number bond to 10.'"),
        dict(prompt="What bond to 10 can you see?", svg=tf2(8, 2, write=True), work=bond(), a="8 + 2 = 10",
             notes="DO: Count the red: 8. Count the yellow: 2. SAY: 'The frame is full. The whole is 10. 8 and 2 are a number bond to 10.' Write 8 + 2 = 10. Say '= 10' every time."),
        dict(prompt="Write 2 facts.", svg=tf2(7, 3, write=True), work=bond() + bond(), a="7 + 3 = 10 and 3 + 7 = 10",
             notes="THINK ALOUD: '7 red and 3 yellow: 7 + 3 = 10.' Turn the frame round. 'Now 3 yellow first: 3 + 7 = 10. Same 2 parts. Same bond.'"),
    ],
    wedo=[
        dict(prompt="What bond to 10 can you see?", svg=tf2(1, 9, write=True), work=bond(), a="1 + 9 = 10",
             notes="ASK: 'How many red? How many yellow? How many altogether?' Partners say: '1 and 9 are a number bond to 10.'"),
        dict(prompt="How many more to make 10?", svg=svg.side_by_side(tf2(2, 0, cell=72), pw(10, [2, None]), gap=30),
             work=bond(2), a="8. 2 + 8 = 10",
             notes="ASK: 'The whole is 10. One part is 2. How many empty squares?' Count the empty squares: 8. Write 8 in the part-whole and 2 + 8 = 10."),
        dict(prompt="10 red. 0 yellow. Is it a bond to 10?", svg=tf2(10, 0, write=True), work=yes_no() + bond(), a="Yes. 10 + 0 = 10",
             notes="ASK: 'Is the frame full? Yes. 10 red and 0 yellow. 10 and 0 are a number bond to 10.' Zero is a part too."),
        dict(prompt="10 swings. 5 children. How many more children can swing?", svg=bar10(5),
             work=f'<p class="frame">{BOX} more children</p>', a="5 more children. 5 + 5 = 10",
             notes="Act it out: 10 chairs as swings, 5 students sit. ASK: 'How many swings are empty?' Count the empty squares: 5."),
    ],
    youdo=[
        dict(stars=1, prompt="What bond to 10 can you see?", svg=tf2(9, 1, write=True), work=bond(), a="9 + 1 = 10"),
        dict(stars=1, prompt="What bond to 10 can you see?", svg=tf2(0, 10, write=True), work=bond(), a="0 + 10 = 10"),
        dict(stars=1, prompt="Find the missing part.", svg=svg.side_by_side(tf2(5, 0, cell=72), pw(10, [5, None]), gap=30),
             work=bond(5), a="5. 5 + 5 = 10"),
        dict(stars=2, prompt="Complete the bar model.", svg=bar10(7), work=bond(7), a="3. 7 + 3 = 10"),
        dict(stars=2, prompt="Complete the bar model.", svg=bar10(8), work=bond(8), a="2. 8 + 2 = 10"),
        dict(stars=2, prompt="10 sweets. Sam has 4. Mo has the rest. How many does Mo have?", svg=sweets_grid(),
             work=f'<p class="frame">Mo has {BOX} sweets.</p>', a="6 sweets. 4 + 6 = 10"),
        dict(stars=3, prompt="Tiny says 5 + 4 = 10. Is Tiny right?", svg=tf2(5, 4, write=True),
             work=yes_no() + bond(5), a="No. The frame is not full. 5 + 5 = 10"),
        dict(stars=3, prompt="Colour 2 ways to make 10.", svg=svg.stack(tf2(0), tf2(0), gap=16).replace('<svg ', '<svg data-write="1" ', 1),
             work=bond() + bond(), a="Any 2 bonds, e.g. 3 + 7 = 10 and 5 + 5 = 10"),
    ],
    exit=[
        dict(wide=True, prompt="The whole is 10. One part is 3. Find the other part.", svg=pw(10, [3, None]),
             work=f'<p class="frame">3 and {SBOX} make 10.</p>' + bond(3), a="7. 3 + 7 = 10"),
        dict(wide=True, prompt="6 and 4 are a bond to 10. True or false?", svg=tf2(6, 4),
             work='<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>', a="True. 6 + 4 = 10, the frame is full"),
    ],
)

# ---------- Guide D (Y1 Aut B2 Step 7), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Autumn · Block 2 · Step 7 · Number bonds to 10"
L["guide_url"] = "https://drive.google.com/file/d/1h9XIKmQslrVqxCARgSexEf0fL1mQP8bT/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Two parts that fill a ten frame make 10: “___ and ___ are a number bond to 10” and “___ + ___ = 10.”</p>
<div class="dnm"><b>Do not miss:</b> the whole is always 10. The parts can swap (8 + 2 and 2 + 8 are the same bond). Zero is a part too: 10 + 0 = 10.</div>
<h4>Key model</h4><p>Ten frame filled to 10 with two colours, then the part-whole model (whole 10), then the bar model.</p>
<h4>Avoid</h4><p>Chanting the bonds without the ten frame. Bonds within 20 and subtraction facts are later steps.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: order, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count to 10: a full ten frame is 10.</li><li>Altogether: 3 red and 2 yellow is 5.</li><li>Bonds within 10: the whole is 8, one part is 6, the other part is 2.</li></ul>
<div class="dnm"><b>Gate:</b> if bonds within 10 are not secure, stay there. Run the TA pre-teach first: shake 6 two-colour counters, name the 2 parts, fill a part-whole model.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>part</b> = some of it</li><li><b>whole</b> = all of it</li><li><b>number bond to 10</b> = 2 parts that make 10</li></ul>
<h4>Teacher words</h4><ul><li>“What bond to 10 can you see?”</li><li>“How many red? How many yellow? How many altogether?”</li><li>“The whole is 10. What is the missing part?”</li><li>“If 8 and 2 make 10, what else do we know?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Rehearse the stem: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Fill the ten frame (or a tower) to 10 with two colours.</li><li>Count each colour.</li><li>Say “___ and ___ are a number bond to 10.”</li><li>Write ___ + ___ = 10, then swap the parts.</li></ol>
<h4>Watch for</h4><ul><li><b>Writes 2 + 8 with no “= 10”:</b> “Say the whole. 2 + 8 = 10.”</li><li><b>“8 + 2 and 2 + 8 are different”:</b> turn the frame round. “Same 2 parts. Same bond.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A points to the red, then the yellow. Partner B says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>Cannot find the missing part:</b> “10 in the frame. 2 are red. Count the empty squares.”</li><li><b>Misses 10 + 0:</b> “Is the frame full? Then it is a bond to 10.”</li></ul>
<h4>If stuck</h4><p>Use 5 and 5 first, then come back to the other bonds.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep ten frames and two-colour counters on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: fill the frame, name the 2 parts, say the stem. Leave the story problem and the ★★★ questions until one bond is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The whole is 10, one part is 3: 3 and 7, 3 + 7 = 10. Shows: finds the missing part to 10.</li><li>6 and 4 are a bond to 10: True, the frame is full. Shows: recognises a bond.</li></ul>
<h4>Show call</h4><p>Show a ten frame with 2 red and 8 yellow: “What bond to 10 can you see? What else do we know?” (2 + 8 = 10 and 8 + 2 = 10)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up (one side) and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“___ and ___ are a number bond to 10.” “___ + ___ = 10.”</p><h4>Support</h4><p>Ten frames, two-colour counters and cubes on the tables. Students can put counters on the printed ten frames.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: point along a 0 to 20 number track for order; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="A full ten frame is 10.", say="“Touch and count. Is it full? How many?”", tier2="Touch each square as you count.", watch="Counting a square twice. Response: “Touch each square once. Is it full?”",
        ell="Teach “full”: hands show a full box. Frame: “It is full. It is 10.” Choral, then partner."),
    _gd(point="Altogether means both parts counted together.", say="“How many red? How many yellow? How many altogether?”", ell="Gesture “altogether”: sweep both hands round both colours.", watch="Saying only one colour (3). Response: “Count the red, then keep counting the yellow.”",
        tier2="Give real red and yellow counters to copy the frame and count all of them."),
    _gd(point="Find a missing part within 10.", say="“The whole is 8. One part is 6. What is the other part?”", tier2="Build 8 with counters, cover 6.",
        ell="Point: top circle “whole”, bottom circles “parts”. Frame: “The other part is ___.”", watch="Writing 14 (adding 8 and 6). Response: “8 is all of it. 6 is one part. How many are left?”",
        stuck="Gate: if this is not secure, run the TA pre-teach (shake 6 two-colour counters, name the 2 parts) before the main lesson."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="Two parts that make a whole of 10 are a number bond to 10.", ell="Pre-teach 3 words only: part, whole, number bond to 10. Say each word, students repeat, point to the picture.",
                       student="“___ and ___ are a number bond to 10.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: fill a real ten frame with two-colour counters before any number sentence. Keep it on the desk.")
for p, g in zip(L["ido"], [
    _gd(point="A tower of 10 cubes in 2 colours shows 2 parts of 10.", say="“4 red. 6 green. 10 altogether.”", student="“There are 4 red and 6 green. 4 and 6 are a number bond to 10.”",
        ell="Point to each colour before you say the number; students echo.", tier2="Students build the same tower with real cubes.",
        watch="Counting the whole tower and saying only 10. Response: “Yes, 10 is the whole. Now tell me the 2 parts.”"),
    _gd(point="Read the bond off the ten frame: count each colour.", say="“What bond to 10 can you see?”", student="“8 + 2 = 10.”",
        watch="Writing 8 + 2 with no “= 10”: “Say the whole. 8 + 2 = 10.”", ell="Point to = and say “is equal to”. Students read “8 plus 2 is equal to 10” chorally.",
        tier2="Cover the 2 yellow with your hand: “How many red?” Uncover: “How many yellow?”"),
    _gd(point="The parts can swap. It is the same bond.", say="“If 7 + 3 = 10, what else do we know?”", student="“7 + 3 = 10, and 3 + 7 = 10.”",
        watch="Thinking 3 + 7 is a new bond: turn the frame round. “Same 2 parts. Same bond.”", ell="Teach “swap”: cross your arms. Students swap and say “3 + 7 = 10.”",
        tier2="Students turn their own real ten frame round and read it again."),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Read the bond off the ten frame.", say="“How many red? How many yellow? How many altogether?”", ell="Partners say the stem together, then one alone.", watch="Counting 9 yellow as 8. Response: “Touch each counter once as you count.”",
        tier2="Use the full frame: “One red. The rest is yellow. 10 take 1 is 9.” Count to check."),
    _gd(point="Find the missing part: count the empty squares.", say="“The whole is 10. One part is 2. How many more to make 10?”", tier2="Cover the red counters so only the empty squares show.",
        watch="Writing 10 as the part: “Which is the whole? Which are the parts?”", ell="Teach “empty” (point to a gap) and “how many more”. Frame: “2 and ___ make 10.”"),
    _gd(point="Zero is a part: 10 + 0 = 10.", say="“10 red, 0 yellow. Is the frame full?”", student="“10 and 0 are a number bond to 10.”", watch="Saying no because there is no yellow. Response: “Is the frame full? 0 yellow is still a part.”",
        ell="Show an empty hand: “zero, none.” Frame: “10 and 0 make 10.”", tier2="Forced choice: “Is the frame full? Yes or no?” Then “How many yellow? 0.”"),
    _gd(point="Use a bond to 10 to solve a story.", say="“10 swings. 5 children. How many swings are empty?”", tier2="Act it out with 10 chairs.", ell="Point to the swing picture, say “swing”, students repeat.",
        stuck="Fill the ten frame with 5 counters and count the empty squares.", watch="Answering 10 or 15. Response: “There are 10 swings. 5 are used. How many are empty?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Read the bond off the ten frame.", tier2="Put real counters on the printed frame.", steps="1. Count the red: 9. 2. Count the yellow: 1. 3. The frame is full: 10. 4. Write 9 + 1 = 10.",
        tell="“Count each colour. The frame is full, so the whole is 10.”", ell="Point to red, then yellow. Frame: “9 and 1 are a number bond to 10.”",
        watch="Writing 9 + 1 = 9. Response: “Is the frame full? The whole is always 10 today.”"),
    _gd(point="Zero is a part: 0 red and 10 yellow.", watch="Writing 10 + 10, or “no bond”. Response: “How many red? 0. How many yellow? 10.”", steps="1. Count the red: 0. 2. Count the yellow: 10. 3. Write 0 + 10 = 10.",
        tell="“No red is 0. Write 0 first.”", ell="Show an empty hand: “zero, none.” Frame: “0 and 10 make 10.”", tier2="Point to the red counters: “How many? None. That is 0.”"),
    _gd(point="Part-whole: find the missing part.", watch="Writing 10 in the part circle. Response: “10 is the whole. Count the empty squares.”", steps="1. The whole is 10. 2. One part is 5 (the red row). 3. Count the empty squares: 5. 4. Write 5 + 5 = 10.",
        tell="“Count the empty squares. That is the missing part.”", ell="Point to the empty squares and say “empty”. Frame: “5 and ___ make 10.”",
        tier2="Put counters in the empty squares one at a time and count them."),
    _gd(point="★★ Bar model: the whole is on top.", watch="Writing 17 (adding 10 and 7). Response: “10 is the whole. Count only the empty squares.”", tier2="Put a finger on each empty square and count.",
        steps="1. The bar has 10 squares. 2. 7 are filled. 3. Count the empty squares: 3. 4. Write 7 + 3 = 10.", tell="“The bar is 10 long. Count the empty part.”",
        ell="Run your finger along the whole bar: “whole, 10.” Then the filled part: “part, 7.”"),
    _gd(point="★★ Bar model: 8 is one part. Find the other part.", watch="Writing 10 or 8. Response: “How many empty squares?”", steps="1. 8 squares are filled. 2. Count the empty squares: 2. 3. Write 8 + 2 = 10.",
        tell="“Look for the empty squares. Count them.”", ell="Frame: “8 and 2 make 10.” Hold up 8 fingers, then show the last 2.", tier2="Show 8 fingers: “How many more to make 10?”"),
    _gd(point="★★ Story: Sam has 4, Mo has the rest.", ell="Read the story aloud twice. Point to Sam's part, then Mo's part.", tier2="Share 10 real cubes: 4 to Sam, the rest to Mo.", reveals="Can use a bond to 10 in a story.",
        steps="1. There are 10 sweets: the whole. 2. Circle 4 for Sam. 3. Count the rest: 6. 4. Mo has 6. 4 + 6 = 10.", tell="“The rest means all the others. Cross off Sam's sweets first.”",
        watch="Writing 4 (Sam's part) or 14. Response: “4 are Sam's. Count the ones left for Mo.”"),
    _gd(point="★★★ Check the parts make 10.", student="“Tiny is wrong. The frame is not full. 5 + 5 = 10.”", reveals="Checks against the whole. Skip if overloaded.",
        steps="1. Count the red: 5. 2. Count the yellow: 4. 3. Is the frame full? No, 1 is empty. 4. Circle no. 5 + 5 = 10.", tell="“Look for empty squares. A bond to 10 fills the frame.”",
        ell="Thumbs up for right, thumbs down for wrong. Frame: “Tiny is wrong. The frame is not full.”", tier2="Put real counters on: is there a gap?",
        watch="Agreeing with Tiny without checking the gap. Response: “Point to the empty square. Is it 10?”"),
    _gd(point="★★★ Make your own bonds to 10.", tier2="Use two-colour counters on the frames, then colour.", reveals="Can make more than one bond. Skip if overloaded.",
        steps="1. Colour some squares red. 2. Colour the rest yellow, so the frame is full. 3. Write your bond. 4. Do it a different way on frame 2.",
        tell="“Fill every square. Make your 2 frames different.”", ell="Partners say their bonds: “___ and ___ make 10.”",
        watch="Leaving an empty square, or making the same bond twice. Response: “Is it full? Can you make a different one?”"),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="The whole is 10, one part is 3: find the other part.", reveals="Finds the missing part to 10 (7). Students who write 13 or 10 need tomorrow's pre-teach.",
        ell="Read the question aloud and point to the whole and the part.", tier2="Read aloud; allow a ten frame and counters.",
        watch="Writing 13 (adding) or 10. Note it; do not correct during the exit ticket."),
    _gd(point="Recognise a bond to 10: the frame is full.", reveals="Recognises and justifies a bond: True, 6 + 4 = 10.",
        ell="Teach “true” (thumbs up) and “false” (thumbs down) before they start. Read the question aloud.", tier2="Read aloud; let them touch-count the frame.",
        watch="Circling False because 6 and 4 are different. Note it for tomorrow."),
]): p["guide"] = g
