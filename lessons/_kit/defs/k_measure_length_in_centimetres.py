"""Kindergarten · Measure length in centimeters (US spelling everywhere; the WRM step is "Measure length in centimetres").
Sources: WRM Y1 Spring Block 4 (Length and height) Step 3 teaching slides, worksheet, TA pre-teach, TA worksheet,
answers, true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: plain objects lying on
a 0 to 15 cm ruler with dashed lines from their ends, a cube tower beside an upright ruler, Nasser's line that does
not start at 0. Whole centimeters only (and the nearest cm in We Do): no mm, no half-cm, no meters."""
import svg
from lessons import SBOX, choices, _gd
from defs._cc_b2 import measure, ruler_body, F, INK, QRED
from defs._k_w09 import fr
from defs._w07_k import objs, trains
from defs.k_number_bonds_to_10 import wshapes, wpencils
from defs._yb09 import add_intros, add_tools, labels_only

N = 15


def cm(kind, length, start=0, n=N, color=None, ppu=32):
    """an object on a cm ruler (labels only: no write-in cells in the picture)."""
    return labels_only(measure(kind, length, unit="cm", n=n, ppu=ppu, start=start, color=color, word=True))


def two(a, b, n=12):
    """line A above line B, each on its own cm ruler."""
    return svg.stack(cm("ribbon", a, n=n, color="#2e9e4f"), cm("ribbon", b, n=n, color="#e04a3a"), gap=10)


def named_towers(items, bw=64, bh=24, fs=36, gap=40):
    """picture fixes (4 Dec): towers of cubes standing on one line, each with its name and height written big beside
    its top ("Mo 9 cm"), so the heights can be read at print size."""
    H = max(h for _, h, _ in items) * bh + 10
    b, x = "", 6
    for name, h, col in items:
        for i in range(h):
            b += f'<rect x="{x}" y="{H - 4 - (i + 1) * bh}" width="{bw}" height="{bh}" fill="{col}" stroke="{INK}" stroke-width="1.8" data-cell="0"/>'
        ty = H - 4 - h * bh
        b += (f'<text x="{x + bw + 12}" y="{ty + fs * 0.9}" {F} font-size="{fs}" font-weight="700">{name}</text>'
              f'<text x="{x + bw + 12}" y="{ty + fs * 2}" {F} font-size="{fs}" font-weight="700">{h} cm</text>')
        x += bw + 12 + fs * 2.6 + gap
    b += f'<line x1="0" y1="{H - 4}" x2="{x - gap}" y2="{H - 4}" stroke="{INK}" stroke-width="3"/>'
    return svg._svg(round(x - gap + 6), round(H), b)


def tower(h, n=10, ppu=30, col="#f2a900"):
    """a tower of h cubes (1 cm each) beside an upright cm ruler; 0 at the bottom."""
    x0, base = 70, 20 + n * ppu
    b = f'<rect x="{x0}" y="14" width="40" height="{n*ppu+14}" rx="3" fill="#fdf3c4" stroke="{INK}" stroke-width="1.8"/>'
    for i in range(n + 1):
        y = base - i * ppu
        b += f'<line x1="{x0}" y1="{y}" x2="{x0+16}" y2="{y}" stroke="{INK}" stroke-width="1.8"/>'
        b += f'<text x="{x0+30}" y="{y+7}" {F} font-size="18" text-anchor="middle">{i}</text>'
    for i in range(h):
        y = base - (i + 1) * ppu
        b += f'<rect x="{x0-ppu-6}" y="{y}" width="{ppu}" height="{ppu}" fill="{col}" stroke="{INK}" stroke-width="1.6"/>'
    top = base - h * ppu
    b += f'<line x1="{x0-ppu-16}" y1="{top}" x2="{x0+12}" y2="{top}" stroke="{QRED}" stroke-width="1.6" stroke-dasharray="4 3"/>'
    b += f'<text x="{x0+62}" y="{base+6}" {F} font-size="18" fill="#555">cm</text>'
    return labels_only(svg._svg(x0 + 92, base + 16, b))


def CMT(length, start=0, kind="pencil"):
    """the ruler tool set up with this object: a 15 cm ruler, the object from `start` to `start + length` (TOOLS_SPEC ruler:
    `length` is the ruler's length; the tool draws a pencil, ribbon, crayon or stick)."""
    obj = kind if kind in ("pencil", "ribbon", "crayon", "stick") else "stick"
    return {"k": "ruler", "unit": "cm", "length": N, "start": start, "end": start + length, "object": obj}


