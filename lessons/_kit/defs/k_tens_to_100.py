"""Kindergarten · Tens to 100.
Sources: WRM Y1 Summer Block 4 (Place value within 100) Step 2 teaching slides, worksheet, TA pre-teach, answers,
true or false, and its Guide D teaching guide (Curriculum Hub). Pictures are redrawn: bundles of 10 straws,
full ten frames, base 10 tens, trays and bags of 10, and a Base 10 | Number | How many tens? table."""
import svg
from defs.k_number_bonds_to_10 import wshapes, wlines, wtowers
from lessons import SBOX, choices, yes_no, _gd
from defs._k_w09 import tfn, trk, trays, rods, bundles, tens_tab, rod_ones, fr, frs, TF, RED
from defs._g1_w10 import packs10
from defs._yb26 import nowrite

STEM = "There are {B} tens. This is equal to {B}."


def dartboard(hits=9, r=80):
    """a dartboard: middle scores 10, outside scores 1; `hits` darts in the middle."""
    import math
    c = r + 6
    body = (f'<circle cx="{c}" cy="{c}" r="{r}" fill="#f6d55c" stroke="#222" stroke-width="2.5"/>'
            f'<circle cx="{c}" cy="{c}" r="{r*0.55}" fill="#e85d5d" stroke="#222" stroke-width="2.5"/>'
            f'<text x="{c}" y="{c-r*0.66}" font-family="Andika, sans-serif" font-size="20" font-weight="700" text-anchor="middle">1</text>'
            f'<text x="{c}" y="{c+7}" font-family="Andika, sans-serif" font-size="20" font-weight="700" fill="white" text-anchor="middle">10</text>')
    for i in range(hits):
        a = i * 2 * math.pi / hits
        x, y = c + r * 0.36 * math.cos(a), c + r * 0.36 * math.sin(a)
        body += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#1f5fbf" stroke="white" stroke-width="2"/>'
    return svg._svg(2 * c, 2 * c, body)


def rod_over_ones(s=26):
    """1 ten rod on top, 10 loose cubes underneath (a small gap between cubes), for '1 ten = 10 ones' true or false."""
    g = 4
    w = 10 * s + 9 * g
    body = f'<rect x="4" y="4" width="{w}" height="{s}" fill="#f2c300" stroke="#222" stroke-width="1.6"/>'
    body += "".join(f'<line x1="{4+i*(s+g)-g/2}" y1="4" x2="{4+i*(s+g)-g/2}" y2="{4+s}" stroke="#8a6d00" stroke-width="0.8"/>' for i in range(1, 10))
    body += "".join(f'<rect x="{4+i*(s+g)}" y="{4+s+18}" width="{s}" height="{s}" fill="#d62828" stroke="#222" stroke-width="1.4"/>' for i in range(10))
    return svg._svg(w + 8, 2 * s + 26, body)


