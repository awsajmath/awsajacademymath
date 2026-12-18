"""Kindergarten · Measure length using objects.
Sources: WRM Year 1 Spring Block 4 (Length and height) Step 2 teaching slides, worksheet, answers, TA pre-teach and its
Guide D teaching guide (Curriculum Hub). Pictures are redrawn: one big object (pencil, ribbon, crayon, straw, pen, car)
with a train of cubes or paper clips under it, laid end to end from the same start."""
import svg
from lessons import yes_no, choices, _gd
from defs._k_w09 import fr, tfn, trk
from defs.k_number_bonds_to_10 import wshapes, wtowers

_F = 'font-family="Andika, sans-serif"'
INK = "#222"
U = 56            # one cube, in px
CLIP = 2          # a paper clip is 2 cubes long
CUBE_COLS = ("#f2c300", "#f2c300")


def _w(s):
    return s.replace('<svg ', '<svg data-write="1" ', 1)


def _obj(kind, x, y, L, h=30):
    """one object lying flat, from x to x + L, top at y."""
    if kind == "pencil":
        b = L - 34
        return (f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="#3f9b3a" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x}" y="{y}" width="14" height="{h}" fill="#e88aa5" stroke="{INK}" stroke-width="2"/>'
                f'<polygon points="{x+b},{y} {x+L},{y+h/2} {x+b},{y+h}" fill="#f4d9a6" stroke="{INK}" stroke-width="2"/>'
                f'<polygon points="{x+L-11},{y+h/2-5} {x+L},{y+h/2} {x+L-11},{y+h/2+5}" fill="{INK}"/>')
    if kind == "crayon":
        b = L - 26
        return (f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="4" fill="#7b4bb7" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x+12}" y="{y}" width="10" height="{h}" fill="#4b2a7a"/><rect x="{x+b-22}" y="{y}" width="10" height="{h}" fill="#4b2a7a"/>'
                f'<polygon points="{x+b},{y+3} {x+L},{y+h/2} {x+b},{y+h-3}" fill="#7b4bb7" stroke="{INK}" stroke-width="2"/>')
    if kind == "ribbon":
        return f'<rect x="{x}" y="{y+4}" width="{L}" height="{h-8}" fill="#d62828" stroke="{INK}" stroke-width="2"/>'
    if kind == "straw":
        s = "".join(f'<rect x="{x+i}" y="{y+8}" width="10" height="{h-16}" fill="#e85d9a"/>' for i in range(6, int(L) - 10, 22))
        return (f'<rect x="{x}" y="{y+8}" width="{L}" height="{h-16}" rx="5" fill="white" stroke="{INK}" stroke-width="2"/>' + s +
                f'<rect x="{x}" y="{y+8}" width="{L}" height="{h-16}" rx="5" fill="none" stroke="{INK}" stroke-width="2"/>')
    if kind == "pen":
        return (f'<rect x="{x}" y="{y+3}" width="{L-16}" height="{h-6}" rx="6" fill="#2f6fd1" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x+10}" y="{y-3}" width="{L*0.4:.0f}" height="7" rx="3" fill="#1b4a99" stroke="{INK}" stroke-width="1.5"/>'
                f'<polygon points="{x+L-16},{y+5} {x+L},{y+h/2} {x+L-16},{y+h-5}" fill="#cfd6df" stroke="{INK}" stroke-width="2"/>')
    if kind == "line":
        return f'<line x1="{x}" y1="{y+h/2}" x2="{x+L}" y2="{y+h/2}" stroke="#2f6fd1" stroke-width="8" stroke-linecap="butt"/>'
    if kind == "car":
        H = 62
        y0 = y + h - H
        return (f'<path d="M{x},{y0+H-14} L{x},{y0+28} Q{x+4},{y0+22} {x+L*0.18:.0f},{y0+22} L{x+L*0.3:.0f},{y0+2} L{x+L*0.68:.0f},{y0+2} '
                f'L{x+L*0.82:.0f},{y0+22} Q{x+L},{y0+24} {x+L},{y0+34} L{x+L},{y0+H-14} Z" fill="#3f9b3a" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x+L*0.34:.0f}" y="{y0+8}" width="{L*0.15:.0f}" height="14" fill="#cfe8ff" stroke="{INK}" stroke-width="1.5"/>'
                f'<rect x="{x+L*0.52:.0f}" y="{y0+8}" width="{L*0.13:.0f}" height="14" fill="#cfe8ff" stroke="{INK}" stroke-width="1.5"/>'
                f'<circle cx="{x+L*0.22:.0f}" cy="{y0+H-12}" r="12" fill="{INK}"/><circle cx="{x+L*0.78:.0f}" cy="{y0+H-12}" r="12" fill="{INK}"/>')
    raise ValueError(kind)


def _cube(x, y, s=U, col="#f2c300"):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{col}" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="{x+s/2}" cy="{y+s/2}" r="{s*0.27:.1f}" fill="none" stroke="#c46a00" stroke-width="2.4"/>')


def _clip(x, y, L, s=U):
    """a paper clip lying flat, L px long."""
    h = s * 0.5
    yc = y + s / 2 - h / 2
    return (f'<rect x="{x+2}" y="{yc}" width="{L-4}" height="{h}" rx="{h/2}" fill="none" stroke="#6b7480" stroke-width="4"/>'
            f'<rect x="{x+12}" y="{yc+7}" width="{L-30}" height="{h-14}" rx="{(h-14)/2}" fill="none" stroke="#6b7480" stroke-width="4"/>')


def _block(x, y, L, s=U):
    """a big blue block (not the same as a cube)."""
    return (f'<rect x="{x}" y="{y-14}" width="{L}" height="{s+14}" fill="#9cc3ef" stroke="{INK}" stroke-width="2.4"/>'
            f'<circle cx="{x+L/2}" cy="{y+s/2-7}" r="{L*0.25:.1f}" fill="none" stroke="#1b4a99" stroke-width="2.4"/>')