L = dict(
    id="K_Measure_length_in_centimetres", warm_h=30, check_h=46,
    tools=["ruler", "cube", "numberline", "counters"],
    grade="Kindergarten",
    title="Measure length in centimeters",
    slug="k-measure-length-in-centimetres",  # old title "Measure length in centimetres" (UK spelling): the slug keeps the live URL
    ican="I can measure length in centimeters with a ruler.",
    ccss="K.MD.A.1, 2.MD.A.1",
    wrm="WRM Year 1 · Spring Block 4 · Step 3",
    warm_domains=["Count", "Shape", "Add", "Number line"],
    warm=[
        dict(low=dict(q=f'How many stars?<div class="vis">{objs("star", 7, per=4, s=30)}</div><p class="big">{SBOX}</p>', a="7", slide="How many stars?"),
             high=dict(q=f'How many stars?<div class="vis">{objs("star", 13, per=5, s=28)}</div><p class="big">{SBOX}</p>', a="13", slide="How many stars?")),
        dict(low=dict(q=f'Circle the square.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square", slide="Circle the square."),
             high=dict(q=f'Circle the triangle.<div class="vis">{wshapes("square", "circle", "tri")}</div>', a="the triangle", slide="Circle the triangle.")),
        dict(low=dict(q=f'4 and 3 more. Circle how many altogether.{choices([7, 1])}', a="7", slide="4 and 3 more. How many altogether?"),
             high=dict(q=f'6 and 4 more. Circle how many altogether.{choices([10, 2])}', a="10", slide="6 and 4 more. How many altogether?")),
        dict(low=dict(q=f'17, 18, ... Circle the next number.{choices([19, 20])}', a="19", slide="17, 18, ___"),
             high=dict(q=f'20, 19, ... Count back. Circle the next number.{choices([21, 18])}', a="18", slide="20, 19, ___")),
    ],
    prereq=[
        dict(q=f'Circle the <b>longer</b> pencil.<div class="vis">{wpencils(200, 120)}</div>', a="the top pencil", slide="Circle the longer pencil."),
        dict(q=f'How many cubes long?<div class="vis">{trains(6)}</div><p class="big">{SBOX}</p>', a="6", slide="How many cubes long is the cube train?"),
        dict(q=f'6, 7, ... Circle the next number.{choices([8, 9])}', a="8", slide="6, 7, ___"),
    ],
    intro=dict(
        vocab=[("centimeter", "cm: a small unit of length; it is always the same size"), ("ruler", "a tool to measure length in cm"),
               ("length", "how long something is")],
        svg=cm("pencil", 8),
        rule="Line up the start with 0. Read the end number.",
        stem="Start on 0 cm. End on ___ cm. It is ___ cm long.",
    ),
    ido=[
        dict(wide=True, prompt="How long is the pencil?", svg=cm("pencil", 8), work=fr("The pencil is {B} cm long."), a="8 cm",
             notes="SAY: 'The start is lined up with 0 cm.' Trace the red dashed line from the pencil tip down: 'The end is lined up with 8 cm.' "
                   "'The pencil is 8 cm long.' Link: cubes can be different sizes, but 1 cm is always the same."),
        dict(wide=True, prompt="Eman says the line is 6 cm long. Is Eman right? Circle.", svg=cm("ribbon", 4, start=2, n=10, color="#1f63c6"),
             work=choices(["Yes", "No"]), a="No. The line does not start at 0. It starts at 2, so it is 4 cm long.",
             notes="ASK: 'Is the start lined up with 0?' (No, with 2.) SAY: 'Eman read the end number but did not start at 0.' "
                   "Slide a real strip so its start touches 0: now the end is on 4. 'It is 4 cm long.'"),
    ],
    wedo=[
        dict(prompt="How long is the crayon?", svg=cm("crayon", 6, n=8), work=fr("The crayon is {B} cm long."), a="6 cm",
             notes="Partner A checks the start: 'Is it lined up with 0?' Partner B reads the end and says the stem. Swap roles for the next problem."),
        dict(prompt="Which line is longer? Circle.", svg=two(7, 10, n=11), work=choices(["A (green)", "B (red)"]), a="B. B is 10 cm. A is 7 cm. 10 is greater than 7.",
             notes="Measure each line: A ends on 7, B ends on 10. ASK: 'Which number is greater?' SAY: 'B is longer because 10 is greater than 7.'"),
        dict(prompt="The end is between 2 marks. How long is it to the nearest cm?", svg=cm("ribbon", 5.3, n=7, color="#2e9e4f"),
             work=fr("It is about {B} cm long."), a="about 5 cm (nearer to 5 than to 6)",
             notes="ASK: 'Is the end on a mark?' (No, between 5 and 6.) 'Is it nearer to 5 or to 6?' (5.) SAY: 'It is 5 cm to the nearest cm.'"),
        dict(prompt="Nasser's line is longer than 7 cm. It is shorter than 10 cm. Circle how long it could be.", svg=two(7, 10, n=11),
             work=choices([6, 8, 11]), a="8 cm (8 or 9 cm are both right)",
             notes="ASK: 'Longer than 7: bigger than 7. Shorter than 10: smaller than 10.' Test each card. SAY: '8 cm or 9 cm can both be right.'"),
    ],
    youdo=[
        dict(stars=1, prompt="How long is the marker?", svg=cm("marker", 4, n=6), work=fr("{B} cm"), a="4 cm"),
        dict(stars=1, prompt="How long is the eraser?", svg=cm("eraser", 3, n=5), work=fr("{B} cm"), a="3 cm"),
        dict(stars=1, prompt="How long is the red ribbon?", svg=cm("ribbon", 9, n=10, color="#e04a3a"), work=fr("{B} cm"), a="9 cm"),
        dict(stars=2, prompt="How tall is the tower?", svg=tower(7, n=9, col="#2e9e4f"), work=fr("{B} cm tall"), a="7 cm"),
        dict(stars=2, prompt="Which ribbon is longer? Circle.", svg=two(6, 11, n=12), work=choices(["A (green)", "B (red)"]), a="B (11 cm is longer than 6 cm)"),
        dict(stars=2, prompt="How long is the glue stick to the nearest cm?", svg=cm("glue", 7.2, n=9), work=fr("about {B} cm"), a="about 7 cm"),
        dict(stars=3, prompt="Joud says the strip is 10 cm long. True or false? Circle.", svg=cm("ribbon", 9, start=1, n=11, color="#9a6bd1"),
             work=choices(["True", "False"]), a="False. It does not start at 0. It is 9 cm long."),
        dict(stars=3, prompt="Mo's tower is 9 cm. Rashid's tower is 5 cm. Saad's is taller than Rashid's and shorter than Mo's. Circle Saad's.",
             svg=named_towers([("Mo", 9, "#e04a3a"), ("Rashid", 5, "#d63aa0")]),
             work=choices([4, 7, 10]), a="7 cm (6, 7 or 8 cm are all right)"),
    ],
    exit=[
        dict(wide=True, prompt="How long is the straw?", svg=cm("straw", 11), work=fr("The straw is {B} cm long."), a="11 cm"),
        dict(wide=True, prompt="Which line is longer? Circle.", svg=two(5, 8, n=9), work=choices(["A (green)", "B (red)"]), a="B (8 cm is longer than 5 cm)"),
    ],
)

# ---------- Guide D (Y1 Spr B4 Step 3), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Spring · Block 4 · Step 3 · Measure length in centimeters"
L["guide_url"] = "https://drive.google.com/file/d/1HizB1wVSdqk3Tf6uLB4DYlAs1gip8R49/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>A centimeter (cm) is a standard unit of length; measure with a ruler by lining the start up with 0 and reading the end number: “The start is lined up with 0 cm. The end is lined up with ___ cm. It is ___ cm long.”</p>
<div class="dnm"><b>Do not miss:</b> line the start up with 0, not with the edge of the ruler and not with 1. Read the number, do not count the gaps.</div>
<h4>Key model</h4><p>A ruler under the object, with dashed lines from both ends down to the ruler. A real 15 cm ruler on every table.</p>
<h4>Avoid</h4><p>mm, half centimeters and meters. Counting the gaps between marks like cubes.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: count (fluency), shape (last term), add together (last week), number line to 20 (last month).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Longer and shorter: circle the longer pencil.</li><li>Measure with cubes: the train is 6 cubes long.</li><li>Count on to 15: after 7 comes 8.</li></ul>
<div class="dnm"><b>Gate:</b> if students cannot say why big and small cubes give different counts, pause: this is why we need a standard unit, the centimeter. Run the instructional assistant pre-teach (measure in cubes, then explore 15 cm rulers).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>centimeter (cm)</b> = a small unit of length; it is always the same size</li><li><b>ruler</b> = a tool to measure length in cm</li><li><b>length</b> = how long something is</li></ul>
<h4>Teacher words</h4><ul><li>“Is the start lined up with 0?”</li><li>“What number is the end lined up with?”</li><li>“So how long is it, in centimeters?”</li><li>“Nearer to which number? That is the nearest cm.”</li></ul>
<h4>Routine</h4><p>See it, touch 0, say the end number, write the cm. Rehearse: choral, partner, on your own.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Show the ruler: find 0, the cm label and the numbers to 15.</li><li>Line the start up with 0; read the end; say the stem.</li><li>Eman did not start at 0: fix it together.</li><li>You Do: measure a height; the ruler stands up, 0 at the bottom.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts at the ruler's edge or at 1:</b> “Line the start up with 0.”</li><li><b>Counts the marks:</b> “Just read the number at the end.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A checks the start is on 0. B reads the end and says the stem. Swap.</p>
<h4>Watch for</h4><ul><li><b>End between marks:</b> “Nearer to 5 or 6? Nearer 5, so 5 cm.”</li><li><b>Compares by looks only:</b> “Read both numbers. Which is greater?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real rulers on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: start on 0, read the end, write “___ cm”. Leave the nearest cm and the ★★★ reasoning until measuring whole cm from 0 is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>The straw is 11 cm: lines up 0 and reads the end.</li><li>B is longer: 8 cm is greater than 5 cm.</li></ul>
<h4>Show call</h4><p>“The rectangle is 10 cm long.” Its left edge is on 1 and its right edge on 10. “True or false? How do you know?” (False: measure from 0. It is 9 cm long.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone. More problems are on the Extra Practice sheet.</p>
<h4>Sentence stems</h4><p>“The start is lined up with 0 cm. The end is lined up with ___ cm. It is ___ cm long.” “___ is longer because ___ is greater than ___.”</p><h4>Support</h4><p>15 cm rulers, cubes and classroom objects to measure.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Let students point first. Help: touch and count each star once; trace each shape with a finger; count on from 4 with fingers; point along a 0 to 20 number line.")
for p, g in zip(L["prereq"], [
    _gd(point="Compare 2 lengths: line up the ends.", say="“Which pencil is longer?”", ell="Teach “longer” with hands moving apart.",
        tier2="Line up 2 real pencils at one end.", watch="Circling the thicker or the top pencil without looking. Response: “Look at the ends. Which goes further?”"),
    _gd(point="Measure with cubes: count each cube once.", say="“How many cubes long?”", ell="Frame: “It is 6 cubes long.”",
        tier2="Touch each cube as you count.", watch="Counting a cube twice. Response: “Touch each cube once.”",
        stuck="Gate: if counting the cubes is not secure, run the instructional assistant pre-teach (measure in cubes) first."),
    _gd(point="Count on: the numbers on a ruler go up in 1s.", say="“6, 7, what comes next?”", ell="Choral count with a finger on a ruler.",
        tier2="Point along a real ruler from 0.", watch="Circling 9. Response: “Count again: 6, 7, 8.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: centimeter, ruler and length.",
                       point="A centimeter is always the same size, so everyone gets the same answer. Start at 0 and read the end number: that number of centimeters fits from 0 to the end.",
                       ell="Pre-teach 3 words: centimeter (cm), ruler, length. Show “cm” on a real ruler. Students echo.",
                       student="“The start is lined up with 0 cm. The end is lined up with ___ cm. It is ___ cm long.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: slide a real object so its start touches 0 before anyone reads a number.")
for p, g in zip(L["ido"], [
    _gd(point="Line up 0, read the end, say the stem.", steps=["Check the start: 0.", "Follow the dashed line from the end.", "Read the number: 8.", "Say: “It is 8 cm long.”"],
        say="“The start is lined up with 0 cm.”", student="“The pencil is 8 cm long.”", ell="Point to 0, then to 8, as you say the stem.",
        tier2="Measure a real pencil with a real ruler.", watch="Reading 9 (the next number). Response: “Follow the dashed line down. Which number?”"),
    _gd(point="A length must start at 0. The line starts at 2, so it is not 6 cm.", steps=["Check the start: is it on 0?", "No: it is on 2.", "Circle No.", "Slide it to 0: it is 4 cm."],
        say="“Did Eman line up the start with 0?”", student="“Eman is not right. The line does not start at 0.”", ell="Forced choice: “Is the start on 0: yes or no?”",
        tier2="Move a paper strip from 2 to 0 on a real ruler.", watch="Agreeing with Eman. Response: “Where does the line start?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Measure: start on 0, read the end.", steps=["Partner A: is the start on 0?", "Partner B: read the end: 6.", "Write 6 cm."],
        say="“Is it lined up with 0?”", student="“The crayon is 6 cm long.”", ell="Partners say the stem together.",
        tier2="Use a real crayon and ruler.", watch="Writing 5 (counting gaps from 1). Response: “Read the number at the end.”"),
    _gd(point="Compare lengths in cm: the greater number is longer.", steps=["Measure A: 7 cm.", "Measure B: 10 cm.", "Which is greater?", "Circle B."],
        say="“Which number is greater?”", student="“B is longer because 10 is greater than 7.”", ell="Frame: “___ is longer because ___ is greater than ___.”",
        tier2="Lay 2 paper strips side by side.", watch="Circling A. Response: “Read both numbers. 7 or 10?”"),
    _gd(point="Nearest cm: the end is between 2 marks; choose the nearer one.", steps=["Find the 2 marks: 5 and 6.", "Which is nearer?", "Write about 5 cm."],
        say="“Nearer to 5 or to 6?”", student="“It is about 5 cm long.”", ell="Teach “nearer” with 2 hands.",
        tier2="Forced choice: 5 or 6?", watch="Writing 6 (the next number). Response: “Look: is the end closer to 5 or 6?”"),
    _gd(point="Longer than 7 and shorter than 10: 8 or 9.", steps=["Longer than 7: more than 7.", "Shorter than 10: less than 10.", "Test 6, 8, 11.", "Circle 8."],
        say="“Is 6 longer than 7?”", student="“Nasser's line could be 8 cm.”", ell="Point to A for “longer than” and B for “shorter than”.",
        tier2="Put a finger on 7 and on 10 on the ruler; the answer is between.", watch="Circling 11. Response: “Is 11 shorter than 10?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Measure a marker: start on 0.", steps=["Check the start: 0.", "Read the end: 4.", "Write 4 cm."], tell="“Check 0 first. Then read the end.”",
        ell="Say the stem to a partner.", tier2="Use a real marker and ruler.", watch="Writing 5. Response: “Follow the dashed line.”"),
    _gd(point="Measure an eraser.", steps=["Check the start: 0.", "Read the end: 3.", "Write 3 cm."], tell="“Read the number, do not count the gaps.”",
        ell="Frame: “It is 3 cm long.”", tier2="Put a finger on 0, then on the end.", watch="Writing 2. Response: “Read the number at the end.”"),
    _gd(point="Measure a longer ribbon.", steps=["Check the start: 0.", "Read the end: 9.", "Write 9 cm."], tell="“Follow the dashed line to the ruler.”",
        ell="Frame: “It is 9 cm long.”", tier2="Count on along the ruler if needed.", watch="Writing 10. Response: “Which number is under the end?”"),
    _gd(point="★★ Measure a height: 0 at the bottom.", steps=["Find 0 at the bottom.", "Read the top: 7.", "Write 7 cm tall."], tell="“The ruler stands up. Start at 0 at the bottom.”",
        ell="Frame: “It is 7 cm tall.”", tier2="Build the tower with real cubes.", watch="Writing 8. Response: “Read the number at the top line.”"),
    _gd(point="★★ Compare: the greater number is longer.", steps=["A: 6 cm.", "B: 11 cm.", "Circle B."], tell="“Measure both. Then compare the numbers.”",
        student="“B is longer because 11 is greater than 6.”", ell="Frame: “___ is longer because ___.”", tier2="Lay 2 paper strips side by side.",
        watch="Circling A. Response: “Which number is greater?”"),
    _gd(point="★★ Nearest cm.", steps=["Find the 2 marks: 7 and 8.", "Which is nearer?", "Write about 7 cm."], tell="“The end is between 2 marks. Choose the nearer one.”",
        ell="Teach “nearest” with 2 hands.", tier2="Forced choice: 7 or 8?", watch="Writing 8. Response: “Is it closer to 7 or 8?”"),
    _gd(point="★★★ A length must start at 0: the strip is 9 cm, not 10 cm.", steps=["Check the start: 1, not 0.", "Circle False.", "Slide to 0: 9 cm."],
        tell="“Look at the start before you read the end.”", ell="Forced choice: “Is the start on 0?”", tier2="Move a strip on a real ruler.",
        watch="Circling True. Response: “Where does the strip start?”", reveals="Checks 0 before reading. Skip if overloaded."),
    _gd(point="★★★ Taller than 5 and shorter than 9: 6, 7 or 8.", steps=["Rashid: 5 cm. Mo: 9 cm.", "Saad is between.", "Test 4, 7, 10.", "Circle 7."],
        tell="“Taller than Rashid, shorter than Mo.”", ell="Point to each tower as you read.", tier2="Build 3 cube towers.",
        watch="Circling 10. Response: “Is 10 shorter than 9?”", reveals="Compares heights in cm. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Line up 0 and read the end.", reveals="11 cm. Students who write 12 or 10 need the routine again.", ell="Read the question aloud.",
        tier2="Read aloud; let them touch 0 first.", watch="Counting gaps. Note it; do not correct during the exit ticket."),
    _gd(point="Measure and compare.", reveals="B: 8 cm is longer than 5 cm.", ell="Read “longer” with a gesture.",
        tier2="Read aloud; point to both ends.", watch="Circling A. Note it for tomorrow."),
]): p["guide"] = g

# ---------- New design (Tim, 24 Nov): intro lines, tools, spaced warm-up ----------
add_intros(L,
    prereq=["In this problem we find the longer pencil.", "In this problem we measure with cubes.", "In this problem we count on from 7."],
    ido=["In this problem we measure a pencil in cm.", "In this problem we check Eman. Does the line start at 0?"],
    wedo=["In this problem we measure a crayon.", "In this problem we compare 2 lines.", "In this problem we find the nearest cm.",
          "In this problem we find how long Nasser's line could be."],
    youdo=["In this problem we measure a marker.", "In this problem we measure an eraser.", "In this problem we measure a ribbon.",
           "In this problem we measure a tower.", "In this problem we compare 2 ribbons.", "In this problem we find the nearest cm.",
           "In this problem we check Joud. Does the strip start at 0?", "In this problem we find how tall Saad's tower could be."],
    exit=["In this problem we measure a straw.", "In this problem we compare 2 lines."])
add_tools(L, "prereq", [[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "yellow"}]}],
                        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "cube train", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}], [{"k": "numberline", "from": 0, "to": 15, "marks": [{"at": 8, "show": "?"}]}]])