L = dict(
    id="K_Tens_to_100", warm_h=30, check_h=46,
    tools=["tenframe", "rod", "cube", "hundred"],
    grade="Kindergarten",
    title="Tens to 100",
    ican="I can count in tens to 100 and say how many tens.",
    ccss="K.CC.A.1, 1.NBT.B.2",
    wrm="WRM Year 1 · Summer Block 4 · Step 2",
    warm_domains=["Number", "Shape", "Compare", "Count in 10s"],
    warm=[],   # replaced by the 4-box spaced warm-up L["warm4"] (yb26)
    prereq=[
        dict(q=f'10, 20, 30, 40. What comes next? Circle it.{choices([41, 50])}', a="50", slide="10, 20, 30, 40, ___"),
        dict(q=f'How many?<div class="vis">{tfn(10, cell=24)}</div><p class="big">{SBOX}</p>', a="10", slide="A full ten frame. How many?"),
        dict(q=f'How many ones make 1 ten?{choices([1, 10])}', a="10", slide="1 ten is equal to ___ ones"),
    ],
    intro=dict(
        vocab=[("ten", "a group of 10 ones"), ("equal to", "the same amount"), ("multiple of 10", "only whole tens")],
        svg=bundles(4, s=1.3),
        rule="Count the bundles in tens: 10, 20, 30, 40. 4 tens is equal to 40.",
        stem="There are ___ tens. This is equal to ___.",
    ),
    ido=[
        dict(wide=True, prompt="Count the straws. Use the bundles.", svg=bundles(4, s=1.1), work=frs("{B} groups of 10", "{B} straws"),
             a="4 groups of 10. 40 straws.",
             notes="ASK: 'Are loose straws easy to count?' (no). Bundle them in tens. Touch each bundle: '10, 20, 30, 40. There are 40 straws.'"),
        dict(wide=True, prompt="Is 73 a multiple of 10?", svg=bundles(7, loose=3, s=0.85, per=7), work=choices(["Yes", "No"]) + fr("{B} tens {B} ones"),
             a="No. 7 tens and 3 ones: 73.",
             notes="THINK ALOUD: '10, 20, ... 70. Then 3 loose straws: 71, 72, 73.' SAY: 'A multiple of 10 is only whole tens. 73 has 3 extra ones, so no.'"),
    ],
    wedo=[
        dict(prompt="Complete the table.", svg=tens_tab([(6, False, True), (8, False, True), (9, True, False)], s=6, cw=(130, 90, 170)),
             a="60 · 80 · 9 tens",
             notes="Partners: A touches each rod and counts in tens, B fills the box. ASK: 'How many tens in 90?' (9)."),
        dict(prompt="How many?", svg=nowrite(tfn(55, cell=22, per=2)), work=fr("{B} tens and 5") + fr("is {B}."), a="5 tens and 5 more is 55.",
             notes="ASK: 'How many full frames? 5. That is 50.' Count on the extra: 51, 52, 53, 54, 55."),
        dict(prompt="Count in tens to 100.", svg=rods(10, s=16, gap=5), work=fr("10 tens = {B}"), a="10 tens = 100",
             notes="Choral: touch each rod, '10, 20, 30 ... 90, 100.' SAY: '10 tens is equal to 100.'"),
    ],
    youdo=[
        dict(stars=1, prompt="How many apples?", svg=trays(3, "apple", s=26, per=3), work=fr("There are {B} apples."), a="30 apples"),
        dict(stars=1, prompt="How many tens? What number?", svg=rods(5, s=18, gap=6), work=fr(STEM), a="5 tens. 50."),
        dict(stars=1, prompt="How many tens? What number?", svg=nowrite(tfn(40, cell=24, per=2)), work=fr(STEM), a="4 tens. 40."),
        dict(stars=2, prompt="Fill in the missing numbers.", work=frs("6 tens = {B}", "{B} tens = 80"), a="60 · 8"),
        dict(stars=2, prompt="Each bag has 10 sweets. How many sweets?", svg=packs10(8, s=40), work=fr("There are {B} sweets."), a="80 sweets"),
        dict(stars=2, prompt="Circle the multiples of 10.", work=choices([40, 73, 90, 55, 100, 19]), a="40, 90, 100"),
        dict(stars=3, prompt="Tiny says there are 9 straws. Is Tiny right?", svg=bundles(8, loose=1, s=0.9, per=8), work=yes_no() + fr("There are {B} straws."),
             a="No. 8 tens and 1 one: 81 straws."),
        dict(stars=3, prompt="Ron throws 9 darts. They all land in the middle. Each scores 10. What is Ron's score?", svg=dartboard(9, r=74),
             work=fr("Ron scores {B}."), a="90"),
    ],
    exit=[
        dict(wide=True, prompt="7 full ten frames. How many tens? What number?", svg=nowrite(tfn(70, cell=26, per=4)), work=fr(STEM), a="7 tens. 70."),
        dict(wide=True, prompt="1 ten is equal to 10 ones. True or false?", svg=rod_over_ones(), work=TF, a="True"),
    ],
)