def _meas(kind, L, units=(), start=0, n=None, h=34, label=None, y0=0):
    """body, width, height of one measured object (see meas)."""
    if n is not None:
        units = ["c"] * n
    left = 14 + (120 if label else 0)
    W = left + max(L + max(start, 0), sum(CLIP if u == "clip" else 1.5 if u == "block" else 1 / 3 if u == "gap" else 1 for u in units)) * U + 20
    oy = y0 + 18
    uy = oy + h + 10 + (14 if "block" in units else 0)
    body = _obj(kind, left + start * U, oy, L * U, h)
    x = left
    for u in units:
        if u == "c":
            body += _cube(x, uy); x += U
        elif u == "gap":
            x += U / 3
        elif u == "clip":
            body += _clip(x, uy, CLIP * U); x += CLIP * U
        elif u == "block":
            body += _block(x, uy, U * 1.5); x += U * 1.5
    if label:
        body += f'<text x="10" y="{uy + U/2 + 9}" {_F} font-size="28">{label}</text>'
    # a dashed start line, so the start can be checked
    body += f'<line x1="{left}" y1="{y0+6}" x2="{left}" y2="{uy+U+8}" stroke="#7b4bb7" stroke-width="2" stroke-dasharray="6 5"/>'
    return body, W, uy + U + 14 - y0


def meas(kind, L, write=False, **k):
    """object `kind` L cubes long, starting `start` cubes to the right of the units' start (0 = level).
    units: a list like ["c", "c", "gap", "clip", "block"] laid from the start (gap = a third of a cube); or n cubes."""
    body, W, H = _meas(kind, L, **k)
    s = svg._svg(round(W), round(H), body)
    return _w(s) if write else s


def meas2(a, b):
    """two measured objects in one picture, one above the other. a, b: (kind, L, kwargs)."""
    b1, w1, h1 = _meas(a[0], a[1], **a[2])
    b2, w2, h2 = _meas(b[0], b[1], y0=h1 + 16, **b[2])
    return svg._svg(round(max(w1, w2)), round(h1 + 16 + h2), b1 + b2)


def draw_on(n=8):
    """a row of n cubes with empty space above to draw a ribbon in."""
    left = 14
    body = "".join(_cube(left + i * U, 70) for i in range(n))
    body += f'<line x1="{left}" y1="6" x2="{left}" y2="{70+U+8}" stroke="#7b4bb7" stroke-width="2" stroke-dasharray="6 5"/>'
    return _w(svg._svg(left + n * U + 20, 70 + U + 14, body))


CUBES = "It is {{B}} cubes long."
TFP = '<p class="frame"><span class="pick">Yes</span> <span class="pick">No</span></p>'

L = dict(
    id="K_Measure_length_using_objects", warm_h=30, check_h=46,
    tools=["cube", "counters", "numberline", "tenframe"],
    grade="Kindergarten",
    title="Measure length using objects",
    ican="I can measure how long something is with cubes.",
    ccss="K.MD.A.1, 1.MD.A.2",
    wrm="WRM Year 1 · Spring Block 4 · Step 2",
    warm_domains=["Count", "Shape", "More", "Add"],
    prereq=[
        dict(q=f'Count the cubes.<div class="vis">{svg._svg(6*48+10, 58, "".join(_cube(5+i*48, 5, 48) for i in range(6)))}</div>{fr("{B}")}', a="6",
             slide="Count the cubes."),
        dict(q=f'Circle the <b>longer</b> ribbon.<div class="vis">{svg._svg(330, 80, _obj("ribbon", 8, 4, 300, 30) + _obj("ribbon", 8, 44, 170, 30))}</div>',
             a="the top ribbon", slide="Circle the longer ribbon."),
        dict(q=f'Circle the <b>taller</b> tower.<div class="vis">{wtowers(3, 6, s=20)}</div>', a="the tower of 6 (right)", slide="Circle the taller tower."),
    ],
    intro=dict(
        vocab=[("measure", "find how long it is"), ("length", "how long something is"), ("unit", "the object we measure with: a cube")],
        svg=meas("pencil", 6, n=6),
        rule="Start level. Put the cubes end to end, with no gaps. Count the cubes.",
        stem="The ___ is ___ cubes long.",
    ),
    ido=[
        dict(prompt="Count the cubes. How long is the pencil?", svg=meas("pencil", 6, n=6), work=fr(CUBES.format("pencil")), a="6. The pencil is 6 cubes long.",
             notes="DO: Line the first cube up with the end of the pencil. Touch and count each cube. SAY: 'The pencil is 6 cubes long.'"),
        dict(prompt="Now measure the same pencil with paper clips.", svg=meas("pencil", 6, units=["clip"] * 3), work=fr("It is {B} paper clips long."),
             a="3. The pencil is 3 paper clips long.",
             notes="SAY: 'Same pencil. A new unit.' Count the clips: 3. ASK: 'Why is it 3 now, not 6?' (A paper clip is longer than a cube, so we need fewer.)"),
    ],
    wedo=[
        dict(prompt="Count the cubes. How long is the ribbon?", svg=meas("ribbon", 4, n=4), work=fr(CUBES.format("ribbon")), a="4. The ribbon is 4 cubes long.",
             notes="Choral: touch and count. Partners say the sentence: 'The ribbon is 4 cubes long.'"),
        dict(prompt="Amna says: “The line is 3 long.” Is Amna right? Circle Yes or No.", svg=meas("line", 4.5, units=["c", "clip", "block"], h=24), work=TFP,
             a="No. Amna used different objects. Use the same object every time.",
             notes="ASK: 'Are the 3 objects the same?' (No: a cube, a paper clip, a block.) SAY: 'We use the same unit every time.'"),
        dict(prompt="Dhiyab says: “The line is 4 cubes long.” Is Dhiyab right? Circle Yes or No.", svg=meas("line", 5, units=["c", "gap", "c", "gap", "c", "gap", "c"], h=24),
             work=TFP, a="No. There are gaps. With no gaps, the line is 5 cubes long.",
             notes="ASK: 'Do the cubes touch?' (No, there are gaps.) Push them together with real cubes and count again."),
        dict(prompt="Joud says: “The pen is 7 cubes long.” Is Joud right? Circle Yes or No.", svg=meas("pen", 5, n=7, start=2), work=TFP,
             a="No. The pen does not start level with the cubes. It is 5 cubes long.",
             notes="ASK: 'Where does the pen start? Where do the cubes start?' Move a finger down the start line. Count only the cubes under the pen: 5."),
    ],
    youdo=[
        dict(stars=1, prompt="Count the cubes. How long is the crayon?", svg=meas("crayon", 4, n=4), work=fr(CUBES.format("crayon")), a="4"),
        dict(stars=1, prompt="Count the cubes. How long is the straw?", svg=meas("straw", 7, n=7), work=fr(CUBES.format("straw")), a="7"),
        dict(stars=1, prompt="Count the cubes. How long is the ribbon?", svg=meas("ribbon", 5, n=5), work=fr(CUBES.format("ribbon")), a="5"),
        dict(stars=2, prompt="Count the paper clips. How long is the pen?", svg=meas("pen", 4, units=["clip"] * 2), work=fr("It is {B} paper clips long."), a="2"),
        dict(stars=2, prompt="Circle the <b>longer</b> one.", svg=meas2(("crayon", 3, dict(n=3, label="crayon")), ("straw", 6, dict(n=6, label="straw"))),
             work=choices(["crayon", "straw"]), a="the straw (6 cubes is longer than 3 cubes)"),
        dict(stars=2, prompt="Asma says: “The ribbon is 5 cubes long.” Is Asma right? Circle Yes or No.", svg=meas("ribbon", 6, units=["c", "gap", "c", "gap", "c", "c", "gap", "c"]),
             work=TFP, a="No. There are gaps. With no gaps, the ribbon is 6 cubes long."),
        dict(stars=3, wide=True, prompt="Rashid says: “The car and the crayon are the same length.” Is Rashid right? Circle Yes or No.",
             svg=svg.side_by_side(meas("car", 6, units=["clip"] * 3, h=48, label="car"), meas("crayon", 3, n=3, label="crayon"), gap=40), work=TFP,
             a="No. Both are 3 long, but a paper clip is longer than a cube. The car is longer."),
        dict(stars=3, prompt="Draw a ribbon 5 cubes long. Start at the line.", svg=draw_on(8), a="a ribbon from the start line to the end of cube 5"),
    ],
    exit=[
        dict(wide=True, prompt="Count the cubes. How long is the pencil?", svg=meas("pencil", 5, n=5), work=fr(CUBES.format("pencil")), a="5"),
        dict(wide=True, prompt="Joud says: “The pen is 6 cubes long.” Is Joud right? Circle Yes or No.", svg=meas("pen", 4, n=6, start=2), work=TFP,
             a="No. The pen does not start level. It is 4 cubes long."),
    ],
)

