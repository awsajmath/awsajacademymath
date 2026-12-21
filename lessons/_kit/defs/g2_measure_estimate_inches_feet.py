"""Grade 2 · Measure and estimate in inches and feet.
Custom CCSS lesson #14 (2.MD.A.3: estimate lengths using units of inches, feet, centimeters and meters; with 2.MD.A.1
measuring with a ruler as the tool). No White Rose step exists (White Rose measures in metric only).
Sources: the CCSS standard and its Essential Element from the site data, EE.2.MD.3 (order objects by length using
non-standard units), used for the Tier 2 access notes. Pictures are our own: inch rulers with objects lined up."""
import svg
from lessons import _gd
from defs._cc_b1 import w4, ruler, fr, choices, vis, big

TF = '<p class="frame"><span class="pick">True</span> <span class="pick">False</span></p>'
IN = fr("{B} inches")
UNIT = choices(["inches", "feet"])


def RU(n, start=0, to=6):
    return {"k": "ruler", "unit": "in", "length": to, "start": start, "end": start + n}


def NL(a, b, to=6):
    return {"k": "numberline", "from": 0, "to": to, "jumps": [[a, b, f"{b - a} in"]]}


def dots_groups(g, n, r=9, gap=24, sep=26):
    """g groups of n dots in rings (equal groups picture)."""
    body, x = "", 6
    for _ in range(g):
        w = n * gap
        body += f'<rect x="{x}" y="4" width="{w + 8}" height="{2*r + 22}" rx="16" fill="none" stroke="#222" stroke-width="2"/>'
        for i in range(n):
            body += f'<circle cx="{x + 4 + gap/2 + i*gap}" cy="{4 + r + 11}" r="{r}" fill="#2f6fd1"/>'
        x += w + 8 + sep
    return svg._svg(round(x - sep + 6), 2 * r + 30, body)


W4, WARM = w4([
    dict(q=f'Circle the time.{vis(svg.clock(3, 0))}{choices(["3 o’clock", "half past 3"])}', a="3 o’clock", slide="Circle the time: 3 o’clock or half past 3?", strand="Time", when="last term"),
    dict(q=f'Circle the <b>even</b> number.{choices([7, 12])}', a="12", slide="Circle the even number: 7 or 12.", strand="Odd and even", when="last month"),
    dict(q=f'3 groups of 4. How many?{vis(dots_groups(3, 4))}{big("{B}")}', a="12", slide="3 groups of 4. How many in all?", strand="Multiply", when="last month"),
    dict(q=big("70 + {B} = 100"), a="30", slide="70 + ___ = 100", strand="Add to 100", when="last term"),
])