# ---------- Guide D (Y1 Sum B4 Step 2), keyed to problem types ----------
L["guide_src"] = "Guide D · WRM Y1 · Summer · Block 4 · Step 2 · Tens to 100"
L["guide_url"] = "https://drive.google.com/file/d/1VHjdcRfjDJqZXdzDJHscDnx3QGIVhmSD/view"
L["guide"] = {
    "Title": """<h4>Lesson in one sentence</h4><p>Ten ones make one ten, so we count bundles and full frames in tens to 100: “There are ___ tens. This is equal to ___.”</p>
<div class="dnm"><b>Do not miss:</b> 1 ten = 10 ones. Count bundles “10, 20, 30”, not “1, 2, 3”. 6 tens and 3 more is 63, not 9.</div>
<h4>Key model</h4><p>Bundles of 10 straws, full ten frames and base 10 tens.</p>
<h4>Avoid</h4><p>Tens and ones columns: that is the next step.</p>""",
    "Warm-up": """<h4>Warm-up</h4><p>Students do one side: ★ Try this or ★★ Challenge. 4 minutes. Read every question aloud. Rotate: 1 more and 1 less, compare, shape, length.</p>""",
    "Check": """<h4>Prerequisite check</h4><ul><li>Count in 10s to 50.</li><li>A full ten frame is 10.</li><li>1 ten is equal to 10 ones.</li></ul>
<div class="dnm"><b>Gate:</b> if students do not see 1 ten = 10 ones, stay here. Run the TA pre-teach: 1 ten rod next to 10 cubes, then build to 5 tens = 50.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = a group of 10 ones</li><li><b>equal to</b> = the same amount</li><li><b>multiple of 10</b> = only whole tens, no ones left</li></ul>
<h4>Teacher words</h4><ul><li>“Which is easier to count: loose or in tens?”</li><li>“How many ones make one ten?”</li><li>“Is this a multiple of 10? How do you know?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral count 10 to 100.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Try loose straws: hard to count.</li><li>Bundle in tens and count “10, 20, 30”.</li><li>Show 1 ten = 10 ones.</li><li>Is it a multiple of 10? (73 is not.)</li></ol>
<h4>Watch for</h4><ul><li><b>Counts bundles 1, 2, 3:</b> “Each bundle is 10. 10, 20, 30.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each ten, B says the ten and the sentence. Swap.</p>
<h4>Watch for</h4><ul><li><b>5 tens and 5 is 10:</b> “Each full frame is 10. 50 and 5 more is 55.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: ___ tens = ___ for 5 to 10 tens. Leave Tiny and the darts until counting in tens is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 full frames: 7 tens = 70. Shows: counts in tens.</li><li>1 ten = 10 ones: True. Shows: sees 10 ones as 1 ten.</li></ul>
<h4>Show call</h4><p>Show 5 bundles and 1 loose straw. “Is this 5 groups of ten and 1 extra one? How many altogether?” (True: 50 and 1 more is 51.)</p>""",
    "Sheet": """<h4>Student sheet</h4><p>Page 1: the 4 warm-up boxes and the check. Then Learn, I Do and We Do with the teacher, You Do from ★, and the exit ticket alone.</p>
<h4>Sentence stems</h4><p>“There are ___ tens. This is equal to ___.” “1 ten is equal to 10 ones.”</p><h4>Support</h4><p>Base 10, ten frames and bundles of straws on the tables.</p>""",
}
L["warm_guide"] = _gd(point="Warm-up is review, not new learning. Students choose one side.", tier2="Read every question aloud. Let students point to the answer before writing. Help: step one place on the number track for 1 more or 1 less; find both numbers on the number track to compare; trace each shape with a finger; line up real pencils or cube towers to compare.")
for p, g in zip(L["prereq"], [
    _gd(point="Count in 10s to 50.", say="“10, 20, 30, 40 ...”", ell="Choral chant; stretch “fif-TY”.", tier2="Put a ten frame on each box.",
        watch="Writing 41. Response: “1 more ten, not 1 more.”"),
    _gd(point="A full ten frame is 10.", say="“Is it full? How many?”", ell="Frame: “It is full. It is 10.”", tier2="Touch each counter once.",
        watch="Counting a counter twice. Response: “Touch and slide.”"),
    _gd(point="1 ten is equal to 10 ones.", say="“How many ones make one ten?”", ell="Teach “equal to”: hands level, “the same”.", tier2="Lay 10 real cubes next to a ten rod.",
        watch="Saying 1. Response: “Count the cubes. Same length as the rod.”", stuck="Gate: if 1 ten = 10 ones is not seen, run the TA pre-teach first."),
]): p["guide"] = g
L["learn_guide"] = _gd(point="A bundle or full frame is 1 ten; count tens in 10s.", ell="Pre-teach 3 words: ten, equal to, multiple of 10. Hold up a bundle: “1 ten.”",
                       student="“There are ___ tens. This is equal to ___.” Rehearse: choral, partner, on your own.",
                       tier2="Model before procedure: bundle 10 real straws with a band, then count bundles.")