add_tools(L, "ido", [[CMT(8)], [CMT(4, 2, "ribbon")]])
add_tools(L, "wedo", [[CMT(6, 0, "crayon")], [CMT(7, 0, "ribbon"), CMT(10, 0, "ribbon")], [CMT(5.3, 0, "ribbon")], [{"k": "numberline", "from": 0, "to": 12, "marks": [7, 10]}]])
add_tools(L, "youdo", [[CMT(4, 0, "marker")], [CMT(3, 0, "eraser")], [CMT(9, 0, "ribbon")], [CMT(7, 0, "tower")], [CMT(6, 0, "ribbon"), CMT(11, 0, "ribbon")],
                       [CMT(7.2, 0, "glue")], [CMT(9, 1, "ribbon")], [{"k": "numberline", "from": 0, "to": 10, "marks": [5, 9]}]])
add_tools(L, "exit", [[CMT(11, 0, "straw")], [CMT(5, 0, "ribbon"), CMT(8, 0, "ribbon")]])

# Spaced warm-up: 4 large boxes in a 2x2 grid, boxes 1-2 easier, 3-4 harder (Tim, 24 Nov, Q1, Q2, Q11).
L["warm4"] = [
    dict(q=f'How many stars?<div class="vis">{objs("star", 7, per=4, s=30)}</div><p class="big">{SBOX}</p>', a="7", slide="How many stars?", strand="Count", when="fluency", calc=False),
    dict(q=f'Circle the square.<div class="vis">{wshapes("circle", "square", "tri")}</div>', a="the square (in the middle)", slide="Circle the square.", strand="Shape", when="last term", calc=False),
    dict(q=f'4 and 3 more. Circle how many altogether.{choices([7, 1])}', a="7", slide="4 and 3 more. How many altogether?", strand="Add together", when="last week", calc=False),
    dict(q=f'20, 19, ... Count back. Circle the next number.{choices([21, 18])}', a="18", slide="Count back: 20, 19, ___", strand="Number line to 20", when="last month", calc=False),
]
L["student_intro"] = "In this lesson we will measure length in centimeters. We start at 0 on the ruler."


