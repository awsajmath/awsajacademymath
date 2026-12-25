"""G1 · Count vertices on 3D shapes.
Sources: WRM Y2 Autumn Block 3 Step 10 teaching slides, worksheet, TA pre-teach and TA worksheet, answers, true or false,
and its Guide D teaching guide (Curriculum Hub). WRM counts the point of a cone as 1 vertex (answers: "A sphere has fewer
vertices than a cone"; the cone matches "fewer than 5 vertices"), and a sphere and a cylinder have 0.
Pictures: solids drawn from real 3D points (cube, rectangular prism, pyramids, prisms, including pentagonal and hexagonal prisms
drawn here), visible faces shaded, hidden edges dashed, and orange "sticker" dots on the vertices (hidden ones paler),
like Rashid's stickers on the WRM slide. Helpers here are reused by G1_Sort_3D_shapes."""
import math
import re
import svg
from lessons import BOX, SBOX, yes_no, choices, _gd
from defs._g1_shapes import (solid, pic, frame, GAP, HEX, SOLID_COL, VIEW, _poly, _proj, _shade, _pp, _mix, _F, INK)
from defs._cc_b1 import w4

STICK = "#f28c28"


def mh(s, mm, on=False):
    """keep a picture big on the sheet (min-height beats the sheet's picture cap)."""
    return s.replace("<svg ", f"<svg style=\"min-height:{mm}mm\" ", 1) if on else s


def W(s):
    return s if 'data-write' in s[:200] else s.replace('<svg ', '<svg data-write="1" ', 1)


def _prism(n, h=2.2):
    """an upright prism with an n-sided top and bottom."""
    a0 = math.pi / 2 if n % 2 else 0
    P = [(math.cos(a0 + 2 * math.pi * i / n), math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]
    V = [(x, h / 2, z) for x, z in P] + [(x, -h / 2, z) for x, z in P]
    F = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    return V, F


VIEW2 = dict(VIEW, pentprism=(-14, 24), hexprism=(-16, 24))
NAMES = dict(cube="cube", cuboid="rectangular prism", tall="rectangular prism", pyramid="square-based pyramid", tetra="triangular pyramid",
             prism="triangular prism", pentprism="pentagonal prism", hexprism="hexagonal prism", cylinder="cylinder",
             cone="cone", sphere="sphere")
VERTS = dict(cube=8, cuboid=8, tall=8, pyramid=5, tetra=4, prism=6, pentprism=10, hexprism=12, cylinder=0, cone=1, sphere=0)


def _dot(x, y, hidden=False, r=10):
    if hidden:
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{STICK}" fill-opacity="0.45" stroke="{INK}" '
                f'stroke-width="1.6" stroke-dasharray="3 3"/>')
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{STICK}" stroke="{INK}" stroke-width="2"/>'


