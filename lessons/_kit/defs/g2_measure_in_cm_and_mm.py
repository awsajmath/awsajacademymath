"""G2 · Measure in centimetres and millimetres (site title; all lesson text uses US spelling: centimeters, millimeters).
Sources: WRM Y3 Spring Block 2 (Length and perimeter) Step 3 teaching slides, worksheet, answers and its Guide D
teaching guide (Curriculum Hub). Pictures are redrawn for SPED/ELL: one object lying on a centimeter ruler with
millimeter marks, the object starting at 0, red dashed lines from its ends to the ruler, a longer 5 mm mark as a
landmark. The rulers on the sheet are NOT true size: students measure real objects with a real ruler."""
import math
import svg
from lessons import BOX, SBOX, choices, _gd, coins_svg
from defs._cc_b2 import thing, fit, F, INK, QRED

RULER = "#fdf3c4"


def cm_ruler(x0, y, n, ppc=40, h=64, mmlab=False, fs=22):
    """a ruler from 0 to n cm; x0 = the 0 mark. Long marks at every cm (numbered), a middle mark at every 5 mm,
    short marks at every mm. mmlab = numbers in mm (0, 10, 20 ...) instead of cm. A small unit word at the left end."""
    pad, rp = 40, 22
    b = f'<rect x="{x0-pad}" y="{y}" width="{n*ppc+pad+rp:.1f}" height="{h}" rx="3" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for i in range(n * 10 + 1):
        x = x0 + i * ppc / 10
        L = h * (0.46 if i % 10 == 0 else 0.32 if i % 5 == 0 else 0.2)
        sw = 2 if i % 10 == 0 else 1.5 if i % 5 == 0 else 1.1
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+L:.1f}" stroke="{INK}" stroke-width="{sw}"/>'
        if i % 10 == 0:
            t = i if mmlab else i // 10
            f2 = fs * (0.75 if (mmlab and i >= 100) else 0.85 if mmlab else 1)
            b += f'<text x="{x:.1f}" y="{y+h*0.46+f2+2:.1f}" {F} font-size="{f2:.0f}" font-weight="700" text-anchor="middle">{t}</text>'
    b += f'<text x="{x0-pad+5}" y="{y+h-7}" {F} font-size="16" font-weight="700" fill="#555">{"mm" if mmlab else "cm"}</text>'
    return b


def meas(kind, mm, n=None, ppc=40, start=0, mmlab=False, color=None, oh=34):
    """one object (kind) lying above a cm ruler, its right end at mm. It starts at 0 (start=6: it starts at the 6 mm
    mark, not at 0, Esraa's mistake) and red dashed lines drop from both ends to the ruler."""
    n = n or math.ceil(mm / 10 + 0.4)
    x0, oy = 46, 6
    ry = oy + oh + 14
    a = x0 + start * ppc / 10            # start > 0: the object does not start at 0 (Esraa's mistake)
    b_ = x0 + mm * ppc / 10
    body = thing(kind, a, b_, oy, h=oh, color=color)
    for x in (a, b_):
        body += f'<line x1="{x:.1f}" y1="{oy+oh/2:.1f}" x2="{x:.1f}" y2="{ry+2}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 3"/>'
    body += cm_ruler(x0, ry, n, ppc, mmlab=mmlab)
    return fit(svg._svg(round(x0 + n * ppc + 26), ry + 66, body))


def meas_set(items, n, ppc=40, oh=28, gap=14):
    """objects A, B ... each in its own row, all starting at 0 above one ruler. items: [(letter, kind, mm)]."""
    x0, body = 72, ""
    ry = 6 + len(items) * (oh + gap)
    body += f'<line x1="{x0}" y1="4" x2="{x0}" y2="{ry+2}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 3"/>'
    for i, (lt, kind, mm) in enumerate(items):
        y = 6 + i * (oh + gap)
        body += f'<text x="8" y="{y+oh*0.8:.1f}" {F} font-size="26" font-weight="700">{lt}</text>'
        xe = x0 + mm * ppc / 10
        body += thing(kind, x0, xe, y, h=oh)
        body += f'<line x1="{xe:.1f}" y1="{y+oh/2:.1f}" x2="{xe:.1f}" y2="{ry+2}" stroke="{QRED}" stroke-width="2" stroke-dasharray="5 3"/>'
    body += cm_ruler(x0, ry, n, ppc)
    return fit(svg._svg(round(x0 + n * ppc + 30), ry + 66, body))


def zoom_cm(ppc=260):
    """1 centimeter, made big: 10 small spaces (millimeters) between 0 and 1."""
    x0, y, h = 46, 8, 80
    b = f'<rect x="{x0-38}" y="{y}" width="{ppc+60}" height="{h}" rx="3" fill="{RULER}" stroke="{INK}" stroke-width="2"/>'
    for i in range(11):
        x = x0 + i * ppc / 10
        L = h * (0.5 if i in (0, 10) else 0.36 if i == 5 else 0.24)
        b += f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y+L:.1f}" stroke="{INK}" stroke-width="2"/>'
    for i, t in ((0, "0"), (10, "1")):
        b += f'<text x="{x0+i*ppc/10:.1f}" y="{y+h*0.5+26:.1f}" {F} font-size="26" font-weight="700" text-anchor="middle">{t}</text>'
    b += f'<text x="{x0-34}" y="{y+h-7}" {F} font-size="16" font-weight="700" fill="#555">cm</text>'
    return svg._svg(x0 + ppc + 30, y + h + 8, b)


def frame(t):
    return f'<p class="frame">{t.replace("{B}", BOX).replace("{S}", SBOX)}</p>'


CM_MM = frame("{B} cm and {B} mm")
DRAW = '<div class="drawbox"></div>'
RU = lambda mm, obj="pencil", n=None, **k: dict({"k": "ruler", "unit": "cm", "mm": True, "length": n or max(10, math.ceil(mm / 10) + 1),
                                                  "start": 0, "end": mm / 10, "object": obj}, **k)
NL = lambda a, b, at: {"k": "numberline", "from": a, "to": b, "step": 1, "labels": "all", "marks": [at]}