# ---- 26 Nov additions: visual / concrete support card on every problem, warm-up teacher wording and tools
def _m(thing, n, start=0, kind=None, near=None, tall=False):
    """support: measure `thing` (n cm) with a ruler."""
    end = start + n
    con = [f"Give a real ruler and a {thing} (or a paper strip {n if near is None else near} cm long).",
           ("Stand the ruler up next to it. 0 is at the bottom." if tall else "Slide it so the start touches 0."),
           (f"Read the number at the end: {n if near is None else near}." if near is None else f"The end is between {int(near)} and {int(near) + 1}: nearer {near}.")]
    if near is None:
        con.append(f"Check with {n} cubes in a line: they fit from 0 to {n}.")
    vis = ["Put a finger on 0 under the start.", "Follow the dashed line from the end down to the ruler.", f"Read the number: {n if near is None else near}. Write {n if near is None else near} cm."]
    if start:
        vis = [f"The start is on {start}, not 0.", f"Count the cm from {start} to {end}: {n}.", f"It is {n} cm long."]
    say = f"“The start is lined up with 0. The end is lined up with {n if near is None else near}. It is {n if near is None else near} cm {'tall' if tall else 'long'}.”"
    return dict(concrete=con, visual=vis, say=say, ideas="Lay 1 cm cubes along the object: each cube is 1 cm, the same as 1 step on the ruler.",
                tools=[CMT(n, start, kind or thing), {"k": "unitmeasure", "mode": ("height" if tall else "length"), "items": [{"name": thing, "len": round(n)}], "unit": "cubes", "units": True}])