def vsolid(kind, size=150, color="blue", dots=False, write=False, pad=16):
    """a 3D solid. dots: False, True (a sticker on every vertex, hidden ones pale) or 'visible' (only the ones we see).
    Polyhedra: cube, rectangular prism, tall, pyramid, tetra, prism, pentprism, hexprism. Curved: cylinder, cone, sphere."""
    base = SOLID_COL.get(color, color)
    if kind in ("cylinder", "cone", "sphere"):
        s = solid(kind, size, color, pad=pad)
        if dots and kind == "cone":
            s = s.replace('</svg>', _dot(pad + size * 0.42, pad) + '</svg>')
        return W(s) if write else s
    if kind in ("pentprism", "hexprism"):
        V, F = _prism(5 if kind == "pentprism" else 6)
    else:
        V, F = _poly(kind)
    yaw, pitch = VIEW2[kind]
    cen = [sum(v[i] for v in V) / len(V) for i in range(3)]
    P = [_proj(v, yaw, pitch) for v in V]
    xs, ys = [p[0] for p in P], [p[1] for p in P]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    S = [(pad + (p[0] - min(xs)) * k, pad + (max(ys) - p[1]) * k) for p in P]
    L = (-0.35, 0.8, 0.5)
    Ln = math.sqrt(sum(c * c for c in L)); L = [c / Ln for c in L]
    pc = _proj(cen, yaw, pitch)
    vis, light = [], []
    for f in F:
        a, b, c = (P[i] for i in f[:3])
        u = [b[i] - a[i] for i in range(3)]; w = [c[i] - a[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        fc = [sum(P[i][j] for i in f) / len(f) for j in range(3)]
        if sum(n[j] * (fc[j] - pc[j]) for j in range(3)) < 0:
            n = [-q for q in n]
        nl = math.sqrt(sum(q * q for q in n)) or 1
        n = [q / nl for q in n]
        vis.append(n[2] > 1e-6)
        light.append(max(0.0, sum(n[j] * L[j] for j in range(3))))
    edges = {}
    for fi, f in enumerate(F):
        for i in range(len(f)):
            edges.setdefault(tuple(sorted((f[i], f[(i + 1) % len(f)]))), []).append(fi)
    hid = ""
    for (a, b), fs in edges.items():
        if not any(vis[fi] for fi in fs):
            hid += (f'<line x1="{S[a][0]:.1f}" y1="{S[a][1]:.1f}" x2="{S[b][0]:.1f}" y2="{S[b][1]:.1f}" '
                    f'stroke="#1d2a36" stroke-opacity="0.55" stroke-width="2.4" stroke-dasharray="7 6"/>')
    order = sorted([i for i in range(len(F)) if vis[i]], key=lambda i: light[i])
    tones = {1: [0.85], 2: [0.35, 0.85], 3: [0.22, 0.55, 0.9]}.get(len(order)) or [0.2 + 0.7 * j / (len(order) - 1) for j in range(len(order))]
    body = ""
    for i, t in zip(order, tones):
        body += f'<polygon points="{_pp([S[j] for j in F[i]])}" fill="{_shade(base, t)}" stroke="{INK}" stroke-width="3.2" stroke-linejoin="round"/>'
    body += hid
    if dots:
        seen = {v for i, f in enumerate(F) if vis[i] for v in f}
        for v in range(len(V)):
            if v in seen:
                body += _dot(*S[v])
            elif dots is True:
                body += _dot(*S[v], hidden=True)
    W_ = (max(xs) - min(xs)) * k + 2 * pad
    H_ = (max(ys) - min(ys)) * k + 2 * pad
    s = svg._svg(round(W_), round(H_), body)
    return W(s) if write else s


def _dims(s):
    return float(re.search(r'width="([\d.]+)"', s).group(1)), float(re.search(r'height="([\d.]+)"', s).group(1))


def _inner(s):
    return re.sub(r'^<svg[^>]*>|</svg>$', '', s)


def place(s, x, y, w=None, h=None):
    """nest one svg inside another at (x, y), optionally scaled to w x h."""
    sw, sh = _dims(s)
    return f'<svg x="{x:.1f}" y="{y:.1f}" width="{w or sw:.1f}" height="{h or sh:.1f}" viewBox="0 0 {sw} {sh}">{_inner(s)}</svg>'


def vsolids(kinds, size=110, colors=None, letters=True, box=False, dots=False, gap=36, names=False, write=None, start=0, cw_min=0):
    """solids in a row on one baseline, each with a letter; box=True puts a write-in box under each;
    names=True writes each shape's name under it."""
    colors = colors or ["blue", "orange", "green", "purple", "yellow", "pink"]
    parts = [vsolid(k, size, colors[i % len(colors)], dots=dots) for i, k in enumerate(kinds)]
    dims = [_dims(p) for p in parts]
    Hm = max(h for _, h in dims)
    cw = max(max(w for w, _ in dims), 150 if names else 0, round(11.5 * max(len(NAMES[k]) for k in kinds)) if names else 0, cw_min)
    lab = 34 if letters else 0
    bx = 70 if box else 0
    x, body = gap / 2, ""
    for i, (p, (w, h)) in enumerate(zip(parts, dims)):
        body += place(p, x + (cw - w) / 2, lab + Hm - h)
        if letters:
            body += f'<text x="{x+cw/2:.1f}" y="27" {_F} font-size="27" font-weight="700" text-anchor="middle">{chr(65+start+i)}</text>'
        if box:
            body += f'<rect x="{x+cw/2-42:.1f}" y="{lab+Hm+10:.1f}" width="84" height="56" rx="6" fill="white" stroke="{INK}" stroke-width="2.6"/>'
        if names:
            body += f'<text x="{x+cw/2:.1f}" y="{lab+Hm+bx+30:.1f}" {_F} font-size="22" text-anchor="middle">{NAMES[kinds[i]]}</text>'
        x += cw + gap
    s = svg._svg(round(x - gap / 2), round(lab + Hm + bx + (38 if names else 0) + 6), body)
    if write is None:
        write = box
    return W(s) if write else s


def bubble(name, text, w=330, fs=22):
    """a big speech bubble: the name, then the words (| = new line)."""
    lines = text.split("|")
    h = 22 + fs * 1.35 * (len(lines) + 1)
    body = (f'<rect x="3" y="3" width="{w}" height="{h:.0f}" rx="16" fill="white" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M30,{h+2:.0f} L22,{h+26:.0f} L56,{h+2:.0f}" fill="white" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<rect x="28" y="{h-2:.0f}" width="30" height="6" fill="white"/>'
            f'<text x="18" y="{12+fs*1.2:.0f}" {_F} font-size="{fs}" font-weight="700">{name}:</text>')
    for i, ln in enumerate(lines):
        body += f'<text x="18" y="{12+fs*1.2*(i+2)+4:.0f}" {_F} font-size="{fs}">{ln}</text>'
    return svg._svg(w + 6, round(h + 30), body)


def says(name, text, shape_svg, gap=30, w=330):
    return svg.side_by_side(bubble(name, text, w=w), shape_svg, gap=gap)


def verts(name):
    return frame(f'{BOX} vertices')


def mf(sentence):
    """a more / fewer sentence: the word choices, then the sentence with a gap."""
    return choices(["more", "fewer"]) + frame(sentence.replace("___", GAP))


def order_line(n):
    return frame("fewest " + " ".join([SBOX] * n) + " most")


S3 = lambda kind, show=("vertices",): {"k": "shapes3d", "shape": kind, "show": list(show)}
S3s = lambda *kinds: {"k": "shapes3d", "shapes": list(kinds)}

W4, WARM = w4([
    dict(q='<p class="big">7 + 3 =</p>', a="10", slide="7 + 3 = ___", strand="Add facts", when="fluency", calc=True),
    dict(q=f'Count the sides.<div class="vis">{pic(HEX, 120, "green", write=False)}</div><p class="frame">{BOX} sides</p>', a="6 sides",
         slide="Count the sides of the hexagon. ___ sides", strand="Shape", when="last week"),
    dict(q=f'How many? Count the tens and ones.<div class="vis">{svg.base10(5, 2)}</div><p class="big">{SBOX}</p>', a="52 (5 tens 2 ones)",
         slide="Count the tens and ones. How many?", strand="Place value", when="last term"),
    dict(q='<p class="big">30 + 20 =</p>', a="50", slide="30 + 20 = ___", strand="Add tens", when="last month", calc=True),
])

L = dict(
    id="G1_Count_vertices_on_3D_shapes", warm_h=30, check_h=46,
    tools=["shapes3d", "shapes2d", "counters", "timer"],
    grade="Grade 1",
    title="Count vertices on 3D shapes",
    ican="I can count the vertices on a 3D shape.",
    ccss="1.G.A.1, 2.G.A.1",
    wrm="WRM Year 2 · Autumn Block 3 · Step 10",
    warm_domains=["Add facts", "Shape", "Place value", "Add tens"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'How many faces? <div class="vis">{vsolid("cube", 70, "yellow")}</div><p class="big">{SBOX}</p>', a="6", slide="How many faces does a cube have?"),
        dict(q=f'Which is a cylinder? <div class="vis">{vsolids(["cone", "cylinder"], 70, ["green", "orange"])}</div>{choices(["A", "B"])}', a="B", slide="Which is a cylinder: A or B?"),
        dict(q=f'How many vertices? <div class="vis">{pic([(1, 0), (2, 1.7), (0, 1.7)], 70, "pink", write=False)}</div><p class="big">{SBOX}</p>', a="3", slide="How many vertices does a triangle have?"),
    ],
    intro=dict(
        vocab=[("vertex (vertices)", "a corner point where edges meet"), ("edge", "a line where 2 faces meet"), ("face", "a flat surface on a 3D shape")],
        svg=vsolid("cube", 160, "yellow", dots=True),
        rule="Put a mark on each vertex. Count each one once. Turn the shape: count the vertices at the back too.",
        stem="A ___ has ___ vertices.",
    ),
    ido=[
        dict(prompt="Count the vertices of a cube.", svg=mh(vsolid("cube", 170, "blue", dots=True), 26), work=verts("cube"), a="A cube has 8 vertices.",
             notes="Hold a real cube. SAY: 'A vertex is a corner point. Edges meet here.' Put a sticker on each vertex: 4 on the top, 4 on the bottom. Turn the cube: the pale dot is the vertex at the back. Count the stickers: 8."),
        dict(prompt="Count the vertices of a triangular prism.", svg=mh(vsolid("prism", 190, "pink", dots=True), 26),
             work=frame(f'{SBOX} + {SBOX} = {SBOX}'), a="3 at the front and 3 at the back. A triangular prism has 6 vertices.",
             notes="Hold a triangular prism. Touch the 3 vertices of the front triangle: 1, 2, 3. Turn it around: 3 more at the back: 4, 5, 6. SAY: 'A triangular prism has 6 vertices.' ASK: 'Why is counting front, then back, a good way?' (We do not miss one or count one twice.)"),
        dict(prompt="How many vertices?", svg=mh(vsolids(["sphere", "cylinder"], 150, ["red", "yellow"], box=True), 26),
             work="", a="sphere 0 · cylinder 0",
             notes="Pass around a ball and a can. ASK: 'Can you find a corner point?' SAY: 'A sphere has no edges, so no vertices: 0.' The cylinder has 2 curved edges, but they never meet: 0 vertices."),
    ],
    wedo=[
        dict(prompt="Rashid says: “A cube has 7 vertices.” Is Rashid right?", svg=mh(vsolid("cube", 160, "green", dots="visible"), 26),
             work=yes_no() + verts("cube"), a="No. Rashid only counted the vertices he can see. A cube has 8 vertices.",
             notes="ASK: 'Is Rashid right?' Count Rashid's dots: 7. Hand out real cubes. Turn one round: one vertex is at the back. SAY: 'Rashid only counted the vertices he can see. A cube has 8 vertices.'"),
        dict(prompt="Esraa says: “A rectangular prism has 8 vertices, like a cube.” Is Esraa right?", svg=mh(vsolid("cuboid", 180, "blue", dots=True), 26),
             work=yes_no() + verts("cuboid"), a="Yes. A rectangular prism has 8 vertices: 4 on the top and 4 on the bottom, like a cube.",
             notes="Partners: A touches each vertex of a box, B counts. ASK: 'How does Esraa know?' A cube and a rectangular prism have the same parts: 4 vertices on the top and 4 on the bottom. Faces 6, edges 12, vertices 8."),
        dict(prompt="How many vertices does a cone have?", svg=mh(vsolid("cone", 160, "green", dots=True), 26), work=choices([0, 1, 2]), a="1 (the point at the top)",
             notes="Feel a real cone. ASK: 'Where is the point?' SAY: 'The point at the top is a vertex. A cone has 1 vertex.' The bottom edge is curved and has no corner."),
        dict(prompt="These shapes are in order, fewest vertices first. Circle the shape in the wrong place.", wide=True,
             svg=mh(vsolids(["sphere", "cube", "pyramid", "prism"], 120, ["red", "yellow", "green", "pink"]), 26),
             work=choices(["A", "B", "C", "D"]), a="B, the cube. Sphere 0, cube 8, pyramid 5, prism 6. The cube (8) goes last.",
             notes="Count each shape's vertices and write the number under it: 0, 8, 5, 6. ASK: 'Which number is out of order?' 8 is the most, so the cube goes at the end."),
    ],
    youdo=[
        dict(stars=1, prompt="How many vertices?", svg=mh(vsolid("tetra", 170, "orange"), 26), work=verts("triangle-based pyramid"), a="A triangle-based pyramid has 4 vertices."),
        dict(stars=1, prompt="Count the vertices. Write the number in the box.", svg=mh(vsolids(["tall", "cylinder"], 150, ["purple", "orange"], box=True, names=True), 26),
             a="rectangular prism 8 · cylinder 0"),
        dict(stars=1, prompt="A cylinder has 0 vertices. Circle another shape with 0 vertices.", svg=mh(vsolids(["cone", "sphere", "cube"], 110, ["yellow", "green", "blue"]), 26),
             work=choices(["A", "B", "C"]), a="B, the sphere"),
        dict(stars=2, wide=True, prompt="Order the shapes by vertices. Write the letters. Start with the fewest.",
             svg=mh(vsolids(["cube", "pentprism", "prism", "tetra"], 125, ["purple", "blue", "pink", "yellow"]), 26),
             work=order_line(4), a="D (4), C (6), A (8), B (10)"),
        dict(stars=2, prompt="Choose a word. Complete the sentence.", svg=mh(vsolids(["cube", "sphere"], 120, ["blue", "red"], letters=False, names=True), 26),
             work=mf("A cube has ___ vertices than a sphere."), a="A cube has more vertices than a sphere (8 and 0)."),
        dict(stars=2, prompt="Choose a word. Complete the sentence.", svg=mh(vsolids(["sphere", "cone"], 120, ["red", "green"], letters=False, names=True), 26),
             work=mf("A sphere has ___ vertices than a cone."), a="A sphere has fewer vertices than a cone (0 and 1)."),
        dict(stars=3, prompt="Dana says: “A hexagonal prism has 11 vertices.” Is Dana right?", svg=mh(vsolid("hexprism", 160, "teal"), 26),
             work=yes_no() + verts("hexagonal prism"), a="No. 6 vertices on the top and 6 on the bottom: 12 vertices."),
        dict(stars=3, wide=True, prompt="Circle the shapes with fewer than 5 vertices.", svg=mh(vsolids(["cone", "cube", "tetra", "prism"], 120, ["purple", "green", "orange", "blue"]), 26),
             work=choices(["A", "B", "C", "D"]), a="A (cone, 1) and C (triangle-based pyramid, 4)"),
    ],
    exit=[
        dict(wide=True, prompt="How many vertices?", svg=mh(vsolid("pyramid", 170, "blue"), 26), work=verts("square-based pyramid"), a="A square-based pyramid has 5 vertices."),
        dict(wide=True, prompt="Choose a word. Complete the sentence.", svg=mh(vsolids(["cylinder", "cube"], 120, ["orange", "yellow"], letters=False, names=True), 26),
             work=mf("A cylinder has ___ vertices than a cube."), a="A cylinder has fewer vertices than a cube (0 and 8)."),
    ],
)

# ---------- Guide D (Y2 Aut B3 Step 10), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y2 · Autumn · Block 3 · Step 10 · Count vertices on 3-D shapes"
L["guide_url"] = "https://drive.google.com/file/d/1--9p-U035OW3_mqTuTza7LnGg_0Y71J2/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A vertex is a corner point where edges meet. We mark each vertex as we count it, so we count every one once: “A ___ has ___ vertices.”</p>
<div class="dnm"><b>Do not miss:</b> the vertex at the back (a cube has 8, not 7). A sphere and a cylinder have 0 vertices. The point of a cone is 1 vertex.</div>
<h4>Key model</h4><p>A real solid with a sticker on each vertex as it is counted (Rashid's stickers), turned round to find the hidden one.</p>
<h4>Avoid</h4><p>Counting from a flat picture with no solid to check. Mixing up vertex, edge and face.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Add facts, sides of a 2D shape, tens and ones, add tens.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count the faces of a cube: 6.</li><li>Name a cylinder.</li><li>Count the vertices of a triangle: 3.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot count faces with a system (touch and mark each one), run the WR instructional assistant pre-teach first: hold a cube, mark each part as you count it. Vertex counting uses the same mark-as-you-count method.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>vertex (vertices)</b> = a corner point where edges meet</li><li><b>edge</b> = a line where 2 faces meet</li><li><b>face</b> = a flat surface on a 3D shape</li></ul>
<h4>Teacher words</h4><ul><li>“Point to a vertex. Edges meet here.”</li><li>“Put a sticker on each vertex you count.”</li><li>“Turn the shape. Is there a vertex you cannot see?”</li><li>“Does a sphere have a corner point? How many vertices?”</li></ul>
<h4>Routine</h4><p>Touch it, sticker it, say it, write it.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Point to a vertex, an edge and a face on one cube.</li><li>Count a cube's vertices with stickers: 4 on the top, 4 on the bottom.</li><li>Count a triangular prism: 3 at the front, 3 at the back.</li><li>Sphere and cylinder: no corner points, 0.</li></ol>
<h4>Watch for</h4><ul><li><b>Says 7 for a cube:</b> “Turn the cube. Find the vertex at the back.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A puts a sticker on each vertex, partner B counts and says the stem; swap.</p>
<h4>Watch for</h4><ul><li><b>Counts only the vertices in the picture (Rashid: 7):</b> hand them a real cube.</li><li><b>Counts edges or faces:</b> “A vertex is a point. Edges are lines. Faces are flat.”</li><li><b>Cone has 0:</b> “Feel the point at the top. That is 1 vertex.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Real solids and stickers on every table. Check every student's first ★ problem within 2 minutes. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: count the vertices of a pyramid, a rectangular prism and a cylinder. Leave ordering, more or fewer, Dana and “fewer than 5” until counting is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>A square-based pyramid has 5 vertices. Shows: counts with a system and uses the stem.</li></ul>
<h4>Show call</h4><p>Hold up a real cube and a sphere. “How many vertices? How do you know?” (Cube 8: 4 on the top and 4 on the bottom. Sphere 0: no corner points.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“A ___ has ___ vertices.” “I marked each vertex so I did not miss one.” “A ___ has more / fewer vertices than a ___.”</p><h4>Support</h4><p>Real solids, sticky dots, the 3D shapes tool with vertices shown.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Allow cubes, base ten and shape tiles.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the faces of a cube.", steps=["Touch a face.", "Turn the cube and touch each new face.", "Count: 6."],
        tools=[S3("cube", ["faces"])],
        point="Count faces with a system: a cube has 6 faces.", say="“Touch each face once. How many?”", ell="Frame: “A cube has ___ faces.”",
        tier2="Hold a real cube; put a sticky dot on each face.", watch="Writing 3 (only the faces in the picture). Response: “Turn it. Where are the others?”",
        stuck="Gate: if counting faces is not secure, run the instructional assistant pre-teach first."),
    _gd(intro="In this problem we find the cylinder.", steps=["Look at A and B.", "A cylinder has 2 circle faces and a curved surface.", "Circle B."],
        tools=[S3s("cone", "cylinder")],
        point="Name a cylinder.", say="“Which is a cylinder? How do you know?”", ell="Point to each shape as you say its name.",
        tier2="Hold a real cone and a real can side by side.", watch="Choosing the cone. Response: “How many circle faces? A cylinder has 2.”"),
    _gd(intro="In this problem we count the vertices of a triangle.", steps=["Touch one vertex.", "Count each vertex once.", "Write 3."],
        tools=[{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}],
        point="A vertex is where 2 sides meet: a triangle has 3.", say="“Point to each vertex.”", ell="Gesture: pinch each corner and say “vertex”.",
        tier2="Mark each vertex with a dot as you count.", watch="Counting sides and vertices together (6). Response: “Only the corner points.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: vertex, edge, face.",
                       point="A vertex is a corner point where edges meet. We mark each one so we count it once.",
                       ell="Pre-teach 3 words: vertex, edge, face. Touch a point, run a finger along a line, press a flat face; chorus each word.",
                       student="“A ___ has ___ vertices.” Rehearse: choral, partner, on your own.",
                       tier2="Every student holds a real solid and puts a sticker on each vertex.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we count the vertices of a cube.",
        steps=["Put a sticker on each vertex on the top: 4.", "Turn the cube. Sticker the bottom: 4.", "Count all the stickers: 8.", "Say: “A cube has 8 vertices.”"],
        tools=[S3("cube")],
        point="Count each vertex once: a cube has 8 (4 on the top, 4 on the bottom).", say="“Edges meet here. This is a vertex. Sticker it.”", student="“A cube has 8 vertices.”",
        ell="Point and say “vertex” for each sticker; students echo.", tier2="Real cube and 8 stickers. Count the top 4, then the bottom 4.",
        watch="Saying 7 (missing the vertex at the back). Response: “Turn the cube. Find the pale dot.”"),
    _gd(intro="In this problem we count the vertices of a triangular prism.",
        steps=["Count the front triangle: 3.", "Turn it. Count the back triangle: 3.", "3 and 3 make 6.", "Say: “A triangular prism has 6 vertices.”"],
        tools=[S3("triangular prism")],
        point="Count in parts so no vertex is missed: 3 at the front and 3 at the back is 6.", say="“Count the front, then the back.”", student="“3 at the front and 3 at the back. 6 vertices.”",
        ell="Teach “front” and “back” with a real prism.", tier2="Put stickers on the front triangle in one color, the back in another.",
        watch="Writing 3 (only the front triangle). Response: “Turn it around. Are there vertices at the back?”"),
    _gd(intro="In this problem we look for vertices on a sphere and a cylinder.",
        steps=["Feel the sphere: no corner points.", "Feel the cylinder: the edges are curved.", "The edges never meet at a point.", "Write 0 and 0."],
        tools=[S3s("sphere", "cylinder")],
        point="No corner points means 0 vertices: a sphere and a cylinder have 0.", say="“Do any edges meet at a point? No, so 0 vertices.”", student="“Both shapes have 0 vertices.”",
        ell="Gesture: a pinch for a vertex; an open round hand for curved.", tier2="Roll a real ball and a can; run a finger around them.",
        watch="Counting the cylinder's 2 curved edges as vertices. Response: “An edge is a line. A vertex is a point.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we check Rashid's count of the vertices of a cube.",
        steps=["Count Rashid's dots: 7.", "Turn a real cube.", "Find the vertex at the back.", "Say: “A cube has 8 vertices.”"],
        tools=[S3("cube")],
        point="A picture hides a vertex: a cube has 8.", say="“Is Rashid right? Count on a real cube.”", student="“Rashid is not right. A cube has 8 vertices.”",
        ell="Teach “hidden” = at the back, we cannot see it.", tier2="Real cube with stickers on all 8 vertices.",
        watch="Agreeing with Rashid. Response: “Turn the cube. Is there a vertex at the back?”", reveals="Whether students count the hidden vertex."),
    _gd(intro="In this problem we check Esraa: a rectangular prism has 8 vertices like a cube.",
        steps=["Count the top vertices: 4.", "Count the bottom vertices: 4.", "4 and 4 make 8.", "Say: “Esraa is right.”"],
        tools=[S3("cuboid")],
        point="A rectangular prism and a cube have the same number of vertices: 8.", say="“How does Esraa know?”", student="“Esraa is right. A rectangular prism has 8 vertices.”",
        ell="Frame: “A rectangular prism has ___ vertices, like a cube.”", tier2="Hold a real box and a cube side by side; count both.",
        watch="Saying no because the rectangular prism is longer. Response: “Longer, but count the vertices. Still 8.”"),
    _gd(intro="In this problem we count the vertices of a cone.",
        steps=["Find the point at the top.", "Is it a corner point? Yes.", "The bottom edge is curved: no vertex.", "Circle 1."],
        tools=[S3("cone")],
        point="The point of a cone is a vertex: a cone has 1 vertex.", say="“Where does the cone come to a point?”", student="“A cone has 1 vertex.”",
        ell="Teach “point” with a pencil tip and a cone.", tier2="Feel a real cone with eyes closed: touch the point.",
        watch="Choosing 0 (thinks curved shapes have none). Response: “Touch the point at the top. That is 1 vertex.”"),
    _gd(intro="In this problem we find the shape in the wrong place.",
        steps=["Count each shape's vertices.", "Write the number under it: 0, 8, 5, 6.", "Look for the number that is out of order.", "Circle B."],
        tools=[S3s("sphere", "cube", "square pyramid", "triangular prism")],
        point="Order by vertices: count each shape, then compare the numbers.", say="“Which number is out of order?”", student="“The cube is in the wrong place. It has the most vertices.”",
        ell="Teach “fewest” and “most” with cube towers.", tier2="Write each count under the shape before ordering.",
        watch="Choosing by size or look. Response: “Count the vertices first. Then order the numbers.”"),
]): p["guide"] = g
_count = ["Hold the real shape.", "Put a sticker on each vertex.", "Turn it and keep counting.", "Say: “A ___ has ___ vertices.”"]
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we count the vertices of a triangle-based pyramid.", steps=["Touch the point at the top: 1.", "Count the bottom triangle: 3.", "1 and 3 make 4."],
        tools=[S3("triangular pyramid")],
        point="Count in parts: 1 at the top and 3 at the bottom is 4.", tell="“Do not forget the vertices at the bottom.”",
        ell="Frame on the board: “A triangle-based pyramid has ___ vertices.”", tier2="Real pyramid and 4 stickers.",
        watch="Writing 3 (only the bottom) or 5 (thinks every pyramid has 5). Response: “Touch and count each vertex.”"),
    _gd(intro="In this problem we count the vertices of a rectangular prism and a cylinder.", steps=_count,
        tools=[S3("cuboid"), S3("cylinder")],
        point="A rectangular prism has 8 vertices; a cylinder has 0.", tell="“A cylinder has no corner points. That is 0.”",
        ell="Students say each name and number: “rectangular prism, 8”.", tier2="Do one shape at a time with the real shape in hand.",
        watch="Writing 2 for the cylinder (its curved edges). Response: “Edges are lines. Do they meet at a point?”"),
    _gd(intro="In this problem we find another shape with 0 vertices.", steps=["Count the vertices of A, B and C.", "Which one has 0?", "Circle it."],
        tools=[S3s("cone", "sphere", "cube")],
        point="A sphere has 0 vertices, like a cylinder.", tell="“Look for a shape with no corner points.”",
        ell="Forced choice: “Does it have a point? Yes or no?”", tier2="Feel a real cone and a real ball.",
        watch="Circling the cone. Response: “Feel the cone's point. That is 1 vertex.”"),
    _gd(intro="In this problem we order 4 shapes by their vertices.", steps=["Count each shape's vertices.", "Write the number under it.", "Find the fewest.", "Write the letters from fewest to most."],
        tools=[S3s("cube", "triangular prism", "triangular pyramid")],
        point="★★ Count, then order: 4, 6, 8, 10.", tell="“Count top, then bottom, on the prisms.”",
        ell="Teach “fewest” and “most”.", tier2="Write each count under the shape first; then order the numbers.",
        watch="Ordering by size. Response: “Not the biggest shape: the fewest vertices.”"),
    _gd(intro="In this problem we compare the vertices of a cube and a sphere.", steps=["Count the cube: 8.", "Count the sphere: 0.", "8 is more than 0.", "Write “more”."],
        tools=[S3s("cube", "sphere")],
        point="★★ Compare counts: 8 is more than 0.", tell="“Count both shapes first.”",
        ell="Read both words aloud: more, fewer.", tier2="Put 8 cubes and 0 cubes side by side.",
        watch="Writing “fewer” (reading the sentence the wrong way around). Response: “Read it again. Does the cube have more?”"),
    _gd(intro="In this problem we compare the vertices of a sphere and a cone.", steps=["Count the sphere: 0.", "Count the cone: 1.", "0 is fewer than 1.", "Write “fewer”."],
        tools=[S3s("sphere", "cone")],
        point="★★ 0 is fewer than 1: the cone's point is a vertex.", tell="“Does the cone have a point?”",
        ell="Frame: “A sphere has ___ vertices than a cone.”", tier2="Feel the point of a real cone.",
        watch="Thinking both have 0. Response: “Touch the cone's point. 1 vertex.”"),
    _gd(intro="In this problem we check Dana's count for a hexagonal prism.", steps=["Count the top: 6.", "Count the bottom: 6.", "6 and 6 make 12.", "Say: “Dana is not right.”"],
        tools=[S3("hexagonal prism")],
        point="★★★ A hexagonal prism has 6 vertices on the top and 6 on the bottom: 12.", tell="“Count the top and the bottom.”",
        ell="Frame: “Dana is not right. It has ___ vertices.”", tier2="Count the top hexagon, then count the bottom on a real prism.",
        watch="Agreeing with Dana. Response: “How many at the top? How many at the bottom?”", reveals="Counts with a system, not a guess. Skip if overloaded."),
    _gd(intro="In this problem we find the shapes with fewer than 5 vertices.", steps=["Count each shape's vertices.", "Write the number under it.", "Is it fewer than 5?", "Circle those letters."],
        tools=[S3s("cone", "cube", "triangular pyramid", "triangular prism")],
        point="★★★ Fewer than 5 means 0, 1, 2, 3 or 4: the cone (1) and the triangle-based pyramid (4).", tell="“There is more than 1 answer.”",
        ell="Teach “fewer than 5” on a number track.", tier2="Write the counts, then point to each number on a track up to 10.",
        watch="Circling only one shape. Response: “Check every shape.”", reveals="Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we count the vertices of a square-based pyramid.", steps=["Count the bottom: 4.", "Count the top point: 1.", "Write 5."],
        tools=[S3("square pyramid")],
        point="A square-based pyramid has 5 vertices.", reveals="5. Counts with a system and uses the stem.", ell="Read the sentence aloud.",
        tier2="Allow a real pyramid on the desk.", watch="Writing 4 (missing the top) or 8. Note it for tomorrow."),
    _gd(intro="In this problem we compare the vertices of a cylinder and a cube.", steps=["Count the cylinder: 0.", "Count the cube: 8.", "Write “fewer”."],
        tools=[S3s("cylinder", "cube")],
        point="0 is fewer than 8.", reveals="fewer. Reasons with 0 and compares.", ell="Read both word choices aloud.",
        tier2="Allow real shapes.", watch="Writing “more”. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# keep Rashid and the cone on the sheet; the renderer may move the last We Do problems to Extra Practice
L["wedo"] = [L["wedo"][i] for i in (0, 2, 3, 1)]

L["student_intro"] = "In this lesson we will count the vertices on 3D shapes. We will mark each vertex so we count it once."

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


def V3(kind, n, top=None):
    """support card: count the n vertices of a solid with stickers (top and bottom when given)."""
    split = f"Count the top: {top[0]}. Turn it over: {top[1]} more." if top else "Turn it and keep counting."
    return S([f"Hold a real {kind}.", "Put a sticky dot on each corner point.", split, f"Count the dots: {n}."],
             [f"Draw the {kind} with dashed back edges.", "Dot each vertex, front and back. Number them."],
             f"“A vertex is a corner point where edges meet. {n} vertices.”", [S3(kind), {"k": "counters", "n": max(n, 1), "rows": max(n, 1)}])


add_support(L, {
    "prereq": [
        S(["Hold a cube.", "Put a sticky dot on each face.", "Count: 6."], ["Draw the cube net: 6 squares."], "“A cube has 6 faces.”", [S3("cube", ["faces", "net"])]),
        S(["Hold a cone and a can.", "Stand each on paper and draw around the flat faces.", "The can has 2 circles: cylinder."], ["Draw the faces of each."], "“A cylinder has 2 circle faces.”",
          [S3s("cone", "cylinder")]),
        S(["Make a triangle with 3 straws.", "Put a counter where 2 straws meet.", "Count: 3."], ["Draw the triangle. Dot each vertex."], "“3 vertices.”",
          [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}]),
    ],
    "ido": [
        V3("cube", 8, (4, 4)),
        V3("triangular prism", 6, (3, 3)),
        S(["Pass around a ball and a can.", "Look for a corner point.", "There is none: 0."], ["Draw a ball and a can.", "Write 0 under each."], "“No corner points: 0 vertices.”",
          [S3s("sphere", "cylinder")]),
    ],
    "wedo": [
        S(["Put a sticky dot on each vertex of a cube you can see: 7.", "Turn it around: 1 more at the back.", "Count: 8."], ["Draw the cube with a dashed back corner.", "Dot it: 8."],
          "“Rashid counted only what he can see. 8 vertices.”", [S3("cube"), {"k": "counters", "n": 8, "rows": 4}]),
        S(["Feel a real cone.", "Put a sticky dot on the point.", "Run a finger around the curved edge: no corner."], ["Draw the cone.", "Dot the point."], "“1 vertex: the point at the top.”",
          [S3("cone")]),
        S(["Put stickers on the vertices of each real solid.", "Write the number on a card: 0, 8, 5, 6.", "Move the cards into order."], ["Write 0, 8, 5, 6 under the shapes.", "Circle the number out of order."],
          "“8 is the most, so the cube goes last.”", [S3s("sphere", "cube", "square pyramid", "triangular prism"), {"k": "numberline", "from": 0, "to": 10, "marks": [0, 5, 6, 8]}]),
        V3("cuboid", 8, (4, 4)),
    ],
    "youdo": [
        V3("triangular pyramid", 4, (1, 3)),
        S(["Put sticky dots on the vertices of a box: 8.", "Look for corner points on a can: none."], ["Draw both.", "Write 8 and 0."], "“Rectangular prism 8. Cylinder 0.”", [S3("cuboid"), S3("cylinder")]),
        S(["Feel a cone, a ball and a cube for corner points.", "The ball has none."], ["Write the vertices under each: 1, 0, 8."], "“The sphere has 0 vertices, like the cylinder.”",
          [S3s("cone", "sphere", "cube")]),
        S(["Put stickers on the vertices of each real solid.", "Write each number on a card.", "Order the cards: 4, 6, 8, 10."], ["Write the number under each shape.", "Order them: D, C, A, B."],
          "“Fewest first: 4, 6, 8, 10.”", [S3s("cube", "triangular prism", "triangular pyramid"), {"k": "numberline", "from": 0, "to": 12, "marks": [4, 6, 8, 10]}]),
        S(["Count the cube's stickers: 8.", "Look for corner points on a ball: 0.", "Build towers of 8 and 0 cubes."], ["Draw a bar of 8 and no bar."], "“8 is more than 0. A cube has more vertices.”",
          [S3s("cube", "sphere"), {"k": "compare", "a": 8, "b": 0}]),
        S(["Look for corner points on a ball: 0.", "Find the point on a cone: 1.", "Compare 0 and 1."], ["Write 0 and 1.", "Circle the smaller."], "“0 is fewer than 1.”",
          [S3s("sphere", "cone"), {"k": "compare", "a": 0, "b": 1}]),
        S(["Hold a hexagonal prism (or build one).", "Dot the 6 top vertices, then the 6 bottom ones.", "Count: 12."], ["Draw 2 hexagons, one above the other.", "Dot each vertex: 6 + 6."],
          "“6 on the top and 6 on the bottom: 12, not 11.”", [S3("hexagonal prism"), {"k": "partwhole", "whole": 12, "parts": [6, 6]}]),
        S(["Put stickers on each solid's vertices.", "Put solids with fewer than 5 in a hoop."], ["Write the number under each: 1, 8, 4, 6.", "Circle numbers less than 5."], "“1 and 4 are fewer than 5.”",
          [S3s("cone", "cube", "triangular pyramid", "triangular prism"), {"k": "numberline", "from": 0, "to": 10, "marks": [1, 4, 6, 8]}]),
    ],
    "exit": [
        V3("square pyramid", 5, (1, 4)),
        S(["Look for corner points on a can: 0.", "Count the cube's: 8."], ["Write 0 and 8. Circle the smaller."], "“0 is fewer than 8.”", [S3s("cylinder", "cube"), {"k": "compare", "a": 0, "b": 8}]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we add 7 and 3.", steps=["Show 7 in a ten frame.", "Add 3 more.", "The frame is full: 10."],
        point="7 and 3 fill a ten frame, so they are a bond to 10.", ell="Frame: “7 + 3 = 10.”", tier2="Give a ten frame.",
        watch="Writing 11. Response: “Is the frame full?”", tools=[{"k": "tenframe", "count": 7}],
        support=S(["Put 7 counters in a ten frame.", "Fill the gaps: 3 more.", "Count: 10."], ["Draw a ten frame: 7 dots and 3 dots."], "“7 and 3 make 10.”", [{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we count the sides of a hexagon.", steps=["Put a finger on a corner.", "Count each side once.", "Write 6."],
        point="Each straight side counts once; stop when you are back at the start.", ell="Frame: “A hexagon has 6 sides.”", tier2="Give a hexagon tile.",
        watch="Counting a side twice. Response: “Mark each side.”", tools=[{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}],
        support=S(["Make a hexagon with 6 straws.", "Count the straws."], ["Number the sides 1 to 6."], "“6 sides.”", [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}])),
    _gd(intro="In this box we count tens and ones.", steps=["Count the rods in tens: 10 to 50.", "Count on the cubes: 51, 52.", "Write 52."],
        point="5 rods are 5 tens (50) and 2 cubes are 2 ones, so the number is 52.", ell="Frame: “5 tens and 2 ones is 52.”", tier2="Give rods and cubes.",
        watch="Writing 25. Response: “Tens digit first.”", tools=[{"k": "bundles", "tens": 5, "ones": 2}],
        support=S(["Build 52 with 5 rods and 2 cubes.", "Count: 10, 20, 30, 40, 50, 51, 52."], ["Draw 5 sticks and 2 dots."], "“5 tens and 2 ones: 52.”",
                  [{"k": "pvchart", "cols": ["T", "O"], "digits": 52}])),
    _gd(intro="In this box we add tens: 30 + 20.", steps=["Show 3 tens.", "Add 2 tens.", "5 tens is 50."],
        point="3 tens and 2 tens make 5 tens, like 3 + 2 = 5, so 30 + 20 = 50.", ell="Frame: “3 tens and 2 tens make 5 tens.”", tier2="Give 5 ten rods.",
        watch="Writing 5 or 32. Response: “5 tens is 50.”", tools=[{"k": "bundles", "tens": 3, "ones": 0}],
        support=S(["Put out 3 ten rods, then 2 more.", "Count in tens: 50."], ["Draw 3 sticks and 2 sticks."], "“5 tens is 50.”", [{"k": "bundles", "tens": 5, "ones": 0}])),
]

# warm-up notes: render_site reads each warm4 box guide
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g


# ---- 27 Nov (best tools, G1 wave): every problem's 2-3 best tools, ranked (lesson model first), pre-loaded with its
# values, and each Visual / concrete support card's concrete + visual tool (handoff/team/BESTTOOLS.md). Keep this LAST.
from lessons import set_best as _sb, set_support_tools as _sst  # noqa: E402
_sb(L, {
    "warm": [
        [{"k": "tenframe", "count": 7}, {"k": "numberline", "from": 0, "to": 10, "jumps": [[7, 10, "+3"]]}, {"k": "partwhole", "whole": "?", "parts": [7, 3], "answer": 10}],
        [{"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}, {"k": "patternblocks", "pieces": ["hexagon"]}],
        [{"k": "bundles", "tens": 5, "ones": 2}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}, {"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}],
        [{"k": "bundles", "tens": 3, "ones": 0}, {"k": "base10", "a": 30, "b": 20, "op": "+", "cols": ["T", "O"], "answer": 50}, {"k": "numberline", "from": 30, "to": 50, "step": 10, "labels": "all", "jumps": [[30, 50, "+20"]]}],
    ],
    "prereq": [
        [{"k": "shapes3d", "shape": "cube", "show": ["faces"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shapes": ["cone", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "cylinder"], "objects": ["party hat", "tin"]}],
        [{"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "shapehunt", "mode": "2d", "shapes": ["triangle"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}],
    ],
    "ido": [
        [{"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shape": "triangular prism", "show": ["vertices"]}, {"k": "nets", "shape": "triangular prism"}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular prism"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cylinder"], "objects": ["ball", "tin"]}],
    ],
    "wedo": [
        [{"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube"], "objects": ["dice"]}],
        [{"k": "shapes3d", "shape": "cone", "show": ["vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone"], "objects": ["party hat"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cube", "square pyramid", "triangular prism"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cube", "square pyramid"], "objects": ["ball", "box", "dice"]}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["vertices"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}],
    ],
    "youdo": [
        [{"k": "shapes3d", "shape": "triangular pyramid", "show": ["vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["triangular pyramid"], "objects": ["box"]}, {"k": "counters", "n": 4, "rows": 4}],
        [{"k": "shapes3d", "shape": "cuboid", "show": ["vertices"]}, {"k": "nets", "shape": "cuboid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cuboid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cone", "sphere", "cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "sphere", "cube"], "objects": ["ball", "dice", "party hat"]}],
        [{"k": "shapes3d", "shapes": ["cube", "triangular prism", "triangular pyramid"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "triangular prism", "triangular pyramid"], "objects": ["box", "dice"]}],
        [{"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cube", "sphere"], "objects": ["ball", "dice"]}],
        [{"k": "shapes3d", "shapes": ["sphere", "cone"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cone"], "objects": ["ball", "party hat"]}, {"k": "compare", "a": 0, "b": 1}],
        [{"k": "shapes3d", "shape": "hexagonal prism", "show": ["vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["hexagonal prism"], "objects": ["box"]}, {"k": "partwhole", "whole": 12, "parts": [6, 6]}],
        [{"k": "shapes3d", "shapes": ["cone", "cube", "triangular pyramid", "triangular prism"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "cube", "triangular pyramid"], "objects": ["box", "dice", "party hat"]}],
    ],
    "exit": [
        [{"k": "shapes3d", "shape": "square pyramid", "show": ["vertices"]}, {"k": "nets", "shape": "square pyramid"}, {"k": "shapehunt", "mode": "3d", "shapes": ["square pyramid"], "objects": ["box"]}],
        [{"k": "shapes3d", "shapes": ["cylinder", "cube"]}, {"k": "nets", "shape": "cube"}, {"k": "shapehunt", "mode": "3d", "shapes": ["cylinder", "cube"], "objects": ["dice", "tin"]}],
    ],
})
_sst(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "tenframe", "count": 7, "count2": 3}),
        ({"k": "shapes2d", "shape": "hexagon", "show": ["sides"]}, {"k": "geoboard", "size": 5, "shapes": [[[1, 0], [3, 0], [4, 2], [3, 4], [1, 4], [0, 2]]], "show": ["sides"]}),
        ({"k": "base10", "a": 52, "op": "show", "cols": ["T", "O"]}, {"k": "pvchart", "cols": ["T", "O"], "digits": 52}),
        ({"k": "bundles", "tens": 5, "ones": 0}, {"k": "bundles", "tens": 3, "ones": 0}),
    ],
    "prereq": [
        ({"k": "shapes3d", "shape": "cube", "show": ["faces", "net"]}, {"k": "shapes3d", "shape": "cube", "show": ["faces"]}),
        ({"k": "shapes3d", "shapes": ["cone", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "cylinder"], "objects": ["party hat", "tin"]}),
        ({"k": "shapes2d", "shape": "triangle", "show": ["vertices"]}, {"k": "geoboard", "size": 5, "shapes": [[[0, 4], [4, 4], [2, 0]]], "show": ["vertices"]}),
    ],
    "ido": [
        ({"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
        ({"k": "shapes3d", "shape": "triangular prism", "show": ["vertices"]}, {"k": "dotcards", "n": 6, "layout": "scatter"}),
        ({"k": "shapes3d", "shapes": ["sphere", "cylinder"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["sphere", "cylinder"], "objects": ["ball", "tin"]}),
    ],
    "wedo": [
        ({"k": "shapes3d", "shape": "cube", "show": ["vertices"]}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
        ({"k": "shapes3d", "shape": "cone", "show": ["vertices"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone"], "objects": ["party hat"]}),
        ({"k": "shapes3d", "shapes": ["sphere", "cube", "square pyramid", "triangular prism"]}, {"k": "numberline", "from": 0, "to": 10, "marks": [0, 5, 6, 8]}),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["vertices"]}, {"k": "dotcards", "n": 8, "layout": "scatter"}),
    ],
    "youdo": [
        ({"k": "shapes3d", "shape": "triangular pyramid", "show": ["vertices"]}, {"k": "dotcards", "n": 4, "layout": "scatter"}),
        ({"k": "shapes3d", "shape": "cuboid", "show": ["vertices"]}, {"k": "shapes3d", "shape": "cylinder", "show": ["vertices"]}),
        ({"k": "shapes3d", "shapes": ["cone", "sphere", "cube"]}, {"k": "shapehunt", "mode": "3d", "shapes": ["cone", "sphere", "cube"], "objects": ["ball", "dice", "party hat"]}),
        ({"k": "shapes3d", "shapes": ["cube", "triangular prism", "triangular pyramid"]}, {"k": "numberline", "from": 0, "to": 12, "marks": [4, 6, 8, 10]}),
        ({"k": "shapes3d", "shapes": ["cube", "sphere"]}, {"k": "compare", "a": 8, "b": 0}),
        ({"k": "shapes3d", "shapes": ["sphere", "cone"]}, {"k": "compare", "a": 0, "b": 1}),
        ({"k": "shapes3d", "shape": "hexagonal prism", "show": ["vertices"]}, {"k": "partwhole", "whole": 12, "parts": [6, 6]}),
        ({"k": "shapes3d", "shapes": ["cone", "cube", "triangular pyramid", "triangular prism"]}, {"k": "numberline", "from": 0, "to": 10, "marks": [1, 4, 6, 8]}),
    ],
    "exit": [
        ({"k": "shapes3d", "shape": "square pyramid", "show": ["vertices"]}, {"k": "dotcards", "n": 5, "layout": "scatter"}),
        ({"k": "shapes3d", "shapes": ["cylinder", "cube"]}, {"k": "compare", "a": 0, "b": 8}),
    ],
})

# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer to 7 + 3 on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 7}),
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 sides', tool={'k': 'shapes2d', 'shape': 'hexagon', 'show': ['sides']}),
        dict(mode='hold_up', card='number', prompt='Show how many with your number cards.', choices=[51, 52, 53], answer=52, correct_when='Shows 52 (the number cards): 52 (5 tens 2 ones)', tool={'k': 'bundles', 'tens': 5, 'ones': 2}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 30 + 20 with your number cards.', choices=[49, 50, 51], answer=50, correct_when='Shows 50 (the number cards): 50', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many faces on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['faces']}),
        dict(mode='point', prompt='Point to a cylinder.', at=2, correct_when='Points to B', tool={'k': 'shapes3d', 'shapes': ['cone', 'cylinder']}),
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3', tool={'k': 'shapes2d', 'shape': 'triangle', 'show': ['vertices']}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many on your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): A cube has 8 vertices.', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'Show the 1st missing number.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 + ___ = ...', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 + 3 = ___.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}], correct_when='Says 3, 3 and 6 (or holds up the cards): 3 at the front and 3 at the back. A triangular prism has 6 vertices.', tool={'k': 'shapes3d', 'shape': 'triangular prism', 'show': ['vertices']}),
        dict(mode='hold_up', card='number', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'sphere ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}, {'prompt': 'cylinder ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}], correct_when='Says 0 and 0 (or holds up the cards): sphere 0 · cylinder 0', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cylinder']}),
    ],
    "wedo": [
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. Rashid only counted the vertices he can see. A cube has 8 vertices.', tool={'k': 'shapes3d', 'shape': 'cube', 'show': ['vertices']}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[0, 1, 2], answer=1, correct_when='Points to or taps 1: 1 (the point at the top)', tool={'k': 'shapes3d', 'shape': 'cone', 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the shape in the wrong place.', at=2, correct_when='Points to B, the cube. Sphere 0, cube 8, pyramid 5, prism 6. The cube (8) goes last.', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cube', 'square pyramid', 'triangular prism']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Esraa right?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. A rectangular prism has 8 vertices: 4 on the top and 4 on the bottom, like a cube.', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['vertices']}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): A triangle-based pyramid has 4 vertices.', tool={'k': 'shapes3d', 'shape': 'triangular pyramid', 'show': ['vertices']}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': 'rectangular prism ___.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': 'cylinder ___.', 'choices': [0, 1, 2], 'answer': 0, 'card': 'number'}], correct_when='Says 8 and 0 (or holds up the cards): rectangular prism 8 · cylinder 0', tool={'k': 'shapes3d', 'shape': 'cuboid', 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the another shape with 0 vertices.', at=2, correct_when='Points to B, the sphere', tool={'k': 'shapes3d', 'shapes': ['cone', 'sphere', 'cube']}),
        dict(mode='tap', card='word', prompt='Point to them in order.', steps=[{'prompt': 'Point to the first one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'D', 'card': 'word'}, {'prompt': 'Point to the second one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'C', 'card': 'word'}, {'prompt': 'Point to the third one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'A', 'card': 'word'}, {'prompt': 'Point to the fourth one.', 'choices': ['A', 'B', 'C', 'D'], 'answer': 'B', 'card': 'word'}], correct_when='Says 4, 6, 8 and 10 (or holds up the cards): D (4), C (6), A (8), B (10)', tool={'k': 'shapes3d', 'shapes': ['cube', 'triangular prism', 'triangular pyramid']}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['more', 'fewer'], answer='more', correct_when='Shows more: A cube has more vertices than a sphere (8 and 0).', tool={'k': 'shapes3d', 'shapes': ['cube', 'sphere']}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['more', 'fewer'], answer='fewer', correct_when='Shows fewer: A sphere has fewer vertices than a cone (0 and 1).', tool={'k': 'shapes3d', 'shapes': ['sphere', 'cone']}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dana right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. 6 vertices on the top and 6 on the bottom: 12 vertices.', tool={'k': 'shapes3d', 'shape': 'hexagonal prism', 'show': ['vertices']}),
        dict(mode='point', prompt='Point to the shapes with fewer than 5 vertices.', correct_when='Points to A (cone, 1) and C (triangle-based pyramid, 4)', tool={'k': 'shapes3d', 'shapes': ['cone', 'cube', 'triangular pyramid', 'triangular prism']}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many vertices on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): A square-based pyramid has 5 vertices.', tool={'k': 'shapes3d', 'shape': 'square pyramid', 'show': ['vertices']}),
        dict(mode='hold_up', card='word', prompt='Show the right word card.', choices=['more', 'fewer'], answer='fewer', correct_when='Shows fewer: A cylinder has fewer vertices than a cube (0 and 8).', tool={'k': 'shapes3d', 'shapes': ['cylinder', 'cube']}),
    ],
})