for p, g in zip(L["ido"], [
    _gd(point="Bundles are easier to count.", say="“Are loose straws easy to count?”", student="“There are 4 groups of 10. There are 40 straws.”",
        ell="Teach “bundle”: hands squeeze together.", tier2="Students bundle real straws with bands.", watch="Saying 4 straws. Response: “4 bundles. Each is 10.”"),
    _gd(point="A multiple of 10 has no extra ones.", say="“73 has 3 extra ones.”", student="“73 is not a multiple of 10.”", ell="Teach “extra”: point to the loose straws.",
        tier2="Cover the loose straws: “70 is a multiple. Now uncover.”", watch="Saying yes. Response: “Are there any loose straws?”"),
]): p["guide"] = g
for p, g in zip(L["wedo"], [
    _gd(point="Tens and the number match: 9 tens = 90.", say="“How many tens in 90?”", student="“There are 9 tens. This is equal to 90.”",
        ell="Read the headings aloud: “base 10, number, how many tens.”", tier2="Students build each row with real rods.",
        watch="Writing 6 for the number in the first row. Response: “Count the rods in tens: 10, 20 ... 60.”"),
    _gd(point="Tens and some more.", say="“5 full frames is 50. Count on the rest.”", student="“5 tens and 5 more is 55.”", ell="Teach “more”: add a finger.",
        tier2="Cover the last frame first.", watch="Writing 10 (5 + 5). Response: “Full frames are tens: 50.”"),
    _gd(point="10 tens = 100.", say="“10, 20, 30 ... 100.”", student="“10 tens is equal to 100.”", ell="Choral count; stretch “one hun-dred”.",
        tier2="Count real rods with a partner.", watch="Saying 10. Response: “10 rods. Each is 10.”"),
]): p["guide"] = g
for p, g in zip(L["youdo"], [
    _gd(point="Groups of 10 apples.", ell="Frame: “There are 30 apples.”", tier2="Touch each tray.", steps="1. Each tray is 10. 2. Count trays in tens: 10, 20, 30.",
        tell="“Count the trays, not every apple.”", watch="Writing 3. Response: “3 trays. How many apples?”"),
    _gd(point="Tens rods.", ell="Point to a rod: “1 ten.”", tier2="Lay real rods on the picture.", steps="1. Count the rods: 5. 2. Count in tens: 10 ... 50. 3. Write 5 and 50.",
        tell="“First box: tens. Second box: the number.”", watch="Writing 5 in both. Response: “5 tens is equal to?”"),
    _gd(point="Full ten frames.", ell="Frame: “There are 4 tens. This is equal to 40.”", tier2="Put a counter on each frame as you count.",
        steps="1. Count the frames: 4. 2. Count in tens to 40. 3. Write 4 and 40.", tell="“Each full frame is 1 ten.”", watch="Writing 14. Response: “For-TY: 4 tens.”"),
    _gd(point="★★ Tens and numbers, both ways.", ell="Read each line aloud: “6 tens is equal to ___.”", tier2="Give rods to build each one.",
        steps="1. 6 tens: count in tens to 60. 2. 80: count the tens to 80: 8.", tell="“Look: is the box the tens or the number?”",
        watch="Writing 6 for 6 tens. Response: “6 tens: 10, 20 ... 60.”"),
    _gd(point="★★ Bags of 10.", ell="Teach “bag” and “each”.", tier2="Touch each bag and count in tens.", steps="1. Each bag is 10. 2. Count bags: 10, 20 ... 80.",
        tell="“Each bag is 10. Count in tens.”", watch="Writing 8. Response: “8 bags. How many sweets?”"),
    _gd(point="★★ Multiples of 10 end in 0.", ell="Teach “multiple of 10”: only whole tens.", tier2="Build each with rods: are there loose cubes?",
        steps="1. Read a number. 2. Only tens, no ones? 3. Circle it.", tell="“Look at the last digit.”", watch="Circling 73 or 55. Response: “Are there extra ones?”"),
    _gd(point="★★★ Tens and ones: 81, not 9.", ell="Frame: “Tiny is wrong. There are 81.”", tier2="Count bundles in tens, then loose in ones.",
        steps="1. Count bundles: 10 ... 80. 2. Count on the loose straw: 81. 3. Circle No.", tell="“Bundles are tens. Loose straws are ones.”",
        watch="Agreeing 9. Response: “Is a bundle 1 straw?”", reveals="Unitizes tens with extra ones. Skip if overloaded."),
    _gd(point="★★★ 9 tens = 90.", ell="Teach “score”.", tier2="Give 9 rods to count.", steps="1. Each dart is 10. 2. Count 9 darts in tens. 3. 90.",
        tell="“Count in tens for each dart.”", watch="Writing 9 or 19. Response: “Each dart is 10.”", reveals="Counts groups of 10. Skip if overloaded."),
]): p["guide"] = g
for p, g in zip(L["exit"], [
    _gd(point="Count frames in tens.", reveals="7 tens = 70. Students who write 7 need tomorrow's pre-teach.", ell="Read aloud. Point to tens and number boxes.",
        tier2="Read aloud; allow base 10.", watch="Writing 7 and 7. Note it; do not correct during the exit ticket."),
    _gd(point="1 ten = 10 ones.", reveals="True. Sees 10 ones as one ten.", ell="Teach “true” (thumbs up) and “false” (thumbs down).",
        tier2="Read aloud; let them count the cubes.", watch="Circling False. Note it for tomorrow."),
]): p["guide"] = g