L = dict(
    id="G2_Measure_estimate_inches_feet", warm_h=30, check_h=46,
    tools=["ruler", "numberline", "unitmeasure", "grid"],
    grade="Grade 2",
    title="Measure and estimate in inches and feet",
    ican="I can measure in inches and estimate lengths in inches and feet.",
    ccss="2.MD.A.3",
    wrm="Custom CCSS lesson · #14",
    warm_domains=["Time", "Odd and even", "Multiply", "Add to 100"],
    warm4=W4, warm=WARM,
    prereq=[
        dict(q=f'Circle the <b>longer</b> one.{vis(svg.stack(ruler(6, 40, 5, "pencil", rule=False), ruler(6, 40, 3, "crayon", rule=False), gap=6))}', a="the pencil", slide="Circle the longer one: the pencil or the crayon."),
        dict(q=f'Start measuring at {{B}} on a ruler.'.replace("{B}", '<span class="box sm"></span>'), a="0", slide="On a ruler, where do we start measuring?"),
        dict(q=f'Circle the <b>longer</b> unit.{choices(["1 cm", "1 m"])}', a="1 m", slide="Which is longer: 1 cm or 1 m?"),
    ],
    intro=dict(
        vocab=[("inch (in)", "a small unit: about 1 paper clip long"), ("foot (ft)", "12 inches: about 1 ruler long"), ("estimate", "a close answer, not exact")],
        svg=ruler(6, 56, 4, "pencil"),
        rule="Line up the end with 0. Read the number at the other end. Small things: inches. Big things: feet.",
        stem="The ___ is about ___ inches long.",
    ),
    ido=[
        dict(prompt="Find the length of the pencil.", svg=ruler(6, 60, 5, "pencil"), work=IN, a="5 inches",
             notes="DO: Point to 0. SAY: “The pencil starts at 0.” Slide your finger to the tip: 5. SAY: “The pencil is 5 inches long.”"),
        dict(prompt="Circle the better unit for a classroom door.", work=UNIT, a="feet",
             notes="THINK ALOUD: “A door is much longer than my hand. Feet is the bigger unit.” Hold up a 1-foot ruler beside the door."),
        dict(prompt="A ruler is 1 foot long. How many inches is 1 foot?", svg=ruler(12, 48), work=IN, a="12 inches",
             notes="DO: Count the inches on a real 12-inch ruler: 1 to 12. SAY: “1 foot is 12 inches.”"),
    ],
    wedo=[
        dict(prompt="Find the length of the crayon.", svg=ruler(6, 60, 3, "crayon"), work=IN, a="3 inches",
             notes="Partners: A checks the start is at 0, B reads the end. Say the stem together."),
        dict(prompt="Find the length of the key.", svg=ruler(6, 60, 2, "key"), work=IN, a="2 inches",
             notes="ASK: “Where does the key start? Where does it end?” Read the number at the end."),
        dict(prompt="About how long is a classroom door? Circle.", work=choices(["7 inches", "7 feet"]), a="7 feet",
             notes="ASK: “Is a door as long as 7 paper clips?” (No.) “As long as 7 rulers?” (Yes, about.)"),
        dict(prompt="The ribbon does not start at 0. Count the inches.", svg=ruler(6, 60, 4, "ribbon", start=1), work=IN, a="4 inches (from 1 to 5)",
             notes="SAY: “It starts at 1, not 0. Count the spaces: 1 to 2, 2 to 3, 3 to 4, 4 to 5.” That is 4 inches. Check: 5 − 1 = 4."),
    ],
    youdo=[
        dict(stars=1, prompt="Find the length of the eraser.", svg=ruler(6, 60, 2, "eraser"), work=IN, a="2 inches"),
        dict(stars=1, prompt="Find the length of the ribbon.", svg=ruler(6, 60, 6, "ribbon"), work=IN, a="6 inches"),
        dict(stars=1, prompt="Circle the better unit for a pencil.", work=UNIT, a="inches"),
        dict(stars=2, prompt="The spoon does not start at 0. Count the inches.", svg=ruler(6, 60, 3, "spoon", start=2), work=IN, a="3 inches (from 2 to 5)"),
        dict(stars=2, prompt="About how long is a teacher's desk? Circle.", work=choices(["4 inches", "4 feet"]), a="4 feet"),
        dict(stars=2, prompt="About how long is a pencil? Circle.", work=choices(["6 inches", "6 feet"]), a="6 inches"),
        dict(stars=3, prompt="Circle True or False. Fatima says the pencil is 6 inches long.", svg=ruler(6, 60, 5, "pencil", start=1), work=TF + IN, a="False. It goes from 1 to 6, so it is 5 inches."),
        dict(stars=3, multistep=False, prompt="1 foot is 12 inches. How many inches are 2 feet?", work=fr("2 feet = {B}"), a="24 inches"),
    ],
    exit=[
        dict(prompt="Find the length of the crayon.", svg=ruler(6, 60, 4, "crayon"), work=IN, a="4 inches"),
        dict(prompt="About how long is a guitar? Circle.", work=choices(["3 cm", "3 inches", "3 feet", "3 meters"]), a="3 feet"),
    ],
)
L["student_intro"] = "In this lesson we will measure in inches and estimate lengths in inches and feet."

L["guide_src"] = "Awsaj custom guide (Guide D format) · 2.MD.A.3"
L["guide_url"] = ""
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>We measure small things in inches with a ruler (start at 0) and estimate: small things in inches, big things in feet (1 foot = 12 inches): “The ___ is about ___ inches long.”</p>
<div class="dnm"><b>Do not miss:</b> line up the end with 0, not with the edge of the ruler. When the object does not start at 0, count the inch spaces.</div>
<h4>Key model</h4><p>A real 12-inch ruler, paper clips (about 1 inch), and a 1-foot strip to hold up beside big things.</p>
<h4>Note</h4><p>The rulers on the sheet are not true size: measure real objects with a real ruler too.</p><h4>Avoid</h4><p>Half inches (Grade 3). Converting feet to inches past 2 feet. Yards (next lesson).</p>
<h4>Standard and EE</h4><p>2.MD.A.3. EE.2.MD.3: order objects by length using non-standard units.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>4 boxes. Boxes 1 and 2 are easier, boxes 3 and 4 are harder. 4 minutes. Read every box aloud. Rotate: time, odd and even, multiply, add to 100.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Compare 2 lengths.</li><li>Start measuring at 0.</li><li>1 m is longer than 1 cm.</li></ul>
<div class="dnm"><b>Gate:</b> if a student cannot compare 2 lengths, line up real objects side by side first (EE.2.MD.3).</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>inch (in)</b> = a small unit: about 1 paper clip long</li><li><b>foot (ft)</b> = 12 inches: about 1 ruler long</li><li><b>estimate</b> = a close answer, not exact</li></ul>
<h4>Teacher words</h4><ul><li>“Line up the end with 0.”</li><li>“Read the number at the other end.”</li><li>“Small thing or big thing? Inches or feet?”</li></ul>
<h4>Routine</h4><p>Measure a real object, then the picture. Estimate first, then check. Choral, partner, alone.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Measure from 0 and read the end.</li><li>Choose inches or feet for a big thing.</li><li>1 foot = 12 inches on a real ruler.</li></ol>
<h4>Watch for</h4><ul><li><b>Starts at 1 or at the ruler's edge:</b> “Find 0. Line up the end.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A picks an object. B estimates: “about ___ inches” or “about ___ feet”. A measures. Swap.</p>
<h4>Watch for</h4><ul><li><b>Reads the start number when the object starts at 1:</b> “Count the spaces, or subtract.”</li><li><b>Says 7 inches for a door:</b> “Hold up 7 paper clips. Is the door that short?”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep rulers and paper clips on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: measuring from 0 and choosing the unit. Leave Fatima and 2 feet until secure.</p>""",
    "Exit": """<h4>Exit ticket (about 3 minutes)</h4><ul><li>4 inches. Shows: measures from 0.</li><li>3 feet (from 3 cm, 3 inches, 3 feet, 3 meters). Shows: estimates with the right unit.</li></ul>
