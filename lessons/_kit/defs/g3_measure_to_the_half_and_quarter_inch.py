"""G3 · Measure to the half and quarter inch. Custom CCSS lesson #31 · 3.MD.B.4.
No White Rose step exists. Sources: the CCSS standard 3.MD.B.4 (generate measurement data by measuring lengths using
rulers marked with halves and fourths of an inch); its Essential Element EE.3.MD.4 (measure the length of objects using
standard tools including rulers, yardsticks, and meter sticks) for the SPED access notes; our own problems.
Pictures: inch rulers with half-inch and quarter-inch marks and a pencil or crayon lined up at 0 (or not, for the
error problem), drawn with svg. Lengths are written as mixed numbers: 2 1/4 inches."""
from lessons import SBOX, BOX, choices, _gd, money_svg
from defs._cc_b3 import ruler_in, area, col, lab, C1, C3, C4
from defs._w07_g3 import rparts

FR = lambda t: f'<p class="frame">{t}</p>'
IN = FR(f'{BOX} inches')
R = lambda obj, n=None, **k: ruler_in(n or int(obj) + 1, obj=obj, **{'u': 110, **k})

L = dict(
    id="G3_Measure_to_the_half_and_quarter_inch", warm_h=30, check_h=48,
    tools=["ruler", "numberline", "fractionbar", "lineplot"],
    grade="Grade 3",
    title="Measure to the half and quarter inch",
    ican="I can measure lengths to the nearest half inch and quarter inch.",
    ccss="3.MD.B.4",
    wrm="Custom CCSS lesson · #31",
    student_intro="In this lesson we will measure with a ruler to the nearest half inch and quarter inch.",
    warm4=[
        dict(q=f'<p class="big">63 ÷ 7 = {SBOX}</p>', a="9", slide="63 ÷ 7 = ___", strand="Division", when="fluency", calc=True),
        dict(q=f'Find the total.{money_svg([5, 1], [50])}<p class="big">QR {SBOX} and {SBOX} dh</p>', a="QR 6 and 50 dh", slide="A QR 5 note, a QR 1 note and a 50 dh coin. Find the total.",
             strand="Money", when="last month"),
        dict(q=f'School starts at 7:30. Break is 2 hours later. Write the time of the break.<p class="big">{SBOX}</p>', a="9:30",
             slide="School starts at 7:30. Break is 2 hours later. What time is the break?", strand="Time", when="last week"),
        dict(q=f'Find the area.{area(3, 8, s=24)}<p class="big">{SBOX} square units</p>', a="24 square units", slide="Find the area: 3 rows of 8 squares.",
             strand="Area", when="last term"),
    ],
    warm_domains=["Division", "Time"],
    prereq=[
        dict(q=f'<p>Count the quarters in 1 whole.</p><p class="big">{SBOX}</p>', a="4", slide="Count the quarters in 1 whole."),
        dict(q=f'Write the fraction that is shaded.{rparts([0.25, 0.5, 0.75], w=200, h=56, shade={0, 1, 2})}<p class="big">{SBOX}</p>', a="3/4",
             slide="Write the fraction that is shaded."),
        dict(q=f'Find the length of the pencil.{ruler_in(4, obj=3, u=60, quarter=False)}<p class="big">{SBOX} inches</p>', a="3 inches", slide="Find the length of the pencil."),
    ],
    intro=dict(
        vocab=[("inch (in)", "a unit of length"), ("half inch", "halfway between 2 inch marks"), ("quarter inch", "1 of 4 equal parts of an inch")],
        svg=R(2.75),
        rule="Line up the end with 0. Find the last inch mark before the end. Count the halves or quarters after it.",
        stem="The ___ is ___ inches long.",
    ),
    ido=[
        dict(prompt="Measure the pencil to the nearest half inch.", svg=R(3.5, quarter=False), work=IN, a="3 1/2 inches",
             notes="DO: Check the pencil starts at 0. SAY: 'The last inch mark before the end is 3.' The end is on the half-inch mark: 'halfway to 4.' 'The pencil is 3 and 1 half inches long.' Write 3 1/2."),
        dict(prompt="Measure the pencil to the nearest quarter inch.", svg=R(2.25), work=IN, a="2 1/4 inches",
             notes="SAY: 'Each inch is cut into 4 equal parts: quarters.' The last inch mark is 2. Count the quarters after it: 1 quarter. '2 and 1 quarter inches.' Write 2 1/4."),
        dict(prompt="Measure the crayon to the nearest quarter inch.", svg=R(4.75, kind="bar", fill=C4), work=IN, a="4 3/4 inches",
             notes="The last inch mark is 4. Count quarters: 1, 2, 3. 'Three quarters.' The crayon is 4 3/4 inches. SAY: 'The middle long line is 2 quarters: 1 half.'"),
    ],
    wedo=[
        dict(prompt="Measure the pencil to the nearest half inch.", svg=R(1.5, quarter=False), work=IN, a="1 1/2 inches",
             notes="Partners: A checks the start is at 0, B finds the last inch mark (1). The end is halfway to 2: 1 1/2 inches."),
        dict(prompt="Measure the pencil to the nearest quarter inch.", svg=R(3.25), work=IN, a="3 1/4 inches",
             notes="ASK: 'Last inch mark?' (3.) 'How many quarters after it?' (1.) 3 1/4 inches."),
        dict(wide=True, prompt="Dalal says, “The pencil is 4 inches long.” Circle Yes or No.", svg=ruler_in(5, obj=3, start=1), work=choices(["Yes", "No"]) + IN,
             a="No. The pencil starts at 1, not 0. It ends at 4, so it is 3 inches long.",
             notes="ASK: 'Where does the pencil start?' (1.) 'Dalal read the end only.' Count the inches from 1 to 4: 3. SAY: 'Line up the end with 0, or count the spaces.'"),
        dict(prompt="Write the mark the arrow points to.", svg=ruler_in(4, arrow=2.75, u=110), work=IN, a="2 3/4 inches",
             notes="The last inch mark before the arrow is 2. Count quarters: 3. 2 3/4. ASK: 'Is it closer to 2 or 3?' (3.)"),
    ],
    youdo=[
        dict(stars=1, prompt="Measure the pencil to the nearest half inch.", svg=R(4.5, quarter=False), work=IN, a="4 1/2 inches"),
        dict(stars=1, prompt="Measure the pencil to the nearest quarter inch.", svg=R(2.5), work=IN, a="2 1/2 inches (2 2/4)"),
        dict(stars=1, prompt="Write the mark the arrow points to.", svg=ruler_in(3, arrow=1.5, u=140), work=IN, a="1 1/2 inches"),
        dict(stars=2, prompt="Measure the crayon to the nearest quarter inch.", svg=R(3.75, kind="bar", fill=C1), work=IN, a="3 3/4 inches"),
        dict(stars=2, wide=True, prompt="Measure the pencil to the nearest quarter inch.", svg=R(5.25), work=IN, a="5 1/4 inches"),
        dict(stars=2, prompt="Write the mark the arrow points to.", svg=ruler_in(4, arrow=3.25, u=110), work=IN, a="3 1/4 inches"),
        dict(stars=3, wide=True, prompt="The crayon does not start at 0. Find its length.", svg=ruler_in(5, obj=2.5, start=1, u=100, kind="bar", fill=C3), work=IN, multistep=True,
             a="It starts at 1 and ends at 3 1/2. It is 2 1/2 inches long."),
        dict(stars=3, wide=True, prompt="Measure both. Find how much longer the pencil is.", svg=col(R(4.5, 5, u=90), R(2.5, 5, u=90, kind="bar", fill=C4), gap=6),
             work=FR(f'pencil: {BOX} in&nbsp; crayon: {BOX} in') + FR(f'{BOX} inches longer'), a="4 1/2 in and 2 1/2 in. The pencil is 2 inches longer.", multistep=True),
    ],
    exit=[
        dict(prompt="Measure the pencil to the nearest half inch.", svg=R(5.5, quarter=False, u=72), work=IN, a="5 1/2 inches"),
        dict(prompt="Measure the crayon to the nearest quarter inch.", svg=R(1.75, kind="bar", fill=C1), work=IN, a="1 3/4 inches"),
    ],
)
L["warm"] = [dict(low=L["warm4"][0], high=L["warm4"][2]), dict(low=L["warm4"][1], high=L["warm4"][3])]