L = dict(
    id="G2_Measure_in_centimetres_and_millimetres", warm_h=30, check_h=48,
    tools=["ruler", "numberline", "unitmeasure"],
    grade="Grade 2",
    title="Measure in centimeters and millimeters",
    slug="g2-measure-in-centimetres-and-millimetres",  # site title "Measure in centimetres and millimetres"; US spelling on the page
    ican="I can measure a length in centimeters and millimeters.",
    ccss="2.MD.A.1, 2.MD.A.2, 4.MD.A.1",
    wrm="WRM Year 3 · Spring Block 2 · Step 3",
    prereq=[
        dict(q=f'Find the length.<div class="vis">{meas("pencil", 40, n=5, ppc=50)}</div><p class="frame">{SBOX} cm</p>', a="4 cm", slide="How long is the pencil? ___ cm"),
        dict(q=f'Count the mm in 1 cm.<div class="vis">{zoom_cm(200)}</div><p class="frame">{SBOX} mm</p>', a="10 mm", slide="1 cm = ___ mm"),
        dict(q=f'Circle the longer length.{choices(["5 cm", "5 mm"])}', a="5 cm", slide="Which is longer: 5 cm or 5 mm?"),
    ],
    intro=dict(
        vocab=[("centimeter", "cm: 1 cm = 10 mm"), ("millimeter", "mm: the small spaces on a ruler"), ("ruler", "a tool to measure length; start at 0")],
        svg=meas("crayon", 35, n=5, ppc=60),
        rule="Start at 0. Count the whole centimeters. Then count the extra millimeters. Say the cm first, then the mm.",
        stem="The ___ is ___ cm and ___ mm long.",
    ),
    ido=[
        dict(wide=True, prompt="Find the length of the eraser.", svg=meas("eraser", 50, n=6), work=frame("The eraser is {B} cm long."), a="5 cm (exact: no extra mm)",
             notes="DO: Find 0. Follow the red line to 5. SAY: 'It ends at a long mark: exactly 5 cm. No extra millimeters.'"),
        dict(wide=True, prompt="Find the length of the crayon.", svg=meas("crayon", 28, n=4, ppc=56), work=CM_MM, a="2 cm and 8 mm",
             notes="THINK ALOUD: 'Whole centimeters: 1, 2. Then the small spaces: the 5 mm mark is 5, then 6, 7, 8.' SAY: '2 cm and 8 mm.'"),
        dict(prompt="Esraa says the straw is 95 cm long. Find the right length.", wide=True, svg=meas("straw", 95, n=10, mmlab=True),
             work=CM_MM, a="95 mm = 9 cm and 5 mm (not 95 cm)",
             notes="ASK: 'Look at the numbers. Is this ruler in cm or mm?' (mm). SAY: '95 mm. 10 mm make 1 cm, so 9 cm and 5 mm.'"),
    ],
    wedo=[
        dict(wide=True, prompt="Find the length of the pencil.", svg=meas("pencil", 45, n=5, ppc=52), work=CM_MM, a="4 cm and 5 mm",
             notes="Partners: A finds the last whole cm, B counts the extra mm from the 5 mm mark. ASK: 'How does the 5 mm mark help?'"),
        dict(wide=True, prompt="Find the length of the ribbon.", svg=meas("ribbon", 37, n=5, ppc=52), work=CM_MM, a="3 cm and 7 mm",
             notes="Choral: 'The ribbon is 3 cm and 7 mm long.' ASK: 'Past the 5 mm mark: 6, 7.'"),
        dict(prompt="Use a real ruler. Draw a line 5 cm and 6 mm long.", wide=True, work=DRAW, a="A line 56 mm long (check with a ruler).",
             notes="DO: Model: dot at 0, count 5 cm, then 6 small spaces, dot, join with the ruler. Partners check each other's line."),
        dict(prompt="Circle the length that is the same as 4 cm and 5 mm.", work=choices(["45 mm", "45 cm", "9 mm"]), a="45 mm",
             notes="ASK: '4 cm is how many mm?' (40). '40 mm and 5 mm more: 45 mm.' SAY: 'Same length, written a new way.'"),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the pencil.", wide=True, svg=meas("pencil", 85, n=10), work=CM_MM, a="8 cm and 5 mm"),
        dict(wide=True, stars=1, prompt="Find the length of the crayon.", svg=meas("crayon", 49, n=6, ppc=46), work=CM_MM, a="4 cm and 9 mm"),
        dict(wide=True, stars=1, prompt="Find the length of the marker.", svg=meas("marker", 32, n=4, ppc=56), work=CM_MM, a="3 cm and 2 mm"),
        dict(stars=2, prompt="Find the length of A and B.", wide=True, svg=meas_set([("A", "glue", 64), ("B", "brush", 23)], 8, ppc=50),
             work=frame("A: {B} cm and {B} mm") + frame("B: {B} cm and {B} mm"), a="A: 6 cm and 4 mm · B: 2 cm and 3 mm"),
        dict(stars=2, prompt="Use a real ruler. Draw a line 5 cm and 7 mm long.", wide=True, work=DRAW, a="A line 57 mm long (check with a ruler)."),
        dict(stars=2, prompt="This ruler shows mm. Write the length in cm and mm.", wide=True, svg=meas("stick", 63, n=8, mmlab=True, ppc=48),
             work='<p class="big">63 mm</p>' + frame("= {B} cm and {B} mm"), a="6 cm and 3 mm"),
        dict(stars=3, prompt="Bilal says the glue stick is 6 cm and 4 mm long. Is Bilal right? Circle.", wide=True, svg=meas("glue", 64, n=8, start=6, ppc=48),
             work=choices(["Yes", "No"]) + frame("It is {B} cm and {B} mm long."),
             a="No. The glue stick starts at 6 mm, not at 0. 64 − 6 = 58 mm, so it is 5 cm and 8 mm long."),
        dict(stars=3, prompt="This is Sara's line: 5 cm and 4 mm. Omar's line is 5 mm shorter. Find the length of Omar's line.",
             wide=True, svg=meas("ribbon", 54, n=7, ppc=56, color="#7cc16b", oh=12), work=frame("Omar's line: {B} cm and {B} mm"), a="4 cm and 9 mm (49 mm)"),
    ],
    exit=[
        dict(wide=True, prompt="Find the length of the straw.", svg=meas("straw", 35, n=5, ppc=60), work=CM_MM, a="3 cm and 5 mm"),
        dict(prompt="Is 85 mm the same length as 8 cm and 5 mm? Circle.", work=choices(["Yes", "No"]) + frame("8 cm = {B} mm"),
             a="Yes. 8 cm = 80 mm, and 80 mm + 5 mm = 85 mm."),
    ],
)