def _two(a, b, la="A", lb="B"):
    lo, hi = (la, lb) if a < b else (lb, la)
    return dict(concrete=[f"Cut 2 paper strips: {a} cm and {b} cm.", "Line up the starts.", f"The longer strip sticks out: {hi}."],
                visual=[f"Measure {la}: {a} cm. Measure {lb}: {b} cm.", f"{max(a, b)} is greater than {min(a, b)}.", f"Circle {hi}."],
                say=f"“{hi} is longer because {max(a, b)} is greater than {min(a, b)}.”",
                tools=[CMT(a, 0, "ribbon"), CMT(b, 0, "ribbon"), {"k": "unitmeasure", "mode": "length", "items": [{"name": la, "len": a, "color": "green"}, {"name": lb, "len": b, "color": "red"}], "units": True}])


_SUP = {
    "prereq": [dict(concrete=["Hold 2 real pencils.", "Line up one end on the table.", "The one that sticks out further is longer."],
                    visual=["Draw a line down at the start of both pencils.", "Which tip goes further? Circle it."], say="“Line up the start. The top pencil is longer.”",
                    tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "yellow"}]}]),
               dict(concrete=["Build a train of 6 cubes.", "Touch and count each cube.", "It is 6 cubes long."], visual=["Cross each cube in the picture as you count.", "Write 6."],
                    say="“1 number for each cube: 6 cubes long.”", tools=[{"k": "unitmeasure", "mode": "length", "items": [{"name": "cube train", "len": 6, "color": "blue"}], "unit": "cubes", "units": True}]),
               dict(concrete=["Put a finger on 6 on a real ruler.", "Slide to the next number: 7, then 8."], visual=["Point to 6, 7 on a number line.", "The next number is 8."],
                    say="“6, 7, 8. The ruler numbers go up in 1s.”", tools=[{"k": "numberline", "from": 0, "to": 15, "marks": [6, 7, {"at": 8, "show": "?"}]}])],
    "ido": [_m("pencil", 8), dict(_m("ribbon", 4, start=2), concrete=["Put a paper strip on a ruler from 2 to 6.", "Slide it so its start touches 0.", "Now the end is on 4: it is 4 cm, not 6."],
                                  say="“Eman read the end, 6, but the start was on 2. It is 4 cm long.”")],
    "wedo": [_m("crayon", 6), _two(7, 10), _m("ribbon", 5.3, near=5),
             dict(concrete=["Cut strips of 6, 8 and 11 cm.", "Lay each next to the 7 cm and 10 cm lines.", "Only 8 is longer than 7 and shorter than 10."],
                  visual=["Ring 7 and 10 on a ruler.", "The answer is between them: 8 or 9."], say="“Longer than 7 and shorter than 10: 8 cm.”",
                  tools=[{"k": "numberline", "from": 0, "to": 12, "marks": [7, 10]}, CMT(8, 0, "ribbon")])],
    "youdo": [_m("marker", 4), _m("eraser", 3), _m("ribbon", 9), _m("tower", 7, tall=True), _two(6, 11), _m("glue stick", 7.2, near=7),
              dict(_m("ribbon", 9, start=1), concrete=["Put a paper strip on a ruler from 1 to 10.", "Slide it so its start touches 0.", "The end is now on 9: 9 cm, not 10. False."],
                   say="“The strip starts on 1, not 0. It is 9 cm long. Joud is wrong.”"),
              dict(concrete=["Build towers of 9 and 5 cubes.", "Build a tower between them: taller than 5, shorter than 9.", "6, 7 or 8 cubes. Circle 7."],
                   visual=["Ring 5 and 9 on a number line.", "Test 4, 7, 10: only 7 is between."], say="“7 cm is taller than 5 cm and shorter than 9 cm.”",
                   tools=[{"k": "numberline", "from": 0, "to": 10, "marks": [5, 9]}, {"k": "unitmeasure", "mode": "height", "items": [{"name": "Mo", "len": 9}, {"name": "Rashid", "len": 5}], "unit": "cubes", "units": True}])],
    "exit": [_m("straw", 11), _two(5, 8)],
}
for _sec, _lst in _SUP.items():
    assert len(_lst) == len(L[_sec]), (_sec, len(_lst), len(L[_sec]))
    for _p, _s in zip(L[_sec], _lst):
        _p["guide"] = _p["guide"] + _gd(support=_s)