# ---------- custom guide (Guide D format), 3.MD.B.4 / EE.3.MD.4, keyed to problem types ----------
L["guide_src"] = "Awsaj custom guide (Guide D format) · 3.MD.B.4"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We line up the end with 0, find the last inch mark, then count halves or quarters: “The ___ is ___ inches long.”</p>
<div class="dnm"><b>Do not miss:</b> each inch has 4 equal parts: quarters. The middle mark is 2 quarters, which is 1 half. Write lengths as mixed numbers: 2 1/4 inches.</div>
<h4>Key model</h4><p>An inch ruler: long lines for inches, middle lines for halves, short lines for quarters. Real rulers and objects.</p>
<h4>Avoid</h4><p>Eighths. Line plots (next lesson).</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes, 4 minutes: 1 and 2 first, then 3 and 4. 63 ÷ 7 (fluency), money in QR and dh (last month), time (last week), area (last term).</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>4 quarters make 1 whole.</li><li>3/4 shaded.</li><li>The pencil is 3 inches.</li></ul>
<div class="dnm"><b>Gate:</b> if measuring whole inches from 0 is not secure, measure real objects in whole inches first (EE.3.MD.4).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inch (in)</b> = a unit of length</li><li><b>half inch</b> = halfway between 2 inch marks</li><li><b>quarter inch</b> = 1 of 4 equal parts of an inch</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the end with 0.”</li><li>“What is the last inch mark before the end?”</li><li>“Count the quarters after it.”</li></ul>
<h4>Routine</h4><p>Start at 0, find the last inch mark, count halves or quarters, write the mixed number and “inches”.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>To the half inch: 3 1/2.</li><li>To the quarter inch: 2 1/4.</li><li>Three quarters: 4 3/4.</li></ol>
<h4>Watch for</h4><ul><li><b>Counting the lines, not the spaces:</b> “Count the jumps between lines.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>Partner A checks the start is at 0, partner B reads the end; both say the length.</p>
<h4>Watch for</h4><ul><li><b>Dalal reading the end when the start is not 0:</b> “Count the inches from the start.”</li><li><b>2 3/4 read as 3 1/4:</b> “Which inch mark comes BEFORE the end?”</li></ul>
<h4>If stuck</h4><p>Half inches only. Fold a 1 inch paper strip into halves, then quarters.</p>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Real inch rulers and pencils on the tables.</p>
<h4>Skip if overloaded</h4><p>Protect: half inches, then quarter inches from 0. Leave the ★★★ problems (not starting at 0, compare) until reading is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>5 1/2 inches. Shows: reads a half inch.</li><li>1 3/4 inches. Shows: reads quarters.</li></ul>
<h4>Show call</h4><p>“Dalal says the crayon is 2 3/4 inches. Amal says 2 1/2.” Put a real ruler under it: who is right?</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ is ___ inches long.” “It is between ___ and ___ inches.”</p><h4>Support</h4><p>Inch rulers, a 1 inch paper strip to fold, pencils and crayons to measure.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 problems from earlier lessons.",
                      point="Warm-up is review, not new learning. Boxes 1 and 2 first, then 3 and 4.",
                      tier2="Read each box aloud. QR notes and dh coins for box 2, a clock for box 3.")