<h4>Show call</h4><p>Show a crayon lined up from 1 to 4. “Khadija says 4 inches. Is that right?” (No: 1 to 4 is 3 inches.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: warm-up and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“The ___ is about ___ inches long.” “A ___ is big, so I use feet.”</p><h4>Support</h4><p>A real ruler, paper clips, a 1-foot strip. EE access: order 3 objects by length with paper clips first.</p>""",
}
L["warm_guide"] = _gd(intro="In this warm-up we practice 4 skills from before.",
    steps=["Read each box aloud.", "Students do box 1 and box 2.", "Then box 3 and box 4.", "Check the answers together."],
    point="Warm-up is review, not new learning. Boxes 1 and 2 are easier. Boxes 3 and 4 are harder.",
    tier2="Read every box aloud. Help: make 10 (9 + 1 + 7); pair up 12 cubes; count the dots in 4s; count on in tens from 70.")
for p, g in zip(L["prereq"], [
    _gd(intro="In this problem we compare 2 lengths.", steps=["Look at both ends.", "Which goes further?", "Circle the pencil."], tools=[RU(5)],
        point="Compare lengths: line up the ends; the one that reaches further is longer.", say="“Which is longer?”", ell="Gesture: hands apart for “longer”.", tier2="EE access: line up 2 real objects.",
        watch="Circling the thicker one. Response: “Longer is about end to end.”", stuck="Gate: compare and order real objects first."),
    _gd(intro="In this problem we find where to start on a ruler.", steps=["Find the first mark.", "It is 0.", "Write 0."], tools=[RU(1)],
        point="Start at 0: the ruler counts inch spaces from 0, so the end number is the length.", say="“Where do we start measuring?”", ell="Frame: “We start at 0.”", tier2="Point to 0 on a real ruler.", watch="Writing 1. Response: “Look left of 1.”"),
    _gd(intro="In this problem we find the longer unit.", steps=["1 cm is small: a fingertip.", "1 m is big: a big step.", "Circle 1 m."], tools=[{"k": "ruler"}],
        point="Unit size: 1 m is about 100 cm, so the meter is the longer unit.", say="“Which unit is longer?”", ell="Show with fingers and arms.", tier2="Hold a meter stick and a cube.", watch="Circling 1 cm. Response: “Show me 1 cm. Show me 1 m.”"),
]): p["guide"] = g
L["learn_guide"] = _gd(intro="In this part we learn 3 words: inch, foot and estimate.", point="Measure from 0. Choose inches for small things and feet for big things.",
                       ell="Pre-teach 3 words: inch, foot, estimate. Show a paper clip (about 1 inch) and a 12-inch ruler (1 foot).",
                       student="“The ___ is about ___ inches long.” Rehearse: choral, partner, on your own.",
                       tier2="EE access: order 3 objects by length with paper clips before using the ruler.")
for p, g in zip(L["ido"], [
    _gd(intro="In this problem we measure a pencil.", steps=["Line up the end with 0.", "Look at the tip.", "Read: 5.", "Write 5 inches."], tools=[RU(5)],
        point="Measure from 0: the pencil covers 5 inch spaces, so it is 5 inches.", say="“The pencil starts at 0.”", student="“The pencil is 5 inches long.”", ell="Point to 0, then to 5.", tier2="Measure a real pencil.",
        watch="Reading 6 (the next number). Response: “Read the number at the tip.”"),
    _gd(intro="In this problem we choose inches or feet for a door.", steps=["A door is big.", "Big things: feet.", "Circle feet."], tools=[{"k": "ruler"}],
        point="Choose the unit: a door is much longer than a paper clip, so feet (rulers) fit it better.", say="“Small thing or big thing?”", student="“A door is big, so I use feet.”", ell="Gesture: small and big.", tier2="Hold a 1-foot ruler by the door.",
        watch="Circling inches. Response: “How many paper clips would that be? Too many.”"),
    _gd(intro="In this problem we find how many inches are in 1 foot.", steps=["Count the inches: 1 to 12.", "Write 12."], tools=[{"k": "ruler", "length": 12}],
        point="1 foot = 12 inches: a foot ruler has 12 inch spaces.", say="“Count the inches.”", student="“1 foot is 12 inches.”", ell="Choral count to 12.", tier2="Use a real 12-inch ruler.",
        watch="Writing 10. Response: “Count to the end of the ruler.”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(intro="In this problem we measure a crayon.", steps=["Check: the end is at 0.", "Read the tip: 3.", "Write 3 inches."], tools=[RU(3)],
        point="Measure from 0: the end number counts the inch spaces the crayon covers: 3.", say="“Where does it start? Where does it end?”", student="“The crayon is 3 inches long.”", ell="Partners say the stem.", tier2="Measure a real crayon.",
        watch="Writing 4. Response: “Read the number at the tip.”"),
    _gd(intro="In this problem we measure a key.", steps=["The key starts at 0.", "It ends at 2.", "Write 2 inches."], tools=[RU(2)],
        point="Measure a short object: from 0 to 2 is 2 inch spaces, so 2 inches.", say="“Read the end.”", student="“The key is 2 inches long.”", ell="Frame: “It ends at 2.”", tier2="Use 2 paper clips to check.",
        watch="Writing 1. Response: “Look at the end of the key, not the ring.”"),
    _gd(intro="In this problem we estimate a door.", steps=["Think: 7 paper clips or 7 rulers?", "A door is big.", "Circle 7 feet."], tools=[{"k": "ruler", "length": 12}],
        point="Estimate with a sense of size: 7 paper clips is too short for a door; 7 rulers is about right.", say="“Is a door as short as 7 paper clips?”", student="“A door is about 7 feet tall.”", ell="Show 7 paper clips.", tier2="Hold up a 1-foot strip.",
        watch="Circling 7 inches. Response: “7 inches is shorter than a pencil.”"),
    _gd(intro="In this problem the ribbon starts at 1.", steps=["Find the start: 1. Find the end: 5.", "Count the spaces: 4.", "Or subtract: 5 − 1 = 4."], tools=[RU(4, start=1), NL(1, 5)],
        point="Measure when not at 0: the length is the spaces covered, from 1 to 5 is 4 spaces (5 − 1).", say="“Count the spaces, not the marks.”", student="“The ribbon is 4 inches long.”", ell="Frame: “It starts at 1. It ends at 5.”", tier2="Jump a finger across each space.",
        watch="Writing 5. Response: “It does not start at 0. Count the spaces.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(intro="In this problem we measure an eraser.", steps=["The end is at 0.", "Read the other end: 2.", "Write 2."], tools=[RU(2)],
        point="★ Measure from 0: the end number counts the inch spaces: 2.", tell="“Check the start is at 0.”", ell="Frame: “The eraser is 2 inches long.”", tier2="Use 2 paper clips.", watch="Writing 3. Response: “Read the end.”"),
    _gd(intro="In this problem we measure a ribbon.", steps=["The end is at 0.", "Read the other end: 6.", "Write 6."], tools=[RU(6)],
        point="★ Measure from 0: the ribbon covers all 6 inch spaces.", tell="“Read the number at the end.”", ell="Frame: “The ribbon is 6 inches long.”", tier2="Put a finger on each inch.", watch="Writing 5. Response: “Look at the very end.”"),
    _gd(intro="In this problem we choose a unit for a pencil.", steps=["A pencil is small.", "Small things: inches.", "Circle inches."], tools=[{"k": "ruler"}],
        point="★ Choose the unit: a pencil is shorter than 1 foot ruler, so inches.", tell="“Small thing: inches.”", ell="Gesture: small.", tier2="Hold a pencil by a ruler.", watch="Circling feet. Response: “Is a pencil as long as a ruler?”"),
    _gd(intro="In this problem the spoon starts at 2.", steps=["Start: 2. End: 5.", "Count the spaces: 3.", "Or: 5 − 2 = 3."], tools=[RU(3, start=2), NL(2, 5)],
        point="★★ Measure when not at 0: count the spaces covered, from 2 to 5 is 3 (5 − 2).", tell="“Count the spaces.”", ell="Frame: “It starts at 2.”", tier2="Jump a finger across each space.", watch="Writing 5. Response: “Subtract the start: 5 − 2.”"),
    _gd(intro="In this problem we estimate a teacher's desk.", steps=["A desk is big.", "4 rulers long, not 4 paper clips.", "Circle 4 feet."], tools=[{"k": "ruler", "length": 12}],
        point="★★ Estimate in feet: a desk is about 4 rulers long; 4 inches is only 4 paper clips.", tell="“Think: paper clips or rulers?”", ell="Read the choices aloud.", tier2="Lay 4 rulers along a desk.", watch="Circling 4 inches. Response: “4 inches is shorter than your hand.”"),
    _gd(intro="In this problem we estimate a pencil.", steps=["A pencil is small.", "About 6 paper clips.", "Circle 6 inches."], tools=[RU(6)],
        point="★★ Estimate in inches: a pencil is shorter than 1 ruler, so 6 inches, not 6 feet.", tell="“6 feet is taller than a person.”", ell="Read the choices aloud.", tier2="Hold a pencil by a ruler.", watch="Circling 6 feet. Response: “Is a pencil taller than you?”"),
    _gd(intro="In this problem Fatima says the pencil is 6 inches.", steps=["The pencil starts at 1.", "It ends at 6.", "6 − 1 = 5 inches.", "Circle False."], tools=[RU(5, start=1), NL(1, 6)],
        point="★★★ Spot Fatima's mistake: the pencil starts at 1, so the length is the spaces from 1 to 6: 5 inches.", tell="“Where does the pencil start?”", ell="Frame: “Fatima is wrong. It is 5 inches.”", tier2="Count the spaces with a finger.",
        watch="Circling True. Response: “Fatima read the end only. Check the start.”", reveals="Measures when not at 0. Skip if overloaded."),
    _gd(intro="In this problem we find how many inches are in 2 feet.", steps=["1 foot is 12 inches.", "2 feet: 12 + 12.", "Write 24."], tools=[{"k": "numberline", "from": 0, "to": 24, "step": 12, "labels": "all", "jumps": [[0, 12, "1 ft"], [12, 24, "1 ft"]]}],
        point="★★★ Feet to inches: each foot is 12 inches, so 2 feet is 12 + 12 = 24 inches.", tell="“Add 12 for each foot.”", ell="Frame: “2 feet is 24 inches.”", tier2="Lay 2 rulers end to end.", watch="Writing 14. Response: “Each foot is 12 inches.”",
        reveals="Links feet and inches. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(intro="In this problem we measure a crayon.", steps=["The end is at 0.", "Read the tip: 4."], tools=[RU(4)],
        point="Measure from 0: the end number counts the inch spaces: 4.", reveals="4 inches.", ell="Read the prompt aloud.", tier2="Allow paper clips.", watch="Writing 5. Note it for tomorrow."),
    _gd(intro="In this problem we estimate a guitar.", steps=["Show 3 cm, 3 inches, 3 feet with hands.", "Which is about as long as a guitar?", "Circle 3 feet."], tools=[{"k": "ruler", "length": 12}],
        point="Estimate the unit and the number: a guitar is about as long as 3 foot rulers.", reveals="3 feet: chooses the unit by size.", ell="Read the prompt and the 4 choices aloud.", tier2="Read the choices aloud. Show a 1-foot ruler.", watch="Circling 3 meters (too long) or 3 inches. Note it for tomorrow."),
]): p["guide"] = g

# ---------- CCSS test gap (G2 MD test Q4): best estimate, 4 choices with the same number (branch tgaps) ----------
from defs._tgaps import exit_swap
_wd = L["wedo"][2]
_wd.update(prompt="About how long is a classroom door? Circle 1.", work=choices(["a) 7 cm", "b) 7 inches", "c) 7 feet", "d) 7 meters"]),
           a="c) 7 feet", notes="Same number, 4 units. Picture each unit 7 times: 7 cm is a finger, 7 inches is a book, 7 feet is a door, 7 meters is a classroom.")
_wd["guide"] = _gd(intro="In this problem we estimate a door. The 4 choices all say 7. Only the unit changes.",
    point="The number is the same, so the unit decides the size. Picture 7 of each unit end to end: only 7 feet (7 rulers) is about as tall as a door.",
    steps=["Read the 4 choices. They all say 7.", "Picture 7 cm: a finger. Too small.", "Picture 7 inches: a book. Too small.",
           "Picture 7 feet: 7 rulers. About a door.", "Picture 7 meters: taller than the classroom. Too big.", "Circle c) 7 feet."],
    tools=[{"k": "ruler", "length": 12}, {"k": "unitmeasure"}],
    say="“Same number. Which unit makes it about the size of a door?”", student="“A door is about 7 feet tall.”",
    ell="Show a 1 cm cube, a 1 inch tile, a 1 foot ruler and a 1 meter stick. Say each unit as you show it.",
    tier2="Hold up a ruler 7 times against the door, or stand 1 student with a meter stick beside it.",
    watch="Circling d) 7 meters because a door is “big”. Response: “1 meter is a meter stick. Would 7 sticks fit under our ceiling?”")
exit_swap(L, dict(wide=True, prompt="About how long is a guitar? Circle 1.", work=choices(["a) 3 cm", "b) 3 inches", "c) 3 feet", "d) 3 meters"]),
    a="c) 3 feet",
    guide=_gd(intro="In this problem we choose the best estimate for a guitar from 4 choices.",
        steps=["Read the 4 choices. They all say 3.", "Picture 3 of each unit.", "3 rulers is about a guitar. Circle c) 3 feet."],
        tools=[{"k": "ruler", "length": 12}],
        point="Same number, different units: picture each unit to choose.",
        reveals="c) 3 feet. Students who circle b) or d) cannot yet picture the units: compare a ruler and a meter stick tomorrow.",
        ell="Read the choices aloud.", tier2="Read the choices aloud; show a ruler.",
        watch="Circling 3 inches. Note it for tomorrow.")))
# This sheet's exit ticket holds 1 problem: the test-format problem goes first (the other exit problem prints on Extra Practice).
L["exit"][0], L["exit"][1] = L["exit"][1], L["exit"][0]


# ---- 27 Nov (player QA gaps): Visual / concrete support card on every problem; wording and tools for each warm-up box
from defs._g2gap import S, close_gaps, CLK, EQG, ARR, CNT, NLJ, BUN, CONV  # noqa: E402


def _r(start, end, obj="pencil"):
    return {"k": "ruler", "unit": "in", "length": 6, "start": start, "end": end, "object": obj}


FT = {"k": "ruler", "unit": "in", "length": 12, "start": 0, "end": 12, "object": "stick"}


def _m(end, obj):
    return S([f"Lay a real {obj} on an inch ruler. Line its end up with 0.", f"Read the number at the other end: {end}."],
             [f"Draw the {obj} on a line from 0. Count the inch spaces: 1, 2 ... {end}."], "“Start at 0. Count the spaces.”", [_r(0, end, obj)])


def _off(a, b, obj):
    return S([f"Lay the {obj} on the ruler from {a} to {b}.", f"Count the spaces with a finger: {b - a}. Then slide it to 0 to check."],
             [f"Draw a line. Jump from {a} to {b}. Count the jumps."], "“Count the spaces, not the last number.”", [_r(a, b, obj), NLJ(0, 6, 1, [[a, b, f"{b - a} in"]])])


def _est(ans, obj, say):
    return S([f"Hold up a 1 inch cube, a 1 foot ruler and a meter stick.", f"Picture them along a {obj}. Which fits {ans.split()[0]} times?"],
             [f"Draw the {obj}. Mark ruler lengths along it."], say, [FT, CONV("ft-in", [1, 2, 3])])


close_gaps(L, {
    "prereq": [
        S(["Lay the pencil and the crayon side by side. Line up one end."], ["Draw both. Line up the left ends."], "“Line up the ends. Which goes further?”", [_r(0, 5, "pencil"), _r(0, 3, "crayon")]),
        S(["Put a finger on the 0 mark of a ruler."], ["Draw a ruler. Ring the 0."], "“We start at 0.”", [_r(0, 1, "stick")]),
        S(["Show a 1 cm cube and a meter stick side by side."], ["Draw a tiny box for 1 cm and a long bar for 1 m."], "“1 m is 100 cm. It is longer.”", [CONV("m-cm", [1])]),
    ],
    "ido": [
        _m(5, "pencil"),
        _est("feet", "door", "“Big things: feet. Small things: inches.”"),
        S(["Lay 12 inch cubes along a ruler. Count: 12."], ["Draw the ruler. Number the inches 1 to 12."], "“1 foot is 12 inches.”", [FT, CONV("ft-in", [1])]),
    ],
    "wedo": [
        _m(3, "crayon"), _m(2, "stick"),
        _est("7 feet", "door", "“A door is about 7 rulers tall.”"),
        _off(1, 5, "ribbon"),
    ],
    "youdo": [
        _m(2, "stick"), _m(6, "ribbon"),
        _est("inches", "pencil", "“Small things: inches.”"),
        _off(2, 5, "stick"),
        _est("4 feet", "teacher's desk", "“About 4 rulers long: 4 feet.”"),
        _est("6 inches", "pencil", "“Half a ruler: 6 inches.”"),
        _est("3 feet", "guitar", "“About 3 rulers long: 3 feet.”"),
        _off(1, 6, "pencil"),
        S(["Lay 2 rulers end to end. Count the inches: 12, 24."], ["Draw 2 bars of 12 inches. Add."], "“Each foot is 12 inches.”", [NLJ(0, 24, 12, [[0, 12, "1 ft"], [12, 24, "1 ft"]]), CONV("ft-in", [1, 2])]),
    ],
    "exit": [
        _est("3 feet", "guitar", "“About 3 rulers long: 3 feet.”"),
        _m(4, "crayon"),
    ],
}, [
    dict(intro="In this box we read the clock.", steps=["The long hand is on 12: o'clock.", "The short hand is on 3.", "Circle 3 o'clock."], point="Long hand on 12: o'clock.",
         ell="Frame: “It is ___ o'clock.”", tier2="Move the hands on a clock.", watch="Circling half past 3. Response: “Where is the long hand?”", tools=[CLK("3:00")],
         support=S(["Set a clock to 3 o'clock, then to half past 3. Compare."], ["Draw both clocks. Ring the long hand."], "“Long hand on 12: o'clock.”", [CLK("3:00")])),
    dict(intro="In this box we find the even number.", steps=["Make each number in pairs.", "7: 1 is left over. 12: no odd one out.", "Circle 12."], point="Even numbers make pairs with none left.",
         ell="Frame: “12 is even.”", tier2="Pair up cubes.", watch="Circling 7. Response: “Pair them. Is one left over?”", tools=[CNT(12, 2), CNT(7, 2)],
         support=S(["Make 7 and 12 with cubes in pairs."], ["Draw dots in pairs. Ring any odd one out."], "“Even: all in pairs.”", [CNT(12, 2)])),
    dict(intro="In this box we find 3 groups of 4.", steps=["3 groups. 4 in each.", "Count in 4s: 4, 8, 12."], point="3 groups of 4 is 3 × 4 = 12.",
         ell="Frame: “3 groups of 4 is ___.”", tier2="Make 3 groups of 4 cubes.", watch="Writing 7 (adds). Response: “Count every cube.”", tools=[EQG(3, 4)],
         support=S(["Put 4 cubes on each of 3 plates. Count in 4s."], ["Draw 3 circles of 4 dots."], "“3 fours is 12.”", [EQG(3, 4), ARR(3, 4)])),
    dict(intro="In this box we find what makes 100 with 70.", steps=["7 tens and how many tens make 10 tens?", "3 tens: 30."], point="7 + 3 = 10, so 70 + 30 = 100.",
         ell="Frame: “70 and ___ make 100.”", tier2="Use 10 rods.", watch="Writing 3. Response: “3 tens. Write 30.”", tools=[NLJ(0, 100, 10, [[70, 100, "+30"]])],
         support=S(["Put out 7 rods. Add rods to make 10: 3 more."], ["Draw a line in 10s. Jump from 70 to 100."], "“7 and 3 make 10.”", [BUN(70)])),
])

# ---------- best tools (best-tools wave G2; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# The inch ruler first, then the unit table (12 inches = 1 foot), then the number line.
from lessons import set_best, set_support_tools  # noqa: E402
set_best(L, {
    "warm": [
        [{"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}],
        [{"k": "counters", "n": 12, "rows": 2}, {"k": "tenframe", "count": 12, "frames": 2}, {"k": "cube", "towers": [6, 6]}],
        [{"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}, {"k": "numberline", "from": 0, "to": 12, "step": 4, "labels": "all", "jumps": [[0, 4, "+4"], [4, 8, "+4"], [8, 12, "+4"]]}],
        [{"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}, {"k": "bundles", "tens": 7, "ones": 0}, {"k": "base10", "a": 70, "b": 30, "op": "+"}],
    ],
    "prereq": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "jumps": [[0, 5, "5 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 1}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "labels": "all", "jumps": [[0, 1, "1 in"]]}],
        [{"k": "ruler"}, {"k": "convert", "pair": "m-cm", "rows": [1]}],
    ],
    "ido": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "jumps": [[0, 5, "5 in"]]}],
        [{"k": "ruler"}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
    ],
    "wedo": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": "all", "jumps": [[0, 3, "3 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "labels": "all", "jumps": [[0, 2, "2 in"]]}],
        [{"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 1, "end": 5}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[1, 5, "4 in"]]}],
    ],
    "youdo": [
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "labels": "all", "jumps": [[0, 2, "2 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 6}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}],
        [{"k": "ruler"}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 2, "end": 5}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[2, 5, "3 in"]]}],
        [{"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 6}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}],
        [{"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 1, "end": 6}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[1, 6, "5 in"]]}],
        [{"k": "convert", "pair": "ft-in", "rows": [1, 2]}, {"k": "numberline", "from": 0, "to": 24, "step": 12, "labels": "all", "jumps": [[0, 12, "1 ft"], [12, 24, "1 ft"]]}],
    ],
    "exit": [
        [{"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "jumps": [[0, 12, "12 in"]]}],
        [{"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "jumps": [[0, 4, "4 in"]]}],
    ],
})
# the Visual / concrete support card's own tools: (concrete_tool, visual_tool) per problem
set_support_tools(L, {
    "warm": [
        ({"k": "clock", "time": "3:00"}, {"k": "numberline", "from": 0, "to": 12, "step": 1, "labels": "all", "marks": [3]}),
        ({"k": "cube", "towers": [6, 6]}, {"k": "counters", "n": 12, "rows": 2}),
        ({"k": "equalgroups", "groups": 3, "each": 4, "total": 12}, {"k": "array", "rows": 3, "cols": 4, "showTotal": True}),
        ([{"k": "base10", "a": 70, "b": 30, "op": "+"}, {"k": "bundles", "tens": 7, "ones": 0}], {"k": "numberline", "from": 0, "to": 100, "step": 10, "labels": "all", "jumps": [[70, 100, "+30"]]}),
    ],
    "prereq": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 5, "object": "pencil"}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "jumps": [[0, 5, "5 in"]]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 1}, {"k": "numberline", "from": 0, "to": 1, "step": 1, "labels": "all", "jumps": [[0, 1, "1 in"]]}),
        ({"k": "ruler"}, {"k": "convert", "pair": "m-cm", "rows": [1]}),
    ],
    "ido": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 5}, {"k": "numberline", "from": 0, "to": 5, "step": 1, "labels": "all", "jumps": [[0, 5, "5 in"]]}),
        ({"k": "ruler"}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1]}),
    ],
    "wedo": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 3}, {"k": "numberline", "from": 0, "to": 3, "step": 1, "labels": "all", "jumps": [[0, 3, "3 in"]]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "labels": "all", "jumps": [[0, 2, "2 in"]]}),
        ({"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 1, "end": 5}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[1, 5, "4 in"]]}),
    ],
    "youdo": [
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 2}, {"k": "numberline", "from": 0, "to": 2, "step": 1, "labels": "all", "jumps": [[0, 2, "2 in"]]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 6}, {"k": "numberline", "from": 0, "to": 6, "step": 1, "labels": "all", "jumps": [[0, 6, "6 in"]]}),
        ({"k": "ruler"}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 2, "end": 5}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[2, 5, "3 in"]]}),
        ({"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 6}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 1, "end": 6}, {"k": "numberline", "from": 0, "to": 6, "jumps": [[1, 6, "5 in"]]}),
        ({"k": "numberline", "from": 0, "to": 24, "step": 12, "labels": "all", "jumps": [[0, 12, "1 ft"], [12, 24, "1 ft"]]}, {"k": "convert", "pair": "ft-in", "rows": [1, 2]}),
    ],
    "exit": [
        ({"k": "ruler", "length": 12}, {"k": "convert", "pair": "ft-in", "rows": [1, 2, 3]}),
        ({"k": "ruler", "unit": "in", "length": 6, "start": 0, "end": 4}, {"k": "numberline", "from": 0, "to": 4, "step": 1, "labels": "all", "jumps": [[0, 4, "4 in"]]}),
    ],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='word', prompt="Show the card: 3 o'clock or half past 3?", choices=["3 o'clock", 'half past 3'], answer="3 o'clock", correct_when="Shows 3 o'clock: 3 o'clock", tool={'k': 'clock', 'time': '3:00'}),
        dict(mode='hold_up', card='number', prompt='Show the answer with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'counters', 'n': 12, 'rows': 2}),
        dict(mode='hold_up', card='number', prompt='Show how many in all with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 (the number cards): 12', tool={'k': 'equalgroups', 'groups': 3, 'each': 4, 'total': 12}),
        dict(mode='hold_up', card='number', prompt='Show the missing number with your number cards.', choices=[20, 30, 40], answer=30, correct_when='Shows 30 (the number cards): 30', tool={'k': 'numberline', 'from': 0, 'to': 100, 'step': 10, 'labels': 'all', 'jumps': [[70, 100, '+30']]}),
    ],
    "prereq": [
        dict(mode='point', prompt='Point to the longer one: the pencil or the crayon.', correct_when='Points to the pencil', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 5}),
        dict(mode='hold_up', card='number', prompt='Show the answer on your fingers or a card.', choices=[0, 1, 2], answer=0, correct_when='Shows 0 (the number cards): 0', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 1}),
        dict(mode='hold_up', card='word', prompt='Show the card: 1 cm or 1 m?', choices=['1 cm', '1 m'], answer='1 m', correct_when='Shows 1 m: 1 m', tool={'k': 'ruler'}),
    ],
    "ido": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[4, 5, 6], answer=5, correct_when='Shows 5 inches (fingers or the 5 card): 5 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 5}),
        dict(mode='point', prompt='Point to the better unit for a classroom door.', correct_when='Points to feet', tool={'k': 'ruler'}),
        dict(mode='hold_up', card='number', prompt='Show how many inches with your number cards.', choices=[11, 12, 13], answer=12, correct_when='Shows 12 inches (the number cards): 12 inches', tool={'k': 'ruler', 'length': 12}),
    ],
    "wedo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 3}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 inches (fingers or the 2 card): 2 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 2}),
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['7 feet', '7 meters'], answer='7 feet', correct_when='Points to or taps 7 feet: c) 7 feet', tool={'k': 'ruler', 'length': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches (from 1 to 5)', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 1, 'end': 5}),
    ],
    "youdo": [
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[1, 2, 3], answer=2, correct_when='Shows 2 inches (fingers or the 2 card): 2 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 2}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 inches (fingers or the 6 card): 6 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 6}),
        dict(mode='point', prompt='Point to the better unit for a pencil.', correct_when='Points to inches', tool={'k': 'ruler'}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 inches (fingers or the 3 card): 3 inches (from 2 to 5)', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 2, 'end': 5}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 feet (fingers or the 4 card): 4 feet', tool={'k': 'ruler', 'length': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[5, 6, 7], answer=6, correct_when='Shows 6 inches (fingers or the 6 card): 6 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 6}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[2, 3, 4], answer=3, correct_when='Shows 3 feet (fingers or the 3 card): 3 feet', tool={'k': 'ruler', 'length': 12}),
        dict(mode='hold_up', card='word', prompt='Show true or false.', choices=['true', 'false'], answer='false', correct_when='Shows false: False. It goes from 1 to 6, so it is 5 inches.', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 1, 'end': 6}),
        dict(mode='hold_up', card='number', prompt='Show how many inches with your number cards.', choices=[23, 24, 25], answer=24, correct_when='Shows 24 inches (the number cards): 24 inches', tool={'k': 'convert', 'pair': 'ft-in', 'rows': [1, 2]}),
    ],
    "exit": [
        dict(mode='tap', card='word', prompt='Point to the right answer.', choices=['3 feet', '3 meters'], answer='3 feet', correct_when='Points to or taps 3 feet: c) 3 feet', tool={'k': 'ruler', 'length': 12}),
        dict(mode='hold_up', card='fingers', prompt='Show the answer on your fingers or a card.', choices=[3, 4, 5], answer=4, correct_when='Shows 4 inches (fingers or the 4 card): 4 inches', tool={'k': 'ruler', 'unit': 'in', 'length': 6, 'start': 0, 'end': 4}),
    ],
})