L["warm4_guides"] = [
    _gd(intro="In this box we count stars.", steps=["Touch each star once.", "Say 1 number for each.", "Write 7."], point="The last number we say is how many: 7.",
        ell="Frame: “There are 7 stars.”", tier2="Put a counter on each star.", watch="Counting a star twice. Response: “Touch each one once.”",
        tools=[{"k": "objects", "kind": "star", "n": 7}],
        support=dict(concrete=["Put a counter on each star.", "Move them to a ten frame: 7."], visual=["Cross each star as you count."], say="“4 and 3 more is 7.”",
                     tools=[{"k": "tenframe", "count": 7}])),
    _gd(intro="In this box we find the square.", steps=["Look at each shape.", "Count the sides of the middle shape: 4.", "Circle the square."],
        point="A square has 4 straight sides, all the same length.", ell="Frame: “This is a square.”", tier2="Trace real shapes.",
        watch="Circling the circle. Response: “Count its sides.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "hideNames": True}],
        support=dict(concrete=["Give a circle, square and triangle block.", "Count the sides of each.", "4 same sides: the square."], visual=["Dot each side.", "4 dots: the square."],
                     say="“A square has 4 sides, all the same.”", tools=[{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}])),
    _gd(intro="In this box we put 4 and 3 together.", steps=["Show 4 fingers.", "Put up 3 more: 5, 6, 7.", "Circle 7."], point="4 and 3 more make 7: more makes the number bigger.",
        ell="Frame: “4 and 3 more is 7.”", tier2="Use 4 red and 3 yellow counters.", watch="Circling 1 (took away). Response: “More: bigger or smaller?”",
        tools=[{"k": "tenframe", "count": 7}],
        support=dict(concrete=["Put 4 red and 3 yellow counters on a ten frame.", "Count on from 4: 5, 6, 7."], visual=["Draw 4 dots and 3 dots.", "Count: 7."],
                     say="“4 and 3 more is 7.”", tools=[{"k": "tenframe", "count": 7}, {"k": "partwhole", "whole": 7, "parts": [4, 3]}])),
    _gd(intro="In this box we count back from 20.", steps=["Read 20, 19.", "Say the next number going back.", "Circle 18."], point="Counting back: each number is 1 less.",
        ell="Frame: “After 19 comes 18 when we count back.”", tier2="Step back on a number line.", watch="Circling 21. Response: “Back means smaller.”",
        tools=[{"k": "numberline", "from": 15, "to": 21, "marks": [20, 19, {"at": 18, "show": "?"}]}],
        support=dict(concrete=["Stand on 20 on a floor number line.", "Step back: 19, 18."], visual=["Point to 20, 19 on a line.", "1 more step back: 18."],
                     say="“20, 19, 18. 1 less each time.”", tools=[{"k": "numbertrack", "from": 20, "to": 15}])),
]