L["learn_guide"] = _gd(intro="In this lesson we will measure with a ruler to the nearest half inch and quarter inch.",
                       point="Length is the space from 0 to the end. Each inch is cut into 2 halves or 4 quarters, so we count the parts after the last whole inch.",
                       ell="Pre-teach 3 words: inch (show it on a ruler), half inch, quarter inch (fold a paper inch in 2, then in 4).",
                       student="“The ___ is ___ inches long.” Rehearse: choral, partner, alone.",
                       tier2="EE.3.MD.4 (measure with standard tools): put a real ruler and a pencil in the student's hands; line up 0 together every time.")
RU = lambda v, **k: {"k": "ruler", "unit": "in", "length": v, **k}
NLQ = lambda a, b, m: {"k": "numberline", "from": a, "to": b, "den": 4, "marks": [m]}
for p, g in zip(L["prereq"], [
    _gd(intro="How many quarters make 1 whole?", steps=["A quarter is 1 of 4 equal parts.", "4 quarters make 1 whole."], tools=[{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "labelParts": True}],
        point="1 whole cut into 4 equal parts makes 4 quarters.", ell="Frame: “4 quarters make 1 whole.”", tier2="Fold a paper square into 4.", watch="Writing 2. Response: “Quarters: 4 equal parts.”"),
    _gd(intro="We name the shaded fraction.", steps=["Count the equal parts: 4.", "Count the shaded parts: 3.", "Write 3/4."], tools=[{"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}],
        point="The bar is cut into 4 equal parts and 3 are shaded: 3/4.", ell="Frame: “3 out of 4 equal parts.”", tier2="Count with a finger.", watch="Writing 3/1 or 1/3. Response: “Parts in 1 whole on the bottom.”"),
    _gd(intro="We measure in whole inches.", steps=["The pencil starts at 0.", "The end is on 3.", "Say: “3 inches.”"], tools=[RU(3)],
        point="The pencil starts at 0, so the end mark is its length.", ell="Frame: “The pencil is ___ inches long.”", tier2="Measure a real pencil.",
        watch="Writing 4 (counts the lines). Response: “Count the spaces from 0.”", stuck="Gate: if this is not secure, measure in whole inches first."),
]): p["guide"] = g
for p, g in zip(L["ido"], [
    _gd(intro="We measure to the nearest half inch.", steps=["Check the start is at 0.", "The last inch mark is 3.", "The end is halfway to 4.", "Say: “3 1/2 inches.”"],
        tools=[RU(3.5), NLQ(0, 4, 3.5)], point="The half mark cuts the inch into 2 equal parts; the pencil ends 1 half past 3.", say="“The last inch mark before the end is…?”",
        student="“The pencil is 3 1/2 inches long.”", ell="Point to the half mark: “half.”", tier2="Fold a paper inch in half and lay it on.", watch="Writing 4. Response: “Did it reach 4?”"),
    _gd(intro="We measure to the nearest quarter inch.", steps=["Each inch has 4 quarters.", "The last inch mark is 2.", "Count quarters after it: 1.", "Say: “2 1/4 inches.”"],
        tools=[RU(2.25), NLQ(0, 4, 2.25)], point="Each inch has 4 equal parts; the pencil ends 1 quarter past 2.", say="“Count the quarters after the inch mark.”",
        student="“The pencil is 2 1/4 inches long.”", ell="Frame: “It is ___ and ___ quarter inches.”", tier2="Color the 4 spaces in one inch.", watch="Writing 2 1/2. Response: “Count the small spaces.”"),
    _gd(intro="We measure the crayon.", steps=["The last inch mark is 4.", "Count quarters: 1, 2, 3.", "Say: “4 3/4 inches.”"], tools=[RU(4.75), NLQ(0, 5, 4.75)],
        point="The crayon ends 3 quarters past 4.", say="“The middle line is 2 quarters: 1 half.”", student="“The crayon is 4 3/4 inches long.”",
        ell="Count quarters aloud together.", tier2="Lay a quarter-inch strip.", watch="Writing 5 3/4 (next inch). Response: “The inch BEFORE the end.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="We measure to the half inch.", steps=["Start at 0.", "Last inch mark: 1.", "Halfway to 2: 1 1/2."], tools=[RU(1.5)], point="The pencil ends at the mark halfway between 1 and 2.",
        student="“1 1/2 inches.”", ell="Partners say the stem.", tier2="Real ruler.", watch="Writing 2. Response: “Halfway, not all the way.”"),
    _gd(intro="We measure to the quarter inch.", steps=["Last inch mark: 3.", "1 quarter after it.", "3 1/4."], tools=[RU(3.25)], point="It ends 1 quarter past 3: count the quarter marks after 3.",
        student="“3 1/4 inches.”", ell="Frame: “It is ___ inches long.”", tier2="Count the small spaces.", watch="Writing 3 1/2. Response: “1 small space is 1 quarter.”"),
    _gd(intro="Dalal says 4 inches. Is Dalal right?", steps=["The pencil starts at 1.", "It ends at 4.", "Count the inches from 1 to 4: 3.", "Circle No."], tools=[RU(3, start=1)],
        point="Length counts the inches from start to end; this pencil starts at 1, so 4 is not its length.", student="“No. It is 3 inches long.”", ell="Thumbs up or down, then the frame.", tier2="Slide the pencil to 0 and measure again.",
        watch="Agreeing with Dalal. Response: “Where does it start?”"),
    _gd(intro="Where is the arrow?", steps=["Last inch mark: 2.", "Count quarters: 3.", "2 3/4."], tools=[NLQ(0, 4, 2.75)], point="The arrow is 3 quarter marks past 2.",
        student="“The arrow is at 2 3/4 inches.”", ell="Frame: “It is between ___ and ___.”", tier2="Count spaces with a pencil tip.", watch="Writing 3 1/4. Response: “Which inch mark comes before?”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="We measure to the half inch.", steps=["Start at 0.", "Last inch mark: 4.", "Halfway: 4 1/2."], tools=[RU(4.5)], point="The pencil ends halfway between 4 and 5.",
        tell="“Check the start is at 0.”", ell="Frame: “The pencil is ___ inches long.”", tier2="Real ruler.", watch="Writing 5. Response: “Halfway.”"),
    _gd(intro="We measure to the quarter inch.", steps=["Last inch mark: 2.", "2 quarters: 1 half.", "2 1/2 (or 2 2/4)."], tools=[RU(2.5)], point="2 quarters are the same as 1 half: the halfway mark.",
        tell="“The middle line is 1 half.”", ell="Frame: “It is ___ inches long.”", tier2="Fold a paper inch.", watch="Writing 2 2. Response: “2 and 2 quarters: 2 1/2.”"),
    _gd(intro="Where is the arrow?", steps=["Last inch mark: 1.", "Halfway: 1 1/2."], tools=[NLQ(0, 3, 1.5)], point="The arrow is at the halfway mark between 1 and 2.",
        tell="“Find the inch mark first.”", ell="Frame: “The arrow is at ___.”", tier2="Count the spaces.", watch="Writing 2 1/2. Response: “The inch before.”"),
    _gd(intro="We measure the crayon.", steps=["Last inch mark: 3.", "3 quarters.", "3 3/4."], tools=[RU(3.75)], point="★★ The crayon ends 3 quarters past 3.",
        tell="“Count the small spaces after 3.”", ell="Frame: “The crayon is ___ inches long.”", tier2="Color the quarters.", watch="Writing 4 3/4. Response: “The inch BEFORE the end.”"),
    _gd(intro="We measure the pencil.", steps=["Last inch mark: 5.", "1 quarter.", "5 1/4."], tools=[RU(5.25)], point="★★ The pencil ends 1 quarter past 5.",
        tell="“Look closely at the end.”", ell="Frame: “It is ___ inches long.”", tier2="Real ruler.", watch="Writing 5 1/2. Response: “1 small space.”"),
    _gd(intro="Where is the arrow?", steps=["Last inch mark: 3.", "1 quarter.", "3 1/4."], tools=[NLQ(0, 4, 3.25)], point="★★ The arrow is 1 quarter mark past 3.",
        tell="“Count spaces, not lines.”", ell="Frame: “The arrow is at ___.”", tier2="Count with a pencil tip.", watch="Writing 3 1/2. Response: “Count again.”"),
    _gd(intro="The crayon starts at 1.", steps=["Start: 1. End: 3 1/2.", "Count from 1: 1 inch, 2 inches, then 1 half.", "2 1/2 inches."], tools=[RU(2.5, start=1)],
        point="★★★ Count the inches from where the crayon starts (1) to where it ends.", student="“It is 2 1/2 inches long.”", tell="“Count from where it starts.”", ell="Frame: “It starts at ___ and ends at ___.”",
        tier2="Slide it to 0 on a real ruler.", watch="Writing 3 1/2 (reads the end). Response: “Where does it start?”", reveals="Understands length as the distance between start and end."),
    _gd(intro="How much longer is the pencil?", steps=["Pencil: 4 1/2 in.", "Crayon: 2 1/2 in.", "4 1/2 − 2 1/2 = 2.", "The pencil is 2 inches longer."], tools=[RU(4.5), RU(2.5)],
        point="★★★ Measure both from 0, then find the difference.", student="“The pencil is 2 inches longer.”", tell="“Measure both first.”", ell="Frame: “The pencil is ___ inches longer.”",
        tier2="Lay both on one ruler and count the gap.", watch="Writing 7 (adds). Response: “How much LONGER: the gap.”", reveals="Uses measurement data."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="We measure to the half inch.", steps=["Last inch mark: 5.", "Halfway: 5 1/2."], tools=[RU(5.5)], point="The pencil ends halfway between 5 and 6.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 6. Note who rounds up.", reveals="Reads a half inch."),
    _gd(intro="We measure to the quarter inch.", steps=["Last inch mark: 1.", "3 quarters: 1 3/4."], tools=[RU(1.75)], point="The crayon ends 3 quarters past 1.", ell="Read the task aloud once.",
        tier2="No prompting.", watch="Writing 2 3/4. Note it for tomorrow.", reveals="Reads quarters."),
]): p["guide"] = g

# Visual / concrete support card for every problem (27 Nov): appended to each problem's note.
S = lambda concrete, visual, say, ideas, tools: dict(concrete=concrete, visual=visual, say=say, ideas=ideas, tools=tools)
_FR = {0.25: "1 quarter", 0.5: "1 half", 0.75: "3 quarters"}
def MEAS(v, obj="pencil", half=False):
    w, f = int(v), round(v - int(v), 2)
    q = "1 half" if half else _FR[f]
    return S([f"Put a real {obj} on an inch ruler with its end on 0.", f"Find the last inch mark before the other end: {w}.",
              f"Fold a 1 inch paper strip into {'2' if half else '4'} equal parts. Lay it after {w}: the {obj} covers {q}."],
             ["Draw the ruler.", f"Color each {'half' if half else 'quarter'} space after {w}.", "Count the colored spaces."],
             f"“Start at 0. Find the last inch mark. Count the {'halves' if half else 'quarters'} after it.”",
             "Count the spaces, not the lines.", [RU(v), NLQ(0, w + 1, v)])
_SUP = {
    "prereq": [
        S(["Fold a paper square in half, then in half again.", "Open it: count the parts: 4."], ["Draw a bar.", "Split it into 4 equal parts.", "Count them."], "“4 quarters make 1 whole.”", "Cut a paper strip into 4 equal parts.",
          [{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "labelParts": True}]),
        S(["Use 4 fraction tiles of 1 quarter.", "Put 3 on the bar."], ["Draw a bar with 4 equal parts.", "Shade 3."], "“3 of 4 equal parts are shaded: 3 quarters.”", "Count the parts first, then the shaded parts.",
          [{"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}]),
        S(["Put a real pencil on a ruler at 0.", "Read the mark at the end: 3."], ["Draw jumps of 1 inch from 0 to 3.", "Count the jumps: 3."], "“Count the inch spaces from 0.”", "Use 1 inch cubes in a line.", [RU(3)]),
    ],
    "ido": [MEAS(3.5, half=True), MEAS(2.25), MEAS(4.75, "crayon")],
    "wedo": [MEAS(1.5, half=True), MEAS(3.25),
             S(["Put a real pencil from 1 to 4 on a ruler.", "Slide it so its end is on 0.", "Read the other end: 3."], ["Draw jumps of 1 inch from 1 to 4.", "Count the jumps: 3."],
               "“Length is the inches from the start to the end.”", "Ask: “Where does it start?”", [RU(3, start=1)]),
             S(["Put a finger on the arrow on a real ruler.", "Find the inch mark before it: 2.", "Count the quarter spaces: 3."], ["Draw the inch from 2 to 3.", "Split it into 4 parts. Shade 3."],
               "“2 and 3 quarters: 2 3/4.”", "Is it closer to 2 or 3?", [NLQ(0, 4, 2.75)])],
    "youdo": [MEAS(4.5, half=True), MEAS(2.5),
              S(["Put a finger on the arrow on a real ruler.", "Find the inch mark before it: 1.", "It is halfway: 1 1/2."], ["Draw the inch from 1 to 2.", "Split it into 2 parts. Shade 1."], "“1 and 1 half.”", "Fold a paper inch in half.", [NLQ(0, 3, 1.5)]),
              MEAS(3.75, "crayon"), MEAS(5.25),
              S(["Put a finger on the arrow.", "Find the inch mark before it: 3.", "Count the quarter spaces: 1."], ["Draw the inch from 3 to 4.", "Split it into 4 parts. Shade 1."], "“3 and 1 quarter.”", "Count spaces with a pencil tip.", [NLQ(0, 4, 3.25)]),
              S(["Put a crayon from 1 to 3 1/2 on a real ruler.", "Slide it so its end is on 0.", "Read the other end: 2 1/2."], ["Draw jumps from 1: 1 inch, 1 inch, 1 half.", "Add them: 2 1/2."],
                "“Count from where it starts.”", "Ask: “Where does it start? Where does it end?”", [RU(2.5, start=1)]),
              S(["Lay the pencil and the crayon side by side with both ends at 0.", "Measure the gap between their other ends: 2 inches."], ["Draw both bars on one ruler.", "Shade the gap.", "Count the inches in the gap."],
                "“How much longer: the gap between the ends.”", "Measure both first.", [RU(4.5), RU(2.5)])],
    "exit": [S(["Use a real ruler."], ["Draw the halves after 5."], "“Start at 0. Count the halves.”", "Exit ticket: support only after the student tries alone.", [RU(5.5)]),
             S(["Use a real ruler."], ["Draw the quarters after 1."], "“Start at 0. Count the quarters.”", "Exit ticket: support only after the student tries alone.", [RU(1.75)])],
}
for _sec, _ss in _SUP.items():
    assert len(_ss) == len(L[_sec]), _sec
    for _p, _s in zip(L[_sec], _ss):
        _p["guide"] = _p["guide"] + _gd(support=_s)

# Warm-up teacher wording, tools and support for each of the 4 boxes (27 Nov).
L["warm4_guides"] = [
    _gd(intro="In this box we divide by 7.", steps=["Read 63 ÷ 7.", "Think: 7 × what = 63?", "7 × 9 = 63. Write 9."],
        point="÷ undoes ×: 7 × 9 = 63, so 63 ÷ 7 = 9.", ell="Frame: “63 ÷ 7 = ___.”", tier2="Give a multiplication chart.",
        watch="Writing 56 or 70. Response: “7 times what makes 63?”", tools=[{"k": "multchart", "col": 7}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?", "answer": 9}],
        support=S(["Take 63 counters.", "Share them into 7 cups.", "Count 1 cup: 9."], ["Draw a bar of 63 with 7 equal parts.", "Count in 7s to 63: 9 jumps."], "“Think 7 × what.”", "Use 7 × 10 = 70, then 1 seven less.",
                  [{"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?", "answer": 9}])),
    _gd(intro="In this box we find the total money.", steps=["QR 5 + QR 1 = QR 6.", "Add the 50 dh coin.", "Write QR 6 and 50 dh."],
        point="Count the notes first, then the coins.", ell="Frame: “The total is QR ___ and ___ dh.”", tier2="Give play notes and coins.",
        watch="Writing QR 56 or QR 7. Response: “50 dh is not a whole riyal. Write the dh.”", tools=[{"k": "money", "notes": [5, 1], "coins": [50], "total": True}],
        support=S(["Put a QR 5 note, a QR 1 note and a 50 dh coin on the table.", "Count the notes: QR 6.", "Add the coin: QR 6 and 50 dh."], ["Draw the notes and the coin.", "Count on: QR 5, QR 6, then 50 dh."],
                  "“Notes first, then coins.”", "QR 1 is 100 dh, so 50 dh is half a riyal.", [{"k": "money", "notes": [5, 1], "coins": [50], "total": True}])),
    _gd(intro="In this box we find a time 2 hours later.", steps=["Start at 7:30.", "1 hour later: 8:30.", "2 hours later: 9:30."],
        point="Hours later: the hour goes up; the minutes stay the same.", ell="Frame: “The break is at ___.”", tier2="Give a geared clock.",
        watch="Writing 7:32. Response: “2 hours, not 2 minutes.”", tools=[{"k": "clock", "time": "7:30", "to": "9:30"}],
        support=S(["Set a geared clock to 7:30.", "Turn the minute hand all the way around 2 times."], ["Draw a time line: 7:30, 8:30, 9:30."], "“Each turn of the long hand is 1 hour.”", "Count the hours on fingers.",
                  [{"k": "clock", "time": "7:30", "to": "9:30"}])),
    _gd(intro="In this box we find the area.", steps=["Count the rows: 3.", "Count the squares in a row: 8.", "3 × 8 = 24 square units."],
        point="Area is the number of unit squares that cover the shape: 3 rows of 8.", ell="Frame: “The area is ___ square units.”", tier2="Give square tiles.",
        watch="Writing 22 (perimeter). Response: “Count the squares inside.”", tools=[{"k": "areatiles", "cols": 8, "rows": 3}],
        support=S(["Cover the rectangle with 3 rows of 8 square tiles.", "Count in 8s: 8, 16, 24."], ["Draw the 3 rows.", "Write 8 next to each row. Add."], "“Area counts the squares inside.”", "Count 1 row, then multiply.",
                  [{"k": "areatiles", "cols": 8, "rows": 3}])),
]
for _w, _g in zip(L["warm4"], L["warm4_guides"]): _w["guide"] = _g

# ---------- best tools (G3 best-tools wave, 27 Nov; handoff/team/BESTTOOLS.md) ----------
# Each problem's 2-3 best tools, best first, pre-loaded with its own numbers (rank 1 = the model that shows the
# problem's structure; planned tools show as coming soon, at least one built tool in every row), then the Visual /
# concrete support card's (concrete_tool, visual_tool). Called last, after any no_slash / post-processing.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?", "answer": 9}, {"k": "array", "rows": 7, "cols": 9, "showTotal": True}, {"k": "multchart", "col": 7}],
        [{"k": "money", "notes": [5, 1], "coins": [50], "total": True}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"]], "label": "dh"}, {"k": "doublenumberline", "top": {"from": 0, "to": 7, "step": 1, "label": "QR"}, "bottom": {"from": 0, "to": 700, "step": 100, "label": "dh"}, "pairs": [["QR 6 and 50 dh", "?"]], "answers": [650]}],
        [{"k": "clock", "time": "7:30", "to": "9:30"}, {"k": "timeline", "start": "7:30", "end": "9:30", "ticks": 5, "clock": True}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}],
        [{"k": "areatiles", "cols": 8, "rows": 3}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}, {"k": "grid", "cols": 8, "rows": 3}],
    ],
    "prereq": [
        [{"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "labelParts": True}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 4}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "4/4", "show": "?"}]}],
        [{"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}, {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}, {"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": 3, "show": "?", "answer": 3}]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "3 1/2", "show": "?", "answer": "3 1/2"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "2 1/4", "show": "?", "answer": "2 1/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 3/4", "marks": 4, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "4 3/4", "show": "?", "answer": "4 3/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "1 1/2", "show": "?", "answer": "1 1/2"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "3 1/4", "show": "?", "answer": "3 1/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": 3, "show": "?", "answer": 3}]}],
        [{"k": "numberline", "from": 0, "to": 4, "den": 4, "marks": ["2 3/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "4 1/2", "show": "?", "answer": "4 1/2"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "2 1/2", "show": "?", "answer": "2 1/2"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "numberline", "from": 0, "to": 3, "den": 4, "marks": ["1 1/2"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 3/4", "marks": 4, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "3 3/4", "show": "?", "answer": "3 3/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "5 1/4", "marks": 4, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "5 1/4", "show": "?", "answer": "5 1/4"}]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "numberline", "from": 0, "to": 4, "den": 4, "marks": ["3 1/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 2, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "2 1/2", "show": "?", "answer": "2 1/2"}]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "4 1/2", "show": "?", "answer": "4 1/2"}]}],
    ],
    "exit": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "5 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "5 1/2", "show": "?", "answer": "5 1/2"}]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 3/4", "marks": 4, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "1 3/4", "show": "?", "answer": "1 3/4"}]}],
    ],
})
set_support_tools(L, {
    "warm": [
        ({"k": "equalgroups", "groups": 7, "each": "?", "total": 63, "answer": 9}, {"k": "barmodel", "mode": "share", "total": 63, "groups": 7, "each": "?", "answer": 9}),
        ({"k": "money", "notes": [5, 1], "coins": [50], "total": True}, {"k": "numberline", "from": 0, "to": 700, "step": 100, "labels": "ends", "jumps": [[0, 500, "+500"], [500, 600, "+100"], [600, 650, "+50"]], "label": "dh"}),
        ({"k": "clock", "time": "7:30", "to": "9:30"}, {"k": "numberline", "from": 0, "to": 60, "step": 5, "labels": "all", "marks": [{"at": 30, "show": "?", "answer": 30}], "label": "Minutes past the hour"}),
        ({"k": "areatiles", "cols": 8, "rows": 3}, {"k": "array", "rows": 3, "cols": 8, "showTotal": True}),
    ],
    "prereq": [
        ({"k": "paperfold", "shape": "strip", "parts": 4, "shade": 4}, {"k": "fractionbar", "den": 4, "shaded": 4, "bars": 1, "labelParts": True}),
        ({"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}, {"k": "fractionbar", "den": 4, "shaded": 3, "bars": 1}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": 3, "show": "?", "answer": 3}]}),
    ],
    "ido": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/2", "marks": 2, "object": "pencil"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/4", "marks": 4, "object": "pencil"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 3/4", "marks": 4, "object": "crayon"}),
    ],
    "wedo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 1/2", "marks": 2, "object": "pencil"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 1/4", "marks": 4, "object": "pencil"}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3, "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": 3, "show": "?", "answer": 3}]}),
        ({"k": "numberline", "from": 0, "to": 4, "den": 4, "marks": ["2 3/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
    ],
    "youdo": [
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 1/2", "marks": 2, "object": "pencil"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 4, "object": "pencil"}),
        ({"k": "numberline", "from": 0, "to": 3, "den": 4, "marks": ["1 1/2"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "3 3/4", "marks": 4, "object": "crayon"}),
        ({"k": "paperfold", "shape": "strip", "parts": 4}, {"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "5 1/4", "marks": 4, "object": "pencil"}),
        ({"k": "numberline", "from": 0, "to": 4, "den": 4, "marks": ["3 1/4"]}, {"k": "fractionbar", "den": 4, "shaded": 0, "labelParts": True}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "2 1/2", "marks": 2, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "2 1/2", "show": "?", "answer": "2 1/2"}]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "4 1/2", "marks": 2, "object": "pencil"}, {"k": "fractionbar", "den": 2, "shaded": 0, "labelParts": True}),
    ],
    "exit": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "5 1/2", "marks": 2, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 6, "den": 2, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "5 1/2", "show": "?", "answer": "5 1/2"}]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": "1 3/4", "marks": 4, "object": "crayon"}, {"k": "numberline", "from": 0, "to": 6, "den": 4, "labels": [0, 1, 2, 3, 4, 5, 6], "marks": [{"at": "1 3/4", "show": "?", "answer": "1 3/4"}]}),
    ],
})

# Picture fixes G3 (pattern 7): these pictures are read or counted on paper, so they print large (defs/_pic_size.py).
from defs._pic_size import enlarge as _enlarge  # noqa: E402
_enlarge(L, [('exit', 0), ('youdo', 0), ('youdo', 2), ('youdo', 6), ('youdo', 7)], 45, 170)