# ---------- Guide D (Y1 Spr B4 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 4 · Step 2 · Measure length using objects"
L["guide_url"] = "https://drive.google.com/file/d/1QshOLxQnoLPkEzz6rubasjknjHAqYBSa/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>To measure length, line up the same object end to end, with no gaps, from the start, and count: “The ___ is ___ cubes long.”</p>
<div class="dnm"><b>Do not miss:</b> start level, no gaps, the same object every time. Say the unit: “5 cubes long”, not just “5”.</div>
<h4>Key model</h4><p>Real cubes laid under a real object. The same pencil in cubes, then in paper clips: a different unit gives a different number.</p>
<h4>Avoid</h4><p>Rulers and centimeters: that is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count, shape, 1 more, add.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count cubes, touching each one once.</li><li>Longer: line up the start.</li><li>Taller: compare towers.</li></ul>
<div class="dnm"><b>Gate:</b> if a child cannot count cubes one by one, touching each once, secure that first. A miscount makes every measurement wrong. Use the instructional assistant pre-teach towers (5, 3, 8, 4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>measure</b> = find how long it is</li><li><b>length</b> = how long something is</li><li><b>unit</b> = the object we measure with: a cube</li></ul>
<h4>Teacher words</h4><ul><li>“Start level. Where does the pencil begin?”</li><li>“Push them together. Any gaps?”</li><li>“How many cubes long is it?”</li></ul>
<h4>Routine</h4><p>Line it up, no gaps, count, say “___ cubes long.” Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>First cube level with the end of the pencil.</li><li>Cubes end to end, no gaps, along the whole pencil.</li><li>Count: “The pencil is 6 cubes long.”</li><li>Same pencil, paper clips: 3. A bigger unit, a smaller number.</li></ol>
<h4>Watch for</h4><ul><li><b>Says “6” without the unit:</b> “6 what? 6 cubes long.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A lays real cubes under a classroom object, B checks: start level? no gaps? Then both count and say the sentence.</p>
<h4>Watch for</h4><ul><li><b>Mixed objects:</b> “Use the same object every time.”</li><li><b>Gaps:</b> “Push them together, then count.”</li><li><b>Not level:</b> “Where does the pen begin?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep real cubes on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: measure in cubes and say “___ cubes long.” Leave the paper clips and Rashid (different units) until cube measuring is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The pencil is 5 cubes long. Shows: measures and uses the unit.</li><li>Joud is wrong: the pen does not start level, it is 4 cubes long. Shows: checks the start.</li></ul>
<h4>Show call</h4><p>Lay cubes with a gap under an object. “Is this right? What must we fix before we count?” (Close the gaps, start level.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stem</h4><p>“The ___ is ___ cubes long.”</p><h4>Support</h4><p>Real interlocking cubes and paper clips on the tables.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch each counter; trace each shape; count on with a number track; show 4 and 2 on fingers.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: measure, length and unit.",
    point="We measure length by counting equal units laid end to end. The number tells how many units fit, so the unit must stay the same.",
    ell="Pre-teach 3 words: measure, length, unit. Show “end to end” with two hands touching.",
    student="“The ___ is ___ cubes long.” Rehearse: choral, partner, on your own.",
    tier2="Model before procedure: lay real cubes along a real pencil. Leave the cube train touching it while students count.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we count the cubes.", steps=["Touch the first cube.", "Count each cube once.", "Write 6."],
        tools=[{"k": "cube", "n": 6}],
        point="Counting units must be exact: each cube once.", say="“Touch and count.”", ell="Choral count, finger on each cube.", tier2="Give 6 real cubes to count.",
        watch="Counting a cube twice. Response: “Touch each one once.”", stuck="Gate: if counting to 10 is not secure, practice with towers first."),
    _gd(intro="In this problem we find the longer ribbon.", steps=["Look: both start at the same place.", "Look at the ends.", "Circle the longer one."],
        point="Compare length from the same start.", say="“Which goes further?”", ell="Frame: “The top ribbon is longer.”", tier2="Lay two real strips side by side.",
        watch="Choosing the thicker one. Response: “Look at the ends.”"),
    _gd(intro="In this problem we find the taller tower.", steps=["Look: both start on the floor.", "Look at the tops.", "Circle the taller one."],
        tools=[{"k": "cube", "n": 6}],
        point="Taller: the top is higher from the same start.", say="“Which top is higher?”", ell="Show “tall” with a hand up.", tier2="Build the 2 towers with cubes.",
        watch="Circling the shorter one. Response: “Which top is higher?”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we measure a pencil with cubes.",
        steps=["Put the first cube level with the end of the pencil.", "Put cubes end to end. No gaps.", "Stop at the tip.", "Count: 6. Say: “The pencil is 6 cubes long.”"],
        tools=[{"k": "cube", "n": 6}],
        point="Equal units end to end from the start: the count is the length.", say="“Start level. No gaps. Count.”", student="“The pencil is 6 cubes long.”",
        ell="Pre-teach “end to end”: two hands touching.", tier2="Use a real pencil and real cubes.", watch="Saying “6” only. Response: “6 what? 6 cubes long.”"),
    _gd(intro="In this problem we measure the same pencil with paper clips.",
        steps=["Same pencil. Line up the first paper clip.", "Paper clips end to end.", "Count: 3.", "Say: “The pencil is 3 paper clips long.”"],
        point="A bigger unit gives a smaller number: 1 paper clip is as long as 2 cubes.", say="“Why is it 3 now?”", student="“A paper clip is longer than a cube.”",
        ell="Show a paper clip next to 2 cubes.", tier2="Lay 1 paper clip on 2 cubes so they see it covers 2.",
        watch="Thinking the pencil got shorter. Response: “Same pencil. The unit changed.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we measure a ribbon with cubes.", steps=["Check: start level.", "Check: no gaps.", "Count: 4.", "Say the sentence."],
        tools=[{"k": "cube", "n": 4}],
        point="Measure, then say the unit.", say="“How many cubes long?”", student="“The ribbon is 4 cubes long.”", ell="Frame: “The ribbon is ___ cubes long.”",
        tier2="Touch each cube with a pencil tip.", watch="Writing 5 (counting the start line). Response: “Count the cubes only.”"),
    _gd(intro="In this problem we check Amna. Amna used 3 different objects.",
        steps=["Look at each object.", "Are they the same? No.", "Circle No.", "Say: “Use the same object every time.”"],
        point="Units must be the same size, or the count tells us nothing.", say="“Are the objects the same?”", student="“No. Amna must use the same object.”",
        ell="Teach “same” and “different” with real objects.", tier2="Forced choice: hold a cube and a block: “same or different?”",
        watch="Saying yes because there are 3. Response: “3 what? They are not the same.”"),
    _gd(intro="In this problem we check Dhiyab. Look at the gaps.",
        steps=["Do the cubes touch? No.", "Push them together.", "Count again.", "Circle No."],
        point="Gaps leave parts of the length not counted, so the number is too small.", say="“Push them together. Any gaps?”", student="“No. There are gaps.”",
        ell="Teach “gap” with a hand space.", tier2="Lay real cubes with gaps, then close them and count.",
        watch="Saying yes because there are 4 cubes. Response: “Do they cover the whole line?”"),
    _gd(intro="In this problem we check Joud. Look at the start.",
        steps=["Find the start of the pen.", "Find the start of the cubes.", "Not level: circle No.", "Count only the cubes under the pen: 5."],
        point="Measure from the start of the object, or extra cubes get counted.", say="“Where does the pen begin?”", student="“No. The pen does not start level.”",
        ell="Teach “start level” with two hands lined up.", tier2="Run a finger down the dashed start line.",
        watch="Agreeing with Joud. Response: “Is the first cube under the pen?”"),
]): p["guide"] = g
_yd = [
    dict(intro="In this problem we measure a crayon.", n=4, what="crayon"),
    dict(intro="In this problem we measure a straw.", n=7, what="straw"),
    dict(intro="In this problem we measure a ribbon.", n=5, what="ribbon"),
]
for p, d in zip(L["youdo"][:3], _yd):
    p["guide"] = _gd(intro=d["intro"],
        steps=["Check: start level.", "Touch and count each cube.", f"Say: “The {d['what']} is {d['n']} cubes long.”", f"Write {d['n']}."],
        tools=[{"k": "cube", "n": d["n"]}],
        point="Count equal units end to end.", ell=f"Frame: “The {d['what']} is ___ cubes long.”", tier2="Give real cubes to lay on the picture.",
        tell="“Touch each cube once.”", watch=f"Writing {d['n'] + 1} (counting a cube twice). Response: “Touch and count again.”")