# ---------- New design (yb26): spaced 4-box warm-up, student line, an Introduce line and tools on every problem ----------
from defs._yb26 import finish, W  # noqa: E402

finish(L, "In this lesson we will count in tens to 100. We will say how many tens.",
       [W(f'Count the counters.<div class="vis">{tfn(8, cell=30)}</div><p class="big">{SBOX}</p>', "8", "Count the counters.", "Number", "fluency"),
        W(f'Circle the <b>triangle</b>.<div class="vis">{wshapes("square", "tri", "circle")}</div>', "the triangle (in the middle)", "Circle the triangle.", "Shape", "last term"),
        W(f'Circle the <b>bigger</b> number.{choices([36, 63])}', "63", "Circle the bigger number: 36 or 63.", "Compare", "last month"),
        W(f'Count in 10s.<div class="vis">{trk([10, 20, None, 40], cell=62, h=58, fs=27)}</div>', "30", "Count in 10s: 10, 20, ___, 40", "Count in 10s", "last week")],
       "count, shape, compare, count in 10s",
       "Read every box aloud. Let students point first. Help: touch each counter; trace each shape with a finger; find both numbers on the hundred square; count in 10s on fingers.",
       dict(prereq=["In this problem we count in 10s to 50.", "In this problem we count a full ten frame.", "In this problem we see that 1 ten is equal to 10 ones."],
            ido=["In this problem we count straws in bundles of 10.", "In this problem we check if 73 is a multiple of 10."],
            wedo=["In this problem we match base 10, the number and how many tens.", "In this problem we count tens and then 5 more.",
                  "In this problem we count 10 tens to 100."],
            youdo=["In this problem we count trays of 10 apples.", "In this problem we count tens rods.", "In this problem we count full ten frames.",
                   "In this problem we write tens and numbers.", "In this problem we count bags of 10 sweets.", "In this problem we find the multiples of 10.",
                   "In this problem we check Tiny's count of the straws.", "In this problem we find Ron's score in tens."],
            exit=["In this problem we count 7 full ten frames.", "In this problem we decide true or false: 1 ten is 10 ones."]),
       dict(prereq=[[{"k": "hundred", "end": 100, "multiples": 10, "hide": [50]}], [{"k": "tenframe", "count": 10}], [{"k": "bundles", "tens": 1, "ones": 0}]],
            ido=[[{"k": "bundles", "tens": 4, "ones": 0}], [{"k": "bundles", "tens": 7, "ones": 3}, {"k": "hundred", "end": 100, "multiples": 10, "shade": [73]}]],
            wedo=[[{"k": "bundles", "tens": 6, "ones": 0}], [{"k": "bundles", "tens": 5, "ones": 5}],
                  [{"k": "bundles", "tens": 10, "ones": 0}, {"k": "hundred", "end": 100, "multiples": 10}]],
            youdo=[[{"k": "bundles", "tens": 3, "ones": 0}], [{"k": "bundles", "tens": 5, "ones": 0}], [{"k": "tenframe", "count": 10}],
                   [{"k": "hundred", "end": 100, "multiples": 10}], [{"k": "bundles", "tens": 8, "ones": 0}], [{"k": "hundred", "end": 100, "multiples": 10}],
                   [{"k": "bundles", "tens": 8, "ones": 1}], [{"k": "bundles", "tens": 9, "ones": 0}]],
            exit=[[{"k": "bundles", "tens": 7, "ones": 0}], [{"k": "bundles", "tens": 1, "ones": 0}]]))
L["wedo"] = [L["wedo"][1], L["wedo"][2], L["wedo"][0]]    # 55 and 10 tens side by side on the sheet; the table moves first to Extra Practice
L["youdo"] = L["youdo"][:3] + [L["youdo"][5], L["youdo"][3], L["youdo"][4]] + L["youdo"][6:]   # first ★★ is the short one (page cap)

# R7 (page cap: the last I Do is taught on the slides only)
L["ido"][-1]["sheet"] = False