# Off-grade audit (Tim, 27 Nov: "all off grade level material must be moved into enrichment and cannot be tested")
L["enrichment"] = "Beyond the Kindergarten CCSS: Measuring with a ruler in centimeters is Grade 2 (2.MD.A.1); Kindergarten describes and directly compares lengths (K.MD.A.1-2)."

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The cm ruler (the lesson's tool) first; then 1 cm cubes laid along the object (each cm is one unit, no gaps); then the
# ruler as a number line: the length is the hop from the start to the end (so a start at 2 gives 4, not 6).
from lessons import set_best, set_support_tools  # noqa: E402
RU = lambda end, obj="ribbon", start=0: {"k": "ruler", "unit": "cm", "length": 15, "start": start, "end": end, "object": obj}
UM = lambda n, name, mode="length": {"k": "unitmeasure", "mode": mode, "items": [{"name": name, "len": n}], "unit": "cubes", "units": True}
NL = lambda end, start=0: {"k": "numberline", "from": 0, "to": 15, "jumps": [[start, end, str(round(end - start)) + " cm"]]}
CMP = lambda a, b: {"k": "unitmeasure", "mode": "length", "items": [{"name": "A", "len": a, "color": "green"}, {"name": "B", "len": b, "color": "red"}], "units": True}
set_best(L, {
    "warm": [
        [{"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}, {"k": "objects", "kind": "star", "n": 7}, {"k": "tenframe", "count": 7}],
        [{"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [{"k": "tenframe", "count": 4, "count2": 3}, {"k": "partwhole", "whole": "?", "parts": [4, 3], "answer": 7}, {"k": "fingers", "n": 7}],
        [{"k": "numberline", "from": 15, "to": 21, "marks": [20, 19, {"at": 18, "show": "?", "answer": 18}], "jumps": [[20, 19, "-1"], [19, 18, "-1"]]}, {"k": "numbertrack", "from": 20, "to": 15, "hide": [18]}],
    ],
    "prereq": [
        [{"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "yellow"}]}, {"k": "matchline", "a": 10, "b": 6, "mode": "lengths"}, {"k": "cube", "towers": [10, 6]}],
        [UM(6, "cube train"), {"k": "cube", "n": 6}, {"k": "countmat", "n": 6, "kind": "cube", "layout": "line"}],
        [{"k": "numberline", "from": 0, "to": 15, "marks": [6, 7, {"at": 8, "show": "?", "answer": 8}]}, RU(8, "stick"), {"k": "numbertrack", "from": 1, "to": 15, "hide": [8], "marker": 7}],
    ],
    "ido": [[RU(8, "pencil"), UM(8, "pencil"), NL(8)], [RU(6, "ribbon", 2), UM(4, "ribbon"), NL(6, 2)]],
    "wedo": [
        [RU(6, "crayon"), UM(6, "crayon"), NL(6)],
        [CMP(7, 10), RU(10), {"k": "compare", "a": 7, "b": 10, "towers": False}],
        [RU(5.3), {"k": "numberline", "from": 4, "to": 7, "step": "1/10", "labels": [4, 5, 6, 7], "marks": [5.3]}, UM(5, "ribbon")],
        [{"k": "numberline", "from": 0, "to": 12, "marks": [7, 10, {"at": 8, "show": "?", "answer": 8}]}, RU(8), CMP(7, 10)],
    ],
    "youdo": [
        [RU(4, "stick"), UM(4, "marker"), NL(4)],
        [RU(3, "stick"), UM(3, "eraser"), NL(3)],
        [RU(9, "ribbon"), UM(9, "ribbon"), NL(9)],
        [RU(7, "stick"), UM(7, "tower", "height"), NL(7)],
        [CMP(6, 11), RU(11), {"k": "compare", "a": 6, "b": 11, "towers": False}],
        [RU(7.2, "stick"), {"k": "numberline", "from": 6, "to": 9, "step": "1/10", "labels": [6, 7, 8, 9], "marks": [7.2]}, UM(7, "glue stick")],
        [RU(10, "ribbon", 1), UM(9, "ribbon"), NL(10, 1)],
        [{"k": "unitmeasure", "mode": "height", "items": [{"name": "Mo", "len": 9}, {"name": "Rashid", "len": 5}, {"name": "Saad", "len": 7}], "unit": "cubes", "units": True}, {"k": "numberline", "from": 0, "to": 10, "marks": [5, 9, {"at": 7, "show": "?", "answer": 7}]}, {"k": "cube", "towers": [9, 7, 5]}],
    ],
    "exit": [[RU(11, "stick"), UM(11, "straw"), NL(11)], [CMP(5, 8), RU(8), {"k": "compare", "a": 5, "b": 8, "towers": False}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 7}, {"k": "countmat", "n": 7, "kind": "star", "layout": "scatter"}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["circle", "square", "triangle"], "show": ["sides"]}),
        ({"k": "tenframe", "count": 4, "count2": 3}, {"k": "dotcards", "n": 7, "layout": "line", "parts": [4, 3]}),
        ({"k": "numbertrack", "from": 20, "to": 15}, {"k": "numberline", "from": 15, "to": 21, "jumps": [[20, 19, "-1"], [19, 18, "-1"]]}),
    ],
    "prereq": [({"k": "matchline", "a": 10, "b": 6, "mode": "lengths"}, {"k": "unitmeasure", "mode": "length", "items": [{"name": "top pencil", "len": 10, "color": "yellow"}, {"name": "bottom pencil", "len": 6, "color": "yellow"}]}),
               ({"k": "cube", "n": 6}, UM(6, "cube train")),
               (RU(8, "stick"), {"k": "numberline", "from": 0, "to": 15, "marks": [6, 7, 8]})],
    "ido": [([RU(8, "pencil"), UM(8, "pencil")], NL(8)), ([RU(6, "ribbon", 2), UM(4, "ribbon")], NL(6, 2))],
    "wedo": [([RU(6, "crayon"), UM(6, "crayon")], NL(6)), (CMP(7, 10), [RU(7), RU(10)]), ([RU(5.3), UM(5, "ribbon")], RU(5.3)),
             (CMP(7, 10), {"k": "numberline", "from": 0, "to": 12, "marks": [7, 8, 9, 10]})],
    "youdo": [([RU(4, "stick"), UM(4, "marker")], NL(4)), ([RU(3, "stick"), UM(3, "eraser")], NL(3)), ([RU(9), UM(9, "ribbon")], NL(9)),
              ([RU(7, "stick"), UM(7, "tower", "height")], NL(7)), (CMP(6, 11), [RU(6), RU(11)]), ([RU(7.2, "stick"), UM(7, "glue stick")], RU(7.2, "stick")),
              ([RU(10, "ribbon", 1), UM(9, "ribbon")], NL(10, 1)),
              ({"k": "cube", "towers": [9, 7, 5]}, {"k": "numberline", "from": 0, "to": 10, "marks": [4, 5, 7, 9, 10]})],
    "exit": [([RU(11, "stick"), UM(11, "straw")], NL(11)), (CMP(5, 8), [RU(5), RU(8)])],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many stars with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'countmat', 'n': 7, 'kind': 'star', 'layout': 'scatter'}),
        dict(mode='point', prompt='Point to the square.', at='middle', correct_when='Points to the square (in the middle)', tool={'k': 'shapes2d', 'shapes': ['circle', 'square', 'triangle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7', tool={'k': 'tenframe', 'count': 4, 'count2': 3}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[21, 18], answer=18, correct_when='Points to or taps 18: 18', tool={'k': 'numberline', 'from': 15, 'to': 21, 'marks': [20, 19, {'at': 18, 'show': '?', 'answer': 18}], 'jumps': [[20, 19, '-1'], [19, 18, '-1']]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the longer pencil.', at='top', correct_when='Points to the top pencil', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'top pencil', 'len': 10, 'color': 'yellow'}, {'name': 'bottom pencil', 'len': 6, 'color': 'yellow'}]}),
        dict(mode='hold_up', card='fingers', prompt='Show how many cubes with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'cube train', 'len': 6}], 'unit': 'cubes', 'units': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[8, 9], answer=8, correct_when='Points to or taps 8: 8', tool={'k': 'numberline', 'from': 0, 'to': 15, 'marks': [6, 7, {'at': 8, 'show': '?', 'answer': 8}]}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 8, 'object': 'pencil'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Eman right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. The line does not start at 0. It starts at 2, so it is 4 cm long.', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 2, 'end': 6, 'object': 'ribbon'}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 (fingers or the 6 card): 6 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 6, 'object': 'crayon'}),
        dict(mode='point', prompt='Point to the line that is longer.', at=2, correct_when='Points to B. B is 10 cm. A is 7 cm. 10 is greater than 7.', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 7, 'color': 'green'}, {'name': 'B', 'len': 10, 'color': 'red'}], 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 (fingers or the 5 card): about 5 cm (nearer to 5 than to 6)', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 5.3, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8 cm (8 or 9 cm are both right)', tool={'k': 'numberline', 'from': 0, 'to': 12, 'marks': [7, 10, {'at': 8, 'show': '?', 'answer': 8}]}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 (fingers or the 4 card): 4 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 4, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 (fingers or the 3 card): 3 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 3, 'object': 'stick'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[8, 9, 10], answer=9, correct_when='Shows 9 (fingers or the 9 card): 9 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 9, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7, 'object': 'stick'}),
        dict(mode='point', prompt='Point to the ribbon that is longer.', at=2, correct_when='Points to B (11 cm is longer than 6 cm)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 6, 'color': 'green'}, {'name': 'B', 'len': 11, 'color': 'red'}], 'units': True}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): about 7 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 7.2, 'object': 'stick'}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Joud right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): False. It does not start at 0. It is 9 cm long.', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 1, 'end': 10, 'object': 'ribbon'}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[6, 7, 8], answer=7, correct_when='Shows 7 (fingers or the 7 card): 7 cm (6, 7 or 8 cm are all right)', tool={'k': 'unitmeasure', 'mode': 'height', 'items': [{'name': 'Mo', 'len': 9}, {'name': 'Rashid', 'len': 5}, {'name': 'Saad', 'len': 7}], 'unit': 'cubes', 'units': True}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[10, 11, 12], answer=11, correct_when='Shows the 11 card: 11 cm', tool={'k': 'ruler', 'unit': 'cm', 'length': 15, 'start': 0, 'end': 11, 'object': 'stick'}),
        dict(mode='point', prompt='Point to the line that is longer.', at=2, correct_when='Points to B (8 cm is longer than 5 cm)', tool={'k': 'unitmeasure', 'mode': 'length', 'items': [{'name': 'A', 'len': 5, 'color': 'green'}, {'name': 'B', 'len': 8, 'color': 'red'}], 'units': True}),
    ],
})