for p, g in zip(L["youdo"][3:], [
    _gd(intro="In this problem we measure a pen with paper clips.", steps=["Check: start level.", "Count the paper clips: 2.", "Write 2."],
        point="★★ Count the units: paper clips, not cubes.", ell="Frame: “The pen is ___ paper clips long.”", tier2="Give 2 real paper clips.",
        tell="“Count the paper clips.”", watch="Writing 4 (guessing cubes). Response: “What unit is under the pen?”"),
    _gd(intro="In this problem we find the longer one. Both are measured in cubes.",
        steps=["Count the cubes under the crayon: 3.", "Count the cubes under the straw: 6.", "6 is more, so the straw is longer.", "Circle straw."],
        point="★★ Same unit: the bigger number is the longer one.", ell="Frame: “The straw is longer.”", tier2="Build both trains with cubes and line them up.",
        tell="“More cubes means longer.”", watch="Circling crayon. Response: “Which has more cubes?”"),
    _gd(intro="In this problem we check Asma. Look at the gaps.", steps=["Do the cubes touch? No.", "Circle No.", "With no gaps it is 6 cubes."],
        point="★★ Gaps make the count too small.", ell="Frame: “No. There are gaps.”", tier2="Lay real cubes with gaps, then push them together.",
        tell="“Look for gaps.”", watch="Circling Yes. Response: “Do the cubes cover the whole ribbon?”"),
    _gd(intro="In this problem we check Rashid. Look at the units.",
        steps=["Car: 3 paper clips.", "Crayon: 3 cubes.", "A paper clip is longer than a cube.", "Circle No: the car is longer."],
        point="★★★ To compare, use the same unit.", ell="Frame: “No. The units are different.”", tier2="Hold a paper clip next to a cube.",
        tell="“Are the units the same?”", watch="Saying yes because 3 = 3. Response: “3 what? 3 paper clips and 3 cubes.”", reveals="Knows the unit matters. Skip if overloaded."),
    _gd(intro="In this problem we draw a ribbon 5 cubes long.", steps=["Start at the dashed line.", "Count 5 cubes.", "Draw the ribbon to the end of cube 5."],
        point="★★★ Make a length: start level, stop after 5 units.", ell="Frame: “My ribbon is 5 cubes long.”", tier2="Put a finger on cube 5 first.",
        tell="“Start at the line.”", watch="Drawing to the middle of cube 5. Response: “Go to the end of cube 5.”", reveals="Makes a length from units. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a pencil.", steps=["Check: start level.", "Count the cubes.", "Write 5."],
        point="Measure and say the unit.", reveals="5. Measures with cubes.", ell="Read the question aloud.", tier2="Read aloud; no prompting.",
        watch="Writing 6. Note it; do not correct during the exit ticket."),
    _gd(intro="In this problem we check Joud. Look at the start.", steps=["Find the start of the pen.", "Is it level with the cubes? No.", "Circle No."],
        point="Measure from the start.", reveals="No: not level, it is 4 cubes long.", ell="Read the question aloud.", tier2="Read aloud; no prompting.",
        watch="Circling Yes. Note it for tomorrow."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'Count the counters.<div class="vis">{tfn(8, cell=40)}</div>', a="8", slide="Count the counters.", strand="Number", when="fluency", calc=False),
    dict(q=f'Circle the triangle.<div class="vis">{wshapes("square", "tri", "circle")}</div>', a="the triangle (in the middle)", slide="Circle the triangle.",
         strand="Shape", when="last term", calc=False),
    dict(q=f'Write 1 more than 15.<div class="vis">{trk([15, None], cell=92, h=60, fs=30)}</div>', a="16", slide="1 more than 15 is ___", strand="Number", when="last month", calc=False),
    # qw7: box 4 was "Circle the shorter pencil" (length: today's domain, and the same as Check 2) -> add within 10
    dict(q=f'Add.<div class="vis">{tfn(4, add=2, cell=40)}</div>{fr("4 + 2 = {B}")}', a="6", slide="4 + 2 = ___", strand="Add", when="last week", calc=False),
]
L["student_intro"] = "In this lesson we will measure how long things are. We will use cubes."
# old two-sided warm rows (slides and older renderers read them): the same 4 boxes
L["warm"] = [dict(low=dict(q=w["q"], a=w["a"], slide=w["slide"]), high=dict(q=w["q"], a=w["a"], slide=w["slide"])) for w in L["warm4"]]


# ---- 26 Nov (qw7): tools pre-loaded with each problem's object and length; Visual / concrete support card on every
# problem; warm-up teacher wording and tools
import re as _re, json as _json, html as _html


def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def UM(*items, unit="cubes", units=True, aligned=True, mode="length"):
    """the Measure with units tool with this problem's objects: items (name, length in units, color)."""
    d = {"k": "unitmeasure", "mode": mode, "unit": unit, "units": units,
         "items": [{"name": n, "len": l, "color": c} for n, l, c in items]}
    if not aligned: d["aligned"] = False
    return d


def set_tools(p, tools):
    """replace the problem note's Tools row with these pre-loaded tools."""
    g = _re.sub(r'^<div class="gtools" data-tools="[^"]*"></div>', '', str(p["guide"]))
    p["guide"] = f'<div class="gtools" data-tools="{_html.escape(_json.dumps(tools))}"></div>' + g


CUBES_T = lambda n: {"k": "objects", "kind": "cube", "n": n, "color": "yellow"}
TOOLS = {
    "prereq": [[CUBES_T(6)], [UM(("top ribbon", 10, "red"), ("bottom ribbon", 6, "blue"), units=False)],
               [UM(("left tower", 3, "red"), ("right tower", 6, "blue"), mode="height", units=False)]],
    "ido": [[UM(("pencil", 6, "green")), CUBES_T(6)], [UM(("pencil", 3, "green"), unit="clips"), UM(("pencil", 6, "green"))]],
    "wedo": [[UM(("ribbon", 4, "red"))], [CUBES_T(5)], [UM(("line", 5, "blue"))], [UM(("pen", 5, "blue"), aligned=False)]],
    "youdo": [[UM(("crayon", 4, "purple"))], [UM(("straw", 7, "pink"))], [UM(("ribbon", 5, "red"))], [UM(("pen", 2, "blue"), unit="clips")],
              [UM(("crayon", 3, "purple"), ("straw", 6, "pink"))], [UM(("ribbon", 6, "red"))],
              [UM(("car", 6, "green"), ("crayon", 3, "purple"))], [UM(("ribbon", 5, "red"), units=False), CUBES_T(5)]],
    "exit": [[UM(("pencil", 5, "green"))], [UM(("pen", 4, "blue"), aligned=False)]],
}
for sec, lst in TOOLS.items():
    assert len(lst) == len(L[sec]), (sec, len(lst), len(L[sec]))
    for p, t in zip(L[sec], lst):
        set_tools(p, t)


def M(obj, n, unit="cubes"):
    one = unit[:-1]
    return S([f"Put a real {obj} on the table.", f"Put the first {one} level with its end.", f"Lay {unit} end to end, no gaps. Count: {n}."],
             [f"Draw the {obj}.", f"Draw {n} {unit} under it, touching.", "Tick each one as you count."],
             f"“The {unit} cover the {obj} with no gaps, so the {obj} is {n} {unit} long.”", None)


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s, t in zip(L[sec], lst, TOOLS[sec]):
            if s.get("tools") is None: s["tools"] = t
            p["guide"] = str(p["guide"]) + _gd(support=s)


add_support(L, {
    "prereq": [
        S(["Give 6 real cubes in a row.", "Move each cube as you count: 1 to 6."], ["Draw 6 squares.", "Tick each one as you count."], "“Touch each cube once. The last number is 6.”", None),
        S(["Lay 2 paper strips like the ribbons.", "Line up the left ends.", "The one that sticks out is longer."], ["Draw 2 lines from one start line.", "Ring the one that goes further."],
          "“Same start. The longer one goes further.”", None),
        S(["Build towers of 3 and 6 cubes.", "Stand them on the table side by side.", "The top that is higher is taller."], ["Draw 2 towers on one line.", "Ring the higher top."],
          "“Same start on the table. The taller one goes higher.”", None),
    ],
    "ido": [
        M("pencil", 6),
        S(["Lay the same pencil on the table.", "Lay paper clips end to end under it: 3.", "Lay 2 cubes on 1 paper clip: the same length."],
          ["Draw the pencil.", "Draw 6 small cubes under it, then 3 long clips.", "Ring 2 cubes and 1 clip: the same."],
          "“A paper clip is as long as 2 cubes, so we need fewer clips: 3.”", None),
    ],
    "wedo": [
        M("ribbon", 4),
        S(["Lay a cube, a paper clip and a block under a strip.", "Are they the same? No.", "Now lay only cubes, no gaps, and count."], ["Draw the line.", "Draw only cubes under it, the same size."],
          "“We use the same unit every time. Mixed objects do not give a length.”", None),
        S(["Lay 4 cubes with gaps under a paper strip.", "Push them together: part of the strip is not covered.", "Add 1 more cube. Count: 5."], ["Draw the line.", "Draw 5 cubes touching under it."],
          "“Gaps leave part of the line not counted. With no gaps it is 5 cubes.”", None),
        S(["Lay a pen on the table, then 7 cubes from a different start.", "Move the pen so its end is level with the first cube.", "Count the cubes under the pen: 5."],
          ["Draw a start line.", "Draw the pen and 5 cubes from that line."], "“Start level, or extra cubes get counted. The pen is 5 cubes long.”", None),
    ],
    "youdo": [
        M("crayon", 4), M("straw", 7), M("ribbon", 5), M("pen", 2, "paper clips"),
        S(["Lay 3 cubes under a crayon and 6 under a straw.", "Line up the start ends.", "The straw goes further: longer."], ["Draw 2 cube trains: 3 and 6.", "Ring the longer train."],
          "“Same unit, so more cubes means longer: the straw.”", None),
        S(["Lay 5 cubes with gaps under a paper strip.", "Push them together.", "Add 1 more cube. Count: 6."], ["Draw the ribbon.", "Draw 6 cubes touching under it."],
          "“With no gaps the ribbon is 6 cubes long, not 5.”", None),
        S(["Lay 3 paper clips and 3 cubes side by side from one start.", "Compare the 2 rows.", "The clip row is longer."], ["Draw 3 long clips.", "Draw 3 small cubes under them. Compare."],
          "“3 paper clips and 3 cubes are not the same length. The units are different.”", None),
        S(["Lay 5 cubes from the start line.", "Lay a real ribbon or strip along them.", "Cut or stop it at the end of cube 5."], ["Draw 5 cubes from the line.", "Draw the ribbon to the end of cube 5."],
          "“Start at the line. Stop after 5 cubes.”", None),
    ],
    "exit": [
        M("pencil", 5),
        S(["Lay a pen and 6 cubes from different starts.", "Move the pen level with the first cube.", "Count the cubes under the pen: 4."], ["Draw a start line.", "Draw the pen and 4 cubes from that line."],
          "“Start level. The pen is 4 cubes long.”", None),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count counters.", steps=["Touch each counter once.", "Say one number for each counter.", "Write the last number: 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 counters.”", tier2="Put real counters on a ten frame.",
        watch="Counting a counter twice. Response: “Touch each one once.”", tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters on a ten frame.", "Move each one as you count: 1 to 8."], ["Draw a ten frame with 8 dots.", "Count the 2 empty squares: 8 and 2 make 10."],
                  "“The last number tells how many: 8.”", [{"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Find 3 straight sides.", "Circle the triangle."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”",
        tier2="Trace each shape with a finger. Count the sides.", watch="Circling the square. Response: “Count the sides: 3 or 4?”",
        tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "hideNames": True}],
        support=S(["Hold a square, a triangle and a circle block.", "Run a finger round each. Count the sides."], ["Draw a triangle.", "Number its 3 sides."],
                  "“3 sides, 3 corners: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
    _gd(intro="In this box we find 1 more than 15.", steps=["Find 15 on the track.", "Step on 1 box.", "Write 16."],
        point="1 more is the next number when we count: 15, 16.", ell="Frame: “1 more than 15 is 16.”", tier2="Count on along a number track from 15.",
        watch="Writing 14. Response: “More is bigger. Step on, not back.”", tools=[{"k": "numbertrack", "from": 12, "to": 18, "marker": 15, "hide": [16]}],
        support=S(["Fill a ten frame (10) and put 5 more counters: 15.", "Add 1 more counter.", "Count on: 16."], ["Draw a track 12 to 18.", "Ring 15. Hop on 1: 16."],
                  "“1 more makes the next number: 16.”", [{"k": "tenframe", "count": 10, "count2": 6}, {"k": "numbertrack", "from": 12, "to": 18, "marker": 15}])),
    _gd(intro="In this box we add 4 and 2.", steps=["Show 4 fingers.", "Put up 2 more.", "Count all: 6."],
        point="Adding puts 2 parts together: 4 and 2 make 6.", ell="Frame: “4 plus 2 is equal to 6.”", tier2="Put 4 and 2 counters on a ten frame.",
        watch="Writing 2 (takes away). Response: “Plus means put together.”", tools=[{"k": "fingers", "n": 6}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}],
        support=S(["Put 4 red counters and 2 yellow counters on a ten frame.", "Count all: 6."], ["Draw 4 dots and 2 dots.", "Count all: 6."],
                  "“4 and 2 more is 6.”", [{"k": "tenframe", "count": 6}, {"k": "partwhole", "whole": 6, "parts": [4, 2]}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Measuring with length units (cubes, clips) is Grade 1 (1.MD.A.2); Kindergarten compares lengths directly (K.MD.A.2)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Measure with units (cubes or clips laid end to end, no gaps, from the start) first; then a real cube train of that
# length; then the hops of one unit on a number line (each cube is one hop: the bridge to a ruler later).
from lessons import set_best, set_support_tools  # noqa: E402
UM = lambda n, name, color, unit="cubes", **k: dict({"k": "unitmeasure", "mode": "length", "unit": unit, "units": True, "items": [{"name": name, "len": n, "color": color}]}, **k)
UM2 = lambda a, na, ca, b, nb, cb, unit="cubes": {"k": "unitmeasure", "mode": "length", "unit": unit, "units": True, "items": [{"name": na, "len": a, "color": ca}, {"name": nb, "len": b, "color": cb}]}
TR = lambda n: {"k": "cube", "n": n}
HOP = lambda n: {"k": "numberline", "from": 0, "to": max(10, n), "jumps": [[i, i + 1, ""] for i in range(n)], "marks": [{"at": n, "show": "?", "answer": n}]}
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "counters", "n": 8, "rows": 5}, {"k": "fingers", "n": 8}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["triangle", "square"]}],
        [{"k": "numbertrack", "from": 12, "to": 18, "marker": 15, "hide": [16]}, {"k": "tenframe", "count": 10, "count2": 6}, {"k": "rekenrek", "beads": 20, "show": 16}],
        [{"k": "tenframe", "count": 4, "count2": 2}, {"k": "partwhole", "whole": "?", "parts": [4, 2], "answer": 6}, {"k": "fingers", "n": 6}],
    ],
    "prereq": [
        [{"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}, {"k": "objects", "kind": "cube", "n": 6, "color": "yellow"}, TR(6)],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": False, "items": [{"name": "top ribbon", "len": 10, "color": "red"}, {"name": "bottom ribbon", "len": 6, "color": "blue"}]}, {"k": "matchline", "a": 10, "b": 6, "mode": "lengths"}],
        [{"k": "unitmeasure", "mode": "height", "unit": "cubes", "units": False, "items": [{"name": "left tower", "len": 3, "color": "red"}, {"name": "right tower", "len": 6, "color": "blue"}]}, {"k": "cube", "towers": [3, 6]}, {"k": "matchline", "a": 3, "b": 6, "mode": "towers"}],
    ],
    "ido": [
        [UM(6, "pencil", "green"), TR(6), HOP(6)],
        [UM(3, "pencil", "green", "clips"), UM(6, "pencil", "green"), {"k": "cube", "towers": [6, 3]}],
    ],
    "wedo": [
        [UM(4, "ribbon", "red"), TR(4), HOP(4)],
        [UM(5, "line", "blue"), {"k": "objects", "items": [{"kind": "cube", "n": 1, "color": "yellow"}, {"kind": "spoon", "n": 1}, {"kind": "car", "n": 1}]}, TR(5)],
        [UM(5, "line", "blue"), TR(5), HOP(5)],
        [UM(5, "pen", "blue", aligned=False), TR(5), HOP(5)],
    ],
    "youdo": [
        [UM(4, "crayon", "purple"), TR(4), HOP(4)],
        [UM(7, "straw", "pink"), TR(7), HOP(7)],
        [UM(5, "ribbon", "red"), TR(5), HOP(5)],
        [UM(2, "pen", "blue", "clips"), UM(4, "pen", "blue"), HOP(2)],
        [UM2(3, "crayon", "purple", 6, "straw", "pink"), {"k": "cube", "towers": [3, 6]}, {"k": "matchline", "a": 3, "b": 6, "mode": "lengths"}],
        [UM(6, "ribbon", "red"), TR(6), HOP(6)],
        [UM2(6, "car", "green", 3, "crayon", "purple"), UM(3, "car", "green", "clips"), {"k": "matchline", "a": 6, "b": 3, "mode": "lengths"}],
        [{"k": "unitmeasure", "mode": "length", "unit": "cubes", "units": False, "items": [{"name": "ribbon", "len": 5, "color": "red"}]}, TR(5), HOP(5)],
    ],
    "exit": [
        [UM(5, "pencil", "green"), TR(5), HOP(5)],
        [UM(4, "pen", "blue", aligned=False), TR(4), HOP(4)],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "counters", "n": 8, "rows": 5}, {"k": "tenframe", "count": 8}),
        ({"k": "patternblocks", "pieces": ["triangle", "square"]}, {"k": "shapes2d", "shape": "triangle", "show": ["sides"]}),
        ({"k": "tenframe", "count": 10, "count2": 6}, {"k": "numbertrack", "from": 12, "to": 18, "marker": 15}),
        ({"k": "tenframe", "count": 4, "count2": 2}, {"k": "dotcards", "n": 6, "layout": "line", "parts": [4, 2]}),
    ],
    "prereq": [(TR(6), {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}),
               ({"k": "matchline", "a": 10, "b": 6, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "units": False, "items": [{"name": "top ribbon", "len": 10, "color": "red"}, {"name": "bottom ribbon", "len": 6, "color": "blue"}]}),
               ({"k": "cube", "towers": [3, 6]}, {"k": "unitmeasure", "mode": "height", "units": False, "items": [{"name": "left tower", "len": 3, "color": "red"}, {"name": "right tower", "len": 6, "color": "blue"}]})],
    "ido": [(TR(6), UM(6, "pencil", "green")), ({"k": "cube", "towers": [6, 3]}, [UM(6, "pencil", "green"), UM(3, "pencil", "green", "clips")])],
    "wedo": [(TR(4), UM(4, "ribbon", "red")), (TR(5), UM(5, "line", "blue")), (TR(5), UM(5, "line", "blue")), (TR(5), UM(5, "pen", "blue", aligned=False))],
    "youdo": [(TR(4), UM(4, "crayon", "purple")), (TR(7), UM(7, "straw", "pink")), (TR(5), UM(5, "ribbon", "red")),
              (UM(2, "pen", "blue", "clips"), UM(2, "pen", "blue", "clips")),
              ({"k": "cube", "towers": [3, 6]}, UM2(3, "crayon", "purple", 6, "straw", "pink")),
              (TR(6), UM(6, "ribbon", "red")),
              ({"k": "matchline", "a": 3, "b": 3, "mode": "lengths"}, [UM(3, "car", "green", "clips"), UM(3, "crayon", "purple")]),
              (TR(5), UM(5, "ribbon", "red"))],
    "exit": [(TR(5), UM(5, "pencil", "green")), (TR(4), UM(4, "pen", "blue", aligned=False))],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[15, 16, 17], answer=16, correct_when='Shows the 16 card: 16', tool={'k': 'numbertrack', 'from': 12, 'to': 18, 'marker': 15, 'hide': [16]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'tenframe', 'count': 4, 'count2': 2}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'countmat', 'n': 6, 'kind': 'cube', 'layout': 'line'}),
        dict(mode='point', prompt='Point to the longer ribbon.', at='top', correct_when='Points to the top ribbon', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': False, 'items': [{'name': 'top ribbon', 'len': 10, 'color': 'red'}, {'name': 'bottom ribbon', 'len': 6, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the taller tower.', at='right', correct_when='Points to the tower of 6 (right)', tool={'k': 'unitmeasure', 'mode': 'height', 'unit': 'cubes', 'units': False, 'items': [{'name': 'left tower', 'len': 3, 'color': 'red'}, {'name': 'right tower', 'len': 6, 'color': 'blue'}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6. The pencil is 6 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'pencil', 'len': 6, 'color': 'green'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3. The pencil is 3 paper clips long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'clips', 'units': True, 'items': [{'name': 'pencil', 'len': 3, 'color': 'green'}]}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4. The ribbon is 4 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'ribbon', 'len': 4, 'color': 'red'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Amna right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Amna used different objects. Use the same object every time.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'line', 'len': 5, 'color': 'blue'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Dhiyab right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. There are gaps. With no gaps, the line is 5 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'line', 'len': 5, 'color': 'blue'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The pen does not start level with the cubes. It is 5 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'pen', 'len': 5, 'color': 'blue'}], 'aligned': False}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'crayon', 'len': 4, 'color': 'purple'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'straw', 'len': 7, 'color': 'pink'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'ribbon', 'len': 5, 'color': 'red'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 (fingers or the 2 card): 2', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'clips', 'units': True, 'items': [{'name': 'pen', 'len': 2, 'color': 'blue'}]}),
        dict(mode='point', prompt='Point to the longer one.', correct_when='Points to the straw (6 cubes is longer than 3 cubes)', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'crayon', 'len': 3, 'color': 'purple'}, {'name': 'straw', 'len': 6, 'color': 'pink'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Asma right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. There are gaps. With no gaps, the ribbon is 6 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'ribbon', 'len': 6, 'color': 'red'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Rashid right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. Both are 3 long, but a paper clip is longer than a cube. The car is longer.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'car', 'len': 6, 'color': 'green'}, {'name': 'crayon', 'len': 3, 'color': 'purple'}]}),
        dict(mode='build', prompt='Use cubes to show a ribbon 5 cubes long.', correct_when='Builds it: a ribbon from the start line to the end of cube 5', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': False, 'items': [{'name': 'ribbon', 'len': 5, 'color': 'red'}]}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): 5', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'pencil', 'len': 5, 'color': 'green'}]}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The pen does not start level. It is 4 cubes long.', tool={'k': 'unitmeasure', 'mode': 'length', 'unit': 'cubes', 'units': True, 'items': [{'name': 'pen', 'len': 4, 'color': 'blue'}], 'aligned': False}),
    ],
})