# ---------- Guide D (Y3 Spr B2 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y3 · Spring · Block 2 · Step 3 · Measure in centimeters and millimeters"
L["guide_url"] = "https://drive.google.com/file/d/1OZVviIOocMvOlwtkNCRtmFquojgf1kHS/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Measure from 0, read the whole centimeters, then count the extra millimeters, and say it: “The ___ is ___ cm and ___ mm long.”</p>
<div class="dnm"><b>Do not miss:</b> the rulers on the sheet and slides are pictures, NOT true size. Practice the reading on the pictures, then measure REAL objects with a REAL ruler (pencils, erasers, glue sticks). Start at 0, not at the ruler's edge. Check the scale: a ruler in mm (10, 20, 30) is not in cm.</div>
<h4>Key model</h4><p>A cm ruler with mm marks; the longer 5 mm mark is a landmark to count from. 1 cm = 10 mm.</p>
<h4>Avoid</h4><p>Adding or subtracting lengths, or converting beyond 1 cm = 10 mm (later steps). Writing “5 cm and 0 mm”: say “exactly 5 cm”.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: add, money, multiply, time.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Read a whole-cm length from 0.</li><li>1 cm = 10 mm.</li><li>cm is longer than mm.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot read a whole-cm length from 0, fix that first with a real ruler. Every “cm and mm” reading depends on it.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>centimeter (cm)</b> = 1 cm = 10 mm</li><li><b>millimeter (mm)</b> = the small spaces on a ruler</li><li><b>ruler</b> = a tool to measure length; start at 0</li></ul>
<h4>Teacher words</h4><ul><li>“Which side of the ruler? Are you at 0?”</li><li>“Is it an exact number of centimeters?”</li><li>“How many millimeters past the last centimeter?”</li><li>“How does the 5 mm mark help you count?”</li></ul>
<h4>Routine</h4><p>cm side, start at 0, read the whole cm, count the extra mm, say “___ cm and ___ mm”, write it. Choral, partner, alone. Pictures first, then real objects with real rulers.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>A whole-cm object: the eraser is exactly 5 cm.</li><li>Not a whole cm: 2 cm and 8 mm (count from the 5 mm mark).</li><li>The scale trap: a ruler in mm. 95 mm = 9 cm and 5 mm, not 95 cm.</li></ol>
<h4>Watch for</h4><ul><li><b>Reads a mm ruler as cm:</b> “Look at the numbers: 10, 20, 30. This ruler is in mm.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A says the whole cm, B counts the extra mm; both say the length. Then each draws a line with a real ruler and the partner checks it.</p>
<h4>Watch for</h4><ul><li><b>Writes mm before cm:</b> “Centimeters first, then millimeters.”</li><li><b>Miscounts the mm:</b> “Start at the 5 mm mark. Count on.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real cm/mm rulers and objects on the tables. Read each question aloud. For the drawing problems students MUST use a real ruler: the sheet's rulers are not true size.</p>
<h4>Skip if overloaded</h4><p>Protect: measure and record one length as “___ cm and ___ mm”. Leave Bilal's start-not-at-0 and Sara and Omar (★★★) until measuring is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>Straw: 3 cm and 5 mm. Shows: reads whole cm, then extra mm, cm first.</li><li>85 mm is the same as 8 cm and 5 mm. Shows: the same length written two ways.</li></ul>
<h4>Show call</h4><p>Show a crayon box on a mm ruler ending at 75. Esraa says “75 cm”. “Do you agree? Why not?” (75 mm = 7 cm and 5 mm.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. The ruler pictures are not true size: never put a real ruler on them. Draw lines with a real ruler.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ cm and ___ mm long.” “It is exactly ___ cm.” “___ mm is the same as ___ cm and ___ mm.”</p><h4>Support</h4><p>Real cm/mm rulers, pencils, erasers, glue sticks, straws; a big 1 cm card with 10 mm spaces.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read the boxes aloud. Have base ten, play dirham coins (1, 5, 10, 25, 50 dh), counters and a clock on the table.")
L["learn_guide"] = _gd(intro="In this part we learn 3 words: centimeter, millimeter, ruler.",
    point="1 cm is 10 small spaces of 1 mm, so a length is whole centimeters and some extra millimeters. The ruler pictures are not true size.",
    ell="Pre-teach 3 words: centimeter (cm), millimeter (mm), ruler. Show 1 cm with finger and thumb, then 1 mm.",
    student="“The ___ is ___ cm and ___ mm long.” Rehearse: choral, partner, on your own.",
    tier2="Give a real ruler and a real crayon. Measure together before the pictures: whole cm first, then the extra mm.",
    watch="Students who start at the ruler's edge. Response: “Find 0 first. Put the end of the object on 0.”")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we read a whole-cm length.",
        steps=["Find 0.", "Follow the red line at the tip.", "Read 4. Write 4 cm."],
        tools=[RU(40)], point="Start at 0; read the number at the end.", say="“Where does it start? Where does it end?”",
        ell="Frame: “It is ___ cm long.”", tier2="Count the cm spaces: 1, 2 ... 6.",
        watch="Reading 5 (the last number on the ruler). Response: “Read the number at the red line.”",
        stuck="Gate: measure 3 real objects from 0 with a real ruler first."),
    _gd(intro="In this problem we count the millimeters in 1 centimeter.",
        steps=["Find 0 and 1.", "Count the small spaces.", "Write 10."],
        tools=[RU(10, n=2)], point="1 cm = 10 mm: 10 small spaces fill 1 cm.", say="“How many small spaces in 1 cm?”",
        ell="Frame: “1 cm is ___ mm.”", tier2="Touch each space as you count.",
        watch="Counting the marks (11). Response: “Count the spaces, not the lines.”"),
    _gd(intro="In this problem we find the longer length.",
        steps=["Both say 5.", "cm is a bigger unit than mm.", "Circle 5 cm."],
        tools=[RU(50, n=6)], point="Same number, bigger unit: 5 cm is longer, because 1 cm is 10 mm.", say="“Which unit is bigger?”",
        ell="Show 1 cm and 1 mm with fingers. Frame: “___ is longer.”", tier2="Show 5 cm and 5 mm on a real ruler.",
        watch="Saying they are the same. Response: “Show me 5 mm on the ruler. Now 5 cm.”"),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we measure an eraser. It is a whole number of centimeters.",
        steps=["Check: the eraser starts at 0.", "Follow the red line: 5.", "It ends on a long mark.", "Write 5 cm."],
        tools=[RU(50, "stick")], point="It ends on a cm mark: exactly 5 cm, no extra mm.", say="“Is it an exact number of centimeters?”",
        student="“The eraser is exactly 5 cm long.”", ell="Teach “exactly”: no small spaces left over.",
        tier2="Measure a real eraser together.", watch="Writing 5 cm and 0 mm. Response: “It is exact. Just say 5 cm.”"),
    _gd(intro="In this problem we measure a crayon in cm and mm.",
        steps=["Start at 0.", "Count the whole cm: 1, 2.", "From 2, find the 5 mm mark: 5.", "Count on: 6, 7, 8. Write 2 cm and 8 mm."],
        tools=[RU(28, "crayon")], point="A length is whole cm plus extra mm; the 5 mm mark saves counting.",
        say="“How many millimeters past the last centimeter?”", student="“The crayon is 2 cm and 8 mm long.”",
        ell="Point: long mark = cm, small marks = mm. Frame: “___ cm and ___ mm.”",
        tier2="Forced choice: “Is it nearer 2 cm or 3 cm?” Then count the extra mm.",
        watch="Writing 3 cm (the next number). Response: “Is it past 3? Read the last whole cm: 2.”"),
    _gd(intro="In this problem we find Esraa's mistake. The ruler is in mm.",
        steps=["Read the numbers: 10, 20, 30. The ruler shows mm.", "The straw ends at 95: 95 mm.", "10 mm = 1 cm, so 90 mm = 9 cm.", "Write 9 cm and 5 mm."],
        tools=[RU(95, "stick")], point="Check the scale: 95 mm = 9 cm and 5 mm, not 95 cm, because each 10 mm is 1 cm.",
        say="“Is this ruler in cm or mm? How do you know?”", student="“95 mm is the same as 9 cm and 5 mm.”",
        ell="Point to the “mm” on the ruler. Frame: “Esraa is wrong. It is ___ mm.”",
        tier2="Hold a real 95 mm straw: “Is it as long as your arm? 95 cm is very long!”",
        watch="Agreeing with 95 cm. Response: “Look at the numbers on the ruler: 10, 20 ... It is in mm.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we measure a pencil in cm and mm.",
        steps=["Start at 0.", "Count the whole cm: 4.", "The end is on the 5 mm mark.", "Write 4 cm and 5 mm."],
        tools=[RU(45)], point="The 5 mm mark is halfway between two cm marks: a landmark.", say="“How does the 5 mm mark help?”",
        student="“The pencil is 4 cm and 5 mm long.”", ell="Frame: “___ cm and ___ mm.”", tier2="Color the 5 mm marks on a real ruler.",
        watch="Writing 5 mm and 4 cm. Response: “cm first, then mm.”"),
    _gd(intro="In this problem we measure a ribbon in cm and mm.",
        steps=["Start at 0.", "Count the whole cm: 3.", "From the 5 mm mark count on: 6, 7.", "Write 3 cm and 7 mm."],
        tools=[RU(37, "ribbon")], point="Read whole cm, then count on from the 5 mm mark.", say="“Past the 5 mm mark: 6, 7.”",
        student="“The ribbon is 3 cm and 7 mm long.”", ell="Choral read the stem.", tier2="Point to each mm with a pencil tip.",
        watch="Counting from 0 each time for the mm. Response: “Start at 3 cm. Count only the small spaces after it.”"),
    _gd(intro="In this problem we draw a line 5 cm and 6 mm long with a real ruler.",
        steps=["Put a dot at 0 on your real ruler.", "Count 5 cm.", "Count on 6 small spaces. Put a dot.", "Join the dots with the ruler."],
        tools=[RU(56)], point="Drawing a length is measuring backwards: start at 0, stop at 5 cm and 6 mm. Use a real ruler: it is true size.",
        say="“Where do you start? Where do you stop?”", student="“My line is 5 cm and 6 mm long.”",
        ell="Teach “dot” and “join”. Frame: “I start at 0. I stop at ___.”", tier2="Hold the ruler for the student; they draw the dots.",
        watch="Starting the line at the ruler's edge. Response: “Put your dot at 0, not at the edge.”"),
    _gd(intro="In this problem we write 4 cm and 5 mm in mm.",
        steps=["1 cm = 10 mm, so 4 cm = 40 mm.", "Add the 5 mm: 45 mm.", "Circle 45 mm."],
        tools=[RU(45)], point="The same length can be written two ways: 4 cm and 5 mm = 45 mm.", say="“4 cm is how many mm?”",
        student="“4 cm and 5 mm is the same as 45 mm.”", ell="Read each choice aloud.", tier2="Count in 10s on the ruler: 10, 20, 30, 40, then 5 more.",
        watch="Circling 45 cm. Response: “45 cm is very long. Check the unit.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we measure a long pencil.",
        steps=["Start at 0.", "Count the whole cm: 8.", "The end is on the 5 mm mark.", "Write 8 cm and 5 mm."],
        tools=[RU(85)], point="Whole cm first, then the extra mm.", ell="Frame: “The pencil is ___ cm and ___ mm long.”",
        tier2="Measure a real pencil the same way.", tell="“Find the last long mark before the red line.”",
        watch="Writing 9 cm and 5 mm. Response: “Is it past 9? Read the last whole cm.”"),
    _gd(intro="In this problem we measure a crayon.",
        steps=["Start at 0.", "Count the whole cm: 4.", "Count on from the 5 mm mark: 6, 7, 8, 9.", "Write 4 cm and 9 mm."],
        tools=[RU(49, "crayon")], point="9 mm is 1 mm before 5 cm.", ell="Frame: “___ cm and ___ mm.”", tier2="Count back from 5 cm: 1 small space.",
        tell="“It is nearly 5 cm. How many mm past 4 cm?”", watch="Writing 5 cm. Response: “It does not reach 5. 4 cm and how many mm?”"),
    _gd(intro="In this problem we measure a marker.",
        steps=["Start at 0.", "Count the whole cm: 3.", "Count the small spaces: 1, 2.", "Write 3 cm and 2 mm."],
        tools=[RU(32)], point="Few extra mm: count from the cm mark.", ell="Frame: “___ cm and ___ mm.”", tier2="Point to each small space.",
        tell="“Say the cm first, then the mm.”", watch="Writing 2 cm and 3 mm. Response: “Which is the whole cm? Which is the mm?”"),
    _gd(intro="In this problem we measure 2 objects on one ruler.",
        steps=["Find object A. Follow its red line.", "Write A in cm and mm.", "Find object B. Follow its red line.", "Write B in cm and mm."],
        tools=[RU(64), RU(23)], point="★★ Each object starts at 0; follow its own red line.", ell="Frame: “A is ___ cm and ___ mm long.”",
        tier2="Cover B while you measure A.", tell="“Use the right red line for each letter.”",
        watch="Reading B's line for A. Response: “Put your finger on A. Follow its line down.”"),
    _gd(intro="In this problem we draw a line 5 cm and 7 mm long.",
        steps=["Use a real ruler.", "Dot at 0.", "Count 5 cm, then 7 small spaces. Dot.", "Join the dots."],
        tools=[RU(57)], point="★★ Draw a length from 0 with a real ruler: the picture rulers are not true size.",
        ell="Frame: “I start at 0. I stop at 5 cm and 7 mm.”", tier2="Mark 5 cm on the real ruler with a sticky dot first.",
        tell="“Use your real ruler. Start at 0, not the edge.”", watch="Drawing 7 cm and 5 mm. Response: “cm first: 5. Then 7 mm.”"),
    _gd(intro="In this problem we read a ruler in mm and write the length in cm and mm.",
        steps=["Read the numbers: the ruler shows mm.", "The stick ends at 63 mm.", "60 mm = 6 cm.", "Write 6 cm and 3 mm."],
        tools=[RU(63, "stick")], point="★★ 63 mm = 6 cm and 3 mm, because each 10 mm is 1 cm.", ell="Frame: “63 mm is ___ cm and ___ mm.”",
        tier2="Count in 10s: 10, 20 ... 60 is 6 cm.", tell="“Look at the ruler numbers first: cm or mm?”",
        watch="Writing 63 cm. Response: “The ruler is in mm. How many 10s in 63?”"),
    _gd(intro="In this problem we decide if Bilal measured the right way.",
        steps=["Look at the start of the glue stick: it starts at 6 mm, not at 0.", "Bilal read only the end: 6 cm and 4 mm.", "Count from the start: 64 − 6 = 58 mm.", "Circle No. It is 5 cm and 8 mm."],
        tools=[RU(64, "stick", start=0.6)], point="★★★ The start must be at 0, or count the spaces from the start: 5 cm and 8 mm.", ell="Frame: “Bilal is wrong. It starts at 6 mm. It is ___ cm and ___ mm.”",
        tier2="Show it with a real ruler: line up at the edge, then at 0.", tell="“Check the start, then the end.”",
        watch="Circling Yes. Response: “Where does the glue stick start? Is that 0?”", reveals="Knows to start at 0. Skip if overloaded."),
    _gd(intro="In this problem we find a length 5 mm shorter.",
        steps=["Sara: 5 cm and 4 mm = 54 mm.", "Omar: 5 mm shorter.", "54 − 5 = 49 mm.", "49 mm = 4 cm and 9 mm."],
        tools=[RU(54, "ribbon"), NL(44, 54, 49)], point="★★★ Count back 5 mm on the ruler: 4 cm and 9 mm.",
        ell="Teach “shorter”. Frame: “Omar's line is ___ cm and ___ mm.”", tier2="Count back 5 small spaces from the red line.",
        tell="“Shorter: count back. You will go past 5 cm.”", watch="Writing 5 cm and 9 mm. Response: “Count back past the 5 cm mark.”",
        reveals="Uses the ruler as a number line. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a straw in cm and mm.",
        steps=["Start at 0.", "Count the whole cm: 3.", "The end is on the 5 mm mark.", "Write 3 cm and 5 mm."],
        tools=[RU(35, "stick")], point="Read whole cm, then extra mm; cm first.", reveals="3 cm and 5 mm. Students who write 35 cm or 4 cm need the ruler routine again.",
        ell="Read aloud.", tier2="Read aloud; allow a real ruler.", watch="Writing 5 cm and 3 mm. Note it for tomorrow."),
    _gd(intro="In this problem we check if 85 mm is the same as 8 cm and 5 mm.",
        steps=["8 cm = 80 mm.", "80 mm and 5 mm is 85 mm.", "Circle Yes."],
        tools=[RU(85)], point="The same length written two ways.", reveals="Yes; 8 cm = 80 mm. Students who say No think the numbers must match.",
        ell="Read aloud.", tier2="Allow the ruler: find 85 mm and 8 cm 5 mm.", watch="Circling No. Note it; do not correct during the exit ticket."),
]): p["guide"] = g

