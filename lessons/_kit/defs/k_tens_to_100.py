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
        dict(stars=2, prompt="Each bag has 10 candies. How many candies?", svg=packs10(8, s=40), work=fr("There are {B} candies."), a="80 candies"),
        dict(stars=2, prompt="Circle the multiples of 10.", work=choices([40, 73, 90, 55, 100, 19]), a="40, 90, 100"),
        dict(stars=3, prompt="Faisal says there are 9 straws. Is Faisal right?", svg=bundles(8, loose=1, s=0.9, per=8), work=yes_no() + fr("There are {B} straws."),
             a="No. 8 tens and 1 one: 81 straws."),
        dict(stars=3, prompt="Rami throws 9 darts. They all land in the middle. Each dart scores 10. What is Rami's score?", svg=dartboard(9, r=74),
             work=fr("Rami scores {B}."), a="90"),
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
<div class="dnm"><b>Gate:</b> if students do not see 1 ten = 10 ones, stay here. Run the instructional assistant pre-teach: 1 ten rod next to 10 cubes, then build to 5 tens = 50.</div>""",
    "Learn": """<h4>Teach 3 words only</h4><ul><li><b>ten</b> = a group of 10 ones</li><li><b>equal to</b> = the same amount</li><li><b>multiple of 10</b> = only whole tens, no ones left</li></ul>
<h4>Teacher words</h4><ul><li>“Which is easier to count: loose or in tens?”</li><li>“How many ones make one ten?”</li><li>“Is this a multiple of 10? How do you know?”</li></ul>
<h4>Routine</h4><p>See it, touch it, say it, write it. Choral count 10 to 100.</p>""",
    "I Do": """<h4>Teaching route</h4><ol><li>Try loose straws: hard to count.</li><li>Bundle in tens and count “10, 20, 30”.</li><li>Show 1 ten = 10 ones.</li><li>Is it a multiple of 10? (73 is not.)</li><li>We Do 1, partly worked: “6 groups of 10” is written; students write 60 straws.</li></ol>
<h4>Watch for</h4><ul><li><b>Counts bundles 1, 2, 3:</b> “Each bundle is 10. 10, 20, 30.”</li></ul>""",
    "We Do": """<h4>Partner talk</h4><p>A touches each ten, B says the ten and the sentence. Swap.</p>
<h4>Watch for</h4><ul><li><b>5 tens and 5 is 10:</b> “Each full frame is 10. 50 and 5 more is 55.”</li></ul>""",
    "You Do": """<h4>Independent work</h4><p>Check every student's first ★ problem within 2 minutes. Keep base 10 and ten frames on the tables. Read each question aloud.</p>
<h4>Skip if overloaded</h4><p>Protect: ___ tens = ___ for 5 to 10 tens. Leave Faisal and the darts until counting in tens is secure.</p>""",
    "Exit": """<h4>Exit ticket (about 4 minutes)</h4><ul><li>7 full frames: 7 tens = 70. Shows: counts in tens.</li><li>1 ten = 10 ones: True. Shows: sees 10 ones as 1 ten.</li></ul>