# ---------- Spaced warm-up: 4 boxes, boxes 1-2 easier, 3-4 harder. Never today's skill.
L["warm4"] = [
    dict(q='<p class="big">46 + 7 =</p>', a="53", slide="46 + 7 = ___", strand="Add", when="fluency", calc=True),
    dict(q=f'Count the money.<div class="vis">{coins_svg([25, 10, 5, 1, 1], grade="Grade 2")}</div><p class="frame">{BOX} dirhams</p>', a="42 dirhams",
         slide="Count the money: 25 dh, 10 dh, 5 dh, 1 dh, 1 dh. ___ dirhams", strand="Money", when="last term", calc=False),
    dict(q='<p class="big">4 × 3 =</p>', a="12", slide="4 × 3 = ___", strand="Multiply", when="last month", calc=True),
    dict(q=f'<p class="big">half an hour = {BOX} minutes</p>', a="30", slide="Half an hour = ___ minutes", strand="Time", when="last week", calc=False),
]
L["warm"] = [dict(low=w, high=w) for w in L["warm4"]]
L["warm_domains"] = [w["strand"] for w in L["warm4"]]
L["student_intro"] = "In this lesson we will measure lengths in centimeters and millimeters."


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, CONV, NLJ, BUN, TF, ARR, EQG, CLK  # noqa: E402


def _r(end, obj="pencil", start=0, length=10):
    return {"k": "ruler", "unit": "cm", "mm": True, "length": length, "start": start, "end": end, "object": obj}


def _cm(end, obj):
    c, m = int(end), round(end * 10) % 10
    return S([f"Lay a real {obj} on a ruler at 0.", f"Read the last full cm: {c}. Count the small marks after it: {m} mm."],
             [f"Draw the {obj} on a ruler line. Ring the {c} cm mark.", f"Count {m} small marks on to the end."], "“Count the cm, then the mm.”", [_r(end, obj), CONV("cm-mm", [1, c])])


def _draw(c, m):
    return S([f"Put the ruler down. Make a dot at 0.", f"Count to {c} cm, then {m} small marks on. Make a dot. Join the dots."],
             [f"Draw a line and check it: it ends {m} mm past {c} cm."], f"“{c} cm and {m} mm is {10 * c + m} mm.”", [_r(c + m / 10, "pencil")])


close_gaps(L, {
    "prereq": [
        S(["Lay a pencil on a ruler at 0. Read the end: 4."], ["Draw the pencil from 0. Count the cm spaces."], "“Start at 0.”", [_r(4.0, length=10)]),
        S(["Look at 1 cm on a ruler. Count the small marks inside: 10."], ["Draw 1 cm. Draw 10 small marks inside."], "“10 mm make 1 cm.”", [_r(1.0, length=2), CONV("cm-mm", [1])]),
        S(["Show 5 cm on a ruler, then 5 small marks."], ["Draw 5 cm and 5 mm side by side."], "“1 cm is 10 mm, so 5 cm is longer.”", [_r(5.0, length=6), CONV("cm-mm", [5])]),
    ],
    "ido": [
        S(["Lay an eraser on a ruler at 0. It ends on 5 exactly."], ["Draw it on a ruler line. No small marks after 5."], "“Exactly 5 cm: 0 mm more.”", [_r(5.0, "stick")]),
        _cm(2.8, "crayon"),
        S(["Lay a straw on a ruler at 0. It ends at 9 cm and 5 small marks.", "Compare with a meter stick: 95 cm is far longer."], ["Draw it on a ruler. Count 9 cm, then 5 mm."], "“95 mm is 9 cm and 5 mm, not 95 cm.”", [_r(9.5, "stick", length=11), CONV("cm-mm", [1, 9])]),
    ],
    "wedo": [
        _cm(4.5, "pencil"), _cm(3.7, "ribbon"), _draw(5, 6),
        S(["Build 4 cm and 5 mm on a ruler: 4 big spaces and 5 small marks.", "Count all the small marks: 45."], ["Draw it. Write 40 mm + 5 mm."], "“4 cm is 40 mm. 40 + 5 = 45 mm.”", [_r(4.5), CONV("cm-mm", [4])]),
    ],
    "youdo": [
        _cm(8.5, "pencil"), _cm(4.9, "crayon"), _cm(3.2, "pencil"),
        S(["Measure A and B one at a time, each from 0."], ["Draw each on a ruler line. Count cm, then mm."], "“Count the cm, then the mm.”", [_r(6.4), _r(2.3)]),
        _draw(5, 7),
        S(["Count the mm on the ruler: 63.", "Every 10 mm is 1 cm: 6 cm and 3 mm."], ["Ring each group of 10 mm. Count the groups."], "“60 mm is 6 cm. 3 mm left.”", [_r(6.3, "stick"), CONV("cm-mm", [1, 6])]),
        S(["Slide the glue stick to start at 0.", "Now read the end: 5 cm and 8 mm."], ["Draw it. Ring where it starts: 6 mm, not 0. Count 58 small spaces."], "“Start at 0, or count the spaces.”", [_r(6.4, "stick", start=0.6)]),
        S(["Draw Sara's line: 54 mm.", "Rub out 5 mm from the end: 49 mm."], ["Draw a mm line 44 to 54. Jump back 5 from 54."], "“5 mm shorter: take away 5 mm.”", [_r(5.4, "ribbon"), NLJ(44, 54, 1, [[54, 49, "−5"]])]),
    ],
    "exit": [
        _cm(3.5, "stick"),
        S(["Show 8 cm on a ruler: 80 small marks. 5 more: 85."], ["Draw 8 cm and 5 mm. Write 80 + 5."], "“8 cm is 80 mm.”", [_r(8.5), CONV("cm-mm", [8])]),
    ],
}, [
    dict(intro="In this box we add 46 + 7.", steps=["Take 4 from 7 to make 50.", "50 + 3 = 53."], point="Make the next ten first.",
         ell="Frame: “46 + 7 = ___.”", tier2="Use a ten frame.", watch="Writing 43 or 413. Response: “Count on from 46.”", tools=[NLJ(45, 55, 1, [[46, 50, "+4"], [50, 53, "+3"]])],
         support=S(["Build 46. Add 4 cubes to make a ten: 50. Add 3 more: 53."], ["Draw a line. Jump +4 to 50, then +3."], "“Make the next ten.”", [BUN(46), TF(6, 7)])),
    dict(intro="In this box we count the money.", steps=["25.", "35, 40.", "41, 42."], point="Count the biggest coins first, then count on.",
         ell="Frame: “There are ___ dirhams.”", tier2="Use play coins.", watch="Writing 5. Response: “What is each coin worth?”", tools=[{"k": "coins", "coins": [25, 10, 5, 1, 1]}],
         support=S(["Use play coins. Count on: 25, 35, 40, 41, 42."], ["Write the total under each coin."], "“Count the value.”", [{"k": "coins", "coins": [25, 10, 5, 1, 1]}])),
    dict(intro="In this box we find 4 × 3.", steps=["4 groups of 3.", "Count in 3s: 3, 6, 9, 12."], point="4 × 3 is 4 groups of 3.",
         ell="Frame: “4 groups of 3 is ___.”", tier2="Make 4 groups of 3 cubes.", watch="Writing 7 (adds). Response: “Count every cube.”", tools=[EQG(4, 3)],
         support=S(["Put 3 cubes on each of 4 plates. Count in 3s."], ["Draw 4 circles of 3 dots."], "“4 threes is 12.”", [ARR(4, 3)])),
    dict(intro="In this box we say how many minutes in half an hour.", steps=["1 hour is 60 minutes.", "Half of 60 is 30."], point="The long hand goes half way around: 30 minutes.",
         ell="Frame: “Half an hour is ___ minutes.”", tier2="Count in 5s from 12 to 6.", watch="Writing 50 or 15. Response: “Count in 5s to the 6.”", tools=[CLK("3:00", "3:30")],
         support=S(["Set a clock to 3:00. Move the long hand to 6: 30."], ["Draw the clock. Shade half."], "“Half way around is 30 minutes.”", [CLK("3:00", "3:30")])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The cm and mm ruler first, then a double number line (cm and mm), then the unit table.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "numberline", "from": 45, "to": 55, "step": 1, "labels": "all", "jumps": [[46, 50, "+4"], [50, 53, "+3"]]}, {"k": "bundles", "tens": 4, "ones": 6}, {"k": "tenframe", "count": 6, "count2": 7, "frames": 2}],
        [{"k": "coins", "coins": [25, 10, 5, 1, 1]}, {"k": "numberline", "from": 25, "to": 42, "step": 1, "labels": [25, 35, 40, 41, 42], "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 41, "+1"], [41, 42, "+1"]]}],
        [{"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 3, "labels": "all", "jumps": [[0, 3, "+3"], [3, 6, "+3"], [6, 9, "+3"], [9, 12, "+3"]]}],
        [{"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "timeline", "start": "3:00", "end": "3:30", "ticks": 5}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.0, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4, 40]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 4]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 2, "start": 0, "end": 1.0, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 2, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 20, "step": 10, "label": "mm"}, "pairs": [[1, 10]]}, {"k": "convert", "pair": "cm-mm", "rows": [1]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 6, "start": 0, "end": 5.0, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5, 50]]}, {"k": "convert", "pair": "cm-mm", "rows": [5]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.0, "object": "stick"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5, 50]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 5]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 2.8, "object": "crayon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2.8, 28]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 11, "start": 0, "end": 9.5, "object": "stick"}, {"k": "doublenumberline", "top": {"from": 0, "to": 10, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 100, "step": 10, "label": "mm"}, "pairs": [[9.5, 95]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 9]}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.5, 45]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.7, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.7, 37]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 3]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.6, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.6, 56]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 5]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.5, 45]]}, {"k": "convert", "pair": "cm-mm", "rows": [4]}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8.5, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[8.5, 85]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 8]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.9, "object": "crayon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.9, 49]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 4]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.2, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.2, 32]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 3]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6.4, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.4, 64]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 6]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.7, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.7, 57]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 5]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6.3, "object": "stick"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.3, 63]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0.6, "end": 6.4, "object": "stick"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[0.6, 6], [6.4, 64]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.4, "object": "ribbon"}, {"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.4, 54]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 5]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.5, "object": "stick"}, {"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.5, 35]]}, {"k": "convert", "pair": "cm-mm", "rows": [1, 3]}],
        [{"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8.5, "object": "pencil"}, {"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[8.5, 85]]}, {"k": "convert", "pair": "cm-mm", "rows": [8]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ([{"k": "base10", "a": 46, "b": 7, "op": "+"}, {"k": "bundles", "tens": 4, "ones": 6}], {"k": "numberline", "from": 45, "to": 55, "step": 1, "labels": "all", "jumps": [[46, 50, "+4"], [50, 53, "+3"]]}),
        ({"k": "coins", "coins": [25, 10, 5, 1, 1]}, {"k": "numberline", "from": 25, "to": 42, "step": 1, "labels": [25, 35, 40, 41, 42], "jumps": [[25, 35, "+10"], [35, 40, "+5"], [40, 41, "+1"], [41, 42, "+1"]]}),
        ({"k": "equalgroups", "groups": 4, "each": 3, "total": 12}, {"k": "array", "rows": 4, "cols": 3, "showTotal": True}),
        ({"k": "clock", "time": "3:00", "to": "3:30"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.0, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 2, 4]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 2, "start": 0, "end": 1.0, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [1]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 6, "start": 0, "end": 5.0, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [5]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.0, "object": "stick"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5, 50]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.0, "object": "stick"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 2.8, "object": "crayon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 3, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 30, "step": 10, "label": "mm"}, "pairs": [[2.8, 28]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 2.8, "object": "crayon"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 11, "start": 0, "end": 9.5, "object": "stick"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 9]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.5, 45]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.7, "object": "ribbon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.7, 37]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.7, "object": "ribbon"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.6, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.6, 56]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.6, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.5, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [4]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8.5, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 9, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 90, "step": 10, "label": "mm"}, "pairs": [[8.5, 85]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8.5, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.9, "object": "crayon"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 5, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 50, "step": 10, "label": "mm"}, "pairs": [[4.9, 49]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 4.9, "object": "crayon"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.2, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.2, 32]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.2, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6.4, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 70, "step": 10, "label": "mm"}, "pairs": [[6.4, 64]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6.4, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.7, "object": "pencil"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 6, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 60, "step": 10, "label": "mm"}, "pairs": [[5.7, 57]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.7, "object": "pencil"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 6.3, "object": "stick"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 6]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0.6, "end": 6.4, "object": "stick"}, {"k": "convert", "pair": "cm-mm", "rows": [1, 5]}),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 5.4, "object": "ribbon"}, {"k": "numberline", "from": 44, "to": 54, "step": 1, "labels": "all", "marks": [49]}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.5, "object": "stick"}, [{"k": "doublenumberline", "top": {"from": 0, "to": 4, "step": 1, "label": "cm"}, "bottom": {"from": 0, "to": 40, "step": 10, "label": "mm"}, "pairs": [[3.5, 35]]}, {"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 3.5, "object": "stick"}]),
        ({"k": "ruler", "unit": "cm", "mm": True, "length": 10, "start": 0, "end": 8.5, "object": "pencil"}, {"k": "convert", "pair": "cm-mm", "rows": [8]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='number', prompt='Show the answer to 46 + 7 with your number cards.', choices=[52, 53, 54], answer=53, correct_when='Shows 53 (the number cards): 53', tool={'k': 'numberline', 'from': 45, 'to': 55, 'step': 1, 'labels': 'all', 'jumps': [[46, 50, '+4'], [50, 53, '+3']]}),
        dict(mode='tap', card='word', prompt='Point to how much money.', choices=['32 dirhams', '42 dirhams', '52 dirhams'], answer='42 dirhams', correct_when='Points to or taps 42 dirhams: 42 dirhams', tool={'k': 'coins', 'coins': [25, 10, 5, 1, 1]}),
        dict(mode='hold_up', card='number', prompt='Show the answer to 4 × 3 with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 4, 'each': 3, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'clock', 'time': '3:00', 'to': '3:30'}),
    ],
    "prereq": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 cm (fingers or the 4 card): 4 cm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 4.0, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 mm (fingers or the 10 card): 10 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 2, 'start': 0, 'end': 1.0, 'object': 'pencil'}),
        dict(mode='hold_up', card='word', prompt='Show the card: 5 cm or 5 mm?', choices=['5 cm', '5 mm'], answer='5 cm', correct_when='Shows 5 cm: 5 cm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 6, 'start': 0, 'end': 5.0, 'object': 'pencil'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 cm (fingers or the 5 card): 5 cm (exact: no extra mm)', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 5.0, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}, {'prompt': '2 cm and ___ mm.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}], correct_when='Says 2 cm and 8 mm (or holds up the number cards): 2 cm and 8 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 2.8, 'object': 'crayon'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[94, 95, 96], answer=95, correct_when='Shows 95 mm (the number cards): 95 mm = 9 cm and 5 mm (not 95 cm)', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 11, 'start': 0, 'end': 9.5, 'object': 'stick'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 cm and ___ mm.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 4 cm and 5 mm (or holds up the number cards): 4 cm and 5 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 4.5, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 cm and ___ mm.', 'choices': [6, 7, 8], 'answer': 7, 'card': 'fingers'}], correct_when='Says 3 cm and 7 mm (or holds up the number cards): 3 cm and 7 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 3.7, 'object': 'ribbon'}),
        dict(mode='build', prompt='Use the ruler to show a line 5 cm and 6 mm long.', correct_when='Builds it: A line 56 mm long (check with a ruler).', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 5.6, 'object': 'pencil'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[44, 45, 46], answer=45, correct_when='Shows 45 mm (the number cards): 45 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 4.5, 'object': 'pencil'}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [7, 8, 9], 'answer': 8, 'card': 'fingers'}, {'prompt': '8 cm and ___ mm.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 8 cm and 5 mm (or holds up the number cards): 8 cm and 5 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 8.5, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 cm and ___ mm.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 4 cm and 9 mm (or holds up the number cards): 4 cm and 9 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 4.9, 'object': 'crayon'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 cm and ___ mm.', 'choices': [1, 2, 3], 'answer': 2, 'card': 'fingers'}], correct_when='Says 3 cm and 2 mm (or holds up the number cards): 3 cm and 2 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 3.2, 'object': 'pencil'}),
        dict(mode='point', prompt='Point to the length of A and B.', correct_when='Points to A: 6 cm and 4 mm · B: 2 cm and 3 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 6.4, 'object': 'pencil'}),
        dict(mode='build', prompt='Use the ruler to show a line 5 cm and 7 mm long.', correct_when='Builds it: A line 57 mm long (check with a ruler).', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 5.7, 'object': 'pencil'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [5, 6, 7], 'answer': 6, 'card': 'fingers'}, {'prompt': '6 cm and ___ mm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}], correct_when='Says 6 cm and 3 mm (or holds up the number cards): 6 cm and 3 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 6.3, 'object': 'stick'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Bilal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no: No. The glue stick does not start at 0.', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0.6, 'end': 6.4, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [3, 4, 5], 'answer': 4, 'card': 'fingers'}, {'prompt': '4 cm and ___ mm.', 'choices': [8, 9, 10], 'answer': 9, 'card': 'fingers'}], correct_when='Says 4 cm and 9 mm (or holds up the number cards): 4 cm and 9 mm (49 mm)', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 5.4, 'object': 'ribbon'}),
    ],
    "exit": [
        dict(mode='hold_up', card='fingers', prompt='Show each answer with your fingers or number cards, one at a time.', steps=[{'prompt': '___ cm and ... mm.', 'choices': [2, 3, 4], 'answer': 3, 'card': 'fingers'}, {'prompt': '3 cm and ___ mm.', 'choices': [4, 5, 6], 'answer': 5, 'card': 'fingers'}], correct_when='Says 3 cm and 5 mm (or holds up the number cards): 3 cm and 5 mm', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 3.5, 'object': 'stick'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 85 mm the same length as 8 cm and 5 mm?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes: Yes. 8 cm = 80 mm, and 80 mm + 5 mm = 85 mm.', tool={'k': 'ruler', 'unit': 'cm', 'mm': True, 'length': 10, 'start': 0, 'end': 8.5, 'object': 'pencil'}),
    ],
})

# g2-sheet-pictures (5 Dec): the picture the child reads prints large on paper, as on the slide (defs/_pic_size.py).
from defs._pic_size import focus_on_paper as _focus  # noqa: E402
_focus(L, 40, 150, which=[('ido', 0), ('ido', 1)], wide=True)