<h4>Show call</h4><p>Show 5 bundles and 1 loose straw. “Is this 5 groups of ten and 1 extra one? How many in all?” (True: 50 and 1 more is 51.)</p>""",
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
        watch="Saying 1. Response: “Count the cubes. Same length as the rod.”", stuck="Gate: if 1 ten = 10 ones is not seen, run the instructional assistant pre-teach first."),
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
        tell="“Each bag is 10. Count in tens.”", watch="Writing 8. Response: “8 bags. How many candies?”"),
    _gd(point="★★ Multiples of 10 end in 0.", ell="Teach “multiple of 10”: only whole tens.", tier2="Build each with rods: are there loose cubes?",
        steps="1. Read a number. 2. Only tens, no ones? 3. Circle it.", tell="“Look at the last digit.”", watch="Circling 73 or 55. Response: “Are there extra ones?”"),
    _gd(point="★★★ Tens and ones: 81, not 9.", ell="Frame: “Faisal is wrong. There are 81.”", tier2="Count bundles in tens, then loose in ones.",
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
                   "In this problem we write tens and numbers.", "In this problem we count bags of 10 candies.", "In this problem we find the multiples of 10.",
                   "In this problem we check Faisal's count of the straws.", "In this problem we find Rami's score in tens."],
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

# ---- 26 Nov: Visual / concrete support card on every problem, warm-up teacher wording and tools (QA qw7)
def S(concrete, visual, say, tools, ideas=None):
    d = dict(concrete=concrete, visual=visual, say=say, tools=tools)
    if ideas: d["ideas"] = ideas
    return d


def add_support(L, cards):
    for sec, lst in cards.items():
        assert len(lst) == len(L[sec]), (L["id"], sec, len(lst), len(L[sec]))
        for p, s in zip(L[sec], lst):
            p["guide"] = str(p["guide"]) + _gd(support=s)


BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
H10 = lambda *shade: {"k": "hundred", "end": 100, "multiples": 10, **({"shade": list(shade)} if shade else {})}
NL10 = lambda to, **k: {"k": "numberline", "from": 0, "to": to, "step": 10, "labels": "all", **k}


def TENS(t, say, thing="bundles of 10 straws"):
    """t tens: count the groups in tens."""
    n = 10 * t
    return S(["Put out " + str(t) + " " + thing + ".", "Touch each one and count in tens: " + ", ".join(str(10 * i) for i in range(1, t + 1)) + "."],
             ["Draw " + str(t) + " long sticks, 1 for each ten.", "Write 10, 20 ... under them. The last one is " + str(n) + "."],
             say, [BU(t), NL10(max(n, 50), jumps=[[10 * i, 10 * i + 10, ""] for i in range(t)])])


import html as _html, json as _json
# You Do ★ 3 (4 full ten frames) had 1 ten frame of 10 -> 4 tens as bundles; We Do 3 (table 60, 80, 90) only 6 tens -> 6, 8 and 9 tens
for _p, _old, _new in ((L["youdo"][2], [{"k": "tenframe", "count": 10}], [BU(4), {"k": "tenframe", "count": 10}]),
                       (L["wedo"][2], [{"k": "bundles", "tens": 6, "ones": 0}], [BU(6), BU(8), BU(9)])):
    _o = _html.escape(_json.dumps(_old))
    assert _o in str(_p["guide"])
    _p["guide"] = str(_p["guide"]).replace(_o, _html.escape(_json.dumps(_new)), 1)

add_support(L, {
    "prereq": [
        S(["Lay out 4 bundles of 10 straws: 10, 20, 30, 40.", "Add 1 more bundle: 50."], ["Draw jumps of 10 on a line: 10, 20, 30, 40.", "1 more jump of 10: 50."], "“1 more ten after 40 is 50, not 41.”",
          [BU(5), NL10(50, jumps=[[10 * i, 10 * i + 10, ""] for i in range(5)])]),
        S(["Fill a ten frame with 10 counters, 1 at a time.", "No space is empty: 10."], ["Draw a ten frame. Draw a dot in each box.", "Count: 10."], "“A full ten frame is 10.”", [{"k": "tenframe", "count": 10}]),
        S(["Lay 10 loose cubes next to a ten rod.", "They are the same length: 10 ones is 1 ten."], ["Draw 10 small squares in a row.", "Draw a ring round them: 1 ten."], "“10 ones make 1 ten.”", [BU(1), BU(0, 10)]),
    ],
    "ido": [
        TENS(4, "“Each bundle is 10. 4 tens is equal to 40.”"),
        S(["Make 7 bundles of 10 and 3 loose straws.", "Count the bundles in tens to 70. Count on the loose: 71, 72, 73."], ["Draw 7 sticks and 3 dots.", "Ring the 3 dots: extra ones."],
          "“73 has 3 extra ones, so it is not a multiple of 10.”", [BU(7, 3), H10(73)]),
    ],
    "wedo": [
        S(["Fill 5 ten frames and put 5 counters on a sixth.", "Count the full frames in tens: 50. Count on: 51 to 55."], ["Draw 5 sticks and 5 dots.", "Count 10, 20, 30, 40, 50, then 51 to 55."],
          "“5 full frames is 50. 5 more is 55.”", [BU(5, 5), {"k": "hundred", "end": 100, "shade": [10, 20, 30, 40, 50, 55]}]),
        TENS(10, "“10 tens is equal to 100.”", thing="ten rods"),
        S(["Build 6 rods, then 8 rods, then 90 with rods.", "Count each in tens."], ["Draw the rods for each row.", "Write 10, 20 ... under them."], "“6 tens is 60. 8 tens is 80. 90 is 9 tens.”",
          [BU(6), BU(8), BU(9)]),
    ],
    "youdo": [
        TENS(3, "“Each tray is 10 apples. 10, 20, 30.”", thing="trays of 10 counters"),
        TENS(5, "“5 tens is equal to 50.”", thing="ten rods"),
        TENS(4, "“Each full frame is 1 ten. 4 tens is 40.”", thing="full ten frames"),
        S(["Build each number with rods and cubes.", "Only rods, no loose cubes: a multiple of 10."], ["Find each number on a hundred square.", "Ring the ones in the last column: 40, 90, 100."],
          "“A multiple of 10 is only whole tens: no ones left over.”", [H10(40, 90, 100), BU(7, 3)]),
        S(["Build 6 rods. Count in tens: 60.", "Count out 80 in rods: 8 rods."], ["Draw 6 sticks. Write 10 ... 60.", "Draw sticks to 80. Count them: 8."], "“6 tens is 60. 80 is 8 tens.”",
          [BU(6), BU(8), H10(60, 80)]),
        TENS(8, "“Each bag is 10. 8 bags is 80 candies.”", thing="bags of 10 counters"),
        S(["Make 8 bundles of 10 and 1 loose straw.", "Count the bundles in tens: 80. Count on the loose one: 81."], ["Draw 8 sticks and 1 dot.", "Write 10 ... 80, then 81."],
          "“A bundle is 10 straws, not 1. There are 81, not 9.”", [BU(8, 1), {"k": "hundred", "end": 100, "shade": [81]}]),
        TENS(9, "“Each dart scores 10. 9 tens is 90.”", thing="ten rods (1 for each dart)"),
    ],
    "exit": [
        TENS(7, "“7 full frames is 7 tens: 70.”", thing="full ten frames"),
        S(["Lay 10 loose cubes next to a ten rod.", "Count the cubes: 10. Same length: equal."], ["Draw 10 small squares under a long stick.", "Count the squares: 10."], "“1 ten is equal to 10 ones: True.”", [BU(1), BU(0, 10)]),
    ],
})

L["warm4_guides"] = [
    _gd(intro="In this box we count counters.", steps=["Touch each counter.", "Say one number for each.", "Write 8."],
        point="The last number we say tells how many: 8.", ell="Frame: “There are 8 counters.”", tier2="Touch and slide each counter.",
        watch="Counting the empty spaces. Response: “Count only the counters.”", tools=[{"k": "tenframe", "count": 8}],
        support=S(["Put 8 counters on a ten frame.", "5 on top, 3 below: 8."], ["Draw 8 dots on a ten frame.", "Tick each dot as you count."], "“5 and 3 more is 8.”", [{"k": "tenframe", "count": 8}])),
    _gd(intro="In this box we find the triangle.", steps=["Look at the 3 shapes.", "Count the sides: 3 is a triangle.", "Circle it."],
        point="A triangle has 3 straight sides and 3 corners.", ell="Frame: “This is a triangle. It has 3 sides.”", tier2="Trace each shape with a finger.",
        watch="Circling the square. Response: “Count the sides: 3 or 4?”", tools=[{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"], "hideNames": True}],
        support=S(["Hold a square, a triangle and a circle tile.", "Put a counter on each side. Find the one with 3."], ["Draw the 3 shapes.", "Number the sides. Ring the one with 3."],
                  "“3 sides: a triangle.”", [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}])),
    _gd(intro="In this box we compare 36 and 63.", steps=["36 is 3 tens and 6.", "63 is 6 tens and 3.", "6 tens is more. Circle 63."],
        point="Compare the tens first: 6 tens is more than 3 tens, so 63 is bigger.", ell="Frame: “63 is bigger than 36.”", tier2="Build both with bundles and loose straws.",
        watch="Circling 36 (sees the 6). Response: “Which has more tens?”", tools=[{"k": "compare", "a": 36, "b": 63}, {"k": "hundred", "end": 100, "shade": [36, 63]}],
        support=S(["Build 36: 3 bundles and 6 loose. Build 63: 6 bundles and 3 loose.", "Compare the bundles: 6 is more."], ["Find 36 and 63 on a hundred square.", "63 is further down: bigger."],
                  "“More tens makes a bigger number.”", [BU(3, 6), BU(6, 3), {"k": "compare", "a": 36, "b": 63}])),
    _gd(intro="In this box we count in 10s.", steps=["Read 10, 20.", "Say the next ten: 30.", "Check: 30, then 40. Write 30."],
        point="Counting in tens adds 1 ten each time: 10, 20, 30, 40.", ell="Choral: “10, 20, 30, 40.”", tier2="Count bundles of 10 straws.",
        watch="Writing 21. Response: “1 more ten, not 1 more.”", tools=[NL10(50, marks=[10, 20, {"at": 30, "show": "?"}, 40]), H10(30)],
        support=S(["Lay out bundles of 10 one at a time.", "Count: 10, 20, 30, 40."], ["Draw jumps of 10 on a line.", "Write 10, 20, 30, 40 under them."], "“Each jump is 1 more ten.”",
                  [BU(3), NL10(50, jumps=[[0, 10, ""], [10, 20, ""], [20, 30, ""], [30, 40, ""]])])),
]

# ---------- best tools (27 Nov; handoff/team/BESTTOOLS.md): each problem's 2-3 best tools, best first ----------
# Counting in tens: bundles of 10 straws (the lesson's model: one bundle is one ten; break one to see the 10 ones)
# first; jumps of 10 on a number line (one jump per bundle: 10, 20, 30 ...) second; the tens column of the hundred square
# (multiples of 10 in a line; numbers with loose ones are off it) third. A full ten frame is one ten as well.
from lessons import set_best, set_support_tools  # noqa: E402
BU = lambda t, o=0: {"k": "bundles", "tens": t, "ones": o}
NJ = lambda t, o=0: {"k": "numberline", "from": 0, "to": max(50, 10 * t + (10 if o else 0)), "step": 10, "labels": "all", "jumps": [[10 * i, 10 * i + 10, "+10"] for i in range(t)] + ([[10 * t, 10 * t + o, f"+{o}"]] if o else []),
                         "marks": [{"at": 10 * t + o, "show": "?", "answer": 10 * t + o}]}
HS = lambda *sh: dict({"k": "hundred", "end": 100, "multiples": 10}, **({"shade": list(sh)} if sh else {}))
T = lambda t, o=0: [BU(t, o), NJ(t, o), HS(10 * t + o)]
set_best(L, {
    "warm": [
        [{"k": "tenframe", "count": 8}, {"k": "flashdots", "n": 8, "style": "tenframe", "seconds": 2}, {"k": "fingers", "n": 8}],
        [{"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"], "hideNames": True}, {"k": "patternblocks", "pieces": ["square", "triangle"]}],
        [BU(6, 3), {"k": "compare", "a": 36, "b": 63}, {"k": "hundred", "end": 100, "shade": [36, 63]}],
        [{"k": "numberline", "from": 0, "to": 50, "step": 10, "labels": "all", "marks": [10, 20, {"at": 30, "show": "?", "answer": 30}, 40]}, BU(3), HS(30)],
    ],
    "prereq": [
        [{"k": "hundred", "end": 100, "multiples": 10, "hide": [50]}, BU(5), NJ(5)],
        [{"k": "tenframe", "count": 10}, {"k": "countmat", "n": 10, "kind": "cube", "layout": "array"}, {"k": "fingers", "n": 10}],
        [BU(1), {"k": "rod", "n": 1}, {"k": "tenframe", "count": 10}],
    ],
    "ido": [T(4), [BU(7, 3), HS(73), {"k": "pvchart", "cols": ["T", "O"], "digits": 73}]],
    "wedo": [T(5, 5), [BU(10), NJ(10), HS()], [BU(6), BU(8), {"k": "datatable", "cols": ["tens", "number"], "rows": ["a", "b", "c"], "data": [[6, "?"], [8, "?"], ["?", 90]], "answers": [60, 80, 9]}]],
    "youdo": [T(3), T(5), [{"k": "tenframe", "count": 40, "frames": 4}, BU(4), NJ(4)],
              [HS(40, 90, 100), BU(7, 3), {"k": "sorter", "items": [40, 73, 90, 55, 100, 19], "groups": ["multiple of 10", "not a multiple of 10"]}],
              [BU(6), BU(8), HS(60, 80)], T(8), [BU(8, 1), HS(81), NJ(8, 1)], T(9)],
    "exit": [[{"k": "tenframe", "count": 70, "frames": 7}, BU(7), NJ(7)], [BU(1), {"k": "rod", "n": 1}, {"k": "cube", "n": 10}]],
})
set_support_tools(L, {
    "warm": [
        ({"k": "tenframe", "count": 8}, {"k": "tenframe", "count": 8}),
        ({"k": "patternblocks", "pieces": ["square", "triangle"]}, {"k": "shapes2d", "shapes": ["square", "triangle", "circle"], "show": ["sides"]}),
        ([BU(3, 6), BU(6, 3)], {"k": "hundred", "end": 100, "shade": [36, 63]}),
        (BU(3), NJ(3)),
    ],
    "prereq": [(BU(5), NJ(5)), ({"k": "tenframe", "count": 10}, {"k": "tenframe", "count": 10}), ([BU(1), BU(0, 10)], {"k": "cube", "n": 10})],
    "ido": [(BU(4), NJ(4)), (BU(7, 3), HS(73))],
    "wedo": [({"k": "tenframe", "count": 55, "frames": 6}, NJ(5, 5)), ({"k": "rod", "n": 10}, NJ(10)), ([BU(6), BU(8)], BU(9))],
    "youdo": [({"k": "tenframe", "count": 30, "frames": 3}, NJ(3)), ({"k": "rod", "n": 5}, NJ(5)), ({"k": "tenframe", "count": 40, "frames": 4}, NJ(4)), (BU(7, 3), HS(40, 90, 100)),
              ([BU(6), BU(8)], HS(60, 80)), (BU(8), NJ(8)), (BU(8, 1), NJ(8, 1)), ({"k": "rod", "n": 9}, NJ(9))],
    "exit": [({"k": "tenframe", "count": 70, "frames": 7}, NJ(7)), ([BU(1), BU(0, 10)], {"k": "cube", "n": 10})],
})


# ---------- No-pencil way (handoff/team/NOPENCIL.md, Tim 28 Nov): every problem can also be answered without writing:
# point, tap, hold up fingers or a card, build, sort, match or say. Generated by rule from each problem, then checked by hand.
from lessons import set_nopencil  # noqa: E402
set_nopencil(L, {
    "warm": [
        dict(mode='hold_up', card='fingers', prompt='Show how many counters with your fingers or a card.', choices=[7, 8, 9], answer=8, correct_when='Shows 8 (fingers or the 8 card): 8', tool={'k': 'tenframe', 'count': 8}),
        dict(mode='point', prompt='Point to the triangle.', at='middle', correct_when='Points to the triangle (in the middle)', tool={'k': 'shapes2d', 'shapes': ['square', 'triangle', 'circle'], 'show': ['sides'], 'hideNames': True}),
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[36, 63], answer=63, correct_when='Points to or taps 63: 63', tool={'k': 'bundles', 'tens': 6, 'ones': 3}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[20, 30, 40], answer=30, correct_when='Shows the 30 card: 30', tool={'k': 'numberline', 'from': 0, 'to': 50, 'step': 10, 'labels': 'all', 'marks': [10, 20, {'at': 30, 'show': '?', 'answer': 30}, 40]}),
    ],
    "prereq": [
        dict(mode='tap', card='number', prompt='Point to the right number.', choices=[41, 50], answer=50, correct_when='Points to or taps 50: 50', tool={'k': 'hundred', 'end': 100, 'multiples': 10, 'hide': [50]}),
        dict(mode='hold_up', card='fingers', prompt='Show the number with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'tenframe', 'count': 10}),
        dict(mode='hold_up', card='fingers', prompt='Show how many ones with your fingers or a card.', choices=[9, 10, 11], answer=10, correct_when='Shows 10 (fingers or the 10 card): 10', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
    "ido": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many straws.', choices=[39, 40, 41], answer=40, correct_when='Shows the 40 card: 4 groups of 10. 40 straws.', tool={'k': 'bundles', 'tens': 4, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is 73 a multiple of 10?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 7 tens and 3 ones: 73.', tool={'k': 'bundles', 'tens': 7, 'ones': 3}),
    ],
    "wedo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[54, 55, 56], answer=55, correct_when='Shows the 55 card: 5 tens and 5 more is 55.', tool={'k': 'bundles', 'tens': 5, 'ones': 5}),
        dict(mode='say', prompt='Count out loud.', frame='10 tens = ___', correct_when='Says it (or points while the adult says it): 10 tens = 100', tool={'k': 'bundles', 'tens': 10, 'ones': 0}),
        dict(mode='say', prompt='Say the answer.', frame='60 · 80 · ___ tens', correct_when='Says it (or points while the adult says it): 60 · 80 · 9 tens', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
    ],
    "youdo": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many apples.', choices=[29, 30, 31], answer=30, correct_when='Shows the 30 card: 30 apples', tool={'k': 'bundles', 'tens': 3, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[49, 50, 51], answer=50, correct_when='Shows the 50 card: 5 tens. 50.', tool={'k': 'bundles', 'tens': 5, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[39, 40, 41], answer=40, correct_when='Shows the 40 card: 4 tens. 40.', tool={'k': 'tenframe', 'count': 40, 'frames': 4}),
        dict(mode='tap', card='number', prompt='Point to the multiples of 10.', choices=[40, 73, 90, 55, 100, 19], answers=[40, 90, 100], correct_when='Points to 40, 90, 100', tool={'k': 'hundred', 'end': 100, 'multiples': 10, 'shade': [40, 90, 100]}),
        dict(mode='say', prompt='Say the numbers.', frame='60 · ___', correct_when='Says it (or points while the adult says it): 60 · 8', tool={'k': 'bundles', 'tens': 6, 'ones': 0}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for how many candies.', choices=[79, 80, 81], answer=80, correct_when='Shows the 80 card: 80 candies', tool={'k': 'bundles', 'tens': 8, 'ones': 0}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is Faisal right?', choices=['yes', 'no'], answer='no', correct_when='Shows no (card or thumb down): No. 8 tens and 1 one: 81 straws.', tool={'k': 'bundles', 'tens': 8, 'ones': 1}),
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[89, 90, 91], answer=90, correct_when='Shows the 90 card: 90', tool={'k': 'bundles', 'tens': 9, 'ones': 0}),
    ],
    "exit": [
        dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[69, 70, 71], answer=70, correct_when='Shows the 70 card: 7 tens. 70.', tool={'k': 'tenframe', 'count': 70, 'frames': 7}),
        dict(mode='hold_up', card='yesno', prompt='Show yes or no: is it true?', choices=['yes', 'no'], answer='yes', correct_when='Shows yes (card or thumb up): True', tool={'k': 'bundles', 'tens': 1, 'ones': 0}),
    ],
})

# ---------- CPV pilot (Tim, 4 Dec; handoff/cpv-lesson-fixes/RECIPE.md) ----------
from defs._cpvfix import add_problem, fill_teacher, move  # noqa: E402
# decision 7: a partly worked We Do 1 (the I Do 1 type): the bundles are counted (6 groups of 10); students write how many straws
add_problem(L, "wedo", dict(wide=True, prompt="Count the straws. Use the bundles.", svg=bundles(6, s=1.0), work=fr("6 groups of 10") + fr("{B} straws"), a="60 straws",
                            notes="Partly worked: the bundles are counted: 6 groups of 10. Students count in tens and write 60."),
            dict(intro="In this problem we finish the last step.", point="6 bundles are 6 groups of 10. Count in tens: 10, 20, 30, 40, 50, 60. There are 60 straws.",
                 steps=["Read the first line: 6 groups of 10.", "Touch each bundle: 10, 20, 30, 40, 50, 60.", "Students write 60."],
                 say="“6 groups of 10 is done. Count the bundles in tens. How many straws?”", student="“There are 6 tens. This is equal to 60.”",
                 ell="Choral count in tens; stretch “six-TY”.", tier2="Count real bundles of 10 straws.", watch="Writing 6. Response: “Each bundle is 10. Count in tens.”",
                 stuck="Reteach the prerequisite: count in 10s to 100. Point to each bundle and chant 10, 20, 30.", tools=[BU(6)]),
            TENS(6, "“Each bundle is 10. 6 tens is equal to 60.”"), best=T(6), tools=(BU(6), NJ(6)),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card for how many straws.', choices=[59, 60, 61], answer=60,
                          correct_when='Shows the 60 card: 60 straws', tool={'k': 'bundles', 'tens': 6, 'ones': 0}), at=0)
# decision 7: 3 ★ problems of one type in a row (how many tens? what number?): 5 rods, 4 full ten frames and a new 6 rods. The trays of apples follow.
move(L, "youdo", 0, 2)
add_problem(L, "youdo", dict(stars=1, prompt="How many tens? What number?", svg=rods(6, s=18, gap=6), work=fr(STEM), a="6 tens. 60."),
            dict(intro="In this problem we count tens rods.", point="★ 6 rods are 6 tens: 60.", steps="1. Count the rods: 6. 2. Count in tens: 10 ... 60. 3. Write 6 and 60.",
                 tell="“First box: tens. Second box: the number.”", ell="Point to a rod: “1 ten.”", tier2="Lay real rods on the picture.",
                 watch="Writing 6 in both. Response: “6 tens is equal to?”", stuck="Reteach the prerequisite: count in 10s to 100. Touch each rod: 10, 20, 30.", tools=[BU(6)]),
            TENS(6, "“6 tens is equal to 60.”", thing="ten rods"), best=T(6), tools=({"k": "rod", "n": 6}, NJ(6)),
            nopencil=dict(mode='hold_up', card='number', prompt='Hold up the number card for your answer.', choices=[59, 60, 61], answer=60,
                          correct_when='Shows the 60 card: 6 tens. 60.', tool={'k': 'bundles', 'tens': 6, 'ones': 0}), at=2)
_10 = "Reteach the prerequisite: count in 10s to 100. Point to each ten and chant 10, 20, 30."
_1 = "Reteach the prerequisite: 1 ten is 10 ones. Lay 10 loose cubes next to a ten rod."
_M = "Reteach the prerequisite: whole tens. Build the number with rods: are there loose cubes?"
fill_teacher(L, {
    "prereq": [(None, _10), (None, "Reteach the prerequisite: count to 10. Touch each counter in the ten frame."), (None, None)],
    "ido": [(None, _1), (None, _M)],
    "wedo": [(None, None), (None, "Reteach the prerequisite: count on from a ten. Say 50, then count the loose counters: 51, 52."), (None, _10), (None, _10)],
    "youdo": [(None, _10), (None, _1), (None, None), (None, _10), (None, _M), (None, _10), (None, _10),
              (None, "Reteach the prerequisite: tens and ones. Count the bundles in tens, then the loose straw in ones."), (None, _10)],
    "exit": [("“Read it yourself. Count the frames in tens.”", _10), ("“Read it yourself. Count the cubes.”", _1)],
})
for _p in L["youdo"][3:]: _p["extra"] = True       # the main sheet's You Do: the 3 ★ "How many tens? What number?" problems
